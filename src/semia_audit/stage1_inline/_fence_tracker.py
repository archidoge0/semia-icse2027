"""Shared fence/front-matter tracker for Stage 1 passes.

Tracks whether the current line is inside a region where code/reference
inlining must be suppressed:

1. **YAML front matter** — the ``---…---`` block at the very start of the
   document.  Filenames mentioned inside ``bins:`` or ``install:`` directives
   must not trigger code inlining.
2. **Fenced code blocks** — ``` or ~~~ delimited regions.
"""

from __future__ import annotations


class FenceTracker:
    """Stateful tracker: call :meth:`update` for every line in order."""

    def __init__(self) -> None:
        self.in_fence = False
        self._fence_marker = ""
        self._in_frontmatter = False
        self._line_index = 0

    @property
    def suppressed(self) -> bool:
        """True when inlining should be skipped for the current line."""
        return self.in_fence or self._in_frontmatter

    def update(self, line: str) -> None:
        stripped = line.lstrip()
        self._line_index += 1

        # --- YAML front matter (only at document start) ---
        if self._line_index == 1 and stripped.rstrip() == "---":
            self._in_frontmatter = True
            return
        if self._in_frontmatter:
            if stripped.rstrip() == "---":
                self._in_frontmatter = False
            return

        # --- Fenced code blocks ---
        if self.in_fence:
            if (
                stripped.startswith(self._fence_marker)
                and (
                    not stripped[len(self._fence_marker) :]
                    or all(
                        c == self._fence_marker[0]
                        for c in stripped[len(self._fence_marker) :]
                    )
                )
            ):
                self.in_fence = False
        else:
            for ch in ("`", "~"):
                if stripped.startswith(ch * 3):
                    fence_len = 0
                    for c in stripped:
                        if c == ch:
                            fence_len += 1
                        else:
                            break
                    self._fence_marker = ch * fence_len
                    self.in_fence = True
                    break
