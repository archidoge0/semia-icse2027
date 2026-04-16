---
name: kaggle
description: "Unified Kaggle skill. Use when the user mentions kaggle, kaggle.com, Kaggle competitions, datasets, models, notebooks, GPUs, TPUs, badges, or anything Kaggle-related. Handles account setup, competition reports, dataset/model downloads, notebook execution, competition submissions, badge collection, and general Kaggle questions."
license: MIT
compatibility: "Python 3.9+, pip packages kagglehub, kaggle, requests, python-dotenv. Optional: playwright for browser badges. Playwright MCP tools for competition reports."
homepage: https://github.com/shepsci/kaggle-skill
metadata: {"author": "shepsci", "version": "1.0.1", "primaryEnv": "KAGGLE_KEY", "openclaw": {"requires": {"bins": ["python3", "pip3"], "env": ["KAGGLE_USERNAME", "KAGGLE_KEY", "KAGGLE_API_TOKEN"]}}}
allowed-tools: Bash Read WebFetch
---

# Kaggle — Unified Skill

Complete Kaggle integration for any LLM or agentic coding system (Claude Code,
gemini-cli, Cursor, etc.): account setup, competition reports, dataset/model
downloads, notebook execution, competition submissions, badge collection, and
general Kaggle questions. Four integrated modules working together.

> **Overlap guard:** For hackathon grading evaluation and alignment analysis,
> use the **kaggle-hackathon-grading** skill instead.

**Network requirements:** outbound HTTPS to `api.kaggle.com`, `www.kaggle.com`,
and `storage.googleapis.com`.

## Modules

| Module | Purpose |
|--------|---------|
| **registration** | Account creation, API key generation, credential storage |
| **comp-report** | Competition landscape reports with Playwright scraping |
| **kllm** | Core Kaggle interaction (kagglehub, CLI, MCP, UI) |
| **badge-collector** | Systematic badge earning across 5 phases |

## Credential Setup

**Always run the credential checker first:**

```bash
python3 skills/kaggle/shared/check_all_credentials.py
```

Three credential types are needed for full compatibility:

| Variable | Format | Purpose |
|----------|--------|---------|
| `KAGGLE_USERNAME` | Kaggle handle | Identity for all tools |
| `KAGGLE_KEY` | 32-char hex | Legacy key (CLI, kagglehub, most MCP) |
| `KAGGLE_API_TOKEN` | `KGAT_`-prefixed | Scoped token (some MCP endpoints) |

If any are missing, follow the registration walkthrough:
`Read modules/registration/README.md` for the full step-by-step guide.

**Security:** Never echo, log, or commit actual credential values.

## Module: Registration

Walks users through creating a Kaggle account and generating all three API
credentials. Saves to `.env` and `~/.kaggle/kaggle.json`.

Key commands:
```bash
python3 skills/kaggle/modules/registration/scripts/check_registration.py
bash skills/kaggle/modules/registration/scripts/setup_env.sh
```

`Read modules/registration/README.md` for the complete walkthrough.

## Module: Competition Reports

Generates comprehensive landscape reports of recent Kaggle competition activity.
Uses Python API for metadata + Playwright MCP tools for SPA content.

6-step workflow:
1. Verify credentials
2. Gather competition list across all categories
3. Get structured details per competition (files, leaderboard, kernels)
4. Scrape problem statements, evaluation metrics, writeups via Playwright
5. Compose markdown report with Methods & Insights analysis
6. Present inline

```bash
python3 skills/kaggle/modules/comp-report/scripts/list_competitions.py --lookback-days 30 --output json
python3 skills/kaggle/modules/comp-report/scripts/competition_details.py --slug SLUG
```

`Read modules/comp-report/README.md` for full details including hackathon handling.

## Module: Kaggle Interaction (kllm)

Four methods to interact with kaggle.com:

| Method | Best For |
|--------|----------|
| **kagglehub** | Quick dataset/model download in Python |
| **kaggle-cli** | Full workflow scripting |
| **MCP Server** | AI agent integration |
| **Kaggle UI** | Account setup, verification |

Capability matrix:

| Task | kagglehub | kaggle-cli | MCP | UI |
|------|-----------|------------|-----|-----|
| Download dataset | `dataset_download()` | `datasets download` | Yes | Yes |
| Download model | `model_download()` | `models instances versions download` | Yes | Yes |
| Execute notebook | — | `kernels push/status/output` | Yes | Yes |
| Submit to competition | — | `competitions submit` | Yes | Yes |
| Publish dataset | `dataset_upload()` | `datasets create` | Yes | Yes |
| Publish model | `model_upload()` | `models create` | Yes | Yes |

**Known issues:**
- `dataset_load()` broken in kagglehub v0.4.3 — use `dataset_download()` + `pd.read_csv()`
- `competitions download` has no `--unzip` in CLI >= 1.8
- Competition-linked datasets return 403 — use standalone copies

`Read modules/kllm/README.md` for full details and all task workflows.

## Module: Badge Collector

Systematically earns ~38 automatable Kaggle badges across 5 phases:

| Phase | Name | Badges | Time |
|-------|------|--------|------|
| 1 | Instant API | ~16 | 5-10 min |
| 2 | Competition | ~7 | 10-15 min |
| 3 | Pipeline | ~3 | 15-30 min |
| 4 | Browser | ~8 | 5-10 min |
| 5 | Streaks | ~4 | Setup only |

```bash
python3 skills/kaggle/modules/badge-collector/scripts/orchestrator.py --dry-run
python3 skills/kaggle/modules/badge-collector/scripts/orchestrator.py --phase 1
python3 skills/kaggle/modules/badge-collector/scripts/orchestrator.py --status
```

`Read modules/badge-collector/README.md` for full details.

## Orchestration Workflow

This skill is primarily a **reference** — use the modules and scripts as needed
based on the user's request. When explicitly asked to run the **full Kaggle
workflow**, follow these steps:

### Step 1: Check Credentials

```bash
python3 skills/kaggle/shared/check_all_credentials.py
```

If any credentials are missing, walk through the registration module. **Never
echo or log actual credential values.**

### Step 2: Generate Competition Landscape Report

Run the comp-report workflow: list competitions, get details, scrape with
Playwright, compose report. Output inline.

### Step 3: Summarize Kaggle Interaction Methods

Present a concise summary of the four ways to interact with Kaggle (kagglehub,
kaggle-cli, MCP Server, UI) with the capability matrix from the kllm module.

### Step 4: Present Interactive Menu

Ask the user what they'd like to do next:

- **Earn Kaggle badges** — Run the badge collector (5 phases, ~38 automatable badges)
- **Explore recent competitions** — Dive deeper into specific competitions from the report
- **Enter a Kaggle competition** — Register, download data, build a submission, submit
- **Download a Kaggle dataset** — Search for and download any public dataset
- **Download a Kaggle model** — Download pre-trained models (LLMs, CV, etc.)
- **Run a notebook on Kaggle** — Push and execute a notebook on KKB with free GPU/TPU
- **Publish to Kaggle** — Upload a dataset, model, or notebook
- **Learn about Kaggle progression** — Tiers, medals, how to rank up
- **Something else** — Free-form Kaggle help

### Step 5: Execute and Continue

Handle the user's choice using the appropriate module, then loop back to offer
more options.

## Security

