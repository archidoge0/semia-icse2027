"""Offline integration tests for the optional Stage 3 provenance export."""
import csv
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from semia_audit.checkpoint import ResultConflict
from semia_audit.cli import main
from semia_audit.labels import LABEL_RELATIONS
from semia_audit.stage3_detect import run_stage3
from semia_audit.stage3_detect.witness import export_witnesses, _tree
from semia_audit.stage3_detect.run_souffle import SouffleError

HEADER = '#include "../skill_dl_static_analysis.dl"\n'
TOY = """// Related text: An external event supplies a message.
action("a","external").
value("v","ordinary").
data("a","v").
// Related text: Record the message.
call("first","a").
data("v","first").
effect("first","chain_write").
call("second","a").
ctrl("first","second").
effect("second","crypto_sign").
"""


def nodes(node):
    yield node
    for child in node.get("children", []):
        yield from nodes(child)


class WitnessTests(unittest.TestCase):
    def test_wildcard_in_uppercase_rule(self):
        proof = {"premises": 'UDS("a","c")', "rule-number": "(R3)",
                 "children": [{"axiom": '!target("c", "random", "symbol", "ids")'}]}
        rules = {("UDS", "(R3)"): "UDS(a,c) :- !target(c,+underscore_1,+underscore_2,+underscore_3)."}
        root = _tree(proof, rules)
        self.assertEqual(root["children"][0]["atom"], '!target("c", _, _, _)')

    def test_reject_incomplete_proofs(self):
        with self.assertRaises(SouffleError):
            _tree({"subproof": "depth limit"}, {})


@unittest.skipUnless(shutil.which("souffle"), "requires Soufflé")
class WitnessIntegration(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.run = self.root / "sample"
        self.skill = "example/test"
        self.folder = self.run / "example__test"
        self.folder.mkdir(parents=True)
        self.facts = self.folder / "stage2_skill_facts.dl"
        self.labels = self.folder / "stage3_labels.csv"
        self.output = self.folder / "stage3_witnesses.json"
        self.scope = self.root / "sample.scope"
        self.scope.write_text(self.skill + "\n")

    def detect(self, source):
        self.facts.write_text(HEADER + source)
        run_stage3(self.skill, self.run)

    def export(self):
        path = export_witnesses(self.skill, self.run)
        return json.loads(path.read_text())["witnesses"]

    def test_cli_every_finding_with_provenance(self):
        self.detect(TOY)
        (self.folder / "stage1_SKILLS_INLINED.md").write_text(
            "Example\nAn external event supplies a message.\nRecord the message.\n")
        original = {f.name: f.read_bytes() for f in self.folder.iterdir() if f.is_file()}
        with patch("sys.argv", ["semia-audit", "witness", "--scope", str(self.scope),
                                "--skill", self.skill, "--output-root", str(self.root)]):
            main()
        proofs = json.loads(self.output.read_text())["witnesses"]
        self.assertEqual(len(proofs), 3)
        with self.labels.open() as f:
            self.assertEqual([(x["label"], x["details"]) for x in proofs],
                             [(x["label"], x["details"]) for x in csv.DictReader(f)])
        for proof in proofs:
            tree = {n["atom"]: n for n in nodes(proof["proof"])}
            gate = "sanitization" if "unsanitized" in proof["label"] else "human_approval"
            self.assertIn(f'!gate("a", "{gate}")', tree)
            calls = [n for atom,n in tree.items() if atom.startswith("call(")]
            self.assertEqual(calls[0]["citations"], [{"line": 3, "partial": False}])
        for name, content in original.items():
            self.assertEqual((self.folder / name).read_bytes(), content)

    def test_zero_findings(self):
        self.detect('action("a","llm").\n')
        self.assertEqual(self.export(), [])

    def test_missing_stale_and_failed_exports(self):
        with self.assertRaises(FileNotFoundError):
            self.export()
        self.detect(TOY)
        self.export()
        saved = self.output.read_bytes()
        with patch("semia_audit.stage3_detect.witness.explain_findings", side_effect=SouffleError("bad")):
            with self.assertRaises(SouffleError):
                self.export()
        self.facts.write_text(HEADER + 'action("a","llm").\n')
        with self.assertRaises(ResultConflict):
            self.export()
        self.assertEqual(self.output.read_bytes(), saved)

    def test_all_detectors_and_wildcards(self):
        self.detect(TOY + """value("store","credential_store").
target("first","store","fixed_other","local").
effect("first","fs_read").
value("key","declared_secret").
value("private","private_data").
value("url","ordinary").
call("extra","a").
ctrl_condition("second","extra","if ready").
target("extra","url","fixed_other","remote").
data("key","extra").
data("private","extra").
data("v","extra").
effect("extra","dynamic_exec").
effect("extra","net_write").
body("extra","obfuscated").
claim("no_network").
""")
        proofs = self.export()
        self.assertEqual({x["label"] for x in proofs}, set(LABEL_RELATIONS.values()))
        atoms = {n["atom"] for p in proofs for n in nodes(p["proof"])}
        self.assertIn('!owns(_, "private")', atoms)
        self.assertIn('!trusted_target("extra")', atoms)
        self.assertIn('!gate("a", "scope_limit")', atoms)
