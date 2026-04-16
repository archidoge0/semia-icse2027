---
name: memoria
description: Structured memory system for AI agents. Use when the user wants to store, recall, or search memories, manage session lifecycle (wake/sleep/checkpoint), sync to Notion, or when the user shares important information that should be remembered (facts, decisions, preferences, lessons, commitments, relationships, projects).
---

# Memoria

## Environment

Set the vault path so all commands work:

```bash
export MEMORIA_VAULT=~/memory
```

If not set, pass `-v ~/memory` on every command.

## Session Lifecycle

Run at the start and end of every session:

```bash
memoria wake                                          # start session, restore context
memoria checkpoint --working-on "<task>"               # mid-session save
memoria sleep "<summary>" --next "<next steps>"        # end session, write handoff
```

## Storing Memories

```bash
memoria remember <type> "<title>" --content "<details>"
memoria sync --push                                    # always sync after storing
```

Types: `fact`, `decision`, `preference`, `lesson`, `commitment`, `relationship`, `project`

### What to capture (proactively, without being asked)

| Signal | Type |
|--------|------|
| Human shares personal info (name, location, health, settings) | `fact` |
| A decision is made with reasoning | `decision` |
| Human says "I prefer / always / never..." | `preference` |
| An insight or lesson emerges | `lesson` |
| A promise, goal, or deadline is set | `commitment` |
| A person is mentioned with context | `relationship` |
| An ongoing project is discussed | `project` |

**If in doubt, store it.** Better to have a memory you never look up than to forget something.

### Proactive capture triggers

Listen for these patterns and store immediately:

- "I always...", "I never...", "I prefer..." -> `preference`
- "Let's go with...", "We decided...", "The plan is..." -> `decision`
- "I learned that...", "Turns out...", "The trick is..." -> `lesson`
- "My name is...", "I take...", "I live in...", "I work at..." -> `fact`
- "I need to...", "I promised...", "By next week..." -> `commitment`
- "Talk to Alice about...", "Bob said..." -> `relationship`
- "We're building...", "The project is..." -> `project`

### Examples

```bash
memoria remember fact "Human lives in Tokyo" --content "Mentioned during onboarding"
memoria remember preference "No emojis in code" --content "Explicitly requested"
memoria remember decision "Use Fly.io" --content "Chosen over Vercel for APAC latency"
memoria sync --push
```

## Searching

Before making decisions or giving advice, check existing memories:

```bash
memoria search "<query>"
```

## Other Commands

```bash
memoria store <category> "<title>" --content "<body>"  # store in explicit category
memoria list [category]                                 # list documents
memoria get <id>                                        # get specific document
memoria status                                          # vault stats + session state
memoria sync --pull                                     # pull Notion changes to local
```

## Notion Setup

One-time configuration:

```bash
memoria setup-notion --token <token> --page <page-id>
```

After setup, always run `memoria sync --push` after storing memories.

## [Additional Markdown]

### INSTRUCTIONS.md

# Memoria -- Usage Instructions

Structured memory system for AI agents. Local markdown vault with two-way Notion sync.

---

## 1. Installation

```bash
npm install -g @kitakitsune/memoria
```

Verify the install:

```bash
memoria --version
```

### Requirements

- Node.js 18 or later

---

## 2. Initialize a Vault

Create a new vault directory with category folders and configuration:

```bash
memoria init ~/memory --name my-brain
```

This creates the following structure:

```
~/memory/
  .memoria.json           # vault configuration
  decisions/
  preferences/
  lessons/
  facts/
  commitments/
  people/
  projects/
  inbox/
  sessions/
    handoffs/
  observations/
```

You can also set the `MEMORIA_VAULT` environment variable so commands find your vault automatically:

```bash
export MEMORIA_VAULT=~/memory
```

---

## 3. Storing Memories

### By type (recommended)

Use `remember` to store a typed memory. The type determines which category folder it goes into.

```bash
memoria remember <type> "<title>" --content "<body>" [--tags "tag1,tag2"]
```

Available types:

| Type           | Category folder | Use for                          |
|----------------|-----------------|----------------------------------|
| `fact`         | `facts/`        | Raw information, data points     |
| `decision`     | `decisions/`    | Choices made with reasoning      |
| `lesson`       | `lessons/`      | Insights, patterns learned       |
| `commitment`   | `commitments/`  | Promises, goals, obligations     |
| `preference`   | `preferences/`  | Likes, dislikes, preferences     |
| `relationship` | `people/`       | People, connections, dynamics    |
| `project`      | `projects/`     | Active work, ongoing efforts     |

Examples:

```bash
memoria remember decision "Use PostgreSQL" \
  --content "Chosen for JSONB support and reliability. Evaluated against MySQL and SQLite." \
  --tags "database,infrastructure"

memoria remember lesson "Cache invalidation" \
  --content "TTL-based expiry is simpler and more predictable than event-driven invalidation."

memoria remember fact "Node 22 LTS" \
  --content "Node.js 22 is the current LTS release as of 2026."

memoria remember commitment "Ship v2 by March" \
  --content "Committed to stakeholders for Q1 delivery."
```

### By explicit category

Use `store` to place a document in any category folder directly:

```bash
memoria store <category> "<title>" --content "<body>" [--tags "tag1,tag2"]
```

Example:

```bash
memoria store inbox "meeting-notes-feb" \
  --content "Discussed Q2 roadmap and hiring plan." \
  --tags "meetings,planning"
```

### Overwriting

By default, storing a document with the same title in the same category will fail. Add `--overwrite` to replace it:

```bash
memoria remember decision "Use PostgreSQL" \
  --content "Updated: switching to CockroachDB instead." \
  --overwrite
```

---

## 4. Retrieving Memories

### List all documents

```bash
memoria list
```

### List by category

```bash
memoria list decisions
memoria list lessons
```

### Filter by tag

```bash
memoria list --tags "database"
```

### Get a specific document

Use the path format `category/slug`:

```bash
memoria get decisions/use-postgresql
```

---

## 5. Searching

Full-text search across all documents using TF-IDF ranking:

```bash
memoria search "postgresql"
memoria search "cache invalidation"
```

Options:

```bash
# Limit results
memoria search "auth" --limit 5

# Filter by category
memoria search "token" --category decisions
```

---

## 6. Session Lifecycle

Sessions track what you are working on across agent interactions. The lifecycle is: **wake** -> **checkpoint** (repeat) -> **sleep**.

### Start a session

```bash
memoria wake
```

This loads recent handoffs and memories to restore context. If a session is already active, it will tell you.

### Save a checkpoint

Periodically save what you are working on:

```bash
memoria checkpoint --working-on "auth module" --focus "token refresh edge cases"
```

### End a session

Write a handoff document summarizing what was done and what comes next:

```bash
memoria sleep "Finished auth module planning" --next "Implement token refresh and deploy to staging"
```

The handoff is saved to `sessions/handoffs/YYYY-MM-DD.md` and will be shown on the next `wake`.

### Check status

```bash
memoria status
```

Shows vault stats, session state, and Notion connection status.

---

## 7. Notion Integration

Sync your local vault to Notion for a rich browsing and editing UI. Local files remain the source of truth.

### Step 1: Create a Notion integration

