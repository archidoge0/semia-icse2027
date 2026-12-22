---
name: verk
description: "Manage tasks, projects, and workflows in Verk — AI-powered task management. Create, update, assign, and track tasks. Add comments, change status, list automation flows."
metadata:
  openclaw:
    emoji: "⚡"
    requires:
      env:
        - VERK_API_KEY
        - VERK_ORG_ID
      bins:
        - node
    primaryEnv: VERK_API_KEY
---

# Verk Task Management

You can manage tasks, projects, and automation flows in Verk using the `verk-cli.mjs` CLI tool.

## Available Commands

### Tasks

- **List tasks**: `node scripts/verk-cli.mjs tasks list [--status STATUS] [--priority PRIORITY] [--search QUERY]`
- **Get task**: `node scripts/verk-cli.mjs tasks get <taskId>`
- **Create task**: `node scripts/verk-cli.mjs tasks create --title "Title" [--description "Desc"] [--status STATUS] [--priority PRIORITY] [--assigned userId1,userId2]`
- **Update task**: `node scripts/verk-cli.mjs tasks update <taskId> [--title "New Title"] [--status STATUS] [--priority PRIORITY] [--assigned userId1,userId2]`
- **Delete task**: `node scripts/verk-cli.mjs tasks delete <taskId>`
- **Comment on task**: `node scripts/verk-cli.mjs tasks comment <taskId> --text "Comment text"`

### Projects

- **List projects**: `node scripts/verk-cli.mjs projects list`

### Flows (Automation Workflows)

- **List flows**: `node scripts/verk-cli.mjs flows list`

## Valid Values

- **Status**: `Backlog`, `Todo`, `In-Progress`, `Review`, `Done`
- **Priority**: `Urgent`, `High`, `Medium`, `Low`, `None`

## When to Use Each Command

- When asked to see what tasks exist, use `tasks list`. Add `--status` or `--priority` to filter, or `--search` to find specific tasks.
- When asked about a specific task, use `tasks get <taskId>`.
- When asked to create a task, use `tasks create` with at least a `--title`.
- When asked to update, change, or modify a task, use `tasks update <taskId>` with the fields to change.
- When asked to mark a task as done/complete, use `tasks update <taskId> --status Done`.
- When asked to assign a task, use `tasks update <taskId> --assigned userId`.
- When asked to delete or remove a task, use `tasks delete <taskId>`.
- When asked to comment on or add a note to a task, use `tasks comment <taskId> --text "..."`.
- When asked about projects, use `projects list`.
- When asked about automation workflows, use `flows list`.
- To see comments on a task, use `tasks get <taskId>` — comments are included in the task response.

## Output Format

All commands return JSON. Parse the output to extract relevant information for the user. When listing tasks, summarize key fields (title, status, priority, assignee) rather than dumping raw JSON.

## Examples

```bash
# List all high-priority tasks
node scripts/verk-cli.mjs tasks list --priority High

# Create a task and assign it
node scripts/verk-cli.mjs tasks create --title "Review Q2 roadmap" --priority High --status Todo

# Mark a task as done
node scripts/verk-cli.mjs tasks update task-abc123 --status Done

# Add a comment
node scripts/verk-cli.mjs tasks comment task-abc123 --text "Completed the review, looks good"
```

## [Additional Markdown]

### README.md

# Verk Skill for OpenClaw

