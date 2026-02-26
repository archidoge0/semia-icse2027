"""Enrichment layer: fetches per-skill detail and maps fields to CSV schema.

For each skill discovered by the list endpoint, a single detail API call is
made to retrieve the owner handle (not present in list responses). The owner
handle is needed to construct the canonical skill_id and source_url.

Data source: ClawHub public REST API — https://clawhub.ai/api/v1/skills/{slug}
Rate limits: same per-IP limits as the list endpoint; the enricher reuses a
single httpx.Client across all detail calls to minimise connection overhead.

CSV column definitions are in docs/benchmark-schema.md.
"""

from __future__ import annotations

import sys
from datetime import datetime, timezone
from typing import Any

import httpx

from .clawhub_client import (
    DEFAULT_HEADERS,
    build_skill_raw_metadata_url,
    build_skill_source_url,
    get_skill_detail,
)

COLLECTOR_VERSION = "0.1.0"
SOURCE_TYPE = "clawhub_api"


def enrich_skill(
    list_item: dict[str, Any],
    collected_at: str,
    snapshot_tag: str = "",
    client: httpx.Client | None = None,
    verbose: bool = False,
) -> dict[str, Any] | None:
    """Enrich one list-endpoint skill item into a CSV-schema-ready record.

    Calls GET /api/v1/skills/{slug} to obtain the owner handle, which is
    required for skill_id ("owner/slug") and source_url construction.

    Args:
        list_item: A skill dict as yielded by iter_all_skills().
        collected_at: ISO 8601 UTC timestamp string for this collection run.
        snapshot_tag: Optional run identifier (e.g. "2026-02-26"). Use "" if none.
        client: Optional httpx.Client to reuse (caller manages lifecycle).
        verbose: If True, emit per-skill progress/warnings to stderr.

    Returns:
        A dict with all 12 CSV columns, or None if the detail endpoint
        returns 404 or the owner handle is absent.
    """
    slug = list_item.get("slug", "")
    if not slug:
        return None

    detail = get_skill_detail(slug, client=client)
    if detail is None:
        if verbose:
            print(f"  [warn] 404 for slug: {slug}", file=sys.stderr)
        return None

    owner = detail.get("owner") or {}
    owner_handle = owner.get("handle") or ""
    if not owner_handle:
        if verbose:
            print(f"  [warn] no owner handle for slug: {slug}", file=sys.stderr)
        return None

    name = list_item.get("displayName") or slug
    description = list_item.get("summary") or "N/A"
    source_url = build_skill_source_url(owner_handle, slug)
    raw_metadata_url = build_skill_raw_metadata_url(slug)
    skill_id = f"{owner_handle}/{slug}"

    return {
        "skill_id": skill_id,
        "name": name,
        "description": description,
        "source_url": source_url,
        "source_type": SOURCE_TYPE,
        "collected_at": collected_at,
        "collector_version": COLLECTOR_VERSION,
        "snapshot_tag": snapshot_tag,
        "raw_metadata_url": raw_metadata_url,
        "binary_label": "",
        "multi_label": "",
        "label_source_url": "",
    }


def enrich_skills(
    list_items: list[dict[str, Any]],
    collected_at: str | None = None,
    snapshot_tag: str = "",
    verbose: bool = False,
) -> list[dict[str, Any]]:
    """Enrich all list-endpoint skill items into CSV-ready records.

    For each skill, calls the detail endpoint to obtain the owner handle
    needed for skill_id and source_url. Reuses one httpx.Client for all
    detail requests. Skills where the detail endpoint returns 404 or
    has no owner handle are skipped with a warning.

    Args:
        list_items: Skill dicts as returned by iter_all_skills().
        collected_at: ISO 8601 UTC timestamp. Defaults to current UTC time.
        snapshot_tag: Optional run/snapshot identifier string.
        verbose: If True, print per-skill progress to stderr.

    Returns:
        List of dicts with all 12 CSV columns, ready for csv.DictWriter.
        Column order matches docs/benchmark-schema.md.
    """
    if collected_at is None:
        collected_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    enriched: list[dict[str, Any]] = []
    total = len(list_items)

    with httpx.Client(timeout=30, headers=DEFAULT_HEADERS) as client:
        for i, item in enumerate(list_items, start=1):
            slug = item.get("slug", "<unknown>")
            if verbose:
                print(f"  [{i}/{total}] enriching: {slug}", file=sys.stderr)

            record = enrich_skill(
                item,
                collected_at=collected_at,
                snapshot_tag=snapshot_tag,
                client=client,
                verbose=verbose,
            )
            if record is not None:
                enriched.append(record)

    return enriched
