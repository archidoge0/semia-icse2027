# semia_benchmark — Developer Notes

## ClawHub API Patterns

- **Base URL:** `https://clawhub.ai`
- **List all skills:** `GET /api/v1/skills?sort=updated&limit=100&cursor=<token>`
  - Response: `{ items: [...], nextCursor: "<str> | null" }`
  - Paginate by passing `nextCursor` as `cursor` query param on next request.
  - Page limit of 100 works well; cap is ~100 per page.
- **Get skill detail (with owner):** `GET /api/v1/skills/{slug}`
  - Returns: `{ skill, latestVersion, owner: { handle, userId, ... }, moderation }`
  - Use this endpoint when you need the owner handle for `skill_id = owner/slug`.
- **Get a skill file:** `GET /api/v1/skills/{slug}/file?path=SKILL.md`

## Critical: User-Agent Required

ClawHub's Convex backend returns `500 Internal Server Error` for requests
without a `User-Agent` header. Always set one (httpx default is blank):

```python
DEFAULT_HEADERS = {
    "User-Agent": "semia-benchmark-collector/0.1.0",
    "Accept": "application/json",
}
```

## Skill URL Convention

- Canonical web page: `https://clawhub.ai/{owner_handle}/{slug}`
- Slugs are globally unique; `owner/slug` is the full canonical identifier.
- The list API does NOT return owner info — use `GET /api/v1/skills/{slug}` for it.

## SKILL Artifact Download

- `artifacts.py` downloads SKILL.md per skill via `GET /api/v1/skills/{slug}/file?path=SKILL.md`
- Saved to `output/skills/{owner}/{slug}/SKILL.md` (mirrors `skill_id = owner/slug`)
- `fetch_all_artifacts(records, skills_dir, verbose)` is called by `collector.py` after writing CSV
- Skippable via `--no-artifacts` flag on the collector CLI
- 404 for SKILL.md is treated as a warning (not an error); skill is skipped
