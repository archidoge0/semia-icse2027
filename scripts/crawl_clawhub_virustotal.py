#!/usr/bin/env python3
"""Crawl ClawHub skill pages and extract VirusTotal fields into a CSV.

Loads each skill's HTML from https://clawhub.ai/{owner}/{slug}, parses:
is_suspicious (scan-status-suspicious), vt_url, vt_confidence, vt_info (analysis-summary-text).
Output is deterministic (sorted by skill_id). Default output:
resources/clawhub-virustotal-2026_02_26.csv

Usage:
    uv run python scripts/crawl_clawhub_virustotal.py [--output PATH] [--limit N] [--delay SEC]
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
import time
from pathlib import Path

import httpx
from bs4 import BeautifulSoup

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SKILLS_CSV = REPO_ROOT / "output" / "benchmark_root.csv"
DEFAULT_OUTPUT = REPO_ROOT / "resources" / "clawhub-virustotal-2026_02_26.csv"
CLAWHUB_BASE = "https://clawhub.ai"
OUTPUT_COLUMNS = ["skill_id", "is_suspicious", "vt_url", "vt_confidence", "vt_info"]


def get_skill_ids_from_csv(csv_path: Path) -> list[str]:
    """Read skill_id column from benchmark_root.csv (or similar). Returns sorted list."""
    if not csv_path.exists():
        return []
    ids: list[str] = []
    with open(csv_path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sid = (row.get("skill_id") or "").strip()
            if sid:
                ids.append(sid)
    return sorted(ids)


def get_skill_ids_from_fs(skills_dir: Path) -> list[str]:
    """Scan resources/skills/skills/{owner}/{slug} and return sorted skill_ids."""
    skills_dir = Path(skills_dir)
    if not skills_dir.is_dir():
        return []
    ids = []
    for owner_dir in sorted(skills_dir.iterdir()):
        if not owner_dir.is_dir():
            continue
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            meta = slug_dir / "_meta.json"
            if meta.exists():
                ids.append(f"{owner_dir.name}/{slug_dir.name}")
    return sorted(ids)


def skill_url(skill_id: str) -> str:
    """Build ClawHub skill page URL."""
    return f"{CLAWHUB_BASE}/{skill_id}"


def parse_vt_from_html(html: str) -> dict[str, str]:
    """
    Parse ClawHub skill page HTML into CSV fields.

    - is_suspicious: div.scan-result-status.scan-status-suspicious → "true"/"false"
    - vt_url: a.scan-result-link with href to virustotal.com
    - vt_confidence: span.scan-result-confidence text
    - vt_info: span.analysis-summary-text inside button.analysis-detail-header
    """
    out = {"is_suspicious": "false", "vt_url": "", "vt_confidence": "", "vt_info": ""}
    soup = BeautifulSoup(html, "html.parser")

    # is_suspicious: <div class="scan-result-status scan-status-suspicious">Suspicious</div>
    suspicious_div = soup.find("div", class_=lambda c: c and "scan-status-suspicious" in c)
    if suspicious_div and (suspicious_div.get_text() or "").strip():
        out["is_suspicious"] = "true"

    # vt_url: <a href="https://www.virustotal.com/..." class="scan-result-link">
    vt_link = soup.find("a", class_="scan-result-link", href=re.compile(r"virustotal\.com"))
    if vt_link and vt_link.get("href"):
        out["vt_url"] = vt_link["href"].strip()

    # vt_confidence: <span class="scan-result-confidence">medium confidence</span>
    conf_span = soup.find("span", class_="scan-result-confidence")
    if conf_span:
        out["vt_confidence"] = (conf_span.get_text() or "").strip()

    # vt_info: <button class="analysis-detail-header">...<span class="analysis-summary-text">...</span>
    detail_btn = soup.find("button", class_="analysis-detail-header")
    if detail_btn:
        summary_span = detail_btn.find("span", class_="analysis-summary-text")
        if summary_span:
            out["vt_info"] = (summary_span.get_text() or "").strip()

    return out


def crawl_one(skill_id: str, client: httpx.Client) -> dict[str, str]:
    """Fetch one skill page and return parsed VT fields. Deterministic row dict."""
    url = skill_url(skill_id)
    row = {"skill_id": skill_id, "is_suspicious": "false", "vt_url": "", "vt_confidence": "", "vt_info": ""}
    try:
        resp = client.get(url, follow_redirects=True, timeout=30.0)
        resp.raise_for_status()
        parsed = parse_vt_from_html(resp.text)
        row["is_suspicious"] = parsed["is_suspicious"]
        row["vt_url"] = parsed["vt_url"]
        row["vt_confidence"] = parsed["vt_confidence"]
        row["vt_info"] = parsed["vt_info"]
    except httpx.HTTPStatusError as e:
        row["vt_info"] = f"http_error:{e.response.status_code}"
    except Exception as e:
        row["vt_info"] = f"error:{type(e).__name__}"
    return row


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Crawl ClawHub skill pages and extract VT fields to CSV"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output CSV path (default: {DEFAULT_OUTPUT.relative_to(REPO_ROOT)})",
    )
    parser.add_argument(
        "--skills-csv",
        type=Path,
        default=DEFAULT_SKILLS_CSV,
        help="Input CSV with skill_id column (default: output/benchmark_root.csv)",
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=REPO_ROOT / "resources" / "skills" / "skills",
        help="Fallback: scan this dir for skill_ids if --skills-csv is empty",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        metavar="N",
        help="Process at most N skills (0 = no limit)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        metavar="SEC",
        help="Delay between requests in seconds (default: 1.0)",
    )
    args = parser.parse_args()

    skill_ids = get_skill_ids_from_csv(args.skills_csv)
    if not skill_ids:
        skill_ids = get_skill_ids_from_fs(args.skills_dir)
    if not skill_ids:
        print("No skill_ids found from CSV or skills dir.", file=sys.stderr)
        sys.exit(1)

    if args.limit > 0:
        skill_ids = skill_ids[: args.limit]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        with httpx.Client() as client:
            for i, skill_id in enumerate(skill_ids):
                if i > 0 and args.delay > 0:
                    time.sleep(args.delay)
                row = crawl_one(skill_id, client)
                writer.writerow(row)
                if (i + 1) % 100 == 0:
                    print(f"Processed {i + 1}/{len(skill_ids)} ...", file=sys.stderr)

    print(f"Wrote {len(skill_ids)} rows to {args.output}")


if __name__ == "__main__":
    main()
