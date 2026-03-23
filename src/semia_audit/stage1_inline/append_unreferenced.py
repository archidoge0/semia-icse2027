"""Pass 1.3 — Append remaining markdown files.

After the primary skill markdown is seeded, every other markdown file still
marked ``pending`` is appended under a synthetic ``## [Additional Markdown]``
section. Non-markdown files are intentionally left out of the inlined
document.
"""

from __future__ import annotations

from pathlib import Path

from .types import AttributedLine, FileEntry


def append_unreferenced(
    alines: list[AttributedLine],
    skill_dir: Path,
    file_inventory: list[FileEntry],
) -> list[AttributedLine]:
    """Pass 1.3: append remaining pending markdown files."""
    pending = [
        fe
        for fe in file_inventory
        if fe.disposition == "pending" and fe.path.endswith(".md")
    ]
    if not pending:
        return alines

    result = list(alines)
    result.append(AttributedLine("", "<generated>", 0))
    result.append(AttributedLine("## [Additional Markdown]", "<generated>", 0))
    result.append(AttributedLine("", "<generated>", 0))

    for fe in sorted(pending, key=lambda f: f.path):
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

    return result