Manage your [Verk](https://verkapp.com) tasks, projects, and automation flows directly from OpenClaw via natural language.

## Setup

### 1. Get a Verk API Key

1. Log in to [Verk](https://verkapp.com)
2. Go to **Settings > API Keys**
3. Generate a new API key (format: `verk_sk_...`)
4. Copy your **Organization ID** from the URL or settings

### 2. Install the Skill

Copy this skill to your OpenClaw workspace:

```bash
cp -r . ~/.openclaw/workspace/skills/verk/
```

Or install from ClawHub:

```bash
clawhub install verk
```

### 3. Set Environment Variables

Add to your OpenClaw configuration or shell profile:

```bash
export VERK_API_KEY="verk_sk_your_key_here"
export VERK_ORG_ID="org-your-org-id"
```

## Usage

Chat with your OpenClaw agent using natural language:

- "List my Verk tasks"
- "Create a task called 'Review Q2 roadmap' with high priority"
- "Mark task-abc123 as done"
- "What are my urgent tasks?"
- "Add a comment to task-xyz: 'Looking good, approved'"
- "Show me all projects"
- "Trigger the daily-standup flow"

## Available Commands

| Command | Description |
|---------|-------------|
| `tasks list` | List tasks with optional filters |
| `tasks get <id>` | Get details for a specific task |
| `tasks create` | Create a new task |
| `tasks update <id>` | Update an existing task |
| `tasks delete <id>` | Delete a task |
| `tasks comment <id>` | Add a comment to a task |
| `tasks comments <id>` | List comments on a task |
| `projects list` | List all projects |
| `flows list` | List automation flows |
| `flows trigger <id>` | Trigger an automation flow |

## Requirements

- Node.js 18+ (for built-in `fetch`)
- Verk API key with appropriate permissions
- Verk Organization ID

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abhibavishi",
  "slug": "verk",
  "displayName": "Verk Task Management",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771157773114,
    "commit": "https://github.com/openclaw/skills/commit/3f03982390141ab7976657775c7aa5afb6206edc"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771057524339,
      "commit": "https://github.com/openclaw/skills/commit/69e09f9d2180c908188e5057412d32e1588e3616"
    }
  ]
}
```

### package.json

```json
{
  "name": "openclaw-verk-skill",
  "version": "1.0.0",
  "description": "OpenClaw skill for managing Verk tasks, projects, and automation flows",
  "type": "module",
  "main": "scripts/verk-cli.mjs",
  "bin": {
    "verk-cli": "scripts/verk-cli.mjs"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "keywords": [
    "openclaw",
    "verk",
    "task-management",
    "project-management",
    "productivity",
    "ai-workflows"
  ],
  "license": "MIT"
}
```

### scripts/verk-cli.mjs

```
#!/usr/bin/env node

/**
 * Verk CLI — OpenClaw skill wrapper for Verk REST API
 * Uses built-in Node.js fetch (Node 18+), no external dependencies.
 *
 * Required env vars:
 *   VERK_API_KEY  — Verk API key (format: verk_sk_...)
 *   VERK_ORG_ID   — Organization ID
 *
 * Optional:
 *   VERK_API_URL  — Override base URL (default: https://c0x9lrm7ih.execute-api.us-east-1.amazonaws.com/v1)
 */

const API_BASE = process.env.VERK_API_URL || 'https://c0x9lrm7ih.execute-api.us-east-1.amazonaws.com/v1';
const API_KEY = process.env.VERK_API_KEY;
const ORG_ID = process.env.VERK_ORG_ID;

// ─── Helpers ──────────────────────────────────────────────

function die(msg) {
  console.error(JSON.stringify({ error: msg }));
  process.exit(1);
}

if (!API_KEY) die('VERK_API_KEY environment variable is required');
if (!ORG_ID) die('VERK_ORG_ID environment variable is required');

function orgUrl(path) {
  return `${API_BASE}/organizations/${ORG_ID}${path}`;
}

async function request(method, url, body) {
  const headers = {
    'Content-Type': 'application/json',
    'X-API-Key': API_KEY,
  };

  const opts = { method, headers };
  if (body) opts.body = JSON.stringify(body);

  const res = await fetch(url, opts);
  const data = await res.json().catch(() => null);

  if (!res.ok) {
    const errMsg = data?.error?.message || data?.message || `HTTP ${res.status}`;
    die(errMsg);
  }

  return data;
}

function parseArgs(argv) {
  const args = {};
  const positional = [];
  let i = 0;

  while (i < argv.length) {
    const arg = argv[i];
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith('--')) {
        args[key] = next;
        i += 2;
      } else {
        args[key] = true;
        i += 1;
      }
    } else {
      positional.push(arg);
      i += 1;
    }
  }

  return { args, positional };
}

// ─── Task commands ────────────────────────────────────────

