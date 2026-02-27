#!/usr/bin/env python3
"""Run VirusTotal baseline: deterministic ZIP per skill, VT lookup/upload, normalize to canonical labels.

Writes output/benchmark_vts.csv (skill_id, sha256, vt_url, vt_info, malicious_labels).
Requires VT_API_KEY in environment or .env. Uses rate limiting (default 16s between requests).

Usage:
    uv run python scripts/vt_baseline.py [--dry-run] [--no-skip-existing] [--limit N]
"""

from __future__ import annotations

import argparse
from pathlib import Path

from semia_baseline.virus_total import (
    BENCHMARK_VTS_CSV,
    run_vt_baseline,
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run VirusTotal baseline and write benchmark_vts.csv"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Only compute SHA-256 per skill; do not call VT API (no key required)",
    )
    parser.add_argument(
        "--no-skip-existing",
        action="store_true",
        help="Process all skills (do not skip those already in the CSV)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        metavar="N",
        help="Process at most N skills (0 = no limit)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=BENCHMARK_VTS_CSV,
        help="Output CSV path (default: output/benchmark_vts.csv)",
    )
    args = parser.parse_args()

    run_vt_baseline(
        dry_run=args.dry_run,
        skip_existing=not args.no_skip_existing,
        output_path=args.output,
        limit=args.limit or 0,
    )


if __name__ == "__main__":
    main()
