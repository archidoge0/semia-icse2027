"""Shared LLM client for synthesis stages.

Supports four providers:
  - "anthropic": Anthropic Messages API (optionally with extended thinking)
  - "openai": OpenAI Chat Completions endpoint (custom proxy, OpenRouter, etc.)
  - "openai-responses": OpenAI Responses API (preferred for GPT-5 family on
    official OpenAI and many compatible gateways)
  - "kimi": Moonshot Kimi API (OpenAI-compatible, uses separate credentials)

Provider selection:
  - SEMIA_AUDIT_LLM_PROVIDER=anthropic|openai|openai-responses|kimi  (explicit)
  - If unset, defaults to "anthropic"

Per-provider configuration:
  - SEMIA_AUDIT_ANTHROPIC_API_KEY   — API key (for direct or custom endpoint)
  - SEMIA_AUDIT_ANTHROPIC_ENDPOINT  — custom Anthropic-compatible endpoint
  - SEMIA_AUDIT_ANTHROPIC_MODEL     — required when provider=anthropic
  - SEMIA_AUDIT_DEEPSEEKV4_API_KEY  — optional DeepSeekV4 key for Anthropic-compatible runs
  - SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT — optional DeepSeekV4 endpoint for Anthropic-compatible runs
  - SEMIA_AUDIT_OPENAI_API_KEY      — API key (for direct or custom endpoint)
  - SEMIA_AUDIT_OPENAI_ENDPOINT     — custom OpenAI-compatible endpoint
  - SEMIA_AUDIT_OPENAI_MODEL        — required when provider=openai/openai-responses
  - SEMIA_AUDIT_KIMI_API_KEY        — Moonshot API key
  - SEMIA_AUDIT_KIMI_ENDPOINT       — Moonshot endpoint (default: https://api.moonshot.cn/v1)
  - SEMIA_AUDIT_KIMI_MODEL          — required when provider=kimi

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
from contextlib import contextmanager
from typing import Any

_PREFIX = "SEMIA_AUDIT_"
_DEFAULT_THINKING_BUDGET = 16000


def _get_provider() -> str:
    return os.environ.get(f"{_PREFIX}LLM_PROVIDER", "anthropic").lower()


def _require_env(name: str) -> str:
    value = os.environ.get(name)
    if value:
        return value
    raise RuntimeError(f"{name} is required; set it via Makefile or export {name}")


# -- Anthropic client ---------------------------------------------------------

_anthropic_client: Any = None


def _use_deepseekv4_anthropic_overrides() -> bool:
    model = os.environ.get(f"{_PREFIX}ANTHROPIC_MODEL", "")
    return model.startswith("deepseek-v4")


def _get_anthropic_endpoint() -> str | None:
    if _use_deepseekv4_anthropic_overrides():
        return (
            os.environ.get(f"{_PREFIX}DEEPSEEKV4_ENDPOINT")
            or os.environ.get(f"{_PREFIX}ANTHROPIC_ENDPOINT")
        )
    return os.environ.get(f"{_PREFIX}ANTHROPIC_ENDPOINT")


def _get_anthropic_api_key() -> str | None:
    if _use_deepseekv4_anthropic_overrides():
        return (
            os.environ.get(f"{_PREFIX}DEEPSEEKV4_API_KEY")
            or os.environ.get(f"{_PREFIX}ANTHROPIC_API_KEY")
        )
    return os.environ.get(f"{_PREFIX}ANTHROPIC_API_KEY")


def _get_anthropic_client() -> Any:
    global _anthropic_client
    if _anthropic_client is None:
        import anthropic
        kwargs: dict[str, Any] = {}
        use_deepseekv4_overrides = _use_deepseekv4_anthropic_overrides()
        endpoint = _get_anthropic_endpoint()
        if endpoint:
            kwargs["base_url"] = endpoint
        api_key = _get_anthropic_api_key()
        if api_key:
            if endpoint and not use_deepseekv4_overrides:
                # Custom endpoint: pass as auth_token (Bearer), clear api_key
                kwargs["auth_token"] = api_key
                kwargs["api_key"] = ""
            else:
                kwargs["api_key"] = api_key
        timeout = int(os.environ.get(f"{_PREFIX}LLM_TIMEOUT", "600"))
        kwargs["timeout"] = timeout
        kwargs["max_retries"] = int(os.environ.get(f"{_PREFIX}LLM_MAX_RETRIES", "5"))
        # The Anthropic SDK falls back to ANTHROPIC_AUTH_TOKEN /
        # ANTHROPIC_API_KEY / ANTHROPIC_BASE_URL from the ambient shell when
        # constructor args are omitted. Semia-Audit should resolve credentials
        # only from its own SEMIA_AUDIT_* settings.
        with _without_env_vars("ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL"):
            _anthropic_client = anthropic.Anthropic(**kwargs)
    return _anthropic_client


def _get_anthropic_model() -> str:
    return _require_env(f"{_PREFIX}ANTHROPIC_MODEL")


def _is_thinking_enabled() -> bool:
    explicit = os.environ.get(f"{_PREFIX}LLM_THINKING_ENABLED")
    if explicit is not None:
        return explicit.lower() in ("true", "1", "yes")
    return False


def _get_thinking_budget() -> int:
    return int(os.environ.get(f"{_PREFIX}LLM_THINKING_BUDGET", str(_DEFAULT_THINKING_BUDGET)))


def _mask_secret_suffix(value: str | None) -> str:
    if not value:
        return "empty"
    if len(value) <= 4:
        return "*" * len(value)
    return f"...{value[-4:]}"


@contextmanager
def _without_env_vars(*names: str):
    removed: dict[str, str] = {}
    try:
        for name in names:
            if name in os.environ:
                removed[name] = os.environ.pop(name)
        yield
    finally:
        for name, value in removed.items():
            os.environ[name] = value


def _chat_anthropic(
    messages: list[dict[str, Any]],
    *,
    temperature: float,
    verbose: bool,
) -> str:
    client = _get_anthropic_client()
    model = _get_anthropic_model()
    thinking_enabled = _is_thinking_enabled()
    thinking_budget = _get_thinking_budget() if thinking_enabled else 0
    endpoint = _get_anthropic_endpoint() or "https://api.anthropic.com"
    api_key_suffix = _mask_secret_suffix(_get_anthropic_api_key())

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
        print(
            "      LLM request: "
            f"provider=anthropic  model={model}  endpoint={endpoint}  api_key={api_key_suffix}  "
            f"{thinking_str}  messages=[{msg_sizes}]"
        )

    t0 = time.monotonic()
    create_kwargs: dict[str, Any] = {
        "model": model,
        "max_tokens": 16384,
        "temperature": temperature,
        "messages": api_messages,
    }
    if thinking_enabled:
        create_kwargs["thinking"] = {"type": "adaptive", "budget_tokens": thinking_budget}
    if system_text:
        create_kwargs["system"] = system_text

    text_parts: list[str] = []
    input_tokens = 0
    output_tokens = 0
    create_kwargs["stream"] = True
    with client.messages.create(**create_kwargs) as raw_stream:
        for event in raw_stream:
            etype = getattr(event, "type", None)
            if etype == "content_block_delta":
                delta = event.delta
                if getattr(delta, "type", None) == "text_delta":
                    text_parts.append(delta.text)
            elif etype == "message_start":
                msg = getattr(event, "message", None)
                if msg and hasattr(msg, "usage"):
                    input_tokens = getattr(msg.usage, "input_tokens", 0)
            elif etype == "message_delta":
                u = getattr(event, "usage", None)
                if u:
                    output_tokens = getattr(u, "output_tokens", 0)
    elapsed = time.monotonic() - t0

    content = "".join(text_parts)
    if not content:
        raise RuntimeError("LLM returned empty content")

    if verbose:
        usage_str = f"  input={input_tokens} output={output_tokens}" if input_tokens or output_tokens else ""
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
    raw = _require_env(f"{_PREFIX}OPENAI_MODEL")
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
    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        stream=True,
        stream_options={"include_usage": True},
    )
    chunks: list[str] = []
    usage: Any = None
    for chunk in stream:
        if chunk.usage:
            usage = chunk.usage
        if chunk.choices and chunk.choices[0].delta.content:
            chunks.append(chunk.choices[0].delta.content)
    elapsed = time.monotonic() - t0

    content = "".join(chunks)
    if not content:
        hint = ""
        if model.startswith("gpt-5"):
            hint = (
                " GPT-5 models often work better via the Responses API on "
                "OpenAI-compatible gateways; try "
                "SEMIA_AUDIT_LLM_PROVIDER=openai-responses."
            )
        raise RuntimeError(f"LLM returned empty content from OpenAI chat completions.{hint}")

    if verbose:
        usage_str = ""
        if usage:
            usage_str = f"  prompt={usage.prompt_tokens} completion={usage.completion_tokens} total={usage.total_tokens}"
        print(f"      LLM response: {len(content)}ch  {elapsed:.1f}s{usage_str}")

    return content


# -- Kimi (Moonshot) client ----------------------------------------------------

_kimi_client: Any = None


def _get_kimi_client() -> Any:
    global _kimi_client
    if _kimi_client is None:
        import httpx
        import openai
        kwargs: dict[str, Any] = {}
        endpoint = os.environ.get(f"{_PREFIX}KIMI_ENDPOINT", "https://api.moonshot.cn/v1")
        kwargs["base_url"] = endpoint
        api_key = _require_env(f"{_PREFIX}KIMI_API_KEY")
        kwargs["api_key"] = api_key
        timeout = int(os.environ.get(f"{_PREFIX}LLM_TIMEOUT", "600"))
        kwargs["timeout"] = httpx.Timeout(timeout, connect=30.0)
        kwargs["max_retries"] = int(os.environ.get(f"{_PREFIX}LLM_MAX_RETRIES", "5"))
        _kimi_client = openai.OpenAI(**kwargs)
    return _kimi_client


def _get_kimi_model() -> str:
    return _require_env(f"{_PREFIX}KIMI_MODEL")


def _chat_kimi(
    messages: list[dict[str, Any]],
    *,
    temperature: float,
    verbose: bool,
) -> str:
    client = _get_kimi_client()
    model = _get_kimi_model()

    msg_sizes = ", ".join(f"{m['role']}={len(m['content'])}ch" for m in messages)
    if verbose:
        print(f"      LLM request: provider=kimi  model={model}  endpoint={client.base_url}  messages=[{msg_sizes}]")

    t0 = time.monotonic()
    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        stream=True,
        stream_options={"include_usage": True},
    )
    chunks: list[str] = []
    usage: Any = None
    for chunk in stream:
        if chunk.usage:
            usage = chunk.usage
        if chunk.choices and chunk.choices[0].delta.content:
            chunks.append(chunk.choices[0].delta.content)
    elapsed = time.monotonic() - t0

    content = "".join(chunks)
    if not content:
        raise RuntimeError("LLM returned empty content")

    if verbose:
        usage_str = ""
        if usage:
            usage_str = f"  prompt={usage.prompt_tokens} completion={usage.completion_tokens} total={usage.total_tokens}"
        print(f"      LLM response: {len(content)}ch  {elapsed:.1f}s{usage_str}")

    return content


# -- OpenAI Responses API client -----------------------------------------------


def _get_openai_responses_model() -> str:
    return _get_openai_model()


def _chat_openai_responses(
    messages: list[dict[str, Any]],
    *,
    temperature: float,
    verbose: bool,
) -> str:
    client = _get_openai_client()
    model = _get_openai_responses_model()

    system_text: str | None = None
    input_messages: list[dict[str, Any]] = []
    for m in messages:
        if m["role"] == "system":
            system_text = m["content"]
        else:
            input_messages.append({"role": m["role"], "content": m["content"]})

    msg_sizes = ", ".join(f"{m['role']}={len(m['content'])}ch" for m in messages)
    if verbose:
        print(f"      LLM request: provider=openai-responses  model={model}  endpoint={client.base_url}  messages=[{msg_sizes}]")

    t0 = time.monotonic()
    kwargs: dict[str, Any] = {
        "model": model,
        "input": input_messages,
        "stream": True,
    }
    if system_text:
        kwargs["instructions"] = system_text
    if temperature > 0:
        kwargs["temperature"] = temperature

    stream = client.responses.create(**kwargs)
    text_parts: list[str] = []
    usage: Any = None
    for event in stream:
        if event.type == "response.output_text.delta":
            text_parts.append(event.delta)
        elif event.type == "response.completed":
            usage = event.response.usage
    elapsed = time.monotonic() - t0

    content = "".join(text_parts)
    if not content:
        raise RuntimeError("LLM returned empty content")

    if verbose:
        usage_str = ""
        if usage:
            usage_str = f"  input={usage.input_tokens} output={usage.output_tokens} total={usage.total_tokens}"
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

    Provider defaults to anthropic. The chosen provider's model must be set by
    the caller, typically via Makefile-injected environment variables.
    """
    provider = _get_provider()
    if provider == "anthropic":
        return _chat_anthropic(messages, temperature=temperature, verbose=verbose)
    elif provider == "openai-responses":
        return _chat_openai_responses(messages, temperature=temperature, verbose=verbose)
    elif provider == "kimi":
        return _chat_kimi(messages, temperature=temperature, verbose=verbose)
    else:
        return _chat_openai(messages, temperature=temperature, verbose=verbose)
