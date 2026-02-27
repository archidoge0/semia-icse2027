#!/usr/bin/env python3
"""Sync skills from resources/skills/ into output/benchmark_root.csv.

Walks resources/skills/skills/{owner}/{slug}/ directories, and writes the
master benchmark CSV with placeholder label columns.  Preserves existing
vt_malicious_labels and semia_malicious_labels; human_malicious_labels are
filled by aggregate.py from resources/benchmark_github_issues.csv.

Usage:
    uv run python scripts/sync_skills.py [--skills-dir DIR] [--output PATH]
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_OUTPUT = REPO_ROOT / "output" / "benchmark_root.csv"

COLUMNS = [
    "skill_id",
    "github_url",
    "human_malicious_labels",
    "vt_malicious_labels",
    "semia_malicious_labels",
]

GITHUB_SKILLS_BASE = "https://github.com/openclaw/skills/tree/main/skills"


def discover_skills(skills_dir: Path) -> list[dict[str, str]]:
    """Walk {owner}/{slug} directories and return sorted skill records."""
    skills: list[dict[str, str]] = []
    if not skills_dir.is_dir():
        print(f"Error: skills directory not found: {skills_dir}", file=sys.stderr)
        raise SystemExit(1)

    for owner_dir in sorted(skills_dir.iterdir()):
        if not owner_dir.is_dir():
            continue
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            skill_id = f"{owner_dir.name}/{slug_dir.name}"
            skills.append({
                "skill_id": skill_id,
                "github_url": f"{GITHUB_SKILLS_BASE}/{skill_id}",
            })
    return skills


def load_existing_labels(output_path: Path) -> dict[str, dict[str, str]]:
    """Load existing label data from the output CSV, keyed by skill_id."""
    if not output_path.exists():
        return {}
    existing: dict[str, dict[str, str]] = {}
    with open(output_path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if sid:
                existing[sid] = row
    return existing


def sync(skills_dir: Path, output_path: Path) -> int:
    """Discover skills and write/refresh benchmark_root.csv.

    Returns the number of skills written.
    """
    skills = discover_skills(skills_dir)
    existing = load_existing_labels(output_path)

    rows: list[dict[str, str]] = []
    for skill in skills:
        sid = skill["skill_id"]
        prev = existing.get(sid, {})
        rows.append({
            "skill_id": sid,
            "github_url": skill["github_url"],
            "human_malicious_labels": "",
            "vt_malicious_labels": prev.get("vt_malicious_labels", ""),
            "semia_malicious_labels": prev.get("semia_malicious_labels", ""),
        })

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} skills to {output_path}")
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync skills into benchmark_root.csv")
    parser.add_argument(
        "--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR,
        help=f"Skills directory (default: {DEFAULT_SKILLS_DIR.relative_to(REPO_ROOT)})",
    )
    parser.add_argument(
        "--output", type=Path, default=DEFAULT_OUTPUT,
        help=f"Output CSV (default: {DEFAULT_OUTPUT.relative_to(REPO_ROOT)})",
    )
    args = parser.parse_args()
    sync(args.skills_dir, args.output)


if __name__ == "__main__":
    main()
