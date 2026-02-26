"""Benchmark Collector: enumerate all OpenClaw SkillHub skills.

Entry point: python -m semia_benchmark.collector [options]

Data source:
  ClawHub public REST API — https://clawhub.ai/api/v1/skills
  No authentication required for read-only enumeration.
  Rate limits apply per-IP; the collector pages at ≤100 skills/request.

Output (--format json, default):
  A JSON file with a top-level object:
    {
      "collected_at": "<ISO 8601 UTC>",
      "source": "clawhub_api",
      "source_url": "https://clawhub.ai/api/v1/skills",
      "skill_count": <int>,
      "skills": [ { "slug": "...", "name": "...", "summary": "..." }, ... ]
    }

  Each skill entry uses the ClawHub slug as its stable primary key.
  Slugs are globally unique within the ClawHub registry.

Usage:
  uv run python -m semia_benchmark.collector
  uv run python -m semia_benchmark.collector --output output/skills.json
  uv run python -m semia_benchmark.collector --output output/skills.json --verbose
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

from .clawhub_client import CLAWHUB_BASE, DEFAULT_HEADERS, SKILLS_LIST_URL, iter_all_skills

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
        description="Enumerate all OpenClaw SkillHub skills and write to a machine-readable list.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--output",
        default="output/skills.json",
        help="Output file path (default: output/skills.json)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print each discovered skill slug to stderr",
    )
    args = parser.parse_args()

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Enumerating skills from {SKILLS_LIST_URL} ...", file=sys.stderr)
    skills = enumerate_skills(verbose=args.verbose)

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

    with open(output_path, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)

    print(
        f"Enumerated {len(skills)} skills → {output_path}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
