#!/usr/bin/env python3
"""Fetch ClawHub security scan JSON for skill_ids in a scope.

Stores one JSON document per skill under resources/clawhub_scan_results/.
The fetch uses the public ClawHub scan endpoint, which is keyed by slug.
The local artifact keeps the original ``owner/slug`` skill_id so downstream
comparison scripts can stay keyed by the repo's canonical skill ids.

Defaults:
  - scope/all_skills.scope
  - skip existing JSON snapshots
  - 16 concurrent workers

Usage:
  uv run python scripts/resources/fetch_clawhub_scan_results.py [--scope PATH] [--out-dir DIR] [--limit N] [--skip-existing/--no-skip-existing] [--workers W]
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import httpx

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCOPE = REPO_ROOT / "scope" / "all_skills.scope"
DEFAULT_OUT_DIR = REPO_ROOT / "resources" / "clawhub_scan_results"
DEFAULT_API_BASE = "https://clawhub.ai"
DEFAULT_DELAY_SEC = 0.6
DEFAULT_MAX_ATTEMPTS = 3
DEFAULT_WORKERS = 16


def load_scope(scope_path: Path) -> list[str]:
    """Return ``owner/slug`` ids from scope, skipping blank / malformed lines."""
    return [
        line.strip()
        for line in scope_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and "/" in line.strip()
    ]


def build_targets(skill_ids: list[str]) -> list[tuple[str, str]]:
    """Return one ``(skill_id, slug)`` per slug, keeping the lexicographically first skill_id."""
    slug_to_skill_id: dict[str, str] = {}
    for skill_id in skill_ids:
        _, slug = skill_id.split("/", 1)
        prev = slug_to_skill_id.get(slug)
        if prev is None or skill_id < prev:
            slug_to_skill_id[slug] = skill_id

    seen_slugs: set[str] = set()
    targets: list[tuple[str, str]] = []
    for skill_id in skill_ids:
        _, slug = skill_id.split("/", 1)
        if slug in seen_slugs:
            continue
        if slug_to_skill_id[slug] != skill_id:
            continue
        seen_slugs.add(slug)
        targets.append((skill_id, slug))
    return targets


def skill_id_to_filename(skill_id: str) -> str:
    """alice/demo -> alice__demo.json"""
    return skill_id.replace("/", "__") + ".json"


def should_skip_existing_snapshot(path: Path) -> bool:
    """Return True when an existing snapshot is terminal and can be reused.

    Reuse:
    - successful fetches with a completed scan payload
    - explicit 404 "Skill not found" responses

    Retry:
    - transient fetch failures (429 / timeout / network)
    - invalid JSON
    - incomplete / pending scan payloads
    """
    if not path.exists():
        return False

    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return False

    if doc.get("ok") is False and doc.get("status_code") == 404:
        return True

    if doc.get("ok") is not True:
        return False

    payload = doc.get("response")
    if not isinstance(payload, dict):
        return False

    security = payload.get("security")
    moderation = payload.get("moderation")
    if not isinstance(security, dict):
        return False
    if isinstance(moderation, dict) and moderation.get("isPendingScan") is True:
        return False

    return bool(security.get("hasScanResult"))


def select_targets(
    targets: list[tuple[str, str]],
    out_dir: Path,
    *,
    skip_existing: bool,
    limit: int | None,
) -> list[tuple[str, str]]:
    """Apply resume/limit rules before fetching."""
    selected = targets
    if skip_existing:
        selected = [
            (skill_id, slug)
            for skill_id, slug in selected
            if not should_skip_existing_snapshot(out_dir / skill_id_to_filename(skill_id))
        ]
    if limit is not None:
        selected = selected[:limit]
    return selected


async def fetch_scan(
    slug: str,
    client: httpx.AsyncClient,
    *,
    api_base: str,
    max_attempts: int,
) -> dict:
    """Fetch ``/api/v1/skills/{slug}/scan`` with light retry handling."""
    url = f"{api_base.rstrip('/')}/api/v1/skills/{quote(slug, safe='')}/scan"
    headers = {"Accept": "application/json"}
    last_error = ""

    for attempt in range(1, max_attempts + 1):
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            if response.status_code == 404:
                return {
                    "ok": False,
                    "status_code": 404,
                    "url": url,
                    "error": "Skill not found",
                }
            if response.status_code == 429 and attempt < max_attempts:
                retry_after = max(float(response.headers.get("Retry-After", "5")), 1.0)
                await asyncio.sleep(retry_after)
                continue
            response.raise_for_status()
            return {
                "ok": True,
                "status_code": response.status_code,
                "url": url,
                "response": response.json(),
            }
        except Exception as exc:
            last_error = str(exc)
            if attempt == max_attempts:
                break
            await asyncio.sleep(float(attempt))

    return {
        "ok": False,
        "status_code": None,
        "url": url,
        "error": last_error or "unknown error",
    }


def build_doc(skill_id: str, slug: str, fetch_result: dict) -> dict:
    """Wrap fetch payload with local metadata for downstream use."""
    return {
        "skill_id": skill_id,
        "slug": slug,
        "fetched_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        **fetch_result,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Fetch ClawHub /scan JSON for skill_ids in a scope and save to resources/clawhub_scan_results/"
    )
    parser.add_argument(
        "--scope",
        type=Path,
        default=DEFAULT_SCOPE,
        help=f"Input scope file (default: {DEFAULT_SCOPE.relative_to(REPO_ROOT)})",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=DEFAULT_OUT_DIR,
        help=f"Output directory for JSON files (default: {DEFAULT_OUT_DIR.relative_to(REPO_ROOT)})",
    )
    parser.add_argument("--limit", type=int, default=None, help="Max number of skills to fetch after filtering")
    parser.add_argument(
        "--skip-existing",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Skip skill_ids that already have a JSON file (default: True)",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help=f"Number of concurrent workers (default: {DEFAULT_WORKERS})",
    )
    parser.add_argument(
        "--api-base",
        default=DEFAULT_API_BASE,
        help=f"ClawHub API base (default: {DEFAULT_API_BASE})",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=DEFAULT_DELAY_SEC,
        help=f"Sleep seconds after each request (default: {DEFAULT_DELAY_SEC})",
    )
    parser.add_argument(
        "--max-attempts",
        type=int,
        default=DEFAULT_MAX_ATTEMPTS,
        help=f"Max attempts per slug (default: {DEFAULT_MAX_ATTEMPTS})",
    )
    return parser


async def fetch_and_write(
    skill_id: str,
    slug: str,
    client: httpx.AsyncClient,
    *,
    out_dir: Path,
    api_base: str,
    max_attempts: int,
    delay: float,
) -> tuple[bool, str | None]:
    doc = build_doc(
        skill_id,
        slug,
        await fetch_scan(
            slug,
            client,
            api_base=api_base,
            max_attempts=max(max_attempts, 1),
        ),
    )
    out_path = out_dir / skill_id_to_filename(skill_id)
    try:
        await asyncio.to_thread(
            out_path.write_text,
            json.dumps(doc, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except Exception as exc:
        return False, f"Write error {out_path}: {exc}"
    finally:
        if delay > 0:
            await asyncio.sleep(delay)

    return bool(doc.get("ok")), None


async def worker(
    queue: asyncio.Queue[tuple[str, str] | None],
    client: httpx.AsyncClient,
    *,
    out_dir: Path,
    api_base: str,
    max_attempts: int,
    delay: float,
    stats: dict[str, int],
    total: int,
) -> None:
    while True:
        item = await queue.get()
        if item is None:
            queue.task_done()
            break

        skill_id, slug = item
        try:
            ok, error_message = await fetch_and_write(
                skill_id,
                slug,
                client,
                out_dir=out_dir,
                api_base=api_base,
                max_attempts=max_attempts,
                delay=delay,
            )
            if ok:
                stats["fetched"] += 1
            else:
                stats["failed"] += 1
            if error_message:
                print(error_message, file=sys.stderr)
        finally:
            stats["done"] += 1
            if stats["done"] % 100 == 0 or stats["done"] == total:
                print(f"Fetched {stats['done']}/{total} scan snapshots...", file=sys.stderr)
            queue.task_done()


async def run_async(
    targets: list[tuple[str, str]],
    *,
    out_dir: Path,
    api_base: str,
    max_attempts: int,
    delay: float,
    workers: int,
) -> tuple[int, int]:
    worker_count = max(workers, 1)
    queue: asyncio.Queue[tuple[str, str] | None] = asyncio.Queue()
    for target in targets:
        await queue.put(target)
    for _ in range(worker_count):
        await queue.put(None)

    stats = {"done": 0, "fetched": 0, "failed": 0}
    limits = httpx.Limits(
        max_connections=worker_count,
        max_keepalive_connections=worker_count,
    )
    async with httpx.AsyncClient(follow_redirects=True, limits=limits) as client:
        tasks = [
            asyncio.create_task(
                worker(
                    queue,
                    client,
                    out_dir=out_dir,
                    api_base=api_base,
                    max_attempts=max_attempts,
                    delay=delay,
                    stats=stats,
                    total=len(targets),
                )
            )
            for _ in range(worker_count)
        ]
        await queue.join()
        await asyncio.gather(*tasks)

    return stats["fetched"], stats["failed"]


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    scope_path = REPO_ROOT / args.scope if not args.scope.is_absolute() else args.scope
    out_dir = REPO_ROOT / args.out_dir if not args.out_dir.is_absolute() else args.out_dir

    if not scope_path.exists():
        print(f"Input scope not found: {scope_path}", file=sys.stderr)
        return 1

    try:
        targets = build_targets(load_scope(scope_path))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    targets = select_targets(
        targets,
        out_dir,
        skip_existing=args.skip_existing,
        limit=args.limit,
    )

    if not targets:
        print("No skills to fetch (or all skipped).")
        return 0

    worker_count = max(args.workers, 1)
    print(f"Workers: {worker_count}, to fetch: {len(targets)}", file=sys.stderr)
    fetched, failed = asyncio.run(
        run_async(
            targets,
            out_dir=out_dir,
            api_base=args.api_base,
            max_attempts=args.max_attempts,
            delay=args.delay,
            workers=worker_count,
        )
    )

    print(f"Wrote {fetched} successful scan snapshots to {out_dir} (failed: {failed}).")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
