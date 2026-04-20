#!/usr/bin/env python3
"""Aggregate human and VT labels into output/benchmark_root.csv.

Builds the benchmark root table from the canonical skill inventory in
``scope/all_skills.scope`` (or falls back to scanning ``resources/skills/``),
then merges human labels from ``output/benchmark_github_issues.csv`` and VT
labels from ``output/benchmark_vts.csv`` by ``skill_id``. Validates that all
labels used are present in ``resources/malicious_labels.txt`` or
``resources/vulnerable_labels.txt``.

Sandbox labels are intentionally ignored here because that branch is tracked
separately from the benchmark root table.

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
DEFAULT_MALICIOUS_LABELS_FILE = REPO_ROOT / "resources" / "malicious_labels.txt"
DEFAULT_VULNERABLE_LABELS_FILE = REPO_ROOT / "resources" / "vulnerable_labels.txt"
GITHUB_SKILLS_BASE = "https://github.com/openclaw/skills/tree/main/skills"
LABEL_SEPARATOR = ";"

MALICIOUS_LABELS = frozenset({
    "hidden_prerequisites",
    "shadow_credentials",
    "dangerous_execution_primitives",
    "hardcoded_c2_communication",
    "obfuscation",
    "dormant_malicious_payload",
})

VULNERABLE_LABELS = frozenset({
    "ungated_irreversible_operation",
    "sensitive_local_resource_overreach",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "behavior_claim_contradiction",
    "unverifiable_dependency_source",
})

ROOT_COLUMNS = [
    "skill_id",
    "github_url",
    "human_malicious_labels",
    "human_vulnerable_labels",
    "vt_malicious_labels",
    "vt_vulnerable_labels",
    "semia_malicious_labels",
    "semia_vulnerable_labels",
]


def _load_labels_file(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return {line.strip() for line in path.read_text().splitlines() if line.strip()}


def load_canonical_labels(malicious_path: Path, vulnerable_path: Path) -> set[str]:
    return _load_labels_file(malicious_path) | _load_labels_file(vulnerable_path)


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
    """Load a CSV and index rows by a key column. Returns empty dict if file
    is missing or has only headers."""
    if not path.exists():
        return {}
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    return {r[key]: r for r in rows if r.get(key, "").strip()}


def split_labels(label_field: str) -> list[str]:
    if not label_field.strip():
        return []
    return [lb.strip() for lb in label_field.split(LABEL_SEPARATOR) if lb.strip()]


def load_human_labels(path: Path) -> dict[str, set[str]]:
    """Load output/benchmark_github_issues.csv and aggregate labels per skill_id.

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
            for lb in split_labels(row.get("malicious_labels", "")):
                labels.setdefault(sid, set()).add(lb)
    return labels


def validate_labels(
    label_field: str, canonical: set[str], source: str, skill_id: str
) -> list[str]:
    """Return list of warnings for non-canonical labels."""
    warnings: list[str] = []
    if not label_field.strip():
        return warnings
    for lb in split_labels(label_field):
        if lb and lb not in canonical:
            warnings.append(f"  [{source}] {skill_id}: unknown label '{lb}'")
    return warnings


def _split_malicious_vulnerable(labels: list[str]) -> tuple[str, str]:
    """Split a list of labels into malicious and vulnerable semicolon-separated strings."""
    mal = sorted(lb for lb in labels if lb in MALICIOUS_LABELS)
    vul = sorted(lb for lb in labels if lb in VULNERABLE_LABELS)
    return LABEL_SEPARATOR.join(mal), LABEL_SEPARATOR.join(vul)


