"""Sandbox baseline collector: drive semia_sandbox, normalize labels, write benchmark_sandbox.csv.

Reads skill list from output/benchmark_root.csv or resources/skills/. For each skill,
invokes semia_sandbox.agent.analyze_skill() inside SandboxEnvironment, normalizes
raw risk categories to canonical labels (resources/malicious_labels.txt), and writes
output/benchmark_sandbox.csv plus per-skill logs under output/sandbox-logs/.

Contract (docs/AGENTS-CAPABILITY.md):
  Output CSV columns: skill_id, iteration_times, sandbox_info, key_behaviors, malicious_labels.
"""

from __future__ import annotations

import csv
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

def _repo() -> Path:
    """Repo root (semia-audit)."""
    return Path(__file__).resolve().parents[3]


try:
    from dotenv import load_dotenv
    load_dotenv(_repo() / ".env")
except ImportError:
    pass


def _skills_root() -> Path:
    return _repo() / "resources" / "skills" / "skills"


def _benchmark_root_path() -> Path:
    return _repo() / "output" / "benchmark_root.csv"


def _output_csv_path() -> Path:
    return _repo() / "output" / "benchmark_sandbox.csv"


def _log_dir() -> Path:
    return _repo() / "output" / "sandbox-logs"


def _malicious_labels_path() -> Path:
    return _repo() / "resources" / "malicious_labels.txt"


