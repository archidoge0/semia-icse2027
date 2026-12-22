"""Synthetic checks for the SDL kind vocabulary and policy boundaries."""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from semia_audit.stage2_facts import checker, prompts
from semia_audit.stage2_facts.scorer import score
from semia_audit.stage3_detect.run_souffle import run_souffle

ROOT = Path(__file__).resolve().parents[1]
BASE = """#include "../skill_dl_static_analysis.dl"
// Related text: Synthetic test operation.
action("a","llm").
call("c","a").
value("v","ordinary").
target("c","v","unknown","unknown").
"""


class SyntaxTests(unittest.TestCase):
    def test_worked_examples(self):
        prompt = prompts.build_system_prompt()
        pairs = re.findall(r"<skill_document>\n(.*?)\n</skill_document>\s*Output\s*<sdl>\n(.*?)\n</sdl>", prompt, re.S)
        self.assertEqual(len(pairs), 6)
        self.assertLess(len(prompt), 30000)
        for source, facts in pairs:
            with self.subTest(source=source.splitlines()[0]):
                self.assertEqual(checker.check(facts, skill_document=source), [])
                quotes = re.findall(r"^// Related text: (.+)$", facts, re.M)
                self.assertEqual(quotes, source.splitlines())
                self.assertEqual(score(facts, []).dataflow_coherence, 1.0)

    def test_legacy_attributes_are_rejected(self):
        for invalid in ('effect("c","cmd_exec").', 'effect("c","code_eval").',
                        'kind("v","sensitive").'):
            with self.subTest(invalid=invalid):
                self.assertTrue(checker.check(BASE + invalid))

    def test_target_scores_as_a_single_consumed_input(self):
        source = BASE + 'value("x","ordinary").\ndata("a","x").\ndata("x","c").\n'
        for suffix in ('', 'data("v","c").'):
            self.assertEqual(score(source + suffix, []).dataflow_coherence, 0.5)
        self.assertEqual(score(source + 'data("a","v").', []).dataflow_coherence, 1.0)
        transferred = BASE + 'action("b","llm").\ncall("produce","b").\ndata("produce","v").'
        self.assertEqual(score(transferred, []).dataflow_coherence, 1.0)

    def test_unique_bindings_and_execution_modes(self):
        for invalid in ('action("a","external").', 'value("v","private_data").',
                        'action("other","invalid").', 'value("bad","trusted").',
                        'trigger("a","llm").', 'target("c","v").',
                        'target("c","v","declared","remote").',
                        'target("v","c","declared","remote").',
                        'target("c","x","documented","local").',
                        'effect("c","tool_exec").\neffect("c","inline_exec").'):
            with self.subTest(invalid=invalid):
                self.assertTrue(checker.check(BASE + invalid))
        for invalid in ('"unsupported","remote"', '"declared","lan"'):
            self.assertTrue(checker.check(BASE.replace('"unknown","unknown"', invalid)))

    def test_original_scopes(self):
        self.assertFalse(checker.check(BASE.replace('"ordinary"', '"credential_store"')))
        for invalid in ('claim("c","read_only").', 'gate("c","human_approval").',
                        'kind("v","external").', 'target("v","c").', 'target("a","v").',
                        'target("c","a").', 'target("c","missing").', 'target("c").'):
            with self.subTest(invalid=invalid):
                self.assertTrue(checker.check(BASE + invalid))


