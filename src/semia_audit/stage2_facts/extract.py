"""Extract Datalog (.dl) source from LLM response text."""

from __future__ import annotations

import re


_DL_FENCE_RE = re.compile(
    r"```(?:datalog|dl|souffle|prolog)?\s*\n(.*?)```",
    re.DOTALL,
)


def extract_dl_source(response: str) -> str:
    """Extract Datalog source from an LLM response.

    Strategy:
    1. If fenced code blocks with a Datalog-like language tag exist, use the longest.
    2. If no fenced blocks, try to find content between ``#include`` and the last
       fact line (ending with ``.``).
    3. Otherwise return the full response stripped.
    """
    matches = _DL_FENCE_RE.findall(response)
    if matches:
        return max(matches, key=len).strip()

    # Fallback: look for #include directive as start marker
    lines = response.splitlines()
    start = None
    end = None
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("#include") and start is None:
            start = i
        if stripped.endswith(".") and not stripped.startswith("//") and start is not None:
            end = i

    if start is not None and end is not None:
        return "\n".join(lines[start : end + 1]).strip()

    return response.strip()
