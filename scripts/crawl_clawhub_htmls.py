#!/usr/bin/env python3
"""Fetch ClawHub skill pages and save fully-rendered HTML to local files.

ClawHub is on Vercel; content is rendered by JS. We use Playwright to load each
URL, wait for the skill detail (e.g. .skill-detail-stack or .scan-results-panel),
then save document HTML so output matches browser-saved pages like
resources/clawhub_htmls/clawhub_steipete_gog.html.

URL https://clawhub.ai/steipete/gog → resources/clawhub_htmls/clawhub_steipete_gog.html
Resume: existing HTML files are skipped automatically.
Concurrency: default 6 parallel workers (--workers).
Auto-retry: restarts on browser crash up to --max-retries times (default 50).

Usage:
    uv run python scripts/crawl_clawhub_htmls.py [--html-dir DIR] [--limit N] [--workers W]
    First run: uv run playwright install chromium
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SKILLS_CSV = REPO_ROOT / "output" / "benchmark_root.csv"
DEFAULT_HTML_DIR = REPO_ROOT / "resources" / "clawhub_htmls"
CLAWHUB_BASE = "https://clawhub.ai"
DEFAULT_WORKERS = 6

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


async def fetch_one(
    page: object,
    skill_id: str,
    html_dir: Path,
    headless: bool,
) -> tuple[str, bool, str | None]:
    """Fetch one skill page; return (skill_id, ok, error_message)."""
    url = skill_url(skill_id)
    path = html_dir / skill_id_to_filename(skill_id)
    try:
        await page.goto(url, wait_until="domcontentloaded")
        await page.wait_for_selector(CONTENT_READY_SELECTOR, timeout=CONTENT_WAIT_TIMEOUT_MS)
        await asyncio.sleep(2)
        deadline = time.monotonic() + POLL_MAX_SEC
        while time.monotonic() < deadline:
            try:
                loc = page.locator(POLL_SIGNATURE_SELECTOR).first
                if await loc.is_visible():
                    break
            except Exception:
                pass
            await asyncio.sleep(POLL_INTERVAL_SEC)
        else:
            pass  # still save below
        html = await page.content()
        path.write_text(html, encoding="utf-8")
        return (skill_id, True, None)
    except Exception as e:
        return (skill_id, False, str(e))


async def worker(
    worker_id: int,
    queue: asyncio.Queue[str | None],
    html_dir: Path,
    headless: bool,
    browser: object,
    done_count: list[int],
    total: int,
) -> None:
    """Consume skill_ids from queue and fetch each with a dedicated page."""
    page = await browser.new_page()
    page.set_default_timeout(CONTENT_WAIT_TIMEOUT_MS + 5_000)
    try:
        while True:
            skill_id = await queue.get()
            if skill_id is None:
                queue.task_done()
                break
            try:
                _, ok, err = await fetch_one(page, skill_id, html_dir, headless)
                if not ok and err:
                    print(f"Error {skill_id}: {err}", file=sys.stderr)
            finally:
                done_count[0] += 1
                if done_count[0] % 50 == 0:
                    print(f"Fetched {done_count[0]}/{total} ...", file=sys.stderr)
                queue.task_done()
    finally:
        await page.close()


async def run_async(to_fetch: list[str], html_dir: Path, workers: int, headless: bool) -> None:
    from playwright.async_api import async_playwright

    queue: asyncio.Queue[str | None] = asyncio.Queue()
    for sid in to_fetch:
        await queue.put(sid)
    for _ in range(workers):
        await queue.put(None)

    done_count: list[int] = [0]
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=headless)
        try:
            tasks = [
                asyncio.create_task(worker(i, queue, html_dir, headless, browser, done_count, len(to_fetch)))
                for i in range(workers)
            ]
            await asyncio.gather(*tasks)
        finally:
            await browser.close()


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
    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        metavar="W",
        help=f"Number of concurrent workers (default: {DEFAULT_WORKERS})",
    )
    parser.add_argument("--no-resume", action="store_true", help="Re-fetch all (overwrite existing HTML)")
    parser.add_argument("--headless", action="store_true", default=True, help="Run browser headless (default: True)")
    parser.add_argument(
        "--max-retries",
        type=int,
        default=50,
        metavar="R",
        help="Auto-restart on browser crash up to R times (default: 50, 0 = no retry)",
    )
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

    for attempt in range(1, args.max_retries + 2):  # +2: first run + max_retries
        to_fetch = []
        for sid in all_skill_ids:
            path = args.html_dir / skill_id_to_filename(sid)
            if args.no_resume or not path.exists():
                to_fetch.append(sid)

        if not to_fetch:
            print(f"All {len(all_skill_ids)} HTML files already exist in {args.html_dir}.", file=sys.stderr)
            break

        if len(to_fetch) < len(all_skill_ids):
            print(f"Resume: {len(all_skill_ids) - len(to_fetch)} existing, {len(to_fetch)} to fetch.", file=sys.stderr)
        if attempt > 1:
            print(f"=== Retry {attempt - 1}/{args.max_retries} ===", file=sys.stderr)
        print(f"Workers: {args.workers}, to fetch: {len(to_fetch)}", file=sys.stderr)

        try:
            asyncio.run(run_async(to_fetch, args.html_dir, args.workers, args.headless))
            print(f"Saved up to {len(to_fetch)} HTML files to {args.html_dir}.")
            break
        except Exception as exc:
            file_count = len(list(args.html_dir.glob("clawhub_*.html")))
            print(f"Crashed ({exc.__class__.__name__}): {exc}", file=sys.stderr)
            print(f"HTML files so far: {file_count}", file=sys.stderr)
            if attempt - 1 >= args.max_retries:
                print(f"Exhausted {args.max_retries} retries.", file=sys.stderr)
                sys.exit(1)
            print("Sleeping 10s before restart...", file=sys.stderr)
            time.sleep(10)


if __name__ == "__main__":
    main()
