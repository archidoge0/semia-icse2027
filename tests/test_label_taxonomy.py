from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"

if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from ablation_study import evaluate as ablation_evaluate
from semia_audit import labels as taxonomy


def _read_labels_file(path: Path) -> list[str]:
    return [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]


def _load_module(name: str, relative_path: str):
    module_path = REPO_ROOT / relative_path
    spec = importlib.util.spec_from_file_location(name, module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module at {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class LabelTaxonomyTests(unittest.TestCase):
    def test_taxonomy_is_loaded_from_resource_files(self) -> None:
        malicious_file_labels = _read_labels_file(REPO_ROOT / "resources" / "malicious_labels.txt")
        vulnerable_file_labels = _read_labels_file(REPO_ROOT / "resources" / "vulnerable_labels.txt")

        self.assertEqual(taxonomy.MALICIOUS_LABELS, malicious_file_labels)
        self.assertEqual(taxonomy.VULNERABLE_LABELS, vulnerable_file_labels)
        self.assertEqual(
            taxonomy.canonical_labels(),
            set(malicious_file_labels + vulnerable_file_labels),
        )

    def test_label_definitions_live_in_central_module(self) -> None:
        self.assertEqual(set(taxonomy.ALL_LABELS), set(taxonomy.LABEL_DEFINITIONS))

    def test_label_relations_cover_all_labels(self) -> None:
        self.assertEqual(
            taxonomy.LABEL_RELATIONS,
            {f"label_{label}": label for label in taxonomy.ALL_LABELS},
        )

    def test_split_labels_by_group_uses_canonical_groups(self) -> None:
        malicious, vulnerable = taxonomy.split_labels_by_group(
            [
                "shadow_credentials",
                "shadow_credentials",
                "unsanitized_context_ingestion",
            ]
        )
        self.assertEqual(malicious, ["shadow_credentials"])
        self.assertEqual(vulnerable, ["unsanitized_context_ingestion"])

    def test_downstream_modules_use_central_groupings(self) -> None:
        agg_compare = _load_module(
            "agg_comparison_test",
            "scripts/aggregate/agg_comparison.py",
        )

        self.assertEqual(
            ablation_evaluate.COMPARE_LABELS,
            frozenset(taxonomy.ALL_LABELS),
        )
        self.assertEqual(
            ablation_evaluate.compare_labels_for("dev_dataset"),
            frozenset(taxonomy.MALICIOUS_LABELS),
        )
        self.assertEqual(
            agg_compare.COMPARE_LABELS,
            frozenset(taxonomy.MALICIOUS_LABELS),
        )

    def test_no_unclassify_in_labels(self) -> None:
        self.assertNotIn("unclassify", taxonomy.ALL_LABELS)
        self.assertNotIn("unclassify", taxonomy.MALICIOUS_LABELS)


if __name__ == "__main__":
    unittest.main()
