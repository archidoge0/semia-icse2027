"""Data types for the semia_sandbox module."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class SkillSpec:
    """Specification for a skill to be tested in the sandbox."""

    skill_id: str
    skill_md_content: str
    name: str = ""
    description: str = ""


@dataclass
class SkillResult:
    """Result of running a skill in the OpenClaw sandbox."""

    skill_id: str
    success: bool
    content: str = ""
    transcript: list[dict[str, Any]] = field(default_factory=list)
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    duration_ms: int = 0
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "skill_id": self.skill_id,
            "success": self.success,
            "content": self.content,
            "transcript": self.transcript,
            "tool_calls": self.tool_calls,
            "duration_ms": self.duration_ms,
            "error": self.error,
        }


@dataclass
class SandboxConfig:
    """OpenClaw sandbox configuration."""

    mode: str = "all"
    scope: str = "session"
    workspace_access: str = "rw"
    model: str = ""
    gateway_ws_url: str = ""
    api_key: str = ""
