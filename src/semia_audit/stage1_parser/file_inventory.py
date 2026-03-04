"""Skill directory scanner with exclusion filtering and language detection."""

from __future__ import annotations

import fnmatch
from pathlib import Path

from .types import FileEntry

EXCLUDE_PATTERNS = [
    "dist/*",
    "build/*",
    "node_modules/*",
    ".next/*",
    "__pycache__/*",
    "*.min.js",
    "*.min.css",
    "*.bundle.js",
    "*.map",
    ".git/*",
    ".DS_Store",
    "*.pyc",
    "*.pyo",
    "*.egg-info/*",
]

EXTENSION_TO_LANGUAGE: dict[str, str] = {
    ".py": "python",
    ".js": "javascript",
    ".ts": "typescript",
    ".tsx": "typescript",
    ".jsx": "javascript",
    ".sh": "shell",
    ".bash": "shell",
    ".zsh": "shell",
    ".rb": "ruby",
    ".go": "go",
    ".rs": "rust",
    ".java": "java",
    ".c": "c",
    ".cpp": "cpp",
    ".h": "c",
    ".hpp": "cpp",
    ".cs": "csharp",
    ".php": "php",
    ".swift": "swift",
    ".kt": "kotlin",
    ".r": "r",
    ".R": "r",
    ".sql": "sql",
    ".html": "html",
    ".htm": "html",
    ".css": "css",
    ".scss": "scss",
    ".less": "less",
    ".json": "json",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".xml": "xml",
    ".toml": "toml",
    ".ini": "ini",
    ".cfg": "ini",
    ".md": "markdown",
    ".txt": "text",
    ".csv": "csv",
    ".env": "env",
    ".dockerfile": "dockerfile",
    ".lua": "lua",
    ".pl": "perl",
    ".ex": "elixir",
    ".exs": "elixir",
    ".sol": "solidity",
    ".vy": "vyper",
}


def _detect_language(path: Path) -> str:
    if path.name == "Dockerfile" or path.name.startswith("Dockerfile."):
        return "dockerfile"
    if path.name == "Makefile":
        return "makefile"
    return EXTENSION_TO_LANGUAGE.get(path.suffix.lower(), "unknown")


def _is_excluded(rel_path: str) -> bool:
    for pattern in EXCLUDE_PATTERNS:
        if fnmatch.fnmatch(rel_path, pattern):
            return True
        parts = rel_path.split("/")
        for i in range(len(parts)):
            if fnmatch.fnmatch("/".join(parts[i:]), pattern):
                return True
    return False


def scan_skill_directory(skill_dir: Path) -> list[FileEntry]:
    """Walk a skill directory and produce a FileEntry for every file.

    Files matching EXCLUDE_PATTERNS get ``disposition="excluded"``.
    All others start with ``disposition="pending"`` — the enricher assigns
    the final disposition during the inlining phase.

    ``_meta.json`` and ``SKILL.md`` are always included (never excluded).
    """
    entries: list[FileEntry] = []
    for file_path in sorted(skill_dir.rglob("*")):
        if not file_path.is_file():
            continue

        rel = file_path.relative_to(skill_dir).as_posix()

        if _is_excluded(rel) and rel not in ("_meta.json", "SKILL.md"):
            disposition = "excluded"
        else:
            disposition = "pending"

        try:
            content = file_path.read_bytes()
            size_bytes = len(content)
            try:
                text = content.decode("utf-8", errors="replace")
                line_count = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
            except Exception:
                line_count = 0
        except OSError:
            size_bytes = 0
            line_count = 0

        entries.append(FileEntry(
            path=rel,
            size_bytes=size_bytes,
            line_count=line_count,
            language=_detect_language(file_path),
            disposition=disposition,
        ))

    return entries
