"""Extract Python source from an LLM response that may contain markdown fences."""

from __future__ import annotations

import re

_FENCE_RE = re.compile(
    r"```(?:python|py)?\s*\n(.*?)```",
    re.DOTALL,
)


def extract_python_source(response: str) -> str:
    """Strip markdown code fences and return the inner Python source.

    If no fences are found the entire response is returned as-is.
    When multiple fenced blocks exist the longest one is chosen.
    """
    matches = _FENCE_RE.findall(response)
    if matches:
        return max(matches, key=len).strip()
    return response.strip()
