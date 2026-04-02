"""Shared LLM client for synthesis stages.

Supports two providers:
  - "anthropic": Anthropic Messages API (optionally with extended thinking)
  - "openai": OpenAI-compatible endpoint (custom proxy, OpenRouter, etc.)

Provider selection:
  - SEMIA_AUDIT_LLM_PROVIDER=anthropic|openai  (explicit)
  - If unset, defaults to "anthropic"

Per-provider configuration:
  - SEMIA_AUDIT_ANTHROPIC_API_KEY   — API key (for direct or custom endpoint)
  - SEMIA_AUDIT_ANTHROPIC_ENDPOINT  — custom Anthropic-compatible endpoint
  - SEMIA_AUDIT_ANTHROPIC_MODEL     — defaults to claude-opus-4-6
  - SEMIA_AUDIT_OPENAI_API_KEY      — API key (for direct or custom endpoint)
  - SEMIA_AUDIT_OPENAI_ENDPOINT     — custom OpenAI-compatible endpoint
  - SEMIA_AUDIT_OPENAI_MODEL        — defaults to gpt-4o

Shared:
  - SEMIA_AUDIT_LLM_TIMEOUT           — request timeout in seconds (default 600)
  - SEMIA_AUDIT_LLM_MAX_RETRIES       — max retries (default 5)
  - SEMIA_AUDIT_LLM_THINKING_BUDGET   — extended thinking budget tokens (default 16000)
  - SEMIA_AUDIT_LLM_THINKING_ENABLED  — enable extended thinking (default: true for
    direct Anthropic, false when ANTHROPIC_ENDPOINT is set)
"""

from __future__ import annotations

import os
import time
from typing import Any

_PREFIX = "SEMIA_AUDIT_"
_DEFAULT_THINKING_BUDGET = 16000


def _get_provider() -> str:
    return os.environ.get(f"{_PREFIX}LLM_PROVIDER", "anthropic").lower()


# -- Anthropic client ---------------------------------------------------------

_anthropic_client: Any = None


def _get_anthropic_client() -> Any:
    global _anthropic_client
    if _anthropic_client is None:
        import anthropic
        kwargs: dict[str, Any] = {}
        endpoint = os.environ.get(f"{_PREFIX}ANTHROPIC_ENDPOINT")
        if endpoint:
            kwargs["base_url"] = endpoint
        api_key = os.environ.get(f"{_PREFIX}ANTHROPIC_API_KEY")
        if api_key:
            if endpoint:
                # Custom endpoint: pass as auth_token (Bearer), clear api_key
                kwargs["auth_token"] = api_key
                kwargs["api_key"] = ""
            else:
                kwargs["api_key"] = api_key
        timeout = int(os.environ.get(f"{_PREFIX}LLM_TIMEOUT", "600"))
        kwargs["timeout"] = timeout
        kwargs["max_retries"] = int(os.environ.get(f"{_PREFIX}LLM_MAX_RETRIES", "5"))
        _anthropic_client = anthropic.Anthropic(**kwargs)
    return _anthropic_client


def _get_anthropic_model() -> str:
    return os.environ.get(f"{_PREFIX}ANTHROPIC_MODEL", "claude-opus-4-6")


def _is_thinking_enabled() -> bool:
    """Check if extended thinking is enabled.

    Default: true for direct Anthropic API, false for custom endpoints.
    Override with SEMIA_AUDIT_LLM_THINKING_ENABLED=true|false.
    """
    explicit = os.environ.get(f"{_PREFIX}LLM_THINKING_ENABLED")
    if explicit is not None:
        return explicit.lower() in ("true", "1", "yes")
    # Default: disabled when using a custom endpoint (proxy may not support it)
    endpoint = os.environ.get(f"{_PREFIX}ANTHROPIC_ENDPOINT")
    return not bool(endpoint)


def _get_thinking_budget() -> int:
    return int(os.environ.get(f"{_PREFIX}LLM_THINKING_BUDGET", str(_DEFAULT_THINKING_BUDGET)))