1. Go to [notion.so/my-integrations](https://www.notion.so/my-integrations).
2. Click "New integration".
3. Give it a name (e.g. "Memoria").
4. Copy the **Internal Integration Secret** (starts with `ntn_`).

### Step 2: Create a root page

1. Create a new page in Notion (e.g. "Memoria Vault").
2. Click the `...` menu in the top-right, then "Add connections", and select your integration.
3. Copy the page ID from the URL. It is the 32-character hex string after the workspace name:
   `https://notion.so/My-Page-`**`abc123def456...`**

### Step 3: Configure Memoria

```bash
memoria setup-notion --token ntn_your_token_here --page abc123def456789...
```

This enables **auto-sync**: every `memoria remember` and `memoria store` call will automatically push to Notion after saving locally. No separate sync step needed.

### Auto-sync behavior

Once Notion is configured, `remember` and `store` save locally **and** push to Notion in one step. You can control this per-call:

```bash
# Force sync even if auto-sync is off
memoria remember fact "something" --content "..." --sync

# Skip sync for this one call
memoria remember fact "draft" --content "..." --no-sync
```

### Manual sync

For bulk operations or pulling Notion edits back to local:

```bash
# Push all local changes to Notion
memoria sync --push

# Pull Notion changes to local
memoria sync --pull

# Two-way sync (push then pull)
memoria sync

# Preview what would change
memoria sync --dry-run
```

### Sync behavior

| Scenario | Default behavior |
|----------|-----------------|
| `remember` / `store` with Notion configured | Auto-pushes to Notion |
| New local file | Created as a Notion page |
| Updated local file | Notion page updated |
| New Notion page | Pulled to local as markdown |
| Updated Notion page | Local file updated |
| Both sides changed | Local wins (use `--prefer-notion` to override) |
| Local file deleted | Notion page kept (use `--delete-remote` to remove) |

### Notion data model

- One **Notion database** is created per category (decisions, lessons, facts, etc.) under your root page.
- Each document becomes a **Notion page** in the corresponding database.
- Frontmatter fields map to database properties:

| Frontmatter | Notion property | Type |
|-------------|----------------|------|
| `title`     | Title          | Title |
| `type`      | Type           | Select |
| `tags`      | Tags           | Multi-select |
| `created`   | Created        | Date |
| `updated`   | Updated        | Date |

- The markdown body is converted to Notion blocks (paragraphs, headings, lists, code blocks, quotes, dividers).

---

## 8. Agent Integration

Add the following block to your `AGENTS.md`, `.cursorrules`, or system prompt. It tells an AI agent how to use Memoria, what to capture, and when to do it.

```markdown
## Memoria

- Set `MEMORIA_VAULT=~/memory` (or pass `-v ~/memory` on every command).
- Run `memoria wake` at session start to restore context.
- Run `memoria checkpoint --working-on "<task>"` during long tasks.
- Run `memoria sleep "<summary>" --next "<next steps>"` before ending.
- Before complex decisions, run `memoria search "<query>"` first.
- Store important information immediately -- do not wait to be asked:
  - Facts the human shares (name, location, health, settings, credentials context)
  - Decisions made and why
  - Preferences expressed ("I prefer...", "I always...", "I never...")
  - Lessons learned from mistakes or discoveries
  - Commitments, goals, or deadlines
  - People mentioned with context
  - Projects being worked on
  - Use: `memoria remember <type> "<title>" --content "<details>"`
  - Types: `fact`, `decision`, `preference`, `lesson`, `commitment`, `relationship`, `project`
- After storing, always sync: `memoria sync --push`
- If in doubt whether something is worth storing, store it.

### Proactive capture triggers

Listen for these patterns and store immediately:

- "I always...", "I never...", "I prefer..." -> `preference`
- "Let's go with...", "We decided...", "The plan is..." -> `decision`
- "I learned that...", "Turns out...", "The trick is..." -> `lesson`
- "My name is...", "I take...", "I live in...", "I work at..." -> `fact`
- "I need to...", "I promised...", "By next week..." -> `commitment`
- "Talk to Alice about...", "Bob said..." -> `relationship`
- "We're building...", "The project is..." -> `project`
```

---

## 9. Document Format

Every document is a markdown file with YAML frontmatter:

```markdown
---
title: Use PostgreSQL
type: decision
tags:
  - database
  - infrastructure
created: 2026-02-21T10:00:00Z
updated: 2026-02-21T10:00:00Z
---
Chosen for JSONB support and reliability. Evaluated against MySQL and SQLite.
```

The filename is a slug of the title (e.g. `use-postgresql.md`) stored in the category folder.

---

## 10. CLI Quick Reference

```
memoria init <path> [--name <name>]              Initialize a vault
memoria remember <type> <title> [options]         Store typed memory (auto-syncs)
memoria store <category> <title> [options]        Store in category (auto-syncs)
memoria search <query> [options]                  Search documents
memoria list [category] [--tags <t>]              List documents
memoria get <id>                                  Get a document
memoria wake                                      Start session
memoria sleep <summary> [--next <steps>]          End session
memoria checkpoint [--working-on <t>]             Mid-session save
memoria status                                    Vault info
memoria setup-notion --token <t> --page <id>      Configure Notion + enable auto-sync
memoria sync [--push] [--pull] [--dry-run]        Manual sync with Notion
memoria --version                                 Show version
memoria --help                                    Show help
```

Global options available on most commands:

- `-v, --vault <path>` -- specify vault path (overrides `MEMORIA_VAULT`)
- `--sync` -- force push to Notion after this operation
- `--no-sync` -- skip auto-sync for this operation

### README.md

# Memoria

<img width="1998" height="594" alt="ascii-art-text (1)" src="https://github.com/user-attachments/assets/f8385d93-f222-4bc8-b454-0b8829f4d870" />


Structured memory system for AI agents with local markdown vault and two-way Notion sync.

> Local-first. Markdown-first. Notion-synced.

## Requirements

- Node.js 18+

## Install

```bash
npm install -g @kitakitsune/memoria
```

Or run locally:

```bash
git clone <repo-url>
cd memoria
npm install
npm run build
```

## Quick Start

```bash
# Initialize a vault
memoria init ~/memory --name my-brain

# Store memories
memoria remember decision "Use PostgreSQL" --content "Chosen for JSONB and reliability"
memoria remember lesson "Cache invalidation" --content "TTL-based is simpler than event-driven"
memoria store inbox "meeting-notes" --content "Discussed Q2 roadmap" --tags "meetings,planning"

# Search
memoria search "postgresql"

# List documents
memoria list
memoria list decisions

# Session lifecycle
memoria wake
memoria checkpoint --working-on "auth module" --focus "token refresh"
memoria sleep "finished auth module" --next "deploy to staging"

# Check vault status
memoria status
```

## Notion Integration

Memoria syncs your local vault to Notion, giving you a rich UI for browsing and editing memories while keeping local markdown files as the source of truth.

### Setup

1. Create a [Notion integration](https://www.notion.so/my-integrations) and copy the token.
2. Create a root page in Notion and share it with your integration.
3. Copy the page ID from the URL (the 32-character hex string).

```bash
memoria setup-notion --token ntn_your_token_here --page abc123def456...
```

### Sync

```bash
# Push local changes to Notion
memoria sync --push

# Pull Notion changes to local
memoria sync --pull

# Two-way sync (default)
memoria sync

# Preview changes without modifying anything
memoria sync --dry-run

# On conflict, prefer Notion's version over local
memoria sync --pull --prefer-notion
```

### How Sync Works

- **Push**: Local documents are compared against the last sync state. New or updated files are created/updated in Notion.
- **Pull**: Notion databases are queried for pages modified since the last sync. Changes are written back to local markdown.
- **Conflicts**: When both sides have changed, local is preferred by default. Use `--prefer-notion` to override.
- **Databases**: One Notion database is created per category (decisions, lessons, facts, etc.) under the root page.

## CLI Reference

| Command | Description |
|---------|-------------|
| `memoria init <path>` | Initialize a new vault |
| `memoria remember <type> <title>` | Store a typed memory |
| `memoria store <category> <title>` | Store in explicit category |
| `memoria search <query>` | Search by text query |
| `memoria list [category]` | List documents |
| `memoria get <id>` | Retrieve a document |
| `memoria wake` | Start a session |
| `memoria sleep <summary>` | End session with handoff |
| `memoria checkpoint` | Mid-session snapshot |
| `memoria status` | Vault stats and session state |
| `memoria setup-notion` | Configure Notion integration |
| `memoria sync` | Sync with Notion |

### Memory Types

Used with `memoria remember <type>`:

- `fact` -- raw information, data points
- `decision` -- choices made with reasoning
- `lesson` -- insights, patterns learned
- `commitment` -- promises, goals, obligations
- `preference` -- likes, dislikes, how you want things
- `relationship` -- people, connections
- `project` -- active work, ongoing efforts

Each type maps to a category folder in the vault.

## Vault Structure

```
~/memory/
  .memoria.json           # vault configuration
  .sync-state.json        # Notion sync tracking
  decisions/
    use-postgresql.md
  lessons/
    cache-invalidation.md
  facts/
    ...
  sessions/
    current.md            # active session state
    handoffs/
      2026-02-21.md       # session handoff documents
```

Each document uses YAML frontmatter:

```markdown
---
title: Use PostgreSQL
type: decision
tags:
  - database
  - infrastructure
created: 2026-02-21T10:00:00Z
updated: 2026-02-21T10:00:00Z
---
Chosen for JSONB support and reliability. Evaluated against MySQL and SQLite.
```

## AGENTS.md Integration

Add these to your agent's instructions for session-aware, proactive memory:

```markdown
## Memoria

- Set `MEMORIA_VAULT=~/memory` (or pass `-v ~/memory` on every command).
- Run `memoria wake` at session start to restore context.
- Run `memoria checkpoint --working-on "<task>"` during long tasks.
- Run `memoria sleep "<summary>" --next "<next steps>"` before ending.
- Before complex decisions, run `memoria search "<query>"` first.
- Store important information immediately -- do not wait to be asked:
  - Facts the human shares (name, location, health, settings, credentials context)
  - Decisions made and why
  - Preferences expressed ("I prefer...", "I always...", "I never...")
  - Lessons learned from mistakes or discoveries
  - Commitments, goals, or deadlines
  - People mentioned with context
  - Projects being worked on
  - Use: `memoria remember <type> "<title>" --content "<details>"`
  - Types: `fact`, `decision`, `preference`, `lesson`, `commitment`, `relationship`, `project`
- After storing, always sync: `memoria sync --push`
- If in doubt whether something is worth storing, store it.
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kitakitsune0x",
  "slug": "memoria",
  "displayName": "Memoria",
  "latest": {
    "version": "0.2.1",
    "publishedAt": 1771649824441,
    "commit": "https://github.com/openclaw/skills/commit/1d7b1fe24823d9773b341e9f043488f990c01418"
  },
  "history": []
}
```

### bin/memoria.js

```javascript
#!/usr/bin/env node
import { run } from '../dist/cli/index.js';
run().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
```

### package.json

```json
{
  "name": "@kitakitsune/memoria",
  "version": "0.1.1",
  "description": "Structured memory system for AI agents with local markdown vault and Notion sync",
  "type": "module",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.js"
    }
  },
  "bin": {
    "memoria": "bin/memoria.js"
  },
  "files": [
    "dist",
    "bin"
  ],
  "scripts": {
    "build": "tsup src/index.ts src/cli/index.ts --format esm --dts --clean",
    "dev": "tsup src/index.ts src/cli/index.ts --format esm --dts --watch",
    "test": "vitest run",
    "typecheck": "tsc --noEmit",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "ai-agent",
    "memory",
    "notion",
    "markdown",
    "knowledge-management",
    "llm",
    "agent-memory"
  ],
  "license": "MIT",
  "publishConfig": {
    "registry": "https://registry.npmjs.org/",
    "access": "public"
  },
  "engines": {
    "node": ">=18"
  },
  "dependencies": {
    "@notionhq/client": "^2.2.15",
    "chalk": "^5.3.0",
    "commander": "^12.0.0",
    "glob": "^10.3.10",
    "gray-matter": "^4.0.3",
    "natural": "^6.10.4"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "tsup": "^8.0.1",
    "typescript": "^5.3.3",
    "vitest": "^1.2.0"
  }
}
```

### src/cli/index.ts

```typescript
import { Command } from 'commander';
import { initCommand } from '../commands/init.js';
import { storeCommand } from '../commands/store.js';
import { rememberCommand } from '../commands/remember.js';
import { listCommand } from '../commands/list.js';
import { getCommand } from '../commands/get.js';
import { searchCommand } from '../commands/search.js';
import { wakeCommand } from '../commands/wake.js';
import { sleepCommand } from '../commands/sleep.js';
import { checkpointCommand } from '../commands/checkpoint.js';
import { statusCommand } from '../commands/status.js';
import { setupNotionCommand } from '../commands/setup-notion.js';
import { syncCommand } from '../commands/sync.js';

export function createProgram(): Command {
  const program = new Command();

  program
    .name('memoria')
    .description('Structured memory system for AI agents with Notion sync')
    .version('0.1.0');

  program
    .command('init <path>')
    .description('Initialize a new Memoria vault')
    .option('-n, --name <name>', 'Vault name')
    .action(initCommand);

  program
    .command('store <category> <title>')
    .description('Store a document in an explicit category')
    .option('-c, --content <content>', 'Document content')
    .option('-t, --tags <tags>', 'Comma-separated tags')
    .option('-v, --vault <path>', 'Vault path')
    .option('--overwrite', 'Overwrite existing document')
    .option('--sync', 'Push to Notion after storing')
    .option('--no-sync', 'Skip auto-sync even if enabled')
    .action(storeCommand);

  program
    .command('remember <type> <title>')
    .description('Store a typed memory (fact, decision, lesson, etc.)')
    .option('-c, --content <content>', 'Memory content')
    .option('-t, --tags <tags>', 'Comma-separated tags')
    .option('-v, --vault <path>', 'Vault path')
    .option('--overwrite', 'Overwrite existing document')
    .option('--sync', 'Push to Notion after storing')
    .option('--no-sync', 'Skip auto-sync even if enabled')
    .action(rememberCommand);

  program
    .command('list [category]')
    .description('List documents in the vault')
    .option('-t, --tags <tags>', 'Filter by comma-separated tags')
    .option('-v, --vault <path>', 'Vault path')
    .action(listCommand);

  program
    .command('get <id>')
    .description('Get a specific document by ID (category/slug)')
    .option('-v, --vault <path>', 'Vault path')
    .action(getCommand);

  program
    .command('search <query>')
    .description('Search documents by text query')
    .option('--category <category>', 'Filter by category')
    .option('-l, --limit <n>', 'Max results', '10')
    .option('-v, --vault <path>', 'Vault path')
    .action(searchCommand);

  program
    .command('wake')
    .description('Start a new session, load recent context')
    .option('-v, --vault <path>', 'Vault path')
    .action(wakeCommand);

  program
    .command('sleep <summary>')
    .description('End the current session with a handoff summary')
    .option('--next <steps>', 'Next steps for the following session')
    .option('-v, --vault <path>', 'Vault path')
    .action(sleepCommand);

  program
    .command('checkpoint')
    .description('Save a mid-session checkpoint')
    .option('--working-on <task>', 'What you are working on')
    .option('--focus <focus>', 'Current focus area')
    .option('-v, --vault <path>', 'Vault path')
    .action(checkpointCommand);

  program
    .command('status')
    .description('Show vault stats and session state')
    .option('-v, --vault <path>', 'Vault path')
    .action(statusCommand);

  program
    .command('setup-notion')
    .description('Configure Notion integration')
    .requiredOption('--token <token>', 'Notion integration token')
    .requiredOption('--page <pageId>', 'Root Notion page ID')
    .option('-v, --vault <path>', 'Vault path')
    .action(setupNotionCommand);

  program
    .command('sync')
    .description('Sync vault with Notion (push and/or pull)')
    .option('--push', 'Push local changes to Notion')
    .option('--pull', 'Pull Notion changes to local')
    .option('--prefer-notion', 'On conflict, prefer Notion version')
    .option('--dry-run', 'Show what would change without modifying anything')
    .option('-v, --vault <path>', 'Vault path')
    .action(syncCommand);

  return program;
}

export async function run(): Promise<void> {
  const program = createProgram();
  await program.parseAsync(process.argv);
}
```

### src/commands/checkpoint.ts

```typescript
import chalk from 'chalk';
import { resolveVault } from '../lib/vault.js';
import { getSession, updateCheckpoint } from '../lib/session.js';

export async function checkpointCommand(
  options: { workingOn?: string; focus?: string; vault?: string },
): Promise<void> {
  const config = await resolveVault(options.vault);
  const session = await getSession(config.path);

  if (session.state !== 'active') {
    console.log(chalk.yellow('No active session. Run "memoria wake" first.'));
    return;
  }

  const updated = await updateCheckpoint(
    config.path,
    options.workingOn,
    options.focus,
  );

  console.log(chalk.green('Checkpoint saved.'));
  if (updated.workingOn) {
    console.log(chalk.dim(`Working on: ${updated.workingOn}`));
  }
  if (updated.focus) {
    console.log(chalk.dim(`Focus: ${updated.focus}`));
  }
  console.log(chalk.dim(`Time: ${updated.lastCheckpoint}`));
}
```

### src/commands/get.ts

```typescript
import chalk from 'chalk';
import { resolveVault, getDocument } from '../lib/vault.js';

export async function getCommand(
  id: string,
  options: { vault?: string },
): Promise<void> {
  const config = await resolveVault(options.vault);

  try {
    const doc = await getDocument(config.path, id);
    console.log(chalk.bold(doc.title));
    console.log(chalk.dim(`Category: ${doc.category} | Created: ${doc.created}`));
    if (doc.tags.length > 0) {
      console.log(chalk.dim(`Tags: ${doc.tags.join(', ')}`));
    }
    console.log();
    console.log(doc.content);
  } catch {
    console.log(chalk.red(`Document not found: ${id}`));
    process.exit(1);
  }
}
```

### src/commands/init.ts

```typescript
import { resolve } from 'node:path';
import chalk from 'chalk';
import { initVault } from '../lib/vault.js';
import { configExists } from '../lib/config.js';

export async function initCommand(
  targetPath: string,
  options: { name?: string },
): Promise<void> {
  const vaultPath = resolve(targetPath);
  const name = options.name || targetPath.split('/').pop() || 'memoria';

  if (await configExists(vaultPath)) {
    console.log(chalk.yellow(`Vault already exists at ${vaultPath}`));
    return;
  }

  const config = await initVault(vaultPath, name);
  console.log(chalk.green(`Initialized Memoria vault "${config.name}" at ${vaultPath}`));
  console.log(chalk.dim(`Categories: ${config.categories.join(', ')}`));
}
```

### src/commands/list.ts

```typescript
import chalk from 'chalk';
import { resolveVault, listDocuments } from '../lib/vault.js';

export async function listCommand(
  category: string | undefined,
  options: { tags?: string; vault?: string },
): Promise<void> {
  const config = await resolveVault(options.vault);
  let docs = await listDocuments(config.path, category);

  if (options.tags) {
    const filterTags = options.tags.split(',').map((t) => t.trim().toLowerCase());
    docs = docs.filter((doc) =>
      filterTags.some((ft) => doc.tags.map((t) => t.toLowerCase()).includes(ft)),
    );
  }

  if (docs.length === 0) {
    console.log(chalk.dim('No documents found.'));
    return;
  }

  console.log(chalk.bold(`${docs.length} document(s):\n`));
  for (const doc of docs) {
    const tags = doc.tags.length > 0 ? chalk.dim(` [${doc.tags.join(', ')}]`) : '';
    console.log(`  ${chalk.cyan(doc.category)}/${chalk.white(doc.title)}${tags}`);
  }
}
```

### src/commands/remember.ts

```typescript
import chalk from 'chalk';
import { resolveVault, storeDocument } from '../lib/vault.js';
import { autoSyncIfEnabled } from '../lib/auto-sync.js';
import { MEMORY_TYPES, TYPE_TO_CATEGORY } from '../types.js';
import type { MemoryType } from '../types.js';

export async function rememberCommand(
  type: string,
  title: string,
  options: {
    content?: string;
    tags?: string;
    vault?: string;
    overwrite?: boolean;
    sync?: boolean;
    noSync?: boolean;
  },
): Promise<void> {
  if (!MEMORY_TYPES.includes(type as MemoryType)) {
    console.log(chalk.red(`Invalid memory type: "${type}"`));
    console.log(chalk.dim(`Valid types: ${MEMORY_TYPES.join(', ')}`));
    process.exit(1);
  }

  const memType = type as MemoryType;
  const category = TYPE_TO_CATEGORY[memType];
  const config = await resolveVault(options.vault);
  const tags = options.tags ? options.tags.split(',').map((t) => t.trim()) : [];

  const doc = await storeDocument(config.path, {
    category,
    title,
    content: options.content || '',
    frontmatter: { type: memType, ...(tags.length > 0 ? { tags } : {}) },
    overwrite: options.overwrite,
  });

  console.log(chalk.green(`Remembered ${memType}: ${doc.title}`));
  console.log(chalk.dim(`Stored in: ${doc.path}`));

  const syncFlag = options.noSync ? false : options.sync;
  await autoSyncIfEnabled(config, syncFlag);
}
```

### src/commands/search.ts

```typescript
import chalk from 'chalk';
import { resolveVault, listDocuments } from '../lib/vault.js';
import { searchDocuments } from '../lib/search.js';

export async function searchCommand(
  query: string,
  options: { category?: string; limit?: string; vault?: string },
): Promise<void> {
  const config = await resolveVault(options.vault);
  const docs = await listDocuments(config.path);
  const limit = options.limit ? parseInt(options.limit, 10) : 10;

  const results = searchDocuments(docs, query, {
    limit,
    category: options.category,
  });

  if (results.length === 0) {
    console.log(chalk.dim(`No results for "${query}"`));
    return;
  }

  console.log(chalk.bold(`${results.length} result(s) for "${query}":\n`));
  for (const result of results) {
    const score = (result.score * 100).toFixed(0);
    console.log(
      `  ${chalk.cyan(result.document.category)}/${chalk.white(result.document.title)} ${chalk.dim(`(${score}%)`)}`,
    );
    console.log(chalk.dim(`    ${result.snippet}`));
    console.log();
  }
}
```

### src/commands/setup-notion.ts

```typescript
import chalk from 'chalk';
import { resolveVault } from '../lib/vault.js';
import { writeConfig } from '../lib/config.js';
import { createNotionClient } from '../lib/notion-client.js';

export async function setupNotionCommand(
  options: { token: string; page: string; vault?: string },
): Promise<void> {
  if (!options.token || !options.page) {
    console.log(chalk.red('Both --token and --page are required.'));
    console.log(chalk.dim('Usage: memoria setup-notion --token <token> --page <root-page-id>'));
    process.exit(1);
  }

  const config = await resolveVault(options.vault);

  const client = createNotionClient(options.token);
  try {
    await client.pages.retrieve({ page_id: options.page });
  } catch (err) {
    console.log(chalk.red('Failed to access Notion page. Check your token and page ID.'));
    console.log(chalk.dim(err instanceof Error ? err.message : String(err)));
    process.exit(1);
  }

  config.notion = {
    token: options.token,
    rootPageId: options.page,
  };
  config.autoSync = true;

  await writeConfig(config);
  console.log(chalk.green('Notion integration configured.'));
  console.log(chalk.dim(`Root page: ${options.page}`));
  console.log(chalk.dim('Auto-sync enabled. Memories will push to Notion automatically.'));
  console.log(chalk.dim('Disable with: memoria config --no-auto-sync'));
}
```

### src/commands/sleep.ts

```typescript
import chalk from 'chalk';
import { resolveVault } from '../lib/vault.js';
import { getSession, endSession } from '../lib/session.js';

export async function sleepCommand(
  summary: string,
  options: { next?: string; vault?: string },
): Promise<void> {
  const config = await resolveVault(options.vault);
  const session = await getSession(config.path);

  if (session.state !== 'active') {
    console.log(chalk.yellow('No active session. Run "memoria wake" first.'));
    return;
  }

  const handoff = await endSession(config.path, summary, options.next);

  console.log(chalk.green('Session ended. Handoff saved.'));
  console.log(chalk.dim(`Summary: ${summary}`));
  if (options.next) {
    console.log(chalk.dim(`Next steps: ${options.next}`));
  }
  console.log(chalk.dim(`Handoff: sessions/handoffs/${handoff.created.slice(0, 10)}.md`));
}
```

### src/commands/status.ts

```typescript
import chalk from 'chalk';
import { resolveVault, listDocuments } from '../lib/vault.js';
import { getSession } from '../lib/session.js';

export async function statusCommand(
  options: { vault?: string },
): Promise<void> {
  const config = await resolveVault(options.vault);
  const session = await getSession(config.path);
  const docs = await listDocuments(config.path);

  console.log(chalk.bold(`Memoria: ${config.name}\n`));
  console.log(`  Path:       ${config.path}`);
  console.log(`  Documents:  ${docs.length}`);
  console.log(`  Categories: ${config.categories.length}`);
  console.log(`  Session:    ${session.state === 'active' ? chalk.green('active') : chalk.dim('idle')}`);

  if (session.state === 'active') {
    if (session.startedAt) {
      console.log(`  Started:    ${session.startedAt}`);
    }
    if (session.workingOn) {
      console.log(`  Working on: ${session.workingOn}`);
    }
    if (session.focus) {
      console.log(`  Focus:      ${session.focus}`);
    }
    if (session.lastCheckpoint) {
      console.log(`  Checkpoint: ${session.lastCheckpoint}`);
    }
  }

  if (docs.length > 0) {
    const byCat: Record<string, number> = {};
    for (const doc of docs) {
      byCat[doc.category] = (byCat[doc.category] || 0) + 1;
    }
    console.log(chalk.bold('\n  By category:'));
    for (const [cat, count] of Object.entries(byCat).sort((a, b) => b[1] - a[1])) {
      console.log(`    ${chalk.cyan(cat)}: ${count}`);
    }
  }

  if (config.notion) {
    console.log(chalk.bold('\n  Notion:'));
    console.log(`    Connected: ${chalk.green('yes')}`);
    console.log(`    Root page: ${config.notion.rootPageId}`);
  } else {
    console.log(chalk.dim('\n  Notion: not configured'));
  }
}
```

### src/commands/store.ts

```typescript
import chalk from 'chalk';
import { resolveVault, storeDocument } from '../lib/vault.js';
import { autoSyncIfEnabled } from '../lib/auto-sync.js';

export async function storeCommand(
  category: string,
  title: string,
  options: {
    content?: string;
    tags?: string;
    vault?: string;
    overwrite?: boolean;
    sync?: boolean;
    noSync?: boolean;
  },
): Promise<void> {
  const config = await resolveVault(options.vault);
  const tags = options.tags ? options.tags.split(',').map((t) => t.trim()) : [];

  const doc = await storeDocument(config.path, {
    category,
    title,
    content: options.content || '',
    frontmatter: tags.length > 0 ? { tags } : undefined,
    overwrite: options.overwrite,
  });

  console.log(chalk.green(`Stored: ${doc.path}`));
  console.log(chalk.dim(`Category: ${doc.category} | Title: ${doc.title}`));

  const syncFlag = options.noSync ? false : options.sync;
  await autoSyncIfEnabled(config, syncFlag);
}
```

### src/commands/sync.ts

```typescript
import chalk from 'chalk';
import { resolveVault } from '../lib/vault.js';
import { createNotionClient } from '../lib/notion-client.js';
import { pushToNotion, pullFromNotion } from '../lib/notion-sync.js';
import type { SyncReport } from '../lib/notion-sync.js';

export async function syncCommand(
  options: {
    push?: boolean;
    pull?: boolean;
    preferNotion?: boolean;
    dryRun?: boolean;
    vault?: string;
  },
): Promise<void> {
  const config = await resolveVault(options.vault);

  if (!config.notion) {
    console.log(chalk.red('Notion not configured. Run "memoria setup-notion" first.'));
    process.exit(1);
  }

  const client = createNotionClient(config.notion.token);
  const doPush = options.push || (!options.push && !options.pull);
  const doPull = options.pull || (!options.push && !options.pull);

  if (options.dryRun) {
    console.log(chalk.dim('Dry run mode -- no changes will be made.\n'));
  }

  if (doPush) {
    console.log(chalk.bold('Pushing to Notion...'));
    const report = await pushToNotion(client, config, { dryRun: options.dryRun });
    printReport('Push', report);
  }

  if (doPull) {
    console.log(chalk.bold('Pulling from Notion...'));
    const report = await pullFromNotion(client, config, {
      preferNotion: options.preferNotion,
      dryRun: options.dryRun,
    });
    printReport('Pull', report);
  }
}

function printReport(direction: string, report: SyncReport): void {
  if (report.pushed.length > 0) {
    console.log(chalk.green(`  ${direction}: ${report.pushed.length} pushed`));
  }
  if (report.pulled.length > 0) {
    console.log(chalk.green(`  ${direction}: ${report.pulled.length} pulled`));
  }
  if (report.conflicts.length > 0) {
    console.log(chalk.yellow(`  ${direction}: ${report.conflicts.length} conflict(s) (local preferred)`));
    for (const c of report.conflicts) {
      console.log(chalk.dim(`    - ${c}`));
    }
  }
  if (report.errors.length > 0) {
    console.log(chalk.red(`  ${direction}: ${report.errors.length} error(s)`));
    for (const e of report.errors) {
      console.log(chalk.dim(`    - ${e}`));
    }
  }
  if (
    report.pushed.length === 0 &&
    report.pulled.length === 0 &&
    report.conflicts.length === 0 &&
    report.errors.length === 0
  ) {
    console.log(chalk.dim(`  ${direction}: everything up to date`));
  }
  console.log();
}
```

### src/commands/wake.ts

```typescript
import chalk from 'chalk';
import { resolveVault, listDocuments } from '../lib/vault.js';
import { getSession, startSession, getRecentHandoffs } from '../lib/session.js';

export async function wakeCommand(
  options: { vault?: string },
): Promise<void> {
  const config = await resolveVault(options.vault);
  const session = await getSession(config.path);

  if (session.state === 'active') {
    console.log(chalk.yellow('Session already active.'));
    console.log(chalk.dim(`Started: ${session.startedAt}`));
    if (session.workingOn) {
      console.log(chalk.dim(`Working on: ${session.workingOn}`));
    }
    return;
  }

  await startSession(config.path);
  console.log(chalk.green(`Memoria vault "${config.name}" is awake.\n`));

  const handoffs = await getRecentHandoffs(config.path);
  if (handoffs.length > 0) {
    console.log(chalk.bold('Recent handoffs:'));
    for (const h of handoffs) {
      console.log(chalk.dim(`  [${h.created.slice(0, 10)}]`));
      const lines = h.summary.split('\n').filter((l) => l.trim());
      for (const line of lines.slice(0, 3)) {
        console.log(`    ${line}`);
      }
    }
    console.log();
  }

  const docs = await listDocuments(config.path);
  const recent = docs
    .sort((a, b) => b.updated.localeCompare(a.updated))
    .slice(0, 5);

  if (recent.length > 0) {
    console.log(chalk.bold('Recent memories:'));
    for (const doc of recent) {
      console.log(`  ${chalk.cyan(doc.category)}/${chalk.white(doc.title)}`);
    }
  }
}
```

### src/index.ts

```typescript
export * from './types.js';
export { initVault, resolveVault, storeDocument, getDocument, listDocuments, deleteDocument } from './lib/vault.js';
export { readConfig, writeConfig } from './lib/config.js';
export { parseDocument, serializeDocument, slugify } from './lib/document.js';
export { searchDocuments } from './lib/search.js';
export { getSession, startSession, endSession, updateCheckpoint, getRecentHandoffs } from './lib/session.js';
export { createNotionClient } from './lib/notion-client.js';
export { markdownToBlocks, blocksToMarkdown } from './lib/notion-converter.js';
export { readSyncState, writeSyncState } from './lib/sync-state.js';
export { pushToNotion, pullFromNotion } from './lib/notion-sync.js';
export { autoSyncIfEnabled } from './lib/auto-sync.js';
```

### src/lib/auto-sync.ts

```typescript
import chalk from 'chalk';
import type { VaultConfig } from '../types.js';
import { createNotionClient } from './notion-client.js';
import { pushToNotion } from './notion-sync.js';

export async function autoSyncIfEnabled(
  config: VaultConfig,
  syncFlag?: boolean,
): Promise<void> {
  const shouldSync = syncFlag ?? config.autoSync ?? false;

  if (!shouldSync) return;
  if (!config.notion) return;

  try {
    const client = createNotionClient(config.notion.token);
    const report = await pushToNotion(client, config);

    if (report.pushed.length > 0) {
      console.log(chalk.dim(`Synced ${report.pushed.length} document(s) to Notion.`));
    }
    if (report.errors.length > 0) {
      console.log(chalk.yellow(`Sync warnings: ${report.errors.length} error(s)`));
      for (const e of report.errors) {
        console.log(chalk.dim(`  - ${e}`));
      }
    }
  } catch (err) {
    console.log(chalk.yellow(`Auto-sync failed: ${err instanceof Error ? err.message : String(err)}`));
  }
}
```

### src/lib/config.ts

```typescript
import { readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import type { VaultConfig } from '../types.js';

const CONFIG_FILE = '.memoria.json';

export function configPath(vaultPath: string): string {
  return join(vaultPath, CONFIG_FILE);
}

export async function readConfig(vaultPath: string): Promise<VaultConfig> {
  const raw = await readFile(configPath(vaultPath), 'utf-8');
  return JSON.parse(raw) as VaultConfig;
}

export async function writeConfig(config: VaultConfig): Promise<void> {
  const filePath = configPath(config.path);
  await writeFile(filePath, JSON.stringify(config, null, 2) + '\n', 'utf-8');
}

export async function configExists(vaultPath: string): Promise<boolean> {
  try {
    await readFile(configPath(vaultPath));
    return true;
  } catch {
    return false;
  }
}
```

### src/lib/document.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { parseDocument, serializeDocument, slugify } from './document.js';

describe('slugify', () => {
  it('converts title to slug', () => {
    expect(slugify('Use PostgreSQL')).toBe('use-postgresql');
  });

  it('strips special characters', () => {
    expect(slugify('Hello, World! #123')).toBe('hello-world-123');
  });

  it('trims leading/trailing dashes', () => {
    expect(slugify('--hello--')).toBe('hello');
  });
});

describe('parseDocument', () => {
  it('parses frontmatter and content', () => {
    const raw = `---
title: My Decision
type: decision
tags: [db, infra]
created: "2026-01-01T00:00:00Z"
updated: "2026-01-01T00:00:00Z"
---
We chose PostgreSQL.`;

    const doc = parseDocument(raw, 'decisions/my-decision.md', 'decisions');
    expect(doc.title).toBe('My Decision');
    expect(doc.category).toBe('decisions');
    expect(doc.tags).toEqual(['db', 'infra']);
    expect(doc.content).toBe('We chose PostgreSQL.');
    expect(doc.frontmatter.type).toBe('decision');
  });

  it('handles missing frontmatter gracefully', () => {
    const raw = 'Just plain content';
    const doc = parseDocument(raw, 'inbox/note.md', 'inbox');
    expect(doc.title).toBe('note');
    expect(doc.content).toBe('Just plain content');
    expect(doc.tags).toEqual([]);
  });
});

describe('serializeDocument', () => {
  it('serializes with frontmatter', () => {
    const raw = serializeDocument({
      title: 'Test',
      content: 'Hello world',
      type: 'fact',
      tags: ['test'],
    });

    expect(raw).toContain('title: Test');
    expect(raw).toContain('type: fact');
    expect(raw).toContain('Hello world');
    expect(raw).toContain('tags:');
  });

  it('includes created and updated timestamps', () => {
    const raw = serializeDocument({ title: 'T', content: '' });
    expect(raw).toContain('created:');
    expect(raw).toContain('updated:');
  });
});
```

### src/lib/document.ts

```typescript
import matter from 'gray-matter';
import type { MemDocument } from '../types.js';

export function parseDocument(
  raw: string,
  filePath: string,
  category: string,
): MemDocument {
  const { data, content } = matter(raw);
  const id = filePath.replace(/\.md$/, '');
  const tags: string[] = Array.isArray(data.tags) ? data.tags : [];
  const now = new Date().toISOString();

  return {
    id,
    path: filePath,
    category,
    title: (data.title as string) || id.split('/').pop() || id,
    content: content.trim(),
    frontmatter: data,
    tags,
    created: (data.created as string) || now,
    updated: (data.updated as string) || now,
  };
}

export function serializeDocument(doc: {
  title: string;
  content: string;
  frontmatter?: Record<string, unknown>;
  tags?: string[];
  type?: string;
}): string {
  const fm: Record<string, unknown> = {
    title: doc.title,
    ...doc.frontmatter,
  };
  if (doc.type) fm.type = doc.type;
  if (doc.tags && doc.tags.length > 0) fm.tags = doc.tags;

  const now = new Date().toISOString();
  if (!fm.created) fm.created = now;
  fm.updated = now;

  return matter.stringify(doc.content || '', fm);
}

export function slugify(text: string): string {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');
}
```

### src/lib/notion-client.ts

```typescript
import { Client } from '@notionhq/client';
import type {
  QueryDatabaseResponse,
  CreateDatabaseResponse,
  BlockObjectRequest,
} from '@notionhq/client/build/src/api-endpoints.js';

export interface NotionPage {
  id: string;
  title: string;
  properties: Record<string, unknown>;
  lastEditedTime: string;
}

export function createNotionClient(token: string): Client {
  return new Client({ auth: token });
}

export async function createCategoryDatabase(
  client: Client,
  parentPageId: string,
  categoryName: string,
): Promise<CreateDatabaseResponse> {
  return client.databases.create({
    parent: { type: 'page_id', page_id: parentPageId },
    title: [{ type: 'text', text: { content: categoryName } }],
    properties: {
      Title: { title: {} },
      Type: { select: { options: [] } },
      Tags: { multi_select: { options: [] } },
      Created: { date: {} },
      Updated: { date: {} },
    },
  });
}

export async function createNotionPage(
  client: Client,
  databaseId: string,
  title: string,
  properties: {
    type?: string;
    tags?: string[];
    created?: string;
    updated?: string;
  },
  children?: BlockObjectRequest[],
): Promise<{ id: string }> {
  const props: Record<string, unknown> = {
    Title: { title: [{ text: { content: title } }] },
  };

  if (properties.type) {
    props.Type = { select: { name: properties.type } };
  }
  if (properties.tags && properties.tags.length > 0) {
    props.Tags = {
      multi_select: properties.tags.map((t) => ({ name: t })),
    };
  }
  if (properties.created) {
    props.Created = { date: { start: properties.created } };
  }
  if (properties.updated) {
    props.Updated = { date: { start: properties.updated } };
  }

  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const result = await client.pages.create({
    parent: { database_id: databaseId },
    properties: props as any,
    children: children || [],
  });
  return { id: result.id };
}

export async function updateNotionPage(
  client: Client,
  pageId: string,
  properties: {
    title?: string;
    type?: string;
    tags?: string[];
    updated?: string;
  },
): Promise<void> {
  const props: Record<string, unknown> = {};

  if (properties.title) {
    props.Title = { title: [{ text: { content: properties.title } }] };
  }
  if (properties.type) {
    props.Type = { select: { name: properties.type } };
  }
  if (properties.tags) {
    props.Tags = {
      multi_select: properties.tags.map((t) => ({ name: t })),
    };
  }
  if (properties.updated) {
    props.Updated = { date: { start: properties.updated } };
  }

  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  await client.pages.update({
    page_id: pageId,
    properties: props as any,
  });
}

export async function replacePageContent(
  client: Client,
  pageId: string,
  children: BlockObjectRequest[],
): Promise<void> {
  const existing = await client.blocks.children.list({ block_id: pageId });
  for (const block of existing.results) {
    await client.blocks.delete({ block_id: block.id });
  }

  if (children.length > 0) {
    await client.blocks.children.append({
      block_id: pageId,
      children,
    });
  }
}

export async function queryDatabase(
  client: Client,
  databaseId: string,
  lastSyncAt?: string,
): Promise<QueryDatabaseResponse> {
  const filter = lastSyncAt
    ? {
        timestamp: 'last_edited_time' as const,
        last_edited_time: { after: lastSyncAt },
      }
    : undefined;

  return client.databases.query({
    database_id: databaseId,
    filter,
  });
}

export async function getPageBlocks(
  client: Client,
  pageId: string,
): Promise<unknown[]> {
  const blocks: unknown[] = [];
  let cursor: string | undefined;

  do {
    const response = await client.blocks.children.list({
      block_id: pageId,
      start_cursor: cursor,
    });
    blocks.push(...response.results);
    cursor = response.has_more ? response.next_cursor ?? undefined : undefined;
  } while (cursor);

  return blocks;
}
```

### src/lib/notion-converter.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { markdownToBlocks, blocksToMarkdown } from './notion-converter.js';

describe('markdownToBlocks', () => {
  it('converts headings', () => {
    const blocks = markdownToBlocks('# Title\n\n## Subtitle\n\n### Section');
    expect(blocks).toHaveLength(3);
    expect((blocks[0] as any).type).toBe('heading_1');
    expect((blocks[1] as any).type).toBe('heading_2');
    expect((blocks[2] as any).type).toBe('heading_3');
  });

  it('converts paragraphs', () => {
    const blocks = markdownToBlocks('Hello world');
    expect(blocks).toHaveLength(1);
    expect((blocks[0] as any).type).toBe('paragraph');
  });

  it('converts bullet lists', () => {
    const blocks = markdownToBlocks('- item one\n- item two');
    expect(blocks).toHaveLength(2);
    expect((blocks[0] as any).type).toBe('bulleted_list_item');
  });

  it('converts numbered lists', () => {
    const blocks = markdownToBlocks('1. first\n2. second');
    expect(blocks).toHaveLength(2);
    expect((blocks[0] as any).type).toBe('numbered_list_item');
  });

  it('converts code blocks', () => {
    const blocks = markdownToBlocks('```typescript\nconst x = 1;\n```');
    expect(blocks).toHaveLength(1);
    expect((blocks[0] as any).type).toBe('code');
  });

  it('converts blockquotes', () => {
    const blocks = markdownToBlocks('> A wise quote');
    expect(blocks).toHaveLength(1);
    expect((blocks[0] as any).type).toBe('quote');
  });

  it('converts dividers', () => {
    const blocks = markdownToBlocks('---');
    expect(blocks).toHaveLength(1);
    expect((blocks[0] as any).type).toBe('divider');
  });
});

describe('blocksToMarkdown', () => {
  it('converts blocks back to markdown', () => {
    const blocks = [
      { type: 'heading_1', heading_1: { rich_text: [{ type: 'text', text: { content: 'Title' } }] } },
      { type: 'paragraph', paragraph: { rich_text: [{ type: 'text', text: { content: 'Hello' } }] } },
      { type: 'bulleted_list_item', bulleted_list_item: { rich_text: [{ type: 'text', text: { content: 'item' } }] } },
    ];

    const md = blocksToMarkdown(blocks);
    expect(md).toContain('# Title');
    expect(md).toContain('Hello');
    expect(md).toContain('- item');
  });

  it('handles code blocks', () => {
    const blocks = [
      {
        type: 'code',
        code: {
          rich_text: [{ type: 'text', text: { content: 'const x = 1;' } }],
          language: 'typescript',
        },
      },
    ];

    const md = blocksToMarkdown(blocks);
    expect(md).toContain('```typescript');
    expect(md).toContain('const x = 1;');
    expect(md).toContain('```');
  });
});

