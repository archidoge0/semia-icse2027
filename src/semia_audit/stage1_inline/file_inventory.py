"""Pass 1.1 — Build file inventory with exclusion filtering.

Analogous to lexer input gathering: enumerate all source artifacts,
apply exclusion rules, and classify each file.
"""

from __future__ import annotations

from pathlib import Path

from .types import FileEntry

EXCLUDED_DIRS: frozenset[str] = frozenset({
    "dist",
    "build",
    "node_modules",
    ".next",
    "__pycache__",
})

EXCLUDED_FILENAMES: frozenset[str] = frozenset({
    "_meta.json",
    "package.json",
})

EXCLUDED_SUFFIXES: tuple[str, ...] = (
    ".min.js",
    ".min.css",
    ".bundle.js",
    ".map",
)

_EXT_TO_LANG: dict[str, str] = {
    ".py": "python",
    ".js": "javascript",
    ".ts": "typescript",
    ".jsx": "javascript",
    ".tsx": "typescript",
    ".md": "markdown",
    ".json": "json",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".sh": "shell",
    ".bash": "shell",
    ".css": "css",
    ".html": "html",
    ".htm": "html",
    ".xml": "xml",
    ".toml": "toml",
    ".txt": "text",
    ".rs": "rust",
    ".go": "go",
    ".java": "java",
    ".rb": "ruby",
    ".php": "php",
    ".sql": "sql",
    ".r": "r",
    ".c": "c",
    ".cpp": "cpp",
    ".h": "c",
    ".hpp": "cpp",
    ".swift": "swift",
    ".kt": "kotlin",
    ".scala": "scala",
    ".lua": "lua",
    ".pl": "perl",
    ".pm": "perl",
    ".env": "env",
    ".cfg": "ini",
    ".ini": "ini",
    ".csv": "csv",
}


def _detect_language(path: Path) -> str:
    return _EXT_TO_LANG.get(path.suffix.lower(), "unknown")


def _is_excluded(rel: Path) -> bool:
    parts = rel.parts
    if any(p in EXCLUDED_DIRS for p in parts[:-1]):
        return True
    if rel.name in EXCLUDED_FILENAMES:
        return True
    if any(rel.name.endswith(s) for s in EXCLUDED_SUFFIXES):
        return True
    return False


def build_file_inventory(skill_dir: Path) -> list[FileEntry]:
    """Pass 1.1: recursively walk *skill_dir*, apply exclusions, return inventory."""
    entries: list[FileEntry] = []

    for file_path in sorted(skill_dir.rglob("*")):
        if not file_path.is_file():
            continue

        rel = file_path.relative_to(skill_dir)
        lang = _detect_language(file_path)
        stat = file_path.stat()

        if _is_excluded(rel):
            entries.append(
                FileEntry(
                    path=str(rel),
                    size_bytes=stat.st_size,
                    line_count=0,
                    language=lang,
                    disposition="excluded",
                )
            )
            continue

        try:
            content = file_path.read_text(encoding="utf-8", errors="replace")
            line_count = len(content.splitlines())
        except Exception:
            line_count = 0

        entries.append(
            FileEntry(
                path=str(rel),
                size_bytes=stat.st_size,
                line_count=line_count,
                language=lang,
                disposition="pending",
            )
        )

    return entries
