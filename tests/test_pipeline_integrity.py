"""Cross-stage regressions with temporary files and fake provider streams."""
import inspect
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as Obj
from unittest.mock import MagicMock, patch

from scripts.ablation import copy_stage2, prepare_iteration_detector_input
from scripts.aggregate.agg_stage2_convergence import aggregate
from semia_audit import cli, llm, pipeline
from semia_audit.stage2_facts import checker, run_stage2, synthesize
from semia_audit.stage2_facts.extract import extract_dl_source
from semia_audit.stage2_facts.patch import PatchError, parse_incremental_diff
from semia_audit.stage2_facts.scorer import score

DOC = "Read the inventory."
BASE = '''#include "../skill_dl_static_analysis.dl"
// Related text: Read the inventory.
action("query","llm").
call("read", "query").
effect("read", "net_read").
'''


class SynthesisContracts(unittest.TestCase):
    def test_default_paper_budget(self):
        params = inspect.signature(synthesize.synthesize_facts).parameters
        self.assertEqual(params["n_iterations"].default, 5)
        self.assertEqual(params["max_retries"].default, 3)
        self.assertEqual(params["incomplete_retries"].default, 5)
        self.assertEqual(synthesize.DISTANCE_THRESHOLD, 0.4)

    def test_truncation_and_citation_errors(self):
        with self.assertRaises(PatchError):
            extract_dl_source("```datalog\n" + BASE)
        for bad in (BASE + 'effect("read", "net_', BASE.replace("../", "./other/")):
            self.assertTrue(checker.check(extract_dl_source(f"<sdl>{bad}</sdl>"), skill_document=DOC), bad)
        for candidate in (BASE.replace("// Related text: ", "// "),
                          BASE.replace(DOC, "Invented evidence."),
                          BASE + "// Related text: inventory."):
            warnings = []
            self.assertFalse(checker.check(candidate, skill_document=DOC, warnings=warnings))
            self.assertTrue(warnings)
        self.assertFalse(checker.check(BASE, skill_document="Read   the\ninventory."))
        edit = parse_incremental_diff('// REPLACE: effect("read", "net_read").\neffect("read", "fs_read").')
        self.assertIn('effect("read", "net_read").', edit["replace"])

    def test_invalid_candidate_is_retried_without_scoring(self):
        for first in [BASE + 'effect("read", "net_', BASE.replace('call("read", "query")', 'call("read", "other")'),
                      llm.IncompleteResponse("length")]:
            if isinstance(first, str):
                first = f"<sdl>{first}</sdl>"
            with patch.object(llm, "chat_completion", side_effect=[first, f"<sdl>{BASE}</sdl>"]):
                result = synthesize.synthesize_facts(DOC, n_iterations=1, max_retries=1)
            self.assertEqual(result.source, BASE.strip())
            self.assertEqual(result.iterations[0]["attempts"], 2)

    def test_cross_action_source_respects_ownership(self):
        consuming = BASE + '''value("v","ordinary").
data("v","read").
action("other","llm").
call("make","other").
'''
        self.assertEqual(score(consuming, []).dataflow_coherence, 0)
        for source in ['data("other","v").', 'data("make","v").']:
            incoming = consuming + source + "\n"
            self.assertEqual(score(incoming, []).dataflow_coherence, 1)
            later = incoming + '''call("later","query").
ctrl("read","later").
data("later","v").
'''
            self.assertEqual(score(later, []).dataflow_coherence, 0)

    def test_no_change_after_interrupted_review_is_still_a_review(self):
        with patch.object(llm, "chat_completion", side_effect=[
            llm.IncompleteResponse("length"), "<patch>// NO_CHANGE</patch>"
        ]):
            actual, attempts = synthesize._run_iteration(
                system_prompt="test", skill_document=DOC, current_facts=BASE,
                current_score=score(BASE, []), max_retries=1, iteration=1, verbose=False)
        self.assertEqual((actual, attempts), (BASE, 2))

    def test_explicit_force_replaces_legacy_run(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {}, clear=True):
            folder = Path(tmp) / "user__skill"
            folder.mkdir()
            (folder / "stage1_SKILLS_INLINED.md").write_text(DOC)
            (folder / "stage2_metadata.json").write_text(json.dumps({
                "completed": True, "distance_threshold": 0.4, "stop_reason": "threshold",
                "selected_iteration": 0, "iterations": [{"iteration": 0}],
            }))
            for f in ("stage2_skill_facts.dl", "stage2_skill_facts_4.dl", "stage3_labels.csv"):
                (folder / f).write_text("stale")
            with patch.object(llm, "chat_completion", return_value=f"<sdl>{BASE}</sdl>") as chat:
                run_stage2("user/skill", Path(tmp), force=True)
            chat.assert_called_once()
            self.assertEqual((folder / "stage2_skill_facts.dl").read_text(), BASE.strip())
            self.assertFalse((folder / "stage2_skill_facts_4.dl").exists())
            self.assertFalse((folder / "stage3_labels.csv").exists())


