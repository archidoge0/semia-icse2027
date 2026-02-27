"""Honeypot benchmark orchestrator.

Iterates all skills, runs each through the OpenClaw sandbox honeypot,
normalizes findings to canonical labels, and writes:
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
    extract_risk_level,
    extract_risks_from_content,
    extract_summary,
    format_malicious_labels,
    load_canonical_labels,
    raw_risks_to_canonical,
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
    canonical: frozenset[str],
) -> tuple[dict[str, str], dict[str, Any], list[str]]:
    """Convert a SkillResult to a CSV row dict, log payload, and unmappable list."""
    raw_risks = extract_risks_from_content(result.content)
    summary = extract_summary(result.content)
    risk_level = extract_risk_level(result.content)

    canonical_labels, unmappable = raw_risks_to_canonical(
        raw_risks, canonical=canonical
    )

    if not canonical_labels and raw_risks:
        canonical_labels = ["unclassify"]

    iteration_times = str(len(result.tool_calls)) if result.tool_calls else "1"

    row = {
        "skill_id": skill_id,
        "iteration_times": iteration_times,
        "sandbox_info": f"openclaw-sandbox;risk={risk_level}",
        "key_behaviors": summary[:500] if summary else "",
        "malicious_labels": format_malicious_labels(canonical_labels),
    }

    log = {
        "skill_id": skill_id,
        "success": result.success,
        "risk_level": risk_level,
        "raw_risks": raw_risks,
        "canonical_labels": canonical_labels,
        "unmappable_raw": unmappable,
        "summary": summary,
        "tool_calls": result.tool_calls,
        "content": result.content,
        "duration_ms": result.duration_ms,
        "error": result.error,
    }

    return row, log, unmappable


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
    canonical = load_canonical_labels()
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
    results = runner.run_batch_sync(
        specs,
        extra_instructions=honeypot_instructions,
    )
    elapsed = time.monotonic() - start

    rows: list[dict[str, str]] = []
    unmappable_total: dict[str, int] = {}

    for result in results:
        row, log, unmappable = _result_to_row(
            result.skill_id, result, canonical
        )
        rows.append(row)
        _write_log(log_dir_path, result.skill_id, log)
        for u in unmappable:
            unmappable_total[u] = unmappable_total.get(u, 0) + 1

    if unmappable_total:
        print(
            "Unmappable raw risk categories (not in canonical mapping):",
            dict(sorted(unmappable_total.items(), key=lambda x: -x[1])),
            flush=True,
        )
        print(
            "Report to user and propose new labels if needed "
            "(do not add without confirmation).",
            flush=True,
        )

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
