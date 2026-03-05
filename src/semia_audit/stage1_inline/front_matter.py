"""Pass 1.2 — Parse YAML front matter from SKILL.md."""

from __future__ import annotations

import re
from typing import Any

import yaml

_FM_RE = re.compile(r"\A---[ \t]*\n(.*?\n)---[ \t]*\n", re.DOTALL)


def parse_front_matter(text: str) -> tuple[dict[str, Any], int]:
    """Extract YAML front matter from the beginning of *text*.

    Returns ``(front_matter_dict, front_matter_line_count)`` where
    *front_matter_line_count* includes the ``---`` delimiters (0 when absent).
    """
    match = _FM_RE.match(text)
    if not match:
        return {}, 0

    yaml_str = match.group(1)
    try:
        front_matter: dict[str, Any] = yaml.safe_load(yaml_str) or {}
    except yaml.YAMLError:
        front_matter = {}

    fm_line_count = match.group(0).count("\n")
    return front_matter, fm_line_count
