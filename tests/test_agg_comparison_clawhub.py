from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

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
    "agg_comparison_clawhub_test",
    "scripts/aggregate/agg_comparison.py",
)


class AggComparisonClawHubTests(unittest.TestCase):
    def test_load_clawhub_labels_prefers_llm_verdict_for_flagging(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "alice__demo.json").write_text(
                json.dumps(
                    {
                        "skill_id": "alice/demo",
                        "response": {
                            "moderation": {"isPendingScan": False, "isSuspicious": True},
                            "security": {
                                "status": "suspicious",
                                "hasWarnings": True,
                                "hasScanResult": True,
                                "scanners": {
                                    "llm": {
                                        "status": "suspicious",
                                        "verdict": "suspicious",
                                    }
                                },
                            },
                        },
                    }
                ),
                encoding="utf-8",
            )
            (root / "bob__demo.json").write_text(
                json.dumps(
                    {
                        "skill_id": "bob/demo-clean",
                        "response": {
                            "moderation": {"isPendingScan": False},
                            "security": {
                                "status": "suspicious",
                                "hasWarnings": True,
                                "hasScanResult": True,
                                "scanners": {
                                    "llm": {
                                        "status": "clean",
                                        "verdict": "benign",
                                    }
                                },
                            },
                        },
                    }
                ),
                encoding="utf-8",
            )
            (root / "carol__demo.json").write_text(
                json.dumps(
                    {
                        "skill_id": "carol/demo-pending",
                        "response": {
                            "moderation": {"isPendingScan": True},
                            "security": {
                                "status": "pending",
                                "hasWarnings": False,
                                "hasScanResult": False,
                            },
                        },
                    }
                ),
                encoding="utf-8",
            )

            flagged, scanned = agg_compare.load_clawhub_labels(root)

        self.assertEqual(flagged, {"alice/demo"})
        self.assertEqual(scanned, {"alice/demo", "bob/demo-clean"})

    def test_load_clawhub_labels_falls_back_when_llm_verdict_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "alice__demo.json").write_text(
                json.dumps(
                    {
                        "skill_id": "alice/demo",
                        "response": {
                            "moderation": {"isPendingScan": False, "isSuspicious": True},
                            "security": {
                                "status": "suspicious",
                                "hasWarnings": True,
                                "hasScanResult": True,
                                "scanners": {
                                    "llm": {
                                        "status": "error",
                                        "verdict": None,
                                    }
                                },
                            },
                        },
                    }
                ),
                encoding="utf-8",
            )

            flagged, scanned = agg_compare.load_clawhub_labels(root)

        self.assertEqual(flagged, {"alice/demo"})
        self.assertEqual(scanned, {"alice/demo"})

    def test_compute_summary_includes_clawhub_row(self) -> None:
        summary = agg_compare.compute_summary(
            ["alice/demo", "bob/demo"],
            {"alice/demo"},
            set(),
            {"alice/demo"},
            {},
            set(),
            {"alice/demo", "bob/demo"},
            frozenset({"shadow_credentials"}),
        )

        clawhub_row = next(row for row in summary if row["system"] == "clawhub")
        self.assertEqual(clawhub_row["tp"], "1")
        self.assertEqual(clawhub_row["scope_skills"], "2")


if __name__ == "__main__":
    unittest.main()
