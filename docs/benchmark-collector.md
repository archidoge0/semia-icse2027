# Benchmark Collector — Usage Guide

The Benchmark Collector enumerates all skills from the OpenClaw SkillHub registry,
writes the canonical benchmark CSV to `output/benchmark.csv`, and saves each skill's
SKILL.md artifact to `output/skills/{owner}/{slug}/SKILL.md`.

## Prerequisites

- **Python 3.11+** managed via [uv](https://github.com/astral-sh/uv)
- **Internet access** — the Collector calls the public ClawHub REST API
  (`https://clawhub.ai/api/v1/skills`); no authentication is required
- No API key or login needed; the API is publicly accessible for read-only enumeration

Install dependencies once:

```bash
uv sync
```

## Running the Collector

### Default run (produces output/benchmark.csv)

```bash
uv run python -m semia_benchmark.collector
```

This runs the full pipeline: enumerate → enrich → write → download artifacts.
Output is written to `output/benchmark.csv` and SKILL.md files are saved under
`output/skills/` (both directories are created if they do not exist).

### Explicit output path

```bash
uv run python -m semia_benchmark.collector --output output/benchmark.csv
```

`--output` overrides the default path. The path is the stable contract for
downstream components (Labeler, Analyzer). **Do not change it without updating
all downstream consumers.**

### Tag the snapshot

```bash
uv run python -m semia_benchmark.collector --snapshot-tag 2026-02-26
```

The tag is written to the `snapshot_tag` column of every row. Useful for
distinguishing runs in long-term storage.

### Run with inline validation

```bash
uv run python -m semia_benchmark.collector --output output/benchmark.csv --validate
```

After writing the CSV, the Collector validates it against the schema and prints
a PASS/FAIL report to stderr. Exits with code 1 if validation fails (useful for CI).

### Verbose progress

```bash
uv run python -m semia_benchmark.collector --verbose
```

Prints each skill slug to stderr as it is discovered and enriched.

### Skip SKILL.md artifact downloading

```bash
uv run python -m semia_benchmark.collector --no-artifacts
```

Skips the SKILL.md download step. Useful for fast runs during development or when
you only need the benchmark CSV.

### Custom artifacts directory

```bash
uv run python -m semia_benchmark.collector --skills-dir path/to/skills
```

Saves SKILL.md files to a custom directory instead of the default `output/skills/`.
Layout is always `{skills-dir}/{owner}/{slug}/SKILL.md`.

### JSON enumeration only (no enrichment)

```bash
uv run python -m semia_benchmark.collector --format json --output output/skills.json
```

Writes a raw JSON enumeration (slug, name, summary, version) without the owner-handle
enrichment step. Faster, but not the canonical benchmark output. Useful for debugging.

## Pipeline Steps

| Step | Description |
|------|-------------|
| **Enumerate** | Pages through `GET /api/v1/skills` (cursor pagination, ≤100 skills/page) to get the full skill list |
| **Enrich** | Calls `GET /api/v1/skills/{slug}` for each skill to fetch the owner handle, which is needed for `skill_id = owner/slug` |
| **Write** | Writes a UTF-8, comma-delimited CSV with headers matching the schema |
| **Artifacts** | Downloads `SKILL.md` per skill via `GET /api/v1/skills/{slug}/file?path=SKILL.md` and saves to `output/skills/{owner}/{slug}/SKILL.md` (skippable with `--no-artifacts`) |
| **Validate** | *(optional, `--validate`)* Checks header order and that `skill_id` and `source_url` are non-empty for every row |

## Output

### output/ Layout

```
output/
├── benchmark.csv                   ← canonical benchmark CSV (one row per skill)
└── skills/
    └── {owner}/
        └── {slug}/
            └── SKILL.md            ← raw SKILL.md artifact for that skill
```

**Benchmark CSV path:** `output/benchmark.csv` (default; override with `--output`)

The file is **overwritten** on each run unless you specify a different path.
The `output/` directory is git-ignored; keep a copy if you need to preserve a specific snapshot.

**SKILL artifacts path:** `output/skills/{owner}/{slug}/SKILL.md` (default; override with `--skills-dir`)

Each skill's SKILL.md is fetched from the ClawHub API and saved verbatim. Skills where
SKILL.md is not available (404) are skipped with a warning; they still appear in the CSV.

**Expected row count:** Hundreds to low thousands of skills (all public skills in SkillHub
at collection time). The exact count changes as maintainers add or remove skills.

**CSV column order** (from the schema):

```
skill_id,name,description,source_url,source_type,collected_at,collector_version,snapshot_tag,raw_metadata_url,binary_label,multi_label,label_source_url
```

The `binary_label`, `multi_label`, and `label_source_url` columns are always empty in
Collector output; they are populated by the Labeler component.

See [`docs/benchmark-schema.md`](benchmark-schema.md) for the full column reference.

## Validating an Existing CSV

To validate a previously generated CSV, re-run with `--validate` pointing at the file:

```bash
uv run python -m semia_benchmark.collector --output output/benchmark.csv --validate
```

Or use the `--validate` flag as part of a fresh collection run to validate atomically.

## CLI Reference

```
usage: python -m semia_benchmark.collector [options]

options:
  --output PATH         Output CSV file path (default: output/benchmark.csv)
  --format {csv,json}   Output format: 'csv' runs full pipeline (default),
                        'json' writes enumeration-only JSON
  --snapshot-tag TAG    Optional run identifier written to snapshot_tag column
  --skills-dir DIR      Directory for SKILL.md artifacts (default: output/skills)
  --no-artifacts        Skip SKILL.md artifact downloading
  --validate            Validate CSV after writing; exit 1 on failure
  --verbose             Print per-skill progress to stderr
  -h, --help            Show this help message and exit
```

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|-------------|-----|
| `500 Internal Server Error` on page 1 | Missing `User-Agent` header | Already handled by the client; ensure you are using the package, not a raw `httpx` call |
| `500 Internal Server Error` on page 2+ (cursor pagination) | Known ClawHub server-side bug: the Convex backend transiently returns 500 when a cursor is passed | The client retries automatically with exponential backoff (up to 5 attempts, 1 s → 2 s → 4 s …). If it persists beyond 5 retries, re-run; the error is transient |
| Skills missing `skill_id` (owner part) | Detail endpoint returned no owner | Skill may be deleted/private; the Collector skips such rows |
| Validation fails with column order error | CSV generated by a different tool | Re-run the Collector to produce a conforming CSV |
| Fewer skills than expected | ClawHub API pagination cursor reset | Re-run; cursor instability is transient and the retry logic handles most cases |
| Some SKILL.md artifacts missing | Skill has no SKILL.md in ClawHub (404) | Expected; skill still appears in CSV; check `--verbose` output for details |
| Artifact download is slow | One HTTP request per skill for SKILL.md | Use `--no-artifacts` when you only need the CSV |

### Known API Quirks

1. **User-Agent required**: ClawHub's Convex backend returns `500 Internal Server Error`
   for any request that lacks a `User-Agent` header. The client sets
   `semia-benchmark-collector/0.1.0` automatically.

2. **Transient 500 on cursor pagination**: After the first page, requests that include a
   `cursor` parameter may transiently receive a `500` response. This is a server-side
   bug. The client handles it with exponential backoff (doubles the wait each attempt,
   starting at 1 s, up to 5 retries). Do not use `sort=trending` — it ignores the cursor
   and produces duplicate results; use the default `sort=updated`.

3. **Owner handle not in list response**: The paginated `/api/v1/skills` endpoint does
   not return the owner handle. A separate `GET /api/v1/skills/{slug}` call per skill
   is required to construct the canonical `skill_id = owner/slug`. This is unavoidable
   with the current API.
