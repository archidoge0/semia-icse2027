#!/usr/bin/env python3
"""Parse local ClawHub HTML files and write VT fields to CSV.

Reads all clawhub_*.html from resources/clawhub_htmls/, extracts
is_suspicious, vt_url, vt_confidence, vt_info, writes
resources/clawhub-virustotal-2026_02_26.csv (sorted by skill_id).

Usage:
    uv run python scripts/resources/parse_clawhub_virustotal.py [--html-dir DIR] [--output PATH]
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_HTML_DIR = REPO_ROOT / "resources" / "clawhub_htmls"
DEFAULT_OUTPUT = REPO_ROOT / "resources" / "clawhub-virustotal-2026_02_26.csv"
OUTPUT_COLUMNS = ["skill_id", "is_suspicious", "vt_url", "vt_confidence", "vt_info"]


def filename_to_skill_id(filename: str) -> str | None:
    """clawhub_steipete_gog.html -> steipete/gog"""
    if not filename.startswith("clawhub_") or not filename.endswith(".html"):
        return None
    inner = filename[len("clawhub_") : -len(".html")]
    if "_" not in inner:
        return None
    # First underscore separates owner from slug (slug may contain underscores)
    idx = inner.index("_")
    return inner[:idx] + "/" + inner[idx + 1 :]


def parse_vt_from_html(html: str) -> dict[str, str]:
    """Parse HTML into is_suspicious, vt_url, vt_confidence, vt_info."""
    out = {"is_suspicious": "false", "vt_url": "", "vt_confidence": "", "vt_info": ""}
    soup = BeautifulSoup(html, "html.parser")

    for row_div in soup.find_all("div", class_="scan-result-row"):
        scanner_name = row_div.find("span", class_="scan-result-scanner-name")
        if scanner_name and scanner_name.get_text(strip=True) == "VirusTotal":
            status_div = row_div.find("div", class_="scan-result-status")
            if status_div and "scan-status-suspicious" in (status_div.get("class") or []):
                out["is_suspicious"] = "true"
            break

    vt_link = soup.find("a", class_="scan-result-link", href=re.compile(r"virustotal\.com"))
    if vt_link and vt_link.get("href"):
        out["vt_url"] = vt_link["href"].strip()

    conf_span = soup.find("span", class_="scan-result-confidence")
    if conf_span:
        raw = (conf_span.get_text() or "").strip()
        out["vt_confidence"] = re.sub(r"\s*confidence$", "", raw, flags=re.IGNORECASE)

    detail_btn = soup.find("button", class_="analysis-detail-header")
    if detail_btn:
        summary_span = detail_btn.find("span", class_="analysis-summary-text")
        if summary_span:
            out["vt_info"] = (summary_span.get_text() or "").strip()

    return out


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Parse local ClawHub HTML files into clawhub-virustotal CSV"
    )
    parser.add_argument(
        "--html-dir",
        type=Path,
        default=DEFAULT_HTML_DIR,
        help=f"Directory containing clawhub_*.html (default: {DEFAULT_HTML_DIR.relative_to(REPO_ROOT)})",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output CSV (default: {DEFAULT_OUTPUT.relative_to(REPO_ROOT)})",
    )
    args = parser.parse_args()

    if not args.html_dir.is_dir():
        print(f"HTML dir not found: {args.html_dir}", file=sys.stderr)
        sys.exit(1)

    rows: list[dict[str, str]] = []
    for path in sorted(args.html_dir.glob("clawhub_*.html")):
        skill_id = filename_to_skill_id(path.name)
        if not skill_id:
            continue
        try:
            html = path.read_text(encoding="utf-8")
        except Exception as e:
            print(f"Read error {path.name}: {e}", file=sys.stderr)
            continue
        parsed = parse_vt_from_html(html)
        rows.append({
            "skill_id": skill_id,
            "is_suspicious": parsed["is_suspicious"],
            "vt_url": parsed["vt_url"],
            "vt_confidence": parsed["vt_confidence"],
            "vt_info": parsed["vt_info"],
        })

    rows.sort(key=lambda r: r["skill_id"])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {args.output}.")


if __name__ == "__main__":
    main()
