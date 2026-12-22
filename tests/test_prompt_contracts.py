"""Synthetic response tests. Never contact a backend."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ablation_study.evaluate import load_pipeline_labels
from ablation_study.judge import LLMJudge, judge_from_file
from ablation_study.run import compute_summary
from semia_audit.labels import ALL_LABELS
from semia_audit.stage2_facts import checker, synthesize
from semia_audit.stage2_facts.patch import PatchError, apply_incremental, parse_incremental_diff
from semia_audit.stage2_facts.scorer import score

BASE = """#include "../skill_dl_static_analysis.dl"
// Related text: Inspect the inventory.
action("inspect","llm").
call("query", "inspect").
effect("query", "tool_exec").
effect("query", "net_read").
"""
OLD = 'effect("query", "tool_exec").'
NEW = 'effect("query", "inline_exec").'
QUOTE = "// Related text: Execute the inline lookup."
EDIT = f"{QUOTE}\n// REPLACE: {OLD}\n{NEW}"


class ReviewTests(unittest.TestCase):
    def test_replace_preserves_sibling_citations(self):
        updated = apply_incremental(BASE, parse_incremental_diff(EDIT))
        self.assertEqual(updated, BASE.replace(OLD, f"{QUOTE}\n{NEW}\n// Related text: Inspect the inventory."))
        self.assertEqual(checker.check(updated), [])

    def test_citation_only_edit_and_removal(self):
        base = BASE.replace(OLD, f"// Related text: Wrong citation.\n{OLD}\n// Related text: Read the API.")
        fixed = apply_incremental(base, parse_incremental_diff(EDIT.replace(NEW, OLD)))
        self.assertIn(f"{QUOTE}\n{OLD}", fixed)
        self.assertNotIn("Wrong citation", fixed)
        removed = apply_incremental(fixed, parse_incremental_diff(f"// REMOVE: {OLD}"))
        self.assertNotIn(QUOTE, removed)
        self.assertIn('// Related text: Read the API.\neffect("query", "net_read").', removed)

    def test_uncited_edits_do_not_inherit_unrelated_quotes(self):
        for edit in (f"// REPLACE: {OLD}\n{NEW}", 'claim("read_only").'):
            merged = apply_incremental(BASE, parse_incremental_diff(edit))
            warnings = []
            self.assertFalse(checker.check(merged, warnings=warnings))
            self.assertTrue(any(x.startswith("FACT045") for x in warnings))
        warnings = []
        diff = parse_incremental_diff("// Related text: unattached", warnings=warnings)
        self.assertEqual(apply_incremental(BASE, diff), BASE)
        self.assertTrue(warnings)

    def test_repeated_quote_stays_with_addition(self):
        edit = EDIT + '\n// Related text: Inspect the inventory.\nclaim("read_only").'
        merged = apply_incremental(BASE, parse_incremental_diff(edit))
        self.assertTrue(merged.endswith('// Related text: Inspect the inventory.\nclaim("read_only").\n'))
        self.assertEqual(checker.check(merged), [])

    def test_atomic_failures_and_full_file(self):
        with self.assertRaises(PatchError):
            parse_incremental_diff(BASE)
        for invalid in ("", "// Just prose", f"// NO_CHANGE\n{EDIT}", f"// REPLACE: {OLD}",
                        f"{EDIT}\n// REMOVE: {OLD}", '// REMOVE: call("absent", "inspect").'):
            with self.subTest(edit=invalid), self.assertRaises(PatchError):
                apply_incremental(BASE, parse_incremental_diff(invalid))

    def review(self, responses):
        with patch.object(synthesize.llm, "chat_completion", side_effect=responses) as provider:
            result = synthesize._run_iteration(
                system_prompt="test", skill_document="Inspect the inventory.",
                current_facts=BASE, current_score=score(BASE, []), max_retries=1,
                iteration=1, verbose=False,
            )
            self.assertNotIn("density", provider.call_args.args[0][3]["content"])
            return result

    def test_no_change_keeps_exact_candidate(self):
        self.assertEqual(self.review(["Note\n<patch>\n// NO_CHANGE\n</patch>"]), (BASE, 1))

    def test_truncated_replacement_does_not_consume_next_fact(self):
        broken = f'{QUOTE}\n// REPLACE: {OLD}\neffect("parse",\n{NEW}'
        repaired, attempts = self.review([f"<patch>{broken}</patch>", f"<sdl>{BASE}</sdl>"])
        self.assertEqual(attempts, 2)
        self.assertEqual(repaired, BASE.strip())

    def test_malformed_patch_requests_full_repair(self):
        repaired, attempts = self.review([f"<patch>// REPLACE: {OLD}</patch>", f"<sdl>{BASE}</sdl>"])
        self.assertEqual(attempts, 2)
        self.assertEqual(repaired, BASE.strip())


class DirectJudgeTests(unittest.TestCase):
    def setUp(self):
        self.doc = dict(skill_id="fixture", summary="No findings", judgments={
            label: dict(detected=False, confidence="high", evidence="", reasoning="No witness.")
            for label in ALL_LABELS
        })

    def judge(self, response):
        with patch.object(LLMJudge, "_call_llm", return_value=response):
            return LLMJudge().judge_skill("fixture", "Inventory viewer")

    def test_complete(self):
        result = self.judge(json.dumps(self.doc))
        self.assertIsNone(result.error)
        self.assertEqual(len(result.judgments), 11)
        self.assertFalse(result.detected_labels)

    def test_invalid_responses_are_errors(self):
        label = ALL_LABELS[0]
        raw = json.dumps(self.doc)
        for bad in (raw.replace('"fixture"', '"other"'),
                    raw.replace('"detected": false', '"detected": "false"'),
                    raw.replace('"detected": false', '"detected": true'),
                    raw.replace('"detected": false', '"detected": true, "detected": false'),
                    raw.replace(label, "unknown")):
            with self.subTest(response=bad[:90]):
                self.assertTrue(self.judge(bad).error)

    def test_missing_category_cannot_be_scored_clean(self):
        del self.doc["judgments"][ALL_LABELS[-1]]
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root) / "fixture"
            folder.mkdir()
            (folder / "SKILL.md").write_text("Inventory viewer")
            with patch.object(LLMJudge, "_call_llm", return_value=json.dumps(self.doc)):
                result = judge_from_file(folder, folder)
            self.assertIn("missing", result.error)
            summary = compute_summary([result])
            self.assertEqual(summary["skills_clean"], 0)
            self.assertIsNone(summary["detection_rate"])
            with self.assertRaisesRegex(ValueError, "failed direct judgment"):
                load_pipeline_labels(Path(root), frozenset(ALL_LABELS))