async function tasksList(args) {
  const params = new URLSearchParams();
  if (args.status) params.set('status', args.status);
  if (args.priority) params.set('priority', args.priority);
  if (args.search) params.set('search', args.search);
  if (args.limit) params.set('limit', args.limit);

  const qs = params.toString();
  const url = orgUrl(`/tasks${qs ? '?' + qs : ''}`);
  const data = await request('GET', url);
  console.log(JSON.stringify(data, null, 2));
}

async function tasksGet(taskId) {
  if (!taskId) die('Task ID is required: tasks get <taskId>');
  const data = await request('GET', orgUrl(`/tasks/${taskId}`));
  console.log(JSON.stringify(data, null, 2));
}

async function tasksCreate(args) {
  if (!args.title) die('--title is required for task creation');

  const body = { title: args.title };
  if (args.description) body.description = args.description;
  if (args.status) body.status = args.status;
  if (args.priority) body.priority = args.priority;
  if (args.assigned) body.assigned_to = args.assigned.split(',');
  if (args.project) body.project_id = args.project;
  if (args.due) body.due_date = args.due;

  const data = await request('POST', orgUrl('/tasks'), body);
  console.log(JSON.stringify(data, null, 2));
}

async function tasksUpdate(taskId, args) {
  if (!taskId) die('Task ID is required: tasks update <taskId> [--field value]');

  const body = {};
  if (args.title) body.title = args.title;
  if (args.description) body.description = args.description;
  if (args.status) body.status = args.status;
  if (args.priority) body.priority = args.priority;
  if (args.assigned) body.assigned_to = args.assigned.split(',');
  if (args.project) body.project_id = args.project;
  if (args.due) body.due_date = args.due;

  if (Object.keys(body).length === 0) die('At least one field to update is required');

  const data = await request('PUT', orgUrl(`/tasks/${taskId}`), body);
  console.log(JSON.stringify(data, null, 2));
}

async function tasksDelete(taskId) {
  if (!taskId) die('Task ID is required: tasks delete <taskId>');
  const data = await request('DELETE', orgUrl(`/tasks/${taskId}`));
  console.log(JSON.stringify(data, null, 2));
}

async function tasksComment(taskId, args) {
  if (!taskId) die('Task ID is required: tasks comment <taskId> --text "..."');
  if (!args.text) die('--text is required for adding a comment');

  const body = { comment_text: args.text };
  const data = await request('POST', orgUrl(`/tasks/${taskId}/comments`), body);
  console.log(JSON.stringify(data, null, 2));
}

// ─── Project commands ─────────────────────────────────────

async function projectsList() {
  const data = await request('GET', orgUrl('/projects'));
  console.log(JSON.stringify(data, null, 2));
}

// ─── Flow commands ────────────────────────────────────────

async function flowsList() {
  const data = await request('GET', orgUrl('/flows'));
  console.log(JSON.stringify(data, null, 2));
}

// ─── Router ───────────────────────────────────────────────

async function main() {
  const argv = process.argv.slice(2);
  if (argv.length === 0) {
    die('Usage: verk-cli.mjs <resource> <action> [options]\n  Resources: tasks, projects, flows\n  Run with --help for details');
  }

  const resource = argv[0];
  const action = argv[1];
  const rest = argv.slice(2);
  const { args, positional } = parseArgs(rest);

  switch (resource) {
    case 'tasks':
      switch (action) {
        case 'list':    return tasksList(args);
        case 'get':     return tasksGet(positional[0]);
        case 'create':  return tasksCreate(args);
        case 'update':  return tasksUpdate(positional[0], args);
        case 'delete':  return tasksDelete(positional[0]);
        case 'comment': return tasksComment(positional[0], args);
        default:        die(`Unknown tasks action: ${action}. Available: list, get, create, update, delete, comment`);
      }
      break;

    case 'projects':
      switch (action) {
        case 'list':  return projectsList();
        default:      die(`Unknown projects action: ${action}. Available: list`);
      }
      break;

    case 'flows':
      switch (action) {
        case 'list':    return flowsList();
        default:        die(`Unknown flows action: ${action}. Available: list`);
      }
      break;

    default:
      die(`Unknown resource: ${resource}. Available: tasks, projects, flows`);
  }
}

main().catch(err => die(err.message));
```

