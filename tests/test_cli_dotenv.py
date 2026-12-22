from __future__ import annotations

import importlib
import sys
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"

if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


class CliDotenvTests(unittest.TestCase):
    def test_cli_loads_repo_dotenv_without_overriding_existing_env(self) -> None:
        sys.modules.pop("semia_audit.cli", None)

        try:
            with mock.patch("dotenv.load_dotenv") as load_dotenv:
                importlib.import_module("semia_audit.cli")

            load_dotenv.assert_called_once_with(REPO_ROOT / ".env")
        finally:
            sys.modules.pop("semia_audit.cli", None)

    def test_ablation_study_loads_repo_dotenv_without_overriding_existing_env(self) -> None:
        sys.modules.pop("ablation_study", None)

        try:
            with mock.patch("dotenv.load_dotenv") as load_dotenv:
                importlib.import_module("ablation_study")

            load_dotenv.assert_called_once_with(REPO_ROOT / ".env")
        finally:
            sys.modules.pop("ablation_study", None)

    def test_cli_passes_workers_and_retry_rounds_to_pipeline(self) -> None:
        sys.modules.pop("semia_audit.cli", None)
        cli = importlib.import_module("semia_audit.cli")

        argv = [
            "semia-audit",
            "run",
            "--stage",
            "all",
            "--scope",
            "scope/all_skills.scope",
            "--workers",
            "3",
            "--retry-rounds",
            "2",
        ]

        try:
            with mock.patch.object(sys, "argv", argv):
                with mock.patch("semia_audit.pipeline.run_stages") as run_stages:
                    cli.main()

            run_stages.assert_called_once_with(
                stage_spec="all",
                skill=None,
                scope_path="scope/all_skills.scope",
                verbose=False,
                max_concurrency=3,
                retry_rounds=2,
                output_root=None,
                force=False,
            )
        finally:
            sys.modules.pop("semia_audit.cli", None)


if __name__ == "__main__":
    unittest.main()
