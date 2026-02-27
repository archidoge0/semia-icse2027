"""Validate and setup OpenClaw sandbox configuration.

Ensures the OpenClaw Gateway is configured with sandbox mode enabled
before any skill invocation. All skill execution must go through the
Gateway -- this module enforces that constraint.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

OPENCLAW_CONFIG_PATH = Path.home() / ".openclaw" / "openclaw.json"

REQUIRED_SANDBOX_MODE = "all"
DEFAULT_SCOPE = "session"
DEFAULT_WORKSPACE_ACCESS = "rw"


class SandboxNotConfiguredError(RuntimeError):
    """Raised when OpenClaw sandbox is not properly configured."""


def get_openclaw_config(path: Path | None = None) -> dict[str, Any]:
    """Read and return parsed ~/.openclaw/openclaw.json."""
    cfg_path = path or OPENCLAW_CONFIG_PATH
    if not cfg_path.exists():
        raise SandboxNotConfiguredError(
            f"OpenClaw config not found at {cfg_path}. "
            "Run 'openclaw setup' first, then call setup_sandbox()."
        )
    return json.loads(cfg_path.read_text(encoding="utf-8"))


def _get_sandbox_section(config: dict[str, Any]) -> dict[str, Any]:
    return (
        config.get("agents", {})
        .get("defaults", {})
        .get("sandbox", {})
    )


def validate_sandbox_config(path: Path | None = None) -> dict[str, Any]:
    """Assert OpenClaw sandbox is configured with mode="all".

    Returns the full config dict on success.
    Raises SandboxNotConfiguredError with remediation steps on failure.
    """
    config = get_openclaw_config(path)
    sandbox = _get_sandbox_section(config)
    mode = sandbox.get("mode", "off")

    if mode != REQUIRED_SANDBOX_MODE:
        raise SandboxNotConfiguredError(
            f"OpenClaw sandbox mode is '{mode}', must be '{REQUIRED_SANDBOX_MODE}'.\n"
            "Fix with:\n"
            f"  openclaw config set agents.defaults.sandbox.mode \"{REQUIRED_SANDBOX_MODE}\"\n"
            f"  openclaw config set agents.defaults.sandbox.scope \"{DEFAULT_SCOPE}\"\n"
            f"  openclaw config set agents.defaults.sandbox.workspaceAccess \"{DEFAULT_WORKSPACE_ACCESS}\"\n"
            "Then build the Docker image:\n"
            "  scripts/sandbox-setup.sh\n"
            "Or call semia_sandbox.config.setup_sandbox() to do both."
        )

    return config


def _run_openclaw_config_set(key: str, value: str) -> None:
    """Set a single OpenClaw config key via the CLI."""
    cmd = ["openclaw", "config", "set", key, value]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
    if result.returncode != 0:
        print(
            f"Warning: 'openclaw config set {key} {value}' failed: "
            f"{result.stderr.strip()}",
            file=sys.stderr,
        )


def setup_sandbox(
    *,
    mode: str = REQUIRED_SANDBOX_MODE,
    scope: str = DEFAULT_SCOPE,
    workspace_access: str = DEFAULT_WORKSPACE_ACCESS,
    build_image: bool = True,
) -> None:
    """Configure OpenClaw for sandboxed execution and optionally build the Docker image.

    Idempotent: safe to call multiple times.
    """
    _run_openclaw_config_set("agents.defaults.sandbox.mode", mode)
    _run_openclaw_config_set("agents.defaults.sandbox.scope", scope)
    _run_openclaw_config_set("agents.defaults.sandbox.workspaceAccess", workspace_access)

    if build_image:
        script = _find_sandbox_setup_script()
        if script:
            print(f"Building sandbox Docker image via {script} ...", flush=True)
            result = subprocess.run(
                [str(script)],
                capture_output=True,
                text=True,
                timeout=300,
            )
            if result.returncode != 0:
                print(
                    f"Warning: sandbox-setup.sh failed:\n{result.stderr.strip()}",
                    file=sys.stderr,
                )
            else:
                print("Sandbox Docker image built.", flush=True)
        else:
            print(
                "Warning: scripts/sandbox-setup.sh not found. "
                "Build the sandbox image manually or install OpenClaw.",
                file=sys.stderr,
            )

    validate_sandbox_config()
    print("OpenClaw sandbox configuration validated.", flush=True)


def _find_sandbox_setup_script() -> Path | None:
    """Locate OpenClaw's sandbox-setup.sh."""
    candidates = [
        Path.home() / ".openclaw" / "scripts" / "sandbox-setup.sh",
        Path("/usr/local/lib/node_modules/openclaw/scripts/sandbox-setup.sh"),
    ]
    # Also try npm global prefix
    try:
        result = subprocess.run(
            ["npm", "prefix", "-g"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if result.returncode == 0:
            npm_global = Path(result.stdout.strip()) / "lib" / "node_modules" / "openclaw" / "scripts" / "sandbox-setup.sh"
            candidates.append(npm_global)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

    for p in candidates:
        if p.exists() and p.is_file():
            return p
    return None


def get_gateway_url(config: dict[str, Any] | None = None) -> str:
    """Derive the Gateway WebSocket URL from config."""
    if config is None:
        config = get_openclaw_config()
    gw = config.get("gateway", {})
    port = gw.get("port", 18789)
    bind = gw.get("bind", "loopback")
    host = "127.0.0.1" if bind == "loopback" else "0.0.0.0"
    return f"ws://{host}:{port}/gateway"


def get_gateway_token(config: dict[str, Any] | None = None) -> str | None:
    """Read the Gateway auth token from config."""
    if config is None:
        config = get_openclaw_config()
    auth = config.get("gateway", {}).get("auth", {})
    if auth.get("mode") == "token":
        return auth.get("token")
    return None
