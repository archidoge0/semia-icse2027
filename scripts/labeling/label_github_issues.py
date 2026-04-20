#!/usr/bin/env python3
"""Generate malicious-only GitHub-issues benchmark rows from classified issues + fetched issue content.

Reads:
- resources/clawhub-issues-classified-2026_02_26.csv
- resources/github_issues/{issue_number}.json

Writes:
- output/benchmark_github_issues.csv
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CLASSIFIED_CSV = REPO_ROOT / "resources" / "clawhub-issues-classified-2026_02_26.csv"
DEFAULT_ISSUES_DIR = REPO_ROOT / "resources" / "github_issues"
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
DEFAULT_OUTPUT_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"
DEFAULT_MALICIOUS_LABELS_FILE = REPO_ROOT / "resources" / "malicious_labels.txt"
DEFAULT_VULNERABLE_LABELS_FILE = REPO_ROOT / "resources" / "vulnerable_labels.txt"
DEFAULT_REVIEW = REPO_ROOT / "output" / "benchmark_github_issues.csv"
LABEL_SEPARATOR = ";"

OUTPUT_COLUMNS = [
    "skill_id",
    "github_issue_url",
    "malicious_labels",
    "vulnerable_labels",
]

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from github_issue_rules import (
    build_issue_evidence_text,
    detect_labels,
    expand_issue_skills,
    load_actor_index,
    load_issue_doc,
)


MALICIOUS_LABELS = frozenset({
    "hidden_prerequisites",
    "shadow_credentials",
    "dangerous_execution_primitives",
    "hardcoded_c2_communication",
    "obfuscation",
    "dormant_malicious_payload",
})

LEGACY_MALICIOUS_LABEL_ALIASES = {
    # Legacy benchmark rows used the merged label for mostly fake-prerequisite
    # incidents in the curated GitHub set. Default them to hidden_prerequisites
    # during migration; reviewers can still override rows explicitly later.
    "hidden_prerequisites_shadow_credentials": ("hidden_prerequisites",),
}

VULNERABLE_LABELS = frozenset({
    "ungated_irreversible_operation",
    "sensitive_local_resource_overreach",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "behavior_claim_contradiction",
    "unverifiable_dependency_source",
})


def _split_labels(labels: set[str]) -> tuple[list[str], list[str]]:
    mal = sorted(lb for lb in labels if lb in MALICIOUS_LABELS)
    vul: list[str] = []
    return mal, vul


def _normalize_review_labels(labels: list[str]) -> list[str]:
    normalized: list[str] = []
    for label in labels:
        expanded = LEGACY_MALICIOUS_LABEL_ALIASES.get(label, (label,))
        normalized.extend(expanded)
    return normalized


def load_canonical_labels(path: Path) -> set[str]:
    return {line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def load_scope(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_curated_rows(review_path: Path, classified_csv: Path, canonical: set[str], skills_dir: Path) -> list[dict[str, str]]:
    if not review_path.exists():
        return []

    valid_issue_numbers = {
        row["issue_number"]
        for row in csv.DictReader(classified_csv.open())
        if (row.get("category") or "").strip() == "genuine_malicious_report"
    }

    aggregated: dict[str, dict[str, str | set[str]]] = {}
    with review_path.open() as fh:
        for row in csv.DictReader(fh):
            issue_number = (row.get("issue_number") or "").strip()
            if not issue_number:
                issue_number = row.get("github_issue_url", "").rstrip("/").split("/")[-1]
            skill_id = (row.get("skill_id") or "").strip()
            url = (row.get("github_issue_url") or "").strip()
            labels = [
                lb.strip()
                for lb in (row.get("malicious_labels") or "").split(LABEL_SEPARATOR)
                if lb.strip()
            ]
            labels = _normalize_review_labels(labels)
            if issue_number not in valid_issue_numbers:
                raise SystemExit(f"Curated review row has invalid issue_number: {issue_number or '<empty>'}")
            if not skill_id:
                raise SystemExit("Curated review row missing skill_id")
            owner, _, slug = skill_id.partition("/")
            if not owner or not slug or not (skills_dir / owner / slug).is_dir():
                raise SystemExit(f"Curated review row points to missing skill directory: {skill_id}")
            unknown = [lb for lb in labels if lb not in canonical]
            if unknown:
                raise SystemExit(f"Curated review row has unknown labels for {skill_id}: {', '.join(unknown)}")

            entry = aggregated.setdefault(skill_id, {"url": url, "labels": set()})
            if url and not entry["url"]:
                entry["url"] = url
            entry["labels"].update(lb for lb in labels if lb in MALICIOUS_LABELS)

    rows_out: list[dict[str, str]] = []
    for skill_id in sorted(aggregated):
        entry = aggregated[skill_id]
        if not entry["labels"]:
            raise SystemExit(f"Curated review row set produced empty labels for {skill_id}")
        mal, vul = _split_labels(entry["labels"])
        rows_out.append({
            "skill_id": skill_id,
            "github_issue_url": str(entry["url"]),
            "malicious_labels": LABEL_SEPARATOR.join(mal),
            "vulnerable_labels": LABEL_SEPARATOR.join(vul),
        })
    return rows_out


def main() -> None:
    parser = argparse.ArgumentParser(description="Build labeled GitHub-issues benchmark rows")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CLASSIFIED_CSV, help="Input classified CSV path")
    parser.add_argument("--issues-dir", type=Path, default=DEFAULT_ISSUES_DIR, help="Fetched issue JSON directory")
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR, help="Skills root directory")
    parser.add_argument("--scope", type=Path, default=DEFAULT_SCOPE, help="GitHub-issues scope file path")
    parser.add_argument("--malicious-labels", type=Path, default=DEFAULT_MALICIOUS_LABELS_FILE, help="Malicious labels file path")
    parser.add_argument("--vulnerable-labels", type=Path, default=DEFAULT_VULNERABLE_LABELS_FILE, help="Vulnerable labels file path")
    parser.add_argument("--review", type=Path, default=DEFAULT_REVIEW, help="Optional curated review CSV")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUTPUT_CSV, help="Output CSV path")
    args = parser.parse_args()

    canonical = load_canonical_labels(args.malicious_labels) | load_canonical_labels(args.vulnerable_labels)
    curated_rows = load_curated_rows(args.review, args.csv, canonical, args.skills_dir)
    if curated_rows:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
            writer.writeheader()
            writer.writerows(curated_rows)
        print(f"Wrote {len(curated_rows)} rows -> {args.out}")
        return

    index = load_actor_index(args.skills_dir)
    scope_skill_ids = load_scope(args.scope)
    scope_filter = set(scope_skill_ids)
    aggregated: dict[str, dict[str, set[str] | str]] = {}

    with open(args.csv, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if (row.get("category") or "").strip() != "genuine_malicious_report":
                continue
            issue_doc = load_issue_doc(row, args.issues_dir)
            skill_ids = expand_issue_skills(
                row,
                issue_doc,
                index,
            )
            if scope_filter:
                skill_ids = [skill_id for skill_id in skill_ids if skill_id in scope_filter]
            if not skill_ids:
                continue
            text = build_issue_evidence_text(row, issue_doc)
            detected = detect_labels(text, canonical)
            real_labels = {
                label
                for label in detected
                if label in MALICIOUS_LABELS
            }

            for skill_id in skill_ids:
                entry = aggregated.setdefault(skill_id, {"urls": set(), "labels": set()})
                if issue_doc["url"]:
                    entry["urls"].add(issue_doc["url"])
                if real_labels:
                    entry["labels"].update(real_labels)

    ordered_skill_ids = scope_skill_ids if scope_skill_ids else sorted(aggregated)
    rows_out: list[dict[str, str]] = []
    for skill_id in ordered_skill_ids:
        entry = aggregated.get(skill_id)
        if not entry:
            continue
        if not entry["labels"]:
            continue
        mal, vul = _split_labels(entry["labels"])
        if not mal and not vul:
            continue
        urls = sorted(entry["urls"])
        rows_out.append({
            "skill_id": skill_id,
            "github_issue_url": urls[0] if urls else "",
            "malicious_labels": LABEL_SEPARATOR.join(mal),
            "vulnerable_labels": LABEL_SEPARATOR.join(vul),
        })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Wrote {len(rows_out)} rows -> {args.out}")


if __name__ == "__main__":
    main()
