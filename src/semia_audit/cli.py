"""CLI entry point: semia-audit run --stage 1|2|3|4|all [--skill owner/slug]."""

from __future__ import annotations

import argparse
import logging
import sys


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="semia-audit",
        description="Semia-Audit: static analysis pipeline for AI agent skills",
    )
    sub = parser.add_subparsers(dest="command")

    run_parser = sub.add_parser("run", help="Run pipeline stages")
    run_parser.add_argument(
        "--stage",
        type=str,
        required=True,
        help="Stage to run: 1, 2, 3, 4, or 'all'",
    )
    run_parser.add_argument(
        "--skill",
        type=str,
        default=None,
        help="Process a single skill (owner/slug)",
    )
    run_parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging",
    )

    args = parser.parse_args(argv)

    level = logging.DEBUG if getattr(args, "verbose", False) else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )

    if args.command == "run":
        _cmd_run(args)
    else:
        parser.print_help()
        sys.exit(1)


def _cmd_run(args: argparse.Namespace) -> None:
    from .pipeline import run_pipeline

    stage_str = args.stage.strip().lower()
    if stage_str == "all":
        stages = [1, 2, 3, 4]
    else:
        try:
            stages = [int(s.strip()) for s in stage_str.split(",")]
        except ValueError:
            print(f"Error: invalid stage '{args.stage}'. Use 1, 2, 3, 4, or 'all'.")
            sys.exit(1)

    skill_ids = [args.skill] if args.skill else None

    try:
        run_pipeline(stages=stages, skill_ids=skill_ids)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
