#!/usr/bin/env python3
"""Initialize resources/sample_data/vt_stratified_sample_comparison.csv
from scope/vt_stratified_sample.scope.

Pre-fills github/vt/semia columns from benchmark data; leaves human
annotation columns (ying_labels, hongbo_labels) empty for manual review.

Usage:
    uv run python scripts/aggregate/init_vt_stratified_comparison.py
"""

from __future__ import annotations

import csv
from pathlib import Path

from semia_audit.labels import MALICIOUS_LABELS, VULNERABLE_LABELS

REPO_ROOT = Path(__file__).resolve().parents[2]
SCOPE = REPO_ROOT / "scope" / "vt_stratified_sample.scope"
ISSUES_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"
VTS_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"
STAGES_ROOT = REPO_ROOT / "output" / "stages" / "vt_stratified_sample"
OUT = REPO_ROOT / "resources" / "sample_data" / "vt_stratified_sample_comparison.csv"

LABEL_SEP = ";"
COMPARE_LABELS = frozenset(MALICIOUS_LABELS) | frozenset(VULNERABLE_LABELS)

FIELDNAMES = [
    "skill_id",
    "github",
    "vt",
    "semia",
    "semia_labels",
    "ying_labels",
    "hongbo_labels",
    "semia_fail_note",
]


def _labels_str(labels: set[str]) -> str:
    return LABEL_SEP.join(sorted(labels))


def load_scope() -> list[str]:
    return [line.strip() for line in SCOPE.read_text().splitlines() if line.strip() and "/" in line.strip()]


def load_github() -> set[str]:
    if not ISSUES_CSV.exists():
        return set()
    result: set[str] = set()
    with open(ISSUES_CSV, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if sid and row.get("is_malicious", "").strip().lower() == "true":
                result.add(sid)
    return result


def load_vt() -> tuple[set[str], set[str]]:
    if not VTS_CSV.exists():
        return set(), set()
    malicious: set[str] = set()
    scanned: set[str] = set()
    with open(VTS_CSV, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue
            scanned.add(sid)
            if row.get("is_malicious", "").strip().lower() == "true":
                malicious.add(sid)
    return malicious, scanned


def load_semia() -> dict[str, set[str]]:
    result: dict[str, set[str]] = {}
    if not STAGES_ROOT.exists():
        return result
    for skill_dir in sorted(STAGES_ROOT.iterdir()):
        if not skill_dir.is_dir():
            continue
        labels_csv = skill_dir / "stage3_labels.csv"
        if not labels_csv.exists():
            continue
        owner, slug = skill_dir.name.split("__", 1)
        sid = f"{owner}/{slug}"
        with open(labels_csv, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                lb = row.get("label", "").strip()
                if lb in COMPARE_LABELS:
                    result.setdefault(sid, set()).add(lb)
    return result


def main() -> None:
    skill_ids = load_scope()
    github = load_github()
    vt_malicious, vt_scanned = load_vt()
    semia = load_semia()

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDNAMES)
        writer.writeheader()
        for sid in skill_ids:
            semia_labels = semia.get(sid, set())
            writer.writerow({
                "skill_id": sid,
                "github": int(sid in github),
                "vt": int(sid in vt_malicious),
                "semia": int(bool(semia_labels)),
                "semia_labels": _labels_str(semia_labels),
                "ying_labels": "",
                "hongbo_labels": "",
                "semia_fail_note": "",
            })

    print(f"Wrote {len(skill_ids)} rows -> {OUT}")


if __name__ == "__main__":
    main()
