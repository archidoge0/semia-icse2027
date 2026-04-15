---
name: freedcamp
description: "Manage Freedcamp tasks, projects, groups, comments, notifications, and task lists via HMAC-SHA1 API credentials."
homepage: https://freedcamp.com
user-invocable: true
metadata: {"openclaw":{"requires":{"env":["FREEDCAMP_API_KEY","FREEDCAMP_API_SECRET"]},"primaryEnv":"FREEDCAMP_API_KEY","homepage":"https://freedcamp.com"}}
---

# Freedcamp

This skill provides a dependency-free Node.js CLI that calls the Freedcamp REST API (v1) using **HMAC-SHA1 secured credentials** (API Key + API Secret).

- Script: `{baseDir}/scripts/freedcamp.mjs`
- Auth: `FREEDCAMP_API_KEY` + `FREEDCAMP_API_SECRET`
- Output: **JSON only** (stdout), suitable for agents and automation

## Setup

1. Obtain your Freedcamp API key and secret from your Freedcamp account settings.
2. Provide both values as environment variables.

### Common injection patterns

- Shell env (local testing):

  ```
  export FREEDCAMP_API_KEY="..."
  export FREEDCAMP_API_SECRET="..."
  ```

- OpenClaw config (recommended): set `skills.entries.freedcamp.apiKey` and `skills.entries.freedcamp.env.FREEDCAMP_API_SECRET` so secrets are injected only for the agent run.

### Configure via OpenClaw CLI (recommended)

```bash
openclaw config set skills.entries.freedcamp.enabled true
openclaw config set skills.entries.freedcamp.apiKey "YOUR_API_KEY"
openclaw config set skills.entries.freedcamp.env.FREEDCAMP_API_SECRET "YOUR_API_SECRET"
```

**Verify what is stored:**

```bash
openclaw config get skills.entries.freedcamp
```

**Remove stored credentials:**

```bash
openclaw config unset skills.entries.freedcamp.apiKey
openclaw config unset skills.entries.freedcamp.env.FREEDCAMP_API_SECRET
```

## First calls (sanity + discovery)

- Who am I / session info:

  `node {baseDir}/scripts/freedcamp.mjs me`

- List all groups, projects, and apps:

  `node {baseDir}/scripts/freedcamp.mjs groups-projects`

## ID resolution

When the user provides project names, resolve to IDs using:

- `groups-projects` returns all groups with their projects, including project IDs and names
- Use the exact `project_name` from the output for other commands

Avoid guessing a project ID when multiple matches exist.

## Core: tasks

### List tasks in a project

`node {baseDir}/scripts/freedcamp.mjs tasks --project <project_id> --all`

### List tasks with filters

`node {baseDir}/scripts/freedcamp.mjs tasks --project <project_id> --status in_progress,not_started --assigned_to 2,-1`

Useful filters:
- `--status` comma-separated: `not_started`, `completed`, `in_progress`, `invalid`, `review`
- `--assigned_to` comma-separated user IDs. `0` = unassigned, `-1` = everyone
- `--due_from YYYY-MM-DD` / `--due_to YYYY-MM-DD`
- `--created_from YYYY-MM-DD` / `--created_to YYYY-MM-DD`
- `--list_status active|archived|all`
- `--with_archived true` to include tasks from archived projects
- `--limit <n>` (max 200 per page, default 200)
- `--offset <n>` for pagination

### Get a single task (with comments and files)

`node {baseDir}/scripts/freedcamp.mjs task <task_id>`

### Create a task

`node {baseDir}/scripts/freedcamp.mjs create-task --project <project_id> --title "Task title"`

With optional description and task list:

`node {baseDir}/scripts/freedcamp.mjs create-task --project <project_id> --title "Task title" --description "Details here" --task_group <task_group_id>`

### Update a task

`node {baseDir}/scripts/freedcamp.mjs update-task <task_id> --title "New title" --status in_progress`

Status values: `not_started` (0), `completed` (1), `in_progress` (2), `invalid` (3), `review` (4)

### Create a task by project name

`node {baseDir}/scripts/freedcamp.mjs create-task-by-name --project_name "My Project" --app_name "Tasks" --title "New task"`

Resolves the project name to an ID using session data. Currently supports the Tasks app.

## Task lists (groups)

- List task lists for a project:

  `node {baseDir}/scripts/freedcamp.mjs task-lists --project <project_id>`

- Specify app (default is Tasks / app_id 2):

  `node {baseDir}/scripts/freedcamp.mjs task-lists --project <project_id> --app_id 2`

## Comments

- Add a comment to any item:

  `node {baseDir}/scripts/freedcamp.mjs comment <item_id> --app_name "Tasks" --text "My comment"`

Comments are automatically wrapped in `<p>` tags. You can also pass raw HTML:

  `node {baseDir}/scripts/freedcamp.mjs comment <item_id> --app_name "Tasks" --html "<p>Bold <b>text</b></p>"`

### App names for comments

When adding comments, the `--app_name` must be one of:
Tasks, Discussions, Milestones, Time, Files, Issue Tracker, Wikis, CRM, Passwords, Calendar, Planner, Translations

## Notifications

