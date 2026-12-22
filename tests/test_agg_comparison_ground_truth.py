from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parents[1]


def _load_module(name: str, relative_path: str):
    module_path = REPO_ROOT / relative_path
    spec = importlib.util.spec_from_file_location(name, module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module at {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


agg_compare = _load_module(
    "agg_comparison_ground_truth_test",
    "scripts/aggregate/agg_comparison.py",
)


class AggComparisonGroundTruthTests(unittest.TestCase):
    def test_uses_adjudication_only(self) -> None:
        rows = {
            "alice/demo": {"final_labels": "NONE", "semia_labels": "obfuscation"},
            "bob/demo": {"final_labels": "obfuscation"},
        }
        with patch.object(agg_compare, "adjudicated", return_value=rows):
            for name in ("dev_146", "vt_stratified_sample"):
                self.assertEqual(agg_compare.summary_ground_truth_for(name), ({"bob/demo"}, "final_labels"))
            rows["alice/demo"]["final_labels"] = ""
            with self.assertRaises(ValueError):
                agg_compare.summary_ground_truth_for("vt_stratified_sample")

    def test_duplicate_and_wrong_scope_rejected(self) -> None:
        from semia_audit.benchmark import scoped_rows

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "labels.csv"
            for ids in ("a/a\na/a", "a/a\nb/b"):
                path.write_text("skill_id\n" + ids + "\n")
                with self.assertRaises(ValueError):
                    scoped_rows(path, ["a/a", "c/c"])

    def test_summary_ground_truth_uses_github_for_dev_datasets(self) -> None:
        with patch.object(agg_compare, "load_human_labels", return_value={"alice/demo"}):
            positives, source = agg_compare.summary_ground_truth_for("dev_dataset")

        self.assertEqual(positives, {"alice/demo"})
        self.assertEqual(source, "github_issues")


if __name__ == "__main__":
    unittest.main()
