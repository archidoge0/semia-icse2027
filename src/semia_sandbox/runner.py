"""Parallelized skill execution engine using OpenClaw sandbox.

Uses asyncio.Semaphore to limit concurrent sandbox sessions and
routes all execution through the OpenClaw Gateway.
"""

from __future__ import annotations

import asyncio
import sys
import time
from typing import Any, Callable

from .client import OpenClawSandboxClient
from .types import SkillResult, SkillSpec


class SandboxRunner:
    """Run multiple skills in the OpenClaw sandbox with bounded concurrency."""

    def __init__(
        self,
        *,
        concurrency: int = 4,
        gateway_ws_url: str | None = None,
        api_key: str | None = None,
        system_prompt: str = "",
        timeout: int = 300,
        verbose: bool = False,
    ) -> None:
        self._concurrency = concurrency
        self._gateway_ws_url = gateway_ws_url
        self._api_key = api_key
        self._system_prompt = system_prompt
        self._timeout = timeout
        self._verbose = verbose

    async def run_batch(
        self,
        skills: list[SkillSpec],
        *,
        extra_instructions: str = "",
        on_result: Callable[[SkillResult], Any] | None = None,
    ) -> list[SkillResult]:
        """Run all skills in parallel (bounded by concurrency) and return results.

        Args:
            skills: List of skill specs to test.
            extra_instructions: Additional instructions appended to each task.
            on_result: Optional callback invoked with each result as it completes.

        Returns:
            List of SkillResult in the same order as input skills.
        """
        sem = asyncio.Semaphore(self._concurrency)
        results: list[SkillResult | None] = [None] * len(skills)

        client_kwargs: dict[str, Any] = {
            "timeout": self._timeout,
        }
        if self._gateway_ws_url:
            client_kwargs["gateway_ws_url"] = self._gateway_ws_url
        if self._api_key:
            client_kwargs["api_key"] = self._api_key
        if self._system_prompt:
            client_kwargs["system_prompt"] = self._system_prompt

        async with OpenClawSandboxClient(**client_kwargs) as client:

            async def _run_one(idx: int, spec: SkillSpec) -> None:
                async with sem:
                    if self._verbose:
                        print(
                            f"  [sandbox] {spec.skill_id} starting...",
                            flush=True,
                        )
                    result = await client.run_skill(
                        spec,
                        extra_instructions=extra_instructions,
                    )
                    results[idx] = result
                    if self._verbose:
                        status = "OK" if result.success else f"ERR: {result.error}"
                        print(
                            f"  [sandbox] {spec.skill_id} -> {status} "
                            f"({result.duration_ms}ms)",
                            flush=True,
                        )
                    if on_result:
                        on_result(result)

            tasks = [
                asyncio.create_task(_run_one(i, spec))
                for i, spec in enumerate(skills)
            ]
            await asyncio.gather(*tasks, return_exceptions=True)

        # Replace any None slots (should not happen, but be safe)
        final: list[SkillResult] = []
        for i, r in enumerate(results):
            if r is None:
                final.append(SkillResult(
                    skill_id=skills[i].skill_id,
                    success=False,
                    error="Task did not complete",
                ))
            else:
                final.append(r)
        return final

    def run_batch_sync(
        self,
        skills: list[SkillSpec],
        **kwargs: Any,
    ) -> list[SkillResult]:
        """Synchronous wrapper around run_batch for non-async callers."""
        return asyncio.run(self.run_batch(skills, **kwargs))
