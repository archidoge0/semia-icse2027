#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parse a skill markdown file and output AST for a given line range as JSON.

Usage:
  uv run python scripts/print_skill_md_ast.py <skill_path> [start] [end]

  start=0, end=-1 (default): full document
  start, end: 1-based inclusive line range

Example:
  uv run python scripts/print_skill_md_ast.py resources/skills/skills/4ormund/clawnads/SKILL.md
  uv run python scripts/print_skill_md_ast.py resources/skills/skills/4ormund/clawnads/SKILL.md 83 99
"""

import argparse
import json
import sys
from pathlib import Path

from marko import Markdown, Parser
from marko.ast_renderer import ASTRenderer


def get_line_range(text: str, start: int, end: int) -> str:
    """Extract line range. start=0, end=-1 means full document. Otherwise 1-based inclusive."""
    lines = text.splitlines()
    start_idx = 0 if start == 0 else start - 1
    end_idx = len(lines) if end == -1 else end
    return "\n".join(lines[start_idx:end_idx])


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse skill markdown range to AST JSON")
    parser.add_argument("skill_path", type=Path, help="Path to SKILL.md or skill.md")
    parser.add_argument("start", type=int, nargs="?", default=0, help="Start line (0=from start, 1-based otherwise)")
    parser.add_argument("end", type=int, nargs="?", default=-1, help="End line (-1=to end, 1-based otherwise)")
    args = parser.parse_args()

    full_text = args.skill_path.read_text(encoding="utf-8")
    snippet = get_line_range(full_text, args.start, args.end)

    md_ast = Markdown(parser=Parser, renderer=ASTRenderer)
    ast = md_ast(snippet)

    out = {
        "skill_path": str(args.skill_path),
        "start": args.start,
        "end": args.end,
        "snippet": snippet,
        "ast": ast,
    }
    sys.stdout.write(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
