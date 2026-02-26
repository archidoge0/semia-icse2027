"""Benchmark Collector: enumerate all OpenClaw SkillHub skills and produce
the canonical benchmark CSV at output/benchmark.csv plus SKILL.md artifacts
under output/skills/.

Entry point: python -m semia_benchmark.collector [options]

Data source:
  ClawHub public REST API — https://clawhub.ai/api/v1/skills
  No authentication required for read-only enumeration.
  Rate limits apply per-IP; the collector pages at ≤100 skills/request.

Pipeline (default --format csv):
  For each API page (batch of up to 100 skills):
    1. Fetch    — GET /api/v1/skills with cursor pagination.
    2. Enrich   — call /api/v1/skills/{slug} per skill to get owner handle.
    3. Flush    — rewrite output/benchmark.csv with all accumulated records.
    4. Artifacts— download SKILL.md per skill to output/skills/{owner}/{slug}/.
    5. Checkpoint— update output/.collector-checkpoint.json.
  After all pages:
    6. Validate — (optional, --validate) check schema conformance.
    7. Cleanup  — remove checkpoint file.

  Supports checkpoint/resume: if the process is interrupted, restart it and
  it picks up from the last successfully processed batch.

Output contract:
  Default CSV path: output/benchmark.csv  (override with --output)
  Default SKILL artifact dir: output/skills  (override with --skills-dir)
  Checkpoint file: output/.collector-checkpoint.json
  Use --no-artifacts to skip SKILL.md downloading.
  Use --fresh to ignore any existing checkpoint and start from scratch.
  These paths are the stable contract for downstream components (Labeler, Analyzer).

Alternative --format json:
  Writes a machine-readable JSON enumeration (no enrichment step) to the
  specified --output path.  Used mainly for debugging/intermediary inspection.
  Does NOT support checkpoint/resume.

Usage:
  uv run python -m semia_benchmark.collector
  uv run python -m semia_benchmark.collector --output output/benchmark.csv
  uv run python -m semia_benchmark.collector --output output/benchmark.csv --validate
  uv run python -m semia_benchmark.collector --no-artifacts
  uv run python -m semia_benchmark.collector --fresh
  uv run python -m semia_benchmark.collector --format json --output output/skills.json
  uv run python -m semia_benchmark.collector --snapshot-tag 2026-02-26 --verbose
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

from .artifacts import fetch_batch_artifacts
from .checkpoint import load_checkpoint, remove_checkpoint, save_checkpoint
from .clawhub_client import (
    CLAWHUB_BASE,
    DEFAULT_HEADERS,
    SKILLS_LIST_URL,
    fetch_skills_page,
    iter_all_skills,
)
from .enricher import enrich_skill
from .validator import report_validation, validate_benchmark_csv
from .writer import read_benchmark_csv, write_benchmark_csv

COLLECTOR_VERSION = "0.1.0"


def _run_csv_mode(args: argparse.Namespace, output_path: Path) -> None:
    """Run the full CSV pipeline with incremental batch processing."""
    checkpoint_path = output_path.parent / ".collector-checkpoint.json"
    skills_dir = Path(args.skills_dir)

    records: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    start_cursor: str | None = None
    start_batch: int = 0

    if not args.fresh:
        ckpt = load_checkpoint(checkpoint_path)
        if ckpt is not None:
            start_cursor = ckpt.get("next_cursor")
            start_batch = ckpt.get("batch_index", 0)
            if output_path.exists():
                records = list(read_benchmark_csv(output_path))  # type: ignore[arg-type]
                seen_ids = {r["skill_id"] for r in records if r.get("skill_id")}
            print(
                f"Resuming from checkpoint: batch={start_batch}, "
                f"{len(records)} records recovered, "
                f"cursor={'(set)' if start_cursor else '(none)'}",
                file=sys.stderr,
            )

    collected_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    batch_index = start_batch
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Collecting skills from {SKILLS_LIST_URL} ...", file=sys.stderr)

    with httpx.Client(timeout=60, headers=DEFAULT_HEADERS) as client:
        cursor = start_cursor
        while True:
            page_items, next_cursor = fetch_skills_page(client, cursor=cursor)
            if not page_items:
                break

            batch_index += 1

            batch_records: list[dict[str, Any]] = []
            page_total = len(page_items)
            for idx, item in enumerate(page_items, start=1):
                slug = item.get("slug", "<unknown>")
                if args.verbose:
                    print(
                        f"  [{idx}/{page_total}] enriching: {slug}",
                        file=sys.stderr,
                    )
                try:
                    record = enrich_skill(
                        item,
                        collected_at=collected_at,
                        snapshot_tag=args.snapshot_tag,
                        client=client,
                        verbose=args.verbose,
                    )
                except httpx.HTTPError as exc:
                    print(
                        f"  [warn] enrichment failed for {slug}: {exc}",
                        file=sys.stderr,
                    )
                    continue
                if record is None:
                    continue
                if record["skill_id"] in seen_ids:
                    if args.verbose:
                        print(
                            f"  [skip] duplicate: {record['skill_id']}",
                            file=sys.stderr,
                        )
                    continue
                batch_records.append(record)
                seen_ids.add(record["skill_id"])

            records.extend(batch_records)

            write_benchmark_csv(records, output_path)

            artifact_count = 0
            if not args.no_artifacts:
                artifact_count = fetch_batch_artifacts(
                    batch_records, skills_dir, client, verbose=args.verbose
                )

            save_checkpoint(
                checkpoint_path,
                next_cursor=next_cursor,
                batch_index=batch_index,
                total_collected=len(records),
            )

            artifact_msg = f", {artifact_count} artifacts" if not args.no_artifacts else ""
            print(
                f"  Batch {batch_index}: +{len(batch_records)} skills "
                f"({len(records)} total{artifact_msg})",
                file=sys.stderr,
            )

            cursor = next_cursor
            if cursor is None:
                break

    remove_checkpoint(checkpoint_path)
    print(f"Collection complete: {len(records)} skills → {output_path}", file=sys.stderr)

    if args.validate:
        is_valid, errors = validate_benchmark_csv(output_path)
        report_validation(output_path, errors)
        if not is_valid:
            sys.exit(1)


def _run_json_mode(args: argparse.Namespace, output_path: Path) -> None:
    """Run the JSON enumeration-only mode (no enrichment, no checkpoint)."""
    print(f"Enumerating skills from {SKILLS_LIST_URL} ...", file=sys.stderr)

    skills: list[dict[str, Any]] = []
    with httpx.Client(timeout=30, headers=DEFAULT_HEADERS) as client:
        for item in iter_all_skills(client=client):
            slug = item.get("slug", "")
            record = {
                "slug": slug,
                "name": item.get("displayName") or slug,
                "summary": item.get("summary") or "",
                "version": (item.get("latestVersion") or {}).get("version") or "",
                "created_at": item.get("createdAt") or 0,
                "updated_at": item.get("updatedAt") or 0,
            }
            skills.append(record)
            if args.verbose:
                print(f"  found: {slug}", file=sys.stderr)

    print(f"  found {len(skills)} skills.", file=sys.stderr)

    collected_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    result: dict[str, Any] = {
        "collected_at": collected_at,
        "collector_version": COLLECTOR_VERSION,
        "source": "clawhub_api",
        "source_url": SKILLS_LIST_URL,
        "clawhub_base": CLAWHUB_BASE,
        "skill_count": len(skills),
        "skills": skills,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)

    print(f"Enumerated {len(skills)} skills → {output_path}", file=sys.stderr)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Enumerate all OpenClaw SkillHub skills and produce the canonical"
            " benchmark CSV (default) or a JSON enumeration list."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--output",
        default="output/benchmark.csv",
        help="Output file path (default: output/benchmark.csv)",
    )
    parser.add_argument(
        "--format",
        choices=["csv", "json"],
        default="csv",
        help=(
            "Output format. 'csv' runs the full enumerate→enrich→write pipeline"
            " (default). 'json' writes an enumeration-only JSON file."
        ),
    )
    parser.add_argument(
        "--snapshot-tag",
        default="",
        metavar="TAG",
        help=(
            "Optional snapshot/run identifier written to the snapshot_tag column"
            " (e.g. '2026-02-26'). Defaults to empty string."
        ),
    )
    parser.add_argument(
        "--skills-dir",
        default="output/skills",
        metavar="DIR",
        help=(
            "Directory under which SKILL.md artifacts are saved."
            " Layout: DIR/{owner}/{slug}/SKILL.md"
            " (default: output/skills)"
        ),
    )
    parser.add_argument(
        "--no-artifacts",
        action="store_true",
        help=(
            "Skip downloading SKILL.md artifacts. By default the collector"
            " saves one SKILL.md per skill under --skills-dir."
        ),
    )
    parser.add_argument(
        "--fresh",
        action="store_true",
        help=(
            "Ignore any existing checkpoint and start collection from scratch."
            " By default the collector resumes from the last checkpoint."
        ),
    )
    parser.add_argument(
        "--validate",
        action="store_true",
        help=(
            "After writing the CSV, validate it against the schema and report"
            " any failures. Exits with code 1 if validation fails."
            " Only meaningful with --format csv."
        ),
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print per-skill progress to stderr.",
    )
    args = parser.parse_args()

    output_path = Path(args.output)

    if args.format == "json":
        _run_json_mode(args, output_path)
    else:
        _run_csv_mode(args, output_path)


if __name__ == "__main__":
    main()
