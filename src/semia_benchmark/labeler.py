"""Benchmark Labeler: assign human-sourced binary and multi-labels to skills.

Reads the Collector's benchmark CSV, searches for human-sourced evidence of
security risk (GitHub Issues, optional official/report URLs), and writes
benchmark-labeled.csv with binary_label, multi_label, and label_source_url.

Entry point: python -m semia_benchmark.labeler [options]

Upstream contract:
  Input: output/benchmark.csv (must exist; exit with error if missing).
Downstream contract:
  Output: output/benchmark-labeled.csv (same schema + filled label columns).

Evidence sources:
  1. GitHub Issues in openclaw/clawhub (and optionally per-skill repo).
  2. Configurable list of official/report URLs (e.g. advisories).

Labels:
  binary_label: "1" (has_risk) when at least one source indicates risk; else "0".
  multi_label: comma-separated risk categories from source text (e.g. privilege escalation).
  label_source_url: semicolon-separated URLs supporting the label (for citation).

Usage:
  uv run python -m semia_benchmark.labeler
  uv run python -m semia_benchmark.labeler --input output/benchmark.csv --output output/benchmark-labeled.csv
  GITHUB_TOKEN=xxx uv run python -m semia_benchmark.labeler --verbose
"""

from __future__ import annotations

import argparse
import os
import time
from pathlib import Path
from typing import Any

import httpx

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from .writer import CSV_COLUMNS, read_benchmark_csv, write_benchmark_csv

# Default paths (contract with PRD)
DEFAULT_INPUT_PATH = Path("output/benchmark.csv")
DEFAULT_OUTPUT_PATH = Path("output/benchmark-labeled.csv")

# ClawHub issues repo
CLAWHUB_ISSUES_REPO = "openclaw/clawhub"

# Risk-related keywords for filtering issues (human-sourced evidence)
RISK_KEYWORDS = [
    "security",
    "unsafe",
    "malicious",
    "privilege",
    "data leak",
    "injection",
    "abuse",
    "vulnerability",
    "dangerous",
    "risk",
    "exploit",
    "bypass",
    "sandbox",
]

# GitHub Search API
GITHUB_SEARCH_ISSUES = "https://api.github.com/search/issues"


def _ensure_input_exists(input_path: Path) -> None:
    """Verify the Collector CSV exists; exit with clear error if not."""
    if not input_path.exists():
        raise SystemExit(
            f"Labeler requires the Collector output at {input_path.resolve()}. "
            "Run the collector first (e.g. uv run python -m semia_benchmark.collector)."
        )


def _slug_from_skill_id(skill_id: str) -> str:
    """Return the slug part of skill_id (owner/slug -> slug)."""
    return skill_id.split("/")[-1] if "/" in skill_id else skill_id


def _search_clawhub_issues(
    skill_id: str,
    slug: str,
    *,
    token: str | None = None,
    verbose: bool = False,
) -> list[dict[str, Any]]:
    """Search openclaw/clawhub issues for this skill and risk-related content.

    Returns a list of evidence dicts: { "url", "title", "body_snippet", "labels" }.
    """
    evidence: list[dict[str, Any]] = []
    # Search for issues that mention the skill (by slug or full skill_id)
    query = f"repo:{CLAWHUB_ISSUES_REPO} is:issue {slug}"
    headers: dict[str, str] = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        resp = httpx.get(
            GITHUB_SEARCH_ISSUES,
            params={"q": query, "per_page": 20},
            headers=headers,
            timeout=30.0,
        )
    except Exception as e:
        if verbose:
            print(f"  [labeler] GitHub search error for {skill_id}: {e}", flush=True)
        return evidence

    if resp.status_code == 403:
        if "rate limit" in resp.text.lower():
            if verbose:
                print("  [labeler] GitHub rate limit hit; consider GITHUB_TOKEN.", flush=True)
        return evidence
    if resp.status_code != 200:
        return evidence

    data = resp.json()
    items = data.get("items") or []

    for item in items:
        title = item.get("title") or ""
        body = item.get("body") or ""
        html_url = item.get("html_url") or ""
        label_names = [lb.get("name", "") for lb in item.get("labels") or []]
        combined = f"{title} {body} {' '.join(label_names)}".lower()
        # Keep only if risk-related
        if any(kw in combined for kw in RISK_KEYWORDS):
            evidence.append({
                "url": html_url,
                "title": title,
                "body_snippet": (body[:300] + "…") if len(body) > 300 else body,
                "labels": label_names,
            })
    return evidence