class StreamContracts(unittest.TestCase):
    def test_partial_anthropic(self):
        client = MagicMock()
        for reason in ("max_tokens", None):
            client.messages.create.return_value.__enter__.return_value = iter([
                Obj(type="content_block_delta", delta=Obj(type="text_delta", text="partial")),
                Obj(type="message_delta", delta=Obj(stop_reason=reason), usage=Obj(output_tokens=4)),
            ])
            with patch.object(llm, "_get_anthropic_client", return_value=client), \
                    patch.object(llm, "_get_anthropic_model", return_value="test"), \
                    self.assertRaises(llm.IncompleteResponse):
                llm._chat_anthropic([], temperature=0, verbose=False)

    def test_chat_and_kimi(self):
        for backend in ("openai", "kimi"):
            for reason in ("stop", "length", None):
                client = MagicMock()
                choice = Obj(delta=Obj(content="sample"), finish_reason=reason)
                client.chat.completions.create.return_value.__enter__.return_value = iter([
                    Obj(choices=[choice], usage=None)])
                with patch.object(llm, f"_get_{backend}_client", return_value=client), \
                        patch.object(llm, f"_get_{backend}_model", return_value="test"):
                    call = getattr(llm, f"_chat_{backend}")
                    if reason == "stop":
                        self.assertEqual(call([], temperature=0, verbose=False), "sample")
                    else:
                        with self.assertRaises(llm.IncompleteResponse):
                            call([], temperature=0, verbose=False)

    def test_responses_requires_completion(self):
        for tail in (b"", b"event: response.incomplete\ndata: {}\n\n"):
            client = MagicMock()
            stream = client.stream.return_value.__enter__.return_value
            stream.status_code = 200
            stream.iter_bytes.return_value = iter([
                b'event: response.output_text.delta\ndata: {"delta":"partial"}\n\n' + tail])
            with patch.object(llm, "_get_httpx_client", return_value=client), \
                    patch.dict(os.environ, {"SEMIA_AUDIT_OPENAI_MODEL": "test",
                                            "SEMIA_AUDIT_OPENAI_API_KEY": "mock"}), \
                    self.assertRaises(llm.IncompleteResponse):
                llm._chat_openai_responses([], temperature=0, verbose=False)


class PipelineContracts(unittest.TestCase):
    def test_default_scope(self):
        with patch.object(sys, "argv", ["semia-audit", "run", "--stage", "all"]), \
                patch.object(pipeline, "run_stages") as run:
            cli.main()
        self.assertEqual(run.call_args.kwargs["scope_path"], "scope/dev_146.scope")

    def test_retry_overwrites_previous_outcome(self):
        d = pipeline.StageDispatchResult
        attempts = [d(["a"], [("b", "transient")]), d(["b"], [])]
        with tempfile.TemporaryDirectory() as tmp, patch.object(pipeline, "_execute_stage", side_effect=attempts):
            pipeline._run_stages_batched([2], ["a", "b"], Path(tmp), False, max_concurrency=2, retry_rounds=1)
            record = json.loads((Path(tmp) / "stage2_manifest.json").read_text())
            self.assertEqual((record["skills_processed"], record["skills_succeeded"], record["skills_failed"]),
                             (2, 2, 0))

    def test_single_pass_rejects_refined_and_repaired_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "sample.scope"
            scope.write_text("a/ok\na/invalid\na/missing\n")
            for name in ("ok", "invalid", "missing"):
                src = root / "src/sample" / f"a__{name}"
                dst = root / "dst/sample" / f"a__{name}"
                src.mkdir(parents=True)
                dst.mkdir(parents=True)
                (src / "stage2_metadata.json").write_text(json.dumps({"first_attempt_valid": name != "invalid"}))
                (src / "stage2_skill_facts.dl").write_text("refined")
                (src / "stage2_skill_facts_2.dl").write_text("later")
                if name != "missing":
                    (src / "stage2_skill_facts_0.dl").write_text("initial")
                for f in ["stage2_skill_facts.dl", "stage2_skill_facts_0.dl", "stage3_labels.csv"]:
                    (dst / f).write_text("stale")
            with patch.object(sys, "argv", ["copy", "--scope", str(scope), "--src-root", str(root / "src"),
                                            "--dst-root", str(root / "dst")]):
                copy_stage2.main()
            with patch.object(sys, "argv", ["prepare", "--scope", str(scope), "--output-root",
                                            str(root / "dst"), "--run-stage3"]), \
                    patch.object(pipeline, "run_stages") as run:
                prepare_iteration_detector_input.main()
            self.assertEqual(Path(run.call_args.kwargs["scope_path"]).read_text(), "a/ok\n")
            run_dir = root / "dst/sample"
            self.assertEqual([x.read_text() for x in run_dir.glob("*/stage2_skill_facts.dl")], ["initial"])
            self.assertFalse(list(run_dir.glob("*/stage3_labels.csv")))
            self.assertFalse(list(run_dir.glob("*/stage2_skill_facts_2.dl")))

    def test_iteration_trace(self):
        scores = [None, 0.40, 0.35, 0.57, 0.72]
        log = [dict(iteration=i, attempts=2 if i == 0 else 1, valid=s is not None,
                    accepted=i in (1, 3, 4), score=s) for i, s in enumerate(scores)]
        report = aggregate([dict(skill_id="fixture", iterations=log, completed=True, selected_iteration=4),
                            dict(skill_id="failed", iterations=log[:1], completed=False)])
        self.assertEqual([r["best"] for r in report["traces"][0]["iterations"]], [None, .4, .4, .57, .72])
        self.assertEqual(report["per_iteration"][2]["rollback"], 1)
        self.assertEqual(report["summary"]["total_llm_calls_sum"], 8)
        self.assertEqual(report["summary"]["score_iter0"]["n"], 0)
        self.assertEqual(report["summary"]["iteration_distribution"], {5: 1, 1: 1})
        self.assertEqual(report["summary"]["score_final"]["mean"], .72)
