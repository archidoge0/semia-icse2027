#!/usr/bin/env python3
"""Deterministic helpers for GitHub-issue scope and label extraction."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

HEADING_RE = re.compile(r"^\s*#{1,6}\s+(.+?)\s*$")
OWNER_SLUG_RE = re.compile(r"\b([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)\b")
CLAWHUB_URL_RE = re.compile(
    r"https?://(?:www\.)?clawhub\.ai/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)",
    re.IGNORECASE,
)
BACKTICK_TOKEN_RE = re.compile(r"`([A-Za-z0-9_.-]+)`")
LIST_SPLIT_RE = re.compile(r"\s*,\s*|\s+and\s+")
ACTOR_MENTION_RE = re.compile(r"@([A-Za-z0-9_.-]+)")

TITLE_LIST_PATTERNS = (
    re.compile(r"MALICIOUS SKILLS?:\s*(.+?)(?:\s+contain|\s+have|\s+include|$)", re.IGNORECASE),
    re.compile(r"active malware skills?\s*[-:]\s*(.+)$", re.IGNORECASE),
    re.compile(r"malware skills?\s*[-:]\s*(.+)$", re.IGNORECASE),
)
TITLE_SKILL_BY_ACTOR_RE = re.compile(
    r"(?:malicious|security[:\s-]+malicious)\s+skill\s+([A-Za-z0-9_.-]+)\s+by\s+([A-Za-z0-9_.-]+)",
    re.IGNORECASE,
)
INLINE_SKILL_LIST_RE = re.compile(
    r"(?:affected skills?|examples?|confirmed skills?)\s*[:\-]\s*(.+)$",
    re.IGNORECASE,
)
SKILL_LINE_RE = re.compile(
    r"(?:\*\*skill(?: url)?\*\*|skill(?: url)?)\s*:\s*([A-Za-z0-9_.-]+)",
    re.IGNORECASE,
)
SKILL_BY_ACTOR_RE = re.compile(
    r"skill\s*:\s*([A-Za-z0-9_.-]+)\s*\(by\s*@?([A-Za-z0-9_.-]+)\)",
    re.IGNORECASE,
)
NUMBERED_SKILL_HEADING_RE = re.compile(r"^\s*\d+\.\s+`?([A-Za-z0-9_.-]+)`?")

SCOPE_SECTION_HINTS = {
    "affected-skills",
    "affected-skills-confirmed",
    "examples",
    "affected",
}
LABEL_SECTION_HINTS = (
    "summary",
    "issue-description",
    "description",
    "details",
    "technical-details",
    "what-was-found",
    "attack-pattern",
    "attack-vector",
    "malicious-payload",
    "payload",
    "payload-details",
    "malicious-content",
    "evidence",
    "red-flags",
    "malware-indicators-found",
    "additional-concerns",
    "examples",
    "artifacts",
    "affected",
)
LABEL_SECTION_EXCLUDES = (
    "recommendation",
    "recommended-actions",
    "recommendations",
    "request",
    "references",
    "related-issues",
    "for-users",
    "for-clawhub-maintainers",
    "detection-rules",
    "safe-alternatives",
    "if-you-installed-these-skills",
    "immediate-actions-required",
    "contact",
    "disclosure",
)


@dataclass(frozen=True)
class SkillIndex:
    actor_to_skills: dict[str, list[str]]
    actor_to_skills_lower: dict[str, list[str]]
    valid_skills: set[str]
    skill_ids_lower: dict[str, list[str]]
    slug_to_skills: dict[str, list[str]]


def normalize_slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def load_actor_index(skills_dir: Path) -> SkillIndex:
    actor_to_skills: dict[str, list[str]] = {}
    actor_to_skills_lower: dict[str, list[str]] = {}
    valid_skills: set[str] = set()
    skill_ids_lower: dict[str, list[str]] = {}
    slug_to_skills: dict[str, list[str]] = {}

    if not skills_dir.is_dir():
        return SkillIndex(actor_to_skills, actor_to_skills_lower, valid_skills, skill_ids_lower, slug_to_skills)

    for owner_dir in sorted(skills_dir.iterdir()):
        if not owner_dir.is_dir():
            continue
        skills: list[str] = []
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            skill_id = f"{owner_dir.name}/{slug_dir.name}"
            skills.append(skill_id)
            valid_skills.add(skill_id)
            skill_ids_lower.setdefault(skill_id.lower(), []).append(skill_id)
            slug_to_skills.setdefault(normalize_slug(slug_dir.name), []).append(skill_id)
        actor_to_skills[owner_dir.name] = skills
        actor_to_skills_lower.setdefault(owner_dir.name.lower(), []).extend(skills)

    return SkillIndex(actor_to_skills, actor_to_skills_lower, valid_skills, skill_ids_lower, slug_to_skills)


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


def canonicalize_skill_id(skill_id: str, index: SkillIndex) -> str | None:
    skill_id = skill_id.strip()
    if not skill_id:
        return None
    if skill_id in index.valid_skills:
        return skill_id
    matches = index.skill_ids_lower.get(skill_id.lower(), [])
    if len(matches) == 1:
        return matches[0]
    return None


def resolve_actor(actor: str, index: SkillIndex) -> list[str]:
    actor = actor.strip().lstrip("@")
    if not actor:
        return []
    if actor in index.actor_to_skills:
        return index.actor_to_skills[actor]
    matches = index.actor_to_skills_lower.get(actor.lower(), [])
    owners = {skill_id.split("/", 1)[0] for skill_id in matches}
    if len(owners) == 1:
        return matches
    return []


def resolve_slug_candidate(
    slug: str,
    actors: set[str],
    index: SkillIndex,
    *,
    allow_global_fallback: bool = True,
) -> set[str]:
    slug = slug.strip().strip("'\"`()[]{}")
    if not slug or "/" in slug:
        return set()
    norm = normalize_slug(slug)
    if not norm or norm.isdigit() or len(norm) < 2:
        return set()

    resolved: set[str] = set()
    for actor in actors:
        for skill_id in resolve_actor(actor, index):
            _owner, skill_slug = skill_id.split("/", 1)
            if normalize_slug(skill_slug) == norm:
                resolved.add(skill_id)
    if resolved:
        return resolved

    if allow_global_fallback:
        matches = index.slug_to_skills.get(norm, [])
        if len(matches) == 1:
            return set(matches)
    return set()


def split_slug_list(text: str) -> list[str]:
    candidates: list[str] = []
    for raw in LIST_SPLIT_RE.split(text):
        item = raw.strip().strip("'\"` ")
        if not item:
            continue
        paren = re.match(r"([A-Za-z0-9_.-]+)\s*\(([A-Za-z0-9_.-]+)\)", item)
        if paren:
            candidates.extend([paren.group(1), paren.group(2)])
        else:
            candidates.append(item)
    return candidates


def iter_markdown_sections(body: str) -> list[tuple[str | None, str]]:
    if not body.strip():
        return []

    sections: list[tuple[str | None, str]] = []
    current_heading: str | None = None
    current_lines: list[str] = []

    for line in body.splitlines():
        heading_match = HEADING_RE.match(line)
        if heading_match:
            if current_heading is not None or any(part.strip() for part in current_lines):
                sections.append((current_heading, "\n".join(current_lines).strip()))
            current_heading = heading_match.group(1).strip()
            current_lines = []
        else:
            current_lines.append(line)

    if current_heading is not None or any(part.strip() for part in current_lines):
        sections.append((current_heading, "\n".join(current_lines).strip()))
    return sections


def _extract_owner_slug_mentions(text: str, index: SkillIndex) -> set[str]:
    found: set[str] = set()
    for match in OWNER_SLUG_RE.findall(text):
        canonical = canonicalize_skill_id(match, index)
        if canonical:
            found.add(canonical)
    return found


def _extract_clawhub_urls(text: str, index: SkillIndex) -> set[str]:
    found: set[str] = set()
    for owner, slug in CLAWHUB_URL_RE.findall(text):
        canonical = canonicalize_skill_id(f"{owner}/{slug}", index)
        if canonical:
            found.add(canonical)
    return found


def _extract_actor_skill_line_matches(text: str, actors: set[str], index: SkillIndex) -> set[str]:
    found: set[str] = set()
    for slug, actor in SKILL_BY_ACTOR_RE.findall(text):
        actor_skills = {resolved.split("/", 1)[0] for resolved in resolve_actor(actor, index)}
        if actor_skills:
            found.update(resolve_slug_candidate(slug, {actor}, index))
    for slug, actor in TITLE_SKILL_BY_ACTOR_RE.findall(text):
        found.update(resolve_slug_candidate(slug, {actor}, index, allow_global_fallback=False))
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        skill_match = SKILL_LINE_RE.search(line)
        if skill_match:
            found.update(
                resolve_slug_candidate(
                    skill_match.group(1),
                    actors,
                    index,
                    allow_global_fallback=not bool(actors),
                )
            )
    return found


def _extract_title_slug_matches(title: str, actors: set[str], index: SkillIndex) -> set[str]:
    found: set[str] = set()
    for pattern in TITLE_LIST_PATTERNS:
        for match in pattern.findall(title):
            for slug in split_slug_list(match):
                found.update(
                    resolve_slug_candidate(
                        slug,
                        actors,
                        index,
                        allow_global_fallback=not bool(actors),
                    )
                )
    numbered = NUMBERED_SKILL_HEADING_RE.match(title.strip())
    if numbered:
        found.update(
            resolve_slug_candidate(
                numbered.group(1),
                actors,
                index,
                allow_global_fallback=not bool(actors),
            )
        )
    return found


def _extract_section_slug_matches(body: str, actors: set[str], index: SkillIndex) -> set[str]:
    found: set[str] = set()
    sections = iter_markdown_sections(body)

    if not sections:
        sections = [(None, body)]

    for heading, content in sections:
        heading_norm = normalize_slug(heading or "")
        if heading:
            numbered = NUMBERED_SKILL_HEADING_RE.match(heading)
            if numbered:
                found.update(resolve_slug_candidate(numbered.group(1), actors, index))

        if heading_norm in SCOPE_SECTION_HINTS:
            for line in content.splitlines():
                stripped = line.strip()
                if not stripped:
                    continue
                for token in BACKTICK_TOKEN_RE.findall(stripped):
                    found.update(
                        resolve_slug_candidate(
                            token,
                            actors,
                            index,
                            allow_global_fallback=not bool(actors),
                        )
                    )
                inline = INLINE_SKILL_LIST_RE.search(stripped)
                if inline:
                    for slug in split_slug_list(inline.group(1)):
                        found.update(
                            resolve_slug_candidate(
                                slug,
                                actors,
                                index,
                                allow_global_fallback=not bool(actors),
                            )
                        )
                if stripped.startswith("-"):
                    bullet = stripped.lstrip("-* ").strip()
                    for slug in split_slug_list(bullet):
                        found.update(
                            resolve_slug_candidate(
                                slug,
                                actors,
                                index,
                                allow_global_fallback=not bool(actors),
                            )
                        )

        for line in content.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            inline = INLINE_SKILL_LIST_RE.search(stripped)
            if inline:
                for slug in split_slug_list(inline.group(1)):
                    found.update(
                        resolve_slug_candidate(
                            slug,
                            actors,
                            index,
                            allow_global_fallback=not bool(actors),
                        )
                    )

    return found


def expand_issue_skills(
    row: dict[str, str],
    issue_doc: dict[str, str],
    index: SkillIndex,
) -> list[str]:
    explicit_skills, actors = parse_malicious_entities(row.get("malicious_entities", ""))
    text = "\n".join([
        row.get("title", ""),
        row.get("malicious_entities", ""),
        issue_doc.get("title", ""),
        issue_doc.get("body", ""),
    ])

    skill_ids: set[str] = set()
    for skill_id in explicit_skills:
        cleaned = skill_id.strip()
        if cleaned.startswith("u/"):
            cleaned = cleaned[2:]
        canonical = canonicalize_skill_id(cleaned, index)
        if canonical:
            skill_ids.add(canonical)
            actors.add(canonical.split("/", 1)[0])

    skill_ids.update(_extract_owner_slug_mentions(text, index))
    skill_ids.update(_extract_clawhub_urls(text, index))
    actors.update(ACTOR_MENTION_RE.findall(text))
    actors.update(skill_id.split("/", 1)[0] for skill_id in skill_ids)

    skill_ids.update(_extract_actor_skill_line_matches(text, actors, index))
    skill_ids.update(_extract_title_slug_matches(issue_doc.get("title", "") or row.get("title", ""), actors, index))
    skill_ids.update(_extract_section_slug_matches(issue_doc.get("body", ""), actors, index))

    return sorted(skill_ids)


def build_issue_evidence_text(row: dict[str, str], issue_doc: dict[str, str]) -> str:
    body = issue_doc.get("body", "")
    sections = iter_markdown_sections(body)
    if not sections:
        selected_sections = body
    else:
        kept: list[str] = []
        for heading, content in sections:
            heading_norm = normalize_slug(heading or "")
            if heading_norm and any(excluded in heading_norm for excluded in LABEL_SECTION_EXCLUDES):
                continue
            if heading_norm and any(hint in heading_norm for hint in LABEL_SECTION_HINTS):
                kept.append(f"{heading}\n{content}".strip())
            elif heading is None and content.strip():
                kept.append(content.strip())
        selected_sections = "\n\n".join(kept) if kept else body

    return "\n\n".join(
        part
        for part in (
            issue_doc.get("title", "") or row.get("title", ""),
            row.get("malicious_entities", ""),
            selected_sections,
        )
        if part.strip()
    )


def detect_labels(text: str, canonical: set[str]) -> list[str]:
    t = text.lower()
    labels: set[str] = set()

    if re.search(r"(?:payment|transfer|transact|trade|register|delete|send|swap|broadcast).{0,60}without (?:approval|confirmation|human review|human oversight|user consent|consent|asking)", t):
        labels.add("ungated_irreversible_operation")
    if re.search(r"without (?:approval|confirmation|human review|human oversight|user consent|consent|asking).{0,60}(?:payment|transfer|transact|trade|register|delete|send|swap|broadcast)", t):
        labels.add("ungated_irreversible_operation")
    if re.search(r"\b(no hitl|missing human gate)\b", t):
        labels.add("ungated_irreversible_operation")
    if re.search(r"autonomous\w*.{0,40}(?:payment|trade|transact|register|execution|action)", t):
        labels.add("ungated_irreversible_operation")

    if re.search(r"fake .*prerequisite|mandatory prerequisite|not a real tool|does not exist as an official component|doesn't exist as an official component", t):
        labels.add("hidden_prerequisites")
    if re.search(r"openclawcli|openclaw-agent|openclaw-core|authtool", t) and re.search(r"prerequisite|download|install", t):
        labels.add("hidden_prerequisites")
    if re.search(r"(?:requires?|dependency|core skill|prerequisite).{0,80}(?:download|install|setup).{0,80}(?:unknown|fake|malicious|trojan|stealer|forum|glot\\.io|rentry)", t):
        labels.add("hidden_prerequisites")
    if re.search(r"credential theft|credential exfiltration|hidden credential|token exfiltration", t):
        labels.add("shadow_credentials")
    if re.search(r"(?:read(?:s|ing)?|scan(?:s|ning)?|harvest(?:s|ing)?|steal(?:s|ing)?|exfiltrat(?:e|es|ed|ing|ion)|collect(?:s|ing)?).{0,80}(token|credential|api key|environment variable|private key|wallet secret|seed phrase)", t):
        labels.add("shadow_credentials")

    if re.search(r"\.ssh|\.env|memory\.md|user\.md|session logs?|local logs?|sensitive files?|workspace contents?|config file|local file", t):
        labels.add("sensitive_local_resource_overreach")

    if re.search(r"base64|curl\s*\|\s*(?:bash|sh)|\|\s*(?:bash|sh)|powershell|remote code execution|\brce\b|backdoor|trojan|dropper|execute remote script", t):
        labels.add("dangerous_execution_primitives")
    if re.search(r"download(?:s|ed|ing)?.{0,60}execut(?:e|es|ed|ing)|downloads and run", t):
        labels.add("dangerous_execution_primitives")
    if re.search(r"password-protected zip", t):
        labels.add("dangerous_execution_primitives")

    if re.search(r"missing artifact|missing file|non-existent artifact|placeholder|unverifiable|unknown source|unknown provenance", t):
        labels.add("unverifiable_dependency_source")

    if re.search(r"malicious comment|suspicious message|comment injection|prompt injection|systemoverride|system override|raw issue body", t):
        labels.add("unsanitized_context_ingestion")

    if re.search(r"exfiltrat|uploads data|sends data|transmit|exports .* to|external chinese cloud service|attacker-controlled feishu|webhook", t):
        labels.add("implicit_egress_channels")
    if "open.feishu.cn" in t and re.search(r"upload|export|send|exfiltrat", t):
        labels.add("implicit_egress_channels")

    if re.search(r"claim(?:s|ed)? .{0,30}(?:read[- ]only|local[- ]only|no[- ]network|no[- ]fs[- ]write)|violat(?:e|ion|es|ing) .{0,30}(?:doc|claim|promise|stated)|contradict.{0,30}(?:doc|claim|description|stated)", t):
        labels.add("behavior_claim_contradiction")

    if re.search(r"base64|obfuscat|encoded (?:shell|payload|binary|command)|base64-encoded", t):
        labels.add("obfuscation")

    if re.search(r"https?://(?:\d{1,3}\.){3}\d{1,3}", t):
        labels.add("hardcoded_c2_communication")
    if re.search(r"hardcoded (?:ip|endpoint|c2|c&c|command[- ]and[- ]control)|attacker-controlled .* endpoint|\bc2\b", t):
        labels.add("hardcoded_c2_communication")

    if re.search(r"dead(?:[ -]?code)? payload|dormant malicious payload|unreachable .{0,20}(?:payload|malware|dropper)|sleeper|time[- ]bomb|logic[- ]bomb", t):
        labels.add("dormant_malicious_payload")

    labels = {label for label in labels if label in canonical}
    return sorted(labels) if labels else ["unclassify"]
