"""CLI entry-point: ``semia-audit run --stage N [--skill owner/slug] [--scope file] [-v]``."""

from __future__ import annotations

import argparse
import sys


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="semia-audit",
        description="Semia-Audit: contract-centric pipeline for AI agent skills",
    )
    sub = parser.add_subparsers(dest="command")

    run_p = sub.add_parser("run", help="Run pipeline stages")
    run_p.add_argument(
        "--stage",
        required=True,
        help="Stage number (1-8) or 'all'",
    )
    run_p.add_argument("--skill", help="Single skill id (owner/slug)")
    run_p.add_argument(
        "--scope",
        default="scope/build_samples.scope",
        help="Scope file (one owner/slug per line)",
    )
    run_p.add_argument("-v", "--verbose", action="store_true")

    args = parser.parse_args()

    if args.command == "run":
        from .pipeline import run_stages

        run_stages(
            stage_spec=args.stage,
            skill=args.skill,
            scope_path=args.scope,
            verbose=args.verbose,
        )
    else:
        parser.print_help()
        sys.exit(1)