def build_root_rows(skill_ids: list[str], existing_root: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for sid in skill_ids:
        prev = existing_root.get(sid, {})
        rows.append({
            "skill_id": sid,
            "github_url": f"{GITHUB_SKILLS_BASE}/{sid}",
            "human_malicious_labels": "",
            "human_vulnerable_labels": "",
            "vt_malicious_labels": "",
            "vt_vulnerable_labels": "",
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
    malicious_labels_file: Path,
    vulnerable_labels_file: Path,
) -> None:
    inventory = load_inventory(all_skills_scope, skills_dir)
    if not inventory:
        print(
            f"Error: no skills found in {all_skills_scope} or {skills_dir}. "
            "Run scripts/scope/build_all_skills_scope.py first.",
            file=sys.stderr,
        )
        raise SystemExit(1)

    canonical = load_canonical_labels(malicious_labels_file, vulnerable_labels_file)
    human_data = load_human_labels(issues_csv)
    vts_data = load_csv_index(vts_csv)
    existing_root = load_csv_index(root_csv)
    root_rows = build_root_rows(inventory, existing_root)

    print(f"Human labels: {len(human_data)} skills from {issues_csv.name}")
    print(f"VT baseline: {len(vts_data)} skills with data")
    print(f"Inventory: {len(root_rows)} skills")

    warnings: list[str] = []
    human_merged = 0
    vt_merged = 0

    for row in root_rows:
        sid = row.get("skill_id", "")

        # Merge human labels from benchmark_github_issues.csv
        if sid in human_data:
            labels_set = human_data[sid]
            real = {lb for lb in labels_set if lb != "unclassify"}
            final = sorted(real) if real else sorted(labels_set)
            mal_str, vul_str = _split_malicious_vulnerable(final)
            row["human_malicious_labels"] = mal_str
            row["human_vulnerable_labels"] = vul_str
            human_merged += 1
            for lb in final:
                warnings.extend(validate_labels(lb, canonical, "Human", sid))

        # Merge VT labels
        vt_row = vts_data.get(sid)
        if vt_row:
            vt_labels = split_labels(vt_row.get("malicious_labels", ""))
            if vt_labels:
                mal_str, vul_str = _split_malicious_vulnerable(vt_labels)
                row["vt_malicious_labels"] = mal_str
                row["vt_vulnerable_labels"] = vul_str
                vt_merged += 1
                normalized_vt_labels = LABEL_SEPARATOR.join(vt_labels)
                warnings.extend(validate_labels(normalized_vt_labels, canonical, "VT", sid))

    root_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(root_csv, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=ROOT_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(root_rows)

    print(f"\nMerged into {root_csv}:")
    print(f"  Human labels: {human_merged} skills")
    print(f"  VT labels: {vt_merged} skills")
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
    has_human_mal = sum(1 for r in root_rows if r.get("human_malicious_labels", "").strip())
    has_human_vul = sum(1 for r in root_rows if r.get("human_vulnerable_labels", "").strip())
    has_vt_mal = sum(1 for r in root_rows if r.get("vt_malicious_labels", "").strip())
    has_vt_vul = sum(1 for r in root_rows if r.get("vt_vulnerable_labels", "").strip())
    has_semia_mal = sum(1 for r in root_rows if r.get("semia_malicious_labels", "").strip())
    has_semia_vul = sum(1 for r in root_rows if r.get("semia_vulnerable_labels", "").strip())
    print(f"\nCoverage:")
    print(f"  human_malicious_labels:    {has_human_mal}/{len(root_rows)}")
    print(f"  human_vulnerable_labels:   {has_human_vul}/{len(root_rows)}")
    print(f"  vt_malicious_labels:       {has_vt_mal}/{len(root_rows)}")
    print(f"  vt_vulnerable_labels:      {has_vt_vul}/{len(root_rows)}")
    print(f"  semia_malicious_labels:    {has_semia_mal}/{len(root_rows)}")
    print(f"  semia_vulnerable_labels:   {has_semia_vul}/{len(root_rows)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Aggregate human and VT labels into benchmark_root.csv")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT_CSV)
    parser.add_argument("--all-skills-scope", type=Path, default=DEFAULT_ALL_SKILLS_SCOPE)
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR)
    parser.add_argument("--issues", type=Path, default=DEFAULT_ISSUES_CSV)
    parser.add_argument("--vts", type=Path, default=DEFAULT_VTS_CSV)
    parser.add_argument("--malicious-labels", type=Path, default=DEFAULT_MALICIOUS_LABELS_FILE)
    parser.add_argument("--vulnerable-labels", type=Path, default=DEFAULT_VULNERABLE_LABELS_FILE)
    args = parser.parse_args()
    aggregate(args.root, args.all_skills_scope, args.skills_dir, args.issues, args.vts, args.malicious_labels, args.vulnerable_labels)


if __name__ == "__main__":
    main()
