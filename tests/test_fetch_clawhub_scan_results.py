from __future__ import annotations

import importlib.util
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


fetch_clawhub = _load_module(
    "fetch_clawhub_scan_results_test",
    "scripts/resources/fetch_clawhub_scan_results.py",
)


class FetchClawHubScanResultsTests(unittest.TestCase):
    def test_parser_defaults_to_all_skills_scope_resume_mode(self) -> None:
        args = fetch_clawhub.build_parser().parse_args([])

        self.assertEqual(args.scope, fetch_clawhub.DEFAULT_SCOPE)
        self.assertEqual(args.workers, fetch_clawhub.DEFAULT_WORKERS)
        self.assertTrue(args.skip_existing)

    def test_parser_allows_disabling_skip_existing(self) -> None:
        args = fetch_clawhub.build_parser().parse_args(["--no-skip-existing"])

        self.assertFalse(args.skip_existing)

    def test_build_targets_keeps_lexicographically_first_duplicate_slug(self) -> None:
        targets = fetch_clawhub.build_targets(
            ["zeta/demo", "alice/demo", "bob/keep"],
        )

        self.assertEqual(
            targets,
            [("alice/demo", "demo"), ("bob/keep", "keep")],
        )

    def test_build_doc_keeps_skill_id_and_slug(self) -> None:
        doc = fetch_clawhub.build_doc(
            "alice/demo",
            "demo",
            {
                "ok": True,
                "status_code": 200,
                "url": "https://clawhub.ai/api/v1/skills/demo/scan",
                "response": {"security": {"status": "clean"}},
            },
        )

        self.assertEqual(doc["skill_id"], "alice/demo")
        self.assertEqual(doc["slug"], "demo")
        self.assertTrue(doc["ok"])
        self.assertEqual(doc["response"]["security"]["status"], "clean")

    def test_should_skip_existing_snapshot_for_successful_completed_scan(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "alice__demo.json"
            path.write_text(
                '{"ok": true, "response": {"security": {"hasScanResult": true}, "moderation": {"isPendingScan": false}}}',
                encoding="utf-8",
            )

            self.assertTrue(fetch_clawhub.should_skip_existing_snapshot(path))

    def test_should_skip_existing_snapshot_for_404_terminal_failure(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "alice__demo.json"
            path.write_text(
                '{"ok": false, "status_code": 404, "error": "Skill not found"}',
                encoding="utf-8",
            )

            self.assertTrue(fetch_clawhub.should_skip_existing_snapshot(path))

    def test_should_skip_existing_snapshot_retries_transient_failure(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "alice__demo.json"
            path.write_text(
                '{"ok": false, "status_code": null, "error": "429 Too Many Requests"}',
                encoding="utf-8",
            )

            self.assertFalse(fetch_clawhub.should_skip_existing_snapshot(path))

    def test_should_skip_existing_snapshot_retries_pending_scan(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "alice__demo.json"
            path.write_text(
                '{"ok": true, "response": {"security": {"hasScanResult": false}, "moderation": {"isPendingScan": true}}}',
                encoding="utf-8",
            )

            self.assertFalse(fetch_clawhub.should_skip_existing_snapshot(path))

    def test_select_targets_skips_terminal_existing_before_limit(self) -> None:
        targets = [
            ("alice/demo", "demo"),
            ("bob/keep", "keep"),
            ("carol/new", "new"),
        ]

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            (out_dir / fetch_clawhub.skill_id_to_filename("alice/demo")).write_text(
                '{"ok": true, "response": {"security": {"hasScanResult": true}}}',
                encoding="utf-8",
            )

            selected = fetch_clawhub.select_targets(
                targets,
                out_dir,
                skip_existing=True,
                limit=1,
            )

        self.assertEqual(selected, [("bob/keep", "keep")])

    def test_select_targets_retries_failed_existing_snapshots(self) -> None:
        targets = [
            ("alice/demo", "demo"),
            ("bob/keep", "keep"),
        ]

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            (out_dir / fetch_clawhub.skill_id_to_filename("alice/demo")).write_text(
                '{"ok": false, "status_code": null, "error": "timeout"}',
                encoding="utf-8",
            )

            selected = fetch_clawhub.select_targets(
                targets,
                out_dir,
                skip_existing=True,
                limit=None,
            )

        self.assertEqual(selected, targets)


if __name__ == "__main__":
    unittest.main()
