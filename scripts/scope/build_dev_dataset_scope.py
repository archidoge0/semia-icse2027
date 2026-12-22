#!/usr/bin/env python3
"""Regenerate scope/dev_dataset.scope from the ClawHub security issues.

Development dataset policy (2026-11-07): the development set is exactly the
set of skills named in the 219 security-related ClawHub issues (snapshot
2026-02-26) that the risk taxonomy was derived from:
  - the 24 maintainer-confirmed malicious skills (scope/github_issues.scope);
  - the author-disputed benign skills in
    resources/clawhub-contested-skills-2026_02_26.csv, written as owner/slug.
    Rows without an owner are resolved against the Stage 1 corpus by slug;
    every corpus skill with that slug is kept.
Skills whose files are not in the local snapshot (resources/skills/skills/
<owner>/<slug>) could not be downloaded and are dropped.
The evaluation sample (scripts/scope/build_vt_stratified_scope.py) excludes
every skill listed here.

Usage:
  uv run python scripts/scope/build_dev_dataset_scope.py
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
GITHUB_ISSUES_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
CONTESTED_CSV = REPO_ROOT / "resources" / "clawhub-contested-skills-2026_02_26.csv"
STAGE_DIR = REPO_ROOT / "output" / "stages" / "vt_dataset"
SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
OUT = REPO_ROOT / "scope" / "dev_dataset.scope"


def read_scope(path: Path) -> list[str]:
    return [
        line.strip()
        for line in path.read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def main() -> None:
    by_slug: dict[str, list[str]] = {}
    for skill_dir in sorted(STAGE_DIR.iterdir()):
        f = skill_dir / "stage1_semantic_units.json"
        if f.exists():
            sid = json.loads(f.read_text())["skill_id"]
            by_slug.setdefault(sid.split("/", 1)[1], []).append(sid)

    malicious = read_scope(GITHUB_ISSUES_SCOPE)
    benign: list[str] = []
    unresolved: list[str] = []
    with open(CONTESTED_CSV, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["owner"]:
                benign.append(f'{row["owner"]}/{row["slug"]}')
            elif row["slug"] in by_slug:
                benign.extend(by_slug[row["slug"]])
            else:
                unresolved.append(row["slug"])
    benign = sorted(set(benign) - set(malicious))
    def local(sid: str) -> bool:
        return (SKILLS_DIR / sid).is_dir()
    dropped = [sid for sid in malicious + benign if not local(sid)]
    malicious = [sid for sid in malicious if local(sid)]
    benign = [sid for sid in benign if local(sid)]
    OUT.write_text("\n".join(malicious + benign) + "\n")
    print(f"malicious: {len(malicious)}  benign: {len(benign)}  → {OUT}")
    print(f"dropped (no local files): {len(dropped)}")
    for s in dropped:
        print("  ", s)
    print(f"unresolved contested slugs (no owner, not in corpus): {len(unresolved)}")
    for s in unresolved:
        print("  ", s)


if __name__ == "__main__":
    main()
