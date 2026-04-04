#!/usr/bin/env python3
"""Build a full GitHub-issues scope from classified malicious reports.

Inputs:
- resources/clawhub-issues-classified-2026_02_26.csv
- resources/github_issues/{issue_number}.json
- resources/skills/skills/

Output:
- scope/github_issues.scope

The scope is the union of skills explicitly referenced in genuine malicious reports
(via malicious_entities field, owner/slug patterns, clawhub URLs, slug-by-actor
pairs, and bare slug matches in issue title/body).
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV = REPO_ROOT / "resources" / "clawhub-issues-classified-2026_02_26.csv"
DEFAULT_ISSUES_DIR = REPO_ROOT / "resources" / "github_issues"
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_OUT = REPO_ROOT / "scope" / "github_issues.scope"


def normalize_slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def load_actor_index(skills_dir: Path) -> tuple[dict[str, list[str]], set[str], dict[str, str], dict[str, list[str]]]:
    actor_to_skills: dict[str, list[str]] = {}
    all_skills: set[str] = set()
    canonical_skill_ids: dict[str, str] = {}
    slug_to_skills: dict[str, list[str]] = {}
    if not skills_dir.is_dir():
        return actor_to_skills, all_skills, canonical_skill_ids, slug_to_skills

    for owner_dir in sorted(skills_dir.iterdir()):
        if not owner_dir.is_dir():
            continue
        skills: list[str] = []
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            skill_id = f"{owner_dir.name}/{slug_dir.name}"
            skills.append(skill_id)
            all_skills.add(skill_id)
            canonical_skill_ids[skill_id.lower()] = skill_id
            slug_to_skills.setdefault(normalize_slug(slug_dir.name), []).append(skill_id)
        actor_to_skills[owner_dir.name.lower()] = skills
    return actor_to_skills, all_skills, canonical_skill_ids, slug_to_skills


def parse_issue_number(url: str) -> str | None:
    match = re.search(r"/issues/(\d+)/?$", (url or "").strip())
    return match.group(1) if match else None


def load_issue_doc(row: dict[str, str], issues_dir: Path) -> dict[str, str]:
    issue_number = parse_issue_number(row.get("url", ""))
    title = row.get("title", "") or ""
    body = ""
    if issue_number:
        path = issues_dir / f"{issue_number}.json"
        if path.exists():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                title = data.get("title") or title
                body = data.get("body") or ""
            except json.JSONDecodeError:
                pass
    return {
        "title": title,
        "body": body,
    }


def parse_malicious_entities(raw: str) -> tuple[set[str], set[str]]:
    explicit_skills: set[str] = set()
    actors: set[str] = set()
    if not raw.strip():
        return explicit_skills, actors

    for part in raw.split(";"):
        section = part.strip()
        if not section or ":" not in section:
            continue
        key, value = section.split(":", 1)
        items = [item.strip() for item in value.split(",") if item.strip()]
        if key.strip() == "skills":
            explicit_skills.update(items)
        elif key.strip() == "actors":
            for item in items:
                actor = item.strip().lstrip("@")
                if actor.startswith("u/"):
                    actor = actor[2:]
                if actor:
                    actors.add(actor)

    return explicit_skills, actors


def canonicalize_skill_id(skill_id: str, canonical_skill_ids: dict[str, str]) -> str | None:
    if not skill_id:
        return None
    return canonical_skill_ids.get(skill_id.lower())


def extract_skill_ids_from_text(
    text: str,
    valid_skills: set[str],
    canonical_skill_ids: dict[str, str],
) -> set[str]:
    pattern = re.compile(r"\b([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)\b")
    found: set[str] = set()
    for match in pattern.findall(text):
        if match in valid_skills:
            found.add(match)
            continue
        canonical = canonical_skill_ids.get(match.lower())
        if canonical:
            found.add(canonical)
    return found


def extract_clawhub_urls(text: str, canonical_skill_ids: dict[str, str]) -> set[str]:
    pattern = re.compile(r"https?://(?:www\.)?clawhub\.ai/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)", re.IGNORECASE)
    found: set[str] = set()
    for owner, slug in pattern.findall(text):
        canonical = canonicalize_skill_id(f"{owner}/{slug}", canonical_skill_ids)
        if canonical:
            found.add(canonical)
    return found


def extract_actor_slug_pairs(text: str, actor_to_skills: dict[str, list[str]], canonical_skill_ids: dict[str, str]) -> set[str]:
    found: set[str] = set()
    pair_patterns = [
        re.compile(r"(?:skill|skills?)\s+[\"'`]?([A-Za-z0-9_.-]+)[\"'`]?\s+by\s+([A-Za-z0-9_.-]+)", re.IGNORECASE),
        re.compile(r"([A-Za-z0-9_.-]+)\s+by\s+([A-Za-z0-9_.-]+)", re.IGNORECASE),
    ]
    for pattern in pair_patterns:
        for slug, actor in pattern.findall(text):
            actor_norm = actor.lower().lstrip("@")
            canonical = canonicalize_skill_id(f"{actor}/{slug}", canonical_skill_ids)
            if canonical:
                found.add(canonical)
                continue
            actor_skills = actor_to_skills.get(actor_norm, [])
            for skill_id in actor_skills:
                owner, _, skill_slug = skill_id.partition("/")
                if normalize_slug(skill_slug) == normalize_slug(slug):
                    found.add(skill_id)
    return found


def extract_bare_slug_matches(text: str, slug_to_skills: dict[str, list[str]]) -> set[str]:
    found: set[str] = set()
    candidates: set[str] = set()

    for quoted in re.findall(r"[\"'`]+([^\"'`]{3,80})[\"'`]+", text):
        candidates.add(normalize_slug(quoted))

    contextual_patterns = [
        re.compile(r"malicious skill[s]?\s*[-:]\s*([A-Za-z0-9_.-]+(?:\s*,\s*[A-Za-z0-9_.-]+)*)", re.IGNORECASE),
        re.compile(r"active malware skills?\s*[-:]\s*([A-Za-z0-9_.-]+(?:\s*,\s*[A-Za-z0-9_.-]+)*)", re.IGNORECASE),
        re.compile(r"block\s+([A-Za-z0-9_.-]+)\s*\(", re.IGNORECASE),
        re.compile(r"skills?\s+-\s+([A-Za-z0-9_.-]+(?:\s*,\s*[A-Za-z0-9_.-]+)*)", re.IGNORECASE),
        re.compile(r"MALICIOUS SKILLS?:\s*(.+?)(?:\s+contain|\s+have|\s+include|$)", re.IGNORECASE),
        re.compile(r"skill\s+['\"]?([A-Za-z0-9_.-]+)['\"]?\s+contains?", re.IGNORECASE),
    ]
    for pattern in contextual_patterns:
        for match in pattern.findall(text):
            for raw in re.split(r"\s*[,]\s*|\s+and\s+", match):
                raw = raw.strip().strip("'\"` ")
                paren = re.match(r"([A-Za-z0-9_.-]+)\s*\(([A-Za-z0-9_.-]+)\)", raw)
                if paren:
                    candidates.add(normalize_slug(paren.group(1)))
                    candidates.add(normalize_slug(paren.group(2)))
                elif raw:
                    candidates.add(normalize_slug(raw))

    for candidate in candidates:
        matches = slug_to_skills.get(candidate, [])
        if len(matches) == 1:
            found.add(matches[0])
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description="Build full GitHub-issues scope from genuine malicious reports")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Input CSV path")
    parser.add_argument("--issues-dir", type=Path, default=DEFAULT_ISSUES_DIR, help="Fetched issue JSON directory")
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR, help="Skills root directory")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output scope file path")
    args = parser.parse_args()

    actor_to_skills, valid_skills, canonical_skill_ids, slug_to_skills = load_actor_index(args.skills_dir)
    selected: set[str] = set()

    with open(args.csv, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if (row.get("category") or "").strip() != "genuine_malicious_report":
                continue
            issue_doc = load_issue_doc(row, args.issues_dir)
            explicit_skills, actors = parse_malicious_entities(row.get("malicious_entities", ""))

            for skill_id in explicit_skills:
                canonical = canonicalize_skill_id(skill_id, canonical_skill_ids)
                if canonical:
                    selected.add(canonical)

            text = " ".join([
                row.get("title", ""),
                row.get("malicious_entities", ""),
                issue_doc.get("title", ""),
                issue_doc.get("body", ""),
            ])
            selected.update(extract_skill_ids_from_text(text, valid_skills, canonical_skill_ids))
            selected.update(extract_clawhub_urls(text, canonical_skill_ids))
            selected.update(extract_actor_slug_pairs(text, actor_to_skills, canonical_skill_ids))
            selected.update(extract_bare_slug_matches(text, slug_to_skills))

    ordered = sorted(selected)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(ordered) + "\n", encoding="utf-8")
    print(f"Wrote {len(ordered)} skills -> {args.out}")


if __name__ == "__main__":
    main()
