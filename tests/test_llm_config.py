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
    def tearDown(self) -> None:
        llm._anthropic_client = None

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

    def test_deepseekv4_anthropic_overrides_use_dedicated_endpoint_and_key(self) -> None:
        with mock.patch.dict(
            os.environ,
            {
                "SEMIA_AUDIT_ANTHROPIC_MODEL": "deepseek-v4-pro",
                "SEMIA_AUDIT_DEEPSEEKV4_API_KEY": "ds-key",
                "SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT": "https://deepseek.example",
            },
            clear=True,
        ):
            self.assertEqual(llm._get_anthropic_api_key(), "ds-key")
            self.assertEqual(llm._get_anthropic_endpoint(), "https://deepseek.example")

    def test_deepseekv4_model_prefix_allows_non_default_model_override(self) -> None:
        with mock.patch.dict(
            os.environ,
            {
                "SEMIA_AUDIT_ANTHROPIC_MODEL": "deepseek-v4-pro-preview",
                "SEMIA_AUDIT_DEEPSEEKV4_API_KEY": "ds-key",
                "SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT": "https://deepseek.example",
            },
            clear=True,
        ):
            self.assertEqual(llm._get_anthropic_api_key(), "ds-key")
            self.assertEqual(llm._get_anthropic_endpoint(), "https://deepseek.example")

    def test_deepseekv4_overrides_fall_back_to_standard_anthropic_values(self) -> None:
        with mock.patch.dict(
            os.environ,
            {
                "SEMIA_AUDIT_ANTHROPIC_MODEL": "deepseek-v4-pro",
                "SEMIA_AUDIT_ANTHROPIC_API_KEY": "anth-key",
                "SEMIA_AUDIT_ANTHROPIC_ENDPOINT": "https://anthropic.example",
            },
            clear=True,
        ):
            self.assertEqual(llm._get_anthropic_api_key(), "anth-key")
            self.assertEqual(llm._get_anthropic_endpoint(), "https://anthropic.example")

    def test_deepseekv4_custom_endpoint_uses_api_key_header(self) -> None:
        anthropic_ctor = mock.Mock(return_value=object())
        with mock.patch.dict(
            os.environ,
            {
                "SEMIA_AUDIT_ANTHROPIC_MODEL": "deepseek-v4-pro",
                "SEMIA_AUDIT_DEEPSEEKV4_API_KEY": "ds-key",
                "SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT": "https://deepseek.example",
            },
            clear=True,
        ):
            with mock.patch("anthropic.Anthropic", anthropic_ctor):
                llm._get_anthropic_client()

        _, kwargs = anthropic_ctor.call_args
        self.assertEqual(kwargs["base_url"], "https://deepseek.example")
        self.assertEqual(kwargs["api_key"], "ds-key")
        self.assertNotIn("auth_token", kwargs)

    def test_deepseekv4_ignores_global_anthropic_auth_token_fallback(self) -> None:
        with mock.patch.dict(
            os.environ,
            {
                "SEMIA_AUDIT_ANTHROPIC_MODEL": "deepseek-v4-pro",
                "SEMIA_AUDIT_DEEPSEEKV4_API_KEY": "ds-key",
                "SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT": "https://deepseek.example",
                "ANTHROPIC_AUTH_TOKEN": "global-old-token",
                "ANTHROPIC_API_KEY": "global-old-key",
                "ANTHROPIC_BASE_URL": "https://global.example",
            },
            clear=True,
        ):
            client = llm._get_anthropic_client()

        self.assertEqual(client.api_key, "ds-key")
        self.assertIsNone(client.auth_token)
        self.assertEqual(str(client.base_url), "https://deepseek.example")

    def test_direct_anthropic_ignores_global_sdk_env_fallbacks(self) -> None:
        with mock.patch.dict(
            os.environ,
            {
                "SEMIA_AUDIT_ANTHROPIC_MODEL": "claude-opus-4-6",
                "SEMIA_AUDIT_ANTHROPIC_API_KEY": "semia-opus-key",
                "ANTHROPIC_AUTH_TOKEN": "global-old-token",
                "ANTHROPIC_API_KEY": "global-old-key",
                "ANTHROPIC_BASE_URL": "https://global.example",
            },
            clear=True,
        ):
            client = llm._get_anthropic_client()

        self.assertEqual(client.api_key, "semia-opus-key")
        self.assertIsNone(client.auth_token)
        self.assertEqual(str(client.base_url), "https://api.anthropic.com")

    def test_generic_custom_anthropic_endpoint_keeps_bearer_auth(self) -> None:
        anthropic_ctor = mock.Mock(return_value=object())
        with mock.patch.dict(
            os.environ,
            {
                "SEMIA_AUDIT_ANTHROPIC_MODEL": "claude-opus-4-6",
                "SEMIA_AUDIT_ANTHROPIC_API_KEY": "anth-key",
                "SEMIA_AUDIT_ANTHROPIC_ENDPOINT": "https://anthropic.example",
            },
            clear=True,
        ):
            with mock.patch("anthropic.Anthropic", anthropic_ctor):
                llm._get_anthropic_client()

        _, kwargs = anthropic_ctor.call_args
        self.assertEqual(kwargs["base_url"], "https://anthropic.example")
        self.assertEqual(kwargs["auth_token"], "anth-key")
        self.assertEqual(kwargs["api_key"], "")


if __name__ == "__main__":
    unittest.main()
