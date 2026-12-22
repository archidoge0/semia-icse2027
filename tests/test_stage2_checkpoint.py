"""Synthetic cache tests. No provider, corpus or benchmark access."""
import json
import os
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from semia_audit import cli, llm, pipeline, stage1_inline, stage2_facts, stage3_detect
from semia_audit.checkpoint import ResultConflict, atomic_write
from semia_audit.stage2_facts import run_stage2, synthesize

DOC = "Read the inventory.\nReturn a stock summary."
FIRST = '''#include "../skill_dl_static_analysis.dl"
// Related text: Read the inventory.
action("inspect","llm").
call("fetch", "inspect").
effect("fetch", "net_read").'''
FINAL = FIRST + '''
// Related text: Return a stock summary.
call("summarize", "inspect").
ctrl("fetch", "summarize").'''
SEED = f"<sdl>{FIRST}</sdl>"
WORSE = '<patch>value("unsupplied","ordinary").\ndata("unsupplied", "fetch").</patch>'
IMPROVED = f"<patch>{FINAL[len(FIRST):]}</patch>"


class Stage2CheckpointTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "sample__review"
        self.folder.mkdir()
        self.doc = self.folder / "stage1_SKILLS_INLINED.md"
        self.doc.write_text(DOC)
        self.units = self.folder / "stage1_semantic_units.json"
        self.units.write_text(json.dumps({"units": [{"text": s} for s in DOC.splitlines()]}))
        self.meta = self.folder / "stage2_metadata.json"
        self.final = self.folder / "stage2_skill_facts.dl"
        self.enterContext(patch.dict(os.environ, {
            "SEMIA_AUDIT_ANTHROPIC_MODEL": "mock-model",
            "SEMIA_AUDIT_ANTHROPIC_API_KEY": "mock-credential",
            "SEMIA_AUDIT_STAGE2_N_ITERATIONS": "3",
            "SEMIA_AUDIT_STAGE2_MAX_RETRIES": "0",
        }, clear=True))
        self.chat = self.enterContext(patch.object(llm, "chat_completion", return_value=f"<sdl>{FINAL}</sdl>"))

    def run_skill(self, **options):
        run_stage2("sample/review", self.root, **options)

    def snapshot(self):
        return {f.name: (f.read_bytes(), f.stat().st_mtime_ns) for f in self.folder.iterdir() if f.is_file()}

    def assert_conflict(self):
        before = self.snapshot()
        calls = self.chat.call_count
        with self.assertRaises(ResultConflict):
            self.run_skill()
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.chat.call_count, calls)

    def test_length_exhaustion_publishes_best_and_preserves_trace(self):
        cut = llm.IncompleteResponse("length", partial="fragment", stop_reason="max_tokens")
        with patch.dict(os.environ, {"SEMIA_AUDIT_STAGE2_INCOMPLETE_RETRIES": "1"}):
            self.chat.side_effect = [SEED, WORSE, cut, cut]
            self.run_skill()
            state = json.loads(self.meta.read_text())
            self.assertEqual(state["stop_reason"], "truncated")
            self.assertEqual(state["truncation"]["attempts"], [0, 1])
            self.assertEqual(state["truncation"]["iteration"], 2)
            self.assertEqual(len(state["iterations"]), 2)
            self.assertEqual(state["selected_iteration"], 0)
            self.assertEqual(self.final.read_bytes(), (self.folder / "stage2_skill_facts_0.dl").read_bytes())
            self.final.unlink()
            self.run_skill()
            self.assertTrue(self.final.exists())
            self.assertEqual(self.chat.call_count, 4)
            (self.folder / "stage2_validation_errors.jsonl").unlink()
            self.assert_conflict()

    def test_truncated_seed_and_other_errors_do_not_publish(self):
        with patch.dict(os.environ, {"SEMIA_AUDIT_STAGE2_INCOMPLETE_RETRIES": "0"}):
            self.chat.side_effect = llm.IncompleteResponse("length", stop_reason="max_tokens")
            with self.assertRaises(llm.IncompleteResponse):
                self.run_skill()
            self.assertFalse(self.final.exists())
            self.chat.side_effect = [SEED, llm.IncompleteResponse("network")]
            with self.assertRaises(llm.IncompleteResponse):
                self.run_skill()
            self.assertFalse(self.final.exists())

    def test_threshold_skip_without_new_writes_or_credentials_in_metadata(self):
        self.run_skill()
        before = self.snapshot()
        self.assertEqual(len(json.loads(self.meta.read_text())["fingerprint"]), 64)
        self.assertNotIn("mock-credential", self.meta.read_text())
        with patch.dict(os.environ, {"SEMIA_AUDIT_ANTHROPIC_API_KEY": "rotated"}):
            self.run_skill()
        self.chat.assert_called_once()
        self.assertEqual(before, self.snapshot())

    def test_archive_forced_runs_and_dependent_outputs(self):
        self.run_skill()
        fp = json.loads(self.meta.read_text())["fingerprint"]
        history = self.folder / ".history"
        stage3 = "a" * 64
        (self.folder / "stage3_metadata.json").write_text(json.dumps({"fingerprint": stage3}))
        raw = self.folder / "stage3_souffle_output"
        raw.mkdir()
        (raw / "label.csv").write_text("original")
        first = self.snapshot()
        self.run_skill(force=True)
        for name, (content, _) in first.items():
            if name.startswith("stage2_"):
                self.assertEqual((history / f"{name}.{fp}").read_bytes(), content)
        self.assertEqual((history / f"{raw.name}.{stage3}" / "label.csv").read_text(), "original")
        self.run_skill(force=True)
        self.assertEqual((history / f"{self.final.name}.{fp}.2").read_text(), FINAL)
        self.assertEqual((history / f"{self.final.name}.{fp}").read_text(), FINAL)
        self.run_skill()
        self.assertEqual(self.chat.call_count, 3)

    def test_multiturn_review_focus_and_repair(self):
        self.chat.side_effect = [SEED, "<patch>// NO_CHANGE</patch>", "invalid", f"<sdl>{FINAL}</sdl>"]
        with patch.dict(os.environ, {"SEMIA_AUDIT_STAGE2_MAX_RETRIES": "1"}):
            self.run_skill()
        seed, a, b, repair = [c.args[0] for c in self.chat.call_args_list]
        self.assertEqual([len(m) for m in (seed, a, b, repair)], [2, 4, 4, 6])
        self.assertEqual(a[:2], seed)
        self.assertEqual(a[:3], b[:3])
        self.assertEqual(a[2]["role"], "assistant")
        self.assertIn(FIRST, a[2]["content"])
        self.assertIn("Return a stock summary.", a[3]["content"])
        self.assertNotEqual(a[3], b[3])
        self.assertEqual(repair[:4], b)
        self.assertEqual(repair[4]["content"], "invalid")
        self.assertEqual([c.kwargs["mode"] for c in self.chat.call_args_list],
                         ["seed", "review", "review", "repair"])

    def test_exhausted_budget_skips_and_preserves_rollback(self):
        self.chat.side_effect = [SEED, WORSE, "broken"]
        self.run_skill()
        self.run_skill()
        meta = json.loads(self.meta.read_text())
        self.assertEqual(self.chat.call_count, 3)
        self.assertEqual((meta["chain"], meta["stop_reason"]), ([0], "exhausted"))
        self.assertEqual(self.final.read_text(), FIRST)

    def test_resume_after_rollback_uses_best_and_remaining_budget(self):
        self.chat.side_effect = [SEED, WORSE, RuntimeError("interrupted"), IMPROVED]
        with self.assertRaisesRegex(RuntimeError, "interrupted"):
            self.run_skill()
        self.assertFalse(self.final.exists())
        original = (self.folder / "stage2_skill_facts_0.dl").stat().st_mtime_ns
        with patch.dict(os.environ, {"SEMIA_AUDIT_STAGE2_RESUME_FROM": "1"}):
            self.assert_conflict()
        self.run_skill()
        self.assertIn(FIRST, self.chat.call_args.args[0][2]["content"])
        meta = json.loads(self.meta.read_text())
        self.assertEqual(meta["chain"], [0, 2])
        self.assertEqual([x["parent"] for x in meta["iterations"]], [None, 0, 0])
        self.assertEqual(original, (self.folder / "stage2_skill_facts_0.dl").stat().st_mtime_ns)
        self.assertEqual(self.final.read_text().strip(), FINAL)
        self.assertEqual(self.chat.call_count, 4)

    def test_invalid_then_interrupted_resumes_without_fake_best(self):
        self.chat.side_effect = ["bad", RuntimeError("offline"), f"<sdl>{FINAL}</sdl>"]
        with self.assertRaises(RuntimeError):
            self.run_skill()
        self.run_skill()
        meta = json.loads(self.meta.read_text())
        self.assertEqual(meta["chain"], [1])
        self.assertFalse(meta["first_attempt_valid"])
        self.assertIn("Initial synthesis", self.chat.call_args.args[0][1]["content"][1])

    def test_atomic_interruption_before_candidate_or_publication(self):
        for filename in ("stage2_skill_facts_0.dl", "stage2_skill_facts.dl"):
            def fail(path, text):
                if path.name == filename:
                    raise OSError("interrupted")
                atomic_write(path, text)
            with self.subTest(filename=filename):
                with patch.object(stage2_facts, "atomic_write", side_effect=fail):
                    with self.assertRaises(OSError):
                        self.run_skill(force=True)
                calls = self.chat.call_count
                self.run_skill()
                self.assertEqual(calls, self.chat.call_count)
                self.assertEqual(self.final.read_text(), FINAL)
                self.assertTrue(json.loads(self.meta.read_text())["completed"])

    def test_conflicting_inputs_preserve_everything(self):
        self.run_skill()
        for key, val in (("ANTHROPIC_MODEL", "new"), ("LLM_PROVIDER", "kimi"),
                         ("STAGE2_MAX_RETRIES", "4"), ("STAGE2_N_ITERATIONS", "4"),
                         ("ANTHROPIC_ENDPOINT", "https://test.invalid")):
            with self.subTest(key=key), patch.dict(os.environ, {"SEMIA_AUDIT_" + key: val}):
                self.assert_conflict()
        for path, new in [(self.doc, DOC + " New."), (self.units, '{"units":[]}')]:
            old = path.read_text()
            path.write_text(new)
            self.assert_conflict()
            path.write_text(old)
        with patch.object(synthesize, "build_system_prompt", return_value="new system prompt"):
            self.assert_conflict()
        with patch.object(synthesize, "REVIEW_PROMPT_TEMPLATE", "new"):
            self.assert_conflict()
        with patch.object(synthesize, "DISTANCE_THRESHOLD", 0.3):
            self.assert_conflict()

    def test_tampered_and_legacy_outputs_require_force(self):
        self.run_skill()
        self.final.write_text("manually edited")
        self.assert_conflict()
        self.final.write_text(FINAL)
        (self.folder / "stage2_skill_facts_0.dl").write_text(FIRST)
        self.assert_conflict()
        self.meta.write_text("{")
        self.assert_conflict()
        self.meta.write_text("{}")
        self.assert_conflict()
        self.meta.unlink()
        self.assert_conflict()
        self.run_skill(force=True)
        self.assertEqual(self.final.read_text(), FINAL)
        self.assertEqual(self.chat.call_count, 2)

    def test_two_simultaneous_invocations_share_one_result(self):
        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [pool.submit(self.run_skill) for _ in range(2)]
            for job in jobs:
                job.result(timeout=10)
        self.chat.assert_called_once()

    def test_conflict_reaches_pipeline_caller(self):
        self.run_skill()
        with patch.dict(os.environ, {"SEMIA_AUDIT_ANTHROPIC_MODEL": "other"}):
            with self.assertRaises(ResultConflict):
                pipeline._execute_stage(2, ["sample/review"], self.root, False,
                                        max_concurrency=1, retry_rounds=0)

    def test_legacy_facts_cannot_silently_lose_findings(self):
        self.folder.mkdir(parents=True, exist_ok=True)
        self.final.write_text(FIRST.replace("net_read", "code_eval"))
        with patch.object(stage3_detect, "run_souffle") as detect:
            with self.assertRaisesRegex(ResultConflict, "current SDL"):
                stage3_detect.run_stage3("sample/review", self.root, force=True)
            detect.assert_not_called()

    def test_old_input_roles_require_resynthesis_even_with_force(self):
        self.run_skill()
        meta = json.loads(self.meta.read_text())
        del meta["components"]["sdl_version"]
        self.meta.write_text(json.dumps(meta))
        with patch.object(stage3_detect, "run_souffle") as detect:
            with self.assertRaisesRegex(ResultConflict, "explicit targets"):
                stage3_detect.run_stage3("sample/review", self.root, force=True)
            detect.assert_not_called()

    def test_stage3_only_force_does_not_call_model(self):
        self.run_skill()
        raw = self.folder / "stage3_souffle_output"
        raw.mkdir()
        with patch.object(stage3_detect, "run_souffle", return_value=raw) as detect:
            stage3_detect.run_stage3("sample/review", self.root)
            stage3_detect.run_stage3("sample/review", self.root)
            detect.assert_called_once()
            with patch.object(stage3_detect, "fingerprint", return_value="changed-rules"):
                self.run_skill()
                with self.assertRaises(ResultConflict):
                    stage3_detect.run_stage3("sample/review", self.root)
                stage3_detect.run_stage3("sample/review", self.root, force=True)
            self.assertEqual(detect.call_count, 2)
        self.chat.assert_called_once()

    def test_changed_stage1_protects_original_input(self):
        source = self.root / "input/sample/review"
        source.mkdir(parents=True)
        (source / "SKILL.md").write_text("Different content.")
        self.run_skill()
        before = self.snapshot()
        with patch.object(stage1_inline, "SKILLS_ROOT", self.root / "input"):
            with self.assertRaises(ResultConflict):
                stage1_inline.run_stage1("sample/review", self.root)
        self.assertEqual(self.snapshot(), before)

    def test_all_stages_repeat_and_cli_conflict(self):
        raw = self.root / "raw/sample/review"
        raw.mkdir(parents=True)
        (raw / "SKILL.md").write_text(DOC)
        run = self.root / "runs"
        args = ["semia-audit", "run", "--skill", "sample/review", "--stage", "all",
                "--output-root", str(run)]
        def snapshot():
            return {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in run.rglob("*") if p.is_file()}
        with patch.object(sys, "argv", args), patch.object(stage1_inline, "SKILLS_ROOT", self.root / "raw"), \
                patch.object(stage3_detect, "run_souffle", return_value=self.root / "mock-output") as detect:
            cli.main()
            before = snapshot()
            self.assertTrue(any(x.name == "stage3_metadata.json" for x in before))
            cli.main()
            self.assertEqual(before, snapshot())
            with patch.dict(os.environ, {"SEMIA_AUDIT_ANTHROPIC_MODEL": "other"}), \
                    patch("sys.stderr"), self.assertRaises(SystemExit) as exit_status:
                cli.main()
            self.assertEqual(exit_status.exception.code, 2)
            self.assertEqual(before, snapshot())
            self.chat.assert_called_once()
            detect.assert_called_once()
            with patch.object(sys, "argv", args + ["--force"]):
                cli.main()
            self.assertEqual(self.chat.call_count, 2)
            self.assertEqual(detect.call_count, 2)

    def test_cli_force_reaches_pipeline(self):
        with patch.object(sys, "argv", ["semia-audit", "run", "--stage", "2", "--force"]), \
                patch.object(pipeline, "run_stages") as run:
            cli.main()
        self.assertTrue(run.call_args.kwargs["force"])
