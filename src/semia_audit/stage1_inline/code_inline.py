"""Pass 1.4 — Inline code files at first reference.

Scans the accumulated document for basenames (or relative paths) matching
non-excluded, non-Markdown files from the inventory.  At the **first**
mention the full file content is inserted as a fenced code block; later
mentions get a cross-reference comment.

References inside fenced code blocks or YAML front matter are skipped.
"""

from __future__ import annotations

import re
from pathlib import Path

from ._fence_tracker import FenceTracker
from .file_inventory import _detect_language
from .types import AttributedLine, FileEntry


def inline_code_files(
    alines: list[AttributedLine],
    skill_dir: Path,
    file_inventory: list[FileEntry],
) -> list[AttributedLine]:
    """Pass 1.4: inline code files at their first text reference."""
    code_map: dict[str, tuple[str, str, str]] = {}
    for fe in file_inventory:
        if fe.disposition != "pending" or fe.path.endswith(".md"):
            continue
        fp = skill_dir / fe.path
        if not fp.exists():
            continue
        try:
            content = fp.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        basename = Path(fe.path).name
        lang = _detect_language(fp)
        code_map[basename] = (fe.path, content, lang)

    if not code_map:
        return alines

    patterns: dict[str, re.Pattern[str]] = {}
    for basename in code_map:
        patterns[basename] = re.compile(re.escape(basename))

    result: list[AttributedLine] = []
    inserted: set[str] = set()
    fence = FenceTracker()

    for al in alines:
        fence.update(al.text)
        result.append(al)

        if fence.suppressed:
            continue

        for basename, pat in patterns.items():
            if not pat.search(al.text):
                continue
            rel_path, content, lang = code_map[basename]
            if rel_path in inserted:
                continue
            inserted.add(rel_path)
            _insert_code(result, rel_path, content, lang)
            _mark(file_inventory, rel_path)

    return result


def _insert_code(
    out: list[AttributedLine],
    rel_path: str,
    content: str,
    lang: str,
) -> None:
    out.append(AttributedLine(f"<!-- [inlined: {rel_path}] -->", rel_path, 0))
    out.append(AttributedLine(f"```{lang}", rel_path, 0))
    for j, line in enumerate(content.splitlines(), 1):
        out.append(AttributedLine(line, rel_path, j))
    out.append(AttributedLine("```", rel_path, 0))
    out.append(AttributedLine(f"<!-- [/inlined: {rel_path}] -->", rel_path, 0))


def _mark(inventory: list[FileEntry], path: str) -> None:
    for fe in inventory:
        if fe.path == path:
            fe.disposition = "inlined_at_reference"
            return