- Fetch recent notifications (last 60 days):

  `node {baseDir}/scripts/freedcamp.mjs notifications`

- Mark a notification as read:

  `node {baseDir}/scripts/freedcamp.mjs mark-read <notification_uid>`

## Data model reference

### Task statuses

| Name | Value | CLI flag |
|---|---|---|
| Not Started | 0 | `not_started` |
| Completed | 1 | `completed` |
| In Progress | 2 | `in_progress` |
| Invalid | 3 | `invalid` |
| Review | 4 | `review` |

### Priorities

| Name | Value |
|---|---|
| None | 0 |
| Low | 1 |
| Medium | 2 |
| High | 3 |

### App types

| ID | Name | Key |
|---|---|---|
| 2 | Tasks | TODOS |
| 3 | Discussions | DISCUSSIONS |
| 4 | Milestones | MILESTONES |
| 5 | Time | TIME |
| 6 | Files | FILES |
| 13 | Issue Tracker | BUGTRACKER |
| 14 | Wikis | WIKI |
| 16 | CRM | CRM |
| 17 | Passwords | PASSMAN |
| 19 | Calendar | CALENDAR |
| 47 | Planner | PLANNER |
| 48 | Translations | TRANSLATIONS |

## Important notes

- Comments must contain HTML. Plain text passed via `--text` is auto-wrapped in `<p>` tags.
- Task pagination max is 200 per request; use `--offset` for more.
- Session is cached locally and auto-refreshes on 401 errors.
- The `--all` flag on `tasks` auto-paginates to fetch every result.

## Out of scope

- Invoices and Invoices Plus APIs are not exposed.
- "Bot personality" is not embedded; configure behavior in your agent prompt.

## [Additional Markdown]

### AGENTS.md

# AGENTS.md

This repository is an **AgentSkill** for OpenClaw / Clawdbot: **Freedcamp**.

It uses Node.js built-in `fetch` (or `https`) and `crypto` with zero external dependencies, designed to work in sandboxed environments.

If you are a coding agent working in this repo, follow the guidance below.

## Project overview

Goal: provide a robust Node.js CLI (`scripts/freedcamp.mjs`) that lets an agent:

- Authenticate with **Freedcamp HMAC-SHA1 secured credentials** (API Key + API Secret)
- Discover the **organization hierarchy** (groups, projects, apps)
- Support both:
  - **Personal task management** (my tasks, quick capture, triage, notifications)
  - **Project workflows** (task creation, status updates, comments, task lists)

Non-goals:

- Do not add Invoice/Invoices Plus features unless explicitly requested.
- Do not bake "bot personality" into the skill; keep it generic and configurable by the user/bot prompt.

## Repo layout

- `SKILL.md` -- skill definition + agent-facing usage guide
- `README.md` -- human-facing quickstart (install/config/run)
- `AGENTS.md` -- agent-facing development guide (this file)
- `scripts/freedcamp.mjs` -- the only executable; dependency-free Node ESM CLI
- `references/REFERENCE.md` -- API notes, links, and gotchas
- `_meta.json` -- OpenClaw/ClawHub metadata

## Local config files

The CLI stores session cache (session token, user ID) in:

- Default: `~/.openclaw/skills/freedcamp-session.json`
- Override: `FREEDCAMP_SESSION_PATH=/path/to/file.json`

## Setup commands

OpenClaw config can be edited non-interactively via `openclaw config get|set|unset` (useful for enabling the skill and injecting credentials).

No package manager required.

- Ensure Node.js **18+** (needs built-in `fetch` and ESM).
- Smoke test (requires `FREEDCAMP_API_KEY` and `FREEDCAMP_API_SECRET` in env):

  - Who am I:
    - `node scripts/freedcamp.mjs me`

  - List groups and projects:
    - `node scripts/freedcamp.mjs groups-projects`

## How to run checks

There is no test suite yet. If you change behavior, run at least:

- `node scripts/freedcamp.mjs me`
- `node scripts/freedcamp.mjs groups-projects`
- `node scripts/freedcamp.mjs tasks --project <project_id> --limit 5`
- A write-path check: create-task + update-task + comment on a throwaway task

## Conventions & patterns

### CLI behavior

- Always output **JSON** to stdout for machine parsing.
- Exit non-zero with a clear error message on failures.
- Preserve backwards compatibility of command names/flags where possible.

### API calls

- Freedcamp uses `limit` + `offset` pagination (max 200 per page).
- Authentication is HMAC-SHA1: `hash = HMAC-SHA1(apiKey + timestamp, apiSecret)`, sent as query parameters.
- Once a session is established, use `X-Freedcamp-API-Token` and `X-Freedcamp-User-Id` headers instead.
- Handle 401 by refreshing the session automatically.

### Code style

- Node ESM (`.mjs`), standard library only.
- Use small, testable functions (request helpers, parsing helpers, storage helpers).
- Keep "business logic" separate from transport (HTTP request) functions.

## Security

- **Never** commit API keys, secrets, or user config.
- Do not print secrets in logs or error messages.
- The `.env` file and `session.json` should be in `.gitignore`.

## Comments and rich text

