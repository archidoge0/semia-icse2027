"""YAML front matter extraction from SKILL.md."""

from __future__ import annotations

import yaml


def extract_front_matter(text: str) -> tuple[dict, str]:
    """Extract YAML front matter and return (front_matter_dict, body_without_front_matter).

    Handles the ``---`` delimited front matter block at the start of a markdown file.
    Returns an empty dict if no front matter is found.
    """
    stripped = text.lstrip("\ufeff")  # strip BOM if present
    if not stripped.startswith("---"):
        return {}, text

    end_idx = stripped.find("---", 3)
    if end_idx == -1:
        return {}, text

    raw_yaml = stripped[3:end_idx].strip()
    body = stripped[end_idx + 3:].lstrip("\n")

    try:
        parsed = yaml.safe_load(raw_yaml)
    except yaml.YAMLError:
        return {}, text

    if not isinstance(parsed, dict):
        return {}, text

    return parsed, body
