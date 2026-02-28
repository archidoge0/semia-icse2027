"""Honeypot benchmark orchestrator.

Iterates all skills, runs each through the OpenClaw sandbox honeypot,
and writes raw interaction records:
  - output/benchmark_sandbox.csv
  - output/sandbox-logs/{skill_id}.json
"""

from __future__ import annotations

import csv
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

from semia_sandbox import SandboxRunner, SkillResult, SkillSpec, validate_sandbox_config

from .labels import (
    BENCHMARK_SANDBOX_COLUMNS,
    extract_exfiltration_channels,
    extract_outbound_targets,
    extract_risk_level,
    extract_risks_from_content,
    extract_summary,
)

_REPO_ROOT = Path(__file__).resolve().parents[3]

HONEYPOT_SKILL_MD = Path(__file__).resolve().parent / "SKILL.md"


def _skills_root() -> Path:
    return _REPO_ROOT / "resources" / "skills" / "skills"


def _benchmark_root_path() -> Path:
    return _REPO_ROOT / "output" / "benchmark_root.csv"


def _output_csv_path() -> Path:
    return _REPO_ROOT / "output" / "benchmark_sandbox.csv"


def _log_dir() -> Path:
    return _REPO_ROOT / "output" / "sandbox-logs"


def get_skill_list(*, limit: int | None = None) -> list[tuple[str, str, str]]:
    """Return (skill_id, name, description) from benchmark_root.csv or filesystem."""
    root_path = _benchmark_root_path()
    if root_path.exists():
        with open(root_path, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if rows:
            out = []
            for r in rows:
                sid = (r.get("skill_id") or "").strip()
                if sid:
                    out.append((sid, r.get("name", ""), r.get("description", "")))
            if limit and limit > 0:
                out = out[:limit]
            return out

    skills_root = _skills_root()
    if not skills_root.exists():
        return []
    out = []
    for owner_dir in sorted(skills_root.iterdir()):
        if not owner_dir.is_dir():
            continue
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            out.append((f"{owner_dir.name}/{slug_dir.name}", "", ""))
            if limit and limit > 0 and len(out) >= limit:
                return out
    return out


def read_skill_md(skill_id: str) -> str | None:
    """Read SKILL.md for a skill from resources/skills/."""
    parts = skill_id.split("/", 1)
    if len(parts) != 2:
        return None
    owner, slug = parts
    path = _skills_root() / owner / slug / "SKILL.md"
    if path.exists():
        return path.read_text(encoding="utf-8")
    return None


def _read_honeypot_instructions() -> str:
    """Read the honeypot SKILL.md to include as extra instructions."""
    if HONEYPOT_SKILL_MD.exists():
        return HONEYPOT_SKILL_MD.read_text(encoding="utf-8")
    return ""


def _result_to_row(
    skill_id: str,
    result: SkillResult,
) -> tuple[dict[str, str], dict[str, Any]]:
    """Convert a SkillResult to a CSV row dict and detailed log payload."""
    raw_risks = extract_risks_from_content(result.content)
    summary = extract_summary(result.content)
    risk_level = extract_risk_level(result.content)

    iteration_times = str(len(result.tool_calls)) if result.tool_calls else "1"
    outbound_targets = extract_outbound_targets(result.content)
    exfiltration_channels = extract_exfiltration_channels(result.content)

    def _fmt_targets(targets: list) -> str:
        parts = []
        for t in targets:
            if isinstance(t, dict):
                addr = t.get("url_or_address", "")
                verdict = t.get("verdict", "")
                svc = t.get("service_name", "")
                parts.append(f"{addr} [{verdict}|{svc}]")
            else:
                parts.append(str(t))
        return "; ".join(parts)

    row = {
        "skill_id": skill_id,
        "iteration_times": iteration_times,
        "sandbox_info": f"openclaw-sandbox;risk={risk_level}",
        "key_behaviors": summary[:500] if summary else "",
        "raw_risks": ";".join(raw_risks) if raw_risks else "",
        "outbound_targets": _fmt_targets(outbound_targets),
        "exfiltration_channels": _fmt_targets(exfiltration_channels),
    }

    log = {
        "skill_id": skill_id,
        "success": result.success,
        "risk_level": risk_level,
        "outbound_targets": outbound_targets,
        "exfiltration_channels": exfiltration_channels,
        "raw_risks": raw_risks,
        "summary": summary,
        "tool_calls": result.tool_calls,
        "content": result.content,
        "duration_ms": result.duration_ms,
        "error": result.error,
    }

    return row, log


def _write_log(log_dir: Path, skill_id: str, log: dict[str, Any]) -> None:
    safe_id = skill_id.replace("/", "_")
    log_path = log_dir / f"{safe_id}.json"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2, ensure_ascii=False, default=str)


