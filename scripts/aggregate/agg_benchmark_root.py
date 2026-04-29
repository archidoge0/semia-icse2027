#!/usr/bin/env python3
"""Aggregate human and VT labels into output/benchmark_root.csv.

Builds the benchmark root table from the canonical skill inventory in
``scope/all_skills.scope`` (or falls back to scanning ``resources/skills/``),
then merges binary human labels from ``output/benchmark_github_issues.csv``
and binary VT labels from ``output/benchmark_vts.csv`` by ``skill_id``.

Usage:
    uv run python scripts/aggregate/agg_benchmark_root.py [--root PATH] [--vts PATH]
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ROOT_CSV = REPO_ROOT / "output" / "benchmark_root.csv"
DEFAULT_ALL_SKILLS_SCOPE = REPO_ROOT / "scope" / "all_skills.scope"
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_ISSUES_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"
DEFAULT_VTS_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"
GITHUB_SKILLS_BASE = "https://github.com/openclaw/skills/tree/main/skills"

ROOT_COLUMNS = [
    "skill_id",
    "github_url",
    "human_is_malicious",
    "vt_is_malicious",
    "semia_malicious_labels",
    "semia_vulnerable_labels",
]


def load_scope_skill_ids(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def discover_skill_ids(skills_dir: Path) -> list[str]:
    if not skills_dir.is_dir():
        return []
    skill_ids: list[str] = []
    for owner_dir in sorted(skills_dir.iterdir()):
        if not owner_dir.is_dir():
            continue
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            skill_ids.append(f"{owner_dir.name}/{slug_dir.name}")
    return skill_ids


def load_inventory(scope_path: Path, skills_dir: Path) -> list[str]:
    skill_ids = load_scope_skill_ids(scope_path)
    if skill_ids:
        return skill_ids
    return discover_skill_ids(skills_dir)


def load_csv_index(path: Path, key: str = "skill_id") -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    return {r[key]: r for r in rows if r.get(key, "").strip()}


def load_human_malicious_sids(path: Path) -> set[str]:
    """Return set of skill_ids marked is_malicious=true."""
    if not path.exists():
        return set()
    result: set[str] = set()
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if sid and row.get("is_malicious", "").strip().lower() == "true":
                result.add(sid)
    return result


def build_root_rows(skill_ids: list[str], existing_root: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for sid in skill_ids:
        prev = existing_root.get(sid, {})
        rows.append({
            "skill_id": sid,
            "github_url": f"{GITHUB_SKILLS_BASE}/{sid}",
            "human_is_malicious": "",
            "vt_is_malicious": "",
            "semia_malicious_labels": prev.get("semia_malicious_labels", ""),
            "semia_vulnerable_labels": prev.get("semia_vulnerable_labels", ""),
        })
    return rows


def aggregate(
    root_csv: Path,
    all_skills_scope: Path,
    skills_dir: Path,
    issues_csv: Path,
    vts_csv: Path,
) -> None:
    inventory = load_inventory(all_skills_scope, skills_dir)
    if not inventory:
        print(
            f"Error: no skills found in {all_skills_scope} or {skills_dir}. "
            "Run scripts/scope/build_all_skills_scope.py first.",
            file=sys.stderr,
        )
        raise SystemExit(1)

    human_malicious = load_human_malicious_sids(issues_csv)
    vts_data = load_csv_index(vts_csv)
    existing_root = load_csv_index(root_csv)
    root_rows = build_root_rows(inventory, existing_root)

    print(f"Human malicious: {len(human_malicious)} skills from {issues_csv.name}")
    print(f"VT baseline: {len(vts_data)} skills with data")
    print(f"Inventory: {len(root_rows)} skills")

    human_merged = 0
    vt_merged = 0

    for row in root_rows:
        sid = row.get("skill_id", "")

        if sid in human_malicious:
            row["human_is_malicious"] = "true"
            human_merged += 1

        vt_row = vts_data.get(sid)
        if vt_row and vt_row.get("is_malicious", "").strip().lower() == "true":
            row["vt_is_malicious"] = "true"
            vt_merged += 1

    root_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(root_csv, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=ROOT_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(root_rows)

    print(f"\nMerged into {root_csv}:")
    print(f"  Human malicious: {human_merged} skills")
    print(f"  VT malicious: {vt_merged} skills")
    print(f"  Total skills: {len(root_rows)}")

    has_human = sum(1 for r in root_rows if r.get("human_is_malicious") == "true")
    has_vt = sum(1 for r in root_rows if r.get("vt_is_malicious") == "true")
    has_semia_mal = sum(1 for r in root_rows if r.get("semia_malicious_labels", "").strip())
    has_semia_vul = sum(1 for r in root_rows if r.get("semia_vulnerable_labels", "").strip())
    print(f"\nCoverage:")
    print(f"  human_is_malicious:        {has_human}/{len(root_rows)}")
    print(f"  vt_is_malicious:           {has_vt}/{len(root_rows)}")
    print(f"  semia_malicious_labels:    {has_semia_mal}/{len(root_rows)}")
    print(f"  semia_vulnerable_labels:   {has_semia_vul}/{len(root_rows)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Aggregate human and VT labels into benchmark_root.csv")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT_CSV)
    parser.add_argument("--all-skills-scope", type=Path, default=DEFAULT_ALL_SKILLS_SCOPE)
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR)
    parser.add_argument("--issues", type=Path, default=DEFAULT_ISSUES_CSV)
    parser.add_argument("--vts", type=Path, default=DEFAULT_VTS_CSV)
    args = parser.parse_args()
    aggregate(args.root, args.all_skills_scope, args.skills_dir, args.issues, args.vts)


if __name__ == "__main__":
    main()
