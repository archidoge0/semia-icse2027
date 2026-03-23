"""Shared OpenAI chat-completion client for LLM-driven synthesis stages."""

from __future__ import annotations

import os
import time
from typing import Any

import httpx
import openai

_ENV_PREFIX = "SEMIA_AUDIT_LLM_"


def _get_model() -> str:
    raw = os.environ.get(f"{_ENV_PREFIX}MODEL", "gpt-4o")
    if raw.startswith("openai/"):
        return raw[len("openai/"):]
    return raw


_client: openai.OpenAI | None = None


def _get_client() -> openai.OpenAI:
    global _client
    if _client is None:
        kwargs: dict[str, Any] = {}
        endpoint = os.environ.get(f"{_ENV_PREFIX}ENDPOINT")
        if endpoint:
            kwargs["base_url"] = endpoint
            api_key = os.environ.get(f"{_ENV_PREFIX}API_KEY")
            if api_key:
                kwargs["api_key"] = api_key
        timeout = int(os.environ.get(f"{_ENV_PREFIX}TIMEOUT", "600"))
        kwargs["timeout"] = httpx.Timeout(timeout, connect=30.0)
        kwargs["max_retries"] = int(
            os.environ.get(f"{_ENV_PREFIX}MAX_RETRIES", "5"),
        )
        _client = openai.OpenAI(**kwargs)
    return _client


def chat_completion(
    messages: list[dict[str, Any]],
    *,
    temperature: float = 0.0,
    verbose: bool = False,
) -> str:
    """Call the OpenAI chat-completion API and return the assistant content."""
    model = _get_model()
    client = _get_client()

    msg_sizes = ", ".join(
        f"{m['role']}={len(m['content'])}ch" for m in messages
    )
    if verbose:
        endpoint = client.base_url
        print(f"      LLM request: model={model}  endpoint={endpoint}  messages=[{msg_sizes}]")

    t0 = time.monotonic()
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    elapsed = time.monotonic() - t0

    content = response.choices[0].message.content
    if content is None:
        raise RuntimeError("LLM returned empty content")

    usage = response.usage
    if verbose:
        usage_str = ""
        if usage:
            usage_str = (
                f"  prompt={usage.prompt_tokens} "
                f"completion={usage.completion_tokens} "
                f"total={usage.total_tokens}"
            )
        print(
            f"      LLM response: {len(content)}ch  "
            f"{elapsed:.1f}s{usage_str}"
        )

    return content