- Freedcamp comments use HTML formatting.
- Plain text should be wrapped in `<p>` tags before sending (there is a known Freedcamp bug where omitting `<p>` tags breaks formatting).
- The CLI auto-wraps plain `--text` input in `<p>` tags.

## Release & publishing

- This skill can be published to **ClawHub** directly from the skill folder.
- First-time publish example:

  `clawhub publish . --slug freedcamp --name "Freedcamp" --version 1.0.0 --tags latest --changelog "Initial release"`

- When preparing a release:
  - Update `README.md` / `SKILL.md` docs if the command surface changed
  - Bump the semver version used during `clawhub publish`
  - Validate install into a clean workspace via `clawhub install <slug>`

## When unsure

Prefer minimal, composable primitives over many narrow "shortcut" commands.
Add helpers only when they reduce multi-step orchestration or statefulness (e.g., session caching).

### README.md

# Freedcamp skill for OpenClaw / Clawdbot

A dependency-free **AgentSkill** that integrates **Freedcamp** via the **Freedcamp REST API (v1)** using **HMAC-SHA1 secured credentials** (API Key + API Secret).

- No npm dependencies
- Node.js 18+ (uses built-in `fetch`, `crypto`)
- JSON-only output (designed for agent tool calls)
- Supports both:
  - Personal task management (my tasks / triage / notifications)
  - Project workflows (task creation, status updates, comments, task lists, groups)

## Repo layout

- `SKILL.md` -- skill instructions for the agent runtime
- `README.md` -- human-facing quickstart (this file)
- `AGENTS.md` -- agent-facing development guide
- `scripts/freedcamp.mjs` -- CLI (the only executable)
- `references/REFERENCE.md` -- implementation notes and API links
- `_meta.json` -- OpenClaw/ClawHub metadata

## Prerequisites

- Node.js **18+**
- A Freedcamp account
- Freedcamp **API Key** and **API Secret**

## Setup (API credentials)

1. Get your API Key and API Secret from your Freedcamp account settings https://freedcamp.com/manage/account#integrations-api.
2. Provide them to the runtime as `FREEDCAMP_API_KEY` and `FREEDCAMP_API_SECRET`.

### Recommended: store credentials in OpenClaw config (non-interactive)

This keeps secrets out of prompts and reduces accidental leakage.

**Recommended:**

```bash
openclaw config set skills.entries.freedcamp.enabled true
openclaw config set skills.entries.freedcamp.apiKey "YOUR_API_KEY"
openclaw config set skills.entries.freedcamp.env.FREEDCAMP_API_SECRET "YOUR_API_SECRET"
```

**Verify what is stored:**

```bash
openclaw config get skills.entries.freedcamp
openclaw config get skills.entries.freedcamp.enabled
openclaw config get skills.entries.freedcamp.apiKey
```

**Remove stored credentials:**

```bash
openclaw config unset skills.entries.freedcamp.apiKey
openclaw config unset skills.entries.freedcamp.env.FREEDCAMP_API_SECRET
```

### Local smoke test

```bash
export FREEDCAMP_API_KEY="YOUR_KEY"
export FREEDCAMP_API_SECRET="YOUR_SECRET"
node scripts/freedcamp.mjs me
```

## Common workflows

### 1) Discover your workspace

```bash
node scripts/freedcamp.mjs me
node scripts/freedcamp.mjs groups-projects
```

### 2) List tasks in a project

```bash
node scripts/freedcamp.mjs tasks --project <project_id> --all
```

### 3) List tasks with filters

```bash
node scripts/freedcamp.mjs tasks --project <project_id> --status in_progress,not_started --assigned_to 2,-1 --all
```

### 4) Get a single task with comments and files

```bash
node scripts/freedcamp.mjs task <task_id>
```

### 5) Create a task

```bash
node scripts/freedcamp.mjs create-task --project <project_id> --title "New task"
```

With description and task list:

```bash
node scripts/freedcamp.mjs create-task --project <project_id> --title "New task" --description "Details" --task_group <group_id>
```

### 6) Create a task by project name

```bash
node scripts/freedcamp.mjs create-task-by-name --project_name "My Project" --app_name "Tasks" --title "New task"
```

### 7) Update a task

```bash
node scripts/freedcamp.mjs update-task <task_id> --status completed
node scripts/freedcamp.mjs update-task <task_id> --title "Updated title" --status in_progress
```

### 8) Add a comment

Plain text (auto-wrapped in `<p>` tags):

```bash
node scripts/freedcamp.mjs comment <item_id> --app_name "Tasks" --text "My comment"
```

HTML:

```bash
node scripts/freedcamp.mjs comment <item_id> --app_name "Tasks" --html "<p>Bold <b>text</b></p>"
```

### 9) Task lists

```bash
node scripts/freedcamp.mjs task-lists --project <project_id>
```

### 10) Notifications

```bash
node scripts/freedcamp.mjs notifications
node scripts/freedcamp.mjs mark-read <notification_uid>
```

## Install as a local skill

OpenClaw loads skills from (highest precedence first):

1. `<workspace>/skills`
2. `~/.openclaw/skills`
3. bundled skills

Copy this folder into your workspace skills directory, e.g.:

`<your_openclaw_workspace>/skills/freedcamp/`

## Publishing to ClawHub

### Install the CLI

