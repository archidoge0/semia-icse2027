"""Incremental review patching for Stage 2 facts.

Parses a datalog incremental diff (with // REPLACE: and // REMOVE: directives)
from the review LLM and merges it into the existing .dl source.
"""

from __future__ import annotations

import re

_REPLACE_RE = re.compile(r"^//\s*REPLACE:\s*(.+)$")
_REMOVE_RE = re.compile(r"^//\s*REMOVE:\s*(.+)$")

# Only complete, quoted ground atoms may enter a candidate.
_SYMBOL = r'"(?:[^"\\]|\\.)*"'
_FACT_LIKE_RE = re.compile(rf'\w+\s*\(\s*{_SYMBOL}(?:\s*,\s*{_SYMBOL})*\s*\)\s*\.')


def _looks_like_fact(line: str) -> bool:
    return _FACT_LIKE_RE.fullmatch(line.strip()) is not None


def _is_legal_dl_line(line: str) -> bool:
    stripped = line.strip()
    return (not stripped or stripped.startswith("//") or _looks_like_fact(stripped)
            or stripped == '#include "../skill_dl_static_analysis.dl"')


_CITATION = "// Related text:"
NO_CHANGE = "// NO_CHANGE"


class PatchError(ValueError):
    """A review cannot be applied atomically. Request a full repair."""


def parse_incremental_diff(dl_source: str, *, warnings: list[str] | None = None) -> dict:
    """Parse only incremental edits. Full SDL files are never patch candidates."""
    if warnings is None:
        warnings = []
    lines = [line.strip() for line in dl_source.splitlines() if line.strip()]
    if lines and all(line.startswith(_CITATION) or line == NO_CHANGE for line in lines):
        if any(line.startswith(_CITATION) for line in lines):
            warnings.append("FACT043: citation without an edit")
        lines = [NO_CHANGE]
    if lines == [NO_CHANGE]:
        return {"add": [], "remove": set(), "replace": {}}
    if NO_CHANGE in lines:
        raise PatchError("NO_CHANGE must appear alone")
    if any(line.startswith("#include") for line in lines):
        raise PatchError("A patch cannot contain a complete file or an include")

    additions: list[str] = []
    removed: set[str] = set()
    replacements: dict[str, str] = {}
    citations: dict[str, list[str]] = {}
    pending: list[str] = []
    adding = False
    it = iter(lines)
    for line in it:
        if line.startswith(_CITATION):
            pending.append(line)
            adding = False
            continue
        replace = _REPLACE_RE.match(line)
        remove = _REMOVE_RE.match(line)
        directive = replace or remove
        if directive:
            old = directive.group(1).strip()
            if not _looks_like_fact(old) or old in removed or old in replacements:
                raise PatchError(f"Invalid or conflicting edit: {old}")
            if replace:
                new = next(it, "")
                while new.startswith(_CITATION):
                    pending.append(new)
                    new = next(it, "")
                if not _looks_like_fact(new):
                    raise PatchError(f"Expected replacement fact after {line}")
                replacements[old] = new
                # An uncited replacement must not inherit the old fact's evidence.
                citations[old] = pending
                pending = []
            else:
                if pending:
                    warnings.append("FACT043: citation preceding a removal")
                    pending = []
                removed.add(old)
            adding = False
        elif _looks_like_fact(line):
            if pending:
                additions.extend(pending)
                pending = []
            elif not adding:
                additions.append("// --- Uncited facts ---")
            additions.append(line)
            adding = True
        elif not line.startswith("//"):
            raise PatchError(f"Unexpected review line: {line}")
    if pending:
        warnings.append("FACT043: trailing citation without an edit")
    if not (additions or replacements or removed):
        raise PatchError("Return edits or // NO_CHANGE")
    return {"add": additions, "remove": removed, "replace": replacements,
            "citations": citations}


def apply_incremental(source: str, diff: dict) -> str:
    """Merge edits without moving evidence between unrelated facts."""
    removed = diff["remove"]
    replacements = diff["replace"]
    if not (removed or replacements or diff["add"]):
        return source

    lines = source.splitlines()
    facts = {line.strip() for line in lines if _looks_like_fact(line)}
    unknown = (removed | replacements.keys()) - facts
    if unknown:
        raise PatchError(f"Edit target missing from candidate: {sorted(unknown)[0]}")

    # A quote group supports consecutive facts. Emit it lazily so replacing
    # or deleting its last fact leaves no orphan quote in the coverage score.
    result: list[str] = []
    original: list[str] = []
    emitted: list[str] = []
    used = False
    for line in lines:
        key = line.strip()
        if key.startswith(_CITATION):
            if used:
                original = []
            original.append(line)
            used = False
        elif _looks_like_fact(key):
            used = True
            if key in removed:
                continue
            quotes = diff.get("citations", {}).get(key, original)
            if quotes != emitted:
                if not quotes:
                    result.append("// --- Uncited facts ---")
                result.extend(quotes)
                emitted = quotes.copy()
            result.append(replacements.get(key, line))
        else:
            if key.startswith(("// ===", "// ---", "#include")):
                original, emitted, used = [], [], False
            result.append(line)

    # Identical quotes can legitimately support several nonadjacent groups.
    # Only deduplicate facts. Do not keep a quote if all its additions exist.
    existing = {line.strip() for line in result}
    pending: list[str] = []
    used = False
    for line in diff["add"]:
        if line.startswith((_CITATION, "// ---")):
            if used:
                pending = []
            pending.append(line)
            used = False
        else:
            used = True
            if line not in existing:
                result.extend(pending)
                pending = []
                result.append(line)
                existing.add(line)
    return "\n".join(result).rstrip() + "\n"
