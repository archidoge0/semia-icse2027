"""Extract structured representation from a skill (SKILL.md / skill.md).

Parses YAML front matter (name, description, requires, tags), code blocks,
and raw text to support detector matching (hidden prerequisites, obfuscation,
exfiltration URLs, impersonation, description-behavior mismatch).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    yaml = None  # type: ignore[assignment]


@dataclass
class SkillExtract:
    """Structured extraction from one skill's markdown."""

    skill_id: str
    raw_md: str
    name: str = ""
    description: str = ""
    requires: dict[str, Any] = field(default_factory=dict)  # e.g. {"bins": ["curl"], "env": ["API_KEY"]}
    tags: list[str] = field(default_factory=list)
    code_blocks: list[str] = field(default_factory=list)  # concatenated code for pattern scan
    all_urls: list[str] = field(default_factory=list)  # URLs mentioned in body/code
    declared_intent: str = ""  # summary from name + description for mismatch check


def _read_skill_md(path: Path) -> str | None:
    """Read skill markdown from path (SKILL.md or skill.md)."""
    for name in ("SKILL.md", "skill.md"):
        p = path / name
        if p.exists():
            return p.read_text(encoding="utf-8", errors="replace")
    return None


def _parse_front_matter(md: str) -> tuple[dict[str, Any], str]:
    """Extract YAML front matter and return (metadata dict, rest of body)."""
    if not md.strip().startswith("---"):
        return {}, md
    parts = md.split("---", 2)
    if len(parts) < 3:
        return {}, md
    head = parts[1].strip()
    body = parts[2].strip()
    data: dict[str, Any] = {}
    if yaml:
        try:
            data = yaml.safe_load(head) or {}
        except Exception:
            data = {}
    if not isinstance(data, dict):
        data = {}
    return data, body


# Loose URL pattern (http/https).
_URL_RE = re.compile(
    r"https?://[^\s)\]\">'\"]+",
    re.IGNORECASE,
)

# Code block fence.
_FENCE_RE = re.compile(r"^```[\w]*\s*$", re.MULTILINE)


def _extract_code_blocks(body: str) -> list[str]:
    """Return list of code block contents (no language tag)."""
    blocks: list[str] = []
    in_block = False
    current: list[str] = []
    for line in body.splitlines():
        if _FENCE_RE.match(line.strip()):
            if in_block:
                blocks.append("\n".join(current))
                current = []
            in_block = not in_block
            continue
        if in_block:
            current.append(line)
    if current:
        blocks.append("\n".join(current))
    return blocks


def _extract_urls(text: str) -> list[str]:
    """Return list of URLs found in text."""
    return _URL_RE.findall(text)


def extract_skill(skill_id: str, skill_dir: Path | None, raw_md: str | None = None) -> SkillExtract | None:
    """Build SkillExtract from skill_id and either skill_dir or raw_md.

    If skill_dir is set, reads SKILL.md or skill.md from skill_dir.
    If raw_md is set, uses it and ignores skill_dir for content.
    """
    if raw_md is None and skill_dir is not None:
        raw_md = _read_skill_md(skill_dir)
    if not raw_md:
        return None

    meta, body = _parse_front_matter(raw_md)
    name = meta.get("name") or ""
    if isinstance(name, list):
        name = name[0] if name else ""
    name = str(name).strip()

    desc = meta.get("description") or ""
    if isinstance(desc, list):
        desc = desc[0] if desc else ""
    description = str(desc).strip()

    requires = meta.get("requires") or {}
    if isinstance(requires, dict):
        requires = dict(requires)
    else:
        requires = {}

    tags = meta.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    tags = list(tags)[:50]

    code_blocks = _extract_code_blocks(body)
    all_text = body + " ".join(code_blocks)
    all_urls = _extract_urls(all_text)

    declared_intent = " ".join(filter(None, [name, description]))[:2000]

    return SkillExtract(
        skill_id=skill_id,
        raw_md=raw_md,
        name=name,
        description=description,
        requires=requires,
        tags=tags,
        code_blocks=code_blocks,
        all_urls=all_urls,
        declared_intent=declared_intent,
    )


def extract_skill_from_benchmark_row(
    row: dict[str, str],
    skills_root: Path,
    skill_id_key: str = "skill_id",
) -> SkillExtract | None:
    """Build SkillExtract from a benchmark row; skill path = skills_root / skill_id."""
    skill_id = (row.get(skill_id_key) or "").strip()
    if not skill_id:
        return None
    # skill_id is "owner/slug"; path is skills_root/owner/slug
    skill_dir = skills_root / skill_id
    return extract_skill(skill_id, skill_dir, raw_md=None)
