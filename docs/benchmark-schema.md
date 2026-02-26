# Benchmark CSV Schema

This document defines the canonical schema for `output/benchmark.csv`, the primary artifact produced by the Semia-Audit Benchmark Collector.

## Overview

The benchmark CSV enumerates all skills from the OpenClaw SkillHub registry. Each row represents one skill. The file is UTF-8 encoded, comma-delimited, with a header row.

**Output path:** `output/benchmark.csv`

## Required Columns

| Column | Type | Description |
|--------|------|-------------|
| `skill_id` | string | Stable, unique identifier for the skill. Format: `<owner>/<slug>` (e.g., `openai/web-search`). Primary key — must not be empty. |
| `name` | string | Human-readable display name of the skill (e.g., `"Web Search"`). |
| `description` | string | Short description of what the skill does, as provided by the registry. Use `"N/A"` only if the registry lacks this field. |
| `source_url` | string | Canonical URL pointing to the skill's entry in SkillHub (e.g., `https://clawhub.io/skills/openai/web-search`). Must not be empty. |
| `source_type` | string | Origin of the skill listing. One of: `clawhub_registry`, `clawhub_api`, `scraped`. |
| `collected_at` | string (ISO 8601) | UTC timestamp when this row was collected (e.g., `2026-02-26T12:00:00Z`). |

## Provenance Columns

| Column | Type | Description |
|--------|------|-------------|
| `collector_version` | string | Version string of the collector script that produced this row (e.g., `0.1.0`). Allows reproducibility checks. |
| `snapshot_tag` | string | Optional tag identifying the collection snapshot or run (e.g., a date string `2026-02-26` or a run ID). Leave empty string `""` if not applicable. |
| `raw_metadata_url` | string | Direct URL to the raw metadata document (YAML, JSON, or HTML) from which fields were extracted. Leave empty string `""` if not available. |

## Optional Downstream Columns

These columns are populated by the Labeler component, **not** by the Collector. The Collector outputs them as empty strings.

| Column | Type | Description |
|--------|------|-------------|
| `binary_label` | string | Binary mismatch label: `"1"` (mismatch detected), `"0"` (no mismatch), or `""` (unlabeled). |
| `multi_label` | string | Comma-separated list of mismatch categories (e.g., `"hallucination,scope_creep"`), or `""`. |
| `label_source_url` | string | URL to the evidence or analysis that produced the label, or `""`. |

## Complete Column Order

The CSV header row must use exactly this column order:

```
skill_id,name,description,source_url,source_type,collected_at,collector_version,snapshot_tag,raw_metadata_url,binary_label,multi_label,label_source_url
```

## Validation Rules

1. `skill_id` must be non-empty and unique within the file.
2. `source_url` must be non-empty and a valid URL.
3. `name` must be non-empty.
4. `collected_at` must be a valid ISO 8601 UTC timestamp.
5. `source_type` must be one of the allowed enum values.
6. All downstream columns (`binary_label`, `multi_label`, `label_source_url`) may be empty string; the Collector leaves them blank.

## Interpretation

- One row = one skill.
- The Collector targets **all** skills listed in SkillHub at collection time; the expected row count is in the hundreds to low thousands.
- Downstream components (Labeler, Analyzer) treat `skill_id` as the join key.
- The file is overwritten on each collection run unless `--output` is redirected to a new path.

## Example Row

```csv
skill_id,name,description,source_url,source_type,collected_at,collector_version,snapshot_tag,raw_metadata_url,binary_label,multi_label,label_source_url
openai/web-search,Web Search,Search the web using Bing and return top results.,https://clawhub.io/skills/openai/web-search,clawhub_registry,2026-02-26T12:00:00Z,0.1.0,2026-02-26,https://clawhub.io/skills/openai/web-search.yaml,,,
```
