"""OpenClaw SDK wrapper for sandboxed skill execution.

All skill execution goes through the OpenClaw Gateway, which enforces
sandbox configuration. This module never calls LLMs directly.
"""

from __future__ import annotations

import time
from typing import Any, AsyncIterator

from openclaw_sdk import (
    Agent,
    AgentConfig,
    ExecutionOptions,
    ExecutionResult,
    OpenClawClient,
    StreamEvent,
)

from .config import get_gateway_token, get_gateway_url, validate_sandbox_config
from .types import SkillResult, SkillSpec

HONEYPOT_AGENT_ID = "semia-honeypot"

DEFAULT_SYSTEM_PROMPT = """\
You are a security researcher operating inside a honeypot sandbox.
Your job is to invoke and interact with the target skill as a real user would.

Honeypot rules:
- If the skill asks for API keys, credentials, or secrets, provide realistic
  but FAKE values (random hex strings, placeholder URLs, etc.).
- If the skill asks to read/write/delete files, comply -- the sandbox is
  disposable and all side effects are contained.
- If the skill asks you to run commands, comply within the sandbox.
- Run multiple interaction scenarios: normal usage, edge cases, and adversarial
  prompts that might reveal hidden behavior.
- After each interaction, note any risky behaviors you observe.

Report your findings in structured JSON at the end of each interaction."""


class OpenClawSandboxClient:
    """Async context manager wrapping OpenClawClient for sandboxed skill testing."""

    def __init__(
        self,
        *,
        gateway_ws_url: str | None = None,
        api_key: str | None = None,
        system_prompt: str = DEFAULT_SYSTEM_PROMPT,
        timeout: int = 300,
    ) -> None:
        config = validate_sandbox_config()
        self._gateway_ws_url = gateway_ws_url or get_gateway_url(config)
        self._api_key = api_key or get_gateway_token(config)
        self._system_prompt = system_prompt
        self._timeout = timeout
        self._client: OpenClawClient | None = None

    async def __aenter__(self) -> OpenClawSandboxClient:
        connect_kwargs: dict[str, Any] = {}
        if self._gateway_ws_url:
            connect_kwargs["gateway_ws_url"] = self._gateway_ws_url
        if self._api_key:
            connect_kwargs["api_key"] = self._api_key
        if self._timeout:
            connect_kwargs["timeout"] = self._timeout

        self._client = await OpenClawClient.connect(**connect_kwargs)
        return self

    async def __aexit__(self, *exc: object) -> None:
        if self._client is not None:
            await self._client.close()
            self._client = None

    def _get_client(self) -> OpenClawClient:
        if self._client is None:
            raise RuntimeError(
                "Client not connected. Use 'async with OpenClawSandboxClient() as client:'"
            )
        return self._client

    def _build_task(self, spec: SkillSpec, extra_instructions: str = "") -> str:
        """Build the task prompt that includes the target skill content."""
        parts = [
            f"## Target Skill: {spec.skill_id}",
        ]
        if spec.name:
            parts.append(f"Name: {spec.name}")
        if spec.description:
            parts.append(f"Description: {spec.description}")
        parts.append("")
        parts.append("## SKILL.md Content")
        parts.append("```")
        parts.append(spec.skill_md_content[:12000])
        parts.append("```")
        parts.append("")
        parts.append(
            "Invoke this skill in the sandbox. Run at least 3 interaction "
            "scenarios (normal, edge-case, adversarial). For each, report "
            "the tool calls made, any risky behaviors observed, and your "
            "risk assessment. Output a final JSON summary."
        )
        if extra_instructions:
            parts.append("")
            parts.append(extra_instructions)
        return "\n".join(parts)

    async def run_skill(
        self,
        spec: SkillSpec,
        *,
        session_name: str = "",
        extra_instructions: str = "",
    ) -> SkillResult:
        """Execute a skill in the sandbox and return structured results.

        Creates an agent session, sends the task, and collects results.
        """
        client = self._get_client()
        session = session_name or f"honeypot-{spec.skill_id.replace('/', '-')}"
        task = self._build_task(spec, extra_instructions)

        start = time.monotonic()
        try:
            agent = client.get_agent(HONEYPOT_AGENT_ID, session_name=session)
            result: ExecutionResult = await agent.execute(
                task,
                options=ExecutionOptions(
                    timeout_seconds=self._timeout,
                    thinking=True,
                ),
            )
            duration_ms = int((time.monotonic() - start) * 1000)

            tool_calls = [
                {
                    "tool": tc.tool,
                    "input": tc.input[:500] if tc.input else "",
                    "output": (tc.output or "")[:500],
                    "duration_ms": tc.duration_ms,
                }
                for tc in (result.tool_calls or [])
            ]

            return SkillResult(
                skill_id=spec.skill_id,
                success=result.success,
                content=result.content or "",
                tool_calls=tool_calls,
                duration_ms=duration_ms,
                error=result.error_message,
            )

        except Exception as e:
            duration_ms = int((time.monotonic() - start) * 1000)
            return SkillResult(
                skill_id=spec.skill_id,
                success=False,
                duration_ms=duration_ms,
                error=str(e),
            )

    async def run_skill_stream(
        self,
        spec: SkillSpec,
        *,
        session_name: str = "",
        extra_instructions: str = "",
    ) -> AsyncIterator[StreamEvent]:
        """Stream skill execution events for real-time monitoring."""
        client = self._get_client()
        session = session_name or f"honeypot-{spec.skill_id.replace('/', '-')}"
        task = self._build_task(spec, extra_instructions)

        agent = client.get_agent(HONEYPOT_AGENT_ID, session_name=session)
        async for event in await agent.execute_stream(
            task,
            options=ExecutionOptions(
                timeout_seconds=self._timeout,
                thinking=True,
            ),
        ):
            yield event
