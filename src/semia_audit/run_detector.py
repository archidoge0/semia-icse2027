"""Run Semia detectors on skills and produce semia_malicious_labels.

Reads skill list from benchmark_root.csv (or a CSV with skill_id), extracts
each skill from skills_root, runs matcher, and returns/prints results.
Output is suitable for Root to merge into benchmark_root.csv.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from .extractor import extract_skill_from_benchmark_row
from .matcher import format_semia_labels, match_skill


def run_detector(
    benchmark_path: Path,
    skills_root: Path,
    *,
    limit: int | None = None,
    verbose: bool = False,
) -> list[dict[str, str]]:
    """Run detectors on each skill in benchmark CSV; return rows with skill_id, semia_malicious_labels."""
    if not benchmark_path.exists():
        return []

    rows: list[dict[str, str]] = []
    with open(benchmark_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        if "skill_id" not in fieldnames:
            return []
        for i, row in enumerate(reader):
            if limit is not None and i >= limit:
                break
            skill_id = (row.get("skill_id") or "").strip()
            if not skill_id:
                continue
            extract = extract_skill_from_benchmark_row(row, skills_root, skill_id_key="skill_id")
            if extract is None:
                labels_str = ""
                if verbose:
                    print(f"  [detector] {skill_id}: no SKILL.md/skill.md, skip", file=sys.stderr)
            else:
                labels = match_skill(extract)
                labels_str = format_semia_labels(labels)
                if verbose and labels:
                    print(f"  [detector] {skill_id}: {labels_str}", file=sys.stderr)
            rows.append({"skill_id": skill_id, "semia_malicious_labels": labels_str})
    return rows


def write_semia_csv(rows: list[dict[str, str]], out_path: Path) -> None:
    """Write detector output CSV (skill_id, semia_malicious_labels) for Root to merge."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["skill_id", "semia_malicious_labels"])
        w.writeheader()
        w.writerows(rows)
