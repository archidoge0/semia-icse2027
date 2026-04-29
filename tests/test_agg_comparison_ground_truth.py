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
    def test_summary_ground_truth_uses_resolved_when_available(self) -> None:
        with patch.object(
            agg_compare,
            "load_resolved_ground_truth",
            return_value={"bob/demo", "carol/demo"},
        ), patch.object(
            agg_compare,
            "SAMPLE_DATA_DIR",
            Path(tempfile.mkdtemp()),
        ) as mock_dir:
            # Create a fake resolved CSV so the exists() check passes
            (mock_dir / "vt_stratified_sample_resolved.csv").write_text("fake")
            positives, source = agg_compare.summary_ground_truth_for("vt_stratified_sample")

        self.assertEqual(positives, {"bob/demo", "carol/demo"})
        self.assertEqual(source, "final_labels")

    def test_summary_ground_truth_falls_back_to_b_labels(self) -> None:
        with patch.object(
            agg_compare,
            "load_sample_data_b_labels",
            return_value={"bob/demo"},
        ), patch.object(
            agg_compare,
            "SAMPLE_DATA_DIR",
            Path("/nonexistent"),
        ):
            positives, source = agg_compare.summary_ground_truth_for("vt_stratified_sample")

        self.assertEqual(positives, {"bob/demo"})
        self.assertEqual(source, "b_labels")

    def test_summary_ground_truth_uses_github_for_dev_datasets(self) -> None:
        with patch.object(agg_compare, "load_human_labels", return_value={"alice/demo"}):
            positives, source = agg_compare.summary_ground_truth_for("dev_dataset")

        self.assertEqual(positives, {"alice/demo"})
        self.assertEqual(source, "github_issues")


if __name__ == "__main__":
    unittest.main()
