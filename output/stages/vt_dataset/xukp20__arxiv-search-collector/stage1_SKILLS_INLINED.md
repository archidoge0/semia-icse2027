---
name: arxiv-search-collector
description: "Model-driven arXiv retrieval workflow for building a paper set with a manual language parameter: initialize a run, fetch metadata for each model-designed query, let the model filter irrelevant items per query by keep indexes, then merge and dedupe into per-paper metadata directories. Use when query planning and relevance filtering should be done by the model, not rule-based heuristics."
---

# ArXiv Search Collector

Use this skill when you want model-led query planning and model-led relevance filtering.

## Core Principle

Scripts are tools. The model performs the reasoning and decisions:

1. Expand the original topic into multiple focused queries.
2. Run one fetch command per query.
3. Read each query result list and decide keep indexes.
4. Merge kept items and dedupe with one script.

## Step 1: Initialize Run

```bash
python3 scripts/init_collection_run.py \
  --output-root /path/to/data \
  --topic "LLM applications in Lean 4 formalization" \
  --keywords "Lean 4,LLM,formalization" \
  --categories "cs.AI,cs.LO" \
  --target-range 5-10 \
  --lookback 30d \
  --language English
```

This creates a run directory with `task_meta.json`, `task_meta.md`, `query_results/`, and `query_selection/`.

## Language Parameter

- `--language` must be set manually for each collection run.
- Use the same language value across all collector scripts for consistency.
- If `--language` is non-English (for example `Chinese`), generated markdown files are written in that language:
  - `task_meta.md`
  - `query_results/<label>.md`
  - `<arxiv_id>/metadata.md`
  - `papers_index.md`

## Query Writing Requirements

Follow these rules before running per-query fetch:

1. Determine query count from final target range.
- Prefer `3` queries for small/medium targets (`2-5`, `5-10`).
- Prefer `4` queries for larger targets (`10-50` or above).
- Avoid writing too many low-quality queries.

2. Allocate target budget to each query, then oversample.
- Let `target_max` be the upper bound in target range.
- Compute `target_per_query = ceil(target_max / query_count)`.
- Fetch each query with `max_results = target_per_query * 2` (or `* 3` when recall is more important).
- Example: target `5-10`, query count `3` -> `target_per_query=4` -> each query fetches `8-12`.

3. Keep one original-theme query, then add normalized/synonym expansions.
- Query 1 keeps original topic wording.
- Remaining queries use normalized terms and close synonyms.
- Prefer concise noun phrases that match arXiv indexing behavior.

4. Use `OR` inside the same semantic group (synonyms), and `AND` across groups.
- Same-group synonyms should be connected with `OR` to increase recall.
  - Example group A (model terms): `LLM OR "large language model" OR AI`.
  - Example group B (Lean terms): `"Lean 4" OR Lean OR "formal language"`.
- Different semantic groups should be connected with `AND` to keep relevance.
  - Example: `(LLM-group) AND (Lean-group)`.
- Recommended pattern:
  - `(<domain terms with OR>) AND (<method/model terms with OR>) [AND <optional constraint terms>]`

### Query Examples (arXiv API-ready)

Theme A: `LLM applications in Lean 4 formalization`
- `all:"LLM applications in Lean 4 formalization"`
- `(all:"Lean 4" OR all:"Lean" OR all:"formal language") AND (all:"LLM" OR all:"large language model" OR all:"AI")`
- `(all:"Lean" OR all:"formalization") AND (all:"LLM" OR all:"large language model") AND all:"theorem proving"`
- `(all:"Lean" OR all:"proof assistant") AND (all:"AI" OR all:"LLM")`

Theme B: `agentic tool use for code generation`
- `all:"agentic tool use code generation"`
- `(all:"agentic" OR all:"autonomous agent") AND (all:"LLM" OR all:"large language model")`
- `(all:"tool use" OR all:"function calling") AND (all:"coding assistant" OR all:"code generation")`

Theme C: `multimodal reasoning with retrieval`
- `all:"multimodal reasoning retrieval"`
- `(all:"multimodal" OR all:"vision language") AND (all:"retrieval" OR all:"RAG")`
- `(all:"multimodal model" OR all:"vision language model") AND (all:"reasoning" OR all:"tool use")`

## Step 2: Fetch One Query at a Time

Model defines queries manually, for example:

- `all:"Lean 4"`
- `all:"LLM formalization"`
- `all:"AI formal verification"`

Recommended batch mode (safe defaults, serial execution):

```bash
python3 scripts/fetch_queries_batch.py \
  --run-dir /path/to/run-dir \
  --plan-json /path/to/query_plan.json
```

In batch mode, the script auto-applies:

- serial API calls
- `--min-interval-sec 5`
- `--retry-max 4`
- `--retry-base-sec 5`
- `--retry-max-sec 120`
- `--retry-jitter-sec 1`
- per-run rate-state file (`<run_dir>/.runtime/arxiv_api_state.json`) for throttling
- auto `max_results` from `target_range` and query count (default oversample `x2`, cap `60`)
- default language/categories from `task_meta.json`

Minimal `query_plan.json` only needs `label` and `query`.
See `references/query-plan-format.md`.
You normally do not need to set fetch-control args manually.

If you need one-by-one manual fetch, run each query:

```bash
python3 scripts/fetch_query_metadata.py \
  --run-dir /path/to/run-dir \
  --label lean4 \
  --query 'all:"Lean 4"' \
  --max-results 30 \
  --min-interval-sec 5 \
  --retry-max 4 \
  --language English
```

Output files:

- `query_results/<label>.json` (indexed full metadata list)
- `query_results/<label>.md` (human-readable preview)

Date range is applied directly in arXiv API `search_query` via `submittedDate:[... TO ...]`.
No second local date-filter pass is performed.

Rate-limit controls in `fetch_query_metadata.py`:

- `--min-interval-sec` (default `5.0`)
- `--retry-max` (default `4`)
- `--retry-base-sec` (default `5.0`)
- `--retry-max-sec` (default `120.0`)
- `--retry-jitter-sec` (default `1.0`)
- `--rate-state-path` (optional override; default is `<run_dir>/.runtime/arxiv_api_state.json`)
- `--force` to bypass cache and re-fetch

## Step 3: Model Filters Relevance

For each query list, the model reads indexed results and decides what to keep.

Use keep specs by index and/or arXiv ID when merging.
To explicitly drop one weak query in later iterations, set that label to an empty keep list in `selection-json`.

## Step 4: Merge and Dedupe

```bash
python3 scripts/merge_selected_papers.py \
  --run-dir /path/to/run-dir \
  --keep lean4:0,2,4 \
  --keep llm-formalization:1,3 \
  --language English
```

or with `selection-json`:

```json
{
  "lean4-round1": [0, 2, 4],
  "lean4-round2": [],
  "formalization-round2": [1, 3, 5]
}
```

An empty list means this query label is intentionally dropped (`keep 0`).

This writes final outputs:

- `<arxiv_id>/metadata.json`
- `<arxiv_id>/metadata.md`
- `papers_index.json`
- `papers_index.md`

## Step 5: Iterative Retry Loop (Incremental)

If relevance is weak or final count is insufficient after Step 4, iterate:

1. Review `papers_index.md` and per-paper metadata quality.
2. Adjust query plan (usually broaden with additional synonym `OR` terms, keep cross-group `AND` constraints).
3. Fetch additional query results with new labels.
4. Re-run merge in incremental mode:

```bash
python3 scripts/merge_selected_papers.py \
  --run-dir /path/to/run-dir \
  --incremental \
  --selection-json /path/to/updated_selection.json \
  --language English
```

Incremental behavior:

- Previous label selections are loaded from `query_selection/selected_by_query.json`.
- Labels provided in the new `selection-json` override previous selections for those labels.
- New labels can be added.
- Old labels can be dropped by setting `[]`.

Stop retrying when:

- relevance is acceptable, or
- additional broadened queries mainly add low-relevance papers.

If relevant papers are genuinely scarce, it is valid to finish below the original minimum target range.

## Notes

- Keep API concurrency conservative by controlling query count and `--max-results`.
- Keep per-query fetch serial (no parallel API calls in Stage A).
- Reuse cache by default for identical query/date/request settings; only use `--force` when necessary.
- Prefer default run-local rate-state so all steps in the same run share one cooldown/throttling state.
- If arXiv API returns `429 Too Many Requests`, retry later and/or increase `--min-interval-sec`.
- Prefer explicit, narrow queries and let the model filter aggressively.
- Use `references/io-contract.md` for exact files and schema.

## Related Skills

This skill is a sub-skill of `arxiv-summarizer-orchestrator`.

Pipeline position:

1. Step 1 (collection): `arxiv-search-collector` (this skill)
2. Step 2 (per-paper processing): `arxiv-paper-processor`
3. Step 3 (batch reporting): `arxiv-batch-reporter`

This skill produces the initial paper-set structure and metadata that Stage B and Stage C depend on.

## [Additional Markdown]

### references/io-contract.md

# I/O Contract

## Scripts

- `scripts/init_collection_run.py`
- `scripts/fetch_queries_batch.py`
- `scripts/fetch_query_metadata.py`
- `scripts/merge_selected_papers.py`

## Query Planning Policy (Model-side)

- Choose `3-4` total queries based on final target size.
- Split `target_max` across queries: `target_per_query = ceil(target_max / query_count)`.
- Set per-query fetch size as `target_per_query * 2` or `target_per_query * 3`.
- Keep one query close to original topic text.
- Use the remaining queries for normalized and synonym-expanded wording.
- Use `OR` for synonyms in the same semantic group.
  - Example model group: `(all:"LLM" OR all:"large language model" OR all:"AI")`.
  - Example domain group: `(all:"Lean 4" OR all:"Lean" OR all:"formal language")`.
