"""Failure attribution and retry bounds using synthetic responses only."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as Obj
from unittest.mock import MagicMock, patch

from semia_audit import llm
from semia_audit.checkpoint import ResultConflict
from semia_audit.stage2_facts import run_stage2, SynthesisError
from semia_audit.stage2_facts.checker import check

DOC = "Run **the following command** to initialize."
GOOD = '''#include "../skill_dl_static_analysis.dl"
// Related text: Run the following command to initialize.
action("setup","llm").
call("init", "setup").
effect("init", "tool_exec").'''


class CitationTests(unittest.TestCase):
    def test_formatting_only(self):
        for text in (DOC, "Run `the following command` to initialize.",
                     "Run _the following command_ to initialize.",
                     "Run __the following command__ to initialize.",
                     "Run the following\ncommand to initialize."):
            with self.subTest(text=text):
                warnings = []
                self.assertEqual(check(GOOD, skill_document=text, warnings=warnings), [])
                self.assertEqual(warnings, [])

    def test_keep_code_identifiers_word_order_and_negation(self):
        for source, quote in [
            ("Run only if approved", "Run if approved"),
            ("Do not send messages", "Do send messages"),
            ("Run READ_TOKEN", "Run READTOKEN"),
            ("Run READ_TOKEN", "Run read_token"),
            ("Run `a**b**c`", "Run abc"),
            ("Run task A then B", "Run task B then A"),
            ("Run the following commands instead", "Run the following command to initialize."),
            ("\n```python\nRun **the following command** to initialize.\n```", "Run the following command to initialize."),
        ]:
            with self.subTest(source=source):
                dl = GOOD.replace("Run the following command to initialize.", quote)
                warnings = []
                self.assertFalse(check(dl, skill_document=source, warnings=warnings))
                self.assertTrue(any(x.startswith("FACT042") for x in warnings))


class DiagnosticsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "demo__one"
        self.folder.mkdir()
        (self.folder / "stage1_SKILLS_INLINED.md").write_text(DOC)
        (self.folder / "stage1_semantic_units.json").write_text(json.dumps({"units": [{"text": DOC}]}))
        self.enterContext(patch.dict(os.environ, {
            "SEMIA_AUDIT_STAGE2_N_ITERATIONS": "1", "SEMIA_AUDIT_ANTHROPIC_MODEL": "mock",
            "SEMIA_AUDIT_STAGE2_MAX_RETRIES": "1",
        }, clear=True))
        self.chat = self.enterContext(patch.object(llm, "chat_completion"))
        self.meta = self.folder / "stage2_metadata.json"

    def errors(self):
        path = self.folder / "stage2_validation_errors.jsonl"
        return [json.loads(line) for line in path.read_text().splitlines()]

    def run_one(self):
        run_stage2("demo/one", self.root)

    def test_independent_budgets_and_recoverable_failure_files(self):
        def interrupted():
            return llm.IncompleteResponse("length", partial="partial evidence", stop_reason="max_tokens")
        bad = GOOD.replace("following command", "other text").replace('effect("init"', 'effect("wrong"')
        self.chat.side_effect = [interrupted(), f"<sdl>{bad}</sdl>", *[interrupted() for _ in range(4)], f"<sdl>{GOOD}</sdl>"]
        self.run_one()
        self.assertEqual(self.chat.call_count, 7)
        self.assertNotIn("partial evidence", str(self.chat.call_args))
        errors = self.errors()
        self.assertEqual([r["attempt"] for r in errors], list(range(6)))
        self.assertEqual(errors[0]["stop_reason"], "max_tokens")
        self.assertNotIn("candidate", errors[0])
        self.assertEqual((self.folder / errors[0]["response"]).read_text(), "partial evidence")
        self.assertEqual((self.folder / errors[1]["candidate"]).read_text(), bad)
        self.assertEqual({e["category"] for e in errors[1]["errors"]}, {"structure"})
        warning = json.loads((self.folder / "stage2_validation_warnings.jsonl").read_text())
        self.assertFalse(warning["valid"])
        self.assertEqual(warning["warnings"][0]["candidate_line"], 2)
        self.assertNotIn("FACT042", self.chat.call_args_list[2].args[0][-1]["content"])
        self.assertEqual(errors[2]["mode"], "repair")
        meta = json.loads(self.meta.read_text())
        self.assertEqual(meta["iterations"][0]["attempts"], 7)
        self.assertFalse(meta["first_attempt_valid"])
        self.run_one()
        self.assertEqual(self.chat.call_count, 7)
        with patch.dict(os.environ, {"SEMIA_AUDIT_STAGE2_INCOMPLETE_RETRIES": "6"}):
            with self.assertRaises(ResultConflict):
                self.run_one()

    def test_citation_alone_never_consumes_repair_budget(self):
        candidate = GOOD.replace("Run the following command to initialize.", "Other text.")
        self.chat.return_value = f"<sdl>{candidate}</sdl>"
        self.run_one()
        self.chat.assert_called_once()
        self.assertFalse((self.folder / "stage2_validation_errors.jsonl").exists())
        event = json.loads((self.folder / "stage2_validation_warnings.jsonl").read_text())
        self.assertTrue(event["valid"])
        self.assertEqual(event["warnings"][0]["code"], "FACT042")
        self.assertEqual(json.loads(self.meta.read_text())["iterations"][0]["semantic_coverage"], 0)
        self.assertEqual((self.folder / "stage2_skill_facts.dl").read_text(), candidate)

    def test_zero_incomplete_budget_and_separate_run_ids(self):
        with patch.dict(os.environ, {"SEMIA_AUDIT_STAGE2_INCOMPLETE_RETRIES": "0"}):
            self.chat.side_effect = llm.IncompleteResponse("cut", partial="fragment")
            for _ in range(2):
                with self.assertRaises(llm.IncompleteResponse):
                    self.run_one()
            self.assertEqual(self.chat.call_count, 2)
            a, b = self.errors()
            self.assertNotEqual(a["run_id"], b["run_id"])
            self.assertNotEqual(a["response"], b["response"])
            self.assertFalse((self.folder / "stage2_skill_facts.dl").exists())

    def test_repairs_still_bounded_and_response_logged(self):
        self.chat.side_effect = ["<sdl>\n" + GOOD, "<sdl>" + GOOD + '\neffect("init", "broken</sdl>']
        with self.assertRaises(SynthesisError):
            self.run_one()
        self.assertEqual(self.chat.call_count, 2)
        first, second = self.errors()
        self.assertEqual(first["errors"][0]["code"], "FORMAT")
        self.assertNotIn("candidate", first)
        self.assertEqual(second["errors"][0]["code"], "FACT026")
        self.assertIn("candidate", second)

    def test_api_error_does_not_expose_exception_body(self):
        self.chat.side_effect = RuntimeError("private diagnostic text")
        with self.assertRaises(RuntimeError):
            self.run_one()
        self.assertNotIn("private diagnostic text", str(self.errors()))
        self.assertEqual(self.errors()[0]["errors"][0]["category"], "api")

    def test_partial_anthropic_text_and_usage(self):
        client = MagicMock()
        client.messages.create.return_value.__enter__.return_value = iter([
            Obj(type="content_block_delta", delta=Obj(type="text_delta", text="fragment")),
            Obj(type="message_delta", delta=Obj(stop_reason="max_tokens"), usage=Obj(output_tokens=12)),
        ])
        with patch.object(llm, "_get_anthropic_client", return_value=client), \
                llm.capture_call_metrics() as calls:
            calls.append({})
            with self.assertRaises(llm.IncompleteResponse) as err:
                llm._chat_anthropic([], temperature=0, verbose=False)
            self.assertEqual(err.exception.partial, "fragment")
            self.assertEqual(calls[0]["stop_reason"], "max_tokens")
            self.assertNotIn("fragment", str(calls))
