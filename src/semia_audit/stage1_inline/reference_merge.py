"""Pass 1.3 — Merge ``references/*.md`` into the document.

At each in-text mention of a reference file, the full reference content is
inserted with ``<!-- [inlined reference: …] -->`` markers.  References never
mentioned are appended under a synthetic ``## [Reference: filename.md]``
section.

References inside fenced code blocks or YAML front matter are skipped.
"""

from __future__ import annotations

import re
from pathlib import Path

from ._fence_tracker import FenceTracker
from .types import AttributedLine, FileEntry

_REF_PATTERN = re.compile(r"references/([\w][\w.\-]*\.md)")


def merge_references(
    alines: list[AttributedLine],
    skill_dir: Path,
    file_inventory: list[FileEntry],
) -> list[AttributedLine]:
    """Pass 1.3: insert reference-file content at mention sites."""
    ref_contents: dict[str, str] = {}
    for fe in file_inventory:
        if (
            fe.path.startswith("references/")
            and fe.path.endswith(".md")
            and fe.disposition == "pending"
        ):
            ref_path = skill_dir / fe.path
            if ref_path.exists():
                ref_contents[fe.path] = ref_path.read_text(
                    encoding="utf-8", errors="replace"
                )

    if not ref_contents:
        return alines

    result: list[AttributedLine] = []
    inserted: set[str] = set()
    fence = FenceTracker()

    for al in alines:
        fence.update(al.text)
        result.append(al)

        if fence.suppressed:
            continue

        for ref_filename in _REF_PATTERN.findall(al.text):
            ref_path = f"references/{ref_filename}"
            if ref_path in ref_contents and ref_path not in inserted:
                inserted.add(ref_path)
                _insert_ref(result, ref_path, ref_contents[ref_path])
                _mark_inventory(file_inventory, ref_path, "inlined_at_reference")

    _append_unlinked(result, ref_contents, inserted, file_inventory)
    return result


def _insert_ref(
    out: list[AttributedLine],
    ref_path: str,
    content: str,
) -> None:
    out.append(AttributedLine(f"<!-- [inlined reference: {ref_path}] -->", ref_path, 0))
    for j, line in enumerate(content.splitlines(), 1):
        out.append(AttributedLine(line, ref_path, j))
    out.append(AttributedLine(f"<!-- [/inlined reference: {ref_path}] -->", ref_path, 0))


def _append_unlinked(
    out: list[AttributedLine],
    ref_contents: dict[str, str],
    inserted: set[str],
    file_inventory: list[FileEntry],
) -> None:
    for ref_path in sorted(ref_contents):
        if ref_path in inserted:
            continue
        inserted.add(ref_path)
        name = Path(ref_path).name
        out.append(AttributedLine("", ref_path, 0))
        out.append(AttributedLine(f"## [Reference: {name}]", ref_path, 0))
        out.append(AttributedLine("", ref_path, 0))
        for j, line in enumerate(ref_contents[ref_path].splitlines(), 1):
            out.append(AttributedLine(line, ref_path, j))
        _mark_inventory(file_inventory, ref_path, "inlined_at_reference")


def _mark_inventory(
    inventory: list[FileEntry],
    path: str,
    disposition: str,
) -> None:
    for fe in inventory:
        if fe.path == path:
            fe.disposition = disposition  # type: ignore[assignment]
            return
