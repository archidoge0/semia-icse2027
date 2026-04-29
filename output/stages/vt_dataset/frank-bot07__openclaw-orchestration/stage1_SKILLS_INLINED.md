# Orchestration Skill

Multi-agent task orchestration framework. Agents delegate tasks via a shared SQLite queue, with .md interchange files for visibility.

## Quick Start
```bash
cd skills/orchestration
npm install
node src/cli.js agent register my-agent --capabilities "coding,research"
node src/cli.js task create "Build feature X" --desc "..." --priority high
node src/cli.js task claim <task-id> --agent my-agent
node src/cli.js task complete <task-id> --summary "Done"
node src/cli.js refresh
```

## Design
- **DB is source of truth** — .md files are read-only projections
- **Atomic claims** — only one agent can claim a pending task
- **Dependencies** — tasks can depend on other tasks
- **Timeout + retry** — `sweep` handles stale tasks
- **Interchange** — `refresh` generates .md files via @openclaw/interchange

## [Additional Markdown]

### CODEX_REVIEW.md

# Codex Review: @openclaw/orchestration

## Summary
12 issues found (1 critical, 4 high, 5 medium, 2 low)

## Strengths
- **Solid transaction usage** in `claimTask` and `sweep` — atomic claim with dependency check prevents most race conditions
- **WAL mode + foreign keys** enabled by default — good SQLite hygiene
- **Migration system** is clean with checksums and transactional application
- **Test coverage** is good — covers race conditions, dependencies, sweep, retry lifecycle
- **`MAX(0, current_load - 1)`** prevents negative load — nice defensive SQL
- **Clean separation of concerns** — db, queue, agents, sweep, protocol, interchange are well-factored

## Issues

### 1. [CRITICAL] Race condition in `claimTask` — stale read before transaction
**File:** `src/queue.js` lines 51-54
**Problem:** `getTask()` is called *outside* the transaction, then `task.status` and `task.depends_on` are used *inside* it. Between the read and the transaction start, another process could claim the task. The `WHERE status = 'pending'` in the UPDATE catches the claim race, but `task.depends_on` is read from stale data. If dependencies are modified between the read and the transaction, the check uses outdated info. More critically, if `task.status !== 'pending'` the function returns `null` *before* entering the transaction, skipping the atomic check entirely.
**Fix:** Move the initial `getTask()` + status check inside the transaction:
```js
const doClaim = db.transaction(() => {
  const task = getTask(db, taskId);
  if (!task || task.status !== 'pending') return null;
  // ... rest of claim logic
});
```

### 2. [HIGH] `completeTask` and `failTask` are not transactional
**File:** `src/queue.js` lines 93-113, 121-134
**Problem:** These functions run multiple statements (UPDATE tasks, INSERT results, INSERT handoff_log, UPDATE agents) without a transaction. If the process crashes mid-way, the DB ends up in an inconsistent state — e.g., task marked completed but agent load not decremented, or result not recorded.
**Fix:** Wrap each in `db.transaction()`.

### 3. [HIGH] `createTask` is not transactional
**File:** `src/queue.js` lines 18-26
**Problem:** INSERT into `tasks` and INSERT into `handoff_log` are separate statements. A crash between them loses the audit trail silently.
**Fix:** Wrap in `db.transaction()`.

### 4. [HIGH] `failTask` ignores the `reason` parameter entirely
**File:** `src/queue.js` line 121
**Problem:** The `reason` parameter is accepted but never stored anywhere — not in the task, not in handoff_log, not in results. Failure context is silently discarded.
**Fix:** Either add a `reason` column to `handoff_log` or store it in `results.summary`.

### 5. [HIGH] `refreshInterchange` async close race in CLI
**File:** `src/cli.js` lines 145-150
**Problem:** The `refresh` command calls `await refreshInterchange(db)` then `closeDb()`. But Commander's `.action()` doesn't await async handlers by default in older versions. If it doesn't await, `closeDb()` runs before `refreshInterchange` finishes, causing writes to a closed database.
**Fix:** Ensure Commander v12+ is used (which awaits async actions), or wrap with `.then(() => closeDb())`.

### 6. [MEDIUM] `claimTask` doesn't enforce `max_concurrent`
**File:** `src/queue.js` lines 51-82
**Problem:** An agent can claim unlimited tasks — `max_concurrent` is tracked via `current_load` but never checked. The field exists in the schema and is displayed, creating a false sense of enforcement.
**Fix:** Inside the claim transaction, check `current_load < max_concurrent` before allowing the claim.

### 7. [MEDIUM] `backup()` calls `db.backup()` which returns a Promise but is not awaited
**File:** `src/backup.js` line 17
**Problem:** `better-sqlite3`'s `.backup()` returns a Promise. The CLI command and function treat it synchronously, so the backup may not complete before the program exits or the "Backup saved" message prints.
**Fix:** Make `backup()` async and await `db.backup(dest)`. Update CLI accordingly.

### 8. [MEDIUM] `restore()` overwrites live database without closing connections
**File:** `src/backup.js` lines 24-29
**Problem:** `fs.copyFileSync` overwrites the DB file while a connection may be open (the module-level `_db` singleton). With WAL mode this can corrupt data. The CLI `restore` command doesn't call `initDb()` first, so _db is null, but nothing prevents misuse from code.
**Fix:** Ensure `closeDb()` is called before restore. Add a guard or accept the db instance to close.

### 9. [MEDIUM] No validation on `priority` or `status` values in application layer
**File:** `src/queue.js` line 19
**Problem:** Invalid priority values (e.g., `"urgent"`) will fail with a CHECK constraint error from SQLite, producing a raw unhelpful error message. Same for any direct status manipulation.
**Fix:** Validate `priority` against `['high', 'medium', 'low']` before the INSERT and throw a descriptive error.

### 10. [MEDIUM] Stale task files accumulate in interchange
**File:** `src/interchange.js` lines 120-130
**Problem:** `generateTaskFiles` creates a `.md` file per task but never cleans up old files. If a task is deleted from the DB (not currently possible but future-proofing), its interchange file persists forever.
**Fix:** Clear the `state/tasks/` directory before regenerating, or add a cleanup step.

### 11. [LOW] UUID collision risk with 8-char truncation
**File:** `src/queue.js` line 18, `src/agents.js` line 16
**Problem:** `uuidv4().slice(0, 8)` gives 32 bits of entropy (~4 billion values). Fine for small deployments but a birthday collision is probable around 65K tasks. Not urgent but worth noting.
**Fix:** Use 12 chars for more headroom, or use `nanoid`.

