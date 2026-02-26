"""Download and save SKILL.md artifacts from ClawHub per skill.

For each enriched skill, fetches the SKILL.md file from ClawHub's API and
saves it to a stable subdirectory under the configured skills output directory.

Output layout:
  {skills_dir}/{owner}/{slug}/SKILL.md
  e.g.  output/skills/openai/web-search/SKILL.md

API endpoint: GET /api/v1/skills/{slug}/file?path=SKILL.md
No authentication required; same rate limits as the list/detail endpoints.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import httpx

from .clawhub_client import DEFAULT_HEADERS, build_skill_raw_metadata_url


def fetch_skill_artifact(
    skill_id: str,
    slug: str,
    skills_dir: Path,
    client: httpx.Client,
    verbose: bool = False,
) -> Path | None:
    """Fetch SKILL.md for one skill and save to skills_dir/{owner}/{slug}/SKILL.md.

    Args:
        skill_id: Unique id in "owner/slug" format (used as subdirectory path).
        slug: The globally unique skill slug (used to construct the API URL).
        skills_dir: Base directory for SKILL artifacts (e.g. Path("output/skills")).
        client: httpx.Client to reuse across calls.
        verbose: If True, print per-skill progress/warnings to stderr.

    Returns:
        Path to the saved SKILL.md file, or None if the artifact was not found
        or could not be fetched.
    """
    url = build_skill_raw_metadata_url(slug)
    try:
        resp = client.get(url)
        if resp.status_code == 404:
            if verbose:
                print(f"  [warn] SKILL.md not found for {skill_id}", file=sys.stderr)
            return None
        resp.raise_for_status()
        content = resp.text
    except httpx.HTTPError as exc:
        if verbose:
            print(f"  [warn] HTTP error fetching SKILL.md for {skill_id}: {exc}", file=sys.stderr)
        return None

    # skill_id = "owner/slug" -> path: skills_dir/owner/slug/SKILL.md
    artifact_path = skills_dir / skill_id / "SKILL.md"
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    artifact_path.write_text(content, encoding="utf-8")
    if verbose:
        print(f"  saved: {artifact_path}", file=sys.stderr)
    return artifact_path


def fetch_batch_artifacts(
    records: list[dict[str, Any]],
    skills_dir: Path,
    client: httpx.Client,
    verbose: bool = False,
) -> int:
    """Download SKILL.md artifacts for a batch of skills using an existing client.

    Same as fetch_all_artifacts but accepts an externally managed httpx.Client,
    making it suitable for use inside the incremental batch processing loop.

    Args:
        records: Enriched skill records for this batch.
        skills_dir: Base directory for artifacts (e.g. Path("output/skills")).
        client: httpx.Client to reuse (caller manages lifecycle).
        verbose: If True, print per-skill progress to stderr.

    Returns:
        Number of SKILL.md files successfully saved.
    """
    saved = 0
    for record in records:
        skill_id = record.get("skill_id", "")
        if not skill_id or "/" not in skill_id:
            continue
        slug = skill_id.split("/", 1)[1]
        path = fetch_skill_artifact(skill_id, slug, skills_dir, client, verbose=verbose)
        if path is not None:
            saved += 1
    return saved


def fetch_all_artifacts(
    records: list[dict[str, Any]],
    skills_dir: Path,
    verbose: bool = False,
) -> int:
    """Download SKILL.md artifacts for all enriched skills.

    Creates its own httpx.Client. For batch-level processing with an existing
    client, use fetch_batch_artifacts() instead.

    Args:
        records: Enriched skill records as returned by enrich_skills().
            Each record must contain a "skill_id" key in "owner/slug" format.
        skills_dir: Base directory for artifacts (e.g. Path("output/skills")).
        verbose: If True, print per-skill progress to stderr.

    Returns:
        Number of SKILL.md files successfully saved.
    """
    with httpx.Client(timeout=30, headers=DEFAULT_HEADERS) as client:
        return fetch_batch_artifacts(records, skills_dir, client, verbose=verbose)