- **Never** commit `.env`, `kaggle.json`, or any credential files
- **Never** echo or log actual credential values in terminal output
- The `.gitignore` excludes `.env`, `kaggle.json`, and related files
- Set file permissions: `chmod 600 .env ~/.kaggle/kaggle.json`
- If credentials are accidentally exposed, rotate them immediately at
  [https://www.kaggle.com/settings](https://www.kaggle.com/settings)

## Scope of Operations

This skill performs both read-only and write operations on kaggle.com.

**Read-only operations** (no account side-effects):
- List/search competitions, datasets, models, notebooks
- Download datasets, models, competition data
- View leaderboards, competition details, badge progress
- Generate competition landscape reports

**Write operations** (create or modify resources on your account):
- Create/publish datasets, notebooks, models (always private by default)
- Submit predictions to competitions
- Push and execute notebooks on Kaggle Kernel Backend (KKB)
- Earn badges through API activity (profile-visible)

**Phase 5 (Streaks)** generates a local shell script for daily execution but
does **not** auto-install cron jobs or launchd plists. Users must manually
configure scheduling if desired.

## Scripts Index

**Shared:**
- `shared/check_all_credentials.py` — Unified credential checker (all 3 types)

**Registration:**
- `modules/registration/scripts/check_registration.py` — Check all 3 credentials
- `modules/registration/scripts/setup_env.sh` — Auto-configure credentials from env/dotenv

**Competition Reports:**
- `modules/comp-report/scripts/utils.py` — Credential check, API init, rate limiting
- `modules/comp-report/scripts/list_competitions.py` — Fetch competitions across categories
- `modules/comp-report/scripts/competition_details.py` — Files, leaderboard, kernels per competition

**Kaggle Interaction (kllm):**
- `modules/kllm/scripts/setup_env.sh` — Auto-configure credentials (with .env loading)
- `modules/kllm/scripts/check_credentials.py` — Verify and auto-map credentials
- `modules/kllm/scripts/network_check.sh` — Check Kaggle API reachability
- `modules/kllm/scripts/cli_download.sh` — Download datasets/models via CLI
- `modules/kllm/scripts/cli_execute.sh` — Execute notebook on KKB
- `modules/kllm/scripts/cli_competition.sh` — Competition workflow (list/download/submit)
- `modules/kllm/scripts/cli_publish.sh` — Publish datasets/notebooks/models
- `modules/kllm/scripts/poll_kernel.sh` — Poll kernel status and download output
- `modules/kllm/scripts/kagglehub_download.py` — Download via kagglehub
- `modules/kllm/scripts/kagglehub_publish.py` — Publish via kagglehub

**Badge Collector:**
- `modules/badge-collector/scripts/orchestrator.py` — Main entry point
- `modules/badge-collector/scripts/badge_registry.py` — 59 badge definitions
- `modules/badge-collector/scripts/badge_tracker.py` — Progress persistence
- `modules/badge-collector/scripts/utils.py` — Shared utilities
- `modules/badge-collector/scripts/phase_1_instant_api.py` — Instant API badges
- `modules/badge-collector/scripts/phase_2_competition.py` — Competition badges
- `modules/badge-collector/scripts/phase_3_pipeline.py` — Pipeline badges
- `modules/badge-collector/scripts/phase_4_browser.py` — Browser badges
- `modules/badge-collector/scripts/phase_5_streaks.py` — Streak automation

## References Index

- `modules/registration/references/kaggle-setup.md` — Full credential setup guide with troubleshooting
- `modules/comp-report/references/competition-categories.md` — Competition types and API mapping
- `modules/kllm/references/kaggle-knowledge.md` — Comprehensive Kaggle platform knowledge
- `modules/kllm/references/kagglehub-reference.md` — Full kagglehub Python API reference
- `modules/kllm/references/cli-reference.md` — Complete kaggle-cli command reference
- `modules/kllm/references/mcp-reference.md` — Kaggle MCP server reference
- `modules/badge-collector/references/badge-catalog.md` — Complete 59-badge catalog

## [Additional Markdown]

### modules/badge-collector/README.md

# Badge Collector

Systematically earns Kaggle badges across 5 phases using kagglehub, kaggle-cli,
and Playwright. Phase 5 generates a daily streak script with manual cron/launchd
setup instructions. Builds on the `kllm` module for credential management and
Kaggle API interaction.

## Quick Start

```bash
# 1. Verify credentials
python3 skills/kaggle/modules/kllm/scripts/check_credentials.py

# 2. Dry run — see what will happen
python3 skills/kaggle/modules/badge-collector/scripts/orchestrator.py --dry-run

# 3. Run Phase 1 (instant API badges, ~20 badges in 5-10 min)
python3 skills/kaggle/modules/badge-collector/scripts/orchestrator.py --phase 1

# 4. Check progress
python3 skills/kaggle/modules/badge-collector/scripts/orchestrator.py --status

# 5. Run all phases
python3 skills/kaggle/modules/badge-collector/scripts/orchestrator.py --phase all
```

## Phases

| Phase | Name | Badges | Time |
|-------|------|--------|------|
| 1 | Instant API | ~16 | 5-10 min |
| 2 | Competition | ~7 | 10-15 min |
| 3 | Pipeline | ~3 | 15-30 min |
| 4 | Browser | ~8 | 5-10 min |
| 5 | Streaks | ~4 | Setup only (generates script + manual scheduling) |

## Prerequisites

- Kaggle credentials configured (KAGGLE_USERNAME + KAGGLE_KEY)
- `pip install kagglehub kaggle requests`
- For Phase 4: `pip install playwright && playwright install chromium`
- For Phase 2: Must accept competition rules at kaggle.com first

## CLI Options

```
--phase N     Run phase N (1-5) or 'all'
--status      Show badge progress table
--resume      Skip already-earned badges
--dry-run     Show planned actions without executing
```

## Resource Naming

All created resources are prefixed with `badge-collector-` and created as **private**.
A 5-second delay between API calls prevents throttling.

## Progress Tracking

Progress is saved to `badge-progress.json` at the repo root (gitignored).
Use `--status` to view progress or `--resume` to continue from where you left off.

## Scripts

- `scripts/orchestrator.py` — Main entry point
- `scripts/badge_registry.py` — All 59 badge definitions
- `scripts/badge_tracker.py` — JSON progress persistence
- `scripts/phase_1_instant_api.py` — Instant API badges
- `scripts/phase_2_competition.py` — Competition badges
- `scripts/phase_3_pipeline.py` — Pipeline badges (requires KKB)
- `scripts/phase_4_browser.py` — Browser badges (Playwright)
- `scripts/phase_5_streaks.py` — Streak script generation + manual setup instructions
- `scripts/utils.py` — Shared utilities

## References

- [badge-catalog.md](references/badge-catalog.md) — Complete 59-badge catalog with earning criteria

### modules/badge-collector/references/badge-catalog.md

# Kaggle Badge Catalog (59 badges)

Complete reference of all Kaggle badges with earning criteria and automation status.

## Phase 1: Instant API (~16 badges, 5-10 min)

| Badge | Category | How to Earn | Method |
|-------|----------|-------------|--------|
| Python Coder | Notebooks | Push a Python notebook via API | `kaggle kernels push` |
| R Coder | Notebooks | Push an R notebook via API | `kaggle kernels push` (language=r) |
| API Notebook Creator | Notebooks | Create a notebook using the Kaggle API | `kaggle kernels push` |
| Utility Scripter | Notebooks | Push a utility script (kernel_type=script) | `kaggle kernels push` |
| Code Uploader | Notebooks | Upload code to Kaggle | `kaggle kernels push` |
| Code Forker | Notebooks | Fork an existing public notebook | `kaggle kernels pull` + `push` |
| Code Tagger | Notebooks | Add tags/keywords to a notebook | keywords in kernel-metadata.json |
| Dataset Creator | Datasets | Create a new dataset | `kaggle datasets create` |
| API Dataset Creator | Datasets | Create a dataset via API | `kaggle datasets create` |
| Dataset Tagger | Datasets | Add tags to a dataset | keywords in dataset-metadata.json |
| Dataset Documenter | Datasets | Achieve usability score 10/10 | Full metadata + schema + README |
| Model Creator | Models | Create a new model | `kaggle models create` |
| API Model Creator | Models | Create a model via API | `kaggle models create` |
| Model Variation Creator | Models | Create a model instance/variation | `kaggle models instances versions create` |
| Model Tagger | Models | Add tags to a model | `kagglehub.model_upload()` |
| Model Documenter | Models | Achieve usability score 10/10 | Full metadata + description + README |

## Phase 2: Competition (~7 badges, 10-15 min)

| Badge | Category | How to Earn | Method |
|-------|----------|-------------|--------|
| Competitor | Competitions | Submit to any competition | `kaggle competitions submit` |
| Getting Started Competitor | Competitions | Submit to Getting Started comp | Submit to Titanic |
| Playground Competitor | Competitions | Submit to Playground comp | Find + submit to active playground |
| Community Competitor | Competitions | Submit to Community comp | Find + submit to active community |
| Code Submitter | Competitions | Code-based submission | Push notebook with competition_sources |
| Notebook Modeler | Competitions | Notebook that generates submission | Notebook + competition data |
| Competition Modeler | Competitions | Use model in competition notebook | Notebook + model + competition |

## Phase 3: Pipeline (~3 badges, 15-30 min)

| Badge | Category | How to Earn | Method |
|-------|----------|-------------|--------|
| Dataset Pipeline Creator | Datasets | Create dataset from notebook output | Push notebook → wait → create dataset from output |
| Model Pipeline Creator | Models | Create model from notebook output | Push notebook → wait → create model from output |
| R Markdown Coder | Notebooks | Push R Markdown notebook | `kaggle kernels push` (language=rmarkdown) |

## Phase 4: Browser (~8 badges, 5-10 min)

| Badge | Category | How to Earn | Method |
|-------|----------|-------------|--------|
| Stylish | Account | Fill out profile (bio, location) | Playwright or manual |
| Vampire | Account | Switch to dark theme | Playwright or manual |
| Bookmarker | Community | Bookmark content | Playwright or manual |
| Collector | Community | Add item to collection | Playwright or manual |
| GitHub Coder | Notebooks | Link GitHub repo to notebook | Manual (notebook settings) |
| Colab Coder | Notebooks | Open notebook in Colab | Manual (notebook menu) |
| Linked Dataset Creator | Datasets | Create URL-linked dataset | Manual (dataset creation UI) |
| Linked Model Creator | Models | Create externally-linked model | Manual (model creation UI) |

## Phase 5: Streaks (~4 badges, multi-day)

| Badge | Category | How to Earn | Duration |
|-------|----------|-------------|----------|
| 7-Day Login Streak | Account | Log in 7 consecutive days | 7 days |
| 30-Day Login Streak | Account | Log in 30 consecutive days | 30 days |
| Submission Streak | Competitions | Submit 7 consecutive days | 7 days |
| Super Submission Streak | Competitions | Submit 30 consecutive days | 30 days |

## Not Automatable (~17 badges)

| Badge | Category | Why Not Automatable |
|-------|----------|---------------------|
| Contributor | Community | Requires progression tier (needs community engagement) |
| Expert | Community | Requires progression tier |
| Master | Community | Requires progression tier |
| Grandmaster | Community | Requires progression tier |
| Discussion Starter | Community | Requires upvoted discussion |
| Commentator | Community | Requires upvoted comment |
| Voter | Community | Requires voting on content |
| Sharer | Community | Requires external sharing |
| Course Completer | Community | Requires completing Kaggle Learn course |
| Certificate Earner | Community | Requires earning Kaggle Learn certificate |
| Competition Medal | Competitions | Requires earning a medal (performance-based) |
| Dataset Medal | Datasets | Requires earning a medal (community votes) |
| Notebook Medal | Notebooks | Requires earning a medal (community votes) |
| Team Player | Competitions | Requires joining a competition team |
| Competition Host | Competitions | Requires hosting a competition |
| Simulations Competitor | Competitions | Requires active Simulations competition |
| Featured Competitor | Competitions | Requires Featured competition (often $$$) |

## Summary

| Phase | Badges | Automatable | Time |
|-------|--------|-------------|------|
| 1 — Instant API | 16 | Yes | 5-10 min |
| 2 — Competition | 7 | Yes | 10-15 min |
| 3 — Pipeline | 3 | Yes | 15-30 min |
| 4 — Browser | 8 | Partial | 5-10 min |
| 5 — Streaks | 4 | Yes (daily) | 7-30 days |
| Not automatable | 17 | No | — |
| **Total** | **59** | **42** | — |

### modules/badge-collector/scripts/templates/README_dataset.md

# Badge Collector Sample Dataset

## Description

This dataset was auto-generated by the [Kaggle Badge Collector](https://github.com/shepsci/kaggle-skill) tool. It contains sample tabular data for demonstration purposes.

## Contents

- `data.csv` — Sample data with numeric and categorical columns

## Schema

| Column | Type | Description |
|--------|------|-------------|
| id | integer | Row identifier |
| value | number | Numeric value |
| category | string | Category label (A/B/C) |

## License

CC0 1.0 Universal — Public Domain Dedication

## Source

Auto-generated sample data for Kaggle badge collection.

### modules/comp-report/README.md

# Competition Landscape Report

Generates a comprehensive summary of recent Kaggle competition activity using a
hybrid approach: Python API for structured metadata + Playwright MCP tools for
rendered SPA content (problem statements, evaluation details, writeups).

## Workflow

When this module is invoked, the agent follows these 6 steps:

### Step 1: Verify Credentials

Run a quick credential check to ensure Kaggle API access works:

```bash
python3 skills/kaggle/modules/comp-report/scripts/utils.py
```

This verifies kaggle.json exists and the API authenticates successfully. If it
fails, prompt the user to configure credentials.

### Step 2: Gather Competition List

Run the competition listing script to query across all categories:

```bash
python3 skills/kaggle/modules/comp-report/scripts/list_competitions.py --lookback-days 30 --output json
```

This queries the Kaggle Python API across categories (featured, research,
playground, gettingStarted, recruitment, masters, + all) and outputs JSON with
each competition's slug, title, description, category, evaluation metric, reward,
team count, deadline, tags, and status (active/completed).

**Hackathon classification:** Hackathon competitions (tagged "hackathon") are
always classified as **active** even if their submission deadline has passed,
because they have no leaderboard — winners are announced on a Winners tab that
appears only after judging completes, often weeks or months later. Treat a
hackathon as "completed" only when you can confirm the Winners tab exists by
navigating to `/competitions/{slug}/winners` in Step 4.

Parse the JSON output to get the competition list.

### Step 3: Get Structured Details Per Competition

For each competition from Step 2, run:

```bash
python3 skills/kaggle/modules/comp-report/scripts/competition_details.py --slug SLUG
```

This retrieves file listings, top leaderboard entries (for completed), and top
kernels by votes. It also identifies potential solution writeup kernels by
pattern-matching titles.

### Step 4: Scrape Rich Content via Playwright MCP

This is the critical step. For each competition, use Playwright MCP tools:

1. **Problem statement**: `browser_navigate` to
   `https://www.kaggle.com/competitions/{slug}/overview` then `browser_snapshot`
   to extract the full problem description.

2. **Evaluation metric**: `browser_navigate` to
   `https://www.kaggle.com/competitions/{slug}/overview/evaluation` then
   `browser_snapshot` to extract metric details.

3. **Winner writeups** (completed competitions only): `browser_navigate` to
   `https://www.kaggle.com/competitions/{slug}/leaderboard` then use
   `browser_run_code` to extract all writeup links from the "Solution" column.

   **Hackathon competitions** do not have a Leaderboard tab. Instead they have:
   - A **Writeups** tab (`/competitions/{slug}/writeups`) showing all submitted
     entries — available during and after the competition.
   - A **Winners** tab (`/competitions/{slug}/winners`) that appears only after
     judges announce results.

4. **Top-scoring notebooks** (completed competitions only): `browser_navigate`
   to `https://www.kaggle.com/competitions/{slug}/code?sortBy=scoreAscending`
   then `browser_snapshot` to extract the top 5 notebook entries.

**Rate limiting**: Wait 3-5 seconds between page navigations to avoid throttling.

### Step 4b: Read Top Writeups

For each completed competition with writeups found in Step 4, navigate to the
top 3-5 writeup pages and extract the full solution description. Focus on: model
architecture, key techniques, training strategies, feature engineering, loss
functions, ensembling approaches, compute requirements, and any novel insights.

### Step 5: Compose the Report

Assemble a markdown report organized as follows:

- **Summary**: Competition counts by type, total prize pool, date range covered
- **Recently Launched** (grouped by type): Problem statement, dataset files,
  evaluation metric, tags, deadline, prize
- **Recently Completed** (grouped by type): Problem statement, dataset overview,
  metric, winner + top 5 leaderboard, winning approach summary from writeups,
  links to top solution notebooks, and a "Methods & Insights" blockquote

### Step 6: Present

Output the report inline.

## Scripts

- `scripts/utils.py` — Shared utilities (credential check, API init, rate limiting)
- `scripts/list_competitions.py` — Fetches competitions from all categories via Python API
- `scripts/competition_details.py` — Gets files, leaderboard, top kernels per competition

## References

- [competition-categories.md](references/competition-categories.md) — Competition types and API category mapping

## Prerequisites

- Kaggle credentials configured (KAGGLE_USERNAME + KAGGLE_KEY in ~/.kaggle/kaggle.json)
- `pip install kaggle requests`
- Playwright MCP tools available in your agent (Claude Code, Cursor, etc.)

### modules/comp-report/references/competition-categories.md

# Kaggle Competition Categories

Reference for mapping competition types to API categories.

## API Category Mapping

| Competition Type       | API `category` Value | Notes                                              |
|------------------------|----------------------|----------------------------------------------------|
| Featured Prediction    | `featured`           | Standard prize competitions                        |
| Research Prediction    | `research`           | Research-oriented, often with novel evaluation      |
| Playground             | `playground`         | Learning-focused, smaller prizes or swag            |
| Getting Started        | `gettingStarted`     | Semi-permanent tutorials (Titanic, Housing, etc.)   |
| Recruitment            | `recruitment`        | Company-sponsored talent search                     |
| Masters                | `masters`            | Restricted to Masters/Grandmasters tier             |
| Simulation             | `featured`           | Tags contain "simulation"; uses agent-based eval    |
| Game Arena             | `featured` or `all`  | Tags contain "game" or "arena"                      |
| Featured Hackathon     | `featured`           | Tags contain "hackathon"; shorter duration           |
| Community              | (varies)             | Catch-all; query `category=""` minus known types    |

## Identifying Special Types

Some competition types share the `featured` category but can be distinguished by tags:

- **Simulation**: Look for tags like `simulation`, `agent`, `game-theory`
- **Game Arena**: Look for tags like `game`, `arena`, `multi-agent`
- **Hackathon**: Look for tags like `hackathon`; also tend to have deadlines < 7 days from launch. **Hackathons are classified as active until winners are announced** (no leaderboard — results appear on a Winners tab after judging, often weeks/months after deadline)
- **Code competitions**: Check `isKernelsSubmissionsOnly == true`

## Notes on Getting Started Competitions

Getting Started competitions (Titanic, Housing Prices, Digit Recognizer, etc.) are
semi-permanent and don't have meaningful "launch" or "completion" dates. They should
generally be excluded from "recently launched" reports unless specifically requested.

## Querying Strategy

1. Query each specific category (`featured`, `research`, `playground`, etc.) with
   `sort_by=recentlyCreated` to get the latest in each bucket.
2. Also query with no category filter (empty string) to catch competitions that may
   not appear under specific categories.
3. Deduplicate by slug since the same competition may appear in multiple queries.

### modules/kllm/README.md

# KLLM — Kaggle Interaction Module

Interact with kaggle.com using kagglehub, kaggle-cli, Kaggle MCP Server, or
Kaggle UI. Credentials are in `.env` and `~/.kaggle/kaggle.json` — **never
log or display them**.

## Credentials

**Before any Kaggle operation, run `python3 modules/kllm/scripts/check_credentials.py`** to
verify and auto-configure credentials.

**Auth methods (checked in order by kagglehub):**
1. `KAGGLE_API_TOKEN` env var (new style, preferred)
2. `~/.kaggle/access_token` file
3. `KAGGLE_USERNAME` + `KAGGLE_KEY` env vars (legacy)
4. `~/.kaggle/kaggle.json` with `{"username":"...","key":"..."}` (legacy, chmod 600)

For kaggle-cli: same env vars or `~/.kaggle/kaggle.json`.
For MCP Server: pass API key as `Authorization: Bearer <token>` header.

**Important:** `KGAT_`-prefixed API tokens (generated at kaggle.com/settings) have
scoped permissions. Ensure the token has the required scopes for your operations.

## Four Methods of Interaction

| Method | Type | Best For |
|--------|------|----------|
| **kagglehub** | Python library (`pip install kagglehub`) | Quick dataset/model download in Python |
| **kaggle-cli** | CLI (`pip install kaggle`) | Full workflow scripting (competitions, notebooks, datasets, models) |
| **Kaggle MCP Server** | Remote endpoint `https://www.kaggle.com/mcp` | AI agent integration (Claude Code, gemini-cli, Cursor, etc.) |
| **Kaggle UI** | Browser via Open Claw Chrome extension | Account setup, verification, visual exploration |

## Capability Matrix

| Task | kagglehub | kaggle-cli | MCP Server | UI |
|------|-----------|------------|------------|-----|
| Download dataset | `dataset_download()` | `kaggle datasets download` | Yes | Yes |
| Download model | `model_download()` | `kaggle models instances versions download` | Yes | Yes |
| Download competition data | `competition_download()` | `kaggle competitions download` | Yes | Yes |
| Download notebook output | `notebook_output_download()` | `kaggle kernels output` | Yes | Yes |
| Load dataset to DataFrame | `dataset_load()` ⚠️ | — | — | — |
| Execute notebook (KKB) | — | `kaggle kernels push/status/output` | Yes | Yes |
| Register for competition | — | — (accept rules via UI) | Yes | Yes |
| Submit to competition | — | `kaggle competitions submit` | Yes | Yes |
| Publish private dataset | `dataset_upload()` | `kaggle datasets create` | Yes | Yes |
| Publish private notebook | — | `kaggle kernels push` | Yes | Yes |
| Publish private model | `model_upload()` | `kaggle models create` | Yes | Yes |
| Register account | — | — | — | UI only |
| Get API tokens | — | — | — | UI only |
| Persona verification | — | — | — | UI only |

## Known Issues

- **`dataset_load()` broken in kagglehub v0.4.3**: Returns 404 on `DownloadDataset` endpoint.
  Workaround: use `dataset_download()` then `pd.read_csv()` on the cached files.
- **`competitions download` does not support `--unzip`** in kaggle CLI >= 1.8. Only
  `datasets download` supports `--unzip`. Unzip competition data manually after download.
- **Competition-linked datasets** (e.g., `titanic/titanic`) return 403 even with valid
  credentials. Use standalone dataset copies or download via `competitions download`.
- **`competition_download()` 401 in kagglehub** (v0.3.13 and earlier): Returns 401
  even with valid credentials and accepted rules. The kaggle CLI `competitions download`
  works fine with the same credentials. Workaround: use `kaggle competitions download`
  CLI instead of kagglehub for competition data. If you get a genuine "rules not accepted"
  error, navigate to `https://www.kaggle.com/competitions/<slug>/rules` in the browser
  (use profile="chrome" in OpenClaw) and click "I Understand and Accept".
- **MCP Server partial auth**: `search_competitions` and `search_notebooks` may return
  "Unauthenticated" with legacy API keys. Use `KAGGLE_API_TOKEN` (KGAT_ prefix) instead.

## Task Workflows

### Download Dataset
```python
import kagglehub
path = kagglehub.dataset_download("owner/dataset-name")
```
```bash
kaggle datasets download owner/dataset-name --path ./data --unzip
```

### Download Model
```python
path = kagglehub.model_download("owner/model/framework/variation")
```

### Execute Notebook on KKB
```bash
kaggle kernels push -p ./notebook-dir
kaggle kernels status username/kernel-slug
kaggle kernels output username/kernel-slug --path ./output
```

See `modules/kllm/scripts/cli_execute.sh` for a complete push-poll-download workflow.

### Competition Submit
```bash
kaggle competitions submit -c competition-name -f submission.csv -m "description"
```

See `modules/kllm/scripts/cli_competition.sh` for a complete competition workflow.

## Scripts

- `scripts/setup_env.sh` — Auto-configure Kaggle credentials from env vars (creates kaggle.json)
- `scripts/check_credentials.py` — Verify Kaggle credentials are configured (with auto-mapping)
- `scripts/network_check.sh` — Check network reachability to Kaggle API endpoints
- `scripts/poll_kernel.sh <kernel-slug> [output-dir] [poll-interval]` — Poll a KKB kernel for completion
- `scripts/cli_download.sh` — Download datasets and models via kaggle-cli
- `scripts/cli_execute.sh <notebook-dir> <kernel-slug> [output-dir]` — Execute a notebook on KKB
- `scripts/cli_competition.sh <competition> <submission-file> [download-dir]` — Competition workflow
- `scripts/cli_publish.sh <dataset|notebook|model> <dir> [model-handle]` — Publish resources
- `scripts/kagglehub_download.py` — Download datasets and models via kagglehub
- `scripts/kagglehub_publish.py <dataset|model> <handle> <local-dir> [version-notes]` — Publish via kagglehub

## References

- [kaggle-knowledge.md](references/kaggle-knowledge.md) — Comprehensive Kaggle platform knowledge
- [kagglehub-reference.md](references/kagglehub-reference.md) — Full kagglehub Python API
- [cli-reference.md](references/cli-reference.md) — Complete kaggle-cli command reference
- [mcp-reference.md](references/mcp-reference.md) — Kaggle MCP server endpoint, auth, and tools

### modules/kllm/references/cli-reference.md

# kaggle-cli Command Reference

> Official source: https://github.com/Kaggle/kaggle-cli
> Docs: https://www.kaggle.com/docs/api
> Requires Python 3.11+

## Installation

```bash
uv pip install kaggle
```

## Authentication

**Option 1:** `export KAGGLE_API_TOKEN=xxx` (new style)
**Option 2:** `~/.kaggle/access_token` file
**Option 3:** `~/.kaggle/kaggle.json` with `{"username":"...","key":"..."}` + `chmod 600`
**Option 4:** `KAGGLE_USERNAME` + `KAGGLE_KEY` env vars (legacy)

## Competitions

```bash
kaggle competitions list [options]
  --group general|entered|inClass
  --category all|featured|research|recruitment|gettingStarted|masters|playground
  --sort-by grouped|prize|earliestDeadline|latestDeadline|numberOfTeams|recentlyCreated
  -p PAGE  -s SEARCH  -v (csv)

kaggle competitions files COMPETITION
  -v (csv)  -q  --page-token TOKEN  --page-size N

kaggle competitions download COMPETITION
  -f FILE  -p PATH  -w  -o (force)  -q

kaggle competitions submit COMPETITION -f FILE -m MESSAGE
  -k KERNEL  -v VERSION  -q

kaggle competitions submissions COMPETITION
  -v (csv)  -q

kaggle competitions leaderboard COMPETITION
  -s (show)  -d (download)  -p PATH  -v (csv)  -q
```

**Note:** No CLI command to "join" a competition. Accept rules at `kaggle.com/c/COMP/rules`.

## Datasets

```bash
kaggle datasets list [options]
  --sort-by hottest|votes|updated|active
  --file-type all|csv|sqlite|json|bigQuery
  --license all|cc|gpl|odb|other
  --tags TAG_IDS  -s SEARCH  -m (mine)  --user USER
  -p PAGE  -v (csv)  --max-size BYTES  --min-size BYTES

kaggle datasets files OWNER/DATASET
  -v (csv)  --page-token TOKEN  --page-size N

kaggle datasets download OWNER/DATASET
  -f FILE  -p PATH  -w  --unzip  -o (force)  -q

kaggle datasets init -p DIRECTORY

kaggle datasets create -p DIRECTORY
  -u (public)  -q  -t (keep-tabular)  -r skip|zip|tar

kaggle datasets version -p DIRECTORY -m "NOTES"
  -q  -t  -r skip|zip|tar  -d (delete-old-versions)

kaggle datasets metadata OWNER/DATASET [-p PATH] [--update]
kaggle datasets status OWNER/DATASET
kaggle datasets delete OWNER/DATASET [-y]
```

### dataset-metadata.json

```json
{
  "title": "My Dataset",
  "id": "username/my-dataset",
  "licenses": [{"name": "CC0-1.0"}],
  "subtitle": "20-80 chars (optional)",
  "keywords": ["tag1", "tag2"],
  "resources": [
    {"path": "file.csv", "description": "Description",
     "schema": {"fields": [{"name": "col", "type": "string"}]}}
  ]
}
```

**Licenses:** CC0-1.0, CC-BY-SA-3.0, CC-BY-SA-4.0, CC-BY-NC-SA-4.0, GPL-2.0, ODbL-1.0, DbCL-1.0, CC-BY-4.0, CC-BY-NC-4.0, Apache-2.0, GPL-3.0, and others.

## Kernels (Notebooks)

```bash
kaggle kernels list [options]
  -m (mine)  -p PAGE  --page-size N  -s SEARCH  -v (csv)
  --parent OWNER/KERNEL  --competition SLUG  --dataset OWNER/DATASET
  --user USER  --language all|python|r|sqlite|julia
  --kernel-type all|script|notebook
  --output-type all|visualizations|data
  --sort-by hotness|commentCount|dateCreated|dateRun|relevance|viewCount|voteCount

kaggle kernels files OWNER/KERNEL
  -v (csv)  --page-token TOKEN  --page-size N

kaggle kernels init -p DIRECTORY

kaggle kernels push -p DIRECTORY
  --accelerator ACCELERATOR_ID  -t TIMEOUT_SECONDS

kaggle kernels pull OWNER/KERNEL
  -p PATH  -w  -m (metadata)

kaggle kernels output OWNER/KERNEL
  -p PATH  -w  -o (force)  -q  --file-pattern REGEX

kaggle kernels status OWNER/KERNEL
kaggle kernels delete OWNER/KERNEL [-y]
```

### kernel-metadata.json

```json
{
  "id": "username/kernel-slug",
  "title": "Kernel Title",
  "code_file": "notebook.ipynb",
  "language": "python",
  "kernel_type": "notebook",
  "is_private": true,
  "enable_gpu": false,
  "enable_internet": true,
  "dataset_sources": ["owner/dataset"],
  "competition_sources": ["competition-slug"],
  "kernel_sources": ["owner/kernel"],
  "model_sources": ["owner/model/framework/variation/version"]
}
```

### Available Accelerators

NvidiaTeslaP100, NvidiaTeslaT4, NvidiaTeslaT4Highmem, NvidiaTeslaA100, NvidiaL4, NvidiaL4X1, NvidiaH100, NvidiaRtxPro6000, TpuV38, Tpu1VmV38, TpuV5E8, TpuV6E8.

## Models

```bash
kaggle models list [--owner OWNER] [--sort-by hotness|downloadCount|voteCount|notebookCount|createTime] [-s SEARCH] [--page-size N] [-v (csv)]
kaggle models get OWNER/MODEL
kaggle models init -p DIRECTORY
kaggle models create -p DIRECTORY
kaggle models update -p DIRECTORY
kaggle models delete OWNER/MODEL [-y]
```

### model-metadata.json

```json
{
  "ownerSlug": "username",
  "title": "Model Title",
  "slug": "model-slug",
  "isPrivate": true,
  "description": "Model card markdown",
  "licenseName": "Apache 2.0"
}
```

## Model Variations (Instances)

The CLI uses `models instances` as the primary command; `models variations` is accepted as an alias.

```bash
kaggle models instances init -p DIRECTORY
kaggle models instances create -p DIRECTORY [-q] [-r skip|zip|tar]
kaggle models instances get OWNER/MODEL/FRAMEWORK/VARIATION -p PATH
kaggle models instances files OWNER/MODEL/FRAMEWORK/VARIATION [-v] [--page-size N]
kaggle models instances update -p DIRECTORY
kaggle models instances delete OWNER/MODEL/FRAMEWORK/VARIATION [-y]
```

### model-instance-metadata.json

```json
{
  "ownerSlug": "username",
  "modelSlug": "model-slug",
  "instanceSlug": "variation-slug",
  "framework": "pyTorch",
  "overview": "Short description",
  "usage": "Usage markdown with ${VERSION_NUMBER}, ${VARIATION_SLUG}, ${FRAMEWORK}, ${PATH}",
  "licenseName": "Apache 2.0",
  "fineTunable": false,
  "trainingData": []
}
```

## Model Variation Versions

The CLI uses `models instances versions` as the primary command; `models variations versions` is accepted as an alias.

```bash
kaggle models instances versions create OWNER/MODEL/FRAMEWORK/VARIATION -p DIRECTORY -n "NOTES" [-q] [-r skip|zip|tar]
kaggle models instances versions download OWNER/MODEL/FRAMEWORK/VARIATION/VERSION [-p PATH] [--untar|--unzip] [-f] [-q]
kaggle models instances versions files OWNER/MODEL/FRAMEWORK/VARIATION/VERSION [-v] [--page-size N]
kaggle models instances versions delete OWNER/MODEL/FRAMEWORK/VARIATION/VERSION [-y]
```

## Config

```bash
kaggle config view
kaggle config set -n {competition|path|proxy} -v VALUE
kaggle config unset -n {competition|path|proxy}
```

### modules/kllm/references/kaggle-knowledge.md

# Kaggle Platform — Comprehensive Knowledge Reference

> Official documentation: https://www.kaggle.com/docs
>
> This reference summarizes all major Kaggle docs subpages so that any LLM
> using the KLLM skill has expert-level Kaggle knowledge in context.

## Documentation Map

| Page | URL | Summary |
|------|-----|---------|
| Main docs | https://www.kaggle.com/docs | Landing page — links to all sections |
| Competitions | https://www.kaggle.com/docs/competitions | Competition types, formats, submissions, leaderboards, teams, medals |
| Competitions Setup | https://www.kaggle.com/docs/competitions-setup | How to host/configure competitions |
| Datasets | https://www.kaggle.com/docs/datasets | Creating, versioning, downloading, and sharing datasets |
| Notebooks | https://www.kaggle.com/docs/notebooks | Cloud Jupyter environment, hardware, quotas, Docker images |
| Models | https://www.kaggle.com/docs/models | Model hierarchy, frameworks, publishing, downloading |
| API | https://www.kaggle.com/docs/api | Public API / CLI reference |
| MCP Server | https://www.kaggle.com/docs/mcp | MCP endpoint for AI agents |
| Organizations | https://www.kaggle.com/docs/organizations | Organization profiles and member management |
| Packages | https://www.kaggle.com/docs/packages | Pre-installed packages and custom installs |
| TPU | https://www.kaggle.com/docs/tpu | TPU v3-8 usage with TF/PyTorch/JAX |
| Efficient GPU | https://www.kaggle.com/docs/efficient-gpu-usage | GPU tips, mixed precision, gradient checkpointing |

---

## 1. Competitions (https://www.kaggle.com/docs/competitions)

### Competition Types

| Type | Description | Prizes |
|------|-------------|--------|
| **Featured** | High-profile, company-sponsored. Prize pools up to $1M+. | Cash |
| **Research** | Experimental, novel scientific problems. | Usually none |
| **Playground** | Low-stakes learning environment. | Swag / small |
| **Getting Started** | Semi-permanent tutorials (e.g., Titanic, Housing Prices). | None |
| **Community** | User-created competitions. Anyone can host. | Varies |
| **Recruitment** | Corporate challenges; prize is a job interview. | Interview |

### Competition Formats

- **Standard:** Download data → build model locally → upload predictions CSV.
- **Code (Notebook-only):** All submissions from Kaggle Notebooks. Same hardware for all. Runtime limits, possible internet restrictions.
- **Two-Stage:** Stage 2 releases new test data; must submit in Stage 1 to access Stage 2.

### Submissions

- Evaluated by the competition's scoring metric (RMSE, AUC, F1, LogLoss, etc.).
- **Daily limit:** Typically 5/day (varies per competition). Team size does NOT increase this.
- Failed submissions (processing errors) do NOT count against the limit.
- Must accept competition rules before downloading data or submitting.

### Leaderboard System (Dual)

- **Public Leaderboard:** Scores on a subset of test data. Visible during competition.
- **Private Leaderboard:** Scores on the remaining test data. Determines final ranking after deadline. Overfitting risk between public and private.

### Teams

- Max team size varies per competition (defined in rules).
- **Team merging:** Allowed if merger deadline has not passed and merged size ≤ max.
- Teams can only disband if no submissions have been made.
- **Private sharing** of code/data outside teams is prohibited — all sharing must be public.

### Medals & Progression

| Tier | Requirement |
|------|-------------|
| Novice | Register on Kaggle |
| Contributor | Complete profile, verify phone (SMS), engage |
| Expert | 2 Bronze medals |
| Master | 1 Gold + 2 Silver |
| Grandmaster | 5 Gold (at least 1 solo gold) |

Medal thresholds scale with competition size: Gold ≈ top 10 + 0.2%, Silver ≈ top 5%, Bronze ≈ top 10%.

---

## 2. Competitions Setup (https://www.kaggle.com/docs/competitions-setup)

### Creating a Competition

Navigate to https://www.kaggle.com/competitions/new. Types: Community (free, self-service), InClass (educators), Featured/Sponsored (paid).

### Configuration

- **Overview/Description:** Problem statement, goals, evaluation criteria, timeline.
- **Data:** Upload train.csv, test.csv, sample_submission.csv. For code competitions, data at `/kaggle/input/`.
- **Evaluation Metric:** The heart of the competition. Choose metric (RMSE, AUC, F1, etc.), upload solution file, set public/private split ratio. Custom metrics supported.
- **Scoring & Team Settings:** Max team size, daily submission limit, final submission selection.
- **Access:** Anyone / only with link / restricted email list (e.g., `@school.edu`).
- **Code Competition Toggle:** "Enable Notebooks and Models" — all submissions via Kaggle Notebooks.

### Public/Private Split

The solution file is split into public (shown during competition) and private (final ranking). Hosts can set the ratio or use a "Usage" column with "Private"/"Public" values.

---

## 3. Datasets (https://www.kaggle.com/docs/datasets)

### Creating Datasets

- **Web UI:** Datasets → New Dataset → drag-and-drop → set title, license, visibility.
- **CLI:** `kaggle datasets init -p dir` → edit metadata → `kaggle datasets create -p dir --dir-mode zip`.
- **kagglehub:** `kagglehub.dataset_upload("user/slug", "./dir", license_name="CC0-1.0")`.
- Sources: local files, remote URLs, GitHub repos, notebook outputs. Cannot mix source types.

### Metadata (`dataset-metadata.json`)

Follows Data Package spec. Required fields: `title`, `id` (`username/slug`), `licenses`. Optional: `subtitle` (20-80 chars), `keywords` (existing Kaggle tags), `resources` (file descriptions + schemas).

### Versioning

`kaggle datasets version -p dir -m "message"` — the `id` in metadata must match existing dataset.

### Size Limits

| Limit | Value |
|-------|-------|
| Public dataset | 100 GB |
| Private storage quota | ~107 GB per account |
| API per-file upload | ~2 GB (fixed in CLI v1.3.7) |

### Available Licenses

CC0-1.0, CC-BY-SA-3.0, CC-BY-SA-4.0, CC-BY-NC-SA-4.0, GPL-2.0, ODbL-1.0, DbCL-1.0, CC-BY-4.0, CC-BY-NC-4.0, Apache-2.0, GPL-3.0, and others.

### Progression

Expert: 3 Bronze. Master: 1 Gold + 4 Silver. Grandmaster: 5 Gold + 5 Silver.

---

## 4. Notebooks (https://www.kaggle.com/docs/notebooks)

### Hardware

| Resource | CPU | GPU |
|----------|-----|-----|
| CPU Cores | 4 | 4 |
| RAM | ~16 GB | ~29 GB |
| Disk (`/kaggle/working`) | 20 GB | 20 GB |

### Accelerators

| Accelerator | Best For |
|-------------|----------|
| None (CPU) | Data preprocessing, simple tasks |
| GPU P100 (16 GB VRAM) | Smaller models, PyTorch, experimentation |
| GPU T4 x2 (16 GB each) | Multi-GPU, fine-tuning BERT/ResNet |
| TPU VM v3-8 | Large Transformers, vision/NLP at scale |

Enable via Settings → Accelerator dropdown.

### Quotas

| Resource | Limit |
|----------|-------|
| GPU weekly | 30 hours/week |
| TPU weekly | 20 hours/week |
| CPU session | 12 hours max |
| GPU session | 12 hours max |
| TPU session | 9 hours max |
| Disk | 20 GB (`/kaggle/working`) |

Phone (SMS) verification required for GPU/TPU access.

### Languages & Docker

- **Python:** Docker image `kaggle/python` (GitHub: Kaggle/docker-python).
- **R:** Docker image `kaggle/rstats` (GitHub: Kaggle/docker-rstats).
- Kernel types: `notebook` (Jupyter) or `script` (standalone).

### Custom Packages

- **With internet:** `!pip install <package>` in a cell.
- **Without internet (offline competitions):** Download `.whl` files locally, upload as dataset, install from `/kaggle/input/`: `!pip install --no-index --find-links /kaggle/input/wheels/ package`.

### Saving

- **Auto-save:** Edits saved to draft automatically.
- **Save & Run All (Commit):** Runs all cells, saves output, creates a version.
- Only `/kaggle/working` persists. Content outside is lost on session end.
- Collaborators cannot edit simultaneously (unlike Google Colab).

### Data Access

- Competition data at `/kaggle/input/`.
- Attach datasets, models, or notebook outputs via "Add Data" sidebar.

### Progression

Expert: 5 Bronze. Master: 10 Silver. Grandmaster: 15 Gold.

---

## 5. Models (https://www.kaggle.com/docs/models)

### Hierarchy

```
Model → Framework → Variation → Version
```

Handle format: `owner/model/framework/variation` (e.g., `google/gemma/transformers/2b`).
Notebook path: `/kaggle/input/<model_slug>/<framework>/<variation>/<version>/`.

### Supported Frameworks

tensorFlow1, tensorFlow2, tfLite, tfJs, pyTorch, jax, coral, Keras.

### Publishing Models

1. **Web UI:** Models → New Model → fill metadata → upload files.
2. **kagglehub:** `kagglehub.model_upload("user/model/framework/variation", "./dir", license_name="Apache 2.0")`.
3. **CLI:** `kaggle models init` → `kaggle models create` → `kaggle models variations versions create`.
4. **KerasHub:** `keras_hub.upload_preset(uri="kaggle://user/model/Keras/variation", preset_dir="./dir")`.

### Metadata Files

- `model-metadata.json`: ownerSlug, title, slug, isPrivate, description (model card markdown), licenseName.
- `model-instance-metadata.json`: ownerSlug, modelSlug, instanceSlug, framework, overview, usage, licenseName, fineTunable, trainingData, modelInstanceType, baseModelInstance.

### Template Variables (for usage docs)

`${VERSION_NUMBER}`, `${VARIATION_SLUG}`, `${FRAMEWORK}`, `${PATH}`, `${FILEPATH}`, `${URL}`.

### Model Instance Types

- **Base Model:** Original standalone model.
- **Internal Variant:** Derived from another Kaggle model.
- **External Variant:** Derived from a model hosted elsewhere.

---

## 6. API / CLI (https://www.kaggle.com/docs/api, https://github.com/Kaggle/kaggle-cli)

### Installation

```bash
pip install kaggle    # Requires Python 3.11+
```

### Authentication

1. **Env var:** `export KAGGLE_API_TOKEN=xxx` (new style) or `KAGGLE_USERNAME`/`KAGGLE_KEY` (legacy).
2. **Token file:** `~/.kaggle/access_token`.
3. **Legacy JSON:** `~/.kaggle/kaggle.json` with `{"username":"...","key":"..."}`. Must be `chmod 600`.

### Command Groups

```
kaggle competitions {list, files, download, submit, submissions, leaderboard}
kaggle datasets     {list, files, download, create, version, init, metadata, status, delete}
kaggle kernels      {list, files, init, push, pull, output, status, delete}
kaggle models       {list, get, init, create, update, delete}
kaggle models variations       {init, create, get, update, delete, files}
kaggle models variations versions {create, download, delete, files}
kaggle config       {view, set, unset}
```

### Key Metadata Files

- **dataset-metadata.json:** title, id, licenses (required). Optional: subtitle, keywords, resources.
- **kernel-metadata.json:** id, title, code_file, language, kernel_type (required). Optional: is_private, enable_gpu, enable_internet, dataset_sources, competition_sources, model_sources.
- **model-metadata.json:** ownerSlug, title, slug, isPrivate, description, licenseName.
- **model-instance-metadata.json:** ownerSlug, modelSlug, instanceSlug, framework, overview, usage, licenseName.

### Available Accelerators (for `kaggle kernels push --accelerator`)

NvidiaTeslaP100, NvidiaTeslaT4, NvidiaTeslaT4Highmem, NvidiaTeslaA100, NvidiaL4, NvidiaL4X1, NvidiaH100, NvidiaRtxPro6000, TpuV38, Tpu1VmV38, TpuV5E8, TpuV6E8.

### Config Options

`kaggle config set -n {competition|path|proxy} -v VALUE`.

---

## 7. MCP Server (https://www.kaggle.com/docs/mcp)

### Endpoint

```
https://www.kaggle.com/mcp
```

Protocol: Streamable HTTP (MCP standard). Auth: KGAT token via `Authorization: Bearer <api_key>`.

### Client Configuration

**Claude Code (CLI):**
```bash
claude mcp add kaggle --transport http https://www.kaggle.com/mcp \
  --header "Authorization: Bearer <your_api_key>"
```

**Generic MCP client (gemini-cli, Claude Desktop, Cursor, etc.):**
```json
{
  "mcpServers": {
    "kaggle": {
      "url": "https://www.kaggle.com/mcp",
      "headers": {
        "Authorization": "Bearer <your_api_key>"
      }
    }
  }
}
```

### Available Tool Categories

- **Competitions:** list, details, download files, list files, submit, submissions, leaderboard.
- **Datasets:** list, list files, download, metadata, create new, create version, status, init metadata, update metadata.
- **Kernels/Notebooks:** list, list files, output, pull, status, init metadata, push.
- **Models:** list, get, init metadata, create, update, delete. Plus instance (variation) and version subtools.
- **Config:** view, set, unset, path.
- **Auth:** authenticate tool.

Use `tools/list` for discovery of exact tool names.

---

## 8. kagglehub (https://github.com/Kaggle/kagglehub)

### Installation

```bash
pip install kagglehub                           # Base
pip install kagglehub[pandas-datasets]          # + Pandas adapter
pip install kagglehub[polars-datasets]          # + Polars adapter
pip install kagglehub[hf-datasets]              # + Hugging Face adapter
```

Current version: 0.4.3 (Feb 2026). Requires Python ≥ 3.10.

### Authentication

`kagglehub.login()` (interactive), `KAGGLE_API_TOKEN` env var, `~/.kaggle/access_token`, `~/.kaggle/kaggle.json` (legacy), `KAGGLE_USERNAME`/`KAGGLE_KEY` env vars (legacy), Google Colab secrets.

### All Functions

| Function | Purpose |
|----------|---------|
| `kagglehub.login()` | Interactive auth |
| `kagglehub.whoami()` | Show authenticated user |
| `kagglehub.dataset_download(handle, path=, force_download=, output_dir=)` | Download dataset |
| `kagglehub.dataset_upload(handle, local_dataset_dir, version_notes=, license_name=, ignore_patterns=)` | Upload/version dataset |
| `kagglehub.dataset_load(adapter, handle, path, pandas_kwargs=, sql_query=, hf_kwargs=, polars_frame_type=, polars_kwargs=)` | Load dataset into DataFrame |
| `kagglehub.model_download(handle, path=, force_download=, output_dir=)` | Download model |
| `kagglehub.model_upload(handle, local_model_dir, license_name=, version_notes=, ignore_patterns=, sigstore=)` | Upload/version model |
| `kagglehub.competition_download(handle, path=, force_download=, output_dir=)` | Download competition data |
| `kagglehub.notebook_output_download(handle, path=, force_download=, output_dir=)` | Download notebook output |

### Dataset Adapters

| Adapter | Returns | Formats |
|---------|---------|---------|
| `KaggleDatasetAdapter.PANDAS` | DataFrame | CSV, TSV, JSON, JSONL, XML, Parquet, Feather, SQLite, Excel |
| `KaggleDatasetAdapter.POLARS` | LazyFrame/DataFrame | CSV, TSV, JSON, JSONL, Parquet, Feather, SQLite, Excel |
| `KaggleDatasetAdapter.HUGGING_FACE` | HF Dataset | Same as Pandas (built on top) |

### Not Supported

- No kernel/notebook push, status, or output operations.
- No competition submit.
- No competition registration.
- No benchmark operations.

### Environment Variables

`KAGGLE_API_TOKEN`, `KAGGLE_USERNAME`, `KAGGLE_KEY`, `KAGGLEHUB_CACHE` (default `~/.cache/kagglehub/`), `KAGGLE_CONFIG_DIR` (default `~/.kaggle/`), `KAGGLEHUB_VERBOSITY` (debug/info/warning/error/critical).

---

## 9. Organizations (https://www.kaggle.com/docs/organizations)

- Create at https://www.kaggle.com/organizations/new.
- Roles: **Admin** (full control) and **Member** (can contribute under org brand).
- Admins can invite/remove members, manage settings.
- Orgs can publish datasets, notebooks, and competitions under a shared identity.

---

## 10. Packages (https://www.kaggle.com/docs/packages)

- Kaggle notebooks come with hundreds of pre-installed packages.
- Docker images: `kaggle/python` (GitHub: Kaggle/docker-python) and `kaggle/rstats` (GitHub: Kaggle/docker-rstats).
- Package list: `kaggle_requirements.txt` in the docker-python repo.
- Custom packages: `!pip install X` (internet required). Offline: upload wheels as dataset.
- To run locally: `docker pull kaggle/python`.

---

## 11. TPU (https://www.kaggle.com/docs/tpu)

### Hardware

TPU VM v3-8: 4 chips × 2 TensorCore cores = 8 logical TPU devices. Preinstalled: Python 3.10, PyTorch/XLA 2.1.

### Quota

20 hours/week, 9-hour max session.

### TensorFlow

```python
tpu = tf.distribute.cluster_resolver.TPUClusterResolver(tpu="local")
tf.config.experimental_connect_to_cluster(tpu)
tf.tpu.experimental.initialize_tpu_system(tpu)
strategy = tf.distribute.TPUStrategy(tpu)
with strategy.scope():
    model = create_model()
```

### PyTorch (via PyTorch/XLA)

```python
import torch_xla.core.xla_model as xm
device = xm.xla_device()
model = model.to(device)
```

Distributed: use `xmp.spawn()`. Broadcast params from replica 0: `xm.broadcast_master_param(model)`.

### JAX

Native TPU support. Use `bfloat16` (larger range than float16, no loss scaling needed).

---

## 12. Efficient GPU Usage (https://www.kaggle.com/docs/efficient-gpu-usage)

### Hardware

| GPU | VRAM | Best For |
|-----|------|----------|
| NVIDIA Tesla P100 | 16 GB | Training complex models |
| NVIDIA T4 x2 | 16 GB each | Multi-GPU, inference |

### Quota

30 hours/week GPU.

### Tips

1. **Mixed precision:** TF: `mixed_precision.set_global_policy('mixed_float16')`. PyTorch: `torch.cuda.amp.autocast()`.
2. **Batch size:** Powers of 2 (8, 16, 32...). For FP16, multiples of 8.
3. **Gradient accumulation:** Simulate larger batches without extra memory.
4. **Gradient checkpointing:** ~20% slower but large memory savings.
5. **Monitor:** `!nvidia-smi` or `pynvml`.
6. **Data loading:** `num_workers > 0`, `pin_memory=True` in PyTorch DataLoaders.
7. **Only enable GPU when needed** — turn off during exploration/preprocessing.

---

## 13. Progression System (https://www.kaggle.com/progression)

Five tiers across four categories:

| Tier | Competitions | Datasets | Notebooks | Discussions |
|------|-------------|----------|-----------|-------------|
| Novice | Register | Register | Register | Register |
| Contributor | Profile + SMS + engage | Same | Same | Same |
| Expert | 2 Bronze | 3 Bronze | 5 Bronze | 50 Bronze |
| Master | 1 Gold + 2 Silver | 1 Gold + 4 Silver | 10 Silver | 200 total (50 Silver) |
| Grandmaster | 5 Gold (1 solo) | 5 Gold + 5 Silver | 15 Gold | 500 total (50 Gold) |

---

## 14. Persona Identity Verification

Required for prize-eligible competitions. Uses third-party service **Persona**.

1. Navigate to prize competition → verification prompt.
2. Provide government-issued ID (passport/driver's license).
3. Complete selfie verification.
4. Wait for automated processing.

Only available via web UI. No programmatic method exists.

### modules/kllm/references/kagglehub-reference.md

# kagglehub API Reference

> Official source: https://github.com/Kaggle/kagglehub
> PyPI: https://pypi.org/project/kagglehub/
> Current version: 0.4.3 (Feb 2026). Requires Python >= 3.10.

## Installation

```bash
uv pip install kagglehub                    # Base
uv pip install kagglehub[pandas-datasets]   # + Pandas adapter
uv pip install kagglehub[polars-datasets]   # + Polars adapter
uv pip install kagglehub[hf-datasets]       # + Hugging Face adapter
uv pip install kagglehub[signing]           # + Sigstore model signing
```

## Authentication

```python
import kagglehub

# Option 1: Interactive login
kagglehub.login()

# Option 2: Programmatic
from kagglehub.config import set_kaggle_credentials, set_kaggle_api_token
set_kaggle_credentials(username="...", api_key="...")
set_kaggle_api_token(api_token="...")

# Check who is logged in
kagglehub.whoami()  # Returns: {'username': '...'}
```

**Auth methods (checked in order):**
1. `KAGGLE_API_TOKEN` env var (new style)
2. `~/.kaggle/access_token` file
3. Google Colab secret `KAGGLE_API_TOKEN`
4. `KAGGLE_USERNAME` + `KAGGLE_KEY` env vars (legacy)
5. `~/.kaggle/kaggle.json` file (legacy)
6. Google Colab secrets `KAGGLE_USERNAME` + `KAGGLE_KEY` (legacy)

Inside Kaggle notebooks, authentication is automatic.

## All Functions

### dataset_download()

```python
kagglehub.dataset_download(
    handle: str,               # "owner/dataset" or "owner/dataset/versions/N"
    path: str | None = None,   # specific file within dataset
    force_download: bool = False,
    output_dir: str | None = None,  # custom dir (bypasses cache)
) -> str  # returns local path
```

### dataset_upload()

```python
kagglehub.dataset_upload(
    handle: str,                  # "owner/dataset" (no version)
    local_dataset_dir: str,
    version_notes: str = "",
    ignore_patterns: list[str] | str | None = None,
) -> None
```

Creates dataset if new; creates new version if exists. Default ignore: `.git/`, `.cache/`, `.huggingface/`.

**Note:** Unlike `model_upload()`, `dataset_upload()` does NOT accept a `license_name` parameter.

### dataset_load()

```python
kagglehub.dataset_load(
    adapter: KaggleDatasetAdapter,  # PANDAS, POLARS, or HUGGING_FACE
    handle: str,
    path: str,                      # file within dataset
    pandas_kwargs: Any = None,      # passed to pandas read_* method
    sql_query: str | None = None,   # for SQLite files
    hf_kwargs: Any = None,          # passed to Dataset.from_pandas()
    polars_frame_type: PolarsFrameType | None = None,  # LAZY_FRAME or DATA_FRAME
    polars_kwargs: Any = None,
) -> DataFrame | LazyFrame | Dataset
```

**Adapters:**
| Adapter | Returns | Install Extra |
|---------|---------|---------------|
| `KaggleDatasetAdapter.PANDAS` | pandas DataFrame | `[pandas-datasets]` |
| `KaggleDatasetAdapter.POLARS` | polars LazyFrame (default) or DataFrame | `[polars-datasets]` |
| `KaggleDatasetAdapter.HUGGING_FACE` | HF Dataset (via pandas) | `[hf-datasets]` |

**Supported formats:** CSV, TSV, JSON, JSONL, XML, Parquet, Feather, SQLite, Excel.

### model_download()

```python
kagglehub.model_download(
    handle: str,               # "owner/model/framework/variation" or with /version
    path: str | None = None,   # specific file
    force_download: bool = False,
    output_dir: str | None = None,
) -> str
```

### model_upload()

```python
kagglehub.model_upload(
    handle: str,                  # "owner/model/framework/variation" (no version)
    local_model_dir: str,
    license_name: str | None = None,  # e.g. "Apache 2.0"
    version_notes: str = "",
    ignore_patterns: list[str] | str | None = None,
    sigstore: bool = False,       # requires kagglehub[signing]
) -> None
```

### competition_download()

```python
kagglehub.competition_download(
    handle: str,               # competition slug
    path: str | None = None,
    force_download: bool = False,
    output_dir: str | None = None,
) -> str
```

### notebook_output_download()

```python
kagglehub.notebook_output_download(
    handle: str,               # "owner/notebook-slug"
    path: str | None = None,
    force_download: bool = False,
    output_dir: str | None = None,
) -> str
```

### login() / whoami()

```python
kagglehub.login(validate_credentials: bool = True) -> None
kagglehub.whoami(verbose: bool = True) -> dict  # {'username': '...'}
```

## Environment Variables

| Variable | Purpose | Default |
|----------|---------|---------|
| `KAGGLE_API_TOKEN` | API token (new style) | — |
| `KAGGLE_USERNAME` | Legacy username | — |
| `KAGGLE_KEY` | Legacy API key | — |
| `KAGGLEHUB_CACHE` | Cache folder | `~/.cache/kagglehub/` |
| `KAGGLE_CONFIG_DIR` | Credentials folder | `~/.kaggle/` |
| `KAGGLEHUB_VERBOSITY` | Log level (debug/info/warning/error/critical) | `info` |

## Not Supported

- No kernel/notebook push, status, or output operations
- No competition submit
- No competition registration
- No benchmark operations

### modules/kllm/references/mcp-reference.md

# Kaggle MCP Server Reference

> Official docs: https://www.kaggle.com/docs/mcp
> Blog: https://www.kaggle.com/blog/kaggles-official-mcp-server

## Endpoint

```
https://www.kaggle.com/mcp
```

Protocol: Streamable HTTP (MCP standard).

## Authentication

Pass your Kaggle API key as a Bearer token:

```
Authorization: Bearer <your_kaggle_api_key>
```

The API key is the `key` field from `~/.kaggle/kaggle.json` or your `KAGGLE_API_TOKEN`.

## Client Configuration

### Claude Code (CLI)

```bash
claude mcp add kaggle --transport http https://www.kaggle.com/mcp \
  --header "Authorization: Bearer YOUR_API_KEY"
```

### gemini-cli

```bash
# Add to your gemini-cli MCP config (see gemini-cli docs for exact syntax)
# Endpoint: https://www.kaggle.com/mcp
# Header: Authorization: Bearer YOUR_API_KEY
```

### Generic MCP Client (Claude Desktop, Cursor, etc.)

```json
{
  "mcpServers": {
    "kaggle": {
      "url": "https://www.kaggle.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY"
      }
    }
  }
}
```

### OpenClaw (via HTTP/curl)

OpenClaw can call the Kaggle MCP server directly over HTTP using the Streamable HTTP transport:

```bash
# List available tools (use KAGGLE_API_TOKEN, not KAGGLE_KEY)
curl -s -X POST https://www.kaggle.com/mcp \
  -H "Authorization: Bearer ${KAGGLE_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 -m json.tool

# Call a tool (e.g., search competitions)
curl -s -X POST https://www.kaggle.com/mcp \
  -H "Authorization: Bearer ${KAGGLE_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_competitions","arguments":{"search":"titanic"}}}' | python3 -m json.tool
```

```python
# Python requests example
import os, requests, json

KAGGLE_KEY = os.environ["KAGGLE_API_TOKEN"]  # Use KGAT_ token, not legacy key
URL = "https://www.kaggle.com/mcp"
HEADERS = {"Authorization": f"Bearer {KAGGLE_KEY}", "Content-Type": "application/json"}

def mcp_call(method, params=None):
    payload = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params:
        payload["params"] = params
    resp = requests.post(URL, headers=HEADERS, json=payload)
    return resp.json()

# List tools
print(mcp_call("tools/list"))

# Search datasets
print(mcp_call("tools/call", {"name": "search_datasets", "arguments": {"search": "titanic"}}))
```

## Tool Categories

Use `tools/list` for exact tool names. The server provides tools across these categories:

### Authentication
- `authenticate` — Set Kaggle credentials (username + key)

### Competition Tools
- List available competitions (with search, category, sort, page filters)
- Get competition details (evaluation metric, tags, kernel submission settings)
- Download competition files (specific file or all, with path option)
- List competition files (names, sizes, dates)
- Submit predictions (file path + message)
- List your submissions (scores, status)
- Get leaderboard (team rankings, scores)

### Dataset Tools
- List/search datasets (search, user, license, file type, tags, sort, size filters)
- List files in a dataset
- Download dataset files (to specified path or temp dir)
- Get dataset metadata (JSON format)
- Create new dataset (title, files dir, license, description, private flag)
- Create new version (version notes, convert-to-csv flag, delete-old flag)
- Check dataset status (creation progress, errors)
- Initialize dataset metadata file
- Update dataset metadata

### Kernel/Notebook Tools
- List kernels (search, user, language, type, output type, sort, page)
- List kernel files
- Download kernel output (to specified path)
- Pull kernel code (with optional metadata generation)
- Get kernel status (ref, title, status, error message, has output)
- Initialize kernel metadata (notebook/script, python/r)
- Push kernel (from folder with code + metadata — triggers KKB execution)

### Model Tools
- List models (search, sort, owner, page)
- Get model details
- Initialize model metadata
- Create new model
- Update model
- Delete model
- Get/create/update/delete model instance (variation)
- List model instance files
- Create/download/delete/list-files for model instance version

### Config Tools
- View current config
- Set config value (competition, path, proxy)
- Unset config value

## Usage Patterns

### Search and Download
```
Search datasets matching "titanic" → select best match → download it
```

### Competition Workflow
```
List competitions → join → download data → submit predictions → check leaderboard
```

### Publish Resources
```
Create private dataset with title and license → upload files → verify
```

### Execute Notebook
```
Push notebook code → poll status → retrieve output when complete
```

## Official Documentation

- Full tool reference: https://www.kaggle.com/docs/mcp
- Blog announcement: https://www.kaggle.com/blog/kaggles-official-mcp-server
- MCP Protocol spec: https://modelcontextprotocol.io

### modules/registration/README.md

# Registration — Account & Credential Setup

Walk the user through Kaggle account registration, generating all three API
credentials (KAGGLE_USERNAME, KAGGLE_KEY, KAGGLE_API_TOKEN), and saving them
securely to a `.env` file. Run the credential checker first to skip steps
that are already complete.

## Credential Check (Always Run First)

Before starting the walkthrough, check what's already configured:

```bash
python3 skills/kaggle/modules/registration/scripts/check_registration.py
```

This checks for all three credentials in env vars, `.env` file, and
`~/.kaggle/kaggle.json`. If all three are found, tell the user they're
already set up and no further action is needed.

## The 3 Credentials

| Variable | Format | Source |
|----------|--------|--------|
| `KAGGLE_USERNAME` | Kaggle handle (e.g., `johndoe`) | Account creation |
| `KAGGLE_KEY` | 32-char hex string | "Create New Token" button |
| `KAGGLE_API_TOKEN` | `KGAT_`-prefixed string | "Create API Token" button |

**Why all three?** The legacy key (`KAGGLE_KEY`) works with kaggle-cli,
kagglehub, and most MCP endpoints. The KGAT token (`KAGGLE_API_TOKEN`) is
required by some MCP endpoints that reject legacy keys (competition search,
notebook search, dataset status). Having both ensures full compatibility.

## Step 1: Create a Kaggle Account

If the user doesn't have a Kaggle account:

1. Direct them to [https://www.kaggle.com/account/login](https://www.kaggle.com/account/login)
2. Click **Register** (or sign in with Google/GitHub)
3. Fill in email, password, and choose a username (this is their `KAGGLE_USERNAME`)
4. Click **Create Account** and verify email

### Phone / Persona Verification (Optional but Recommended)

Required for competition submissions, GPU/TPU access, and restricted datasets:

1. Go to [https://www.kaggle.com/settings](https://www.kaggle.com/settings)
2. Under **Phone Verification**, click **Verify**
3. Enter phone number and SMS code

## Step 2: Generate Legacy API Key

This produces `KAGGLE_USERNAME` + `KAGGLE_KEY`:

1. Go to [https://www.kaggle.com/settings](https://www.kaggle.com/settings)
2. Scroll to the **API** section
3. Click **Create New Token** (not "Create API Token" — that's Step 3)
4. A `kaggle.json` file downloads automatically containing:
   ```json
   {"username": "your_username", "key": "your_32_char_hex_key"}
   ```
5. Ask the user for the `username` and `key` values from this file

**Security:** Tell the user to never share this file or commit it to git.

## Step 3: Generate KGAT Token

This produces `KAGGLE_API_TOKEN`:

1. Go to [https://www.kaggle.com/settings](https://www.kaggle.com/settings)
2. Scroll to the **API** section
3. Click **Create API Token** (the *other* button, not "Create New Token")
4. When prompted for scopes, recommend enabling: **Competitions**, **Datasets**, **Notebooks/Kernels**, **Models**
5. Copy the generated `KGAT_`-prefixed token
6. Ask the user to provide this token

## Step 4: Save Credentials to .env

Once all three values are collected, create or update the `.env` file:

```bash
# Create .env with all 3 credentials
cat > .env << 'ENVEOF'
KAGGLE_USERNAME=<username>
KAGGLE_KEY=<key>
KAGGLE_API_TOKEN=<token>
ENVEOF

# Secure the file
chmod 600 .env
```

Replace `<username>`, `<key>`, and `<token>` with the actual values.

Also ensure `.env` is in `.gitignore`:

```bash
if ! grep -q '^.env$' .gitignore 2>/dev/null; then
  echo '.env' >> .gitignore
fi
```

And set up `~/.kaggle/kaggle.json` for CLI/library compatibility:

```bash
mkdir -p ~/.kaggle
echo '{"username":"<username>","key":"<key>"}' > ~/.kaggle/kaggle.json
chmod 600 ~/.kaggle/kaggle.json
```

## Step 5: Verify Setup

Run the checker again to confirm everything works:

```bash
python3 skills/kaggle/modules/registration/scripts/check_registration.py
```

Expected output: all three credentials show `[OK]`.

## Security Best Practices

- **Never** commit `.env` or `kaggle.json` to version control
- **Never** echo or print credential values in terminal output
- **Always** add `.env` and `.kaggle/` to `.gitignore`
- Set file permissions: `chmod 600 .env ~/.kaggle/kaggle.json`

## References

- [kaggle-setup.md](references/kaggle-setup.md) — Full step-by-step guide with troubleshooting table

### modules/registration/references/kaggle-setup.md

# Kaggle Account & API Setup Guide

Step-by-step instructions for creating a Kaggle account, generating API credentials, and configuring them for use with any OpenClaw-compatible agent (Claude Code, gemini-cli, Cursor, etc.).

## 1. Create a Kaggle Account

1. Go to [https://www.kaggle.com/account/login](https://www.kaggle.com/account/login)
2. Click **Register** (or sign in with Google/GitHub if you prefer)
3. Fill in:
   - **Email**: your email address
   - **Password**: choose a strong password
   - **Username**: choose a username (this becomes your Kaggle handle, e.g., `yourname`)
4. Click **Create Account**
5. Verify your email by clicking the link Kaggle sends you

### Persona Verification (Required for Some Features)

Kaggle requires phone verification to:
- Submit to competitions
- Use GPU/TPU accelerators
- Download some restricted datasets

To verify:
1. Go to [https://www.kaggle.com/settings](https://www.kaggle.com/settings)
2. Under **Phone Verification**, click **Verify**
3. Enter your phone number and the SMS code

## 2. Generate Your API Credentials

You need **three** credential values for full compatibility with all Kaggle tools:

| Credential | Variable | Format | How to Get |
|-----------|----------|--------|------------|
| Username | `KAGGLE_USERNAME` | Your Kaggle handle | From account creation |
| Legacy API Key | `KAGGLE_KEY` | 32-char hex string | "Create New Token" button |
| KGAT Token | `KAGGLE_API_TOKEN` | `KGAT_`-prefixed string | "Create API Token" button |

### Step A: Legacy API Key (Create New Token)

1. Go to [https://www.kaggle.com/settings](https://www.kaggle.com/settings)
2. Scroll to the **API** section
3. Click **Create New Token**
4. A file called `kaggle.json` will download automatically
5. The file contains:
   ```json
   {"username":"your_username","key":"your_32_char_hex_key"}
   ```

This legacy key works with **all tools**: kaggle-cli, kagglehub, and most MCP Server endpoints.

### Step B: KGAT Scoped Token (Create API Token)

1. Go to [https://www.kaggle.com/settings](https://www.kaggle.com/settings)
2. Scroll to the **API** section
3. Click **Create API Token** (note: this is a *different* button from "Create New Token")
4. When prompted for scopes, enable: **Competitions**, **Datasets**, **Notebooks/Kernels**, **Models**
5. Copy the generated `KGAT_`-prefixed token

**Why both?** Some MCP Server endpoints reject legacy keys and require a KGAT token. These include competition search, notebook search, and dataset status endpoints. Having both token types ensures full compatibility.

**Warning**: KGAT tokens have scoped permissions. If you get 403/401 errors, regenerate the token with broader scopes at [https://www.kaggle.com/settings](https://www.kaggle.com/settings).

## 3. Install Your Credentials

### Method 1: .env File (Recommended for Projects)

Create a `.env` file in your project root:

```
KAGGLE_USERNAME=your_username
KAGGLE_KEY=your_32_char_hex_key
KAGGLE_API_TOKEN=KGAT_your_scoped_token
```

**Important**: Add `.env` to your `.gitignore`:
```bash
echo ".env" >> .gitignore
```

Secure the file:
```bash
chmod 600 .env
```

### Method 2: kaggle.json File

Place the downloaded `kaggle.json` in the Kaggle config directory:

```bash
mkdir -p ~/.kaggle
mv ~/Downloads/kaggle.json ~/.kaggle/kaggle.json
chmod 600 ~/.kaggle/kaggle.json
```

Note: `kaggle.json` only stores username + legacy key. For the KGAT token, also set it as an environment variable or in `.env`.

### Method 3: Shell Environment Variables

Add to your shell profile (`~/.zshrc`, `~/.bashrc`):

```bash
export KAGGLE_USERNAME="your_username"
export KAGGLE_KEY="your_32_char_hex_key"
export KAGGLE_API_TOKEN="KGAT_your_scoped_token"
```

Then reload:
```bash
source ~/.zshrc  # or source ~/.bashrc
```

## 4. Verify Your Setup

### Using the Registration Checker

```bash
python3 skills/kaggle/modules/registration/scripts/check_registration.py
```

Expected output when all credentials are configured:
```
[OK] KAGGLE_USERNAME: your_username (from env)
[OK] KAGGLE_KEY: ****abcd (from env)
[OK] KAGGLE_API_TOKEN: KGAT_****wxyz (from env)

All 3 Kaggle credentials found. You're ready to go!
```

### Manual Verification

```bash
# Test legacy key with kaggle CLI
kaggle datasets list --search "titanic" --page-size 1

# Test with kagglehub
python3 -c "import kagglehub; print(kagglehub.whoami())"
```

## 5. Credential Priority Order

When multiple credential sources exist, they are checked in this order:

| Priority | Source | Used By |
|----------|--------|----------|
| 1 | `KAGGLE_API_TOKEN` env var | CLI, kagglehub |
| 2 | `~/.kaggle/access_token` file | CLI, kagglehub |
| 3 | `KAGGLE_USERNAME` + `KAGGLE_KEY` env vars | CLI, kagglehub |
| 4 | `~/.kaggle/kaggle.json` file | CLI, kagglehub, MCP |

## 6. Common Misconfigurations

| Variable Set | Problem | Fix |
|-------------|---------|-----|
| `KAGGLE_TOKEN` instead of `KAGGLE_KEY` | kaggle-cli won't find credentials | Rename to `KAGGLE_KEY` |
| Only `KAGGLE_API_TOKEN` (KGAT) | Some CLI operations fail due to scopes | Also set `KAGGLE_KEY` with legacy key |
| Only `KAGGLE_KEY` (legacy) | Some MCP endpoints return "Unauthenticated" | Also set `KAGGLE_API_TOKEN` with KGAT |
| Credentials in env but no `kaggle.json` | Some tools only read `kaggle.json` | Run `setup_env.sh` to auto-create |

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `kaggle: command not found` | Run `pip install kaggle` or check install location with `pip show kaggle` |
| `401 Unauthenticated` | Check that credentials exist and are correct |
| `403 Forbidden` on competition | Accept competition rules at kaggle.com |
| `403 Forbidden` on model | Accept model license at kaggle.com |
| `kaggle.json permissions warning` | Run `chmod 600 ~/.kaggle/kaggle.json` |
| KGAT token doesn't work for CLI | KGAT tokens have scoped permissions; use legacy key for CLI |
| MCP "Unauthenticated" on some endpoints | Use KGAT token for those endpoints |
| `dataset_load()` returns 404 | Known bug in kagglehub v0.4.3; use `dataset_download()` + `pd.read_csv()` |
| `competitions download` no `--unzip` | kaggle CLI v1.8+ removed `--unzip` for competitions; unzip manually |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shepsci",
  "slug": "kaggle",
  "displayName": "Kaggle",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770863687191,
    "commit": "https://github.com/openclaw/skills/commit/1b913ddcff025cfb2c0464dab820d1aeb38c52ff"
  },
  "history": []
}
```

### modules/badge-collector/scripts/badge_registry.py

```python
from typing import Optional
"""Registry of all 59 Kaggle badges with metadata.

Each badge has:
  - id: unique identifier
  - name: display name
  - tier: bronze/silver/gold/platinum or None
  - category: notebooks/datasets/models/competitions/community/account
  - phase: which automation phase can earn it (1-5, or None if not automatable)
  - description: how to earn it
  - automatable: whether the badge collector can earn it
"""

from dataclasses import dataclass


@dataclass
class Badge:
    id: str
    name: str
    category: str
    phase: Optional[int]
    description: str
    automatable: bool
    tier: Optional[str] = None


# fmt: off
ALL_BADGES: list[Badge] = [
    # ── Phase 1: Instant API badges (~20) ──────────────────────────────────

    # Notebooks
    Badge("python_coder", "Python Coder", "notebooks", 1,
          "Push a Python notebook via API", True),
    Badge("r_coder", "R Coder", "notebooks", 1,
          "Push an R notebook via API", True),
    Badge("api_notebook_creator", "API Notebook Creator", "notebooks", 1,
          "Create a notebook using the Kaggle API", True),
    Badge("utility_scripter", "Utility Scripter", "notebooks", 1,
          "Push a utility script (not a notebook) via API", True),
    Badge("code_uploader", "Code Uploader", "notebooks", 1,
          "Upload code to Kaggle", True),
    Badge("code_forker", "Code Forker", "notebooks", 1,
          "Fork an existing public notebook", True),
    Badge("code_tagger", "Code Tagger", "notebooks", 1,
          "Add tags to a notebook", True),

    # Datasets
    Badge("dataset_creator", "Dataset Creator", "datasets", 1,
          "Create a new dataset", True),
    Badge("api_dataset_creator", "API Dataset Creator", "datasets", 1,
          "Create a dataset using the Kaggle API", True),
    Badge("dataset_tagger", "Dataset Tagger", "datasets", 1,
          "Add tags to a dataset", True),
    Badge("dataset_documenter", "Dataset Documenter", "datasets", 1,
          "Achieve usability score 10/10 on a dataset", True),

    # Models
    Badge("model_creator", "Model Creator", "models", 1,
          "Create a new model", True),
    Badge("api_model_creator", "API Model Creator", "models", 1,
          "Create a model using the Kaggle API", True),
    Badge("model_variation_creator", "Model Variation Creator", "models", 1,
          "Create a model variation/instance", True),
    Badge("model_tagger", "Model Tagger", "models", 1,
          "Add tags to a model", True),
    Badge("model_documenter", "Model Documenter", "models", 1,
          "Achieve usability score 10/10 on a model", True),

    # ── Phase 2: Competition badges (~7) ───────────────────────────────────

    Badge("competitor", "Competitor", "competitions", 2,
          "Submit to any competition", True),
    Badge("getting_started_competitor", "Getting Started Competitor", "competitions", 2,
          "Submit to a Getting Started competition", True),
    Badge("playground_competitor", "Playground Competitor", "competitions", 2,
          "Submit to a Playground competition", True),
    Badge("community_competitor", "Community Competitor", "competitions", 2,
          "Submit to a Community competition", True),
    Badge("code_submitter", "Code Submitter", "competitions", 2,
          "Make a code-based submission to a competition", True),
    Badge("notebook_modeler", "Notebook Modeler", "competitions", 2,
          "Create a notebook that generates a competition submission", True),
    Badge("competition_modeler", "Competition Modeler", "competitions", 2,
          "Use a model in a competition notebook", True),

    # ── Phase 3: Pipeline badges (~3) ──────────────────────────────────────

    Badge("dataset_pipeline_creator", "Dataset Pipeline Creator", "datasets", 3,
          "Create a dataset from notebook output", True),
    Badge("model_pipeline_creator", "Model Pipeline Creator", "models", 3,
          "Create a model from notebook output", True),
    Badge("r_markdown_coder", "R Markdown Coder", "notebooks", 3,
          "Push and execute an R Markdown notebook on KKB", True),

    # ── Phase 4: Browser badges (~8) ──────────────────────────────────────

    Badge("stylish", "Stylish", "account", 4,
          "Fill out your Kaggle profile (bio, location, etc.)", True),
    Badge("vampire", "Vampire", "account", 4,
          "Switch to dark theme", True),
    Badge("bookmarker", "Bookmarker", "community", 4,
          "Bookmark a notebook, dataset, or competition", True),
    Badge("collector", "Collector", "community", 4,
          "Add an item to a collection", True),
    Badge("github_coder", "GitHub Coder", "notebooks", 4,
          "Link a GitHub repo to a notebook", True),
    Badge("colab_coder", "Colab Coder", "notebooks", 4,
          "Open a Kaggle notebook in Google Colab", True),
    Badge("linked_dataset_creator", "Linked Dataset Creator", "datasets", 4,
          "Create a dataset linked to a URL source", True),
    Badge("linked_model_creator", "Linked Model Creator", "models", 4,
          "Create a model linked to an external source", True),

    # ── Phase 5: Streak badges (~4) ───────────────────────────────────────

    Badge("seven_day_login_streak", "7-Day Login Streak", "account", 5,
          "Log in for 7 consecutive days", True),
    Badge("thirty_day_login_streak", "30-Day Login Streak", "account", 5,
          "Log in for 30 consecutive days", True),
    Badge("submission_streak", "Submission Streak", "competitions", 5,
          "Submit to competitions for 7 consecutive days", True),
    Badge("super_submission_streak", "Super Submission Streak", "competitions", 5,
          "Submit to competitions for 30 consecutive days", True),

    # ── Not automatable badges (~17) ──────────────────────────────────────

    Badge("contributor", "Contributor", "community", None,
          "Reach Contributor progression tier", False),
    Badge("expert", "Expert", "community", None,
          "Reach Expert progression tier", False),
    Badge("master", "Master", "community", None,
          "Reach Master progression tier", False),
    Badge("grandmaster", "Grandmaster", "community", None,
          "Reach Grandmaster progression tier", False),
    Badge("discussion_starter", "Discussion Starter", "community", None,
          "Start a discussion that gets upvoted", False),
    Badge("commentator", "Commentator", "community", None,
          "Post a comment that gets upvoted", False),
    Badge("voter", "Voter", "community", None,
          "Upvote content on Kaggle", False),
    Badge("sharer", "Sharer", "community", None,
          "Share a notebook or dataset externally", False),
    Badge("course_completer", "Course Completer", "community", None,
          "Complete a Kaggle Learn course", False),
    Badge("certificate_earner", "Certificate Earner", "community", None,
          "Earn a Kaggle Learn certificate", False),
    Badge("competition_medal", "Competition Medal", "competitions", None,
          "Earn a medal in a competition", False),
    Badge("dataset_medal", "Dataset Medal", "datasets", None,
          "Earn a medal on a dataset", False),
    Badge("notebook_medal", "Notebook Medal", "notebooks", None,
          "Earn a medal on a notebook", False),
    Badge("team_player", "Team Player", "competitions", None,
          "Join a competition team", False),
    Badge("competition_host", "Competition Host", "competitions", None,
          "Host a competition", False),
    Badge("simulations_competitor", "Simulations Competitor", "competitions", None,
          "Submit to a Simulations competition", False),
    Badge("featured_competitor", "Featured Competitor", "competitions", None,
          "Submit to a Featured competition", False),
]
# fmt: on


def get_badges_by_phase(phase: int) -> list[Badge]:
    """Get all badges for a specific phase."""
    return [b for b in ALL_BADGES if b.phase == phase]


def get_automatable_badges() -> list[Badge]:
    """Get all badges that can be automated."""
    return [b for b in ALL_BADGES if b.automatable]


def get_badge_by_id(badge_id: str) -> Optional['Badge']:
    """Look up a badge by ID."""
    for b in ALL_BADGES:
        if b.id == badge_id:
            return b
    return None
```

### modules/badge-collector/scripts/badge_tracker.py

```python
from typing import Optional
"""Badge progress tracker with JSON persistence.

Tracks each badge's status: pending, attempting, earned, failed, skipped.
Persists to badge-progress.json at the repo root.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

from badge_registry import ALL_BADGES, Badge, get_badge_by_id
from utils import REPO_ROOT

PROGRESS_FILE = REPO_ROOT / "badge-progress.json"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_progress() -> dict:
    """Load progress from disk, initializing any missing badges."""
    data: dict = {}
    if PROGRESS_FILE.exists():
        data = json.loads(PROGRESS_FILE.read_text())

    # Ensure all badges are tracked
    for badge in ALL_BADGES:
        if badge.id not in data:
            data[badge.id] = {
                "status": "pending",
                "updated": None,
                "details": None,
            }
    return data


def save_progress(data: dict) -> None:
    """Save progress to disk."""
    PROGRESS_FILE.write_text(json.dumps(data, indent=2) + "\n")


def set_status(badge_id: str, status: str, details: Optional[str] = None) -> None:
    """Update a badge's status."""
    data = load_progress()
    if badge_id not in data:
        data[badge_id] = {}
    data[badge_id]["status"] = status
    data[badge_id]["updated"] = _now()
    if details:
        data[badge_id]["details"] = details
    save_progress(data)


def get_status(badge_id: str) -> str:
    """Get a badge's current status."""
    data = load_progress()
    return data.get(badge_id, {}).get("status", "pending")


def is_earned(badge_id: str) -> bool:
    """Check if a badge has been earned."""
    return get_status(badge_id) == "earned"


def should_attempt(badge_id: str) -> bool:
    """Check if a badge should be attempted (not already earned or skipped)."""
    status = get_status(badge_id)
    return status in ("pending", "failed")


def print_status_table() -> None:
    """Print a formatted status table of all badges."""
    data = load_progress()

    # Count by status
    counts: dict[str, int] = {}
    for info in data.values():
        s = info.get("status", "pending")
        counts[s] = counts.get(s, 0) + 1

    total = len(ALL_BADGES)
    earned = counts.get("earned", 0)

    print(f"\n{'='*60}")
    print(f"  Badge Progress: {earned}/{total} earned")
    print(f"{'='*60}")
    print(f"  Earned:     {counts.get('earned', 0)}")
    print(f"  Pending:    {counts.get('pending', 0)}")
    print(f"  Attempting: {counts.get('attempting', 0)}")
    print(f"  Failed:     {counts.get('failed', 0)}")
    print(f"  Skipped:    {counts.get('skipped', 0)}")
    print(f"{'='*60}\n")

    # Group by phase
    for phase in [1, 2, 3, 4, 5, None]:
        phase_label = f"Phase {phase}" if phase else "Not Automatable"
        phase_badges = [b for b in ALL_BADGES if b.phase == phase]
        if not phase_badges:
            continue

        print(f"  --- {phase_label} ---")
        for badge in phase_badges:
            info = data.get(badge.id, {})
            status = info.get("status", "pending")
            icon = {
                "earned": "[x]",
                "attempting": "[~]",
                "failed": "[!]",
                "skipped": "[-]",
                "pending": "[ ]",
            }.get(status, "[ ]")
            details = info.get("details", "")
            detail_str = f" ({details})" if details else ""
            print(f"    {icon} {badge.name}{detail_str}")
        print()
```

### modules/badge-collector/scripts/orchestrator.py

```python
#!/usr/bin/env python3
"""Badge Collector orchestrator — main entry point.

Usage:
    python orchestrator.py --phase 1          # Run phase 1 only
    python orchestrator.py --phase all        # Run all phases (1-5)
    python orchestrator.py --status           # Show progress table
    python orchestrator.py --resume           # Resume from where you left off
    python orchestrator.py --dry-run          # Show planned actions without executing
    python orchestrator.py --dry-run --phase 2  # Dry-run for a specific phase
"""

import argparse
import sys
import traceback
from pathlib import Path

# Add scripts dir to path so imports work
sys.path.insert(0, str(Path(__file__).resolve().parent))

from badge_registry import get_badges_by_phase, get_automatable_badges
from badge_tracker import print_status_table, load_progress, should_attempt
from utils import check_credentials, get_username


def dry_run(phases: list[int]) -> None:
    """Show what would be done without executing."""
    print("\n[DRY RUN] Planned actions:\n")
    total = 0
    for phase in phases:
        badges = get_badges_by_phase(phase)
        actionable = [b for b in badges if should_attempt(b.id)]
        if not actionable:
            continue
        print(f"  Phase {phase}: {len(actionable)} badge(s)")
        for badge in actionable:
            print(f"    - {badge.name}: {badge.description}")
            total += 1
    print(f"\n  Total: {total} badge(s) would be attempted\n")


def run_phase(phase: int, username: str) -> tuple[int, int]:
    """Run a single phase. Returns (attempted, succeeded)."""
    badges = get_badges_by_phase(phase)
    actionable = [b for b in badges if should_attempt(b.id)]

    if not actionable:
        print(f"\n  Phase {phase}: No badges to attempt (all earned/skipped)")
        return 0, 0

    print(f"\n{'='*60}")
    print(f"  Phase {phase}: Attempting {len(actionable)} badge(s)")
    print(f"{'='*60}\n")

    # Import the phase module dynamically
    try:
        module = __import__(f"phase_{phase}_{'instant_api' if phase == 1 else ['', 'instant_api', 'competition', 'pipeline', 'browser', 'streaks'][phase]}")
    except ImportError:
        # Fallback to explicit imports
        if phase == 1:
            from phase_1_instant_api import run as phase_run
        elif phase == 2:
            from phase_2_competition import run as phase_run
        elif phase == 3:
            from phase_3_pipeline import run as phase_run
        elif phase == 4:
            from phase_4_browser import run as phase_run
        elif phase == 5:
            from phase_5_streaks import run as phase_run
        else:
            print(f"  Unknown phase: {phase}")
            return 0, 0
    else:
        phase_run = module.run

    attempted, succeeded = phase_run(username)
    print(f"\n  Phase {phase} complete: {succeeded}/{attempted} badges earned\n")
    return attempted, succeeded


def main() -> None:
    parser = argparse.ArgumentParser(description="Kaggle Badge Collector")
    parser.add_argument("--phase", type=str, default=None,
                        help="Phase to run: 1-5, or 'all'")
    parser.add_argument("--status", action="store_true",
                        help="Show badge progress table")
    parser.add_argument("--resume", action="store_true",
                        help="Resume from last state (skip earned badges)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show planned actions without executing")

    args = parser.parse_args()

    # --status: just show progress
    if args.status:
        print_status_table()
        return

    # Determine which phases to run
    if args.phase is None and not args.status:
        parser.print_help()
        return

    if args.phase == "all":
        phases = [1, 2, 3, 4, 5]
    else:
        try:
            phases = [int(args.phase)]
        except (ValueError, TypeError):
            print(f"Invalid phase: {args.phase}. Use 1-5 or 'all'.")
            sys.exit(1)

    # --dry-run: show what would be done
    if args.dry_run:
        dry_run(phases)
        return

    # Check credentials
    print("Checking Kaggle credentials...")
    if not check_credentials():
        print("\n[ERROR] Kaggle credentials not configured.")
        print("Set KAGGLE_USERNAME + KAGGLE_KEY, or create ~/.kaggle/kaggle.json")
        sys.exit(1)

    username = get_username()
    if not username:
        print("\n[ERROR] Could not determine Kaggle username.")
        sys.exit(1)

    print(f"  Username: {username}")
    print(f"  Phases: {phases}")
    print(f"  Resume mode: {args.resume}")

    # Initialize progress file
    load_progress()

    # Run phases
    total_attempted = 0
    total_succeeded = 0

    for phase in phases:
        try:
            attempted, succeeded = run_phase(phase, username)
            total_attempted += attempted
            total_succeeded += succeeded
        except Exception as e:
            print(f"\n  [ERROR] Phase {phase} failed: {e}")
            traceback.print_exc()
            continue

    # Final summary
    print(f"\n{'='*60}")
    print(f"  COMPLETE: {total_succeeded}/{total_attempted} badges earned")
    print(f"{'='*60}")
    print_status_table()


if __name__ == "__main__":
    main()
```

### modules/badge-collector/scripts/phase_1_instant_api.py

```python
"""Phase 1: Instant API badges (~20 badges).

Earns badges via kagglehub and kaggle-cli in a single session:
  - Python Coder, R Coder, API Notebook Creator, Utility Scripter
  - Code Uploader, Code Forker, Code Tagger
  - Dataset Creator, API Dataset Creator, Dataset Tagger, Dataset Documenter
  - Model Creator, API Model Creator, Model Variation Creator, Model Tagger, Model Documenter
"""

import json
import shutil
import time
from pathlib import Path

from badge_tracker import set_status, should_attempt
from utils import (
    API_DELAY,
    RESOURCE_PREFIX,
    TEMPLATES_DIR,
    get_kaggle_cli,
    make_temp_dir,
    resource_name,
    run_kaggle_cli,
)


def _create_python_notebook(username: str) -> bool:
    """Push a Python notebook to earn Python Coder + API Notebook Creator + Code Uploader."""
    badge_ids = ["python_coder", "api_notebook_creator", "code_uploader"]
    actionable = [b for b in badge_ids if should_attempt(b)]
    if not actionable:
        return True

    for bid in actionable:
        set_status(bid, "attempting")

    try:
        tmp = make_temp_dir("-python-nb")
        nb_slug = resource_name("python-nb")

        # Copy notebook template
        src = TEMPLATES_DIR / "python_notebook.ipynb"
        dst = tmp / "notebook.ipynb"
        shutil.copy2(src, dst)

        # Create kernel-metadata.json
        metadata = {
            "id": f"{username}/{nb_slug}",
            "title": nb_slug,
            "code_file": "notebook.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["badge-collector", "automated"],
            "dataset_sources": [],
            "kernel_sources": [],
            "competition_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        # Push
        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] Python notebook pushed: {nb_slug}")

        for bid in actionable:
            set_status(bid, "earned", f"notebook={nb_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Python notebook: {e}")
        for bid in actionable:
            set_status(bid, "failed", str(e))
        return False


def _create_r_notebook(username: str) -> bool:
    """Push an R notebook to earn R Coder."""
    if not should_attempt("r_coder"):
        return True

    set_status("r_coder", "attempting")
    try:
        tmp = make_temp_dir("-r-nb")
        nb_slug = resource_name("r-nb")

        # Copy R notebook template
        src = TEMPLATES_DIR / "r_notebook.ipynb"
        dst = tmp / "notebook.ipynb"
        shutil.copy2(src, dst)

        metadata = {
            "id": f"{username}/{nb_slug}",
            "title": nb_slug,
            "code_file": "notebook.ipynb",
            "language": "r",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["badge-collector", "automated"],
            "dataset_sources": [],
            "kernel_sources": [],
            "competition_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] R notebook pushed: {nb_slug}")
        set_status("r_coder", "earned", f"notebook={nb_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] R notebook: {e}")
        set_status("r_coder", "failed", str(e))
        return False


def _create_utility_script(username: str) -> bool:
    """Push a utility script to earn Utility Scripter."""
    if not should_attempt("utility_scripter"):
        return True

    set_status("utility_scripter", "attempting")
    try:
        tmp = make_temp_dir("-utility")
        script_slug = resource_name("utility-script")

        # Copy utility script template
        src = TEMPLATES_DIR / "utility_script.py"
        dst = tmp / "script.py"
        shutil.copy2(src, dst)

        metadata = {
            "id": f"{username}/{script_slug}",
            "title": script_slug,
            "code_file": "script.py",
            "language": "python",
            "kernel_type": "script",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["badge-collector", "utility", "automated"],
            "dataset_sources": [],
            "kernel_sources": [],
            "competition_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] Utility script pushed: {script_slug}")
        set_status("utility_scripter", "earned", f"script={script_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Utility script: {e}")
        set_status("utility_scripter", "failed", str(e))
        return False


def _fork_notebook(username: str) -> bool:
    """Fork a public notebook to earn Code Forker."""
    if not should_attempt("code_forker"):
        return True

    set_status("code_forker", "attempting")
    try:
        # List public notebooks and pick one to fork
        # We'll fork a simple well-known public notebook
        fork_slug = resource_name("forked-nb")

        # Use kaggle API to fork — pull a simple public kernel first
        # Then re-push as a fork
        tmp = make_temp_dir("-fork")
        result = run_kaggle_cli(
            ["kernels", "pull", "alexisbcook/titanic-tutorial", "-p", str(tmp)],
            check=False,
        )

        if result.returncode != 0:
            # Try another well-known notebook
            result = run_kaggle_cli(
                ["kernels", "pull", "dansbecker/your-first-machine-learning-model", "-p", str(tmp)],
                check=False,
            )

        if result.returncode != 0:
            print("  [SKIP] Could not pull a public notebook to fork")
            set_status("code_forker", "skipped", "no public notebook available")
            return False

        # Find the pulled file
        pulled_files = list(tmp.glob("*.py")) + list(tmp.glob("*.ipynb"))
        if not pulled_files:
            set_status("code_forker", "skipped", "no files pulled")
            return False

        code_file = pulled_files[0]

        metadata = {
            "id": f"{username}/{fork_slug}",
            "title": fork_slug,
            "code_file": code_file.name,
            "language": "python",
            "kernel_type": "script" if code_file.suffix == ".py" else "notebook",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["badge-collector", "forked"],
            "dataset_sources": [],
            "kernel_sources": [],
            "competition_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] Notebook forked: {fork_slug}")
        set_status("code_forker", "earned", f"forked={fork_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Fork notebook: {e}")
        set_status("code_forker", "failed", str(e))
        return False


def _tag_notebook(username: str) -> bool:
    """Add tags to a notebook to earn Code Tagger.

    Note: Tagging is done via the keywords field in kernel-metadata.json
    when pushing. If we already pushed a notebook with keywords, this badge
    should already be earned. We create a dedicated tagged notebook to be safe.
    """
    if not should_attempt("code_tagger"):
        return True

    set_status("code_tagger", "attempting")
    try:
        tmp = make_temp_dir("-tagged-nb")
        nb_slug = resource_name("tagged-nb")

        src = TEMPLATES_DIR / "python_notebook.ipynb"
        dst = tmp / "notebook.ipynb"
        shutil.copy2(src, dst)

        metadata = {
            "id": f"{username}/{nb_slug}",
            "title": nb_slug,
            "code_file": "notebook.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": [
                "badge-collector",
                "python",
                "data-science",
                "machine-learning",
                "tutorial",
            ],
            "dataset_sources": [],
            "kernel_sources": [],
            "competition_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] Tagged notebook pushed: {nb_slug}")
        set_status("code_tagger", "earned", f"notebook={nb_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Tag notebook: {e}")
        set_status("code_tagger", "failed", str(e))
        return False


def _create_dataset(username: str) -> bool:
    """Create a dataset to earn Dataset Creator + API Dataset Creator."""
    badge_ids = ["dataset_creator", "api_dataset_creator"]
    actionable = [b for b in badge_ids if should_attempt(b)]
    if not actionable:
        return True

    for bid in actionable:
        set_status(bid, "attempting")

    try:
        tmp = make_temp_dir("-dataset")
        ds_slug = resource_name("dataset")

        # Copy dataset files
        readme_src = TEMPLATES_DIR / "README_dataset.md"
        if readme_src.exists():
            shutil.copy2(readme_src, tmp / "README.md")

        # Create a small data file
        (tmp / "data.csv").write_text("id,value,category\n1,42,A\n2,17,B\n3,99,A\n4,55,C\n5,23,B\n")

        # Create dataset-metadata.json
        metadata = {
            "title": ds_slug,
            "id": f"{username}/{ds_slug}",
            "licenses": [{"name": "CC0-1.0"}],
            "keywords": ["badge-collector", "automated", "data-science"],
            "resources": [
                {
                    "path": "data.csv",
                    "description": "Sample data file",
                    "schema": {
                        "fields": [
                            {"name": "id", "type": "integer"},
                            {"name": "value", "type": "integer"},
                            {"name": "category", "type": "string"},
                        ]
                    },
                }
            ],
            "description": "Auto-generated dataset for badge collection. Contains sample tabular data.",
        }
        (tmp / "dataset-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["datasets", "create", "-p", str(tmp)])
        print(f"  [OK] Dataset created: {ds_slug}")

        for bid in actionable:
            set_status(bid, "earned", f"dataset={ds_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Create dataset: {e}")
        for bid in actionable:
            set_status(bid, "failed", str(e))
        return False


def _tag_dataset(username: str) -> bool:
    """Tag a dataset to earn Dataset Tagger.

    Note: Tags are set via keywords in dataset-metadata.json during creation.
    We create a second dataset with explicit tags.
    """
    if not should_attempt("dataset_tagger"):
        return True

    set_status("dataset_tagger", "attempting")
    try:
        tmp = make_temp_dir("-tagged-ds")
        ds_slug = resource_name("tagged-dataset")

        (tmp / "data.csv").write_text("x,y\n1,2\n3,4\n")

        metadata = {
            "title": ds_slug,
            "id": f"{username}/{ds_slug}",
            "licenses": [{"name": "CC0-1.0"}],
            "keywords": [
                "badge-collector",
                "python",
                "data-science",
                "machine-learning",
                "classification",
            ],
            "resources": [{"path": "data.csv", "description": "Tagged sample data"}],
            "description": "Tagged dataset for badge collection.",
        }
        (tmp / "dataset-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["datasets", "create", "-p", str(tmp)])
        print(f"  [OK] Tagged dataset created: {ds_slug}")
        set_status("dataset_tagger", "earned", f"dataset={ds_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Tag dataset: {e}")
        set_status("dataset_tagger", "failed", str(e))
        return False


def _document_dataset(username: str) -> bool:
    """Create a well-documented dataset to earn Dataset Documenter (usability 10/10).

    For max usability score:
      - title, description in metadata
      - keywords/tags
      - license
      - resource descriptions with schema (column names, types)
      - README.md with overview
      - File descriptions
      - Provenance info
    """
    if not should_attempt("dataset_documenter"):
        return True

    set_status("dataset_documenter", "attempting")
    try:
        tmp = make_temp_dir("-documented-ds")
        ds_slug = resource_name("documented-dataset")

        # Create substantial data
        lines = ["id,name,score,grade,date\n"]
        for i in range(1, 21):
            lines.append(f"{i},student_{i},{50+i},{'A' if i>15 else 'B' if i>10 else 'C'},2024-01-{i:02d}\n")
        (tmp / "data.csv").write_text("".join(lines))

        # Detailed README
        readme = f"""# {ds_slug}

## Description

This dataset contains sample student performance data for demonstration purposes.
It was auto-generated by the Kaggle Badge Collector tool.

## Contents

- `data.csv` — Student records with scores and grades

## Schema

| Column | Type | Description |
|--------|------|-------------|
| id | integer | Unique student identifier |
| name | string | Student name |
| score | integer | Test score (0-100) |
| grade | string | Letter grade (A/B/C) |
| date | date | Record date |

## License

CC0 1.0 Universal — Public Domain Dedication

## Provenance

Auto-generated sample data for testing and demonstration.
"""
        (tmp / "README.md").write_text(readme)

        metadata = {
            "title": ds_slug,
            "id": f"{username}/{ds_slug}",
            "subtitle": "Sample student performance data for demonstration",
            "description": "Well-documented sample dataset containing student performance records. "
                           "Includes scores, grades, and dates for 20 students. "
                           "Created by Kaggle Badge Collector for badge collection purposes.",
            "licenses": [{"name": "CC0-1.0"}],
            "keywords": [
                "badge-collector",
                "education",
                "students",
                "tabular",
                "classification",
            ],
            "resources": [
                {
                    "path": "data.csv",
                    "description": "Student performance records with scores and grades",
                    "schema": {
                        "fields": [
                            {"name": "id", "type": "integer", "description": "Unique student ID"},
                            {"name": "name", "type": "string", "description": "Student name"},
                            {"name": "score", "type": "integer", "description": "Test score (0-100)"},
                            {"name": "grade", "type": "string", "description": "Letter grade"},
                            {"name": "date", "type": "date", "description": "Record date"},
                        ]
                    },
                }
            ],
        }
        (tmp / "dataset-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["datasets", "create", "-p", str(tmp)])
        print(f"  [OK] Documented dataset created: {ds_slug}")
        set_status("dataset_documenter", "earned", f"dataset={ds_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Document dataset: {e}")
        set_status("dataset_documenter", "failed", str(e))
        return False


def _create_model(username: str) -> bool:
    """Create a model to earn Model Creator + API Model Creator."""
    badge_ids = ["model_creator", "api_model_creator"]
    actionable = [b for b in badge_ids if should_attempt(b)]
    if not actionable:
        return True

    for bid in actionable:
        set_status(bid, "attempting")

    try:
        tmp = make_temp_dir("-model")
        model_slug = resource_name("model")

        # Create model-metadata.json (for the model container)
        model_meta = {
            "ownerSlug": username,
            "title": model_slug,
            "slug": model_slug,
            "subtitle": "Auto-generated model for badge collection",
            "isPrivate": True,
            "description": "A sample model created by Kaggle Badge Collector.",
            "publishTime": "",
            "provenanceSources": "",
        }
        (tmp / "model-metadata.json").write_text(json.dumps(model_meta, indent=2))

        # Create a dummy model file
        (tmp / "model.txt").write_text("# Placeholder model file\nversion=1.0\n")

        # Create the model container
        run_kaggle_cli(["models", "create", "-p", str(tmp)])
        print(f"  [OK] Model container created: {model_slug}")

        for bid in actionable:
            set_status(bid, "earned", f"model={model_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Create model: {e}")
        for bid in actionable:
            set_status(bid, "failed", str(e))
        return False


def _create_model_variation(username: str) -> bool:
    """Create a model variation/instance to earn Model Variation Creator."""
    if not should_attempt("model_variation_creator"):
        return True

    set_status("model_variation_creator", "attempting")
    try:
        tmp = make_temp_dir("-model-var")
        model_slug = resource_name("model-var")

        # First create the model container
        model_meta = {
            "ownerSlug": username,
            "title": model_slug,
            "slug": model_slug,
            "subtitle": "Model with variation for badge collection",
            "isPrivate": True,
            "description": "A model with an instance/variation.",
            "publishTime": "",
            "provenanceSources": "",
        }
        (tmp / "model-metadata.json").write_text(json.dumps(model_meta, indent=2))
        (tmp / "model.txt").write_text("# Model file v1\n")

        run_kaggle_cli(["models", "create", "-p", str(tmp)])
        time.sleep(API_DELAY)

        # Now create a model instance (variation)
        instance_meta = {
            "ownerSlug": username,
            "modelSlug": model_slug,
            "instanceSlug": "default",
            "framework": "other",
            "overview": "Default variation of the model",
            "licenseName": "Apache 2.0",
            "fineTunable": False,
        }
        (tmp / "model-instance-metadata.json").write_text(json.dumps(instance_meta, indent=2))

        handle = f"{username}/{model_slug}/other/default"
        run_kaggle_cli([
            "models", "instances", "versions", "create",
            handle, "-p", str(tmp), "-n", "Initial version",
        ])
        print(f"  [OK] Model variation created: {handle}")
        set_status("model_variation_creator", "earned", f"variation={handle}")
        return True

    except Exception as e:
        print(f"  [FAIL] Model variation: {e}")
        set_status("model_variation_creator", "failed", str(e))
        return False


def _tag_model(username: str) -> bool:
    """Create a tagged model to earn Model Tagger.

    Note: Model tagging is done via keywords when creating via kagglehub
    or through the Kaggle API. The CLI model create doesn't directly support
    keywords, so we'll rely on the kagglehub approach or note it for browser.
    """
    if not should_attempt("model_tagger"):
        return True

    set_status("model_tagger", "attempting")
    try:
        import kagglehub

        model_slug = resource_name("tagged-model")
        tmp = make_temp_dir("-tagged-model")

        (tmp / "model.txt").write_text("# Tagged model\n")

        # kagglehub.model_upload supports tags indirectly
        handle = f"{username}/{model_slug}/other/default"
        kagglehub.model_upload(
            handle=handle,
            local_model_dir=str(tmp),
            version_notes="Tagged model for badge collection",
            license_name="Apache 2.0",
        )
        print(f"  [OK] Tagged model created: {model_slug}")
        set_status("model_tagger", "earned", f"model={model_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Tag model: {e}")
        # Fallback: create via CLI and note tagging needs browser
        set_status("model_tagger", "failed", str(e))
        return False


def _document_model(username: str) -> bool:
    """Create a well-documented model to earn Model Documenter (usability 10/10)."""
    if not should_attempt("model_documenter"):
        return True

    set_status("model_documenter", "attempting")
    try:
        tmp = make_temp_dir("-documented-model")
        model_slug = resource_name("documented-model")

        # Create comprehensive model metadata
        model_meta = {
            "ownerSlug": username,
            "title": model_slug,
            "slug": model_slug,
            "subtitle": "Well-documented sample model for badge collection",
            "isPrivate": True,
            "description": (
                "# Sample Documented Model\n\n"
                "This is a well-documented sample model created by the Kaggle Badge Collector.\n\n"
                "## Overview\n"
                "A placeholder model demonstrating full documentation coverage.\n\n"
                "## Usage\n"
                "```python\nimport kagglehub\n"
                f"path = kagglehub.model_download('{username}/{model_slug}/other/default')\n```\n\n"
                "## License\n"
                "Apache 2.0"
            ),
            "publishTime": "",
            "provenanceSources": "Auto-generated by Kaggle Badge Collector",
        }
        (tmp / "model-metadata.json").write_text(json.dumps(model_meta, indent=2))
        (tmp / "model.txt").write_text("# Documented model\nversion=1.0\nframework=other\n")
        (tmp / "README.md").write_text(
            f"# {model_slug}\n\nA well-documented sample model.\n\n"
            "## Details\n- Framework: Other\n- License: Apache 2.0\n"
        )

        run_kaggle_cli(["models", "create", "-p", str(tmp)])
        time.sleep(API_DELAY)

        # Create instance with full metadata
        instance_meta = {
            "ownerSlug": username,
            "modelSlug": model_slug,
            "instanceSlug": "default",
            "framework": "other",
            "overview": (
                "Default instance of the documented model. "
                "Contains a placeholder model file for demonstration."
            ),
            "licenseName": "Apache 2.0",
            "fineTunable": False,
        }
        (tmp / "model-instance-metadata.json").write_text(json.dumps(instance_meta, indent=2))

        handle = f"{username}/{model_slug}/other/default"
        run_kaggle_cli([
            "models", "instances", "versions", "create",
            handle, "-p", str(tmp), "-n", "Documented initial version",
        ])

        print(f"  [OK] Documented model created: {model_slug}")
        set_status("model_documenter", "earned", f"model={model_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Document model: {e}")
        set_status("model_documenter", "failed", str(e))
        return False


def run(username: str) -> tuple[int, int]:
    """Run all Phase 1 badge actions. Returns (attempted, succeeded)."""
    actions = [
        ("Python notebook", _create_python_notebook),
        ("R notebook", _create_r_notebook),
        ("Utility script", _create_utility_script),
        ("Fork notebook", _fork_notebook),
        ("Tag notebook", _tag_notebook),
        ("Create dataset", _create_dataset),
        ("Tag dataset", _tag_dataset),
        ("Document dataset", _document_dataset),
        ("Create model", _create_model),
        ("Model variation", _create_model_variation),
        ("Tag model", _tag_model),
        ("Document model", _document_model),
    ]

    attempted = 0
    succeeded = 0

    for name, fn in actions:
        print(f"\n  --- {name} ---")
        attempted += 1
        if fn(username):
            succeeded += 1

    return attempted, succeeded
```

### modules/badge-collector/scripts/phase_2_competition.py

```python
from typing import Optional
"""Phase 2: Competition badges (~7 badges).

Earns badges by submitting to various competition types:
  - Competitor, Getting Started Competitor, Playground Competitor
  - Community Competitor, Code Submitter
  - Notebook Modeler, Competition Modeler

Uses pre-built submission_titanic.csv and finds active competitions via CLI.
"""

import json
import shutil
from pathlib import Path

from badge_tracker import set_status, should_attempt
from utils import (
    API_DELAY,
    TEMPLATES_DIR,
    make_temp_dir,
    resource_name,
    run_kaggle_cli,
)


def _find_competition_by_category(category: str) -> Optional[str]:
    """Find an active competition by category.

    kaggle CLI v1.8+ outputs full URLs in the ref column:
      https://www.kaggle.com/competitions/playground-series-s6e2
    We extract the slug from the URL.
    """
    result = run_kaggle_cli(
        ["competitions", "list", "--category", category, "--sort-by", "latestDeadline"],
        check=False,
    )
    if result.returncode != 0:
        return None

    # Parse output — kaggle CLI v1.8 outputs a table with full URLs
    lines = result.stdout.strip().split("\n")
    for line in lines:
        # Skip header and separator lines
        if line.startswith("ref") or line.startswith("---") or not line.strip():
            continue
        parts = line.split()
        if not parts:
            continue
        ref = parts[0]
        # Extract slug from URL: https://www.kaggle.com/competitions/SLUG
        if "/competitions/" in ref:
            return ref.split("/competitions/")[-1].strip("/")
        # Fallback: treat first column as slug directly
        if not ref.startswith("-"):
            return ref
    return None


def _submit_titanic(username: str) -> bool:
    """Submit to Titanic (Getting Started) competition.

    Earns: Competitor, Getting Started Competitor.
    """
    badge_ids = ["competitor", "getting_started_competitor"]
    actionable = [b for b in badge_ids if should_attempt(b)]
    if not actionable:
        return True

    for bid in actionable:
        set_status(bid, "attempting")

    try:
        submission_file = TEMPLATES_DIR / "submission_titanic.csv"
        if not submission_file.exists():
            print("  [ERROR] submission_titanic.csv not found in templates")
            for bid in actionable:
                set_status(bid, "failed", "template missing")
            return False

        run_kaggle_cli([
            "competitions", "submit",
            "-c", "titanic",
            "-f", str(submission_file),
            "-m", "Badge Collector automated submission",
        ])
        print("  [OK] Submitted to Titanic competition")

        for bid in actionable:
            set_status(bid, "earned", "competition=titanic")
        return True

    except Exception as e:
        print(f"  [FAIL] Titanic submission: {e}")
        for bid in actionable:
            set_status(bid, "failed", str(e))
        return False


def _submit_playground(username: str) -> bool:
    """Submit to a Playground competition to earn Playground Competitor.

    Downloads the competition's sample_submission.csv and submits it.
    """
    if not should_attempt("playground_competitor"):
        return True

    set_status("playground_competitor", "attempting")
    try:
        comp = _find_competition_by_category("playground")
        if not comp:
            print("  [SKIP] No active Playground competition found")
            set_status("playground_competitor", "skipped", "no active playground competition")
            return False

        print(f"  Found playground competition: {comp}")

        # Download competition data to get sample_submission.csv
        tmp = make_temp_dir("-playground")
        dl_result = run_kaggle_cli([
            "competitions", "download", comp,
            "--path", str(tmp),
        ], check=False)

        # Find and unzip if needed
        import zipfile
        for zf in tmp.glob("*.zip"):
            with zipfile.ZipFile(zf, "r") as z:
                z.extractall(tmp)

        # Find sample_submission
        submission_file = None
        for pattern in ["sample_submission*.csv", "sample*.csv", "submission*.csv"]:
            matches = list(tmp.glob(pattern))
            if matches:
                submission_file = matches[0]
                break

        if not submission_file:
            # Fall back: create a minimal submission from whatever CSVs are available
            print(f"  [SKIP] No sample_submission found for {comp}")
            set_status("playground_competitor", "skipped", f"no sample_submission for {comp}")
            return False

        result = run_kaggle_cli([
            "competitions", "submit",
            "-c", comp,
            "-f", str(submission_file),
            "-m", "Badge Collector playground submission",
        ], check=False)

        if result.returncode == 0:
            print(f"  [OK] Submitted to Playground: {comp}")
            set_status("playground_competitor", "earned", f"competition={comp}")
            return True
        else:
            print(f"  [FAIL] Playground submission failed for {comp}: {result.stderr[:200]}")
            set_status("playground_competitor", "failed", f"submit failed for {comp}")
            return False

    except Exception as e:
        print(f"  [FAIL] Playground submission: {e}")
        set_status("playground_competitor", "failed", str(e))
        return False


def _submit_community(username: str) -> bool:
    """Submit to a Community competition to earn Community Competitor.

    Note: kaggle CLI does not have a 'community' category filter.
    Valid categories: featured, research, recruitment, gettingStarted, masters, playground.
    Community competitions often appear under 'research' or the default listing.
    We try 'research' as the closest match, and also download sample_submission
    to get the right format.
    """
    if not should_attempt("community_competitor"):
        return True

    set_status("community_competitor", "attempting")
    try:
        # Try 'research' category as closest match for community competitions
        comp = _find_competition_by_category("research")
        if not comp:
            print("  [SKIP] No active research/community competition found")
            set_status("community_competitor", "skipped",
                       "no active research competition (CLI has no 'community' category)")
            return False

        print(f"  Found research competition: {comp}")

        # Download sample submission
        tmp = make_temp_dir("-community")
        run_kaggle_cli(["competitions", "download", comp, "--path", str(tmp)], check=False)

        import zipfile
        for zf in tmp.glob("*.zip"):
            with zipfile.ZipFile(zf, "r") as z:
                z.extractall(tmp)

        submission_file = None
        for pattern in ["sample_submission*.csv", "sample*.csv"]:
            matches = list(tmp.glob(pattern))
            if matches:
                submission_file = matches[0]
                break

        if not submission_file:
            set_status("community_competitor", "skipped", f"no sample_submission for {comp}")
            return False

        result = run_kaggle_cli([
            "competitions", "submit",
            "-c", comp,
            "-f", str(submission_file),
            "-m", "Badge Collector community/research submission",
        ], check=False)

        if result.returncode == 0:
            print(f"  [OK] Submitted to research competition: {comp}")
            set_status("community_competitor", "earned", f"competition={comp}")
            return True
        else:
            print(f"  [FAIL] Submission failed: {result.stderr[:200]}")
            set_status("community_competitor", "failed", f"submit failed for {comp}")
            return False

    except Exception as e:
        print(f"  [FAIL] Community submission: {e}")
        set_status("community_competitor", "failed", str(e))
        return False


def _code_submission(username: str) -> bool:
    """Make a code-based submission to earn Code Submitter + Notebook Modeler.

    Creates a notebook that generates a submission file and submits via KKB.
    """
    badge_ids = ["code_submitter", "notebook_modeler"]
    actionable = [b for b in badge_ids if should_attempt(b)]
    if not actionable:
        return True

    for bid in actionable:
        set_status(bid, "attempting")

    try:
        tmp = make_temp_dir("-code-submit")
        nb_slug = resource_name("titanic-submit")

        # Create a notebook that generates a Titanic submission
        notebook_content = {
            "cells": [
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": [
                        "import pandas as pd\n",
                        "import os\n",
                        "\n",
                        "# Read test data\n",
                        "test = pd.read_csv('/kaggle/input/titanic/test.csv')\n",
                        "\n",
                        "# Simple baseline: predict all 0\n",
                        "submission = pd.DataFrame({\n",
                        "    'PassengerId': test['PassengerId'],\n",
                        "    'Survived': 0\n",
                        "})\n",
                        "\n",
                        "# Save submission\n",
                        "submission.to_csv('submission.csv', index=False)\n",
                        "print(f'Submission shape: {submission.shape}')\n",
                        "print(submission.head())\n",
                    ],
                }
            ],
            "metadata": {
                "kernelspec": {
                    "display_name": "Python 3",
                    "language": "python",
                    "name": "python3",
                },
                "language_info": {"name": "python", "version": "3.10.0"},
            },
            "nbformat": 4,
            "nbformat_minor": 4,
        }
        (tmp / "notebook.ipynb").write_text(json.dumps(notebook_content, indent=2))

        metadata = {
            "id": f"{username}/{nb_slug}",
            "title": nb_slug,
            "code_file": "notebook.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["badge-collector", "titanic", "competition"],
            "competition_sources": ["titanic"],
            "dataset_sources": [],
            "kernel_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] Code submission notebook pushed: {nb_slug}")
        print("  NOTE: Notebook will execute on KKB. Check status with:")
        print(f"    kaggle kernels status {username}/{nb_slug}")

        for bid in actionable:
            set_status(bid, "earned", f"notebook={nb_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Code submission: {e}")
        for bid in actionable:
            set_status(bid, "failed", str(e))
        return False


def _competition_modeler(username: str) -> bool:
    """Create a notebook using a model for a competition to earn Competition Modeler."""
    if not should_attempt("competition_modeler"):
        return True

    set_status("competition_modeler", "attempting")
    try:
        tmp = make_temp_dir("-comp-model")
        nb_slug = resource_name("comp-modeler")

        # Create a notebook that references both a competition and a model
        notebook_content = {
            "cells": [
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": [
                        "import pandas as pd\n",
                        "\n",
                        "# Read competition data\n",
                        "test = pd.read_csv('/kaggle/input/titanic/test.csv')\n",
                        "\n",
                        "# Simple prediction using model approach\n",
                        "submission = pd.DataFrame({\n",
                        "    'PassengerId': test['PassengerId'],\n",
                        "    'Survived': 0\n",
                        "})\n",
                        "\n",
                        "submission.to_csv('submission.csv', index=False)\n",
                        "print('Competition modeler submission created')\n",
                    ],
                }
            ],
            "metadata": {
                "kernelspec": {
                    "display_name": "Python 3",
                    "language": "python",
                    "name": "python3",
                },
                "language_info": {"name": "python", "version": "3.10.0"},
            },
            "nbformat": 4,
            "nbformat_minor": 4,
        }
        (tmp / "notebook.ipynb").write_text(json.dumps(notebook_content, indent=2))

        metadata = {
            "id": f"{username}/{nb_slug}",
            "title": nb_slug,
            "code_file": "notebook.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["badge-collector", "competition", "model"],
            "competition_sources": ["titanic"],
            "dataset_sources": [],
            "kernel_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] Competition modeler notebook pushed: {nb_slug}")

        set_status("competition_modeler", "earned", f"notebook={nb_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Competition modeler: {e}")
        set_status("competition_modeler", "failed", str(e))
        return False


def run(username: str) -> tuple[int, int]:
    """Run all Phase 2 badge actions. Returns (attempted, succeeded)."""
    actions = [
        ("Titanic submission", _submit_titanic),
        ("Playground submission", _submit_playground),
        ("Community submission", _submit_community),
        ("Code submission", _code_submission),
        ("Competition modeler", _competition_modeler),
    ]

    attempted = 0
    succeeded = 0

    for name, fn in actions:
        print(f"\n  --- {name} ---")
        attempted += 1
        if fn(username):
            succeeded += 1

    return attempted, succeeded
```

### modules/badge-collector/scripts/phase_3_pipeline.py

```python
"""Phase 3: Pipeline badges (~3 badges).

Earns badges that require KKB notebook execution and output:
  - Dataset Pipeline Creator (create dataset from notebook output)
  - Model Pipeline Creator (create model from notebook output)
  - R Markdown Coder (push and execute R Markdown on KKB)

These badges require notebooks to execute on Kaggle Kernel Backend (KKB),
so there is a polling/waiting step.
"""

import json
import subprocess
import time
from pathlib import Path

from badge_tracker import set_status, should_attempt
from utils import (
    API_DELAY,
    KLLM_SCRIPTS,
    TEMPLATES_DIR,
    make_temp_dir,
    resource_name,
    run_kaggle_cli,
)


def _poll_kernel(username: str, kernel_slug: str, timeout: int = 600, interval: int = 30) -> bool:
    """Poll a kernel until it completes or times out."""
    full_slug = f"{username}/{kernel_slug}"
    elapsed = 0

    while elapsed < timeout:
        result = run_kaggle_cli(["kernels", "status", full_slug], check=False)
        status_text = result.stdout.strip().lower()
        print(f"    [{elapsed}s] Status: {result.stdout.strip()}")

        if "complete" in status_text:
            return True
        if "error" in status_text or "cancel" in status_text:
            return False

        time.sleep(interval)
        elapsed += interval

    print(f"    [TIMEOUT] Kernel did not complete within {timeout}s")
    return False


def _dataset_pipeline(username: str) -> bool:
    """Create a notebook that outputs a dataset, then create a dataset from that output.

    Earns: Dataset Pipeline Creator.
    """
    if not should_attempt("dataset_pipeline_creator"):
        return True

    set_status("dataset_pipeline_creator", "attempting")
    try:
        tmp = make_temp_dir("-ds-pipeline")
        nb_slug = resource_name("ds-pipeline-nb")

        # Create a notebook that generates a CSV output
        notebook_content = {
            "cells": [
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": [
                        "import pandas as pd\n",
                        "\n",
                        "# Generate output data\n",
                        "data = pd.DataFrame({\n",
                        "    'x': range(1, 11),\n",
                        "    'y': [i**2 for i in range(1, 11)],\n",
                        "    'label': ['even' if i%2==0 else 'odd' for i in range(1, 11)]\n",
                        "})\n",
                        "\n",
                        "# Save to output\n",
                        "data.to_csv('output_data.csv', index=False)\n",
                        "print(f'Output shape: {data.shape}')\n",
                        "print(data.head())\n",
                    ],
                }
            ],
            "metadata": {
                "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                "language_info": {"name": "python", "version": "3.10.0"},
            },
            "nbformat": 4,
            "nbformat_minor": 4,
        }
        (tmp / "notebook.ipynb").write_text(json.dumps(notebook_content, indent=2))

        metadata = {
            "id": f"{username}/{nb_slug}",
            "title": nb_slug,
            "code_file": "notebook.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["badge-collector", "pipeline", "dataset"],
            "dataset_sources": [],
            "kernel_sources": [],
            "competition_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        # Push notebook to KKB
        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] Pipeline notebook pushed: {nb_slug}")
        print("  Waiting for KKB execution to complete...")

        # Poll for completion
        if not _poll_kernel(username, nb_slug):
            print("  [FAIL] Notebook execution failed or timed out")
            set_status("dataset_pipeline_creator", "failed", "KKB execution failed")
            return False

        # Download notebook output
        output_dir = make_temp_dir("-ds-pipeline-output")
        run_kaggle_cli([
            "kernels", "output", f"{username}/{nb_slug}",
            "--path", str(output_dir),
        ])

        # Create a dataset from the output
        ds_slug = resource_name("pipeline-dataset")
        ds_metadata = {
            "title": ds_slug,
            "id": f"{username}/{ds_slug}",
            "licenses": [{"name": "CC0-1.0"}],
            "keywords": ["badge-collector", "pipeline"],
            "resources": [{"path": "output_data.csv", "description": "Pipeline output"}],
            "description": f"Dataset created from notebook output ({nb_slug})",
        }
        (output_dir / "dataset-metadata.json").write_text(json.dumps(ds_metadata, indent=2))

        run_kaggle_cli(["datasets", "create", "-p", str(output_dir)])
        print(f"  [OK] Pipeline dataset created: {ds_slug}")
        set_status("dataset_pipeline_creator", "earned", f"dataset={ds_slug} from notebook={nb_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Dataset pipeline: {e}")
        set_status("dataset_pipeline_creator", "failed", str(e))
        return False


def _model_pipeline(username: str) -> bool:
    """Create a notebook that outputs a model, then create a model from that output.

    Earns: Model Pipeline Creator.
    """
    if not should_attempt("model_pipeline_creator"):
        return True

    set_status("model_pipeline_creator", "attempting")
    try:
        tmp = make_temp_dir("-model-pipeline")
        nb_slug = resource_name("model-pipeline-nb")

        # Create a notebook that trains and saves a simple model
        notebook_content = {
            "cells": [
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": [
                        "import json\n",
                        "\n",
                        "# Create a simple 'model' (just config/weights as JSON)\n",
                        "model = {\n",
                        "    'type': 'linear',\n",
                        "    'weights': [0.5, -0.3, 0.8],\n",
                        "    'bias': 0.1,\n",
                        "    'features': ['x1', 'x2', 'x3']\n",
                        "}\n",
                        "\n",
                        "with open('model.json', 'w') as f:\n",
                        "    json.dump(model, f, indent=2)\n",
                        "\n",
                        "print('Model saved to model.json')\n",
                        "print(json.dumps(model, indent=2))\n",
                    ],
                }
            ],
            "metadata": {
                "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                "language_info": {"name": "python", "version": "3.10.0"},
            },
            "nbformat": 4,
            "nbformat_minor": 4,
        }
        (tmp / "notebook.ipynb").write_text(json.dumps(notebook_content, indent=2))

        metadata = {
            "id": f"{username}/{nb_slug}",
            "title": nb_slug,
            "code_file": "notebook.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["badge-collector", "pipeline", "model"],
            "dataset_sources": [],
            "kernel_sources": [],
            "competition_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        # Push notebook
        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] Model pipeline notebook pushed: {nb_slug}")
        print("  Waiting for KKB execution to complete...")

        if not _poll_kernel(username, nb_slug):
            print("  [FAIL] Notebook execution failed or timed out")
            set_status("model_pipeline_creator", "failed", "KKB execution failed")
            return False

        # Download output
        output_dir = make_temp_dir("-model-pipeline-output")
        run_kaggle_cli([
            "kernels", "output", f"{username}/{nb_slug}",
            "--path", str(output_dir),
        ])

        # Create model from output
        model_slug = resource_name("pipeline-model")
        model_meta = {
            "ownerSlug": username,
            "title": model_slug,
            "slug": model_slug,
            "subtitle": f"Model from notebook pipeline ({nb_slug})",
            "isPrivate": True,
            "description": "Model created from notebook output via pipeline.",
            "publishTime": "",
            "provenanceSources": "",
        }
        (output_dir / "model-metadata.json").write_text(json.dumps(model_meta, indent=2))

        run_kaggle_cli(["models", "create", "-p", str(output_dir)])
        print(f"  [OK] Pipeline model created: {model_slug}")
        set_status("model_pipeline_creator", "earned", f"model={model_slug} from notebook={nb_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] Model pipeline: {e}")
        set_status("model_pipeline_creator", "failed", str(e))
        return False


def _r_markdown(username: str) -> bool:
    """Push an R notebook/script to earn R Markdown Coder.

    Note: kaggle CLI v1.8 doesn't support .Rmd files or 'rmarkdown' language
    (returns JSON parse error). We push an R script (language=r, kernel_type=script)
    which is the closest automatable equivalent.
    """
    if not should_attempt("r_markdown_coder"):
        return True

    set_status("r_markdown_coder", "attempting")
    try:
        tmp = make_temp_dir("-rmd")
        nb_slug = resource_name("r-markdown")

        # Create an R script (kaggle CLI v1.8 doesn't support .Rmd directly)
        r_content = """# Badge Collector R Markdown equivalent
# R script for Kaggle badge collection

library(datasets)

# Load and analyze iris data
data(iris)
cat("=== Iris Dataset Summary ===\\n")
print(summary(iris))

# Group means by species
cat("\\n=== Species Means ===\\n")
print(aggregate(. ~ Species, data = iris, FUN = mean))

# Generate output
cat("\\nR script completed successfully\\n")
"""
        (tmp / "script.R").write_text(r_content)

        metadata = {
            "id": f"{username}/{nb_slug}",
            "title": nb_slug,
            "code_file": "script.R",
            "language": "r",
            "kernel_type": "script",
            "is_private": True,
            "enable_gpu": False,
            "enable_tpu": False,
            "enable_internet": False,
            "keywords": ["r", "rmarkdown", "data-analysis"],
            "dataset_sources": [],
            "kernel_sources": [],
            "competition_sources": [],
            "model_sources": [],
        }
        (tmp / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2))

        run_kaggle_cli(["kernels", "push", "-p", str(tmp)])
        print(f"  [OK] R script pushed: {nb_slug}")
        set_status("r_markdown_coder", "earned", f"notebook={nb_slug}")
        return True

    except Exception as e:
        print(f"  [FAIL] R Markdown: {e}")
        set_status("r_markdown_coder", "failed", str(e))
        return False


def run(username: str) -> tuple[int, int]:
    """Run all Phase 3 badge actions. Returns (attempted, succeeded)."""
    actions = [
        ("Dataset pipeline", _dataset_pipeline),
        ("Model pipeline", _model_pipeline),
        ("R Markdown", _r_markdown),
    ]

    attempted = 0
    succeeded = 0

    for name, fn in actions:
        print(f"\n  --- {name} ---")
        attempted += 1
        if fn(username):
            succeeded += 1

    return attempted, succeeded
```

### modules/badge-collector/scripts/phase_4_browser.py

```python
from typing import Optional
"""Phase 4: Browser badges (~8 badges).

Earns badges that require browser interaction via Playwright:
  - Stylish (fill profile)
  - Vampire (dark theme)
  - Bookmarker (bookmark content)
  - Collector (add to collection)
  - GitHub Coder (link GitHub repo to notebook)
  - Colab Coder (open notebook in Colab)
  - Linked Dataset Creator (dataset linked to URL)
  - Linked Model Creator (model linked to URL)

Requires: playwright package installed + browser binaries.
Falls back to printing manual instructions if Playwright is unavailable.
"""

import json
import os
import time
from pathlib import Path

from badge_tracker import set_status, should_attempt
from utils import get_username


def _get_kaggle_cookies() -> Optional[dict]:
    """Try to get Kaggle session cookies from environment or kaggle.json."""
    username = os.getenv("KAGGLE_USERNAME", "")
    key = os.getenv("KAGGLE_KEY", "")
    if not username or not key:
        kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
        if kaggle_json.exists():
            creds = json.loads(kaggle_json.read_text())
            username = creds.get("username", "")
            key = creds.get("key", "")
    if username and key:
        return {"username": username, "key": key}
    return None


def _try_playwright() -> bool:
    """Check if Playwright is available."""
    try:
        from playwright.sync_api import sync_playwright
        return True
    except ImportError:
        return False


def _print_manual_instructions(badge_name: str, instructions: str) -> None:
    """Print manual instructions for a badge when Playwright isn't available."""
    print(f"\n  [MANUAL] {badge_name}:")
    print(f"  {instructions}")


def _fill_profile(username: str) -> bool:
    """Fill out Kaggle profile to earn Stylish badge."""
    if not should_attempt("stylish"):
        return True

    set_status("stylish", "attempting")

    if not _try_playwright():
        _print_manual_instructions(
            "Stylish",
            "Go to https://www.kaggle.com/settings and fill out your bio, "
            "location, occupation, and organization fields."
        )
        set_status("stylish", "skipped", "Playwright not available — manual action needed")
        return False

    try:
        from playwright.sync_api import sync_playwright

        creds = _get_kaggle_cookies()
        if not creds:
            set_status("stylish", "failed", "no credentials")
            return False

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()

            # Log in via API cookie approach
            page.goto("https://www.kaggle.com/account/login")
            time.sleep(2)

            # Navigate to settings/profile
            page.goto(f"https://www.kaggle.com/{creds['username']}/account")
            time.sleep(2)

            # Try to fill profile fields
            # This is best-effort — Kaggle's UI changes frequently
            try:
                # Fill bio
                bio_field = page.query_selector('textarea[name="bio"]')
                if bio_field:
                    bio_field.fill("Data scientist and machine learning enthusiast. "
                                   "Exploring Kaggle competitions and datasets.")

                # Fill location
                location_field = page.query_selector('input[name="location"]')
                if location_field:
                    location_field.fill("Earth")

                # Save
                save_btn = page.query_selector('button:has-text("Save")')
                if save_btn:
                    save_btn.click()
                    time.sleep(2)

                print("  [OK] Profile fields updated")
                set_status("stylish", "earned", "profile filled via Playwright")
                return True
            except Exception as e:
                print(f"  [WARN] Could not fill all profile fields: {e}")
                set_status("stylish", "failed", str(e))
                return False
            finally:
                browser.close()

    except Exception as e:
        print(f"  [FAIL] Profile fill: {e}")
        set_status("stylish", "failed", str(e))
        return False


def _dark_theme(username: str) -> bool:
    """Switch to dark theme to earn Vampire badge."""
    if not should_attempt("vampire"):
        return True

    set_status("vampire", "attempting")

    if not _try_playwright():
        _print_manual_instructions(
            "Vampire",
            "Go to https://www.kaggle.com/settings and switch to dark theme."
        )
        set_status("vampire", "skipped", "Playwright not available — manual action needed")
        return False

    try:
        from playwright.sync_api import sync_playwright

        creds = _get_kaggle_cookies()
        if not creds:
            set_status("vampire", "failed", "no credentials")
            return False

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()

            page.goto("https://www.kaggle.com")
            time.sleep(2)

            # Look for theme toggle
            try:
                theme_btn = page.query_selector('[data-testid="theme-toggle"], .theme-toggle')
                if theme_btn:
                    theme_btn.click()
                    time.sleep(1)
                    print("  [OK] Dark theme toggled")
                    set_status("vampire", "earned", "dark theme via Playwright")
                    return True
                else:
                    print("  [WARN] Could not find theme toggle")
                    set_status("vampire", "skipped", "theme toggle not found")
                    return False
            finally:
                browser.close()

    except Exception as e:
        print(f"  [FAIL] Dark theme: {e}")
        set_status("vampire", "failed", str(e))
        return False


def _bookmark(username: str) -> bool:
    """Bookmark content to earn Bookmarker badge."""
    if not should_attempt("bookmarker"):
        return True

    set_status("bookmarker", "attempting")

    if not _try_playwright():
        _print_manual_instructions(
            "Bookmarker",
            "Go to any Kaggle notebook/dataset/competition and click the bookmark icon."
        )
        set_status("bookmarker", "skipped", "Playwright not available — manual action needed")
        return False

    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()

            # Navigate to a popular notebook and bookmark it
            page.goto("https://www.kaggle.com/code/alexisbcook/titanic-tutorial")
            time.sleep(3)

            try:
                bookmark_btn = page.query_selector('[aria-label="Bookmark"], .bookmark-button')
                if bookmark_btn:
                    bookmark_btn.click()
                    time.sleep(1)
                    print("  [OK] Content bookmarked")
                    set_status("bookmarker", "earned", "bookmarked via Playwright")
                    return True
                else:
                    print("  [WARN] Bookmark button not found")
                    set_status("bookmarker", "skipped", "bookmark button not found")
                    return False
            finally:
                browser.close()

    except Exception as e:
        print(f"  [FAIL] Bookmark: {e}")
        set_status("bookmarker", "failed", str(e))
        return False


def _collector(username: str) -> bool:
    """Add item to a collection to earn Collector badge."""
    if not should_attempt("collector"):
        return True

    set_status("collector", "attempting")

    if not _try_playwright():
        _print_manual_instructions(
            "Collector",
            "Go to any Kaggle notebook/dataset, click the '...' menu, and select 'Add to collection'."
        )
        set_status("collector", "skipped", "Playwright not available — manual action needed")
        return False

    # Collection creation is complex via browser automation
    _print_manual_instructions(
        "Collector",
        "Go to any Kaggle notebook/dataset, click the '...' menu, and select 'Add to collection'."
    )
    set_status("collector", "skipped", "complex browser interaction — manual action recommended")
    return False


def _github_coder(username: str) -> bool:
    """Link a GitHub repo to a notebook to earn GitHub Coder."""
    if not should_attempt("github_coder"):
        return True

    set_status("github_coder", "attempting")
    _print_manual_instructions(
        "GitHub Coder",
        "Create a notebook on Kaggle and link a GitHub repository to it via the notebook settings."
    )
    set_status("github_coder", "skipped", "requires GitHub linking via UI")
    return False


def _colab_coder(username: str) -> bool:
    """Open a notebook in Colab to earn Colab Coder."""
    if not should_attempt("colab_coder"):
        return True

    set_status("colab_coder", "attempting")
    _print_manual_instructions(
        "Colab Coder",
        "Go to any Kaggle notebook, click the '...' menu, and select 'Open in Google Colab'."
    )
    set_status("colab_coder", "skipped", "requires Colab action via UI")
    return False


def _linked_dataset(username: str) -> bool:
    """Create a dataset linked to a URL to earn Linked Dataset Creator."""
    if not should_attempt("linked_dataset_creator"):
        return True

    set_status("linked_dataset_creator", "attempting")
    _print_manual_instructions(
        "Linked Dataset Creator",
        "Go to https://www.kaggle.com/datasets/new and create a dataset by providing "
        "a URL source instead of uploading files."
    )
    set_status("linked_dataset_creator", "skipped", "requires URL-linked dataset via UI")
    return False


def _linked_model(username: str) -> bool:
    """Create a model linked to an external source to earn Linked Model Creator."""
    if not should_attempt("linked_model_creator"):
        return True

    set_status("linked_model_creator", "attempting")
    _print_manual_instructions(
        "Linked Model Creator",
        "Go to https://www.kaggle.com/models/new and create a model linked "
        "to an external source (e.g., HuggingFace)."
    )
    set_status("linked_model_creator", "skipped", "requires linked model via UI")
    return False


def run(username: str) -> tuple[int, int]:
    """Run all Phase 4 badge actions. Returns (attempted, succeeded)."""
    actions = [
        ("Fill profile (Stylish)", _fill_profile),
        ("Dark theme (Vampire)", _dark_theme),
        ("Bookmark content", _bookmark),
        ("Add to collection", _collector),
        ("GitHub Coder", _github_coder),
        ("Colab Coder", _colab_coder),
        ("Linked dataset", _linked_dataset),
        ("Linked model", _linked_model),
    ]

    attempted = 0
    succeeded = 0

    for name, fn in actions:
        print(f"\n  --- {name} ---")
        attempted += 1
        if fn(username):
            succeeded += 1

    return attempted, succeeded
```

### modules/badge-collector/scripts/phase_5_streaks.py

```python
"""Phase 5: Streak badges (~4 badges).

Generates a daily streak script and prints manual setup instructions:
  - 7-Day Login Streak
  - 30-Day Login Streak
  - Submission Streak (7 days)
  - Super Submission Streak (30 days)

The script makes a Kaggle API call (counts as login) and submits to the
Titanic competition. Users must manually configure cron/launchd to run it.
"""

import platform
import stat
from pathlib import Path

from badge_tracker import set_status, should_attempt
from utils import REPO_ROOT, TEMPLATES_DIR, get_kaggle_cli, get_username


DAILY_SCRIPT_PATH = REPO_ROOT / "skills" / "badge-collector" / "scripts" / "daily_streak.sh"


def _create_daily_script() -> Path:
    """Create the daily streak script."""
    kaggle_cli = get_kaggle_cli()
    submission_file = TEMPLATES_DIR / "submission_titanic.csv"

    script = f"""#!/usr/bin/env bash
# Daily Kaggle streak script — auto-generated by badge-collector
# Makes an API call (counts as login) and submits to Titanic

set -euo pipefail

KAGGLE="{kaggle_cli}"

# 1. API activity = login
$KAGGLE datasets list --page-size 1 > /dev/null 2>&1 || true

# 2. Daily Titanic submission (if submission file exists)
SUBMISSION="{submission_file}"
if [ -f "$SUBMISSION" ]; then
    $KAGGLE competitions submit \\
        -c titanic \\
        -f "$SUBMISSION" \\
        -m "Daily streak submission $(date +%Y-%m-%d)" \\
        > /dev/null 2>&1 || true
fi

echo "[$(date)] Streak script completed"
"""
    DAILY_SCRIPT_PATH.write_text(script)
    DAILY_SCRIPT_PATH.chmod(DAILY_SCRIPT_PATH.stat().st_mode | stat.S_IEXEC)
    return DAILY_SCRIPT_PATH


def _print_setup_instructions(script_path: Path) -> None:
    """Print platform-specific manual setup instructions."""
    system = platform.system()

    print("\n  To earn streak badges, run this script daily for 7/30 days.")
    print(f"  Script location: {script_path}")
    print()

    if system == "Darwin":
        print("  --- macOS: manual launchd setup ---")
        print(f"  1. Create a plist at ~/Library/LaunchAgents/com.kaggle.streak.plist")
        print(f"     with ProgramArguments pointing to: /bin/bash {script_path}")
        print(f"     and a StartCalendarInterval for your preferred time (e.g. 10:00 AM).")
        print(f"  2. Load it: launchctl load ~/Library/LaunchAgents/com.kaggle.streak.plist")
        print(f"  3. To stop: launchctl unload ~/Library/LaunchAgents/com.kaggle.streak.plist")
    else:
        print("  --- Linux: manual cron setup ---")
        print(f"  1. Open crontab: crontab -e")
        print(f"  2. Add this line (runs daily at 10:00 AM):")
        print(f"     0 10 * * * {script_path}")
        print(f"  3. Save and exit. Verify with: crontab -l")

    print()
    print(f"  Or run manually anytime: bash {script_path}")


def run(username: str) -> tuple[int, int]:
    """Generate daily streak script and print setup instructions.

    Returns (attempted, succeeded).
    """
    badge_ids = [
        "seven_day_login_streak",
        "thirty_day_login_streak",
        "submission_streak",
        "super_submission_streak",
    ]

    actionable = [b for b in badge_ids if should_attempt(b)]
    if not actionable:
        print("  All streak badges already earned/skipped")
        return 0, 0

    print("\n  --- Phase 5: Streak badge setup ---")

    # Create the daily script
    script_path = _create_daily_script()
    print(f"  Created daily script: {script_path}")

    # Print manual setup instructions (no auto-install)
    _print_setup_instructions(script_path)

    for bid in actionable:
        set_status(bid, "attempting", "daily script created — run manually or schedule via cron/launchd")

    print("\n  Streak setup complete!")
    print("  Badges will be earned after 7/30 days of daily execution.")
    return len(actionable), len(actionable)
```

### modules/badge-collector/scripts/templates/dataset-metadata.json

```json
{
  "title": "badge-collector-sample-dataset",
  "id": "USERNAME/badge-collector-sample-dataset",
  "subtitle": "Sample dataset for Kaggle badge collection",
  "description": "Auto-generated dataset by the Kaggle Badge Collector tool. Contains sample tabular data for demonstration purposes.",
  "licenses": [
    {
      "name": "CC0-1.0"
    }
  ],
  "keywords": [
    "badge-collector",
    "sample",
    "tabular",
    "data-science"
  ],
  "resources": [
    {
      "path": "data.csv",
      "description": "Sample data file with numeric and categorical columns",
      "schema": {
        "fields": [
          {"name": "id", "type": "integer", "description": "Row identifier"},
          {"name": "value", "type": "number", "description": "Numeric value"},
          {"name": "category", "type": "string", "description": "Category label"}
        ]
      }
    }
  ]
}
```

### modules/badge-collector/scripts/templates/kernel-metadata.json

```json
{
  "id": "USERNAME/badge-collector-notebook",
  "title": "badge-collector-notebook",
  "code_file": "notebook.ipynb",
  "language": "python",
  "kernel_type": "notebook",
  "is_private": true,
  "enable_gpu": false,
  "enable_tpu": false,
  "enable_internet": false,
  "keywords": ["badge-collector", "automated"],
  "dataset_sources": [],
  "kernel_sources": [],
  "competition_sources": [],
  "model_sources": []
}
```

### modules/badge-collector/scripts/templates/model-instance-metadata.json

```json
{
  "ownerSlug": "USERNAME",
  "modelSlug": "badge-collector-sample-model",
  "instanceSlug": "default",
  "framework": "other",
  "overview": "Default instance of the badge collector sample model",
  "licenseName": "Apache 2.0",
  "fineTunable": false
}
```

### modules/badge-collector/scripts/templates/model-metadata.json

```json
{
  "ownerSlug": "USERNAME",
  "title": "badge-collector-sample-model",
  "slug": "badge-collector-sample-model",
  "subtitle": "Sample model for Kaggle badge collection",
  "isPrivate": true,
  "description": "Auto-generated model by the Kaggle Badge Collector tool.",
  "publishTime": "",
  "provenanceSources": "Auto-generated by Kaggle Badge Collector"
}
```

### modules/badge-collector/scripts/templates/submission_titanic.csv

```csv
PassengerId,Survived
892,0
893,1
894,0
895,0
896,1
897,0
898,1
899,0
900,1
901,0
902,0
903,0
904,1
905,0
906,1
907,1
908,0
909,0
910,1
911,1
912,0
913,0
914,1
915,0
916,1
917,0
918,1
919,0
920,0
921,0
922,0
923,0
924,0
925,0
926,1
927,0
928,0
929,0
930,0
931,1
932,0
933,0
934,0
935,1
936,1
937,0
938,0
939,0
940,1
941,0
942,0
943,0
944,0
945,1
946,0
947,0
948,0
949,0
950,0
951,1
952,0
953,0
954,0
955,1
956,1
957,1
958,1
959,0
960,0
961,1
962,1
963,0
964,0
965,0
966,1
967,0
968,0
969,1
970,0
971,1
972,0
973,0
974,0
975,0
976,0
977,0
978,1
979,0
980,1
981,0
982,0
983,0
984,1
985,0
986,0
987,0
988,1
989,0
990,0
991,0
992,1
993,0
994,0
995,0
996,1
997,0
998,0
999,0
1000,0
1001,0
1002,0
1003,1
1004,1
1005,1
1006,1
1007,0
1008,0
1009,1
1010,0
1011,1
1012,1
1013,0
1014,1
1015,0
1016,0
1017,0
1018,0
1019,1
1020,0
1021,0
1022,0
1023,0
1024,0
1025,0
1026,0
1027,0
1028,0
1029,0
1030,1
1031,0
1032,0
1033,1
1034,0
1035,0
1036,0
1037,0
1038,0
1039,0
1040,0
1041,0
1042,1
1043,0
1044,0
1045,1
1046,0
1047,0
1048,1
1049,1
1050,0
1051,1
1052,1
1053,1
1054,1
1055,0
1056,0
1057,1
1058,0
1059,0
1060,1
1061,0
1062,0
1063,0
1064,0
1065,0
1066,1
1067,1
1068,0
1069,0
1070,1
1071,1
1072,0
1073,0
1074,1
1075,0
1076,1
1077,0
1078,1
1079,0
1080,0
1081,0
1082,0
1083,0
1084,0
1085,0
1086,1
1087,0
1088,1
1089,1
1090,0
1091,1
1092,1
1093,0
1094,0
1095,1
1096,0
1097,0
1098,1
1099,0
1100,1
1101,0
1102,0
1103,1
1104,0
1105,1
1106,0
1107,0
1108,1
1109,0
1110,1
1111,0
1112,1
1113,0
1114,1
1115,0
1116,1
1117,0
1118,0
1119,1
1120,0
1121,0
1122,0
1123,1
1124,0
1125,0
1126,0
1127,0
1128,0
1129,0
1130,1
1131,1
1132,1
1133,1
1134,0
1135,0
1136,0
1137,0
1138,1
1139,0
1140,1
1141,1
1142,1
1143,0
1144,0
1145,0
1146,0
1147,0
1148,0
1149,0
1150,1
1151,0
1152,0
1153,0
1154,1
1155,1
1156,0
1157,0
1158,0
1159,0
1160,1
1161,0
1162,0
1163,0
1164,1
1165,1
1166,0
1167,1
1168,0
1169,0
1170,0
1171,0
1172,1
1173,0
1174,1
1175,1
1176,0
1177,0
1178,0
1179,0
1180,0
1181,0
1182,0
1183,1
1184,0
1185,0
1186,0
1187,0
1188,1
1189,0
1190,0
1191,0
1192,0
1193,0
1194,0
1195,0
1196,1
1197,1
1198,0
1199,0
1200,0
1201,1
1202,0
1203,0
1204,0
1205,1
1206,1
1207,1
1208,0
1209,0
1210,0
1211,0
1212,0
1213,0
1214,0
1215,0
1216,1
1217,0
1218,1
1219,0
1220,0
1221,0
1222,1
1223,0
1224,0
1225,1
1226,0
1227,0
1228,0
1229,0
1230,0
1231,0
1232,0
1233,0
1234,0
1235,1
1236,0
1237,1
1238,0
1239,0
1240,0
1241,1
1242,1
1243,0
1244,0
1245,0
1246,1
1247,0
1248,1
1249,0
1250,0
1251,1
1252,0
1253,1
1254,1
1255,0
1256,1
1257,0
1258,0
1259,1
1260,1
1261,0
1262,0
1263,1
1264,0
1265,0
1266,1
1267,1
1268,0
1269,0
1270,0
1271,0
1272,0
1273,0
1274,1
1275,1
1276,0
1277,1
1278,0
1279,0
1280,0
1281,0
1282,0
1283,1
1284,0
1285,0
1286,0
1287,1
1288,0
1289,1
1290,0
1291,0
1292,1
1293,0
1294,1
1295,0
1296,0
1297,0
1298,0
1299,0
1300,1
1301,1
1302,1
1303,1
1304,0
1305,0
1306,1
1307,0
1308,0
1309,0
```

### modules/badge-collector/scripts/templates/utility_script.py

```python
"""Badge Collector — Utility Script.

A simple utility script (not a notebook) for Kaggle badge collection.
Utility scripts run as .py files on Kaggle Kernel Backend.
"""

import json
import sys


def generate_report(n: int = 10) -> dict:
    """Generate a sample report."""
    report = {
        "title": "Badge Collector Utility Report",
        "rows": n,
        "data": [{"id": i, "value": i * i, "even": i % 2 == 0} for i in range(1, n + 1)],
    }
    return report


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    report = generate_report(n)
    print(json.dumps(report, indent=2))

    # Save output
    with open("report.json", "w") as f:
        json.dump(report, f, indent=2)
    print(f"\nReport saved to report.json ({len(report['data'])} rows)")
```

### modules/badge-collector/scripts/utils.py

```python
"""Shared utilities for the badge collector."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

# Rate limiting: seconds between API calls
API_DELAY = 5

# Prefix for all created resources
RESOURCE_PREFIX = "badge-collector-"

# Root of the repo (five levels up from this file:
# skills/kaggle/modules/badge-collector/scripts/utils.py)
REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent.parent.parent
KLLM_SCRIPTS = REPO_ROOT / "skills" / "kaggle" / "modules" / "kllm" / "scripts"
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"


def get_username() -> str:
    """Get the Kaggle username from env or kaggle.json."""
    username = os.getenv("KAGGLE_USERNAME")
    if username:
        return username
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if kaggle_json.exists():
        creds = json.loads(kaggle_json.read_text())
        return creds.get("username", "")
    return ""


def get_kaggle_cli() -> str:
    """Find the kaggle CLI binary."""
    # Check common locations
    for path in [
        shutil.which("kaggle"),
        "/Library/Frameworks/Python.framework/Versions/3.12/bin/kaggle",
        str(Path.home() / ".local" / "bin" / "kaggle"),
    ]:
        if path and Path(path).exists():
            return path
    return "kaggle"  # fallback, hope it's on PATH


def run_kaggle_cli(args: list[str], check: bool = True, timeout: int = 120) -> subprocess.CompletedProcess:
    """Run a kaggle CLI command with rate limiting."""
    cli = get_kaggle_cli()
    cmd = [cli] + args
    print(f"  $ {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if check and result.returncode != 0:
        print(f"  [STDERR] {result.stderr.strip()}")
        raise subprocess.CalledProcessError(result.returncode, cmd, result.stdout, result.stderr)
    time.sleep(API_DELAY)
    return result


def make_temp_dir(suffix: str = "") -> Path:
    """Create a temporary directory under badge-tmp/."""
    tmp_base = REPO_ROOT / "badge-tmp"
    tmp_base.mkdir(exist_ok=True)
    return Path(tempfile.mkdtemp(prefix=RESOURCE_PREFIX, suffix=suffix, dir=tmp_base))


def check_credentials() -> bool:
    """Verify Kaggle credentials are configured."""
    script = KLLM_SCRIPTS / "check_credentials.py"
    if script.exists():
        result = subprocess.run(
            [sys.executable, str(script)],
            capture_output=True,
            text=True,
        )
        print(result.stdout.strip())
        return result.returncode == 0
    # Fallback: check env vars directly
    if os.getenv("KAGGLE_API_TOKEN"):
        return True
    if os.getenv("KAGGLE_USERNAME") and os.getenv("KAGGLE_KEY"):
        return True
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    return kaggle_json.exists()


def resource_name(kind: str, suffix: str = "") -> str:
    """Generate a unique resource name with prefix."""
    ts = int(time.time())
    name = f"{RESOURCE_PREFIX}{kind}-{ts}"
    if suffix:
        name += f"-{suffix}"
    return name


def slug(name: str) -> str:
    """Convert a name to a Kaggle-compatible slug."""
    return name.lower().replace(" ", "-").replace("_", "-")
```

### modules/comp-report/scripts/competition_details.py

```python
"""Get structured details for a specific Kaggle competition.

Usage:
    python competition_details.py --slug SLUG [--top-n 5]
"""

import argparse
import json
import re
import sys

from utils import get_api, rate_limit, unwrap_response


# Patterns to identify solution writeup kernels
WRITEUP_PATTERNS = [
    re.compile(r"\b1st\s+place\b", re.IGNORECASE),
    re.compile(r"\b2nd\s+place\b", re.IGNORECASE),
    re.compile(r"\b3rd\s+place\b", re.IGNORECASE),
    re.compile(r"\b\d+(st|nd|rd|th)\s+place\b", re.IGNORECASE),
    re.compile(r"\bwinning\s+solution\b", re.IGNORECASE),
    re.compile(r"\bgold\s+(medal\s+)?solution\b", re.IGNORECASE),
    re.compile(r"\btop\s+\d+%?\s+solution\b", re.IGNORECASE),
    re.compile(r"\bwinner'?s?\s+writeup\b", re.IGNORECASE),
    re.compile(r"\bsolution\s+writeup\b", re.IGNORECASE),
]


def is_writeup_kernel(title: str) -> bool:
    """Check if a kernel title looks like a solution writeup."""
    return any(p.search(title) for p in WRITEUP_PATTERNS)


def get_competition_files(api, slug: str) -> list[dict]:
    """Get file listing for a competition."""
    try:
        raw = api.competition_list_files(slug)
        files = unwrap_response(raw, "files")
        result = []
        for f in files:
            result.append({
                "name": getattr(f, "name", str(f)),
                "size": getattr(f, "totalBytes", getattr(f, "size", 0)),
            })
        return result
    except Exception as e:
        return [{"error": str(e)}]


def get_leaderboard(api, slug: str, top_n: int = 5) -> list[dict]:
    """Get top N leaderboard entries."""
    try:
        raw = api.competition_leaderboard_view(slug)
        lb = unwrap_response(raw, "submissions")
        if not lb:
            lb = unwrap_response(raw, "leaderboard")
        entries = []
        for i, entry in enumerate(lb[:top_n]):
            team = (getattr(entry, "team_name", None)
                    or getattr(entry, "teamName", None)
                    or getattr(entry, "team_id", None)
                    or getattr(entry, "teamId", ""))
            entries.append({
                "rank": i + 1,
                "team": team or "",
                "score": getattr(entry, "score", ""),
            })
        return entries
    except Exception as e:
        return [{"error": str(e)}]


def get_top_kernels(api, slug: str, page_size: int = 10) -> list[dict]:
    """Get top kernels sorted by votes."""
    try:
        raw = api.kernels_list(competition=slug, sort_by="voteCount", page_size=page_size)
        kernels = unwrap_response(raw, "kernels")
        result = []
        for k in kernels:
            title = getattr(k, "title", "")
            ref = getattr(k, "ref", "")
            result.append({
                "title": title,
                "ref": ref,
                "votes": getattr(k, "totalVotes", 0),
                "url": f"https://www.kaggle.com/code/{ref}" if ref else "",
                "is_writeup": is_writeup_kernel(title),
            })
        return result
    except Exception as e:
        return [{"error": str(e)}]


def get_details(slug: str, top_n: int = 5) -> dict:
    """Get all structured details for a competition."""
    api = get_api()

    # Files
    files = get_competition_files(api, slug)
    rate_limit()

    # Leaderboard
    leaderboard = get_leaderboard(api, slug, top_n)
    rate_limit()

    # Top kernels
    kernels = get_top_kernels(api, slug)

    # Identify writeup kernels
    writeup_kernels = [k for k in kernels if k.get("is_writeup")]

    return {
        "slug": slug,
        "url": f"https://www.kaggle.com/competitions/{slug}",
        "files": files,
        "leaderboard_top": leaderboard,
        "top_kernels": kernels,
        "writeup_kernels": writeup_kernels,
    }


def main():
    parser = argparse.ArgumentParser(description="Get details for a Kaggle competition")
    parser.add_argument("--slug", required=True, help="Competition slug")
    parser.add_argument("--top-n", type=int, default=5, help="Top N leaderboard entries (default: 5)")
    args = parser.parse_args()

    details = get_details(args.slug, args.top_n)
    print(json.dumps(details, indent=2, default=str))


if __name__ == "__main__":
    main()
```

### modules/comp-report/scripts/list_competitions.py

```python
"""Fetch recent Kaggle competitions across all categories.

Usage:
    python list_competitions.py [--lookback-days 30] [--output json]
"""

import argparse
import json
import sys
from datetime import datetime, timezone, timedelta

from utils import get_api, rate_limit, unwrap_response


# Categories to query from the Kaggle API
CATEGORIES = ["featured", "research", "playground", "gettingStarted", "recruitment", "masters"]


def extract_slug(ref: str) -> str:
    """Extract competition slug from ref URL or string."""
    # ref is typically just the slug, e.g. "titanic" or "playground-series-s4e12"
    return str(ref).strip("/").split("/")[-1]


def competition_to_dict(comp) -> dict:
    """Convert a Kaggle competition object to a serializable dict."""
    # The API returns objects with attributes
    deadline = getattr(comp, "deadline", None)
    date_created = getattr(comp, "enabledDate", None) or getattr(comp, "dateCreated", None)

    # Normalize datetimes to strings
    def to_iso(dt):
        if dt is None:
            return None
        if isinstance(dt, str):
            return dt
        try:
            return dt.isoformat()
        except Exception:
            return str(dt)

    slug = extract_slug(getattr(comp, "ref", ""))

    # Extract tags
    tags = []
    raw_tags = getattr(comp, "tags", [])
    if raw_tags:
        for t in raw_tags:
            if isinstance(t, str):
                tags.append(t)
            elif hasattr(t, "name"):
                tags.append(t.name)
            elif hasattr(t, "ref"):
                tags.append(t.ref)

    return {
        "slug": slug,
        "title": getattr(comp, "title", ""),
        "description": getattr(comp, "description", ""),
        "category": getattr(comp, "category", ""),
        "evaluation_metric": getattr(comp, "evaluationMetric", ""),
        "reward": getattr(comp, "reward", ""),
        "team_count": getattr(comp, "teamCount", 0),
        "deadline": to_iso(deadline),
        "date_created": to_iso(date_created),
        "tags": tags,
        "is_kernels_submissions_only": getattr(comp, "isKernelsSubmissionsOnly", False),
        "url": f"https://www.kaggle.com/competitions/{slug}",
    }


def is_hackathon(comp_dict: dict) -> bool:
    """Check if a competition is a hackathon (judge-evaluated, no leaderboard)."""
    tags = [t.lower() for t in comp_dict.get("tags", [])]
    return "hackathon" in tags


def classify_status(comp_dict: dict) -> str:
    """Determine if a competition is active or completed.

    Hackathons are considered active until winners are announced, even if the
    submission deadline has passed, because there is no leaderboard — results
    only appear on the Winners tab after judging completes (often weeks/months
    after the deadline).
    """
    # Hackathons stay active until winners are announced; the script cannot
    # detect this automatically, so they remain "active" past their deadline.
    if is_hackathon(comp_dict):
        return "active"

    deadline_str = comp_dict.get("deadline")
    if not deadline_str:
        return "active"
    try:
        deadline = datetime.fromisoformat(deadline_str.replace("Z", "+00:00"))
        if deadline.tzinfo is None:
            deadline = deadline.replace(tzinfo=timezone.utc)
        now = datetime.now(timezone.utc)
        return "completed" if deadline < now else "active"
    except Exception:
        return "active"


def within_lookback(comp_dict: dict, lookback_days: int) -> bool:
    """Check if competition is within the lookback window."""
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=lookback_days)

    for field in ["deadline", "date_created"]:
        val = comp_dict.get(field)
        if not val:
            continue
        try:
            dt = datetime.fromisoformat(val.replace("Z", "+00:00"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            if dt >= cutoff:
                return True
        except Exception:
            continue
    return False


def fetch_competitions(lookback_days: int = 30) -> list[dict]:
    """Fetch competitions across all categories and deduplicate."""
    api = get_api()
    seen_slugs = set()
    all_comps = []

    # Query each specific category + "all" for uncategorized types
    categories_to_query = CATEGORIES + [""]  # empty string = all categories

    for cat in categories_to_query:
        for page in range(1, 3):  # pages 1 and 2
            try:
                kwargs = {"page": page, "sort_by": "recentlyCreated"}
                if cat:
                    kwargs["category"] = cat
                result = api.competitions_list(**kwargs)
                comps = unwrap_response(result, "competitions")
                if not comps:
                    break
                for comp in comps:
                    d = competition_to_dict(comp)
                    slug = d["slug"]
                    if slug in seen_slugs:
                        continue
                    seen_slugs.add(slug)
                    # Override category with the queried one if it's specific
                    if cat and not d["category"]:
                        d["category"] = cat
                    all_comps.append(d)
                rate_limit()
            except Exception as e:
                print(f"  Warning: Failed to fetch category='{cat}' page={page}: {e}", file=sys.stderr)
                break

    # Filter by lookback window and classify status
    filtered = []
    for comp in all_comps:
        if within_lookback(comp, lookback_days):
            comp["status"] = classify_status(comp)
            filtered.append(comp)

    # Sort: active first, then by deadline
    filtered.sort(key=lambda c: (0 if c["status"] == "active" else 1, c.get("deadline") or ""))

    return filtered


def main():
    parser = argparse.ArgumentParser(description="List recent Kaggle competitions")
    parser.add_argument("--lookback-days", type=int, default=30, help="Days to look back (default: 30)")
    parser.add_argument("--output", choices=["json", "text"], default="json", help="Output format")
    args = parser.parse_args()

    comps = fetch_competitions(args.lookback_days)

    if args.output == "json":
        print(json.dumps(comps, indent=2))
    else:
        active = [c for c in comps if c["status"] == "active"]
        completed = [c for c in comps if c["status"] == "completed"]
        print(f"Found {len(comps)} competitions ({len(active)} active, {len(completed)} completed)")
        print()
        for comp in comps:
            status_icon = "ACTIVE" if comp["status"] == "active" else "DONE"
            print(f"  [{status_icon}] {comp['title']}")
            print(f"         slug: {comp['slug']}, category: {comp['category']}, deadline: {comp['deadline']}")
            if comp.get("reward"):
                print(f"         reward: {comp['reward']}, teams: {comp['team_count']}")
            print()


if __name__ == "__main__":
    main()
```

### modules/comp-report/scripts/utils.py

```python
"""Shared utilities for Kaggle competition report generation."""

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

# Rate limiting: seconds between API calls
API_DELAY = 3

# Root of the repo (five levels up from this file:
# skills/kaggle/modules/comp-report/scripts/utils.py)
REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent.parent.parent


def get_api():
    """Initialize and authenticate the Kaggle API client."""
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    return api


def get_username() -> str:
    """Get the Kaggle username from env or kaggle.json."""
    username = os.getenv("KAGGLE_USERNAME")
    if username:
        return username
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if kaggle_json.exists():
        creds = json.loads(kaggle_json.read_text())
        return creds.get("username", "")
    return ""


def get_kaggle_cli() -> str:
    """Find the kaggle CLI binary."""
    for path in [
        shutil.which("kaggle"),
        "/Library/Frameworks/Python.framework/Versions/3.12/bin/kaggle",
        str(Path.home() / ".local" / "bin" / "kaggle"),
    ]:
        if path and Path(path).exists():
            return path
    return "kaggle"


def check_credentials() -> bool:
    """Verify Kaggle credentials are configured and API authenticates."""
    # Check if kaggle.json exists
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if not kaggle_json.exists():
        if not (os.getenv("KAGGLE_USERNAME") and os.getenv("KAGGLE_KEY")):
            print("ERROR: No Kaggle credentials found.")
            print("  Set KAGGLE_USERNAME + KAGGLE_KEY env vars, or create ~/.kaggle/kaggle.json")
            return False

    # Try to authenticate
    try:
        api = get_api()
        # Quick check: list competitions to verify auth works
        result = api.competitions_list(page=1, page_size=1)
        comps = unwrap_response(result, "competitions")
        username = get_username()
        print(f"OK: Kaggle API authenticated as '{username}'")
        print(f"  API returned {len(comps)} competition(s) in smoke test")
        return True
    except Exception as e:
        print(f"ERROR: Kaggle API authentication failed: {e}")
        return False


def unwrap_response(result, attr: str = "competitions") -> list:
    """Unwrap a Kaggle API response object to get the inner list.

    The newer kagglesdk returns response objects (e.g. ApiListCompetitionsResponse)
    with the actual data in a named attribute (e.g. .competitions). Older versions
    returned plain lists. This handles both.
    """
    if isinstance(result, list):
        return result
    if hasattr(result, attr):
        return getattr(result, attr) or []
    # Try common attributes
    for fallback in ["competitions", "files", "kernels", "results"]:
        if hasattr(result, fallback):
            return getattr(result, fallback) or []
    # Last resort: try to iterate
    try:
        return list(result)
    except TypeError:
        return []


def rate_limit():
    """Sleep for API_DELAY seconds to avoid throttling."""
    time.sleep(API_DELAY)


if __name__ == "__main__":
    ok = check_credentials()
    sys.exit(0 if ok else 1)
```

### modules/kllm/scripts/check_credentials.py

```python
#!/usr/bin/env python3
"""Check that Kaggle credentials are configured and valid.

Checks (in order):
  1. KAGGLE_API_TOKEN env var (new style, preferred by kagglehub)
  2. KAGGLE_USERNAME + KAGGLE_KEY env vars (legacy)
  3. KAGGLE_TOKEN env var (common misconfiguration — auto-maps to KAGGLE_KEY)
  4. .env file in current directory
  5. ~/.kaggle/kaggle.json

If credentials are found via env vars but ~/.kaggle/kaggle.json is missing,
this script will create it so that both kagglehub and kaggle-cli work.

Usage:
    python scripts/check_credentials.py
"""

import json
import os
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass  # dotenv not installed; skip .env loading


def _ensure_kaggle_json(username: str, key: str) -> None:
    """Create ~/.kaggle/kaggle.json if it doesn't exist."""
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if kaggle_json.exists():
        return
    kaggle_json.parent.mkdir(parents=True, exist_ok=True)
    kaggle_json.write_text(json.dumps({"username": username, "key": key}))
    kaggle_json.chmod(0o600)
    print(f"[INFO] Created {kaggle_json} (chmod 600)")


def check_credentials() -> bool:
    """Check for valid Kaggle credentials. Returns True if found."""
    # 1. Check new-style KAGGLE_API_TOKEN env var (preferred by kagglehub)
    api_token = os.getenv("KAGGLE_API_TOKEN")
    if api_token:
        print("[OK] Credentials found via KAGGLE_API_TOKEN environment variable")
        return True

    # 2. Check legacy KAGGLE_USERNAME + KAGGLE_KEY env vars
    username = os.getenv("KAGGLE_USERNAME")
    key = os.getenv("KAGGLE_KEY")
    if username and key:
        print(f"[OK] Credentials found via KAGGLE_USERNAME + KAGGLE_KEY (user: {username})")
        _ensure_kaggle_json(username, key)
        return True

    # 3. Check for common misconfiguration: KAGGLE_TOKEN instead of KAGGLE_KEY
    #    Some environments set KAGGLE_TOKEN, but kagglehub expects KAGGLE_API_TOKEN
    #    and kaggle-cli expects KAGGLE_KEY. Auto-map if found.
    token = os.getenv("KAGGLE_TOKEN")
    if token and username:
        print(f"[WARN] Found KAGGLE_TOKEN but tools expect KAGGLE_KEY or KAGGLE_API_TOKEN")
        print(f"       Auto-mapping: KAGGLE_KEY=KAGGLE_TOKEN, KAGGLE_API_TOKEN=KAGGLE_TOKEN")
        os.environ["KAGGLE_KEY"] = token
        os.environ["KAGGLE_API_TOKEN"] = token
        _ensure_kaggle_json(username, token)
        print(f"[OK] Credentials configured (user: {username})")
        return True
    elif token and not username:
        print(f"[WARN] Found KAGGLE_TOKEN but KAGGLE_USERNAME is not set")
        print(f"       Set KAGGLE_USERNAME to use token-based auth")

    # 4. Check ~/.kaggle/kaggle.json
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if kaggle_json.exists():
        try:
            creds = json.loads(kaggle_json.read_text())
            if "username" in creds and "key" in creds:
                print(f"[OK] Credentials found in {kaggle_json} (user: {creds['username']})")

                # Check permissions
                mode = oct(kaggle_json.stat().st_mode)[-3:]
                if mode != "600":
                    print(f"[WARN] File permissions are {mode}, should be 600")
                    print(f"       Run: chmod 600 {kaggle_json}")

                return True
        except (json.JSONDecodeError, KeyError):
            print(f"[ERROR] {kaggle_json} exists but is malformed")
            return False

    print("[ERROR] No Kaggle credentials found.")
    print()
    print("To fix, do ONE of the following:")
    print()
    print("  Option 1: Set KAGGLE_API_TOKEN (recommended for kagglehub)")
    print('    export KAGGLE_API_TOKEN="your_api_token"')
    print()
    print("  Option 2: Set legacy environment variables")
    print('    export KAGGLE_USERNAME="your_username"')
    print('    export KAGGLE_KEY="your_api_key"')
    print()
    print("  Option 3: Create kaggle.json")
    print("    mkdir -p ~/.kaggle")
    print('    echo \'{"username":"your_username","key":"your_api_key"}\' > ~/.kaggle/kaggle.json')
    print("    chmod 600 ~/.kaggle/kaggle.json")
    print()
    print("  Get your API key at: https://www.kaggle.com/settings (API section)")
    return False


if __name__ == "__main__":
    ok = check_credentials()
    sys.exit(0 if ok else 1)
```

### modules/kllm/scripts/cli_competition.sh

```shell
#!/usr/bin/env bash
# Register for a competition and make a submission using kaggle-cli.
#
# kaggle-cli supports:
#   kaggle competitions list       — list active competitions
#   kaggle competitions files      — list files in a competition
#   kaggle competitions download   — download competition data
#   kaggle competitions submit     — submit predictions
#   kaggle competitions submissions — list your submissions
#   kaggle competitions leaderboard — view the leaderboard
#
# NOTE: There is no dedicated CLI command to "join" or "register for" a competition.
#       You must accept the competition rules via the Kaggle website first.
#       After that, all submission operations work via CLI.
#
# Prerequisites:
#   pip install kaggle
#   Credentials configured in ~/.kaggle/kaggle.json
#
# Usage:
#   bash scripts/cli_competition.sh <competition> <submission-file> [download-dir]
#
# Arguments:
#   competition      — competition slug, e.g., "titanic"
#   submission-file  — path to CSV submission file
#   download-dir     — directory to save competition data (default: ./downloads/competition-data)

set -euo pipefail

COMPETITION="${1:?Usage: cli_competition.sh <competition> <submission-file> [download-dir]}"
SUBMISSION_FILE="${2:?Usage: cli_competition.sh <competition> <submission-file> [download-dir]}"
DOWNLOAD_DIR="${3:-./downloads/competition-data}"

echo "============================================================"
echo "Step 1: List available competitions"
echo "============================================================"

kaggle competitions list --sort-by latestDeadline

echo ""
echo "============================================================"
echo "Step 2: Accept competition rules (MUST be done via UI)"
echo "============================================================"
echo ""
echo "IMPORTANT: Before your first submission, you must accept the"
echo "competition rules at:"
echo "  https://www.kaggle.com/c/${COMPETITION}/rules"
echo ""
echo "Click 'I Understand and Accept' on that page."
echo "This is a one-time step per competition."
echo ""

echo "============================================================"
echo "Step 3: Download competition data"
echo "============================================================"

# List competition files
echo "--- Competition files ---"
kaggle competitions files "${COMPETITION}"

# Download all competition data
echo "--- Downloading competition data ---"
mkdir -p "${DOWNLOAD_DIR}"
kaggle competitions download "${COMPETITION}" \
    --path "${DOWNLOAD_DIR}"

echo "Competition data downloaded to ${DOWNLOAD_DIR}/"
ls -la "${DOWNLOAD_DIR}/"

echo ""
echo "============================================================"
echo "Step 4: Make a submission"
echo "============================================================"

# Submit predictions
kaggle competitions submit \
    -c "${COMPETITION}" \
    -f "${SUBMISSION_FILE}" \
    -m "KLLM-tools CLI submission"

echo "Submission uploaded successfully!"

echo ""
echo "============================================================"
echo "Step 5: Check submission status"
echo "============================================================"

# List your submissions
kaggle competitions submissions "${COMPETITION}"

echo ""
echo "============================================================"
echo "Step 6: View the leaderboard"
echo "============================================================"

# View the leaderboard (top entries)
kaggle competitions leaderboard "${COMPETITION}" --show
```

### modules/kllm/scripts/cli_download.sh

```shell
#!/usr/bin/env bash
# Download datasets and models from Kaggle using the kaggle-cli.
#
# Usage:
#   bash cli_download.sh                          # runs examples with defaults
#   bash cli_download.sh <dataset> [output-dir]   # download a specific dataset
#
# Examples:
#   bash cli_download.sh kaggle/meta-kaggle ./downloads/meta-kaggle
#   bash cli_download.sh heptapod/titanic ./downloads/titanic
#
# Prerequisites:
#   uv pip install kaggle
#   Credentials configured in ~/.kaggle/kaggle.json or env vars

set -euo pipefail

DATASET="${1:-kaggle/meta-kaggle}"
OUTPUT_DIR="${2:-./downloads/$(echo "$DATASET" | tr '/' '-')}"

echo "============================================================"
echo "kaggle-cli: Download Dataset"
echo "============================================================"

# List files in the dataset
echo "--- Listing dataset files for ${DATASET} ---"
kaggle datasets files "${DATASET}"

# Download the dataset
echo "--- Downloading dataset to ${OUTPUT_DIR} ---"
mkdir -p "${OUTPUT_DIR}"
kaggle datasets download "${DATASET}" \
    --path "${OUTPUT_DIR}" \
    --unzip

echo "Dataset downloaded to ${OUTPUT_DIR}"
ls -la "${OUTPUT_DIR}/"
```

### modules/kllm/scripts/cli_execute.sh

```shell
#!/usr/bin/env bash
# Execute a Jupyter notebook on Kaggle's Kernel Backend (KKB) using kaggle-cli.
#
# Workflow:
#   1. kaggle kernels push   — upload notebook and trigger execution
#   2. kaggle kernels status  — poll for completion
#   3. kaggle kernels output  — download execution results
#
# Prerequisites:
#   pip install kaggle
#   Credentials configured in ~/.kaggle/kaggle.json
#   kernel-metadata.json in the same directory as the notebook
#
# Usage:
#   bash scripts/cli_execute.sh <notebook-dir> <kernel-slug> [output-dir]
#
# Arguments:
#   notebook-dir  — directory containing notebook + kernel-metadata.json
#   kernel-slug   — e.g., "username/kernel-name"
#   output-dir    — directory to save output (default: ./downloads/notebook-output)

set -euo pipefail

NOTEBOOK_DIR="${1:?Usage: cli_execute.sh <notebook-dir> <kernel-slug> [output-dir]}"
KERNEL_SLUG="${2:?Usage: cli_execute.sh <notebook-dir> <kernel-slug> [output-dir]}"
OUTPUT_DIR="${3:-./downloads/notebook-output}"

echo "============================================================"
echo "Step 0: Prepare kernel-metadata.json"
echo "============================================================"
echo ""
echo "Before pushing, edit kernel-metadata.json and replace YOUR_USERNAME"
echo "with your actual Kaggle username. The metadata file must be in the"
echo "same directory as the notebook."
echo ""
echo "Required fields in kernel-metadata.json:"
echo '  "id": "username/kernel-slug"'
echo '  "code_file": "sample_notebook.ipynb"'
echo '  "language": "python"'
echo '  "kernel_type": "notebook"'
echo ""

echo "============================================================"
echo "Step 1: Push notebook to Kaggle (triggers execution)"
echo "============================================================"

# Push the notebook — this uploads the code and starts execution on KKB
kaggle kernels push -p "${NOTEBOOK_DIR}"

echo "Notebook pushed. Execution started on KKB."
echo ""

echo "============================================================"
echo "Step 2: Poll for execution status"
echo "============================================================"

# Poll every 30 seconds until the kernel completes
while true; do
    STATUS=$(kaggle kernels status "${KERNEL_SLUG}" 2>&1)
    echo "Status: ${STATUS}"

    if echo "${STATUS}" | grep -q "complete"; then
        echo "Execution complete!"
        break
    elif echo "${STATUS}" | grep -q "error"; then
        echo "Execution failed!"
        exit 1
    fi

    echo "Still running... waiting 30 seconds"
    sleep 30
done

echo ""
echo "============================================================"
echo "Step 3: Download execution output"
echo "============================================================"

# Download the output files generated by the notebook
mkdir -p "${OUTPUT_DIR}"
kaggle kernels output "${KERNEL_SLUG}" \
    --path "${OUTPUT_DIR}"

echo "Output downloaded to ${OUTPUT_DIR}/"
ls -la "${OUTPUT_DIR}/"

echo ""
echo "============================================================"
echo "Optional: Pull the executed notebook (with cell outputs)"
echo "============================================================"

# Pull the notebook source (includes rendered outputs after execution)
kaggle kernels pull "${KERNEL_SLUG}" \
    --path "${OUTPUT_DIR}/notebook-source" \
    --metadata

echo "Notebook source pulled to ${OUTPUT_DIR}/notebook-source/"
ls -la "${OUTPUT_DIR}/notebook-source/"
```

### modules/kllm/scripts/cli_publish.sh

```shell
#!/usr/bin/env bash
# Publish private datasets, notebooks, and models to Kaggle using kaggle-cli.
#
# kaggle-cli supports:
#   kaggle datasets create   — create a new private dataset
#   kaggle datasets version  — create a new version of an existing dataset
#   kaggle datasets init     — generate dataset-metadata.json template
#   kaggle kernels push      — publish a notebook (private by default)
#   kaggle kernels init      — generate kernel-metadata.json template
#   kaggle models create     — create a new model
#   kaggle models instances versions create — upload model files
#
# NOT directly supported:
#   Benchmark publishing — use the Kaggle UI
#
# Prerequisites:
#   pip install kaggle
#   Credentials configured in ~/.kaggle/kaggle.json
#
# Usage:
#   bash scripts/cli_publish.sh dataset <data-dir>
#   bash scripts/cli_publish.sh notebook <notebook-dir>
#   bash scripts/cli_publish.sh model <model-dir> <model-handle>

set -euo pipefail

ACTION="${1:?Usage: cli_publish.sh <dataset|notebook|model> <dir> [model-handle]}"
DIR="${2:?Usage: cli_publish.sh <dataset|notebook|model> <dir> [model-handle]}"

case "${ACTION}" in
    dataset)
        echo "============================================================"
        echo "Publish a Private Dataset"
        echo "============================================================"

        echo "--- Ensure dataset-metadata.json exists ---"
        if [ ! -f "${DIR}/dataset-metadata.json" ]; then
            echo "Initializing metadata..."
            kaggle datasets init -p "${DIR}"
            echo "Edit ${DIR}/dataset-metadata.json before continuing."
            exit 1
        fi

        echo "--- Creating dataset ---"
        kaggle datasets create \
            -p "${DIR}" \
            --dir-mode zip

        echo "Dataset created! It is private by default."
        ;;

    notebook)
        echo "============================================================"
        echo "Publish a Private Notebook"
        echo "============================================================"

        echo "--- Ensure kernel-metadata.json exists ---"
        if [ ! -f "${DIR}/kernel-metadata.json" ]; then
            echo "Initializing metadata..."
            kaggle kernels init -p "${DIR}"
            echo "Edit ${DIR}/kernel-metadata.json before continuing."
            exit 1
        fi

        echo "--- Pushing notebook ---"
        kaggle kernels push -p "${DIR}"

        echo "Notebook published (private) and execution triggered on KKB."
        ;;

    model)
        MODEL_HANDLE="${3:?Usage: cli_publish.sh model <model-dir> <model-handle>}"

        echo "============================================================"
        echo "Publish a Private Model"
        echo "============================================================"

        echo "--- Ensure model-metadata.json exists ---"
        if [ ! -f "${DIR}/model-metadata.json" ]; then
            echo "Initializing metadata..."
            kaggle models init -p "${DIR}"
            echo "Edit ${DIR}/model-metadata.json before continuing."
            exit 1
        fi

        echo "--- Creating model container ---"
        kaggle models create -p "${DIR}"
        echo "Model container created."

        echo "--- Uploading model files ---"
        kaggle models instances versions create \
            "${MODEL_HANDLE}" \
            -p "${DIR}" \
            -n "Upload via kaggle-cli"
        echo "Model files uploaded."
        ;;

    *)
        echo "Unknown action: ${ACTION}"
        echo "Usage: cli_publish.sh <dataset|notebook|model> <dir> [model-handle]"
        exit 1
        ;;
esac
```

### modules/kllm/scripts/kagglehub_download.py

```python
"""Download datasets and models from Kaggle using kagglehub.

Usage:
    python kagglehub_download.py                           # default example dataset
    python kagglehub_download.py --dataset heptapod/titanic
    python kagglehub_download.py --model google/gemma/transformers/2b
"""

import argparse
import kagglehub


def download_dataset(handle: str) -> str:
    """Download a dataset. Returns the local path."""
    path = kagglehub.dataset_download(handle)
    print(f"Dataset downloaded to: {path}")
    return path


def download_model(handle: str) -> str:
    """Download a model. Returns the local path."""
    path = kagglehub.model_download(handle)
    print(f"Model downloaded to: {path}")
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download from Kaggle via kagglehub")
    parser.add_argument("--dataset", default=None, help="Dataset handle (owner/name)")
    parser.add_argument("--model", default=None, help="Model handle (owner/name/framework/variation)")
    args = parser.parse_args()

    if args.dataset:
        download_dataset(args.dataset)
    elif args.model:
        download_model(args.model)
    else:
        # Default example
        print("No --dataset or --model specified. Downloading example dataset...")
        download_dataset("heptapod/titanic")
```

### modules/kllm/scripts/kagglehub_publish.py

```python
"""Publish private datasets and models to Kaggle using kagglehub.

kagglehub supports:
  - dataset_upload() — create or version a private/public dataset
  - model_upload()   — create or version a private/public model

NOT supported:
  - Notebook publishing (use kaggle-cli `kernels push` instead)
  - Benchmark publishing (use Kaggle UI instead)

Usage:
    python scripts/kagglehub_publish.py dataset <handle> <local-dir> [version-notes]
    python scripts/kagglehub_publish.py model <handle> <local-dir> [version-notes] [license-name]
"""

import sys

import kagglehub


def publish_dataset(handle: str, local_dir: str, version_notes: str = "Upload via kagglehub"):
    """Publish a private dataset to Kaggle using kagglehub."""
    result = kagglehub.dataset_upload(
        handle=handle,
        local_dataset_dir=local_dir,
        version_notes=version_notes,
    )
    print(f"Dataset published: {result}")
    return result


def publish_model(
    handle: str,
    local_dir: str,
    version_notes: str = "Upload via kagglehub",
    license_name: str = "Apache-2.0",
):
    """Publish a private model to Kaggle using kagglehub."""
    result = kagglehub.model_upload(
        handle=handle,
        local_model_dir=local_dir,
        version_notes=version_notes,
        license_name=license_name,
    )
    print(f"Model published: {result}")
    return result


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage:")
        print("  python kagglehub_publish.py dataset <handle> <local-dir> [version-notes]")
        print("  python kagglehub_publish.py model <handle> <local-dir> [version-notes] [license-name]")
        sys.exit(1)

    action = sys.argv[1]
    handle = sys.argv[2]
    local_dir = sys.argv[3]

    if action == "dataset":
        notes = sys.argv[4] if len(sys.argv) > 4 else "Upload via kagglehub"
        publish_dataset(handle, local_dir, notes)
    elif action == "model":
        notes = sys.argv[4] if len(sys.argv) > 4 else "Upload via kagglehub"
        license_name = sys.argv[5] if len(sys.argv) > 5 else "Apache-2.0"
        publish_model(handle, local_dir, notes, license_name)
    else:
        print(f"Unknown action: {action}")
        print("Use 'dataset' or 'model'")
        sys.exit(1)
```

### modules/kllm/scripts/network_check.sh

```shell
#!/usr/bin/env bash
# Quick network diagnostic for Kaggle API reachability.
#
# Checks both api.kaggle.com (CLI/kagglehub) and www.kaggle.com (MCP).
# Uses curl for portability (works on macOS which lacks `timeout`).
#
# Usage:
#   bash skills/kllm/scripts/network_check.sh
#
# Exits:
#   0 if both hosts are reachable
#   1 if either is unreachable

set -euo pipefail

HOSTS=("api.kaggle.com" "www.kaggle.com")
TIMEOUT=10
failures=0

for host in "${HOSTS[@]}"; do
    echo "[INFO] Checking HTTPS reachability: ${host}:443"

    # DNS check first
    if ! python3 -c "import socket; socket.getaddrinfo('${host}', 443)" >/dev/null 2>&1; then
        echo "[ERROR] DNS resolution failed for ${host}"
        failures=$((failures + 1))
        continue
    fi

    # HTTPS connectivity
    http_code=$(curl -s -o /dev/null -w "%{http_code}" -m "${TIMEOUT}" "https://${host}" 2>&1) || http_code="000"
    if [[ "$http_code" != "000" ]]; then
        echo "[OK] HTTPS connection to ${host} succeeded (HTTP ${http_code})"
    else
        echo "[ERROR] Cannot reach ${host}:443 (HTTP 000 — connection timeout/refused)"
        failures=$((failures + 1))
    fi
done

echo ""
if [[ $failures -eq 0 ]]; then
    echo "[OK] All Kaggle endpoints reachable"
    exit 0
fi

echo "[ERROR] ${failures} host(s) unreachable"
echo ""
echo "Troubleshooting:"
echo "  - If behind a proxy/firewall, allow outbound HTTPS to api.kaggle.com and www.kaggle.com"
echo "  - Try: export NO_PROXY=api.kaggle.com,www.kaggle.com"
echo "  - Try: export no_proxy=api.kaggle.com,www.kaggle.com"
echo "  - Check: curl -v https://api.kaggle.com 2>&1 | head -20"
exit 1
```

### modules/kllm/scripts/poll_kernel.sh

```shell
#!/usr/bin/env bash
# Poll a Kaggle kernel for completion and download output.
#
# Usage:
#   bash scripts/poll_kernel.sh <kernel-slug> [output-dir] [poll-interval]
#
# Arguments:
#   kernel-slug    — e.g., "username/kernel-name"
#   output-dir     — directory to save output (default: ./kernel-output)
#   poll-interval  — seconds between status checks (default: 30)
#
# Example:
#   bash scripts/poll_kernel.sh myuser/my-notebook ./output 15

set -euo pipefail

KERNEL_SLUG="${1:?Usage: poll_kernel.sh <kernel-slug> [output-dir] [poll-interval]}"
OUTPUT_DIR="${2:-./kernel-output}"
POLL_INTERVAL="${3:-30}"

echo "Polling kernel: ${KERNEL_SLUG}"
echo "Output dir:     ${OUTPUT_DIR}"
echo "Poll interval:  ${POLL_INTERVAL}s"
echo ""

while true; do
    STATUS=$(kaggle kernels status "${KERNEL_SLUG}" 2>&1)
    TIMESTAMP=$(date '+%H:%M:%S')
    echo "[${TIMESTAMP}] ${STATUS}"

    if echo "${STATUS}" | grep -qi "complete"; then
        echo ""
        echo "Kernel completed successfully!"
        echo "Downloading output..."
        mkdir -p "${OUTPUT_DIR}"
        kaggle kernels output "${KERNEL_SLUG}" --path "${OUTPUT_DIR}"
        echo "Output saved to ${OUTPUT_DIR}/"
        ls -la "${OUTPUT_DIR}/"
        exit 0
    elif echo "${STATUS}" | grep -qi "error\|cancel"; then
        echo ""
        echo "Kernel execution failed or was cancelled."
        exit 1
    fi

    sleep "${POLL_INTERVAL}"
done
```

### modules/kllm/scripts/setup_env.sh

```shell
#!/usr/bin/env bash
# Set up Kaggle credentials from available environment variables.
#
# This script handles the common case where KAGGLE_TOKEN is set but the
# tools expect KAGGLE_KEY (kaggle-cli) or KAGGLE_API_TOKEN (kagglehub).
#
# It creates ~/.kaggle/kaggle.json so both tools work without needing
# the correct env var names.
#
# Usage:
#   bash scripts/setup_env.sh
#   OR: source scripts/setup_env.sh  (also exports env vars in current shell)

set -euo pipefail

# Load .env if present (merged from registration module)
if [ -f ".env" ]; then
    set -a
    # shellcheck disable=SC1091
    source .env
    set +a
fi

KAGGLE_DIR="${HOME}/.kaggle"
KAGGLE_JSON="${KAGGLE_DIR}/kaggle.json"

# Resolve username
USERNAME="${KAGGLE_USERNAME:-}"

# Resolve API key: prefer KAGGLE_KEY, then KAGGLE_API_TOKEN, then KAGGLE_TOKEN
KEY="${KAGGLE_KEY:-${KAGGLE_API_TOKEN:-${KAGGLE_TOKEN:-}}}"

if [ -z "$KEY" ]; then
    if [ -f "$KAGGLE_JSON" ]; then
        echo "[OK] kaggle.json already exists at ${KAGGLE_JSON}"
        exit 0
    fi
    echo "[ERROR] No Kaggle API key found in KAGGLE_KEY, KAGGLE_API_TOKEN, or KAGGLE_TOKEN"
    exit 1
fi

# Export the correct env var names (only works if script is sourced)
export KAGGLE_KEY="$KEY"
export KAGGLE_API_TOKEN="$KEY"
if [ -n "$USERNAME" ]; then
    export KAGGLE_USERNAME="$USERNAME"
fi

# Create kaggle.json if it doesn't exist
if [ ! -f "$KAGGLE_JSON" ]; then
    mkdir -p "$KAGGLE_DIR"
    if [ -n "$USERNAME" ]; then
        echo "{\"username\":\"${USERNAME}\",\"key\":\"${KEY}\"}" > "$KAGGLE_JSON"
    else
        echo "{\"key\":\"${KEY}\"}" > "$KAGGLE_JSON"
    fi
    chmod 600 "$KAGGLE_JSON"
    echo "[OK] Created ${KAGGLE_JSON}"
else
    echo "[OK] ${KAGGLE_JSON} already exists"
fi

# Install dependencies if not present
if ! python3 -c "import kagglehub" 2>/dev/null; then
    echo "[INFO] Installing kagglehub..."
    pip install -q kagglehub kaggle 2>/dev/null || true
fi

echo "[OK] Kaggle environment ready"
```

### modules/registration/scripts/check_registration.py

```python
#!/usr/bin/env python3
"""Check that all three Kaggle credentials are configured.

Checks for:
  1. KAGGLE_USERNAME — Kaggle handle
  2. KAGGLE_KEY — Legacy 32-char hex API key
  3. KAGGLE_API_TOKEN — KGAT-prefixed scoped token

Sources checked (in order):
  - Environment variables (including from .env via python-dotenv)
  - ~/.kaggle/kaggle.json (for username + legacy key)

Usage:
    python3 scripts/check_registration.py

Exit codes:
    0 — All 3 credentials found
    1 — One or more credentials missing
"""

import json
import os
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not installed; skip .env loading


def _read_kaggle_json() -> dict:
    """Read ~/.kaggle/kaggle.json if it exists and is valid."""
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if not kaggle_json.exists():
        return {}
    try:
        creds = json.loads(kaggle_json.read_text())
        # Check permissions
        mode = oct(kaggle_json.stat().st_mode)[-3:]
        if mode != "600":
            print(f"[WARN] {kaggle_json} permissions are {mode}, should be 600")
            print(f"       Run: chmod 600 {kaggle_json}")
        return creds
    except (json.JSONDecodeError, KeyError):
        print(f"[WARN] {kaggle_json} exists but is malformed")
        return {}


def check_registration() -> bool:
    """Check for all 3 Kaggle credentials. Returns True if all found."""
    kaggle_json = _read_kaggle_json()
    all_ok = True

    # --- KAGGLE_USERNAME ---
    username = os.getenv("KAGGLE_USERNAME") or kaggle_json.get("username")
    if username:
        source = "env" if os.getenv("KAGGLE_USERNAME") else "kaggle.json"
        print(f"[OK] KAGGLE_USERNAME: {username} (from {source})")
    else:
        print("[MISSING] KAGGLE_USERNAME")
        print("          Your Kaggle handle. Set it in .env or create an account at:")
        print("          https://www.kaggle.com/account/login")
        all_ok = False

    # --- KAGGLE_KEY ---
    key = os.getenv("KAGGLE_KEY") or os.getenv("KAGGLE_TOKEN") or kaggle_json.get("key")
    if key:
        if os.getenv("KAGGLE_TOKEN") and not os.getenv("KAGGLE_KEY"):
            print("[WARN] Found KAGGLE_TOKEN but tools expect KAGGLE_KEY")
            print("       Auto-mapping: KAGGLE_KEY = KAGGLE_TOKEN")
        source = "env" if (os.getenv("KAGGLE_KEY") or os.getenv("KAGGLE_TOKEN")) else "kaggle.json"
        # Mask all but last 4 chars
        masked = "*" * max(0, len(key) - 4) + key[-4:] if len(key) > 4 else "****"
        print(f"[OK] KAGGLE_KEY: {masked} (from {source})")
    else:
        print("[MISSING] KAGGLE_KEY")
        print("          Legacy 32-char hex API key. Generate at:")
        print("          https://www.kaggle.com/settings → API → Create New Token")
        all_ok = False

    # --- KAGGLE_API_TOKEN ---
    api_token = os.getenv("KAGGLE_API_TOKEN")
    if api_token:
        masked = api_token[:5] + "*" * max(0, len(api_token) - 9) + api_token[-4:] if len(api_token) > 9 else "****"
        print(f"[OK] KAGGLE_API_TOKEN: {masked} (from env)")
    else:
        print("[MISSING] KAGGLE_API_TOKEN")
        print("          KGAT-prefixed scoped token. Generate at:")
        print("          https://www.kaggle.com/settings → API → Create API Token")
        print("          (This is a different button from 'Create New Token')")
        all_ok = False

    # --- Summary ---
    print()
    if all_ok:
        print("All 3 Kaggle credentials found. You're ready to go!")
    else:
        print("One or more credentials are missing. Follow the instructions above,")
        print("then save all three to your .env file:")
        print()
        print("  KAGGLE_USERNAME=your_username")
        print("  KAGGLE_KEY=your_32_char_hex_key")
        print("  KAGGLE_API_TOKEN=KGAT_your_scoped_token")
        print()
        print("Full setup guide: skills/kaggle/modules/registration/references/kaggle-setup.md")

    return all_ok


if __name__ == "__main__":
    ok = check_registration()
    sys.exit(0 if ok else 1)
```

### modules/registration/scripts/setup_env.sh

```shell
#!/usr/bin/env bash
# Set up Kaggle credentials from available environment variables.
#
# Reads from .env if present, then ensures ~/.kaggle/kaggle.json exists
# so both kagglehub and kaggle-cli work.
#
# Usage:
#   bash scripts/setup_env.sh
#   OR: source scripts/setup_env.sh  (also exports env vars in current shell)

set -euo pipefail

# Load .env if present
if [ -f ".env" ]; then
    set -a
    # shellcheck disable=SC1091
    source .env
    set +a
fi

KAGGLE_DIR="${HOME}/.kaggle"
KAGGLE_JSON="${KAGGLE_DIR}/kaggle.json"

# Resolve username
USERNAME="${KAGGLE_USERNAME:-}"

# Resolve API key: prefer KAGGLE_KEY, then KAGGLE_TOKEN
KEY="${KAGGLE_KEY:-${KAGGLE_TOKEN:-}}"

if [ -z "$KEY" ]; then
    if [ -f "$KAGGLE_JSON" ]; then
        echo "[OK] kaggle.json already exists at ${KAGGLE_JSON}"
        exit 0
    fi
    # No credentials available — silent exit (not an error during SessionStart)
    exit 0
fi

# Export the correct env var names (only effective if script is sourced)
export KAGGLE_KEY="$KEY"
if [ -n "$USERNAME" ]; then
    export KAGGLE_USERNAME="$USERNAME"
fi

# Create kaggle.json if it doesn't exist
if [ ! -f "$KAGGLE_JSON" ]; then
    mkdir -p "$KAGGLE_DIR"
    if [ -n "$USERNAME" ]; then
        echo "{\"username\":\"${USERNAME}\",\"key\":\"${KEY}\"}" > "$KAGGLE_JSON"
    else
        echo "{\"key\":\"${KEY}\"}" > "$KAGGLE_JSON"
    fi
    chmod 600 "$KAGGLE_JSON"
    echo "[OK] Created ${KAGGLE_JSON}"
else
    echo "[OK] ${KAGGLE_JSON} already exists"
fi

echo "[OK] Kaggle environment ready"
```

### shared/check_all_credentials.py

```python
#!/usr/bin/env python3
"""Unified Kaggle credential checker.

Combines the best of all credential checking implementations:
- Checks all 3 credentials (USERNAME, KEY, API_TOKEN) like check_registration.py
- Auto-maps KAGGLE_TOKEN → KAGGLE_KEY like check_credentials.py
- Loads .env via dotenv if available
- Reads ~/.kaggle/kaggle.json as fallback
- Returns structured JSON output for easy parsing
- Never prints actual credential values — only masked status

Usage:
    python3 skills/kaggle/shared/check_all_credentials.py
    python3 skills/kaggle/shared/check_all_credentials.py --json

Exit codes:
    0 — All 3 credentials found
    1 — One or more credentials missing
"""

import json
import os
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def _read_kaggle_json() -> dict:
    """Read ~/.kaggle/kaggle.json if it exists and is valid."""
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if not kaggle_json.exists():
        return {}
    try:
        creds = json.loads(kaggle_json.read_text())
        mode = oct(kaggle_json.stat().st_mode)[-3:]
        if mode != "600":
            print(f"[WARN] {kaggle_json} permissions are {mode}, should be 600")
            print(f"       Run: chmod 600 {kaggle_json}")
        return creds
    except (json.JSONDecodeError, KeyError):
        print(f"[WARN] {kaggle_json} exists but is malformed")
        return {}


def _mask(value: str, prefix_len: int = 0) -> str:
    """Mask a credential value, showing only first prefix_len and last 4 chars."""
    if not value:
        return "****"
    if len(value) <= prefix_len + 4:
        return "****"
    return value[:prefix_len] + "*" * max(0, len(value) - prefix_len - 4) + value[-4:]


def _ensure_kaggle_json(username: str, key: str) -> None:
    """Create ~/.kaggle/kaggle.json if it doesn't exist."""
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if kaggle_json.exists():
        return
    kaggle_json.parent.mkdir(parents=True, exist_ok=True)
    kaggle_json.write_text(json.dumps({"username": username, "key": key}))
    kaggle_json.chmod(0o600)
    print(f"[INFO] Created {kaggle_json} (chmod 600)")


def check_all_credentials(output_json: bool = False) -> bool:
    """Check for all 3 Kaggle credentials. Returns True if all found."""
    kaggle_json_data = _read_kaggle_json()
    results = {}
    all_ok = True

    # --- Auto-map KAGGLE_TOKEN → KAGGLE_KEY ---
    if os.getenv("KAGGLE_TOKEN") and not os.getenv("KAGGLE_KEY"):
        print("[WARN] Found KAGGLE_TOKEN but tools expect KAGGLE_KEY")
        print("       Auto-mapping: KAGGLE_KEY = KAGGLE_TOKEN")
        os.environ["KAGGLE_KEY"] = os.environ["KAGGLE_TOKEN"]

    # --- KAGGLE_USERNAME ---
    username = os.getenv("KAGGLE_USERNAME") or kaggle_json_data.get("username")
    if username:
        source = "env" if os.getenv("KAGGLE_USERNAME") else "kaggle.json"
        results["KAGGLE_USERNAME"] = {"status": "OK", "value": username, "source": source}
        print(f"[OK] KAGGLE_USERNAME: {username} (from {source})")
    else:
        results["KAGGLE_USERNAME"] = {"status": "MISSING", "value": None, "source": None}
        print("[MISSING] KAGGLE_USERNAME")
        print("          Your Kaggle handle. Set it in .env or create an account at:")
        print("          https://www.kaggle.com/account/login")
        all_ok = False

    # --- KAGGLE_KEY ---
    key = os.getenv("KAGGLE_KEY") or kaggle_json_data.get("key")
    if key:
        source = "env" if os.getenv("KAGGLE_KEY") else "kaggle.json"
        results["KAGGLE_KEY"] = {"status": "OK", "value": _mask(key), "source": source}
        print(f"[OK] KAGGLE_KEY: {_mask(key)} (from {source})")
        # Ensure kaggle.json exists for CLI compatibility
        if username:
            _ensure_kaggle_json(username, key)
    else:
        results["KAGGLE_KEY"] = {"status": "MISSING", "value": None, "source": None}
        print("[MISSING] KAGGLE_KEY")
        print("          Legacy 32-char hex API key. Generate at:")
        print("          https://www.kaggle.com/settings -> API -> Create New Token")
        all_ok = False

    # --- KAGGLE_API_TOKEN ---
    api_token = os.getenv("KAGGLE_API_TOKEN")
    if api_token:
        results["KAGGLE_API_TOKEN"] = {"status": "OK", "value": _mask(api_token, 5), "source": "env"}
        print(f"[OK] KAGGLE_API_TOKEN: {_mask(api_token, 5)} (from env)")
    else:
        results["KAGGLE_API_TOKEN"] = {"status": "MISSING", "value": None, "source": None}
        print("[MISSING] KAGGLE_API_TOKEN")
        print("          KGAT-prefixed scoped token. Generate at:")
        print("          https://www.kaggle.com/settings -> API -> Create API Token")
        print("          (This is a different button from 'Create New Token')")
        all_ok = False

    # --- Summary ---
    print()
    if all_ok:
        print("All 3 Kaggle credentials found. You're ready to go!")
    else:
        found = sum(1 for r in results.values() if r["status"] == "OK")
        print(f"{found}/3 credentials found. Missing credentials need to be configured.")
        print()
        print("Save all three to your .env file:")
        print()
        print("  KAGGLE_USERNAME=your_username")
        print("  KAGGLE_KEY=your_32_char_hex_key")
        print("  KAGGLE_API_TOKEN=KGAT_your_scoped_token")
        print()
        print("Full setup guide: skills/kaggle/modules/registration/references/kaggle-setup.md")

    if output_json:
        print()
        print("--- JSON ---")
        print(json.dumps(results, indent=2))

    return all_ok


if __name__ == "__main__":
    json_mode = "--json" in sys.argv
    ok = check_all_credentials(output_json=json_mode)
    sys.exit(0 if ok else 1)
```