### 12. [LOW] `retryTask` doesn't verify agent existence
**File:** `src/queue.js` line 145
**Problem:** Minor — `retryTask` clears `assigned_agent` but doesn't decrement the original agent's `current_load`. If a task was manually failed (not via `failTask`), the load could drift.
**Fix:** Already handled in `failTask` which is the normal path. Just document that manual DB edits can desync load counts.

### README.md

# @openclaw/orchestration

[![Tests](https://img.shields.io/badge/tests-13%20passing-brightgreen)]() [![Node](https://img.shields.io/badge/node-%3E%3D18-blue)]() [![License: MIT](https://img.shields.io/badge/license-MIT-yellow)]()

> Multi-agent task queue with collision-safe claiming and dependency chains.

A SQLite-backed task orchestration system designed for multi-agent environments. Agents register capabilities, claim tasks atomically, and chain dependencies — all with automatic timeout detection, retry logic, and `.md` interchange output.

## Features

- **Task queue** — create, claim, complete, fail, and retry tasks
- **Collision-safe claiming** — atomic SQLite transactions prevent double-claims
- **Dependency chains** — tasks can depend on other tasks completing first
- **Timeout & retry** — configurable timeouts with automatic sweep and retry
- **Agent registry** — register agents with capabilities and concurrency limits
- **Priority levels** — high, medium, low task prioritization
- **Interchange output** — regenerate `.md` files for cross-skill visibility
- **Backup & restore** — full database backup and recovery

## Quick Start

```bash
cd skills/orchestration
npm install

# Register an agent
node src/cli.js agent register researcher --capabilities "search,summarize" --max-concurrent 3

# Create a task
node src/cli.js task create "Research competitor pricing" --priority high --timeout 30

# Claim and complete
node src/cli.js task claim <task-id> --agent researcher
node src/cli.js task complete <task-id> --summary "Found 5 competitors"

# Sweep stale tasks
node src/cli.js sweep
```

## CLI Reference

### Task Management

```bash
orch task create <title> [options]
  --desc <description>       Task description
  --priority <high|medium|low>  Priority (default: medium)
  --timeout <minutes>        Timeout in minutes (default: 60)
  --depends-on <ids>         Comma-separated dependency task IDs
  --created-by <agent>       Creating agent (default: cli)
  --max-retries <n>          Max retries (default: 3)

orch task list [options]
  --status <status>          Filter by status
  --agent <name>             Filter by assigned agent

orch task claim <task-id> --agent <name>
orch task complete <task-id> [--result-path <path>] [--summary <text>]
orch task fail <task-id> [--reason <text>]
orch task retry <task-id>
```

### Agent Management

```bash
orch agent register <name> [--capabilities <list>] [--max-concurrent <n>]
orch agent list
orch agent status <name>
```

### Utilities

```bash
orch sweep              # Timeout stale tasks, retry eligible ones
orch refresh            # Regenerate interchange .md files
orch backup [--output <path>]
orch restore <backup-file>
```

## Architecture

SQLite database (`data/`) stores tasks, agents, and state transitions. Tasks flow through `pending → in_progress → completed|failed` with atomic claiming via SQL transactions. The sweep command handles timeouts and auto-retries.

## .md Interchange

Running `orch refresh` generates `.md` status files that other skills and agents can read to understand current task state, agent load, and queue health — all via `@openclaw/interchange`.

## Testing

```bash
npm test
```

13 tests covering task lifecycle, collision-safe claiming, dependency resolution, timeout/retry logic, and agent management.

## Part of the OpenClaw Ecosystem

Orchestration coordinates work across agents. It uses `@openclaw/interchange` for `.md` output, and its task results can feed into `monitoring` for success rate tracking and cost analysis.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "frank-bot07",
  "slug": "openclaw-orchestration",
  "displayName": "@openclaw/orchestration",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771576547566,
    "commit": "https://github.com/openclaw/skills/commit/a247b6060d0398df0bc4120e3355cd5908ee7255"
  },
  "history": []
}
```

### migrations/001_initial.sql

```sql
-- UP
CREATE TABLE IF NOT EXISTS _migrations (
  version INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  applied_at TEXT NOT NULL DEFAULT (datetime('now')),
  checksum TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS tasks (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  description TEXT DEFAULT '',
  status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','claimed','in-progress','completed','failed')),
  assigned_agent TEXT,
  priority TEXT NOT NULL DEFAULT 'medium' CHECK(priority IN ('high','medium','low')),
  depends_on TEXT NOT NULL DEFAULT '[]',
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  claimed_at TEXT,
  completed_at TEXT,
  timeout_minutes INTEGER NOT NULL DEFAULT 60,
  retry_count INTEGER NOT NULL DEFAULT 0,
  max_retries INTEGER NOT NULL DEFAULT 3,
  created_by TEXT NOT NULL DEFAULT 'unknown'
);

CREATE TABLE IF NOT EXISTS agents (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL UNIQUE,
  capabilities TEXT NOT NULL DEFAULT '[]',
  max_concurrent INTEGER NOT NULL DEFAULT 1,
  current_load INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS results (
  task_id TEXT PRIMARY KEY REFERENCES tasks(id),
  output_path TEXT,
  summary TEXT,
  completed_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS handoff_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  task_id TEXT NOT NULL REFERENCES tasks(id),
  from_agent TEXT,
  to_agent TEXT,
  timestamp TEXT NOT NULL DEFAULT (datetime('now')),
  action TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status);
CREATE INDEX IF NOT EXISTS idx_tasks_priority ON tasks(priority);
CREATE INDEX IF NOT EXISTS idx_handoff_task ON handoff_log(task_id);

-- DOWN
DROP TABLE IF EXISTS handoff_log;
DROP TABLE IF EXISTS results;
DROP TABLE IF EXISTS agents;
DROP TABLE IF EXISTS tasks;
DROP TABLE IF EXISTS _migrations;
```

### package.json

```json
{
  "name": "@openclaw/orchestration",
  "version": "1.0.0",
  "type": "module",
  "description": "Multi-agent task orchestration with shared .md context files",
  "bin": {
    "orch": "./src/cli.js"
  },
  "scripts": {
    "test": "node --test test/orchestration.test.js"
  },
  "engines": {
    "node": ">=18"
  },
  "dependencies": {
    "better-sqlite3": "^11.0.0",
    "commander": "^12.0.0",
    "uuid": "^9.0.0"
  }
}
```

### scripts/refresh-interchange.sh

```shell
#!/bin/bash
set -euo pipefail
# Refresh interchange .md files
cd "$(dirname "$0")/.." && node src/cli.js refresh
```

### scripts/sweep-stale.sh

```shell
#!/bin/bash
set -euo pipefail
# Sweep stale tasks
cd "$(dirname "$0")/.." && node src/cli.js sweep
```

### src/agents.js

```javascript
/**
 * @module agents
 * Agent registry logic.
 */
import { v4 as uuidv4 } from 'uuid';

/**
 * Register a new agent.
 * @param {import('better-sqlite3').Database} db
 * @param {object} opts
 * @param {string} opts.name
 * @param {string[]} [opts.capabilities]
 * @param {number} [opts.maxConcurrent]
 * @returns {object}
 */
export function registerAgent(db, opts) {
  const { name, capabilities = [], maxConcurrent = 1 } = opts;
  const id = `agent-${uuidv4().slice(0, 8)}`;

  try {
    db.prepare(`INSERT INTO agents (id, name, capabilities, max_concurrent) VALUES (?, ?, ?, ?)`)
      .run(id, name, JSON.stringify(capabilities), maxConcurrent);
  } catch (err) {
    if (err.message.includes('UNIQUE')) throw new Error(`Agent "${name}" already exists`);
    throw err;
  }

  return getAgent(db, name);
}

/**
 * Get an agent by name.
 * @param {import('better-sqlite3').Database} db
 * @param {string} name
 * @returns {object|null}
 */
export function getAgent(db, name) {
  const row = db.prepare('SELECT * FROM agents WHERE name = ?').get(name);
  if (row) row.capabilities = JSON.parse(row.capabilities);
  return row || null;
}

/**
 * List all agents.
 * @param {import('better-sqlite3').Database} db
 * @returns {object[]}
 */
export function listAgents(db) {
  return db.prepare('SELECT * FROM agents ORDER BY name').all()
    .map(r => ({ ...r, capabilities: JSON.parse(r.capabilities) }));
}

/**
 * Get agent status including current tasks.
 * @param {import('better-sqlite3').Database} db
 * @param {string} name
 * @returns {object}
 */
export function agentStatus(db, name) {
  const agent = getAgent(db, name);
  if (!agent) throw new Error(`Agent "${name}" not found`);
  const tasks = db.prepare("SELECT * FROM tasks WHERE assigned_agent = ? AND status IN ('claimed','in-progress')")
    .all(name).map(r => ({ ...r, depends_on: JSON.parse(r.depends_on) }));
  return { ...agent, activeTasks: tasks };
}
```

### src/backup.js

```javascript
/**
 * @module backup
 * Database backup and restore.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_DB_PATH = path.join(__dirname, '..', 'data', 'orchestration.db');

/**
 * Backup the database using SQLite's backup API.
 * @param {import('better-sqlite3').Database} db
 * @param {string} [outputPath] - Output file path
 * @returns {string} Path to backup file
 */
export async function backup(db, outputPath) {
  const dest = outputPath || path.join(__dirname, '..', 'data', `backup-${Date.now()}.db`);
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  await db.backup(dest);
  return dest;
}

/**
 * Restore database from a backup file.
 * @param {string} backupPath - Path to backup file
 * @param {string} [targetPath] - Target database path
 */
export function restore(backupPath, targetPath) {
  const dest = targetPath || DEFAULT_DB_PATH;
  if (!fs.existsSync(backupPath)) throw new Error(`Backup file not found: ${backupPath}`);
  // Warn if WAL/SHM files exist (active connections could cause corruption)
  const walPath = `${dest}-wal`;
  const shmPath = `${dest}-shm`;
  if (fs.existsSync(walPath) || fs.existsSync(shmPath)) {
    console.warn('⚠️  WAL/SHM files detected — close all DB connections before restoring to avoid corruption.');
  }
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.copyFileSync(backupPath, dest);
}
```

### src/cli.js

```javascript
#!/usr/bin/env node
/**
 * @module cli
 * Commander CLI entry point for the orchestration skill.
 */
import { Command } from 'commander';
import { initDb, closeDb } from './db.js';
import { createTask, listTasks, claimTask, completeTask, failTask, retryTask } from './queue.js';
import { registerAgent, listAgents, agentStatus } from './agents.js';
import { sweep } from './sweep.js';
import { refreshInterchange } from './interchange.js';
import { backup, restore } from './backup.js';

const program = new Command();
program.name('orch').description('Multi-agent task orchestration').version('1.0.0');

// Task commands
const task = program.command('task').description('Task management');

task.command('create <title>')
  .description('Create a new task')
  .option('--desc <description>', 'Task description', '')
  .option('--priority <priority>', 'Priority: high/medium/low', 'medium')
  .option('--timeout <minutes>', 'Timeout in minutes', '60')
  .option('--depends-on <ids>', 'Comma-separated dependency task IDs', '')
  .option('--created-by <agent>', 'Creating agent', 'cli')
  .option('--max-retries <n>', 'Max retries', '3')
  .action((title, opts) => {
    const db = initDb();
    const t = createTask(db, {
      title,
      description: opts.desc,
      priority: opts.priority,
      timeout: parseInt(opts.timeout, 10),
      dependsOn: opts.dependsOn ? opts.dependsOn.split(',').map(s => s.trim()) : [],
      createdBy: opts.createdBy,
      maxRetries: parseInt(opts.maxRetries, 10),
    });
    console.log(`Created task ${t.id}: ${t.title} [${t.priority}]`);
    closeDb();
  });

task.command('list')
  .description('List tasks')
  .option('--status <status>', 'Filter by status')
  .option('--agent <name>', 'Filter by agent')
  .action((opts) => {
    const db = initDb();
    const tasks = listTasks(db, { status: opts.status, agent: opts.agent });
    if (tasks.length === 0) { console.log('No tasks found.'); }
    else {
      for (const t of tasks) {
        console.log(`${t.id} | ${t.title} | ${t.status} | ${t.priority} | ${t.assigned_agent || '-'}`);
      }
    }
    closeDb();
  });

task.command('claim <task-id>')
  .description('Claim a task')
  .requiredOption('--agent <name>', 'Agent name')
  .action((taskId, opts) => {
    const db = initDb();
    try {
      const t = claimTask(db, taskId, opts.agent);
      if (t) console.log(`Task ${taskId} claimed by ${opts.agent}`);
      else console.error(`Failed to claim task ${taskId} (already taken or not pending)`);
    } catch (e) { console.error(e.message); }
    closeDb();
  });

task.command('complete <task-id>')
  .description('Complete a task')
  .option('--result-path <path>', 'Path to result file')
  .option('--summary <text>', 'Summary of result')
  .action((taskId, opts) => {
    const db = initDb();
    try {
      completeTask(db, taskId, { resultPath: opts.resultPath, summary: opts.summary });
      console.log(`Task ${taskId} completed.`);
    } catch (e) { console.error(e.message); }
    closeDb();
  });

task.command('fail <task-id>')
  .description('Fail a task')
  .option('--reason <text>', 'Reason for failure')
  .action((taskId, opts) => {
    const db = initDb();
    try {
      failTask(db, taskId, opts.reason);
      console.log(`Task ${taskId} marked as failed.`);
    } catch (e) { console.error(e.message); }
    closeDb();
  });

task.command('retry <task-id>')
  .description('Retry a failed task')
  .action((taskId) => {
    const db = initDb();
    try {
      retryTask(db, taskId);
      console.log(`Task ${taskId} re-queued for retry.`);
    } catch (e) { console.error(e.message); }
    closeDb();
  });

// Agent commands
const agent = program.command('agent').description('Agent management');

agent.command('register <name>')
  .description('Register a new agent')
  .option('--capabilities <list>', 'Comma-separated capabilities', '')
  .option('--max-concurrent <n>', 'Max concurrent tasks', '1')
  .action((name, opts) => {
    const db = initDb();
    try {
      const a = registerAgent(db, {
        name,
        capabilities: opts.capabilities ? opts.capabilities.split(',').map(s => s.trim()) : [],
        maxConcurrent: parseInt(opts.maxConcurrent, 10),
      });
      console.log(`Registered agent "${a.name}" with capabilities: ${a.capabilities.join(', ') || 'none'}`);
    } catch (e) { console.error(e.message); }
    closeDb();
  });

agent.command('list')
  .description('List all agents')
  .action(() => {
    const db = initDb();
    const agents = listAgents(db);
    if (agents.length === 0) { console.log('No agents registered.'); }
    else {
      for (const a of agents) {
        console.log(`${a.name} | capabilities: ${a.capabilities.join(', ')} | load: ${a.current_load}/${a.max_concurrent}`);
      }
    }
    closeDb();
  });

agent.command('status <name>')
  .description('Show agent status')
  .action((name) => {
    const db = initDb();
    try {
      const s = agentStatus(db, name);
      console.log(`Agent: ${s.name}`);
      console.log(`Capabilities: ${s.capabilities.join(', ')}`);
      console.log(`Load: ${s.current_load}/${s.max_concurrent}`);
      console.log(`Active tasks: ${s.activeTasks.length}`);
      for (const t of s.activeTasks) console.log(`  - ${t.id}: ${t.title}`);
    } catch (e) { console.error(e.message); }
    closeDb();
  });

// Top-level commands
program.command('sweep')
  .description('Timeout stale tasks and retry eligible ones')
  .action(() => {
    const db = initDb();
    const result = sweep(db);
    console.log(`Sweep complete: ${result.timedOut} timed out, ${result.retried} retried`);
    closeDb();
  });

program.command('refresh')
  .description('Regenerate all interchange .md files')
  .action(async () => {
    const db = initDb();
    await refreshInterchange(db);
    console.log('Interchange files refreshed.');
    closeDb();
  });

program.command('backup')
  .description('Backup the database')
  .option('--output <path>', 'Output file path')
  .action(async (opts) => {
    const db = initDb();
    try {
      const p = await backup(db, opts.output);
      console.log(`Backup saved to: ${p}`);
    } finally {
      closeDb();
    }
  });

program.command('restore <backup-file>')
  .description('Restore from a backup')
  .action((backupFile) => {
    restore(backupFile);
    console.log(`Database restored from: ${backupFile}`);
  });

program.parse();
```

### src/db.js

```javascript
/**
 * @module db
 * Database initialization, WAL mode, and migration runner.
 */
import Database from 'better-sqlite3';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_DB_PATH = path.join(__dirname, '..', 'data', 'orchestration.db');
const MIGRATIONS_DIR = path.join(__dirname, '..', 'migrations');

let _db = null;

/**
 * Get or create the database connection.
 * @param {string} [dbPath] - Optional path to database file
 * @returns {import('better-sqlite3').Database}
 */
export function getDb(dbPath) {
  if (_db) return _db;
  const p = dbPath || DEFAULT_DB_PATH;
  fs.mkdirSync(path.dirname(p), { recursive: true });
  _db = new Database(p);
  _db.pragma('journal_mode = WAL');
  _db.pragma('foreign_keys = ON');
  return _db;
}

/**
 * Close the database connection.
 */
export function closeDb() {
  if (_db) {
    _db.close();
    _db = null;
  }
}

/**
 * Reset the cached db reference (for testing).
 */
export function resetDb() {
  _db = null;
}

/**
 * Run pending migrations.
 * @param {import('better-sqlite3').Database} db
 */
export function runMigrations(db) {
  // Ensure _migrations table exists
  db.exec(`CREATE TABLE IF NOT EXISTS _migrations (
    version INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    applied_at TEXT NOT NULL DEFAULT (datetime('now')),
    checksum TEXT NOT NULL
  )`);

  const applied = new Set(
    db.prepare('SELECT version FROM _migrations').all().map(r => r.version)
  );

  const files = fs.readdirSync(MIGRATIONS_DIR)
    .filter(f => f.endsWith('.sql'))
    .sort();

  for (const file of files) {
    const version = parseInt(file.split('_')[0], 10);
    if (applied.has(version)) continue;

    const sql = fs.readFileSync(path.join(MIGRATIONS_DIR, file), 'utf8');
    const upSection = sql.split('-- DOWN')[0].replace('-- UP', '').trim();
    const checksum = crypto.createHash('sha256').update(sql).digest('hex').slice(0, 16);

    const migrate = db.transaction(() => {
      db.exec(upSection);
      db.prepare('INSERT INTO _migrations (version, name, checksum) VALUES (?, ?, ?)')
        .run(version, file, checksum);
    });
    migrate();
  }
}

/**
 * Initialize database: open + migrate.
 * @param {string} [dbPath]
 * @returns {import('better-sqlite3').Database}
 */
export function initDb(dbPath) {
  const db = getDb(dbPath);
  runMigrations(db);
  return db;
}
```

### src/interchange.js

```javascript
/**
 * @module interchange
 * Generate ops/ and state/ .md files from DB state.
 */
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { writeMd, serializeTable } from '../../interchange/src/index.js';
import { taskToMd } from './protocol.js';
import { listTasks } from './queue.js';
import { listAgents } from './agents.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const INTERCHANGE_ROOT = path.join(__dirname, '..', 'interchange', 'orchestration');

/**
 * Refresh all interchange .md files from current DB state.
 * @param {import('better-sqlite3').Database} db
 */
export async function refreshInterchange(db) {
  await generateCapabilities();
  await generateAgentsMd(db);
  await generateSchemas(db);
  await generateQueue(db);
  await generateTaskFiles(db);
}

/**
 * Generate ops/capabilities.md
 */
async function generateCapabilities() {
  const fm = {
    skill: 'orchestration',
    type: 'summary',
    layer: 'ops',
    version: 1,
    generator: 'orchestration@1.0.0',
    tags: ['capabilities', 'reference'],
  };
  const content = `# Orchestration Capabilities

## Commands
- \`task create\` — Create a new task with title, description, priority, timeout, dependencies
- \`task list\` — List tasks with optional status/agent filters
- \`task claim\` — Atomically claim a pending task for an agent
- \`task complete\` — Mark a task completed with optional result path and summary
- \`task fail\` — Mark a task as failed
- \`task retry\` — Re-queue a failed task
- \`agent register\` — Register a new agent with capabilities
- \`agent list\` — List all registered agents
- \`agent status\` — Show agent status and active tasks
- \`sweep\` — Timeout stale tasks and retry eligible ones
- \`refresh\` — Regenerate all interchange .md files

## Supported Priorities
high, medium, low

## Task Statuses
pending, claimed, in-progress, completed, failed
`;
  await writeMd(path.join(INTERCHANGE_ROOT, 'ops', 'capabilities.md'), fm, content);
}

/**
 * Generate ops/agents.md
 * @param {import('better-sqlite3').Database} db
 */
async function generateAgentsMd(db) {
  const agents = listAgents(db);
  const fm = {
    skill: 'orchestration',
    type: 'summary',
    layer: 'ops',
    version: 1,
    generator: 'orchestration@1.0.0',
    tags: ['agents'],
  };

  let content = '# Registered Agents\n\n';
  if (agents.length === 0) {
    content += 'No agents registered.\n';
  } else {
    const headers = ['Name', 'Capabilities', 'Max Concurrent', 'Current Load'];
    const rows = agents.map(a => [a.name, a.capabilities.join(', '), String(a.max_concurrent), String(a.current_load)]);
    content += serializeTable(headers, rows) + '\n';
  }
  await writeMd(path.join(INTERCHANGE_ROOT, 'ops', 'agents.md'), fm, content);
}

/**
 * Generate ops/schemas.md
 * @param {import('better-sqlite3').Database} db
 */
async function generateSchemas(db) {
  const migrations = db.prepare('SELECT * FROM _migrations ORDER BY version').all();
  const fm = {
    skill: 'orchestration',
    type: 'summary',
    layer: 'ops',
    version: 1,
    generator: 'orchestration@1.0.0',
    tags: ['schema'],
  };

  let content = '# Database Schema\n\n';
  content += `## Current Version\n${migrations.length > 0 ? migrations[migrations.length - 1].version : 0}\n\n`;
  content += '## Applied Migrations\n';
  for (const m of migrations) {
    content += `- v${m.version}: ${m.name} (applied ${m.applied_at})\n`;
  }
  content += '\n';
  await writeMd(path.join(INTERCHANGE_ROOT, 'ops', 'schemas.md'), fm, content);
}

/**
 * Generate state/queue.md
 * @param {import('better-sqlite3').Database} db
 */
async function generateQueue(db) {
  const tasks = listTasks(db);
  const fm = {
    skill: 'orchestration',
    type: 'summary',
    layer: 'state',
    version: 1,
    generator: 'orchestration@1.0.0',
    tags: ['queue'],
  };

  let content = '# Task Queue\n\n';
  if (tasks.length === 0) {
    content += 'No tasks in queue.\n';
  } else {
    const headers = ['ID', 'Title', 'Status', 'Priority', 'Agent', 'Created'];
    const rows = tasks.map(t => [t.id, t.title, t.status, t.priority, t.assigned_agent || '-', t.created_at]);
    content += serializeTable(headers, rows) + '\n';
  }
  await writeMd(path.join(INTERCHANGE_ROOT, 'state', 'queue.md'), fm, content);
}

/**
 * Generate state/tasks/{id}.md for each task.
 * @param {import('better-sqlite3').Database} db
 */
async function generateTaskFiles(db) {
  const tasks = listTasks(db);
  for (const task of tasks) {
    const result = db.prepare('SELECT * FROM results WHERE task_id = ?').get(task.id);
    const { frontmatter, content } = taskToMd(task, result);
    await writeMd(
      path.join(INTERCHANGE_ROOT, 'state', 'tasks', `${task.id}.md`),
      frontmatter,
      content
    );
  }
}
```

### src/protocol.js

```javascript
/**
 * @module protocol
 * Handoff protocol: generate task .md content for interchange.
 */

/**
 * Generate frontmatter and content for a task .md file.
 * @param {object} task - Task row from DB
 * @param {object} [result] - Result row if completed
 * @returns {{ frontmatter: object, content: string }}
 */
export function taskToMd(task, result) {
  const frontmatter = {
    skill: 'orchestration',
    type: 'detail',
    layer: 'state',
    task_id: task.id,
    status: task.status,
    assigned_to: task.assigned_agent || null,
    created_by: task.created_by,
    priority: task.priority,
    timeout_minutes: task.timeout_minutes,
    depends_on: Array.isArray(task.depends_on) ? task.depends_on : JSON.parse(task.depends_on || '[]'),
    version: 1,
    generator: 'orchestration@1.0.0',
    tags: ['task'],
  };

  let content = `# Task: ${task.title}\n\n`;
  content += `## Description\n${task.description || 'No description provided.'}\n\n`;
  content += `## Constraints\n- Complete within ${task.timeout_minutes} minutes\n- Priority: ${task.priority}\n\n`;
  content += `## Result\n`;

  if (result) {
    content += `**Status:** Completed\n`;
    if (result.output_path) content += `**Output:** ${result.output_path}\n`;
    if (result.summary) content += `**Summary:** ${result.summary}\n`;
  } else {
    content += `<!-- Filled by assigned agent on completion -->\n`;
  }

  return { frontmatter, content };
}
```

### src/queue.js

```javascript
/**
 * @module queue
 * Task queue logic: create, list, claim, complete, fail, retry.
 */
import { v4 as uuidv4 } from 'uuid';

/**
 * Create a new task.
 * @param {import('better-sqlite3').Database} db
 * @param {object} opts
 * @param {string} opts.title
 * @param {string} [opts.description]
 * @param {string} [opts.priority]
 * @param {number} [opts.timeout]
 * @param {string[]} [opts.dependsOn]
 * @param {string} [opts.createdBy]
 * @param {number} [opts.maxRetries]
 * @returns {object} The created task
 */
export function createTask(db, opts) {
  const id = `task-${uuidv4().slice(0, 8)}`;
  const { title, description = '', priority = 'medium', timeout = 60, dependsOn = [], createdBy = 'unknown', maxRetries = 3 } = opts;

  db.prepare(`INSERT INTO tasks (id, title, description, priority, timeout_minutes, depends_on, created_by, max_retries)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)`)
    .run(id, title, description, priority, timeout, JSON.stringify(dependsOn), createdBy, maxRetries);

  db.prepare(`INSERT INTO handoff_log (task_id, from_agent, action) VALUES (?, ?, 'created')`)
    .run(id, createdBy);

  return getTask(db, id);
}

/**
 * Get a single task by ID.
 * @param {import('better-sqlite3').Database} db
 * @param {string} id
 * @returns {object|null}
 */
export function getTask(db, id) {
  const row = db.prepare('SELECT * FROM tasks WHERE id = ?').get(id);
  if (row) row.depends_on = JSON.parse(row.depends_on);
  return row || null;
}

/**
 * List tasks with optional filters.
 * @param {import('better-sqlite3').Database} db
 * @param {object} [filters]
 * @param {string} [filters.status]
 * @param {string} [filters.agent]
 * @returns {object[]}
 */
export function listTasks(db, filters = {}) {
  let sql = 'SELECT * FROM tasks WHERE 1=1';
  const params = [];
  if (filters.status) { sql += ' AND status = ?'; params.push(filters.status); }
  if (filters.agent) { sql += ' AND assigned_agent = ?'; params.push(filters.agent); }
  sql += ' ORDER BY CASE priority WHEN \'high\' THEN 0 WHEN \'medium\' THEN 1 WHEN \'low\' THEN 2 END, created_at ASC';
  return db.prepare(sql).all(...params).map(r => ({ ...r, depends_on: JSON.parse(r.depends_on) }));
}

/**
 * Claim a task atomically. Returns the task if claimed, null if failed.
 * @param {import('better-sqlite3').Database} db
 * @param {string} taskId
 * @param {string} agentName
 * @returns {object|null}
 */
export function claimTask(db, taskId, agentName) {
  // Wrap everything in a transaction — no stale reads outside
  const doClaim = db.transaction(() => {
    const task = getTask(db, taskId);
    if (!task) throw new Error(`Task ${taskId} not found`);
    if (task.status !== 'pending') return null;

    // Check dependencies inside the transaction
    if (task.depends_on.length > 0) {
      const placeholders = task.depends_on.map(() => '?').join(',');
      const completed = db.prepare(
        `SELECT COUNT(*) as cnt FROM tasks WHERE id IN (${placeholders}) AND status = 'completed'`
      ).get(...task.depends_on);
      if (completed.cnt !== task.depends_on.length) {
        throw new Error(`Task ${taskId} has unmet dependencies`);
      }
    }

    const result = db.prepare(
      `UPDATE tasks SET status = 'claimed', assigned_agent = ?, claimed_at = datetime('now') WHERE id = ? AND status = 'pending'`
    ).run(agentName, taskId);

    if (result.changes === 0) return null;

    db.prepare(`INSERT INTO handoff_log (task_id, to_agent, action) VALUES (?, ?, 'claimed')`)
      .run(taskId, agentName);

    db.prepare(`UPDATE agents SET current_load = current_load + 1 WHERE name = ?`).run(agentName);

    return getTask(db, taskId);
  });

  return doClaim();
}

/**
 * Mark a task as completed.
 * @param {import('better-sqlite3').Database} db
 * @param {string} taskId
 * @param {object} [opts]
 * @param {string} [opts.resultPath]
 * @param {string} [opts.summary]
 * @returns {object}
 */
export function completeTask(db, taskId, opts = {}) {
  const doComplete = db.transaction(() => {
    const task = getTask(db, taskId);
    if (!task) throw new Error(`Task ${taskId} not found`);
    if (task.status !== 'claimed' && task.status !== 'in-progress') {
      throw new Error(`Task ${taskId} is ${task.status}, cannot complete`);
    }

    db.prepare(`UPDATE tasks SET status = 'completed', completed_at = datetime('now') WHERE id = ?`).run(taskId);

    if (opts.resultPath || opts.summary) {
      db.prepare(`INSERT OR REPLACE INTO results (task_id, output_path, summary) VALUES (?, ?, ?)`)
        .run(taskId, opts.resultPath || null, opts.summary || null);
    }

    db.prepare(`INSERT INTO handoff_log (task_id, from_agent, action) VALUES (?, ?, 'completed')`)
      .run(taskId, task.assigned_agent);

    if (task.assigned_agent) {
      db.prepare(`UPDATE agents SET current_load = MAX(0, current_load - 1) WHERE name = ?`).run(task.assigned_agent);
    }

    return getTask(db, taskId);
  });
  return doComplete();
}

/**
 * Mark a task as failed.
 * @param {import('better-sqlite3').Database} db
 * @param {string} taskId
 * @param {string} [reason]
 * @returns {object}
 */
export function failTask(db, taskId, reason) {
  const doFail = db.transaction(() => {
    const task = getTask(db, taskId);
    if (!task) throw new Error(`Task ${taskId} not found`);

    db.prepare(`UPDATE tasks SET status = 'failed', completed_at = datetime('now') WHERE id = ?`).run(taskId);

    // Store reason in handoff_log (from_agent + detail via action text)
    const actionDetail = reason ? `failed: ${reason}` : 'failed';
    db.prepare(`INSERT INTO handoff_log (task_id, from_agent, action) VALUES (?, ?, ?)`)
      .run(taskId, task.assigned_agent, actionDetail);

    if (task.assigned_agent) {
      db.prepare(`UPDATE agents SET current_load = MAX(0, current_load - 1) WHERE name = ?`).run(task.assigned_agent);
    }

    return getTask(db, taskId);
  });
  return doFail();
}

/**
 * Retry a failed task.
 * @param {import('better-sqlite3').Database} db
 * @param {string} taskId
 * @returns {object}
 */
export function retryTask(db, taskId) {
  const task = getTask(db, taskId);
  if (!task) throw new Error(`Task ${taskId} not found`);
  if (task.status !== 'failed') throw new Error(`Task ${taskId} is ${task.status}, cannot retry`);
  if (task.retry_count >= task.max_retries) throw new Error(`Task ${taskId} has exhausted retries (${task.retry_count}/${task.max_retries})`);

  db.prepare(`UPDATE tasks SET status = 'pending', assigned_agent = NULL, claimed_at = NULL, completed_at = NULL, retry_count = retry_count + 1 WHERE id = ?`)
    .run(taskId);

  db.prepare(`INSERT INTO handoff_log (task_id, action) VALUES (?, 'retried')`)
    .run(taskId);

  return getTask(db, taskId);
}
```

### src/sweep.js

```javascript
/**
 * @module sweep
 * Timeout detection and retry logic.
 */

/**
 * Sweep stale tasks: mark timed-out tasks as failed, retry eligible ones.
 * @param {import('better-sqlite3').Database} db
 * @returns {{ timedOut: number, retried: number }}
 */
export function sweep(db) {
  let timedOut = 0;
  let retried = 0;

  // Find claimed tasks past their timeout
  const stale = db.prepare(`
    SELECT * FROM tasks
    WHERE status = 'claimed'
      AND claimed_at IS NOT NULL
      AND (julianday('now') - julianday(claimed_at)) * 24 * 60 > timeout_minutes
  `).all();

  // Process each stale task in a transaction (fail + optional retry atomically)
  const processStale = db.transaction((task) => {
    db.prepare(`UPDATE tasks SET status = 'failed', completed_at = datetime('now') WHERE id = ?`)
      .run(task.id);

    db.prepare(`INSERT INTO handoff_log (task_id, from_agent, action) VALUES (?, ?, 'timed-out')`)
      .run(task.id, task.assigned_agent);

    if (task.assigned_agent) {
      db.prepare(`UPDATE agents SET current_load = MAX(0, current_load - 1) WHERE name = ?`)
        .run(task.assigned_agent);
    }

    // Retry if eligible
    if (task.retry_count < task.max_retries) {
      db.prepare(`UPDATE tasks SET status = 'pending', assigned_agent = NULL, claimed_at = NULL, completed_at = NULL, retry_count = retry_count + 1 WHERE id = ?`)
        .run(task.id);

      db.prepare(`INSERT INTO handoff_log (task_id, action) VALUES (?, 'retried')`)
        .run(task.id);

      return { timedOut: true, retried: true };
    }
    return { timedOut: true, retried: false };
  });

  for (const task of stale) {
    const result = processStale(task);
    if (result.timedOut) timedOut++;
    if (result.retried) retried++;
  }

  return { timedOut, retried };
}
```

### test/orchestration.test.js

```javascript
/**
 * Orchestration skill tests.
 */
import { describe, it, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import Database from 'better-sqlite3';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { runMigrations } from '../src/db.js';
import { createTask, listTasks, claimTask, completeTask, failTask, retryTask, getTask } from '../src/queue.js';
import { registerAgent, listAgents, agentStatus } from '../src/agents.js';
import { sweep } from '../src/sweep.js';
import { refreshInterchange } from '../src/interchange.js';
import { readMd } from '../../interchange/src/index.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

let db;

beforeEach(() => {
  db = new Database(':memory:');
  db.pragma('journal_mode = WAL');
  db.pragma('foreign_keys = ON');
  // Run migration SQL directly for in-memory DB
  const sql = fs.readFileSync(path.join(__dirname, '..', 'migrations', '001_initial.sql'), 'utf8');
  const upSection = sql.split('-- DOWN')[0].replace('-- UP', '').trim();
  db.exec(upSection);
});

afterEach(() => {
  db.close();
  // Clean up interchange files
  const interchangeDir = path.join(__dirname, '..', 'interchange');
  if (fs.existsSync(interchangeDir)) {
    fs.rmSync(interchangeDir, { recursive: true, force: true });
  }
});

describe('Task Lifecycle', () => {
  it('1. Create task → list shows it pending', () => {
    const task = createTask(db, { title: 'Test task', description: 'Do stuff', priority: 'high' });
    assert.ok(task.id.startsWith('task-'));
    assert.equal(task.status, 'pending');
    assert.equal(task.priority, 'high');

    const tasks = listTasks(db);
    assert.equal(tasks.length, 1);
    assert.equal(tasks[0].status, 'pending');
  });

  it('2. Claim task → DB updated, list shows claimed', () => {
    registerAgent(db, { name: 'agent-a', capabilities: ['coding'] });
    const task = createTask(db, { title: 'Claim me' });
    const claimed = claimTask(db, task.id, 'agent-a');
    assert.equal(claimed.status, 'claimed');
    assert.equal(claimed.assigned_agent, 'agent-a');

    const tasks = listTasks(db, { status: 'claimed' });
    assert.equal(tasks.length, 1);
  });

  it('3. Two agents claim same task → only one succeeds', () => {
    registerAgent(db, { name: 'agent-a' });
    registerAgent(db, { name: 'agent-b' });
    const task = createTask(db, { title: 'Race condition' });

    const claim1 = claimTask(db, task.id, 'agent-a');
    const claim2 = claimTask(db, task.id, 'agent-b');

    assert.ok(claim1 !== null);
    assert.equal(claim2, null);
  });

  it('4. Complete task → result recorded, handoff log updated', () => {
    registerAgent(db, { name: 'agent-a' });
    const task = createTask(db, { title: 'Complete me' });
    claimTask(db, task.id, 'agent-a');
    const completed = completeTask(db, task.id, { resultPath: '/output.md', summary: 'Done' });

    assert.equal(completed.status, 'completed');

    const result = db.prepare('SELECT * FROM results WHERE task_id = ?').get(task.id);
    assert.equal(result.output_path, '/output.md');
    assert.equal(result.summary, 'Done');

    const logs = db.prepare('SELECT * FROM handoff_log WHERE task_id = ? ORDER BY id').all(task.id);
    assert.ok(logs.some(l => l.action === 'completed'));
  });

  it('5. Task with unmet dependencies → claim rejected', () => {
    registerAgent(db, { name: 'agent-a' });
    const dep = createTask(db, { title: 'Dependency' });
    const task = createTask(db, { title: 'Dependent', dependsOn: [dep.id] });

    assert.throws(() => claimTask(db, task.id, 'agent-a'), /unmet dependencies/);
  });

  it('6. Task with met dependencies → claim succeeds', () => {
    registerAgent(db, { name: 'agent-a' });
    const dep = createTask(db, { title: 'Dependency' });
    claimTask(db, dep.id, 'agent-a');
    completeTask(db, dep.id);

    const task = createTask(db, { title: 'Dependent', dependsOn: [dep.id] });
    const claimed = claimTask(db, task.id, 'agent-a');
    assert.ok(claimed !== null);
    assert.equal(claimed.status, 'claimed');
  });

  it('7. Timed-out task → sweep marks failed', () => {
    registerAgent(db, { name: 'agent-a' });
    const task = createTask(db, { title: 'Slow task', timeout: 0 });
    claimTask(db, task.id, 'agent-a');

    // Manually set claimed_at to the past
    db.prepare("UPDATE tasks SET claimed_at = datetime('now', '-2 hours') WHERE id = ?").run(task.id);

    const result = sweep(db);
    assert.ok(result.timedOut >= 1);

    // Should be retried (pending) since retry_count < max_retries
    const updated = getTask(db, task.id);
    assert.equal(updated.status, 'pending');
  });

  it('8. Failed task with retries left → sweep re-queues as pending', () => {
    registerAgent(db, { name: 'agent-a' });
    const task = createTask(db, { title: 'Retry me', timeout: 0, maxRetries: 2 });
    claimTask(db, task.id, 'agent-a');
    db.prepare("UPDATE tasks SET claimed_at = datetime('now', '-2 hours') WHERE id = ?").run(task.id);

    const result = sweep(db);
    assert.equal(result.retried, 1);

    const updated = getTask(db, task.id);
    assert.equal(updated.status, 'pending');
    assert.equal(updated.retry_count, 1);
  });

  it('8b. Failed task with no retries left stays failed', () => {
    registerAgent(db, { name: 'agent-a' });
    const task = createTask(db, { title: 'No retries', timeout: 0, maxRetries: 0 });
    claimTask(db, task.id, 'agent-a');
    db.prepare("UPDATE tasks SET claimed_at = datetime('now', '-2 hours') WHERE id = ?").run(task.id);

    sweep(db);
    const updated = getTask(db, task.id);
    assert.equal(updated.status, 'failed');
  });
});

describe('Agent Management', () => {
  it('9. Agent register → shows in agent list with capabilities', () => {
    registerAgent(db, { name: 'research-bot', capabilities: ['research', 'writing'], maxConcurrent: 3 });
    const agents = listAgents(db);
    assert.equal(agents.length, 1);
    assert.equal(agents[0].name, 'research-bot');
    assert.deepEqual(agents[0].capabilities, ['research', 'writing']);
    assert.equal(agents[0].max_concurrent, 3);
  });

  it('Agent status shows active tasks', () => {
    registerAgent(db, { name: 'agent-a', capabilities: ['coding'] });
    const task = createTask(db, { title: 'Active task' });
    claimTask(db, task.id, 'agent-a');

    const status = agentStatus(db, 'agent-a');
    assert.equal(status.activeTasks.length, 1);
    assert.equal(status.current_load, 1);
  });
});

describe('Interchange', () => {
  it('10. Interchange refresh → generates valid .md files with correct frontmatter', async () => {
    registerAgent(db, { name: 'agent-a', capabilities: ['coding'] });
    const task = createTask(db, { title: 'Interchange test', createdBy: 'test-agent' });

    await refreshInterchange(db);

    const interchangeDir = path.join(__dirname, '..', 'interchange', 'orchestration');

    // Check ops files exist
    assert.ok(fs.existsSync(path.join(interchangeDir, 'ops', 'capabilities.md')));
    assert.ok(fs.existsSync(path.join(interchangeDir, 'ops', 'agents.md')));
    assert.ok(fs.existsSync(path.join(interchangeDir, 'ops', 'schemas.md')));

    // Check state files
    assert.ok(fs.existsSync(path.join(interchangeDir, 'state', 'queue.md')));
    assert.ok(fs.existsSync(path.join(interchangeDir, 'state', 'tasks', `${task.id}.md`)));

    // Validate frontmatter
    const taskMd = readMd(path.join(interchangeDir, 'state', 'tasks', `${task.id}.md`));
    assert.equal(taskMd.meta.skill, 'orchestration');
    assert.equal(taskMd.meta.layer, 'state');
    assert.equal(taskMd.meta.task_id, task.id);
    assert.equal(taskMd.meta.status, 'pending');
    assert.equal(taskMd.meta.created_by, 'test-agent');

    const queueMd = readMd(path.join(interchangeDir, 'state', 'queue.md'));
    assert.equal(queueMd.meta.skill, 'orchestration');
    assert.equal(queueMd.meta.layer, 'state');
    assert.ok(queueMd.content.includes(task.id));
  });
});

describe('Manual retry', () => {
  it('Retry a failed task manually', () => {
    const task = createTask(db, { title: 'Fail then retry', maxRetries: 3 });
    registerAgent(db, { name: 'agent-a' });
    claimTask(db, task.id, 'agent-a');
    failTask(db, task.id, 'oops');

    const failed = getTask(db, task.id);
    assert.equal(failed.status, 'failed');

    retryTask(db, task.id);
    const retried = getTask(db, task.id);
    assert.equal(retried.status, 'pending');
    assert.equal(retried.retry_count, 1);
  });
});
```

