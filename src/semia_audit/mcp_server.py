"""Thin MCP wrapper around the existing ``semia-audit`` CLI.

The server exposes a single tool for running the current 3-stage pipeline on
one skill. It shells out to the existing CLI instead of reimplementing the
pipeline logic, so the MCP layer stays outside the CLI as a transport wrapper.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any, BinaryIO

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PROTOCOL_VERSION = "2024-11-05"
SERVER_NAME = "semia-audit"
TOOL_NAME = "run_skill_stages"

TOOL_SCHEMA = {
    "type": "object",
    "properties": {
        "skill_id": {
            "type": "string",
            "description": "Skill identifier in owner/slug format.",
        },
        "stage2_iterations": {
            "type": "integer",
            "minimum": 1,
            "default": 1,
            "description": "Stage 2 iteration budget. Defaults to 1 for speed.",
        },
        "clean_first": {
            "type": "boolean",
            "default": True,
            "description": "Clean existing stage outputs before running.",
        },
        "verbose": {
            "type": "boolean",
            "default": True,
            "description": "Run the wrapped CLI with -v for richer logs.",
        },
    },
    "required": ["skill_id"],
    "additionalProperties": False,
}

TOOLS = [
    {
        "name": TOOL_NAME,
        "description": (
            "Run semia-audit stages 1-3 for a single skill by wrapping the "
            "existing CLI. Defaults to stage2_iterations=1 for speed."
        ),
        "inputSchema": TOOL_SCHEMA,
    }
]


class JsonRpcError(Exception):
    """Structured JSON-RPC error."""

    def __init__(self, code: int, message: str, data: Any | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.data = data


def _server_version() -> str:
    try:
        return version("semia-audit")
    except PackageNotFoundError:
        return "0.1.0"


def _read_message(stream: BinaryIO) -> tuple[dict[str, Any], str] | None:
    """Read either Content-Length framed JSON-RPC or newline-delimited JSON."""
    first_line = stream.readline()
    if first_line == b"":
        return None

    if first_line.lower().startswith(b"content-length:"):
        headers = [first_line]
        while True:
            line = stream.readline()
            if line == b"":
                return None
            headers.append(line)
            if line in (b"\n", b"\r\n"):
                break

        content_length = 0
        for header in headers:
            name, _, value = header.partition(b":")
            if name.lower() == b"content-length":
                content_length = int(value.strip().decode("ascii"))
                break
        if content_length <= 0:
            raise JsonRpcError(-32700, "Invalid Content-Length header")

        body = stream.read(content_length)
        if not body:
            return None
        return json.loads(body.decode("utf-8")), "content-length"

    stripped = first_line.strip()
    if not stripped:
        return _read_message(stream)
    return json.loads(stripped.decode("utf-8")), "line"


def _write_message(payload: dict[str, Any], transport: str) -> None:
    raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    if transport == "content-length":
        sys.stdout.buffer.write(
            f"Content-Length: {len(raw)}\r\n\r\n".encode("ascii") + raw
        )
    else:
        sys.stdout.buffer.write(raw + b"\n")
    sys.stdout.buffer.flush()


def _respond(result: Any, *, msg_id: Any, transport: str) -> None:
    _write_message({"jsonrpc": "2.0", "id": msg_id, "result": result}, transport)


def _respond_error(
    *,
    msg_id: Any,
    transport: str,
    code: int,
    message: str,
    data: Any | None = None,
) -> None:
    error: dict[str, Any] = {"code": code, "message": message}
    if data is not None:
        error["data"] = data
    _write_message({"jsonrpc": "2.0", "id": msg_id, "error": error}, transport)


def _artifact_paths(skill_id: str) -> dict[str, str]:
    owner, slug = skill_id.split("/", 1)
    run_id = f"{owner}__{slug}"
    skill_dir = REPO_ROOT / "output" / "stages" / run_id / run_id
    return {
        "run_dir": str(skill_dir.parent),
        "skill_dir": str(skill_dir),
        "stage1_markdown": str(skill_dir / "stage1_SKILLS_INLINED.md"),
        "stage1_metadata": str(skill_dir / "stage1_metadata.json"),
        "stage1_semantic_units": str(skill_dir / "stage1_semantic_units.json"),
        "stage2_facts": str(skill_dir / "stage2_skill_facts.dl"),
        "stage2_metadata": str(skill_dir / "stage2_metadata.json"),
        "stage3_labels": str(skill_dir / "stage3_labels.csv"),
    }


def _tail_text(text: str, *, limit: int = 12000) -> str:
    if len(text) <= limit:
        return text
    return f"...[truncated, showing last {limit} chars]...\n{text[-limit:]}"


def _load_json(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _validate_skill_id(skill_id: str) -> None:
    owner, sep, slug = skill_id.partition("/")
    if not owner or not sep or not slug:
        raise JsonRpcError(
            -32602,
            "skill_id must be in owner/slug format",
            {"skill_id": skill_id},
        )


def _run_cli(args: list[str], env: dict[str, str]) -> subprocess.CompletedProcess[str]:
    cli_bin = shutil.which("semia-audit", path=env.get("PATH"))
    command = (
        [cli_bin, *args]
        if cli_bin
        else [
            sys.executable,
            "-c",
            "from semia_audit.cli import main; main()",
            *args,
        ]
    )
    return subprocess.run(
        command,
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def _cli_display_command(args: list[str], env: dict[str, str]) -> list[str]:
    cli_bin = shutil.which("semia-audit", path=env.get("PATH"))
    if cli_bin:
        return [cli_bin, *args]
    return [
        sys.executable,
        "-c",
        "from semia_audit.cli import main; main()",
        *args,
    ]


def _manifest_summary(skill_id: str) -> dict[str, Any]:
    owner, slug = skill_id.split("/", 1)
    run_id = f"{owner}__{slug}"
    run_dir = REPO_ROOT / "output" / "stages" / run_id
    manifests: dict[str, Any] = {}

    for stage in (1, 2, 3):
        path = run_dir / f"stage{stage}_manifest.json"
        manifests[f"stage{stage}"] = _load_json(path)

    return manifests


def _run_skill_stages(arguments: dict[str, Any]) -> dict[str, Any]:
    skill_id = str(arguments.get("skill_id", "")).strip()
    _validate_skill_id(skill_id)

    try:
        stage2_iterations = int(arguments.get("stage2_iterations", 1))
    except (TypeError, ValueError) as err:
        raise JsonRpcError(
            -32602,
            "stage2_iterations must be an integer",
            {"stage2_iterations": arguments.get("stage2_iterations")},
        ) from err
    if stage2_iterations < 1:
        raise JsonRpcError(
            -32602,
            "stage2_iterations must be >= 1",
            {"stage2_iterations": stage2_iterations},
        )

    clean_first = bool(arguments.get("clean_first", True))
    verbose = bool(arguments.get("verbose", True))

    env = os.environ.copy()
    env["SEMIA_AUDIT_STAGE2_N_ITERATIONS"] = str(stage2_iterations)

    clean_stdout = ""
    clean_stderr = ""
    if clean_first:
        clean_args = ["clean", "--stage", "all", "--skill", skill_id]
        if verbose:
            clean_args.append("-v")
        clean_proc = _run_cli(clean_args, env)
        clean_stdout = clean_proc.stdout
        clean_stderr = clean_proc.stderr
        if clean_proc.returncode != 0:
            return {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(
                            {
                                "ok": False,
                                "skill_id": skill_id,
                                "step": "clean",
                                "returncode": clean_proc.returncode,
                                "stdout": _tail_text(clean_proc.stdout),
                                "stderr": _tail_text(clean_proc.stderr),
                            },
                            ensure_ascii=False,
                            indent=2,
                        )
                    }
                ],
                "isError": True,
            }

    run_args = ["run", "--stage", "all", "--skill", skill_id]
    if verbose:
        run_args.append("-v")
    run_proc = _run_cli(run_args, env)

    artifacts = _artifact_paths(skill_id)
    skill_dir = Path(artifacts["skill_dir"])
    stage2_metadata = _load_json(skill_dir / "stage2_metadata.json")
    stage3_labels_path = skill_dir / "stage3_labels.csv"
    stage3_label_count = None
    if stage3_labels_path.exists():
        lines = stage3_labels_path.read_text(encoding="utf-8").splitlines()
        stage3_label_count = max(0, len(lines) - 1)

    result = {
        "skill_id": skill_id,
        "stage2_iterations_requested": stage2_iterations,
        "clean_first": clean_first,
        "command": _cli_display_command(run_args, env),
        "returncode": run_proc.returncode,
        "artifacts": {
            name: path for name, path in artifacts.items() if Path(path).exists()
        },
        "manifests": _manifest_summary(skill_id),
        "stage2_metadata": None
        if stage2_metadata is None
        else {
            "n_iterations": stage2_metadata.get("n_iterations"),
            "selected_iteration": stage2_metadata.get("selected_iteration"),
            "stop_reason": stage2_metadata.get("stop_reason"),
            "completed": stage2_metadata.get("completed"),
        },
        "stage3_label_count": stage3_label_count,
        "stdout": _tail_text(run_proc.stdout),
        "stderr": _tail_text(run_proc.stderr),
    }

    manifests = result["manifests"]
    all_stage_manifests_present = all(manifests.get(f"stage{stage}") for stage in (1, 2, 3))
    any_failed = any(
        isinstance(manifests.get(f"stage{stage}"), dict)
        and manifests[f"stage{stage}"].get("skills_failed", 0) > 0
        for stage in (1, 2, 3)
    )
    result["ok"] = (
        all_stage_manifests_present
        and not any_failed
        and stage3_labels_path.exists()
    )

    if clean_first and (clean_stdout or clean_stderr):
        result["clean"] = {
            "stdout": _tail_text(clean_stdout),
            "stderr": _tail_text(clean_stderr),
        }

    return {
        "content": [
            {
                "type": "text",
                "text": json.dumps(result, ensure_ascii=False, indent=2),
            }
        ],
        "isError": not result["ok"],
    }


def _handle_tools_call(params: dict[str, Any]) -> dict[str, Any]:
    name = params.get("name")
    arguments = params.get("arguments", {})
    if name != TOOL_NAME:
        raise JsonRpcError(-32601, f"Unknown tool: {name}")
    if not isinstance(arguments, dict):
        raise JsonRpcError(-32602, "Tool arguments must be an object")
    return _run_skill_stages(arguments)


def _handle_request(message: dict[str, Any]) -> Any | None:
    method = message.get("method")
    params = message.get("params", {})

    if method == "initialize":
        requested_protocol = params.get("protocolVersion") or DEFAULT_PROTOCOL_VERSION
        return {
            "protocolVersion": requested_protocol,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {
                "name": SERVER_NAME,
                "version": _server_version(),
            },
        }

    if method in {"notifications/initialized", "initialized"}:
        return None

    if method == "ping":
        return {}

    if method == "tools/list":
        return {"tools": TOOLS}

    if method == "tools/call":
        return _handle_tools_call(params)

    raise JsonRpcError(-32601, f"Unknown method: {method}")


def main() -> None:
    while True:
        try:
            incoming = _read_message(sys.stdin.buffer)
            if incoming is None:
                return
            message, transport = incoming
        except JsonRpcError as err:
            _respond_error(
                msg_id=None,
                transport="line",
                code=err.code,
                message=err.message,
                data=err.data,
            )
            continue
        except json.JSONDecodeError as err:
            _respond_error(
                msg_id=None,
                transport="line",
                code=-32700,
                message=f"Invalid JSON: {err.msg}",
            )
            continue

        msg_id = message.get("id")
        if msg_id is None:
            try:
                _handle_request(message)
            except JsonRpcError:
                pass
            continue

        try:
            result = _handle_request(message)
            if result is not None:
                _respond(result, msg_id=msg_id, transport=transport)
        except JsonRpcError as err:
            _respond_error(
                msg_id=msg_id,
                transport=transport,
                code=err.code,
                message=err.message,
                data=err.data,
            )
        except Exception as err:  # pragma: no cover - defensive fallback
            _respond_error(
                msg_id=msg_id,
                transport=transport,
                code=-32603,
                message=str(err) or "Internal error",
            )


if __name__ == "__main__":
    main()
