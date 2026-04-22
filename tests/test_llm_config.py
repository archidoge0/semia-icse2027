from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"

if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from semia_audit import llm


class LlmConfigTests(unittest.TestCase):
    def test_provider_defaults_to_anthropic(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(llm._get_provider(), "anthropic")

    def test_anthropic_model_must_be_explicit(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "SEMIA_AUDIT_ANTHROPIC_MODEL"):
                llm._get_anthropic_model()

    def test_openai_model_must_be_explicit(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "SEMIA_AUDIT_OPENAI_MODEL"):
                llm._get_openai_model()

    def test_openai_model_prefix_is_normalized(self) -> None:
        with mock.patch.dict(
            os.environ,
            {"SEMIA_AUDIT_OPENAI_MODEL": "openai/gpt-5.3-codex"},
            clear=True,
        ):
            self.assertEqual(llm._get_openai_model(), "gpt-5.3-codex")
            self.assertEqual(llm._get_openai_responses_model(), "gpt-5.3-codex")


if __name__ == "__main__":
    unittest.main()
