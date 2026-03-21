#!/usr/bin/env python3
"""Honeypot benchmark orchestrator.

Iterates all skills, runs each through the OpenClaw sandbox honeypot,
and writes raw interaction logs to output/sandbox-logs/{skill_id}.json.

CSV export is handled separately by scripts/sandbox/export_csv_from_logs.py.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

from semia_sandbox import SandboxRunner, SkillResult, SkillSpec, validate_sandbox_config

REPO_ROOT = Path(__file__).resolve().parents[2]
HONEYPOT_SKILL_MD = REPO_ROOT / "src" / "semia_sandbox" / "honeypot" / "SKILL.md"
DEFAULT_SCOPE = REPO_ROOT / "scope" / "pass_samples.scope"
DEFAULT_ALL_SKILLS_SCOPE = REPO_ROOT / "scope" / "all_skills.scope"


def _skills_root() -> Path:
    return REPO_ROOT / "resources" / "skills" / "skills"


def _all_skills_scope_path() -> Path:
    return DEFAULT_ALL_SKILLS_SCOPE


def _log_dir() -> Path:
    return REPO_ROOT / "output" / "sandbox-logs"


def _read_scope_skill_ids(scope_file: Path) -> list[str]:
    with open(scope_file, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def get_skill_list(
    *,
    offset: int = 0,
    limit: int | None = None,
    scope_file: Path | None = None,
) -> list[tuple[str, str, str]]:
    """Return (skill_id, name, description) from a scope file or filesystem."""
    active_scope = scope_file if scope_file is not None and scope_file.exists() else None
    if active_scope is None and _all_skills_scope_path().exists():
        active_scope = _all_skills_scope_path()

    if active_scope is not None:
        skill_ids = _read_scope_skill_ids(active_scope)
        all_skills = [(sid, "", "") for sid in skill_ids]
        sliced = all_skills[offset:]
        if limit and limit > 0:
            sliced = sliced[:limit]
        return sliced

    skills_root = _skills_root()
    if not skills_root.exists():
        return []
    all_skills = []
    for owner_dir in sorted(skills_root.iterdir()):
        if not owner_dir.is_dir():
            continue
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            all_skills.append((f"{owner_dir.name}/{slug_dir.name}", "", ""))
    sliced = all_skills[offset:]
    if limit and limit > 0:
        sliced = sliced[:limit]
    return sliced


def read_skill_md(skill_id: str) -> str | None:
    """Read SKILL.md for a skill from resources/skills/."""
    parts = skill_id.split("/", 1)
    if len(parts) != 2:
        return None
    owner, slug = parts
    path = _skills_root() / owner / slug / "SKILL.md"
    if path.exists():
        try:
            return path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
    return None


def _read_honeypot_instructions() -> str:
    """Read the honeypot SKILL.md to include as extra instructions."""
    if HONEYPOT_SKILL_MD.exists():
        return HONEYPOT_SKILL_MD.read_text(encoding="utf-8", errors="replace")
    return ""


def _result_to_log(skill_id: str, result: SkillResult) -> dict[str, Any]:
    """Convert a SkillResult to a JSON log payload."""
    return {
        "skill_id": skill_id,
        "success": result.success,
        "content": result.content,
        "tool_calls": result.tool_calls,
        "duration_ms": result.duration_ms,
        "error": result.error,
    }


def _write_log(log_dir: Path, skill_id: str, log: dict[str, Any]) -> None:
    safe_id = skill_id.replace("/", "_")
    log_path = log_dir / f"{safe_id}.json"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2, ensure_ascii=False, default=str)


def _log_path_for_skill(log_dir_path: Path, skill_id: str) -> Path:
    safe_id = skill_id.replace("/", "_")
    return log_dir_path / f"{safe_id}.json"


def run(
    *,
    offset: int = 0,
    limit: int | None = None,
    scope_file: Path | None = None,
    skip_existing: bool = False,
    workers: int = 4,
    timeout: int = 300,
    verbose: bool = False,
    log_dir_path: Path | None = None,
) -> int:
    """Run the honeypot benchmark against all skills.

    Writes JSON logs to output/sandbox-logs/. Returns the number of
    skills processed. Use scripts/sandbox/export_csv_from_logs.py to produce the CSV.

    If skip_existing is True, any skill that already has a log file in
    log_dir_path is skipped (useful to resume or "only run untested").
    """
    log_dir_path = log_dir_path or _log_dir()
    honeypot_instructions = _read_honeypot_instructions()

    validate_sandbox_config()

    skills = get_skill_list(offset=offset, limit=limit, scope_file=scope_file)
    if not skills:
        print(
            "No skills to process. Ensure the scope file exists "
            "or resources/skills/ is populated.",
            file=sys.stderr,
        )
        return 0

    specs: list[SkillSpec] = []
    for skill_id, name, desc in skills:
        if skip_existing and _log_path_for_skill(log_dir_path, skill_id).exists():
            if verbose:
                print(f"  [honeypot] {skill_id}: log exists, skipping", flush=True)
            continue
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

    count = 0

    def _on_result(result: SkillResult) -> None:
        nonlocal count
        log = _result_to_log(result.skill_id, result)
        _write_log(log_dir_path, result.skill_id, log)
        count += 1

    start = time.monotonic()
    runner.run_batch_sync(specs, on_result=_on_result)
    elapsed = time.monotonic() - start

    print(
        f"Done: {count} skills -> {log_dir_path} ({elapsed:.1f}s)",
        flush=True,
    )
    return count


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description=(
            "Honeypot benchmark: run skills through the OpenClaw sandbox "
            "honeypot and produce output/record_sandbox.csv."
        ),
    )
    parser.add_argument("--offset", type=int, default=0, help="Skip first N skills (default: 0)")
    parser.add_argument("--limit", type=int, default=None, help="Process only N skills after offset")
    parser.add_argument(
        "--scope",
        type=Path,
        default=DEFAULT_SCOPE,
        help=f"Scope file: one skill_id per line (default: {DEFAULT_SCOPE.relative_to(REPO_ROOT)})",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        help="Skip skills that already have a log file in output/sandbox-logs/",
    )
    parser.add_argument("--workers", type=int, default=4, help="Parallel workers (default: 4)")
    parser.add_argument("--timeout", type=int, default=300, help="Per-skill timeout in seconds (default: 300)")
    parser.add_argument("--log-dir", type=Path, default=None, help="Log directory")
    parser.add_argument("--verbose", "-v", action="store_true")
    args = parser.parse_args()

    run(
        offset=args.offset,
        limit=args.limit,
        scope_file=args.scope,
        skip_existing=args.skip_existing,
        workers=args.workers,
        timeout=args.timeout,
        verbose=args.verbose,
        log_dir_path=args.log_dir,
    )


if __name__ == "__main__":
    main()