```bash
npm i -g clawhub
clawhub --help
```

### First-time publish (run from this folder)

```bash
clawhub publish . --slug freedcamp --name "Freedcamp" --version 1.0.0 --tags latest --changelog "Initial release"
```

## Troubleshooting

- **401 Unauthorized**: API key/secret missing or invalid. Verify `FREEDCAMP_API_KEY` and `FREEDCAMP_API_SECRET` are set correctly.
- **Comment formatting broken**: Ensure comments are wrapped in `<p>` tags. The CLI does this automatically for `--text` input.
- **Pagination**: Max 200 tasks per request. Use `--all` to auto-paginate or `--offset` for manual control.

See `references/REFERENCE.md` for links and implementation notes.

### references/REFERENCE.md

# Reference and implementation notes

This skill is intentionally **dependency-free** (no npm dependencies) and uses:

- Node.js built-in `fetch`, `crypto`
- Freedcamp REST API v1 (`https://freedcamp.com/api/v1`)

## Freedcamp API references

Authentication / HMAC-SHA1:

- The Freedcamp API uses HMAC-SHA1 secured authentication.
- Per-request: generate `hash = HMAC-SHA1(apiKey + timestamp, apiSecret)`, then send `api_key`, `timestamp`, and `hash` as query parameters.
- After session is established, can switch to header-based auth: `X-Freedcamp-API-Token` and `X-Freedcamp-User-Id`.

Key API endpoints:

| Method | Path | Purpose |
|---|---|---|
| GET | `/sessions/current` | Get authenticated session (user, projects, groups) |
| GET | `/tasks/{task_id}` | Fetch single task with comments and files |
| GET | `/tasks` | Fetch tasks with filters and pagination |
| POST | `/tasks` | Create a new task |
| POST | `/tasks/{task_id}` | Update a task |
| GET | `/lists/{app_id}` | Fetch task lists/groups for a project |
| POST | `/comments` | Add a comment to any app item |
| GET | `/notifications` | Fetch notifications (last 60 days) |
| POST | `/notifications` | Mark notifications as read |

Comments / Rich text:

- Comments use HTML formatting.
- Known Freedcamp bug: omitting `<p>` tags in comment body can break formatting.
- Always wrap plain text in `<p>...</p>` before sending.

Pagination:

- Max `limit` is 200 per request.
- Use `offset` parameter for subsequent pages.
- Response includes `meta.has_more` boolean to indicate if more results exist.

Task filters (query parameters):

- `status[]` - Array of status codes (0-4)
- `assigned_to_id[]` - Array of user IDs (0 = unassigned, -1 = everyone)
- `due_date[from]` / `due_date[to]` - Date in YYYY-MM-DD format
- `created_date[from]` / `created_date[to]` - Date in YYYY-MM-DD format
- `list_status` - "active", "archived", or "all"
- `f_with_archived` - 1 to include archived projects, 0 to exclude
- `order[due_date]` / `order[priority]` - "asc" or "dsc"

Session management:

- Session is fetched via `GET /sessions/current`
- Contains: user ID, all projects, all groups, users, notifications count
- Session is cached locally; on 401 response the session auto-refreshes and retries

## Organization hierarchy

Freedcamp organizes work in a hierarchy:

```
Groups (top-level)
  -> Projects
    -> Apps (Tasks, Discussions, Milestones, etc.)
      -> Items (tasks, discussions, etc.)
        -> Comments, Files
```

Each group and project has a set of enabled applications. The session response contains the full hierarchy.

## App type IDs

| ID | Name | Key |
|---|---|---|
| 2 | Tasks | TODOS |
| 3 | Discussions | DISCUSSIONS |
| 4 | Milestones | MILESTONES |
| 5 | Time | TIME |
| 6 | Files | FILES |
| 7 | Invoices | INVOICES |
| 13 | Issue Tracker | BUGTRACKER |
| 14 | Wikis | WIKI |
| 16 | CRM | CRM |
| 17 | Passwords | PASSMAN |
| 19 | Calendar | CALENDAR |
| 20 | Invoices Plus | INVOICESPLUS |
| 37 | Overview | PEOPLE |
| 47 | Planner | PLANNER |
| 48 | Translations | TRANSLATIONS |

## OpenClaw references

- Skills: https://docs.openclaw.ai/tools/skills
- Skills config: https://docs.openclaw.ai/tools/skills-config
- ClawHub: https://docs.openclaw.ai/tools/clawhub
- AgentSkills format: https://agentskills.io/home

## Design decisions

- **Task-focused**: The primary use case is task management (CRUD, status, comments).
- **Session caching**: Session data is cached locally to avoid re-authenticating every request.
- **Auto-pagination**: The `--all` flag handles pagination automatically.
- **Name-based resolution**: `create-task-by-name` resolves project names to IDs using session data.
- **HTML auto-wrapping**: Plain text comments are auto-wrapped in `<p>` tags to work around the Freedcamp formatting bug.
- **Output is JSON-only**: Designed for agents and automation.

## OpenClaw CLI config helpers