- Use `AND` across different semantic groups to preserve relevance.
  - Example: `(model-group) AND (domain-group) AND all:"theorem proving"`.
- Allow iterative retry rounds:
  - If relevance is low, generate new query labels and fetch again.
  - If count is low, slightly broaden synonym groups with `OR`.
  - If new results are low quality, do not force low-quality additions; finishing below target minimum is acceptable.

## 1) init_collection_run.py

Creates a new run directory under `--output-root`.

Inputs:

- `--topic` and optional `--keywords`, `--categories`
- `--target-range`
- `--lookback` or `--from-date` + `--to-date`
- `--language` (markdown output language, default English)

Outputs:

- `task_meta.json`
- `task_meta.md`
- `query_results/`
- `query_selection/`

Notes:

- All generated markdown files follow the selected `--language` / `params.language`.

`task_meta.json` includes workflow logs:

- `query_plan`: executed query descriptors
- `query_fetch_logs`: per-query fetch stats
- `selection_logs`: merge/selection records

### `task_meta.json` full schema

Top-level fields (current implementation):

- `generated_at`: run creation timestamp (ISO 8601)
- `run_dir`: absolute run directory path
- `params`: request parameters captured at initialization
- `notes`: optional free-text notes from `init_collection_run.py`
- `query_plan`: query descriptors appended by `fetch_query_metadata.py`
- `query_fetch_logs`: per-query fetch logs appended by `fetch_query_metadata.py`
- `selection_logs`: merge logs appended by `merge_selected_papers.py`
- `execution` (optional): merge summary appended by `merge_selected_papers.py`

`params` object:

- `topic`
- `keywords` (list of strings)
- `categories` (list of strings)
- `target_range`
- `lookback`
- `from_date`
- `to_date`
- `language`
- `language_normalized`

`execution` object (added after merge):

- `selected_count`
- `candidate_after_merge`

Minimal initialization example (before merge):

```json
{
  "generated_at": "2026-02-14T00:00:00+00:00",
  "run_dir": "/.../topic-20260214-000000-30d",
  "params": {
    "topic": "LLM applications in Lean 4 formalization",
    "keywords": ["Lean 4", "LLM", "formalization"],
    "categories": ["cs.AI", "cs.LO"],
    "target_range": "5-10",
    "lookback": "30d",
    "from_date": "2026-01-15",
    "to_date": "2026-02-14",
    "language": "English",
    "language_normalized": "en"
  },
  "notes": "",
  "query_plan": [],
  "query_fetch_logs": [],
  "selection_logs": []
}
```

Post-merge, an `execution` object is added:

```json
{
  "execution": {
    "selected_count": 8,
    "candidate_after_merge": 8
  }
}
```

## 2) fetch_queries_batch.py

Runs `fetch_query_metadata.py` serially over a query plan JSON and applies safe defaults.

Inputs:

- `--run-dir`
- `--plan-json` (list or `{ "queries": [...] }`)
- optional:
  - `--language`
  - `--rate-state-path` (throttle state path; optional override)
  - `--default-max-results` (global override)
  - `--oversample-factor` (default `2`, used when auto-deriving per-query `max_results`)
  - `--max-results-cap` (default `60`)
  - `--min-interval-sec` / retry args (forwarded to each query fetch)
  - `--continue-on-error`
  - `--print-commands`
  - `--fetch-script`, `--python-bin`

Defaults applied automatically:

- serial execution
- rate-limit controls (`min-interval`, retries)
- run-local rate-state (`<run_dir>/.runtime/arxiv_api_state.json`) unless overridden
- default language from `task_meta.json > params.language`
- default categories from `task_meta.json > params.categories`
- per-query `max_results` from `target_range` and query count (unless overridden)

Outputs:

- Per-query outputs created by `fetch_query_metadata.py`
- one stdout summary JSON with per-query statuses

## 3) fetch_query_metadata.py

Runs one arXiv API query and writes indexed results.
Date window is pushed to API-side query using `submittedDate:[YYYYMMDDHHMM TO YYYYMMDDHHMM]`.

Inputs:

- `--run-dir`
- `--label`
- `--query`
- optional: `--max-results`, `--categories`, `--from-date`, `--to-date`, `--language`
- optional rate-limit controls:
  - `--min-interval-sec`
  - `--retry-max`
  - `--retry-base-sec`
  - `--retry-max-sec`
  - `--retry-jitter-sec`
- optional throttle state override: `--rate-state-path`
- default throttle state path (if not overridden): `<run_dir>/.runtime/arxiv_api_state.json`
- optional cache control: `--force`

Outputs:

- `query_results/<label>.json`
- `query_results/<label>.md`

`<label>.json` schema:

- `label`
- `query`
- `effective_query`
- `from_date`, `to_date`
- `results`: list of paper objects with `index`

### `task_meta.json > query_fetch_logs` schema

Each query fetch appends one log object:

- `label`: query label
- `api_returned_count`: number of entries returned by API (already date-filtered by `submittedDate`)
- `date_filter_mode`: currently `api_submittedDate`
- `json_path`: path to `query_results/<label>.json`
- `md_path`: path to `query_results/<label>.md`
- `language`: user language string
- `language_normalized`: normalized language code (`en` or `zh`)
- `cache_hit`: whether outputs came from compatible local cache
- `request_attempts`: number of request attempts to arXiv API (`0` when cache hit)
- `request_wait_seconds`: cumulative wait time from interval control + retry waits
- `rate_state_path`: effective throttle state path used for this fetch

Example:

```json
{
  "label": "lean4",
  "api_returned_count": 2,
  "date_filter_mode": "api_submittedDate",
  "json_path": ".../query_results/lean4.json",
  "md_path": ".../query_results/lean4.md",
  "language": "English",
  "language_normalized": "en",
  "cache_hit": false,
  "request_attempts": 1,
  "request_wait_seconds": 5.1,
  "rate_state_path": "/path/to/run/.runtime/arxiv_api_state.json"
}
```

## 4) merge_selected_papers.py

Merges model selections and dedupes by arXiv ID.

Inputs:

- `--run-dir`
- keep selections by index: `--keep label:0,2,5`
- optional keep by id: `--keep-id label:2601.00001,2601.00002`
- optional `--selection-json`
  - format A: `label -> [indexes_or_ids]`
  - format B: `label -> { keep_indexes: [...], keep_ids: [...] }`
  - empty list/object means explicit `keep 0` for that label
- optional `--incremental`
  - loads previous `query_selection/selected_by_query.json` as base
  - labels present in current `selection-json` override previous values
- optional `--language` (markdown output language)

Outputs:

- `query_selection/selected_by_query.json`
- `query_selection/merged_selected_raw.json`
- `<arxiv_id>/metadata.json`
- `<arxiv_id>/metadata.md`
- `papers_index.json`
- `papers_index.md`

Incremental notes:

- Running merge repeatedly is supported.
- Stale paper directories from previous merge outputs are removed when they are no longer selected.
- A run may end with fewer papers than original target range if relevance constraints require it.

## Per-paper metadata fields

Each `metadata.json` keeps arXiv metadata and selection provenance:

- `id`, `base_id`
- `title`, `summary`, `authors`
- `published`, `updated`
- `primary_category`, `categories`
- `abs_url`, `pdf_url`
- `selected_from_labels`

### references/query-plan-format.md

# Query Plan Format

`fetch_queries_batch.py` accepts either:

- a JSON list of query items, or
- a JSON object with a `queries` list.

## Minimal Plan (Recommended)

Only `label` and `query` are required.

```json
[
  {
    "label": "lean4",
    "query": "all:\"Lean 4\""
  },
  {
    "label": "theorem-proving",
    "query": "all:\"interactive theorem proving\""
  },
  {
    "label": "llm-formalization",
    "query": "all:\"LLM formalization\""
  }
]
```

With this minimal plan, batch fetch auto-fills:

- `max_results` (derived from `target_range` and query count)
  - default rule: `target_per_query * 2`, capped by `--max-results-cap` (default `60`)
- language and categories from `task_meta.json`
- conservative rate-limit controls and retries
- run-local throttle state (per-run cooldown/throttling)

## Query Design Recommendation

- Build synonym groups with `OR` to improve recall.
  - Example model group: `(all:"LLM" OR all:"large language model" OR all:"AI")`
  - Example Lean group: `(all:"Lean 4" OR all:"Lean" OR all:"formal language")`
- Combine different groups with `AND` to keep topical relevance.
  - Example combined query:
    - `(all:"Lean 4" OR all:"Lean" OR all:"formal language") AND (all:"LLM" OR all:"large language model" OR all:"AI")`
- Keep one query close to original user wording, then add 2-3 expanded queries using this pattern.

## Iterative Retry Pattern

When first-round relevance is weak or final count is insufficient:

1. Add a new query plan file (for example `query_plan_round2.json`) with new labels.
2. Run `fetch_queries_batch.py` again for this run directory.
3. Update merge selection using `--incremental` and `selection-json`.
   - Set a label to `[]` to explicitly drop that query output (`keep 0`).
   - Keep previous good labels, and add new better labels.

Example update:

```json
{
  "lean4-round1": [0, 2, 4],
  "lean4-round2-broad": [],
  "lean-round2-refined": [1, 3, 5]
}
```

## Optional Per-query Overrides

```json
{
  "queries": [
    {
      "label": "lean4",
      "query": "all:\"Lean 4\"",
      "max_results": 20
    },
    {
      "label": "llm-formalization",
      "query": "all:\"LLM formalization\"",
      "categories": "cs.AI,cs.LO"
    }
  ]
}
```

Supported optional keys per item:

- `max_results`
- `categories`
- `from_date`, `to_date`
- `sort_by`, `sort_order`
- `start`
- `request_timeout`
- `user_agent`
- `language`

Global rate-state path is configured on the command line (not per item):

