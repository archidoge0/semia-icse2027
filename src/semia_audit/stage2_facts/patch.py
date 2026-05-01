"""Incremental review patching for Stage 2 facts.

Parses a datalog incremental diff (with // REPLACE: and // REMOVE: directives)
from the review LLM and merges it into the existing .dl source.
"""

from __future__ import annotations

import re

_REPLACE_RE = re.compile(r"^//\s*REPLACE:\s*(.+)$")
_REMOVE_RE = re.compile(r"^//\s*REMOVE:\s*(.+)$")

# A fact line looks like `relation(args).` — identifier, paren, anything, paren,
# trailing dot. We also demand balanced double quotes to reject truncations.
_FACT_LIKE_RE = re.compile(r'^[a-zA-Z_]\w*\s*\(.*\)\s*\.\s*$')


def _looks_like_fact(line: str) -> bool:
    """Return True if *line* plausibly is a single Souffle ground fact."""
    stripped = line.strip()
    if not _FACT_LIKE_RE.match(stripped):
        return False
    # Reject unbalanced quotes (e.g. truncated `call_next("a", "b_`).
    if stripped.count('"') % 2 != 0:
        return False
    return True


def _is_legal_dl_line(line: str) -> bool:
    """Whitelist lines allowed inside a .dl source or incremental diff block."""
    stripped = line.strip()
    if not stripped:
        return True
    if stripped.startswith("//"):
        return True
    if stripped.startswith("#") and re.match(
        r"^#\s*(include|define|undef|ifdef|ifndef|endif|else|elif)\b", stripped
    ):
        return True
    return _looks_like_fact(stripped)


def parse_incremental_diff(dl_source: str) -> dict | None:
    """Parse an incremental datalog block into add/remove/replace ops.

    Returns a dict with keys ``add`` (list[str]), ``remove`` (set[str]),
    ``replace`` (dict[str, str] old→new), or ``None`` if the block
    looks like a full rewrite (contains ``#include`` or a ``skill(...)``
    declaration) or contains no Datalog content at all. In both cases the
    caller falls back to treating *dl_source* as a complete replacement.
    """
    lines = dl_source.splitlines()

    # Full-rewrite detection: a review response is supposed to be incremental,
    # but some LLM outputs ignore that and emit the whole file again. Merging
    # such a "diff" into the existing source duplicates every fact and
    # strands facts the rewrite intended to drop (e.g. renamed actions).
    # We detect the signature of a fresh file — the #include pragma or the
    # single mandatory skill() declaration — and punt to full replacement.
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("#include"):
            return None
        if stripped.startswith("skill(") and stripped.endswith(")."):
            return None

    add_lines: list[str] = []
    remove_set: set[str] = set()
    replace_map: dict[str, str] = {}

    has_directives = False
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # // REPLACE: <old fact>  →  next non-blank non-comment line is the new fact
        m = _REPLACE_RE.match(stripped)
        if m:
            has_directives = True
            old_fact = m.group(1).strip()
            # Next line is the replacement — only accept it if it's a real fact.
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i < len(lines) and _looks_like_fact(lines[i]):
                replace_map[old_fact] = lines[i]
            i += 1
            continue

        # // REMOVE: <fact>
        m = _REMOVE_RE.match(stripped)
        if m:
            has_directives = True
            remove_set.add(m.group(1).strip())
            i += 1
            continue

        # Skip blank lines and the #include directive (already in base)
        if not stripped or stripped.startswith("#include"):
            i += 1
            continue

        # Whitelist: only preserve lines that look like real Datalog.
        # Anything else (LLM prose, truncated strings, markdown list items)
        # is silently dropped here so it never reaches Souffle.
        if _is_legal_dl_line(line):
            add_lines.append(line)
        i += 1

    if not has_directives and not add_lines:
        return None

    return {
        "add": add_lines,
        "remove": remove_set,
        "replace": replace_map,
    }


def apply_incremental(source: str, diff: dict) -> str:
    """Merge incremental add/remove/replace into the existing .dl source.

    The base *source* is also run through the legal-line whitelist so that
    pollution inherited from earlier (pre-sanitizer) runs is cleaned up
    passively every time the source is touched.
    """
    lines = [line for line in source.splitlines() if _is_legal_dl_line(line)]
    remove_set: set[str] = diff.get("remove", set())
    replace_map: dict[str, str] = dict(diff.get("replace", {}))

    result: list[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped in remove_set:
            remove_set.discard(stripped)
            continue
        if stripped in replace_map:
            result.append(replace_map.pop(stripped))
            continue
        result.append(line)

    # Deduplicate: don't add lines that already exist
    existing = {l.strip() for l in result}
    new_lines = [l for l in diff.get("add", []) if l.strip() and l.strip() not in existing]

    if new_lines:
        if result and result[-1].strip():
            result.append("")
        result.extend(new_lines)

    text = "\n".join(result)
    if not text.endswith("\n"):
        text += "\n"
    return text
