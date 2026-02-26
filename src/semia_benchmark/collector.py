"""Benchmark Collector: enumerate all OpenClaw SkillHub skills and produce
the canonical benchmark CSV at output/benchmark.csv plus SKILL.md artifacts
under output/skills/.

Entry point: python -m semia_benchmark.collector [options]

Data source:
  ClawHub public REST API — https://clawhub.ai/api/v1/skills
  No authentication required for read-only enumeration.
  Rate limits apply per-IP; the collector pages at ≤100 skills/request.

Pipeline (default --format csv):
  1. Enumerate  — page through /api/v1/skills to obtain full skill list.
  2. Enrich     — call /api/v1/skills/{slug} per skill to get owner handle.
  3. Write CSV  — write UTF-8 comma-delimited output/benchmark.csv.
  4. Artifacts  — download SKILL.md per skill to output/skills/{owner}/{slug}/SKILL.md.
  5. Validate   — (optional, --validate) check schema conformance.

Output contract:
  Default CSV path: output/benchmark.csv  (override with --output)
  Default SKILL artifact dir: output/skills  (override with --skills-dir)
  Use --no-artifacts to skip SKILL.md downloading.
  These paths are the stable contract for downstream components (Labeler, Analyzer).

Alternative --format json:
  Writes a machine-readable JSON enumeration (no enrichment step) to the
  specified --output path.  Used mainly for debugging/intermediary inspection.

Usage:
  uv run python -m semia_benchmark.collector
  uv run python -m semia_benchmark.collector --output output/benchmark.csv
  uv run python -m semia_benchmark.collector --output output/benchmark.csv --validate
  uv run python -m semia_benchmark.collector --no-artifacts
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

from .artifacts import fetch_all_artifacts
from .clawhub_client import CLAWHUB_BASE, DEFAULT_HEADERS, SKILLS_LIST_URL, iter_all_skills
from .enricher import enrich_skills
from .validator import report_validation, validate_benchmark_csv
from .writer import write_benchmark_csv

COLLECTOR_VERSION = "0.1.0"


def enumerate_skills(verbose: bool = False) -> list[dict[str, Any]]:
    """Enumerate all skills from ClawHub and return a list of skill records.

    Each record includes: slug, name, summary, version, created_at, updated_at.
    Uses slug as the stable primary identifier (globally unique on ClawHub).
    """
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
            if verbose:
                print(f"  found: {slug}", file=sys.stderr)
    return skills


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

    # -----------------------------------------------------------------------
    # Step 1: Enumerate
    # -----------------------------------------------------------------------
    print(f"Enumerating skills from {SKILLS_LIST_URL} ...", file=sys.stderr)
    list_items = enumerate_skills(verbose=args.verbose)
    print(f"  found {len(list_items)} skills.", file=sys.stderr)

    # -----------------------------------------------------------------------
    # Step 2a: CSV pipeline (enumerate → enrich → write → optional validate)
    # -----------------------------------------------------------------------
    if args.format == "csv":
        collected_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

        print("Enriching skills (fetching owner handles) ...", file=sys.stderr)
        records = enrich_skills(
            list_items,
            collected_at=collected_at,
            snapshot_tag=args.snapshot_tag,
            verbose=args.verbose,
        )
        print(f"  enriched {len(records)} skills.", file=sys.stderr)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        row_count = write_benchmark_csv(records, output_path)
        print(f"Wrote {row_count} rows → {output_path}", file=sys.stderr)

        if not args.no_artifacts:
            skills_dir = Path(args.skills_dir)
            print(f"Downloading SKILL.md artifacts → {skills_dir} ...", file=sys.stderr)
            artifact_count = fetch_all_artifacts(records, skills_dir, verbose=args.verbose)
            print(f"  saved {artifact_count} SKILL.md artifacts.", file=sys.stderr)

        if args.validate:
            is_valid, errors = validate_benchmark_csv(output_path)
            report_validation(output_path, errors)
            if not is_valid:
                sys.exit(1)

        return

    # -----------------------------------------------------------------------
    # Step 2b: JSON enumeration only
    # -----------------------------------------------------------------------
    collected_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    result: dict[str, Any] = {
        "collected_at": collected_at,
        "collector_version": COLLECTOR_VERSION,
        "source": "clawhub_api",
        "source_url": SKILLS_LIST_URL,
        "clawhub_base": CLAWHUB_BASE,
        "skill_count": len(list_items),
        "skills": list_items,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)

    print(
        f"Enumerated {len(list_items)} skills → {output_path}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
