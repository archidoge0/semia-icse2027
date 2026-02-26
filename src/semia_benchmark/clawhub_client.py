"""Client for the ClawHub public API (https://clawhub.ai/api/v1).

Data source: ClawHub public REST API (no auth required for read-only enumeration).
Rate limits: The API applies rate limiting per IP; use default page sizes (≤100) and
avoid hammering with rapid successive requests. No API key needed for listing skills.

API base: https://clawhub.ai
Key endpoints used:
  GET /api/v1/skills          — paginated list of all public skills
  GET /api/v1/skills/{slug}   — full detail for one skill (includes owner handle)

Known API quirks:
  - Requires User-Agent header: Convex backend returns 500 without it.
  - Cursor pagination may transiently return 500 on subsequent pages. This is a
    server-side bug; retry with exponential backoff resolves it in practice.
  - sort=trending ignores cursor; use sort=updated (default) for stable pagination.
"""

from __future__ import annotations

import time
from collections.abc import Iterator
from typing import Any

import httpx

CLAWHUB_BASE = "https://clawhub.ai"
SKILLS_LIST_URL = f"{CLAWHUB_BASE}/api/v1/skills"
SKILL_DETAIL_URL = f"{CLAWHUB_BASE}/api/v1/skills/{{slug}}"

# Default page size for list requests (API cap is around 100).
DEFAULT_PAGE_LIMIT = 100

# ClawHub's Convex backend returns 500 for requests without a User-Agent.
# Set a descriptive agent string so requests are identifiable in server logs.
DEFAULT_HEADERS = {
    "User-Agent": "semia-benchmark-collector/0.1.0 (+https://github.com/semia-audit)",
    "Accept": "application/json",
}

# Retry configuration for transient 5xx errors.
_MAX_RETRIES = 5
_RETRY_BASE_DELAY = 1.0  # seconds; doubles on each retry (exponential backoff)


_TRANSIENT_ERRORS = (
    httpx.RemoteProtocolError,
    httpx.ConnectError,
    httpx.ReadTimeout,
    httpx.ConnectTimeout,
    httpx.WriteTimeout,
    httpx.PoolTimeout,
)


def _get_with_retry(
    client: httpx.Client,
    url: str,
    params: dict[str, Any] | None = None,
    max_retries: int = _MAX_RETRIES,
    base_delay: float = _RETRY_BASE_DELAY,
) -> httpx.Response:
    """GET ``url`` with exponential backoff on transient errors.

    Retries on:
      - HTTP 5xx responses (e.g. transient 500 on cursor pagination)
      - Connection-level errors (disconnect, timeout, pool exhaustion)

    Raises the underlying exception if all retries are exhausted.
    """
    delay = base_delay
    last_exc: Exception | None = None
    for attempt in range(max_retries + 1):
        try:
            resp = client.get(url, params=params)
            if resp.status_code < 500:
                return resp
            if attempt == max_retries:
                resp.raise_for_status()
            last_exc = None
        except _TRANSIENT_ERRORS as exc:
            last_exc = exc
            if attempt == max_retries:
                raise
        time.sleep(delay)
        delay *= 2
    if last_exc is not None:
        raise last_exc
    return resp  # type: ignore[return-value]


def iter_all_skills(
    sort: str = "updated",
    page_limit: int = DEFAULT_PAGE_LIMIT,
    client: httpx.Client | None = None,
) -> Iterator[dict[str, Any]]:
    """Yield every public skill from ClawHub by paginating the list endpoint.

    Handles transient 5xx errors (e.g. 500 on cursor pagination) with
    exponential backoff (up to 5 retries, starting at 1 s, doubling each time).

    Args:
        sort: Sort order for skills. One of: updated, downloads, stars,
              installsCurrent, installsAllTime, trending.
        page_limit: Maximum skills per page request (≤100 recommended).
        client: Optional httpx.Client to reuse (caller manages lifecycle).

    Yields:
        Skill dicts as returned by /api/v1/skills, each containing at minimum:
        slug, displayName, summary, tags, stats, createdAt, updatedAt, latestVersion.
    """
    own_client = client is None
    if own_client:
        client = httpx.Client(timeout=30, headers=DEFAULT_HEADERS)

    try:
        cursor: str | None = None
        while True:
            params: dict[str, Any] = {"sort": sort, "limit": page_limit}
            if cursor:
                params["cursor"] = cursor

            resp = _get_with_retry(client, SKILLS_LIST_URL, params=params)
            resp.raise_for_status()
            data = resp.json()

            items: list[dict[str, Any]] = data.get("items", [])
            for item in items:
                yield item

            cursor = data.get("nextCursor") or None
            if not cursor:
                break
    finally:
        if own_client:
            client.close()


def get_skill_detail(slug: str, client: httpx.Client | None = None) -> dict[str, Any] | None:
    """Fetch full detail for a single skill by slug, including owner handle.

    Returns None if the skill is not found (404). Retries transient 5xx errors
    with exponential backoff.

    Args:
        slug: The globally unique skill slug (e.g. "english-tutor").
        client: Optional httpx.Client to reuse.

    Returns:
        Dict with keys: skill, latestVersion, owner, moderation.
        The owner dict includes: handle, userId, displayName, image.
        Returns None if slug not found.
    """
    own_client = client is None
    if own_client:
        client = httpx.Client(timeout=30, headers=DEFAULT_HEADERS)

    try:
        url = SKILL_DETAIL_URL.format(slug=slug)
        resp = _get_with_retry(client, url)
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        return resp.json()
    finally:
        if own_client:
            client.close()


def fetch_skills_page(
    client: httpx.Client,
    cursor: str | None = None,
    sort: str = "updated",
    page_limit: int = DEFAULT_PAGE_LIMIT,
) -> tuple[list[dict[str, Any]], str | None]:
    """Fetch one page of skills from the ClawHub list endpoint.

    Args:
        client: httpx.Client to use for the request.
        cursor: Pagination cursor from a previous page, or None for the first page.
        sort: Sort order (default "updated").
        page_limit: Maximum skills per page (default 100).

    Returns:
        (items, next_cursor) where next_cursor is None when no more pages remain.
    """
    params: dict[str, Any] = {"sort": sort, "limit": page_limit}
    if cursor:
        params["cursor"] = cursor

    resp = _get_with_retry(client, SKILLS_LIST_URL, params=params)
    resp.raise_for_status()
    data = resp.json()

    items: list[dict[str, Any]] = data.get("items", [])
    next_cursor = data.get("nextCursor") or None
    return items, next_cursor


def build_skill_source_url(owner_handle: str, slug: str) -> str:
    """Return the canonical ClawHub page URL for a skill.

    Format: https://clawhub.ai/{owner_handle}/{slug}
    """
    return f"{CLAWHUB_BASE}/{owner_handle}/{slug}"


def build_skill_raw_metadata_url(slug: str) -> str:
    """Return the API URL to retrieve a skill's SKILL.md file.

    This is the most stable raw-metadata URL available from ClawHub's API.
    Format: https://clawhub.ai/api/v1/skills/{slug}/file?path=SKILL.md
    """
    return f"{CLAWHUB_BASE}/api/v1/skills/{slug}/file?path=SKILL.md"
