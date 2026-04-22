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


if __name__ == "__main__":
    unittest.main()
