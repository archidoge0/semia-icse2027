"""Pass 1.5 — Append unreferenced files.

Files still ``pending`` after Passes 1.3/1.4 are appended under a synthetic
``## [Unreferenced Files]`` section.  Important for security: unreferenced
code may contain hidden behaviour.
"""

from __future__ import annotations

from pathlib import Path

from .types import AttributedLine, FileEntry


def append_unreferenced(
    alines: list[AttributedLine],
    skill_dir: Path,
    file_inventory: list[FileEntry],
) -> list[AttributedLine]:
    """Pass 1.5: append remaining pending files."""
    pending = [
        fe
        for fe in file_inventory
        if fe.disposition == "pending"
    ]
    if not pending:
        return alines

    result = list(alines)
    result.append(AttributedLine("", "<generated>", 0))
    result.append(AttributedLine("## [Unreferenced Files]", "<generated>", 0))
    result.append(AttributedLine("", "<generated>", 0))

    for fe in sorted(pending, key=lambda f: f.path):
        fp = skill_dir / fe.path
        if not fp.exists():
            continue
        try:
            content = fp.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue

        if fe.path.endswith(".md"):
            result.append(AttributedLine(f"### {fe.path}", fe.path, 0))
            result.append(AttributedLine("", fe.path, 0))
            for j, line in enumerate(content.splitlines(), 1):
                result.append(AttributedLine(line, fe.path, j))
            result.append(AttributedLine("", fe.path, 0))
        else:
            result.append(AttributedLine(f"### {fe.path}", fe.path, 0))
            result.append(AttributedLine("", fe.path, 0))
            result.append(AttributedLine(f"```{fe.language}", fe.path, 0))
            for j, line in enumerate(content.splitlines(), 1):
                result.append(AttributedLine(line, fe.path, j))
            result.append(AttributedLine("```", fe.path, 0))
            result.append(AttributedLine("", fe.path, 0))

        fe.disposition = "appended"

    return result