def _derive_multi_labels(evidence: list[dict[str, Any]]) -> list[str]:
    """Derive multi-label categories from evidence text (natural language)."""
    categories: set[str] = set()
    for e in evidence:
        text = f"{e.get('title', '')} {e.get('body_snippet', '')} {' '.join(e.get('labels', []))}".lower()
        for kw in RISK_KEYWORDS:
            if kw in text:
                # Normalize to a short category name
                cat = kw.replace(" ", "_")
                categories.add(cat)
        # Optional: detect common phrases
        if "privilege" in text and ("escalat" in text or "elevat" in text):
            categories.add("privilege_escalation")
        if "data leak" in text or "data leak" in text.replace("_", " "):
            categories.add("data_leak")
        if "injection" in text:
            categories.add("injection")
    return sorted(categories)


def label_records(
    records: list[dict[str, Any]],
    *,
    github_token: str | None = None,
    official_report_urls: list[str] | None = None,
    skip_github: bool = False,
    verbose: bool = False,
) -> list[dict[str, Any]]:
    """For each record, search for evidence and set binary_label, multi_label, label_source_url."""
    labeled: list[dict[str, Any]] = []
    official_report_urls = official_report_urls or []
    # Optional: in a future iteration, fetch official_report_urls and match skills; for now we only use GitHub.
    for i, row in enumerate(records):
        out = dict(row)
        skill_id = (row.get("skill_id") or "").strip()
        slug = _slug_from_skill_id(skill_id)
        if not skill_id:
            out["binary_label"] = ""
            out["multi_label"] = ""
            out["label_source_url"] = ""
            labeled.append(out)
            continue

        evidence = (
            []
            if skip_github
            else _search_clawhub_issues(skill_id, slug, token=github_token, verbose=verbose)
        )
        # TODO: extend with official_report_urls when we have a list and parsing

        if evidence:
            urls = [e["url"] for e in evidence]
            multi = _derive_multi_labels(evidence)
            out["binary_label"] = "1"
            out["multi_label"] = ",".join(multi) if multi else "security_risk"
            out["label_source_url"] = ";".join(urls)
        else:
            out["binary_label"] = "0"
            out["multi_label"] = ""
            out["label_source_url"] = ""

        labeled.append(out)
        if verbose and evidence:
            print(f"  [labeler] {skill_id} -> has_risk (sources: {len(evidence)})", flush=True)
        # Be nice to GitHub API (search has 30 req/min with token)
        if not skip_github:
            if github_token:
                time.sleep(0.5)
            else:
                time.sleep(2.0)
    return labeled


def run(
    input_path: Path = DEFAULT_INPUT_PATH,
    output_path: Path = DEFAULT_OUTPUT_PATH,
    *,
    github_token: str | None = None,
    official_report_urls: list[str] | None = None,
    skip_github: bool = False,
    verbose: bool = False,
) -> int:
    """Load CSV, label each row, write labeled CSV. Returns number of rows written."""
    _ensure_input_exists(input_path)
    records = read_benchmark_csv(input_path)
    if not records:
        raise SystemExit(f"No data rows in {input_path}.")
    labeled = label_records(
        records,
        github_token=github_token,
        official_report_urls=official_report_urls,
        skip_github=skip_github,
        verbose=verbose,
    )
    # Preserve column order and existing columns
    ordered = []
    for r in labeled:
        ordered.append({k: r.get(k, "") for k in CSV_COLUMNS})
    return write_benchmark_csv(ordered, output_path)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Label benchmark CSV with human-sourced risk labels (GitHub Issues, etc.).",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT_PATH,
        help=f"Path to Collector CSV (default: {DEFAULT_INPUT_PATH})",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help=f"Path for labeled CSV (default: {DEFAULT_OUTPUT_PATH})",
    )
    parser.add_argument(
        "--no-github",
        action="store_true",
        help="Skip GitHub issue search; output all no_known_risk (binary_label=0)",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Print progress and evidence counts",
    )
    args = parser.parse_args()
    token = os.environ.get("GITHUB_TOKEN", "").strip() or None
    if not token and args.verbose and not args.no_github:
        print("[labeler] No GITHUB_TOKEN; rate limit may apply (60 req/h).", flush=True)
    n = run(
        args.input,
        args.output,
        github_token=token,
        skip_github=args.no_github,
        verbose=args.verbose,
    )
    print(f"Labeled {n} skills -> {args.output}", flush=True)


if __name__ == "__main__":
    main()