- Config CLI (get/set/unset): https://docs.openclaw.ai/cli/config


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "agrublev",
  "slug": "freedcamp-agent-skill",
  "displayName": "Freedcamp Project Management",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770845504790,
    "commit": "https://github.com/openclaw/skills/commit/9f553c09df24429d7274067aaff05f95c996f529"
  },
  "history": []
}
```

### scripts/demo.mjs

```
#!/usr/bin/env node
/**
 * Interactive demo: login, pick a project, create a task via freedcamp.mjs
 *
 * Usage:  node skill/scripts/demo.mjs
 *
 * Loads .env from project root automatically if env vars aren't set.
 */

import { execFileSync } from "node:child_process";
import { createInterface } from "node:readline/promises";
import { fileURLToPath } from "node:url";
import fs from "node:fs";
import path from "node:path";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "../..");
const FC_SCRIPT = path.join(__dirname, "freedcamp.mjs");

// Load .env if needed
function loadEnv() {
  if (process.env.FREEDCAMP_API_KEY && process.env.FREEDCAMP_API_SECRET) return;
  const envFile = path.join(ROOT, ".env");
  if (!fs.existsSync(envFile)) return;
  for (const line of fs.readFileSync(envFile, "utf-8").split("\n")) {
    const match = line.match(/^(?:export\s+)?(\w+)=(.+)$/);
    if (match) process.env[match[1]] = match[2].replace(/^["']|["']$/g, "");
  }
}

loadEnv();

const rl = createInterface({ input: process.stdin, output: process.stdout });
const ask = (q) => rl.question(q);

function fc(...args) {
  const out = execFileSync("node", [FC_SCRIPT, ...args], {
    encoding: "utf-8",
    env: process.env,
  });
  return JSON.parse(out.trim());
}

try {
  // 1. Login
  console.log("\nLogging in...");
  const me = fc("me");
  console.log(`  User ID: ${me.user_id}  |  ${me.projects_count} projects, ${me.groups_count} groups\n`);

  // 2. List projects, let user pick
  const groups = fc("groups-projects");
  const projects = groups.flatMap(g =>
    (g.projects || []).map(p => ({ ...p, group: g.name }))
  );

  if (projects.length === 0) {
    console.log("No projects found.");
    process.exit(1);
  }

  console.log("Projects:");
  projects.forEach((p, i) => {
    console.log(`  [${i + 1}] ${p.project_name}  (group: ${p.group})`);
  });

  const choice = await ask(`\nPick a project [1-${projects.length}]: `);
  const idx = Number(choice) - 1;
  if (idx < 0 || idx >= projects.length) {
    console.log("Invalid choice.");
    process.exit(1);
  }
  const project = projects[idx];
  console.log(`  -> ${project.project_name}\n`);

  // 3. Task details
  const title = await ask("Task title: ");
  if (!title.trim()) {
    console.log("Title is required.");
    process.exit(1);
  }
  const description = await ask("Description (enter to skip): ");

  // 4. Create
  console.log("\nCreating task...");
  const args = [
    "create-task",
    "--project", String(project.id),
    "--title", title.trim(),
  ];
  if (description.trim()) args.push("--description", description.trim());

  const result = fc(...args);
  const task = result?.tasks?.[0] || result;

  const taskId = task.id || task.task_id;
  const link = `https://freedcamp.com/view/${project.id}/tasks/${taskId}`;

  console.log("\nTask created:");
  console.log(`  ID:      ${taskId || "n/a"}`);
  console.log(`  Title:   ${task.title || title}`);
  console.log(`  Project: ${project.project_name}`);
  if (task.status !== undefined) console.log(`  Status:  ${task.status}`);
  console.log(`\n  Open:    ${link}`);
} finally {
  rl.close();
}
```

### scripts/freedcamp.mjs

```
#!/usr/bin/env node
/**
 * Freedcamp CLI for OpenClaw / Clawdbot skills
 *
 * - Authentication: HMAC-SHA1 secured credentials (API Key + API Secret)
 * - Zero external dependencies (Node 18+)
 * - JSON-only output (stdout)
 *
 * Intended usage: the agent calls this script with a single command per run.
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";

const API_BASE = "https://freedcamp.com/api/v1";

const TOKEN_ENV_VARS_KEY = ["FREEDCAMP_API_KEY"];
const TOKEN_ENV_VARS_SECRET = ["FREEDCAMP_API_SECRET"];

const DEFAULT_SESSION_PATH = process.env.FREEDCAMP_SESSION_PATH ||
  path.join(os.homedir(), ".openclaw", "skills", "freedcamp-session.json");

/** -------------------------------------------------------------------------- */
/** Constants                                                                  */
/** -------------------------------------------------------------------------- */

const STATUS_MAP = {
  not_started: 0,
  completed: 1,
  in_progress: 2,
  invalid: 3,
  review: 4,
};

const STATUS_NAMES = {
  0: "not_started",
  1: "completed",
  2: "in_progress",
  3: "invalid",
  4: "review",
};

const PRIORITY_NAMES = { 0: "none", 1: "low", 2: "medium", 3: "high" };

const APP_ID_TO_NAME = {
  2: "Tasks",
  3: "Discussions",
  4: "Milestones",
  5: "Time",
  6: "Files",
  7: "Invoices",
  13: "Issue Tracker",
  14: "Wikis",
  16: "CRM",
  17: "Passwords",
  19: "Calendar",
  20: "Invoices Plus",
  37: "Overview",
  47: "Planner",
  48: "Translations",
};

const APP_NAME_TO_ID = {};
for (const [id, name] of Object.entries(APP_ID_TO_NAME)) {
  APP_NAME_TO_ID[name] = Number(id);
}

/** -------------------------------------------------------------------------- */
/** Helpers                                                                    */
/** -------------------------------------------------------------------------- */

function die(msg, extra = undefined, code = 1) {
  const payload = { error: { message: String(msg) } };
  if (extra !== undefined) payload.error.extra = extra;
  process.stdout.write(JSON.stringify(payload, null, 2) + "\n");
  process.exit(code);
}

function emit(obj) {
  process.stdout.write(JSON.stringify(obj, null, 2) + "\n");
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (!a) continue;

    if (a.startsWith("--") && a.includes("=")) {
      const [k, ...rest] = a.slice(2).split("=");
      out[k] = rest.join("=") || true;
      continue;
    }

    if (a.startsWith("--")) {
      const k = a.slice(2);
      const next = argv[i + 1];
      if (next !== undefined && !String(next).startsWith("--")) {
        out[k] = next;
        i++;
      } else {
        out[k] = true;
      }
      continue;
    }

    out._.push(a);
  }
  return out;
}

function asInt(v, def = undefined) {
  if (v === undefined || v === null || v === "") return def;
  const n = Number(v);
  if (!Number.isFinite(n)) return def;
  return Math.trunc(n);
}

function asBool(v, def = undefined) {
  if (v === undefined || v === null) return def;
  if (typeof v === "boolean") return v;
  const s = String(v).trim().toLowerCase();
  if (["true", "1", "yes"].includes(s)) return true;
  if (["false", "0", "no"].includes(s)) return false;
  return def;
}

function resolveStatusValue(input) {
  if (input === undefined || input === null) return undefined;
  const s = String(input).trim().toLowerCase();
  if (STATUS_MAP[s] !== undefined) return STATUS_MAP[s];
  const n = Number(s);
  if (Number.isFinite(n) && n >= 0 && n <= 4) return n;
  die(`Invalid status: "${input}". Use: not_started, completed, in_progress, invalid, review (or 0-4)`);
}

function resolveAppId(appName) {
  if (appName === undefined) return 2; // default to Tasks
  const id = APP_NAME_TO_ID[appName];
  if (id !== undefined) return id;
  // try case-insensitive
  for (const [name, appId] of Object.entries(APP_NAME_TO_ID)) {
    if (name.toLowerCase() === String(appName).toLowerCase()) return appId;
  }
  die(`Unknown app name: "${appName}". Valid: ${Object.keys(APP_NAME_TO_ID).join(", ")}`);
}

/** -------------------------------------------------------------------------- */
/** Auth & HTTP                                                                */
/** -------------------------------------------------------------------------- */

function getCredentials() {
  let apiKey, apiSecret;
  for (const v of TOKEN_ENV_VARS_KEY) {
    if (process.env[v]) { apiKey = process.env[v]; break; }
  }
  for (const v of TOKEN_ENV_VARS_SECRET) {
    if (process.env[v]) { apiSecret = process.env[v]; break; }
  }
  if (!apiKey || !apiSecret) {
    die("FREEDCAMP_API_KEY and FREEDCAMP_API_SECRET must be set as environment variables.");
  }
  return { apiKey, apiSecret };
}

function generateAuthParams(apiKey, apiSecret) {
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const message = apiKey + timestamp;
  const hash = crypto.createHmac("sha1", apiSecret).update(message).digest("hex");
  return { api_key: apiKey, timestamp, hash };
}

/** Session management */

function loadSession() {
  try {
    if (fs.existsSync(DEFAULT_SESSION_PATH)) {
      const data = JSON.parse(fs.readFileSync(DEFAULT_SESSION_PATH, "utf-8"));
      return data;
    }
  } catch { /* ignore */ }
  return null;
}

function saveSession(sessionData) {
  const dir = path.dirname(DEFAULT_SESSION_PATH);
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(DEFAULT_SESSION_PATH, JSON.stringify(sessionData, null, 2), "utf-8");
}

async function apiRequest(method, endpoint, { body, params, creds, session } = {}) {
  const url = new URL(API_BASE + endpoint);

  let headers = { "Content-Type": "application/json", Accept: "application/json" };

  if (session && session.sessionToken && session.userId) {
    headers["X-Freedcamp-API-Token"] = session.sessionToken;
    headers["X-Freedcamp-User-Id"] = session.userId;
  } else if (creds) {
    const authParams = generateAuthParams(creds.apiKey, creds.apiSecret);
    for (const [k, v] of Object.entries(authParams)) {
      url.searchParams.set(k, v);
    }
  }

  if (params) {
    for (const [k, v] of Object.entries(params)) {
      if (Array.isArray(v)) {
        for (const item of v) url.searchParams.append(k, String(item));
      } else if (v !== null && v !== undefined) {
        url.searchParams.set(k, String(v));
      }
    }
  }

  const fetchOpts = { method, headers };
  if (body && (method === "POST" || method === "PUT" || method === "PATCH")) {
    fetchOpts.body = JSON.stringify(body);
  }

  const res = await fetch(url.toString(), fetchOpts);

  if (res.status === 401 && session) {
    // Session expired, try re-auth
    return null; // signal to caller to refresh
  }

  if (!res.ok) {
    const text = await res.text().catch(() => "");
    die(`API ${method} ${endpoint} returned ${res.status}`, { body: text });
  }

  const data = await res.json();
  return data;
}

async function ensureSession(creds) {
  let session = loadSession();
  if (session && session.sessionToken && session.userId) {
    return session;
  }
  return await refreshSession(creds);
}

async function refreshSession(creds) {
  const res = await apiRequest("GET", "/sessions/current", { creds });
  const sessionData = res?.data || res;

  const sessionToken = sessionData?.api_token || sessionData?.token || null;
  const userId = sessionData?.user_id || null;

  const toSave = {
    sessionData,
    sessionToken,
    userId,
    lastUpdated: new Date().toISOString(),
  };
  saveSession(toSave);
  return toSave;
}

async function apiWithSession(method, endpoint, opts = {}) {
  const creds = getCredentials();
  let session = await ensureSession(creds);

  let result = await apiRequest(method, endpoint, { ...opts, session, creds });
  if (result === null) {
    // 401 - refresh and retry
    session = await refreshSession(creds);
    result = await apiRequest(method, endpoint, { ...opts, session, creds });
  }
  return result;
}

/** -------------------------------------------------------------------------- */
/** Commands                                                                   */
/** -------------------------------------------------------------------------- */

async function cmdMe() {
  const creds = getCredentials();
  const session = await ensureSession(creds);
  const sd = session.sessionData;
  emit({
    user_id: session.userId,
    projects_count: sd?.projects?.length || 0,
    users_count: sd?.users?.length || 0,
    groups_count: sd?.groups?.length || 0,
    notifications_count: sd?.notifications_count || 0,
  });
}

async function cmdGroupsProjects() {
  const creds = getCredentials();
  const session = await ensureSession(creds);
  const sd = session.sessionData;

  if (!sd || !sd.groups) die("No session data available. Try refreshing.");

  const groups = [];
  for (const group of sd.groups) {
    const groupObj = {
      name: group.name,
      id: group.group_id,
      applications: (group.applications || []).map(appId => APP_ID_TO_NAME[appId] || `unknown(${appId})`),
      projects: [],
    };

    for (const projectId of group.projects || []) {
      const project = (sd.projects || []).find(p => p.id === projectId);
      if (!project) continue; // archived/deleted
      groupObj.projects.push({
        id: project.id,
        project_name: project.project_name,
        applications: (project.applications || []).map(appId => APP_ID_TO_NAME[appId] || `unknown(${appId})`),
      });
    }

    groups.push(groupObj);
  }

  emit(groups);
}

async function cmdTasks(args) {
  const projectId = args.project;
  const limit = asInt(args.limit, 200);
  const offset = asInt(args.offset, 0);
  const all = asBool(args.all, false);

  const params = { limit, offset };
  if (projectId) params.project_id = projectId;

  // Status filter
  if (args.status) {
    const statuses = String(args.status).split(",").map(s => s.trim());
    for (const s of statuses) {
      const val = resolveStatusValue(s);
      params["status[]"] = params["status[]"] || [];
      if (Array.isArray(params["status[]"])) {
        params["status[]"].push(val);
      }
    }
  }

  // Assigned filter
  if (args.assigned_to) {
    const ids = String(args.assigned_to).split(",").map(s => s.trim());
    params["assigned_to_id[]"] = ids;
  }

  // Date filters
  if (args.due_from) params["due_date[from]"] = args.due_from;
  if (args.due_to) params["due_date[to]"] = args.due_to;
  if (args.created_from) params["created_date[from]"] = args.created_from;
  if (args.created_to) params["created_date[to]"] = args.created_to;

  // List status
  if (args.list_status) params.list_status = args.list_status;
  if (asBool(args.with_archived, false)) params.f_with_archived = 1;

  if (!all) {
    const res = await apiWithSession("GET", "/tasks", { params });
    const data = res?.data || res;
    emit({ tasks: data.tasks || [], meta: data.meta || {} });
    return;
  }

  // Auto-paginate
  const allTasks = [];
  let currentOffset = offset;
  let hasMore = true;
  while (hasMore) {
    params.offset = currentOffset;
    params.limit = limit;
    const res = await apiWithSession("GET", "/tasks", { params });
    const data = res?.data || res;
    const tasks = data.tasks || [];
    allTasks.push(...tasks);
    hasMore = data.meta?.has_more || false;
    currentOffset += limit;
  }

  emit({ tasks: allTasks, total: allTasks.length });
}

async function cmdTask(args) {
  const taskId = args._[1];
  if (!taskId) die("Usage: task <task_id>");

  const res = await apiWithSession("GET", `/tasks/${taskId}`);
  const data = res?.data || res;
  emit(data);
}

async function cmdCreateTask(args) {
  const projectId = args.project;
  const title = args.title;
  if (!projectId) die("--project is required");
  if (!title) die("--title is required");

  const body = { title, project_id: projectId };
  if (args.description) body.description = args.description;
  if (args.task_group) body.task_group_id = args.task_group;

  const res = await apiWithSession("POST", "/tasks", { body });
  emit(res?.data || res);
}

async function cmdCreateTaskByName(args) {
  const projectName = args.project_name;
  const appName = args.app_name || "Tasks";
  const title = args.title;
  if (!projectName) die("--project_name is required");
  if (!title) die("--title is required");

  const creds = getCredentials();
  const session = await ensureSession(creds);
  const sd = session.sessionData;

  const project = (sd.projects || []).find(p => p.project_name === projectName);
  if (!project) {
    die(`Project "${projectName}" not found. Use "groups-projects" to list available projects.`);
  }

  const appId = resolveAppId(appName);
  if (appId !== 2) {
    die(`Currently only Tasks (app_id=2) is supported for creation. Got app "${appName}" (id=${appId}).`);
  }

  const body = { title, project_id: project.id };
  if (args.description) body.description = args.description;
  if (args.task_group) body.task_group_id = args.task_group;

  const res = await apiWithSession("POST", "/tasks", { body });
  emit(res?.data || res);
}

async function cmdUpdateTask(args) {
  const taskId = args._[1];
  if (!taskId) die("Usage: update-task <task_id> [--title ...] [--status ...] [--description ...]");

  const body = {};
  if (args.title) body.title = args.title;
  if (args.description) body.description = args.description;
  if (args.task_group) body.task_group_id = args.task_group;
  if (args.status !== undefined) body.status = resolveStatusValue(args.status);

  if (Object.keys(body).length === 0) die("No fields to update. Use --title, --status, --description, or --task_group.");

  const res = await apiWithSession("POST", `/tasks/${taskId}`, { body });
  emit(res?.data || res);
}

async function cmdTaskLists(args) {
  const projectId = args.project;
  const appId = asInt(args.app_id, 2);
  if (!projectId) die("--project is required");

  const res = await apiWithSession("GET", `/lists/${appId}`, { params: { project_id: projectId } });
  emit(res?.data || res);
}

async function cmdComment(args) {
  const itemId = args._[1];
  if (!itemId) die("Usage: comment <item_id> --app_name <name> --text <text> | --html <html>");

  const appName = args.app_name || "Tasks";
  const appId = resolveAppId(appName);

  let description;
  if (args.html) {
    description = args.html;
  } else if (args.text) {
    description = `<p>${args.text}</p>`;
  } else {
    die("--text or --html is required");
  }

  const body = { item_id: itemId, app_id: appId, description };
  const res = await apiWithSession("POST", "/comments", { body });
  emit(res?.data || res);
}

async function cmdNotifications() {
  const sixtyDaysAgo = Math.floor(Date.now() / 1000) - (60 * 24 * 60 * 60);
  const res = await apiWithSession("GET", "/notifications", {
    params: { following: 1, from_ts: sixtyDaysAgo },
  });
  emit(res?.data || res);
}

async function cmdMarkRead(args) {
  const uid = args._[1];
  if (!uid) die("Usage: mark-read <notification_uid>");

  const body = {
    new_state: "read",
    items: [{ item_u_key: uid }],
  };
  const res = await apiWithSession("POST", "/notifications", { body });
  emit(res?.data || res);
}

async function cmdHelp() {
  emit({
    commands: {
      me: "Show session info (user ID, project/group/user counts)",
      "groups-projects": "List all groups, projects, and their apps",
      tasks: "List tasks (--project, --status, --assigned_to, --all, etc.)",
      task: "Get single task with comments and files: task <task_id>",
      "create-task": "Create a task (--project, --title, --description, --task_group)",
      "create-task-by-name": "Create task by project name (--project_name, --app_name, --title)",
      "update-task": "Update a task: update-task <task_id> --title/--status/--description",
      "task-lists": "List task lists/groups (--project, --app_id)",
      comment: "Add comment: comment <item_id> --app_name --text/--html",
      notifications: "Fetch recent notifications (last 60 days)",
      "mark-read": "Mark notification as read: mark-read <uid>",
      help: "Show this help",
    },
    statuses: STATUS_MAP,
    app_names: Object.keys(APP_NAME_TO_ID),
  });
}

/** -------------------------------------------------------------------------- */
/** Main                                                                       */
/** -------------------------------------------------------------------------- */

const COMMANDS = {
  me: cmdMe,
  "groups-projects": cmdGroupsProjects,
  tasks: cmdTasks,
  task: cmdTask,
  "create-task": cmdCreateTask,
  "create-task-by-name": cmdCreateTaskByName,
  "update-task": cmdUpdateTask,
  "task-lists": cmdTaskLists,
  comment: cmdComment,
  notifications: cmdNotifications,
  "mark-read": cmdMarkRead,
  help: cmdHelp,
};

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const cmd = args._[0];

  if (!cmd || cmd === "help" || args.help) {
    await cmdHelp();
    return;
  }

  const handler = COMMANDS[cmd];
  if (!handler) {
    die(`Unknown command: "${cmd}". Run with "help" to see available commands.`);
  }

  await handler(args);
}

main().catch((err) => {
  die(err.message || String(err));
});
```