def get_skill_list(*, limit: int | None = None) -> list[tuple[str, str, str]]:
    """Return list of (skill_id, name, description) from benchmark_root.csv or skills dir.

    skill_id is owner/slug. name and description may be empty if from directory walk.
    """
    root_path = _benchmark_root_path()
    if root_path.exists():
        with open(root_path, encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        if rows:
            out = []
            for r in rows:
                sid = (r.get("skill_id") or "").strip()
                if sid:
                    out.append((sid, r.get("name", ""), r.get("description", "")))
            if limit is not None and limit > 0:
                out = out[:limit]
            return out

    # Fallback: walk resources/skills/skills/{owner}/{slug}/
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
            skill_id = f"{owner_dir.name}/{slug_dir.name}"
            out.append((skill_id, "", ""))
            if limit is not None and limit > 0 and len(out) >= limit:
                return out
    return out


def read_skill_md(skill_id: str) -> str | None:
    """Read SKILL.md for skill_id (owner/slug) from resources/skills/skills/{owner}/{slug}/SKILL.md."""
    parts = skill_id.split("/", 1)
    if len(parts) != 2:
        return None
    owner, slug = parts
    path = _skills_root() / owner / slug / "SKILL.md"
    if path.exists():
        return path.read_text(encoding="utf-8")
    return None


def run_one(
    skill_id: str,
    name: str,
    description: str,
    sandbox_description: str,
    *,
    n_invocations: int = 3,
    model: str = "",
    api_key: str | None = None,
    verbose: bool = False,
) -> dict[str, Any]:
    """Run sandbox analysis for one skill; return dict for CSV row + log payload."""
    from semia_sandbox.agent import AgentResult, analyze_skill

    from .labels import (
        BENCHMARK_SANDBOX_COLUMNS,
        agent_result_to_canonical,
        format_malicious_labels,
        load_canonical_labels,
    )

    skill_md = read_skill_md(skill_id)
    if skill_md is None:
        return {
            "skill_id": skill_id,
            "iteration_times": "0",
            "sandbox_info": "",
            "key_behaviors": "SKILL.md not found",
            "malicious_labels": "",
            "error": "SKILL.md not found",
            "result": None,
            "log": None,
        }

    result: AgentResult = analyze_skill(
        skill_id,
        skill_md,
        name=name,
        description=description,
        sandbox_description=sandbox_description,
        n_invocations=n_invocations,
        model=model or None,
        api_key=api_key,
        verbose=verbose,
    )

    canonical_labels = load_canonical_labels(_malicious_labels_path())
    multi = result.multi_labels if result.parsed else []
    summary = (result.parsed or {}).get("summary", "")
    canonical, unmappable = agent_result_to_canonical(
        multi, summary=summary, canonical=canonical_labels
    )
    invocations = (result.parsed or {}).get("invocations", [])
    iteration_times = str(len(invocations))
    sandbox_info = "honeypot"
    key_behaviors = summary or ",".join(multi) if multi else ""

    row = {
        "skill_id": skill_id,
        "iteration_times": iteration_times,
        "sandbox_info": sandbox_info,
        "key_behaviors": key_behaviors[:500] if key_behaviors else "",
        "malicious_labels": format_malicious_labels(canonical),
    }

    log_payload = {
        "skill_id": skill_id,
        "iteration_times": iteration_times,
        "sandbox_info": sandbox_info,
        "key_behaviors": key_behaviors,
        "malicious_labels": canonical,
        "unmappable_raw": unmappable,
        "result": result.to_log() if result else None,
    }

    return {
        **row,
        "error": result.error,
        "result": result,
        "log": log_payload,
    }


def write_log(log_dir: Path, skill_id: str, log_payload: dict[str, Any]) -> Path:
    """Write per-skill JSON log; return path to file."""
    safe_id = skill_id.replace("/", "_")
    log_path = log_dir / f"{safe_id}.json"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    # Remove non-serializable AgentResult if present
    payload = {k: v for k, v in log_payload.items() if k != "result"}
    if "result" in log_payload and log_payload["result"] is not None:
        payload["result"] = log_payload["result"].to_log()
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    return log_path


def run(
    *,
    limit: int | None = None,
    workers: int = 4,
    n_invocations: int = 3,
    model: str = "",
    api_key: str | None = None,
    verbose: bool = False,
    output_path: Path | None = None,
    log_dir_path: Path | None = None,
) -> int:
    """Run the sandbox baseline: collect results for all skills, write benchmark_sandbox.csv and logs.

    Returns the number of rows written to the CSV.
    """
    from semia_sandbox.agent import DEFAULT_MODEL
    from semia_sandbox.sandbox import SandboxEnvironment

    from .labels import BENCHMARK_SANDBOX_COLUMNS

    output_path = output_path or _output_csv_path()
    log_dir_path = log_dir_path or _log_dir()
    model = model or DEFAULT_MODEL
    api_key = api_key or os.environ.get("ANTHROPIC_API_KEY", "").strip() or None

    skills = get_skill_list(limit=limit)
    if not skills:
        print("No skills to process (benchmark_root.csv empty and no skills in resources/skills).", file=sys.stderr)
        return 0

    with SandboxEnvironment() as sandbox:
        sandbox_desc = sandbox.describe_text()
    # Sandbox is torn down; we only needed the description for the agent prompt.
    # The agent runs in-process and doesn't need the env to persist.

    rows: list[dict[str, str]] = []
    unmappable_count: dict[str, int] = {}
    start = time.monotonic()

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(
                run_one,
                skill_id,
                name,
                desc,
                sandbox_desc,
                n_invocations=n_invocations,
                model=model,
                api_key=api_key,
                verbose=verbose,
            ): (skill_id, name, desc)
            for skill_id, name, desc in skills
        }

        for future in as_completed(futures):
            skill_id, name, desc = futures[future]
            try:
                data = future.result()
                row = {k: data.get(k, "") for k in BENCHMARK_SANDBOX_COLUMNS}
                rows.append(row)
                if data.get("log"):
                    write_log(log_dir_path, data["skill_id"], data["log"])
                    for raw in data["log"].get("unmappable_raw", []):
                        unmappable_count[raw] = unmappable_count.get(raw, 0) + 1
            except Exception as e:
                if verbose:
                    print(f"  [sandbox] {skill_id}: error {e}", flush=True)
                rows.append({
                    "skill_id": skill_id,
                    "iteration_times": "0",
                    "sandbox_info": "",
                    "key_behaviors": str(e)[:500],
                    "malicious_labels": "",
                })

    if unmappable_count:
        print(
            "Unmappable raw risk categories (not in canonical mapping):",
            dict(sorted(unmappable_count.items(), key=lambda x: -x[1])),
            flush=True,
        )
        print(
            "If many findings cannot be mapped, report to user and propose new labels (do not add without confirmation).",
            flush=True,
        )

    rows.sort(key=lambda r: r.get("skill_id", ""))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=BENCHMARK_SANDBOX_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    elapsed = time.monotonic() - start
    print(
        f"Sandbox baseline: {len(rows)} skills -> {output_path} (logs: {log_dir_path}, {elapsed:.1f}s)",
        flush=True,
    )
    return len(rows)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description="Sandbox baseline collector: run semia_sandbox on skills, write benchmark_sandbox.csv.",
    )
    parser.add_argument("--limit", type=int, default=None, help="Process only the first N skills")
    parser.add_argument("--workers", type=int, default=4, help="Parallel workers")
    parser.add_argument("--invocations", type=int, default=3, help="Simulated invocations per skill")
    parser.add_argument("--model", type=str, default="", help="Anthropic model")
    parser.add_argument("--verbose", "-v", action="store_true")
    parser.add_argument("--output", type=Path, default=None, help="Output CSV path")
    parser.add_argument("--log-dir", type=Path, default=None, help="Log directory")
    args = parser.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY", "").strip():
        print("ANTHROPIC_API_KEY is required. Set it in .env or environment.", file=sys.stderr)
        sys.exit(1)

    run(
        limit=args.limit,
        workers=args.workers,
        n_invocations=args.invocations,
        model=args.model or None,
        api_key=None,
        verbose=args.verbose,
        output_path=args.output,
        log_dir_path=args.log_dir,
    )
