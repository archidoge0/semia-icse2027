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


prepare_iteration = _load_module(
    "prepare_iteration_detector_input_test",
    "scripts/ablation/prepare_iteration_detector_input.py",
)


class PrepareIterationDetectorInputTests(unittest.TestCase):
    def test_defaults_to_iteration_zero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            run_dir = tmp_path / "output" / "alice__demo" / "alice__demo"
            run_dir.mkdir(parents=True)
            (run_dir / "stage2_metadata.json").write_text('{"first_attempt_valid": true}')
            (run_dir / "stage2_skill_facts_2.dl").write_text("iter2", encoding="utf-8")
            (run_dir / "stage2_skill_facts_0.dl").write_text("iter0", encoding="utf-8")
            (run_dir / "stage2_skill_facts.dl").write_text("selected", encoding="utf-8")

            argv = [
                "prepare_iteration_detector_input.py",
                "--skill",
                "alice/demo",
                "--output-root",
                str(tmp_path / "output"),
            ]
            with patch.object(sys, "argv", argv):
                prepare_iteration.main()

            self.assertEqual(
                (run_dir / "stage2_skill_facts.dl").read_text(encoding="utf-8"),
                "iter0",
            )

    def test_skips_skill_when_first_attempt_marked_invalid(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            run_dir = tmp_path / "output" / "alice__demo" / "alice__demo"
            run_dir.mkdir(parents=True)
            (run_dir / "stage2_skill_facts_0.dl").write_text("iter0", encoding="utf-8")
            (run_dir / "stage2_skill_facts.dl").write_text("refined")
            (run_dir / "stage3_labels.csv").write_text("stale")
            (run_dir / "stage2_metadata.json").write_text(
                '{"first_attempt_valid": false}',
                encoding="utf-8",
            )

            argv = [
                "prepare_iteration_detector_input.py",
                "--skill",
                "alice/demo",
                "--output-root",
                str(tmp_path / "output"),
            ]
            with patch.object(sys, "argv", argv):
                prepare_iteration.main()

            self.assertFalse((run_dir / "stage2_skill_facts.dl").exists())
            self.assertFalse((run_dir / "stage3_labels.csv").exists())

    def test_explicit_iteration_overrides_default_iteration_zero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            run_dir = tmp_path / "output" / "dev_dataset" / "alice__demo"
            run_dir.mkdir(parents=True)
            (run_dir / "stage2_skill_facts_0.dl").write_text("iter0", encoding="utf-8")
            (run_dir / "stage2_skill_facts_3.dl").write_text("iter3", encoding="utf-8")

            scope_path = tmp_path / "dev_dataset.scope"
            scope_path.write_text("alice/demo\n", encoding="utf-8")

            argv = [
                "prepare_iteration_detector_input.py",
                "--scope",
                str(scope_path),
                "--output-root",
                str(tmp_path / "output"),
                "--iteration",
                "3",
            ]
            with patch.object(sys, "argv", argv):
                prepare_iteration.main()

            self.assertEqual(
                (run_dir / "stage2_skill_facts.dl").read_text(encoding="utf-8"),
                "iter3",
            )


if __name__ == "__main__":
    unittest.main()