describe('roundtrip', () => {
  it('preserves content through markdown -> blocks -> markdown', () => {
    const original = `# Hello

This is a paragraph.

- bullet one
- bullet two

> A quote

---

1. numbered
2. items`;

    const blocks = markdownToBlocks(original);
    const result = blocksToMarkdown(blocks);

    expect(result).toContain('# Hello');
    expect(result).toContain('This is a paragraph.');
    expect(result).toContain('- bullet one');
    expect(result).toContain('> A quote');
    expect(result).toContain('---');
    expect(result).toContain('1. numbered');
  });
});
```

### src/lib/notion-converter.ts

```typescript
import type { BlockObjectRequest } from '@notionhq/client/build/src/api-endpoints.js';

type RichTextItem = {
  type: 'text';
  text: { content: string; link?: { url: string } | null };
  annotations?: {
    bold?: boolean;
    italic?: boolean;
    strikethrough?: boolean;
    underline?: boolean;
    code?: boolean;
  };
};

export function markdownToBlocks(markdown: string): BlockObjectRequest[] {
  const lines = markdown.split('\n');
  const blocks: BlockObjectRequest[] = [];
  let i = 0;

  while (i < lines.length) {
    const line = lines[i];

    if (line.trim() === '') {
      i++;
      continue;
    }

    const h1 = line.match(/^# (.+)$/);
    if (h1) {
      blocks.push({
        object: 'block',
        type: 'heading_1',
        heading_1: { rich_text: parseInlineMarkdown(h1[1]) },
      } as BlockObjectRequest);
      i++;
      continue;
    }

    const h2 = line.match(/^## (.+)$/);
    if (h2) {
      blocks.push({
        object: 'block',
        type: 'heading_2',
        heading_2: { rich_text: parseInlineMarkdown(h2[1]) },
      } as BlockObjectRequest);
      i++;
      continue;
    }

    const h3 = line.match(/^### (.+)$/);
    if (h3) {
      blocks.push({
        object: 'block',
        type: 'heading_3',
        heading_3: { rich_text: parseInlineMarkdown(h3[1]) },
      } as BlockObjectRequest);
      i++;
      continue;
    }

    if (line.match(/^```/)) {
      const langMatch = line.match(/^```(\w*)$/);
      const language = langMatch?.[1] || 'plain text';
      const codeLines: string[] = [];
      i++;
      while (i < lines.length && !lines[i].match(/^```$/)) {
        codeLines.push(lines[i]);
        i++;
      }
      i++; // skip closing ```
      blocks.push({
        object: 'block',
        type: 'code',
        code: {
          rich_text: [{ type: 'text', text: { content: codeLines.join('\n') } }],
          language: mapLanguage(language),
        },
      } as BlockObjectRequest);
      continue;
    }

    if (line.match(/^> /)) {
      const quoteLines: string[] = [];
      while (i < lines.length && lines[i].match(/^> /)) {
        quoteLines.push(lines[i].replace(/^> /, ''));
        i++;
      }
      blocks.push({
        object: 'block',
        type: 'quote',
        quote: { rich_text: parseInlineMarkdown(quoteLines.join('\n')) },
      } as BlockObjectRequest);
      continue;
    }

    if (line.match(/^[-*] /)) {
      blocks.push({
        object: 'block',
        type: 'bulleted_list_item',
        bulleted_list_item: { rich_text: parseInlineMarkdown(line.replace(/^[-*] /, '')) },
      } as BlockObjectRequest);
      i++;
      continue;
    }

    const numMatch = line.match(/^\d+\. (.+)$/);
    if (numMatch) {
      blocks.push({
        object: 'block',
        type: 'numbered_list_item',
        numbered_list_item: { rich_text: parseInlineMarkdown(numMatch[1]) },
      } as BlockObjectRequest);
      i++;
      continue;
    }

    if (line.match(/^(-{3,}|_{3,}|\*{3,})$/)) {
      blocks.push({
        object: 'block',
        type: 'divider',
        divider: {},
      } as BlockObjectRequest);
      i++;
      continue;
    }

    blocks.push({
      object: 'block',
      type: 'paragraph',
      paragraph: { rich_text: parseInlineMarkdown(line) },
    } as BlockObjectRequest);
    i++;
  }

  return blocks;
}

export function blocksToMarkdown(blocks: unknown[]): string {
  const lines: string[] = [];

  for (const block of blocks) {
    const b = block as Record<string, unknown>;
    const type = b.type as string;

    switch (type) {
      case 'paragraph':
        lines.push(richTextToMarkdown(getBlockRichText(b, 'paragraph')));
        lines.push('');
        break;
      case 'heading_1':
        lines.push(`# ${richTextToMarkdown(getBlockRichText(b, 'heading_1'))}`);
        lines.push('');
        break;
      case 'heading_2':
        lines.push(`## ${richTextToMarkdown(getBlockRichText(b, 'heading_2'))}`);
        lines.push('');
        break;
      case 'heading_3':
        lines.push(`### ${richTextToMarkdown(getBlockRichText(b, 'heading_3'))}`);
        lines.push('');
        break;
      case 'bulleted_list_item':
        lines.push(`- ${richTextToMarkdown(getBlockRichText(b, 'bulleted_list_item'))}`);
        break;
      case 'numbered_list_item':
        lines.push(`1. ${richTextToMarkdown(getBlockRichText(b, 'numbered_list_item'))}`);
        break;
      case 'code': {
        const codeData = b.code as Record<string, unknown>;
        const lang = (codeData.language as string) || '';
        const text = richTextToMarkdown(
          (codeData.rich_text as RichTextItem[]) || [],
        );
        lines.push(`\`\`\`${lang}`);
        lines.push(text);
        lines.push('```');
        lines.push('');
        break;
      }
      case 'quote':
        lines.push(
          richTextToMarkdown(getBlockRichText(b, 'quote'))
            .split('\n')
            .map((l) => `> ${l}`)
            .join('\n'),
        );
        lines.push('');
        break;
      case 'divider':
        lines.push('---');
        lines.push('');
        break;
      default:
        break;
    }
  }

  return lines.join('\n').trim();
}

function getBlockRichText(
  block: Record<string, unknown>,
  type: string,
): RichTextItem[] {
  const data = block[type] as Record<string, unknown> | undefined;
  return (data?.rich_text as RichTextItem[]) || [];
}

function parseInlineMarkdown(text: string): RichTextItem[] {
  const items: RichTextItem[] = [];
  const regex = /(\*\*(.+?)\*\*|__(.+?)__|_(.+?)_|\*(.+?)\*|`(.+?)`|\[(.+?)\]\((.+?)\))/g;
  let lastIndex = 0;
  let match: RegExpExecArray | null;

  while ((match = regex.exec(text)) !== null) {
    if (match.index > lastIndex) {
      items.push({
        type: 'text',
        text: { content: text.slice(lastIndex, match.index) },
      });
    }

    if (match[2] || match[3]) {
      items.push({
        type: 'text',
        text: { content: match[2] || match[3] },
        annotations: { bold: true },
      });
    } else if (match[4] || match[5]) {
      items.push({
        type: 'text',
        text: { content: match[4] || match[5] },
        annotations: { italic: true },
      });
    } else if (match[6]) {
      items.push({
        type: 'text',
        text: { content: match[6] },
        annotations: { code: true },
      });
    } else if (match[7] && match[8]) {
      items.push({
        type: 'text',
        text: { content: match[7], link: { url: match[8] } },
      });
    }

    lastIndex = match.index + match[0].length;
  }

  if (lastIndex < text.length) {
    items.push({
      type: 'text',
      text: { content: text.slice(lastIndex) },
    });
  }

  if (items.length === 0) {
    items.push({ type: 'text', text: { content: text } });
  }

  return items;
}

function richTextToMarkdown(richText: RichTextItem[]): string {
  return richText
    .map((item) => {
      let text = item.text.content;
      const a = item.annotations;
      if (a?.bold) text = `**${text}**`;
      if (a?.italic) text = `_${text}_`;
      if (a?.code) text = `\`${text}\``;
      if (item.text.link?.url) text = `[${text}](${item.text.link.url})`;
      return text;
    })
    .join('');
}

function mapLanguage(lang: string): string {
  const map: Record<string, string> = {
    js: 'javascript',
    ts: 'typescript',
    py: 'python',
    rb: 'ruby',
    sh: 'bash',
    yml: 'yaml',
    '': 'plain text',
  };
  return map[lang] || lang;
}
```

### src/lib/notion-sync.ts

```typescript
import type { Client } from '@notionhq/client';
import type { MemDocument, SyncState, VaultConfig } from '../types.js';
import { listDocuments } from './vault.js';
import { readSyncState, writeSyncState, getEntry, setEntry } from './sync-state.js';
import {
  createCategoryDatabase,
  createNotionPage,
  updateNotionPage,
  replacePageContent,
  queryDatabase,
  getPageBlocks,
} from './notion-client.js';
import { markdownToBlocks, blocksToMarkdown } from './notion-converter.js';
import { parseDocument, serializeDocument } from './document.js';
import { writeFile, readFile } from 'node:fs/promises';
import { join } from 'node:path';
import matter from 'gray-matter';

export interface SyncReport {
  pushed: string[];
  pulled: string[];
  conflicts: string[];
  errors: string[];
}

export async function ensureDatabases(
  client: Client,
  config: VaultConfig,
  state: SyncState,
): Promise<SyncState> {
  const rootPageId = config.notion!.rootPageId;

  for (const category of config.categories) {
    if (state.databases[category]) continue;

    try {
      const db = await createCategoryDatabase(client, rootPageId, category);
      state.databases[category] = db.id;
    } catch (err) {
      const msg = err instanceof Error ? err.message : String(err);
      if (!msg.includes('already exists')) {
        throw err;
      }
    }
  }

  return state;
}

export async function pushToNotion(
  client: Client,
  config: VaultConfig,
  options: { dryRun?: boolean } = {},
): Promise<SyncReport> {
  const report: SyncReport = { pushed: [], pulled: [], conflicts: [], errors: [] };
  const state = await readSyncState(config.path);
  await ensureDatabases(client, config, state);

  const docs = await listDocuments(config.path);

  for (const doc of docs) {
    const dbId = state.databases[doc.category];
    if (!dbId) {
      report.errors.push(`${doc.path}: no Notion database for category "${doc.category}"`);
      continue;
    }

    const existing = getEntry(state, doc.path);
    const blocks = markdownToBlocks(doc.content);

    try {
      if (existing) {
        if (doc.updated <= existing.localUpdatedAt) continue;

        if (!options.dryRun) {
          await updateNotionPage(client, existing.notionPageId, {
            title: doc.title,
            type: doc.frontmatter.type as string | undefined,
            tags: doc.tags,
            updated: doc.updated,
          });
          await replacePageContent(client, existing.notionPageId, blocks);
        }

        setEntry(state, doc.path, {
          ...existing,
          localUpdatedAt: doc.updated,
          lastSyncedAt: new Date().toISOString(),
        });
      } else {
        if (!options.dryRun) {
          const page = await createNotionPage(client, dbId, doc.title, {
            type: doc.frontmatter.type as string | undefined,
            tags: doc.tags,
            created: doc.created,
            updated: doc.updated,
          }, blocks);

          setEntry(state, doc.path, {
            localPath: doc.path,
            notionPageId: page.id,
            lastSyncedAt: new Date().toISOString(),
            localUpdatedAt: doc.updated,
            notionUpdatedAt: new Date().toISOString(),
          });
        }
      }

      report.pushed.push(doc.path);
    } catch (err) {
      report.errors.push(`${doc.path}: ${err instanceof Error ? err.message : String(err)}`);
    }
  }

  if (!options.dryRun) {
    state.lastSyncAt = new Date().toISOString();
    await writeSyncState(config.path, state);
  }

  return report;
}

export async function pullFromNotion(
  client: Client,
  config: VaultConfig,
  options: { preferNotion?: boolean; dryRun?: boolean } = {},
): Promise<SyncReport> {
  const report: SyncReport = { pushed: [], pulled: [], conflicts: [], errors: [] };
  const state = await readSyncState(config.path);
  await ensureDatabases(client, config, state);

  for (const [category, dbId] of Object.entries(state.databases)) {
    try {
      const response = await queryDatabase(client, dbId, state.lastSyncAt || undefined);

      for (const page of response.results) {
        const pageAny = page as Record<string, unknown>;
        const pageId = pageAny.id as string;
        const lastEdited = pageAny.last_edited_time as string;

        const props = pageAny.properties as Record<string, unknown>;
        const titleProp = props.Title as Record<string, unknown>;
        const titleArr = titleProp?.title as Array<{ plain_text: string }> | undefined;
        const title = titleArr?.[0]?.plain_text || 'untitled';

        const typeProp = props.Type as Record<string, unknown> | undefined;
        const typeSelect = typeProp?.select as Record<string, string> | undefined;
        const type = typeSelect?.name;

        const tagsProp = props.Tags as Record<string, unknown> | undefined;
        const tagsArr = tagsProp?.multi_select as Array<{ name: string }> | undefined;
        const tags = tagsArr?.map((t) => t.name) || [];

        const existingEntry = Object.values(state.entries).find(
          (e) => e.notionPageId === pageId,
        );

        if (existingEntry) {
          const localPath = join(config.path, existingEntry.localPath);
          let localRaw: string;
          try {
            localRaw = await readFile(localPath, 'utf-8');
          } catch {
            localRaw = '';
          }

          if (localRaw) {
            const localDoc = parseDocument(localRaw, existingEntry.localPath, category);
            if (localDoc.updated > existingEntry.localUpdatedAt && !options.preferNotion) {
              report.conflicts.push(existingEntry.localPath);
              continue;
            }
          }

          if (!options.dryRun) {
            const blocks = await getPageBlocks(client, pageId);
            const content = blocksToMarkdown(blocks);
            const fm: Record<string, unknown> = { title };
            if (type) fm.type = type;
            if (tags.length > 0) fm.tags = tags;

            const raw = serializeDocument({ title, content, frontmatter: fm, tags });
            await writeFile(localPath, raw, 'utf-8');

            setEntry(state, existingEntry.localPath, {
              ...existingEntry,
              lastSyncedAt: new Date().toISOString(),
              notionUpdatedAt: lastEdited,
              localUpdatedAt: new Date().toISOString(),
            });
          }

          report.pulled.push(existingEntry.localPath);
        } else {
          const slug = title
            .toLowerCase()
            .replace(/[^a-z0-9]+/g, '-')
            .replace(/^-|-$/g, '');
          const relPath = `${category}/${slug}.md`;
          const filePath = join(config.path, relPath);

          if (!options.dryRun) {
            const blocks = await getPageBlocks(client, pageId);
            const content = blocksToMarkdown(blocks);
            const fm: Record<string, unknown> = { title };
            if (type) fm.type = type;
            if (tags.length > 0) fm.tags = tags;

            const raw = serializeDocument({ title, content, frontmatter: fm, tags });
            await writeFile(filePath, raw, 'utf-8');

            setEntry(state, relPath, {
              localPath: relPath,
              notionPageId: pageId,
              lastSyncedAt: new Date().toISOString(),
              localUpdatedAt: new Date().toISOString(),
              notionUpdatedAt: lastEdited,
            });
          }

          report.pulled.push(relPath);
        }
      }
    } catch (err) {
      report.errors.push(`${category}: ${err instanceof Error ? err.message : String(err)}`);
    }
  }

  if (!options.dryRun) {
    state.lastSyncAt = new Date().toISOString();
    await writeSyncState(config.path, state);
  }

  return report;
}
```

### src/lib/search.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { searchDocuments } from './search.js';
import type { MemDocument } from '../types.js';

function makeDoc(overrides: Partial<MemDocument>): MemDocument {
  return {
    id: 'test/doc',
    path: 'test/doc.md',
    category: 'facts',
    title: 'Test Doc',
    content: '',
    frontmatter: {},
    tags: [],
    created: '2026-01-01T00:00:00Z',
    updated: '2026-01-01T00:00:00Z',
    ...overrides,
  };
}

describe('searchDocuments', () => {
  it('returns matching documents ranked by score', () => {
    const docs = [
      makeDoc({ title: 'PostgreSQL Decision', content: 'We chose PostgreSQL for JSONB.' }),
      makeDoc({ title: 'MySQL Note', content: 'MySQL is also fine.' }),
      makeDoc({ title: 'Redis Cache', content: 'Use Redis for caching.' }),
    ];

    const results = searchDocuments(docs, 'postgresql');
    expect(results.length).toBeGreaterThanOrEqual(1);
    expect(results[0].document.title).toBe('PostgreSQL Decision');
  });

  it('respects category filter', () => {
    const docs = [
      makeDoc({ category: 'decisions', title: 'DB Pick', content: 'PostgreSQL' }),
      makeDoc({ category: 'facts', title: 'DB Fact', content: 'PostgreSQL is open source' }),
    ];

    const results = searchDocuments(docs, 'postgresql', { category: 'facts' });
    expect(results.length).toBe(1);
    expect(results[0].document.category).toBe('facts');
  });

  it('returns empty for no matches', () => {
    const docs = [makeDoc({ content: 'Nothing relevant here.' })];
    const results = searchDocuments(docs, 'xyznonexistent');
    expect(results.length).toBe(0);
  });

  it('respects limit', () => {
    const docs = Array.from({ length: 20 }, (_, i) =>
      makeDoc({ id: `d${i}`, title: `Doc ${i}`, content: `keyword item ${i}` }),
    );
    const results = searchDocuments(docs, 'keyword', { limit: 5 });
    expect(results.length).toBeLessThanOrEqual(5);
  });
});
```

### src/lib/search.ts

```typescript
import natural from 'natural';
import type { MemDocument, SearchResult, SearchOptions } from '../types.js';

const { TfIdf } = natural;

export function searchDocuments(
  docs: MemDocument[],
  query: string,
  options: SearchOptions = {},
): SearchResult[] {
  const { limit = 10, minScore = 0.01, category, tags } = options;

  let filtered = docs;
  if (category) {
    filtered = filtered.filter((d) => d.category === category);
  }
  if (tags && tags.length > 0) {
    const lowerTags = tags.map((t) => t.toLowerCase());
    filtered = filtered.filter((d) =>
      lowerTags.some((lt) => d.tags.map((t) => t.toLowerCase()).includes(lt)),
    );
  }

  if (filtered.length === 0) return [];

  const tfidf = new TfIdf();
  for (const doc of filtered) {
    const text = `${doc.title} ${doc.tags.join(' ')} ${doc.content}`;
    tfidf.addDocument(text);
  }

  const scored: { index: number; score: number }[] = [];
  tfidf.tfidfs(query, (i, measure) => {
    if (measure > minScore) {
      scored.push({ index: i, score: measure });
    }
  });

  scored.sort((a, b) => b.score - a.score);

  const maxScore = scored.length > 0 ? scored[0].score : 1;

  return scored.slice(0, limit).map(({ index, score }) => {
    const doc = filtered[index];
    const normalizedScore = maxScore > 0 ? score / maxScore : 0;
    return {
      document: doc,
      score: normalizedScore,
      snippet: extractSnippet(doc.content, query),
    };
  });
}

function extractSnippet(content: string, query: string, maxLen = 150): string {
  const lower = content.toLowerCase();
  const terms = query.toLowerCase().split(/\s+/);

  for (const term of terms) {
    const idx = lower.indexOf(term);
    if (idx !== -1) {
      const start = Math.max(0, idx - 40);
      const end = Math.min(content.length, idx + maxLen - 40);
      let snippet = content.slice(start, end).trim();
      if (start > 0) snippet = '...' + snippet;
      if (end < content.length) snippet = snippet + '...';
      return snippet;
    }
  }

  return content.slice(0, maxLen).trim() + (content.length > maxLen ? '...' : '');
}
```

### src/lib/session.test.ts

```typescript
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { mkdtemp, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { initVault } from './vault.js';
import { getSession, startSession, updateCheckpoint, endSession, getRecentHandoffs } from './session.js';

describe('session', () => {
  let vaultPath: string;

  beforeEach(async () => {
    vaultPath = await mkdtemp(join(tmpdir(), 'memoria-session-'));
    await initVault(vaultPath, 'test');
  });

  afterEach(async () => {
    await rm(vaultPath, { recursive: true, force: true });
  });

  it('starts as idle', async () => {
    const session = await getSession(vaultPath);
    expect(session.state).toBe('idle');
  });

  it('transitions to active on start', async () => {
    const session = await startSession(vaultPath);
    expect(session.state).toBe('active');
    expect(session.startedAt).toBeDefined();
  });

  it('saves checkpoint', async () => {
    await startSession(vaultPath);
    const session = await updateCheckpoint(vaultPath, 'auth module', 'token refresh');
    expect(session.workingOn).toBe('auth module');
    expect(session.focus).toBe('token refresh');
    expect(session.lastCheckpoint).toBeDefined();
  });

  it('ends session and creates handoff', async () => {
    await startSession(vaultPath);
    await updateCheckpoint(vaultPath, 'auth module');
    const handoff = await endSession(vaultPath, 'Finished auth', 'Deploy to staging');

    expect(handoff.summary).toBe('Finished auth');
    expect(handoff.nextSteps).toBe('Deploy to staging');

    const session = await getSession(vaultPath);
    expect(session.state).toBe('idle');
  });

  it('retrieves recent handoffs', async () => {
    await startSession(vaultPath);
    await endSession(vaultPath, 'Session 1', 'Next 1');

    const handoffs = await getRecentHandoffs(vaultPath);
    expect(handoffs.length).toBe(1);
  });
});
```

### src/lib/session.ts

```typescript
import { readFile, writeFile, readdir, mkdir } from 'node:fs/promises';
import { join } from 'node:path';
import matter from 'gray-matter';
import type { SessionData, HandoffDocument } from '../types.js';

const SESSION_FILE = 'sessions/current.md';
const HANDOFFS_DIR = 'sessions/handoffs';

function sessionPath(vaultPath: string): string {
  return join(vaultPath, SESSION_FILE);
}

function handoffsDir(vaultPath: string): string {
  return join(vaultPath, HANDOFFS_DIR);
}

export async function getSession(vaultPath: string): Promise<SessionData> {
  try {
    const raw = await readFile(sessionPath(vaultPath), 'utf-8');
    const { data } = matter(raw);
    return {
      state: (data.state as SessionData['state']) || 'idle',
      startedAt: data.startedAt as string | undefined,
      workingOn: data.workingOn as string | undefined,
      focus: data.focus as string | undefined,
      lastCheckpoint: data.lastCheckpoint as string | undefined,
    };
  } catch {
    return { state: 'idle' };
  }
}

export async function saveSession(
  vaultPath: string,
  session: SessionData,
): Promise<void> {
  const content = session.workingOn
    ? `Currently working on: ${session.workingOn}`
    : '';
  const fm: Record<string, unknown> = {};
  for (const [key, val] of Object.entries(session)) {
    if (val !== undefined) fm[key] = val;
  }
  const raw = matter.stringify(content, fm);
  await writeFile(sessionPath(vaultPath), raw, 'utf-8');
}

export async function startSession(vaultPath: string): Promise<SessionData> {
  const session: SessionData = {
    state: 'active',
    startedAt: new Date().toISOString(),
  };
  await saveSession(vaultPath, session);
  return session;
}

export async function updateCheckpoint(
  vaultPath: string,
  workingOn?: string,
  focus?: string,
): Promise<SessionData> {
  const session = await getSession(vaultPath);
  session.state = 'active';
  session.lastCheckpoint = new Date().toISOString();
  if (workingOn) session.workingOn = workingOn;
  if (focus) session.focus = focus;
  await saveSession(vaultPath, session);
  return session;
}

export async function endSession(
  vaultPath: string,
  summary: string,
  nextSteps?: string,
): Promise<HandoffDocument> {
  const session = await getSession(vaultPath);
  const now = new Date();
  const dateStr = now.toISOString().slice(0, 10);

  const handoff: HandoffDocument = {
    created: now.toISOString(),
    summary,
    workingOn: session.workingOn,
    focus: session.focus,
    nextSteps,
  };

  const dir = handoffsDir(vaultPath);
  await mkdir(dir, { recursive: true });

  const handoffContent = matter.stringify(
    [
      `## Summary\n${summary}`,
      session.workingOn ? `## Working On\n${session.workingOn}` : '',
      session.focus ? `## Focus\n${session.focus}` : '',
      nextSteps ? `## Next Steps\n${nextSteps}` : '',
    ]
      .filter(Boolean)
      .join('\n\n'),
    {
      created: handoff.created,
      type: 'handoff',
    },
  );

  const handoffPath = join(dir, `${dateStr}.md`);
  await writeFile(handoffPath, handoffContent, 'utf-8');

  const idleSession: SessionData = { state: 'idle' };
  await saveSession(vaultPath, idleSession);

  return handoff;
}

export async function getRecentHandoffs(
  vaultPath: string,
  limit = 3,
): Promise<HandoffDocument[]> {
  const dir = handoffsDir(vaultPath);
  let entries: string[];
  try {
    entries = await readdir(dir);
  } catch {
    return [];
  }

  const mdFiles = entries.filter((e) => e.endsWith('.md')).sort().reverse();
  const handoffs: HandoffDocument[] = [];

  for (const file of mdFiles.slice(0, limit)) {
    try {
      const raw = await readFile(join(dir, file), 'utf-8');
      const { data, content } = matter(raw);
      handoffs.push({
        created: (data.created as string) || file.replace('.md', ''),
        summary: content.trim(),
        workingOn: data.workingOn as string | undefined,
        focus: data.focus as string | undefined,
        nextSteps: data.nextSteps as string | undefined,
      });
    } catch {
      continue;
    }
  }

  return handoffs;
}
```

### src/lib/sync-state.test.ts

```typescript
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { mkdtemp, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { readSyncState, writeSyncState, getEntry, setEntry, removeEntry } from './sync-state.js';

describe('sync-state', () => {
  let dir: string;

  beforeEach(async () => {
    dir = await mkdtemp(join(tmpdir(), 'memoria-sync-'));
  });

  afterEach(async () => {
    await rm(dir, { recursive: true, force: true });
  });

  it('returns empty state when file does not exist', async () => {
    const state = await readSyncState(dir);
    expect(state.lastSyncAt).toBe('');
    expect(state.databases).toEqual({});
    expect(state.entries).toEqual({});
  });

  it('writes and reads sync state', async () => {
    const state = {
      lastSyncAt: '2026-01-01T00:00:00Z',
      databases: { decisions: 'db-123' },
      entries: {},
    };

    await writeSyncState(dir, state);
    const read = await readSyncState(dir);
    expect(read.lastSyncAt).toBe('2026-01-01T00:00:00Z');
    expect(read.databases.decisions).toBe('db-123');
  });

  it('manages entries', () => {
    const state = { lastSyncAt: '', databases: {}, entries: {} };

    setEntry(state, 'decisions/foo.md', {
      localPath: 'decisions/foo.md',
      notionPageId: 'page-1',
      lastSyncedAt: '2026-01-01',
      localUpdatedAt: '2026-01-01',
      notionUpdatedAt: '2026-01-01',
    });

    expect(getEntry(state, 'decisions/foo.md')?.notionPageId).toBe('page-1');

    removeEntry(state, 'decisions/foo.md');
    expect(getEntry(state, 'decisions/foo.md')).toBeUndefined();
  });
});
```

### src/lib/sync-state.ts

```typescript
import { readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import type { SyncState, SyncStateEntry } from '../types.js';

const SYNC_STATE_FILE = '.sync-state.json';

function syncStatePath(vaultPath: string): string {
  return join(vaultPath, SYNC_STATE_FILE);
}

export async function readSyncState(vaultPath: string): Promise<SyncState> {
  try {
    const raw = await readFile(syncStatePath(vaultPath), 'utf-8');
    return JSON.parse(raw) as SyncState;
  } catch {
    return {
      lastSyncAt: '',
      databases: {},
      entries: {},
    };
  }
}

export async function writeSyncState(
  vaultPath: string,
  state: SyncState,
): Promise<void> {
  await writeFile(
    syncStatePath(vaultPath),
    JSON.stringify(state, null, 2) + '\n',
    'utf-8',
  );
}

export function getEntry(
  state: SyncState,
  localPath: string,
): SyncStateEntry | undefined {
  return state.entries[localPath];
}

export function setEntry(
  state: SyncState,
  localPath: string,
  entry: SyncStateEntry,
): void {
  state.entries[localPath] = entry;
}

export function removeEntry(state: SyncState, localPath: string): void {
  delete state.entries[localPath];
}
```

### src/lib/vault.test.ts

```typescript
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { mkdtemp, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { initVault, storeDocument, getDocument, listDocuments, deleteDocument } from './vault.js';
import { configExists } from './config.js';

describe('vault', () => {
  let vaultPath: string;

  beforeEach(async () => {
    vaultPath = await mkdtemp(join(tmpdir(), 'memoria-test-'));
  });

  afterEach(async () => {
    await rm(vaultPath, { recursive: true, force: true });
  });

  describe('initVault', () => {
    it('creates vault with config and category dirs', async () => {
      const config = await initVault(vaultPath, 'test-vault');
      expect(config.name).toBe('test-vault');
      expect(config.path).toBe(vaultPath);
      expect(await configExists(vaultPath)).toBe(true);
    });
  });

  describe('storeDocument', () => {
    it('stores and retrieves a document', async () => {
      await initVault(vaultPath, 'test');
      const doc = await storeDocument(vaultPath, {
        category: 'decisions',
        title: 'Use TypeScript',
        content: 'Chosen for type safety.',
      });

      expect(doc.title).toBe('Use TypeScript');
      expect(doc.category).toBe('decisions');

      const retrieved = await getDocument(vaultPath, doc.path);
      expect(retrieved.title).toBe('Use TypeScript');
      expect(retrieved.content).toBe('Chosen for type safety.');
    });

    it('rejects duplicate without overwrite', async () => {
      await initVault(vaultPath, 'test');
      await storeDocument(vaultPath, {
        category: 'facts',
        title: 'Earth',
        content: 'A planet.',
      });

      await expect(
        storeDocument(vaultPath, {
          category: 'facts',
          title: 'Earth',
          content: 'Updated.',
        }),
      ).rejects.toThrow(/already exists/);
    });

    it('allows overwrite', async () => {
      await initVault(vaultPath, 'test');
      await storeDocument(vaultPath, {
        category: 'facts',
        title: 'Earth',
        content: 'A planet.',
      });

      const doc = await storeDocument(vaultPath, {
        category: 'facts',
        title: 'Earth',
        content: 'Updated planet info.',
        overwrite: true,
      });

      expect(doc.content).toBe('Updated planet info.');
    });
  });

  describe('listDocuments', () => {
    it('lists documents across categories', async () => {
      await initVault(vaultPath, 'test');
      await storeDocument(vaultPath, { category: 'facts', title: 'A', content: '' });
      await storeDocument(vaultPath, { category: 'decisions', title: 'B', content: '' });

      const docs = await listDocuments(vaultPath);
      expect(docs.length).toBe(2);
    });

    it('filters by category', async () => {
      await initVault(vaultPath, 'test');
      await storeDocument(vaultPath, { category: 'facts', title: 'A', content: '' });
      await storeDocument(vaultPath, { category: 'decisions', title: 'B', content: '' });

      const docs = await listDocuments(vaultPath, 'facts');
      expect(docs.length).toBe(1);
      expect(docs[0].category).toBe('facts');
    });
  });

  describe('deleteDocument', () => {
    it('deletes a document', async () => {
      await initVault(vaultPath, 'test');
      const doc = await storeDocument(vaultPath, { category: 'facts', title: 'Gone', content: '' });
      await deleteDocument(vaultPath, doc.path);

      const docs = await listDocuments(vaultPath, 'facts');
      expect(docs.length).toBe(0);
    });
  });
});
```

### src/lib/vault.ts

```typescript
import { mkdir, readFile, writeFile, readdir, stat, unlink } from 'node:fs/promises';
import { join, relative, extname, dirname } from 'node:path';
import { readConfig, writeConfig, configExists } from './config.js';
import { parseDocument, serializeDocument, slugify } from './document.js';
import { DEFAULT_CATEGORIES } from '../types.js';
import type { VaultConfig, MemDocument, StoreOptions } from '../types.js';

export async function initVault(
  vaultPath: string,
  name: string,
  categories?: string[],
): Promise<VaultConfig> {
  const cats = categories || DEFAULT_CATEGORIES;

  await mkdir(vaultPath, { recursive: true });

  for (const cat of cats) {
    await mkdir(join(vaultPath, cat), { recursive: true });
  }
  await mkdir(join(vaultPath, 'sessions', 'handoffs'), { recursive: true });

  const config: VaultConfig = {
    path: vaultPath,
    name,
    categories: cats,
  };

  await writeConfig(config);
  return config;
}

export async function resolveVault(startPath?: string): Promise<VaultConfig> {
  const searchPath = startPath || process.cwd();

  if (await configExists(searchPath)) {
    return readConfig(searchPath);
  }

  const envPath = process.env.MEMORIA_VAULT;
  if (envPath && (await configExists(envPath))) {
    return readConfig(envPath);
  }

  throw new Error(
    `No Memoria vault found at "${searchPath}". Run "memoria init" first or set MEMORIA_VAULT.`,
  );
}

export async function storeDocument(
  vaultPath: string,
  options: StoreOptions,
): Promise<MemDocument> {
  const slug = slugify(options.title);
  const filePath = join(vaultPath, options.category, `${slug}.md`);
  const relPath = relative(vaultPath, filePath);

  if (!options.overwrite) {
    let exists = false;
    try {
      await stat(filePath);
      exists = true;
    } catch {
      // file does not exist, safe to write
    }
    if (exists) {
      throw new Error(`Document already exists: ${relPath}. Use --overwrite to replace.`);
    }
  }

  const raw = serializeDocument({
    title: options.title,
    content: options.content,
    frontmatter: options.frontmatter,
    tags: options.frontmatter?.tags as string[] | undefined,
  });

  await mkdir(dirname(filePath), { recursive: true });
  await writeFile(filePath, raw, 'utf-8');

  return parseDocument(raw, relPath, options.category);
}

export async function getDocument(
  vaultPath: string,
  id: string,
): Promise<MemDocument> {
  let filePath = join(vaultPath, id);
  if (extname(filePath) !== '.md') filePath += '.md';

  const raw = await readFile(filePath, 'utf-8');
  const parts = relative(vaultPath, filePath).split('/');
  const category = parts.length > 1 ? parts[0] : 'inbox';

  return parseDocument(raw, relative(vaultPath, filePath), category);
}

export async function listDocuments(
  vaultPath: string,
  category?: string,
): Promise<MemDocument[]> {
  const config = await readConfig(vaultPath);
  const categories = category ? [category] : config.categories;
  const docs: MemDocument[] = [];

  for (const cat of categories) {
    const catDir = join(vaultPath, cat);
    let entries: string[];
    try {
      entries = await readdir(catDir);
    } catch {
      continue;
    }

    for (const entry of entries) {
      if (!entry.endsWith('.md')) continue;
      const filePath = join(catDir, entry);
      try {
        const raw = await readFile(filePath, 'utf-8');
        docs.push(parseDocument(raw, relative(vaultPath, filePath), cat));
      } catch {
        continue;
      }
    }
  }

  return docs;
}

export async function deleteDocument(
  vaultPath: string,
  id: string,
): Promise<void> {
  let filePath = join(vaultPath, id);
  if (extname(filePath) !== '.md') filePath += '.md';
  await unlink(filePath);
}
```

### src/types.ts

```typescript
export interface VaultConfig {
  path: string;
  name: string;
  categories: string[];
  autoSync?: boolean;
  notion?: NotionConfig;
}

export interface NotionConfig {
  token: string;
  rootPageId: string;
  databases?: Record<string, string>;
}

export interface VaultMeta {
  name: string;
  version: string;
  created: string;
  lastUpdated: string;
  categories: string[];
  documentCount: number;
}

export interface MemDocument {
  id: string;
  path: string;
  category: string;
  title: string;
  content: string;
  frontmatter: Record<string, unknown>;
  tags: string[];
  created: string;
  updated: string;
}

export interface SearchResult {
  document: MemDocument;
  score: number;
  snippet: string;
}

export interface SearchOptions {
  limit?: number;
  minScore?: number;
  category?: string;
  tags?: string[];
}

export interface StoreOptions {
  category: string;
  title: string;
  content: string;
  frontmatter?: Record<string, unknown>;
  overwrite?: boolean;
}

export type MemoryType =
  | 'fact'
  | 'decision'
  | 'lesson'
  | 'commitment'
  | 'preference'
  | 'relationship'
  | 'project';

export const MEMORY_TYPES: MemoryType[] = [
  'fact', 'decision', 'lesson', 'commitment',
  'preference', 'relationship', 'project',
];

export const TYPE_TO_CATEGORY: Record<MemoryType, string> = {
  fact: 'facts',
  decision: 'decisions',
  lesson: 'lessons',
  commitment: 'commitments',
  preference: 'preferences',
  relationship: 'people',
  project: 'projects',
};

export const DEFAULT_CATEGORIES: string[] = [
  'decisions',
  'preferences',
  'lessons',
  'facts',
  'commitments',
  'people',
  'projects',
  'inbox',
  'sessions',
  'observations',
];

export type SessionState = 'idle' | 'active';

export interface SessionData {
  state: SessionState;
  startedAt?: string;
  workingOn?: string;
  focus?: string;
  lastCheckpoint?: string;
}

export interface HandoffDocument {
  created: string;
  summary: string;
  workingOn?: string;
  focus?: string;
  nextSteps?: string;
  decisions?: string[];
  openQuestions?: string[];
}

export interface SyncStateEntry {
  localPath: string;
  notionPageId: string;
  lastSyncedAt: string;
  localUpdatedAt: string;
  notionUpdatedAt: string;
}

export interface SyncState {
  lastSyncAt: string;
  databases: Record<string, string>;
  entries: Record<string, SyncStateEntry>;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "rootDir": "src",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: true,
    include: ['src/**/*.test.ts'],
  },
});
```

