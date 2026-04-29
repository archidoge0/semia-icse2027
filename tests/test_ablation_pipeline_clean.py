from __future__ import annotations

import importlib.util
import sys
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


clean_pipeline = _load_module("clean_pipeline_test", "scripts/ablation/clean_pipeline.py")


class AblationPipelineCleanTests(unittest.TestCase):
    def test_scope_clean_removes_selected_run_and_aggregate_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            scope_path = tmp_path / "dev_mini_dataset.scope"
            scope_path.write_text("alice/demo\nbob/sample\n", encoding="utf-8")

            run_dir = tmp_path / "output" / "dev_mini_dataset"
            (run_dir / "alice__demo").mkdir(parents=True)
            (run_dir / "alice__demo" / "ablation_judgment.json").write_text("{}", encoding="utf-8")
            (run_dir / "bob__sample").mkdir(parents=True)
            (run_dir / "bob__sample" / "ablation_judgment.json").write_text("{}", encoding="utf-8")
            (run_dir / "all_labels.csv").write_text("skill_id,labels\n", encoding="utf-8")
            (run_dir / "ablation_summary.json").write_text("{}", encoding="utf-8")

            argv = [
                "clean_pipeline.py",
                "--scope",
                str(scope_path),
                "--output-root",
                str(tmp_path / "output"),
            ]
            with patch.object(sys, "argv", argv):
                clean_pipeline.main()

            self.assertFalse(run_dir.exists())

    def test_scope_plus_skill_only_removes_requested_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            scope_path = tmp_path / "dev_dataset.scope"
            scope_path.write_text("alice/demo\nbob/sample\n", encoding="utf-8")

            run_dir = tmp_path / "output" / "dev_dataset"
            (run_dir / "alice__demo").mkdir(parents=True)
            (run_dir / "alice__demo" / "ablation_judgment.json").write_text("{}", encoding="utf-8")
            (run_dir / "bob__sample").mkdir(parents=True)
            (run_dir / "bob__sample" / "ablation_judgment.json").write_text("{}", encoding="utf-8")
            (run_dir / "all_labels.csv").write_text("skill_id,labels\n", encoding="utf-8")
            (run_dir / "ablation_summary.json").write_text("{}", encoding="utf-8")

            argv = [
                "clean_pipeline.py",
                "--scope",
                str(scope_path),
                "--skill",
                "alice/demo",
                "--output-root",
                str(tmp_path / "output"),
            ]
            with patch.object(sys, "argv", argv):
                clean_pipeline.main()

            self.assertFalse((run_dir / "alice__demo").exists())
            self.assertTrue((run_dir / "bob__sample").exists())
            self.assertFalse((run_dir / "all_labels.csv").exists())
            self.assertFalse((run_dir / "ablation_summary.json").exists())


if __name__ == "__main__":
    unittest.main()
