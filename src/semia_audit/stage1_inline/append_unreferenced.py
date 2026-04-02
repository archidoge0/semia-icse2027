"""Pass 1.3 — Append remaining files (markdown + source).

After the primary skill markdown is seeded, every other file still marked
``pending`` is appended:
  - Markdown files under ``## [Additional Markdown]``
  - Non-markdown files under ``## [Inlined Source Files]`` with fenced code blocks
"""

from __future__ import annotations

from pathlib import Path

from .file_inventory import _EXT_TO_LANG
from .types import AttributedLine, FileEntry


def append_unreferenced(
    alines: list[AttributedLine],
    skill_dir: Path,
    file_inventory: list[FileEntry],
) -> list[AttributedLine]:
    """Pass 1.3: append remaining pending files (markdown + source)."""
    pending_md = [
        fe for fe in file_inventory
        if fe.disposition == "pending" and fe.path.endswith(".md")
    ]
    pending_source = [
        fe for fe in file_inventory
        if fe.disposition == "pending" and not fe.path.endswith(".md")
    ]

    result = list(alines)

    # Append remaining markdown files
    if pending_md:
        result.append(AttributedLine("", "<generated>", 0))
        result.append(AttributedLine("## [Additional Markdown]", "<generated>", 0))
        result.append(AttributedLine("", "<generated>", 0))

        for fe in sorted(pending_md, key=lambda f: f.path):
            fp = skill_dir / fe.path
            if not fp.exists():
                continue
            try:
                content = fp.read_text(encoding="utf-8", errors="replace")
            except Exception:
                continue

            result.append(AttributedLine(f"### {fe.path}", fe.path, 0))
            result.append(AttributedLine("", fe.path, 0))
            for j, line in enumerate(content.splitlines(), 1):
                result.append(AttributedLine(line, fe.path, j))
            result.append(AttributedLine("", fe.path, 0))

            fe.disposition = "appended"

    # Append source files as fenced code blocks
    if pending_source:
        result.append(AttributedLine("", "<generated>", 0))
        result.append(AttributedLine("## [Inlined Source Files]", "<generated>", 0))
        result.append(AttributedLine("", "<generated>", 0))

        for fe in sorted(pending_source, key=lambda f: f.path):
            fp = skill_dir / fe.path
            if not fp.exists():
                continue
            try:
                content = fp.read_text(encoding="utf-8", errors="replace")
            except Exception:
                continue

            lang = _EXT_TO_LANG.get(fp.suffix.lower(), "")
            result.append(AttributedLine(f"### {fe.path}", fe.path, 0))
            result.append(AttributedLine("", fe.path, 0))
            result.append(AttributedLine(f"```{lang}", fe.path, 0))
            for j, line in enumerate(content.splitlines(), 1):
                result.append(AttributedLine(line, fe.path, j))
            result.append(AttributedLine("```", fe.path, 0))
            result.append(AttributedLine("", fe.path, 0))

            fe.disposition = "inlined_source"

    return result