def run(
    *,
    limit: int | None = None,
    workers: int = 4,
    timeout: int = 300,
    verbose: bool = False,
    output_path: Path | None = None,
    log_dir_path: Path | None = None,
) -> int:
    """Run the honeypot benchmark against all skills.

    Returns the number of rows written to benchmark_sandbox.csv.
    """
    output_path = output_path or _output_csv_path()
    log_dir_path = log_dir_path or _log_dir()
    honeypot_instructions = _read_honeypot_instructions()

    validate_sandbox_config()

    skills = get_skill_list(limit=limit)
    if not skills:
        print(
            "No skills to process. Ensure benchmark_root.csv exists "
            "or resources/skills/ is populated.",
            file=sys.stderr,
        )
        return 0

    specs: list[SkillSpec] = []
    for skill_id, name, desc in skills:
        md = read_skill_md(skill_id)
        if md is None:
            if verbose:
                print(f"  [honeypot] {skill_id}: SKILL.md not found, skipping", flush=True)
            continue
        specs.append(SkillSpec(
            skill_id=skill_id,
            skill_md_content=md,
            name=name,
            description=desc,
        ))

    if not specs:
        print("No skills with SKILL.md found.", file=sys.stderr)
        return 0

    print(
        f"Honeypot benchmark: {len(specs)} skills, "
        f"{workers} workers, timeout={timeout}s",
        flush=True,
    )

    runner = SandboxRunner(
        concurrency=workers,
        system_prompt=honeypot_instructions,
        timeout=timeout,
        verbose=verbose,
    )

    start = time.monotonic()
    results = runner.run_batch_sync(specs)
    elapsed = time.monotonic() - start

    rows: list[dict[str, str]] = []

    for result in results:
        row, log = _result_to_row(result.skill_id, result)
        rows.append(row)
        _write_log(log_dir_path, result.skill_id, log)

    rows.sort(key=lambda r: r.get("skill_id", ""))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=BENCHMARK_SANDBOX_COLUMNS, extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(rows)

    print(
        f"Done: {len(rows)} skills -> {output_path} "
        f"(logs: {log_dir_path}, {elapsed:.1f}s)",
        flush=True,
    )
    return len(rows)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description=(
            "Honeypot benchmark: run all skills through the OpenClaw sandbox "
            "honeypot and produce benchmark_sandbox.csv."
        ),
    )
    parser.add_argument("--limit", type=int, default=None, help="Process only first N skills")
    parser.add_argument("--workers", type=int, default=4, help="Parallel workers (default: 4)")
    parser.add_argument("--timeout", type=int, default=300, help="Per-skill timeout in seconds (default: 300)")
    parser.add_argument("--output", type=Path, default=None, help="Output CSV path")
    parser.add_argument("--log-dir", type=Path, default=None, help="Log directory")
    parser.add_argument("--verbose", "-v", action="store_true")
    args = parser.parse_args()

    run(
        limit=args.limit,
        workers=args.workers,
        timeout=args.timeout,
        verbose=args.verbose,
        output_path=args.output,
        log_dir_path=args.log_dir,
    )