- `fetch_queries_batch.py --rate-state-path /path/to/arxiv_api_state.json`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xukp20",
  "slug": "arxiv-search-collector",
  "displayName": "Arxiv Search Collector",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771071167907,
    "commit": "https://github.com/openclaw/skills/commit/f412d9352aa949b39fcc1a07fdd5391d60853e51"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "ArXiv Search Collector"
  short_description: "Plan queries and collect deduped arXiv metadata into dirs"
  default_prompt: "Collect arXiv candidates into a base directory from user search parameters."
```

### scripts/fetch_queries_batch.py

```python
#!/usr/bin/env python3
"""Serially fetch multiple arXiv queries with safe defaults and cache-friendly behavior."""

from __future__ import annotations

import argparse
import json
import math
import re
import shlex
import subprocess
from pathlib import Path
from typing import Any


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run fetch_query_metadata.py for multiple query items in serial mode."
    )
    parser.add_argument("--run-dir", required=True, help="Run directory initialized by init_collection_run.py.")
    parser.add_argument(
        "--plan-json",
        required=True,
        help="Query plan JSON path. Supports list or {'queries': [...]} format.",
    )
    parser.add_argument("--python-bin", default="python3", help="Python executable for sub-calls.")
    parser.add_argument(
        "--fetch-script",
        default="",
        help="Optional explicit path to fetch_query_metadata.py.",
    )
    parser.add_argument(
        "--language",
        default="",
        help="Language override. If empty, use task_meta.json params.language.",
    )
    parser.add_argument(
        "--rate-state-path",
        default="",
        help=(
            "Optional rate-state JSON path forwarded to fetch_query_metadata.py. "
            "Default: <run_dir>/.runtime/arxiv_api_state.json."
        ),
    )
    parser.add_argument(
        "--oversample-factor",
        type=int,
        default=2,
        help="Auto max_results multiplier over target_per_query. Default 2.",
    )
    parser.add_argument(
        "--default-max-results",
        type=int,
        default=0,
        help="Optional global max_results override. 0 means auto-derive.",
    )
    parser.add_argument(
        "--max-results-cap",
        type=int,
        default=60,
        help="Cap for auto-derived per-query max_results. Default 60.",
    )
    parser.add_argument(
        "--min-interval-sec",
        type=float,
        default=5.0,
        help="Passed to fetch_query_metadata.py. Default 5.0.",
    )
    parser.add_argument(
        "--retry-max",
        type=int,
        default=4,
        help="Passed to fetch_query_metadata.py. Default 4.",
    )
    parser.add_argument(
        "--retry-base-sec",
        type=float,
        default=5.0,
        help="Passed to fetch_query_metadata.py. Default 5.0.",
    )
    parser.add_argument(
        "--retry-max-sec",
        type=float,
        default=120.0,
        help="Passed to fetch_query_metadata.py. Default 120.0.",
    )
    parser.add_argument(
        "--retry-jitter-sec",
        type=float,
        default=1.0,
        help="Passed to fetch_query_metadata.py. Default 1.0.",
    )
    parser.add_argument(
        "--continue-on-error",
        action="store_true",
        help="Continue remaining items when one query fetch fails.",
    )
    parser.add_argument(
        "--print-commands",
        action="store_true",
        help="Print fully resolved per-query commands before execution.",
    )
    return parser.parse_args()


def load_json(path: Path) -> Any:
    return json.loads(path.read_text())


def load_task_meta(run_dir: Path) -> dict[str, Any]:
    path = run_dir / "task_meta.json"
    if not path.exists():
        return {}
    try:
        data = load_json(path)
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:80] or "query"


def parse_target_max(raw: str) -> int:
    value = str(raw or "").strip()
    m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", value)
    if m:
        return max(1, int(m.group(2)))
    if value.isdigit():
        return max(1, int(value))
    return 10


def parse_last_json_block(raw: str) -> dict[str, Any]:
    lines = raw.strip().splitlines()
    for idx in range(len(lines) - 1, -1, -1):
        if lines[idx].lstrip().startswith("{"):
            chunk = "\n".join(lines[idx:])
            try:
                data = json.loads(chunk)
            except json.JSONDecodeError:
                continue
            if isinstance(data, dict):
                return data
    return {}


def normalize_categories(value: Any) -> str:
    if isinstance(value, list):
        return ",".join(str(x).strip() for x in value if str(x).strip())
    if value is None:
        return ""
    return str(value).strip()


def normalize_plan(plan_data: Any) -> list[dict[str, Any]]:
    if isinstance(plan_data, dict):
        queries = plan_data.get("queries", [])
    elif isinstance(plan_data, list):
        queries = plan_data
    else:
        raise ValueError("Plan JSON must be a list or an object with `queries` list.")

    if not isinstance(queries, list) or not queries:
        raise ValueError("Plan JSON has no query items.")

    out: list[dict[str, Any]] = []
    for i, item in enumerate(queries):
        if not isinstance(item, dict):
            raise ValueError(f"Plan item at index {i} must be an object.")
        query = str(item.get("query", "")).strip()
        if not query:
            raise ValueError(f"Plan item at index {i} missing non-empty `query`.")
        label = str(item.get("label", "")).strip() or slugify(query)
        out.append({**item, "query": query, "label": label})
    return out


def default_rate_state_path(run_dir: Path) -> str:
    return str((run_dir / ".runtime" / "arxiv_api_state.json").resolve())


