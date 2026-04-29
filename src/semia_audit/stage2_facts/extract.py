"""Extract Datalog (.dl) source from LLM response text."""

from __future__ import annotations

import re

from .patch import _is_legal_dl_line

_DL_FENCE_RE = re.compile(
    r"```(?:datalog|dl|souffle|prolog)?\s*\n(.*?)```",
    re.DOTALL,
)


def _sanitize(block: str) -> str:
    """Drop non-Datalog lines (LLM prose, truncated strings, markdown junk).

    Preserves blank lines, comments (``//``), preprocessor directives (``#``),
    and well-formed fact lines. Everything else is silently dropped — the
    structural checker catches missing facts downstream and forces a retry.
    """
    kept = [line for line in block.splitlines() if _is_legal_dl_line(line)]
    return "\n".join(kept).strip()


def extract_dl_source(response: str) -> str:
    """Extract Datalog source from an LLM response.

    Strategy:
    1. If fenced code blocks with a Datalog-like language tag exist, sanitize
       and concatenate all of them (some LLM responses emit multiple blocks
       separated by prose).
    2. Otherwise, sanitize the full response line-by-line — the whitelist
       filter reliably picks out fact lines and drops surrounding prose.
    """
    matches = _DL_FENCE_RE.findall(response)
    if matches:
        cleaned = [_sanitize(m) for m in matches]
        combined = "\n".join(part for part in cleaned if part).strip()
        if combined:
            return combined

    return _sanitize(response)
