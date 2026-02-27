"""Honeypot baseline: OpenClaw Skill agent that tests ClawHub skills in a sandbox.

This package is itself an OpenClaw Skill (see SKILL.md) and also provides
Python orchestration to run the full benchmark.

Usage::

    python -m semia_baseline.honeypot [--limit N] [--workers 4] [-v]
"""

from .labels import (
    BENCHMARK_SANDBOX_COLUMNS,
    format_malicious_labels,
    load_canonical_labels,
    raw_risks_to_canonical,
)
from .runner import main, run

__all__ = [
    "BENCHMARK_SANDBOX_COLUMNS",
    "format_malicious_labels",
    "load_canonical_labels",
    "main",
    "raw_risks_to_canonical",
    "run",
]