def run() -> int:
    args = parse_args()
    run_dir = Path(args.run_dir).expanduser().resolve()
    if not run_dir.exists() or not run_dir.is_dir():
        print(f"[ERROR] run directory not found: {run_dir}")
        return 1

    plan_path = Path(args.plan_json).expanduser().resolve()
    if not plan_path.exists():
        print(f"[ERROR] plan json not found: {plan_path}")
        return 1

    if args.fetch_script.strip():
        fetch_script = Path(args.fetch_script).expanduser().resolve()
    else:
        fetch_script = Path(__file__).resolve().parent / "fetch_query_metadata.py"
    if not fetch_script.exists():
        print(f"[ERROR] fetch script not found: {fetch_script}")
        return 1

    task_meta = load_task_meta(run_dir)
    params = task_meta.get("params", {}) if isinstance(task_meta, dict) else {}
    plan_data = load_json(plan_path)
    items = normalize_plan(plan_data)

    query_count = len(items)
    target_max = parse_target_max(params.get("target_range", "5-10"))
    target_per_query = int(math.ceil(target_max / max(1, query_count)))

    if args.default_max_results > 0:
        auto_max_results = args.default_max_results
    else:
        auto_max_results = target_per_query * max(1, args.oversample_factor)
        auto_max_results = max(6, auto_max_results)
        auto_max_results = min(max(1, args.max_results_cap), auto_max_results)

    default_language = args.language.strip() or str(params.get("language", "English"))
    default_categories = normalize_categories(params.get("categories", []))
    effective_rate_state_path = args.rate_state_path.strip() or default_rate_state_path(run_dir)

    results: list[dict[str, Any]] = []
    failed = 0

    for idx, item in enumerate(items, start=1):
        label = str(item.get("label", "")).strip()
        query = str(item.get("query", "")).strip()
        max_results = item.get("max_results")
        if max_results is None:
            max_results = auto_max_results
        try:
            max_results_int = int(max_results)
        except (TypeError, ValueError):
            max_results_int = auto_max_results
        if max_results_int <= 0:
            max_results_int = auto_max_results

        categories = normalize_categories(item.get("categories", ""))
        if not categories:
            categories = default_categories

        language = str(item.get("language", "")).strip() or default_language

        cmd = [
            args.python_bin,
            str(fetch_script),
            "--run-dir",
            str(run_dir),
            "--label",
            label,
            "--query",
            query,
            "--max-results",
            str(max_results_int),
            "--min-interval-sec",
            str(args.min_interval_sec),
            "--retry-max",
            str(args.retry_max),
            "--retry-base-sec",
            str(args.retry_base_sec),
            "--retry-max-sec",
            str(args.retry_max_sec),
            "--retry-jitter-sec",
            str(args.retry_jitter_sec),
            "--language",
            language,
            "--rate-state-path",
            effective_rate_state_path,
        ]

        if categories:
            cmd += ["--categories", categories]

        optional_map = [
            ("from_date", "--from-date"),
            ("to_date", "--to-date"),
            ("sort_by", "--sort-by"),
            ("sort_order", "--sort-order"),
            ("start", "--start"),
            ("request_timeout", "--request-timeout"),
            ("user_agent", "--user-agent"),
        ]
        for key, flag in optional_map:
            val = item.get(key)
            if val is None:
                continue
            val_str = str(val).strip()
            if val_str:
                cmd += [flag, val_str]

        if args.print_commands:
            print(f"[CMD {idx}/{query_count}] " + " ".join(shlex.quote(x) for x in cmd))

        proc = subprocess.run(cmd, text=True, capture_output=True)
        parsed = parse_last_json_block(proc.stdout)

        entry: dict[str, Any] = {
            "index": idx - 1,
            "label": label,
            "query": query,
            "status": "ok" if proc.returncode == 0 else "error",
            "return_code": proc.returncode,
            "max_results": max_results_int,
            "language": language,
            "categories": categories,
            "rate_state_path": effective_rate_state_path,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
        }
        if parsed:
            entry["result"] = parsed
        results.append(entry)

        if proc.returncode != 0:
            failed += 1
            if not args.continue_on_error:
                break

    summary = {
        "run_dir": str(run_dir),
        "plan_json": str(plan_path),
        "query_count": query_count,
        "default_language": default_language,
        "target_max": target_max,
        "target_per_query": target_per_query,
        "auto_max_results": auto_max_results,
        "rate_limit_defaults": {
            "min_interval_sec": args.min_interval_sec,
            "retry_max": args.retry_max,
            "retry_base_sec": args.retry_base_sec,
            "retry_max_sec": args.retry_max_sec,
            "retry_jitter_sec": args.retry_jitter_sec,
            "rate_state_path": effective_rate_state_path,
        },
        "executed": len(results),
        "failed": failed,
        "succeeded": len(results) - failed,
        "results": results,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 1 if failed > 0 else 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

### scripts/fetch_query_metadata.py

```python
#!/usr/bin/env python3
"""Fetch one arXiv query result list and store it as indexed JSON/Markdown."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import random
import re
import time
from contextlib import contextmanager
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

try:
    import fcntl
except ImportError:  # pragma: no cover - non-Unix fallback
    fcntl = None

ARXIV_API_URL = "https://export.arxiv.org/api/query"
ATOM_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch one query result set from arXiv API.")
    parser.add_argument("--run-dir", required=True, help="Run directory initialized by init_collection_run.py.")
    parser.add_argument("--query", required=True, help="Raw arXiv search_query string.")
    parser.add_argument("--label", default="", help="Query label for output files.")
    parser.add_argument("--categories", default="", help="Optional categories appended as cat filter.")
    parser.add_argument("--max-results", type=int, default=40, help="arXiv max_results for this query.")
    parser.add_argument("--start", type=int, default=0, help="arXiv start index.")
    parser.add_argument(
        "--sort-by",
        default="submittedDate",
        choices=["relevance", "lastUpdatedDate", "submittedDate"],
    )
    parser.add_argument(
        "--sort-order", default="descending", choices=["ascending", "descending"]
    )
    parser.add_argument("--from-date", default="", help="Override start date YYYY-MM-DD.")
    parser.add_argument("--to-date", default="", help="Override end date YYYY-MM-DD.")
    parser.add_argument("--request-timeout", type=int, default=30, help="HTTP timeout seconds.")
    parser.add_argument(
        "--user-agent",
        default="arxiv-query-fetcher/1.0 (contact: local-agent)",
        help="HTTP user agent.",
    )
    parser.add_argument(
        "--language",
        default="",
        help="Optional markdown language override. If empty, use task_meta.json params.language.",
    )
    parser.add_argument(
        "--rate-state-path",
        default="",
        help=(
            "Optional rate-state JSON path. Default: "
            "<run_dir>/.runtime/arxiv_api_state.json"
        ),
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ignore cache and force a new API request.",
    )
    parser.add_argument(
        "--min-interval-sec",
        type=float,
        default=5.0,
        help="Minimum interval between API requests in seconds. Default 5.0.",
    )
    parser.add_argument(
        "--retry-max",
        type=int,
        default=4,
        help="Max retries on 429/503/network errors. Total attempts = retry-max + 1.",
    )
    parser.add_argument(
        "--retry-base-sec",
        type=float,
        default=5.0,
        help="Base retry backoff seconds before exponential growth.",
    )
    parser.add_argument(
        "--retry-max-sec",
        type=float,
        default=120.0,
        help="Cap for each retry wait duration in seconds.",
    )
    parser.add_argument(
        "--retry-jitter-sec",
        type=float,
        default=1.0,
        help="Random jitter upper bound added to each retry wait.",
    )
    return parser.parse_args()


def split_csv(raw: str) -> list[str]:
    return [item.strip() for item in raw.split(",") if item.strip()]


def normalize_language(raw: str) -> str:
    low = raw.strip().lower()
    if low in {"zh", "zh-cn", "zh-hans", "chinese", "cn", "中文", "汉语", "简体中文"}:
        return "zh"
    return "en"


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:80] or "query"


def parse_date(raw: str, *, end_of_day: bool) -> dt.datetime:
    base = dt.datetime.strptime(raw, "%Y-%m-%d")
    if end_of_day:
        base = base.replace(hour=23, minute=59, second=59)
    return base.replace(tzinfo=dt.timezone.utc)


def normalize_arxiv_id(raw: str) -> str:
    raw = raw.strip()
    if not raw:
        return ""
    m = re.search(r"/(?:abs|pdf)/([^/?#]+)", raw)
    if m:
        return m.group(1)
    return raw.split("/")[-1]


def xml_text(node: ET.Element, path: str) -> str:
    sub = node.find(path, ATOM_NS)
    if sub is None or sub.text is None:
        return ""
    return " ".join(sub.text.split())


def parse_atom(xml_bytes: bytes) -> list[dict[str, Any]]:
    root = ET.fromstring(xml_bytes)
    out: list[dict[str, Any]] = []

    for entry in root.findall("atom:entry", ATOM_NS):
        versioned_id = normalize_arxiv_id(xml_text(entry, "atom:id"))
        base_id = re.sub(r"v\d+$", "", versioned_id)

        categories = [
            c.attrib.get("term", "").strip()
            for c in entry.findall("atom:category", ATOM_NS)
            if c.attrib.get("term")
        ]
        primary_node = entry.find("arxiv:primary_category", ATOM_NS)
        primary_category = (
            primary_node.attrib.get("term", "").strip()
            if primary_node is not None
            else (categories[0] if categories else "")
        )

        authors = [
            " ".join(a.text.split())
            for a in entry.findall("atom:author/atom:name", ATOM_NS)
            if a.text
        ]

        abs_url = f"https://arxiv.org/abs/{versioned_id}" if versioned_id else ""
        pdf_url = f"https://arxiv.org/pdf/{versioned_id}.pdf" if versioned_id else ""
        for link in entry.findall("atom:link", ATOM_NS):
            href = link.attrib.get("href", "")
            if not href:
                continue
            title = link.attrib.get("title", "")
            media_type = link.attrib.get("type", "")
            rel = link.attrib.get("rel", "")
            if title == "pdf" or media_type == "application/pdf":
                pdf_url = href
            elif rel == "alternate" and media_type == "text/html":
                abs_url = href

        out.append(
            {
                "id": versioned_id,
                "base_id": base_id,
                "title": xml_text(entry, "atom:title"),
                "summary": xml_text(entry, "atom:summary"),
                "authors": authors,
                "published": xml_text(entry, "atom:published"),
                "updated": xml_text(entry, "atom:updated"),
                "primary_category": primary_category,
                "categories": categories,
                "comment": xml_text(entry, "arxiv:comment"),
                "journal_ref": xml_text(entry, "arxiv:journal_ref"),
                "doi": xml_text(entry, "arxiv:doi"),
                "abs_url": abs_url,
                "pdf_url": pdf_url,
            }
        )

    return out


def build_effective_query(raw_query: str, categories: list[str]) -> str:
    query = raw_query.strip()
    if not categories:
        return query
    cat_clause = "(" + " OR ".join(f"cat:{c}" for c in categories) + ")"
    return f"{cat_clause} AND ({query})"


def to_arxiv_submitted_ts(raw_date: str, *, end_of_day: bool) -> str:
    date_obj = dt.datetime.strptime(raw_date, "%Y-%m-%d")
    hhmm = "2359" if end_of_day else "0000"
    return f"{date_obj.strftime('%Y%m%d')}{hhmm}"


def attach_submitted_date_clause(query: str, from_date: str, to_date: str) -> str:
    # Avoid duplicating a custom date clause if the caller already provided one.
    if re.search(r"submittedDate\s*:\s*\[", query, flags=re.IGNORECASE):
        return query
    start_ts = to_arxiv_submitted_ts(from_date, end_of_day=False)
    end_ts = to_arxiv_submitted_ts(to_date, end_of_day=True)
    date_clause = f"submittedDate:[{start_ts} TO {end_ts}]"
    return f"({query}) AND {date_clause}"


def load_task_meta(run_dir: Path) -> dict[str, Any]:
    path = run_dir / "task_meta.json"
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def save_task_meta(run_dir: Path, task_meta: dict[str, Any]) -> None:
    path = run_dir / "task_meta.json"
    path.write_text(json.dumps(task_meta, indent=2, ensure_ascii=False) + "\n")


def load_rate_state(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def save_rate_state(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def default_rate_state_path(run_dir: Path) -> Path:
    return run_dir / ".runtime" / "arxiv_api_state.json"


@contextmanager
def rate_state_lock(lock_path: Path):
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+") as lock_fp:
        if fcntl is not None:
            fcntl.flock(lock_fp.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if fcntl is not None:
                fcntl.flock(lock_fp.fileno(), fcntl.LOCK_UN)


def acquire_request_slot(state_path: Path, min_interval_sec: float) -> float:
    interval = max(0.0, min_interval_sec)
    lock_path = state_path.with_name(f"{state_path.name}.lock")
    with rate_state_lock(lock_path):
        state = load_rate_state(state_path)
        now_ts = time.time()
        last_ts = float(state.get("last_request_ts", 0.0) or 0.0)
        cooldown_until_ts = float(state.get("cooldown_until_ts", 0.0) or 0.0)
        wait_sec = max(0.0, interval - (now_ts - last_ts), cooldown_until_ts - now_ts)
        if wait_sec > 0:
            time.sleep(wait_sec)
        reserved_ts = time.time()
        state["last_request_ts"] = reserved_ts
        state["last_request_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
        if cooldown_until_ts <= reserved_ts:
            state.pop("cooldown_until_ts", None)
            state.pop("cooldown_until_utc", None)
        save_rate_state(state_path, state)
    return wait_sec


def register_server_cooldown(state_path: Path, cooldown_sec: float) -> None:
    cooldown = max(0.0, cooldown_sec)
    if cooldown <= 0:
        return
    lock_path = state_path.with_name(f"{state_path.name}.lock")
    with rate_state_lock(lock_path):
        state = load_rate_state(state_path)
        now_ts = time.time()
        old_until_ts = float(state.get("cooldown_until_ts", 0.0) or 0.0)
        new_until_ts = max(old_until_ts, now_ts + cooldown)
        state["cooldown_until_ts"] = new_until_ts
        state["cooldown_until_utc"] = dt.datetime.fromtimestamp(
            new_until_ts,
            tz=dt.timezone.utc,
        ).isoformat()
        save_rate_state(state_path, state)


def parse_retry_after_seconds(raw_value: str) -> float:
    value = (raw_value or "").strip()
    if not value:
        return 0.0
    if re.fullmatch(r"\d+", value):
        return max(0.0, float(int(value)))
    try:
        parsed = parsedate_to_datetime(value)
    except Exception:
        return 0.0
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    delta = (parsed - dt.datetime.now(dt.timezone.utc)).total_seconds()
    return max(0.0, delta)


def fetch_with_retry(
    *,
    url: str,
    user_agent: str,
    request_timeout: int,
    state_path: Path,
    min_interval_sec: float,
    retry_max: int,
    retry_base_sec: float,
    retry_max_sec: float,
    retry_jitter_sec: float,
) -> tuple[bytes, int, float]:
    attempts = 0
    total_wait_sec = 0.0
    max_retries = max(0, retry_max)
    base_backoff = max(0.0, retry_base_sec)
    cap_backoff = max(base_backoff, retry_max_sec)
    jitter_cap = max(0.0, retry_jitter_sec)

    while True:
        attempts += 1
        total_wait_sec += acquire_request_slot(state_path, min_interval_sec)

        req = Request(url, headers={"User-Agent": user_agent})
        try:
            with urlopen(req, timeout=request_timeout) as resp:
                body = resp.read()
            return body, attempts, total_wait_sec
        except HTTPError as exc:
            retryable = exc.code in {429, 503}
            retry_after_sec = parse_retry_after_seconds(exc.headers.get("Retry-After", ""))
            backoff_sec = min(cap_backoff, base_backoff * (2 ** (attempts - 1)))

            if not retryable or attempts > (max_retries + 1):
                if exc.code == 429:
                    cooldown_sec = retry_after_sec if retry_after_sec > 0 else max(
                        min_interval_sec,
                        backoff_sec,
                    )
                    register_server_cooldown(state_path, cooldown_sec)
                    print(
                        "[ERROR] arXiv API returned 429 (Too Many Requests). "
                        f"Cooldown registered for {cooldown_sec:.1f}s."
                    )
                else:
                    print(f"[ERROR] arXiv API HTTP error: {exc}")
                raise

            wait_sec = retry_after_sec if retry_after_sec > 0 else backoff_sec
            wait_sec += random.uniform(0.0, jitter_cap)
            register_server_cooldown(state_path, wait_sec)
            total_wait_sec += wait_sec
            print(
                f"[WARN] arXiv API HTTP {exc.code}, retrying in {wait_sec:.1f}s "
                f"(attempt {attempts}/{max_retries + 1})"
            )
            time.sleep(wait_sec)
        except (URLError, TimeoutError) as exc:
            if attempts > (max_retries + 1):
                print(f"[ERROR] arXiv API request failed: {exc}")
                raise
            backoff_sec = min(cap_backoff, base_backoff * (2 ** (attempts - 1)))
            wait_sec = backoff_sec + random.uniform(0.0, jitter_cap)
            total_wait_sec += wait_sec
            print(
                f"[WARN] arXiv API network error, retrying in {wait_sec:.1f}s "
                f"(attempt {attempts}/{max_retries + 1})"
            )
            time.sleep(wait_sec)


def load_cached_payload_if_compatible(
    *,
    json_path: Path,
    md_path: Path,
    label: str,
    query: str,
    effective_query: str,
    categories: list[str],
    from_date: str,
    to_date: str,
    request_params: dict[str, Any],
) -> dict[str, Any] | None:
    if not json_path.exists() or not md_path.exists():
        return None
    try:
        payload = json.loads(json_path.read_text())
    except json.JSONDecodeError:
        return None
    if not isinstance(payload, dict):
        return None
    if payload.get("label") != label:
        return None
    if payload.get("query") != query:
        return None
    if payload.get("effective_query") != effective_query:
        return None
    if payload.get("from_date") != from_date or payload.get("to_date") != to_date:
        return None
    if payload.get("categories", []) != categories:
        return None
    old_req = payload.get("request", {})
    if not isinstance(old_req, dict):
        return None
    for key in ("search_query", "start", "max_results", "sortBy", "sortOrder"):
        if old_req.get(key) != request_params.get(key):
            return None
    results = payload.get("results", [])
    if not isinstance(results, list):
        return None
    return payload


def write_result_md(path: Path, payload: dict[str, Any], lang_code: str) -> None:
    if lang_code == "zh":
        lines = [
            f"# 查询结果: {payload.get('label', '')}",
            "",
            f"- **原始 Query**: `{payload.get('query', '')}`",
            f"- **实际 Query**: `{payload.get('effective_query', '')}`",
            f"- **结果数量（API 已按日期过滤）**: {len(payload.get('results', []))}",
            f"- **时间窗口**: {payload.get('from_date', '')} to {payload.get('to_date', '')}",
            "",
            "## 索引结果列表",
        ]
    else:
        lines = [
            f"# Query Result: {payload.get('label', '')}",
            "",
            f"- **Query**: `{payload.get('query', '')}`",
            f"- **Effective Query**: `{payload.get('effective_query', '')}`",
            f"- **Total Results (API date-filtered)**: {len(payload.get('results', []))}",
            f"- **Date Window**: {payload.get('from_date', '')} to {payload.get('to_date', '')}",
            "",
            "## Indexed Results",
        ]

    for item in payload.get("results", []):
        if lang_code == "zh":
            lines += [
                f"- `[idx={item['index']}]` **{item.get('title', '')}** (`{item.get('base_id', '')}`)",
                f"  - 发布时间: {item.get('published', '')}",
                f"  - 分类: {item.get('primary_category', '')}",
                f"  - 链接: {item.get('abs_url', '')}",
            ]
        else:
            lines += [
                f"- `[idx={item['index']}]` **{item.get('title', '')}** (`{item.get('base_id', '')}`)",
                f"  - Published: {item.get('published', '')}",
                f"  - Category: {item.get('primary_category', '')}",
                f"  - URL: {item.get('abs_url', '')}",
            ]

    path.write_text("\n".join(lines).rstrip() + "\n")


def run() -> int:
    args = parse_args()
    run_dir = Path(args.run_dir).expanduser().resolve()
    if not run_dir.exists() or not run_dir.is_dir():
        print(f"[ERROR] run directory not found: {run_dir}")
        return 1

    task_meta = load_task_meta(run_dir)
    params = task_meta.get("params", {}) if isinstance(task_meta, dict) else {}
    language = args.language.strip() or str(params.get("language", "English"))
    lang_code = normalize_language(language)

    from_date = args.from_date or params.get("from_date", "")
    to_date = args.to_date or params.get("to_date", "")
    if not from_date or not to_date:
        print("[ERROR] from/to date missing. Provide --from-date/--to-date or initialize task metadata.")
        return 1

    if args.rate_state_path.strip():
        state_path = Path(args.rate_state_path).expanduser().resolve()
    else:
        state_path = default_rate_state_path(run_dir).resolve()

    try:
        # Validate input date format early and reject reversed windows.
        from_dt = parse_date(from_date, end_of_day=False)
        to_dt = parse_date(to_date, end_of_day=True)
    except ValueError as exc:
        print(f"[ERROR] invalid date: {exc}")
        return 1
    if from_dt > to_dt:
        print("[ERROR] from-date must be <= to-date.")
        return 1

    categories = split_csv(args.categories) or split_csv(",".join(params.get("categories", [])))
    base_query = build_effective_query(args.query, categories)
    effective_query = attach_submitted_date_clause(base_query, from_date, to_date)

    label = args.label.strip() or slugify(args.query)

    request_params = {
        "search_query": effective_query,
        "start": max(0, args.start),
        "max_results": max(1, args.max_results),
        "sortBy": args.sort_by,
        "sortOrder": args.sort_order,
    }
    url = f"{ARXIV_API_URL}?{urlencode(request_params)}"
    out_dir = run_dir / "query_results"
    out_dir.mkdir(exist_ok=True)
    json_path = out_dir / f"{label}.json"
    md_path = out_dir / f"{label}.md"

    cache_hit = False
    request_attempts = 0
    request_wait_seconds = 0.0

    cached_payload = None
    if not args.force:
        cached_payload = load_cached_payload_if_compatible(
            json_path=json_path,
            md_path=md_path,
            label=label,
            query=args.query,
            effective_query=effective_query,
            categories=categories,
            from_date=from_date,
            to_date=to_date,
            request_params=request_params,
        )

    if cached_payload is not None:
        payload = cached_payload
        payload["language"] = language
        payload["language_normalized"] = lang_code
        fetch_control = payload.get("fetch_control")
        if not isinstance(fetch_control, dict):
            fetch_control = {}
            payload["fetch_control"] = fetch_control
        fetch_control["rate_state_path"] = str(state_path)
        cache_hit = True
        request_attempts = 0
        request_wait_seconds = 0.0
        json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
        # Ensure markdown language stays consistent with current request.
        write_result_md(md_path, payload, lang_code)
    else:
        try:
            xml_bytes, request_attempts, request_wait_seconds = fetch_with_retry(
                url=url,
                user_agent=args.user_agent,
                request_timeout=args.request_timeout,
                state_path=state_path,
                min_interval_sec=args.min_interval_sec,
                retry_max=args.retry_max,
                retry_base_sec=args.retry_base_sec,
                retry_max_sec=args.retry_max_sec,
                retry_jitter_sec=args.retry_jitter_sec,
            )
        except HTTPError:
            return 1
        except (URLError, TimeoutError):
            return 1

        fetched = parse_atom(xml_bytes)
        indexed = []
        for idx, paper in enumerate(fetched):
            indexed.append({"index": idx, **paper})

        payload = {
            "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "label": label,
            "query": args.query,
            "effective_query": effective_query,
            "categories": categories,
            "from_date": from_date,
            "to_date": to_date,
            "language": language,
            "language_normalized": lang_code,
            "request": request_params,
            "results": indexed,
            "fetch_control": {
                "min_interval_sec": args.min_interval_sec,
                "retry_max": args.retry_max,
                "retry_base_sec": args.retry_base_sec,
                "retry_max_sec": args.retry_max_sec,
                "retry_jitter_sec": args.retry_jitter_sec,
                "rate_state_path": str(state_path),
            },
        }

        json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
        write_result_md(md_path, payload, lang_code)

    # Update task meta query logs.
    query_plan = task_meta.setdefault("query_plan", []) if isinstance(task_meta, dict) else []
    if isinstance(query_plan, list):
        query_plan.append(
            {
                "label": label,
                "query": args.query,
                "effective_query": effective_query,
                "cache_hit": cache_hit,
            }
        )

    query_logs = task_meta.setdefault("query_fetch_logs", []) if isinstance(task_meta, dict) else []
    if isinstance(query_logs, list):
        query_logs.append(
            {
                "label": label,
                "api_returned_count": len(payload.get("results", [])),
                "date_filter_mode": "api_submittedDate",
                "json_path": str(json_path),
                "md_path": str(md_path),
                "language": language,
                "language_normalized": lang_code,
                "cache_hit": cache_hit,
                "request_attempts": request_attempts,
                "request_wait_seconds": round(request_wait_seconds, 3),
                "rate_state_path": str(state_path),
            }
        )
    if isinstance(task_meta, dict):
        save_task_meta(run_dir, task_meta)

    print(
        json.dumps(
            {
                "label": label,
                "query_json": str(json_path),
                "query_md": str(md_path),
                "api_returned_count": len(payload.get("results", [])),
                "language": language,
                "language_normalized": lang_code,
                "cache_hit": cache_hit,
                "request_attempts": request_attempts,
                "request_wait_seconds": round(request_wait_seconds, 3),
                "rate_state_path": str(state_path),
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

### scripts/init_collection_run.py

```python
#!/usr/bin/env python3
"""Initialize one arXiv collection run directory and task metadata."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Initialize run directory for query-driven collection.")
    parser.add_argument("--output-root", required=True, help="Root path containing collection runs.")
    parser.add_argument("--topic", required=True, help="Original user goal/topic description.")
    parser.add_argument(
        "--keywords",
        default="",
        help="Optional comma-separated high-level keywords for reference only.",
    )
    parser.add_argument(
        "--categories",
        default="",
        help="Optional comma-separated categories for reference only.",
    )
    parser.add_argument(
        "--target-range",
        default="5-10",
        help="Desired paper count range, e.g. 2-5, 5-10, 10-50.",
    )
    parser.add_argument(
        "--lookback",
        default="7d",
        help="Lookback window when --from-date is not provided. Format Nd/Nw/Nm.",
    )
    parser.add_argument("--from-date", default="", help="Start date YYYY-MM-DD.")
    parser.add_argument("--to-date", default="", help="End date YYYY-MM-DD.")
    parser.add_argument("--run-name", default="", help="Optional explicit run directory name.")
    parser.add_argument(
        "--notes",
        default="",
        help="Optional free text notes stored in task metadata.",
    )
    parser.add_argument(
        "--language",
        default="English",
        help="Language for generated markdown files. Example: English, Chinese, zh.",
    )
    return parser.parse_args()


def split_csv(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:80] or "topic"


def parse_date(raw: str, end_of_day: bool) -> dt.datetime:
    base = dt.datetime.strptime(raw, "%Y-%m-%d")
    if end_of_day:
        base = base.replace(hour=23, minute=59, second=59)
    return base.replace(tzinfo=dt.timezone.utc)


def parse_lookback(raw: str) -> dt.timedelta:
    m = re.fullmatch(r"\s*(\d+)\s*([dwm])\s*", raw)
    if not m:
        raise ValueError("Invalid lookback format. Use Nd/Nw/Nm.")
    amount = int(m.group(1))
    unit = m.group(2)
    if amount <= 0:
        raise ValueError("Lookback must be positive.")
    if unit == "d":
        return dt.timedelta(days=amount)
    if unit == "w":
        return dt.timedelta(weeks=amount)
    return dt.timedelta(days=amount * 30)


def normalize_language(raw: str) -> str:
    low = raw.strip().lower()
    if low in {"zh", "zh-cn", "zh-hans", "chinese", "cn", "中文", "汉语", "简体中文"}:
        return "zh"
    return "en"


def resolve_window(args: argparse.Namespace) -> tuple[str, str, str]:
    now = dt.datetime.now(dt.timezone.utc)
    to_dt = parse_date(args.to_date, end_of_day=True) if args.to_date else now
    if args.from_date:
        from_dt = parse_date(args.from_date, end_of_day=False)
        label = f"{from_dt.date()}_to_{to_dt.date()}"
    else:
        from_dt = to_dt - parse_lookback(args.lookback)
        label = args.lookback.strip().replace(" ", "")
    if from_dt > to_dt:
        raise ValueError("from-date must be <= to-date")
    return from_dt.date().isoformat(), to_dt.date().isoformat(), label


def write_task_meta_md(meta: dict, path: Path) -> None:
    params = meta.get("params", {})
    lang_code = normalize_language(str(params.get("language", "English")))

    if lang_code == "zh":
        lines = [
            "# 任务元信息",
            "",
            "## 请求参数",
            f"- **主题**: {params.get('topic', '')}",
            f"- **关键词**: {', '.join(params.get('keywords', [])) or '(无)'}",
            f"- **分类**: {', '.join(params.get('categories', [])) or '(无)'}",
            f"- **目标数量范围**: {params.get('target_range', '')}",
            f"- **时间窗口**: {params.get('from_date', '')} to {params.get('to_date', '')}",
            f"- **回看范围**: {params.get('lookback', '')}",
            f"- **语言**: {params.get('language', 'English')}",
        ]
    else:
        lines = [
            "# Task Metadata",
            "",
            "## Request",
            f"- **Topic**: {params.get('topic', '')}",
            f"- **Keywords**: {', '.join(params.get('keywords', [])) or '(none)'}",
            f"- **Categories**: {', '.join(params.get('categories', [])) or '(none)'}",
            f"- **Target Range**: {params.get('target_range', '')}",
            f"- **Date Window**: {params.get('from_date', '')} to {params.get('to_date', '')}",
            f"- **Lookback**: {params.get('lookback', '')}",
            f"- **Language**: {params.get('language', 'English')}",
        ]

    notes = meta.get("notes", "")
    if notes:
        if lang_code == "zh":
            lines += ["", "## 备注", notes]
        else:
            lines += ["", "## Notes", notes]

    if lang_code == "zh":
        lines += [
            "",
            "## 流程状态",
            "- 查询规划: pending",
            "- 分查询检索: pending",
            "- 模型相关性筛选: pending",
            "- 合并与去重: pending",
            "",
            "## 目录结构",
            "- `query_results/`: 每个查询的原始结果列表",
            "- `query_selection/`: 模型保留索引或ID",
            "- `<arxiv_id>/`: 合并后每篇论文的元数据目录",
        ]
    else:
        lines += [
            "",
            "## Workflow Status",
            "- Query planning: pending",
            "- Per-query retrieval: pending",
            "- Per-query relevance filtering by model: pending",
            "- Merge and dedupe: pending",
            "",
            "## Directory Layout",
            "- `query_results/`: raw result lists for each query",
            "- `query_selection/`: model-selected keep indexes",
            "- `<arxiv_id>/`: per-paper metadata output after merge",
        ]
    path.write_text("\n".join(lines).rstrip() + "\n")


def run() -> int:
    args = parse_args()
    try:
        from_date, to_date, range_label = resolve_window(args)
    except ValueError as exc:
        print(f"[ERROR] {exc}")
        return 1

    output_root = Path(args.output_root).expanduser().resolve()
    output_root.mkdir(parents=True, exist_ok=True)

    run_name = args.run_name.strip() or (
        f"{slugify(args.topic)}-{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d-%H%M%S')}-{range_label}"
    )
    run_dir = output_root / run_name
    run_dir.mkdir(parents=True, exist_ok=True)

    (run_dir / "query_results").mkdir(exist_ok=True)
    (run_dir / "query_selection").mkdir(exist_ok=True)

    task_meta = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "run_dir": str(run_dir),
        "params": {
            "topic": args.topic,
            "keywords": split_csv(args.keywords),
            "categories": split_csv(args.categories),
            "target_range": args.target_range,
            "lookback": args.lookback,
            "from_date": from_date,
            "to_date": to_date,
            "language": args.language,
            "language_normalized": normalize_language(args.language),
        },
        "notes": args.notes,
        "query_plan": [],
        "query_fetch_logs": [],
        "selection_logs": [],
    }

    (run_dir / "task_meta.json").write_text(json.dumps(task_meta, indent=2, ensure_ascii=False) + "\n")
    write_task_meta_md(task_meta, run_dir / "task_meta.md")

    print(
        json.dumps(
            {
                "run_dir": str(run_dir),
                "task_meta_json": str(run_dir / "task_meta.json"),
                "task_meta_md": str(run_dir / "task_meta.md"),
                "language": args.language,
                "language_normalized": normalize_language(args.language),
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

### scripts/merge_selected_papers.py

```python
#!/usr/bin/env python3
"""Merge model-selected query results and write per-paper metadata directories."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
from pathlib import Path
from typing import Any


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Merge selected indexes from per-query result JSON files.")
    parser.add_argument("--run-dir", required=True, help="Run directory initialized by init_collection_run.py.")
    parser.add_argument(
        "--keep",
        action="append",
        default=[],
        help="Keep indexes: label:0,2,5 (repeatable).",
    )
    parser.add_argument(
        "--keep-id",
        action="append",
        default=[],
        help="Keep arXiv IDs: label:2601.00001,2601.00002 (repeatable).",
    )
    parser.add_argument(
        "--selection-json",
        default="",
        help=(
            "Optional JSON file. Supports {label: [indexes_or_ids,...]} "
            "or {label: {keep_indexes:[...], keep_ids:[...]}}."
        ),
    )
    parser.add_argument(
        "--incremental",
        action="store_true",
        help=(
            "Load existing query_selection/selected_by_query.json as base selection, "
            "then apply current keep options as updates."
        ),
    )
    parser.add_argument("--max-final", type=int, default=0, help="Optional cap on merged final papers.")
    parser.add_argument(
        "--sort-by",
        default="published_desc",
        choices=["published_desc", "published_asc", "title"],
        help="Final ordering before optional truncation.",
    )
    parser.add_argument(
        "--language",
        default="",
        help="Optional markdown language override. If empty, use task_meta.json params.language.",
    )
    return parser.parse_args()


def parse_keep_specs(specs: list[str]) -> dict[str, list[int]]:
    out: dict[str, list[int]] = {}
    for spec in specs:
        if ":" not in spec:
            raise ValueError(f"Invalid --keep spec '{spec}'. Expected label:0,1,2")
        label, raw = spec.split(":", 1)
        label = label.strip()
        if not label:
            raise ValueError(f"Invalid --keep spec '{spec}'. Empty label.")
        indexes = []
        for part in raw.split(","):
            part = part.strip()
            if not part:
                continue
            indexes.append(int(part))
        out.setdefault(label, []).extend(indexes)
    for label in out:
        out[label] = sorted(set(out[label]))
    return out


def parse_keep_id_specs(specs: list[str]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for spec in specs:
        if ":" not in spec:
            raise ValueError(f"Invalid --keep-id spec '{spec}'. Expected label:id1,id2")
        label, raw = spec.split(":", 1)
        label = label.strip()
        if not label:
            raise ValueError(f"Invalid --keep-id spec '{spec}'. Empty label.")
        ids = [part.strip() for part in raw.split(",") if part.strip()]
        out.setdefault(label, []).extend(ids)
    for label in out:
        out[label] = sorted(set(out[label]))
    return out


def load_existing_selection_manifest(
    run_dir: Path,
) -> tuple[dict[str, list[int]], dict[str, list[str]], set[str]]:
    path = run_dir / "query_selection" / "selected_by_query.json"
    if not path.exists():
        return {}, {}, set()
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}, {}, set()
    if not isinstance(data, dict):
        return {}, {}, set()

    keep_by_index: dict[str, list[int]] = {}
    keep_by_id: dict[str, list[str]] = {}
    explicit_labels: set[str] = set()

    for raw_label, row in data.items():
        label = str(raw_label).strip()
        if not label or not isinstance(row, dict):
            continue
        explicit_labels.add(label)

        idx_values = row.get("keep_indexes", [])
        if isinstance(idx_values, list):
            keep_by_index[label] = sorted(
                set(int(x) for x in idx_values if isinstance(x, int) or str(x).isdigit())
            )

        id_values = row.get("keep_ids", [])
        if isinstance(id_values, list):
            keep_by_id[label] = sorted(
                set(str(x).strip() for x in id_values if str(x).strip())
            )

    return keep_by_index, keep_by_id, explicit_labels


def parse_selection_json_overrides(
    selection_path: Path,
) -> tuple[dict[str, list[int]], dict[str, list[str]], set[str]]:
    try:
        data = json.loads(selection_path.read_text())
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid selection JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError(
            "selection JSON must be an object: "
            "{label: [indexes_or_ids]} or {label: {keep_indexes:[...], keep_ids:[...]}}"
        )

    keep_by_index: dict[str, list[int]] = {}
    keep_by_id: dict[str, list[str]] = {}
    explicit_labels: set[str] = set()

    for raw_label, values in data.items():
        label = str(raw_label).strip()
        if not label:
            continue
        explicit_labels.add(label)

        indexes: list[int] = []
        keep_ids: list[str] = []

        if isinstance(values, list):
            for value in values:
                if isinstance(value, int):
                    indexes.append(value)
                elif isinstance(value, str):
                    stripped = value.strip()
                    if not stripped:
                        continue
                    if stripped.isdigit():
                        indexes.append(int(stripped))
                    else:
                        keep_ids.append(stripped)
        elif isinstance(values, dict):
            raw_indexes = values.get("keep_indexes", [])
            raw_ids = values.get("keep_ids", [])
            if isinstance(raw_indexes, list):
                for value in raw_indexes:
                    if isinstance(value, int):
                        indexes.append(value)
                    elif isinstance(value, str) and value.strip().isdigit():
                        indexes.append(int(value.strip()))
            if isinstance(raw_ids, list):
                for value in raw_ids:
                    stripped = str(value).strip()
                    if stripped:
                        keep_ids.append(stripped)
        else:
            raise ValueError(
                f"selection JSON entry for '{label}' must be list or object, got {type(values).__name__}"
            )

        keep_by_index[label] = sorted(set(indexes))
        keep_by_id[label] = sorted(set(keep_ids))

    return keep_by_index, keep_by_id, explicit_labels


def load_query_result(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text())
    if not isinstance(data, dict):
        raise ValueError(f"Invalid query result json: {path}")
    return data


def normalize_arxiv_id(raw: str) -> str:
    raw = str(raw or "").strip()
    if not raw:
        return ""
    m = re.search(r"/(?:abs|pdf)/([^/?#]+)", raw)
    if m:
        raw = m.group(1)
    raw = raw.split("/")[-1]
    return re.sub(r"v\d+$", "", raw)


def normalize_language(raw: str) -> str:
    low = raw.strip().lower()
    if low in {"zh", "zh-cn", "zh-hans", "chinese", "cn", "中文", "汉语", "简体中文"}:
        return "zh"
    return "en"


def write_paper_metadata_md(paper: dict[str, Any], path: Path, lang_code: str) -> None:
    if lang_code == "zh":
        lines = [
            "# 论文元数据",
            "",
            f"- **ArXiv 编号**: {paper.get('base_id', '')}",
            f"- **版本编号**: {paper.get('id', '')}",
            f"- **标题**: {paper.get('title', '')}",
            f"- **作者**: {', '.join(paper.get('authors', []))}",
            f"- **主分类**: {paper.get('primary_category', '')}",
            f"- **全部分类**: {', '.join(paper.get('categories', []))}",
            f"- **发布时间**: {paper.get('published', '')}",
            f"- **更新时间**: {paper.get('updated', '')}",
            f"- **摘要页链接**: {paper.get('abs_url', '')}",
            f"- **PDF 链接**: {paper.get('pdf_url', '')}",
            f"- **来自查询标签**: {', '.join(sorted(set(paper.get('selected_from_labels', []))))}",
        ]
        if paper.get("comment"):
            lines.append(f"- **备注**: {paper.get('comment')}")
        if paper.get("journal_ref"):
            lines.append(f"- **期刊信息**: {paper.get('journal_ref')}")
        if paper.get("doi"):
            lines.append(f"- **DOI**: {paper.get('doi')}")

        lines += ["", "## 摘要", "", paper.get("summary", "").strip()]
    else:
        lines = [
            "# Paper Metadata",
            "",
            f"- **ArXiv ID**: {paper.get('base_id', '')}",
            f"- **Versioned ID**: {paper.get('id', '')}",
            f"- **Title**: {paper.get('title', '')}",
            f"- **Authors**: {', '.join(paper.get('authors', []))}",
            f"- **Primary Category**: {paper.get('primary_category', '')}",
            f"- **Categories**: {', '.join(paper.get('categories', []))}",
            f"- **Published**: {paper.get('published', '')}",
            f"- **Updated**: {paper.get('updated', '')}",
            f"- **Abs URL**: {paper.get('abs_url', '')}",
            f"- **PDF URL**: {paper.get('pdf_url', '')}",
            f"- **Selected From Query Labels**: {', '.join(sorted(set(paper.get('selected_from_labels', []))))}",
        ]
        if paper.get("comment"):
            lines.append(f"- **Comment**: {paper.get('comment')}")
        if paper.get("journal_ref"):
            lines.append(f"- **Journal Ref**: {paper.get('journal_ref')}")
        if paper.get("doi"):
            lines.append(f"- **DOI**: {paper.get('doi')}")

        lines += ["", "## Abstract", "", paper.get("summary", "").strip()]
    path.write_text("\n".join(lines).rstrip() + "\n")


def parse_published_ts(raw: str) -> float:
    from datetime import datetime

    try:
        return datetime.fromisoformat(raw.replace("Z", "+00:00")).timestamp()
    except Exception:
        return 0.0


def sort_papers(papers: list[dict[str, Any]], mode: str) -> list[dict[str, Any]]:
    if mode == "title":
        return sorted(papers, key=lambda p: p.get("title", "").lower())
    if mode == "published_asc":
        return sorted(papers, key=lambda p: parse_published_ts(p.get("published", "")))
    return sorted(papers, key=lambda p: parse_published_ts(p.get("published", "")), reverse=True)


def load_task_meta(run_dir: Path) -> dict[str, Any]:
    path = run_dir / "task_meta.json"
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def save_task_meta(run_dir: Path, meta: dict[str, Any]) -> None:
    (run_dir / "task_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")


def load_existing_paper_dirs(run_dir: Path) -> set[Path]:
    path = run_dir / "papers_index.json"
    if not path.exists():
        return set()
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return set()
    if not isinstance(data, list):
        return set()
    out: set[Path] = set()
    for row in data:
        if not isinstance(row, dict):
            continue
        paper_dir = str(row.get("paper_dir", "")).strip()
        if not paper_dir:
            continue
        p = Path(paper_dir).expanduser()
        if not p.is_absolute():
            p = (run_dir / p).resolve()
        else:
            p = p.resolve()
        if p.is_relative_to(run_dir):
            out.add(p)
    return out


def remove_stale_paper_dirs(old_dirs: set[Path], new_dirs: set[Path]) -> int:
    removed = 0
    for path in sorted(old_dirs - new_dirs):
        if path.exists() and path.is_dir():
            shutil.rmtree(path)
            removed += 1
    return removed


def run() -> int:
    args = parse_args()
    run_dir = Path(args.run_dir).expanduser().resolve()
    if not run_dir.exists() or not run_dir.is_dir():
        print(f"[ERROR] run directory not found: {run_dir}")
        return 1

    task_meta = load_task_meta(run_dir)
    params = task_meta.get("params", {}) if isinstance(task_meta, dict) else {}
    language = args.language.strip() or str(params.get("language", "English"))
    lang_code = normalize_language(language)

    query_dir = run_dir / "query_results"
    if not query_dir.exists():
        print(f"[ERROR] query_results directory not found: {query_dir}")
        return 1

    try:
        cli_keep_by_index = parse_keep_specs(args.keep)
        cli_keep_by_id = parse_keep_id_specs(args.keep_id)
    except ValueError as exc:
        print(f"[ERROR] {exc}")
        return 1

    keep_by_index: dict[str, list[int]] = {}
    keep_by_id: dict[str, list[str]] = {}
    explicit_labels: set[str] = set()

    if args.incremental:
        old_keep_by_index, old_keep_by_id, old_labels = load_existing_selection_manifest(run_dir)
        keep_by_index.update(old_keep_by_index)
        keep_by_id.update(old_keep_by_id)
        explicit_labels.update(old_labels)

    # CLI keep specs are additive updates.
    for label, indexes in cli_keep_by_index.items():
        keep_by_index[label] = sorted(set(keep_by_index.get(label, []) + indexes))
        explicit_labels.add(label)
    for label, ids in cli_keep_by_id.items():
        keep_by_id[label] = sorted(set(keep_by_id.get(label, []) + ids))
        explicit_labels.add(label)

    # selection-json acts as explicit per-label override (including empty keep list).
    if args.selection_json:
        selection_path = Path(args.selection_json).expanduser().resolve()
        if not selection_path.exists():
            print(f"[ERROR] selection JSON not found: {selection_path}")
            return 1
        try:
            json_keep_by_index, json_keep_by_id, json_labels = parse_selection_json_overrides(selection_path)
        except ValueError as exc:
            print(f"[ERROR] {exc}")
            return 1

        for label in json_labels:
            keep_by_index[label] = json_keep_by_index.get(label, [])
            keep_by_id[label] = json_keep_by_id.get(label, [])
        explicit_labels.update(json_labels)

    labels = sorted(
        set(explicit_labels)
        | set(keep_by_index.keys())
        | set(keep_by_id.keys())
    )
    if not labels:
        print(
            "[ERROR] No query labels provided. "
            "Use --keep/--keep-id/--selection-json, or --incremental with existing selection."
        )
        return 1

    for label in labels:
        keep_by_index[label] = sorted(set(keep_by_index.get(label, [])))
        keep_by_id[label] = sorted(
            set(
                normalize_arxiv_id(x)
                for x in keep_by_id.get(label, [])
                if normalize_arxiv_id(x)
            )
        )

    if sum(len(v) for v in keep_by_index.values()) + sum(len(v) for v in keep_by_id.values()) == 0:
        print(
            "[WARN] All keep selections are empty. "
            "The merge result will contain zero papers."
        )
    zero_keep_labels = sorted(
        label for label in labels if not keep_by_index.get(label) and not keep_by_id.get(label)
    )

    selected_raw: list[dict[str, Any]] = []
    selection_manifest: dict[str, Any] = {}

    for label in labels:
        query_path = query_dir / f"{label}.json"
        if not query_path.exists():
            print(f"[ERROR] Query result file missing for label '{label}': {query_path}")
            return 1
        payload = load_query_result(query_path)
        results = payload.get("results", [])
        if not isinstance(results, list):
            print(f"[ERROR] Invalid results field in {query_path}")
            return 1

        index_map = {
            int(item.get("index")): item
            for item in results
            if isinstance(item, dict) and isinstance(item.get("index"), int)
        }
        id_map = {
            normalize_arxiv_id(item.get("base_id") or item.get("id") or ""): item
            for item in results
            if isinstance(item, dict)
        }

        kept_items: list[dict[str, Any]] = []
        kept_indexes = keep_by_index.get(label, [])
        kept_ids = keep_by_id.get(label, [])

        for idx in kept_indexes:
            item = index_map.get(idx)
            if item is not None:
                kept_items.append(item)

        for keep_id in kept_ids:
            item = id_map.get(keep_id)
            if item is not None:
                kept_items.append(item)

        # Deduplicate within one label.
        seen_local: set[str] = set()
        unique_kept: list[dict[str, Any]] = []
        for item in kept_items:
            pid = normalize_arxiv_id(item.get("base_id") or item.get("id") or "")
            if not pid or pid in seen_local:
                continue
            unique_kept.append(item)
            seen_local.add(pid)

        selection_manifest[label] = {
            "keep_indexes": kept_indexes,
            "keep_ids": kept_ids,
            "selected_count": len(unique_kept),
            "query_file": str(query_path),
        }

        for item in unique_kept:
            selected_raw.append({**item, "selected_from_label": label})

    merged: dict[str, dict[str, Any]] = {}
    for item in selected_raw:
        pid = normalize_arxiv_id(item.get("base_id") or item.get("id") or "")
        if not pid:
            continue
        existing = merged.get(pid)
        if existing is None:
            row = dict(item)
            row["base_id"] = pid
            row["selected_from_labels"] = [item.get("selected_from_label", "")]
            merged[pid] = row
        else:
            existing.setdefault("selected_from_labels", [])
            existing["selected_from_labels"] = sorted(
                set(existing["selected_from_labels"] + [item.get("selected_from_label", "")])
            )

    merged_list = sort_papers(list(merged.values()), args.sort_by)
    if args.max_final > 0:
        merged_list = merged_list[: args.max_final]

    # Persist selection manifest and merged list.
    selection_dir = run_dir / "query_selection"
    selection_dir.mkdir(exist_ok=True)
    (selection_dir / "selected_by_query.json").write_text(
        json.dumps(selection_manifest, indent=2, ensure_ascii=False) + "\n"
    )
    (selection_dir / "merged_selected_raw.json").write_text(
        json.dumps(merged_list, indent=2, ensure_ascii=False) + "\n"
    )

    # Remove stale paper directories from previous merges.
    old_paper_dirs = load_existing_paper_dirs(run_dir)
    new_paper_dirs = {run_dir / paper["base_id"] for paper in merged_list}
    removed_paper_dirs = remove_stale_paper_dirs(old_paper_dirs, new_paper_dirs)

    # Write final per-paper metadata directories.
    paper_index = []
    for paper in merged_list:
        paper_dir = run_dir / paper["base_id"]
        paper_dir.mkdir(parents=True, exist_ok=True)

        metadata_json_path = paper_dir / "metadata.json"
        metadata_md_path = paper_dir / "metadata.md"

        metadata_json_path.write_text(json.dumps(paper, indent=2, ensure_ascii=False) + "\n")
        write_paper_metadata_md(paper, metadata_md_path, lang_code)

        paper_index.append(
            {
                "arxiv_id": paper.get("base_id", ""),
                "title": paper.get("title", ""),
                "primary_category": paper.get("primary_category", ""),
                "published": paper.get("published", ""),
                "paper_dir": str(paper_dir),
                "metadata_md": str(metadata_md_path),
            }
        )

    (run_dir / "papers_index.json").write_text(
        json.dumps(paper_index, indent=2, ensure_ascii=False) + "\n"
    )

    if lang_code == "zh":
        lines = ["# 论文索引", ""]
        for item in paper_index:
            lines += [
                f"- `{item['arxiv_id']}`: {item['title']}",
                f"  - 分类: {item['primary_category']}",
                f"  - 发布时间: {item['published']}",
                f"  - 目录: `{item['paper_dir']}`",
                f"  - 元数据: `{item['metadata_md']}`",
            ]
    else:
        lines = ["# Paper Index", ""]
        for item in paper_index:
            lines += [
                f"- `{item['arxiv_id']}`: {item['title']}",
                f"  - Category: {item['primary_category']}",
                f"  - Published: {item['published']}",
                f"  - Directory: `{item['paper_dir']}`",
                f"  - Metadata: `{item['metadata_md']}`",
            ]
    (run_dir / "papers_index.md").write_text("\n".join(lines).rstrip() + "\n")

    if task_meta:
        task_meta.setdefault("selection_logs", []).append(
            {
                "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                "selected_labels": labels,
                "merged_unique_count": len(merged_list),
                "selection_manifest_json": str(selection_dir / "selected_by_query.json"),
                "zero_keep_labels": zero_keep_labels,
                "incremental": args.incremental,
                "removed_stale_paper_dirs": removed_paper_dirs,
                "language": language,
                "language_normalized": lang_code,
            }
        )
        task_meta.setdefault("execution", {})
        task_meta["execution"]["selected_count"] = len(merged_list)
        task_meta["execution"]["candidate_after_merge"] = len(merged_list)
        save_task_meta(run_dir, task_meta)

    print(
        json.dumps(
            {
                "run_dir": str(run_dir),
                "selected_labels": labels,
                "final_paper_count": len(merged_list),
                "papers_index_json": str(run_dir / "papers_index.json"),
                "zero_keep_labels": zero_keep_labels,
                "incremental": args.incremental,
                "removed_stale_paper_dirs": removed_paper_dirs,
                "language": language,
                "language_normalized": lang_code,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

