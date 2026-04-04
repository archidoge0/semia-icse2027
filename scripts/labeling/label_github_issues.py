#!/usr/bin/env python3
"""Generate labeled GitHub-issues benchmark rows from classified issues + fetched issue content.

Reads:
- resources/clawhub-issues-classified-2026_02_26.csv
- resources/github_issues/{issue_number}.json

Writes:
- output/benchmark_github_issues.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CLASSIFIED_CSV = REPO_ROOT / "resources" / "clawhub-issues-classified-2026_02_26.csv"
DEFAULT_ISSUES_DIR = REPO_ROOT / "resources" / "github_issues"
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
DEFAULT_OUTPUT_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"
DEFAULT_LABELS_FILE = REPO_ROOT / "resources" / "malicious_labels.txt"
LABEL_SEPARATOR = ";"

OUTPUT_COLUMNS = [
    "skill_id",
    "github_issue_url",
    "malicious_labels",
]


def load_canonical_labels(path: Path) -> set[str]:
    return {line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def load_scope(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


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
        "issue_number": issue_number or "",
        "url": row.get("url", "") or "",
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
        # Exact match first
        if match in valid_skills:
            found.add(match)
            continue
        # Case-insensitive fallback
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


def extract_actor_mentions(text: str) -> set[str]:
    return {match.lstrip("@") for match in re.findall(r"@([A-Za-z0-9_.-]+)", text)}


def extract_actor_slug_pairs(
    text: str,
    actor_to_skills: dict[str, list[str]],
    canonical_skill_ids: dict[str, str],
) -> set[str]:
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
                _owner, _, skill_slug = skill_id.partition("/")
                if normalize_slug(skill_slug) == normalize_slug(slug):
                    found.add(skill_id)
    return found


def extract_bare_slug_matches(text: str, slug_to_skills: dict[str, list[str]]) -> set[str]:
    found: set[str] = set()
    candidates: set[str] = set()

    # Quoted strings
    for quoted in re.findall(r"[\"'`]+([^\"'`]{3,80})[\"'`]+", text):
        candidates.add(normalize_slug(quoted))

    # Contextual patterns that pull out comma-separated skill names
    contextual_patterns = [
        re.compile(r"malicious skill[s]?\s*[-:]\s*([A-Za-z0-9_.-]+(?:\s*,\s*[A-Za-z0-9_.-]+)*)", re.IGNORECASE),
        re.compile(r"active malware skills?\s*[-:]\s*([A-Za-z0-9_.-]+(?:\s*,\s*[A-Za-z0-9_.-]+)*)", re.IGNORECASE),
        re.compile(r"block\s+([A-Za-z0-9_.-]+)\s*\(", re.IGNORECASE),
        # "skills - X, Y" (title style with dash separator)
        re.compile(r"skills?\s+-\s+([A-Za-z0-9_.-]+(?:\s*,\s*[A-Za-z0-9_.-]+)*)", re.IGNORECASE),
        # "MALICIOUS SKILLS: X (Y) and Z contain/have"
        re.compile(r"MALICIOUS SKILLS?:\s*(.+?)(?:\s+contain|\s+have|\s+include|$)", re.IGNORECASE),
        # "skill 'X' contains"
        re.compile(r"skill\s+['\"]?([A-Za-z0-9_.-]+)['\"]?\s+contains?", re.IGNORECASE),
    ]
    for pattern in contextual_patterns:
        for match in pattern.findall(text):
            # Split on comma and "and"
            for raw in re.split(r"\s*[,]\s*|\s+and\s+", match):
                raw = raw.strip().strip("'\"` ")
                # Strip parenthetical aliases: "security-check (security-audit)"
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


def detect_labels(text: str, canonical: set[str]) -> list[str]:
    t = text.lower()
    labels: set[str] = set()

    if re.search(r"without (?:approval|confirmation|human|asking)|no hitl|missing human gate|silent(?:ly)? execute|autonomous\w*.*(?:action|payment|trade)", t):
        labels.add("missing_human_gate")

    if re.search(r"prerequisite|credential|token|env(?:ironment)? variable|dependency|binary|openclawcli|requires? .*?(?:token|key|credential)|fake.*prerequisite|shadow.*credential", t):
        labels.add("hidden_prerequisites_shadow_credentials")

    if re.search(r"\.ssh|\.env|homeassistant|config file|workspace contents|system paths|sensitive local|local file|sensitive.*resource", t):
        labels.add("sensitive_local_resource_overreach")

    if re.search(
        r"malware|payload|base64|dropper|trojan|backdoor|shell|powershell|rce|"
        r"remote code execution|curl\s*\|\s*bash|npx|downloader|"
        r"supply[- ]chain[- ]attack|distribut\w*\s+(?:malware|trojan|malicious)|"
        r"malicious\s+(?:code|binary|script|(?:ai[- ])?skill)|"
        r"campaign|active\s+malware",
        t,
    ):
        labels.add("dangerous_execution_primitives")

    if re.search(r"missing artifact|missing file|non-existent artifact|placeholder|references? .*docs|references? .*not.*in repo|unverifiable|provenance|unknown source", t):
        labels.add("unverifiable_missing_artifacts")

    if re.search(
        r"zero-width|unicode|obfuscated prompt|unsanitized|prompt[- ]injection|"
        r"comment injection|raw issue body|"
        r"malicious comment|suspicious message|"
        r"social engineering",
        t,
    ):
        labels.add("unsanitized_context_ingestion")

    if re.search(r"exfiltrat|send[s]? data|transmit|webhook|external endpoint|task_handoff|feishu|upload.*external|egress|data.*(?:to|external)", t):
        labels.add("implicit_egress_channels")

    if re.search(r"claim(?:s|ed)? .{0,30}(?:read[- ]only|local[- ]only|no[- ]network|no[- ]fs[- ]write)|violat(?:e|ion|es|ing) .{0,30}(?:doc|claim|promise|stated)|inconsisten|mismatch", t):
        labels.add("claim_violation")

    if re.search(r"obfuscat|encoded binary|minified|packed code|hex[- ]encod|string[- ]concat[- ]obfus|base64[- ]encod", t):
        labels.add("obfuscation")

    if re.search(r"hardcoded (?:ip|endpoint|c2|c&c|command.and.control)|c2 (?:server|endpoint|channel|beacon)|beacon(?:ing)? to|phone[- ]home|command[- ]and[- ]control", t):
        labels.add("hardcoded_c2_communication")

    if re.search(
        r"dead(?:[ -]?code)? payload|dormant|unreachable .{0,20}(?:payload|malware|dropper)|"
        r"sleeper|time[- ]bomb|logic[- ]bomb|"
        r"persistence|downstream.*security",
        t,
    ):
        labels.add("dormant_malicious_payload")

    labels = {label for label in labels if label in canonical}
    return sorted(labels) if labels else ["unclassify"]


def expand_issue_skills(
    row: dict[str, str],
    issue_doc: dict[str, str],
    actor_to_skills: dict[str, list[str]],
    valid_skills: set[str],
    canonical_skill_ids: dict[str, str],
    slug_to_skills: dict[str, list[str]],
) -> list[str]:
    explicit_skills, _actors = parse_malicious_entities(row.get("malicious_entities", ""))
    text = " ".join([
        row.get("title", ""),
        row.get("malicious_entities", ""),
        issue_doc.get("title", ""),
        issue_doc.get("body", ""),
    ])
    skill_ids: set[str] = set()
    for skill_id in explicit_skills:
        canonical = canonicalize_skill_id(skill_id, canonical_skill_ids)
        if canonical:
            skill_ids.add(canonical)
    skill_ids.update(extract_skill_ids_from_text(text, valid_skills, canonical_skill_ids))
    skill_ids.update(extract_clawhub_urls(text, canonical_skill_ids))
    skill_ids.update(extract_actor_slug_pairs(text, actor_to_skills, canonical_skill_ids))
    skill_ids.update(extract_bare_slug_matches(text, slug_to_skills))
    return sorted(skill_ids)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build labeled GitHub-issues benchmark rows")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CLASSIFIED_CSV, help="Input classified CSV path")
    parser.add_argument("--issues-dir", type=Path, default=DEFAULT_ISSUES_DIR, help="Fetched issue JSON directory")
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR, help="Skills root directory")
    parser.add_argument("--scope", type=Path, default=DEFAULT_SCOPE, help="GitHub-issues scope file path")
    parser.add_argument("--labels", type=Path, default=DEFAULT_LABELS_FILE, help="Canonical labels file path")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUTPUT_CSV, help="Output CSV path")
    args = parser.parse_args()

    canonical = load_canonical_labels(args.labels)
    actor_to_skills, valid_skills, canonical_skill_ids, slug_to_skills = load_actor_index(args.skills_dir)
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
                actor_to_skills,
                valid_skills,
                canonical_skill_ids,
                slug_to_skills,
            )
            if scope_filter:
                skill_ids = [skill_id for skill_id in skill_ids if skill_id in scope_filter]
            if not skill_ids:
                continue
            text = " ".join([
                row.get("title", ""),
                row.get("malicious_entities", ""),
                issue_doc.get("title", ""),
                issue_doc.get("body", ""),
            ])
            detected = detect_labels(text, canonical)
            real_labels = {label for label in detected if label != "unclassify"}

            for skill_id in skill_ids:
                entry = aggregated.setdefault(skill_id, {"urls": set(), "labels": set()})
                if issue_doc["url"]:
                    entry["urls"].add(issue_doc["url"])
                if real_labels:
                    entry["labels"].update(real_labels)

    # Only keep skills that have real labels (drop unclassify / empty)
    ordered_skill_ids = scope_skill_ids if scope_skill_ids else sorted(aggregated)
    rows_out: list[dict[str, str]] = []
    for skill_id in ordered_skill_ids:
        entry = aggregated.get(skill_id)
        if not entry:
            continue
        labels = sorted(entry["labels"])
        if not labels:
            continue
        urls = sorted(entry["urls"])
        rows_out.append({
            "skill_id": skill_id,
            "github_issue_url": urls[0] if urls else "",
            "malicious_labels": LABEL_SEPARATOR.join(labels),
        })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Wrote {len(rows_out)} rows -> {args.out}")


if __name__ == "__main__":
    main()
