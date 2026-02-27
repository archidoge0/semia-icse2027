#!/usr/bin/env python3
"""Fetch ClawHub skill pages and save fully-rendered HTML to local files.

ClawHub is on Vercel; content is rendered by JS. We use Playwright to load each
URL, wait for the skill detail (e.g. .skill-detail-stack or .scan-results-panel),
then save document HTML so output matches browser-saved pages like
resources/clawhub_htmls/clawhub_steipete_gog.html.

URL https://clawhub.ai/steipete/gog → resources/clawhub_htmls/clawhub_steipete_gog.html
断点续传: 已存在的 HTML 文件会跳过。

Usage:
    uv run python scripts/crawl_clawhub_htmls.py [--html-dir DIR] [--limit N] [--delay SEC]
    First run: uv run playwright install chromium
"""

from __future__ import annotations

import argparse
import csv
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SKILLS_CSV = REPO_ROOT / "output" / "benchmark_root.csv"
DEFAULT_HTML_DIR = REPO_ROOT / "resources" / "clawhub_htmls"
CLAWHUB_BASE = "https://clawhub.ai"

# Selector that appears when the skill page is fully rendered (SSR-like content)
CONTENT_READY_SELECTOR = ".skill-detail-stack, .scan-results-panel, .skill-hero"
CONTENT_WAIT_TIMEOUT_MS = 15_000
# Signature content to poll after the 2s wait: ensures Security Scan / analysis is present
POLL_SIGNATURE_SELECTOR = ".scan-results-list, .analysis-summary-text"
POLL_INTERVAL_SEC = 0.5
POLL_MAX_SEC = 10.0


def skill_id_to_filename(skill_id: str) -> str:
    """steipete/gog → clawhub_steipete_gog.html"""
    return "clawhub_" + skill_id.replace("/", "_") + ".html"


def skill_url(skill_id: str) -> str:
    return f"{CLAWHUB_BASE}/{skill_id}"


def get_skill_ids_from_csv(csv_path: Path) -> list[str]:
    if not csv_path.exists():
        return []
    ids = []
    with open(csv_path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if sid:
                ids.append(sid)
    return sorted(ids)


def get_skill_ids_from_fs(skills_dir: Path) -> list[str]:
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
            if (slug_dir / "_meta.json").exists():
                ids.append(f"{owner_dir.name}/{slug_dir.name}")
    return sorted(ids)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fetch ClawHub skill pages with Playwright and save rendered HTML (resume by skipping existing)"
    )
    parser.add_argument(
        "--html-dir",
        type=Path,
        default=DEFAULT_HTML_DIR,
        help=f"Directory to save HTML files (default: {DEFAULT_HTML_DIR.relative_to(REPO_ROOT)})",
    )
    parser.add_argument(
        "--skills-csv",
        type=Path,
        default=DEFAULT_SKILLS_CSV,
        help="Input CSV with skill_id column",
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=REPO_ROOT / "resources" / "skills" / "skills",
        help="Fallback: scan this dir for skill_ids if --skills-csv is empty",
    )
    parser.add_argument("--limit", type=int, default=0, metavar="N", help="Fetch at most N skills (0 = no limit)")
    parser.add_argument("--delay", type=float, default=1.0, metavar="SEC", help="Delay between requests (default: 1.0)")
    parser.add_argument("--no-resume", action="store_true", help="Re-fetch all (overwrite existing HTML)")
    parser.add_argument("--headless", action="store_true", default=True, help="Run browser headless (default: True)")
    args = parser.parse_args()

    all_skill_ids = get_skill_ids_from_csv(args.skills_csv)
    if not all_skill_ids:
        all_skill_ids = get_skill_ids_from_fs(args.skills_dir)
    if not all_skill_ids:
        print("No skill_ids found.", file=sys.stderr)
        sys.exit(1)

    if args.limit > 0:
        all_skill_ids = all_skill_ids[: args.limit]

    args.html_dir.mkdir(parents=True, exist_ok=True)
    to_fetch = []
    for sid in all_skill_ids:
        path = args.html_dir / skill_id_to_filename(sid)
        if args.no_resume or not path.exists():
            to_fetch.append(sid)

    if not to_fetch:
        print(f"All {len(all_skill_ids)} HTML files already exist in {args.html_dir}.", file=sys.stderr)
        sys.exit(0)
    if len(to_fetch) < len(all_skill_ids):
        print(f"Resume: {len(all_skill_ids) - len(to_fetch)} existing, {len(to_fetch)} to fetch.", file=sys.stderr)

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=args.headless)
        try:
            page = browser.new_page()
            page.set_default_timeout(CONTENT_WAIT_TIMEOUT_MS + 5_000)
            for i, skill_id in enumerate(to_fetch):
                if i > 0 and args.delay > 0:
                    time.sleep(args.delay)
                path = args.html_dir / skill_id_to_filename(skill_id)
                url = skill_url(skill_id)
                try:
                    page.goto(url, wait_until="domcontentloaded")
                    page.wait_for_selector(CONTENT_READY_SELECTOR, timeout=CONTENT_WAIT_TIMEOUT_MS)
                    # Brief wait for any late-rendered bits (e.g. scan panel text)
                    time.sleep(2)
                    # Poll every 0.5s for signature content to ensure HTML is fully loaded
                    deadline = time.monotonic() + POLL_MAX_SEC
                    while time.monotonic() < deadline:
                        try:
                            if page.locator(POLL_SIGNATURE_SELECTOR).first.is_visible():
                                break
                        except Exception:
                            pass
                        time.sleep(POLL_INTERVAL_SEC)
                    else:
                        print(f"Warning: signature not found within {POLL_MAX_SEC}s for {skill_id}", file=sys.stderr)
                except Exception as e:
                    print(f"Wait error {skill_id}: {e}", file=sys.stderr)
                try:
                    html = page.content()
                    path.write_text(html, encoding="utf-8")
                except Exception as e:
                    print(f"Write error {skill_id}: {e}", file=sys.stderr)
                if (i + 1) % 100 == 0:
                    print(f"Fetched {i + 1}/{len(to_fetch)} ...", file=sys.stderr)
        finally:
            browser.close()

    print(f"Saved {len(to_fetch)} HTML files to {args.html_dir}.")


if __name__ == "__main__":
    main()
