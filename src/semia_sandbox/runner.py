"""Parallelised Benchmark Tester runner.

Reads the Collector's benchmark CSV, runs the AI agent against each skill
(reading its SKILL.md artifact), derives binary/multi-labels, and writes
the results to ``output/benchmark-tester.csv`` plus per-skill JSON logs
under ``output/tester-logs/``.

Entry point: ``python -m semia_sandbox [options]``

Upstream contract:
  Input: ``output/benchmark.csv`` (must exist; exit with error if missing).
  SKILL.md artifacts: ``output/skills/{owner}/{slug}/SKILL.md``.

Downstream contract:
  Output CSV: ``output/benchmark-tester.csv`` (one row per skill).
  Logs: ``output/tester-logs/{owner}/{slug}.json`` (per-skill analysis).
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

try:
    from dotenv import load_dotenv

    _repo_root = Path(__file__).resolve().parent.parent.parent
    load_dotenv(_repo_root / ".env")
except ImportError:
    pass

from .agent import AgentResult, analyze_skill
from .labels import TESTER_CSV_COLUMNS, derive_labels, labels_to_csv_row
from .sandbox import SandboxEnvironment

DEFAULT_INPUT_PATH = Path("output/benchmark.csv")
DEFAULT_SKILLS_DIR = Path("output/skills")
DEFAULT_OUTPUT_CSV = Path("output/benchmark-tester.csv")
DEFAULT_LOG_DIR = Path("output/tester-logs")

DEFAULT_WORKERS = 4
DEFAULT_INVOCATIONS = 3


def _ensure_input_exists(path: Path) -> None:
    if not path.exists():
        print(
            f"Error: Tester requires Collector output at {path.resolve()}.\n"
            "Run the collector first: uv run python -m semia_benchmark.collector",
            file=sys.stderr,
        )
        raise SystemExit(1)


def _read_benchmark_csv(path: Path) -> list[dict[str, str]]:
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _read_skill_md(skills_dir: Path, skill_id: str) -> str | None:
    """Read SKILL.md for a given skill_id (owner/slug)."""
    md_path = skills_dir / skill_id / "SKILL.md"
    if md_path.exists():
        return md_path.read_text(encoding="utf-8")
    return None


def _write_log(log_dir: Path, skill_id: str, result: AgentResult) -> str:
    """Write a per-skill JSON log and return the relative path."""
    log_path = log_dir / f"{skill_id}.json"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "w", encoding="utf-8") as fh:
        json.dump(result.to_log(), fh, indent=2, ensure_ascii=False)
    return str(log_path)


def _write_output_csv(rows: list[dict[str, str]], output_path: Path) -> int:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(
            fh, fieldnames=TESTER_CSV_COLUMNS, extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def _process_skill(
    record: dict[str, str],
    skills_dir: Path,
    log_dir: Path,
    sandbox_desc: str,
    *,
    n_invocations: int,
    model: str,
    api_key: str | None,
    verbose: bool,
) -> dict[str, str] | None:
    """Analyse one skill and return a CSV row dict, or None on skip."""
    skill_id = (record.get("skill_id") or "").strip()
    if not skill_id:
        return None

    skill_md = _read_skill_md(skills_dir, skill_id)
    if skill_md is None:
        if verbose:
            print(f"  [tester] {skill_id}: SKILL.md not found, skipping", flush=True)
        return labels_to_csv_row(
            skill_id,
            record,
            {"binary_label": "error", "multi_labels": [], "confidence": 0.0, "invocation_count": 0, "error": "SKILL.md not found"},
            log_path="",
        )

    result = analyze_skill(
        skill_id,
        skill_md,
        name=record.get("name", ""),
        description=record.get("description", ""),
        sandbox_description=sandbox_desc,
        n_invocations=n_invocations,
        model=model,
        api_key=api_key,
        verbose=verbose,
    )

    log_path = _write_log(log_dir, skill_id, result)
    labels = derive_labels(result)
    return labels_to_csv_row(skill_id, record, labels, log_path=log_path)


def run(
    input_path: Path = DEFAULT_INPUT_PATH,
    skills_dir: Path = DEFAULT_SKILLS_DIR,
    output_csv: Path = DEFAULT_OUTPUT_CSV,
    log_dir: Path = DEFAULT_LOG_DIR,
    *,
    workers: int = DEFAULT_WORKERS,
    n_invocations: int = DEFAULT_INVOCATIONS,
    model: str = "",
    api_key: str | None = None,
    limit: int | None = None,
    verbose: bool = False,
) -> int:
    """Run the Benchmark Tester pipeline.

    Returns the number of skills processed.
    """
    from .agent import DEFAULT_MODEL

    model = model or DEFAULT_MODEL

    _ensure_input_exists(input_path)
    records = _read_benchmark_csv(input_path)
    if not records:
        print(f"Error: No data rows in {input_path}.", file=sys.stderr)
        raise SystemExit(1)

    if limit is not None and limit > 0:
        records = records[:limit]

    with SandboxEnvironment() as sandbox:
        sandbox_desc = sandbox.describe_text()

        print(
            f"Benchmark Tester: {len(records)} skills, "
            f"{workers} workers, {n_invocations} invocations/skill, "
            f"model={model}",
            flush=True,
        )

        rows: list[dict[str, str]] = []
        failed = 0
        start = time.monotonic()

        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = {
                pool.submit(
                    _process_skill,
                    rec,
                    skills_dir,
                    log_dir,
                    sandbox_desc,
                    n_invocations=n_invocations,
                    model=model,
                    api_key=api_key,
                    verbose=verbose,
                ): rec
                for rec in records
            }

            for future in as_completed(futures):
                rec = futures[future]
                skill_id = (rec.get("skill_id") or "").strip()
                try:
                    row = future.result()
                    if row is not None:
                        rows.append(row)
                    else:
                        failed += 1
                except Exception as exc:
                    failed += 1
                    if verbose:
                        print(
                            f"  [tester] {skill_id}: unhandled error: {exc}",
                            flush=True,
                        )
                    rows.append(
                        labels_to_csv_row(
                            skill_id,
                            rec,
                            {
                                "binary_label": "error",
                                "multi_labels": [],
                                "confidence": 0.0,
                                "invocation_count": 0,
                                "error": str(exc),
                            },
                        )
                    )

        elapsed = time.monotonic() - start

    rows.sort(key=lambda r: r.get("skill_id", ""))
    n_written = _write_output_csv(rows, output_csv)
    print(
        f"Done: {n_written} skills written to {output_csv} "
        f"({failed} failed, {elapsed:.1f}s elapsed)",
        flush=True,
    )
    print(f"Logs: {log_dir}/", flush=True)
    return n_written


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Benchmark Tester: run AI agent analysis on skills in a honeypot "
            "sandbox and derive risk labels."
        ),
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT_PATH,
        help=f"Path to Collector CSV (default: {DEFAULT_INPUT_PATH})",
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=DEFAULT_SKILLS_DIR,
        help=f"Directory with SKILL.md artifacts (default: {DEFAULT_SKILLS_DIR})",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_CSV,
        help=f"Output CSV path (default: {DEFAULT_OUTPUT_CSV})",
    )
    parser.add_argument(
        "--log-dir",
        type=Path,
        default=DEFAULT_LOG_DIR,
        help=f"Directory for per-skill JSON logs (default: {DEFAULT_LOG_DIR})",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help=f"Number of parallel workers (default: {DEFAULT_WORKERS})",
    )
    parser.add_argument(
        "--invocations",
        type=int,
        default=DEFAULT_INVOCATIONS,
        help=f"Number of simulated invocations per skill (default: {DEFAULT_INVOCATIONS})",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="",
        help="Anthropic model to use (default: claude-sonnet-4-20250514)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Process only the first N skills (for testing)",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Print progress per skill",
    )
    args = parser.parse_args()

    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip() or None
    if not api_key:
        print(
            "Error: ANTHROPIC_API_KEY is required. Set it in .env or as an env var.",
            file=sys.stderr,
        )
        raise SystemExit(1)

    run(
        args.input,
        args.skills_dir,
        args.output,
        args.log_dir,
        workers=args.workers,
        n_invocations=args.invocations,
        model=args.model,
        api_key=api_key,
        limit=args.limit,
        verbose=args.verbose,
    )


if __name__ == "__main__":
    main()
