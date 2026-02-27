#!/usr/bin/env python3
"""Aggregate sub-agent CSVs and human labels into the master benchmark_root.csv.

Reads resources/benchmark_github_issues.csv (human-curated labels),
resources/benchmark_vts.csv, and output/benchmark_sandbox.csv, then merges
their label columns into benchmark_root.csv by skill_id.  Validates that
all labels used are present in resources/malicious_labels.txt.

Usage:
    uv run python scripts/aggregate.py [--root PATH] [--vts PATH] [--sandbox PATH]
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ROOT_CSV = REPO_ROOT / "output" / "benchmark_root.csv"
DEFAULT_ISSUES_CSV = REPO_ROOT / "resources" / "benchmark_github_issues.csv"
DEFAULT_VTS_CSV = REPO_ROOT / "resources" / "benchmark_vts.csv"
DEFAULT_SANDBOX_CSV = REPO_ROOT / "output" / "benchmark_sandbox.csv"
DEFAULT_LABELS_FILE = REPO_ROOT / "resources" / "malicious_labels.txt"

ROOT_COLUMNS = [
    "skill_id",
    "github_url",
    "human_malicious_labels",
    "vt_malicious_labels",
    "semia_malicious_labels",
]


def load_canonical_labels(path: Path) -> set[str]:
    return {line.strip() for line in path.read_text().splitlines() if line.strip()}


def load_csv_index(path: Path, key: str = "skill_id") -> dict[str, dict[str, str]]:
    """Load a CSV and index rows by a key column. Returns empty dict if file
    is missing or has only headers."""
    if not path.exists():
        return {}
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    return {r[key]: r for r in rows if r.get(key, "").strip()}


def load_human_labels(path: Path) -> dict[str, set[str]]:
    """Load resources/benchmark_github_issues.csv and aggregate labels per skill_id.

    A skill can appear in multiple issues; labels are unioned across all issues.
    """
    if not path.exists():
        return {}
    labels: dict[str, set[str]] = {}
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue
            for lb in row.get("malicious_labels", "").split("|"):
                lb = lb.strip()
                if lb:
                    labels.setdefault(sid, set()).add(lb)
    return labels


def validate_labels(
    label_field: str, canonical: set[str], source: str, skill_id: str
) -> list[str]:
    """Return list of warnings for non-canonical labels."""
    warnings: list[str] = []
    if not label_field.strip():
        return warnings
    for lb in label_field.split("|"):
        lb = lb.strip()
        if lb and lb not in canonical:
            warnings.append(f"  [{source}] {skill_id}: unknown label '{lb}'")
    return warnings


def aggregate(
    root_csv: Path,
    issues_csv: Path,
    vts_csv: Path,
    sandbox_csv: Path,
    labels_file: Path,
) -> None:
    if not root_csv.exists():
        print(f"Error: {root_csv} not found. Run sync_skills.py first.", file=sys.stderr)
        raise SystemExit(1)

    canonical = load_canonical_labels(labels_file)
    human_data = load_human_labels(issues_csv)
    vts_data = load_csv_index(vts_csv)
    sandbox_data = load_csv_index(sandbox_csv)

    print(f"Human labels: {len(human_data)} skills from {issues_csv.name}")
    print(f"VT baseline: {len(vts_data)} skills with data")
    print(f"Sandbox baseline: {len(sandbox_data)} skills with data")

    with open(root_csv, encoding="utf-8", newline="") as fh:
        root_rows = list(csv.DictReader(fh))

    warnings: list[str] = []
    human_merged = 0
    vt_merged = 0
    sandbox_merged = 0

    for row in root_rows:
        sid = row.get("skill_id", "")

        # Merge human labels from benchmark_github_issues.csv
        if sid in human_data:
            labels_set = human_data[sid]
            real = {lb for lb in labels_set if lb != "unclassify"}
            final = sorted(real) if real else sorted(labels_set)
            row["human_malicious_labels"] = "|".join(final)
            human_merged += 1
            for lb in final:
                warnings.extend(validate_labels(lb, canonical, "Human", sid))

        # Merge VT labels
        vt_row = vts_data.get(sid)
        if vt_row:
            vt_labels = vt_row.get("malicious_labels", "").strip()
            if vt_labels:
                row["vt_malicious_labels"] = vt_labels
                vt_merged += 1
                warnings.extend(validate_labels(vt_labels, canonical, "VT", sid))

        # Merge Sandbox labels
        sb_row = sandbox_data.get(sid)
        if sb_row:
            sb_labels = sb_row.get("malicious_labels", "").strip()
            if sb_labels:
                sandbox_merged += 1
                warnings.extend(validate_labels(sb_labels, canonical, "Sandbox", sid))

    with open(root_csv, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=ROOT_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(root_rows)

    print(f"\nMerged into {root_csv}:")
    print(f"  Human labels: {human_merged} skills")
    print(f"  VT labels: {vt_merged} skills")
    print(f"  Sandbox data: {sandbox_merged} skills")
    print(f"  Total skills: {len(root_rows)}")

    if warnings:
        print(f"\n{len(warnings)} validation warning(s):")
        for w in warnings[:20]:
            print(w)
        if len(warnings) > 20:
            print(f"  ... and {len(warnings) - 20} more")
    else:
        print("\nAll labels are canonical. No warnings.")

    # Coverage summary
    has_human = sum(1 for r in root_rows if r.get("human_malicious_labels", "").strip())
    has_vt = sum(1 for r in root_rows if r.get("vt_malicious_labels", "").strip())
    has_semia = sum(1 for r in root_rows if r.get("semia_malicious_labels", "").strip())
    print(f"\nCoverage:")
    print(f"  human_malicious_labels: {has_human}/{len(root_rows)}")
    print(f"  vt_malicious_labels:    {has_vt}/{len(root_rows)}")
    print(f"  semia_malicious_labels: {has_semia}/{len(root_rows)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Aggregate sub-agent CSVs into benchmark_root.csv")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT_CSV)
    parser.add_argument("--issues", type=Path, default=DEFAULT_ISSUES_CSV)
    parser.add_argument("--vts", type=Path, default=DEFAULT_VTS_CSV)
    parser.add_argument("--sandbox", type=Path, default=DEFAULT_SANDBOX_CSV)
    parser.add_argument("--labels", type=Path, default=DEFAULT_LABELS_FILE)
    args = parser.parse_args()
    aggregate(args.root, args.issues, args.vts, args.sandbox, args.labels)


if __name__ == "__main__":
    main()
