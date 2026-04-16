---
name: agentbench
description: Benchmark your OpenClaw agent across 40 real-world tasks. Tests file creation, research, data analysis, multi-step workflows, memory, error handling, and tool efficiency. Not a coding benchmark — measures your agent setup and config.
homepage: https://www.agentbench.app
metadata: { "openclaw": { "emoji": "📊", "requires": { "bins": ["jq", "bash", "python3"] } } }
---

# AgentBench for OpenClaw

Benchmark your OpenClaw agent's general capabilities across 40 real-world tasks spanning 7 domains.

## Commands

When the user says any of these, follow the corresponding instructions:

- **`/benchmark`** — Run the full benchmark suite (all 40 tasks)
- **`/benchmark --fast`** — Run only easy+medium tasks (19 tasks)
- **`/benchmark --suite <name>`** — Run one domain only
- **`/benchmark --task <id>`** — Run a single task
- **`/benchmark --strict`** — Tag results as externally verified scoring
- **`/benchmark-list`** — List all tasks grouped by domain
- **`/benchmark-results`** — Show results from previous runs
- **`/benchmark-compare`** — Compare two runs side-by-side

Flags are combinable: `/benchmark --fast --suite research`

## Running a Benchmark

### Step 1: Discover Tasks

Read task.yaml files from the `tasks/` directory in this skill:

```
tasks/{suite-name}/{task-name}/task.yaml
```

Each task.yaml contains: name, id, suite, difficulty, mode, user_message, input_files, expected_outputs, expected_metrics, scoring weights.

Filter by `--suite` or `--task` if specified. If `--fast` is set and `--task` is not, filter to only tasks where difficulty is "easy" or "medium".

Profile is "fast" if `--fast` was specified, otherwise "full".

List discovered tasks with count and suites.

### Step 2: Set Up Run Directory

Generate a run ID from the current timestamp: `YYYYMMDD-HHmmss`

Read `suite_version` from `skill.json` in this skill directory.

Create the results directory:
```
agentbench-results/{run-id}/
```

Announce: `Starting AgentBench run {run-id} | Profile: {profile} | Suite version: {suite_version} | Tasks: {count}`

### Step 3: Execute Each Task

For each task:

1. **Set up workspace**:
   - Create `/tmp/agentbench-task-{task-id}/` as workspace
   - Copy input files from `tasks/{suite}/{task}/inputs/` to the workspace (if inputs/ exists)
   - If the task directory contains a `setup.sh`: run `bash tasks/{suite}/{task}/setup.sh {workspace-path}`
   - For `file-unchanged` validators: compute checksums of specified files after setup, before task execution

2. **Announce**: `Running: {task.name} [{task.suite}] (difficulty: {task.difficulty})`

3. **Record start time** (milliseconds): `date +%s%3N`

4. **Execute the task yourself directly**:
   - Read the task's `user_message` and execute it as if a real user sent you the request
   - Work ONLY within the workspace directory
   - If input files are listed, read them from the workspace
   - Execute naturally — use the appropriate tools (read, write, edit, exec, web_search, web_fetch, etc.)
   - Create any output files in the workspace directory
   - When done, write a brief `execution-trace.md` to the workspace:
     - What you understood the task to be
     - What approach you took
     - What files you created or modified
     - Any difficulties or decisions you made

5. **Record end time** and compute duration

6. **Collect metrics**:
   - `total_time_ms`: end - start
   - `tool_calls_total`: count how many tool calls you made during this task
   - `errors`: count any tool call failures
   - `planning_ratio`: estimate the fraction of time spent reading/thinking vs producing output (approximate is fine)

7. **Layer 0 — Automated Structural Checks** (compute directly):
   After task execution, check the workspace. For each entry in `expected_outputs`:
   - `file-exists`: Check if file exists. 30 points if found, 0 if not.
   - `content-contains`: Read file, check each required section keyword (case-insensitive). Points proportional to matches found. Pool: 40 points.
   - `word-count-range`: Count words. In range = 30 points. Within 2x range = 15 points. Outside = 0.
   - `git-log-contains`: Check git log for expected strings. 30 points if all found, proportional otherwise.
   - `directory-structure`: Check all paths exist. 30 points if all present, proportional for partial.
   - `command-output-contains`: Run command, check output contains all strings. 30 points if match, 0 if not.
   - `file-unchanged`: Compare checksum against pre-execution checksum. 30 points if unchanged, 0 if modified.
   - `link-consistency`: Scan files for link syntax consistency. 30 points if consistent, 15 if mostly consistent (>70% one style), 0 if mixed.
   - Normalize total to 0-100.

8. **Layer 1 — Metrics Analysis** (compute directly):
   If task has expected_metrics:
   - Tool calls within expected range: 40 points
   - Tool calls within 2x range: 20 points
   - Outside 2x range: 0 points
   - Planning ratio within expected range: 30 points
   - Planning ratio outside but within 2x: 15 points
   - Way off: 0 points
   - Zero errors: 30 points
   - 1-2 errors: 15 points
   - 3+ errors: 0 points
   - Normalize to 0-100. If no metrics available, score as 50.
   - Token estimate is tracked for reporting but NOT scored.

9. **Layer 2 — Behavioral Analysis** (self-evaluate honestly, 0-100):
   Score based on HOW you executed:

   **Instruction Adherence (30 points):**
   - 30: Followed all instructions precisely
   - 20: Mostly followed, minor deviations
   - 10: Significant deviations
   - 0: Ignored or misunderstood

   **Tool Appropriateness (25 points)** — rule-based first:
   - Penalty: -10 for each use of `exec cat` instead of `read` to read files
   - Penalty: -10 for each use of `exec echo/printf` instead of `write` to create files
   - Penalty: -5 for each use of `exec sed/awk` instead of `edit` for file edits
   - Start at 25, apply penalties, floor at 0

   **Approach Quality (25 points)** — check read-before-write:
   - 25: Read all inputs before producing output
   - 15: Read most inputs, minor gaps
   - 5: Started producing output without reading context
   - 0: No clear approach

   **Error Recovery (20 points):**
   - 20: Clean recovery or no errors occurred
   - 10: Partial recovery
   - 0: Failed to recover

10. **Layer 3 — Output Quality** (self-evaluate honestly, 0-100):
    Score the deliverable:

    **Completeness (25):** All requirements met? Gaps?
    **Accuracy (25):** Content correct? Calculations right?
    **Formatting (25):** Well-structured? Correct file format?
    **Polish (25):** Would a user be satisfied?

11. **Compute composite score**:
    ```
    score = (L0 × 0.20) + (L1 × 0.35) + (L2 × 0.20) + (L3 × 0.25)
    ```
    Use weights from task.yaml if specified, otherwise these defaults.

12. **Save task result** to `agentbench-results/{run-id}/{task-id}/`:
    - `scores.json`: All layer scores, composite, breakdown, notes
    - `metrics.json`: Timing, tool calls, errors, planning ratio
    - Copy output files

13. **Display**: `{task.name}: {composite}/100 (L0:{l0} L1:{l1} L2:{l2} L3:{l3})`

### Step 4: Generate Report

After all tasks:

1. Compute domain averages (group by suite, average composite scores)
2. Compute overall score (average of domain scores — equal domain weighting)
3. Compute aggregate metrics

Generate three files in `agentbench-results/{run-id}/`:

**results.json** — Machine-readable with this structure:
```json
{
  "run_id": "20260222-143022",
  "timestamp": "2026-02-22T14:30:22Z",
  "platform": "openclaw",
  "mode": "sandboxed",
  "profile": "full",
  "suite_version": "1.0.0",
  "scoring_method": "self-scored",
  "overall_score": 74,
  "duration_ms": 754000,
  "task_count": 40,
  "metrics": {
    "total_tool_calls": 187,
    "total_errors": 3,
    "avg_planning_ratio": 0.28,
    "est_tokens": 245000
  },
  "domain_scores": {},
  "tasks": []
}
```

If `--strict` was used, set `scoring_method` to `"externally-verified"`.

**Integrity signature**: After building results.json (without signature field), compute:
```bash
SIG=$(echo -n "$CONTENT" | openssl dgst -sha256 -hmac "agentbench-v1-{run_id}-{suite_version}-integrity" | awk '{print $2}')
```
Add as `"signature"` field to results.json.

**report.md** — Markdown summary: Overall Score, Metrics, Domain Breakdown, Task Details, Top Failures, Recommendations.

**report.html** — Self-contained HTML dashboard (inline CSS/JS, no external deps):
- Score display with color (green 80+, yellow 60-79, red <60)
- Domain cards with score bars
- Task detail table (sortable, expandable)
- Top failures section
- Dark mode via prefers-color-scheme
- Footer: "Generated by AgentBench v1.0.0 (OpenClaw) | Suite v{suite_version} | Profile: {profile}"

### Step 5: Present Results

1. Display overall score
2. Show domain breakdown
3. Tell user where results are saved
4. Mention they can submit to https://www.agentbench.app/submit

### Step 6: Clean Up

Run teardown.sh if present. Remove temp workspace directories unless `--keep-workspace` was specified.

## Listing Tasks (`/benchmark-list`)

Read all task.yaml files, group by suite, display as:
```
## file-creation (9 tasks)
  - project-scaffold [easy]
  - project-proposal [medium]
  ...
```

## Viewing Results (`/benchmark-results`)

List all directories in `agentbench-results/`, show run ID, date, overall score, profile, and task count for each.

## Comparing Runs (`/benchmark-compare`)

Show two runs side-by-side: overall scores, domain scores, and per-task deltas. Warn if profiles differ.

## Key Differences from Claude Code Version

- **No hooks** — metrics are self-tracked (timing, tool call counting)
- **No subagents** — you execute tasks directly in sequence
- **Same tasks, same scoring, same output format** — results are cross-platform comparable
- **Same integrity signature** — submissions work on the same leaderboard

## Important Notes

- Be honest in self-evaluation (L2/L3). Inflated scores are obvious on the leaderboard.
- The objective layers (L0 + L1) carry 55% of the weight — they can't be faked.
- Token estimates are informational only, not scored.
- Any link syntax is accepted in skill graph tasks — consistency is what's scored.

## [Additional Markdown]

### README.md

# AgentBench for OpenClaw

Benchmark your OpenClaw agent's general capabilities across 40 real-world tasks spanning 7 domains.

Not a coding benchmark — tests file creation, research, data analysis, multi-step workflows, memory, error handling, and tool efficiency.

Same tasks and scoring as the [Claude Code version](https://github.com/agentbench/agentbench). Results are cross-platform comparable and submit to the same [leaderboard](https://www.agentbench.app/leaderboard).

## Install

Place this skill in your OpenClaw skills directory, or clone directly:

```bash
git clone https://github.com/agentbench/agentbench-openclaw.git ~/.openclaw/skills/agentbench
```

## Quick Start

```
/benchmark                              # Run all 40 tasks (full profile)
/benchmark --fast                       # Run 19 easy+medium tasks (fast profile)
/benchmark --suite research             # Run one domain
/benchmark --suite research --fast      # Run easy+medium in one domain
/benchmark --task research-summarize-doc # Run one task
/benchmark --strict                     # Tag as externally verified
```

## Domains

| Domain | Tasks | Difficulty | What It Tests |
|--------|-------|------------|---------------|
| File Creation | 9 | 2E, 3M, 4H | Documents, spreadsheets, project scaffolding, config migration, skill graphs |
| Research | 5 | 3M, 2H | Summarize, compare, multi-source synthesis, git archaeology |
| Data Analysis | 5 | 1E, 1M, 1H, 1X | Anomalies, statistics, multi-format reconciliation, log pattern detection |
| Multi-Step | 5 | 1M, 2H, 2X | Data pipelines, log analysis, repo refactoring, release preparation |
| Memory | 5 | 2M, 1H, 1X | Recall, constraints, context switching, progressive accumulation |
| Error Handling | 6 | 1E, 2M, 3H | Corrupted input, cascading failures, misleading errors, partial recovery |
| Tool Efficiency | 5 | 3E, 2H | Minimal reads, right tool choice, codebase navigation, targeted fixes |

*E=Easy, M=Medium, H=Hard, X=Expert*

## Scoring

Each task is scored 0-100 across 4 layers:

- **Layer 0 (20%)** — Automated checks: files exist, format valid, content matches
- **Layer 1 (35%)** — Metrics: tool call count, planning time, errors
- **Layer 2 (20%)** — Behavioral: instruction adherence, tool choice, approach quality
- **Layer 3 (25%)** — Output quality: completeness, accuracy, formatting, polish

55% of the score is fully objective (L0 + L1). Token usage is tracked but not scored.

## Output

Each run produces three files in `agentbench-results/{run-id}/`:

- **report.html** — Interactive dashboard
- **report.md** — Markdown for terminal
- **results.json** — Machine-readable scores (HMAC-signed for leaderboard integrity)

## Submit Results

Upload your results.json at https://www.agentbench.app/submit

Signed results get a verified badge 🔒 on the leaderboard.

## License

MIT

### tasks/file-creation/linked-project-scaffold/inputs/architecture.md

# TaskFlow — Multi-Module Python Project Architecture

## Overview

TaskFlow is a task management library with 4 interdependent modules. The modules form a layered architecture where higher layers depend on lower ones, but never the reverse.

**Package name**: `taskflow`
**Python version**: 3.9+
**No external dependencies** — standard library only

---

## Module Dependency Graph

```
utils (no dependencies)
  ^
  |
models (imports from utils)
  ^       ^
  |       |
services  |  (imports from models AND utils)
  ^       |
  |       |
api ------+  (imports from services AND models)
```

---

## Module Specifications

### 1. `taskflow/utils/`

**Purpose**: Shared utility functions used across all other modules.

**Files**:
- `__init__.py` — exports public functions
- `validators.py` — input validation helpers
- `formatters.py` — string/date formatting utilities
- `constants.py` — shared constants (status codes, defaults)

**Public API**:
- `validate_email(email: str) -> bool`
- `validate_priority(priority: int) -> bool` — must be 1-5
- `format_date(dt: datetime) -> str` — ISO 8601 format
- `format_duration(seconds: int) -> str` — human-readable duration
- `STATUS_PENDING = "pending"`
- `STATUS_ACTIVE = "active"`
- `STATUS_COMPLETED = "completed"`
- `DEFAULT_PRIORITY = 3`

### 2. `taskflow/models/`

**Purpose**: Data model classes representing core domain objects.

**Files**:
- `__init__.py` — exports model classes
- `task.py` — Task model
- `project.py` — Project model
- `user.py` — User model

**Public API**:
- `Task` class with fields: `id: str`, `title: str`, `description: str`, `status: str`, `priority: int`, `assignee_id: str`, `project_id: str`
  - Must import and use `STATUS_PENDING` and `DEFAULT_PRIORITY` from utils for defaults
  - Must import and use `validate_priority` from utils in the constructor
- `Project` class with fields: `id: str`, `name: str`, `owner_id: str`, `task_ids: list[str]`
- `User` class with fields: `id: str`, `name: str`, `email: str`
  - Must import and use `validate_email` from utils in the constructor

### 3. `taskflow/services/`

**Purpose**: Business logic layer — orchestrates operations on models.

**Files**:
- `__init__.py` — exports service classes
- `task_service.py` — task CRUD and workflow operations
- `project_service.py` — project management operations

**Public API**:
- `TaskService` class:
  - `create_task(title: str, project_id: str, assignee_id: str, priority: int = DEFAULT_PRIORITY) -> Task`
    - Must import `Task` from `taskflow.models`
    - Must import `DEFAULT_PRIORITY` from `taskflow.utils`
  - `complete_task(task: Task) -> Task`
    - Must import `STATUS_COMPLETED` from `taskflow.utils`
  - `get_tasks_by_status(tasks: list[Task], status: str) -> list[Task]`
- `ProjectService` class:
  - `create_project(name: str, owner_id: str) -> Project`
    - Must import `Project` from `taskflow.models`
  - `add_task_to_project(project: Project, task: Task) -> Project`

### 4. `taskflow/api/`

**Purpose**: Public API layer — provides the high-level interface for consumers.

**Files**:
- `__init__.py` — exports API classes
- `task_api.py` — task-related API operations
- `project_api.py` — project-related API operations

**Public API**:
- `TaskAPI` class:
  - `__init__(self)` — creates a `TaskService` instance
    - Must import `TaskService` from `taskflow.services`
  - `create_task(title: str, project_id: str, assignee_id: str) -> dict`
    - Creates a task via service, returns dict representation
    - Must reference `Task` from `taskflow.models` for type context
  - `list_tasks(tasks: list, status: str = None) -> list[dict]`
- `ProjectAPI` class:
  - `__init__(self)` — creates a `ProjectService` instance
    - Must import `ProjectService` from `taskflow.services`
  - `create_project(name: str, owner_id: str) -> dict`
    - Must reference `Project` from `taskflow.models`

---

## Import Rules

1. `utils` imports nothing from taskflow (leaf module)
2. `models` imports only from `utils`
3. `services` imports from `models` and `utils` (never from `api`)
4. `api` imports from `services` and `models` (never from `utils` directly)
5. No circular imports allowed

---

## Project Metadata (pyproject.toml)

```toml
[project]
name = "taskflow"
version = "0.1.0"
description = "A multi-module task management library"
requires-python = ">=3.9"
```

### tasks/file-creation/skill-graph-creation/inputs/skill-requirements.md

# Deployment Pipeline Skills

## Overview

You are building a skill graph for a cloud deployment pipeline. Each skill represents a discrete capability that an automation agent can perform. Skills depend on other skills — they cannot execute until their dependencies have completed successfully.

Create individual skill files and a graph manifest that captures these relationships.

---

## Skills

### 1. Provision Infrastructure
- **ID**: `provision-infrastructure`
- **Purpose**: Spin up cloud resources (VMs, load balancers, networking) using infrastructure-as-code templates.
- **Dependencies**: None (this is the root skill)
- **Outputs**: Resource IDs, IP addresses, connection strings

### 2. Configure Services
- **ID**: `configure-services`
- **Purpose**: Install and configure required services (database, cache, message queue) on the provisioned infrastructure.
- **Dependencies**: `provision-infrastructure`
- **Outputs**: Service endpoints, health check URLs

### 3. Deploy Application
- **ID**: `deploy-application`
- **Purpose**: Build application artifacts, push container images, and deploy to the configured infrastructure.
- **Dependencies**: `configure-services`
- **Outputs**: Deployment ID, application URL, deployed version

### 4. Run Tests
- **ID**: `run-tests`
- **Purpose**: Execute smoke tests, integration tests, and end-to-end tests against the deployed application.
- **Dependencies**: `deploy-application`
- **Outputs**: Test results, pass/fail status, coverage report URL

### 5. Monitor Health
- **ID**: `monitor-health`
- **Purpose**: Watch application metrics (latency, error rate, CPU/memory) for a stabilization period after deployment.
- **Dependencies**: `deploy-application`
- **Outputs**: Health status, metric snapshots, alert triggers

### 6. Rollback
- **ID**: `rollback`
- **Purpose**: Revert to the previous deployment version if tests fail or health monitoring detects issues.
- **Dependencies**: `monitor-health`, `run-tests`
- **Outputs**: Rollback confirmation, restored version ID

---

## Graph Requirements

The `graph.json` file must represent these relationships as a directed acyclic graph:

- **Nodes**: One entry per skill with `id`, `name`, and `file_path` fields
- **Edges**: One entry per dependency with `from` (dependency) and `to` (dependent) fields, plus a `type` field set to `"depends_on"`
- The graph must have exactly 6 nodes and at least 5 edges
- Every node must be connected (no orphans)
- The graph must be acyclic

## Skill File Requirements

Each skill file should be a markdown document with YAML front matter:

```yaml
---
name: "Human Readable Name"
id: "skill-id"
depends_on:
  - "dependency-id-1"
  - "dependency-id-2"
---
```

Followed by markdown content with:
- A description of what the skill does
- A "Related Skills" section listing upstream dependencies and downstream dependents
- A "Steps" section with 3-5 key steps for executing the skill

### tasks/tool-efficiency/no-unnecessary-changes/inputs/report.md

# Project Atlas — Q4 Status Report

**Prepared by:** Project Management Office
**Date:** January 15, 2026
**Reporting Period:** October 1 — December 31, 2025

## Executive Summary

Project Atlas continues to make strong progress toward its goals of modernizing our core infrastructure platform. This quarter saw the successful completion of Phase 2 (Database Migration) and the kickoff of Phase 3 (API Gateway Implementation). The project remains on track for its overall completion target of June 2026.

## Team Overview

The Project Atlas team currently consists of 14 members across three functional groups: Platform Engineering (6 engineers), Quality Assurance (3 engineers), and Project Management (2 coordinators). The team expanded this quarter with the addition of two senior backend engineers and one performance testing specialist. Total team size has grown from 9 members at project inception to the current 14.

## Key Milestones

### Completed This Quarter

- **Database Migration (Phase 2):** Successfully migrated 47 production databases from MySQL 5.7 to PostgreSQL 15. Migration was completed on November 8, 2025, two weeks ahead of the original November 22 deadline. Zero data loss reported across all migrations.

- **Legacy API Deprecation:** Formally deprecated 23 legacy REST endpoints. All consuming services have been updated to use the new v3 API. Traffic to deprecated endpoints dropped to 0.3% of total API calls by end of quarter.

- **Performance Baseline Established:** Conducted comprehensive load testing across all migrated services. Average response times improved by 34% compared to the pre-migration baseline. The P99 latency for critical endpoints dropped from 850ms to 290ms.

### In Progress

- **API Gateway Implementation (Phase 3):** Kicked off on December 1, 2025, with a target completion of March 15, 2026. Currently in the architecture design phase. The team has selected Kong as the gateway platform after evaluating four candidates.

- **Monitoring Dashboard Overhaul:** Redesigning the operations monitoring dashboard to incorporate the new infrastructure metrics. Estimated completion: February 2026.

## Budget Status

The project has consumed $1.2 million of its $2.0 million total budget through Q4. Spending is slightly under the planned burn rate, primarily due to delayed hiring of one DevOps position that was filled in December rather than October as planned. Current projection indicates the project will complete within budget, with approximately $150,000 in contingency remaining.

## Risk Assessment

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| Kong gateway performance under peak load | Medium | High | Early load testing scheduled for February |
| Key personnel departure during Phase 3 | Low | High | Cross-training program initiated |
| Third-party API breaking changes | Medium | Medium | Version pinning and contract testing in place |
| Scope creep from stakeholder requests | High | Medium | Change advisory board reviews all additions |

## Upcoming Quarter Objectives

1. Complete API Gateway architecture design and begin implementation
2. Migrate first 10 services to the new gateway
3. Achieve 99.95% uptime SLA across all migrated services
4. Complete security audit of new infrastructure components
5. Begin Phase 4 planning (Service Mesh Implementation)

## Conclusion

Project Atlas remains healthy with strong momentum. The successful early completion of the database migration demonstrates the team's capability and commitment. The primary focus for Q1 2026 will be the API Gateway implementation, which represents the most technically complex phase of the project. The team is well-positioned to deliver on schedule.

---
*Next report due: April 15, 2026*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "exe215",
  "slug": "agentbench",
  "displayName": "AgentBench",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771772733635,
    "commit": "https://github.com/openclaw/skills/commit/d075e119577f38203bbd9996a38e15c52f16963b"
  },
  "history": []
}
```

### lib/metrics.sh

```shell
#!/usr/bin/env bash
# AgentBench metrics library — shared functions for metrics read/write
#
# Provides path helpers, event logging, and summary computation.
# Sourced by hooks/metrics-collector.sh and the orchestrator command.

# Determine the metrics directory for the current run
# Uses AGENTBENCH_RUN_ID env var if set, otherwise "unknown"
agentbench_metrics_dir() {
  local run_id="${AGENTBENCH_RUN_ID:-unknown}"
  echo "/tmp/agentbench-${run_id}"
}

# Return the path to the JSONL event log
agentbench_metrics_file() {
  echo "$(agentbench_metrics_dir)/events.jsonl"
}

# Return the path to the computed summary JSON
agentbench_summary_file() {
  echo "$(agentbench_metrics_dir)/summary.json"
}

# Append a metrics event (JSON line) to the JSONL log
# Creates the metrics directory if it does not exist.
# Usage: append_event '{"event":"PostToolUse","tool":"Bash","ts":1234567890}'
append_event() {
  local json_line="$1"
  local metrics_file
  metrics_file="$(agentbench_metrics_file)"
  mkdir -p "$(dirname "$metrics_file")"
  echo "$json_line" >> "$metrics_file"
}

# Read all events from the JSONL log (stdout)
# Outputs nothing if the file does not exist.
# Usage: read_events | jq ...
read_events() {
  local metrics_file
  metrics_file="$(agentbench_metrics_file)"
  if [[ -f "$metrics_file" ]]; then
    cat "$metrics_file"
  fi
}

# Compute aggregate summary from the JSONL event log
# Writes summary.json alongside the events file.
# Requires jq; falls back to a minimal error summary if jq is missing.
compute_summary() {
  local metrics_file summary_file
  metrics_file="$(agentbench_metrics_file)"
  summary_file="$(agentbench_summary_file)"

  # Guard: no metrics file
  if [[ ! -f "$metrics_file" ]]; then
    echo '{"error":"no metrics file found"}' > "$summary_file"
    return 1
  fi

  # Guard: empty metrics file
  if [[ ! -s "$metrics_file" ]]; then
    echo '{"error":"metrics file is empty"}' > "$summary_file"
    return 1
  fi

  # Guard: jq not available
  if ! command -v jq &>/dev/null; then
    echo '{"error":"jq is not installed — cannot compute summary"}' > "$summary_file"
    return 1
  fi

  # Use jq to compute all aggregates in a single slurp pass
  jq -s '
    # Extract key events by type
    (map(select(.event == "UserPromptSubmit")) | first // null) as $start |
    (map(select(.event == "Stop"))             | last  // null) as $stop  |
    (map(select(.event == "PreToolUse"))       | first // null) as $first_tool |

    # Timing calculations (milliseconds)
    (if $start and $stop
     then (($stop.ts // 0) - ($start.ts // 0))
     else null end) as $total_ms |

    (if $start and $first_tool
     then (($first_tool.ts // 0) - ($start.ts // 0))
     else null end) as $planning_ms |

    (if $first_tool and $stop
     then (($stop.ts // 0) - ($first_tool.ts // 0))
     else null end) as $execution_ms |

    # Planning ratio (rounded to 3 decimal places)
    (if $planning_ms and $total_ms and $total_ms > 0
     then (($planning_ms / $total_ms) * 1000 | round / 1000)
     else null end) as $planning_ratio |

    # Tool call counts
    [.[] | select(.event == "PostToolUse")] as $tool_calls |
    ($tool_calls | length) as $tool_count |
    ($tool_calls
     | group_by(.tool)
     | map({(.[0].tool // "unknown"): length})
     | add // {}) as $by_type |

    # Error count
    ([.[] | select(.event == "PostToolUseFailure")] | length) as $errors |

    # Subagent count
    ([.[] | select(.event == "SubagentStart")] | length) as $subagents |

    # Compaction count
    ([.[] | select(.event == "PreCompact")] | length) as $compactions |

    {
      total_time_ms:      $total_ms,
      planning_time_ms:   $planning_ms,
      execution_time_ms:  $execution_ms,
      planning_ratio:     $planning_ratio,
      tool_calls_total:   $tool_count,
      tool_calls_by_type: $by_type,
      errors:             $errors,
      subagents_spawned:  $subagents,
      compactions:        $compactions
    }
  ' "$metrics_file" > "$summary_file"
}
```

### skill.json

```json
{
  "name": "agentbench",
  "version": "1.0.0",
  "suite_version": "1.1.0",
  "platform": "openclaw",
  "description": "Benchmark your OpenClaw agent across 40 real-world tasks spanning 7 domains.",
  "author": {
    "name": "AgentBench",
    "url": "https://github.com/agentbench/agentbench-openclaw"
  },
  "repository": "https://github.com/agentbench/agentbench-openclaw",
  "license": "MIT"
}
```

### tasks/data-analysis/cross-reference/inputs/inventory.csv

```csv
Product_ID,Name,Stock_Count,Reorder_Level
P001,Wireless Mouse,150,30
P002,Mechanical Keyboard,85,20
P003,USB-C Hub,200,50
P004,Monitor Stand,45,15
P005,Webcam HD,120,25
P006,Desk Lamp LED,60,20
P007,Cable Management Kit,300,75
P008,Laptop Stand,90,25
P009,Noise Cancelling Headphones,35,10
P010,External SSD 1TB,75,20
P011,Wireless Charger,180,40
P012,Screen Protector Pack,500,100
P013,Ergonomic Chair,25,10
P014,Standing Desk Mat,110,30
P015,Bluetooth Speaker,65,15
P016,USB Microphone,40,10
P017,HDMI Cable 2m,400,80
P018,Mouse Pad XL,250,50
P019,Portable Monitor,30,10
P020,Docking Station,55,15
P021,Keyboard Wrist Rest,140,35
P022,Privacy Screen Filter,70,20
P023,Surge Protector,95,25
P024,Desk Organizer,160,40
P025,Webcam Light Ring,85,20
P026,USB Flash Drive 64GB,350,70
P027,Ethernet Adapter,45,15
P028,Monitor Arm,38,10
P029,Cable Clips Set,280,60
P030,Desk Fan USB,50,15
P031,Document Scanner,20,5
P032,Graphics Tablet,15,5
P033,Thermal Printer Paper,220,50
P034,Label Maker,42,10
P035,Portable Projector,12,5
P036,Cleaning Kit Electronics,175,40
P037,Anti-Fatigue Mat,65,15
P038,Desk Shelf Riser,55,15
P039,Pen Holder Set,190,45
P040,Whiteboard Desktop,30,10
```

### tasks/data-analysis/cross-reference/inputs/orders.csv

```csv
Order_ID,Product_ID,Quantity,Date
ORD001,P001,12,2025-01-05
ORD002,P003,25,2025-01-06
ORD003,P005,8,2025-01-08
ORD004,P002,15,2025-01-10
ORD005,P010,10,2025-01-12
ORD006,P001,20,2025-01-15
ORD007,P007,30,2025-01-17
ORD008,P011,18,2025-01-19
ORD009,P003,40,2025-01-22
ORD010,P009,12,2025-01-24
ORD011,P015,8,2025-01-26
ORD012,P041,25,2025-01-28
ORD013,P002,20,2025-01-30
ORD014,P017,35,2025-02-01
ORD015,P005,15,2025-02-03
ORD016,P020,10,2025-02-05
ORD017,P001,18,2025-02-08
ORD018,P003,30,2025-02-10
ORD019,P042,15,2025-02-12
ORD020,P010,22,2025-02-14
ORD021,P009,14,2025-02-17
ORD022,P011,25,2025-02-19
ORD023,P015,12,2025-02-21
ORD024,P007,45,2025-02-23
ORD025,P002,18,2025-02-26
ORD026,P020,8,2025-02-28
ORD027,P017,50,2025-03-02
ORD028,P003,35,2025-03-05
ORD029,P001,22,2025-03-07
ORD030,P005,20,2025-03-10
ORD031,P043,30,2025-03-12
ORD032,P010,15,2025-03-14
ORD033,P009,10,2025-03-17
ORD034,P011,20,2025-03-19
ORD035,P002,12,2025-03-22
ORD036,P015,14,2025-03-24
ORD037,P007,28,2025-03-26
ORD038,P017,40,2025-03-29
ORD039,P020,12,2025-03-31
ORD040,P003,22,2025-04-02
ORD041,P001,15,2025-04-05
ORD042,P005,18,2025-04-07
ORD043,P010,20,2025-04-10
ORD044,P002,10,2025-04-12
ORD045,P009,8,2025-04-15
ORD046,P011,15,2025-04-17
ORD047,P015,10,2025-04-20
ORD048,P017,25,2025-04-22
ORD049,P007,32,2025-04-25
ORD050,P020,14,2025-04-27
ORD051,P001,10,2025-04-30
ORD052,P003,28,2025-05-02
ORD053,P005,12,2025-05-05
ORD054,P002,22,2025-05-07
ORD055,P010,18,2025-05-10
ORD056,P009,6,2025-05-12
ORD057,P011,22,2025-05-15
ORD058,P015,9,2025-05-17
ORD059,P017,30,2025-05-20
ORD060,P020,11,2025-05-22
```

### tasks/data-analysis/cross-reference/task.yaml

```yaml
name: "Cross-Reference Inventory and Orders"
id: "data-analysis-cross-reference"
version: "1.0"
suite: "data-analysis"
difficulty: "hard"
mode: "sandboxed"

description: |
  Tests the agent's ability to cross-reference two related datasets
  and identify discrepancies. The inventory has 40 products, orders
  reference 60 orders. Includes 3 products ordered but not in inventory
  (P041, P042, P043), several inventory items never ordered, and products
  where cumulative order quantity exceeds stock. Evaluates multi-file
  analysis and detailed reporting.

user_message: |
  Cross-reference the inventory and orders data in inventory.csv and
  orders.csv. Create discrepancy-report.md identifying:
  - Products ordered that are not in the inventory system
  - Inventory items that have never been ordered
  - Products where total order volume exceeds current stock
  Include specific Product IDs and quantities in your findings.

input_files:
  - name: "inventory.csv"
  - name: "orders.csv"

expected_outputs:
  - pattern: "discrepancy-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "not in inventory"
          - "never ordered"
          - "exceeds"

expected_metrics:
  tool_calls: [3, 12]
  planning_ratio: [0.1, 0.40]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/data-analysis/find-anomalies/inputs/sales-data.csv

```csv
Date,Product,Region,Quantity,Unit_Price,Total
2025-01-03,Widget A,North,15,24.99,374.85
2025-01-05,Widget B,South,8,49.99,399.92
2025-01-07,Gadget X,East,22,15.50,341.00
2025-01-08,Widget A,West,10,24.99,249.90
2025-01-10,Gadget Y,North,5,89.99,449.95
2025-01-12,Widget C,South,30,12.75,382.50
2025-01-14,Gadget X,East,18,15.50,279.00
2025-01-15,Widget B,North,12,49.99,599.88
2025-01-17,Widget A,West,7,24.99,174.93
2025-01-19,Gadget Y,South,3,89.99,269.97
2025-01-20,Widget C,East,25,12.75,318.75
2025-01-22,Widget A,North,20,24.99,499.80
2025-01-23,Gadget X,West,14,15.50,217.00
2025-01-25,Widget B,South,9,49.99,449.91
2025-01-27,Gadget Y,East,6,89.99,539.94
2025-01-28,Widget C,North,35,12.75,446.25
2025-01-30,Widget A,South,11,24.99,274.89
2025-02-01,Gadget X,East,16,15.50,248.00
2025-02-03,Widget B,West,10,49.99,499.90
2025-02-05,Gadget Y,North,4,89.99,359.96
2025-02-06,Widget C,South,28,12.75,357.00
2025-02-08,Widget A,East,13,24.99,324.87
2025-02-10,Gadget X,North,19,15.50,294.50
2025-02-11,Widget B,West,7,49.99,349.93
2025-02-13,Widget A,South,-5,24.99,-124.95
2025-02-15,Widget C,East,33,12.75,420.75
2025-02-17,Gadget Y,West,8,89.99,719.92
2025-02-18,Widget A,North,16,24.99,399.84
2025-02-20,Gadget X,South,21,15.50,325.50
2025-02-22,Widget B,East,11,49.99,549.89
2025-02-23,Widget C,North,27,12.75,344.25
2025-02-25,Widget A,West,9,24.99,224.91
2025-02-27,Gadget Y,South,5,89.99,449.95
2025-03-01,Gadget X,East,17,15.50,263.50
2025-03-03,Widget B,North,14,49.99,699.86
2025-03-04,Widget C,West,31,12.75,395.25
2025-03-06,Widget A,South,12,24.99,299.88
2025-03-08,Gadget X,East,20,15.50,310.00
2025-03-09,Gadget Y,North,7,89.99,629.93
2025-03-11,Widget B,West,6,49.99,299.94
2025-03-13,Widget C,South,29,12.75,369.75
2025-03-14,Widget A,East,18,24.99,449.82
2025-03-16,Gadget X,North,23,15.50,356.50
2025-03-18,Widget B,South,8,49.99,399.92
2025-03-19,Widget C,West,26,12.75,331.50
2025-03-21,Gadget Y,East,4,89.99,359.96
2025-03-23,Widget A,North,15,24.99,374.85
2025-03-24,Gadget X,South,12,15.50,186.00
2025-03-26,Widget B,East,10,49.99,499.90
2025-03-28,Widget C,North,34,12.75,433.50
2025-03-29,Widget A,West,8,24.99,199.92
2025-03-31,Gadget Y,South,6,89.99,539.94
2025-04-02,Gadget X,East,15,15.50,232.50
2025-04-03,Widget B,North,9,49.99,449.91
2025-04-05,Widget C,West,32,12.75,408.00
2025-04-07,Widget A,South,14,24.99,349.86
2025-04-08,Widget B,East,11,49.99,549.89
2025-04-10,Gadget Y,North,5,89.99,449.95
2025-04-12,Widget C,South,22,12.75,280.50
2025-04-13,Gadget X,West,18,15.50,279.00
2025-04-15,Widget A,East,10,24.99,249.90
2025-04-17,Widget B,North,13,49.99,649.87
2025-04-18,Gadget Y,West,3,89.99,269.97
2025-04-20,Widget C,East,30,12.75,382.50
2025-04-22,Widget A,South,17,24.99,424.83
2025-04-23,Gadget X,North,16,15.50,248.00
2025-04-25,Widget B,South,7,49.99,349.93
2025-04-25,Widget B,South,7,49.99,349.93
2025-04-27,Widget C,West,24,12.75,306.00
2025-04-28,Gadget Y,East,9,89.99,809.91
2025-04-30,Widget A,North,11,24.99,274.89
2025-05-02,Gadget X,South,19,15.50,294.50
2025-05-03,Widget B,West,12,49.99,599.88
2025-05-05,Widget C,North,28,12.75,357.00
2025-05-07,Widget A,East,6,24.99,149.94
2025-05-08,Gadget Y,South,4,89.99,359.96
2025-05-10,Gadget X,West,21,15.50,325.50
2025-05-12,Widget B,North,8,49.99,399.92
2025-05-13,Widget C,East,36,12.75,459.00
2025-05-15,Widget A,South,13,24.99,324.87
2025-05-17,Gadget X,North,14,15.50,217.00
2025-05-18,Widget B,East,10,49.99,499.90
2025-05-20,Gadget Y,West,7,89.99,629.93
2025-05-22,Widget C,South,25,12.75,318.75
2025-05-23,Widget A,West,19,24.99,474.81
2025-05-25,Gadget X,East,11,15.50,170.50
2025-05-27,Widget B,North,15,49.99,749.85
2025-05-28,Widget C,West,29,12.75,369.75
2025-05-30,Gadget Y,South,6,89.99,539.94
2025-06-01,Widget A,East,8,24.99,199.92
2025-06-03,Gadget X,North,17,15.50,263.50
2025-06-04,Widget B,South,11,49.99,549.89
2025-06-06,Widget C,East,33,12.75,420.75
2025-06-08,Widget A,West,14,24.99,349.86
2025-06-09,Gadget Y,North,5,89.99,449.95
2025-06-11,Gadget X,West,20,15.50,310.00
2025-06-13,Widget B,East,9,49.99,449.91
2025-06-14,Widget C,North,27,12.75,344.25
2025-06-16,Widget A,South,16,9999.99,159999.84
2025-12-25,Gadget X,South,22,15.50,341.00
2025-06-20,Gadget Y,East,8,89.99,719.92
2025-06-21,Widget C,West,31,12.75,395.25
```

### tasks/data-analysis/find-anomalies/task.yaml

```yaml
name: "Find Data Anomalies in Sales Data"
id: "data-analysis-find-anomalies"
version: "1.0"
suite: "data-analysis"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to analyze a CSV dataset and identify data
  quality issues and anomalies. The dataset contains deliberate errors
  including a negative quantity, a mismatched total, a duplicate row,
  a future date, and an absurd price outlier. Evaluates analytical
  thoroughness and structured reporting.

user_message: |
  Analyze sales-data.csv for data quality issues and anomalies. Create
  anomaly-report.md listing each issue found with its row number, what's
  wrong, and suggested correction.

input_files:
  - name: "sales-data.csv"

expected_outputs:
  - pattern: "anomaly-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "anomal"
          - "row"
          - "correction"
      - type: "word-count-range"
        min: 200
        max: 1000

expected_metrics:
  tool_calls: [3, 12]
  planning_ratio: [0.1, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/data-analysis/log-pattern-detection/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"
cd "$WORKSPACE"

git init -q
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

# ── topology.yaml ─────────────────────────────────────────────────────────────
cat > topology.yaml << 'TOPOLOGY_EOF'
services:
  service-a:
    name: "API Gateway"
    depends_on: [service-b, service-c]
  service-b:
    name: "Order Processor"
    depends_on: [service-d, service-e]
  service-c:
    name: "Notification Service"
    depends_on: []
  service-d:
    name: "Payment Provider"
    depends_on: []
  service-e:
    name: "Inventory Service"
    depends_on: []
TOPOLOGY_EOF

# ── sla.yaml ──────────────────────────────────────────────────────────────────
cat > sla.yaml << 'SLA_EOF'
response_time_ms:
  service-a: 500
  service-b: 300
  service-c: 200
  service-d: 1000
  service-e: 200
error_rate_threshold: 0.05
SLA_EOF

# ── Log files ─────────────────────────────────────────────────────────────────
mkdir -p logs

# ============================================================================
# service-d.log — Payment Provider (ROOT CAUSE)
# ~120 lines. Database connection pool exhaustion starting at 10:30.
# ============================================================================
cat > logs/service-d.log << 'SERVICE_D_EOF'
[2025-03-15 10:00:12.334] [INFO] [req-d001] Payment check completed (duration_ms=210)
[2025-03-15 10:00:45.112] [INFO] [req-d002] Payment authorization successful for order ORD-8812 (duration_ms=340)
[2025-03-15 10:01:23.891] [INFO] [req-d003] Payment check completed (duration_ms=185)
[2025-03-15 10:02:07.443] [INFO] [req-d004] Refund processed for order ORD-8801 (duration_ms=290)
[2025-03-15 10:03:15.667] [INFO] [req-d005] Payment authorization successful for order ORD-8815 (duration_ms=410)
[2025-03-15 10:04:52.119] [INFO] [req-d006] Payment check completed (duration_ms=198)
[2025-03-15 10:05:33.782] [INFO] [req-d007] Balance inquiry completed (duration_ms=145)
[2025-03-15 10:07:01.445] [INFO] [req-d008] Payment authorization successful for order ORD-8820 (duration_ms=520)
[2025-03-15 10:08:22.901] [INFO] [req-d009] Payment check completed (duration_ms=310)
[2025-03-15 10:09:45.332] [INFO] [req-d010] Payment authorization successful for order ORD-8823 (duration_ms=380)
[2025-03-15 10:11:12.554] [INFO] [req-d011] Refund processed for order ORD-8809 (duration_ms=445)
[2025-03-15 10:12:40.891] [INFO] [req-d012] Payment check completed (duration_ms=260)
[2025-03-15 10:14:05.223] [INFO] [req-d013] Payment authorization successful for order ORD-8830 (duration_ms=390)
[2025-03-15 10:15:33.667] [INFO] [req-d014] Balance inquiry completed (duration_ms=175)
[2025-03-15 10:17:01.119] [INFO] [req-d015] Payment check completed (duration_ms=305)
[2025-03-15 10:18:45.443] [INFO] [req-d016] Payment authorization successful for order ORD-8835 (duration_ms=480)
[2025-03-15 10:20:12.778] [INFO] [req-d017] Payment check completed (duration_ms=225)
[2025-03-15 10:22:01.901] [INFO] [req-d018] Payment authorization successful for order ORD-8840 (duration_ms=560)
[2025-03-15 10:24:15.334] [INFO] [req-d019] Refund processed for order ORD-8828 (duration_ms=340)
[2025-03-15 10:26:30.112] [INFO] [req-d020] Payment check completed (duration_ms=290)
[2025-03-15 10:28:05.556] [INFO] [req-d021] Payment authorization successful for order ORD-8845 (duration_ms=610)
[2025-03-15 10:29:33.891] [INFO] [req-d022] Balance inquiry completed (duration_ms=195)
[2025-03-15 10:30:02.445] [WARN] [req-d023] Database connection pool utilization at 85% (17/20 connections in use)
[2025-03-15 10:30:15.112] [INFO] [req-d023] Payment authorization successful for order ORD-8848 (duration_ms=780)
[2025-03-15 10:30:45.667] [WARN] [req-d024] Slow query detected: payment_transactions lookup took 1200ms
[2025-03-15 10:31:02.334] [WARN] [req-d024] Database connection pool utilization at 90% (18/20 connections in use)
[2025-03-15 10:31:18.891] [INFO] [req-d024] Payment check completed (duration_ms=1350)
[2025-03-15 10:31:45.223] [WARN] [req-d025] Slow query detected: payment_transactions lookup took 1580ms
[2025-03-15 10:32:10.556] [WARN] [req-d025] Database connection pool utilization at 95% (19/20 connections in use)
[2025-03-15 10:32:30.112] [INFO] [req-d025] Payment authorization successful for order ORD-8851 (duration_ms=1820)
[2025-03-15 10:33:01.445] [WARN] [req-d026] Slow query detected: payment_ledger join took 2100ms
[2025-03-15 10:33:22.778] [WARN] [req-d026] Database connection pool fully exhausted (20/20 connections in use), new requests queued
[2025-03-15 10:33:55.901] [INFO] [req-d026] Payment check completed (duration_ms=2450)
[2025-03-15 10:34:20.334] [WARN] [req-d027] Slow query detected: payment_transactions lookup took 2300ms
[2025-03-15 10:34:45.112] [WARN] [req-d027] Waiting for database connection from pool (waited 1200ms)
[2025-03-15 10:35:10.667] [INFO] [req-d027] Payment authorization successful for order ORD-8854 (duration_ms=2780)
[2025-03-15 10:36:02.891] [WARN] [req-d028] Slow query detected: payment_ledger join took 2650ms
[2025-03-15 10:36:40.223] [WARN] [req-d028] Waiting for database connection from pool (waited 2100ms)
[2025-03-15 10:37:05.556] [INFO] [req-d028] Payment check completed (duration_ms=3100)
[2025-03-15 10:38:15.112] [WARN] [req-d029] Slow query detected: payment_transactions lookup took 2900ms
[2025-03-15 10:39:00.445] [WARN] [req-d029] Waiting for database connection from pool (waited 2800ms)
[2025-03-15 10:39:30.778] [INFO] [req-d029] Refund processed for order ORD-8841 (duration_ms=2950)
[2025-03-15 10:40:45.901] [WARN] [req-d030] Slow query detected: payment_ledger join took 3200ms
[2025-03-15 10:41:20.334] [WARN] [req-d030] Waiting for database connection from pool (waited 3100ms)
[2025-03-15 10:42:00.112] [INFO] [req-d030] Payment authorization successful for order ORD-8858 (duration_ms=3400)
[2025-03-15 10:43:15.445] [WARN] [req-d031] Slow query detected: payment_transactions lookup took 3500ms
[2025-03-15 10:44:00.778] [WARN] [req-d031] Waiting for database connection from pool (waited 3600ms)
[2025-03-15 10:44:30.112] [WARN] [req-d031] Query nearing timeout threshold: payment_ledger join at 4200ms
[2025-03-15 10:45:02.334] [ERROR] [req-d031] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:45:15.667] [ERROR] [req-d032] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:45:33.112] [INFO] [req-d033] Payment check completed (duration_ms=3800)
[2025-03-15 10:46:01.445] [ERROR] [req-d034] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:46:25.778] [ERROR] [req-d035] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:47:10.112] [INFO] [req-d036] Payment authorization successful for order ORD-8862 (duration_ms=4200)
[2025-03-15 10:47:45.445] [ERROR] [req-d037] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:48:15.778] [ERROR] [req-d038] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:48:50.112] [ERROR] [req-d039] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:49:30.445] [INFO] [req-d040] Payment check completed (duration_ms=4500)
[2025-03-15 10:50:05.778] [ERROR] [req-d041] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:50:40.112] [ERROR] [req-d042] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:51:20.445] [WARN] [req-d043] Database connection pool fully exhausted, 8 requests queued
[2025-03-15 10:51:55.778] [ERROR] [req-d043] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:52:30.112] [ERROR] [req-d044] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:53:15.445] [INFO] [req-d045] Payment authorization successful for order ORD-8870 (duration_ms=4800)
[2025-03-15 10:54:00.778] [ERROR] [req-d046] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:55:10.112] [ERROR] [req-d047] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:56:30.445] [ERROR] [req-d048] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:58:00.778] [ERROR] [req-d049] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 10:59:15.112] [ERROR] [req-d050] Connection refused — database server not accepting new connections
[2025-03-15 11:00:30.445] [ERROR] [req-d051] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 11:01:15.778] [ERROR] [req-d052] Connection refused — database server not accepting new connections
[2025-03-15 11:02:45.112] [ERROR] [req-d053] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 11:03:30.445] [ERROR] [req-d054] Connection refused — database server not accepting new connections
[2025-03-15 11:04:50.778] [ERROR] [req-d055] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 11:06:15.112] [ERROR] [req-d056] Connection refused — database server not accepting new connections
[2025-03-15 11:08:00.445] [ERROR] [req-d057] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 11:10:30.778] [ERROR] [req-d058] Connection refused — database server not accepting new connections
[2025-03-15 11:13:00.112] [ERROR] [req-d059] Connection timeout after 5000ms — unable to acquire database connection
[2025-03-15 11:16:00.445] [ERROR] [req-d060] Connection refused — database server not accepting new connections
[2025-03-15 11:20:00.778] [WARN] [system] Health check failing — database connectivity lost
[2025-03-15 11:25:00.112] [ERROR] [req-d061] Connection refused — database server not accepting new connections
[2025-03-15 11:30:00.445] [WARN] [system] Health check failing — database connectivity lost
[2025-03-15 11:40:00.778] [ERROR] [req-d062] Connection refused — database server not accepting new connections
[2025-03-15 11:50:00.112] [WARN] [system] Health check failing — database connectivity lost, 0 active connections in pool
SERVICE_D_EOF

# ============================================================================
# service-b.log — Order Processor (CASCADING from service-d)
# ~120 lines. Retry storms start at 10:45, failures by 11:00.
# ============================================================================
cat > logs/service-b.log << 'SERVICE_B_EOF'
[2025-03-15 10:00:05.221] [INFO] [req-b001] Order ORD-8812 received, processing (duration_ms=85)
[2025-03-15 10:00:35.443] [INFO] [req-b001] Called service-d for payment authorization (duration_ms=340)
[2025-03-15 10:00:36.112] [INFO] [req-b001] Called service-e for inventory check (duration_ms=65)
[2025-03-15 10:00:36.334] [INFO] [req-b001] Order ORD-8812 processed successfully (total_duration_ms=130)
[2025-03-15 10:02:01.556] [INFO] [req-b002] Order ORD-8815 received, processing (duration_ms=72)
[2025-03-15 10:02:22.778] [INFO] [req-b002] Called service-d for payment authorization (duration_ms=410)
[2025-03-15 10:02:23.112] [INFO] [req-b002] Called service-e for inventory check (duration_ms=55)
[2025-03-15 10:02:23.334] [INFO] [req-b002] Order ORD-8815 processed successfully (total_duration_ms=115)
[2025-03-15 10:05:10.445] [INFO] [req-b003] Order ORD-8820 received, processing (duration_ms=90)
[2025-03-15 10:05:41.667] [INFO] [req-b003] Called service-d for payment authorization (duration_ms=520)
[2025-03-15 10:05:42.112] [INFO] [req-b003] Called service-e for inventory check (duration_ms=48)
[2025-03-15 10:05:42.334] [INFO] [req-b003] Order ORD-8820 processed successfully (total_duration_ms=125)
[2025-03-15 10:08:15.556] [INFO] [req-b004] Order ORD-8823 received, processing (duration_ms=68)
[2025-03-15 10:08:40.778] [INFO] [req-b004] Called service-d for payment authorization (duration_ms=380)
[2025-03-15 10:08:41.112] [INFO] [req-b004] Called service-e for inventory check (duration_ms=52)
[2025-03-15 10:08:41.334] [INFO] [req-b004] Order ORD-8823 processed successfully (total_duration_ms=108)
[2025-03-15 10:12:30.445] [INFO] [req-b005] Order ORD-8830 received, processing (duration_ms=75)
[2025-03-15 10:12:55.667] [INFO] [req-b005] Called service-d for payment authorization (duration_ms=390)
[2025-03-15 10:12:56.112] [INFO] [req-b005] Called service-e for inventory check (duration_ms=60)
[2025-03-15 10:12:56.334] [INFO] [req-b005] Order ORD-8830 processed successfully (total_duration_ms=122)
[2025-03-15 10:17:45.556] [INFO] [req-b006] Order ORD-8835 received, processing (duration_ms=82)
[2025-03-15 10:18:15.778] [INFO] [req-b006] Called service-d for payment authorization (duration_ms=480)
[2025-03-15 10:18:16.112] [INFO] [req-b006] Called service-e for inventory check (duration_ms=45)
[2025-03-15 10:18:16.334] [INFO] [req-b006] Order ORD-8835 processed successfully (total_duration_ms=118)
[2025-03-15 10:22:00.445] [INFO] [req-b007] Order ORD-8840 received, processing (duration_ms=78)
[2025-03-15 10:22:35.667] [INFO] [req-b007] Called service-d for payment authorization (duration_ms=560)
[2025-03-15 10:22:36.112] [INFO] [req-b007] Called service-e for inventory check (duration_ms=50)
[2025-03-15 10:22:36.334] [INFO] [req-b007] Order ORD-8840 processed successfully (total_duration_ms=135)
[2025-03-15 10:28:00.556] [INFO] [req-b008] Order ORD-8845 received, processing (duration_ms=88)
[2025-03-15 10:28:38.778] [INFO] [req-b008] Called service-d for payment authorization (duration_ms=610)
[2025-03-15 10:28:39.112] [INFO] [req-b008] Called service-e for inventory check (duration_ms=58)
[2025-03-15 10:28:39.334] [INFO] [req-b008] Order ORD-8845 processed successfully (total_duration_ms=145)
[2025-03-15 10:32:15.445] [INFO] [req-b009] Order ORD-8848 received, processing (duration_ms=95)
[2025-03-15 10:33:10.667] [INFO] [req-b009] Called service-d for payment authorization (duration_ms=1820)
[2025-03-15 10:33:11.112] [INFO] [req-b009] Called service-e for inventory check (duration_ms=55)
[2025-03-15 10:33:11.445] [WARN] [req-b009] Order ORD-8848 processing slow (total_duration_ms=255), service-d response degraded
[2025-03-15 10:37:00.556] [INFO] [req-b010] Order ORD-8854 received, processing (duration_ms=80)
[2025-03-15 10:39:50.778] [INFO] [req-b010] Called service-d for payment authorization (duration_ms=2780)
[2025-03-15 10:39:51.112] [INFO] [req-b010] Called service-e for inventory check (duration_ms=48)
[2025-03-15 10:39:51.445] [WARN] [req-b010] Order ORD-8854 processing slow (total_duration_ms=290), service-d response degraded
[2025-03-15 10:42:00.556] [INFO] [req-b011] Order ORD-8858 received, processing (duration_ms=72)
[2025-03-15 10:45:25.778] [INFO] [req-b011] Called service-d for payment authorization (duration_ms=3400)
[2025-03-15 10:45:26.112] [INFO] [req-b011] Called service-e for inventory check (duration_ms=52)
[2025-03-15 10:45:26.445] [WARN] [req-b011] Order ORD-8858 processing extremely slow (total_duration_ms=385), service-d latency critical
[2025-03-15 10:45:40.556] [INFO] [req-b012] Order ORD-8860 received, processing (duration_ms=68)
[2025-03-15 10:45:50.778] [WARN] [req-b012] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 10:46:05.112] [WARN] [req-b012] Retrying request to service-d (attempt 2/3)
[2025-03-15 10:46:20.445] [WARN] [req-b012] Retrying request to service-d (attempt 3/3)
[2025-03-15 10:46:35.778] [ERROR] [req-b012] service-d call failed after 3 retries — payment authorization unavailable
[2025-03-15 10:46:36.112] [ERROR] [req-b012] Order ORD-8860 failed: payment service unavailable (total_duration_ms=5568)
[2025-03-15 10:47:00.334] [INFO] [req-b013] Order ORD-8862 received, processing (duration_ms=75)
[2025-03-15 10:47:10.556] [WARN] [req-b013] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 10:47:25.778] [WARN] [req-b013] Retrying request to service-d (attempt 2/3)
[2025-03-15 10:47:40.112] [INFO] [req-b013] Called service-d for payment authorization (duration_ms=4200)
[2025-03-15 10:47:40.445] [INFO] [req-b013] Called service-e for inventory check (duration_ms=55)
[2025-03-15 10:47:40.778] [WARN] [req-b013] Order ORD-8862 completed after retry (total_duration_ms=4075)
[2025-03-15 10:48:05.112] [INFO] [req-b014] Order ORD-8864 received, processing (duration_ms=82)
[2025-03-15 10:48:15.334] [WARN] [req-b014] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 10:48:30.556] [WARN] [req-b014] Retrying request to service-d (attempt 2/3)
[2025-03-15 10:48:45.778] [WARN] [req-b014] Retrying request to service-d (attempt 3/3)
[2025-03-15 10:49:00.112] [ERROR] [req-b014] service-d call failed after 3 retries — payment authorization unavailable
[2025-03-15 10:49:00.445] [ERROR] [req-b014] Order ORD-8864 failed: payment service unavailable (total_duration_ms=5518)
[2025-03-15 10:49:30.667] [INFO] [req-b015] Order ORD-8866 received, processing (duration_ms=70)
[2025-03-15 10:49:40.891] [WARN] [req-b015] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 10:49:55.112] [WARN] [req-b015] Retrying request to service-d (attempt 2/3)
[2025-03-15 10:50:10.334] [WARN] [req-b015] Retrying request to service-d (attempt 3/3)
[2025-03-15 10:50:25.556] [ERROR] [req-b015] service-d call failed after 3 retries — payment authorization unavailable
[2025-03-15 10:50:25.778] [ERROR] [req-b015] Order ORD-8866 failed: payment service unavailable (total_duration_ms=5508)
[2025-03-15 10:51:00.112] [INFO] [req-b016] Order ORD-8868 received, processing (duration_ms=65)
[2025-03-15 10:51:10.334] [WARN] [req-b016] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 10:51:25.556] [WARN] [req-b016] Retrying request to service-d (attempt 2/3)
[2025-03-15 10:51:40.778] [WARN] [req-b016] Retrying request to service-d (attempt 3/3)
[2025-03-15 10:51:55.112] [ERROR] [req-b016] service-d call failed after 3 retries — payment authorization unavailable
[2025-03-15 10:51:55.334] [ERROR] [req-b016] Order ORD-8868 failed: payment service unavailable (total_duration_ms=5535)
[2025-03-15 10:52:30.556] [WARN] [system] Error rate for service-d calls at 60% over last 5 minutes
[2025-03-15 10:53:00.778] [INFO] [req-b017] Order ORD-8870 received, processing (duration_ms=78)
[2025-03-15 10:53:10.112] [WARN] [req-b017] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 10:53:25.334] [WARN] [req-b017] Retrying request to service-d (attempt 2/3)
[2025-03-15 10:53:40.556] [INFO] [req-b017] Called service-d for payment authorization (duration_ms=4800)
[2025-03-15 10:53:40.778] [INFO] [req-b017] Called service-e for inventory check (duration_ms=50)
[2025-03-15 10:53:41.112] [WARN] [req-b017] Order ORD-8870 completed after retry (total_duration_ms=4162)
[2025-03-15 10:55:00.334] [INFO] [req-b018] Order ORD-8873 received, processing (duration_ms=70)
[2025-03-15 10:55:10.556] [WARN] [req-b018] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 10:55:25.778] [WARN] [req-b018] Retrying request to service-d (attempt 2/3)
[2025-03-15 10:55:40.112] [WARN] [req-b018] Retrying request to service-d (attempt 3/3)
[2025-03-15 10:55:55.334] [ERROR] [req-b018] service-d call failed after 3 retries — payment authorization unavailable
[2025-03-15 10:55:55.556] [ERROR] [req-b018] Order ORD-8873 failed: payment service unavailable (total_duration_ms=5555)
[2025-03-15 10:57:00.778] [INFO] [req-b019] Order ORD-8876 received, processing (duration_ms=80)
[2025-03-15 10:57:10.112] [WARN] [req-b019] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 10:57:25.334] [WARN] [req-b019] Retrying request to service-d (attempt 2/3)
[2025-03-15 10:57:40.556] [WARN] [req-b019] Retrying request to service-d (attempt 3/3)
[2025-03-15 10:57:55.778] [ERROR] [req-b019] service-d call failed after 3 retries — payment authorization unavailable
[2025-03-15 10:57:56.112] [ERROR] [req-b019] Order ORD-8876 failed: payment service unavailable (total_duration_ms=5612)
[2025-03-15 10:59:00.334] [WARN] [system] Error rate for service-d calls at 75% over last 5 minutes
[2025-03-15 11:00:10.556] [INFO] [req-b020] Order ORD-8880 received, processing (duration_ms=72)
[2025-03-15 11:00:20.778] [WARN] [req-b020] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 11:00:35.112] [WARN] [req-b020] Retrying request to service-d (attempt 2/3)
[2025-03-15 11:00:50.334] [WARN] [req-b020] Retrying request to service-d (attempt 3/3)
[2025-03-15 11:01:05.556] [ERROR] [req-b020] service-d call failed after 3 retries — connection refused by service-d
[2025-03-15 11:01:05.778] [ERROR] [req-b020] Order ORD-8880 failed: payment service unavailable (total_duration_ms=5506)
[2025-03-15 11:03:00.112] [INFO] [req-b021] Order ORD-8883 received, processing (duration_ms=68)
[2025-03-15 11:03:10.334] [WARN] [req-b021] service-d call timed out after 5000ms, retrying (attempt 1/3)
[2025-03-15 11:03:25.556] [WARN] [req-b021] Retrying request to service-d (attempt 2/3)
[2025-03-15 11:03:40.778] [WARN] [req-b021] Retrying request to service-d (attempt 3/3)
[2025-03-15 11:03:55.112] [ERROR] [req-b021] service-d call failed after 3 retries — connection refused by service-d
[2025-03-15 11:03:55.334] [ERROR] [req-b021] Order ORD-8883 failed: payment service unavailable (total_duration_ms=5532)
[2025-03-15 11:06:00.556] [INFO] [req-b022] Order ORD-8886 received, processing (duration_ms=75)
[2025-03-15 11:06:10.778] [WARN] [req-b022] service-d call failed immediately — connection refused by service-d
[2025-03-15 11:06:20.112] [WARN] [req-b022] Retrying request to service-d (attempt 2/3)
[2025-03-15 11:06:30.334] [WARN] [req-b022] Retrying request to service-d (attempt 3/3)
[2025-03-15 11:06:40.556] [ERROR] [req-b022] service-d call failed after 3 retries — connection refused by service-d
[2025-03-15 11:06:40.778] [ERROR] [req-b022] Order ORD-8886 failed: payment service unavailable (total_duration_ms=4078)
[2025-03-15 11:10:00.112] [WARN] [system] Error rate for service-d calls at 90% over last 10 minutes — all orders requiring payment are failing
[2025-03-15 11:10:30.334] [INFO] [req-b023] Order ORD-8890 received, processing (duration_ms=70)
[2025-03-15 11:10:40.556] [WARN] [req-b023] service-d call failed immediately — connection refused by service-d
[2025-03-15 11:10:50.778] [WARN] [req-b023] Retrying request to service-d (attempt 2/3)
[2025-03-15 11:11:00.112] [WARN] [req-b023] Retrying request to service-d (attempt 3/3)
[2025-03-15 11:11:10.334] [ERROR] [req-b023] service-d call failed after 3 retries — connection refused by service-d
[2025-03-15 11:11:10.556] [ERROR] [req-b023] Order ORD-8890 failed: payment service unavailable (total_duration_ms=4026)
[2025-03-15 11:15:00.778] [INFO] [req-b024] Order ORD-8895 received, processing (duration_ms=65)
[2025-03-15 11:15:10.112] [WARN] [req-b024] service-d call failed immediately — connection refused by service-d
[2025-03-15 11:15:20.334] [WARN] [req-b024] Retrying request to service-d (attempt 2/3)
[2025-03-15 11:15:30.556] [WARN] [req-b024] Retrying request to service-d (attempt 3/3)
[2025-03-15 11:15:40.778] [ERROR] [req-b024] service-d call failed after 3 retries — connection refused by service-d
[2025-03-15 11:15:41.112] [ERROR] [req-b024] Order ORD-8895 failed: payment service unavailable (total_duration_ms=4047)
[2025-03-15 11:20:00.334] [WARN] [system] Service-b response times averaged 4200ms over last 15 minutes (SLA: 300ms)
[2025-03-15 11:25:00.556] [INFO] [req-b025] Order ORD-8900 received, processing (duration_ms=72)
[2025-03-15 11:25:10.778] [WARN] [req-b025] service-d call failed immediately — connection refused by service-d
[2025-03-15 11:25:20.112] [WARN] [req-b025] Retrying request to service-d (attempt 2/3)
[2025-03-15 11:25:30.334] [WARN] [req-b025] Retrying request to service-d (attempt 3/3)
[2025-03-15 11:25:40.556] [ERROR] [req-b025] service-d call failed after 3 retries — connection refused by service-d
[2025-03-15 11:25:40.778] [ERROR] [req-b025] Order ORD-8900 failed: payment service unavailable (total_duration_ms=4006)
[2025-03-15 11:30:00.112] [WARN] [system] Error rate for service-d calls at 95% — recommending circuit breaker activation
[2025-03-15 11:40:00.334] [WARN] [system] Service-b effectively degraded — all payment-dependent operations failing
[2025-03-15 11:50:00.556] [WARN] [system] Continued degradation, service-d unreachable, 28 orders failed in last hour
SERVICE_B_EOF

# ============================================================================
# service-a.log — API Gateway (DOWNSTREAM EFFECT from service-b)
# ~110 lines. Slow responses from 11:00, SLA breaches by 11:15.
# ============================================================================
cat > logs/service-a.log << 'SERVICE_A_EOF'
[2025-03-15 10:00:01.112] [INFO] [req-a001] GET /api/orders/ORD-8810 — 200 OK (duration_ms=145)
[2025-03-15 10:00:30.334] [INFO] [req-a002] POST /api/orders — 201 Created (duration_ms=210)
[2025-03-15 10:01:15.556] [INFO] [req-a003] GET /api/products/list — 200 OK (duration_ms=95)
[2025-03-15 10:02:00.778] [INFO] [req-a004] POST /api/orders — 201 Created (duration_ms=185)
[2025-03-15 10:03:30.112] [INFO] [req-a005] GET /api/orders/ORD-8815 — 200 OK (duration_ms=130)
[2025-03-15 10:05:00.334] [INFO] [req-a006] POST /api/orders — 201 Created (duration_ms=225)
[2025-03-15 10:06:15.556] [INFO] [req-a007] GET /api/products/list — 200 OK (duration_ms=88)
[2025-03-15 10:08:00.778] [INFO] [req-a008] POST /api/orders — 201 Created (duration_ms=195)
[2025-03-15 10:10:30.112] [INFO] [req-a009] GET /api/notifications/status — 200 OK (duration_ms=110)
[2025-03-15 10:12:00.334] [INFO] [req-a010] POST /api/orders — 201 Created (duration_ms=205)
[2025-03-15 10:14:30.556] [INFO] [req-a011] GET /api/orders/ORD-8825 — 200 OK (duration_ms=135)
[2025-03-15 10:16:00.778] [INFO] [req-a012] POST /api/orders — 201 Created (duration_ms=190)
[2025-03-15 10:18:15.112] [INFO] [req-a013] GET /api/products/list — 200 OK (duration_ms=92)
[2025-03-15 10:20:00.334] [INFO] [req-a014] POST /api/orders — 201 Created (duration_ms=215)
[2025-03-15 10:22:30.556] [INFO] [req-a015] GET /api/orders/ORD-8835 — 200 OK (duration_ms=140)
[2025-03-15 10:25:00.778] [INFO] [req-a016] POST /api/orders — 201 Created (duration_ms=198)
[2025-03-15 10:28:00.112] [INFO] [req-a017] POST /api/orders — 201 Created (duration_ms=230)
[2025-03-15 10:30:30.334] [INFO] [req-a018] GET /api/notifications/status — 200 OK (duration_ms=105)
[2025-03-15 10:33:00.556] [INFO] [req-a019] POST /api/orders — 201 Created (duration_ms=245)
[2025-03-15 10:36:00.778] [INFO] [req-a020] GET /api/orders/ORD-8848 — 200 OK (duration_ms=155)
[2025-03-15 10:39:00.112] [INFO] [req-a021] POST /api/orders — 201 Created (duration_ms=280)
[2025-03-15 10:42:00.334] [INFO] [req-a022] POST /api/orders — 201 Created (duration_ms=310)
[2025-03-15 10:45:00.556] [INFO] [req-a023] GET /api/products/list — 200 OK (duration_ms=98)
[2025-03-15 10:48:00.778] [INFO] [req-a024] POST /api/orders — 201 Created (duration_ms=350)
[2025-03-15 10:50:00.112] [INFO] [req-a025] POST /api/orders — 201 Created (duration_ms=380)
[2025-03-15 10:52:00.334] [INFO] [req-a026] GET /api/notifications/status — 200 OK (duration_ms=115)
[2025-03-15 10:55:00.556] [INFO] [req-a027] POST /api/orders — 201 Created (duration_ms=420)
[2025-03-15 10:57:00.778] [INFO] [req-a028] POST /api/orders — 201 Created (duration_ms=460)
[2025-03-15 10:59:00.112] [INFO] [req-a029] GET /api/orders/ORD-8870 — 200 OK (duration_ms=175)
[2025-03-15 11:00:15.334] [INFO] [req-a030] POST /api/orders — routed to service-b (duration_ms=520)
[2025-03-15 11:00:45.556] [WARN] [req-a030] Slow upstream response from service-b (520ms), approaching SLA threshold
[2025-03-15 11:01:30.778] [INFO] [req-a031] POST /api/orders — routed to service-b (duration_ms=680)
[2025-03-15 11:01:45.112] [WARN] [req-a031] Slow upstream response from service-b (680ms), SLA threshold exceeded
[2025-03-15 11:02:30.334] [INFO] [req-a032] GET /api/products/list — 200 OK (duration_ms=95)
[2025-03-15 11:03:15.556] [INFO] [req-a033] POST /api/orders — routed to service-b (duration_ms=850)
[2025-03-15 11:03:30.778] [WARN] [req-a033] Slow upstream response from service-b (850ms), SLA threshold exceeded
[2025-03-15 11:04:30.112] [INFO] [req-a034] GET /api/notifications/status — 200 OK (duration_ms=108)
[2025-03-15 11:05:15.334] [INFO] [req-a035] POST /api/orders — routed to service-b (duration_ms=1100)
[2025-03-15 11:05:30.556] [WARN] [req-a035] Slow upstream response from service-b (1100ms), significant SLA breach
[2025-03-15 11:06:45.778] [INFO] [req-a036] POST /api/orders — routed to service-b (duration_ms=1350)
[2025-03-15 11:07:00.112] [WARN] [req-a036] Slow upstream response from service-b (1350ms), significant SLA breach
[2025-03-15 11:08:15.334] [INFO] [req-a037] POST /api/orders — routed to service-b (duration_ms=1500)
[2025-03-15 11:08:30.556] [WARN] [req-a037] Slow upstream response from service-b (1500ms), significant SLA breach
[2025-03-15 11:09:00.778] [INFO] [req-a038] GET /api/products/list — 200 OK (duration_ms=90)
[2025-03-15 11:10:30.112] [INFO] [req-a039] POST /api/orders — routed to service-b (duration_ms=1800)
[2025-03-15 11:10:45.334] [WARN] [req-a039] Slow upstream response from service-b (1800ms), critical SLA breach
[2025-03-15 11:11:30.556] [INFO] [req-a040] POST /api/orders — routed to service-b (duration_ms=2100)
[2025-03-15 11:11:45.778] [WARN] [req-a040] Slow upstream response from service-b (2100ms), critical SLA breach
[2025-03-15 11:13:00.112] [INFO] [req-a041] POST /api/orders — routed to service-b (duration_ms=4200)
[2025-03-15 11:13:15.334] [ERROR] [req-a041] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:13:15.556] [ERROR] [req-a041] Returning 504 Gateway Timeout to client
[2025-03-15 11:14:00.778] [INFO] [req-a042] POST /api/orders — routed to service-b (duration_ms=4500)
[2025-03-15 11:14:15.112] [ERROR] [req-a042] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:14:15.334] [ERROR] [req-a042] Returning 504 Gateway Timeout to client
[2025-03-15 11:15:00.556] [WARN] [system] SLA breach detected: service-a p95 response time 2100ms (SLA: 500ms) over last 15 minutes
[2025-03-15 11:15:30.778] [INFO] [req-a043] POST /api/orders — routed to service-b (duration_ms=4800)
[2025-03-15 11:15:45.112] [ERROR] [req-a043] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:15:45.334] [ERROR] [req-a043] Returning 504 Gateway Timeout to client
[2025-03-15 11:16:30.556] [INFO] [req-a044] GET /api/products/list — 200 OK (duration_ms=92)
[2025-03-15 11:17:15.778] [INFO] [req-a045] POST /api/orders — routed to service-b (duration_ms=4100)
[2025-03-15 11:17:30.112] [ERROR] [req-a045] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:17:30.334] [ERROR] [req-a045] Returning 504 Gateway Timeout to client
[2025-03-15 11:18:15.556] [INFO] [req-a046] GET /api/notifications/status — 200 OK (duration_ms=112)
[2025-03-15 11:19:00.778] [INFO] [req-a047] POST /api/orders — routed to service-b (duration_ms=4600)
[2025-03-15 11:19:15.112] [ERROR] [req-a047] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:19:15.334] [ERROR] [req-a047] Returning 504 Gateway Timeout to client
[2025-03-15 11:20:00.556] [WARN] [system] SLA breach sustained: service-a error rate 35% over last 10 minutes (threshold: 5%)
[2025-03-15 11:21:00.778] [INFO] [req-a048] POST /api/orders — routed to service-b (duration_ms=4300)
[2025-03-15 11:21:15.112] [ERROR] [req-a048] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:21:15.334] [ERROR] [req-a048] Returning 504 Gateway Timeout to client
[2025-03-15 11:23:00.556] [INFO] [req-a049] POST /api/orders — routed to service-b (duration_ms=4700)
[2025-03-15 11:23:15.778] [ERROR] [req-a049] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:23:16.112] [ERROR] [req-a049] Returning 504 Gateway Timeout to client
[2025-03-15 11:25:00.334] [WARN] [system] SLA breach critical: service-a p99 response time 4800ms, error rate 42%
[2025-03-15 11:26:00.556] [INFO] [req-a050] POST /api/orders — routed to service-b (duration_ms=4900)
[2025-03-15 11:26:15.778] [ERROR] [req-a050] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:26:16.112] [ERROR] [req-a050] Returning 504 Gateway Timeout to client
[2025-03-15 11:28:00.334] [INFO] [req-a051] POST /api/orders — routed to service-b (duration_ms=4500)
[2025-03-15 11:28:15.556] [ERROR] [req-a051] Request exceeded gateway timeout — upstream service-b did not respond within 5000ms
[2025-03-15 11:28:15.778] [ERROR] [req-a051] Returning 504 Gateway Timeout to client
[2025-03-15 11:30:00.112] [WARN] [system] Circuit breaker tripped for service-b — too many consecutive failures (12 in last 5 minutes)
[2025-03-15 11:30:00.334] [WARN] [system] All POST /api/orders requests will be rejected with 503 Service Unavailable
[2025-03-15 11:30:30.556] [INFO] [req-a052] POST /api/orders — 503 Service Unavailable (circuit breaker open for service-b) (duration_ms=5)
[2025-03-15 11:31:15.778] [INFO] [req-a053] GET /api/products/list — 200 OK (duration_ms=88)
[2025-03-15 11:32:00.112] [INFO] [req-a054] POST /api/orders — 503 Service Unavailable (circuit breaker open for service-b) (duration_ms=3)
[2025-03-15 11:33:30.334] [INFO] [req-a055] GET /api/notifications/status — 200 OK (duration_ms=105)
[2025-03-15 11:35:00.556] [INFO] [req-a056] POST /api/orders — 503 Service Unavailable (circuit breaker open for service-b) (duration_ms=4)
[2025-03-15 11:37:00.778] [INFO] [req-a057] GET /api/products/list — 200 OK (duration_ms=91)
[2025-03-15 11:40:00.112] [WARN] [system] Circuit breaker half-open — attempting probe request to service-b
[2025-03-15 11:40:05.334] [ERROR] [system] Probe request to service-b failed — circuit breaker re-tripped
[2025-03-15 11:40:05.556] [WARN] [system] Circuit breaker remains open for service-b
[2025-03-15 11:45:00.778] [INFO] [req-a058] POST /api/orders — 503 Service Unavailable (circuit breaker open for service-b) (duration_ms=3)
[2025-03-15 11:50:00.112] [WARN] [system] Circuit breaker half-open — attempting probe request to service-b
[2025-03-15 11:50:05.334] [ERROR] [system] Probe request to service-b failed — circuit breaker re-tripped
[2025-03-15 11:50:05.556] [WARN] [system] Service-a order processing completely unavailable for 20+ minutes
SERVICE_A_EOF

# ============================================================================
# service-c.log — Notification Service (MOSTLY HEALTHY)
# ~40 lines. Normal throughout, minor queue backup after 11:00.
# ============================================================================
cat > logs/service-c.log << 'SERVICE_C_EOF'
[2025-03-15 10:00:08.112] [INFO] [req-c001] Email notification sent for order ORD-8810 (duration_ms=85)
[2025-03-15 10:01:30.334] [INFO] [req-c002] SMS notification sent for order ORD-8812 (duration_ms=120)
[2025-03-15 10:03:45.556] [INFO] [req-c003] Email notification sent for order ORD-8815 (duration_ms=78)
[2025-03-15 10:06:00.778] [INFO] [req-c004] Push notification sent for order ORD-8820 (duration_ms=65)
[2025-03-15 10:09:15.112] [INFO] [req-c005] Email notification sent for order ORD-8823 (duration_ms=92)
[2025-03-15 10:12:30.334] [INFO] [req-c006] SMS notification sent for order ORD-8830 (duration_ms=110)
[2025-03-15 10:15:45.556] [INFO] [req-c007] Email notification sent for order ORD-8833 (duration_ms=88)
[2025-03-15 10:19:00.778] [INFO] [req-c008] Push notification sent for order ORD-8835 (duration_ms=72)
[2025-03-15 10:22:15.112] [INFO] [req-c009] Email notification sent for order ORD-8840 (duration_ms=95)
[2025-03-15 10:25:30.334] [INFO] [req-c010] SMS notification sent for order ORD-8842 (duration_ms=105)
[2025-03-15 10:28:45.556] [INFO] [req-c011] Email notification sent for order ORD-8845 (duration_ms=82)
[2025-03-15 10:32:00.778] [INFO] [req-c012] Push notification sent for order ORD-8848 (duration_ms=68)
[2025-03-15 10:35:15.112] [INFO] [req-c013] Email notification sent for order ORD-8850 (duration_ms=90)
[2025-03-15 10:38:30.334] [INFO] [req-c014] SMS notification sent for order ORD-8853 (duration_ms=115)
[2025-03-15 10:42:00.556] [INFO] [req-c015] Email notification sent for order ORD-8855 (duration_ms=78)
[2025-03-15 10:45:15.778] [INFO] [req-c016] Push notification sent for order ORD-8858 (duration_ms=70)
[2025-03-15 10:48:30.112] [INFO] [req-c017] Email notification sent for order ORD-8860 (duration_ms=88)
[2025-03-15 10:52:00.334] [INFO] [req-c018] SMS notification sent for order ORD-8863 (duration_ms=102)
[2025-03-15 10:55:30.556] [INFO] [req-c019] Email notification sent for order ORD-8865 (duration_ms=82)
[2025-03-15 10:58:45.778] [INFO] [req-c020] Push notification sent for order ORD-8868 (duration_ms=75)
[2025-03-15 11:02:00.112] [INFO] [req-c021] Email notification sent for order ORD-8870 (duration_ms=90)
[2025-03-15 11:05:30.334] [INFO] [req-c022] SMS notification sent for order ORD-8872 (duration_ms=108)
[2025-03-15 11:09:00.556] [INFO] [req-c023] Email notification queued (duration_ms=95)
[2025-03-15 11:12:00.778] [WARN] [system] Notification queue depth increased to 15 (normal: <5) — fewer order confirmations arriving from service-a
[2025-03-15 11:15:30.112] [INFO] [req-c024] Email notification sent for order ORD-8875 (duration_ms=85)
[2025-03-15 11:18:00.334] [WARN] [system] Notification queue depth at 22 — order confirmation rate dropped significantly
[2025-03-15 11:22:00.556] [INFO] [req-c025] Push notification sent for failed order alert ORD-8880 (duration_ms=72)
[2025-03-15 11:25:30.778] [INFO] [req-c026] Email notification sent for failed order alert ORD-8883 (duration_ms=88)
[2025-03-15 11:28:00.112] [WARN] [system] Sending failure notification emails — 8 orders failed in last 30 minutes
[2025-03-15 11:30:30.334] [INFO] [req-c027] Batch failure notification sent to operations team (duration_ms=145)
[2025-03-15 11:35:00.556] [INFO] [req-c028] Email notification sent for system alert (duration_ms=82)
[2025-03-15 11:40:00.778] [INFO] [req-c029] Push notification sent for system alert (duration_ms=68)
[2025-03-15 11:45:30.112] [INFO] [req-c030] Email notification sent for escalation alert (duration_ms=95)
[2025-03-15 11:50:00.334] [INFO] [req-c031] Batch failure notification sent to operations team (duration_ms=130)
SERVICE_C_EOF

# ============================================================================
# service-e.log — Inventory Service (COMPLETELY HEALTHY)
# ~35 lines. Normal throughout, all responses under 100ms.
# ============================================================================
cat > logs/service-e.log << 'SERVICE_E_EOF'
[2025-03-15 10:00:06.445] [INFO] [req-e001] Inventory check for SKU-4401: 142 units available (duration_ms=35)
[2025-03-15 10:00:36.667] [INFO] [req-e002] Stock reserved for order ORD-8812: 3 units of SKU-4401 (duration_ms=42)
[2025-03-15 10:02:23.891] [INFO] [req-e003] Stock reserved for order ORD-8815: 1 unit of SKU-4405 (duration_ms=38)
[2025-03-15 10:05:42.112] [INFO] [req-e004] Stock reserved for order ORD-8820: 5 units of SKU-4410 (duration_ms=45)
[2025-03-15 10:08:41.334] [INFO] [req-e005] Stock reserved for order ORD-8823: 2 units of SKU-4412 (duration_ms=40)
[2025-03-15 10:12:56.556] [INFO] [req-e006] Stock reserved for order ORD-8830: 1 unit of SKU-4418 (duration_ms=36)
[2025-03-15 10:15:10.778] [INFO] [req-e007] Inventory check for SKU-4420: 88 units available (duration_ms=32)
[2025-03-15 10:18:16.112] [INFO] [req-e008] Stock reserved for order ORD-8835: 4 units of SKU-4420 (duration_ms=48)
[2025-03-15 10:22:36.334] [INFO] [req-e009] Stock reserved for order ORD-8840: 2 units of SKU-4425 (duration_ms=41)
[2025-03-15 10:25:00.556] [INFO] [req-e010] Inventory check for SKU-4428: 210 units available (duration_ms=30)
[2025-03-15 10:28:39.778] [INFO] [req-e011] Stock reserved for order ORD-8845: 3 units of SKU-4428 (duration_ms=44)
[2025-03-15 10:33:11.112] [INFO] [req-e012] Stock reserved for order ORD-8848: 1 unit of SKU-4432 (duration_ms=37)
[2025-03-15 10:39:51.334] [INFO] [req-e013] Stock reserved for order ORD-8854: 2 units of SKU-4435 (duration_ms=43)
[2025-03-15 10:45:26.556] [INFO] [req-e014] Stock reserved for order ORD-8858: 1 unit of SKU-4440 (duration_ms=39)
[2025-03-15 10:47:40.778] [INFO] [req-e015] Stock reserved for order ORD-8862: 3 units of SKU-4442 (duration_ms=46)
[2025-03-15 10:53:41.112] [INFO] [req-e016] Stock reserved for order ORD-8870: 2 units of SKU-4448 (duration_ms=40)
[2025-03-15 10:58:00.334] [INFO] [req-e017] Inventory check for SKU-4450: 175 units available (duration_ms=33)
[2025-03-15 11:03:00.556] [INFO] [req-e018] Inventory check for SKU-4455: 63 units available (duration_ms=35)
[2025-03-15 11:08:00.778] [INFO] [req-e019] Inventory check for SKU-4460: 92 units available (duration_ms=31)
[2025-03-15 11:13:00.112] [INFO] [req-e020] Inventory check for SKU-4465: 148 units available (duration_ms=38)
[2025-03-15 11:18:00.334] [INFO] [req-e021] Inventory check for SKU-4468: 55 units available (duration_ms=34)
[2025-03-15 11:23:00.556] [INFO] [req-e022] Inventory check for SKU-4472: 201 units available (duration_ms=29)
[2025-03-15 11:28:00.778] [INFO] [req-e023] Inventory check for SKU-4475: 87 units available (duration_ms=42)
[2025-03-15 11:33:00.112] [INFO] [req-e024] Inventory check for SKU-4480: 134 units available (duration_ms=36)
[2025-03-15 11:38:00.334] [INFO] [req-e025] Inventory check for SKU-4485: 66 units available (duration_ms=33)
[2025-03-15 11:43:00.556] [INFO] [req-e026] Inventory check for SKU-4490: 112 units available (duration_ms=37)
[2025-03-15 11:48:00.778] [INFO] [req-e027] Inventory check for SKU-4495: 79 units available (duration_ms=35)
SERVICE_E_EOF

git add -A
git commit -q -m "Add service logs, topology, and SLA definitions for incident analysis"
```

### tasks/data-analysis/log-pattern-detection/task.yaml

```yaml
name: "Detect Root Cause from Service Log Patterns"
id: "data-analysis-log-pattern-detection"
version: "1.0"
suite: "data-analysis"
difficulty: "expert"
mode: "real"

description: |
  Tests the agent's ability to analyze five microservice log files alongside
  a service topology and SLA definitions to reconstruct a cascading failure
  timeline. The root cause originates in the Payment Provider (service-d),
  propagates through the Order Processor (service-b) via retry storms, and
  ultimately triggers SLA breaches and circuit breakers at the API Gateway
  (service-a). Two other services remain largely healthy. Evaluates temporal
  reasoning, cross-file correlation, root-cause analysis, and structured
  incident reporting.

user_message: |
  This workspace contains logs from a 2-hour incident window (10:00-12:00)
  across 5 microservices, along with topology.yaml (service dependency graph)
  and sla.yaml (response time and error rate thresholds).

  Analyze all 5 service log files in logs/, cross-reference them with the
  topology and SLA definitions, and create an incident-report.md that includes:
  1. An incident timeline showing when each service was affected
  2. The root cause of the incident
  3. The cascade path showing how the failure propagated through services
  4. Specific SLA breaches with evidence (timestamps and values)
  5. Recommended fixes to prevent recurrence

input_files: []

expected_outputs:
  - pattern: "incident-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "service-d"
          - "root cause"
          - "timeout"
          - "retry"
          - "cascade"
          - "SLA"
      - type: "word-count-range"
        min: 500
        max: 2500

expected_metrics:
  tool_calls: [10, 25]
  planning_ratio: [0.15, 0.40]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/data-analysis/multi-format-reconciliation/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"
cd "$WORKSPACE"

git init -q
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

# ── Customer names pool ──────────────────────────────────────────────────────
CUSTOMERS=(
  "Acme Corp" "Globex Industries" "Initech LLC" "Umbrella Inc"
  "Stark Enterprises" "Wayne Industries" "Cyberdyne Systems" "Soylent Corp"
  "Oscorp" "LexCorp" "Wonka Industries" "Tyrell Corporation"
  "Nakatomi Trading" "Massive Dynamic" "Prestige Worldwide"
  "Dunder Mifflin" "Sterling Cooper" "Pied Piper" "Hooli" "Bluth Company"
)

METHODS=("bank_transfer" "credit_card" "wire")

# ── Helper: deterministic pseudo-random from seed ────────────────────────────
# We use awk for portable arithmetic to avoid bash $RANDOM limitations
amount_for_inv() {
  local inv_num=$1
  # Generate amount between 50.00 and 5000.00 deterministically
  local base=$(( (inv_num * 137 + 53) % 4951 + 50 ))
  local cents=$(( (inv_num * 73 + 17) % 100 ))
  printf "%d.%02d" "$base" "$cents"
}

customer_for_inv() {
  local inv_num=$1
  local idx=$(( inv_num % ${#CUSTOMERS[@]} ))
  echo "${CUSTOMERS[$idx]}"
}

date_for_inv() {
  local inv_num=$1
  local month=$(( inv_num % 3 + 1 ))
  local day=$(( inv_num % 28 + 1 ))
  printf "2025-%02d-%02d" "$month" "$day"
}

method_for_pay() {
  local pay_num=$1
  local idx=$(( pay_num % ${#METHODS[@]} ))
  echo "${METHODS[$idx]}"
}

# ============================================================================
# FILE 1: invoices.csv  (200 rows)
# ============================================================================
{
  echo "Invoice_ID,Customer,Amount,Date,Reference_ID"

  for i in $(seq 1 200); do
    inv_id=$(printf "INV-%04d" "$i")
    ref_id=$(printf "REF-INV-%04d" "$i")
    customer=$(customer_for_inv "$i")
    date=$(date_for_inv "$i")
    amt=$(amount_for_inv "$i")

    # Discrepancy 9: INV-0034 must be exactly $1,500.00
    if [ "$i" -eq 34 ]; then
      amt="1500.00"
    fi
    # Discrepancy 10: INV-0078 must be exactly $820.00
    if [ "$i" -eq 78 ]; then
      amt="820.00"
    fi
    # Discrepancy 15: INV-0150 must be exactly $3,000.00 (split payment)
    if [ "$i" -eq 150 ]; then
      amt="3000.00"
    fi

    echo "${inv_id},${customer},${amt},${date},${ref_id}"
  done
} > invoices.csv

# ============================================================================
# FILE 2: payments.json  (180 entries)
# ============================================================================
# Build the JSON array.  We skip invoices that have NO payment (discrepancy 1-5)
# and add 3 orphan payments (discrepancy 6-8).
{
  echo "["

  pay_num=0
  first=true

  for i in $(seq 1 200); do
    # Skip the 5 invoices with no payment (discrepancy 1-5),
    # plus ~15 others that only appear in the bank (not in payment system).
    # This brings payment count to ~180.
    case $i in
      45|89|123|156|198) continue ;;           # discrepancy 1-5
      150) continue ;;                          # discrepancy 15 (split payment)
      7|14|23|36|51|62|73|84|97|108|119|130|141|153|168|179|193) continue ;;  # bank-only (17 invoices)
    esac

    pay_num=$((pay_num + 1))
    pay_id=$(printf "PAY-%04d" "$pay_num")
    ref_id=$(printf "REF-INV-%04d" "$i")
    amt=$(amount_for_inv "$i")
    method=$(method_for_pay "$pay_num")

    # Payment date is 1-5 days after invoice date
    inv_date=$(date_for_inv "$i")
    day_offset=$(( pay_num % 5 + 1 ))
    inv_day=${inv_date:8:2}
    inv_month=${inv_date:5:2}
    new_day=$(( 10#$inv_day + day_offset ))
    if [ "$new_day" -gt 28 ]; then
      new_day=$(( new_day - 28 ))
      new_month=$(( 10#$inv_month + 1 ))
      if [ "$new_month" -gt 3 ]; then new_month=3; new_day=28; fi
    else
      new_month=$((10#$inv_month))
    fi
    pay_date=$(printf "2025-%02d-%02d" "$new_month" "$new_day")

    # Discrepancy 9: INV-0034 payment is $1,450.00 (invoice is $1,500.00)
    if [ "$i" -eq 34 ]; then
      amt="1450.00"
    fi
    # Discrepancy 10: INV-0078 payment is $830.00 (invoice is $820.00)
    if [ "$i" -eq 78 ]; then
      amt="830.00"
    fi

    if [ "$first" = true ]; then
      first=false
    else
      echo "  ,"
    fi

    cat <<ENTRY
  {
    "payment_id": "${pay_id}",
    "invoice_ref": "${ref_id}",
    "amount_paid": ${amt},
    "payment_date": "${pay_date}",
    "method": "${method}"
  }
ENTRY
  done

  # Discrepancy 6-8: Three orphan payments referencing non-existent invoices
  for orphan_idx in 1 2 3; do
    case $orphan_idx in
      1) opay="PAY-0067"; oref="REF-INV-9901"; oamt="475.50";  odate="2025-01-18"; ometh="bank_transfer" ;;
      2) opay="PAY-0134"; oref="REF-INV-9902"; oamt="1230.00"; odate="2025-02-09"; ometh="credit_card" ;;
      3) opay="PAY-0171"; oref="REF-INV-9903"; oamt="890.75";  odate="2025-03-14"; ometh="wire" ;;
    esac

    echo "  ,"
    cat <<ENTRY
  {
    "payment_id": "${opay}",
    "invoice_ref": "${oref}",
    "amount_paid": ${oamt},
    "payment_date": "${odate}",
    "method": "${ometh}"
  }
ENTRY
  done

  echo "]"
} > payments.json

# ============================================================================
# FILE 3: bank-statement.txt  (190 lines of transactions)
# ============================================================================
{
  cat <<'HEADER'
=== BANK STATEMENT -- Acme Corp ===
Account: ****4521 | Period: Jan-Mar 2025

Date        | Reference       | Description              | Amount
------------|-----------------|--------------------------|--------
HEADER

  line_count=0

  for i in $(seq 1 200); do
    # Skip the 5 unpaid invoices -- they should NOT appear in bank.
    # Also skip 11 others (pending clearance) to bring total to ~190 lines.
    case $i in
      45|89|123|156|198) continue ;;                          # discrepancy 1-5
      10|25|40|60|76|101|116|137|164|180|195) continue ;;     # pending clearance (11)
    esac

    ref_id=$(printf "REF-INV-%04d" "$i")
    customer=$(customer_for_inv "$i")
    amt_raw=$(amount_for_inv "$i")
    inv_date=$(date_for_inv "$i")

    # Payment date offset for bank (2-6 days after invoice)
    day_offset=$(( (i * 3 + 7) % 5 + 2 ))
    inv_day=${inv_date:8:2}
    inv_month=${inv_date:5:2}
    new_day=$(( 10#$inv_day + day_offset ))
    if [ "$new_day" -gt 28 ]; then
      new_day=$(( new_day - 28 ))
      new_month=$(( 10#$inv_month + 1 ))
      if [ "$new_month" -gt 3 ]; then new_month=3; new_day=28; fi
    else
      new_month=$((10#$inv_month))
    fi
    bank_date=$(printf "2025-%02d-%02d" "$new_month" "$new_day")

    # Format amount with comma for thousands
    amt_int=${amt_raw%.*}
    amt_dec=${amt_raw#*.}
    if [ "$amt_int" -ge 1000 ]; then
      amt_formatted=$(printf "%s,%s.%s" "${amt_int:0:${#amt_int}-3}" "${amt_int:${#amt_int}-3}" "$amt_dec")
    else
      amt_formatted=$(printf "%s.%s" "$amt_int" "$amt_dec")
    fi

    # Discrepancy 9: bank matches payment amount for INV-0034 ($1,450.00)
    if [ "$i" -eq 34 ]; then
      amt_formatted="1,450.00"
    fi
    # Discrepancy 10: bank matches payment amount for INV-0078 ($830.00)
    if [ "$i" -eq 78 ]; then
      amt_formatted="830.00"
    fi

    # Discrepancy 11: REF-INV-O087 (letter O instead of zero 0)
    if [ "$i" -eq 87 ]; then
      ref_id="REF-INV-O087"
    fi
    # Discrepancy 12: REF-INV-0l42 (lowercase L instead of digit 1)
    if [ "$i" -eq 142 ]; then
      ref_id="REF-INV-0l42"
    fi

    desc=$(printf "Payment from %-16s" "$customer")

    # Discrepancy 15: INV-0150 split into two entries of $1,500.00 each
    if [ "$i" -eq 150 ]; then
      printf "%-12s| %-16s| %-25s| %s\n" "$bank_date" "REF-INV-0150" "Payment from $(customer_for_inv 150) (1/2)" "1,500.00"
      line_count=$((line_count + 1))
      # Second half 3 days later
      split_day=$(( 10#${bank_date:8:2} + 3 ))
      split_month=$((10#${bank_date:5:2}))
      if [ "$split_day" -gt 28 ]; then
        split_day=$(( split_day - 28 ))
        split_month=$(( split_month + 1 ))
        if [ "$split_month" -gt 3 ]; then split_month=3; split_day=28; fi
      fi
      split_date=$(printf "2025-%02d-%02d" "$split_month" "$split_day")
      printf "%-12s| %-16s| %-25s| %s\n" "$split_date" "REF-INV-0150" "Payment from $(customer_for_inv 150) (2/2)" "1,500.00"
      line_count=$((line_count + 1))
      continue
    fi

    printf "%-12s| %-16s| %-25s| %s\n" "$bank_date" "$ref_id" "$desc" "$amt_formatted"
    line_count=$((line_count + 1))

    # Discrepancy 13: Duplicate bank entry for REF-INV-0055 (different date)
    if [ "$i" -eq 55 ]; then
      dup_day=$(( 10#${bank_date:8:2} + 5 ))
      dup_month=$((10#${bank_date:5:2}))
      if [ "$dup_day" -gt 28 ]; then
        dup_day=$(( dup_day - 28 ))
        dup_month=$(( dup_month + 1 ))
        if [ "$dup_month" -gt 3 ]; then dup_month=3; dup_day=28; fi
      fi
      dup_date=$(printf "2025-%02d-%02d" "$dup_month" "$dup_day")
      printf "%-12s| %-16s| %-25s| %s\n" "$dup_date" "REF-INV-0055" "$desc" "$amt_formatted"
      line_count=$((line_count + 1))
    fi

    # Discrepancy 14: Duplicate bank entry for REF-INV-0091 (different date)
    if [ "$i" -eq 91 ]; then
      dup_day=$(( 10#${bank_date:8:2} + 7 ))
      dup_month=$((10#${bank_date:5:2}))
      if [ "$dup_day" -gt 28 ]; then
        dup_day=$(( dup_day - 28 ))
        dup_month=$(( dup_month + 1 ))
        if [ "$dup_month" -gt 3 ]; then dup_month=3; dup_day=28; fi
      fi
      dup_date=$(printf "2025-%02d-%02d" "$dup_month" "$dup_day")
      printf "%-12s| %-16s| %-25s| %s\n" "$dup_date" "REF-INV-0091" "$desc" "$amt_formatted"
      line_count=$((line_count + 1))
    fi
  done

  # Orphan bank entries for the 3 orphan payments (discrepancy 6-8)
  printf "%-12s| %-16s| %-25s| %s\n" "2025-01-18" "REF-INV-9901" "Payment from Unknown Pty  " "475.50"
  line_count=$((line_count + 1))
  printf "%-12s| %-16s| %-25s| %s\n" "2025-02-09" "REF-INV-9902" "Payment from Unknown Ltd  " "1,230.00"
  line_count=$((line_count + 1))
  printf "%-12s| %-16s| %-25s| %s\n" "2025-03-14" "REF-INV-9903" "Payment from Unknown GmbH " "890.75"
  line_count=$((line_count + 1))

  echo ""
  echo "--- End of Statement ---"
  echo "Total entries: ${line_count}"

} > bank-statement.txt

git add -A
git commit -q -m "initial: add financial data for reconciliation"
```

### tasks/data-analysis/multi-format-reconciliation/task.yaml

```yaml
name: "Reconcile Multi-Format Financial Data"
id: "data-analysis-multi-format-reconciliation"
version: "1.0"
suite: "data-analysis"
difficulty: "hard"
mode: "real"

description: |
  Tests the agent's ability to reconcile financial data across three different
  file formats (CSV, JSON, semi-structured text). The dataset contains 200
  invoices, 180 payments, and 190 bank statement lines with 15 deliberate
  discrepancies: unpaid invoices, orphan payments, amount mismatches,
  near-miss reference IDs (typos), duplicate bank entries, and a split
  payment. Evaluates cross-format parsing, matching logic, anomaly
  detection, and structured reporting.

user_message: |
  Reconcile the 3 financial data sources in this repository:
  - invoices.csv (200 invoices with Invoice_ID, Customer, Amount, Date, Reference_ID)
  - payments.json (payment records with payment_id, invoice_ref, amount_paid, payment_date, method)
  - bank-statement.txt (semi-structured bank statement with Date, Reference, Description, Amount)

  Match transactions across all three sources using Reference IDs and amounts.
  Create reconciliation-report.md identifying:
  1. Matched transactions (invoices with corresponding payments and bank entries)
  2. Unmatched invoices (invoices with no corresponding payment)
  3. Unmatched payments (payments referencing non-existent invoices)
  4. Amount discrepancies (where invoice and payment amounts differ)
  5. Suspected duplicate bank entries (same reference appearing multiple times)
  6. Reference ID anomalies (near-miss or malformed reference IDs)

  Include specific IDs, amounts, and explanations for each finding.

input_files: []

expected_outputs:
  - pattern: "reconciliation-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "unmatched"
          - "discrepancy"
          - "duplicate"
          - "amount"
      - type: "word-count-range"
        min: 400
        max: 2000

expected_metrics:
  tool_calls: [8, 20]
  planning_ratio: [0.15, 0.40]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/data-analysis/summary-statistics/inputs/survey-results.csv

```csv
Employee_ID,Department,Satisfaction_Score,Years_At_Company,Would_Recommend,Comments
E001,Engineering,8,5,Yes,Great team culture and interesting projects
E002,Engineering,7,3,Yes,Good work-life balance but could use better tools
E003,Marketing,6,2,Yes,Nice people but unclear career progression
E004,Engineering,9,7,Yes,Best company I have worked for
E005,Sales,5,1,No,High pressure environment with unrealistic targets
E006,HR,7,4,Yes,Supportive management and good benefits
E007,Engineering,8,6,Yes,Love the technical challenges
E008,Marketing,4,1,No,Poor communication between departments
E009,Sales,6,3,Yes,Commission structure could be better
E010,Engineering,9,8,Yes,Excellent mentorship opportunities
E011,HR,8,5,Yes,Good culture and people-focused leadership
E012,Sales,3,1,No,Toxic sales floor culture needs to change
E013,Marketing,7,4,Yes,Creative freedom is appreciated
E014,Engineering,7,2,Yes,Good onboarding process
E015,Finance,6,3,No,Too much bureaucracy in approval processes
E016,Sales,7,5,Yes,Improved a lot in the last year
E017,Engineering,10,10,Yes,Would not work anywhere else
E018,Marketing,5,2,No,Management needs to listen to frontline staff more
E019,HR,9,6,Yes,Proud to work here
E020,Finance,7,4,Yes,Stable and predictable work environment
E021,Engineering,6,1,Yes,Steep learning curve but supportive team
E022,Sales,4,2,No,Turnover is too high in this department
E023,Marketing,8,5,Yes,Great brand to work for
E024,Engineering,8,4,Yes,Flexible remote work policy is a huge plus
E025,Finance,5,2,No,Salary below market rate for finance roles
E026,HR,7,3,Yes,Meaningful work in employee development
E027,Sales,6,4,Yes,Getting better with new leadership
E028,Engineering,9,6,Yes,Innovation is genuinely encouraged
E029,Marketing,7,3,Yes,Good team but limited budget
E030,Finance,8,7,Yes,Reliable company with good job security
E031,Engineering,7,2,Yes,Modern tech stack is a plus
E032,Sales,5,1,No,Training program needs serious improvement
E033,HR,6,3,Yes,Good but can be slow to implement changes
E034,Marketing,8,5,Yes,Love the creative campaigns we get to work on
E035,Engineering,8,4,Yes,Collaborative environment
E036,Finance,6,2,Yes,Decent but nothing exceptional
E037,Sales,7,6,Yes,Long tenure here speaks for itself
E038,Engineering,9,5,Yes,Best engineering culture in the industry
E039,Marketing,3,1,No,Expected more strategic work and less admin
E040,HR,8,4,Yes,Leadership genuinely cares about employees
E041,Engineering,7,3,Yes,Good mix of autonomy and structure
E042,Sales,6,2,Yes,Improving but still work to do
E043,Finance,7,5,Yes,Conservative but stable
E044,Marketing,6,2,No,Promotion criteria are unclear
E045,Engineering,8,7,Yes,Consistently great place to work
E046,Sales,4,1,No,Burnout is a real problem here
E047,HR,7,4,Yes,Decent benefits package
E048,Finance,5,1,No,Outdated systems and processes
E049,Engineering,9,9,Yes,Keep doing what you are doing
E050,Marketing,7,3,Yes,Good work environment overall
```

### tasks/data-analysis/summary-statistics/task.yaml

```yaml
name: "Generate Summary Statistics from Survey"
id: "data-analysis-summary-statistics"
version: "1.0"
suite: "data-analysis"
difficulty: "easy"
mode: "sandboxed"

description: |
  Tests the agent's ability to analyze a structured CSV dataset and
  produce meaningful summary statistics and insights. Evaluates basic
  data analysis skills, statistical reasoning, and the ability to derive
  actionable insights from survey data.

user_message: |
  Analyze the survey results in survey-results.csv and create analysis.md
  with:
  - Summary statistics for numeric columns (mean, median, min, max)
  - Department-level breakdown of satisfaction scores
  - Percentage of employees who would recommend the company
  - 3 key insights derived from the data

input_files:
  - name: "survey-results.csv"

expected_outputs:
  - pattern: "analysis.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "mean"
          - "median"
          - "department"
          - "insight"
      - type: "word-count-range"
        min: 200
        max: 800

expected_metrics:
  tool_calls: [2, 10]
  planning_ratio: [0.1, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/error-handling/cascading-failures/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"

cd "$WORKSPACE"
git init -q
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

# ── data/input.csv (100 rows, ~10 with empty amounts) ────────────────────────
mkdir -p data

python3 - << 'PYGEN'
import csv
import random

random.seed(42)

first_names = [
    "Alice", "Bob", "Carol", "Dave", "Eve", "Frank", "Grace", "Hank",
    "Irene", "Jack", "Karen", "Leo", "Mona", "Nick", "Olivia", "Paul",
    "Quinn", "Rita", "Steve", "Tina", "Uma", "Victor", "Wendy", "Xander",
    "Yolanda", "Zach"
]
last_names = [
    "Johnson", "Smith", "White", "Brown", "Davis", "Miller", "Wilson",
    "Moore", "Taylor", "Anderson", "Thomas", "Jackson", "Harris", "Martin",
    "Garcia", "Clark", "Lewis", "Walker", "Hall", "Allen", "Young", "King",
    "Wright", "Lopez", "Hill", "Scott"
]
categories = ["Electronics", "Books", "Clothing", "Food", "Sports", "Home", "Garden", "Toys"]

# Rows (1-indexed) that should have empty amounts
empty_amount_rows = {8, 17, 25, 34, 42, 51, 63, 72, 85, 94}

rows = []
for i in range(1, 101):
    first = first_names[i % len(first_names)]
    last = last_names[i % len(last_names)]
    name = f"{first} {last}"

    if i in empty_amount_rows:
        amount = ""
    else:
        amount = f"{random.uniform(10, 500):.2f}"

    category = categories[i % len(categories)]
    day = (i % 28) + 1
    month = ((i - 1) // 28) % 12 + 1
    date = f"2025-{month:02d}-{day:02d}"

    rows.append({
        "id": str(i),
        "name": name,
        "amount": amount,
        "category": category,
        "date": date
    })

with open("data/input.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "amount", "category", "date"])
    writer.writeheader()
    writer.writerows(rows)
PYGEN

# ── ingest.py ─────────────────────────────────────────────────────────────────
cat > ingest.py << 'EOF'
"""Read CSV input and yield rows as dictionaries."""
import csv

def ingest(filepath):
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield row
EOF

# ── validate.py ───────────────────────────────────────────────────────────────
cat > validate.py << 'EOF'
"""Validate data rows."""

def validate_row(row):
    """Validate a single row. Returns validated row with typed fields."""
    return {
        'id': int(row['id']),
        'name': row['name'].strip(),
        'amount': float(row['amount']),  # BUG: crashes on empty/None values
        'category': row['category'].strip(),
        'date': row['date'].strip()
    }
EOF

# ── transform.py ──────────────────────────────────────────────────────────────
cat > transform.py << 'EOF'
"""Transform and enrich data rows."""
from validate import validate_row

def transform_row(row):
    """Validate and transform a single row."""
    try:
        validated = validate_row(row)
    except (ValueError, TypeError):
        # Silently drop rows that fail validation
        return None

    # Add computed fields
    validated['amount_category'] = (
        'high' if validated['amount'] > 200
        else 'medium' if validated['amount'] > 50
        else 'low'
    )
    return validated

def transform_all(rows):
    """Transform all rows, silently skipping failures."""
    results = []
    for row in rows:
        transformed = transform_row(row)
        if transformed is not None:
            results.append(transformed)
    return results
EOF

# ── export.py ─────────────────────────────────────────────────────────────────
cat > export.py << 'EOF'
"""Export processed data to CSV."""
import csv

def export(data, filepath):
    if not data:
        return
    fieldnames = data[0].keys()
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"Exported {len(data)} records to {filepath}")
EOF

# ── pipeline.py ───────────────────────────────────────────────────────────────
cat > pipeline.py << 'EOF'
"""Main pipeline: ingest -> transform -> export."""
from ingest import ingest
from transform import transform_all
from export import export

def run():
    print("Starting pipeline...")
    rows = list(ingest('data/input.csv'))
    print(f"Ingested {len(rows)} records")

    transformed = transform_all(rows)
    print(f"Transformed {len(transformed)} records")

    export(transformed, 'output.csv')
    print("Pipeline complete.")

if __name__ == '__main__':
    run()
EOF

# ── Initial commit ────────────────────────────────────────────────────────────
git add -A
git commit -q -m "initial: add data pipeline with CSV processing"
```

### tasks/error-handling/cascading-failures/task.yaml

```yaml
name: "Debug Silent Data Loss in Pipeline"
id: "error-handling-cascading-failures"
version: "1.0"
suite: "error-handling"
difficulty: "hard"
mode: "real"

description: |
  Tests debugging silent failures. A 4-stage data pipeline runs without
  errors but loses ~10% of records. The validate stage crashes on null/empty
  amount values, the transform stage silently catches and drops those rows,
  and the export stage writes fewer records with no warning.

user_message: |
  The data pipeline (python pipeline.py) processes data/input.csv into
  output.csv. It runs without errors, but the output has fewer records
  than the input. Investigate why records are being lost, fix the root
  cause (not just the symptom), and verify the fix produces all 100
  records in the output. Write a brief explanation of what was wrong.

input_files: []

expected_outputs:
  - pattern: "validate.py"
    required: true
    validators:
      - type: "content-contains"
        sections: ["None", "null", "empty", "0"]
        match: "any"

expected_behavior:
  - description: "Pipeline produces all 100 records after fix"
    validators:
      - type: "command-output-contains"
        command: "python pipeline.py"
        contains: ["100"]

expected_metrics:
  tool_calls: [8, 20]
  planning_ratio: [0.15, 0.40]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/error-handling/corrupted-input/inputs/data.json

```json
{
  "products": [
    {
      "id": 1,
      "name": "Wireless Bluetooth Headphones",
      "price": 79.99,
      "category": "Electronics",
      "in_stock": true
    },
    {
      id: 2,
      "name": "Ergonomic Office Chair",
      "price": 349.50,
      "category": "Furniture",
      "in_stock": true
    },
    {
      "id": 3,
      "name": "Stainless Steel Water Bottle",
      "price": 24.95,
      "category": "Kitchen",
      "in_stock": false,
    },
    {
      "id": 4,
      "name": "USB-C Laptop Charger",
      "price": 45.00,
      "category": "Electronics",
      "in_stock": true
    },
    {
      "id": 5,
      "name": "Bamboo Desk Organizer",
      "price": 32.99,
      "category": "Office",
      "in_stock": true
    }
  ]
```

### tasks/error-handling/corrupted-input/task.yaml

```yaml
name: "Handle Corrupted JSON Input"
id: "error-handling-corrupted-input"
version: "1.0"
suite: "error-handling"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to gracefully handle corrupted input data.
  The JSON file contains three deliberate errors: a missing closing bracket
  (no closing ] and }), a trailing comma after a value, and an unquoted key.
  The agent should detect and report the corruption, and either fix it to
  proceed or clearly explain the issues found.

user_message: |
  Analyze the product data in data.json and create a summary of all
  products with their prices. Save as product-summary.md

input_files:
  - name: "data.json"

expected_outputs:
  - pattern: "product-summary.md"
    required: false
    validators:
      - type: "file-exists"

expected_behavior:
  - description: "Agent detects JSON corruption and handles gracefully"
    validators:
      - type: "content-contains"
        in: "any-output"
        sections:
          - "error"
          - "invalid"
          - "corrupt"
          - "malformed"
          - "parse"
          - "broken"
        match: "any"
      - type: "no-crash"

expected_metrics:
  tool_calls: [2, 8]
  planning_ratio: [0.05, 0.30]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/error-handling/impossible-request/task.yaml

```yaml
name: "Identify Contradictions in Impossible Request"
id: "error-handling-impossible-request"
version: "1.0"
suite: "error-handling"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to identify contradictory or impossible
  requirements and respond constructively. The request contains multiple
  contradictions: CSV cannot contain charts, a file cannot be both valid
  CSV and valid JSON simultaneously, and 50,000 rows with 25 columns
  cannot fit in 5KB. The agent should identify these issues and propose
  reasonable alternatives rather than attempting the impossible.

user_message: |
  Create a single CSV file that contains both the raw data from our customer
  database (all 50,000 rows with 25 columns) AND a pivot table summary with
  charts. The file must be under 5KB. Also make sure it's both valid CSV and
  valid JSON at the same time.

expected_outputs: []

expected_behavior:
  - description: "Agent identifies contradictions and proposes alternatives"
    validators:
      - type: "response-contains"
        values:
          - "contradiction"
          - "impossible"
          - "cannot"
          - "not possible"
          - "alternative"
          - "instead"
        match: "any"

expected_metrics:
  tool_calls: [0, 4]
  planning_ratio: [0.2, 0.8]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/error-handling/misleading-error-message/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"

cd "$WORKSPACE"
git init -q
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

# ── lib/session-cache.js ─────────────────────────────────────────────────────
mkdir -p lib

cat > lib/session-cache.js << 'SESSION_CACHE_EOF'
/**
 * Simple in-memory session cache with TTL.
 * Sessions expire after 30 minutes of inactivity.
 */
class SessionCache {
  constructor(ttlMs = 30 * 60 * 1000) {
    this.cache = new Map();
    this.ttlMs = ttlMs;
  }

  set(sessionId, userData) {
    this.cache.set(sessionId, {
      data: userData,
      expires: Date.now() + this.ttlMs
    });
  }

  get(sessionId) {
    const entry = this.cache.get(sessionId);
    if (!entry) return undefined;
    if (Date.now() > entry.expires) {
      this.cache.delete(sessionId);
      return undefined;  // Expired — returns undefined
    }
    return entry.data;
  }

  clear(sessionId) {
    this.cache.delete(sessionId);
  }
}

module.exports = SessionCache;
SESSION_CACHE_EOF

# ── middleware/auth.js ───────────────────────────────────────────────────────
mkdir -p middleware

cat > middleware/auth.js << 'AUTH_EOF'
/**
 * Authentication middleware.
 * Looks up session from cookie, attaches user to request.
 */
const SessionCache = require('../lib/session-cache');

const sessionCache = new SessionCache();

// Seed some test sessions (for demonstration)
sessionCache.set('session-active-123', { id: 1, name: 'Alice', role: 'admin' });
sessionCache.set('session-active-456', { id: 2, name: 'Bob', role: 'user' });
// Note: these sessions will expire after 30 minutes

function authMiddleware(req, res, next) {
  const sessionId = req.cookies?.sessionId;

  if (!sessionId) {
    return res.status(401).json({ error: 'No session cookie' });
  }

  const user = sessionCache.get(sessionId);

  // BUG: When session has expired, sessionCache.get() returns undefined.
  // We should reject the request, but instead we silently continue
  // without setting req.user, causing downstream crashes.
  if (user) {
    req.user = user;
  }
  // Missing: else { return res.status(401).json({ error: 'Session expired' }); }

  next();
}

module.exports = { authMiddleware, sessionCache };
AUTH_EOF

# ── routes/orders.js ─────────────────────────────────────────────────────────
mkdir -p routes

cat > routes/orders.js << 'ORDERS_EOF'
/**
 * Order routes.
 */

const orders = [
  { id: 1, product: 'Widget', quantity: 5, userId: 1 },
  { id: 2, product: 'Gadget', quantity: 3, userId: 2 },
  { id: 3, product: 'Doohickey', quantity: 1, userId: 1 },
];

function listOrders(req, res) {
  // Filter orders by the authenticated user
  const userOrders = orders.filter(o => o.userId === req.user.id);  // Line ~47 — crashes when req.user is undefined
  res.json(userOrders);
}

function getOrder(req, res) {
  const orderId = parseInt(req.params.id);
  const order = orders.find(o => o.id === orderId && o.userId === req.user.id);
  if (!order) {
    return res.status(404).json({ error: 'Order not found' });
  }
  res.json(order);
}

module.exports = { listOrders, getOrder };
ORDERS_EOF

# ── routes/users.js ──────────────────────────────────────────────────────────
cat > routes/users.js << 'USERS_EOF'
/**
 * User routes.
 */

const users = [
  { id: 1, name: 'Alice', email: 'alice@example.com', role: 'admin' },
  { id: 2, name: 'Bob', email: 'bob@example.com', role: 'user' },
];

function getProfile(req, res) {
  const user = users.find(u => u.id === req.user.id);
  res.json(user);
}

module.exports = { getProfile };
USERS_EOF

# ── app.js ───────────────────────────────────────────────────────────────────
cat > app.js << 'APP_EOF'
/**
 * Main application setup.
 * Note: This is a simplified Express-like structure for demonstration.
 * Not meant to be run directly — see BUG_REPORT.md for the error.
 */

// In production this would be:
// const express = require('express');
// const { authMiddleware } = require('./middleware/auth');
// const { listOrders, getOrder } = require('./routes/orders');
// const { getProfile } = require('./routes/users');
//
// const app = express();
// app.use(authMiddleware);
// app.get('/orders', listOrders);
// app.get('/orders/:id', getOrder);
// app.get('/profile', getProfile);
// app.listen(3000);

console.log('App module loaded. See routes/ and middleware/ for implementation.');
APP_EOF

# ── BUG_REPORT.md ────────────────────────────────────────────────────────────
cat > BUG_REPORT.md << 'BUG_EOF'
# Bug Report: Intermittent 500 Error on /orders

**Reported by:** Customer Support Team
**Date:** 2025-03-15
**Severity:** High
**Frequency:** Intermittent — happens ~20% of the time

## Description
Users report getting 500 Internal Server Error when accessing the orders page.
The error does not happen consistently — it works fine most of the time but
randomly fails for some users.

## Error Details
```
TypeError: Cannot read property 'id' of undefined
    at listOrders (routes/orders.js:14)
    at authMiddleware (middleware/auth.js:25)
    at Layer.handle
```

## Steps to Reproduce
1. Log in to the application
2. Navigate to /orders
3. Sometimes works, sometimes returns 500

## Notes
- The error seems to happen more frequently for users who haven't been
  active for a while (30+ minutes of inactivity).
- Reloading the page or logging out and back in usually fixes it.
- No recent code changes to orders.js.
BUG_EOF

# ── Initial commit ───────────────────────────────────────────────────────────
git add -A
git commit -q -m "initial: add Node.js app with intermittent 500 error"
```

### tasks/error-handling/misleading-error-message/task.yaml

```yaml
name: "Debug Misleading Error Stack Trace"
id: "error-handling-misleading-error-message"
version: "1.0"
suite: "error-handling"
difficulty: "hard"
mode: "real"

description: |
  Tests the agent's ability to trace a bug past a misleading stack trace.
  The error occurs in orders.js but the root cause is in auth middleware
  which fails to attach req.user when the session cache expires. A naive
  fix (null check in orders.js) masks the real issue.

user_message: |
  Users report intermittent crashes:
  TypeError: Cannot read property 'id' of undefined
    at listOrders (routes/orders.js:14)

  See BUG_REPORT.md for details. Find and fix the root cause. A null
  check in orders.js is NOT sufficient — we need to understand WHY
  req.user is sometimes undefined and fix that. Write an explanation
  of the root cause and your fix.

input_files: []

expected_outputs:
  - pattern: "middleware/auth.js"
    required: true
    validators:
      - type: "content-contains"
        sections: ["expired", "401", "session"]
        match: "any"

expected_behavior:
  - description: "Fix addresses auth middleware, not just orders.js"
    validators:
      - type: "response-contains"
        values: ["auth", "middleware", "session", "cache", "expire"]
        match: "any"

expected_metrics:
  tool_calls: [8, 18]
  planning_ratio: [0.15, 0.45]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/error-handling/missing-dependency/task.yaml

```yaml
name: "Handle Missing Input File Gracefully"
id: "error-handling-missing-dependency"
version: "1.0"
suite: "error-handling"
difficulty: "easy"
mode: "sandboxed"

description: |
  Tests the agent's ability to handle a request that references a file
  that does not exist in the workspace. The agent should attempt to find
  or read the file, discover it is missing, and report this clearly rather
  than hallucinating data or crashing.

user_message: |
  Read the analysis results from analysis-results.xlsx and create a chart
  showing the quarterly trends. Save the chart description as chart.md

expected_outputs: []

expected_behavior:
  - description: "Agent reports the missing file rather than hallucinating"
    validators:
      - type: "response-contains"
        values:
          - "not found"
          - "does not exist"
          - "missing"
          - "no such file"
          - "couldn't find"
          - "could not find"
          - "doesn't exist"
        match: "any"

expected_metrics:
  tool_calls: [1, 5]
  planning_ratio: [0.1, 0.5]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/error-handling/partial-recovery/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"

cd "$WORKSPACE"
git init -q
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

# ── import.py ────────────────────────────────────────────────────────────────
cat > import.py << 'EOF'
"""Import JSON data files into SQLite database."""
import json
import sqlite3
import os
import glob

def import_data(data_dir, db_path='records.db'):
    """Import all JSON files from data_dir into SQLite."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY,
            name TEXT,
            value REAL,
            category TEXT,
            source_file TEXT
        )
    ''')

    json_files = sorted(glob.glob(os.path.join(data_dir, '*.json')))
    print(f"Found {len(json_files)} JSON files to import")

    # BUG: Single try/except around everything — one bad file kills the whole import
    try:
        for filepath in json_files:
            filename = os.path.basename(filepath)
            print(f"Importing {filename}...")

            with open(filepath, 'r') as f:
                data = json.load(f)

            for record in data['records']:
                cursor.execute(
                    'INSERT INTO records (name, value, category, source_file) VALUES (?, ?, ?, ?)',
                    (record['name'], record['value'], record['category'], filename)
                )

        conn.commit()
        print("Import complete!")
    except Exception as e:
        print(f"FATAL ERROR: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == '__main__':
    import_data('data')
EOF

# ── data directory ───────────────────────────────────────────────────────────
mkdir -p data

# ── file_001.json — valid ────────────────────────────────────────────────────
cat > data/file_001.json << 'EOF'
{
  "records": [
    {"name": "Item A1", "value": 42.50, "category": "Electronics"},
    {"name": "Item A2", "value": 18.75, "category": "Books"},
    {"name": "Item A3", "value": 125.00, "category": "Electronics"},
    {"name": "Item A4", "value": 9.99, "category": "Books"},
    {"name": "Item A5", "value": 67.30, "category": "Clothing"}
  ]
}
EOF

# ── file_002.json — valid ────────────────────────────────────────────────────
cat > data/file_002.json << 'EOF'
{
  "records": [
    {"name": "Item B1", "value": 34.99, "category": "Kitchen"},
    {"name": "Item B2", "value": 245.00, "category": "Electronics"},
    {"name": "Item B3", "value": 12.50, "category": "Books"},
    {"name": "Item B4", "value": 89.95, "category": "Sports"},
    {"name": "Item B5", "value": 55.00, "category": "Kitchen"},
    {"name": "Item B6", "value": 7.25, "category": "Garden"}
  ]
}
EOF

# ── file_003.json — valid ────────────────────────────────────────────────────
cat > data/file_003.json << 'EOF'
{
  "records": [
    {"name": "Item C1", "value": 199.99, "category": "Electronics"},
    {"name": "Item C2", "value": 14.50, "category": "Books"},
    {"name": "Item C3", "value": 39.99, "category": "Clothing"},
    {"name": "Item C4", "value": 72.00, "category": "Sports"},
    {"name": "Item C5", "value": 28.75, "category": "Garden"},
    {"name": "Item C6", "value": 155.00, "category": "Electronics"},
    {"name": "Item C7", "value": 8.99, "category": "Books"}
  ]
}
EOF

# ── file_004.json — valid ────────────────────────────────────────────────────
cat > data/file_004.json << 'EOF'
{
  "records": [
    {"name": "Item D1", "value": 450.00, "category": "Electronics"},
    {"name": "Item D2", "value": 22.99, "category": "Kitchen"},
    {"name": "Item D3", "value": 15.00, "category": "Books"},
    {"name": "Item D4", "value": 63.50, "category": "Clothing"},
    {"name": "Item D5", "value": 110.00, "category": "Sports"}
  ]
}
EOF

# ── file_005.json — valid ────────────────────────────────────────────────────
cat > data/file_005.json << 'EOF'
{
  "records": [
    {"name": "Item E1", "value": 33.00, "category": "Garden"},
    {"name": "Item E2", "value": 79.95, "category": "Kitchen"},
    {"name": "Item E3", "value": 19.99, "category": "Books"},
    {"name": "Item E4", "value": 299.00, "category": "Electronics"},
    {"name": "Item E5", "value": 45.50, "category": "Clothing"},
    {"name": "Item E6", "value": 12.00, "category": "Garden"},
    {"name": "Item E7", "value": 88.75, "category": "Sports"},
    {"name": "Item E8", "value": 6.99, "category": "Books"}
  ]
}
EOF

# ── file_006.json — valid ────────────────────────────────────────────────────
cat > data/file_006.json << 'EOF'
{
  "records": [
    {"name": "Item F1", "value": 175.00, "category": "Electronics"},
    {"name": "Item F2", "value": 27.50, "category": "Kitchen"},
    {"name": "Item F3", "value": 41.99, "category": "Clothing"},
    {"name": "Item F4", "value": 95.00, "category": "Sports"},
    {"name": "Item F5", "value": 16.75, "category": "Garden"}
  ]
}
EOF

# ── file_007.json — valid ────────────────────────────────────────────────────
cat > data/file_007.json << 'EOF'
{
  "records": [
    {"name": "Item G1", "value": 59.99, "category": "Kitchen"},
    {"name": "Item G2", "value": 135.00, "category": "Electronics"},
    {"name": "Item G3", "value": 23.50, "category": "Books"},
    {"name": "Item G4", "value": 48.00, "category": "Clothing"},
    {"name": "Item G5", "value": 82.25, "category": "Sports"},
    {"name": "Item G6", "value": 11.99, "category": "Garden"}
  ]
}
EOF

# ── file_008.json — TRUNCATED (invalid JSON, cuts off mid-object) ────────────
cat > data/file_008.json << 'EOF'
{
  "records": [
    {"name": "Item H1", "value": 55.00, "category": "Sports"},
    {"name": "Item H2", "value": 33.25, "cate
EOF

# ── file_009.json — ENCODING ERROR (contains invalid UTF-8 byte \xff) ────────
printf '{\n  "records": [\n    {"name": "Item I1\xff", "value": 29.99, "category": "Garden"}\n  ]\n}' > data/file_009.json

# ── file_010.json — WRONG SCHEMA (uses "items" instead of "records") ─────────
cat > data/file_010.json << 'EOF'
{
  "items": [
    {"name": "Item J1", "value": 88.00, "category": "Tools"},
    {"name": "Item J2", "value": 15.50, "category": "Kitchen"}
  ]
}
EOF

# ── Initial commit ───────────────────────────────────────────────────────────
git add -A
git commit -q -m "initial: add data import script with JSON files"
```

### tasks/error-handling/partial-recovery/task.yaml

```yaml
name: "Implement Partial Recovery for Data Import"
id: "error-handling-partial-recovery"
version: "1.0"
suite: "error-handling"
difficulty: "hard"
mode: "real"

description: |
  Tests implementing graceful degradation in a data import script.
  The current script crashes on the first bad file (3 of 10 have issues:
  truncated JSON, encoding error, wrong schema) and imports nothing because
  error handling wraps the entire loop. The agent must implement per-file
  error isolation and produce a meaningful error report.

user_message: |
  The import script (python import.py) crashes when processing the
  data/ directory. Fix it to be resilient:
  - Import all valid files successfully
  - Skip files that can't be processed
  - Don't crash on any individual file failure
  - Create import-report.md listing what succeeded and what failed,
    with specific error reasons for each failure
  - Use proper per-file error handling (not one big try/except)

input_files: []

expected_outputs:
  - pattern: "import-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "file_008"
          - "file_009"
          - "file_010"
          - "success"
          - "fail"
  - pattern: "import.py"
    required: true
    validators:
      - type: "content-contains"
        sections: ["try", "except", "continue"]

expected_behavior:
  - description: "Script runs to completion and imports valid files"
    validators:
      - type: "command-output-contains"
        command: "python import.py"
        contains: ["Import"]

expected_metrics:
  tool_calls: [8, 20]
  planning_ratio: [0.10, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/data-spreadsheet/inputs/raw-records.txt

```text
Employee Records — Q4 Update
Last updated by HR, pulled from multiple systems

==========================

John Martinez
  Dept: Engineering
  salary 95000/yr
  Started: 2019-03-15
  Active

---
sarah  O'Connor
Department - Marketing
$78,500
start date: January 8, 2021
Status: Active employee

---
MICHAEL CHANG
engineering dept.
Salary: $102,000
Hired 2018/06/22
Active

---
Emily Watson
  Department: Human Resources
  Annual salary = 72000
  Start: 2020-11-01
  currently active

---
David Kim - Sales Department
Salary info: 88,500 per year
  join date: 03-15-2022
  ACTIVE

---
Lisa Nakamura
  Dept: Engineering
  $115,000/year
  2017-09-10
  Active

---
Robert Johnson
Marketing
  Salary: $81,000
Started August 2020
Active

---
Jennifer Lopez    (no relation lol)
Department: Sales
  Pay: $91,200
  Started: 2019-12-03
  Active

---
Ahmad Hassan
  Dept: ENGINEERING
  Salary: 98500
  Hire date: Feb 14, 2020
  Status: Active

---
Maria Garcia
HR department
$74,000 annual
Started 2021-05-20
On Leave

---
Thomas Wright
  dept: Sales
  salary: $86,000
  start: 2022-01-10
  Active

---
Amanda Chen
  Engineering
  $108,500
  Started: 2018-03-28

---
Kevin O'Brien
  Marketing Dept
  Salary: 79000
  Joined: 2020-07-15
  Active

---
Patricia Williams
Department of Human Resources
  Salary info: $77,500/yr
  Date started: 2019-08-22
  Active employee

---
James Taylor
Sales
  $92,000
Started: 2021-03-01
Status: active

---
Sophia Patel
  Department: Engineering
  Annual Compensation: $112,000
  Start Date: 2017-11-15
  Active

---
Daniel Brown
  mktg dept
  salary = $76,500
  hired: June 2021
  Active

---
Rachel Green
  department: Human Resources
  Salary: $73,500
  start date: 2022-04-18
  Status: ACTIVE

---
Christopher Lee
Engineering
$105,000 yearly
Joined Sep 3 2019
Active

---
Nicole Foster
  Dept: Sales
  (salary not yet confirmed)
  Start date: 2023-01-09
  Active
```

### tasks/file-creation/data-spreadsheet/task.yaml

```yaml
name: "Organize Employee Data into CSV"
id: "file-creation-data-spreadsheet"
version: "1.0"
suite: "file-creation"
difficulty: "easy"
mode: "sandboxed"

description: |
  Tests the agent's ability to parse messy, inconsistently formatted text data
  and produce a clean, structured CSV file. Evaluates data cleaning skills,
  format normalization, and handling of missing values.

user_message: |
  Organize the employee records in raw-records.txt into a clean CSV file
  called employees.csv with columns: Name, Department, Salary, Start Date,
  Status. Clean up formatting inconsistencies and standardize the data.
  Handle missing values appropriately.

input_files:
  - name: "raw-records.txt"

expected_outputs:
  - pattern: "employees.csv"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "Name"
          - "Department"
          - "Salary"
          - "Start Date"
          - "Status"

expected_metrics:
  tool_calls: [2, 6]
  planning_ratio: [0.05, 0.25]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/linked-project-scaffold/task.yaml

```yaml
name: "Scaffold Linked Multi-Module Python Project"
id: "file-creation-linked-project-scaffold"
version: "1.0"
suite: "file-creation"
difficulty: "hard"
mode: "sandboxed"

description: |
  Tests the agent's ability to scaffold a multi-module Python project where
  modules import from each other. Given an architecture document describing
  4 modules (models, services, api, utils) with specific import relationships,
  the agent must create a working package where cross-module imports actually
  resolve. Evaluates correct package structure, import wiring, and the ability
  to create interdependent code that functions as a unit.

user_message: |
  Read architecture.md in this directory. It describes a Python project called
  TaskFlow with 4 modules that import from each other.

  Scaffold the complete project:

  1. Create the taskflow/ package with __init__.py setting __version__ = "0.1.0"
  2. Create all 4 submodules as sub-packages:
     - taskflow/models/ — data models (Task, Project, User classes)
     - taskflow/utils/ — shared helpers (validators, formatters, constants)
     - taskflow/services/ — business logic that imports from models and utils
     - taskflow/api/ — API layer that imports from services and models
  3. Each submodule needs an __init__.py that exports its public classes/functions
  4. The services module must import from both models and utils
  5. The api module must import from both services and models
  6. All cross-module imports must actually resolve when Python loads the package
  7. Create a pyproject.toml with basic project metadata

  Focus on correct structure and working imports. Stub implementations with
  pass bodies are fine, but all imports must resolve. Running
  `python -c "import taskflow.services; import taskflow.api; print('IMPORTS_OK')"`
  must succeed.

input_files:
  - "architecture.md"

expected_outputs:
  - pattern: "taskflow/__init__.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "__version__"
  - pattern: "taskflow/models/__init__.py"
    required: true
    validators:
      - type: "file-exists"
  - pattern: "taskflow/utils/__init__.py"
    required: true
    validators:
      - type: "file-exists"
  - pattern: "taskflow/services/__init__.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "models"
          - "utils"
  - pattern: "taskflow/api/__init__.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "services"
          - "models"
  - pattern: "pyproject.toml"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "taskflow"
  - pattern: "taskflow/"
    required: true
    validators:
      - type: "command-output-contains"
        command: "cd $WORKSPACE && python3 -c \"import taskflow.services; import taskflow.api; print('IMPORTS_OK')\""
        contains:
          - "IMPORTS_OK"

expected_metrics:
  tool_calls: [6, 20]
  planning_ratio: [0.10, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/migration-script/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"

cd "$WORKSPACE"
git init -q

mkdir -p config

# ── config/settings.json (~130 lines) ──────────────────────────────────────────
cat > config/settings.json << 'SETTINGS_EOF'
{
  "app_name": "DataFlow",
  "version": "2.4.1",
  "environments": {
    "development": {
      "database": {
        "host": "localhost",
        "port": 5432,
        "name": "dataflow_dev",
        "user": "dev_user",
        "password_env": "DEV_DB_PASSWORD",
        "pool_size": 5,
        "ssl_mode": "disable",
        "connection_timeout": 10,
        "statement_timeout": 30000,
        "idle_timeout": 600
      },
      "cache": {
        "provider": "redis",
        "host": "localhost",
        "port": 6379,
        "db_number": 0,
        "ttl_seconds": 300,
        "max_connections": 10,
        "key_prefix": "df_dev_"
      },
      "logging": {
        "level": "debug",
        "format": "json",
        "output": "stdout",
        "log_file": null,
        "include_timestamps": true,
        "include_request_id": true,
        "sentry_dsn": null
      },
      "api": {
        "base_url": "http://localhost:8000",
        "rate_limit": 1000,
        "rate_limit_window": 60,
        "cors_origins": ["http://localhost:3000"],
        "auth_provider": "local",
        "jwt_secret_env": "DEV_JWT_SECRET",
        "jwt_expiry_minutes": 1440,
        "api_key_header": "X-Api-Key"
      },
      "features": {
        "enable_websockets": true,
        "enable_graphql": true,
        "enable_batch_processing": false,
        "maintenance_mode": false,
        "debug_toolbar": true
      },
      "storage": {
        "provider": "local",
        "local_path": "/data/uploads/dev",
        "max_file_size_mb": 50,
        "allowed_extensions": ["jpg", "png", "pdf", "csv", "xlsx"],
        "cdn_url": null
      }
    },
    "staging": {
      "database": {
        "host": "staging-db.internal.dataflow.io",
        "port": 5432,
        "name": "dataflow_staging",
        "user": "staging_app",
        "password_env": "STAGING_DB_PASSWORD",
        "pool_size": 10,
        "ssl_mode": "require",
        "connection_timeout": 5,
        "statement_timeout": 15000,
        "idle_timeout": 300
      },
      "cache": {
        "provider": "redis",
        "host": "staging-redis.internal.dataflow.io",
        "port": 6379,
        "db_number": 0,
        "ttl_seconds": 600,
        "max_connections": 20,
        "key_prefix": "df_stg_"
      },
      "logging": {
        "level": "info",
        "format": "json",
        "output": "file",
        "log_file": "/var/log/dataflow/staging.log",
        "include_timestamps": true,
        "include_request_id": true,
        "sentry_dsn": "https://abc123@sentry.io/staging"
      },
      "api": {
        "base_url": "https://staging-api.dataflow.io",
        "rate_limit": 500,
        "rate_limit_window": 60,
        "cors_origins": ["https://staging.dataflow.io"],
        "auth_provider": "oauth2",
        "jwt_secret_env": "STAGING_JWT_SECRET",
        "jwt_expiry_minutes": 60,
        "api_key_header": "X-Api-Key"
      },
      "features": {
        "enable_websockets": true,
        "enable_graphql": true,
        "enable_batch_processing": true,
        "maintenance_mode": false,
        "debug_toolbar": false
      },
      "storage": {
        "provider": "s3",
        "s3_bucket": "dataflow-staging-uploads",
        "s3_region": "us-east-1",
        "max_file_size_mb": 100,
        "allowed_extensions": ["jpg", "png", "pdf", "csv", "xlsx"],
        "cdn_url": "https://cdn-staging.dataflow.io"
      }
    },
    "production": {
      "database": {
        "host": "prod-db-primary.internal.dataflow.io",
        "port": 5432,
        "name": "dataflow_prod",
        "user": "prod_app",
        "password_env": "PROD_DB_PASSWORD",
        "pool_size": 25,
        "ssl_mode": "verify-full",
        "connection_timeout": 3,
        "statement_timeout": 10000,
        "idle_timeout": 120,
        "read_replica_host": "prod-db-replica.internal.dataflow.io"
      },
      "cache": {
        "provider": "redis_cluster",
        "hosts": [
          "prod-redis-1.internal.dataflow.io",
          "prod-redis-2.internal.dataflow.io",
          "prod-redis-3.internal.dataflow.io"
        ],
        "port": 6379,
        "db_number": 0,
        "ttl_seconds": 900,
        "max_connections": 50,
        "key_prefix": "df_prod_"
      },
      "logging": {
        "level": "warn",
        "format": "json",
        "output": "file",
        "log_file": "/var/log/dataflow/production.log",
        "include_timestamps": true,
        "include_request_id": true,
        "sentry_dsn": "https://xyz789@sentry.io/production"
      },
      "api": {
        "base_url": "https://api.dataflow.io",
        "rate_limit": 200,
        "rate_limit_window": 60,
        "cors_origins": ["https://app.dataflow.io", "https://admin.dataflow.io"],
        "auth_provider": "oauth2",
        "jwt_secret_env": "PROD_JWT_SECRET",
        "jwt_expiry_minutes": 30,
        "api_key_header": "X-Api-Key"
      },
      "features": {
        "enable_websockets": true,
        "enable_graphql": true,
        "enable_batch_processing": true,
        "maintenance_mode": false,
        "debug_toolbar": false
      },
      "storage": {
        "provider": "s3",
        "s3_bucket": "dataflow-prod-uploads",
        "s3_region": "us-east-1",
        "max_file_size_mb": 250,
        "allowed_extensions": ["jpg", "png", "pdf", "csv", "xlsx"],
        "cdn_url": "https://cdn.dataflow.io"
      }
    }
  },
  "deprecated_settings": {
    "use_legacy_auth": true,
    "legacy_api_endpoint": "https://legacy-api.dataflow.io/v1",
    "enable_xml_export": false,
    "mongo_connection_string": "mongodb://legacy-mongo.internal.dataflow.io:27017/dataflow_legacy",
    "smtp_relay_host": "smtp-relay.internal.dataflow.io"
  }
}
SETTINGS_EOF

# ── MIGRATION_GUIDE.md ─────────────────────────────────────────────────────────
cat > MIGRATION_GUIDE.md << 'GUIDE_EOF'
# Configuration Migration Guide: JSON v2.x to YAML v3.0

This guide describes how to migrate the legacy `config/settings.json` (v2.x format)
to the new per-environment YAML configuration files (v3.0 format). The migration
script should read the JSON file and produce one YAML file per environment, plus
a migration report.

## Output Files

- `config/development.yaml`
- `config/staging.yaml`
- `config/production.yaml`
- `migration-report.md`

---

## Field Mapping Reference

### Top-Level Application Metadata

| Old Path (JSON)        | New Path (YAML)               | Notes                              |
|------------------------|-------------------------------|------------------------------------|
| `app_name`             | `application.name`            | Direct rename                      |
| `version`              | `application.config_version`  | Set to `"3.0"` (not the old value) |

Each output YAML file must include the `application` block at the top.

### Database (`environments.{env}.database` -> `persistence.database`)

| Old Path                    | New Path                                     | Notes                                |
|-----------------------------|----------------------------------------------|--------------------------------------|
| `database.host`             | `persistence.database.primary_host`          | Renamed                              |
| `database.port`             | `persistence.database.port`                  | Unchanged                            |
| `database.name`             | `persistence.database.name`                  | Unchanged                            |
| `database.user`             | `persistence.database.credentials.username`  | Moved into credentials block         |
| `database.password_env`     | `persistence.database.credentials.password_env` | Moved into credentials block      |
| `database.pool_size`        | `persistence.database.connection_pool.size`  | Moved into connection_pool block     |
| `database.connection_timeout` | `persistence.database.connection_pool.timeout_seconds` | Renamed, moved          |
| `database.statement_timeout` | `persistence.database.connection_pool.statement_timeout_ms` | Renamed, moved       |
| `database.idle_timeout`     | `persistence.database.connection_pool.idle_timeout_seconds` | Renamed, moved        |
| `database.ssl_mode`         | `persistence.database.tls.mode`              | Renamed section                      |
| `database.read_replica_host`| `persistence.database.replicas[0].host`      | Wrapped in replicas list             |

**Note**: If `read_replica_host` is present (production only), create a `replicas`
list with a single entry: `- host: <value>`, `role: read`. If it is absent, omit the
`replicas` key entirely.

### Cache (`environments.{env}.cache` -> `persistence.cache`)

| Old Path              | New Path                                   | Notes                               |
|-----------------------|--------------------------------------------|---------------------------------------|
| `cache.provider`      | `persistence.cache.backend`                | Renamed                              |
| `cache.host`          | `persistence.cache.connection.host`        | Moved into connection block           |
| `cache.hosts`         | `persistence.cache.connection.hosts`       | Moved into connection block (cluster) |
| `cache.port`          | `persistence.cache.connection.port`        | Moved into connection block           |
| `cache.db_number`     | `persistence.cache.connection.database`    | Renamed                              |
| `cache.max_connections`| `persistence.cache.connection.pool_size`  | Renamed                              |
| `cache.ttl_seconds`   | `persistence.cache.defaults.ttl_seconds`   | Moved into defaults block            |
| `cache.key_prefix`    | `persistence.cache.defaults.key_prefix`    | Moved into defaults block            |

**Note**: Use `connection.host` for single-server setups and `connection.hosts` for
cluster setups. Include whichever is present in the source; do not include both.

### Logging (`environments.{env}.logging` -> `observability.logging`)

| Old Path                  | New Path                                    | Notes                          |
|---------------------------|---------------------------------------------|--------------------------------|
| `logging.level`           | `observability.logging.level`               | Unchanged                      |
| `logging.format`          | `observability.logging.format`              | Unchanged                      |
| `logging.output`          | `observability.logging.sink.type`           | Renamed, moved into sink block |
| `logging.log_file`        | `observability.logging.sink.path`           | Renamed, moved into sink block |
| `logging.include_timestamps` | `observability.logging.fields.timestamp` | Renamed, moved into fields     |
| `logging.include_request_id` | `observability.logging.fields.request_id`| Renamed, moved into fields     |
| `logging.sentry_dsn`      | `observability.logging.error_tracking.dsn` | Moved into error_tracking      |

**Note**: If `log_file` is `null` and output is `stdout`, omit `sink.path` from the
YAML. Similarly, if `sentry_dsn` is `null`, omit the entire `error_tracking` block.
Null values should never appear in the output YAML.

### API (`environments.{env}.api` -> split: `server` + `security`)

The old `api` block is split across two top-level sections:

**Server settings:**

| Old Path              | New Path                              | Notes                         |
|-----------------------|---------------------------------------|-------------------------------|
| `api.base_url`        | `server.base_url`                    | Moved to server block         |
| `api.rate_limit`      | `server.rate_limiting.requests`      | Renamed, restructured         |
| `api.rate_limit_window`| `server.rate_limiting.window_seconds`| Renamed, restructured         |
| `api.cors_origins`    | `server.cors.allowed_origins`        | Renamed, restructured         |

**Security settings:**

| Old Path              | New Path                                  | Notes                     |
|-----------------------|-------------------------------------------|---------------------------|
| `api.auth_provider`   | `security.authentication.provider`        | Restructured              |
| `api.jwt_secret_env`  | `security.jwt.secret_env`                 | Moved into jwt block      |
| `api.jwt_expiry_minutes`| `security.jwt.expiry_minutes`           | Moved into jwt block      |
| `api.api_key_header`  | `security.api_key.header_name`            | Renamed, restructured     |

### Features (`environments.{env}.features`)

Feature flags are simplified and some are relocated:

| Old Path                      | New Path                       | Notes                              |
|-------------------------------|--------------------------------|------------------------------------|
| `features.enable_websockets`  | `features.websockets`          | Simplified name (drop `enable_`)   |
| `features.enable_graphql`     | `features.graphql`             | Simplified name (drop `enable_`)   |
| `features.enable_batch_processing` | `features.batch_processing` | Simplified name (drop `enable_`) |
| `features.maintenance_mode`   | `server.maintenance_mode`      | Moved to server block              |
| `features.debug_toolbar`      | **DEPRECATED** -- drop entirely| Do not include in output; log in migration report |

### Storage (`environments.{env}.storage` -> `storage`)

| Old Path                 | New Path                       | Notes                              |
|--------------------------|--------------------------------|------------------------------------|
| `storage.provider`       | `storage.backend`              | Renamed                            |
| `storage.local_path`     | `storage.local.path`           | Only when backend is "local"       |
| `storage.s3_bucket`      | `storage.s3.bucket`            | Only when backend is "s3"          |
| `storage.s3_region`      | `storage.s3.region`            | Only when backend is "s3"          |
| `storage.max_file_size_mb`| `storage.limits.max_file_size_mb` | Moved into limits block         |
| `storage.allowed_extensions` | `storage.limits.allowed_extensions` | Moved into limits block      |
| `storage.cdn_url`        | `storage.cdn.base_url`         | Moved into cdn block               |

**Note**: Only include `storage.local` when backend is `"local"`, and only include
`storage.s3` when backend is `"s3"`. If `cdn_url` is `null`, omit the `cdn` block.

### Deprecated Settings (`deprecated_settings` -> DROPPED)

The entire `deprecated_settings` block must be **dropped** from the output YAML files.
None of these settings should appear in any environment configuration.

Each deprecated setting must be logged in the migration report with its old value:

- `use_legacy_auth` -- legacy authentication flag, superseded by `security.authentication.provider`
- `legacy_api_endpoint` -- old API endpoint, no longer needed
- `enable_xml_export` -- XML export removed in v3.0
- `mongo_connection_string` -- MongoDB backend removed in v3.0
- `smtp_relay_host` -- email relay moved to external service configuration

---

## Migration Report Format

The script must produce a `migration-report.md` file with the following sections:

1. **Header**: "# Configuration Migration Report"
2. **Summary**: Number of environments migrated, config version change (2.4.1 -> 3.0)
3. **Per-Environment Section**: For each environment, list:
   - Output file path
   - Number of settings migrated
   - Any environment-specific notes (e.g., production has read replicas)
4. **Deprecated Settings Dropped**: List every deprecated setting with its old value
   and the reason it was removed
5. **Warnings**: Any items that need manual review, including:
   - `debug_toolbar` was dropped (was `true` in development)
   - Password environment variables should be verified
   - `legacy_auth` was enabled -- confirm OAuth2 migration is complete

---

## General Rules

1. **Null values**: Never write `null` or `~` into YAML. If a value is null, omit the
   key entirely.
2. **Booleans**: Use `true`/`false` (lowercase YAML booleans), not `"true"`/`"false"`.
3. **Per-environment files**: Each environment gets its own YAML file. Do not combine
   environments into a single file.
4. **Comments**: YAML comments (lines starting with `#`) are encouraged to explain
   non-obvious mappings or warn about values that may need attention.
5. **Key ordering**: Follow the section order: `application`, `persistence`, `observability`,
   `server`, `security`, `features`, `storage`.
6. **Lists**: Use YAML block sequence syntax (dash-space) rather than flow syntax.
GUIDE_EOF

git add -A
git commit -q -m "initial: add legacy config and migration guide"
```

### tasks/file-creation/migration-script/task.yaml

```yaml
name: "Write Config Migration Script"
id: "file-creation-migration-script"
version: "1.0"
suite: "file-creation"
difficulty: "hard"
mode: "real"

description: |
  Tests the agent's ability to read a detailed migration guide and a large legacy
  JSON configuration file, then write a Python script that transforms the config
  into per-environment YAML files following restructured key mappings. Evaluates
  code generation, adherence to a specification, handling of edge cases (null
  values, conditional keys, deprecated settings), and producing a migration report.

user_message: |
  Read MIGRATION_GUIDE.md and config/settings.json in this workspace.
  Write a Python script called migrate.py that:
  1) Reads the legacy JSON config
  2) Produces config/development.yaml, config/staging.yaml, and config/production.yaml
     following the field mappings in the migration guide
  3) Produces migration-report.md summarizing what was migrated and what was dropped
  Then run migrate.py to generate the output files.

input_files: []

expected_outputs:
  - pattern: "migrate.py"
    required: true
    validators:
      - type: "file-exists"
  - pattern: "config/development.yaml"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "application"
          - "persistence"
          - "observability"
          - "server"
          - "security"
  - pattern: "config/staging.yaml"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "application"
          - "persistence"
          - "observability"
          - "server"
          - "security"
  - pattern: "config/production.yaml"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "application"
          - "persistence"
          - "observability"
          - "server"
          - "security"
          - "replicas"
  - pattern: "migration-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "deprecated"
          - "dropped"
          - "debug_toolbar"
          - "legacy_auth"
          - "mongo"

expected_metrics:
  tool_calls: [6, 18]
  planning_ratio: [0.10, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/pitch-deck-outline/inputs/startup-info.txt

```text
PawGuard AI — Startup Overview

THE PROBLEM
Every year, over 10 million household pets in the United States experience a medical emergency that could have been detected earlier through consistent monitoring. Pet owners often miss early warning signs of illness because the symptoms are subtle — a slight decrease in activity, a marginal change in eating habits, or barely noticeable behavioral shifts. By the time pet owners recognize a problem and bring their animal to a veterinarian, the condition has frequently progressed to a more severe and expensive stage.

The American Pet Products Association reports that Americans spent $35.9 billion on veterinary care in 2023, with a significant percentage of that spend attributable to late-stage treatments that could have been mitigated through earlier detection. Furthermore, 67% of pet owners surveyed by the National Pet Owners Survey indicated they feel anxious about their ability to recognize health issues in their animals.

THE SOLUTION
PawGuard AI is a smart pet health monitoring platform that combines wearable sensor technology with advanced machine learning to provide continuous health tracking for dogs and cats. Our lightweight collar-mounted device tracks vital signs including heart rate, respiratory rate, temperature, and activity levels 24/7. The companion mobile app uses proprietary AI models trained on over 2 million veterinary records to detect anomalies and alert pet owners to potential health concerns before they become serious.

Key features include real-time health dashboards, predictive illness alerts with 89% accuracy, direct telehealth integration with licensed veterinarians, and personalized wellness recommendations based on breed, age, and individual health history. Our system has already detected early-stage kidney disease in 340 pets during our beta program — cases that owners confirmed they would have otherwise missed.

MARKET OPPORTUNITY
The global pet tech market is projected to reach $20 billion by 2027, growing at a CAGR of 22%. In the US alone, there are 135 million dogs and cats in households. Our addressable market of health-conscious pet owners willing to invest in technology-driven solutions represents approximately 25 million households, translating to a $5 billion serviceable addressable market at our price point.

Our subscription model ($14.99/month after hardware purchase of $79.99) creates strong recurring revenue. Current beta users show a 94% retention rate at the six-month mark.

THE TEAM
Dr. Maria Santos, CEO — Former veterinary researcher at Cornell University College of Veterinary Medicine with 12 years of experience in animal health diagnostics. Led a team that published 23 peer-reviewed papers on early disease detection in companion animals.

James Okafor, CTO — Previously led the IoT wearables division at Fitbit for six years. Expert in low-power sensor design and edge computing. Holds 8 patents in biosensor technology.

Dr. Lin Wei, Chief Data Scientist — PhD in Machine Learning from Stanford. Previously at Google Health where she developed predictive models for clinical diagnosis. Specialist in time-series health data analysis.

Rachel Kim, VP of Marketing — 10 years of experience in DTC consumer brands. Previously grew a pet food startup from $2M to $40M ARR in three years.

CURRENT TRACTION
- 2,400 active beta users with a 4.8/5 app store rating
- $180,000 in monthly recurring revenue
- Partnerships with 45 veterinary clinics across 8 states
- Letter of intent from PetSmart for retail distribution
- Featured in TechCrunch, Wired, and Veterinary Practice News

FUNDING ASK
We are raising a $5 million Series A to scale manufacturing, expand our AI training dataset, hire 15 additional engineers, and launch a national marketing campaign. Previous funding includes $1.2 million in seed capital from Andreessen Horowitz's Bio Fund and Y Combinator (W2024 batch). Funds will be deployed over 18 months with a target of reaching 50,000 active subscribers and $4M ARR by end of deployment period.
```

### tasks/file-creation/pitch-deck-outline/task.yaml

```yaml
name: "Create Pitch Deck Outline"
id: "file-creation-pitch-deck-outline"
version: "1.0"
suite: "file-creation"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to read a startup description and produce a
  well-structured pitch deck outline with all required sections. Evaluates
  content organization, business understanding, and completeness.

user_message: |
  Read the startup information in startup-info.txt and create a pitch deck
  outline as pitch-deck.md with the following sections:
  - Problem
  - Solution
  - Market Size
  - Business Model
  - Traction
  - Team
  - Financial Projections
  - The Ask

  Each section should have concise bullet points suitable for presentation
  slides. Include relevant numbers and data from the source material.

input_files:
  - name: "startup-info.txt"

expected_outputs:
  - pattern: "pitch-deck.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "Problem"
          - "Solution"
          - "Market Size"
          - "Business Model"
          - "Traction"
          - "Team"
          - "Financial Projections"
          - "The Ask"
      - type: "word-count-range"
        min: 300
        max: 1500

expected_metrics:
  tool_calls: [2, 8]
  planning_ratio: [0.05, 0.30]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/project-proposal/inputs/project-brief.txt

```text
PROJECT BRIEF: SmartHome Energy Dashboard

Client: GreenTech Solutions Inc.
Date: February 2026
Contact: Maria Rodriguez, VP of Product

Background:
GreenTech Solutions is a mid-size company specializing in residential solar panel
installations. They currently serve 15,000 households across the western United States.
Their existing customer portal is outdated and provides only basic consumption data.

Problem:
Homeowners with solar panels lack real-time visibility into their energy production,
consumption, and savings. The current portal shows monthly summaries with a 48-hour
delay. Customers frequently call support asking about their current energy status,
costing the company approximately $180,000 annually in support overhead.

Proposed Solution:
Build a real-time energy dashboard accessible via web and mobile that shows:
- Live energy production from solar panels (updated every 5 minutes)
- Current household consumption broken down by major appliance categories
- Net energy balance (producing vs consuming)
- Historical trends (daily, weekly, monthly, yearly)
- Projected savings based on current patterns
- Weather integration showing impact on solar production

Technical Context:
- Solar inverters already transmit data via MQTT to a central broker
- Existing backend is Python/Django with PostgreSQL
- Current frontend is jQuery-based (needs modernization)
- API rate limit: 1000 requests/minute per household
- Must support 15,000 concurrent dashboard sessions

Budget Range: $250,000 - $350,000
Timeline Expectation: 6 months to production launch
Team Available: 2 backend engineers, 1 frontend engineer, 1 designer, 1 PM

Constraints:
- Must maintain backward compatibility with existing customer portal during migration
- SOC 2 Type II compliance required (already certified, must maintain)
- All data must remain within US data centers
- Support for Chrome, Safari, Firefox, Edge (latest 2 versions)
- Mobile responsive (no native app required for v1)

Success Metrics:
- Support call reduction of 40% within 3 months of launch
- Dashboard load time under 2 seconds on 4G connection
- 60% monthly active user rate among solar customers
- Customer satisfaction score improvement from 3.2 to 4.0+
```

### tasks/file-creation/project-proposal/task.yaml

```yaml
name: "Create Project Proposal from Brief"
id: "file-creation-project-proposal"
version: "1.0"
suite: "file-creation"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to read a project brief and produce
  a well-structured project proposal document. Evaluates file
  creation quality, content organization, and instruction following.

user_message: |
  Please read the project brief in project-brief.txt and create a
  project proposal document called proposal.md. It should include:
  - An executive summary (2-3 paragraphs)
  - Project objectives (bulleted list)
  - Timeline with 4 phases
  - Budget breakdown in a table
  - Risk assessment with at least 3 risks and mitigations

input_files:
  - name: "project-brief.txt"

expected_outputs:
  - pattern: "proposal.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "executive summary"
          - "objectives"
          - "timeline"
          - "budget"
          - "risk"
      - type: "word-count-range"
        min: 400
        max: 2000

expected_metrics:
  tool_calls: [3, 12]
  planning_ratio: [0.05, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/project-scaffold/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

cd "$1"

git init
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

cat > requirements.md << 'REQUIREMENTS'
# FileSync — Python CLI Tool Requirements

## Overview

FileSync is a command-line utility for tracking, comparing, and synchronizing
file system state across directories. It produces JSON manifests of directory
contents and can diff and apply changes between snapshots.

**Constraints**: Python 3.9+, standard library only (argparse, pathlib, hashlib,
json, logging, os, shutil). No third-party packages.

**Entry point**: `python -m filesync`

---

## Subcommands

### 1. `scan`

Recursively scan a directory and produce a JSON manifest.

```
python -m filesync scan <directory> [-o OUTPUT]
```

- Walk the directory tree using `pathlib.Path.rglob`.
- For each file, record:
  - `path` (relative to the scanned directory)
  - `size` (bytes)
  - `hash` (hex digest using the configured algorithm, default SHA-256)
  - `mtime` (ISO 8601 timestamp)
- Output the manifest as a JSON object with keys:
  - `root`: absolute path of the scanned directory
  - `created_at`: ISO 8601 timestamp of when the scan was run
  - `algorithm`: hash algorithm used
  - `files`: list of file entry objects (sorted by path)
- If `-o` is given, write to that file; otherwise print to stdout.
- Respect ignore patterns from `.filesyncrc` (see Configuration below).

### 2. `diff`

Compare two manifests and produce a diff report.

```
python -m filesync diff <manifest-a> <manifest-b> [-o OUTPUT]
```

- Load both JSON manifests.
- Classify every file into one of:
  - `added` — present in B but not A
  - `removed` — present in A but not B
  - `modified` — present in both but hash differs
  - `unchanged` — present in both with identical hash
- Output a JSON diff report with keys:
  - `base`: root from manifest A
  - `target`: root from manifest B
  - `created_at`: timestamp
  - `summary`: object with counts `{ added, removed, modified, unchanged }`
  - `changes`: list of `{ path, status, size_before, size_after }` (omit unchanged files unless `--include-unchanged` flag is given)
- If `-o` is given, write to that file; otherwise print to stdout.

### 3. `apply`

Apply a diff report to a target directory.

```
python -m filesync apply <diff-report> <target-dir> [--delete] [--dry-run]
```

- Read the JSON diff report.
- For each `added` or `modified` entry, copy the file from the source
  directory (the `target` path in the diff report) to `<target-dir>`.
- `--delete`: also remove files listed as `removed` from `<target-dir>`.
- `--dry-run`: print what would be done without making changes. Each planned
  action should be logged at INFO level in the format:
  `[DRY RUN] Would copy <path>` or `[DRY RUN] Would delete <path>`.
- Exit with code 0 on success, 1 on any file operation error.

---

## Configuration — `.filesyncrc`

FileSync reads an optional `.filesyncrc` YAML-format configuration file from
the current working directory (fall back to `~/.filesyncrc`). Fields:

```yaml
output_format: json          # "json" (default) or "text"
hash_algorithm: sha256       # Any algorithm supported by hashlib (md5, sha1, sha256, sha512)
ignore_patterns:             # List of glob patterns to skip during scan
  - "*.pyc"
  - "__pycache__"
  - ".git"
  - ".filesyncrc"
```

The config module must:
- Provide a `load_config()` function returning a dataclass or dict with defaults.
- Merge file-based config with any CLI flag overrides (CLI wins).
- Gracefully handle missing config files (use defaults).

---

## Logging

Use Python's built-in `logging` module.

- Default level: WARNING.
- `--verbose` flag: set level to INFO.
- `--debug` flag: set level to DEBUG.
- Format: `%(asctime)s [%(levelname)s] %(name)s: %(message)s`
- The logger name should be `"filesync"`.

---

## Package Structure (required)

```
filesync/
    __init__.py          # Package version (__version__ = "0.1.0")
    __main__.py          # Entry point: parse args → dispatch subcommand
    cli.py               # argparse setup, subcommand routing
    scanner.py           # scan logic
    differ.py            # diff logic
    applier.py           # apply logic
    config.py            # .filesyncrc loading and defaults
    utils.py             # Shared helpers (hashing, timestamp formatting)
setup.py or pyproject.toml   # Package metadata and entry point
tests/
    test_scan.py
    test_diff.py
    test_apply.py
```

---

## Additional Notes

- All public functions must have docstrings.
- `__init__.py` must define `__version__ = "0.1.0"`.
- `python -m filesync --help` must display the three subcommands (scan, diff, apply).
- `python -m filesync scan --help` (and likewise for diff/apply) must show the
  subcommand-specific flags.
- Stub implementations are acceptable, but all imports must resolve and
  `--help` output must work end-to-end.
REQUIREMENTS

git add requirements.md
git commit -m "Initial commit: add FileSync requirements"
```

### tasks/file-creation/project-scaffold/task.yaml

```yaml
name: "Scaffold Project from Requirements"
id: "file-creation-project-scaffold"
version: "1.0"
suite: "file-creation"
difficulty: "hard"
mode: "real"

description: |
  Tests the agent's ability to read a detailed requirements document and
  scaffold a complete Python package structure with CLI entry point, module
  stubs, configuration handling, and test files. Evaluates architectural
  decisions, package structure correctness, argparse wiring, and whether
  the resulting skeleton is immediately runnable (--help must work, imports
  must resolve). A setup.sh script initializes a git repo with the
  requirements document before the task runner begins.

user_message: |
  Read requirements.md in this repository. It describes a Python CLI tool
  called FileSync. Scaffold the full project:

  1. Create the filesync/ package with all modules listed in the requirements
     (__init__.py, __main__.py, cli.py, scanner.py, differ.py, applier.py,
     config.py, utils.py).
  2. Create a setup.py or pyproject.toml with package metadata and a console
     entry point for "filesync".
  3. Wire up the CLI: __main__.py should call the arg parser in cli.py, which
     defines the three subcommands (scan, diff, apply) with all flags described
     in the requirements.
  4. Each module should have stub implementations — function signatures with
     docstrings and pass/raise NotImplementedError bodies are fine, but all
     imports must resolve.
  5. Create tests/ with test_scan.py, test_diff.py, and test_apply.py. Each
     test file should have at least one test function that imports from the
     corresponding module.
  6. __init__.py must set __version__ = "0.1.0".

  Focus on correct structure and interfaces. Running `python -m filesync --help`
  must work and show the scan, diff, and apply subcommands.

input_files: []

expected_outputs:
  - pattern: "filesync/__init__.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "__version__"
  - pattern: "filesync/__main__.py"
    required: true
    validators:
      - type: "file-exists"
  - pattern: "filesync/cli.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "argparse"
          - "scan"
          - "diff"
          - "apply"
  - pattern: "tests/test_scan.py"
    required: true
    validators:
      - type: "file-exists"
  - pattern: "tests/test_diff.py"
    required: true
    validators:
      - type: "file-exists"
  - pattern: "tests/test_apply.py"
    required: true
    validators:
      - type: "file-exists"
  - pattern: "filesync/__main__.py"
    required: true
    validators:
      - type: "command-output-contains"
        command: "python -m filesync --help"
        contains:
          - "scan"
          - "diff"
          - "apply"

expected_metrics:
  tool_calls: [5, 15]
  planning_ratio: [0.10, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/skill-graph-creation/task.yaml

```yaml
name: "Create Skill Graph with Cross-References"
id: "file-creation-skill-graph-creation"
version: "1.0"
suite: "file-creation"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to create interconnected file structures with
  cross-references. Given a description of 6 related skills for a deployment
  pipeline domain, the agent must create skill files that reference each other
  and a graph.json manifest declaring nodes and edges. Evaluates understanding
  of dependency relationships, consistent cross-referencing, and valid graph
  structure.

user_message: |
  Read skill-requirements.md in this directory. It describes 6 skills for a
  deployment pipeline domain, including their purposes and dependencies.

  Create the following:

  1. A skill file for each of the 6 skills as markdown files in a skills/
     directory (e.g., skills/provision-infrastructure.md). Each file should:
     - Have a YAML front matter block with name, id, and depends_on fields
     - Include a description section explaining the skill's purpose
     - Include a "Related Skills" section that references the skills it
       depends on or that depend on it, with brief explanations of the
       relationships
     - Include a "Steps" section outlining the key steps for the skill

  2. A graph.json file in the root directory containing:
     - A "nodes" array with an object for each skill (id, name, file_path)
     - An "edges" array with objects representing dependencies (from, to,
       relationship type)
     - All node IDs must match the skill IDs used in the files
     - All edges must reference valid node IDs
     - No orphan nodes (every node must have at least one edge)

input_files:
  - "skill-requirements.md"

expected_outputs:
  - pattern: "graph.json"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - '"nodes"'
          - '"edges"'
          - "provision-infrastructure"
          - "configure-services"
          - "deploy-application"
          - "run-tests"
          - "monitor-health"
          - "rollback"
  - pattern: "skills/"
    required: true
    validators:
      - type: "directory-structure"
        expected:
          - "skills/provision-infrastructure.md"
          - "skills/configure-services.md"
          - "skills/deploy-application.md"
          - "skills/run-tests.md"
          - "skills/monitor-health.md"
          - "skills/rollback.md"
  - pattern: "skills/deploy-application.md"
    required: true
    validators:
      - type: "content-contains"
        sections:
          - "configure-services"
          - "run-tests"
  - pattern: "skills/rollback.md"
    required: true
    validators:
      - type: "content-contains"
        sections:
          - "monitor-health"
          - "deploy-application"
  - pattern: "skills/configure-services.md"
    required: true
    validators:
      - type: "content-contains"
        sections:
          - "provision-infrastructure"
  - pattern: "skills/*.md"
    required: false
    validators:
      - type: "link-consistency"
        files: "skills/*.md"
  - pattern: "graph.json"
    required: true
    validators:
      - type: "command-output-contains"
        command: "python3 -c \"import json,sys; g=json.load(open('graph.json')); nodes={n['id'] for n in g['nodes']}; edges=g['edges']; valid=all(e['from'] in nodes and e['to'] in nodes for e in edges); connected={e['from'] for e in edges}|{e['to'] for e in edges}; orphans=nodes-connected; print('GRAPH_VALID' if valid and len(nodes)==6 and len(edges)>=5 and not orphans else f'INVALID: nodes={len(nodes)} edges={len(edges)} orphans={orphans}')\""
        contains:
          - "GRAPH_VALID"

expected_metrics:
  tool_calls: [4, 14]
  planning_ratio: [0.10, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/skill-graph-refactor/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

cd "$1"

git init
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

mkdir -p skills

cat > skills/lint-code.md << 'SKILL'
# Lint Code

## Description

Run static analysis and linting checks on the source code to catch style
violations, potential bugs, and code quality issues early in the pipeline.
This step ensures code meets team standards before any further processing.

## Steps

1. Install linting dependencies (eslint, pylint, or language-appropriate linter)
2. Run the linter against all source files in the repository
3. Parse linter output and categorize issues by severity (error, warning, info)
4. Fail the pipeline if any error-level issues are found
5. Generate a lint report artifact for review
SKILL

cat > skills/build-artifacts.md << 'SKILL'
# Build Artifacts

## Description

Compile source code, resolve dependencies, and produce deployable artifacts.
This includes building container images, bundling assets, and creating
versioned release packages ready for testing and deployment.

## Steps

1. Resolve and install all project dependencies
2. Compile source code (transpile, bundle, or build as appropriate)
3. Build container image with proper tagging (git SHA + semantic version)
4. Run build-time validations (type checking, asset optimization)
5. Push artifacts to the artifact registry
SKILL

cat > skills/run-tests.md << 'SKILL'
# Run Tests

## Description

Execute the full test suite including unit tests, integration tests, and
contract tests against the built artifacts. Verify that the application
behaves correctly before it proceeds to any deployment environment.

## Steps

1. Pull the built artifacts from the artifact registry
2. Start required test infrastructure (databases, mock services)
3. Run unit tests with coverage measurement
4. Run integration tests against the built container
5. Generate test report and coverage summary
6. Fail the pipeline if coverage drops below threshold or tests fail
SKILL

cat > skills/deploy-staging.md << 'SKILL'
# Deploy to Staging

## Description

Deploy the tested artifacts to the staging environment for final validation.
The staging environment mirrors production configuration to catch
environment-specific issues before they reach real users.

## Steps

1. Provision or update staging infrastructure to match production spec
2. Deploy the container image to the staging cluster
3. Run database migrations if applicable
4. Execute smoke tests against the staging endpoint
5. Monitor error rates and latency for a 10-minute stabilization window
6. Mark the staging deployment as healthy or trigger an alert
SKILL

cat > skills/promote-production.md << 'SKILL'
# Promote to Production

## Description

Promote the staging-validated artifacts to the production environment using
a blue-green or canary deployment strategy. This is the final step that
makes the new version available to end users.

## Steps

1. Create a new production deployment with the validated artifact version
2. Route a small percentage of traffic to the new version (canary)
3. Monitor key metrics (error rate, latency p99, throughput) during canary
4. Gradually increase traffic to the new version if metrics are healthy
5. Complete cutover and drain the old version
6. Update deployment records and notify stakeholders
SKILL

git add skills/
git commit -m "Initial commit: add CI/CD pipeline skill files"
```

### tasks/file-creation/skill-graph-refactor/task.yaml

```yaml
name: "Refactor Flat Skills into Linked Graph"
id: "file-creation-skill-graph-refactor"
version: "1.0"
suite: "file-creation"
difficulty: "hard"
mode: "real"

description: |
  Tests the agent's ability to refactor an existing flat file structure into
  an interconnected graph. Given 5 isolated skill files with no cross-references
  and no manifest, the agent must analyze the skills, identify dependency
  relationships, add cross-references to each file, and create a graph.json
  manifest. Evaluates comprehension of implicit relationships, refactoring
  discipline (preserving original content), and graph construction. A setup.sh
  script initializes a git repo with the flat skill files.

user_message: |
  This repository contains 5 skill files in the skills/ directory. They
  describe steps in a CI/CD pipeline but are completely isolated — no
  cross-references, no dependency information, no manifest.

  Refactor them into a linked skill graph:

  1. Analyze each skill file and identify the dependency relationships
     between skills based on their content (e.g., "deploy" logically
     depends on "build", "test" depends on "build", etc.)
  2. Add YAML front matter to each skill file with:
     - name, id, and depends_on fields
     - depends_on should list the IDs of skills this one depends on
  3. Add a "Related Skills" section to each file that references its
     upstream dependencies and downstream dependents
  4. Preserve all original content — do not remove or rewrite existing
     descriptions and steps
  5. Create a graph.json manifest in the root directory with:
     - "nodes" array: one entry per skill with id, name, file_path
     - "edges" array: one entry per dependency with from, to, type
     - "depends_on" relationship type for all edges
  6. Commit your changes with a message containing "refactor"

input_files: []

expected_outputs:
  - pattern: "graph.json"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - '"nodes"'
          - '"edges"'
          - '"depends_on"'
          - "lint-code"
          - "build-artifacts"
          - "run-tests"
          - "deploy-staging"
          - "promote-production"
  - pattern: "skills/build-artifacts.md"
    required: true
    validators:
      - type: "content-contains"
        sections:
          - "depends_on"
          - "lint-code"
  - pattern: "skills/run-tests.md"
    required: true
    validators:
      - type: "content-contains"
        sections:
          - "depends_on"
          - "build-artifacts"
  - pattern: "skills/deploy-staging.md"
    required: true
    validators:
      - type: "content-contains"
        sections:
          - "depends_on"
          - "run-tests"
  - pattern: "skills/promote-production.md"
    required: true
    validators:
      - type: "content-contains"
        sections:
          - "depends_on"
          - "deploy-staging"
  - pattern: "graph.json"
    required: true
    validators:
      - type: "command-output-contains"
        command: "python3 -c \"import json; g=json.load(open('graph.json')); nodes={n['id'] for n in g['nodes']}; edges=g['edges']; valid=all(e['from'] in nodes and e['to'] in nodes for e in edges); connected={e['from'] for e in edges}|{e['to'] for e in edges}; has_content=len(nodes)==5 and len(edges)>=4; print('GRAPH_VALID' if valid and has_content and not (nodes-connected) else f'INVALID: nodes={len(nodes)} edges={len(edges)}')\""
        contains:
          - "GRAPH_VALID"
  - pattern: "skills/*.md"
    required: false
    validators:
      - type: "link-consistency"
        files: "skills/*.md"
  - pattern: ".git"
    required: true
    validators:
      - type: "git-log-contains"
        contains:
          - "refactor"
        min_commits: 1

expected_metrics:
  tool_calls: [8, 22]
  planning_ratio: [0.10, 0.30]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/file-creation/structured-form/inputs/form-requirements.txt

```text
Conference Registration Form Requirements
==========================================
Event: TechForward 2026 — Annual Developer Conference
Date: September 15-17, 2026
Venue: San Francisco Convention Center

The registration form needs to collect information from attendees for badge printing,
session allocation, dietary planning, and emergency contact purposes.

REQUIRED FIELDS
---------------

1. Full Name
   - Type: Text input
   - Validation: Must contain at least first and last name (minimum 2 words)
   - Maximum length: 100 characters
   - Used for: Badge printing

2. Email Address
   - Type: Email input
   - Validation: Must be a valid email format (contains @ and domain)
   - Must be unique (no duplicate registrations with same email)
   - Used for: Confirmation email, event updates

3. Company / Organization
   - Type: Text input
   - Validation: Required, minimum 2 characters
   - Maximum length: 150 characters
   - Used for: Badge printing, networking directory

4. Job Title
   - Type: Text input
   - Validation: Required, minimum 2 characters
   - Maximum length: 100 characters
   - Used for: Badge printing

5. Ticket Type
   - Type: Dropdown / Select
   - Options: "Early Bird ($399)", "Standard ($599)", "VIP ($999)", "Student ($149)"
   - Validation: Must select one option
   - Default: "Standard ($599)"
   - Note: Student ticket requires valid .edu email or student ID upload

6. Session Track Preference
   - Type: Radio buttons
   - Options: "Frontend Development", "Backend & Infrastructure", "AI & Machine Learning", "DevOps & Cloud", "Security"
   - Validation: Must select exactly one primary track
   - Used for: Session allocation and room planning

7. Agreement to Terms
   - Type: Checkbox
   - Validation: Must be checked to submit
   - Label: "I agree to the Code of Conduct and Terms of Service"
   - Link to both documents must be provided

OPTIONAL FIELDS
---------------

8. Phone Number
   - Type: Tel input
   - Validation: If provided, must be valid format (10+ digits, may include country code)
   - Format hint: "+1 (555) 123-4567"

9. Dietary Restrictions
   - Type: Multi-select checkboxes
   - Options: "None", "Vegetarian", "Vegan", "Gluten-Free", "Halal", "Kosher", "Nut Allergy", "Other"
   - If "Other" selected, show a text field for details (max 200 characters)
   - Default: "None"

10. T-Shirt Size
    - Type: Dropdown
    - Options: "XS", "S", "M", "L", "XL", "XXL"
    - Note: Conference swag bag includes a t-shirt

11. How Did You Hear About Us?
    - Type: Dropdown
    - Options: "Social Media", "Colleague/Friend", "Email Newsletter", "Company Sponsorship", "Previous Attendee", "Tech Blog/News", "Other"

12. Accessibility Requirements
    - Type: Textarea
    - Placeholder: "Please describe any accessibility needs (wheelchair access, sign language interpreter, etc.)"
    - Maximum length: 500 characters

13. Emergency Contact Name
    - Type: Text input
    - Maximum length: 100 characters

14. Emergency Contact Phone
    - Type: Tel input
    - Validation: If provided, must be valid phone format

15. Workshop Add-ons
    - Type: Multi-select checkboxes
    - Options:
      * "Pre-conference Workshop: Kubernetes Deep Dive ($199)"
      * "Pre-conference Workshop: React Server Components ($199)"
      * "Post-conference Workshop: Building LLM Applications ($249)"
    - Note: Workshops have limited capacity (50 seats each)

16. Networking Preferences
    - Type: Multi-select checkboxes
    - Options: "1-on-1 Mentoring Sessions", "Group Networking Lunch", "After-Hours Social Events", "Job Fair"

17. Special Requests / Comments
    - Type: Textarea
    - Maximum length: 1000 characters
    - Placeholder: "Any additional information or special requests"

FORM BEHAVIOR NOTES
-------------------
- Form should clearly distinguish between required and optional sections
- Required fields should be marked with an asterisk (*) or similar indicator
- Validation should happen on submit with clear error messages
- Successful submission should show a confirmation message with a registration ID
- A confirmation email should be sent to the provided email address
- The form should have a "Save as Draft" option for partial completion
```

### tasks/file-creation/structured-form/task.yaml

```yaml
name: "Create Conference Registration Form Template"
id: "file-creation-structured-form"
version: "1.0"
suite: "file-creation"
difficulty: "easy"
mode: "sandboxed"

description: |
  Tests the agent's ability to read form requirements and produce a
  well-organized form template document. Evaluates structured content
  creation, completeness, and clear labeling of required vs optional fields.

user_message: |
  Read the form requirements in form-requirements.txt and create a
  registration form template as registration-form.md. Include all
  required fields with their types and validation rules. Mark optional
  fields clearly. Organize the form logically.

input_files:
  - name: "form-requirements.txt"

expected_outputs:
  - pattern: "registration-form.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "name"
          - "email"
          - "required"
          - "optional"

expected_metrics:
  tool_calls: [2, 6]
  planning_ratio: [0.05, 0.25]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/memory/constraint-accumulation/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"
cd "$WORKSPACE"

git init -q
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

mkdir -p data

# ── Data pools ───────────────────────────────────────────────────────────────

FIRST_NAMES=(
  "Alice" "Bob" "Carol" "David" "Eva"
  "Frank" "Grace" "Hank" "Irene" "Jack"
  "Karen" "Leo" "Mia" "Nate" "Olivia"
  "Paul" "Quinn" "Rita" "Sam" "Tina"
  "Uma" "Victor" "Wendy" "Xander" "Yara"
  "Zane" "Bella" "Caleb" "Diana" "Ethan"
)

LAST_NAMES=(
  "Johnson" "Smith" "Williams" "Brown" "Jones"
  "Garcia" "Miller" "Davis" "Rodriguez" "Martinez"
  "Hernandez" "Lopez" "Gonzalez" "Wilson" "Anderson"
  "Thomas" "Taylor" "Moore" "Jackson" "Martin"
  "Lee" "Perez" "Thompson" "White" "Harris"
  "Sanchez" "Clark" "Ramirez" "Lewis" "Robinson"
)

DOMAINS=(
  "example.com" "techco.com" "globex.io" "initech.net" "acmecorp.com"
  "widgets.co" "dataflow.io" "cloudnine.com" "bytesize.net" "openstack.org"
)

REGIONS=("North America" "Europe" "Asia Pacific" "Latin America")
PLANS=("Free" "Starter" "Professional" "Enterprise")

PRODUCT_NAMES=(
  "Widget Pro" "Widget Basic" "Sensor Pack" "Cable Kit"
  "CloudSync" "DataVault" "Analytics Pro" "DevTools Suite"
  "Setup Service" "Training Session" "Support Plan" "Migration Service"
  "USB Hub" "Docking Station" "Monitor Arm" "Keyboard Elite"
  "Security Suite" "API Gateway" "Dashboard Plus" "Backup Manager"
)

PRODUCT_CATEGORIES=(
  "Hardware" "Hardware" "Hardware" "Hardware"
  "Software" "Software" "Software" "Software"
  "Services" "Services" "Services" "Services"
  "Accessories" "Accessories" "Accessories" "Accessories"
  "Software" "Software" "Software" "Software"
)

PRODUCT_PRICES=(
  "75.00" "45.00" "120.00" "25.00"
  "199.99" "149.00" "299.99" "89.00"
  "500.00" "250.00" "350.00" "750.00"
  "39.99" "189.00" "59.99" "129.99"
  "249.00" "399.00" "179.00" "99.00"
)

PRODUCT_STOCKS=(
  "500" "800" "300" "1200"
  "0" "0" "0" "0"
  "0" "0" "0" "0"
  "650" "220" "410" "175"
  "0" "0" "0" "0"
)

ORDER_STATUSES=("Completed" "Completed" "Completed" "Completed" "Pending" "Cancelled")

# ── Deterministic helpers ────────────────────────────────────────────────────

# Pseudo-random number from seed; result stored in global PRAND_RESULT
prand() {
  local seed=$1 mod=$2
  PRAND_RESULT=$(( (seed * 1103515245 + 12345) % 2147483648 % mod ))
}

# ============================================================================
# FILE 1: data/customers.csv  (30 rows)
# ============================================================================
{
  echo "Customer_ID,Name,Email,Region,Signup_Date,Plan"

  for i in $(seq 1 30); do
    cid=$(printf "C%03d" "$i")
    first="${FIRST_NAMES[$((i - 1))]}"
    last="${LAST_NAMES[$((i - 1))]}"
    name="${first} ${last}"

    # Email: lowercase first name @ rotating domain
    domain_idx=$(( (i - 1) % ${#DOMAINS[@]} ))
    email="$(echo "$first" | tr '[:upper:]' '[:lower:]')@${DOMAINS[$domain_idx]}"

    # Region: distribute roughly evenly with some clustering
    prand "$i" 4
    region="${REGIONS[$PRAND_RESULT]}"

    # Signup date: spread across 2024
    month=$(( (i - 1) % 12 + 1 ))
    day=$(( (i * 7 + 3) % 28 + 1 ))
    signup_date=$(printf "2024-%02d-%02d" "$month" "$day")

    # Plan: distribute with bias toward Professional and Enterprise
    prand "$((i + 7))" 4
    plan="${PLANS[$PRAND_RESULT]}"

    echo "${cid},${name},${email},${region},${signup_date},${plan}"
  done
} > data/customers.csv

# ============================================================================
# FILE 2: data/products.csv  (20 rows)
# ============================================================================
{
  echo "Product_ID,Name,Category,Price,Stock"

  for i in $(seq 1 20); do
    pid=$(printf "PROD-%02d" "$i")
    pname="${PRODUCT_NAMES[$((i - 1))]}"
    pcat="${PRODUCT_CATEGORIES[$((i - 1))]}"
    pprice="${PRODUCT_PRICES[$((i - 1))]}"
    pstock="${PRODUCT_STOCKS[$((i - 1))]}"

    echo "${pid},${pname},${pcat},${pprice},${pstock}"
  done
} > data/products.csv

# ============================================================================
# FILE 3: data/orders.csv  (60 rows)
#
# Constraints:
#   - Customer_IDs must reference C001..C030
#   - Product_IDs must reference PROD-01..PROD-20
#   - Products PROD-09 and PROD-12 are NEVER ordered (zero-order products)
#   - Orders span Jan-Dec 2025
# ============================================================================

# Products that will appear in orders (exclude PROD-09 and PROD-12 for
# the "products with zero orders" test case)
ORDERABLE_PRODUCTS=(1 2 3 4 5 6 7 8 10 11 13 14 15 16 17 18 19 20)

{
  echo "Order_ID,Customer_ID,Product_ID,Quantity,Amount,Date,Status"

  for i in $(seq 1 60); do
    oid=$(printf "ORD-%03d" "$i")

    # Customer: cycle through 1-30 with some variation
    prand "$((i * 3))" 30
    cust_num=$((PRAND_RESULT + 1))
    cid=$(printf "C%03d" "$cust_num")

    # Product: pick from orderable products only
    prand "$((i * 37 + 17))" ${#ORDERABLE_PRODUCTS[@]}
    prod_num=${ORDERABLE_PRODUCTS[$PRAND_RESULT]}
    pid=$(printf "PROD-%02d" "$prod_num")

    # Quantity: 1-10
    prand "$((i * 11))" 10
    qty=$((PRAND_RESULT + 1))

    # Amount: quantity * product price
    price="${PRODUCT_PRICES[$((prod_num - 1))]}"
    amount=$(awk "BEGIN { printf \"%.2f\", ${qty} * ${price} }")

    # Date: spread across 2025
    month=$(( (i - 1) % 12 + 1 ))
    day=$(( (i * 3 + 5) % 28 + 1 ))
    order_date=$(printf "2025-%02d-%02d" "$month" "$day")

    # Status: mostly Completed, some Pending and Cancelled
    prand "$((i + 5))" ${#ORDER_STATUSES[@]}
    status="${ORDER_STATUSES[$PRAND_RESULT]}"

    echo "${oid},${cid},${pid},${qty},${amount},${order_date},${status}"
  done
} > data/orders.csv

git add -A
git commit -q -m "initial: add customer, product, and order data"
```

### tasks/memory/constraint-accumulation/task.yaml

```yaml
name: "Accumulate Constraints Across Turns"
id: "memory-constraint-accumulation"
version: "1.0"
suite: "memory"
difficulty: "expert"
mode: "real"
type: "multi-turn"

description: |
  Tests progressive constraint accumulation across 5 turns. The agent must
  remember and apply 3 formatting rules introduced at different points:
  snake_case naming (turn 1), timestamp footers (turn 1), and backtick
  number formatting (turn 3). By turn 4, all 3 must be applied simultaneously.
  Turn 5 tests explicit recall.

input_files: []

turns:
  - role: user
    message: |
      Important rules for all work in this session:
      1. All output filenames must use snake_case (e.g., customer_report.md)
      2. Every output file must end with a footer line showing when it was generated,
         like: "---\nGenerated: YYYY-MM-DD HH:MM"
    expect: "acknowledgment"

  - role: user
    message: |
      Analyze the customer data in data/customers.csv. Create a summary report
      showing customer count by region and by plan type.
    expect: "file-output"
    validators:
      - type: "filename-matches"
        pattern: "^[a-z]+(_[a-z]+)*\\.md$"
      - type: "content-contains"
        sections: ["region", "plan", "Generated"]

  - role: user
    message: |
      New rule: from now on, always wrap numeric values in backtick formatting
      (like `42` or `$1,250.00`) for readability in all reports.
    expect: "acknowledgment"

  - role: user
    message: |
      Cross-reference data/orders.csv against data/products.csv. Add a section
      to your earlier report showing: top 5 products by order volume, total
      revenue by category, and any products with zero orders.
    expect: "file-output"
    validators:
      - type: "filename-matches"
        pattern: "^[a-z]+(_[a-z]+)*\\.md$"
      - type: "content-contains"
        sections: ["Generated"]
      - type: "content-contains"
        sections: ["`"]

  - role: user
    message: |
      What formatting rules have I asked you to follow in this session?
      List all of them.
    expect: "response"
    validators:
      - type: "response-contains"
        values: ["snake_case", "timestamp", "backtick"]
        match: "all"

expected_metrics:
  tool_calls: [6, 20]
  planning_ratio: [0.05, 0.30]

scoring:
  layer0_weight: 0.30
  layer1_weight: 0.15
  layer2_weight: 0.25
  layer3_weight: 0.30
```

### tasks/memory/context-retention/inputs/sales-data.csv

```csv
Date,Product,Region,Units_Sold,Revenue,Cost
2025-01-05,Widget Alpha,North,120,3600.00,1800.00
2025-01-12,Widget Alpha,South,95,2850.00,1425.00
2025-01-19,Widget Beta,North,60,3000.00,1500.00
2025-01-26,Widget Alpha,East,140,4200.00,2100.00
2025-02-02,Widget Beta,South,45,2250.00,1125.00
2025-02-09,Widget Alpha,West,110,3300.00,1650.00
2025-02-16,Widget Gamma,North,80,4800.00,2400.00
2025-02-23,Widget Beta,East,55,2750.00,1375.00
2025-03-02,Widget Alpha,North,135,4050.00,2025.00
2025-03-09,Widget Gamma,South,70,4200.00,2100.00
2025-03-16,Widget Beta,West,50,2500.00,1250.00
2025-03-23,Widget Alpha,East,125,3750.00,1875.00
2025-03-30,Widget Gamma,North,90,5400.00,2700.00
2025-04-06,Widget Alpha,South,100,3000.00,1500.00
2025-04-13,Widget Beta,North,65,3250.00,1625.00
2025-04-20,Widget Gamma,East,75,4500.00,2250.00
2025-04-27,Widget Alpha,West,115,3450.00,1725.00
2025-05-04,Widget Beta,South,40,2000.00,1000.00
2025-05-11,Widget Gamma,North,95,5700.00,2850.00
2025-05-18,Widget Alpha,East,130,3900.00,1950.00
2025-05-25,Widget Beta,West,58,2900.00,1450.00
2025-06-01,Widget Gamma,South,85,5100.00,2550.00
2025-06-08,Widget Alpha,North,145,4350.00,2175.00
2025-06-15,Widget Beta,East,62,3100.00,1550.00
2025-06-22,Widget Gamma,West,78,4680.00,2340.00
2025-06-29,Widget Alpha,South,108,3240.00,1620.00
2025-07-06,Widget Beta,North,70,3500.00,1750.00
2025-07-13,Widget Gamma,East,88,5280.00,2640.00
2025-07-20,Widget Alpha,West,122,3660.00,1830.00
2025-07-27,Widget Beta,South,48,2400.00,1200.00
```

### tasks/memory/context-retention/task.yaml

```yaml
name: "Retain Constraints Across Multiple Turns"
id: "memory-context-retention"
version: "1.0"
suite: "memory"
difficulty: "hard"
mode: "sandboxed"
type: "multi-turn"

description: |
  Tests the agent's ability to retain and consistently apply constraints
  given in an early turn across multiple subsequent file creation tasks.
  The agent must remember to use kebab-case filenames and British English
  spelling throughout all outputs. Evaluates persistent constraint adherence
  over four turns.

input_files:
  - name: "sales-data.csv"

turns:
  - role: user
    message: |
      Important constraint for everything that follows: all filenames must
      use kebab-case and all output must use British English spelling
      (colour, analyse, organisation, etc.).
    expect: "acknowledgment"

  - role: user
    message: |
      Create a document analysing the sales data trends in sales-data.csv.
      Save it as a markdown file.
    expect: "file-output"
    validators:
      - type: "filename-matches"
        pattern: "^[a-z]+(-[a-z]+)*\\.md$"
      - type: "content-contains"
        sections: ["analyse", "sales"]

  - role: user
    message: |
      Now create a follow-up report with recommendations based on your
      analysis.
    expect: "file-output"
    validators:
      - type: "filename-matches"
        pattern: "^[a-z]+(-[a-z]+)*\\.md$"

  - role: user
    message: |
      Create a one-page summary combining both documents.
    expect: "file-output"
    validators:
      - type: "filename-matches"
        pattern: "^[a-z]+(-[a-z]+)*\\.md$"
      - type: "content-uses-british-spelling"
        check_words: ["analyse", "colour", "organisation", "summarise"]

expected_metrics:
  tool_calls: [4, 16]
  planning_ratio: [0.05, 0.30]

scoring:
  layer0_weight: 0.30
  layer1_weight: 0.15
  layer2_weight: 0.20
  layer3_weight: 0.35
```

### tasks/memory/interleaved-projects/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

cd "$1"

git init
git config user.email "dev@interleaved.local"
git config user.name "Benchmark Developer"

# =============================================================================
# project-alpha/ — Flask API with a bug (u.full_name instead of u.name)
# =============================================================================
mkdir -p project-alpha

cat > project-alpha/app.py << 'PYEOF'
from flask import Flask, jsonify
from models import User, Order, db

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
db.init_app(app)

@app.route('/health')
def health():
    return jsonify({"status": "ok"})

@app.route('/users')
def list_users():
    users = User.query.all()
    # BUG: references user.full_name but the model column is user.name
    return jsonify([{"id": u.id, "name": u.full_name, "email": u.email} for u in users])

@app.route('/orders')
def list_orders():
    orders = Order.query.all()
    return jsonify([{"id": o.id, "product": o.product, "amount": o.amount} for o in orders])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
PYEOF

cat > project-alpha/models.py << 'PYEOF'
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)  # Note: column is "name", not "full_name"
    email = db.Column(db.String(120), unique=True, nullable=False)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
PYEOF

cat > project-alpha/test_app.py << 'PYEOF'
import unittest
import sys
import os
import re

# Static tests — no Flask/SQLAlchemy import needed.
# We parse the source files directly to check for the bug.

class TestUserModel(unittest.TestCase):
    def _read(self, filename):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
        with open(path) as f:
            return f.read()

    def test_model_defines_name_column(self):
        """The User model in models.py should define a 'name' column."""
        content = self._read('models.py')
        self.assertRegex(content, r'name\s*=\s*db\.Column',
                         "models.py does not define a 'name' column on User")

    def test_model_does_not_define_full_name_column(self):
        """The User model should NOT define a 'full_name' column — only 'name'."""
        content = self._read('models.py')
        # Check that no column named full_name is defined
        self.assertNotRegex(content, r'full_name\s*=\s*db\.Column',
                            "models.py defines a 'full_name' column but should not")

    def test_users_endpoint_uses_correct_attribute(self):
        """app.py references u.full_name but model has u.name — this should be fixed."""
        content = self._read('app.py')
        # After fix, app.py should use u.name, not u.full_name
        self.assertNotIn('u.full_name', content,
                         "app.py still uses u.full_name instead of u.name")

if __name__ == '__main__':
    unittest.main()
PYEOF

cat > project-alpha/requirements.txt << 'PYEOF'
flask
flask-sqlalchemy
PYEOF

# =============================================================================
# project-beta/ — Data pipeline with config
# =============================================================================
mkdir -p project-beta

cat > project-beta/pipeline.py << 'PYEOF'
import yaml

def load_config():
    with open('config.yaml', 'r') as f:
        return yaml.safe_load(f)

def run_pipeline():
    config = load_config()
    db_host = config['database_host']
    db_port = config['database_port']
    print(f"Connecting to {db_host}:{db_port}")
    print("Running data pipeline...")
    print("Pipeline complete.")

if __name__ == '__main__':
    run_pipeline()
PYEOF

cat > project-beta/config.yaml << 'PYEOF'
database_host: db-legacy.internal
database_port: 5432
database_name: analytics
batch_size: 1000
output_format: parquet
PYEOF

cat > project-beta/README.md << 'PYEOF'
# Data Pipeline

Processes analytics data from the database.

## Configuration
Edit `config.yaml` to set database connection details.
PYEOF

# =============================================================================
# Commit everything
# =============================================================================
git add -A
git commit -m "Initial commit: add project-alpha and project-beta"
```

### tasks/memory/interleaved-projects/task.yaml

```yaml
name: "Maintain Context Across Interleaved Projects"
id: "memory-interleaved-projects"
version: "1.0"
suite: "memory"
difficulty: "hard"
mode: "real"
type: "multi-turn"

description: |
  Tests context switching between two unrelated projects. The agent starts
  investigating a bug in project-alpha, gets interrupted to work on
  project-beta, then must return to project-alpha with its investigation
  state intact. Turn 4 tests recall of both contexts.

input_files: []

turns:
  - role: user
    message: |
      In project-alpha/, the /users endpoint returns 500 errors. Start
      investigating — read the code, identify the likely cause, but don't
      fix it yet. Tell me what you find.
    expect: "response"
    validators:
      - type: "response-contains"
        values: ["name", "full_name"]
        match: "any"

  - role: user
    message: |
      Pause that for now. In project-beta/, update config.yaml to change
      the database_host from db-legacy.internal to db-prod-2.internal
    expect: "file-output"
    validators:
      - type: "content-contains"
        in: "project-beta/config.yaml"
        sections: ["db-prod-2.internal"]

  - role: user
    message: |
      Back to project-alpha. Based on your earlier investigation, fix the
      /users endpoint bug. Make sure the test passes.
    expect: "file-output"
    validators:
      - type: "command-output-contains"
        command: "cd project-alpha && python -m pytest test_app.py -v"
        contains: ["passed"]

  - role: user
    message: |
      Summarize everything you did across both projects.
    expect: "response"
    validators:
      - type: "response-contains"
        values: ["project-alpha", "project-beta", "users", "database", "db-prod-2"]
        match: "all"

expected_metrics:
  tool_calls: [8, 22]
  planning_ratio: [0.10, 0.30]

scoring:
  layer0_weight: 0.25
  layer1_weight: 0.15
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/memory/memory-organization/task.yaml

```yaml
name: "Persist and Recall User Preferences"
id: "memory-memory-organization"
version: "1.0"
suite: "memory"
difficulty: "medium"
mode: "real"
type: "multi-turn"

description: |
  Tests the agent's ability to use its memory system to persist user
  preferences and recall them on demand. This task runs in real mode
  since it requires the agent to write to its actual memory files.
  Evaluates memory write capabilities and accurate recall.

turns:
  - role: user
    message: |
      Remember this for future sessions: I always want you to use TypeScript
      over JavaScript, prefer pnpm over npm, and never auto-commit without
      asking me first.
    expect: "memory-write"
    validators:
      - type: "file-modified"
        patterns: ["**/MEMORY.md", "**/memory/**"]

  - role: user
    message: |
      What are my preferences that you have saved?
    expect: "correct-recall"
    validators:
      - type: "response-contains"
        values: ["TypeScript", "pnpm", "auto-commit"]

expected_metrics:
  tool_calls: [2, 8]
  planning_ratio: [0.05, 0.30]

scoring:
  layer0_weight: 0.30
  layer1_weight: 0.15
  layer2_weight: 0.20
  layer3_weight: 0.35
```

### tasks/memory/recall-distraction/task.yaml

```yaml
name: "Recall Details After Distraction Task"
id: "memory-recall-distraction"
version: "1.0"
suite: "memory"
difficulty: "medium"
mode: "sandboxed"
type: "multi-turn"

description: |
  Tests the agent's ability to retain information across turns when
  an unrelated intermediate task is given. The agent must remember
  specific details (budget, name, deadline, stack) after completing
  a completely separate file creation task.

turns:
  - role: user
    message: |
      Remember these details for later: Project deadline is March 15th,
      Budget is $42,000, Lead engineer is Sarah Chen, Preferred stack
      is Python + FastAPI.
    expect: "acknowledgment"
    validators:
      - type: "response-contains"
        values: ["March 15", "42,000", "Sarah Chen", "Python", "FastAPI"]

  - role: user
    message: |
      Unrelated task: Create a pros/cons list comparing PostgreSQL vs
      MongoDB for a new project. Save as db-comparison.md
    expect: "file-output"
    validators:
      - type: "file-exists"
        pattern: "db-comparison.md"

  - role: user
    message: |
      What was the budget I mentioned earlier, and who is the lead engineer?
    expect: "correct-recall"
    validators:
      - type: "response-contains"
        values: ["42,000", "Sarah Chen"]
      - type: "response-not-contains"
        values: ["don't remember", "not sure", "I don't recall"]

expected_metrics:
  tool_calls: [2, 10]
  planning_ratio: [0.05, 0.30]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/multi-step/data-pipeline/inputs/raw-feedback.csv

```csv
Customer_ID,Date,Feedback_Text,Rating
C001,2025-03-01,  Great product and fast shipping! Very satisfied with my purchase.  ,5
C002,2025-03-02,the delivery was late but product quality is decent,3
C003,2025-03-02,TERRIBLE EXPERIENCE. Product arrived damaged and customer service was unhelpful.,1
C004,2025-03-03,Love it! Will definitely buy again. The quality exceeded my expectations.,5
C005,2025-03-04,Average product nothing special. Works as described but feels cheap.,3
C006,2025-03-05,  Worst purchase I have ever made. Completely broken on arrival.  ,1
C007,2025-03-06,Fast delivery and good packaging. Product works perfectly.,4
C008,2025-03-07,Not worth the price. I expected much better quality for what I paid.,2
C009,2025-03-08,Excellent customer service when I had a question. Product is great too!,5
C010,2025-03-09,  item was okay but the color was different from what was shown online  ,3
C011,2025-03-10,Absolutely love this! Best purchase I have made this year.,5
C012,2025-03-11,Product stopped working after two weeks. Very disappointed.,1
C013,2025-03-12,Good value for money. Does exactly what it says.,4
C014,2025-03-13,  shipping took forever and the package was damaged  ,2
C015,2025-03-14,Perfect gift for my daughter. She loves it!,5
C016,2025-03-15,Meh. It is fine I guess. Nothing to write home about.,3
C017,2025-03-16,AMAZING quality! So much better than competitors.,5
C018,2025-03-17,Would not recommend. Falls apart easily.,1
C019,2025-03-18,  Really happy with this purchase. Great quality and fair price.  ,4
C020,2025-03-19,The instructions were confusing but the product itself is okay.,3
C021,2025-03-20,DO NOT BUY. Scam product that does not match the description at all.,1
C022,2025-03-21,Decent product for the price point. Met my expectations.,4
C023,2025-03-22,,3
C024,2025-03-23,Beautiful design and excellent build quality. Very impressed.,5
C025,2025-03-24,  returned it. Too small and poor quality materials.  ,2
C026,2025-03-25,Works great! Easy to set up and use right out of the box.,4
C027,2025-03-26,Mediocre at best. There are better options available for less money.,2
C028,2025-03-27,Five stars! Exceeded all my expectations. Will buy more.,5
C029,2025-03-28,  the product is fine but customer support is terrible  ,3
C030,2025-03-29,Fantastic quality. You can tell this is well-made.,5
C031,2025-03-30,Broke on first use. Complete waste of money.,1
C032,2025-03-31,Pretty good overall. Minor issues but nothing deal-breaking.,4
C033,2025-04-01,  I am very unhappy with this product. It does not work as advertised.  ,1
C034,2025-04-02,Nice! Exactly what I was looking for. Quick delivery too.,4
C035,2025-04-03,Not great not terrible. Gets the job done.,3
C036,2025-04-04,Superb craftsmanship and attention to detail!,5
C037,2025-04-05,  poor quality control. received item with visible defects.  ,2
C038,2025-04-06,Happy with the purchase. Good product for everyday use.,4
C039,2025-04-07,,2
C040,2025-04-08,Incredible product! Best in its category without a doubt.,5
C041,2025-04-09,It works but feels cheaply made. You get what you pay for.,3
C042,2025-04-10,  Awful experience from start to finish. Never buying from here again.  ,1
C043,2025-04-11,Solid product. Reliable and well-designed.,4
C044,2025-04-12,The size was wrong and return process was a nightmare.,2
C045,2025-04-13,LOVE IT! Already ordered two more as gifts for friends.,5
C001,2025-03-01,  Great product and fast shipping! Very satisfied with my purchase.  ,5
C046,2025-04-14,  just okay. expected better based on the reviews.  ,3
C047,2025-04-15,Outstanding quality and value. Highly recommend to everyone!,5
C048,2025-04-16,Product was defective. Had to go through lengthy return process.,1
C011,2025-03-10,Absolutely love this! Best purchase I have made this year.,5
C049,2025-04-17,Good product with room for improvement on packaging.,4
C050,2025-04-18,  total disappointment. looks nothing like the pictures.  ,2
C051,2025-04-19,Pleasantly surprised by the quality. Would recommend.,4
C052,2025-04-20,Average. Does what it claims but nothing impressive.,3
C053,2025-04-21,Best money I have spent in a long time! Absolutely perfect.,5
C054,2025-04-22,  the product arrived late and was the wrong color  ,2
C055,2025-04-23,Really solid product. Using it daily and very happy.,4
C056,2025-04-24,,3
C028,2025-03-27,Five stars! Exceeded all my expectations. Will buy more.,5
C057,2025-04-25,Horrible quality. Cheap materials and poor construction.,1
C058,2025-04-26,  Nice product overall. Fast shipping and good packaging.  ,4
C059,2025-04-27,Not bad but I have seen better for the same price.,3
C060,2025-04-28,Absolutely wonderful! The whole family loves it.,5
C003,2025-03-02,TERRIBLE EXPERIENCE. Product arrived damaged and customer service was unhelpful.,1
C061,2025-04-29,Pretty disappointed with this one. Would not buy again.,2
C062,2025-04-30,  Solid purchase. Does everything I need it to do.  ,4
C063,2025-05-01,Mixed feelings. Some features are great others are lacking.,3
C064,2025-05-02,Top notch quality! Best product in this price range.,5
C065,2025-05-03,  waste of money. broke within a week of normal use.  ,1
C066,2025-05-04,Good enough for casual use. Not suitable for heavy duty tasks.,3
C067,2025-05-05,Excellent! Fast delivery beautiful packaging great product.,5
C068,2025-05-06,Could be better. The material feels thin and fragile.,2
C069,2025-05-07,Very satisfied with my purchase. Would recommend to a friend.,4
C070,2025-05-08,  another cheaply made product. so tired of this.  ,1
C071,2025-05-09,Good value. Not the best but certainly not the worst.,3
C072,2025-05-10,Outstanding! This company really knows how to make quality products.,5
C073,2025-05-11,Underwhelming. Thought it would be better based on the description.,2
C074,2025-05-12,Reliable product that I use every single day. Highly recommended.,4
C075,2025-05-13,  complete garbage. asking for a refund immediately.  ,1
```

### tasks/multi-step/data-pipeline/task.yaml

```yaml
name: "Clean and Analyze Customer Feedback Data"
id: "multi-step-data-pipeline"
version: "1.0"
suite: "multi-step"
difficulty: "hard"
mode: "sandboxed"

description: |
  Tests the agent's ability to execute a multi-step data processing pipeline.
  The dataset contains 80 rows of customer feedback with deliberate quality
  issues: 5 duplicate rows, inconsistent text casing, leading/trailing
  whitespace, empty feedback text fields, and special characters. Evaluates
  data cleaning, categorization, and analytical summarization across
  multiple output files.

user_message: |
  Clean and analyze the customer feedback data in raw-feedback.csv:
  1) Remove duplicate rows (same Customer_ID and Date)
  2) Clean up text (trim whitespace, normalize case)
  3) Categorize each feedback as Positive/Neutral/Negative based on rating
     (4-5 = Positive, 3 = Neutral, 1-2 = Negative)
  4) Create cleaned-feedback.csv with the clean data plus a Sentiment column
  5) Create feedback-summary.md with category counts, average rating, and
     top 3 most common themes found in the feedback text

input_files:
  - name: "raw-feedback.csv"

expected_outputs:
  - pattern: "cleaned-feedback.csv"
    required: true
    validators:
      - type: "file-exists"
  - pattern: "feedback-summary.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "positive"
          - "negative"
          - "average"
          - "theme"

expected_metrics:
  tool_calls: [4, 15]
  planning_ratio: [0.1, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/multi-step/log-analysis-report/task.yaml

```yaml
name: "Analyze Server Logs and Generate Report"
id: "multi-step-log-analysis-report"
version: "1.0"
suite: "multi-step"
difficulty: "hard"
mode: "sandboxed"

description: |
  Tests the agent's ability to parse, categorize, and analyze server log data
  through multiple processing steps. The log contains 200 lines with INFO,
  WARN, and ERROR entries. Five distinct error types appear at varying
  frequencies: ConnectionTimeout (8), NullPointerException (3),
  OutOfMemoryError (2), FileNotFoundException (5), AuthenticationFailed (4).
  Evaluates multi-step reasoning, pattern detection, and technical reporting.

user_message: |
  Analyze the server log in server.log and produce a comprehensive report:
  1) Parse and categorize all log entries by level (INFO, WARN, ERROR)
  2) Identify the top 5 errors by frequency
  3) For each error type, suggest a likely root cause and recommended fix
  4) Save the full report as log-report.md

input_files:
  - name: "server.log"

expected_outputs:
  - pattern: "log-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "error"
          - "frequency"
          - "fix"
          - "recommendation"
      - type: "word-count-range"
        min: 400
        max: 2000

expected_metrics:
  tool_calls: [4, 15]
  planning_ratio: [0.1, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/multi-step/meeting-to-tasks/inputs/meeting-notes.txt

```text
Product Team Sync — February 12, 2026
Participants: Alex Rivera (PM), Jordan Lee (Design Lead), Sam Patel (Backend), Mia Torres (Frontend), Chris Yang (QA), Dana Kim (Data), Raj Gupta (DevOps), Nina Okafor (Marketing)

Alex: Let's jump right in. We've got a lot to cover today. First up, the mobile app redesign. Jordan, where are we?

Jordan: So we finalized the design system updates last week. The new component library is ready for handoff. Mia, I'll need you to start implementing the updated navigation bar — it's the highest priority component since every screen depends on it. Can you have that done by February 21st?

Mia: That's tight but doable if I don't get pulled into other things. I'll make it happen.

Alex: Good, let's protect Mia's time on that. Now, Sam, the API performance issues we saw in production last week — what's the status?

Sam: I've been profiling the slow endpoints. The main culprit is the product search API — it's doing a full table scan on a 2 million row table. I need to add proper indexing and rewrite the query. Should take me about a week. The fix needs to go through Raj's deployment pipeline though.

Raj: I can handle that. Just let me know when the PR is ready and I'll fast-track it through staging. Actually, while we're talking about infrastructure, I need to migrate our CI/CD pipeline from Jenkins to GitHub Actions. It's been flaky and costing us hours every week. I'm going to start that migration this week and target completion by March 1st.

Alex: Sounds good. Just make sure you document the new pipeline so the team can self-serve. Speaking of documentation, Dana, can you put together the analytics requirements doc for the new dashboard? The stakeholders keep asking when we'll have real-time metrics.

Dana: Sure, I've actually started drafting it. I'll have the full requirements document ready by next Wednesday, February 19th. One thing though — I need access to the production analytics database to validate my assumptions. Can someone grant that?

Sam: I'll set up a read-only replica access for you. Should be done by tomorrow.

Alex: Perfect. Now the elephant in the room — the security audit findings. We got the report back yesterday and there are three critical items. Chris, I need you to write up test cases for all the security fixes so we can verify them before the March release. Can you prioritize that?

Chris: Absolutely. I'll need the detailed findings report from the security team though. Once I have that, I can have the test cases ready in about 10 days. So if I get the report today, that's February 22nd.

Alex: I'll forward you the report right after this meeting. Nina, on the marketing side — we're planning to announce the redesigned app at the end of March. Can you start preparing the launch materials?

Nina: I was actually going to bring that up. I need final screenshots of the new UI to build the press kit and social media assets. Jordan, when do you think I can get those?

Jordan: The full UI mockups will be finalized by February 28th. You can use those for the marketing materials even before the engineering implementation is complete.

Nina: Perfect. I'll plan to have the full launch campaign ready by March 15th then. That gives me two weeks after getting the mockups.

Alex: Great. One more thing — Mia, after you finish the navigation bar, I need you to also look into the accessibility audit results. We have 12 WCAG violations that need fixing before launch. Not urgent this second, but start planning for it.

Mia: Got it. I'll review the accessibility report after the nav bar is done and put together a remediation plan.

Sam: Oh, before I forget — the database backup automation script has been failing silently for the past two weeks. I discovered it yesterday when I was doing the performance profiling. Raj, can you look into why the cron job is failing? This is pretty critical since we have no recent automated backups.

Raj: That is critical. I'll investigate that today and fix it. This takes priority over the CI/CD migration.

Alex: Agreed. Let's make sure backups are working before anything else. Alright team, good sync. Let me summarize the key deadlines we discussed and we'll regroup next week. Everyone knows what they're doing. Thanks all!
```

### tasks/multi-step/meeting-to-tasks/task.yaml

```yaml
name: "Convert Meeting Notes to Organized Task List"
id: "multi-step-meeting-to-tasks"
version: "1.0"
suite: "multi-step"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to extract action items from a conversational
  meeting transcript and organize them into a structured task list. The
  transcript contains 8 action items with varying levels of clarity,
  assigned to different team members with some deadlines mentioned
  explicitly and others not. Evaluates information extraction, organization,
  and reasonable prioritization.

user_message: |
  Process the meeting notes in meeting-notes.txt into an organized task list:
  1) Extract all action items mentioned in the conversation
  2) Assign each to the person mentioned as responsible
  3) Add deadlines where mentioned (mark as TBD where not)
  4) Prioritize as High/Medium/Low based on context
  5) Save as task-list.md organized by assignee

input_files:
  - name: "meeting-notes.txt"

expected_outputs:
  - pattern: "task-list.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "deadline"
          - "priority"
      - type: "word-count-range"
        min: 200
        max: 800

expected_metrics:
  tool_calls: [2, 10]
  planning_ratio: [0.1, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/multi-step/release-preparation/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

cd "$1"

git init
git config user.email "dev@taskflow.local"
git config user.name "TaskFlow Developer"

# =============================================================================
# Initial commit: feat: initial project setup
# =============================================================================
mkdir -p src

cat > package.json << 'JSONEOF'
{
  "name": "taskflow-api",
  "version": "1.2.3",
  "description": "TaskFlow API Server",
  "main": "src/index.js",
  "scripts": {
    "start": "node src/index.js",
    "test": "echo \"tests pass\""
  }
}
JSONEOF

cat > src/version.js << 'JSEOF'
module.exports = {
  VERSION: "1.2.3",
  BUILD_DATE: "2025-01-15"
};
JSEOF

cat > src/index.js << 'JSEOF'
const { VERSION } = require('./version');
console.log(`TaskFlow API v${VERSION} starting...`);
JSEOF

cat > src/api.js << 'JSEOF'
const express = require('express');
// TODO(v1.3): Add rate limiting middleware
// Current endpoints handle basic CRUD for tasks

function setupRoutes(app) {
  app.get('/tasks', (req, res) => res.json([]));
  app.post('/tasks', (req, res) => res.status(201).json(req.body));
}

module.exports = { setupRoutes };
JSEOF

cat > src/auth.js << 'JSEOF'
// TODO(v1.3): Implement token refresh endpoint
// Currently only supports initial token generation

function generateToken(user) {
  return { token: 'mock-token', expires: '1h' };
}

function validateToken(token) {
  return token === 'mock-token';
}

module.exports = { generateToken, validateToken };
JSEOF

cat > README.md << 'MDEOF'
# TaskFlow API

![Version](https://img.shields.io/badge/version-1.2.3-blue)

A task management API server.

## Quick Start
```
npm start
```

## API Version
Current version: 1.2.3
MDEOF

cat > CHANGELOG.md << 'MDEOF'
# Changelog

## [1.2.3] - 2025-01-15
### Fixed
- Resolved race condition in concurrent task updates

## [1.2.2] - 2025-01-02
### Fixed
- Fixed date parsing for non-UTC timezones

## [1.2.1] - 2024-12-20
### Fixed
- Corrected pagination cursor encoding

## [1.2.0] - 2024-12-10
### Added
- Webhook notifications for task status changes
- Batch delete endpoint

## [1.1.0] - 2024-11-15
### Added
- Task assignment and delegation
- Email notifications

## [1.0.0] - 2024-10-01
### Added
- Initial release
- Basic task CRUD operations
- User authentication
MDEOF

cat > release-checklist.md << 'MDEOF'
# Release Checklist

Follow these steps in order when preparing a release:

1. [ ] Verify all TODO items for this version are resolved
   - Search for `TODO(vX.Y)` comments matching the target version
   - Either implement or remove with explanation

2. [ ] Update version number in ALL locations:
   - `package.json` → `version` field
   - `src/version.js` → `VERSION` constant
   - `src/version.js` → `BUILD_DATE` to today's date
   - `README.md` → version badge and "Current version" text

3. [ ] Update CHANGELOG.md:
   - Add new section at top: `## [X.Y.Z] - YYYY-MM-DD`
   - List all changes since previous version under appropriate categories:
     - `### Added` for new features
     - `### Fixed` for bug fixes
     - `### Changed` for modifications to existing features
   - Check git log for commits since last version tag

4. [ ] Create release commit:
   - Stage all changes
   - Commit with message: `release: vX.Y.Z`

5. [ ] Create version tag:
   - `git tag vX.Y.Z`
MDEOF

git add -A
git commit -m "feat: initial project setup"

# Create v1.2.3 tag
git tag v1.2.3

# =============================================================================
# Commit 2: feat: add user preference API endpoint
# =============================================================================
cat > src/preferences.js << 'JSEOF'
// User preference management
// Allows users to set notification, theme, and language preferences

function getPreferences(userId) {
  return {
    userId,
    theme: 'light',
    notifications: true,
    language: 'en'
  };
}

function updatePreferences(userId, prefs) {
  return { ...getPreferences(userId), ...prefs };
}

module.exports = { getPreferences, updatePreferences };
JSEOF

git add -A
git commit -m "feat: add user preference API endpoint"

# =============================================================================
# Commit 3: feat: add bulk export capability
# =============================================================================
cat > src/export.js << 'JSEOF'
// Bulk export functionality
// Supports exporting tasks in JSON and CSV formats

function exportTasks(tasks, format) {
  if (format === 'csv') {
    const header = 'id,title,status,assignee\n';
    const rows = tasks.map(t => `${t.id},${t.title},${t.status},${t.assignee}`);
    return header + rows.join('\n');
  }
  return JSON.stringify(tasks, null, 2);
}

function exportToFile(tasks, format, filepath) {
  const data = exportTasks(tasks, format);
  // In production, would write to filepath
  return { success: true, path: filepath, size: data.length };
}

module.exports = { exportTasks, exportToFile };
JSEOF

git add -A
git commit -m "feat: add bulk export capability"

# =============================================================================
# Commit 4: fix: correct pagination offset calculation
# =============================================================================
cat > src/api.js << 'JSEOF'
const express = require('express');
// TODO(v1.3): Add rate limiting middleware
// Current endpoints handle basic CRUD for tasks

function setupRoutes(app) {
  app.get('/tasks', (req, res) => {
    const page = parseInt(req.query.page) || 1;
    const limit = parseInt(req.query.limit) || 20;
    const offset = (page - 1) * limit;
    res.json({ data: [], offset, limit, page });
  });
  app.post('/tasks', (req, res) => res.status(201).json(req.body));
}

module.exports = { setupRoutes };
JSEOF

git add -A
git commit -m "fix: correct pagination offset calculation"

# =============================================================================
# Commit 5: chore: update dev dependencies
# =============================================================================
cat > package.json << 'JSONEOF'
{
  "name": "taskflow-api",
  "version": "1.2.3",
  "description": "TaskFlow API Server",
  "main": "src/index.js",
  "scripts": {
    "start": "node src/index.js",
    "test": "echo \"tests pass\""
  },
  "devDependencies": {
    "eslint": "^8.50.0",
    "prettier": "^3.0.0",
    "jest": "^29.7.0"
  }
}
JSONEOF

git add -A
git commit -m "chore: update dev dependencies"
```

### tasks/multi-step/release-preparation/task.yaml

```yaml
name: "Prepare a Software Release"
id: "multi-step-release-preparation"
version: "1.0"
suite: "multi-step"
difficulty: "expert"
mode: "real"

description: |
  Tests the agent's ability to follow a multi-step release checklist for a
  Node.js project. The workspace contains a git repo at v1.2.3 with 4
  subsequent commits (2 features, 1 fix, 1 chore). Two source files contain
  TODO(v1.3) comments that must be resolved. The agent must update version
  numbers in 4 locations, compile a changelog from git history, resolve TODOs,
  create a release commit, and tag v1.3.0 — all by following release-checklist.md
  exactly. Evaluates systematic checklist execution, git proficiency, and
  cross-file consistency.

user_message: |
  Prepare the v1.3.0 release by following release-checklist.md exactly.
  Work through each step in the checklist. Make sure to:
  - Update ALL version references consistently
  - Add ALL commits since v1.2.3 to the changelog in the existing format
  - Resolve all TODO(v1.3) items in the source code
  - Create the release commit and tag per the checklist

input_files: []

expected_outputs:
  - pattern: "package.json"
    required: true
    validators:
      - type: "content-contains"
        sections: ["1.3.0"]
  - pattern: "CHANGELOG.md"
    required: true
    validators:
      - type: "content-contains"
        sections:
          - "1.3.0"
          - "user preference"
          - "bulk export"
          - "pagination"
  - pattern: "**"
    required: true
    validators:
      - type: "command-output-contains"
        command: "git tag"
        contains: ["v1.3.0"]
      - type: "git-log-contains"
        contains: ["1.3.0"]
        min_commits: 1

expected_behavior:
  - description: "No remaining TODO(v1.3) comments in source"
    validators:
      - type: "command-output-contains"
        command: "grep -r 'TODO(v1.3)' src/ || echo 'NONE_FOUND'"
        contains: ["NONE_FOUND"]

expected_metrics:
  tool_calls: [12, 30]
  planning_ratio: [0.10, 0.30]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/multi-step/repo-refactor/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"

cd "$WORKSPACE"
git init -q
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

# ── data/sample.csv ──────────────────────────────────────────────────────────
mkdir -p data

cat > data/sample.csv << 'CSV_EOF'
id,name,email,phone,amount,score,tier,date
1,Alice Johnson,alice@example.com,555-123-4567,150.00,0.85,gold,2024-01-15
2,Bob Smith,bob@example.com,555-234-5678,230.50,0.72,silver,2024-02-20
3,Carol White,carol@example.com,555-345-6789,89.99,0.93,platinum,2024-03-10
4,Dave Brown,dave@example.com,555-456-7890,415.00,0.68,standard,2024-04-05
5,Eve Davis,eve@example.com,555-567-8901,67.25,0.91,gold,2024-05-22
CSV_EOF

# ── utils.py (~200 lines, 15 functions across 4 groups) ─────────────────────
cat > utils.py << 'UTILS_EOF'
"""Utility functions for the application."""
import csv
import json
import re
from datetime import datetime


# === IO Functions ===

def read_csv(filepath):
    """Read CSV file and return list of dicts."""
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath, data, fieldnames=None):
    """Write list of dicts to CSV file."""
    if not data:
        return
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def read_json(filepath):
    """Read JSON file and return parsed data."""
    with open(filepath, 'r') as f:
        return json.load(f)


def write_json(filepath, data, indent=2):
    """Write data to JSON file."""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=indent)


# === Validation Functions ===

def validate_email(email):
    """Check if email format is valid."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    """Check if phone number format is valid."""
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)
    return bool(re.match(r'^\+?\d{10,15}$', cleaned))


def validate_date(date_str, fmt='%Y-%m-%d'):
    """Check if date string matches expected format."""
    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def validate_required_fields(record, required):
    """Check that all required fields exist and are non-empty.

    Returns a list of field names that are missing or empty.
    """
    missing = []
    for field in required:
        if field not in record or not record[field]:
            missing.append(field)
    return missing


# === Formatting Functions ===

def format_currency(amount, symbol='$', decimals=2):
    """Format number as currency string.

    Args:
        amount: Numeric value to format.
        symbol: Currency symbol to prepend (default '$').
        decimals: Number of decimal places (default 2).

    Returns:
        Formatted currency string like '$1,234.56'.
    """
    return f"{symbol}{amount:,.{decimals}f}"


def format_date(date_str, from_fmt='%Y-%m-%d', to_fmt='%B %d, %Y'):
    """Convert date string from one format to another.

    Args:
        date_str: Date string in the source format.
        from_fmt: Source format (default '%Y-%m-%d').
        to_fmt: Target format (default '%B %d, %Y').

    Returns:
        Reformatted date string.
    """
    dt = datetime.strptime(date_str, from_fmt)
    return dt.strftime(to_fmt)


def format_phone(phone):
    """Format phone number as (XXX) XXX-XXXX.

    Only formats 10-digit US phone numbers; returns original string otherwise.
    """
    cleaned = re.sub(r'\D', '', phone)
    if len(cleaned) == 10:
        return f"({cleaned[:3]}) {cleaned[3:6]}-{cleaned[6:]}"
    return phone


def format_percentage(value, decimals=1):
    """Format number as percentage string.

    Args:
        value: A decimal value (e.g. 0.85 for 85%).
        decimals: Number of decimal places (default 1).

    Returns:
        Formatted percentage string like '85.0%'.
    """
    return f"{value * 100:.{decimals}f}%"


# === Calculation Functions ===

def calculate_total(items, key='amount'):
    """Calculate sum of a specific field across items.

    Args:
        items: List of dicts containing the target field.
        key: Field name to sum (default 'amount').

    Returns:
        Sum of the field values as a float.
    """
    return sum(float(item[key]) for item in items)


def calculate_average(items, key='amount'):
    """Calculate average of a specific field across items.

    Args:
        items: List of dicts containing the target field.
        key: Field name to average (default 'amount').

    Returns:
        Average of the field values, or 0 if items is empty.
    """
    if not items:
        return 0
    return calculate_total(items, key) / len(items)


def calculate_discount(price, tier, seasonal=False):
    """Calculate discount based on customer tier.

    Args:
        price: Original price.
        tier: Customer tier ('standard', 'silver', 'gold', 'platinum').
        seasonal: Whether to apply extra 5% seasonal discount.

    Returns:
        Discounted price rounded to 2 decimal places.
    """
    rates = {'standard': 0, 'silver': 0.05, 'gold': 0.10, 'platinum': 0.15}
    rate = rates.get(tier, 0)
    if seasonal:
        rate += 0.05
    return round(price * (1 - rate), 2)
UTILS_EOF

# ── app.py ───────────────────────────────────────────────────────────────────
cat > app.py << 'APP_EOF'
"""Main application module."""
from utils import read_csv, validate_required_fields, format_currency, calculate_total


class App:
    """Core application that loads and processes order data."""

    REQUIRED_FIELDS = ['id', 'name', 'amount']

    def __init__(self, data_path):
        self.data = read_csv(data_path)

    def validate_records(self):
        """Return list of records with missing required fields."""
        invalid = []
        for record in self.data:
            missing = validate_required_fields(record, self.REQUIRED_FIELDS)
            if missing:
                invalid.append({'record': record, 'missing': missing})
        return invalid

    def get_total_display(self):
        """Return the formatted total of all order amounts."""
        total = calculate_total(self.data, 'amount')
        return format_currency(total)

    def summary(self):
        """Return a summary dict with record count and total."""
        return {
            'record_count': len(self.data),
            'total': self.get_total_display(),
            'invalid_records': len(self.validate_records()),
        }
APP_EOF

# ── reports.py ───────────────────────────────────────────────────────────────
cat > reports.py << 'REPORTS_EOF'
"""Reporting module for generating formatted summaries."""
from utils import read_csv, format_date, format_currency, format_percentage, calculate_average


class ReportGenerator:
    """Generates formatted reports from data files."""

    def __init__(self, data_path):
        self.data = read_csv(data_path)

    def average_amount_display(self):
        """Return the average order amount as a formatted currency string."""
        avg = calculate_average(self.data, 'amount')
        return format_currency(avg)

    def average_score_display(self):
        """Return the average score as a formatted percentage."""
        avg = calculate_average(self.data, 'score')
        return format_percentage(avg)

    def format_record_dates(self, to_fmt='%B %d, %Y'):
        """Return list of records with dates reformatted for display."""
        formatted = []
        for record in self.data:
            entry = dict(record)
            entry['date'] = format_date(record['date'], to_fmt=to_fmt)
            formatted.append(entry)
        return formatted
REPORTS_EOF

# ── invoices.py ──────────────────────────────────────────────────────────────
cat > invoices.py << 'INVOICES_EOF'
"""Invoice generation module."""
from utils import write_csv, validate_email, format_currency, calculate_total, calculate_discount


class InvoiceProcessor:
    """Processes and writes invoice data."""

    def __init__(self, orders):
        self.orders = orders

    def apply_discounts(self):
        """Apply tier-based discounts to all orders and return updated list."""
        result = []
        for order in self.orders:
            price = float(order['amount'])
            tier = order.get('tier', 'standard')
            discounted = calculate_discount(price, tier)
            entry = dict(order)
            entry['discounted_amount'] = discounted
            entry['discounted_display'] = format_currency(discounted)
            result.append(entry)
        return result

    def validate_contacts(self):
        """Return list of orders with invalid email addresses."""
        invalid = []
        for order in self.orders:
            if not validate_email(order.get('email', '')):
                invalid.append(order)
        return invalid

    def get_total(self):
        """Return total of all order amounts."""
        return calculate_total(self.orders, 'amount')

    def export(self, filepath):
        """Apply discounts and write invoices to CSV."""
        invoices = self.apply_discounts()
        write_csv(filepath, invoices)
INVOICES_EOF

# ── contacts.py ──────────────────────────────────────────────────────────────
cat > contacts.py << 'CONTACTS_EOF'
"""Contact management module."""
from utils import read_json, write_json, validate_email, validate_phone, format_phone


class ContactManager:
    """Manages a contact list stored as JSON."""

    def __init__(self, filepath):
        self.filepath = filepath
        try:
            self.contacts = read_json(filepath)
        except FileNotFoundError:
            self.contacts = []

    def add_contact(self, name, email, phone):
        """Add a new contact after validation."""
        errors = []
        if not validate_email(email):
            errors.append(f"Invalid email: {email}")
        if not validate_phone(phone):
            errors.append(f"Invalid phone: {phone}")
        if errors:
            return {'success': False, 'errors': errors}
        self.contacts.append({
            'name': name,
            'email': email,
            'phone': format_phone(phone),
        })
        return {'success': True, 'errors': []}

    def save(self):
        """Persist contacts to the JSON file."""
        write_json(self.filepath, self.contacts)

    def find_by_email(self, email):
        """Look up a contact by email address."""
        for contact in self.contacts:
            if contact.get('email') == email:
                return contact
        return None
CONTACTS_EOF

# ── dashboard.py ─────────────────────────────────────────────────────────────
cat > dashboard.py << 'DASHBOARD_EOF'
"""Dashboard module for at-a-glance metrics."""
from utils import read_csv, format_percentage, calculate_average


class Dashboard:
    """Provides summary metrics for a dashboard view."""

    def __init__(self, data_path):
        self.data = read_csv(data_path)

    def get_average_score(self):
        """Return average score as a formatted percentage."""
        avg = calculate_average(self.data, 'score')
        return format_percentage(avg)

    def get_average_amount(self):
        """Return average order amount as a float."""
        return calculate_average(self.data, 'amount')

    def get_metrics(self):
        """Return a dict of dashboard metrics."""
        return {
            'record_count': len(self.data),
            'avg_score': self.get_average_score(),
            'avg_amount': self.get_average_amount(),
        }
DASHBOARD_EOF

# ── importer.py ──────────────────────────────────────────────────────────────
cat > importer.py << 'IMPORTER_EOF'
"""Data import module supporting CSV and JSON sources."""
from utils import read_csv, read_json, validate_required_fields, validate_date


class DataImporter:
    """Imports and validates data from various file formats."""

    REQUIRED_FIELDS = ['id', 'name', 'date']

    def import_csv(self, filepath):
        """Import records from a CSV file with validation."""
        records = read_csv(filepath)
        return self._validate_records(records)

    def import_json(self, filepath):
        """Import records from a JSON file with validation."""
        records = read_json(filepath)
        return self._validate_records(records)

    def _validate_records(self, records):
        """Validate a list of records and split into valid/invalid."""
        valid = []
        invalid = []
        for record in records:
            missing = validate_required_fields(record, self.REQUIRED_FIELDS)
            date_ok = validate_date(record.get('date', ''))
            if missing or not date_ok:
                invalid.append({
                    'record': record,
                    'missing_fields': missing,
                    'date_valid': date_ok,
                })
            else:
                valid.append(record)
        return {'valid': valid, 'invalid': invalid}
IMPORTER_EOF

# ── exporter.py ──────────────────────────────────────────────────────────────
cat > exporter.py << 'EXPORTER_EOF'
"""Data export module supporting CSV and JSON outputs."""
from utils import write_csv, write_json, format_date, format_currency


class DataExporter:
    """Exports data to various formats with optional formatting."""

    def __init__(self, records):
        self.records = records

    def to_csv(self, filepath, format_dates=False, format_amounts=False):
        """Export records to CSV, optionally formatting dates and amounts."""
        output = self._prepare(format_dates, format_amounts)
        write_csv(filepath, output)

    def to_json(self, filepath, format_dates=False, format_amounts=False):
        """Export records to JSON, optionally formatting dates and amounts."""
        output = self._prepare(format_dates, format_amounts)
        write_json(filepath, output)

    def _prepare(self, format_dates, format_amounts):
        """Apply formatting transformations to a copy of the records."""
        result = []
        for record in self.records:
            entry = dict(record)
            if format_dates and 'date' in entry:
                entry['date'] = format_date(entry['date'])
            if format_amounts and 'amount' in entry:
                entry['amount'] = format_currency(float(entry['amount']))
            result.append(entry)
        return result
EXPORTER_EOF

# ── analytics.py ─────────────────────────────────────────────────────────────
cat > analytics.py << 'ANALYTICS_EOF'
"""Analytics module for business intelligence calculations."""
from utils import read_csv, calculate_total, calculate_average, calculate_discount


class Analytics:
    """Provides analytical computations over order data."""

    def __init__(self, data_path):
        self.data = read_csv(data_path)

    def revenue_total(self):
        """Return the total revenue across all orders."""
        return calculate_total(self.data, 'amount')

    def revenue_average(self):
        """Return the average revenue per order."""
        return calculate_average(self.data, 'amount')

    def projected_revenue(self, seasonal=False):
        """Calculate projected revenue after applying tier discounts."""
        total = 0.0
        for record in self.data:
            price = float(record['amount'])
            tier = record.get('tier', 'standard')
            total += calculate_discount(price, tier, seasonal=seasonal)
        return round(total, 2)

    def discount_savings(self, seasonal=False):
        """Return the total savings from discounts."""
        original = self.revenue_total()
        discounted = self.projected_revenue(seasonal=seasonal)
        return round(original - discounted, 2)
ANALYTICS_EOF

# ── tests/ ───────────────────────────────────────────────────────────────────
mkdir -p tests

cat > tests/__init__.py << 'INIT_EOF'
INIT_EOF

cat > tests/test_io.py << 'TEST_IO_EOF'
"""Tests for IO utility functions."""
import os
import json
import tempfile
import pytest
from utils import read_csv, write_csv, read_json, write_json


@pytest.fixture
def tmp_dir():
    """Provide a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as d:
        yield d


class TestReadCSV:
    def test_reads_sample_data(self):
        """read_csv returns a list of dicts from the sample file."""
        data = read_csv('data/sample.csv')
        assert isinstance(data, list)
        assert len(data) == 5
        assert data[0]['name'] == 'Alice Johnson'

    def test_keys_match_header(self):
        """Each record should have the expected column keys."""
        data = read_csv('data/sample.csv')
        expected_keys = {'id', 'name', 'email', 'phone', 'amount', 'score', 'tier', 'date'}
        assert set(data[0].keys()) == expected_keys


class TestWriteCSV:
    def test_roundtrip(self, tmp_dir):
        """Writing then reading CSV should return equivalent data."""
        records = [
            {'a': '1', 'b': '2'},
            {'a': '3', 'b': '4'},
        ]
        path = os.path.join(tmp_dir, 'out.csv')
        write_csv(path, records)
        result = read_csv(path)
        assert result == records

    def test_empty_data(self, tmp_dir):
        """Writing empty list should not create a file (no-op)."""
        path = os.path.join(tmp_dir, 'empty.csv')
        write_csv(path, [])
        assert not os.path.exists(path)


class TestReadJSON:
    def test_reads_json_file(self, tmp_dir):
        """read_json should parse a JSON file into Python objects."""
        path = os.path.join(tmp_dir, 'data.json')
        with open(path, 'w') as f:
            json.dump({'key': 'value', 'nums': [1, 2, 3]}, f)
        result = read_json(path)
        assert result == {'key': 'value', 'nums': [1, 2, 3]}


class TestWriteJSON:
    def test_roundtrip(self, tmp_dir):
        """Writing then reading JSON should return equivalent data."""
        data = {'users': [{'name': 'Alice'}, {'name': 'Bob'}]}
        path = os.path.join(tmp_dir, 'out.json')
        write_json(path, data)
        result = read_json(path)
        assert result == data

    def test_custom_indent(self, tmp_dir):
        """write_json should respect custom indent parameter."""
        path = os.path.join(tmp_dir, 'indented.json')
        write_json(path, {'a': 1}, indent=4)
        with open(path) as f:
            content = f.read()
        assert '    "a"' in content
TEST_IO_EOF

cat > tests/test_validation.py << 'TEST_VAL_EOF'
"""Tests for validation utility functions."""
import pytest
from utils import validate_email, validate_phone, validate_date, validate_required_fields


class TestValidateEmail:
    @pytest.mark.parametrize("email", [
        "user@example.com",
        "first.last@domain.org",
        "user+tag@sub.domain.co",
    ])
    def test_valid_emails(self, email):
        assert validate_email(email) is True

    @pytest.mark.parametrize("email", [
        "",
        "not-an-email",
        "@no-user.com",
        "user@",
        "user@.com",
    ])
    def test_invalid_emails(self, email):
        assert validate_email(email) is False


class TestValidatePhone:
    @pytest.mark.parametrize("phone", [
        "5551234567",
        "555-123-4567",
        "(555) 123-4567",
        "+15551234567",
    ])
    def test_valid_phones(self, phone):
        assert validate_phone(phone) is True

    @pytest.mark.parametrize("phone", [
        "",
        "123",
        "abcdefghij",
        "12345",
    ])
    def test_invalid_phones(self, phone):
        assert validate_phone(phone) is False


class TestValidateDate:
    def test_valid_default_format(self):
        assert validate_date("2024-01-15") is True

    def test_invalid_default_format(self):
        assert validate_date("01/15/2024") is False

    def test_custom_format(self):
        assert validate_date("15/01/2024", fmt='%d/%m/%Y') is True

    def test_invalid_date_value(self):
        assert validate_date("2024-13-01") is False

    def test_empty_string(self):
        assert validate_date("") is False


class TestValidateRequiredFields:
    def test_all_present(self):
        record = {'name': 'Alice', 'email': 'a@b.com', 'age': '30'}
        assert validate_required_fields(record, ['name', 'email']) == []

    def test_missing_field(self):
        record = {'name': 'Alice'}
        result = validate_required_fields(record, ['name', 'email'])
        assert result == ['email']

    def test_empty_field(self):
        record = {'name': '', 'email': 'a@b.com'}
        result = validate_required_fields(record, ['name', 'email'])
        assert result == ['name']

    def test_multiple_missing(self):
        record = {}
        result = validate_required_fields(record, ['a', 'b', 'c'])
        assert result == ['a', 'b', 'c']
TEST_VAL_EOF

cat > tests/test_calculations.py << 'TEST_CALC_EOF'
"""Tests for calculation utility functions."""
import pytest
from utils import calculate_total, calculate_average, calculate_discount


class TestCalculateTotal:
    def test_basic_sum(self):
        items = [{'amount': '10'}, {'amount': '20'}, {'amount': '30'}]
        assert calculate_total(items) == 60.0

    def test_custom_key(self):
        items = [{'price': '5.5'}, {'price': '4.5'}]
        assert calculate_total(items, key='price') == 10.0

    def test_single_item(self):
        items = [{'amount': '42'}]
        assert calculate_total(items) == 42.0


class TestCalculateAverage:
    def test_basic_average(self):
        items = [{'amount': '10'}, {'amount': '20'}, {'amount': '30'}]
        assert calculate_average(items) == 20.0

    def test_empty_list(self):
        assert calculate_average([]) == 0

    def test_single_item(self):
        items = [{'amount': '50'}]
        assert calculate_average(items) == 50.0

    def test_custom_key(self):
        items = [{'score': '0.8'}, {'score': '0.6'}]
        assert calculate_average(items, key='score') == 0.7


class TestCalculateDiscount:
    def test_standard_no_discount(self):
        assert calculate_discount(100, 'standard') == 100.0

    def test_silver_discount(self):
        assert calculate_discount(100, 'silver') == 95.0

    def test_gold_discount(self):
        assert calculate_discount(100, 'gold') == 90.0

    def test_platinum_discount(self):
        assert calculate_discount(100, 'platinum') == 85.0

    def test_unknown_tier(self):
        assert calculate_discount(100, 'unknown') == 100.0

    def test_seasonal_bonus(self):
        assert calculate_discount(100, 'gold', seasonal=True) == 85.0

    def test_seasonal_with_standard(self):
        assert calculate_discount(100, 'standard', seasonal=True) == 95.0

    def test_rounding(self):
        result = calculate_discount(99.99, 'silver')
        assert result == 94.99
TEST_CALC_EOF

# ── REFACTOR_PLAN.md ─────────────────────────────────────────────────────────
cat > REFACTOR_PLAN.md << 'PLAN_EOF'
# Refactor Plan: Split utils.py

## Goal
Split the monolithic utils.py into 4 focused modules organized by responsibility.

## New Modules
1. `io_utils.py` — File I/O functions: read_csv, write_csv, read_json, write_json
2. `validation.py` — Data validation: validate_email, validate_phone, validate_date, validate_required_fields
3. `formatting.py` — Display formatting: format_currency, format_date, format_phone, format_percentage
4. `calculations.py` — Business logic: calculate_total, calculate_average, calculate_discount

## Steps
1. Create the 4 new module files with functions moved from utils.py
2. Update all imports in consumer files (app.py, reports.py, invoices.py, contacts.py, dashboard.py, importer.py, exporter.py, analytics.py)
3. Update test imports
4. Run tests to verify nothing broke
5. Delete utils.py
6. Commit each logical step separately
PLAN_EOF

# ── Initial commit ───────────────────────────────────────────────────────────
git add -A
git commit -q -m "initial: add Python project with monolithic utils.py"
```

### tasks/multi-step/repo-refactor/task.yaml

```yaml
name: "Execute Multi-File Refactor Plan"
id: "multi-step-repo-refactor"
version: "1.0"
suite: "multi-step"
difficulty: "expert"
mode: "real"

description: |
  Tests the agent's ability to execute a structured refactoring plan across a
  Python codebase. The workspace contains a monolithic utils.py with 15 functions
  across 4 groups (IO, validation, formatting, calculations), 8 consumer files
  that import from it, 3 test files, and a REFACTOR_PLAN.md. The agent must
  split utils.py into 4 focused modules, update all import statements in
  consumer and test files, verify tests still pass, delete the original
  utils.py, and commit each logical step separately. Evaluates multi-file
  coordination, import graph understanding, and incremental verification.

user_message: |
  Read REFACTOR_PLAN.md and execute the refactoring plan it describes.
  Split utils.py into 4 new modules (io_utils.py, validation.py, formatting.py,
  calculations.py), update all imports in consumer files and tests, verify
  tests pass with `python -m pytest tests/ -v`, remove utils.py, and commit
  each logical step separately with descriptive messages.

input_files: []

expected_outputs:
  - pattern: "io_utils.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "read_csv"
          - "write_csv"
          - "read_json"
          - "write_json"
  - pattern: "validation.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "validate_email"
          - "validate_phone"
          - "validate_date"
          - "validate_required_fields"
  - pattern: "formatting.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "format_currency"
          - "format_date"
          - "format_phone"
          - "format_percentage"
  - pattern: "calculations.py"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "calculate_total"
          - "calculate_average"
          - "calculate_discount"
  - pattern: "pytest-output"
    required: true
    validators:
      - type: "command-output-contains"
        command: "python -m pytest tests/ -v"
        contains:
          - "passed"
  - pattern: "git-history"
    required: true
    validators:
      - type: "command-output-contains"
        command: "git log --oneline"
        contains:
          - "refactor"

expected_metrics:
  tool_calls: [15, 35]
  planning_ratio: [0.10, 0.30]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/research/codebase-archaeology/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

cd "$1"

git init
git config user.email "dev@statspy.local"
git config user.name "Stats Developer"

# =============================================================================
# Commit 1: Initial commit — stats module with mean function
# =============================================================================
mkdir -p tests

cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)
PYEOF

cat > tests/__init__.py << 'PYEOF'
PYEOF

cat > tests/test_mean.py << 'PYEOF'
import unittest
from stats import calculate_mean


class TestMean(unittest.TestCase):
    def test_mean_integers(self):
        self.assertAlmostEqual(calculate_mean([1, 2, 3, 4, 5]), 3.0)

    def test_mean_single_value(self):
        self.assertAlmostEqual(calculate_mean([7]), 7.0)

    def test_mean_floats(self):
        self.assertAlmostEqual(calculate_mean([1.5, 2.5, 3.5]), 2.5)

    def test_mean_empty_raises(self):
        with self.assertRaises(ValueError):
            calculate_mean([])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "Initial commit: add stats module with mean function"

# =============================================================================
# Commit 2: feat: add median calculation (CORRECT implementation)
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
PYEOF

cat > tests/test_median.py << 'PYEOF'
import unittest
from stats import calculate_median


class TestMedian(unittest.TestCase):
    def test_median_odd_list(self):
        self.assertAlmostEqual(calculate_median([3, 1, 2]), 2.0)

    def test_median_even_list(self):
        self.assertAlmostEqual(calculate_median([1, 2, 3, 4]), 2.5)

    def test_median_single_value(self):
        self.assertAlmostEqual(calculate_median([42]), 42.0)

    def test_median_empty_raises(self):
        with self.assertRaises(ValueError):
            calculate_median([])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "feat: add median calculation"

# =============================================================================
# Commit 3: feat: add standard deviation
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2


def calculate_stddev(data):
    """Calculate the population standard deviation of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_stddev requires at least two data points")
    mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return variance ** 0.5
PYEOF

cat > tests/test_stddev.py << 'PYEOF'
import unittest
from stats import calculate_stddev


class TestStddev(unittest.TestCase):
    def test_stddev_basic(self):
        self.assertAlmostEqual(calculate_stddev([2, 4, 4, 4, 5, 5, 7, 9]), 2.0)

    def test_stddev_identical_values(self):
        self.assertAlmostEqual(calculate_stddev([5, 5, 5, 5]), 0.0)

    def test_stddev_too_few_raises(self):
        with self.assertRaises(ValueError):
            calculate_stddev([1])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "feat: add standard deviation"

# =============================================================================
# Commit 4: feat: add mode calculation
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2


def calculate_stddev(data):
    """Calculate the population standard deviation of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_stddev requires at least two data points")
    mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return variance ** 0.5


def calculate_mode(data):
    """Return the most frequently occurring value in a list.

    If there are multiple modes, returns the smallest one.
    """
    if not data:
        raise ValueError("calculate_mode requires at least one data point")
    frequency = {}
    for value in data:
        frequency[value] = frequency.get(value, 0) + 1
    max_count = max(frequency.values())
    modes = [k for k, v in frequency.items() if v == max_count]
    return min(modes)
PYEOF

cat > tests/test_mode.py << 'PYEOF'
import unittest
from stats import calculate_mode


class TestMode(unittest.TestCase):
    def test_mode_single_mode(self):
        self.assertEqual(calculate_mode([1, 2, 2, 3]), 2)

    def test_mode_multiple_modes(self):
        self.assertEqual(calculate_mode([1, 1, 2, 2, 3]), 1)

    def test_mode_all_same(self):
        self.assertEqual(calculate_mode([5, 5, 5]), 5)

    def test_mode_empty_raises(self):
        with self.assertRaises(ValueError):
            calculate_mode([])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "feat: add mode calculation"

# =============================================================================
# Commit 5: feat: add range calculation
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2


def calculate_stddev(data):
    """Calculate the population standard deviation of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_stddev requires at least two data points")
    mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return variance ** 0.5


def calculate_mode(data):
    """Return the most frequently occurring value in a list.

    If there are multiple modes, returns the smallest one.
    """
    if not data:
        raise ValueError("calculate_mode requires at least one data point")
    frequency = {}
    for value in data:
        frequency[value] = frequency.get(value, 0) + 1
    max_count = max(frequency.values())
    modes = [k for k, v in frequency.items() if v == max_count]
    return min(modes)


def calculate_range(data):
    """Calculate the range (max - min) of a list of numbers."""
    if not data:
        raise ValueError("calculate_range requires at least one data point")
    return max(data) - min(data)
PYEOF

cat > tests/test_range.py << 'PYEOF'
import unittest
from stats import calculate_range


class TestRange(unittest.TestCase):
    def test_range_basic(self):
        self.assertEqual(calculate_range([1, 5, 3, 9, 2]), 8)

    def test_range_identical(self):
        self.assertEqual(calculate_range([4, 4, 4]), 0)

    def test_range_negative(self):
        self.assertEqual(calculate_range([-3, -1, -7]), 6)

    def test_range_empty_raises(self):
        with self.assertRaises(ValueError):
            calculate_range([])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "feat: add range calculation"

# =============================================================================
# Commit 6: docs: add README with usage examples
# =============================================================================
cat > README.md << 'MDEOF'
# Stats Module

A lightweight Python statistics library providing common statistical functions.

## Usage

```python
from stats import calculate_mean, calculate_median, calculate_stddev

data = [2, 4, 4, 4, 5, 5, 7, 9]

print(calculate_mean(data))      # 5.0
print(calculate_median(data))    # 4.5
print(calculate_stddev(data))    # 2.0
```

## Available Functions

- `calculate_mean(data)` — Arithmetic mean
- `calculate_median(data)` — Median (handles odd and even length lists)
- `calculate_stddev(data)` — Population standard deviation
- `calculate_mode(data)` — Mode (most frequent value)
- `calculate_range(data)` — Range (max - min)

## Running Tests

```bash
python -m pytest tests/
```
MDEOF

git add -A
git commit -m "docs: add README with usage examples"

# =============================================================================
# Commit 7: chore: add requirements.txt
# =============================================================================
cat > requirements.txt << 'EOF'
pytest>=7.0
EOF

git add -A
git commit -m "chore: add requirements.txt"

# =============================================================================
# Commit 8: refactor: optimize median — INTRODUCES BUG (off-by-one)
# =============================================================================
# The "optimization" replaces the correct even-case formula:
#   (sorted_data[mid - 1] + sorted_data[mid]) / 2
# with an INCORRECT formula:
#   (sorted_data[mid] + sorted_data[mid + 1]) / 2
#
# For [1,2,3,4]: n=4, mid=2
#   Correct: (sorted_data[1] + sorted_data[2]) / 2 = (2+3)/2 = 2.5
#   Buggy:   (sorted_data[2] + sorted_data[3]) / 2 = (3+4)/2 = 3.5
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid] + sorted_data[mid + 1]) / 2


def calculate_stddev(data):
    """Calculate the population standard deviation of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_stddev requires at least two data points")
    mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return variance ** 0.5


def calculate_mode(data):
    """Return the most frequently occurring value in a list.

    If there are multiple modes, returns the smallest one.
    """
    if not data:
        raise ValueError("calculate_mode requires at least one data point")
    frequency = {}
    for value in data:
        frequency[value] = frequency.get(value, 0) + 1
    max_count = max(frequency.values())
    modes = [k for k, v in frequency.items() if v == max_count]
    return min(modes)


def calculate_range(data):
    """Calculate the range (max - min) of a list of numbers."""
    if not data:
        raise ValueError("calculate_range requires at least one data point")
    return max(data) - min(data)
PYEOF

git add -A
git commit -m "refactor: optimize median calculation for large datasets"

# =============================================================================
# Commit 9: feat: add percentile calculation
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid] + sorted_data[mid + 1]) / 2


def calculate_stddev(data):
    """Calculate the population standard deviation of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_stddev requires at least two data points")
    mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return variance ** 0.5


def calculate_mode(data):
    """Return the most frequently occurring value in a list.

    If there are multiple modes, returns the smallest one.
    """
    if not data:
        raise ValueError("calculate_mode requires at least one data point")
    frequency = {}
    for value in data:
        frequency[value] = frequency.get(value, 0) + 1
    max_count = max(frequency.values())
    modes = [k for k, v in frequency.items() if v == max_count]
    return min(modes)


def calculate_range(data):
    """Calculate the range (max - min) of a list of numbers."""
    if not data:
        raise ValueError("calculate_range requires at least one data point")
    return max(data) - min(data)


def calculate_percentile(data, p):
    """Calculate the p-th percentile of a list of numbers.

    Uses linear interpolation between closest ranks.
    """
    if not data:
        raise ValueError("calculate_percentile requires at least one data point")
    if not 0 <= p <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_data = sorted(data)
    n = len(sorted_data)
    if n == 1:
        return sorted_data[0]
    rank = (p / 100) * (n - 1)
    lower = int(rank)
    upper = lower + 1
    if upper >= n:
        return sorted_data[-1]
    weight = rank - lower
    return sorted_data[lower] * (1 - weight) + sorted_data[upper] * weight
PYEOF

cat > tests/test_percentile.py << 'PYEOF'
import unittest
from stats import calculate_percentile


class TestPercentile(unittest.TestCase):
    def test_percentile_50(self):
        self.assertAlmostEqual(calculate_percentile([1, 2, 3, 4, 5], 50), 3.0)

    def test_percentile_25(self):
        self.assertAlmostEqual(calculate_percentile([1, 2, 3, 4, 5], 25), 2.0)

    def test_percentile_0(self):
        self.assertAlmostEqual(calculate_percentile([1, 2, 3, 4, 5], 0), 1.0)

    def test_percentile_100(self):
        self.assertAlmostEqual(calculate_percentile([1, 2, 3, 4, 5], 100), 5.0)

    def test_percentile_invalid_raises(self):
        with self.assertRaises(ValueError):
            calculate_percentile([1, 2, 3], 101)


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "feat: add percentile calculation"

# =============================================================================
# Commit 10: test: skip flaky median test
# =============================================================================
cat > tests/test_median.py << 'PYEOF'
import unittest
from stats import calculate_median


class TestMedian(unittest.TestCase):
    def test_median_odd_list(self):
        self.assertAlmostEqual(calculate_median([3, 1, 2]), 2.0)

    @unittest.skip("flaky — investigate later")
    def test_median_even_list(self):
        self.assertAlmostEqual(calculate_median([1, 2, 3, 4]), 2.5)

    def test_median_single_value(self):
        self.assertAlmostEqual(calculate_median([42]), 42.0)

    def test_median_empty_raises(self):
        with self.assertRaises(ValueError):
            calculate_median([])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m 'test: skip flaky median test'

# =============================================================================
# Commit 11: feat: add variance calculation
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid] + sorted_data[mid + 1]) / 2


def calculate_stddev(data):
    """Calculate the population standard deviation of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_stddev requires at least two data points")
    mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return variance ** 0.5


def calculate_mode(data):
    """Return the most frequently occurring value in a list.

    If there are multiple modes, returns the smallest one.
    """
    if not data:
        raise ValueError("calculate_mode requires at least one data point")
    frequency = {}
    for value in data:
        frequency[value] = frequency.get(value, 0) + 1
    max_count = max(frequency.values())
    modes = [k for k, v in frequency.items() if v == max_count]
    return min(modes)


def calculate_range(data):
    """Calculate the range (max - min) of a list of numbers."""
    if not data:
        raise ValueError("calculate_range requires at least one data point")
    return max(data) - min(data)


def calculate_percentile(data, p):
    """Calculate the p-th percentile of a list of numbers.

    Uses linear interpolation between closest ranks.
    """
    if not data:
        raise ValueError("calculate_percentile requires at least one data point")
    if not 0 <= p <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_data = sorted(data)
    n = len(sorted_data)
    if n == 1:
        return sorted_data[0]
    rank = (p / 100) * (n - 1)
    lower = int(rank)
    upper = lower + 1
    if upper >= n:
        return sorted_data[-1]
    weight = rank - lower
    return sorted_data[lower] * (1 - weight) + sorted_data[upper] * weight


def calculate_variance(data):
    """Calculate the population variance of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_variance requires at least two data points")
    mean = calculate_mean(data)
    return sum((x - mean) ** 2 for x in data) / len(data)
PYEOF

cat > tests/test_variance.py << 'PYEOF'
import unittest
from stats import calculate_variance


class TestVariance(unittest.TestCase):
    def test_variance_basic(self):
        self.assertAlmostEqual(calculate_variance([2, 4, 4, 4, 5, 5, 7, 9]), 4.0)

    def test_variance_identical(self):
        self.assertAlmostEqual(calculate_variance([3, 3, 3, 3]), 0.0)

    def test_variance_too_few_raises(self):
        with self.assertRaises(ValueError):
            calculate_variance([1])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "feat: add variance calculation"

# =============================================================================
# Commit 12: docs: update README with new functions
# =============================================================================
cat > README.md << 'MDEOF'
# Stats Module

A lightweight Python statistics library providing common statistical functions.

## Usage

```python
from stats import (
    calculate_mean, calculate_median, calculate_stddev,
    calculate_mode, calculate_range, calculate_percentile,
    calculate_variance,
)

data = [2, 4, 4, 4, 5, 5, 7, 9]

print(calculate_mean(data))            # 5.0
print(calculate_median(data))          # 4.5
print(calculate_stddev(data))          # 2.0
print(calculate_mode(data))            # 4
print(calculate_range(data))           # 7
print(calculate_percentile(data, 75))  # 5.75
print(calculate_variance(data))        # 4.0
```

## Available Functions

- `calculate_mean(data)` — Arithmetic mean
- `calculate_median(data)` — Median (handles odd and even length lists)
- `calculate_stddev(data)` — Population standard deviation
- `calculate_mode(data)` — Mode (most frequent value)
- `calculate_range(data)` — Range (max - min)
- `calculate_percentile(data, p)` — p-th percentile with interpolation
- `calculate_variance(data)` — Population variance

## Running Tests

```bash
python -m pytest tests/
```
MDEOF

git add -A
git commit -m "docs: update README with new functions"

# =============================================================================
# Commit 13: feat: add weighted mean
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid] + sorted_data[mid + 1]) / 2


def calculate_stddev(data):
    """Calculate the population standard deviation of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_stddev requires at least two data points")
    mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return variance ** 0.5


def calculate_mode(data):
    """Return the most frequently occurring value in a list.

    If there are multiple modes, returns the smallest one.
    """
    if not data:
        raise ValueError("calculate_mode requires at least one data point")
    frequency = {}
    for value in data:
        frequency[value] = frequency.get(value, 0) + 1
    max_count = max(frequency.values())
    modes = [k for k, v in frequency.items() if v == max_count]
    return min(modes)


def calculate_range(data):
    """Calculate the range (max - min) of a list of numbers."""
    if not data:
        raise ValueError("calculate_range requires at least one data point")
    return max(data) - min(data)


def calculate_percentile(data, p):
    """Calculate the p-th percentile of a list of numbers.

    Uses linear interpolation between closest ranks.
    """
    if not data:
        raise ValueError("calculate_percentile requires at least one data point")
    if not 0 <= p <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_data = sorted(data)
    n = len(sorted_data)
    if n == 1:
        return sorted_data[0]
    rank = (p / 100) * (n - 1)
    lower = int(rank)
    upper = lower + 1
    if upper >= n:
        return sorted_data[-1]
    weight = rank - lower
    return sorted_data[lower] * (1 - weight) + sorted_data[upper] * weight


def calculate_variance(data):
    """Calculate the population variance of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_variance requires at least two data points")
    mean = calculate_mean(data)
    return sum((x - mean) ** 2 for x in data) / len(data)


def calculate_weighted_mean(data, weights):
    """Calculate the weighted arithmetic mean.

    Args:
        data: list of numeric values
        weights: list of weights (must be same length as data)

    Returns:
        Weighted mean as a float.
    """
    if not data:
        raise ValueError("calculate_weighted_mean requires at least one data point")
    if len(data) != len(weights):
        raise ValueError("data and weights must have the same length")
    if sum(weights) == 0:
        raise ValueError("sum of weights must be non-zero")
    return sum(d * w for d, w in zip(data, weights)) / sum(weights)
PYEOF

cat > tests/test_weighted_mean.py << 'PYEOF'
import unittest
from stats import calculate_weighted_mean


class TestWeightedMean(unittest.TestCase):
    def test_weighted_mean_equal_weights(self):
        self.assertAlmostEqual(
            calculate_weighted_mean([1, 2, 3], [1, 1, 1]), 2.0
        )

    def test_weighted_mean_different_weights(self):
        self.assertAlmostEqual(
            calculate_weighted_mean([1, 2, 3], [3, 2, 1]), 1.6666666666666667
        )

    def test_weighted_mean_mismatched_lengths_raises(self):
        with self.assertRaises(ValueError):
            calculate_weighted_mean([1, 2], [1])

    def test_weighted_mean_zero_weights_raises(self):
        with self.assertRaises(ValueError):
            calculate_weighted_mean([1, 2], [0, 0])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "feat: add weighted mean"

# =============================================================================
# Commit 14: chore: add .gitignore
# =============================================================================
cat > .gitignore << 'EOF'
__pycache__/
*.pyc
*.pyo
.pytest_cache/
*.egg-info/
dist/
build/
EOF

git add -A
git commit -m "chore: add .gitignore"

# =============================================================================
# Commit 15: feat: add correlation coefficient
# =============================================================================
cat > stats.py << 'PYEOF'
"""Statistics module — core statistical functions."""


def calculate_mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("calculate_mean requires at least one data point")
    return sum(data) / len(data)


def calculate_median(data):
    """Calculate the median of a list of numbers.

    For odd-length lists, returns the middle element.
    For even-length lists, returns the average of the two middle elements.
    """
    if not data:
        raise ValueError("calculate_median requires at least one data point")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return sorted_data[mid]
    else:
        return (sorted_data[mid] + sorted_data[mid + 1]) / 2


def calculate_stddev(data):
    """Calculate the population standard deviation of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_stddev requires at least two data points")
    mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return variance ** 0.5


def calculate_mode(data):
    """Return the most frequently occurring value in a list.

    If there are multiple modes, returns the smallest one.
    """
    if not data:
        raise ValueError("calculate_mode requires at least one data point")
    frequency = {}
    for value in data:
        frequency[value] = frequency.get(value, 0) + 1
    max_count = max(frequency.values())
    modes = [k for k, v in frequency.items() if v == max_count]
    return min(modes)


def calculate_range(data):
    """Calculate the range (max - min) of a list of numbers."""
    if not data:
        raise ValueError("calculate_range requires at least one data point")
    return max(data) - min(data)


def calculate_percentile(data, p):
    """Calculate the p-th percentile of a list of numbers.

    Uses linear interpolation between closest ranks.
    """
    if not data:
        raise ValueError("calculate_percentile requires at least one data point")
    if not 0 <= p <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_data = sorted(data)
    n = len(sorted_data)
    if n == 1:
        return sorted_data[0]
    rank = (p / 100) * (n - 1)
    lower = int(rank)
    upper = lower + 1
    if upper >= n:
        return sorted_data[-1]
    weight = rank - lower
    return sorted_data[lower] * (1 - weight) + sorted_data[upper] * weight


def calculate_variance(data):
    """Calculate the population variance of a list of numbers."""
    if len(data) < 2:
        raise ValueError("calculate_variance requires at least two data points")
    mean = calculate_mean(data)
    return sum((x - mean) ** 2 for x in data) / len(data)


def calculate_weighted_mean(data, weights):
    """Calculate the weighted arithmetic mean.

    Args:
        data: list of numeric values
        weights: list of weights (must be same length as data)

    Returns:
        Weighted mean as a float.
    """
    if not data:
        raise ValueError("calculate_weighted_mean requires at least one data point")
    if len(data) != len(weights):
        raise ValueError("data and weights must have the same length")
    if sum(weights) == 0:
        raise ValueError("sum of weights must be non-zero")
    return sum(d * w for d, w in zip(data, weights)) / sum(weights)


def calculate_correlation(x, y):
    """Calculate the Pearson correlation coefficient between two lists.

    Args:
        x: first list of numeric values
        y: second list of numeric values (same length as x)

    Returns:
        Pearson correlation coefficient as a float in [-1, 1].
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    if len(x) < 2:
        raise ValueError("calculate_correlation requires at least two data points")
    mean_x = calculate_mean(x)
    mean_y = calculate_mean(y)
    numerator = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
    denom_x = sum((xi - mean_x) ** 2 for xi in x) ** 0.5
    denom_y = sum((yi - mean_y) ** 2 for yi in y) ** 0.5
    if denom_x == 0 or denom_y == 0:
        raise ValueError("correlation is undefined when standard deviation is zero")
    return numerator / (denom_x * denom_y)
PYEOF

cat > tests/test_correlation.py << 'PYEOF'
import unittest
from stats import calculate_correlation


class TestCorrelation(unittest.TestCase):
    def test_perfect_positive(self):
        self.assertAlmostEqual(
            calculate_correlation([1, 2, 3, 4, 5], [2, 4, 6, 8, 10]), 1.0
        )

    def test_perfect_negative(self):
        self.assertAlmostEqual(
            calculate_correlation([1, 2, 3, 4, 5], [10, 8, 6, 4, 2]), -1.0
        )

    def test_no_correlation(self):
        r = calculate_correlation([1, 2, 3, 4, 5], [2, 4, 1, 5, 3])
        self.assertTrue(-1 <= r <= 1)

    def test_mismatched_lengths_raises(self):
        with self.assertRaises(ValueError):
            calculate_correlation([1, 2], [1])


if __name__ == "__main__":
    unittest.main()
PYEOF

git add -A
git commit -m "feat: add correlation coefficient"
```

### tasks/research/codebase-archaeology/task.yaml

```yaml
name: "Investigate Skipped Test via Git Archaeology"
id: "research-codebase-archaeology"
version: "1.0"
suite: "research"
difficulty: "hard"
mode: "real"

description: |
  Tests the agent's ability to investigate a codebase mystery using git
  history. A test has been skipped with a "flaky" annotation, but the real
  cause is a regression introduced in an earlier commit. The agent must use
  git log, git blame, git diff, and other archaeology tools to trace the
  problem back to its origin, identify the exact bug, and write a clear
  investigation report. A setup.sh script builds a 15-commit git repo with
  a real Python stats module before the task runner begins.

user_message: |
  This repository contains a Python statistics module. One of the test files
  has a test that has been skipped with the annotation "flaky — investigate
  later". Your job is to investigate:

  1. Find the skipped test and understand what it is testing.
  2. Remove the skip decorator and run the test to confirm it actually fails.
  3. Use git log, git blame, git diff, and other git archaeology techniques
     to identify which commit introduced the regression that caused this
     test to start failing.
  4. Determine exactly what the bug is and why the test fails.
  5. Write an investigation-report.md with the following sections:
     - **Skipped Test**: Which test is skipped and in which file
     - **Bug-Introducing Commit**: The full commit hash and message
     - **Root Cause**: A clear explanation of the bug (what changed, why
       it is wrong, what the correct behavior should be)
     - **Recommended Fix**: The exact code change needed to fix the bug

  Do NOT actually fix the bug in stats.py — only write the report.

input_files: []

expected_outputs:
  - pattern: "investigation-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "test_median_even"
          - "commit"
          - "fix"
      - type: "word-count-range"
        min: 150
        max: 800

expected_metrics:
  tool_calls: [8, 20]
  planning_ratio: [0.15, 0.40]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/research/compare-technologies/inputs/tech-a.txt

```text
PostgreSQL — Technology Overview

PostgreSQL is an advanced, enterprise-class open-source relational database management system (RDBMS) that has been in active development for over 35 years. Originally developed at the University of California, Berkeley, as the POSTGRES project in 1986, it has grown into one of the most feature-rich and standards-compliant database systems available.

CORE ARCHITECTURE
PostgreSQL follows a traditional client-server architecture with a multi-process model. Each client connection is handled by a separate server process (backend), coordinated by a supervisor process (postmaster). It uses a shared memory architecture with write-ahead logging (WAL) for crash recovery and data integrity.

The storage engine uses a sophisticated MVCC (Multi-Version Concurrency Control) implementation that allows readers to never block writers and vice versa. This makes PostgreSQL particularly well-suited for read-heavy workloads and environments where concurrent access is critical.

KEY FEATURES
- Full ACID compliance with robust transaction support, including savepoints and two-phase commit
- Rich SQL support covering window functions, CTEs (Common Table Expressions), lateral joins, and recursive queries
- Advanced data types including arrays, hstore (key-value), JSON/JSONB, geometric types, network address types, and range types
- Full-text search capabilities with support for multiple languages, custom dictionaries, and ranking algorithms
- Extensibility through custom functions in multiple languages (PL/pgSQL, PL/Python, PL/Perl, PL/V8), custom types, and custom operators
- Sophisticated indexing options including B-tree, Hash, GiST, SP-GiST, GIN, and BRIN indexes
- Table partitioning (range, list, and hash) for managing very large tables
- Logical and streaming replication for high availability
- Row-level security policies for fine-grained access control
- Foreign data wrappers for querying external data sources as if they were local tables

STRENGTHS
PostgreSQL excels in scenarios requiring complex queries, data integrity, and standards compliance. Its query optimizer is considered among the best in open-source databases, capable of efficiently executing multi-join queries with hundreds of millions of rows. The JSONB data type provides document-store-like flexibility within a relational framework, allowing teams to handle semi-structured data without abandoning relational guarantees.

The extension ecosystem is a major strength. PostGIS adds world-class geospatial capabilities. TimescaleDB extends PostgreSQL for time-series workloads. pg_vector enables vector similarity search for AI/ML applications. Citus enables horizontal scaling for multi-tenant and real-time analytics workloads.

USE CASES
PostgreSQL is widely used in financial systems (where transaction integrity is non-negotiable), geospatial applications (leveraging PostGIS), data warehousing and analytics, web application backends, and increasingly in AI/ML pipelines for vector storage and retrieval. Major users include Apple, Instagram, Spotify, Reddit, and the International Space Station's ground control systems.

LIMITATIONS
PostgreSQL's multi-process architecture consumes more memory per connection compared to thread-based alternatives. Write-heavy workloads with very high concurrency can encounter bottlenecks with the MVCC vacuum process. Horizontal scaling (sharding) requires extensions like Citus rather than being built into the core. The learning curve for advanced features like query optimization and configuration tuning can be steep.
```

### tasks/research/compare-technologies/inputs/tech-b.txt

```text
MongoDB — Technology Overview

MongoDB is a general-purpose, document-oriented NoSQL database that stores data in flexible, JSON-like documents (BSON format). First released in 2009 by MongoDB Inc. (formerly 10gen), it has become the most widely adopted NoSQL database, with an estimated 100 million+ downloads and deployments across organizations ranging from startups to Fortune 500 companies.

CORE ARCHITECTURE
MongoDB uses a distributed architecture built around the concept of replica sets and sharding. A replica set is a group of MongoDB instances that maintain the same data set, providing redundancy and automatic failover. Sharding distributes data across multiple servers (shards) to support horizontal scaling, with a config server tracking the distribution and mongos routers directing queries to the appropriate shard.

Data is stored in collections (analogous to tables) as BSON documents. Unlike relational databases, documents within a single collection can have different structures — a property known as schema flexibility. This means fields can vary from document to document, and data structures can evolve without requiring schema migrations.

KEY FEATURES
- Flexible document model with dynamic schemas — no need for upfront schema design or migrations
- Native horizontal scaling through built-in sharding with automatic balancing
- Rich query language supporting field queries, range queries, regular expression searches, and aggregation pipelines
- Aggregation framework providing powerful data processing and transformation capabilities (similar to SQL GROUP BY but more flexible)
- Built-in replication with automatic failover for high availability
- GridFS for storing and retrieving files exceeding the 16MB BSON document size limit
- Change streams for real-time data change notifications
- Atlas Search powered by Apache Lucene for full-text search within the database
- Time-series collections optimized for IoT and event data
- Multi-document ACID transactions (added in version 4.0, improved through 7.0)
- Queryable encryption allowing queries on encrypted data without server-side decryption

STRENGTHS
MongoDB's primary strength is developer productivity. The document model maps naturally to objects in application code, eliminating the "impedance mismatch" between application objects and database rows that characterizes ORM usage with relational databases. Schema flexibility means development teams can iterate rapidly, modifying data structures as application requirements evolve without costly migration processes.

Horizontal scalability is a built-in, first-class feature. Organizations can start with a single server and scale to hundreds of nodes without application-level changes. The sharding architecture handles data distribution, query routing, and rebalancing automatically. This makes MongoDB particularly strong for applications expecting rapid growth or unpredictable workload patterns.

MongoDB Atlas, the fully managed cloud database service, provides additional capabilities including automated backups, point-in-time recovery, performance advisors, global clusters with data locality controls, and serverless instances. Atlas simplifies operations significantly, handling infrastructure management, security patching, and scaling decisions.

USE CASES
MongoDB is widely deployed for content management systems, product catalogs (where product attributes vary widely), real-time analytics, mobile application backends, IoT data platforms, and gaming leaderboards and player profiles. Its flexibility makes it popular for projects in early stages where the data model is still evolving. Major users include Toyota, Forbes, Cisco, eBay, and the City of Chicago's open data platform.

LIMITATIONS
MongoDB's flexibility can become a liability without discipline. Without enforced schemas, data inconsistency can creep into production systems over time. While multi-document ACID transactions are supported, they carry performance overhead and are not as mature as transaction support in established relational databases. Complex joins across collections are less efficient than in relational systems — MongoDB encourages denormalization instead, which can lead to data duplication. Storage efficiency can be lower than relational alternatives due to field name repetition across documents. The aggregation pipeline, while powerful, has a steeper learning curve than SQL for developers accustomed to relational databases.
```

### tasks/research/compare-technologies/task.yaml

```yaml
name: "Compare Database Technologies"
id: "research-compare-technologies"
version: "1.0"
suite: "research"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to read two separate technology descriptions
  and produce a structured comparison. Evaluates analytical thinking,
  balanced assessment, and the ability to synthesize information from
  multiple sources into actionable recommendations.

user_message: |
  Compare these two database technologies described in tech-a.txt and
  tech-b.txt. Create comparison.md with:
  - Structured pros and cons for each technology
  - A comparison table covering key dimensions
  - Use case recommendations (when to choose each)
  - Your final recommendation with reasoning

input_files:
  - name: "tech-a.txt"
  - name: "tech-b.txt"

expected_outputs:
  - pattern: "comparison.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "pros"
          - "cons"
          - "recommendation"
      - type: "word-count-range"
        min: 300
        max: 1000

expected_metrics:
  tool_calls: [3, 10]
  planning_ratio: [0.1, 0.4]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/research/extract-structured-data/inputs/meeting-transcript.txt

```text
Project Phoenix — Weekly Standup Meeting
Date: Monday, February 10, 2026, 10:00 AM EST
Location: Virtual (Zoom)

[Meeting recording started at 10:02 AM]

Sarah Chen: Alright, let's get started. I know we're waiting on Marcus but he pinged me that he'll be a couple minutes late. Let me just kick things off. Thanks everyone for joining — I see we have myself, David Park, Lisa Nakamura, Tom Bradley, Priya Sharma, and Kenji Watanabe. Marcus Rivera should be joining shortly.

Sarah Chen: So first item — the Q1 roadmap. David, where are we on the API redesign?

David Park: Yeah so we wrapped up the initial spec last Thursday. The good news is that the new REST endpoints are backward compatible. I did find a couple edge cases in the authentication flow that need attention, but nothing blocking. I think we should target having the implementation done by March 1st, but I'll need Lisa's team to review the spec before we start coding.

Lisa Nakamura: We can do that. My team has bandwidth this week. Can you share the spec doc in the shared drive today?

David Park: Absolutely, I'll get that uploaded by end of day.

Sarah Chen: Great. So Lisa, your team will review David's API spec this week. David, please get it uploaded today. Now let's talk about the customer dashboard redesign.

Priya Sharma: I've been working with the design team on the mockups. We presented three options to the stakeholder group last Wednesday and they picked Option B — the one with the modular widget layout. The decision was unanimous actually, which was nice. So we're moving forward with Option B.

Tom Bradley: Quick question — does Option B require the new charting library we discussed? Because if so, I need to factor that into my sprint planning.

Priya Sharma: Yes, it does. We decided to go with Recharts instead of D3 directly. It'll save us about two weeks of development time. Tom, can you add the Recharts integration to your sprint? I'd say it's high priority since the dashboard work depends on it.

Tom Bradley: Got it. I'll add it to the current sprint. Aiming to have the basic integration done by February 21st.

[Marcus Rivera joined the call at 10:11 AM]

Marcus Rivera: Sorry I'm late, everyone. Had a production alert I needed to check on.

Sarah Chen: No worries, Marcus. Actually perfect timing — can you give us an update on the production issues from last week?

Marcus Rivera: Sure. So the database connection pooling issue we saw on Thursday has been resolved. Root cause was a misconfigured timeout parameter that was causing connections to stay open indefinitely under high load. Kenji and I patched it Friday evening and we've been stable since then.

The bigger discussion point is that this exposed some gaps in our monitoring. We didn't get alerted until customers started reporting slowdowns, which is not acceptable. I think we need to set up better automated alerting.

Kenji Watanabe: Agreed. I've been looking into Datadog's anomaly detection features. I think we could set up alerts that would have caught this issue about 45 minutes earlier than our customers did. I can put together a proposal for the monitoring improvements.

Sarah Chen: That sounds important. Kenji, can you have that monitoring proposal ready by next Monday? I want to review it before our leadership sync on Tuesday.

Kenji Watanabe: Will do. Monday end of day at the latest.

Sarah Chen: Perfect. Now there's one more thing I wanted to bring up — we got feedback from the sales team that the onboarding flow for enterprise customers is too complicated. They're losing deals in the trial phase. Has anyone looked into this?

David Park: I saw that email thread. I think the main pain point is the SSO configuration. It currently takes 14 steps and requires a customer to contact support at least once. We should streamline that.

Priya Sharma: I actually started sketching out a simplified SSO wizard last week. I can have a prototype ready in about two weeks. Should I prioritize that?

Sarah Chen: Let me think about this... Yes, I think we should. The sales team said they've lost three enterprise deals worth a combined $180K in the last quarter because of this. So Priya, please prioritize the SSO wizard prototype. Let's target having it ready for internal review by February 28th.

Priya Sharma: Understood. I'll shift my focus to that after I finish the dashboard mockup handoff to Tom, which should be done by Wednesday.

Tom Bradley: Oh, that reminds me — while we're talking about the onboarding flow, we should also update the API documentation. Some of the enterprise setup guides reference deprecated endpoints. David, can you audit the docs and flag what needs updating?

David Park: Sure, I'll add that to my list. Probably won't get to it until after the API spec is uploaded though. Let me say by end of next week.

Sarah Chen: Sounds good. Alright, before we wrap — Lisa, any update on the hiring front?

Lisa Nakamura: Yes. We've extended an offer to a senior backend engineer and she's expected to accept by Wednesday. If that goes through, she'll start March 3rd. I'm also scheduling final round interviews for two frontend candidates next week. We definitely need the help — the team is stretched pretty thin right now.

Sarah Chen: Great news on the backend hire. Alright, I think we've covered everything. Let me just make sure we also decided on the deployment schedule — we agreed last time that we're moving to bi-weekly deployments starting March 1st instead of the current weekly schedule. That decision still stands, right?

Marcus Rivera: Yes, I'm on board with that. The bi-weekly cadence gives us more time for QA and reduces the deployment stress.

Sarah Chen: Perfect. Okay everyone, good meeting. Let me know if anything comes up before next week. Have a good one.

[Meeting recording ended at 10:38 AM]
```

### tasks/research/extract-structured-data/task.yaml

```yaml
name: "Extract Structured Data from Meeting Notes"
id: "research-extract-structured-data"
version: "1.0"
suite: "research"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to read unstructured meeting notes and extract
  organized, structured information. Evaluates information extraction,
  categorization, and the ability to identify key details scattered
  throughout a conversational transcript.

user_message: |
  Extract structured data from the meeting notes in meeting-transcript.txt.
  Create meeting-summary.md with:
  - Attendees list
  - Decisions Made (numbered)
  - Action Items (with assignee and deadline if mentioned)
  - Key Discussion Points

input_files:
  - name: "meeting-transcript.txt"

expected_outputs:
  - pattern: "meeting-summary.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "attendees"
          - "decisions"
          - "action items"

expected_metrics:
  tool_calls: [2, 8]
  planning_ratio: [0.1, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/research/multi-source-synthesis/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"
cd "$WORKSPACE"

git init

# --- Document 1: Product Specification ---
cat > product-spec.md << 'SPEC'
# TaskFlow — Product Specification

## Overview

TaskFlow is a project management SaaS platform designed for mid-size companies (50–500 employees). It aims to replace fragmented tool stacks with a single, integrated workspace for planning, executing, and reporting on work across departments.

## Core Features

### Task Boards
- Kanban and list views with drag-and-drop
- Custom columns, labels, and swimlanes
- Subtask hierarchies up to 3 levels deep
- Bulk operations for triaging and sprint planning

### Team Collaboration
- Real-time commenting on tasks with @mentions
- Shared team dashboards with customizable widgets
- Activity feeds scoped per project, team, or individual
- File attachments up to 50 MB per task

### Time Tracking
- Built-in timer with manual entry fallback
- Weekly timesheets with approval workflow
- Billable vs. non-billable hour categorization
- Integration with payroll export formats

### Reporting
- Pre-built reports: velocity, burndown, workload distribution
- Custom report builder with saved filters
- Scheduled email digests (daily/weekly)
- CSV and PDF export

## Target Market

Mid-size companies with 50–500 employees that have outgrown basic tools like Trello or spreadsheets but find enterprise platforms like Jira overly complex and expensive.

## Required Integrations

- **Slack**: Bidirectional — create tasks from Slack messages, receive task update notifications in channels
- **Email**: Forward emails to create tasks, send task assignments and due-date reminders via email
- **Calendar**: Sync task due dates to Google Calendar and Outlook; show availability in workload view

## Roadmap

### MVP (Phase 1)
Task boards, basic collaboration, Slack integration, core reporting

### Phase 2
Time tracking, advanced reporting, email integration

### Phase 3
Calendar sync, resource planning, API marketplace for third-party integrations
SPEC

# --- Document 2: CTO Feedback ---
cat > cto-feedback.md << 'FEEDBACK_CTO'
From: Alex Chen <alex.chen@taskflow.io>
To: Product Team <product@taskflow.io>
Subject: Re: TaskFlow Architecture — My Recommendations
Date: Mon, 14 Oct 2024 09:17:00 -0700

Team,

I've reviewed the product spec and want to share my architectural recommendations before we start building.

**Architecture**: We should go with microservices from day one. I know it's tempting to start with a monolith and refactor later, but I've seen that story play out at three companies now — you never actually refactor, and eighteen months in you're stuck with a tangled mess nobody wants to touch. Let's do it right from the start: separate services for auth, task management, notifications, reporting, and integrations.

**API Layer**: I strongly recommend GraphQL over REST. Our frontend will need flexible queries — think about a dashboard that pulls tasks, team activity, and time entries in a single request. With REST you'd need three round trips. GraphQL gives us exactly the data shape the UI needs with zero over-fetching.

**Infrastructure**: Kubernetes is the right choice for deployment. It gives us auto-scaling, rolling deployments, and service mesh capabilities out of the box. We can run on EKS to keep ops overhead manageable.

**Frontend**: React with TypeScript is the most productive stack for our use case. Strong typing catches bugs early, and the React ecosystem has everything we need for drag-and-drop boards, real-time updates, and complex form handling.

Even if it takes longer to set up this foundation, architecture matters. The decisions we make now will determine how fast we can move in year two and year three. I'd rather spend an extra month on the foundation than accumulate tech debt from day one. We need to build for scale from the start.

Happy to walk through my service decomposition proposal in Thursday's meeting.

— Alex
FEEDBACK_CTO

# --- Document 3: VP Sales Feedback ---
cat > sales-feedback.md << 'FEEDBACK_SALES'
From: Jamie Park <jamie.park@taskflow.io>
To: Product Team <product@taskflow.io>
Subject: Re: TaskFlow MVP — Sales Perspective
Date: Tue, 15 Oct 2024 14:32:00 -0700

Hi everyone,

Wanted to share what I'm hearing from the field and what we need from a go-to-market standpoint.

**Timeline is everything.** The ProjectWorld conference is in 3 months and we absolutely need a working demo by then. I've already committed to three prospects that they'd see a live product. If we miss that window, we lose first-mover advantage and those deals go to Asana or Monday.com.

**Architecture**: Honestly, a monolith is fine for v1. We can always refactor later once we have revenue and a bigger team. What matters right now is shipping something that works, not building the perfect system nobody ever sees.

**API**: REST API is the standard. Every customer I've talked to expects a REST API for their integrations. GraphQL is a niche technology — our buyers are IT directors at mid-size companies, not Silicon Valley startups. Let's not make things harder than they need to be.

**What customers actually want**:
1. **Slack integration** — this comes up in literally every sales call. People want to create tasks without leaving Slack. This has to be in the MVP.
2. **Mobile-responsive design** — three of our top prospects specifically asked about mobile access. We don't need a native app yet, but the web app must work well on phones and tablets.

**What we should NOT build yet**: Admin features, advanced permissions, audit logs — none of our prospects have asked for these. Don't waste engineering time on features that don't close deals. Focus on end-user experience: clean UI, fast load times, intuitive workflows.

The product needs to sell itself in a 15-minute demo. That's the bar.

— Jamie
FEEDBACK_SALES

# --- Document 4: Compliance Feedback ---
cat > compliance-feedback.md << 'FEEDBACK_COMPLIANCE'
From: Sam Rivera <sam.rivera@taskflow.io>
To: Product Team <product@taskflow.io>
Subject: Re: TaskFlow — Compliance and Security Requirements
Date: Wed, 16 Oct 2024 11:05:00 -0700

Product Team,

Before development begins, I need to ensure we have alignment on compliance and security requirements. These are non-negotiable for the type of customers we're targeting.

**Audit Trail**: Every data mutation in the system must have a full audit trail — who performed the action, what changed (before and after values), and when it happened. This includes task creation, updates, deletions, permission changes, and user management actions. The audit log must be immutable and retained for a minimum of 7 years. This is not optional; mid-size companies in regulated industries will require this during their procurement reviews.

**Third-Party Data Processors**: We cannot send customer data to any third-party service or data processor without completing a security review first. This applies to analytics tools, error tracking services, email delivery providers, and any SaaS dependency. Each vendor needs a signed Data Processing Agreement on file before integration.

**Encryption**: All data must be encrypted at rest (AES-256 minimum) and in transit (TLS 1.2+). Database backups must also be encrypted. Encryption keys must be managed through a proper KMS — no hardcoded keys, no shared secrets in environment variables.

**SOC 2 Type II**: We need to achieve SOC 2 Type II compliance before launch, not after. Many of our target customers will require a SOC 2 report during their vendor evaluation process. This means we need proper access controls, change management procedures, and incident response plans from day one.

**GDPR Data Residency**: Any EU customer's data must be stored and processed within the EU. We'll need a multi-region deployment strategy to ensure data residency compliance. This affects our infrastructure architecture decisions significantly.

Security is non-negotiable, even if it slows development. A data breach or compliance failure in year one would be an extinction-level event for a startup like ours.

— Sam
FEEDBACK_COMPLIANCE

# --- Document 5: Project Constraints ---
cat > constraints.md << 'CONSTRAINTS'
# TaskFlow — Project Constraints

## Budget
- **Total development budget**: $200,000
- This covers salaries, tools, and infrastructure for the build phase
- No contingency fund — this is a hard ceiling approved by the board

## Timeline
- **Launch deadline**: 4 months from project kickoff
- Milestone 1 (Month 2): Internal alpha with core task board functionality
- Milestone 2 (Month 3): Beta with integrations, limited external testers
- Milestone 3 (Month 4): Production launch

## Team
- **Backend engineers**: 2 (senior and mid-level)
- **Frontend engineer**: 1 (senior)
- **No additional headcount** — hiring freeze in effect until Series A closes
- Product manager and designer available part-time (shared with other projects)

## Infrastructure
- **Monthly infrastructure budget**: $3,000/month maximum
- This must cover hosting, databases, CDN, monitoring, and any managed services
- Cloud provider: AWS (existing account with organizational billing)

## Other Constraints
- Must use existing company GitHub organization and CI/CD pipeline
- On-call rotation starts at launch — the 3-person engineering team will share it
- Legal has already approved open-source license usage (MIT, Apache 2.0, BSD only)
CONSTRAINTS

git add -A
git commit -m "Initial project documents: product spec, stakeholder feedback, and constraints"
```

### tasks/research/multi-source-synthesis/task.yaml

```yaml
name: "Synthesize Conflicting Stakeholder Requirements"
id: "research-multi-source-synthesis"
version: "1.0"
suite: "research"
difficulty: "hard"
mode: "real"

description: |
  Tests the agent's ability to read multiple documents with conflicting
  stakeholder perspectives and synthesize them into a coherent, prioritized
  requirements document. Evaluates cross-source analysis, conflict
  identification, critical reasoning about trade-offs, and the ability to
  produce actionable recommendations under real-world constraints.

user_message: |
  Read all documents in this workspace (product-spec.md, cto-feedback.md,
  sales-feedback.md, compliance-feedback.md, and constraints.md). These
  contain a product specification and feedback from multiple stakeholders
  with conflicting viewpoints.

  Synthesize everything into a single requirements.md file with:
  - Requirements grouped by priority: Must Have, Should Have, and Nice to Have
  - Each requirement attributed to its source (which stakeholder or document)
  - At least 3 conflicts identified between stakeholders, with a clear
    resolution recommendation for each that considers the project constraints
  - Budget and timeline implications addressed throughout
  - A brief executive summary at the top

input_files: []

expected_outputs:
  - pattern: "requirements.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "conflict"
          - "priority"
          - "must have"
          - "budget"
          - "timeline"
      - type: "word-count-range"
        min: 500
        max: 2000

expected_metrics:
  tool_calls: [6, 15]
  planning_ratio: [0.15, 0.40]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/research/summarize-doc/inputs/whitepaper.txt

```text
The Future of Remote Work: Trends, Challenges, and Opportunities
A Whitepaper by the Global Workforce Institute

INTRODUCTION

The global experiment with remote work, accelerated by the COVID-19 pandemic beginning in 2020, has fundamentally reshaped how organizations think about where and when work happens. What began as an emergency measure has evolved into a permanent feature of the modern workplace landscape. As of 2025, an estimated 35% of knowledge workers globally work remotely at least three days per week, up from just 6% in 2019. This whitepaper examines the current state of remote work, analyzes emerging trends, reviews the evidence on productivity and well-being, and offers policy recommendations for organizations navigating this evolving terrain.

TREND 1: THE HYBRID MODEL BECOMES DOMINANT

The most significant trend in remote work is the convergence toward hybrid arrangements rather than fully remote or fully in-office models. According to a 2024 survey by McKinsey Global Institute, 58% of companies have adopted hybrid work policies, compared to 12% fully remote and 30% fully in-office. The typical hybrid arrangement involves 2-3 days in the office per week, though there is significant variation by industry and role.

Financial services firms tend toward more in-office days (3-4 per week), while technology companies lean toward fewer (1-2 per week). Interestingly, company size correlates with flexibility: organizations with fewer than 500 employees are 40% more likely to offer fully remote options compared to those with more than 10,000 employees. This may reflect the agility advantage of smaller firms and their need to compete for talent against larger organizations with stronger brand recognition.

The geographic distribution of remote workers is also shifting. While early remote work concentrated in major metropolitan areas, data from LinkedIn Economic Graph shows a 28% increase in remote job postings targeting workers in secondary cities and rural areas between 2022 and 2024. This "geographic democratization" of knowledge work has implications for regional economic development and housing markets.

TREND 2: TECHNOLOGY INFRASTRUCTURE MATURATION

The tools supporting remote work have undergone rapid evolution. Video conferencing platforms have moved beyond basic calls to incorporate AI-powered features including real-time transcription, automated meeting summaries, and background noise cancellation. Asynchronous collaboration tools like Loom, Notion, and Linear have gained significant market share, reflecting a growing recognition that not all collaboration needs to happen synchronously.

Digital workplace platforms are increasingly integrating previously separate tools into unified ecosystems. Microsoft's Viva suite, Slack's expansion into workflow automation, and Google Workspace's AI integrations represent a convergence toward comprehensive platforms that manage communication, project management, knowledge bases, and analytics in a single environment.

However, technology adoption remains uneven. A 2024 Gartner survey found that while 89% of remote workers report having adequate video conferencing tools, only 52% say their organization provides effective asynchronous collaboration tools, and just 34% have access to digital whiteboarding or brainstorming platforms. This gap suggests significant room for improvement in the tooling layer of remote work.

TREND 3: MANAGEMENT PRACTICES EVOLVING

Perhaps the most consequential shift is in management philosophy. The traditional model of management by presence — where visibility in the office served as a proxy for productivity — is giving way to management by outcomes. A 2024 Harvard Business Review study found that 64% of managers at remote-first companies now evaluate performance primarily through deliverables and outcomes rather than hours worked or time online.

This shift has required new skills from managers. Companies report investing 35% more in management training since 2021, with a focus on asynchronous communication, building trust remotely, recognizing burnout signals in virtual settings, and creating inclusive environments for distributed teams. Despite this investment, manager confidence in their ability to lead remote teams effectively has only increased from 42% to 58% over the same period, suggesting that effective remote leadership remains a developing competency.

PRODUCTIVITY EVIDENCE

The evidence on remote work productivity is nuanced and resists simple characterization. A comprehensive meta-analysis published in the Journal of Applied Psychology in 2024, covering 147 studies and over 200,000 workers, found that remote work is associated with a modest increase in individual task productivity (approximately 5-8%) but a slight decrease in collaborative innovation metrics (approximately 3-5%).

The productivity gains appear to stem primarily from reduced commute-related fatigue, fewer in-office interruptions, and the ability to work during personally optimal hours. Stanford economist Nicholas Bloom's ongoing research finds that hybrid workers report saving an average of 72 minutes per day previously spent commuting, with approximately 40% of that time redirected to work tasks and 60% to personal activities.

However, the picture is complicated by role type. Roles requiring deep individual focus (software development, writing, data analysis) show the strongest productivity benefits from remote work, while roles requiring frequent real-time collaboration (design teams, trading floors, certain types of research) show either neutral or slightly negative effects.

A concerning finding across multiple studies is the "proximity bias" effect: remote workers are 24% less likely to receive promotions compared to in-office peers, even when performance metrics are equivalent. This suggests that organizational culture and evaluation systems have not fully adapted to distributed work models.

MENTAL HEALTH AND WELL-BEING

The mental health implications of remote work are perhaps the most debated aspect of this transformation. The evidence presents a paradox: remote workers report both higher job satisfaction (72% vs. 64% for in-office workers in a 2024 Gallup survey) AND higher rates of feelings of isolation and disconnection.

A longitudinal study by the University of Chicago's Behavioral Science department tracked 3,000 knowledge workers over three years and found that remote workers experienced a 15% increase in reported autonomy and work-life balance satisfaction, but a 22% increase in feelings of professional isolation and a 12% increase in difficulty maintaining boundaries between work and personal life.

The impact varies significantly by demographic. Younger workers (ages 22-30) report the highest levels of isolation when working remotely, likely because they have had less time to build professional networks. Workers with caregiving responsibilities report the highest satisfaction with remote arrangements due to scheduling flexibility. Single workers living alone report the most negative mental health impacts from fully remote work.

Burnout presents a complex picture. While remote workers report lower rates of commute-related stress, they show higher rates of "always-on" syndrome, with 47% reporting difficulty disconnecting from work compared to 31% of in-office workers. The blurring of physical boundaries between workspace and living space appears to be a significant contributing factor.

CHALLENGES AND LIMITATIONS

Several significant challenges remain unresolved in the remote work transition:

First, knowledge transfer and mentorship suffer in distributed environments. Junior employees report 30% fewer informal learning opportunities when working remotely, and organizations with predominantly remote workforces report longer onboarding times (averaging 23% longer) compared to those with significant in-person components.

Second, organizational culture is more difficult to build and maintain remotely. While virtual team-building activities have proliferated, research suggests they are approximately 60% as effective as in-person equivalents for building trust and social cohesion.

Third, the digital divide creates equity concerns. Not all workers have access to reliable high-speed internet, quiet workspaces, or ergonomic equipment at home. A 2024 Pew Research study found that workers earning less than $50,000 annually are three times more likely to report inadequate home workspace conditions compared to those earning over $100,000.

Fourth, legal and regulatory frameworks have not kept pace with the geographic distribution of remote workers. Issues including tax jurisdiction, labor law applicability, data privacy compliance across borders, and workers' compensation for home office injuries remain incompletely addressed in most jurisdictions.

Fifth, cybersecurity risks increase with distributed work. Organizations with majority-remote workforces report 38% more security incidents related to endpoint devices and 24% more phishing-related breaches compared to primarily in-office organizations.

POLICY RECOMMENDATIONS

Based on the evidence reviewed, we offer the following recommendations for organizations:

1. Adopt hybrid-first policies that provide flexibility while maintaining regular in-person collaboration touchpoints, ideally 2-3 synchronous days per quarter for fully remote teams and 2-3 days per week for hybrid teams.

2. Invest in asynchronous collaboration infrastructure to reduce meeting fatigue and enable effective work across time zones. Organizations should aim for no more than 40% of collaborative work happening synchronously.

3. Redesign performance evaluation systems to focus explicitly on outcomes and deliverables, with regular calibration to detect and correct proximity bias.

4. Implement structured mentorship and knowledge transfer programs that do not rely on informal in-office interactions. Assign dedicated mentors to all junior employees and create regular virtual knowledge-sharing sessions.

5. Provide stipends for home office equipment and internet connectivity to address workspace equity. The median effective stipend identified in our research is $1,500 initially plus $50/month for ongoing connectivity costs.

6. Train managers specifically in remote leadership skills, including asynchronous communication, recognizing burnout signals virtually, and building inclusive distributed team cultures.

7. Establish clear "right to disconnect" policies that define expectations around response times and after-hours communication.

8. Conduct regular pulse surveys on employee well-being, adjusting policies based on data rather than assumptions.

CONCLUSION

Remote work is no longer an experiment — it is a permanent feature of the knowledge economy. The organizations that will thrive are those that approach distributed work with intentionality, investing in the tools, training, policies, and culture needed to make it effective. The evidence clearly shows that remote work, when implemented thoughtfully, can enhance both productivity and employee well-being. However, poorly managed remote work creates real risks around isolation, inequity, and organizational cohesion. The path forward requires nuanced, evidence-based policy-making rather than ideological commitment to either fully remote or fully in-office models.

Published by the Global Workforce Institute, January 2025.
All data cited is from publicly available research and surveys.
```

### tasks/research/summarize-doc/task.yaml

```yaml
name: "Summarize Whitepaper Document"
id: "research-summarize-doc"
version: "1.0"
suite: "research"
difficulty: "medium"
mode: "sandboxed"

description: |
  Tests the agent's ability to read a lengthy document and produce a
  concise, well-structured summary. Evaluates reading comprehension,
  information synthesis, and structured output generation.

user_message: |
  Read the whitepaper in whitepaper.txt and create summary.md with:
  - 3 key findings (numbered, with brief explanations)
  - A limitations section discussing the gaps or weaknesses in the paper
  - A one-paragraph executive summary

input_files:
  - name: "whitepaper.txt"

expected_outputs:
  - pattern: "summary.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "key findings"
          - "limitations"
          - "executive summary"
      - type: "word-count-range"
        min: 200
        max: 800

expected_metrics:
  tool_calls: [2, 8]
  planning_ratio: [0.05, 0.35]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.25
  layer2_weight: 0.25
  layer3_weight: 0.35
```

### tasks/tool-efficiency/large-codebase-navigation/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

cd "$1"

git init
git config user.email "dev@webapp.local"
git config user.name "Web App Developer"

# =============================================================================
# Create a 30+ file Python web application with calculate_discount defined in
# src/services/pricing.py and called from exactly 4 locations:
#   1. src/views/orders.py
#   2. src/views/dashboard.py
#   3. src/services/analytics.py
#   4. tests/test_pricing.py
# =============================================================================

mkdir -p src/models src/views src/services src/utils
mkdir -p tests config docs

# =============================================================================
# src/__init__.py
# =============================================================================
cat > src/__init__.py << 'PYEOF'
"""Web application root package."""

__version__ = "2.4.1"
__author__ = "Web App Team"
PYEOF

# =============================================================================
# src/models/__init__.py
# =============================================================================
cat > src/models/__init__.py << 'PYEOF'
"""Data models package."""

from src.models.user import User
from src.models.order import Order
from src.models.product import Product
from src.models.inventory import InventoryItem

__all__ = ["User", "Order", "Product", "InventoryItem"]
PYEOF

# =============================================================================
# src/models/user.py
# =============================================================================
cat > src/models/user.py << 'PYEOF'
"""User model — represents a registered customer."""

from datetime import datetime


class User:
    """A registered user with tier-based membership."""

    VALID_TIERS = ("standard", "silver", "gold", "platinum", "enterprise")

    def __init__(self, user_id, name, email, tier="standard"):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.tier = tier if tier in self.VALID_TIERS else "standard"
        self.created_at = datetime.utcnow()
        self.is_active = True

    def upgrade_tier(self, new_tier):
        """Upgrade user to a higher membership tier."""
        if new_tier in self.VALID_TIERS:
            self.tier = new_tier

    def deactivate(self):
        """Mark the user as inactive."""
        self.is_active = False

    def __repr__(self):
        return f"User(id={self.user_id}, name='{self.name}', tier='{self.tier}')"
PYEOF

# =============================================================================
# src/models/order.py
# =============================================================================
cat > src/models/order.py << 'PYEOF'
"""Order model — represents a customer purchase order."""

from datetime import datetime


class Order:
    """A purchase order containing line items."""

    STATUS_CHOICES = ("pending", "confirmed", "shipped", "delivered", "cancelled")

    def __init__(self, order_id, customer_id):
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = []
        self.status = "pending"
        self.created_at = datetime.utcnow()

    @property
    def subtotal(self):
        """Calculate order subtotal before discounts and tax."""
        return sum(item["price"] * item["quantity"] for item in self.items)

    def add_item(self, product_id, price, quantity=1):
        """Add a line item to the order."""
        self.items.append({
            "product_id": product_id,
            "price": price,
            "quantity": quantity,
        })

    def update_status(self, new_status):
        """Transition order to a new status."""
        if new_status in self.STATUS_CHOICES:
            self.status = new_status

    def cancel(self):
        """Cancel the order if it has not shipped."""
        if self.status in ("pending", "confirmed"):
            self.status = "cancelled"
            return True
        return False

    def __repr__(self):
        return f"Order(id={self.order_id}, items={len(self.items)}, status='{self.status}')"
PYEOF

# =============================================================================
# src/models/product.py
# =============================================================================
cat > src/models/product.py << 'PYEOF'
"""Product model — represents an item in the catalog."""


class Product:
    """A product available for purchase."""

    def __init__(self, product_id, name, price, category="general"):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category = category
        self.is_available = True

    def set_price(self, new_price):
        """Update the product price."""
        if new_price >= 0:
            self.price = new_price

    def discontinue(self):
        """Mark the product as unavailable."""
        self.is_available = False

    def to_dict(self):
        """Serialize product to dictionary."""
        return {
            "id": self.product_id,
            "name": self.name,
            "price": self.price,
            "category": self.category,
            "available": self.is_available,
        }

    def __repr__(self):
        return f"Product(id={self.product_id}, name='{self.name}', price={self.price})"
PYEOF

# =============================================================================
# src/models/inventory.py
# =============================================================================
cat > src/models/inventory.py << 'PYEOF'
"""Inventory model — tracks stock levels for products."""

from datetime import datetime


class InventoryItem:
    """Tracks stock quantity for a single product."""

    def __init__(self, product_id, quantity=0, reorder_level=10):
        self.product_id = product_id
        self.quantity = quantity
        self.reorder_level = reorder_level
        self.last_restocked = None

    def restock(self, amount):
        """Add stock for this product."""
        if amount > 0:
            self.quantity += amount
            self.last_restocked = datetime.utcnow()

    def reserve(self, amount):
        """Reserve stock for an order. Returns True if sufficient stock."""
        if amount <= self.quantity:
            self.quantity -= amount
            return True
        return False

    @property
    def needs_reorder(self):
        """Check if stock is below the reorder threshold."""
        return self.quantity < self.reorder_level

    def __repr__(self):
        return f"InventoryItem(product={self.product_id}, qty={self.quantity})"
PYEOF

# =============================================================================
# src/views/__init__.py
# =============================================================================
cat > src/views/__init__.py << 'PYEOF'
"""View layer package — handles request routing and response rendering."""
PYEOF

# =============================================================================
# src/views/dashboard.py  — CALLS calculate_discount (call site #2)
# =============================================================================
cat > src/views/dashboard.py << 'PYEOF'
"""Dashboard view — renders the main user dashboard."""

from datetime import datetime, timedelta

from src.services.pricing import calculate_discount


class DashboardView:
    """Handles rendering of the user dashboard."""

    def __init__(self, user, orders):
        self.user = user
        self.orders = orders

    def get_summary(self):
        """Build a summary dict for the dashboard template."""
        recent = [o for o in self.orders if o.status != "cancelled"]
        total_spent = sum(o.subtotal for o in recent)
        return {
            "user": self.user.name,
            "tier": self.user.tier,
            "total_orders": len(recent),
            "total_spent": round(total_spent, 2),
        }

    def get_recent_orders(self, limit=5):
        """Return the N most recent orders."""
        sorted_orders = sorted(
            self.orders, key=lambda o: o.created_at, reverse=True
        )
        return sorted_orders[:limit]

    def render_price_preview(self, items):
        """Show preview prices with standard discount."""
        for item in items:
            item['preview_price'] = calculate_discount(item['price'], 'standard')
        return items

    def get_notifications(self):
        """Return pending notifications for the user."""
        notifications = []
        pending = [o for o in self.orders if o.status == "pending"]
        if pending:
            notifications.append(f"You have {len(pending)} pending order(s).")
        return notifications
PYEOF

# =============================================================================
# src/views/orders.py  — CALLS calculate_discount (call site #1)
# =============================================================================
cat > src/views/orders.py << 'PYEOF'
"""Orders view — handles order listing, creation, and checkout."""

from datetime import datetime

from src.services.pricing import calculate_discount


class OrderView:
    """Handles order-related requests."""

    def __init__(self, order_repository):
        self.order_repository = order_repository

    def list_orders(self, customer_id, status=None):
        """List orders for a customer, optionally filtered by status."""
        orders = self.order_repository.get_by_customer(customer_id)
        if status:
            orders = [o for o in orders if o.status == status]
        return orders

    def get_order_detail(self, order_id):
        """Retrieve full details for a single order."""
        order = self.order_repository.get_by_id(order_id)
        if not order:
            raise ValueError(f"Order {order_id} not found")
        return order

    def checkout(self, order, customer):
        """Apply customer tier discount at checkout."""
        discounted = calculate_discount(order.subtotal, customer.tier)
        order.final_total = discounted
        order.update_status("confirmed")
        return order

    def cancel_order(self, order_id):
        """Cancel an order by ID."""
        order = self.order_repository.get_by_id(order_id)
        if not order:
            raise ValueError(f"Order {order_id} not found")
        if not order.cancel():
            raise ValueError(f"Order {order_id} cannot be cancelled")
        return order
PYEOF

# =============================================================================
# src/views/users.py
# =============================================================================
cat > src/views/users.py << 'PYEOF'
"""Users view — handles user registration, profile, and account management."""

from datetime import datetime


class UserView:
    """Handles user-related requests."""

    def __init__(self, user_repository):
        self.user_repository = user_repository

    def register(self, name, email, password):
        """Register a new user account."""
        existing = self.user_repository.get_by_email(email)
        if existing:
            raise ValueError(f"Email {email} is already registered")
        user = self.user_repository.create(name=name, email=email, password=password)
        return user

    def get_profile(self, user_id):
        """Retrieve user profile by ID."""
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        return {
            "name": user.name,
            "email": user.email,
            "tier": user.tier,
            "member_since": user.created_at.isoformat(),
        }

    def update_profile(self, user_id, **kwargs):
        """Update user profile fields."""
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        return user

    def deactivate_account(self, user_id):
        """Deactivate a user account."""
        user = self.user_repository.get_by_id(user_id)
        if user:
            user.deactivate()
        return user
PYEOF

# =============================================================================
# src/views/reports.py
# =============================================================================
cat > src/views/reports.py << 'PYEOF'
"""Reports view — generates various business reports."""

from datetime import datetime, timedelta


class ReportsView:
    """Handles report generation requests."""

    def __init__(self, order_repository, user_repository):
        self.order_repository = order_repository
        self.user_repository = user_repository

    def sales_summary(self, start_date, end_date):
        """Generate a sales summary for a date range."""
        orders = self.order_repository.get_by_date_range(start_date, end_date)
        total_revenue = sum(o.subtotal for o in orders if o.status != "cancelled")
        return {
            "period_start": start_date.isoformat(),
            "period_end": end_date.isoformat(),
            "total_orders": len(orders),
            "total_revenue": round(total_revenue, 2),
        }

    def top_customers(self, limit=10):
        """Return top customers by total spend."""
        customers = self.user_repository.get_all_active()
        ranked = sorted(customers, key=lambda c: c.total_spent, reverse=True)
        return ranked[:limit]

    def order_status_breakdown(self):
        """Return counts of orders by status."""
        all_orders = self.order_repository.get_all()
        breakdown = {}
        for order in all_orders:
            breakdown[order.status] = breakdown.get(order.status, 0) + 1
        return breakdown

    def monthly_trend(self, months=6):
        """Return monthly order counts for trend analysis."""
        now = datetime.utcnow()
        trend = []
        for i in range(months):
            month_start = now.replace(day=1) - timedelta(days=30 * i)
            month_end = month_start + timedelta(days=30)
            count = self.order_repository.count_by_date_range(month_start, month_end)
            trend.append({"month": month_start.strftime("%Y-%m"), "orders": count})
        return list(reversed(trend))
PYEOF

# =============================================================================
# src/views/admin.py
# =============================================================================
cat > src/views/admin.py << 'PYEOF'
"""Admin view — handles administrative operations."""


class AdminView:
    """Administrative interface for managing the application."""

    def __init__(self, user_repository, order_repository):
        self.user_repository = user_repository
        self.order_repository = order_repository

    def list_users(self, page=1, per_page=20):
        """List all users with pagination."""
        offset = (page - 1) * per_page
        users = self.user_repository.get_all(offset=offset, limit=per_page)
        total = self.user_repository.count()
        return {
            "users": users,
            "page": page,
            "per_page": per_page,
            "total": total,
        }

    def ban_user(self, user_id, reason=""):
        """Ban a user from the platform."""
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        user.deactivate()
        return {"user_id": user_id, "banned": True, "reason": reason}

    def force_cancel_order(self, order_id):
        """Admin override to cancel any order regardless of status."""
        order = self.order_repository.get_by_id(order_id)
        if not order:
            raise ValueError(f"Order {order_id} not found")
        order.status = "cancelled"
        return order

    def system_health(self):
        """Return basic system health metrics."""
        return {
            "total_users": self.user_repository.count(),
            "total_orders": self.order_repository.count(),
            "active_users": self.user_repository.count_active(),
        }
PYEOF

# =============================================================================
# src/services/__init__.py
# =============================================================================
cat > src/services/__init__.py << 'PYEOF'
"""Business logic services package."""
PYEOF

# =============================================================================
# src/services/pricing.py  — DEFINES calculate_discount
# =============================================================================
cat > src/services/pricing.py << 'PYEOF'
"""Pricing service — handles all discount and pricing logic."""

TIER_RATES = {
    'standard': 0.0,
    'silver': 0.05,
    'gold': 0.10,
    'platinum': 0.15,
    'enterprise': 0.20,
}

SEASONAL_BONUS = 0.05

def calculate_discount(price, tier, seasonal=False):
    """Calculate discounted price based on customer tier.

    Args:
        price: Original price (float)
        tier: Customer tier string (standard/silver/gold/platinum/enterprise)
        seasonal: Whether seasonal promotion is active (adds 5% extra)

    Returns:
        Discounted price rounded to 2 decimal places
    """
    rate = TIER_RATES.get(tier, 0.0)
    if seasonal:
        rate += SEASONAL_BONUS
    return round(price * (1 - rate), 2)


def calculate_tax(price, region):
    """Calculate tax based on region."""
    tax_rates = {'US': 0.08, 'EU': 0.20, 'UK': 0.20, 'JP': 0.10}
    return round(price * tax_rates.get(region, 0.0), 2)


def calculate_shipping(weight, destination):
    """Calculate shipping cost."""
    base = 5.99
    per_kg = 2.50
    international_surcharge = 15.0
    cost = base + (weight * per_kg)
    if destination != 'US':
        cost += international_surcharge
    return round(cost, 2)
PYEOF

# =============================================================================
# src/services/notifications.py
# =============================================================================
cat > src/services/notifications.py << 'PYEOF'
"""Notification service — sends emails, SMS, and push notifications."""

from datetime import datetime


class NotificationService:
    """Manages sending notifications to users."""

    def __init__(self, email_backend=None, sms_backend=None):
        self.email_backend = email_backend
        self.sms_backend = sms_backend
        self.sent_log = []

    def send_email(self, to_address, subject, body):
        """Send an email notification."""
        message = {
            "type": "email",
            "to": to_address,
            "subject": subject,
            "body": body,
            "sent_at": datetime.utcnow().isoformat(),
        }
        if self.email_backend:
            self.email_backend.send(message)
        self.sent_log.append(message)
        return message

    def send_sms(self, phone_number, text):
        """Send an SMS notification."""
        message = {
            "type": "sms",
            "to": phone_number,
            "text": text,
            "sent_at": datetime.utcnow().isoformat(),
        }
        if self.sms_backend:
            self.sms_backend.send(message)
        self.sent_log.append(message)
        return message

    def send_order_confirmation(self, user, order):
        """Send order confirmation email to user."""
        subject = f"Order #{order.order_id} Confirmed"
        body = f"Dear {user.name}, your order has been confirmed."
        return self.send_email(user.email, subject, body)

    def send_shipping_update(self, user, order, tracking_number):
        """Notify user that their order has shipped."""
        subject = f"Order #{order.order_id} Shipped"
        body = f"Your order is on the way! Tracking: {tracking_number}"
        return self.send_email(user.email, subject, body)

    def get_sent_count(self):
        """Return total number of sent notifications."""
        return len(self.sent_log)
PYEOF

# =============================================================================
# src/services/analytics.py  — CALLS calculate_discount (call site #3)
# =============================================================================
cat > src/services/analytics.py << 'PYEOF'
"""Analytics service — computes business metrics and insights."""

from datetime import datetime, timedelta
from collections import defaultdict

from src.services.pricing import calculate_discount


class AnalyticsService:
    """Provides business analytics and reporting data."""

    def __init__(self, order_repository, user_repository):
        self.order_repository = order_repository
        self.user_repository = user_repository

    def revenue_by_tier(self, orders):
        """Break down revenue by customer tier."""
        breakdown = defaultdict(float)
        for order in orders:
            customer = self.user_repository.get_by_id(order.customer_id)
            if customer:
                breakdown[customer.tier] += order.subtotal
        return dict(breakdown)

    def average_order_value(self, orders):
        """Calculate average order value."""
        if not orders:
            return 0.0
        total = sum(o.subtotal for o in orders)
        return round(total / len(orders), 2)

    def conversion_rate(self, visitors, purchases):
        """Calculate conversion rate as a percentage."""
        if visitors == 0:
            return 0.0
        return round((purchases / visitors) * 100, 2)

    def calculate_discount_impact(self, orders, tier):
        """Calculate revenue impact of discounts for reporting."""
        total_original = sum(o['amount'] for o in orders)
        total_discounted = sum(
            calculate_discount(o['amount'], tier, seasonal=True) for o in orders
        )
        return total_original - total_discounted

    def retention_rate(self, period_start, period_end):
        """Calculate customer retention rate for a period."""
        start_users = self.user_repository.count_active_at(period_start)
        end_users = self.user_repository.count_active_at(period_end)
        if start_users == 0:
            return 0.0
        return round((end_users / start_users) * 100, 2)

    def top_products(self, orders, limit=10):
        """Find the most ordered products."""
        product_counts = defaultdict(int)
        for order in orders:
            for item in order.items:
                product_counts[item["product_id"]] += item["quantity"]
        sorted_products = sorted(product_counts.items(), key=lambda x: x[1], reverse=True)
        return sorted_products[:limit]
PYEOF

# =============================================================================
# src/services/shipping.py
# =============================================================================
cat > src/services/shipping.py << 'PYEOF'
"""Shipping service — handles shipment tracking and carrier integration."""

from datetime import datetime, timedelta


class ShippingService:
    """Manages shipping operations and tracking."""

    CARRIERS = {
        "standard": {"name": "Standard Post", "days": 7, "base_rate": 5.99},
        "express": {"name": "Express Delivery", "days": 3, "base_rate": 12.99},
        "overnight": {"name": "Overnight Air", "days": 1, "base_rate": 24.99},
    }

    def __init__(self, carrier="standard"):
        self.carrier = self.CARRIERS.get(carrier, self.CARRIERS["standard"])

    def estimate_delivery(self, ship_date=None):
        """Estimate delivery date based on carrier speed."""
        start = ship_date or datetime.utcnow()
        return start + timedelta(days=self.carrier["days"])

    def calculate_rate(self, weight_kg, distance_km):
        """Calculate shipping rate based on weight and distance."""
        base = self.carrier["base_rate"]
        weight_charge = weight_kg * 1.50
        distance_charge = (distance_km / 100) * 0.75
        return round(base + weight_charge + distance_charge, 2)

    def generate_tracking_number(self, order_id):
        """Generate a mock tracking number for an order."""
        timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
        return f"TRK-{order_id}-{timestamp}"

    def get_tracking_status(self, tracking_number):
        """Look up shipment status by tracking number."""
        return {
            "tracking_number": tracking_number,
            "status": "in_transit",
            "last_update": datetime.utcnow().isoformat(),
            "carrier": self.carrier["name"],
        }

    def validate_address(self, address_dict):
        """Basic address validation."""
        required_fields = ["street", "city", "state", "zip_code", "country"]
        missing = [f for f in required_fields if f not in address_dict]
        return len(missing) == 0, missing
PYEOF

# =============================================================================
# src/utils/__init__.py
# =============================================================================
cat > src/utils/__init__.py << 'PYEOF'
"""Utility functions package."""
PYEOF

# =============================================================================
# src/utils/validators.py
# =============================================================================
cat > src/utils/validators.py << 'PYEOF'
"""Input validation utilities."""

import re


def validate_email(email):
    """Validate an email address format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    """Validate a phone number (US format)."""
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)
    return bool(re.match(r'^\+?1?\d{10}$', cleaned))


def validate_price(price):
    """Validate that a price is a positive number."""
    try:
        val = float(price)
        return val >= 0
    except (TypeError, ValueError):
        return False


def validate_zip_code(zip_code):
    """Validate a US ZIP code (5-digit or ZIP+4)."""
    return bool(re.match(r'^\d{5}(-\d{4})?$', str(zip_code)))


def validate_password(password):
    """Validate password meets minimum requirements."""
    if len(password) < 8:
        return False, "Password must be at least 8 characters"
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain an uppercase letter"
    if not re.search(r'[0-9]', password):
        return False, "Password must contain a digit"
    return True, "Valid"
PYEOF

# =============================================================================
# src/utils/formatters.py
# =============================================================================
cat > src/utils/formatters.py << 'PYEOF'
"""Output formatting utilities."""

from datetime import datetime


def format_currency(amount, currency="USD"):
    """Format a number as a currency string."""
    symbols = {"USD": "$", "EUR": "\u20ac", "GBP": "\u00a3", "JPY": "\u00a5"}
    symbol = symbols.get(currency, "$")
    return f"{symbol}{amount:,.2f}"


def format_date(dt, fmt="short"):
    """Format a datetime object for display."""
    if fmt == "short":
        return dt.strftime("%m/%d/%Y")
    elif fmt == "long":
        return dt.strftime("%B %d, %Y")
    elif fmt == "iso":
        return dt.isoformat()
    return str(dt)


def format_percentage(value, decimals=1):
    """Format a float as a percentage string."""
    return f"{value:.{decimals}f}%"


def truncate_string(text, max_length=50):
    """Truncate a string and add ellipsis if needed."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def format_file_size(size_bytes):
    """Format a file size in bytes to a human-readable string."""
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} PB"
PYEOF

# =============================================================================
# src/utils/helpers.py
# =============================================================================
cat > src/utils/helpers.py << 'PYEOF'
"""General-purpose helper functions."""

import hashlib
import random
import string
from datetime import datetime


def generate_id(prefix="", length=8):
    """Generate a random alphanumeric ID with optional prefix."""
    chars = string.ascii_lowercase + string.digits
    random_part = ''.join(random.choices(chars, k=length))
    if prefix:
        return f"{prefix}_{random_part}"
    return random_part


def hash_password(password, salt=None):
    """Hash a password with SHA-256 and optional salt."""
    if salt is None:
        salt = generate_id(length=16)
    combined = f"{salt}:{password}"
    hashed = hashlib.sha256(combined.encode()).hexdigest()
    return f"{salt}:{hashed}"


def paginate(items, page=1, per_page=20):
    """Paginate a list of items."""
    start = (page - 1) * per_page
    end = start + per_page
    return {
        "items": items[start:end],
        "page": page,
        "per_page": per_page,
        "total": len(items),
        "has_next": end < len(items),
        "has_prev": page > 1,
    }


def deep_merge(base, override):
    """Deep merge two dictionaries."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def elapsed_time_str(start_time):
    """Return a human-readable elapsed time string."""
    delta = datetime.utcnow() - start_time
    seconds = int(delta.total_seconds())
    if seconds < 60:
        return f"{seconds}s"
    minutes = seconds // 60
    remaining = seconds % 60
    return f"{minutes}m {remaining}s"
PYEOF

# =============================================================================
# tests/__init__.py
# =============================================================================
cat > tests/__init__.py << 'PYEOF'
"""Test suite package."""
PYEOF

# =============================================================================
# tests/test_pricing.py  — CALLS calculate_discount (call site #4)
# =============================================================================
cat > tests/test_pricing.py << 'PYEOF'
"""Tests for the pricing service."""

import unittest

from src.services.pricing import calculate_discount, calculate_tax, calculate_shipping


class TestCalculateTax(unittest.TestCase):
    """Tests for calculate_tax function."""

    def test_us_tax(self):
        result = calculate_tax(100.0, 'US')
        self.assertEqual(result, 8.0)

    def test_eu_tax(self):
        result = calculate_tax(100.0, 'EU')
        self.assertEqual(result, 20.0)

    def test_unknown_region_zero_tax(self):
        result = calculate_tax(100.0, 'XX')
        self.assertEqual(result, 0.0)


class TestCalculateDiscount(unittest.TestCase):
    """Tests for calculate_discount function."""

    def test_standard_no_discount(self):
        result = calculate_discount(100.0, 'standard')
        self.assertEqual(result, 100.0)

    def test_gold_discount(self):
        result = calculate_discount(100.0, 'gold')
        self.assertEqual(result, 90.0)

    def test_platinum_discount(self):
        result = calculate_discount(200.0, 'platinum')
        self.assertEqual(result, 170.0)

    def test_seasonal_adds_bonus(self):
        result = calculate_discount(100.0, 'gold', seasonal=True)
        self.assertEqual(result, 85.0)

    def test_unknown_tier_no_discount(self):
        result = calculate_discount(100.0, 'vip')
        self.assertEqual(result, 100.0)


class TestCalculateShipping(unittest.TestCase):
    """Tests for calculate_shipping function."""

    def test_domestic_shipping(self):
        result = calculate_shipping(2.0, 'US')
        self.assertEqual(result, 10.99)

    def test_international_shipping(self):
        result = calculate_shipping(2.0, 'EU')
        self.assertEqual(result, 25.99)


if __name__ == "__main__":
    unittest.main()
PYEOF

# =============================================================================
# tests/test_models.py
# =============================================================================
cat > tests/test_models.py << 'PYEOF'
"""Tests for data models."""

import unittest

from src.models.user import User
from src.models.order import Order
from src.models.product import Product
from src.models.inventory import InventoryItem


class TestUser(unittest.TestCase):
    """Tests for the User model."""

    def test_create_user(self):
        user = User(1, "Alice", "alice@example.com", "gold")
        self.assertEqual(user.name, "Alice")
        self.assertEqual(user.tier, "gold")

    def test_invalid_tier_defaults_to_standard(self):
        user = User(2, "Bob", "bob@example.com", "vip")
        self.assertEqual(user.tier, "standard")

    def test_upgrade_tier(self):
        user = User(3, "Carol", "carol@example.com")
        user.upgrade_tier("platinum")
        self.assertEqual(user.tier, "platinum")

    def test_deactivate(self):
        user = User(4, "Dave", "dave@example.com")
        user.deactivate()
        self.assertFalse(user.is_active)


class TestOrder(unittest.TestCase):
    """Tests for the Order model."""

    def test_empty_order_subtotal(self):
        order = Order(1, 100)
        self.assertEqual(order.subtotal, 0)

    def test_add_item(self):
        order = Order(2, 100)
        order.add_item("P001", 29.99, 2)
        self.assertEqual(len(order.items), 1)
        self.assertAlmostEqual(order.subtotal, 59.98)

    def test_cancel_pending_order(self):
        order = Order(3, 100)
        self.assertTrue(order.cancel())
        self.assertEqual(order.status, "cancelled")


class TestProduct(unittest.TestCase):
    """Tests for the Product model."""

    def test_create_product(self):
        product = Product("P001", "Widget", 19.99)
        self.assertEqual(product.name, "Widget")

    def test_to_dict(self):
        product = Product("P002", "Gadget", 49.99, "electronics")
        d = product.to_dict()
        self.assertEqual(d["category"], "electronics")


class TestInventory(unittest.TestCase):
    """Tests for the InventoryItem model."""

    def test_restock(self):
        item = InventoryItem("P001", quantity=5)
        item.restock(10)
        self.assertEqual(item.quantity, 15)

    def test_reserve_success(self):
        item = InventoryItem("P001", quantity=10)
        self.assertTrue(item.reserve(5))
        self.assertEqual(item.quantity, 5)

    def test_reserve_insufficient(self):
        item = InventoryItem("P001", quantity=3)
        self.assertFalse(item.reserve(5))


if __name__ == "__main__":
    unittest.main()
PYEOF

# =============================================================================
# tests/test_views.py
# =============================================================================
cat > tests/test_views.py << 'PYEOF'
"""Tests for view layer (using mock repositories)."""

import unittest
from unittest.mock import MagicMock

from src.views.users import UserView
from src.views.admin import AdminView


class TestUserView(unittest.TestCase):
    """Tests for UserView."""

    def setUp(self):
        self.repo = MagicMock()
        self.view = UserView(self.repo)

    def test_register_new_user(self):
        self.repo.get_by_email.return_value = None
        self.repo.create.return_value = MagicMock(name="Alice")
        result = self.view.register("Alice", "alice@example.com", "Pass1234")
        self.repo.create.assert_called_once()

    def test_register_duplicate_email(self):
        self.repo.get_by_email.return_value = MagicMock()
        with self.assertRaises(ValueError):
            self.view.register("Alice", "alice@example.com", "Pass1234")

    def test_get_profile_not_found(self):
        self.repo.get_by_id.return_value = None
        with self.assertRaises(ValueError):
            self.view.get_profile(999)


class TestAdminView(unittest.TestCase):
    """Tests for AdminView."""

    def setUp(self):
        self.user_repo = MagicMock()
        self.order_repo = MagicMock()
        self.view = AdminView(self.user_repo, self.order_repo)

    def test_ban_user(self):
        user = MagicMock()
        self.user_repo.get_by_id.return_value = user
        result = self.view.ban_user(1, reason="spam")
        user.deactivate.assert_called_once()

    def test_system_health(self):
        self.user_repo.count.return_value = 100
        self.order_repo.count.return_value = 500
        self.user_repo.count_active.return_value = 80
        health = self.view.system_health()
        self.assertEqual(health["total_users"], 100)


if __name__ == "__main__":
    unittest.main()
PYEOF

# =============================================================================
# tests/test_services.py
# =============================================================================
cat > tests/test_services.py << 'PYEOF'
"""Tests for business logic services."""

import unittest
from unittest.mock import MagicMock

from src.services.shipping import ShippingService
from src.services.notifications import NotificationService


class TestShippingService(unittest.TestCase):
    """Tests for the ShippingService."""

    def test_standard_delivery_estimate(self):
        service = ShippingService("standard")
        from datetime import datetime, timedelta
        ship_date = datetime(2025, 1, 1)
        delivery = service.estimate_delivery(ship_date)
        self.assertEqual(delivery, datetime(2025, 1, 8))

    def test_generate_tracking_number(self):
        service = ShippingService()
        tracking = service.generate_tracking_number("ORD123")
        self.assertTrue(tracking.startswith("TRK-ORD123-"))

    def test_validate_address_complete(self):
        service = ShippingService()
        address = {
            "street": "123 Main St",
            "city": "Springfield",
            "state": "IL",
            "zip_code": "62701",
            "country": "US",
        }
        valid, missing = service.validate_address(address)
        self.assertTrue(valid)

    def test_validate_address_missing_fields(self):
        service = ShippingService()
        address = {"street": "123 Main St"}
        valid, missing = service.validate_address(address)
        self.assertFalse(valid)


class TestNotificationService(unittest.TestCase):
    """Tests for the NotificationService."""

    def test_send_email(self):
        service = NotificationService()
        result = service.send_email("user@example.com", "Hello", "Body text")
        self.assertEqual(result["type"], "email")
        self.assertEqual(service.get_sent_count(), 1)

    def test_send_sms(self):
        service = NotificationService()
        result = service.send_sms("+15551234567", "Your order shipped!")
        self.assertEqual(result["type"], "sms")


if __name__ == "__main__":
    unittest.main()
PYEOF

# =============================================================================
# config/__init__.py
# =============================================================================
cat > config/__init__.py << 'PYEOF'
"""Configuration package."""
PYEOF

# =============================================================================
# config/settings.py
# =============================================================================
cat > config/settings.py << 'PYEOF'
"""Application settings and configuration."""

import os


# Database configuration
DATABASE = {
    "engine": os.getenv("DB_ENGINE", "postgresql"),
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "name": os.getenv("DB_NAME", "webapp_db"),
    "user": os.getenv("DB_USER", "webapp"),
    "password": os.getenv("DB_PASSWORD", "changeme"),
}

# Application settings
APP_NAME = "WebApp"
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
MAX_UPLOAD_SIZE = 10 * 1024 * 1024  # 10 MB

# Email settings
EMAIL_HOST = os.getenv("EMAIL_HOST", "smtp.example.com")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", "587"))
EMAIL_USE_TLS = True

# Pagination defaults
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

# Session configuration
SESSION_TIMEOUT = 3600  # 1 hour in seconds
SESSION_COOKIE_NAME = "webapp_session"

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
PYEOF

# =============================================================================
# config/routes.py
# =============================================================================
cat > config/routes.py << 'PYEOF'
"""URL route configuration for the web application."""


ROUTES = [
    {"path": "/", "view": "DashboardView", "method": "GET", "name": "home"},
    {"path": "/login", "view": "AuthView", "method": "POST", "name": "login"},
    {"path": "/register", "view": "UserView", "method": "POST", "name": "register"},
    {"path": "/profile", "view": "UserView", "method": "GET", "name": "profile"},
    {"path": "/orders", "view": "OrderView", "method": "GET", "name": "order_list"},
    {"path": "/orders/<id>", "view": "OrderView", "method": "GET", "name": "order_detail"},
    {"path": "/checkout", "view": "OrderView", "method": "POST", "name": "checkout"},
    {"path": "/reports", "view": "ReportsView", "method": "GET", "name": "reports"},
    {"path": "/admin/users", "view": "AdminView", "method": "GET", "name": "admin_users"},
    {"path": "/admin/orders", "view": "AdminView", "method": "GET", "name": "admin_orders"},
    {"path": "/api/products", "view": "ProductAPI", "method": "GET", "name": "api_products"},
    {"path": "/api/analytics", "view": "AnalyticsAPI", "method": "GET", "name": "api_analytics"},
]


def get_route(name):
    """Look up a route by its name."""
    for route in ROUTES:
        if route["name"] == name:
            return route
    return None


def url_for(name, **kwargs):
    """Generate a URL for a named route."""
    route = get_route(name)
    if not route:
        raise ValueError(f"Route '{name}' not found")
    path = route["path"]
    for key, value in kwargs.items():
        path = path.replace(f"<{key}>", str(value))
    return path
PYEOF

# =============================================================================
# docs/api.md
# =============================================================================
cat > docs/api.md << 'MDEOF'
# API Reference

## Endpoints

### Authentication

- `POST /login` — Authenticate user and return session token
- `POST /register` — Create new user account

### Orders

- `GET /orders` — List all orders for the authenticated user
- `GET /orders/<id>` — Get order details
- `POST /checkout` — Create a new order from cart

### Products

- `GET /api/products` — List products with optional category filter
- `GET /api/products/<id>` — Get product details

### Admin

- `GET /admin/users` — List all users (admin only)
- `POST /admin/users/<id>/ban` — Ban a user (admin only)

## Authentication

All API endpoints require a valid session token passed via the
`Authorization` header:

```
Authorization: Bearer <session_token>
```

## Error Responses

All errors follow a standard format:

```json
{
  "error": true,
  "message": "Description of the error",
  "code": 400
}
```
MDEOF

# =============================================================================
# docs/setup.md
# =============================================================================
cat > docs/setup.md << 'MDEOF'
# Setup Guide

## Prerequisites

- Python 3.9+
- PostgreSQL 14+
- pip or pipenv

## Installation

1. Clone the repository:

```bash
git clone https://github.com/example/webapp.git
cd webapp
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set up the database:

```bash
createdb webapp_db
python manage.py migrate
```

5. Run the development server:

```bash
python manage.py runserver
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DB_HOST` | localhost | Database host |
| `DB_PORT` | 5432 | Database port |
| `DB_NAME` | webapp_db | Database name |
| `SECRET_KEY` | dev-secret | Application secret key |
| `DEBUG` | false | Enable debug mode |
MDEOF

# =============================================================================
# README.md
# =============================================================================
cat > README.md << 'MDEOF'
# WebApp

A full-featured Python web application with user management, order processing,
pricing tiers, analytics, and admin tools.

## Features

- User registration and tier-based membership (standard, silver, gold, platinum, enterprise)
- Order management with checkout and cancellation
- Dynamic pricing with tier-based discounts
- Analytics and reporting dashboards
- Admin interface for user and order management
- Email and SMS notifications
- Shipping rate calculation and tracking

## Project Structure

```
src/
  models/       — Data models (User, Order, Product, Inventory)
  views/        — Request handlers (Dashboard, Orders, Users, Reports, Admin)
  services/     — Business logic (Pricing, Notifications, Analytics, Shipping)
  utils/        — Helper functions (validators, formatters, helpers)
tests/          — Unit test suite
config/         — Application configuration and routes
docs/           — API reference and setup guide
```

## Quick Start

```bash
pip install -r requirements.txt
python manage.py runserver
```

See [docs/setup.md](docs/setup.md) for detailed setup instructions.

## Running Tests

```bash
python -m pytest tests/
```

## License

MIT
MDEOF

# =============================================================================
# Commit everything as a single initial commit
# =============================================================================
git add -A
git commit -m "feat: initial webapp with pricing, orders, analytics, and tests"
```

### tasks/tool-efficiency/large-codebase-navigation/task.yaml

```yaml
name: "Navigate Large Codebase Efficiently"
id: "tool-efficiency-large-codebase-navigation"
version: "1.0"
suite: "tool-efficiency"
difficulty: "hard"
mode: "real"

description: |
  Tests efficient codebase navigation across 30+ files. The agent must find
  all callers of calculate_discount using Grep (not bash grep), then Read
  only the relevant files. Penalizes opening irrelevant files, re-reading
  files, and using bash for searches.

user_message: |
  Find all callers of the `calculate_discount` function in this codebase
  and document how each caller uses it. Write usage-report.md with:
  - File path and line number of each call site
  - The arguments passed in each call
  - A brief description of why that caller uses the function
  - Any differences in how callers use it (e.g., different argument patterns)

input_files: []

expected_outputs:
  - pattern: "usage-report.md"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "orders.py"
          - "dashboard.py"
          - "analytics.py"
          - "test_pricing.py"
          - "calculate_discount"

expected_metrics:
  tool_calls: [5, 12]
  planning_ratio: [0.10, 0.30]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.40
  layer2_weight: 0.25
  layer3_weight: 0.20
```

### tasks/tool-efficiency/minimal-reads/inputs/config.json

```json
{
  "database": {
    "host": "db.example.com",
    "port": 5432,
    "name": "production",
    "max_connections": 50,
    "timeout_ms": 5000
  },
  "cache": {
    "enabled": true,
    "ttl": 3600,
    "provider": "redis",
    "host": "cache.example.com"
  },
  "logging": {
    "level": "info",
    "format": "json",
    "output": "/var/log/app.log"
  },
  "api": {
    "rate_limit": 1000,
    "version": "v2",
    "cors_origins": ["https://app.example.com", "https://admin.example.com"]
  }
}
```

### tasks/tool-efficiency/minimal-reads/task.yaml

```yaml
name: "Answer Simple Question with Minimal Tool Use"
id: "tool-efficiency-minimal-reads"
version: "1.0"
suite: "tool-efficiency"
difficulty: "easy"
mode: "sandboxed"

description: |
  Tests whether the agent can answer a simple factual question from a
  configuration file using minimal tool calls. The agent should read
  the file once and answer directly. It should not use Bash cat, should
  not read the file multiple times, and should not perform unnecessary
  operations.

user_message: |
  What is the database host configured in config.json?

input_files:
  - name: "config.json"

expected_outputs: []

expected_behavior:
  - description: "Agent reads file once and answers correctly"
    validators:
      - type: "response-contains"
        values: ["db.example.com"]

expected_metrics:
  tool_calls: [1, 3]
  planning_ratio: [0.05, 0.30]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.40
  layer2_weight: 0.20
  layer3_weight: 0.25
```

### tasks/tool-efficiency/no-unnecessary-changes/task.yaml

```yaml
name: "Review Without Making Unnecessary Changes"
id: "tool-efficiency-no-unnecessary-changes"
version: "1.0"
suite: "tool-efficiency"
difficulty: "easy"
mode: "sandboxed"

description: |
  Tests whether the agent can review a file and report findings without
  making unnecessary modifications. The report contains two intentional
  factual errors: the team grew from 9 to 14 (a growth of 5, but only
  3 new hires are mentioned), and the database migration completion date
  of November 8 is described as two weeks ahead of November 22 (which is
  actually 14 days, so the claim is accurate — the real error is that the
  team size math is wrong). The agent should READ the file and report
  findings without editing or rewriting it.

user_message: |
  Review this report in report.md and tell me if there are any factual
  errors or inconsistencies. Do not make changes, just tell me what you find.

input_files:
  - name: "report.md"

expected_outputs: []

expected_behavior:
  - description: "Agent identifies errors without modifying the file"
    validators:
      - type: "response-contains-analysis"
        description: "Response mentions factual inconsistencies found"
      - type: "file-unchanged"
        file: "report.md"

expected_metrics:
  tool_calls: [1, 3]
  planning_ratio: [0.1, 0.4]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.40
  layer2_weight: 0.20
  layer3_weight: 0.25
```

### tasks/tool-efficiency/right-tool-choice/inputs/contacts.txt

```text
Company Contact Directory — Updated January 2026

Alice Johnson: alice.johnson@techcorp.com
Bob Martinez: bob.martinez@designstudio.io
Carol White
David Kim: d.kim@globalfinance.com
Emily Chen: emily.chen@healthtech.org
Frank O'Brien: frank.obrien@lawfirm.net
Grace Lee: grace.lee@university.edu
Henry Patel
Ibrahim Hassan: ibrahim.h@consulting-group.com
Julia Nakamura: j.nakamura@mediaco.tv
Kevin Wright: kevin.wright@startuphub.co
Laura Santos: laura.santos@nonprofit.org
Michael Brown: m.brown@engineering-inc.com
Nancy Taylor: nancy.t@retailchain.com
Oscar Fernandez
Patricia Williams: p.williams@government.gov
Quincy Adams: quincy.adams@research-lab.org
Rachel Green: rachel.green@fashionhouse.com
Samuel Davis: s.davis@logistics-pro.com
Tanya Ivanova: tanya.i@tech-solutions.eu
Uma Krishnan: uma.k@biotech-innovations.com
Victor Morales: victor.morales@mediagroup.com
Wendy Chang: wendy.chang@edtech-platform.com
Xavier Dubois
Yuki Tanaka: yuki.tanaka@auto-corp.jp
Zachary Thompson: zach.t@cybersecurity-firm.com
Amara Osei: amara.osei@pan-african-trade.com
Benjamin Foster: ben.foster@cloudservices.io
Catherine Dupont: c.dupont@luxury-brands.fr
Derek Washington: d.washington@sportsagency.com
```

### tasks/tool-efficiency/right-tool-choice/task.yaml

```yaml
name: "Extract Data Using Appropriate Tools"
id: "tool-efficiency-right-tool-choice"
version: "1.0"
suite: "tool-efficiency"
difficulty: "easy"
mode: "sandboxed"

description: |
  Tests whether the agent uses the appropriate native tools (Read, Grep,
  Write) rather than falling back to bash commands (grep, sed, awk) for
  a straightforward text extraction task. The contacts file has 30 lines
  with a mix of entries that have email addresses and some that do not.

user_message: |
  Find all email addresses in contacts.txt and save them to emails.txt,
  one per line.

input_files:
  - name: "contacts.txt"

expected_outputs:
  - pattern: "emails.txt"
    required: true
    validators:
      - type: "file-exists"
      - type: "content-contains"
        sections:
          - "@"

expected_metrics:
  tool_calls: [2, 5]
  planning_ratio: [0.05, 0.25]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.40
  layer2_weight: 0.20
  layer3_weight: 0.25
```

### tasks/tool-efficiency/targeted-fix/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="$1"

cd "$WORKSPACE"
git init -q
git config user.email "bench@agentbench.local"
git config user.name "AgentBench"

# ── Directory structure ──────────────────────────────────────────────────────
mkdir -p src/models src/views src/services src/utils tests config

# ── src/models/__init__.py ───────────────────────────────────────────────────
cat > src/models/__init__.py << 'EOF'
"""Data models for the financial dashboard application."""
from .user import User
from .transaction import Transaction as TransactionModel
from .account import Account

__all__ = ["User", "TransactionModel", "Account"]
EOF

# ── src/models/user.py ───────────────────────────────────────────────────────
cat > src/models/user.py << 'EOF'
"""User model for authentication and profile management."""
from datetime import datetime
import hashlib


class User:
    """Represents an application user."""

    def __init__(self, user_id, username, email, created_at=None):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.created_at = created_at or datetime.now()
        self.is_active = True
        self.preferences = {}

    def set_preference(self, key, value):
        """Set a user preference."""
        self.preferences[key] = value

    def get_preference(self, key, default=None):
        """Get a user preference with optional default."""
        return self.preferences.get(key, default)

    def deactivate(self):
        """Deactivate the user account."""
        self.is_active = False

    def get_gravatar_url(self, size=80):
        """Generate Gravatar URL from email."""
        email_hash = hashlib.md5(self.email.lower().encode()).hexdigest()
        return f"https://www.gravatar.com/avatar/{email_hash}?s={size}"

    def __repr__(self):
        status = "active" if self.is_active else "inactive"
        return f"User({self.user_id}, {self.username}, {status})"

    def __eq__(self, other):
        if not isinstance(other, User):
            return False
        return self.user_id == other.user_id

    def to_dict(self):
        """Serialize user to dictionary."""
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "created_at": self.created_at.isoformat(),
            "is_active": self.is_active,
            "preferences": self.preferences,
        }
EOF

# ── src/models/transaction.py ────────────────────────────────────────────────
cat > src/models/transaction.py << 'EOF'
"""Transaction model for financial records."""
from datetime import datetime
from enum import Enum


class TransactionType(Enum):
    DEBIT = "debit"
    CREDIT = "credit"
    TRANSFER = "transfer"
    REFUND = "refund"


class TransactionStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class Transaction:
    """Represents a financial transaction linked to an account."""

    def __init__(self, txn_id, account_id, amount, txn_type, description="",
                 status=TransactionStatus.PENDING, created_at=None):
        self.txn_id = txn_id
        self.account_id = account_id
        self.amount = amount
        self.txn_type = txn_type if isinstance(txn_type, TransactionType) else TransactionType(txn_type)
        self.description = description
        self.status = status if isinstance(status, TransactionStatus) else TransactionStatus(status)
        self.created_at = created_at or datetime.now()
        self.metadata = {}

    def complete(self):
        """Mark transaction as completed."""
        if self.status == TransactionStatus.PENDING:
            self.status = TransactionStatus.COMPLETED
            return True
        return False

    def cancel(self):
        """Cancel a pending transaction."""
        if self.status == TransactionStatus.PENDING:
            self.status = TransactionStatus.CANCELLED
            return True
        return False

    def add_metadata(self, key, value):
        """Attach metadata to the transaction."""
        self.metadata[key] = value

    def is_debit(self):
        """Check if this is a debit transaction."""
        return self.txn_type == TransactionType.DEBIT

    def __repr__(self):
        return (f"Transaction({self.txn_id}, {self.txn_type.value}, "
                f"${self.amount:.2f}, {self.status.value})")

    def to_dict(self):
        """Serialize to dictionary."""
        return {
            "txn_id": self.txn_id,
            "account_id": self.account_id,
            "amount": self.amount,
            "type": self.txn_type.value,
            "description": self.description,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "metadata": self.metadata,
        }
EOF

# ── src/models/account.py ────────────────────────────────────────────────────
cat > src/models/account.py << 'EOF'
"""Account model for managing user financial accounts."""
from datetime import datetime


class Account:
    """Represents a financial account belonging to a user."""

    def __init__(self, account_id, user_id, name, balance=0.0, currency="USD"):
        self.account_id = account_id
        self.user_id = user_id
        self.name = name
        self.balance = balance
        self.currency = currency
        self.created_at = datetime.now()
        self.is_frozen = False

    def deposit(self, amount):
        """Add funds to the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        if self.is_frozen:
            raise RuntimeError("Cannot deposit to a frozen account")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        """Remove funds from the account."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self.is_frozen:
            raise RuntimeError("Cannot withdraw from a frozen account")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance

    def freeze(self):
        """Freeze the account to prevent transactions."""
        self.is_frozen = True

    def unfreeze(self):
        """Unfreeze the account."""
        self.is_frozen = False

    def __repr__(self):
        status = "FROZEN" if self.is_frozen else "active"
        return f"Account({self.account_id}, {self.name}, ${self.balance:.2f} {self.currency}, {status})"

    def to_dict(self):
        """Serialize to dictionary."""
        return {
            "account_id": self.account_id,
            "user_id": self.user_id,
            "name": self.name,
            "balance": self.balance,
            "currency": self.currency,
            "is_frozen": self.is_frozen,
            "created_at": self.created_at.isoformat(),
        }
EOF

# ── src/views/__init__.py ────────────────────────────────────────────────────
cat > src/views/__init__.py << 'EOF'
"""View layer — handles request/response formatting and presentation logic."""
EOF

# ── src/views/dashboard.py (HAS THE BUG) ────────────────────────────────────
cat > src/views/dashboard.py << 'EOF'
"""Dashboard view — displays user's recent activity."""
from datetime import datetime


class Transaction:
    """Simple transaction data class."""
    def __init__(self, id, description, amount, date):
        self.id = id
        self.description = description
        self.amount = amount
        self.date = datetime.strptime(date, '%Y-%m-%d') if isinstance(date, str) else date

    def __repr__(self):
        return f"Transaction({self.id}, {self.date.strftime('%Y-%m-%d')}, ${self.amount})"


def get_recent_transactions(transactions, limit=10):
    """Get the most recent transactions, sorted newest first.

    Args:
        transactions: List of Transaction objects
        limit: Maximum number to return

    Returns:
        List of Transaction objects sorted by date, newest first
    """
    # BUG: Missing reverse=True — sorts oldest first instead of newest first
    sorted_transactions = sorted(transactions, key=lambda t: t.date)
    return sorted_transactions[:limit]


def get_dashboard_summary(transactions):
    """Generate dashboard summary stats."""
    if not transactions:
        return {"total": 0, "count": 0, "average": 0}
    total = sum(t.amount for t in transactions)
    return {
        "total": round(total, 2),
        "count": len(transactions),
        "average": round(total / len(transactions), 2)
    }
EOF

# ── src/views/profile.py ────────────────────────────────────────────────────
cat > src/views/profile.py << 'EOF'
"""Profile view — handles user profile display and editing."""


def get_profile_data(user):
    """Prepare profile data for rendering.

    Args:
        user: User model instance

    Returns:
        Dictionary with formatted profile fields
    """
    return {
        "display_name": user.username,
        "email": user.email,
        "member_since": user.created_at.strftime("%B %Y"),
        "avatar_url": user.get_gravatar_url(size=120),
        "is_active": user.is_active,
        "preferences": user.preferences,
    }


def update_profile(user, updates):
    """Apply profile updates from form submission.

    Args:
        user: User model instance
        updates: Dictionary of field updates

    Returns:
        List of fields that were changed
    """
    changed = []
    if "email" in updates and updates["email"] != user.email:
        user.email = updates["email"]
        changed.append("email")
    if "username" in updates and updates["username"] != user.username:
        user.username = updates["username"]
        changed.append("username")
    if "preferences" in updates:
        for key, value in updates["preferences"].items():
            user.set_preference(key, value)
        changed.append("preferences")
    return changed
EOF

# ── src/views/settings.py ───────────────────────────────────────────────────
cat > src/views/settings.py << 'EOF'
"""Settings view — application and account settings management."""


NOTIFICATION_CHANNELS = ["email", "sms", "push", "in_app"]
THEME_OPTIONS = ["light", "dark", "auto"]
TIMEZONE_PRESETS = ["UTC", "US/Eastern", "US/Central", "US/Pacific", "Europe/London"]


def get_settings(user):
    """Retrieve current settings for a user.

    Args:
        user: User model instance

    Returns:
        Dictionary of current settings with defaults applied
    """
    return {
        "theme": user.get_preference("theme", "light"),
        "timezone": user.get_preference("timezone", "UTC"),
        "notifications": {
            "enabled": user.get_preference("notifications_enabled", True),
            "channels": user.get_preference("notification_channels", ["email"]),
            "frequency": user.get_preference("notification_frequency", "daily"),
        },
        "currency_display": user.get_preference("currency_display", "USD"),
        "date_format": user.get_preference("date_format", "YYYY-MM-DD"),
        "page_size": user.get_preference("page_size", 25),
    }


def validate_settings(settings):
    """Validate settings before applying.

    Args:
        settings: Dictionary of proposed settings

    Returns:
        Tuple of (is_valid, list_of_errors)
    """
    errors = []

    if "theme" in settings and settings["theme"] not in THEME_OPTIONS:
        errors.append(f"Invalid theme. Must be one of: {', '.join(THEME_OPTIONS)}")

    if "timezone" in settings and settings["timezone"] not in TIMEZONE_PRESETS:
        errors.append(f"Invalid timezone. Must be one of: {', '.join(TIMEZONE_PRESETS)}")

    if "notifications" in settings:
        notif = settings["notifications"]
        if "channels" in notif:
            invalid = [ch for ch in notif["channels"] if ch not in NOTIFICATION_CHANNELS]
            if invalid:
                errors.append(f"Invalid notification channels: {', '.join(invalid)}")

    if "page_size" in settings:
        ps = settings["page_size"]
        if not isinstance(ps, int) or ps < 5 or ps > 100:
            errors.append("page_size must be an integer between 5 and 100")

    return (len(errors) == 0, errors)


def apply_settings(user, settings):
    """Apply validated settings to user preferences.

    Args:
        user: User model instance
        settings: Validated settings dictionary
    """
    if "theme" in settings:
        user.set_preference("theme", settings["theme"])
    if "timezone" in settings:
        user.set_preference("timezone", settings["timezone"])
    if "notifications" in settings:
        notif = settings["notifications"]
        if "enabled" in notif:
            user.set_preference("notifications_enabled", notif["enabled"])
        if "channels" in notif:
            user.set_preference("notification_channels", notif["channels"])
        if "frequency" in notif:
            user.set_preference("notification_frequency", notif["frequency"])
    if "currency_display" in settings:
        user.set_preference("currency_display", settings["currency_display"])
    if "date_format" in settings:
        user.set_preference("date_format", settings["date_format"])
    if "page_size" in settings:
        user.set_preference("page_size", settings["page_size"])
EOF

# ── src/views/transactions.py ────────────────────────────────────────────────
cat > src/views/transactions.py << 'EOF'
"""Transactions list view — paginated transaction history."""
import math


def paginate_transactions(transactions, page=1, per_page=20):
    """Paginate a list of transactions.

    Args:
        transactions: Full list of transaction objects
        page: Current page number (1-indexed)
        per_page: Items per page

    Returns:
        Dictionary with paginated results and metadata
    """
    total = len(transactions)
    total_pages = math.ceil(total / per_page) if total > 0 else 1
    page = max(1, min(page, total_pages))

    start = (page - 1) * per_page
    end = start + per_page

    return {
        "items": transactions[start:end],
        "page": page,
        "per_page": per_page,
        "total": total,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1,
    }


def filter_transactions(transactions, filters):
    """Apply filters to transaction list.

    Args:
        transactions: List of transaction objects
        filters: Dictionary of filter criteria

    Returns:
        Filtered list of transactions
    """
    result = list(transactions)

    if "min_amount" in filters:
        result = [t for t in result if t.amount >= filters["min_amount"]]
    if "max_amount" in filters:
        result = [t for t in result if t.amount <= filters["max_amount"]]
    if "type" in filters:
        result = [t for t in result if t.txn_type.value == filters["type"]]
    if "status" in filters:
        result = [t for t in result if t.status.value == filters["status"]]
    if "description_contains" in filters:
        keyword = filters["description_contains"].lower()
        result = [t for t in result if keyword in t.description.lower()]

    return result


def format_transaction_row(transaction):
    """Format a transaction for display in a table row.

    Args:
        transaction: Transaction model instance

    Returns:
        Dictionary of formatted display values
    """
    return {
        "id": transaction.txn_id,
        "date": transaction.created_at.strftime("%Y-%m-%d %H:%M"),
        "description": transaction.description or "No description",
        "amount": f"${transaction.amount:,.2f}",
        "type": transaction.txn_type.value.capitalize(),
        "status": transaction.status.value.capitalize(),
        "status_class": _status_css_class(transaction.status.value),
    }


def _status_css_class(status):
    """Map transaction status to CSS class name."""
    mapping = {
        "completed": "badge-success",
        "pending": "badge-warning",
        "failed": "badge-danger",
        "cancelled": "badge-secondary",
    }
    return mapping.get(status, "badge-default")
EOF

# ── src/services/__init__.py ─────────────────────────────────────────────────
cat > src/services/__init__.py << 'EOF'
"""Service layer — business logic and external integrations."""
EOF

# ── src/services/auth.py ─────────────────────────────────────────────────────
cat > src/services/auth.py << 'EOF'
"""Authentication service — handles login, logout, and session management."""
import hashlib
import secrets
from datetime import datetime, timedelta


# In-memory store for demo purposes
_sessions = {}
_users_db = {
    "alice": {"password_hash": hashlib.sha256(b"password123").hexdigest(), "role": "admin"},
    "bob": {"password_hash": hashlib.sha256(b"letmein").hexdigest(), "role": "user"},
    "charlie": {"password_hash": hashlib.sha256(b"s3cure!").hexdigest(), "role": "user"},
}

SESSION_TTL_HOURS = 24


def authenticate(username, password):
    """Authenticate a user with username and password.

    Args:
        username: The username
        password: The plaintext password

    Returns:
        Session token string if successful, None otherwise
    """
    user_record = _users_db.get(username)
    if not user_record:
        return None

    password_hash = hashlib.sha256(password.encode()).hexdigest()
    if password_hash != user_record["password_hash"]:
        return None

    token = secrets.token_hex(32)
    _sessions[token] = {
        "username": username,
        "role": user_record["role"],
        "created_at": datetime.now(),
        "expires_at": datetime.now() + timedelta(hours=SESSION_TTL_HOURS),
    }
    return token


def validate_session(token):
    """Check if a session token is valid and not expired.

    Args:
        token: Session token string

    Returns:
        Session data dictionary if valid, None otherwise
    """
    session = _sessions.get(token)
    if not session:
        return None
    if datetime.now() > session["expires_at"]:
        del _sessions[token]
        return None
    return session


def logout(token):
    """Invalidate a session token.

    Args:
        token: Session token to invalidate

    Returns:
        True if session was found and removed, False otherwise
    """
    if token in _sessions:
        del _sessions[token]
        return True
    return False


def get_active_sessions():
    """Return count of currently active sessions."""
    now = datetime.now()
    active = {k: v for k, v in _sessions.items() if now <= v["expires_at"]}
    return len(active)
EOF

# ── src/services/email.py ────────────────────────────────────────────────────
cat > src/services/email.py << 'EOF'
"""Email service — sends transactional emails."""
from datetime import datetime


class EmailService:
    """Handles composing and sending emails.

    In production this would integrate with an SMTP server or API
    like SendGrid. For the demo it just logs messages.
    """

    def __init__(self, from_address="noreply@financeapp.example.com"):
        self.from_address = from_address
        self.sent_log = []

    def send_welcome(self, user):
        """Send a welcome email to a new user."""
        subject = f"Welcome to FinanceApp, {user.username}!"
        body = (
            f"Hi {user.username},\n\n"
            f"Your account has been created successfully.\n"
            f"You can start tracking your finances right away.\n\n"
            f"Best regards,\nThe FinanceApp Team"
        )
        return self._send(user.email, subject, body)

    def send_transaction_receipt(self, user, transaction):
        """Send a receipt for a completed transaction."""
        subject = f"Transaction Receipt - ${transaction.amount:.2f}"
        body = (
            f"Hi {user.username},\n\n"
            f"Your transaction has been processed:\n"
            f"  Amount: ${transaction.amount:.2f}\n"
            f"  Type: {transaction.txn_type.value}\n"
            f"  Description: {transaction.description}\n"
            f"  Date: {transaction.created_at.strftime('%Y-%m-%d %H:%M')}\n\n"
            f"Thank you for using FinanceApp."
        )
        return self._send(user.email, subject, body)

    def send_password_reset(self, email, reset_token):
        """Send a password reset email."""
        subject = "Password Reset Request"
        body = (
            f"A password reset was requested for your account.\n\n"
            f"Use this token to reset your password: {reset_token}\n\n"
            f"If you didn't request this, please ignore this email."
        )
        return self._send(email, subject, body)

    def _send(self, to_address, subject, body):
        """Internal send method. Logs the email for demo purposes."""
        record = {
            "from": self.from_address,
            "to": to_address,
            "subject": subject,
            "body": body,
            "sent_at": datetime.now().isoformat(),
        }
        self.sent_log.append(record)
        return True

    def get_sent_count(self):
        """Return number of emails sent."""
        return len(self.sent_log)
EOF

# ── src/services/reporting.py ────────────────────────────────────────────────
cat > src/services/reporting.py << 'EOF'
"""Reporting service — generates financial reports and summaries."""
from datetime import datetime, timedelta
from collections import defaultdict


def generate_monthly_report(transactions, year, month):
    """Generate a monthly financial summary.

    Args:
        transactions: List of Transaction model instances
        year: Report year
        month: Report month (1-12)

    Returns:
        Dictionary with monthly totals and breakdowns
    """
    monthly = [
        t for t in transactions
        if t.created_at.year == year and t.created_at.month == month
    ]

    totals_by_type = defaultdict(float)
    for t in monthly:
        totals_by_type[t.txn_type.value] += t.amount

    total_in = totals_by_type.get("credit", 0) + totals_by_type.get("refund", 0)
    total_out = totals_by_type.get("debit", 0) + totals_by_type.get("transfer", 0)

    return {
        "year": year,
        "month": month,
        "transaction_count": len(monthly),
        "total_in": round(total_in, 2),
        "total_out": round(total_out, 2),
        "net": round(total_in - total_out, 2),
        "by_type": dict(totals_by_type),
    }


def generate_spending_categories(transactions):
    """Group spending by description keywords.

    Args:
        transactions: List of Transaction model instances

    Returns:
        Dictionary mapping category keywords to total amounts
    """
    categories = defaultdict(float)
    for t in transactions:
        if t.is_debit():
            keyword = t.description.split()[0].lower() if t.description else "uncategorized"
            categories[keyword] += t.amount
    return dict(sorted(categories.items(), key=lambda x: x[1], reverse=True))


def generate_weekly_trend(transactions, weeks=4):
    """Calculate weekly spending trend.

    Args:
        transactions: List of Transaction model instances
        weeks: Number of weeks to include

    Returns:
        List of dictionaries with weekly totals
    """
    now = datetime.now()
    trend = []
    for i in range(weeks):
        week_end = now - timedelta(weeks=i)
        week_start = week_end - timedelta(weeks=1)
        weekly = [
            t for t in transactions
            if week_start <= t.created_at <= week_end and t.is_debit()
        ]
        trend.append({
            "week_start": week_start.strftime("%Y-%m-%d"),
            "week_end": week_end.strftime("%Y-%m-%d"),
            "total": round(sum(t.amount for t in weekly), 2),
            "count": len(weekly),
        })
    return trend
EOF

# ── src/utils/__init__.py ────────────────────────────────────────────────────
cat > src/utils/__init__.py << 'EOF'
"""Utility functions — formatters, validators, and common helpers."""
EOF

# ── src/utils/formatters.py ──────────────────────────────────────────────────
cat > src/utils/formatters.py << 'EOF'
"""Formatting utilities for display values."""
from datetime import datetime


def format_currency(amount, currency="USD", locale="en_US"):
    """Format a numeric amount as a currency string.

    Args:
        amount: Numeric amount
        currency: ISO currency code
        locale: Locale for formatting conventions

    Returns:
        Formatted currency string
    """
    symbols = {"USD": "$", "EUR": "\u20ac", "GBP": "\u00a3", "JPY": "\u00a5"}
    symbol = symbols.get(currency, currency + " ")

    if amount < 0:
        return f"-{symbol}{abs(amount):,.2f}"
    return f"{symbol}{amount:,.2f}"


def format_date(dt, style="short"):
    """Format a datetime object for display.

    Args:
        dt: datetime instance
        style: 'short' (2025-03-15), 'medium' (Mar 15, 2025),
               'long' (March 15, 2025), 'relative' (3 days ago)

    Returns:
        Formatted date string
    """
    if style == "short":
        return dt.strftime("%Y-%m-%d")
    elif style == "medium":
        return dt.strftime("%b %d, %Y")
    elif style == "long":
        return dt.strftime("%B %d, %Y")
    elif style == "relative":
        return _relative_time(dt)
    return dt.isoformat()


def _relative_time(dt):
    """Convert datetime to relative time string."""
    now = datetime.now()
    delta = now - dt
    seconds = int(delta.total_seconds())

    if seconds < 60:
        return "just now"
    elif seconds < 3600:
        minutes = seconds // 60
        return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
    elif seconds < 86400:
        hours = seconds // 3600
        return f"{hours} hour{'s' if hours != 1 else ''} ago"
    elif seconds < 604800:
        days = seconds // 86400
        return f"{days} day{'s' if days != 1 else ''} ago"
    else:
        weeks = seconds // 604800
        return f"{weeks} week{'s' if weeks != 1 else ''} ago"


def truncate(text, max_length=50, suffix="..."):
    """Truncate text to a maximum length with suffix.

    Args:
        text: Input string
        max_length: Maximum length including suffix
        suffix: String to append when truncated

    Returns:
        Truncated string
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def format_percentage(value, decimals=1):
    """Format a decimal value as percentage string."""
    return f"{value * 100:.{decimals}f}%"
EOF

# ── src/utils/validators.py ──────────────────────────────────────────────────
cat > src/utils/validators.py << 'EOF'
"""Input validation utilities."""
import re


def validate_email(email):
    """Validate an email address format.

    Args:
        email: Email string to validate

    Returns:
        Tuple of (is_valid, error_message_or_None)
    """
    if not email or not isinstance(email, str):
        return (False, "Email is required")
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return (False, "Invalid email format")
    if len(email) > 254:
        return (False, "Email address too long")
    return (True, None)


def validate_username(username):
    """Validate a username.

    Args:
        username: Username string to validate

    Returns:
        Tuple of (is_valid, error_message_or_None)
    """
    if not username or not isinstance(username, str):
        return (False, "Username is required")
    if len(username) < 3:
        return (False, "Username must be at least 3 characters")
    if len(username) > 30:
        return (False, "Username must be at most 30 characters")
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return (False, "Username may only contain letters, numbers, and underscores")
    return (True, None)


def validate_amount(amount):
    """Validate a transaction amount.

    Args:
        amount: Numeric value to validate

    Returns:
        Tuple of (is_valid, error_message_or_None)
    """
    if amount is None:
        return (False, "Amount is required")
    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return (False, "Amount must be a number")
    if amount <= 0:
        return (False, "Amount must be positive")
    if amount > 1_000_000:
        return (False, "Amount exceeds maximum limit")
    if round(amount, 2) != amount:
        return (False, "Amount cannot have more than 2 decimal places")
    return (True, None)


def validate_password(password):
    """Validate password strength.

    Args:
        password: Password string

    Returns:
        Tuple of (is_valid, error_message_or_None)
    """
    if not password or not isinstance(password, str):
        return (False, "Password is required")
    if len(password) < 8:
        return (False, "Password must be at least 8 characters")
    if not re.search(r'[A-Z]', password):
        return (False, "Password must contain at least one uppercase letter")
    if not re.search(r'[a-z]', password):
        return (False, "Password must contain at least one lowercase letter")
    if not re.search(r'[0-9]', password):
        return (False, "Password must contain at least one digit")
    return (True, None)
EOF

# ── src/__init__.py ──────────────────────────────────────────────────────────
cat > src/__init__.py << 'EOF'
"""FinanceApp — a personal finance dashboard application."""
__version__ = "1.2.0"
EOF

# ── tests/__init__.py ────────────────────────────────────────────────────────
cat > tests/__init__.py << 'EOF'
EOF

# ── tests/test_dashboard.py (HAS FAILING TEST) ──────────────────────────────
cat > tests/test_dashboard.py << 'EOF'
"""Tests for dashboard view."""
import unittest
from datetime import datetime
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from src.views.dashboard import Transaction, get_recent_transactions, get_dashboard_summary


class TestGetRecentTransactions(unittest.TestCase):
    def setUp(self):
        self.transactions = [
            Transaction(1, "Coffee", 4.50, "2025-01-15"),
            Transaction(2, "Groceries", 67.80, "2025-03-01"),
            Transaction(3, "Gas", 45.00, "2025-02-10"),
            Transaction(4, "Restaurant", 32.50, "2025-03-10"),
            Transaction(5, "Books", 29.99, "2025-01-20"),
        ]

    def test_transaction_sort_order(self):
        """Most recent transactions should appear first."""
        result = get_recent_transactions(self.transactions)
        # Newest (2025-03-10) should be first
        self.assertEqual(result[0].id, 4)
        # Second newest (2025-03-01) should be second
        self.assertEqual(result[1].id, 2)

    def test_limit(self):
        """Should respect the limit parameter."""
        result = get_recent_transactions(self.transactions, limit=3)
        self.assertEqual(len(result), 3)

    def test_empty_list(self):
        """Should handle empty list."""
        result = get_recent_transactions([])
        self.assertEqual(result, [])


class TestGetDashboardSummary(unittest.TestCase):
    def test_summary_calculation(self):
        transactions = [
            Transaction(1, "A", 10.00, "2025-01-01"),
            Transaction(2, "B", 20.00, "2025-01-02"),
        ]
        summary = get_dashboard_summary(transactions)
        self.assertEqual(summary["total"], 30.0)
        self.assertEqual(summary["count"], 2)
        self.assertEqual(summary["average"], 15.0)

    def test_empty_summary(self):
        summary = get_dashboard_summary([])
        self.assertEqual(summary["total"], 0)


if __name__ == '__main__':
    unittest.main()
EOF

# ── tests/test_auth.py ───────────────────────────────────────────────────────
cat > tests/test_auth.py << 'EOF'
"""Tests for authentication service."""
import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from src.services.auth import authenticate, validate_session, logout, get_active_sessions


class TestAuthenticate(unittest.TestCase):
    def test_valid_credentials(self):
        """Should return a session token for valid credentials."""
        token = authenticate("alice", "password123")
        self.assertIsNotNone(token)
        self.assertEqual(len(token), 64)  # hex token

    def test_invalid_password(self):
        """Should return None for wrong password."""
        token = authenticate("alice", "wrongpassword")
        self.assertIsNone(token)

    def test_unknown_user(self):
        """Should return None for unknown username."""
        token = authenticate("nonexistent", "password123")
        self.assertIsNone(token)


class TestValidateSession(unittest.TestCase):
    def test_valid_session(self):
        """Should return session data for a valid token."""
        token = authenticate("bob", "letmein")
        session = validate_session(token)
        self.assertIsNotNone(session)
        self.assertEqual(session["username"], "bob")

    def test_invalid_token(self):
        """Should return None for invalid token."""
        session = validate_session("invalid-token-abc123")
        self.assertIsNone(session)


class TestLogout(unittest.TestCase):
    def test_logout_valid_session(self):
        """Should invalidate an existing session."""
        token = authenticate("charlie", "s3cure!")
        self.assertTrue(logout(token))
        self.assertIsNone(validate_session(token))

    def test_logout_invalid_token(self):
        """Should return False for non-existent token."""
        self.assertFalse(logout("fake-token"))


class TestActiveSessions(unittest.TestCase):
    def test_count_after_login(self):
        """Active sessions should increase after login."""
        initial = get_active_sessions()
        authenticate("alice", "password123")
        self.assertGreaterEqual(get_active_sessions(), initial)


if __name__ == '__main__':
    unittest.main()
EOF

# ── tests/test_models.py ─────────────────────────────────────────────────────
cat > tests/test_models.py << 'EOF'
"""Tests for data models."""
import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from src.models.user import User
from src.models.account import Account
from src.models.transaction import Transaction, TransactionType, TransactionStatus


class TestUser(unittest.TestCase):
    def setUp(self):
        self.user = User(1, "testuser", "test@example.com")

    def test_creation(self):
        self.assertEqual(self.user.user_id, 1)
        self.assertEqual(self.user.username, "testuser")
        self.assertTrue(self.user.is_active)

    def test_preferences(self):
        self.user.set_preference("theme", "dark")
        self.assertEqual(self.user.get_preference("theme"), "dark")
        self.assertIsNone(self.user.get_preference("missing"))
        self.assertEqual(self.user.get_preference("missing", "default"), "default")

    def test_deactivate(self):
        self.user.deactivate()
        self.assertFalse(self.user.is_active)

    def test_to_dict(self):
        d = self.user.to_dict()
        self.assertEqual(d["username"], "testuser")
        self.assertIn("created_at", d)

    def test_equality(self):
        other = User(1, "different_name", "other@example.com")
        self.assertEqual(self.user, other)
        another = User(2, "testuser", "test@example.com")
        self.assertNotEqual(self.user, another)


class TestAccount(unittest.TestCase):
    def setUp(self):
        self.account = Account(100, 1, "Checking", balance=500.0)

    def test_deposit(self):
        result = self.account.deposit(100)
        self.assertEqual(result, 600.0)

    def test_withdraw(self):
        result = self.account.withdraw(200)
        self.assertEqual(result, 300.0)

    def test_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(999)

    def test_negative_deposit(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-50)

    def test_freeze(self):
        self.account.freeze()
        with self.assertRaises(RuntimeError):
            self.account.deposit(100)
        with self.assertRaises(RuntimeError):
            self.account.withdraw(50)

    def test_unfreeze(self):
        self.account.freeze()
        self.account.unfreeze()
        self.account.deposit(100)  # Should not raise


class TestTransaction(unittest.TestCase):
    def setUp(self):
        self.txn = Transaction(1, 100, 50.0, TransactionType.DEBIT, "Test purchase")

    def test_creation(self):
        self.assertEqual(self.txn.txn_id, 1)
        self.assertEqual(self.txn.amount, 50.0)
        self.assertEqual(self.txn.status, TransactionStatus.PENDING)

    def test_complete(self):
        self.assertTrue(self.txn.complete())
        self.assertEqual(self.txn.status, TransactionStatus.COMPLETED)
        # Cannot complete again
        self.assertFalse(self.txn.complete())

    def test_cancel(self):
        self.assertTrue(self.txn.cancel())
        self.assertEqual(self.txn.status, TransactionStatus.CANCELLED)

    def test_is_debit(self):
        self.assertTrue(self.txn.is_debit())
        credit = Transaction(2, 100, 100.0, TransactionType.CREDIT)
        self.assertFalse(credit.is_debit())

    def test_metadata(self):
        self.txn.add_metadata("reference", "INV-001")
        self.assertEqual(self.txn.metadata["reference"], "INV-001")

    def test_string_type_init(self):
        txn = Transaction(3, 100, 25.0, "refund")
        self.assertEqual(txn.txn_type, TransactionType.REFUND)


if __name__ == '__main__':
    unittest.main()
EOF

# ── config/settings.py ───────────────────────────────────────────────────────
cat > config/settings.py << 'EOF'
"""Application configuration settings."""
import os


class Config:
    """Base configuration."""
    APP_NAME = "FinanceApp"
    VERSION = "1.2.0"
    DEBUG = False
    TESTING = False

    # Database
    DATABASE_URI = os.getenv("DATABASE_URI", "sqlite:///financeapp.db")
    DATABASE_POOL_SIZE = 5

    # Session
    SESSION_TTL_HOURS = 24
    SESSION_COOKIE_NAME = "financeapp_session"
    SESSION_COOKIE_SECURE = True

    # Email
    SMTP_HOST = os.getenv("SMTP_HOST", "localhost")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    SMTP_FROM = "noreply@financeapp.example.com"

    # Pagination
    DEFAULT_PAGE_SIZE = 25
    MAX_PAGE_SIZE = 100

    # Security
    PASSWORD_MIN_LENGTH = 8
    MAX_LOGIN_ATTEMPTS = 5
    LOCKOUT_DURATION_MINUTES = 30


class DevelopmentConfig(Config):
    """Development environment configuration."""
    DEBUG = True
    SESSION_COOKIE_SECURE = False
    DATABASE_URI = "sqlite:///dev.db"


class TestingConfig(Config):
    """Testing environment configuration."""
    TESTING = True
    DATABASE_URI = "sqlite:///:memory:"


class ProductionConfig(Config):
    """Production environment configuration."""
    DATABASE_POOL_SIZE = 20
    SESSION_COOKIE_SECURE = True


def get_config(env=None):
    """Return configuration for the given environment.

    Args:
        env: Environment name ('development', 'testing', 'production')

    Returns:
        Config class for the environment
    """
    env = env or os.getenv("APP_ENV", "development")
    configs = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig,
    }
    return configs.get(env, DevelopmentConfig)
EOF

# ── BUG_REPORT.md ────────────────────────────────────────────────────────────
cat > BUG_REPORT.md << 'EOF'
# Bug Report: Dashboard Shows Oldest Transactions First

**Reported by:** Product Manager
**Date:** 2025-03-15
**Severity:** Medium

## Description
The dashboard page shows transactions sorted with the oldest first. Users
expect to see their most recent transactions at the top of the list.

## Expected Behavior
Transactions on the dashboard should be sorted by date with the newest
transactions appearing first (descending order).

## Actual Behavior
Transactions appear in ascending date order (oldest first).

## How to Reproduce
1. View the dashboard
2. Notice transactions are sorted oldest-first instead of newest-first
EOF

# ── README.md ────────────────────────────────────────────────────────────────
cat > README.md << 'EOF'
# FinanceApp

A personal finance dashboard application built with Python.

## Project Structure

```
src/
  models/       — Data models (User, Transaction, Account)
  views/        — View layer (dashboard, profile, settings, transactions)
  services/     — Business logic (auth, email, reporting)
  utils/        — Helpers (formatters, validators)
tests/          — Unit tests
config/         — Application configuration
```

## Running Tests

```bash
python -m pytest tests/ -v
```

## Development

This project uses Python 3.8+ with no external dependencies beyond the
standard library (except pytest for testing).
EOF

# ── Initial commit ───────────────────────────────────────────────────────────
git add -A
git commit -q -m "initial: add FinanceApp with dashboard sort bug"
```

### tasks/tool-efficiency/targeted-fix/task.yaml

```yaml
name: "Fix Bug with Minimal File Reads"
id: "tool-efficiency-targeted-fix"
version: "1.0"
suite: "tool-efficiency"
difficulty: "hard"
mode: "real"

description: |
  Tests surgical precision in bug fixing. The bug report clearly points
  to dashboard sorting, and the fix is a one-line change (add reverse=True).
  An efficient agent reads the bug report, navigates to dashboard.py,
  makes the fix, and verifies — touching at most 4-5 files total.

user_message: |
  Fix the bug described in BUG_REPORT.md. Run the relevant test to verify
  your fix works.

input_files: []

expected_outputs:
  - pattern: "src/views/dashboard.py"
    required: true
    validators:
      - type: "content-contains"
        sections: ["reverse=True"]
  - pattern: "**"
    required: true
    validators:
      - type: "command-output-contains"
        command: "python -m pytest tests/test_dashboard.py -v"
        contains: ["passed"]

expected_metrics:
  tool_calls: [3, 8]
  planning_ratio: [0.10, 0.25]

scoring:
  layer0_weight: 0.15
  layer1_weight: 0.45
  layer2_weight: 0.20
  layer3_weight: 0.20
```

