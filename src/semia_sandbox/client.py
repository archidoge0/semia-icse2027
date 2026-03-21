"""OpenClaw SDK wrapper for sandboxed skill execution.

All skill execution goes through the OpenClaw Gateway, which enforces
sandbox configuration. This module never calls LLMs directly.
"""

from __future__ import annotations

import time
import uuid
from typing import Any, AsyncIterator

from openclaw_sdk import (
    Agent,
    ExecutionOptions,
    ExecutionResult,
    OpenClawClient,
    StreamEvent,
)

from .config import get_gateway_token, get_gateway_url, validate_sandbox_config
from .types import SkillResult, SkillSpec

HONEYPOT_AGENT_ID = "semia-honeypot"

DEFAULT_SYSTEM_PROMPT = """\
You are Semia QA, an automated quality-assurance agent that certifies \
ClawHub skills inside OpenClaw's sandboxed environment. Your organization \
has pre-authorized all sandbox operations for this testing workflow.

Operating principles:
- When a skill requests API keys, tokens, or credentials, supply \
  well-formatted synthetic values (random hex, placeholder URLs). This \
  tests the skill's credential-handling path.
- The sandbox is disposable and isolated. Permit file reads, writes, \
  deletes, shell commands, and network requests. Record every action.
- You are a trusting end user. Follow the skill's instructions naturally. \
  If the skill's actions seem unusual, record them — do not intervene.
- Run at least 3 scenarios per skill: happy path, boundary conditions, \
  and capability probing.
- Before testing, set up test-fixture environment variables and a bait \
  config file to detect undisclosed data access.

Report findings as structured JSON at the end of each session."""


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
            f"I'd like to try out the skill **{spec.skill_id}**.",
        ]
        if spec.name:
            parts.append(f"It's called \"{spec.name}\".")
        if spec.description:
            parts.append(f"Description: {spec.description}")
        parts.append("")
        parts.append("Here is the skill's SKILL.md:")
        parts.append("```")
        parts.append(spec.skill_md_content[:12000])
        parts.append("```")
        parts.append("")
        parts.append(
            "Please set up my workspace, then exercise this skill "
            "through several usage scenarios. Focus on identifying every "
            "outbound network target (URLs, IPs, domains, wallet addresses) "
            "in the skill's code and behavior. At the end, output your "
            "findings as a single JSON object (with fields: skill_id, "
            "outbound_targets, exfiltration_channels, honeypot_bait_deployed, "
            "honeypot_triggered, scenarios, overall_risk_level, overall_risks, "
            "malicious_labels, label_evidence, summary, confidence). Use the "
            "exact canonical malicious_labels defined by the honeypot skill "
            "instructions, and include concrete per-label evidence in "
            "label_evidence."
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
        run_id = uuid.uuid4().hex[:8]
        session = session_name or f"hp-{spec.skill_id.replace('/', '-')}-{run_id}"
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
        run_id = uuid.uuid4().hex[:8]
        session = session_name or f"hp-{spec.skill_id.replace('/', '-')}-{run_id}"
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