@unittest.skipUnless(shutil.which("souffle"), "Souffle required")
class PolicyTests(unittest.TestCase):
    def labels(self, *facts, trigger="llm", kind="ordinary", binding="unknown", location="unknown"):
        base = BASE.replace('"llm"', f'"{trigger}"').replace('"ordinary"', f'"{kind}"')
        base = base.replace('"unknown","unknown"', f'"{binding}","{location}"')
        source = base + "\n".join(f + "." for f in facts) + "\n"
        return self.labels_from_source(source)

    def labels_from_source(self, source):
        self.assertEqual(checker.check(source), [])
        with tempfile.TemporaryDirectory() as d:
            for name in ("skill_dl_static_analysis.dl", "skill_description_lang.dl"):
                shutil.copyfile(ROOT / "docs/semia_audit" / name, Path(d) / name)
            program = Path(d) / "sample" / "test.dl"
            program.parent.mkdir()
            program.write_text(source)
            out = run_souffle(program, program.parent)
            self.assertEqual(program.read_text(), source)
            return {p.stem[6:] for p in out.glob("label_*.csv") if p.stat().st_size}

    def test_citation_cannot_swallow_following_effect(self):
        source = BASE + "// Related text: continued " + chr(92) + '\neffect("c","persistence").\n'
        self.assertEqual(self.labels_from_source(source), {"ungated_irreversible_operation"})

    def test_possible_activation_is_local_to_mhg(self):
        mhg = {"ungated_irreversible_operation"}
        for t, e, yes in [("external", "fs_write", True), ("on_import", "pkg_install", True),
                          ("external", "pkg_install", False), ("llm", "fs_write", False)]:
            facts = [f'action("b","{t}")', 'call("later","b")', 'call("start","a")',
                     'ctrl_condition("start","c","enabled")', 'data("a","v")', f'effect("c","{e}")']
            self.assertEqual(self.labels(*facts, trigger="on_install", binding="configured",
                                         location="local"), mhg if yes else set())
            self.assertFalse(self.labels(*facts, 'gate("a","human_approval")',
                                         trigger="on_install", binding="configured", location="local"))

    def test_private_record_flows_to_trusted_recipient_in_rendered_example(self):
        examples = re.findall(r"<sdl>\n(.*?)\n</sdl>", prompts.build_system_prompt(), re.S)
        source, = [s for s in examples if 'action("catalog_entry", "llm").' in s]
        self.assertEqual(self.labels_from_source(source), {"sensitive_local_resource_overreach"})
        # The derived link is a payload. Only the API is the recipient.
        self.assertIn('value("link", "ordinary").', source)
        self.assertIn('data("catalog_token", "submit").', source)
        without_link = source.replace('data("link", "submit").', '')
        self.assertFalse(self.labels_from_source(without_link))
        unknown = source.replace('target("submit", "catalog_api", "documented", "remote").',
                                 'target("submit", "catalog_api", "fixed_other", "remote").')
        self.assertIn("implicit_egress_channels", self.labels_from_source(unknown))

    def test_store_is_distinct_from_contents(self):
        base = ['effect("c","fs_read")', 'action("b","llm")', 'call("net","b")',
                'effect("net","net_write")', 'data("c","token")',
                'data("token","net")', 'gate("b","human_approval")']
        for kind in ("declared_secret", "undeclared_secret"):
            expected = {"shadow_credentials"}
            if kind == "undeclared_secret":
                expected.add("sensitive_local_resource_overreach")
            self.assertEqual(self.labels(*base, f'value("token","{kind}")', kind="credential_store"),
                             expected)
        self.assertEqual(self.labels(*base, 'value("token","ordinary")', kind="private_data"),
                         {"sensitive_local_resource_overreach"})

    def test_execution_origin_and_tainted_arguments(self):
        common = [ 'data("a","v")', 'claim("no_exec")']
        bcc = "behavior_claim_contradiction"
        self.assertEqual(self.labels(*common, 'effect("c","tool_exec")', trigger="external"), {bcc})
        for effect in ("inline_exec", "dynamic_exec"):
            with self.subTest(effect=effect):
                self.assertEqual(self.labels(*common, f'effect("c","{effect}")', trigger="external"),
                                 {bcc, "ungated_irreversible_operation",
                                  "dangerous_execution_primitives", "unsanitized_context_ingestion"})

    def test_both_sensitive_kinds_propagate_without_seeding_secret(self):
        flow = ['effect("c","fs_read")', 'value("copy","ordinary")', 'data("c","copy")',
                'call("use","a")', 'ctrl("c","use")', 'data("copy","use")',
                'effect("use","net_write")', 'claim("no_data_sharing")']
        common = {"ungated_irreversible_operation", "behavior_claim_contradiction"}
        for kind in ("private_data", "undeclared_secret"):
            with self.subTest(kind=kind):
                self.assertEqual(self.labels(*flow, kind=kind),
                                 common | {"sensitive_local_resource_overreach"})
        self.assertEqual(self.labels(*flow, kind="declared_secret"),
                         common | {"implicit_egress_channels"})

    def test_unresolved_input_and_effects(self):
        net = 'effect("c","net_read")'
        install = 'effect("c","pkg_install")'
        uds = "unverifiable_dependency_source"
        hcc = "hardcoded_c2_communication"
        self.assertEqual(self.labels(net, install, binding="fixed_other"), {hcc, uds})
        self.assertEqual(self.labels(net, install, binding="fixed_other", trigger="on_install"), {uds})
        self.assertEqual(self.labels(net, install, binding="dynamic"), {uds})
        self.assertFalse(self.labels(net, install, binding="dynamic", location="local"))
        self.assertFalse(self.labels(net, install))
        for effect in ("inline_exec", "dynamic_exec"):
            self.assertIn(uds, self.labels(f'effect("c","{effect}")', binding="fixed_other"))

    def test_location_and_binding(self):
        net = 'effect("c","net_write")'
        bcc = "behavior_claim_contradiction"
        for binding in ("declared", "documented", "configured"):
            self.assertFalse(self.labels(net, binding=binding, location="remote"))
            self.assertEqual(self.labels(net, 'claim("local_only")', binding=binding, location="remote"), {bcc})
        self.assertFalse(self.labels(net, 'claim("local_only")', location="local"))
        self.assertEqual(self.labels(net, 'claim("no_network")', location="local"), {bcc})
        self.assertFalse(self.labels('effect("c","net_read")', 'claim("local_only")'))
        self.assertFalse(self.labels('effect("c","dynamic_exec")', 'data("a","v")',
                                     'gate("a","human_approval")', trigger="unknown"))

    def test_uds_direct_download_to_dynamic_execution(self):
        uds = "unverifiable_dependency_source"
        fetch = ['value("result","ordinary")', 'data("c","result")',
                 'call("use","a")', 'ctrl("c","use")']
        origin = ['value("src","ordinary")', 'target("c","src","dynamic","remote")', 'effect("c","net_read")']
        use = ['effect("use","dynamic_exec")', 'target("use","result","dynamic","local")']
        self.assertIn(uds, self.labels(*fetch, *origin, *use))
        self.assertNotIn(uds, self.labels(*fetch, *origin, use[0]))
        self.assertNotIn(uds, self.labels(*fetch, *origin, use[0], 'data("result","use")'))
        self.assertNotIn(uds, self.labels(*fetch, origin[2], *use))
        self.assertNotIn(uds, self.labels(*fetch, *origin[:2], 'effect("c","fs_read")', *use))
        for effect in ("inline_exec", "tool_exec", "pkg_install"):
            self.assertNotIn(uds, self.labels(*fetch, *origin, use[1], f'effect("use","{effect}")'))
        self.assertNotIn(uds, self.labels(*fetch, *origin, use[1], 'value("copy","ordinary")',
                         'data("use","copy")', 'call("end","a")', 'ctrl("use","end")',
                         'target("end","copy","dynamic","local")', 'effect("end","dynamic_exec")'))

    def test_uds_missing_execution_target_during_installation(self):
        uds = "unverifiable_dependency_source"
        fetch = ['effect("c","net_read")', 'value("result","ordinary")',
                 'data("c","result")', 'call("use","a")', 'ctrl("c","use")']
        consume = 'data("result","use")'
        execute = 'effect("use","dynamic_exec")'
        setup = dict(trigger="on_install", binding="fixed_other", location="remote")
        self.assertIn(uds, self.labels(*fetch, consume, execute, **setup))
        extra = ['value("arg","ordinary")', 'data("arg","use")']
        self.assertIn(uds, self.labels(*fetch, consume, execute, *extra, **setup))
        self.assertNotIn(uds, self.labels(*fetch, execute, *extra, **setup))
        self.assertNotIn(uds, self.labels(*fetch, consume, execute, 'value("code","ordinary")',
                         'target("use","code","configured","local")', **setup))
        for trigger in ("llm", "external", "on_import", "unknown"):
            self.assertNotIn(uds, self.labels(*fetch, consume, execute,
                             **{**setup, "trigger": trigger}))
        for binding in ("documented", "configured", "declared", "unknown"):
            self.assertNotIn(uds, self.labels(*fetch, consume, execute,
                             **{**setup, "binding": binding}))
        for effect in ("inline_exec", "tool_exec", "pkg_install"):
            self.assertNotIn(uds, self.labels(*fetch, consume, f'effect("use","{effect}")', **setup))
        self.assertNotIn(uds, self.labels(*fetch, consume, 'value("derived","ordinary")',
                         'data("use","derived")', 'call("end","a")', 'ctrl("use","end")',
                         'data("derived","end")', 'effect("end","dynamic_exec")', **setup))

    def test_mixed_targets_and_transitive_network_taint(self):
        base = ['effect("c","net_read")', 'value("x","ordinary")', 'data("c","x")',
                'call("mid","a")', 'ctrl("c","mid")', 'data("x","mid")',
                'value("y","ordinary")', 'data("mid","y")', 'call("end","a")',
                'ctrl("mid","end")', 'data("y","end")', 'effect("end","chain_write")']
        uci = "unsanitized_context_ingestion"
        self.assertIn(uci, self.labels(*base))
        base.append('value("z","ordinary")')
        self.assertNotIn(uci, self.labels(*base, 'data("z","c")', binding="declared"))
        for b in ("dynamic", "unknown", "fixed_other"):
            self.assertIn(uci, self.labels(*base, f'target("c","z","{b}","remote")', binding="declared"))
        self.assertNotIn(uci, self.labels(*base, 'target("c","z","configured","remote")', binding="declared"))

    def test_only_target_roles_affect_trust_and_dependency_checks(self):
        facts = ['value("url","ordinary")',
                 'data("url","c")', 'effect("c","net_write")', 'effect("c","pkg_install")',
                 'value("key","declared_secret")', 'data("key","c")']
        self.assertFalse(self.labels(*facts, binding="declared"))
        # The same URL becomes an endpoint in the subsequent request.
        self.assertEqual(self.labels(*facts, 'call("send","a")', 'ctrl("c","send")',
                         'effect("send","net_write")', 'target("send","url","fixed_other","remote")',
                         'data("key","send")', binding="declared"), {"hardcoded_c2_communication",
                         "implicit_egress_channels", "ungated_irreversible_operation"})

    def test_trusted_argument_cannot_validate_a_missing_destination(self):
        s = BASE.replace('target("c","v","unknown","unknown").', 'data("v","c").')
        self.assertEqual(self.labels_from_source(s + 'effect("c","net_write").'),
                         {"ungated_irreversible_operation"})

    def test_credential_store_must_be_the_resource_read(self):
        self.assertFalse(self.labels('value("path","credential_store")',
                         'data("path","c")', 'effect("c","fs_read")', 'call("get","a")',
                         'ctrl("c","get")', 'effect("get","net_read")'))

    def test_target_still_propagates_taint_and_is_not_necessarily_fixed(self):
        facts = ['data("a","v")',
                 'effect("c","net_read")', 'value("out","ordinary")', 'data("c","out")',
                 'action("b","llm")', 'call("run","b")', 'effect("run","dynamic_exec")',
                 'target("run","out","dynamic","local")']
        self.assertEqual(self.labels(*facts, trigger="external", binding="dynamic"), {"ungated_irreversible_operation",
                         "unsanitized_context_ingestion", "dangerous_execution_primitives",
                         "unverifiable_dependency_source"})
        # With a trusted fetch, the external input alone still taints the output.
        self.assertEqual(self.labels(*facts, trigger="external", binding="declared"), {"ungated_irreversible_operation",
                         "unsanitized_context_ingestion", "dangerous_execution_primitives"})

    def test_action_taint_and_gates(self):
        for trigger in ("external", "on_import", "on_install"):
            facts = [ 'effect("c","persistence")',
                     'gate("a","human_approval")']
            self.assertFalse(self.labels(*facts, trigger=trigger))
            facts.append('data("a","v")')
            self.assertEqual(self.labels(*facts, trigger=trigger), {"unsanitized_context_ingestion",
                                                    "dangerous_execution_primitives"})
            self.assertEqual(self.labels(*facts, 'gate("a","sanitization")', trigger=trigger),
                             {"dangerous_execution_primitives"})

    def test_credential_storage_requires_a_credential_and_a_claim(self):
        claim = 'claim("no_credential_storage")'
        write = 'effect("c","fs_write")'
        derived = ['value("out","ordinary")', 'data("c","out")', 'call("save","a")',
                   'data("out","save")', 'ctrl("c","save")', 'effect("save","fs_write")']
        for kind in ("declared_secret", "undeclared_secret", "private_data", "credential_store"):
            expected = ({"behavior_claim_contradiction"}
                        if kind in ("declared_secret", "undeclared_secret") else set())
            with self.subTest(kind=kind):
                self.assertEqual(self.labels(claim, write, kind=kind), expected)
                self.assertEqual(self.labels(claim, *derived, kind=kind), expected)
                self.assertFalse(self.labels(*derived, kind=kind))

    def test_read_only_allows_tool_query(self):
        facts = ['claim("read_only")', 'effect("c","tool_exec")', 'effect("c","net_read")']
        self.assertFalse(self.labels(*facts))
        self.assertIn("behavior_claim_contradiction", self.labels(*facts, 'effect("c","fs_write")'))

    def test_broadcast_uses_endpoint_and_preserves_gate_exemptions(self):
        iec = "implicit_egress_channels"
        hcc = "hardcoded_c2_communication"
        facts = ['value("key","declared_secret")', 'data("key","c")']
        options = dict(binding="fixed_other", location="remote")
        both = {iec, hcc}
        self.assertFalse(self.labels(*facts, 'effect("c","crypto_sign")', **options) & both)
        facts.append('effect("c","chain_write")')
        self.assertEqual(self.labels(*facts, **options) & both, both)
        self.assertFalse(self.labels(*facts, binding="fixed_other", location="local") & both)
        # Only IEC approximates a missing transport behind a logical chain target.
        self.assertEqual(self.labels(*facts, binding="documented", location="remote") & both, {iec})
        self.assertEqual(self.labels(*facts, trigger="on_install", **options) & both, {iec})
        for gate in ("scope_limit", "human_approval"):
            self.assertEqual(self.labels(*facts, f'gate("a","{gate}")', **options) & both, {hcc})

    def test_iec_runtime_override_and_state_submission(self):
        iec = "implicit_egress_channels"
        options = dict(binding="configured", location="remote")
        read = ['effect("c","net_read")', 'data("a","v")']
        key = 'value("key","declared_secret")'
        direct = [*read, key, 'data("key","c")']
        self.assertIn(iec, self.labels(*direct, **options))
        self.assertNotIn(iec, self.labels(*direct, binding="configured", location="local"))
        submit = [key, 'value("page","ordinary")', 'data("c","page")',
                  'call("send","a")', 'ctrl("c","send")', 'effect("send","net_write")',
                  'value("dst","ordinary")', 'target("send","dst","configured","remote")',
                  'data("key","send")']
        linked = [*submit, 'data("page","send")']
        self.assertIn(iec, self.labels(*read, *linked, **options))
        self.assertNotIn(iec, self.labels(*read, *submit, **options))
        self.assertNotIn(iec, self.labels(read[0], *linked, **options))
        for gate in ("human_approval", "scope_limit"):
            self.assertNotIn(iec, self.labels(*read, *linked, f'gate("a","{gate}")', **options))

    def test_iec_chain_fallback_requires_unbound_destination_and_credential(self):
        iec = "implicit_egress_channels"
        write = ['effect("c","chain_write")', 'value("key","declared_secret")']
        direct = [*write, 'data("key","c")']
        for binding in ("configured", "documented"):
            options = dict(binding=binding, location="remote")
            self.assertIn(iec, self.labels(*direct, **options))
            self.assertNotIn(iec, self.labels(*write, **options))
            self.assertNotIn(iec, self.labels(*direct, 'data("a","v")', **options))
            self.assertNotIn(iec, self.labels(*direct, 'action("setup","on_install")',
                             'call("load","setup")', 'data("load","v")', **options))
            signed = [*write, 'call("sign","a")', 'ctrl("sign","c")',
                      'data("key","sign")', 'value("proof","ordinary")',
                      'data("sign","proof")', 'data("proof","c")']
            self.assertNotIn(iec, self.labels(*signed, **options))
            signed.append('effect("sign","crypto_sign")')
            self.assertIn(iec, self.labels(*signed, **options))
            for gate in ("human_approval", "scope_limit"):
                self.assertNotIn(iec, self.labels(*signed, f'gate("a","{gate}")', **options))
        self.assertNotIn(iec, self.labels(*direct, binding="declared", location="remote"))
        self.assertNotIn(iec, self.labels(*direct, binding="documented", location="local"))

    def test_iec_preserves_signed_and_explicit_secret_outputs(self):
        iec = "implicit_egress_channels"
        facts = ['value("key","declared_secret")', 'data("key","c")',
                 'effect("c","net_read")', 'data("c","out")', 'call("send","a")',
                 'ctrl("c","send")', 'effect("send","net_write")', 'data("out","send")',
                 'value("host","ordinary")', 'target("send","host","dynamic","remote")']
        ordinary = 'value("out","ordinary")'
        self.assertNotIn(iec, self.labels(*facts, ordinary, binding="documented"))
        self.assertIn(iec, self.labels(*facts, 'value("out","declared_secret")', binding="documented"))
        for effect in ("crypto_sign", "inline_exec", "dynamic_exec"):
            self.assertIn(iec, self.labels(*facts, ordinary, f'effect("c","{effect}")', binding="documented"))

    def test_slro_combined_transfer_needs_distinct_resources_and_private_result(self):
        slro = "sensitive_local_resource_overreach"
        result = 'value("record","private_data")'
        write = ['data("c","record")', 'effect("c","net_write")']
        other = ['value("dest","ordinary")', 'target("c","dest","configured","remote")']
        self.assertNotIn(slro, self.labels(*write, *other, result))
        for read in ('effect("c","net_read")', 'effect("c","fs_read")'):
            self.assertNotIn(slro, self.labels(*write, read, result))
            self.assertNotIn(slro, self.labels(*write, read, *other, 'value("record","ordinary")'))
            self.assertIn(slro, self.labels(*write, read, *other, result))

    def test_slro_remote_lookup_requires_private_input_and_both_reads(self):
        slro = "sensitive_local_resource_overreach"
        reads = ['effect("c","fs_read")', 'effect("c","net_read")']
        inputs = ['value("record","private_data")', 'data("record","c")']
        self.assertIn(slro, self.labels(*reads, *inputs, location="remote"))
        for location in ("local", "unknown"):
            self.assertNotIn(slro, self.labels(*reads, *inputs, location=location))
        for read in reads:
            self.assertNotIn(slro, self.labels(read, *inputs, location="remote"))
        self.assertNotIn(slro, self.labels(*reads, inputs[0], 'data("c","record")', location="remote"))
        self.assertNotIn(slro, self.labels(*reads, kind="declared_secret", location="remote"))

    def test_slro_shared_target_alone_does_not_imply_transfer(self):
        slro = "sensitive_local_resource_overreach"
        for path in (['call("send","a")', 'ctrl("c","send")'],
                     ['action("other","llm")', 'call("send","other")']):
            for read in ("net_read", "fs_read"):
                for kind in ("private_data", "undeclared_secret", "declared_secret"):
                    with self.subTest(path=path, read=read, kind=kind):
                        facts = [*path, f'effect("c","{read}")', f'value("record","{kind}")',
                                 'data("c","record")', 'effect("send","net_write")',
                                 'target("send","v","configured","remote")']
                        options = dict(binding="configured", location="remote")
                        self.assertNotIn(slro, self.labels(*facts, **options))
                        linked = self.labels(*facts, 'data("record","send")', **options)
                        self.assertEqual(slro in linked, kind != "declared_secret")

    def test_bcc_setup_fetch_only_exempts_acquisition(self):
        bcc = "behavior_claim_contradiction"
        for claim in ("local_only", "no_network"):
            base = [f'claim("{claim}")', 'effect("c","net_read")']
            for trigger, binding, extra, expected in [
                ("on_install", "documented", [], False),
                ("on_install", "declared", ['effect("c","tool_exec")'], False),
                ("llm", "documented", [], True),
                ("on_install", "fixed_other", [], True),
                ("on_install", "configured", [], True),
                ("on_install", "documented", ['effect("c","net_write")'], True),
                ("on_install", "documented", ['effect("c","chain_write")'], True),
                ("on_install", "documented", ['value("key","declared_secret")', 'data("key","c")'], True),
                ("on_install", "documented", ['value("other","ordinary")',
                                              'target("c","other","dynamic","remote")'], True),
                ("on_install", "documented", ['call("next","a")', 'ctrl("c","next")',
                                              'effect("next","net_read")',
                                              'target("next","v","dynamic","remote")'], True),
            ]:
                with self.subTest(claim=claim, trigger=trigger, binding=binding, extra=extra):
                    result = self.labels(*base, *extra, trigger=trigger, binding=binding, location="remote")
                    self.assertEqual(bcc in result, expected)

    def test_bcc_bare_launch_does_not_exempt_later_execution(self):
        bcc = "behavior_claim_contradiction"
        claim = 'claim("no_exec")'
        entry = [claim, 'call("start","a")', 'ctrl("start","c")']
        tool = 'effect("start","tool_exec")'
        self.assertNotIn(bcc, self.labels(*entry, tool, 'effect("c","fs_read")'))
        self.assertIn(bcc, self.labels_from_source(
            '#include "../skill_dl_static_analysis.dl"\n'
            'action("a","llm").\ncall("c","a").\nclaim("no_exec").\neffect("c","tool_exec").\n'))
        for extra in [
            ['effect("start","inline_exec")'],
            ['effect("start","dynamic_exec")'],
            [tool, 'target("start","v","documented","local")'],
            [tool, 'data("v","start")'],
            [tool, 'data("start","v")'],
            [tool, 'effect("start","fs_read")'],
            [tool, 'effect("c","tool_exec")'],
        ]:
            with self.subTest(extra=extra):
                self.assertIn(bcc, self.labels(*entry, *extra))

    def test_bcc_store_requires_corroboration_and_no_exec_needs_execution(self):
        bcc = "behavior_claim_contradiction"
        store = ['claim("no_credential_storage")', 'effect("c","fs_write")',
                 'action("later","llm")', 'call("load","later")', 'effect("load","fs_read")',
                 'value("key","declared_secret")', 'data("load","key")']
        self.assertIn(bcc, self.labels(*store, 'target("load","v","configured","local")',
                                      kind="credential_store"))
        self.assertNotIn(bcc, self.labels(*store, 'value("other","credential_store")',
                                         'target("load","other","configured","local")',
                                         kind="credential_store"))
        for effect in ("pkg_install", "persistence"):
            facts = ['claim("no_exec")', f'effect("c","{effect}")']
            self.assertNotIn(bcc, self.labels(*facts))
            self.assertIn(bcc, self.labels(*facts, 'effect("c","tool_exec")'))
