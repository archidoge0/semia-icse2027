"""Client for the ClawHub public API (https://clawhub.ai/api/v1).

Data source: ClawHub public REST API (no auth required for read-only enumeration).
Rate limits: The API applies rate limiting per IP; use default page sizes (≤100) and
avoid hammering with rapid successive requests. No API key needed for listing skills.

API base: https://clawhub.ai
Key endpoints used:
  GET /api/v1/skills          — paginated list of all public skills
  GET /api/v1/skills/{slug}   — full detail for one skill (includes owner handle)
"""

from __future__ import annotations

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


def iter_all_skills(
    sort: str = "updated",
    page_limit: int = DEFAULT_PAGE_LIMIT,
    client: httpx.Client | None = None,
) -> Iterator[dict[str, Any]]:
    """Yield every public skill from ClawHub by paginating the list endpoint.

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

            resp = client.get(SKILLS_LIST_URL, params=params)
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

    Returns None if the skill is not found (404).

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
        resp = client.get(url)
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        return resp.json()
    finally:
        if own_client:
            client.close()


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
