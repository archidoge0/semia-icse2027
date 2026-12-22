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


copy_stage2 = _load_module(
    "copy_stage2_test",
    "scripts/ablation/copy_stage2.py",
)


class CopyStage2Tests(unittest.TestCase):
    def test_skill_mode_never_copies_refined_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            src_dir = tmp_path / "stages" / "alice__demo" / "alice__demo"
            src_dir.mkdir(parents=True)
            (src_dir / "stage2_skill_facts.dl").write_text("selected", encoding="utf-8")
            (src_dir / "stage2_metadata.json").write_text("{}", encoding="utf-8")
            (src_dir / "stage2_skill_facts_0.dl").write_text("iter0", encoding="utf-8")

            argv = [
                "copy_stage2.py",
                "--skill",
                "alice/demo",
                "--src-root",
                str(tmp_path / "stages"),
                "--dst-root",
                str(tmp_path / "ablation"),
            ]
            with patch.object(sys, "argv", argv):
                copy_stage2.main()

            dst_dir = tmp_path / "ablation" / "alice__demo" / "alice__demo"
            self.assertFalse((dst_dir / "stage2_skill_facts.dl").exists())
            self.assertEqual(
                (dst_dir / "stage2_skill_facts_0.dl").read_text(encoding="utf-8"),
                "iter0",
            )
            self.assertTrue((dst_dir / "stage2_metadata.json").exists())

    def test_scope_mode_copies_only_initial_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            scope_path = tmp_path / "dev_dataset.scope"
            scope_path.write_text("alice/demo\nbob/sample\n", encoding="utf-8")

            for stem in ("alice__demo", "bob__sample"):
                src_dir = tmp_path / "stages" / "dev_dataset" / stem
                src_dir.mkdir(parents=True)
                (src_dir / "stage2_skill_facts_0.dl").write_text(stem, encoding="utf-8")
                (src_dir / "stage2_skill_facts_2.dl").write_text("later", encoding="utf-8")

            argv = [
                "copy_stage2.py",
                "--scope",
                str(scope_path),
                "--src-root",
                str(tmp_path / "stages"),
                "--dst-root",
                str(tmp_path / "ablation"),
            ]
            with patch.object(sys, "argv", argv):
                copy_stage2.main()

            self.assertTrue(
                (tmp_path / "ablation" / "dev_dataset" / "alice__demo" / "stage2_skill_facts_0.dl").exists()
            )
            self.assertTrue(
                (tmp_path / "ablation" / "dev_dataset" / "bob__sample" / "stage2_skill_facts_0.dl").exists()
            )


if __name__ == "__main__":
    unittest.main()
