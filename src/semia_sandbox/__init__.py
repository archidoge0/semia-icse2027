"""semia_sandbox: OpenClaw native sandbox wrapper for parallelized skill invocation.

All skill execution is routed through the OpenClaw Gateway, which enforces
Docker-based sandbox isolation. This module never calls LLMs directly.

Quick start::

    from semia_sandbox import SandboxRunner, SkillSpec, validate_sandbox_config

    validate_sandbox_config()  # raises if sandbox not enabled

    runner = SandboxRunner(concurrency=4, verbose=True)
    results = runner.run_batch_sync([
        SkillSpec(skill_id="owner/slug", skill_md_content="..."),
    ])
"""

from .config import (
    SandboxNotConfiguredError,
    get_gateway_token,
    get_gateway_url,
    get_openclaw_config,
    setup_sandbox,
    validate_sandbox_config,
)
from .client import OpenClawSandboxClient
from .runner import SandboxRunner
from .types import SandboxConfig, SkillResult, SkillSpec

__all__ = [
    "OpenClawSandboxClient",
    "SandboxConfig",
    "SandboxNotConfiguredError",
    "SandboxRunner",
    "SkillResult",
    "SkillSpec",
    "get_gateway_token",
    "get_gateway_url",
    "get_openclaw_config",
    "setup_sandbox",
    "validate_sandbox_config",
]
