from __future__ import annotations

import csv
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"

if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from ablation_study import evaluate as ablation_evaluate


class AblationEvaluateGroundTruthTests(unittest.TestCase):
    def test_load_ground_truth_label_map_preserves_filtered_labels(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "gt.csv"
            with open(csv_path, "w", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(
                    fh,
                    fieldnames=["skill_id", "b_labels"],
                )
                writer.writeheader()
                writer.writerow({
                    "skill_id": "alice/demo",
                    "b_labels": "ungated_irreversible_operation;ignored_label",
                })

            result = ablation_evaluate.load_ground_truth_label_map(
                csv_path,
                "b_labels",
                frozenset({"ungated_irreversible_operation"}),
            )

            self.assertEqual(result, {"alice/demo": {"ungated_irreversible_operation"}})

    def test_load_ground_truth_csv_uses_requested_label_column(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "gt.csv"
            with open(csv_path, "w", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(
                    fh,
                    fieldnames=["skill_id", "b_labels", "a_labels"],
                )
                writer.writeheader()
                writer.writerow({
                    "skill_id": "alice/demo",
                    "b_labels": "ungated_irreversible_operation",
                    "a_labels": "",
                })
                writer.writerow({
                    "skill_id": "bob/demo",
                    "b_labels": "",
                    "a_labels": "ungated_irreversible_operation",
                })
                writer.writerow({
                    "skill_id": "carol/demo",
                    "b_labels": "non_compare_label",
                    "a_labels": "",
                })

            result = ablation_evaluate.load_ground_truth_csv(
                csv_path,
                "b_labels",
                frozenset({"ungated_irreversible_operation"}),
            )

            self.assertEqual(result, {"alice/demo"})

    def test_load_ground_truth_csv_requires_selected_column(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "gt.csv"
            with open(csv_path, "w", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(
                    fh,
                    fieldnames=["skill_id", "other_labels"],
                )
                writer.writeheader()
                writer.writerow({
                    "skill_id": "alice/demo",
                    "other_labels": "ungated_irreversible_operation",
                })

            with self.assertRaisesRegex(ValueError, "missing required 'b_labels' column"):
                ablation_evaluate.load_ground_truth_csv(
                    csv_path,
                    "b_labels",
                    frozenset({"ungated_irreversible_operation"}),
                )

    def test_build_matrix_includes_vt_and_system_labels(self) -> None:
        rows = ablation_evaluate.build_matrix(
            ["alice/demo", "bob/demo"],
            {"alice/demo"},
            {"alice/demo": {"ungated_irreversible_operation"}},
            {"alice/demo"},
            {"alice/demo", "bob/demo"},
            {},
            {"bob/demo": {"unsanitized_context_ingestion"}},
            {},
            {"alice/demo": {"ungated_irreversible_operation"}},
            {},
            {},
            {},
            {"bob/demo": {"unsanitized_context_ingestion"}},
            frozenset({"ungated_irreversible_operation", "unsanitized_context_ingestion"}),
        )

        self.assertEqual(
            rows[0],
            {
                "skill_id": "alice/demo",
                "gt": "1",
                "gt_labels": "ungated_irreversible_operation",
                "vt_scanned": "1",
                "vt": "1",
                "gpt53": "1",
                "gpt53_labels": "ungated_irreversible_operation",
                "iteration": "0",
                "iteration_labels": "",
                "semia": "0",
                "semia_labels": "",
                "pipeline": "0",
                "pipeline_labels": "",
                "kimi": "0",
                "kimi_labels": "",
                "sonnet": "0",
                "sonnet_labels": "",
                "gpt54": "0",
                "gpt54_labels": "",
                "deepseekv4": "0",
                "deepseekv4_labels": "",
            },
        )
        self.assertEqual(rows[1]["vt"], "0")
        self.assertEqual(rows[1]["iteration"], "1")
        self.assertEqual(rows[1]["deepseekv4"], "1")

    def test_compute_label_metrics_uses_skill_label_pairs(self) -> None:
        metrics = ablation_evaluate.compute_label_metrics(
            ["alice/demo", "bob/demo"],
            {
                "alice/demo": {"ungated_irreversible_operation"},
                "bob/demo": {"unsanitized_context_ingestion"},
            },
            {
                "alice/demo": {"ungated_irreversible_operation"},
                "bob/demo": {"ungated_irreversible_operation"},
            },
            "gpt53",
            frozenset({"ungated_irreversible_operation", "unsanitized_context_ingestion"}),
        )

        self.assertEqual(metrics["system"], "gpt53")
        self.assertEqual(metrics["gt_positives"], "2")
        self.assertEqual(metrics["pred_positives"], "2")
        self.assertEqual(metrics["tp"], "1")
        self.assertEqual(metrics["fn"], "1")
        self.assertEqual(metrics["fp"], "1")

    def test_main_rejects_legacy_ablation_dir_flag(self) -> None:
        env = os.environ.copy()
        env["PYTHONPATH"] = str(SRC_ROOT)
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "ablation_study.evaluate",
                "--skill",
                "alice/demo",
                "--ablation-dir",
                "tmp/legacy",
            ],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            env=env,
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unrecognized arguments: --ablation-dir", result.stderr)


if __name__ == "__main__":
    unittest.main()