def _chat_anthropic(
    messages: list[dict[str, Any]],
    *,
    verbose: bool,
) -> str:
    client = _get_anthropic_client()
    model = _get_anthropic_model()
    thinking_enabled = _is_thinking_enabled()
    thinking_budget = _get_thinking_budget() if thinking_enabled else 0

    system_text: str | None = None
    api_messages: list[dict[str, Any]] = []
    for m in messages:
        if m["role"] == "system":
            system_text = m["content"]
        else:
            api_messages.append({"role": m["role"], "content": m["content"]})

    msg_sizes = ", ".join(f"{m['role']}={len(m['content'])}ch" for m in messages)
    if verbose:
        thinking_str = f"thinking={thinking_budget}" if thinking_enabled else "thinking=off"
        print(f"      LLM request: provider=anthropic  model={model}  {thinking_str}  messages=[{msg_sizes}]")

    t0 = time.monotonic()
    create_kwargs: dict[str, Any] = {
        "model": model,
        "max_tokens": 16000,
        "messages": api_messages,
    }
    if thinking_enabled:
        create_kwargs["thinking"] = {"type": "adaptive", "budget_tokens": thinking_budget}
    if system_text:
        create_kwargs["system"] = system_text

    response = client.messages.create(**create_kwargs)
    elapsed = time.monotonic() - t0

    text_parts: list[str] = []
    for block in response.content:
        if block.type == "text":
            text_parts.append(block.text)

    content = "\n".join(text_parts)
    if not content:
        raise RuntimeError("LLM returned empty content")

    usage = response.usage
    if verbose:
        usage_str = ""
        if usage:
            usage_str = f"  input={usage.input_tokens} output={usage.output_tokens}"
        print(f"      LLM response: {len(content)}ch  {elapsed:.1f}s{usage_str}")

    return content


# -- OpenAI-compatible client --------------------------------------------------

_openai_client: Any = None


def _get_openai_client() -> Any:
    global _openai_client
    if _openai_client is None:
        import httpx
        import openai
        kwargs: dict[str, Any] = {}
        endpoint = os.environ.get(f"{_PREFIX}OPENAI_ENDPOINT")
        if endpoint:
            kwargs["base_url"] = endpoint
        api_key = os.environ.get(f"{_PREFIX}OPENAI_API_KEY")
        if api_key:
            kwargs["api_key"] = api_key
        timeout = int(os.environ.get(f"{_PREFIX}LLM_TIMEOUT", "600"))
        kwargs["timeout"] = httpx.Timeout(timeout, connect=30.0)
        kwargs["max_retries"] = int(os.environ.get(f"{_PREFIX}LLM_MAX_RETRIES", "5"))
        _openai_client = openai.OpenAI(**kwargs)
    return _openai_client


def _get_openai_model() -> str:
    raw = os.environ.get(f"{_PREFIX}OPENAI_MODEL", "gpt-4o")
    if raw.startswith("openai/"):
        return raw[len("openai/"):]
    return raw


def _chat_openai(
    messages: list[dict[str, Any]],
    *,
    temperature: float,
    verbose: bool,
) -> str:
    client = _get_openai_client()
    model = _get_openai_model()

    msg_sizes = ", ".join(f"{m['role']}={len(m['content'])}ch" for m in messages)
    if verbose:
        print(f"      LLM request: provider=openai  model={model}  endpoint={client.base_url}  messages=[{msg_sizes}]")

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
            usage_str = f"  prompt={usage.prompt_tokens} completion={usage.completion_tokens} total={usage.total_tokens}"
        print(f"      LLM response: {len(content)}ch  {elapsed:.1f}s{usage_str}")

    return content


# -- Public API ----------------------------------------------------------------


def chat_completion(
    messages: list[dict[str, Any]],
    *,
    temperature: float = 0.0,
    verbose: bool = False,
) -> str:
    """Call LLM and return assistant text content.

    Provider is selected by SEMIA_AUDIT_LLM_PROVIDER (default: anthropic).
    """
    provider = _get_provider()
    if provider == "anthropic":
        return _chat_anthropic(messages, verbose=verbose)
    else:
        return _chat_openai(messages, temperature=temperature, verbose=verbose)
