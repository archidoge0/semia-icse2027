---
name: clawvault
version: 1.5.1
description: Structured memory system for OpenClaw agents. Context death resilience (checkpoint/recover), structured storage, Obsidian-compatible markdown, local semantic search, and session transcript repair.
author: Versatly
repository: https://github.com/Versatly/clawvault
---

# ClawVault 🐘

An elephant never forgets. Structured memory for OpenClaw agents.

> **Built for [OpenClaw](https://openclaw.ai)** — install via `clawhub install clawvault`

## Install

```bash
npm install -g clawvault
```

## Setup

```bash
# Initialize vault (creates folder structure + templates)
clawvault init ~/my-vault

# Or set env var to use existing vault
export CLAWVAULT_PATH=/path/to/memory

# Optional: shell integration (aliases + CLAWVAULT_PATH)
clawvault shell-init >> ~/.bashrc
```

## Quick Start for New Agents

```bash
# Start your session (recover + recap + summary)
clawvault wake

# Capture and checkpoint during work
clawvault capture "TODO: Review PR tomorrow"
clawvault checkpoint --working-on "PR review" --focus "type guards"

# End your session with a handoff
clawvault sleep "PR review + type guards" --next "respond to CI" --blocked "waiting for CI"

# Health check when something feels off
clawvault doctor
```

## Core Commands

### Wake + Sleep (primary)

```bash
clawvault wake
clawvault sleep "what I was working on" --next "ship v1" --blocked "waiting for API key"
```

### Store memories by type

```bash
# Types: fact, feeling, decision, lesson, commitment, preference, relationship, project
clawvault remember decision "Use Postgres over SQLite" --content "Need concurrent writes for multi-agent setup"
clawvault remember lesson "Context death is survivable" --content "Checkpoint before heavy work"
clawvault remember relationship "Justin Dukes" --content "Client contact at Hale Pet Door"
```

### Quick capture to inbox

```bash
clawvault capture "TODO: Review PR tomorrow"
```

### Search (requires qmd installed)

```bash
# Keyword search (fast)
clawvault search "client contacts"

# Semantic search (slower, more accurate)
clawvault vsearch "what did we decide about the database"
```

## Context Death Resilience

### Wake (start of session)

```bash
clawvault wake
```

### Sleep (end of session)

```bash
clawvault sleep "what I was working on" --next "finish docs" --blocked "waiting for review"
```

### Checkpoint (save state frequently)

```bash
clawvault checkpoint --working-on "PR review" --focus "type guards" --blocked "waiting for CI"
```

### Recover (manual check)

```bash
clawvault recover --clear
# Shows: death time, last checkpoint, recent handoff
```

### Handoff (manual session end)

```bash
clawvault handoff \
  --working-on "ClawVault improvements" \
  --blocked "npm token" \
  --next "publish to npm, create skill" \
  --feeling "productive"
```

### Recap (bootstrap new session)

```bash
clawvault recap
# Shows: recent handoffs, active projects, pending commitments, lessons
```

## Auto-linking

Wiki-link entity mentions in markdown files:

```bash
# Link all files
clawvault link --all

# Link single file
clawvault link memory/2024-01-15.md
```

## Folder Structure

```
vault/
├── .clawvault/           # Internal state
│   ├── last-checkpoint.json
│   └── dirty-death.flag
├── decisions/            # Key choices with reasoning
├── lessons/              # Insights and patterns
├── people/               # One file per person
├── projects/             # Active work tracking
├── handoffs/             # Session continuity
├── inbox/                # Quick captures
└── templates/            # Document templates
```

## Best Practices

1. **Wake at session start** — `clawvault wake` restores context
2. **Checkpoint every 10-15 min** during heavy work
3. **Sleep before session end** — `clawvault sleep` captures next steps
4. **Use types** — knowing WHAT you're storing helps WHERE to put it
5. **Wiki-link liberally** — `[[person-name]]` builds your knowledge graph

## Checklist for AGENTS.md

```markdown
## Memory Checklist
- [ ] Run `clawvault wake` at session start
- [ ] Checkpoint during heavy work
- [ ] Capture key decisions/lessons with `clawvault remember`
- [ ] Use wiki-links like `[[person-name]]`
- [ ] End with `clawvault sleep "..." --next "..." --blocked "..."`
- [ ] Run `clawvault doctor` when something feels off
```

## Session Transcript Repair (v1.5.0+)

When the Anthropic API rejects with "unexpected tool_use_id found in tool_result blocks", use:

```bash
# See what's wrong (dry-run)
clawvault repair-session --dry-run

# Fix it
clawvault repair-session

# Repair a specific session
clawvault repair-session --session <id> --agent <agent-id>

# List available sessions
clawvault repair-session --list
```

**What it fixes:**
- Orphaned `tool_result` blocks referencing non-existent `tool_use` IDs
- Aborted tool calls with partial JSON
- Broken parent chain references

Backups are created automatically (use `--no-backup` to skip).

## Troubleshooting

- **qmd not installed** — run `bun install -g github:tobi/qmd` or `npm install -g qmd`
- **No ClawVault found** — run `clawvault init` or set `CLAWVAULT_PATH`
- **CLAWVAULT_PATH missing** — run `clawvault shell-init` and add to shell rc
- **Too many orphan links** — run `clawvault link --orphans`
- **Inbox backlog warning** — process or archive inbox items
- **"unexpected tool_use_id" error** — run `clawvault repair-session`

## Integration with qmd

ClawVault uses [qmd](https://github.com/tobi/qmd) for search:

```bash
# Install qmd
bun install -g github:tobi/qmd

# Add vault as collection
qmd collection add /path/to/vault --name my-memory --mask "**/*.md"

# Update index
qmd update && qmd embed
```

## Environment Variables

- `CLAWVAULT_PATH` — Default vault path (skips auto-discovery)

## Links

- npm: https://www.npmjs.com/package/clawvault
- GitHub: https://github.com/Versatly/clawvault
- Issues: https://github.com/Versatly/clawvault/issues

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.5.1] - 2026-02-06

### Security
- **Fixed shell injection vulnerability** in hooks/clawvault/handler.js
  - Changed from `execSync` (with shell) to `execFileSync` (no shell)
  - All arguments passed as array, never interpolated into shell string
  - Vault path validation: must be absolute, exist, and contain .clawvault.json

- **Fixed prompt injection vulnerability**
  - Checkpoint recovery data now sanitized before injection
  - Control characters stripped, markdown escaped, length limited
  - Session keys and command sources sanitized with strict allowlist

- **Removed direct GitHub dependency** for qmd
  - qmd moved to optional peer dependency
  - Users install separately: `npm install -g github:tobi/qmd`
  - ClawVault gracefully handles missing qmd

### Changed
- Hook now validates vault paths before use
- Error messages in hooks are now generic (no sensitive data leaked)

---

## [1.5.0] - 2026-02-06

### Added
- **`clawvault repair-session`** - Repair corrupted OpenClaw session transcripts
  - Detects orphaned `tool_result` blocks that reference non-existent `tool_use` IDs
  - Identifies aborted tool calls with partial JSON
  - Automatically relinks parent chain after removals
  - Creates backup before repair (configurable with `--no-backup`)
  - Dry-run mode with `--dry-run` to preview repairs
  - List sessions with `--list` flag
  - JSON output with `--json` for scripting
  
  **Problem solved:** When the Anthropic API rejects with "unexpected tool_use_id found in tool_result blocks", this command fixes the transcript so the session can continue without losing context.
  
  ```bash
  # Analyze without changing
  clawvault repair-session --dry-run
  
  # Repair current main session
  clawvault repair-session
  
  # Repair specific session
  clawvault repair-session --session <id> --agent <agent-id>
  ```

- **Session utilities** (`src/lib/session-utils.ts`)
  - `listAgents()` - Find all agents in ~/.openclaw/agents/
  - `findMainSession()` - Get current session for an agent
  - `findSessionById()` - Look up specific session
  - `getSessionFilePath()`, `backupSession()` - File helpers

### Tests
- Added 13 tests for session repair functionality
  - Transcript parsing
  - Tool use extraction from assistant messages
  - Corruption detection (aborted + orphaned)
  - Parent chain relinking
  - Dry-run mode
  - Backup creation

---

## [1.4.2] - 2026-02-06

### Added
- **OpenClaw Hook Integration** - Automatic context death resilience
  - `gateway:startup` event: Detects if previous session died, injects alert into first agent turn
  - `command:new` event: Auto-checkpoints before session reset
  - Install: `openclaw hooks install clawvault && openclaw hooks enable clawvault`
  - Hook ships with npm package via `openclaw.hooks` field in package.json

- **`clawvault wake`** - All-in-one session start command
  - Combines: `recover --clear` + `recap` + summary
  - Shows context death status, recent handoffs, what you were working on
  - Perfect for session startup ritual

- **`clawvault sleep <summary>`** - All-in-one session end command
  - Creates handoff with: --next, --blocked, --decisions, --questions, --feeling
  - Clears death flag
  - Optional git commit prompt (--no-git to skip)
  - Captures rich context before ending session

### Fixed
- Fixed readline import in sleep command (was using `readline/promises` which bundlers couldn't resolve)

### Changed
- Documentation updated for hook-first approach
- AGENTS.md simplified - hook handles basics, manual commands for rich context
- SKILL.md updated with OpenClaw Integration section

---

## [1.4.1] - 2026-02-05

### Added
- `clawvault doctor` - Vault health diagnostics
- `clawvault shell-init` - Shell integration setup

---

## [1.4.0] - 2026-02-04

### Added
- **qmd integration** - Semantic search via local embeddings
- `clawvault setup` - Auto-discovers OpenClaw memory folder
- `clawvault status` - Vault health, checkpoint age, qmd index
- `clawvault template` - List/create/add with 7 built-in templates
- `clawvault link --backlinks` - See what links to a file
- `clawvault link --orphans` - Find broken wiki-links

### Changed
- qmd is now required for semantic search functionality

---

## [1.3.x] - Earlier

- Initial release with core functionality
- Checkpoint/recover for context death resilience
- Handoff/recap for session continuity
- Wiki-linking and entity management
- Structured memory categories

### README.md

# ClawVault 🐘

**An elephant never forgets.**

Structured memory system for AI agents. Store, search, and link memories across sessions.

> **Built for [OpenClaw](https://openclaw.ai)** — the AI agent framework. Works standalone too.

## Install for OpenClaw Agents

```bash
# Install the skill (recommended for OpenClaw agents)
clawhub install clawvault

# Or install the CLI globally
npm install -g clawvault
```

## Requirements

- **Node.js 18+**
- **[qmd](https://github.com/Versatly/qmd)** — Local semantic search (required)

```bash
# Install qmd first
bun install -g qmd   # or: npm install -g qmd

# Then install clawvault
npm install -g clawvault
```

## Why ClawVault?

AI agents forget things. Context windows overflow, sessions end, important details get lost. ClawVault fixes that:

- **Structured storage** — Organized categories, not random notes
- **Local search** — qmd provides BM25 + semantic search with local embeddings (no API quotas)
- **Wiki-links** — `[[connections]]` visible in Obsidian's graph view
- **Session continuity** — Handoff/recap system for context death
- **Token efficient** — Search instead of loading entire memory files

## Quick Start

```bash
# Initialize vault with qmd collection
clawvault init ~/memory --qmd-collection my-memory

# Store memories
clawvault remember decision "Use qmd" --content "Local embeddings, no API limits"
clawvault remember lesson "Context death is survivable" --content "Write it down"
clawvault capture "Quick note to process later"

# Search (uses qmd)
clawvault search "decision"           # BM25 keyword search
clawvault vsearch "what did I decide" # Semantic search

# Session management
clawvault wake
clawvault sleep "build wake/sleep commands" --next "run doctor"
clawvault handoff --working-on "task1" --next "task2"   # Manual handoff (advanced)
clawvault recap                                         # Manual recap (advanced)
```

**Tip:** Set `CLAWVAULT_PATH` to skip directory walk (or use `shell-init`):
```bash
echo 'export CLAWVAULT_PATH="$HOME/memory"' >> ~/.bashrc
eval "$(clawvault shell-init)"
```

## Search: qmd vs memory_search

**Use `qmd` (or `clawvault search`) — not `memory_search`**

| Tool | Backend | Speed | API Limits |
|------|---------|-------|------------|
| `qmd search` / `clawvault search` | Local BM25 | Instant | None |
| `qmd vsearch` / `clawvault vsearch` | Local embeddings | Fast | None |
| `memory_search` | Gemini API | Variable | **Yes, hits quotas** |

```bash
# ✅ Use this
qmd search "query" -c my-memory
clawvault search "query"

# ❌ Avoid (API quotas)
memory_search
```

## Vault Structure

```
my-memory/
├── .clawvault.json      # Config (includes qmd collection name)
├── decisions/           # Choices with reasoning
├── lessons/             # Things learned
├── people/              # One file per person
├── projects/            # Active work
├── commitments/         # Promises and deadlines
├── inbox/               # Quick capture (process later)
└── handoffs/            # Session continuity
```

## Commands

### Store Memories

```bash
# With type classification (recommended)
clawvault remember <type> <title> --content "..."
# Types: decision, lesson, fact, commitment, project, person

# Quick capture
clawvault capture "Note to self"

# Manual store
clawvault store -c decisions -t "Title" --content "..."
```

**Note:** All write commands auto-update the qmd index. Use `--no-index` to skip.

### Search

```bash
clawvault search "query"           # BM25 keyword
clawvault search "query" -c people # Filter by category
clawvault vsearch "query"          # Semantic (local embeddings)
```

### Browse

```bash
clawvault list                # All documents
clawvault list decisions      # By category
clawvault get decisions/title # Specific document
clawvault stats               # Vault overview
```

### Session Continuity

```bash
# Start a session (recover + recap + summary)
clawvault wake

# End a session with a handoff
clawvault sleep "building CRM, fixing webhook" \
  --blocked "waiting for API key" \
  --next "deploy to production" \
  --decisions "chose Supabase over Firebase" \
  --feeling "focused"

# Manual tools (advanced)
clawvault handoff --working-on "task1" --next "task2"
clawvault recap --brief   # Token-efficient recap

# Health check
clawvault doctor
```

## Agent Setup (AGENTS.md)

Add this to your `AGENTS.md` to ensure proper memory habits:

```markdown
## Memory

**Write everything down. Memory doesn't survive session restarts.**

### Search (use qmd, not memory_search)
\`\`\`bash
qmd search "query" -c your-memory    # Fast keyword
qmd vsearch "query" -c your-memory   # Semantic
\`\`\`

### Store
\`\`\`bash
clawvault remember decision "Title" --content "..."
clawvault remember lesson "Title" --content "..."
\`\`\`

### Session Start
\`\`\`bash
clawvault wake
\`\`\`

### Session End
\`\`\`bash
clawvault sleep "..." --next "..."
\`\`\`

### Checkpoint (during heavy work)
\`\`\`bash
clawvault checkpoint --working-on "..." --focus "..." --blocked "..."
\`\`\`

### Why qmd over memory_search?
- Local embeddings — no API quotas
- Always works — no external dependencies
- Fast — instant BM25, quick semantic
```

## Templates

ClawVault includes templates for common memory types:

- `decision.md` — Choices with context and reasoning
- `lesson.md` — Things learned
- `person.md` — People you work with
- `project.md` — Active work
- `handoff.md` — Session state before context death
- `daily.md` — Daily notes

Use with: `clawvault store -c category -t "Title" -f decision`

## Library Usage

```typescript
import { ClawVault, createVault, findVault } from 'clawvault';

const vault = await createVault('./memory', { qmdCollection: 'my-memory' });

await vault.store({
  category: 'decisions',
  title: 'Use ClawVault',
  content: 'Decided to use ClawVault for memory.',
});

const results = await vault.find('memory', { limit: 5 });
```

## License

MIT

---

*"An elephant never forgets." — Now neither do you.* 🐘

### docs/auto-linking.md

# ClawVault Auto-Linking Spec

## Problem
Agents forget to use `[[wiki-links]]` when writing memories, making the Obsidian graph sparse and connections invisible.

## Solution: Automatic Entity Linking

### 1. Entity Registry (`memory/.entities.json`)
```json
{
  "people": {
    "pedro": {
      "path": "people/pedro",
      "aliases": ["Pedro", "Chief", "my human", "the boss"]
    },
    "justin-dukes": {
      "path": "people/justin-dukes", 
      "aliases": ["Justin", "Justin Dukes", "Hale contact"]
    }
  },
  "projects": {
    "site-machine": {
      "path": "projects/site-machine",
      "aliases": ["Site Machine", "the business", "income project"]
    }
  },
  "agents": {
    "forge": {
      "path": "agents/forge",
      "aliases": ["Forge", "business agent", "the sales agent"]
    }
  }
}
```

### 2. Auto-Link on Write
When `clawvault remember` saves a file:
1. Load entity registry
2. Scan content for alias matches (case-insensitive, word-boundary)
3. Replace first occurrence of each entity with `[[path|alias]]`
4. Skip if already inside a link or code block

### 3. CLI Commands
```bash
# Register new entity
clawvault entity add pedro --path people/pedro --aliases "Pedro,Chief,my human"

# Link a single file
clawvault link memory/2026-01-31.md

# Link all files in vault
clawvault link --all

# Show unlinked entity mentions
clawvault link --dry-run
```

### 4. Integration Points
- `clawvault remember` — auto-link before write
- `clawvault handoff` — auto-link the handoff content
- New `clawvault link` command for batch processing

### 5. Edge Cases
- Don't link inside code blocks or frontmatter
- Don't double-link (check if text is already `[[linked]]`)
- Prefer longer aliases first ("Justin Dukes" before "Justin")
- Only link first occurrence per entity per file (avoid spam)

## Implementation Priority
1. Entity registry JSON structure
2. `clawvault entity add/list/remove` commands
3. Link scanner utility
4. Integration with `remember` command
5. Batch `link --all` command

### docs/context-death.md

# Context Death Resilience

**Problem:** When an agent hits context overflow, it dies mid-thought with no chance to save state. The next session starts fresh with no memory of what was happening.

**Solution:** Multi-layered defense against context death.

## Architecture

### Layer 1: Periodic Checkpoints (HEARTBEAT)
- Add `clawvault checkpoint` to HEARTBEAT.md
- Quick, lightweight save every few heartbeats
- Captures: working-on, recent decisions, current focus

### Layer 2: Pre-Compaction Flush
- OpenClaw already has `compaction.memoryFlush`
- Hook into this to also run `clawvault handoff --pre-compact`
- Gives agent one last chance to save before context shrinks

### Layer 3: Emergency Handoff (Gateway Hook)
- New hook: `agent:context_overflow`
- Runs `clawvault emergency-save` from last known state
- Parses session transcript to extract what was happening
- Works even when agent can't respond

### Layer 4: Auto-Recap on Bootstrap
- Check for "dirty death" flag on startup
- If found, inject recap + context death notice
- Agent knows it died and can resume

## Commands

### `clawvault checkpoint`
Quick state save (runs in <1s):
```bash
clawvault checkpoint --working-on "docs study" --focus "config parsing"
```

### `clawvault emergency-save`
Called by gateway when context overflows:
```bash
clawvault emergency-save --session-file ~/.openclaw/sessions/xxx.jsonl
```
- Parses last N messages from transcript
- Extracts what agent was doing
- Creates emergency handoff

### `clawvault recover`
Check for dirty death and get recovery info:
```bash
clawvault recover
# Returns: { died: true, recap: "...", lastHandoff: "..." }
```

## State Files

```
memory/
├── .clawvault/
│   ├── session-state.json    # Current session tracker
│   ├── last-checkpoint.json  # Quick checkpoint data
│   └── dirty-death.flag      # Set on crash, cleared on clean exit
```

## Integration Points

### AGENTS.md Bootstrap
```markdown
## Every Session
1. Run `clawvault recover` - check if last session died
2. If died: load emergency handoff, acknowledge context death
3. Run `clawvault recap` for normal continuity
```

### HEARTBEAT.md
```markdown
## Checkpoint (every 4-6 heartbeats)
- Run `clawvault checkpoint` with current focus
```

### OpenClaw Hook (context-death-handler)
```typescript
const handler: HookHandler = async (event) => {
  if (event.type === 'agent' && event.action === 'context_overflow') {
    await execSync('clawvault emergency-save --session-file ' + event.context.sessionFile);
  }
};
```

## Implementation Priority

1. ✅ `clawvault handoff` - Already exists
2. 🔲 `clawvault checkpoint` - Quick version of handoff
3. 🔲 `clawvault emergency-save` - Parse transcript on crash
4. 🔲 `clawvault recover` - Detect dirty death
5. 🔲 OpenClaw hook - Trigger emergency save
6. 🔲 Bootstrap integration - Auto-inject on restart

## Open Questions

- Does OpenClaw emit an event on context overflow? Need to check.
- Can we detect "about to overflow" before it happens?
- Should checkpoint be a cron job or HEARTBEAT task?

### hooks/clawvault/HOOK.md

---
name: clawvault
description: "Context death resilience - auto-checkpoint and recovery detection"
metadata:
  openclaw:
    emoji: "🐘"
    events: ["gateway:startup", "command:new"]
    requires:
      bins: ["clawvault"]
---

# ClawVault Hook

Integrates ClawVault's context death resilience into OpenClaw:

- **On gateway startup**: Checks for context death, alerts agent
- **On /new command**: Auto-checkpoints before session reset

## Installation

```bash
npm install -g clawvault
openclaw hooks install clawvault
openclaw hooks enable clawvault
```

## Requirements

- ClawVault CLI installed globally
- Vault initialized (`clawvault setup` or `CLAWVAULT_PATH` set)

## What It Does

### Gateway Startup

1. Runs `clawvault recover --clear`
2. If context death detected, injects warning into first agent turn
3. Clears dirty death flag for clean session start

### Command: /new

1. Creates automatic checkpoint with session info
2. Captures state even if agent forgot to handoff
3. Ensures continuity across session resets

## No Configuration Needed

Just enable the hook. It auto-detects vault path via:

1. `CLAWVAULT_PATH` environment variable
2. Walking up from cwd to find `.clawvault.json`

### templates/checkpoint.md

---
title: "Checkpoint {{datetime}}"
date: {{date}}
type: {{type}}
---

# Checkpoint

## Working On
- 

## Focus
- 

## Blocked
- 

## Notes
- 

### templates/daily-note.md

---
title: "{{date}}"
date: {{date}}
type: {{type}}
---

# {{date}}

## Focus
- 

## Wins
- 

## Notes
- 

## Next
- [ ]

### templates/daily.md

---
title: "{{date}}"
date: {{date}}
type: {{type}}
---

# {{date}}

## Focus
- 

## Wins
- 

## Notes
- 

## Next
- [ ]

### templates/decision.md

---
title: "{{title}}"
date: {{date}}
type: {{type}}
status: decided
---

# Decision: {{title}}

## Context
- 

## Decision
- 

## Consequences
- 

### templates/handoff.md

---
title: "Handoff {{datetime}}"
date: {{date}}
type: {{type}}
---

# Session Handoff

## Working On
- 

## Blocked
- 

## Next
- [ ]

## Notes
- 

### templates/lesson.md

---
title: "{{title}}"
date: {{date}}
type: {{type}}
---

# Lesson: {{title}}

## Insight
- 

## Evidence
- 

## Application
- 

### templates/person.md

---
title: "{{title}}"
date: {{date}}
type: {{type}}
relationship: contact
---

# {{title}}

## Context
- 

## Details
- Contact:
- Role:
- Timezone:

## History
- {{date}}: 

### templates/project.md

---
title: "{{title}}"
date: {{date}}
type: {{type}}
status: active
---

# {{title}}

## Objective
- 

## Status
- [ ] Planning
- [ ] In progress
- [ ] Blocked
- [ ] Done

## Next
- [ ]

## Notes
- 


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pin-alt",
  "slug": "2026-02-10-clawhub-clawvault-1-5-1",
  "displayName": "2026 02 10 Clawhub Clawvault 1.5.1",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770876286850,
    "commit": "https://github.com/openclaw/skills/commit/17c27532596fd1a4dbb81c5b1fcd063f878c827e"
  },
  "history": []
}
```

### bin/clawvault.js

```javascript
#!/usr/bin/env node

/**
 * ClawVault CLI 🐘
 * An elephant never forgets.
 */

import { Command } from 'commander';
import chalk from 'chalk';
import * as fs from 'fs';
import * as path from 'path';
import { spawn } from 'child_process';
import {
  ClawVault,
  createVault,
  findVault,
  QmdUnavailableError,
  QMD_INSTALL_COMMAND
} from '../dist/index.js';

const program = new Command();

const CLI_VERSION = (() => {
  try {
    const pkgUrl = new URL('../package.json', import.meta.url);
    const pkg = JSON.parse(fs.readFileSync(pkgUrl, 'utf-8'));
    return pkg.version || '0.0.0';
  } catch {
    return '0.0.0';
  }
})();

// Helper to get vault (required for most commands)
// Checks: 1) explicit path, 2) CLAWVAULT_PATH env, 3) walk up from cwd
async function getVault(vaultPath) {
  // Explicit path takes priority
  if (vaultPath) {
    const vault = new ClawVault(path.resolve(vaultPath));
    await vault.load();
    return vault;
  }
  
  // Check environment variable
  const envPath = process.env.CLAWVAULT_PATH;
  if (envPath) {
    const vault = new ClawVault(path.resolve(envPath));
    await vault.load();
    return vault;
  }
  
  // Walk up from cwd
  const vault = await findVault();
  if (!vault) {
    console.error(chalk.red('Error: No ClawVault found. Run `clawvault init` first.'));
    console.log(chalk.dim('Tip: Set CLAWVAULT_PATH environment variable to your vault path'));
    process.exit(1);
  }
  return vault;
}

function resolveVaultPath(vaultPath) {
  if (vaultPath) {
    return path.resolve(vaultPath);
  }
  if (process.env.CLAWVAULT_PATH) {
    return path.resolve(process.env.CLAWVAULT_PATH);
  }
  let current = process.cwd();
  while (true) {
    if (fs.existsSync(path.join(current, '.clawvault.json'))) {
      return current;
    }
    const parent = path.dirname(current);
    if (parent === current) {
      console.error(chalk.red('Error: No ClawVault found. Run `clawvault init` first.'));
      console.log(chalk.dim('Tip: Set CLAWVAULT_PATH environment variable to your vault path'));
      process.exit(1);
    }
    current = parent;
  }
}

async function runQmd(args) {
  return new Promise((resolve, reject) => {
    const proc = spawn('qmd', args, { stdio: 'inherit' });
    proc.on('close', (code) => {
      if (code === 0) resolve();
      else reject(new Error(`qmd exited with code ${code}`));
    });
    proc.on('error', (err) => {
      if (err?.code === 'ENOENT') {
        reject(new QmdUnavailableError());
      } else {
        reject(err);
      }
    });
  });
}

function printQmdMissing() {
  console.error(chalk.red('Error: ClawVault requires qmd.'));
  console.log(chalk.dim(`Install: ${QMD_INSTALL_COMMAND}`));
}

program
  .name('clawvault')
  .description('🐘 An elephant never forgets. Structured memory for AI agents.')
  .version(CLI_VERSION);

// === INIT ===
program
  .command('init [path]')
  .description('Initialize a new ClawVault')
  .option('-n, --name <name>', 'Vault name')
  .option('--qmd', 'Set up qmd semantic search collection')
  .option('--qmd-collection <name>', 'qmd collection name (defaults to vault name)')
  .action(async (vaultPath, options) => {
    const targetPath = vaultPath || '.';
    console.log(chalk.cyan(`\n🐘 Initializing ClawVault at ${path.resolve(targetPath)}...\n`));
    
    try {
      const vault = await createVault(targetPath, {
        name: options.name || path.basename(path.resolve(targetPath)),
        qmdCollection: options.qmdCollection
      });
      
      console.log(chalk.green('✓ Vault created'));
      console.log(chalk.dim(`  Categories: ${vault.getCategories().join(', ')}`));

      // Always set up qmd collection (qmd is required)
      console.log(chalk.cyan('\nSetting up qmd collection...'));
      try {
        await runQmd([
          'collection',
          'add',
          vault.getQmdRoot(),
          '--name',
          vault.getQmdCollection(),
          '--mask',
          '**/*.md'
        ]);
        console.log(chalk.green('✓ qmd collection created'));
      } catch (err) {
        // Collection might already exist
        console.log(chalk.yellow('⚠ qmd collection may already exist'));
      }
      
      console.log(chalk.green('\n✅ ClawVault ready!\n'));
      console.log(chalk.dim('Next steps:'));
      console.log(chalk.dim('  clawvault store --category inbox --title "My note" --content "Hello world"'));
      console.log(chalk.dim('  clawvault search "hello"'));
      console.log();
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === SETUP ===
program
  .command('setup')
  .description('Auto-discover and configure a ClawVault')
  .action(async () => {
    try {
      const { setupCommand } = await import('../dist/commands/setup.js');
      await setupCommand();
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === STORE ===
program
  .command('store')
  .description('Store a new memory')
  .requiredOption('-c, --category <category>', 'Category (preferences, decisions, patterns, people, projects, goals, transcripts, inbox)')
  .requiredOption('-t, --title <title>', 'Document title')
  .option('--content <content>', 'Content body')
  .option('-f, --file <file>', 'Read content from file')
  .option('--stdin', 'Read content from stdin')
  .option('--overwrite', 'Overwrite if exists')
  .option('--no-index', 'Skip qmd index update (auto-updates by default)')
  .option('--embed', 'Also update qmd embeddings for vector search')
  .option('-v, --vault <path>', 'Vault path (default: find nearest)')
  .action(async (options) => {
    try {
      const vault = await getVault(options.vault);
      
      let content = options.content || '';
      
      if (options.file) {
        content = fs.readFileSync(options.file, 'utf-8');
      } else if (options.stdin) {
        content = fs.readFileSync(0, 'utf-8');
      }
      
      const doc = await vault.store({
        category: options.category,
        title: options.title,
        content,
        overwrite: options.overwrite
      });
      
      console.log(chalk.green(`✓ Stored: ${doc.id}`));
      console.log(chalk.dim(`  Path: ${doc.path}`));
      
      // Auto-update qmd index unless --no-index
      if (options.index !== false) {
        const collection = vault.getQmdCollection();
        await runQmd(collection ? ['update', '-c', collection] : ['update']);
        if (options.embed) {
          await runQmd(collection ? ['embed', '-c', collection] : ['embed']);
        }
      }
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === CAPTURE ===
program
  .command('capture <note>')
  .description('Quick capture to inbox')
  .option('-t, --title <title>', 'Note title')
  .option('-v, --vault <path>', 'Vault path')
  .option('--no-index', 'Skip qmd index update')
  .action(async (note, options) => {
    try {
      const vault = await getVault(options.vault);
      const doc = await vault.capture(note, options.title);
      console.log(chalk.green(`✓ Captured: ${doc.id}`));
      
      // Auto-update qmd index unless --no-index
      if (options.index !== false) {
        const collection = vault.getQmdCollection();
        await runQmd(collection ? ['update', '-c', collection] : ['update']);
      }
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === SEARCH ===
program
  .command('search <query>')
  .description('Search the vault via qmd (BM25)')
  .option('-n, --limit <n>', 'Max results', '10')
  .option('-c, --category <category>', 'Filter by category')
  .option('--tags <tags>', 'Filter by tags (comma-separated)')
  .option('--full', 'Include full content in results')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (query, options) => {
    try {
      const vault = await getVault(options.vault);
      
      const results = await vault.find(query, {
        limit: parseInt(options.limit),
        category: options.category,
        tags: options.tags?.split(',').map(t => t.trim()),
        fullContent: options.full
      });
      
      if (options.json) {
        console.log(JSON.stringify(results, null, 2));
        return;
      }
      
      if (results.length === 0) {
        console.log(chalk.yellow('No results found.'));
        return;
      }
      
      console.log(chalk.cyan(`\n🔍 Found ${results.length} result(s) for "${query}":\n`));
      
      for (const result of results) {
        const scoreBar = '█'.repeat(Math.round(result.score * 10)).padEnd(10, '░');
        console.log(chalk.green(`📄 ${result.document.title}`));
        console.log(chalk.dim(`   ${result.document.category}/${result.document.id.split('/').pop()}`));
        console.log(chalk.dim(`   Score: ${scoreBar} ${(result.score * 100).toFixed(0)}%`));
        if (result.snippet) {
          console.log(chalk.white(`   ${result.snippet.split('\n')[0].slice(0, 80)}...`));
        }
        console.log();
      }
    } catch (err) {
      if (err instanceof QmdUnavailableError) {
        printQmdMissing();
        process.exit(1);
      }
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === VSEARCH (qmd semantic search) ===
program
  .command('vsearch <query>')
  .description('Semantic search via qmd (requires qmd installed)')
  .option('-n, --limit <n>', 'Max results', '5')
  .option('-c, --category <category>', 'Filter by category')
  .option('--tags <tags>', 'Filter by tags (comma-separated)')
  .option('--full', 'Include full content in results')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (query, options) => {
    try {
      const vault = await getVault(options.vault);
      
      const results = await vault.vsearch(query, {
        limit: parseInt(options.limit),
        category: options.category,
        tags: options.tags?.split(',').map(t => t.trim()),
        fullContent: options.full
      });
      
      if (options.json) {
        console.log(JSON.stringify(results, null, 2));
        return;
      }
      
      if (results.length === 0) {
        console.log(chalk.yellow('No results found.'));
        return;
      }
      
      console.log(chalk.cyan(`\n🧠 Found ${results.length} result(s) for "${query}":\n`));
      
      for (const result of results) {
        const scoreBar = '█'.repeat(Math.round(result.score * 10)).padEnd(10, '░');
        console.log(chalk.green(`📄 ${result.document.title}`));
        console.log(chalk.dim(`   ${result.document.category}/${result.document.id.split('/').pop()}`));
        console.log(chalk.dim(`   Score: ${scoreBar} ${(result.score * 100).toFixed(0)}%`));
        if (result.snippet) {
          console.log(chalk.white(`   ${result.snippet.split('\n')[0].slice(0, 80)}...`));
        }
        console.log();
      }
    } catch (err) {
      if (err instanceof QmdUnavailableError) {
        printQmdMissing();
        process.exit(1);
      }
      console.error(chalk.red(`Error: ${err.message}`));
      console.log(chalk.dim(`\nTip: Install qmd: ${QMD_INSTALL_COMMAND}`));
      process.exit(1);
    }
  });

// === LIST ===
program
  .command('list [category]')
  .description('List documents')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (category, options) => {
    try {
      const vault = await getVault(options.vault);
      const docs = await vault.list(category);
      
      if (options.json) {
        console.log(JSON.stringify(docs.map(d => ({
          id: d.id,
          title: d.title,
          category: d.category,
          tags: d.tags,
          modified: d.modified
        })), null, 2));
        return;
      }
      
      if (docs.length === 0) {
        console.log(chalk.yellow('No documents found.'));
        return;
      }
      
      console.log(chalk.cyan(`\n📚 ${docs.length} document(s)${category ? ` in ${category}` : ''}:\n`));
      
      // Group by category
      const grouped = {};
      for (const doc of docs) {
        grouped[doc.category] = grouped[doc.category] || [];
        grouped[doc.category].push(doc);
      }
      
      for (const [cat, catDocs] of Object.entries(grouped)) {
        console.log(chalk.yellow(`${cat}/`));
        for (const doc of catDocs) {
          console.log(chalk.dim(`  - ${doc.title}`));
        }
      }
      console.log();
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === GET ===
program
  .command('get <id>')
  .description('Get a document by ID')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (id, options) => {
    try {
      const vault = await getVault(options.vault);
      const doc = await vault.get(id);
      
      if (!doc) {
        console.error(chalk.red(`Document not found: ${id}`));
        process.exit(1);
      }
      
      if (options.json) {
        console.log(JSON.stringify(doc, null, 2));
        return;
      }
      
      console.log(chalk.cyan(`\n📄 ${doc.title}\n`));
      console.log(chalk.dim(`Category: ${doc.category}`));
      console.log(chalk.dim(`Path: ${doc.path}`));
      console.log(chalk.dim(`Tags: ${doc.tags.join(', ') || 'none'}`));
      console.log(chalk.dim(`Links: ${doc.links.join(', ') || 'none'}`));
      console.log(chalk.dim(`Modified: ${doc.modified.toISOString()}`));
      console.log(chalk.dim('---'));
      console.log(doc.content);
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === STATS ===
program
  .command('stats')
  .description('Show vault statistics')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    try {
      const vault = await getVault(options.vault);
      const stats = await vault.stats();
      
      if (options.json) {
        console.log(JSON.stringify(stats, null, 2));
        return;
      }
      
      console.log(chalk.cyan(`\n🐘 ${vault.getName()} Stats\n`));
      console.log(chalk.dim(`Path: ${vault.getPath()}`));
      console.log(`Documents: ${chalk.green(stats.documents)}`);
      console.log(`Links: ${chalk.blue(stats.links)}`);
      console.log(`Tags: ${chalk.yellow(stats.tags.length)}`);
      console.log();
      console.log(chalk.dim('By category:'));
      for (const [cat, count] of Object.entries(stats.categories)) {
        console.log(chalk.dim(`  ${cat}: ${count}`));
      }
      console.log();
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === SYNC ===
program
  .command('sync <target>')
  .description('Sync vault to another location (e.g., for Obsidian)')
  .option('--delete', 'Delete orphan files in target')
  .option('--dry-run', "Show what would be synced without syncing")
  .option('-v, --vault <path>', 'Vault path')
  .action(async (target, options) => {
    try {
      const vault = await getVault(options.vault);
      
      console.log(chalk.cyan(`\n🔄 Syncing to ${target}...\n`));
      
      const result = await vault.sync({
        target,
        deleteOrphans: options.delete,
        dryRun: options.dryRun
      });
      
      if (options.dryRun) {
        console.log(chalk.yellow('DRY RUN - no changes made\n'));
      }
      
      if (result.copied.length > 0) {
        console.log(chalk.green(`Copied: ${result.copied.length} files`));
        for (const f of result.copied.slice(0, 5)) {
          console.log(chalk.dim(`  + ${f}`));
        }
        if (result.copied.length > 5) {
          console.log(chalk.dim(`  ... and ${result.copied.length - 5} more`));
        }
      }
      
      if (result.deleted.length > 0) {
        console.log(chalk.red(`Deleted: ${result.deleted.length} files`));
      }
      
      if (result.unchanged.length > 0) {
        console.log(chalk.dim(`Unchanged: ${result.unchanged.length} files`));
      }
      
      if (result.errors.length > 0) {
        console.log(chalk.red(`\nErrors:`));
        for (const e of result.errors) {
          console.log(chalk.red(`  ${e}`));
        }
      }
      
      console.log();
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === REINDEX ===
program
  .command('reindex')
  .description('Rebuild the search index')
  .option('-v, --vault <path>', 'Vault path')
  .option('--qmd', 'Also update qmd embeddings')
  .action(async (options) => {
    try {
      const vault = await getVault(options.vault);
      
      console.log(chalk.cyan('\n🔄 Reindexing...\n'));
      
      const count = await vault.reindex();
      console.log(chalk.green(`✓ Indexed ${count} documents`));
      
      if (options.qmd) {
        console.log(chalk.cyan('Updating qmd embeddings...'));
        const collection = vault.getQmdCollection();
        await runQmd(collection ? ['update', '-c', collection] : ['update']);
        console.log(chalk.green('✓ qmd updated'));
      }
      
      console.log();
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === REMEMBER (type-based storage) ===
program
  .command('remember <type> <title>')
  .description('Store a memory with type classification (fact|feeling|decision|lesson|commitment|preference|relationship|project)')
  .option('--content <content>', 'Content body')
  .option('-f, --file <file>', 'Read content from file')
  .option('--stdin', 'Read content from stdin')
  .option('-v, --vault <path>', 'Vault path')
  .option('--no-index', 'Skip qmd index update')
  .action(async (type, title, options) => {
    const validTypes = ['fact', 'feeling', 'decision', 'lesson', 'commitment', 'preference', 'relationship', 'project'];
    if (!validTypes.includes(type)) {
      console.error(chalk.red(`Invalid type: ${type}`));
      console.error(chalk.dim(`Valid types: ${validTypes.join(', ')}`));
      process.exit(1);
    }
    
    try {
      const vault = await getVault(options.vault);
      
      let content = options.content || '';
      if (options.file) {
        content = fs.readFileSync(options.file, 'utf-8');
      } else if (options.stdin) {
        content = fs.readFileSync(0, 'utf-8');
      }
      
      const doc = await vault.remember(type, title, content);
      console.log(chalk.green(`✓ Remembered (${type}): ${doc.id}`));
      
      // Auto-update qmd index unless --no-index
      if (options.index !== false) {
        const collection = vault.getQmdCollection();
        await runQmd(collection ? ['update', '-c', collection] : ['update']);
      }
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === WAKE (session start) ===
program
  .command('wake')
  .description('Start a session (recover + recap + summary)')
  .option('-n, --handoff-limit <n>', 'Number of recent handoffs to include', '3')
  .option('--full', 'Show full recap (default: brief)')
  .option('-v, --vault <path>', 'Vault path')
  .action(async (options) => {
    try {
      const vaultPath = resolveVaultPath(options.vault);
      const { wake } = await import('../dist/commands/wake.js');
      const { formatRecoveryInfo } = await import('../dist/commands/recover.js');
      const result = await wake({
        vaultPath,
        handoffLimit: parseInt(options.handoffLimit),
        brief: !options.full
      });

      console.log(chalk.cyan('\n🌅 ClawVault Wake\n'));
      console.log(formatRecoveryInfo(result.recovery));
      console.log();
      console.log(chalk.cyan('Recap'));
      console.log(result.recapMarkdown.trim());
      console.log();
      console.log(chalk.green(`You were working on: ${result.summary}`));

      process.exitCode = result.recovery.died ? 1 : 0;
    } catch (err) {
      if (err instanceof QmdUnavailableError) {
        printQmdMissing();
        process.exit(1);
      }
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === SLEEP (session end) ===
program
  .command('sleep <summary>')
  .description('End a session with a handoff (and optional git commit)')
  .option('-n, --next <items>', 'Next steps (comma-separated)')
  .option('-b, --blocked <items>', 'Blocked items (comma-separated)')
  .option('-d, --decisions <items>', 'Key decisions made (comma-separated)')
  .option('-q, --questions <items>', 'Open questions (comma-separated)')
  .option('-f, --feeling <state>', 'Emotional/energy state')
  .option('-s, --session <key>', 'Session key')
  .option('--index', 'Update qmd index after handoff')
  .option('--no-git', 'Skip git commit prompt')
  .option('-v, --vault <path>', 'Vault path')
  .action(async (summary, options) => {
    try {
      const vaultPath = resolveVaultPath(options.vault);
      const { sleep } = await import('../dist/commands/sleep.js');
      const result = await sleep({
        workingOn: summary,
        next: options.next,
        blocked: options.blocked,
        decisions: options.decisions,
        questions: options.questions,
        feeling: options.feeling,
        sessionKey: options.session,
        vaultPath,
        index: options.index,
        git: options.git
      });

      console.log(chalk.green(`✓ Handoff saved: ${result.document.id}`));
      console.log(chalk.dim(`  Path: ${result.document.path}`));
      console.log(chalk.dim(`  Working on: ${result.handoff.workingOn.join(', ')}`));
      if (result.handoff.nextSteps.length > 0) {
        console.log(chalk.dim(`  Next: ${result.handoff.nextSteps.join(', ')}`));
      } else {
        console.log(chalk.dim('  Next: (none)'));
      }
      if (result.handoff.blocked.length > 0) {
        console.log(chalk.dim(`  Blocked: ${result.handoff.blocked.join(', ')}`));
      } else {
        console.log(chalk.dim('  Blocked: (none)'));
      }
      if (result.handoff.decisions?.length) {
        console.log(chalk.dim(`  Decisions: ${result.handoff.decisions.join(', ')}`));
      }
      if (result.handoff.openQuestions?.length) {
        console.log(chalk.dim(`  Questions: ${result.handoff.openQuestions.join(', ')}`));
      }
      if (result.handoff.feeling) {
        console.log(chalk.dim(`  Feeling: ${result.handoff.feeling}`));
      }
      if (options.index) {
        console.log(chalk.dim('  qmd: index updated'));
      }
      if (result.git) {
        if (result.git.committed) {
          console.log(chalk.green(`✓ Git commit created${result.git.message ? `: ${result.git.message}` : ''}`));
        } else if (result.git.skippedReason === 'clean') {
          console.log(chalk.dim('  Git: clean'));
        } else if (result.git.skippedReason === 'declined') {
          console.log(chalk.dim('  Git: commit skipped'));
        }
      }
    } catch (err) {
      if (err instanceof QmdUnavailableError) {
        printQmdMissing();
        process.exit(1);
      }
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === HANDOFF (session bridge) ===
program
  .command('handoff')
  .description('Create a session handoff document')
  .requiredOption('-w, --working-on <items>', 'What I was working on (comma-separated)')
  .option('-b, --blocked <items>', 'What is blocked (comma-separated)')
  .option('-n, --next <items>', 'What comes next (comma-separated)')
  .option('-d, --decisions <items>', 'Key decisions made (comma-separated)')
  .option('-q, --questions <items>', 'Open questions (comma-separated)')
  .option('-f, --feeling <state>', 'Emotional/energy state')
  .option('-s, --session <key>', 'Session key')
  .option('-v, --vault <path>', 'Vault path')
  .option('--no-index', 'Skip qmd index update (auto-updates by default)')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    try {
      const vault = await getVault(options.vault);
      
      const handoff = {
        workingOn: options.workingOn.split(',').map(s => s.trim()),
        blocked: options.blocked ? options.blocked.split(',').map(s => s.trim()) : [],
        nextSteps: options.next ? options.next.split(',').map(s => s.trim()) : [],
        decisions: options.decisions ? options.decisions.split(',').map(s => s.trim()) : undefined,
        openQuestions: options.questions ? options.questions.split(',').map(s => s.trim()) : undefined,
        feeling: options.feeling,
        sessionKey: options.session
      };
      
      const doc = await vault.createHandoff(handoff);
      
      if (options.json) {
        console.log(JSON.stringify({ id: doc.id, path: doc.path, handoff }, null, 2));
      } else {
        console.log(chalk.green(`✓ Handoff created: ${doc.id}`));
        console.log(chalk.dim(`  Path: ${doc.path}`));
      }
      
      // Auto-update qmd index unless --no-index
      if (options.index !== false) {
        const collection = vault.getQmdCollection();
        await runQmd(collection ? ['update', '-c', collection] : ['update']);
      }
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === RECAP (session bootstrap) ===
program
  .command('recap')
  .description('Generate a session recap - who I was (bootstrap hook)')
  .option('-n, --handoff-limit <n>', 'Number of recent handoffs to include', '3')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .option('--markdown', 'Output as markdown (default)')
  .option('--brief', 'Minimal output for token savings')
  .action(async (options) => {
    try {
      const vault = await getVault(options.vault);
      
      const recap = await vault.generateRecap({
        handoffLimit: parseInt(options.handoffLimit),
        brief: options.brief
      });
      
      if (options.json) {
        console.log(JSON.stringify(recap, null, 2));
        return;
      }
      
      // Output as markdown (default)
      const md = vault.formatRecap(recap, { brief: options.brief });
      console.log(md);
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === SHELL INIT ===
program
  .command('shell-init')
  .description('Output shell integration for ClawVault')
  .action(async () => {
    try {
      const { shellInit } = await import('../dist/commands/shell-init.js');
      console.log(shellInit());
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === TEMPLATE ===
const template = program
  .command('template')
  .description('Manage templates');

template
  .command('list')
  .description('List available templates')
  .option('-v, --vault <path>', 'Vault path')
  .action(async (options) => {
    try {
      const { listTemplates } = await import('../dist/commands/template.js');
      const templates = listTemplates({ vaultPath: options.vault });
      if (templates.length === 0) {
        console.log(chalk.yellow('No templates found.'));
        return;
      }
      console.log(chalk.cyan('\n📄 Templates:\n'));
      for (const name of templates) {
        console.log(`- ${name}`);
      }
      console.log();
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

template
  .command('create <name>')
  .description('Create a file from a template')
  .option('-t, --title <title>', 'Document title')
  .option('-v, --vault <path>', 'Vault path')
  .action(async (name, options) => {
    try {
      const { createFromTemplate } = await import('../dist/commands/template.js');
      const result = createFromTemplate(name, {
        title: options.title,
        vaultPath: options.vault
      });
      console.log(chalk.green(`✓ Created from template: ${name}`));
      console.log(chalk.dim(`  Output: ${result.outputPath}`));
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

template
  .command('add <file>')
  .description('Add a custom template')
  .requiredOption('--name <name>', 'Template name')
  .option('-v, --vault <path>', 'Vault path')
  .action(async (file, options) => {
    try {
      const { addTemplate } = await import('../dist/commands/template.js');
      const result = addTemplate(file, {
        name: options.name,
        vaultPath: options.vault
      });
      console.log(chalk.green(`✓ Template added: ${result.name}`));
      console.log(chalk.dim(`  Path: ${result.templatePath}`));
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === DOCTOR (health check) ===
program
  .command('doctor')
  .description('Check ClawVault setup health')
  .option('-v, --vault <path>', 'Vault path')
  .action(async (options) => {
    try {
      const { doctor } = await import('../dist/commands/doctor.js');
      const report = await doctor(options.vault);

      console.log(chalk.cyan('\n🩺 ClawVault Health Check\n'));
      if (report.vaultPath) {
        console.log(chalk.dim(`Vault: ${report.vaultPath}`));
        console.log();
      }

      for (const check of report.checks) {
        const prefix = check.status === 'ok'
          ? chalk.green('✓')
          : check.status === 'warn'
            ? chalk.yellow('⚠')
            : chalk.red('✗');
        const detail = check.detail ? ` — ${check.detail}` : '';
        console.log(`${prefix} ${check.label}${detail}`);
        if (check.hint) {
          console.log(chalk.dim(`  ${check.hint}`));
        }
      }

      const issues = report.warnings + report.errors;
      console.log();
      if (issues === 0) {
        console.log(chalk.green('✅ ClawVault is healthy!\n'));
      } else {
        console.log(chalk.yellow(`⚠ ${issues} issue(s) found\n`));
      }
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === ENTITIES ===
program
  .command('entities')
  .description('List all linkable entities in the vault')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    try {
      const vaultPath = options.vault || process.env.CLAWVAULT_PATH;
      if (!vaultPath) {
        console.error(chalk.red('Error: No vault path. Set CLAWVAULT_PATH or use -v'));
        process.exit(1);
      }
      
      const { entitiesCommand } = await import('../dist/commands/entities.js');
      await entitiesCommand({ json: options.json });
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === LINK ===
program
  .command('link [file]')
  .description('Auto-link entity mentions in markdown files')
  .option('--all', 'Link all files in vault')
  .option('--backlinks <file>', 'Show backlinks to a file')
  .option('--dry-run', 'Show what would be linked without changing files')
  .option('--orphans', 'List broken wiki-links')
  .option('--rebuild', 'Rebuild backlinks index')
  .option('-v, --vault <path>', 'Vault path')
  .action(async (file, options) => {
    try {
      const vaultPath = options.vault || process.env.CLAWVAULT_PATH;
      if (!vaultPath) {
        console.error(chalk.red('Error: No vault path. Set CLAWVAULT_PATH or use -v'));
        process.exit(1);
      }
      
      const { linkCommand } = await import('../dist/commands/link.js');
      await linkCommand(file, {
        all: options.all,
        dryRun: options.dryRun,
        backlinks: options.backlinks,
        orphans: options.orphans,
        rebuild: options.rebuild
      });
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === CHECKPOINT ===
program
  .command('checkpoint')
  .description('Quick state checkpoint for context death resilience')
  .option('--working-on <text>', 'What you are currently working on')
  .option('--focus <text>', 'Current focus area')
  .option('--blocked <text>', 'What is blocking progress')
  .option('--urgent', 'Trigger OpenClaw wake after checkpoint')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    try {
      const vaultPath = options.vault || process.env.CLAWVAULT_PATH;
      if (!vaultPath) {
        console.error(chalk.red('Error: No vault path. Set CLAWVAULT_PATH or use -v'));
        process.exit(1);
      }
      
      const { checkpoint } = await import('../dist/commands/checkpoint.js');
      const data = await checkpoint({
        vaultPath: path.resolve(vaultPath),
        workingOn: options.workingOn,
        focus: options.focus,
        blocked: options.blocked,
        urgent: options.urgent
      });
      
      if (options.json) {
        console.log(JSON.stringify(data, null, 2));
      } else {
        console.log(chalk.green('✓ Checkpoint saved'));
        console.log(chalk.dim(`  Timestamp: ${data.timestamp}`));
        if (data.workingOn) console.log(chalk.dim(`  Working on: ${data.workingOn}`));
        if (data.focus) console.log(chalk.dim(`  Focus: ${data.focus}`));
        if (data.blocked) console.log(chalk.dim(`  Blocked: ${data.blocked}`));
        if (data.urgent) console.log(chalk.dim('  Urgent: yes'));
      }
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === RECOVER ===
program
  .command('recover')
  .description('Check for context death and recover state')
  .option('--clear', 'Clear the dirty death flag after recovery')
  .option('--verbose', 'Show full checkpoint and handoff content')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    try {
      const vaultPath = options.vault || process.env.CLAWVAULT_PATH;
      if (!vaultPath) {
        console.error(chalk.red('Error: No vault path. Set CLAWVAULT_PATH or use -v'));
        process.exit(1);
      }
      
      const { recover, formatRecoveryInfo } = await import('../dist/commands/recover.js');
      const info = await recover(path.resolve(vaultPath), {
        clearFlag: options.clear,
        verbose: options.verbose
      });
      
      if (options.json) {
        console.log(JSON.stringify(info, null, 2));
      } else {
        console.log(formatRecoveryInfo(info, { verbose: options.verbose }));
      }
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === STATUS ===
program
  .command('status')
  .description('Show vault health and status')
  .option('-v, --vault <path>', 'Vault path')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    try {
      const vaultPath = options.vault || process.env.CLAWVAULT_PATH;
      if (!vaultPath) {
        console.error(chalk.red('Error: No vault path. Set CLAWVAULT_PATH or use -v'));
        process.exit(1);
      }

      const { statusCommand } = await import('../dist/commands/status.js');
      await statusCommand(path.resolve(vaultPath), { json: options.json });
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === CLEAN-EXIT ===
program
  .command('clean-exit')
  .description('Mark session as cleanly exited (clears dirty death flag)')
  .option('-v, --vault <path>', 'Vault path')
  .action(async (options) => {
    try {
      const vaultPath = options.vault || process.env.CLAWVAULT_PATH;
      if (!vaultPath) {
        console.error(chalk.red('Error: No vault path. Set CLAWVAULT_PATH or use -v'));
        process.exit(1);
      }
      
      const { cleanExit } = await import('../dist/commands/checkpoint.js');
      await cleanExit(path.resolve(vaultPath));
      console.log(chalk.green('✓ Clean exit recorded'));
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// === REPAIR-SESSION ===
program
  .command('repair-session')
  .description('Repair corrupted OpenClaw session transcripts')
  .option('-s, --session <id>', 'Session ID (defaults to current main session)')
  .option('-a, --agent <id>', 'Agent ID (defaults to configured agent)')
  .option('--backup', 'Create backup before repair (default: true)', true)
  .option('--no-backup', 'Skip backup creation')
  .option('--dry-run', 'Show what would be repaired without writing')
  .option('--list', 'List available sessions')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    try {
      const {
        repairSessionCommand,
        formatRepairResult,
        listAgentSessions
      } = await import('../dist/commands/repair-session.js');
      
      // List mode
      if (options.list) {
        console.log(listAgentSessions(options.agent));
        return;
      }
      
      const result = await repairSessionCommand({
        sessionId: options.session,
        agentId: options.agent,
        backup: options.backup,
        dryRun: options.dryRun
      });
      
      if (options.json) {
        console.log(JSON.stringify(result, null, 2));
      } else {
        console.log(formatRepairResult(result, { dryRun: options.dryRun }));
      }
      
      // Exit with code 1 if corruption was found but not fixed (dry-run)
      if (result.corruptedEntries.length > 0 && !result.repaired) {
        process.exit(1);
      }
    } catch (err) {
      console.error(chalk.red(`Error: ${err.message}`));
      process.exit(1);
    }
  });

// Parse and run
program.parse();
```

### hooks/clawvault/handler.js

```javascript
/**
 * ClawVault OpenClaw Hook
 * 
 * Provides automatic context death resilience:
 * - gateway:startup → detect context death, inject recovery info
 * - command:new → auto-checkpoint before session reset
 * 
 * SECURITY: Uses execFileSync (no shell) to prevent command injection
 */

import { execFileSync } from 'child_process';
import * as fs from 'fs';
import * as path from 'path';

// Sanitize string for safe display (prevent prompt injection via control chars)
function sanitizeForDisplay(str) {
  if (typeof str !== 'string') return '';
  // Remove control characters, limit length, escape markdown
  return str
    .replace(/[\x00-\x1f\x7f]/g, '') // Remove control chars
    .replace(/[`*_~\[\]]/g, '\\$&')  // Escape markdown
    .slice(0, 200);                   // Limit length
}

// Validate vault path - must be absolute and exist
function validateVaultPath(vaultPath) {
  if (!vaultPath || typeof vaultPath !== 'string') return null;
  
  // Resolve to absolute path
  const resolved = path.resolve(vaultPath);
  
  // Must be absolute
  if (!path.isAbsolute(resolved)) return null;
  
  // Must exist and be a directory
  try {
    const stat = fs.statSync(resolved);
    if (!stat.isDirectory()) return null;
  } catch {
    return null;
  }
  
  // Must contain .clawvault.json
  const configPath = path.join(resolved, '.clawvault.json');
  if (!fs.existsSync(configPath)) return null;
  
  return resolved;
}

// Find vault by walking up directories
function findVaultPath() {
  // Check env first
  if (process.env.CLAWVAULT_PATH) {
    return validateVaultPath(process.env.CLAWVAULT_PATH);
  }

  // Walk up from cwd
  let dir = process.cwd();
  const root = path.parse(dir).root;
  
  while (dir !== root) {
    const validated = validateVaultPath(dir);
    if (validated) return validated;
    
    // Also check memory/ subdirectory (OpenClaw convention)
    const memoryDir = path.join(dir, 'memory');
    const memoryValidated = validateVaultPath(memoryDir);
    if (memoryValidated) return memoryValidated;
    
    dir = path.dirname(dir);
  }
  
  return null;
}

// Run clawvault command safely (no shell)
function runClawvault(args) {
  try {
    // Use execFileSync to avoid shell injection
    // Arguments are passed as array, not interpolated into shell
    const output = execFileSync('clawvault', args, {
      encoding: 'utf-8',
      timeout: 15000,
      stdio: ['pipe', 'pipe', 'pipe'],
      // Explicitly no shell
      shell: false
    });
    return { success: true, output: output.trim(), code: 0 };
  } catch (err) {
    return { 
      success: false, 
      output: err.stderr?.toString() || err.message || String(err),
      code: err.status || 1
    };
  }
}

// Parse recovery output safely
function parseRecoveryOutput(output) {
  if (!output || typeof output !== 'string') {
    return { hadDeath: false, workingOn: null };
  }
  
  const hadDeath = output.includes('Context death detected') || 
                   output.includes('died') || 
                   output.includes('⚠️');
  
  let workingOn = null;
  if (hadDeath) {
    const lines = output.split('\n');
    const workingOnLine = lines.find(l => l.toLowerCase().includes('working on'));
    if (workingOnLine) {
      const parts = workingOnLine.split(':');
      if (parts.length > 1) {
        workingOn = sanitizeForDisplay(parts.slice(1).join(':').trim());
      }
    }
  }
  
  return { hadDeath, workingOn };
}

// Handle gateway startup - check for context death
async function handleStartup(event) {
  const vaultPath = findVaultPath();
  if (!vaultPath) {
    console.log('[clawvault] No vault found, skipping recovery check');
    return;
  }

  console.log(`[clawvault] Checking for context death`);

  // Pass vault path as separate argument (not interpolated)
  const result = runClawvault(['recover', '--clear', '-v', vaultPath]);
  
  if (!result.success) {
    console.warn('[clawvault] Recovery check failed');
    return;
  }

  const { hadDeath, workingOn } = parseRecoveryOutput(result.output);
  
  if (hadDeath) {
    // Build safe alert message with sanitized content
    const alertParts = ['[ClawVault] Context death detected.'];
    if (workingOn) {
      alertParts.push(`Last working on: ${workingOn}`);
    }
    alertParts.push('Run `clawvault wake` for full recovery context.');
    
    const alertMsg = alertParts.join(' ');

    // Inject into event messages if available
    if (event.messages && Array.isArray(event.messages)) {
      event.messages.push(alertMsg);
    }
    
    console.warn('[clawvault] Context death detected, alert injected');
  } else {
    console.log('[clawvault] Clean startup - no context death');
  }
}

// Handle /new command - auto-checkpoint before reset
async function handleNew(event) {
  const vaultPath = findVaultPath();
  if (!vaultPath) {
    console.log('[clawvault] No vault found, skipping auto-checkpoint');
    return;
  }

  // Sanitize session info for checkpoint
  const sessionKey = typeof event.sessionKey === 'string' 
    ? event.sessionKey.replace(/[^a-zA-Z0-9:_-]/g, '').slice(0, 100)
    : 'unknown';
  const source = typeof event.context?.commandSource === 'string'
    ? event.context.commandSource.replace(/[^a-zA-Z0-9_-]/g, '').slice(0, 50)
    : 'cli';

  console.log('[clawvault] Auto-checkpoint before /new');

  // Pass each argument separately (no shell interpolation)
  const result = runClawvault([
    'checkpoint',
    '--working-on', `Session reset via /new from ${source}`,
    '--focus', `Pre-reset checkpoint, session: ${sessionKey}`,
    '-v', vaultPath
  ]);

  if (result.success) {
    console.log('[clawvault] Auto-checkpoint created');
  } else {
    console.warn('[clawvault] Auto-checkpoint failed');
  }
}

// Main handler - route events
const handler = async (event) => {
  try {
    if (event.type === 'gateway' && event.action === 'startup') {
      await handleStartup(event);
      return;
    }

    if (event.type === 'command' && event.action === 'new') {
      await handleNew(event);
      return;
    }
  } catch (err) {
    console.error('[clawvault] Hook error:', err.message || 'unknown error');
  }
};

export default handler;
```

### package.json

```json
{
  "name": "clawvault",
  "version": "1.5.1",
  "description": "🐘 An elephant never forgets. Structured memory for OpenClaw agents. Context death resilience, Obsidian-compatible markdown, local semantic search.",
  "type": "module",
  "main": "dist/index.cjs",
  "module": "dist/index.js",
  "types": "dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.js",
      "require": "./dist/index.cjs"
    }
  },
  "bin": {
    "clawvault": "./bin/clawvault.js"
  },
  "files": [
    "dist",
    "bin",
    "templates",
    "hooks"
  ],
  "openclaw": {
    "hooks": [
      "./hooks/clawvault"
    ]
  },
  "scripts": {
    "build": "tsup src/index.ts src/commands/entities.ts src/commands/link.ts src/commands/checkpoint.ts src/commands/recover.ts src/commands/status.ts src/commands/template.ts src/commands/setup.ts src/commands/wake.ts src/commands/sleep.ts src/commands/doctor.ts src/commands/shell-init.ts src/commands/repair-session.ts src/lib/entity-index.ts src/lib/auto-linker.ts src/lib/config.ts src/lib/template-engine.ts src/lib/session-utils.ts src/lib/session-repair.ts --format esm --dts --clean",
    "dev": "tsup src/index.ts src/commands/*.ts src/lib/*.ts --format esm --dts --watch",
    "lint": "eslint src",
    "typecheck": "tsc --noEmit",
    "test": "vitest run",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "openclaw",
    "ai",
    "agent",
    "memory",
    "vault",
    "obsidian",
    "markdown",
    "semantic-search",
    "context-death",
    "llm"
  ],
  "author": "Versatly",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/Versatly/clawvault.git"
  },
  "homepage": "https://github.com/Versatly/clawvault#readme",
  "bugs": {
    "url": "https://github.com/Versatly/clawvault/issues"
  },
  "engines": {
    "node": ">=18"
  },
  "dependencies": {
    "commander": "^12.0.0",
    "chalk": "^5.3.0",
    "glob": "^10.3.10",
    "gray-matter": "^4.0.3",
    "natural": "^6.10.4"
  },
  "optionalDependencies": {},
  "peerDependencies": {
    "qmd": "*"
  },
  "peerDependenciesMeta": {
    "qmd": {
      "optional": true
    }
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "tsup": "^8.0.1",
    "typescript": "^5.3.3",
    "vitest": "^1.2.0"
  }
}
```

### src/commands/checkpoint.test.ts

```typescript
import { afterEach, describe, expect, it, vi } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';

const { execFileSyncMock } = vi.hoisted(() => ({
  execFileSyncMock: vi.fn()
}));

vi.mock('child_process', () => ({
  execFileSync: execFileSyncMock
}));

const envSnapshot = {
  OPENCLAW_SESSION_KEY: process.env.OPENCLAW_SESSION_KEY,
  OPENCLAW_MODEL: process.env.OPENCLAW_MODEL,
  OPENCLAW_TOKEN_ESTIMATE: process.env.OPENCLAW_TOKEN_ESTIMATE,
  OPENCLAW_CONTEXT_TOKENS: process.env.OPENCLAW_CONTEXT_TOKENS
};

function makeTempVaultDir(): string {
  return fs.mkdtempSync(path.join(os.tmpdir(), 'clawvault-test-'));
}

async function loadCheckpointModule() {
  vi.resetModules();
  return await import('./checkpoint.js');
}

afterEach(() => {
  vi.clearAllMocks();
  vi.useRealTimers();
  process.env.OPENCLAW_SESSION_KEY = envSnapshot.OPENCLAW_SESSION_KEY;
  process.env.OPENCLAW_MODEL = envSnapshot.OPENCLAW_MODEL;
  process.env.OPENCLAW_TOKEN_ESTIMATE = envSnapshot.OPENCLAW_TOKEN_ESTIMATE;
  process.env.OPENCLAW_CONTEXT_TOKENS = envSnapshot.OPENCLAW_CONTEXT_TOKENS;
});

describe('checkpoint debounce', () => {
  it('coalesces rapid checkpoint calls into a single disk write', async () => {
    vi.useFakeTimers();
    const { checkpoint } = await loadCheckpointModule();

    const vaultPath = makeTempVaultDir();
    try {
      const checkpointPath = path.join(vaultPath, '.clawvault', 'last-checkpoint.json');

      await checkpoint({ vaultPath, workingOn: 'a' });
      await vi.advanceTimersByTimeAsync(500);
      await checkpoint({ vaultPath, workingOn: 'b' });
      await vi.advanceTimersByTimeAsync(500);
      await checkpoint({ vaultPath, workingOn: 'c' });

      // Timer should have been reset by the last call.
      await vi.advanceTimersByTimeAsync(999);
      expect(fs.existsSync(checkpointPath)).toBe(false);

      await vi.advanceTimersByTimeAsync(1);
      expect(fs.existsSync(checkpointPath)).toBe(true);

      const saved = JSON.parse(fs.readFileSync(checkpointPath, 'utf-8'));
      expect(saved.workingOn).toBe('c');
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });

  it('flush writes immediately and cancels the pending debounce', async () => {
    vi.useFakeTimers();
    const { checkpoint, flush } = await loadCheckpointModule();

    const vaultPath = makeTempVaultDir();
    try {
      const checkpointPath = path.join(vaultPath, '.clawvault', 'last-checkpoint.json');

      await checkpoint({ vaultPath, workingOn: 'soon' });
      const flushed = await flush();

      expect(flushed?.workingOn).toBe('soon');
      expect(fs.existsSync(checkpointPath)).toBe(true);
      const mtime = fs.statSync(checkpointPath).mtimeMs;

      await vi.advanceTimersByTimeAsync(2000);
      expect(fs.statSync(checkpointPath).mtimeMs).toBe(mtime);
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });

  it('writes urgent checkpoints immediately and triggers a wake', async () => {
    execFileSyncMock.mockReturnValue('');
    const { checkpoint, checkDirtyDeath, clearDirtyFlag } = await loadCheckpointModule();

    const vaultPath = makeTempVaultDir();
    try {
      const checkpointPath = path.join(vaultPath, '.clawvault', 'last-checkpoint.json');
      const flagPath = path.join(vaultPath, '.clawvault', 'dirty-death.flag');

      const data = await checkpoint({ vaultPath, workingOn: 'urgent', urgent: true });

      expect(data.urgent).toBe(true);
      expect(fs.existsSync(checkpointPath)).toBe(true);
      expect(fs.existsSync(flagPath)).toBe(true);
      expect(execFileSyncMock).toHaveBeenCalledWith(
        'openclaw',
        expect.arrayContaining(['gateway', 'wake', '--mode', 'now']),
        expect.objectContaining({ stdio: 'inherit' })
      );

      const deathInfo = await checkDirtyDeath(vaultPath);
      expect(deathInfo.died).toBe(true);
      expect(deathInfo.deathTime).toBeTruthy();

      await clearDirtyFlag(vaultPath);
      expect(fs.existsSync(flagPath)).toBe(false);
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });

  it('uses env session details and persists startedAt', async () => {
    const { setSessionState, checkpoint } = await loadCheckpointModule();

    const vaultPath = makeTempVaultDir();
    try {
      await setSessionState(vaultPath, {
        sessionId: 'session-1',
        sessionKey: 'file-key',
        model: 'file-model',
        tokenEstimate: 123
      });

      const sessionPath = path.join(vaultPath, '.clawvault', 'session-state.json');
      const savedState = JSON.parse(fs.readFileSync(sessionPath, 'utf-8'));
      expect(savedState.startedAt).toBeTruthy();

      process.env.OPENCLAW_SESSION_KEY = 'env-key';
      process.env.OPENCLAW_MODEL = 'env-model';
      process.env.OPENCLAW_TOKEN_ESTIMATE = '456';

      const data = await checkpoint({ vaultPath, workingOn: 'work' });
      expect(data.sessionKey).toBe('env-key');
      expect(data.model).toBe('env-model');
      expect(data.tokenEstimate).toBe(456);
      expect(data.sessionStartedAt).toBe(savedState.startedAt);
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });
});

```

### src/commands/checkpoint.ts

```typescript
/**
 * Quick checkpoint command - fast state save for context death resilience
 */

import * as fs from 'fs';
import * as path from 'path';
import { execFileSync } from 'child_process';

export interface CheckpointOptions {
  workingOn?: string;
  focus?: string;
  blocked?: string;
  vaultPath: string;
  urgent?: boolean;
}

export interface CheckpointData {
  timestamp: string;
  workingOn: string | null;
  focus: string | null;
  blocked: string | null;
  sessionId?: string;
  sessionKey?: string;
  model?: string;
  tokenEstimate?: number;
  sessionStartedAt?: string;
  urgent?: boolean;
}

export interface SessionState {
  sessionId?: string;
  sessionKey?: string;
  model?: string;
  tokenEstimate?: number;
  startedAt?: string;
}

const CLAWVAULT_DIR = '.clawvault';
const CHECKPOINT_FILE = 'last-checkpoint.json';
const SESSION_STATE_FILE = 'session-state.json';
const DIRTY_DEATH_FLAG = 'dirty-death.flag';

let pendingCheckpoint: NodeJS.Timeout | null = null;
let pendingData: { dir: string; data: CheckpointData } | null = null;

function ensureClawvaultDir(vaultPath: string): string {
  const dir = path.join(vaultPath, CLAWVAULT_DIR);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  return dir;
}

function writeCheckpointToDisk(dir: string, data: CheckpointData): void {
  const checkpointPath = path.join(dir, CHECKPOINT_FILE);
  fs.writeFileSync(checkpointPath, JSON.stringify(data, null, 2));

  const flagPath = path.join(dir, DIRTY_DEATH_FLAG);
  fs.writeFileSync(flagPath, data.timestamp);
}

function parseTokenEstimate(raw?: string): number | undefined {
  if (!raw) return undefined;
  const parsed = Number(raw);
  return Number.isFinite(parsed) ? parsed : undefined;
}

function loadSessionState(dir: string): SessionState | null {
  const sessionStatePath = path.join(dir, SESSION_STATE_FILE);
  if (!fs.existsSync(sessionStatePath)) return null;
  try {
    return JSON.parse(fs.readFileSync(sessionStatePath, 'utf-8')) as SessionState;
  } catch {
    return null;
  }
}

function getEnvSessionState(): SessionState {
  return {
    sessionKey: process.env.OPENCLAW_SESSION_KEY,
    model: process.env.OPENCLAW_MODEL,
    tokenEstimate: parseTokenEstimate(
      process.env.OPENCLAW_TOKEN_ESTIMATE || process.env.OPENCLAW_CONTEXT_TOKENS
    )
  };
}

function triggerUrgentWake(data: CheckpointData): void {
  const summary = [
    data.workingOn ? `Working on: ${data.workingOn}` : null,
    data.focus ? `Focus: ${data.focus}` : null,
    data.blocked ? `Blocked: ${data.blocked}` : null
  ].filter(Boolean).join(' | ');

  const text = summary
    ? `Urgent checkpoint saved. ${summary}`
    : 'Urgent checkpoint saved.';

  try {
    execFileSync('openclaw', ['gateway', 'wake', '--text', text, '--mode', 'now'], {
      stdio: 'inherit'
    });
  } catch (err: any) {
    if (err?.code === 'ENOENT') {
      throw new Error('Urgent wake failed: openclaw CLI not found.');
    }
    throw new Error(`Urgent wake failed: ${err?.message || 'unknown error'}`);
  }
}

export async function flush(): Promise<CheckpointData | null> {
  if (pendingCheckpoint) {
    clearTimeout(pendingCheckpoint);
    pendingCheckpoint = null;
  }
  if (!pendingData) return null;

  const { dir, data } = pendingData;
  pendingData = null;
  writeCheckpointToDisk(dir, data);
  return data;
}

export async function checkpoint(options: CheckpointOptions): Promise<CheckpointData> {
  const dir = ensureClawvaultDir(options.vaultPath);
  
  const data: CheckpointData = {
    timestamp: new Date().toISOString(),
    workingOn: options.workingOn || null,
    focus: options.focus || null,
    blocked: options.blocked || null,
    urgent: options.urgent || false
  };
  
  const sessionState = loadSessionState(dir);
  const envState = getEnvSessionState();
  data.sessionId = sessionState?.sessionId;
  data.sessionKey = envState.sessionKey || sessionState?.sessionKey || sessionState?.sessionId;
  data.model = envState.model || sessionState?.model;
  data.tokenEstimate = envState.tokenEstimate ?? sessionState?.tokenEstimate;
  data.sessionStartedAt = sessionState?.startedAt;

  if (options.urgent) {
    if (pendingCheckpoint) {
      clearTimeout(pendingCheckpoint);
      pendingCheckpoint = null;
    }
    pendingData = null;
    writeCheckpointToDisk(dir, data);
    triggerUrgentWake(data);
  } else {
    // Debounce writes to avoid rapid write spam; last call wins.
    pendingData = { dir, data };
    if (pendingCheckpoint) clearTimeout(pendingCheckpoint);
    pendingCheckpoint = setTimeout(() => {
      void flush();
    }, 1000);
  }

  return data;
}

export async function clearDirtyFlag(vaultPath: string): Promise<void> {
  const flagPath = path.join(vaultPath, CLAWVAULT_DIR, DIRTY_DEATH_FLAG);
  if (fs.existsSync(flagPath)) {
    fs.unlinkSync(flagPath);
  }
}

// Alias for CLI ergonomics (`clawvault clean-exit`)
export async function cleanExit(vaultPath: string): Promise<void> {
  await clearDirtyFlag(vaultPath);
}

export async function checkDirtyDeath(vaultPath: string): Promise<{
  died: boolean;
  checkpoint: CheckpointData | null;
  deathTime: string | null;
}> {
  const dir = path.join(vaultPath, CLAWVAULT_DIR);
  const flagPath = path.join(dir, DIRTY_DEATH_FLAG);
  const checkpointPath = path.join(dir, CHECKPOINT_FILE);
  
  if (!fs.existsSync(flagPath)) {
    return { died: false, checkpoint: null, deathTime: null };
  }
  
  const deathTime = fs.readFileSync(flagPath, 'utf-8').trim();
  
  let checkpoint: CheckpointData | null = null;
  if (fs.existsSync(checkpointPath)) {
    try {
      checkpoint = JSON.parse(fs.readFileSync(checkpointPath, 'utf-8'));
    } catch {
      // Ignore parse errors
    }
  }
  
  return { died: true, checkpoint, deathTime };
}

export async function setSessionState(vaultPath: string, session: string | SessionState): Promise<void> {
  const dir = ensureClawvaultDir(vaultPath);
  const sessionStatePath = path.join(dir, SESSION_STATE_FILE);
  
  const state: SessionState = typeof session === 'string'
    ? { sessionId: session }
    : { ...session };

  if (!state.startedAt) {
    state.startedAt = new Date().toISOString();
  }

  fs.writeFileSync(sessionStatePath, JSON.stringify(state, null, 2));
}
```

### src/commands/doctor.test.ts

```typescript
import { afterEach, describe, expect, it, vi } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';

const { hasQmdMock, scanVaultLinksMock } = vi.hoisted(() => ({
  hasQmdMock: vi.fn(),
  scanVaultLinksMock: vi.fn()
}));

let mockStats = { documents: 0, categories: {} as Record<string, number> };
let mockDocuments: Array<{
  id: string;
  path: string;
  category: string;
  title: string;
  content: string;
  frontmatter: Record<string, unknown>;
  links: string[];
  tags: string[];
  modified: Date;
}> = [];
let mockHandoffs: typeof mockDocuments = [];
let mockInbox: typeof mockDocuments = [];

vi.mock('../lib/search.js', async () => {
  const actual = await vi.importActual<typeof import('../lib/search.js')>('../lib/search.js');
  return {
    ...actual,
    hasQmd: hasQmdMock
  };
});

vi.mock('../lib/backlinks.js', () => ({
  scanVaultLinks: scanVaultLinksMock
}));

vi.mock('../lib/vault.js', () => ({
  ClawVault: class {
    private vaultPath: string;

    constructor(vaultPath: string) {
      this.vaultPath = vaultPath;
    }

    async load(): Promise<void> {
      return;
    }

    async stats(): Promise<{ documents: number; categories: Record<string, number> }> {
      return mockStats;
    }

    async list(category?: string) {
      if (category === 'handoffs') return mockHandoffs;
      if (category === 'inbox') return mockInbox;
      if (category) return [];
      return mockDocuments;
    }

    getPath(): string {
      return this.vaultPath;
    }

    getQmdCollection(): string {
      return 'vault';
    }
  },
  findVault: async () => null
}));

import { doctor } from './doctor.js';

function makeDoc(category: string, modified: Date) {
  return {
    id: `${category}/doc`,
    path: `/tmp/${category}/doc.md`,
    category,
    title: 'doc',
    content: '',
    frontmatter: {},
    links: [],
    tags: [],
    modified
  };
}

function makeTempDir(prefix: string): string {
  return fs.mkdtempSync(path.join(os.tmpdir(), prefix));
}

const envSnapshot = {
  HOME: process.env.HOME,
  SHELL: process.env.SHELL
};

afterEach(() => {
  vi.clearAllMocks();
  process.env.HOME = envSnapshot.HOME;
  process.env.SHELL = envSnapshot.SHELL;
});

describe('doctor', () => {
  it('reports when qmd is unavailable', async () => {
    hasQmdMock.mockReturnValue(false);
    const report = await doctor('/tmp/vault');
    const qmdCheck = report.checks.find(check => check.label === 'qmd installed');
    expect(qmdCheck?.status).toBe('error');
    expect(report.errors).toBeGreaterThan(0);
  });

  it('warns on stale handoff/checkpoint and backlog', async () => {
    hasQmdMock.mockReturnValue(true);
    scanVaultLinksMock.mockReturnValue({
      backlinks: new Map(),
      orphans: Array.from({ length: 25 }, () => ({ source: 'a', target: 'b' })),
      linkCount: 30
    });

    const vaultPath = makeTempDir('clawvault-doctor-');
    const homePath = makeTempDir('clawvault-home-');
    const clawvaultDir = path.join(vaultPath, '.clawvault');
    fs.mkdirSync(clawvaultDir, { recursive: true });
    const checkpointTime = new Date(Date.now() - 2 * 24 * 60 * 60 * 1000).toISOString();
    fs.writeFileSync(
      path.join(clawvaultDir, 'last-checkpoint.json'),
      JSON.stringify({ timestamp: checkpointTime }, null, 2)
    );

    process.env.HOME = homePath;
    process.env.SHELL = '/bin/bash';
    fs.writeFileSync(path.join(homePath, '.bashrc'), 'export CLAWVAULT_PATH="/tmp/vault"');

    mockStats = { documents: 10, categories: { inbox: 6 } };
    mockDocuments = [makeDoc('projects', new Date())];
    mockHandoffs = [makeDoc('handoffs', new Date(Date.now() - 3 * 24 * 60 * 60 * 1000))];
    mockInbox = Array.from({ length: 6 }, () => makeDoc('inbox', new Date()));

    try {
      const report = await doctor(vaultPath);
      const warnings = report.checks.filter(check => check.status === 'warn').map(check => check.label);
      expect(warnings).toEqual(expect.arrayContaining([
        'recent handoff',
        'checkpoint freshness',
        'orphan links',
        'inbox backlog'
      ]));
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
      fs.rmSync(homePath, { recursive: true, force: true });
    }
  });
});
```

### src/commands/doctor.ts

```typescript
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { ClawVault, findVault } from '../lib/vault.js';
import { scanVaultLinks } from '../lib/backlinks.js';
import { formatAge } from '../lib/time.js';
import { hasQmd } from '../lib/search.js';

const CLAWVAULT_DIR = '.clawvault';
const CHECKPOINT_FILE = 'last-checkpoint.json';
const DAY_MS = 24 * 60 * 60 * 1000;
const ACTIVE_USE_DAYS = 7;

export type DoctorStatus = 'ok' | 'warn' | 'error';

export interface DoctorCheck {
  label: string;
  status: DoctorStatus;
  detail?: string;
  hint?: string;
}

export interface DoctorReport {
  vaultPath?: string;
  checks: DoctorCheck[];
  warnings: number;
  errors: number;
}

function daysSince(date: Date, now: number = Date.now()): number {
  return Math.max(0, Math.floor((now - date.getTime()) / DAY_MS));
}

function describeAge(date: Date, now: number = Date.now()): string {
  return formatAge(now - date.getTime());
}

function loadCheckpointTimestamp(vaultPath: string): { timestamp?: string; error?: string } {
  const checkpointPath = path.join(vaultPath, CLAWVAULT_DIR, CHECKPOINT_FILE);
  if (!fs.existsSync(checkpointPath)) {
    return {};
  }
  try {
    const data = JSON.parse(fs.readFileSync(checkpointPath, 'utf-8')) as { timestamp?: string };
    return { timestamp: data.timestamp };
  } catch (err: any) {
    return { error: err?.message || 'Failed to parse checkpoint' };
  }
}

function getShellConfigPaths(shellPath: string | undefined): string[] {
  const home = os.homedir();
  const shellName = shellPath ? path.basename(shellPath) : 'bash';
  if (shellName === 'zsh') {
    return [path.join(home, '.zshrc'), path.join(home, '.zprofile')];
  }
  if (shellName === 'fish') {
    return [path.join(home, '.config', 'fish', 'config.fish')];
  }
  return [path.join(home, '.bashrc'), path.join(home, '.bash_profile'), path.join(home, '.profile')];
}

function hasClawvaultPathConfig(paths: string[]): boolean {
  for (const filePath of paths) {
    if (!fs.existsSync(filePath)) continue;
    try {
      const content = fs.readFileSync(filePath, 'utf-8');
      if (/CLAWVAULT_PATH\s*=/.test(content)) {
        return true;
      }
    } catch {
      // ignore unreadable config files
    }
  }
  return false;
}

async function resolveVault(vaultPath?: string): Promise<ClawVault> {
  if (vaultPath) {
    const vault = new ClawVault(path.resolve(vaultPath));
    await vault.load();
    return vault;
  }

  const envPath = process.env.CLAWVAULT_PATH;
  if (envPath) {
    const vault = new ClawVault(path.resolve(envPath));
    await vault.load();
    return vault;
  }

  const found = await findVault();
  if (!found) {
    throw new Error('No ClawVault found. Run `clawvault init` first.');
  }
  return found;
}

export async function doctor(vaultPath?: string): Promise<DoctorReport> {
  const checks: DoctorCheck[] = [];
  let warnings = 0;
  let errors = 0;

  if (hasQmd()) {
    checks.push({ label: 'qmd installed', status: 'ok' });
  } else {
    checks.push({
      label: 'qmd installed',
      status: 'error',
      hint: 'Install qmd to enable ClawVault commands.'
    });
    errors++;
  }

  const shellConfigs = getShellConfigPaths(process.env.SHELL).filter(fs.existsSync);
  if (hasClawvaultPathConfig(shellConfigs)) {
    checks.push({
      label: 'CLAWVAULT_PATH in shell config',
      status: 'ok',
      detail: shellConfigs.map(p => path.basename(p)).join(', ')
    });
  } else {
    checks.push({
      label: 'CLAWVAULT_PATH in shell config',
      status: 'warn',
      hint: 'Run `clawvault shell-init` and add it to your shell rc.'
    });
    warnings++;
  }

  if (!hasQmd()) {
    return { vaultPath, checks, warnings, errors };
  }

  let vault: ClawVault;
  try {
    vault = await resolveVault(vaultPath);
    checks.push({ label: 'vault found', status: 'ok', detail: vault.getPath() });
  } catch (err: any) {
    checks.push({
      label: 'vault found',
      status: 'error',
      detail: err?.message || 'Unable to locate vault'
    });
    errors++;
    return { vaultPath, checks, warnings, errors };
  }

  const stats = await vault.stats();
  const documents = await vault.list();
  const handoffs = await vault.list('handoffs');
  const inbox = await vault.list('inbox');
  const qmdCollection = vault.getQmdCollection();

  if (qmdCollection) {
    checks.push({ label: 'qmd collection configured', status: 'ok', detail: qmdCollection });
  } else {
    checks.push({
      label: 'qmd collection configured',
      status: 'warn',
      hint: 'Set qmd collection in .clawvault.json'
    });
    warnings++;
  }

  const latestDoc = documents
    .slice()
    .sort((a, b) => b.modified.getTime() - a.modified.getTime())[0];
  const latestDocAge = latestDoc ? daysSince(latestDoc.modified) : null;

  let lastHandoffAge: number | null = null;
  if (handoffs.length === 0) {
    checks.push({
      label: 'recent handoff',
      status: 'warn',
      hint: 'Run `clawvault sleep` at the end of sessions.'
    });
    warnings++;
  } else {
    const latestHandoff = handoffs
      .slice()
      .sort((a, b) => b.modified.getTime() - a.modified.getTime())[0];
    lastHandoffAge = daysSince(latestHandoff.modified);
    const ageLabel = describeAge(latestHandoff.modified);
    if (lastHandoffAge > 1) {
      checks.push({
        label: 'recent handoff',
        status: 'warn',
        detail: `Last handoff ${ageLabel} ago`,
        hint: 'Run `clawvault sleep` before long pauses.'
      });
      warnings++;
    } else {
      checks.push({
        label: 'recent handoff',
        status: 'ok',
        detail: `Last handoff ${ageLabel} ago`
      });
    }
  }

  const checkpointInfo = loadCheckpointTimestamp(vault.getPath());
  const activeUse =
    (latestDocAge !== null && latestDocAge <= ACTIVE_USE_DAYS) ||
    (lastHandoffAge !== null && lastHandoffAge <= ACTIVE_USE_DAYS);

  if (checkpointInfo.error) {
    checks.push({
      label: 'checkpoint freshness',
      status: 'warn',
      detail: checkpointInfo.error
    });
    warnings++;
  } else if (!checkpointInfo.timestamp) {
    const status = activeUse ? 'warn' : 'ok';
    if (status === 'warn') warnings++;
    checks.push({
      label: 'checkpoint freshness',
      status,
      detail: activeUse ? 'No checkpoint found' : 'No checkpoint found (vault appears inactive)',
      hint: activeUse ? 'Run `clawvault checkpoint` during heavy work.' : undefined
    });
  } else {
    const checkpointDate = new Date(checkpointInfo.timestamp);
    const checkpointAge = daysSince(checkpointDate);
    const ageLabel = describeAge(checkpointDate);
    if (activeUse && checkpointAge > 1) {
      checks.push({
        label: 'checkpoint freshness',
        status: 'warn',
        detail: `Last checkpoint ${ageLabel} ago`,
        hint: 'Checkpoint at least once per active day.'
      });
      warnings++;
    } else {
      checks.push({
        label: 'checkpoint freshness',
        status: 'ok',
        detail: `Last checkpoint ${ageLabel} ago`
      });
    }
  }

  const linkScan = scanVaultLinks(vault.getPath());
  if (linkScan.orphans.length > 20) {
    checks.push({
      label: 'orphan links',
      status: 'warn',
      detail: `${linkScan.orphans.length} orphan link(s)`,
      hint: 'Run `clawvault link --orphans` to review.'
    });
    warnings++;
  } else {
    checks.push({
      label: 'orphan links',
      status: 'ok',
      detail: `${linkScan.orphans.length} orphan link(s)`
    });
  }

  if (inbox.length > 5) {
    checks.push({
      label: 'inbox backlog',
      status: 'warn',
      detail: `${inbox.length} inbox item(s) pending`,
      hint: 'Process inbox items to keep memory tidy.'
    });
    warnings++;
  } else {
    checks.push({
      label: 'inbox backlog',
      status: 'ok',
      detail: `${inbox.length} inbox item(s) pending`
    });
  }

  if (stats.documents < 5) {
    checks.push({
      label: 'vault activity',
      status: 'warn',
      detail: `${stats.documents} total documents`,
      hint: 'Start capturing decisions, lessons, and projects.'
    });
    warnings++;
  }

  return { vaultPath: vault.getPath(), checks, warnings, errors };
}
```

### src/commands/entities.ts

```typescript
import { buildEntityIndex } from '../lib/entity-index.js';
import { getVaultPath } from '../lib/config.js';

interface EntitiesOptions {
  json?: boolean;
}

export async function entitiesCommand(options: EntitiesOptions): Promise<void> {
  const vaultPath = getVaultPath();
  const index = buildEntityIndex(vaultPath);
  
  if (options.json) {
    const output: Record<string, string[]> = {};
    for (const [path, entry] of index.byPath) {
      output[path] = entry.aliases;
    }
    console.log(JSON.stringify(output, null, 2));
    return;
  }
  
  // Group by folder
  const byFolder: Record<string, Array<{ path: string; aliases: string[] }>> = {};
  
  for (const [path, entry] of index.byPath) {
    const folder = path.split('/')[0];
    if (!byFolder[folder]) byFolder[folder] = [];
    byFolder[folder].push({ path, aliases: entry.aliases });
  }
  
  console.log('📚 Linkable Entities\n');
  
  for (const [folder, entities] of Object.entries(byFolder)) {
    console.log(`## ${folder}/`);
    for (const entity of entities) {
      const name = entity.path.split('/')[1];
      const otherAliases = entity.aliases.filter(a => a.toLowerCase() !== name.toLowerCase());
      if (otherAliases.length > 0) {
        console.log(`  - ${name} (${otherAliases.join(', ')})`);
      } else {
        console.log(`  - ${name}`);
      }
    }
    console.log();
  }
  
  console.log(`Total: ${index.byPath.size} entities, ${index.entries.size} linkable aliases`);
}
```

### src/commands/link.test.ts

```typescript
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { linkCommand } from './link.js';

function makeTempVaultDir(): string {
  return fs.mkdtempSync(path.join(os.tmpdir(), 'clawvault-link-'));
}

function writeFile(root: string, relative: string, content: string): void {
  const filePath = path.join(root, relative);
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
  fs.writeFileSync(filePath, content);
}

describe('link command', () => {
  let vaultPath = '';
  let originalEnv: string | undefined;

  beforeEach(() => {
    vaultPath = makeTempVaultDir();
    originalEnv = process.env.CLAWVAULT_PATH;
    process.env.CLAWVAULT_PATH = vaultPath;
  });

  afterEach(() => {
    if (originalEnv === undefined) {
      delete process.env.CLAWVAULT_PATH;
    } else {
      process.env.CLAWVAULT_PATH = originalEnv;
    }
    fs.rmSync(vaultPath, { recursive: true, force: true });
    vi.restoreAllMocks();
  });

  it('rebuilds backlinks and shows backlinks for a target', async () => {
    writeFile(vaultPath, 'people/alice.md', '# Alice');
    writeFile(vaultPath, 'notes/a.md', 'Met with [[people/alice]].');
    writeFile(vaultPath, 'notes/b.md', 'Followed up with [[people/alice]].');

    const logSpy = vi.spyOn(console, 'log').mockImplementation(() => {});

    await linkCommand(undefined, { rebuild: true });

    const backlinksPath = path.join(vaultPath, '.clawvault', 'backlinks.json');
    expect(fs.existsSync(backlinksPath)).toBe(true);

    logSpy.mockClear();
    await linkCommand(undefined, { backlinks: 'people/alice' });

    const output = logSpy.mock.calls.map(call => call.join(' ')).join('\n');
    expect(output).toContain('Backlinks → people/alice');
    expect(output).toContain('notes/a');
    expect(output).toContain('notes/b');
  });

  it('lists orphan links', async () => {
    writeFile(vaultPath, 'notes/a.md', 'Reference to [[missing]].');

    const logSpy = vi.spyOn(console, 'log').mockImplementation(() => {});
    await linkCommand(undefined, { orphans: true });

    const output = logSpy.mock.calls.map(call => call.join(' ')).join('\n');
    expect(output).toContain('orphan link(s) found');
    expect(output).toContain('[[missing]]');
  });
});
```

### src/commands/link.ts

```typescript
import * as fs from 'fs';
import * as path from 'path';
import { buildEntityIndex, type EntityIndex } from '../lib/entity-index.js';
import { autoLink, dryRunLink, findUnlinkedMentions } from '../lib/auto-linker.js';
import { readBacklinksIndex, rebuildBacklinksIndex, scanVaultLinks } from '../lib/backlinks.js';
import { getVaultPath } from '../lib/config.js';

interface LinkOptions {
  all?: boolean;
  dryRun?: boolean;
  backlinks?: string;
  orphans?: boolean;
  rebuild?: boolean;
}

export async function linkCommand(file: string | undefined, options: LinkOptions): Promise<void> {
  const vaultPath = getVaultPath();
  const index = buildEntityIndex(vaultPath);
  const suggestionIndex = filterIndex(index, new Set(['people', 'projects', 'decisions']));
  const modeCount = [options.backlinks ? 1 : 0, options.orphans ? 1 : 0, options.rebuild ? 1 : 0]
    .reduce((sum, value) => sum + value, 0);

  if (modeCount > 1) {
    console.error('Error: Use only one of --backlinks, --orphans, or --rebuild');
    process.exit(1);
  }

  if (options.rebuild) {
    const result = rebuildBacklinksIndex(vaultPath, { entityIndex: index });
    const orphanSuffix = result.orphans.length > 0 ? `, ${result.orphans.length} orphan(s)` : '';
    console.log(`✓ Rebuilt backlinks (${result.backlinks.size} targets, ${result.linkCount} links${orphanSuffix})`);
    return;
  }

  if (options.backlinks) {
    if (file) {
      console.error('Error: Use --backlinks without a file argument');
      process.exit(1);
    }
    const target = resolveBacklinkTarget(options.backlinks, vaultPath, index);
    if (!target) {
      console.error('Error: Invalid target for --backlinks');
      process.exit(1);
    }
    const backlinks = readBacklinksIndex(vaultPath)
      ?? rebuildBacklinksIndex(vaultPath, { entityIndex: index }).backlinks;
    const sources = backlinks.get(target) || [];
    if (sources.length === 0) {
      console.log(`No backlinks found for ${target}`);
      return;
    }
    console.log(`Backlinks → ${target}`);
    for (const source of sources.sort()) {
      console.log(`  - ${source}`);
    }
    return;
  }

  if (options.orphans) {
    if (file || options.all) {
      console.error('Error: --orphans does not accept a file or --all');
      process.exit(1);
    }
    const result = scanVaultLinks(vaultPath, { entityIndex: index });
    if (result.orphans.length === 0) {
      console.log('✓ No orphan links found');
      return;
    }
    const orphans = result.orphans
      .slice()
      .sort((a, b) => a.target.localeCompare(b.target) || a.source.localeCompare(b.source));
    console.log(`⚠ ${orphans.length} orphan link(s) found`);
    for (const orphan of orphans) {
      console.log(`  - ${orphan.source} → [[${orphan.target}]]`);
    }
    return;
  }
  
  if (options.all) {
    await linkAllFiles(vaultPath, index, suggestionIndex, options.dryRun);
    return;
  }
  
  if (!file) {
    console.error('Error: Specify a file or use --all');
    process.exit(1);
  }
  
  const filePath = path.isAbsolute(file) ? file : path.join(process.cwd(), file);
  
  if (!fs.existsSync(filePath)) {
    console.error(`Error: File not found: ${filePath}`);
    process.exit(1);
  }
  
  await linkFile(filePath, index, suggestionIndex, options.dryRun);
}

function filterIndex(index: EntityIndex, categories: Set<string>): EntityIndex {
  const entries = new Map<string, string>();
  const byPath = new Map<string, { path: string; aliases: string[] }>();

  for (const [alias, targetPath] of index.entries) {
    const category = targetPath.split('/')[0];
    if (categories.has(category)) {
      entries.set(alias, targetPath);
    }
  }

  for (const [targetPath, entry] of index.byPath) {
    const category = targetPath.split('/')[0];
    if (categories.has(category)) {
      byPath.set(targetPath, entry);
    }
  }

  return { entries, byPath };
}

function resolveBacklinkTarget(input: string, vaultPath: string, index: EntityIndex): string | null {
  let target = input.trim();
  if (!target) return null;
  if (target.startsWith('[[') && target.endsWith(']]')) {
    target = target.slice(2, -2);
  }
  const pipeIndex = target.indexOf('|');
  if (pipeIndex !== -1) {
    target = target.slice(0, pipeIndex);
  }
  const hashIndex = target.indexOf('#');
  if (hashIndex !== -1) {
    target = target.slice(0, hashIndex);
  }
  target = target.trim();
  if (!target) return null;
  if (target.endsWith('.md')) {
    target = target.slice(0, -3);
  }
  if (target.startsWith('/')) {
    target = target.slice(1);
  }

  const candidate = path.isAbsolute(target) ? target : path.join(vaultPath, target);
  const withExtension = candidate.endsWith('.md') ? candidate : `${candidate}.md`;
  if (fs.existsSync(candidate) && candidate.endsWith('.md')) {
    return toVaultId(vaultPath, candidate);
  }
  if (fs.existsSync(withExtension)) {
    return toVaultId(vaultPath, withExtension);
  }

  const aliasKey = target.toLowerCase();
  if (index.entries.has(aliasKey)) {
    return index.entries.get(aliasKey)!;
  }

  return target.replace(/\\/g, '/');
}

function toVaultId(vaultPath: string, filePath: string): string {
  const relative = path.relative(vaultPath, filePath).replace(/\.md$/, '');
  return relative.split(path.sep).join('/');
}

function logSuggestions(filePath: string, suggestions: Array<{ alias: string; path: string; line: number }>): void {
  if (suggestions.length === 0) return;
  console.log(`\n💡 Suggested links in ${path.basename(filePath)}`);
  for (const suggestion of suggestions) {
    console.log(`  Line ${suggestion.line}: "${suggestion.alias}" → [[${suggestion.path}]]`);
  }
}

async function linkFile(
  filePath: string,
  index: ReturnType<typeof buildEntityIndex>,
  suggestionIndex: EntityIndex,
  dryRun?: boolean
): Promise<number> {
  const content = fs.readFileSync(filePath, 'utf-8');
  const linkedContent = autoLink(content, index);
  const suggestions = findUnlinkedMentions(linkedContent, suggestionIndex);

  if (dryRun) {
    const matches = dryRunLink(content, index);
    if (matches.length > 0) {
      console.log(`\n📄 ${filePath}`);
      for (const m of matches) {
        console.log(`  Line ${m.line}: "${m.alias}" → [[${m.path}]]`);
      }
    }
    logSuggestions(filePath, suggestions);
    return matches.length;
  }

  if (linkedContent !== content) {
    fs.writeFileSync(filePath, linkedContent);
    const matches = dryRunLink(content, index);
    console.log(`✓ Linked ${matches.length} entities in ${path.basename(filePath)}`);
    logSuggestions(filePath, suggestions);
    return matches.length;
  }

  logSuggestions(filePath, suggestions);
  return 0;
}

async function linkAllFiles(
  vaultPath: string,
  index: ReturnType<typeof buildEntityIndex>,
  suggestionIndex: EntityIndex,
  dryRun?: boolean
): Promise<void> {
  const files: string[] = [];
  
  function walk(dir: string) {
    const entries = fs.readdirSync(dir, { withFileTypes: true });
    for (const entry of entries) {
      const fullPath = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        // Skip hidden folders and archive
        if (!entry.name.startsWith('.') && entry.name !== 'archive' && entry.name !== 'templates') {
          walk(fullPath);
        }
      } else if (entry.name.endsWith('.md')) {
        files.push(fullPath);
      }
    }
  }
  
  walk(vaultPath);
  
  let totalLinks = 0;
  let filesModified = 0;
  
  for (const file of files) {
    const links = await linkFile(file, index, suggestionIndex, dryRun);
    if (links > 0) {
      totalLinks += links;
      filesModified++;
    }
  }
  
  console.log(`\n${dryRun ? '(dry run) ' : ''}${totalLinks} links in ${filesModified} files`);
}
```

### src/commands/recover.test.ts

```typescript
import { afterEach, describe, expect, it, vi } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';

const { checkDirtyDeathMock, clearDirtyFlagMock } = vi.hoisted(() => ({
  checkDirtyDeathMock: vi.fn(),
  clearDirtyFlagMock: vi.fn()
}));

vi.mock('./checkpoint.js', () => ({
  checkDirtyDeath: checkDirtyDeathMock,
  clearDirtyFlag: clearDirtyFlagMock
}));

import { formatRecoveryInfo, recover } from './recover.js';

function makeTempVaultDir(): string {
  return fs.mkdtempSync(path.join(os.tmpdir(), 'clawvault-recover-'));
}

afterEach(() => {
  vi.clearAllMocks();
});

describe('recover', () => {
  it('returns clean startup info when no death is detected', async () => {
    checkDirtyDeathMock.mockResolvedValue({
      died: false,
      checkpoint: null,
      deathTime: null
    });

    const info = await recover('/tmp/vault');
    expect(info.died).toBe(false);
    expect(info.recoveryMessage).toBe('No context death detected. Clean startup.');
    expect(clearDirtyFlagMock).not.toHaveBeenCalled();
  });

  it('returns the latest handoff and clears the flag when requested', async () => {
    checkDirtyDeathMock.mockResolvedValue({
      died: true,
      deathTime: '2024-01-01T00:00:00Z',
      checkpoint: {
        timestamp: '2024-01-01T00:00:00Z',
        workingOn: 'feature',
        focus: 'tests',
        blocked: null
      }
    });

    const vaultPath = makeTempVaultDir();
    try {
      const handoffsDir = path.join(vaultPath, 'handoffs');
      fs.mkdirSync(handoffsDir, { recursive: true });
      fs.writeFileSync(path.join(handoffsDir, 'handoff-2024-01-01.md'), 'old handoff');
      fs.writeFileSync(path.join(handoffsDir, 'handoff-2024-01-02.md'), 'latest handoff');

      const info = await recover(vaultPath, { clearFlag: true });
      expect(info.died).toBe(true);
      expect(info.handoffPath).toBe(path.join(handoffsDir, 'handoff-2024-01-02.md'));
      expect(info.handoffContent).toBe('latest handoff');
      expect(info.recoveryMessage).toContain('CONTEXT DEATH DETECTED');
      expect(clearDirtyFlagMock).toHaveBeenCalledWith(vaultPath);
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });
});

describe('formatRecoveryInfo', () => {
  it('includes verbose checkpoint and handoff content when requested', () => {
    const info = {
      died: true,
      deathTime: '2024-01-01T00:00:00Z',
      checkpoint: {
        timestamp: '2024-01-01T00:00:00Z',
        workingOn: 'feature',
        focus: 'tests',
        blocked: null,
        sessionKey: 'key',
        model: 'model',
        tokenEstimate: 100
      },
      handoffPath: '/tmp/vault/handoffs/handoff-2024-01-01.md',
      handoffContent: 'handoff text',
      recoveryMessage: 'message'
    };

    const output = formatRecoveryInfo(info, { verbose: true });
    expect(output).toContain('Checkpoint JSON:');
    expect(output).toContain('"sessionKey": "key"');
    expect(output).toContain('Handoff content:');
    expect(output).toContain('handoff text');
  });
});
```

### src/commands/recover.ts

```typescript
/**
 * Recovery command - detect dirty death and provide recovery info
 */

import * as fs from 'fs';
import * as path from 'path';
import { checkDirtyDeath, clearDirtyFlag, CheckpointData } from './checkpoint.js';
import { formatAge } from '../lib/time.js';

export interface RecoveryInfo {
  died: boolean;
  deathTime: string | null;
  checkpoint: CheckpointData | null;
  handoffPath: string | null;
  handoffContent: string | null;
  recoveryMessage: string;
}

export async function recover(
  vaultPath: string,
  options: { clearFlag?: boolean; verbose?: boolean } = {}
): Promise<RecoveryInfo> {
  const { clearFlag = false } = options;
  const { died, checkpoint, deathTime } = await checkDirtyDeath(vaultPath);
  
  if (!died) {
    return {
      died: false,
      deathTime: null,
      checkpoint: null,
      handoffPath: null,
      handoffContent: null,
      recoveryMessage: 'No context death detected. Clean startup.'
    };
  }
  
  // Find most recent handoff
  const handoffsDir = path.join(vaultPath, 'handoffs');
  let handoffPath: string | null = null;
  let handoffContent: string | null = null;
  
  if (fs.existsSync(handoffsDir)) {
    const files = fs.readdirSync(handoffsDir)
      .filter(f => f.startsWith('handoff-') && f.endsWith('.md'))
      .sort()
      .reverse();
    
    if (files.length > 0) {
      handoffPath = path.join(handoffsDir, files[0]);
      handoffContent = fs.readFileSync(handoffPath, 'utf-8');
    }
  }
  
  // Build recovery message
  let message = '⚠️ **CONTEXT DEATH DETECTED**\n\n';
  message += `Your previous session died at ${deathTime}.\n\n`;
  
  if (checkpoint) {
    message += '**Last known state:**\n';
    if (checkpoint.workingOn) {
      message += `- Working on: ${checkpoint.workingOn}\n`;
    }
    if (checkpoint.focus) {
      message += `- Focus: ${checkpoint.focus}\n`;
    }
    if (checkpoint.blocked) {
      message += `- Blocked: ${checkpoint.blocked}\n`;
    }
    message += '\n';
  }
  
  if (handoffPath) {
    message += `**Last handoff:** ${path.basename(handoffPath)}\n`;
    message += 'Review and resume from where you left off.\n';
  } else {
    message += '**No handoff found.** You may have lost context.\n';
  }
  
  // Clear the flag if requested
  if (clearFlag) {
    await clearDirtyFlag(vaultPath);
  }
  
  return {
    died: true,
    deathTime,
    checkpoint,
    handoffPath,
    handoffContent,
    recoveryMessage: message
  };
}

/**
 * Format recovery info for CLI output
 */
export function formatRecoveryInfo(info: RecoveryInfo, options: { verbose?: boolean } = {}): string {
  const { verbose = false } = options;
  if (!info.died) {
    return '✓ Clean startup - no context death detected.';
  }
  
  let output = '\n⚠️  CONTEXT DEATH DETECTED\n';
  output += '═'.repeat(40) + '\n\n';
  output += `Death time: ${info.deathTime}\n`;
  if (info.checkpoint?.timestamp) {
    const age = formatAge(Date.now() - new Date(info.checkpoint.timestamp).getTime());
    output += `Checkpoint: ${info.checkpoint.timestamp} (${age} ago)\n`;
  }
  output += '\n';
  
  if (info.checkpoint) {
    output += 'Last checkpoint:\n';
    if (info.checkpoint.workingOn) {
      output += `  • Working on: ${info.checkpoint.workingOn}\n`;
    }
    if (info.checkpoint.focus) {
      output += `  • Focus: ${info.checkpoint.focus}\n`;
    }
    if (info.checkpoint.blocked) {
      output += `  • Blocked: ${info.checkpoint.blocked}\n`;
    }
    if (info.checkpoint.sessionKey || info.checkpoint.model || info.checkpoint.tokenEstimate !== undefined) {
      output += '  • Session:\n';
      if (info.checkpoint.sessionKey) {
        output += `    - Key: ${info.checkpoint.sessionKey}\n`;
      }
      if (info.checkpoint.model) {
        output += `    - Model: ${info.checkpoint.model}\n`;
      }
      if (info.checkpoint.tokenEstimate !== undefined) {
        output += `    - Token estimate: ${info.checkpoint.tokenEstimate}\n`;
      }
    }
    output += '\n';
  } else {
    output += 'No checkpoint data found.\n\n';
  }
  
  if (info.handoffPath) {
    output += `Last handoff: ${path.basename(info.handoffPath)}\n`;
  } else {
    output += 'No handoff found - context may be lost.\n';
  }
  
  if (verbose) {
    if (info.checkpoint) {
      output += '\nCheckpoint JSON:\n';
      output += JSON.stringify(info.checkpoint, null, 2) + '\n';
    }
    if (info.handoffContent) {
      output += '\nHandoff content:\n';
      output += info.handoffContent.trim() + '\n';
    }
  }

  output += '\n' + '═'.repeat(40) + '\n';
  output += 'Run `clawvault recap` to see full context.\n';
  
  return output;
}
```

### src/commands/repair-session.test.ts

```typescript
/**
 * Tests for session repair functionality
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import * as fs from 'fs';
import * as path from 'path';
import * as os from 'os';
import {
  parseTranscript,
  extractToolUses,
  findCorruptedEntries,
  computeParentRelinks,
  analyzeSession,
  repairSession,
  type TranscriptEntry
} from '../lib/session-repair.js';

// Test fixtures
const CLEAN_SESSION = [
  { type: 'session', version: 3, id: 'test-session-clean', timestamp: '2026-01-01T00:00:00.000Z' },
  { type: 'message', id: 'msg-1', parentId: null, timestamp: '2026-01-01T00:00:01.000Z', message: { role: 'user', content: [{ type: 'text', text: 'Hello' }] } },
  { type: 'message', id: 'msg-2', parentId: 'msg-1', timestamp: '2026-01-01T00:00:02.000Z', message: { role: 'assistant', content: [{ type: 'text', text: 'Hi there!' }, { type: 'toolCall', id: 'toolu_123', name: 'exec', arguments: { command: 'ls' } }], stopReason: 'toolUse' } },
  { type: 'message', id: 'msg-3', parentId: 'msg-2', timestamp: '2026-01-01T00:00:03.000Z', message: { role: 'toolResult', toolCallId: 'toolu_123', content: [{ type: 'text', text: 'file1.txt\nfile2.txt' }] } },
  { type: 'message', id: 'msg-4', parentId: 'msg-3', timestamp: '2026-01-01T00:00:04.000Z', message: { role: 'assistant', content: [{ type: 'text', text: 'Found 2 files.' }], stopReason: 'stop' } }
];

const CORRUPTED_SESSION = [
  { type: 'session', version: 3, id: 'test-session-corrupted', timestamp: '2026-01-01T00:00:00.000Z' },
  { type: 'message', id: 'msg-1', parentId: null, timestamp: '2026-01-01T00:00:01.000Z', message: { role: 'user', content: [{ type: 'text', text: 'Hello' }] } },
  // Aborted tool call with partialJson
  { type: 'message', id: 'msg-2', parentId: 'msg-1', timestamp: '2026-01-01T00:00:02.000Z', message: { role: 'assistant', content: [{ type: 'toolCall', id: 'toolu_aborted', name: 'exec', arguments: { command: 'long' }, partialJson: '{"command": "long' }], stopReason: 'aborted' } },
  // Orphaned tool result referencing aborted call
  { type: 'message', id: 'msg-3', parentId: 'msg-2', timestamp: '2026-01-01T00:00:03.000Z', message: { role: 'toolResult', toolCallId: 'toolu_aborted', content: [{ type: 'text', text: 'synthetic error' }], isError: true } },
  // Next valid message that needs relinking
  { type: 'message', id: 'msg-4', parentId: 'msg-3', timestamp: '2026-01-01T00:00:04.000Z', message: { role: 'user', content: [{ type: 'text', text: 'What happened?' }] } }
];

const ORPHAN_ONLY_SESSION = [
  { type: 'session', version: 3, id: 'test-session-orphan', timestamp: '2026-01-01T00:00:00.000Z' },
  { type: 'message', id: 'msg-1', parentId: null, timestamp: '2026-01-01T00:00:01.000Z', message: { role: 'user', content: [{ type: 'text', text: 'Hello' }] } },
  // Orphaned tool result with no matching tool call at all
  { type: 'message', id: 'msg-2', parentId: 'msg-1', timestamp: '2026-01-01T00:00:02.000Z', message: { role: 'toolResult', toolCallId: 'toolu_nonexistent', content: [{ type: 'text', text: 'phantom result' }] } },
  { type: 'message', id: 'msg-3', parentId: 'msg-2', timestamp: '2026-01-01T00:00:03.000Z', message: { role: 'assistant', content: [{ type: 'text', text: 'Continuing...' }] } }
];

function createTempSession(entries: unknown[]): string {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'clawvault-test-'));
  const filePath = path.join(tmpDir, 'test-session.jsonl');
  const content = entries.map(e => JSON.stringify(e)).join('\n') + '\n';
  fs.writeFileSync(filePath, content);
  return filePath;
}

function cleanupTempSession(filePath: string): void {
  const dir = path.dirname(filePath);
  fs.rmSync(dir, { recursive: true, force: true });
}

describe('parseTranscript', () => {
  it('parses valid JSONL file', () => {
    const filePath = createTempSession(CLEAN_SESSION);
    try {
      const entries = parseTranscript(filePath);
      expect(entries).toHaveLength(5);
      expect(entries[0].entry.type).toBe('session');
      expect(entries[1].entry.id).toBe('msg-1');
    } finally {
      cleanupTempSession(filePath);
    }
  });
});

describe('extractToolUses', () => {
  it('extracts tool_use IDs from assistant messages', () => {
    const filePath = createTempSession(CLEAN_SESSION);
    try {
      const entries = parseTranscript(filePath);
      const toolUses = extractToolUses(entries);
      
      expect(toolUses.size).toBe(1);
      expect(toolUses.has('toolu_123')).toBe(true);
      
      const info = toolUses.get('toolu_123')!;
      expect(info.name).toBe('exec');
      expect(info.isAborted).toBe(false);
      expect(info.isPartial).toBe(false);
    } finally {
      cleanupTempSession(filePath);
    }
  });

  it('marks aborted tool calls correctly', () => {
    const filePath = createTempSession(CORRUPTED_SESSION);
    try {
      const entries = parseTranscript(filePath);
      const toolUses = extractToolUses(entries);
      
      expect(toolUses.size).toBe(1);
      expect(toolUses.has('toolu_aborted')).toBe(true);
      
      const info = toolUses.get('toolu_aborted')!;
      expect(info.isAborted).toBe(true);
      expect(info.isPartial).toBe(true);
    } finally {
      cleanupTempSession(filePath);
    }
  });
});

describe('findCorruptedEntries', () => {
  it('finds no corruption in clean session', () => {
    const filePath = createTempSession(CLEAN_SESSION);
    try {
      const entries = parseTranscript(filePath);
      const toolUses = extractToolUses(entries);
      const { corrupted, entriesToRemove } = findCorruptedEntries(entries, toolUses);
      
      expect(corrupted).toHaveLength(0);
      expect(entriesToRemove.size).toBe(0);
    } finally {
      cleanupTempSession(filePath);
    }
  });

  it('finds aborted tool_use and orphaned tool_result', () => {
    const filePath = createTempSession(CORRUPTED_SESSION);
    try {
      const entries = parseTranscript(filePath);
      const toolUses = extractToolUses(entries);
      const { corrupted, entriesToRemove } = findCorruptedEntries(entries, toolUses);
      
      expect(corrupted).toHaveLength(2);
      expect(corrupted[0].type).toBe('aborted_tool_use');
      expect(corrupted[1].type).toBe('orphaned_tool_result');
      expect(entriesToRemove.size).toBe(2);
      expect(entriesToRemove.has('msg-2')).toBe(true);
      expect(entriesToRemove.has('msg-3')).toBe(true);
    } finally {
      cleanupTempSession(filePath);
    }
  });

  it('finds orphaned tool_result without any matching tool_use', () => {
    const filePath = createTempSession(ORPHAN_ONLY_SESSION);
    try {
      const entries = parseTranscript(filePath);
      const toolUses = extractToolUses(entries);
      const { corrupted, entriesToRemove } = findCorruptedEntries(entries, toolUses);
      
      expect(corrupted).toHaveLength(1);
      expect(corrupted[0].type).toBe('orphaned_tool_result');
      expect(corrupted[0].toolUseId).toBe('toolu_nonexistent');
      expect(entriesToRemove.size).toBe(1);
    } finally {
      cleanupTempSession(filePath);
    }
  });
});

describe('computeParentRelinks', () => {
  it('computes correct parent relinks', () => {
    const filePath = createTempSession(CORRUPTED_SESSION);
    try {
      const entries = parseTranscript(filePath);
      const toolUses = extractToolUses(entries);
      const { entriesToRemove } = findCorruptedEntries(entries, toolUses);
      const relinks = computeParentRelinks(entries, entriesToRemove);
      
      // msg-4 should be relinked from msg-3 to msg-1
      expect(relinks).toHaveLength(1);
      expect(relinks[0].entryId).toBe('msg-4');
      expect(relinks[0].oldParentId).toBe('msg-3');
      expect(relinks[0].newParentId).toBe('msg-1');
    } finally {
      cleanupTempSession(filePath);
    }
  });
});

describe('analyzeSession', () => {
  it('returns clean result for clean session', () => {
    const filePath = createTempSession(CLEAN_SESSION);
    try {
      const result = analyzeSession(filePath);
      
      expect(result.sessionId).toBe('test-session-clean');
      expect(result.corruptedEntries).toHaveLength(0);
      expect(result.parentRelinks).toHaveLength(0);
      expect(result.removedCount).toBe(0);
      expect(result.repaired).toBe(false);
    } finally {
      cleanupTempSession(filePath);
    }
  });

  it('detects corruption in corrupted session', () => {
    const filePath = createTempSession(CORRUPTED_SESSION);
    try {
      const result = analyzeSession(filePath);
      
      expect(result.sessionId).toBe('test-session-corrupted');
      expect(result.corruptedEntries).toHaveLength(2);
      expect(result.parentRelinks).toHaveLength(1);
      expect(result.removedCount).toBe(2);
      expect(result.repaired).toBe(false);
    } finally {
      cleanupTempSession(filePath);
    }
  });
});

describe('repairSession', () => {
  it('does not modify clean session', () => {
    const filePath = createTempSession(CLEAN_SESSION);
    try {
      const result = repairSession(filePath, { backup: false });
      
      expect(result.repaired).toBe(false);
      expect(result.removedCount).toBe(0);
      
      // Verify file unchanged
      const entries = parseTranscript(filePath);
      expect(entries).toHaveLength(5);
    } finally {
      cleanupTempSession(filePath);
    }
  });

  it('repairs corrupted session', () => {
    const filePath = createTempSession(CORRUPTED_SESSION);
    try {
      const result = repairSession(filePath, { backup: false });
      
      expect(result.repaired).toBe(true);
      expect(result.removedCount).toBe(2);
      expect(result.relinkedCount).toBe(1);
      
      // Verify file was repaired
      const entries = parseTranscript(filePath);
      expect(entries).toHaveLength(3); // session + msg-1 + msg-4
      
      // Check msg-4 was relinked to msg-1
      const msg4 = entries.find(e => e.entry.id === 'msg-4');
      expect(msg4?.entry.parentId).toBe('msg-1');
    } finally {
      cleanupTempSession(filePath);
    }
  });

  it('creates backup when requested', () => {
    const filePath = createTempSession(CORRUPTED_SESSION);
    try {
      const result = repairSession(filePath, { backup: true });
      
      expect(result.backupPath).toBeDefined();
      expect(fs.existsSync(result.backupPath!)).toBe(true);
      
      // Backup should contain original content
      const backupEntries = parseTranscript(result.backupPath!);
      expect(backupEntries).toHaveLength(5);
    } finally {
      cleanupTempSession(filePath);
    }
  });

  it('dry-run mode does not modify file', () => {
    const filePath = createTempSession(CORRUPTED_SESSION);
    const originalContent = fs.readFileSync(filePath, 'utf-8');
    
    try {
      const result = repairSession(filePath, { backup: false, dryRun: true });
      
      expect(result.repaired).toBe(false);
      expect(result.corruptedEntries).toHaveLength(2);
      
      // File should be unchanged
      const currentContent = fs.readFileSync(filePath, 'utf-8');
      expect(currentContent).toBe(originalContent);
    } finally {
      cleanupTempSession(filePath);
    }
  });
});
```

### src/commands/repair-session.ts

```typescript
/**
 * repair-session command - Repair corrupted OpenClaw session transcripts
 * 
 * Fixes issues like:
 * - Aborted tool calls with partial JSON
 * - Orphaned tool_result messages referencing non-existent tool_use IDs
 * - Broken parent chain references
 */

import * as fs from 'fs';
import {
  listAgents,
  findMainSession,
  findSessionById,
  getSessionFilePath,
  type SessionInfo
} from '../lib/session-utils.js';

import {
  analyzeSession,
  repairSession,
  type RepairResult
} from '../lib/session-repair.js';

export interface RepairSessionOptions {
  sessionId?: string;
  agentId?: string;
  backup?: boolean;
  dryRun?: boolean;
}

/**
 * Resolve the session to repair
 */
export function resolveSession(options: RepairSessionOptions): SessionInfo | null {
  const { sessionId, agentId } = options;
  
  // If we have both session ID and agent ID, look up directly
  if (sessionId && agentId) {
    return findSessionById(agentId, sessionId);
  }
  
  // If we only have session ID, search all agents
  if (sessionId) {
    const agents = listAgents();
    for (const agent of agents) {
      const session = findSessionById(agent, sessionId);
      if (session) return session;
    }
    return null;
  }
  
  // If we only have agent ID, get main session
  if (agentId) {
    return findMainSession(agentId);
  }
  
  // Default: try to find a configured agent from environment
  const defaultAgent = process.env.OPENCLAW_AGENT_ID || 'clawdious';
  return findMainSession(defaultAgent);
}

/**
 * Format repair result for CLI output
 */
export function formatRepairResult(result: RepairResult, options: { dryRun?: boolean } = {}): string {
  const { dryRun = false } = options;
  const lines: string[] = [];
  
  lines.push(`Analyzing session: ${result.sessionId}`);
  lines.push('');
  
  if (result.corruptedEntries.length === 0) {
    lines.push('✅ No corruption detected. Session is clean.');
    return lines.join('\n');
  }
  
  if (dryRun) {
    lines.push(`Found ${result.corruptedEntries.length} corrupted entries:`);
  } else {
    lines.push(`Found and fixed ${result.corruptedEntries.length} corrupted entries:`);
  }
  
  for (const entry of result.corruptedEntries) {
    const prefix = entry.type === 'aborted_tool_use' ? 'Aborted tool_use' : 'Orphaned tool_result';
    lines.push(`  - Line ${entry.lineNumber}: ${prefix} (id: ${entry.toolUseId})`);
  }
  
  if (result.parentRelinks.length > 0) {
    lines.push('');
    if (dryRun) {
      lines.push(`Would relink ${result.parentRelinks.length} parent reference(s):`);
    } else {
      lines.push(`Relinked ${result.parentRelinks.length} parent reference(s):`);
    }
    for (const relink of result.parentRelinks.slice(0, 5)) {
      lines.push(`  - Line ${relink.lineNumber}: parentId ${relink.oldParentId.slice(0, 8)}… → ${relink.newParentId === 'null' ? 'null' : relink.newParentId.slice(0, 8)}…`);
    }
    if (result.parentRelinks.length > 5) {
      lines.push(`  ... and ${result.parentRelinks.length - 5} more`);
    }
  }
  
  lines.push('');
  
  if (dryRun) {
    lines.push(`Would remove ${result.removedCount} entries, relink ${result.relinkedCount} parent references.`);
  } else {
    lines.push(`✅ Session repaired: removed ${result.removedCount} entries, relinked ${result.relinkedCount} parent references`);
    if (result.backupPath) {
      const backupName = result.backupPath.split('/').pop();
      lines.push(`Backup saved: ${backupName}`);
    }
  }
  
  return lines.join('\n');
}

/**
 * Main repair-session command handler
 */
export async function repairSessionCommand(options: RepairSessionOptions): Promise<RepairResult> {
  const { backup = true, dryRun = false } = options;
  
  const session = resolveSession(options);
  
  if (!session) {
    throw new Error(
      options.sessionId
        ? `Session not found: ${options.sessionId}`
        : options.agentId
          ? `No main session found for agent: ${options.agentId}`
          : 'No session found. Specify --session or --agent.'
    );
  }
  
  if (!fs.existsSync(session.filePath)) {
    throw new Error(`Session file not found: ${session.filePath}`);
  }
  
  if (dryRun) {
    return analyzeSession(session.filePath);
  }
  
  return repairSession(session.filePath, { backup, dryRun: false });
}

/**
 * List available sessions for an agent (for --list flag)
 */
export function listAgentSessions(agentId?: string): string {
  const agents = agentId ? [agentId] : listAgents();
  const lines: string[] = [];
  
  if (agents.length === 0) {
    return 'No agents found in ~/.openclaw/agents/';
  }
  
  for (const agent of agents) {
    const mainSession = findMainSession(agent);
    if (mainSession) {
      lines.push(`${agent}:`);
      lines.push(`  Main session: ${mainSession.sessionId}`);
      lines.push(`  File: ${mainSession.filePath}`);
      if (mainSession.updatedAt) {
        const date = new Date(mainSession.updatedAt);
        lines.push(`  Updated: ${date.toISOString()}`);
      }
      lines.push('');
    }
  }
  
  if (lines.length === 0) {
    return agentId
      ? `No sessions found for agent: ${agentId}`
      : 'No sessions found.';
  }
  
  return lines.join('\n');
}
```

### src/commands/setup.test.ts

```typescript
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';

const { hasQmdMock } = vi.hoisted(() => ({
  hasQmdMock: vi.fn()
}));

vi.mock('../lib/search.js', async () => {
  const actual = await vi.importActual<typeof import('../lib/search.js')>('../lib/search.js');
  return {
    ...actual,
    hasQmd: hasQmdMock
  };
});

import { setupCommand } from './setup.js';

describe('setup command', () => {
  let baseDir: string;
  let vaultPath: string;

  beforeEach(() => {
    baseDir = fs.mkdtempSync(path.join(os.tmpdir(), 'clawvault-setup-'));
    vaultPath = path.join(baseDir, 'vault');
    process.env.CLAWVAULT_PATH = vaultPath;
  });

  afterEach(() => {
    delete process.env.CLAWVAULT_PATH;
    fs.rmSync(baseDir, { recursive: true, force: true });
    vi.clearAllMocks();
  });

  it('creates a vault at CLAWVAULT_PATH when set', async () => {
    hasQmdMock.mockReturnValue(false);
    // Ensure the path doesn't exist before setup
    expect(fs.existsSync(vaultPath)).toBe(false);
    await setupCommand();
    // CLAWVAULT_PATH should be used even if OpenClaw default exists
    expect(fs.existsSync(vaultPath)).toBe(true);
    expect(fs.existsSync(path.join(vaultPath, '.clawvault.json'))).toBe(true);
    expect(fs.existsSync(path.join(vaultPath, 'inbox'))).toBe(true);
  });
});
```

### src/commands/setup.ts

```typescript
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { execFileSync } from 'child_process';
import { DEFAULT_CATEGORIES } from '../types.js';
import { hasQmd } from '../lib/search.js';
const CONFIG_FILE = '.clawvault.json';
function resolveVaultTarget(): { vaultPath: string; source: string; existed: boolean } {
  const envPath = process.env.CLAWVAULT_PATH?.trim();
  const home = os.homedir();
  
  // If CLAWVAULT_PATH is set, always use it (create if needed)
  if (envPath) {
    const vaultPath = path.resolve(envPath);
    return { vaultPath, source: 'CLAWVAULT_PATH', existed: fs.existsSync(vaultPath) };
  }
  
  // Otherwise check for existing vaults in priority order
  const candidates = [
    { vaultPath: path.join(home, '.openclaw', 'workspace', 'memory'), source: 'OpenClaw default' },
    { vaultPath: path.resolve(process.cwd(), 'memory'), source: './memory' },
    { vaultPath: path.join(home, 'memory'), source: '~/memory' }
  ];
  
  for (const candidate of candidates) {
    if (fs.existsSync(candidate.vaultPath)) {
      return { ...candidate, existed: true };
    }
  }
  
  // Default to OpenClaw path for new vaults
  const fallback = candidates[0];
  return { ...fallback, existed: false };
}
function ensureVaultStructure(vaultPath: string): boolean {
  fs.mkdirSync(vaultPath, { recursive: true });
  for (const category of DEFAULT_CATEGORIES) {
    fs.mkdirSync(path.join(vaultPath, category), { recursive: true });
  }
  const configPath = path.join(vaultPath, CONFIG_FILE);
  if (fs.existsSync(configPath)) return false;
  const now = new Date().toISOString();
  const name = path.basename(vaultPath);
  const meta = {
    name,
    version: '1.0.0',
    created: now,
    lastUpdated: now,
    categories: DEFAULT_CATEGORIES,
    documentCount: 0,
    qmdCollection: name,
    qmdRoot: vaultPath
  };
  fs.writeFileSync(configPath, JSON.stringify(meta, null, 2));
  return true;
}
function getQmdConfig(vaultPath: string): { collection: string; root: string } {
  const configPath = path.join(vaultPath, CONFIG_FILE);
  if (fs.existsSync(configPath)) {
    try {
      const meta = JSON.parse(fs.readFileSync(configPath, 'utf-8')) as {
        name?: string;
        qmdCollection?: string;
        qmdRoot?: string;
      };
      return {
        collection: meta.qmdCollection || meta.name || path.basename(vaultPath),
        root: meta.qmdRoot || vaultPath
      };
    } catch {
      return { collection: path.basename(vaultPath), root: vaultPath };
    }
  }
  return { collection: path.basename(vaultPath), root: vaultPath };
}
export async function setupCommand(): Promise<void> {
  const target = resolveVaultTarget();
  if (target.existed && !fs.statSync(target.vaultPath).isDirectory()) {
    throw new Error(`Vault path is not a directory: ${target.vaultPath}`);
  }
  if (!target.existed) fs.mkdirSync(target.vaultPath, { recursive: true });
  console.log(`${target.existed ? 'Found' : 'Created'} vault path (${target.source}): ${target.vaultPath}`);
  const initialized = ensureVaultStructure(target.vaultPath);
  console.log(initialized ? 'Initialized vault structure.' : 'Vault structure already present.');
  console.log('\nTip: add this to your shell config:');
  console.log(`  export CLAWVAULT_PATH="${target.vaultPath}"`);
  if (hasQmd()) {
    const { collection, root } = getQmdConfig(target.vaultPath);
    try {
      execFileSync('qmd', ['collection', 'add', root, '--name', collection, '--mask', '**/*.md'], {
        stdio: 'ignore'
      });
      console.log(`qmd collection ready: ${collection}`);
    } catch {
      console.log('qmd collection already exists or could not be created.');
    }
  } else {
    console.log('qmd not found; skipping collection setup.');
  }
}
```

### src/commands/shell-init.test.ts

```typescript
import { describe, expect, it } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { shellInit } from './shell-init.js';

function makeTempDir(prefix: string): string {
  return fs.mkdtempSync(path.join(os.tmpdir(), prefix));
}

describe('shellInit', () => {
  it('uses CLAWVAULT_PATH from env when provided', () => {
    const output = shellInit({
      env: { CLAWVAULT_PATH: '/tmp/vault' } as NodeJS.ProcessEnv,
      cwd: '/'
    });
    expect(output).toContain("export CLAWVAULT_PATH='/tmp/vault'");
    expect(output).toContain("alias cvwake='clawvault wake'");
    expect(output).toContain("alias cvsleep='clawvault sleep'");
    expect(output).toContain("alias cvcheck='clawvault doctor'");
  });

  it('detects a vault path from cwd when env is empty', () => {
    const dir = makeTempDir('clawvault-shell-');
    try {
      fs.writeFileSync(path.join(dir, '.clawvault.json'), '{}');
      const output = shellInit({
        env: {} as NodeJS.ProcessEnv,
        cwd: dir
      });
      expect(output).toContain(`export CLAWVAULT_PATH='${dir}'`);
    } finally {
      fs.rmSync(dir, { recursive: true, force: true });
    }
  });
});
```

### src/commands/shell-init.ts

```typescript
import * as fs from 'fs';
import * as path from 'path';

function detectVaultPath(startPath: string): string | null {
  let current = path.resolve(startPath);
  while (true) {
    const configPath = path.join(current, '.clawvault.json');
    if (fs.existsSync(configPath)) {
      return current;
    }
    const parent = path.dirname(current);
    if (parent === current) return null;
    current = parent;
  }
}

function shellQuote(value: string): string {
  return `'${value.replace(/'/g, `'\\''`)}'`;
}

export interface ShellInitOptions {
  cwd?: string;
  env?: NodeJS.ProcessEnv;
}

export function shellInit(options: ShellInitOptions = {}): string {
  const env = options.env ?? process.env;
  const cwd = options.cwd ?? process.cwd();
  const detected = env.CLAWVAULT_PATH || detectVaultPath(cwd);

  const lines: string[] = [];
  lines.push('# ClawVault shell integration');

  if (detected) {
    lines.push('if [ -z "$CLAWVAULT_PATH" ]; then');
    lines.push(`  export CLAWVAULT_PATH=${shellQuote(path.resolve(detected))}`);
    lines.push('fi');
  } else {
    lines.push('# Set CLAWVAULT_PATH to your vault directory:');
    lines.push('# export CLAWVAULT_PATH="/path/to/vault"');
  }

  lines.push("alias cvwake='clawvault wake'");
  lines.push("alias cvsleep='clawvault sleep'");
  lines.push("alias cvcheck='clawvault doctor'");

  return lines.join('\n');
}
```

### src/commands/sleep.ts

```typescript
import * as fs from 'fs';
import * as path from 'path';
import * as readline from 'readline';
import { execFileSync } from 'child_process';
import { ClawVault } from '../lib/vault.js';
import { qmdUpdate } from '../lib/search.js';
import type { Document, HandoffDocument } from '../types.js';
import { clearDirtyFlag } from './checkpoint.js';

export type PromptFn = (question: string) => Promise<string>;

export interface SleepOptions {
  workingOn: string;
  next?: string;
  blocked?: string;
  decisions?: string;
  questions?: string;
  feeling?: string;
  sessionKey?: string;
  vaultPath: string;
  index?: boolean;
  git?: boolean;
  prompt?: PromptFn;
  cwd?: string;
}

export interface GitCommitResult {
  repoRoot?: string;
  dirtyCount?: number;
  committed: boolean;
  message?: string;
  skippedReason?: string;
}

export interface SleepResult {
  handoff: HandoffDocument;
  document: Document;
  git?: GitCommitResult;
}

function isInteractive(): boolean {
  return Boolean(process.stdin.isTTY && process.stdout.isTTY);
}

async function defaultPrompt(question: string): Promise<string> {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

function parseList(raw?: string): string[] {
  if (!raw) return [];
  return raw
    .split(',')
    .map(item => item.trim())
    .filter(Boolean);
}

function ensureNonEmpty(label: string, items: string[]): void {
  if (items.length === 0) {
    throw new Error(`${label} is required.`);
  }
}

async function promptForList(
  label: string,
  prompt: PromptFn,
  interactive: boolean
): Promise<string[]> {
  if (!interactive) return [];
  const answer = await prompt(`${label} (comma-separated, empty to skip): `);
  return parseList(answer);
}

function findGitRoot(startPath: string): string | null {
  let current = path.resolve(startPath);
  while (true) {
    if (fs.existsSync(path.join(current, '.git'))) {
      return current;
    }
    const parent = path.dirname(current);
    if (parent === current) return null;
    current = parent;
  }
}

function getGitStatus(repoRoot: string): { clean: boolean; dirtyCount: number } {
  const output = execFileSync('git', ['-C', repoRoot, 'status', '--porcelain'], {
    encoding: 'utf-8'
  });
  const lines = output.split('\n').filter(Boolean);
  return { clean: lines.length === 0, dirtyCount: lines.length };
}

function isAffirmative(input: string): boolean {
  const normalized = input.trim().toLowerCase();
  return normalized === 'y' || normalized === 'yes';
}

async function maybeCommitDirtyRepo(options: {
  enabled: boolean;
  prompt: PromptFn;
  cwd: string;
  interactive: boolean;
}): Promise<GitCommitResult | undefined> {
  if (!options.enabled) {
    return { committed: false, skippedReason: 'disabled' };
  }

  const repoRoot = findGitRoot(options.cwd);
  if (!repoRoot) {
    return { committed: false, skippedReason: 'no-repo' };
  }

  let status: { clean: boolean; dirtyCount: number };
  try {
    status = getGitStatus(repoRoot);
  } catch (err: any) {
    if (err?.code === 'ENOENT') {
      return { committed: false, skippedReason: 'git-missing' };
    }
    return { repoRoot, committed: false, skippedReason: 'status-error' };
  }

  if (status.clean) {
    return { repoRoot, dirtyCount: status.dirtyCount, committed: false, skippedReason: 'clean' };
  }

  if (!options.interactive) {
    return { repoRoot, dirtyCount: status.dirtyCount, committed: false, skippedReason: 'non-interactive' };
  }

  const confirm = await options.prompt(
    `Git repo dirty (${status.dirtyCount} change(s)). Commit before sleep? (y/N): `
  );
  if (!isAffirmative(confirm)) {
    return { repoRoot, dirtyCount: status.dirtyCount, committed: false, skippedReason: 'declined' };
  }

  const message = await options.prompt('Commit message: ');
  if (!message) {
    return { repoRoot, dirtyCount: status.dirtyCount, committed: false, skippedReason: 'no-message' };
  }

  try {
    execFileSync('git', ['-C', repoRoot, 'add', '-A'], { stdio: 'inherit' });
    execFileSync('git', ['-C', repoRoot, 'commit', '-m', message], { stdio: 'inherit' });
  } catch (err: any) {
    throw new Error(`Git commit failed: ${err?.message || 'unknown error'}`);
  }

  return {
    repoRoot,
    dirtyCount: status.dirtyCount,
    committed: true,
    message
  };
}

export async function sleep(options: SleepOptions): Promise<SleepResult> {
  const prompt = options.prompt ?? defaultPrompt;
  const interactive = isInteractive();
  const workingOn = parseList(options.workingOn);
  ensureNonEmpty('Working-on summary', workingOn);

  const nextProvided = options.next !== undefined;
  const blockedProvided = options.blocked !== undefined;

  let nextSteps = parseList(options.next);
  let blocked = parseList(options.blocked);

  if (!nextProvided) {
    nextSteps = await promptForList('Next steps', prompt, interactive);
  }

  if (!blockedProvided) {
    blocked = await promptForList('Blocked items', prompt, interactive);
  }

  const decisions = parseList(options.decisions);
  const questions = parseList(options.questions);

  const vault = new ClawVault(path.resolve(options.vaultPath));
  await vault.load();

  const handoffInput = {
    workingOn,
    blocked,
    nextSteps,
    decisions: decisions.length > 0 ? decisions : undefined,
    openQuestions: questions.length > 0 ? questions : undefined,
    feeling: options.feeling,
    sessionKey: options.sessionKey
  };

  const document = await vault.createHandoff(handoffInput);
  const handoff: HandoffDocument = {
    ...handoffInput,
    created: document.modified.toISOString()
  };
  await clearDirtyFlag(vault.getPath());

  if (options.index) {
    qmdUpdate(vault.getQmdCollection());
  }

  const git = await maybeCommitDirtyRepo({
    enabled: options.git !== false,
    prompt,
    cwd: options.cwd ?? process.cwd(),
    interactive
  });

  return { handoff, document, git };
}
```

### src/commands/status.test.ts

```typescript
import { afterEach, describe, expect, it, vi } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';

const { execFileSyncMock, hasQmdMock } = vi.hoisted(() => ({
  execFileSyncMock: vi.fn(),
  hasQmdMock: vi.fn()
}));

let mockStats = { documents: 0, categories: {} as Record<string, number> };
let mockCollection = 'vault';
let mockRoot = '';

vi.mock('child_process', () => ({
  execFileSync: execFileSyncMock
}));

vi.mock('../lib/search.js', async () => {
  const actual = await vi.importActual<typeof import('../lib/search.js')>('../lib/search.js');
  return {
    ...actual,
    hasQmd: hasQmdMock
  };
});

vi.mock('../lib/vault.js', () => ({
  ClawVault: class {
    private vaultPath: string;

    constructor(vaultPath: string) {
      this.vaultPath = vaultPath;
    }

    async load(): Promise<void> {
      return;
    }

    async stats(): Promise<{ documents: number; categories: Record<string, number> }> {
      return mockStats;
    }

    getPath(): string {
      return this.vaultPath;
    }

    getName(): string {
      return mockCollection;
    }

    getQmdCollection(): string {
      return mockCollection;
    }

    getQmdRoot(): string {
      return mockRoot || this.vaultPath;
    }
  }
}));

import { getStatus, formatStatus } from './status.js';
import { QmdUnavailableError } from '../lib/search.js';

function makeTempVaultDir(): string {
  return fs.mkdtempSync(path.join(os.tmpdir(), 'clawvault-status-'));
}

afterEach(() => {
  vi.clearAllMocks();
});

describe('status command', () => {
  it('throws when qmd is unavailable', async () => {
    hasQmdMock.mockReturnValue(false);
    await expect(getStatus('/tmp/vault')).rejects.toBeInstanceOf(QmdUnavailableError);
  });

  it('reports issues when checkpoint is missing and git/qmd are dirty', async () => {
    hasQmdMock.mockReturnValue(true);
    execFileSyncMock.mockImplementation((command: string) => {
      if (command === 'qmd') {
        return JSON.stringify([{ name: 'other', root: '/somewhere' }]);
      }
      if (command === 'git') {
        return ' M file.md\n?? new.md\n';
      }
      return '';
    });

    const vaultPath = makeTempVaultDir();
    try {
      fs.mkdirSync(path.join(vaultPath, '.git'), { recursive: true });
      const clawvaultDir = path.join(vaultPath, '.clawvault');
      fs.mkdirSync(clawvaultDir, { recursive: true });
      fs.writeFileSync(path.join(clawvaultDir, 'dirty-death.flag'), '2024-01-01T00:00:00Z');

      mockStats = { documents: 2, categories: { inbox: 2 } };
      mockCollection = 'vault';
      mockRoot = vaultPath;

      const status = await getStatus(vaultPath);
      expect(status.health).toBe('warning');
      expect(status.issues).toEqual(
        expect.arrayContaining([
          'No checkpoint found',
          'Dirty death flag is set',
          'qmd collection missing',
          'Uncommitted changes: 2'
        ])
      );
      expect(status.git?.dirtyCount).toBe(2);
      expect(status.qmd.indexStatus).toBe('missing');
      expect(status.links.total).toBe(0);
      expect(status.links.orphans).toBe(0);
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });

  it('returns ok status when everything is healthy', async () => {
    hasQmdMock.mockReturnValue(true);
    execFileSyncMock.mockImplementation((command: string) => {
      if (command === 'qmd') {
        return JSON.stringify([{ name: mockCollection, root: mockRoot }]);
      }
      if (command === 'git') {
        return '';
      }
      return '';
    });

    const vaultPath = makeTempVaultDir();
    try {
      fs.mkdirSync(path.join(vaultPath, '.git'), { recursive: true });
      const clawvaultDir = path.join(vaultPath, '.clawvault');
      fs.mkdirSync(clawvaultDir, { recursive: true });
      const timestamp = new Date(Date.now() - 60_000).toISOString();
      fs.writeFileSync(
        path.join(clawvaultDir, 'last-checkpoint.json'),
        JSON.stringify({ timestamp, workingOn: 'sync', focus: null, blocked: null }, null, 2)
      );

      mockStats = { documents: 1, categories: { inbox: 1 } };
      mockCollection = 'vault';
      mockRoot = vaultPath;

      const status = await getStatus(vaultPath);
      expect(status.health).toBe('ok');
      expect(status.issues).toHaveLength(0);
      expect(status.checkpoint.exists).toBe(true);
      expect(status.qmd.indexStatus).toBe('present');
      expect(status.links.total).toBe(0);
      expect(status.links.orphans).toBe(0);
      const formatted = formatStatus(status);
      expect(formatted).toContain('Issues: none');
      expect(formatted).toContain('Links:');
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });
});
```

### src/commands/status.ts

```typescript
import * as fs from 'fs';
import * as path from 'path';
import { execFileSync } from 'child_process';
import { ClawVault } from '../lib/vault.js';
import { hasQmd, QmdUnavailableError } from '../lib/search.js';
import { formatAge } from '../lib/time.js';
import { scanVaultLinks } from '../lib/backlinks.js';
import type { CheckpointData } from './checkpoint.js';

export interface VaultStatus {
  vaultName: string;
  vaultPath: string;
  health: 'ok' | 'warning';
  issues: string[];
  checkpoint: {
    exists: boolean;
    timestamp?: string;
    age?: string;
    sessionKey?: string;
    model?: string;
    tokenEstimate?: number;
  };
  qmd: {
    collection: string;
    root: string;
    indexStatus: 'present' | 'missing' | 'root-mismatch';
    error?: string;
  };
  git?: {
    repoRoot: string;
    clean: boolean;
    dirtyCount: number;
  };
  links: {
    total: number;
    orphans: number;
  };
  documents: number;
  categories: Record<string, number>;
}

const CLAWVAULT_DIR = '.clawvault';
const CHECKPOINT_FILE = 'last-checkpoint.json';
const DIRTY_DEATH_FLAG = 'dirty-death.flag';

function findGitRoot(startPath: string): string | null {
  let current = path.resolve(startPath);
  while (true) {
    if (fs.existsSync(path.join(current, '.git'))) {
      return current;
    }
    const parent = path.dirname(current);
    if (parent === current) return null;
    current = parent;
  }
}

function getGitStatus(repoRoot: string): { clean: boolean; dirtyCount: number } {
  const output = execFileSync('git', ['-C', repoRoot, 'status', '--porcelain'], {
    encoding: 'utf-8'
  });
  const lines = output.split('\n').filter(Boolean);
  return { clean: lines.length === 0, dirtyCount: lines.length };
}

/**
 * Parse qmd collection list text output
 * Format:
 *   Collections (N):
 *
 *   name (qmd://name/)
 *     Pattern:  **\/*.md
 *     Files:    155
 *     Updated:  1m ago
 */
function parseQmdCollectionsText(raw: string): string[] {
  const names: string[] = [];
  // Match lines like "memory (qmd://memory/)"
  const regex = /^(\S+)\s+\(qmd:\/\/\1\/\)/gm;
  let match;
  while ((match = regex.exec(raw)) !== null) {
    names.push(match[1]);
  }
  return names;
}

function getQmdIndexStatus(collection: string, root: string): 'present' | 'missing' | 'root-mismatch' {
  // qmd collection list doesn't support --json, parse text output instead
  const output = execFileSync('qmd', ['collection', 'list'], { encoding: 'utf-8' });
  const names = parseQmdCollectionsText(output);
  
  if (names.includes(collection)) {
    return 'present';
  }

  return 'missing';
}

function loadCheckpoint(vaultPath: string): { data: CheckpointData | null; error?: string } {
  const checkpointPath = path.join(vaultPath, CLAWVAULT_DIR, CHECKPOINT_FILE);
  if (!fs.existsSync(checkpointPath)) {
    return { data: null };
  }
  try {
    const data = JSON.parse(fs.readFileSync(checkpointPath, 'utf-8')) as CheckpointData;
    return { data };
  } catch (err: any) {
    return { data: null, error: err?.message || 'Failed to parse checkpoint' };
  }
}

export async function getStatus(vaultPath: string): Promise<VaultStatus> {
  if (!hasQmd()) {
    throw new QmdUnavailableError();
  }

  const vault = new ClawVault(path.resolve(vaultPath));
  await vault.load();
  const stats = await vault.stats();
  const linkScan = scanVaultLinks(vault.getPath());

  const issues: string[] = [];
  const checkpointInfo = loadCheckpoint(vault.getPath());
  const checkpoint = checkpointInfo.data;

  if (checkpointInfo.error) {
    issues.push(`Checkpoint parse error: ${checkpointInfo.error}`);
  }

  const checkpointStatus: VaultStatus['checkpoint'] = {
    exists: Boolean(checkpoint),
    timestamp: checkpoint?.timestamp,
    age: checkpoint?.timestamp
      ? formatAge(Date.now() - new Date(checkpoint.timestamp).getTime())
      : undefined,
    sessionKey: checkpoint?.sessionKey,
    model: checkpoint?.model,
    tokenEstimate: checkpoint?.tokenEstimate
  };

  if (!checkpointStatus.exists) {
    issues.push('No checkpoint found');
  }

  const dirtyFlagPath = path.join(vault.getPath(), CLAWVAULT_DIR, DIRTY_DEATH_FLAG);
  if (fs.existsSync(dirtyFlagPath)) {
    issues.push('Dirty death flag is set');
  }

  const qmdCollection = vault.getQmdCollection();
  const qmdRoot = vault.getQmdRoot();
  let qmdIndexStatus: VaultStatus['qmd']['indexStatus'] = 'missing';
  let qmdError: string | undefined;
  try {
    qmdIndexStatus = getQmdIndexStatus(qmdCollection, qmdRoot);
    if (qmdIndexStatus !== 'present') {
      issues.push(`qmd collection ${qmdIndexStatus.replace('-', ' ')}`);
    }
  } catch (err: any) {
    qmdError = err?.message || 'Failed to check qmd index';
    issues.push(`qmd status error: ${qmdError}`);
  }

  let gitStatus: VaultStatus['git'] | undefined;
  const gitRoot = findGitRoot(vault.getPath());
  if (gitRoot) {
    try {
      const gitInfo = getGitStatus(gitRoot);
      gitStatus = { repoRoot: gitRoot, ...gitInfo };
      if (!gitInfo.clean) {
        issues.push(`Uncommitted changes: ${gitInfo.dirtyCount}`);
      }
    } catch (err: any) {
      issues.push(`Git status error: ${err?.message || 'unknown error'}`);
    }
  }

  return {
    vaultName: vault.getName(),
    vaultPath: vault.getPath(),
    health: issues.length === 0 ? 'ok' : 'warning',
    issues,
    checkpoint: checkpointStatus,
    qmd: {
      collection: qmdCollection,
      root: qmdRoot,
      indexStatus: qmdIndexStatus,
      error: qmdError
    },
    git: gitStatus,
    links: {
      total: linkScan.linkCount,
      orphans: linkScan.orphans.length
    },
    documents: stats.documents,
    categories: stats.categories
  };
}

export function formatStatus(status: VaultStatus): string {
  let output = 'ClawVault Status\n';
  output += '-'.repeat(40) + '\n';
  output += `Vault: ${status.vaultName}\n`;
  output += `Path: ${status.vaultPath}\n`;
  output += `Health: ${status.health}\n`;
  if (status.issues.length > 0) {
    output += `Issues: ${status.issues.join('; ')}\n`;
  } else {
    output += 'Issues: none\n';
  }

  output += '\nCheckpoint:\n';
  if (!status.checkpoint.exists) {
    output += '  - none\n';
  } else {
    output += `  - Timestamp: ${status.checkpoint.timestamp}\n`;
    if (status.checkpoint.age) {
      output += `  - Age: ${status.checkpoint.age}\n`;
    }
    if (status.checkpoint.sessionKey) {
      output += `  - Session key: ${status.checkpoint.sessionKey}\n`;
    }
    if (status.checkpoint.model) {
      output += `  - Model: ${status.checkpoint.model}\n`;
    }
    if (status.checkpoint.tokenEstimate !== undefined) {
      output += `  - Token estimate: ${status.checkpoint.tokenEstimate}\n`;
    }
  }

  output += '\nqmd:\n';
  output += `  - Collection: ${status.qmd.collection}\n`;
  output += `  - Root: ${status.qmd.root}\n`;
  output += `  - Index: ${status.qmd.indexStatus}\n`;
  if (status.qmd.error) {
    output += `  - Error: ${status.qmd.error}\n`;
  }

  if (status.git) {
    output += '\nGit:\n';
    output += `  - Repo: ${status.git.repoRoot}\n`;
    output += `  - Status: ${status.git.clean ? 'clean' : 'dirty'} (${status.git.dirtyCount} change(s))\n`;
  }

  output += '\nLinks:\n';
  output += `  - Total: ${status.links.total}\n`;
  if (status.links.orphans > 0) {
    output += `  - Orphans: ${status.links.orphans}\n`;
  }

  output += '\nDocuments:\n';
  output += `  - Total: ${status.documents}\n`;
  output += '  - By category:\n';
  for (const [category, count] of Object.entries(status.categories)) {
    output += `    * ${category}: ${count}\n`;
  }

  output += '-'.repeat(40) + '\n';
  return output;
}

export async function statusCommand(
  vaultPath: string,
  options: { json?: boolean } = {}
): Promise<void> {
  const status = await getStatus(vaultPath);
  if (options.json) {
    console.log(JSON.stringify(status, null, 2));
    return;
  }
  console.log(formatStatus(status));
}
```

### src/commands/template.test.ts

```typescript
import { afterEach, describe, expect, it } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { addTemplate, createFromTemplate, listTemplates } from './template.js';

const tempDirs: string[] = [];

function makeTempDir(prefix: string): string {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), prefix));
  tempDirs.push(dir);
  return dir;
}

afterEach(() => {
  while (tempDirs.length > 0) {
    const dir = tempDirs.pop();
    if (dir) {
      fs.rmSync(dir, { recursive: true, force: true });
    }
  }
});

describe('template command', () => {
  it('lists templates and creates a file from a custom template', () => {
    const vaultDir = makeTempDir('clawvault-template-vault-');
    const templatesDir = path.join(vaultDir, 'templates');
    fs.mkdirSync(templatesDir, { recursive: true });
    fs.writeFileSync(
      path.join(templatesDir, 'custom.md'),
      `---
title: "{{title}}"
date: {{date}}
type: {{type}}
---
# {{title}}
`
    );

    const builtinDir = makeTempDir('clawvault-template-builtin-');
    fs.writeFileSync(path.join(builtinDir, 'builtin.md'), '# Builtin');

    const names = listTemplates({ vaultPath: vaultDir, builtinDir });
    expect(names).toEqual(expect.arrayContaining(['custom', 'builtin']));

    const outputDir = makeTempDir('clawvault-template-out-');
    const result = createFromTemplate('custom', {
      vaultPath: vaultDir,
      builtinDir,
      cwd: outputDir,
      title: 'Alpha Plan',
      type: 'custom'
    });

    expect(result.outputPath).toBe(path.join(outputDir, 'alpha-plan.md'));
    const content = fs.readFileSync(result.outputPath, 'utf-8');
    expect(content).toContain('Alpha Plan');
    expect(content).not.toContain('{{title}}');
  });

  it('adds a template to the vault templates folder', () => {
    const vaultDir = makeTempDir('clawvault-template-vault-');
    const sourceDir = makeTempDir('clawvault-template-src-');
    const sourcePath = path.join(sourceDir, 'source.md');
    fs.writeFileSync(sourcePath, '# Custom Template');

    const result = addTemplate(sourcePath, { vaultPath: vaultDir, name: 'added' });
    const saved = fs.readFileSync(result.templatePath, 'utf-8');
    expect(saved).toBe('# Custom Template');
  });
});
```

### src/commands/template.ts

```typescript
import * as fs from 'fs';
import * as path from 'path';
import { fileURLToPath } from 'url';
import { buildTemplateVariables, renderTemplate, TemplateVariables } from '../lib/template-engine.js';

const VAULT_CONFIG_FILE = '.clawvault.json';
const TEMPLATE_EXTENSION = '.md';

export interface TemplateCommandContext {
  vaultPath?: string;
  cwd?: string;
  builtinDir?: string;
}

export interface TemplateCreateOptions extends TemplateCommandContext {
  title?: string;
  type?: string;
}

export interface TemplateAddOptions extends TemplateCommandContext {
  name: string;
  overwrite?: boolean;
}

function resolveBuiltinTemplatesDir(override?: string): string | null {
  if (override) {
    const resolved = path.resolve(override);
    return fs.existsSync(resolved) ? resolved : null;
  }

  const moduleDir = path.dirname(fileURLToPath(import.meta.url));
  const candidates = [
    path.resolve(moduleDir, '../templates'),
    path.resolve(moduleDir, '../../templates')
  ];

  for (const candidate of candidates) {
    if (fs.existsSync(candidate) && fs.statSync(candidate).isDirectory()) {
      return candidate;
    }
  }

  return null;
}

function findVaultRoot(start: string): string | null {
  let current = path.resolve(start);
  while (true) {
    if (fs.existsSync(path.join(current, VAULT_CONFIG_FILE))) {
      return current;
    }
    const parent = path.dirname(current);
    if (parent === current) return null;
    current = parent;
  }
}

function resolveVaultPath(options: TemplateCommandContext): string | null {
  if (options.vaultPath) {
    return path.resolve(options.vaultPath);
  }

  const envPath = process.env.CLAWVAULT_PATH;
  if (envPath) {
    return path.resolve(envPath);
  }

  const cwd = options.cwd ?? process.cwd();
  return findVaultRoot(cwd);
}

function normalizeTemplateName(name: string): string {
  const base = path.basename(name, path.extname(name));
  return base.trim();
}

function slugify(text: string): string {
  return text
    .toLowerCase()
    .replace(/[^\w\s-]/g, '')
    .replace(/\s+/g, '-')
    .replace(/-+/g, '-')
    .trim();
}

function listTemplateFiles(dir: string, ignore?: Set<string>): Map<string, string> {
  const entries = new Map<string, string>();
  if (!fs.existsSync(dir)) return entries;

  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (!entry.isFile() || !entry.name.endsWith(TEMPLATE_EXTENSION)) continue;
    const name = normalizeTemplateName(entry.name);
    if (!name) continue;
    if (ignore?.has(name)) continue;
    entries.set(name, path.join(dir, entry.name));
  }

  return entries;
}

function buildTemplateIndex(options: TemplateCommandContext): Map<string, string> {
  const index = new Map<string, string>();
  const builtinDir = resolveBuiltinTemplatesDir(options.builtinDir);
  if (builtinDir) {
    const ignore = new Set(['daily']);
    for (const [name, filePath] of listTemplateFiles(builtinDir, ignore)) {
      index.set(name, filePath);
    }
  }

  const vaultPath = resolveVaultPath(options);
  if (vaultPath) {
    const vaultTemplatesDir = path.join(vaultPath, 'templates');
    for (const [name, filePath] of listTemplateFiles(vaultTemplatesDir)) {
      index.set(name, filePath);
    }
  }

  return index;
}

export function listTemplates(options: TemplateCommandContext = {}): string[] {
  const index = buildTemplateIndex(options);
  return [...index.keys()].sort();
}

export function createFromTemplate(
  name: string,
  options: TemplateCreateOptions = {}
): { outputPath: string; templatePath: string; variables: TemplateVariables } {
  const templateName = normalizeTemplateName(name);
  if (!templateName) {
    throw new Error('Template name is required.');
  }

  const index = buildTemplateIndex(options);
  const templatePath = index.get(templateName);
  if (!templatePath) {
    const available = [...index.keys()].sort();
    const hint = available.length > 0 ? ` Available: ${available.join(', ')}` : '';
    throw new Error(`Template not found: ${templateName}.${hint}`);
  }

  const raw = fs.readFileSync(templatePath, 'utf-8');
  const now = new Date();
  const date = now.toISOString().split('T')[0];
  const type = options.type ?? templateName;
  const title = options.title ?? `${type} ${date}`.trim();

  const variables = buildTemplateVariables({ title, type, date }, now);
  const rendered = renderTemplate(raw, variables);

  const cwd = options.cwd ?? process.cwd();
  const slug = slugify(title) || slugify(templateName) || `template-${date}`;
  const outputPath = path.join(cwd, `${slug}${TEMPLATE_EXTENSION}`);

  if (fs.existsSync(outputPath)) {
    throw new Error(`File already exists: ${outputPath}`);
  }

  fs.writeFileSync(outputPath, rendered);
  return { outputPath, templatePath, variables };
}

export function addTemplate(
  file: string,
  options: TemplateAddOptions
): { templatePath: string; name: string } {
  const name = normalizeTemplateName(options.name);
  if (!name) {
    throw new Error('Template name is required.');
  }

  const vaultPath = resolveVaultPath(options);
  if (!vaultPath) {
    throw new Error('No vault found. Set CLAWVAULT_PATH or use --vault.');
  }

  const cwd = options.cwd ?? process.cwd();
  const sourcePath = path.resolve(cwd, file);
  if (!fs.existsSync(sourcePath) || !fs.statSync(sourcePath).isFile()) {
    throw new Error(`Template file not found: ${sourcePath}`);
  }

  const templatesDir = path.join(vaultPath, 'templates');
  fs.mkdirSync(templatesDir, { recursive: true });

  const targetPath = path.join(templatesDir, `${name}${TEMPLATE_EXTENSION}`);
  if (fs.existsSync(targetPath) && !options.overwrite) {
    throw new Error(`Template already exists: ${targetPath}`);
  }

  fs.copyFileSync(sourcePath, targetPath);
  return { templatePath: targetPath, name };
}
```

### src/commands/wake.ts

```typescript
import * as path from 'path';
import { ClawVault } from '../lib/vault.js';
import type { SessionRecap } from '../types.js';
import { clearDirtyFlag } from './checkpoint.js';
import { recover, type RecoveryInfo } from './recover.js';

export interface WakeOptions {
  vaultPath: string;
  handoffLimit?: number;
  brief?: boolean;
}

export interface WakeResult {
  recovery: RecoveryInfo;
  recap: SessionRecap;
  recapMarkdown: string;
  summary: string;
}

const DEFAULT_HANDOFF_LIMIT = 3;

function formatSummaryItems(items: string[], maxItems: number = 2): string {
  const cleaned = items.map(item => item.trim()).filter(Boolean);
  if (cleaned.length === 0) return '';
  if (cleaned.length <= maxItems) return cleaned.join(', ');
  return `${cleaned.slice(0, maxItems).join(', ')} +${cleaned.length - maxItems} more`;
}

export function buildWakeSummary(recovery: RecoveryInfo, recap: SessionRecap): string {
  if (recovery.checkpoint?.workingOn) {
    return recovery.checkpoint.workingOn;
  }

  const latestHandoff = recap.recentHandoffs[0];
  if (latestHandoff?.workingOn?.length) {
    return formatSummaryItems(latestHandoff.workingOn);
  }

  if (recap.activeProjects.length > 0) {
    return formatSummaryItems(recap.activeProjects);
  }

  return 'No recent work summary found.';
}

export async function wake(options: WakeOptions): Promise<WakeResult> {
  const vaultPath = path.resolve(options.vaultPath);
  const recovery = await recover(vaultPath, { clearFlag: true });
  await clearDirtyFlag(vaultPath);

  const vault = new ClawVault(vaultPath);
  await vault.load();
  const recap = await vault.generateRecap({
    handoffLimit: options.handoffLimit ?? DEFAULT_HANDOFF_LIMIT,
    brief: options.brief ?? true
  });
  const summary = buildWakeSummary(recovery, recap);
  const recapMarkdown = vault.formatRecap(recap, { brief: options.brief ?? true });

  return {
    recovery,
    recap,
    recapMarkdown,
    summary
  };
}
```

### src/index.ts

```typescript
/**
 * ClawVault 🐘 — An Elephant Never Forgets
 * 
 * Structured memory system for AI agents with Obsidian-compatible markdown
 * and embedded semantic search.
 * 
 * @example
 * ```typescript
 * import { ClawVault, createVault, findVault } from 'clawvault';
 * 
 * // Create a new vault
 * const vault = await createVault('./my-memory');
 * 
 * // Store a memory
 * await vault.store({
 *   category: 'decisions',
 *   title: 'Use ClawVault',
 *   content: 'Decided to use ClawVault for memory management.'
 * });
 * 
 * // Search memories
 * const results = await vault.find('memory management');
 * console.log(results);
 * ```
 */

import * as fs from 'fs';

// Core exports
export { ClawVault, createVault, findVault } from './lib/vault.js';
export { setupCommand } from './commands/setup.js';
export {
  SearchEngine,
  extractWikiLinks,
  extractTags,
  hasQmd,
  qmdUpdate,
  qmdEmbed,
  QmdUnavailableError,
  QMD_INSTALL_COMMAND,
  QMD_INSTALL_URL
} from './lib/search.js';

export {
  renderTemplate,
  buildTemplateVariables
} from './lib/template-engine.js';
export type { TemplateVariables } from './lib/template-engine.js';

// Type exports
export type {
  VaultConfig,
  VaultMeta,
  Document,
  SearchResult,
  SearchOptions,
  StoreOptions,
  SyncOptions,
  SyncResult,
  Category,
  MemoryType,
  HandoffDocument,
  SessionRecap
} from './types.js';

export { DEFAULT_CATEGORIES, DEFAULT_CONFIG, MEMORY_TYPES, TYPE_TO_CATEGORY } from './types.js';

// Version
function readPackageVersion(): string {
  try {
    const pkgUrl = new URL('../package.json', import.meta.url);
    const pkg = JSON.parse(fs.readFileSync(pkgUrl, 'utf-8')) as { version?: string };
    return pkg.version ?? '0.0.0';
  } catch {
    return '0.0.0';
  }
}

export const VERSION = readPackageVersion();
```

### src/lib/auto-linker.ts

```typescript
import { EntityIndex, getSortedAliases } from './entity-index.js';

interface ProtectedRange {
  start: number;
  end: number;
}

/**
 * Find all protected ranges in the content that should not be linked:
 * - Frontmatter (--- blocks)
 * - Code blocks (``` or ~~~)
 * - Inline code (`)
 * - Existing wiki links ([[...]])
 * - URLs
 */
function findProtectedRanges(content: string): ProtectedRange[] {
  const ranges: ProtectedRange[] = [];
  
  // Frontmatter (must be at start)
  const fmMatch = content.match(/^---\n[\s\S]*?\n---/);
  if (fmMatch) {
    ranges.push({ start: 0, end: fmMatch[0].length });
  }
  
  // Code blocks
  const codeBlockRegex = /```[\s\S]*?```|~~~[\s\S]*?~~~/g;
  let match;
  while ((match = codeBlockRegex.exec(content)) !== null) {
    ranges.push({ start: match.index, end: match.index + match[0].length });
  }
  
  // Inline code
  const inlineCodeRegex = /`[^`]+`/g;
  while ((match = inlineCodeRegex.exec(content)) !== null) {
    ranges.push({ start: match.index, end: match.index + match[0].length });
  }
  
  // Existing wiki links
  const wikiLinkRegex = /\[\[[^\]]+\]\]/g;
  while ((match = wikiLinkRegex.exec(content)) !== null) {
    ranges.push({ start: match.index, end: match.index + match[0].length });
  }
  
  // URLs
  const urlRegex = /https?:\/\/[^\s)>\]]+/g;
  while ((match = urlRegex.exec(content)) !== null) {
    ranges.push({ start: match.index, end: match.index + match[0].length });
  }
  
  return ranges;
}

/**
 * Check if a position is within any protected range
 */
function isProtected(pos: number, ranges: ProtectedRange[]): boolean {
  return ranges.some(r => pos >= r.start && pos < r.end);
}

function createLineLookup(content: string): (pos: number) => number {
  const lines = content.split('\n');
  let charPos = 0;
  const lineStarts: number[] = [];
  for (const line of lines) {
    lineStarts.push(charPos);
    charPos += line.length + 1;
  }

  return (pos: number) => {
    for (let i = lineStarts.length - 1; i >= 0; i--) {
      if (pos >= lineStarts[i]) return i + 1;
    }
    return 1;
  };
}

/**
 * Auto-link entities in markdown content.
 * Only links first occurrence of each entity.
 * Skips protected ranges (frontmatter, code, existing links, URLs).
 */
export function autoLink(content: string, index: EntityIndex): string {
  const protectedRanges = findProtectedRanges(content);
  const sortedAliases = getSortedAliases(index);
  const linkedEntities = new Set<string>();
  
  let result = content;
  let offset = 0;  // Track position shifts from replacements
  
  for (const { alias, path } of sortedAliases) {
    // Skip if we already linked this entity
    if (linkedEntities.has(path)) continue;
    
    // Create word-boundary regex (case-insensitive)
    const escapedAlias = alias.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const regex = new RegExp(`\\b${escapedAlias}\\b`, 'gi');
    
    let match;
    while ((match = regex.exec(content)) !== null) {
      const originalPos = match.index;
      const adjustedPos = originalPos + offset;
      
      // Check if this position is protected in the ORIGINAL content
      if (isProtected(originalPos, protectedRanges)) continue;
      
      // Check if already inside a link in current result
      const beforeMatch = result.substring(0, adjustedPos);
      const openBrackets = (beforeMatch.match(/\[\[/g) || []).length;
      const closeBrackets = (beforeMatch.match(/\]\]/g) || []).length;
      if (openBrackets > closeBrackets) continue;
      
      // Found a valid match - replace it
      const originalText = match[0];
      const replacement = originalText.toLowerCase() === path.split('/').pop()?.toLowerCase()
        ? `[[${path}]]`
        : `[[${path}|${originalText}]]`;
      
      result = result.substring(0, adjustedPos) + replacement + result.substring(adjustedPos + originalText.length);
      offset += replacement.length - originalText.length;
      
      linkedEntities.add(path);
      break;  // Only link first occurrence
    }
  }
  
  return result;
}

/**
 * Show what would be linked (dry run)
 */
export function dryRunLink(content: string, index: EntityIndex): Array<{ alias: string; path: string; line: number }> {
  const protectedRanges = findProtectedRanges(content);
  const sortedAliases = getSortedAliases(index);
  const linkedEntities = new Set<string>();
  const matches: Array<{ alias: string; path: string; line: number }> = [];
  const getLineNumber = createLineLookup(content);
  
  for (const { alias, path } of sortedAliases) {
    if (linkedEntities.has(path)) continue;
    
    const escapedAlias = alias.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const regex = new RegExp(`\\b${escapedAlias}\\b`, 'gi');
    
    let match;
    while ((match = regex.exec(content)) !== null) {
      if (isProtected(match.index, protectedRanges)) continue;
      
      matches.push({
        alias: match[0],
        path,
        line: getLineNumber(match.index)
      });
      linkedEntities.add(path);
      break;
    }
  }
  
  return matches;
}

/**
 * Find unlinked mentions of entities (suggested links).
 */
export function findUnlinkedMentions(
  content: string,
  index: EntityIndex
): Array<{ alias: string; path: string; line: number }> {
  const protectedRanges = findProtectedRanges(content);
  const sortedAliases = getSortedAliases(index);
  const matches: Array<{ alias: string; path: string; line: number }> = [];
  const seen = new Set<string>();
  const getLineNumber = createLineLookup(content);

  for (const { alias, path } of sortedAliases) {
    if (seen.has(path)) continue;

    const escapedAlias = alias.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const regex = new RegExp(`\\b${escapedAlias}\\b`, 'gi');

    let match;
    while ((match = regex.exec(content)) !== null) {
      if (isProtected(match.index, protectedRanges)) continue;

      matches.push({
        alias: match[0],
        path,
        line: getLineNumber(match.index)
      });
      seen.add(path);
      break;
    }
  }

  return matches;
}
```

### src/lib/backlinks.test.ts

```typescript
import { afterEach, describe, expect, it } from 'vitest';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { readBacklinksIndex, scanVaultLinks, writeBacklinksIndex } from './backlinks.js';

function makeTempVaultDir(): string {
  return fs.mkdtempSync(path.join(os.tmpdir(), 'clawvault-backlinks-'));
}

function writeFile(root: string, relative: string, content: string): void {
  const filePath = path.join(root, relative);
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
  fs.writeFileSync(filePath, content);
}

describe('backlinks scan', () => {
  it('builds backlinks and orphans', () => {
    const vaultPath = makeTempVaultDir();
    try {
      writeFile(vaultPath, 'people/alice.md', '# Alice');
      writeFile(vaultPath, 'projects/proj-x.md', '# Project X');
      writeFile(
        vaultPath,
        'notes/a.md',
        'Meeting with [[people/alice]] about [[projects/proj-x|Project X]].'
      );
      writeFile(vaultPath, 'notes/b.md', 'Follow up with [[people/alice]] and [[unknown]].');

      const result = scanVaultLinks(vaultPath);
      expect(result.linkCount).toBe(4);
      expect(result.backlinks.get('people/alice')).toEqual(['notes/a', 'notes/b']);
      expect(result.backlinks.get('projects/proj-x')).toEqual(['notes/a']);
      expect(result.orphans).toEqual([{ source: 'notes/b', target: 'unknown' }]);
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });

  it('writes and reads backlinks index', () => {
    const vaultPath = makeTempVaultDir();
    try {
      writeFile(vaultPath, 'people/alice.md', '# Alice');
      writeFile(vaultPath, 'notes/a.md', 'See [[people/alice]].');

      const result = scanVaultLinks(vaultPath);
      writeBacklinksIndex(vaultPath, result.backlinks);

      const loaded = readBacklinksIndex(vaultPath);
      expect(loaded).not.toBeNull();
      expect(loaded?.get('people/alice')).toEqual(['notes/a']);
    } finally {
      fs.rmSync(vaultPath, { recursive: true, force: true });
    }
  });
});
```

### src/lib/backlinks.ts

```typescript
import * as fs from 'fs';
import * as path from 'path';
import { buildEntityIndex, type EntityIndex } from './entity-index.js';

const CLAWVAULT_DIR = '.clawvault';
const BACKLINKS_FILE = 'backlinks.json';
const WIKI_LINK_REGEX = /\[\[([^\]]+)\]\]/g;

export interface BacklinksScanResult {
  backlinks: Map<string, string[]>;
  orphans: Array<{ source: string; target: string }>;
  linkCount: number;
}

function ensureClawvaultDir(vaultPath: string): string {
  const dir = path.join(vaultPath, CLAWVAULT_DIR);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  return dir;
}

function toVaultId(vaultPath: string, filePath: string): string {
  const relative = path.relative(vaultPath, filePath).replace(/\.md$/, '');
  return relative.split(path.sep).join('/');
}

function normalizeLinkTarget(raw: string): string {
  let target = raw.trim();
  if (!target) return '';
  if (target.startsWith('[[') && target.endsWith(']]')) {
    target = target.slice(2, -2);
  }
  const pipeIndex = target.indexOf('|');
  if (pipeIndex !== -1) {
    target = target.slice(0, pipeIndex);
  }
  if (target.startsWith('#')) return '';
  const hashIndex = target.indexOf('#');
  if (hashIndex !== -1) {
    target = target.slice(0, hashIndex);
  }
  target = target.trim();
  if (!target) return '';
  if (target.endsWith('.md')) {
    target = target.slice(0, -3);
  }
  if (target.startsWith('/')) {
    target = target.slice(1);
  }
  return target.replace(/\\/g, '/');
}

function listMarkdownFiles(vaultPath: string): string[] {
  const files: string[] = [];
  const skipDirs = new Set(['archive', 'templates', 'node_modules']);

  function walk(dir: string): void {
    const entries = fs.readdirSync(dir, { withFileTypes: true });
    for (const entry of entries) {
      const fullPath = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        if (entry.name.startsWith('.') || skipDirs.has(entry.name)) continue;
        walk(fullPath);
      } else if (entry.isFile() && entry.name.endsWith('.md')) {
        files.push(fullPath);
      }
    }
  }

  walk(vaultPath);
  return files;
}

function buildKnownIds(vaultPath: string, files: string[]): {
  ids: Set<string>;
  idsLower: Map<string, string>;
} {
  const ids = new Set<string>();
  const idsLower = new Map<string, string>();

  for (const file of files) {
    const id = toVaultId(vaultPath, file);
    ids.add(id);
    const lower = id.toLowerCase();
    if (!idsLower.has(lower)) {
      idsLower.set(lower, id);
    }
  }

  return { ids, idsLower };
}

function resolveTarget(
  target: string,
  known: { ids: Set<string>; idsLower: Map<string, string> },
  entityIndex?: EntityIndex
): string | null {
  if (!target) return null;
  if (known.ids.has(target)) return target;
  const lower = target.toLowerCase();
  if (known.idsLower.has(lower)) return known.idsLower.get(lower)!;
  if (entityIndex?.entries.has(lower)) return entityIndex.entries.get(lower)!;
  return null;
}

export function scanVaultLinks(
  vaultPath: string,
  options: { entityIndex?: EntityIndex } = {}
): BacklinksScanResult {
  const files = listMarkdownFiles(vaultPath);
  const known = buildKnownIds(vaultPath, files);
  const entityIndex = options.entityIndex ?? buildEntityIndex(vaultPath);

  const backlinks = new Map<string, Set<string>>();
  const orphans: Array<{ source: string; target: string }> = [];
  let linkCount = 0;

  for (const file of files) {
    const sourceId = toVaultId(vaultPath, file);
    const content = fs.readFileSync(file, 'utf-8');
    const matches = content.match(WIKI_LINK_REGEX) || [];
    linkCount += matches.length;

    for (const match of matches) {
      const target = normalizeLinkTarget(match);
      if (!target) continue;
      const resolved = resolveTarget(target, known, entityIndex);
      if (!resolved) {
        orphans.push({ source: sourceId, target });
        continue;
      }
      if (!backlinks.has(resolved)) {
        backlinks.set(resolved, new Set());
      }
      backlinks.get(resolved)!.add(sourceId);
    }
  }

  const backlinksMap = new Map<string, string[]>();
  for (const [target, sources] of backlinks) {
    backlinksMap.set(target, [...sources].sort());
  }

  return { backlinks: backlinksMap, orphans, linkCount };
}

export function writeBacklinksIndex(vaultPath: string, backlinks: Map<string, string[]>): void {
  const dir = ensureClawvaultDir(vaultPath);
  const output: Record<string, string[]> = {};

  const targets = [...backlinks.keys()].sort();
  for (const target of targets) {
    const sources = backlinks.get(target) || [];
    output[target] = [...new Set(sources)].sort();
  }

  fs.writeFileSync(path.join(dir, BACKLINKS_FILE), JSON.stringify(output, null, 2));
}

export function readBacklinksIndex(vaultPath: string): Map<string, string[]> | null {
  const filePath = path.join(vaultPath, CLAWVAULT_DIR, BACKLINKS_FILE);
  if (!fs.existsSync(filePath)) return null;
  try {
    const raw = JSON.parse(fs.readFileSync(filePath, 'utf-8')) as Record<string, string[]>;
    const map = new Map<string, string[]>();
    for (const [target, sources] of Object.entries(raw)) {
      if (Array.isArray(sources)) {
        map.set(target, sources);
      }
    }
    return map;
  } catch {
    return null;
  }
}

export function rebuildBacklinksIndex(
  vaultPath: string,
  options: { entityIndex?: EntityIndex } = {}
): BacklinksScanResult {
  const result = scanVaultLinks(vaultPath, options);
  writeBacklinksIndex(vaultPath, result.backlinks);
  return result;
}
```

### src/lib/config.ts

```typescript
import * as path from 'path';

/**
 * Get the vault path from CLAWVAULT_PATH env var or throw
 */
export function getVaultPath(): string {
  const vaultPath = process.env.CLAWVAULT_PATH;
  if (!vaultPath) {
    throw new Error('CLAWVAULT_PATH environment variable not set');
  }
  return path.resolve(vaultPath);
}
```

### src/lib/entity-index.ts

```typescript
import * as fs from 'fs';
import * as path from 'path';
import matter from 'gray-matter';

export interface EntityEntry {
  path: string;      // Relative path without .md (e.g., "people/pedro")
  aliases: string[]; // All names that link to this entity
}

export interface EntityIndex {
  entries: Map<string, string>;  // lowercase alias -> path
  byPath: Map<string, EntityEntry>;
}

/**
 * Build an entity index from all markdown files in the vault.
 * Extracts linkable names from:
 * - Filename (without .md)
 * - Frontmatter `title` field
 * - Frontmatter `aliases` array
 */
export function buildEntityIndex(vaultPath: string): EntityIndex {
  const entries = new Map<string, string>();
  const byPath = new Map<string, EntityEntry>();
  
  // Folders to scan for entities
  const entityFolders = ['people', 'projects', 'agents', 'lessons', 'decisions', 'commitments'];
  
  for (const folder of entityFolders) {
    const folderPath = path.join(vaultPath, folder);
    if (!fs.existsSync(folderPath)) continue;
    
    const files = fs.readdirSync(folderPath).filter(f => f.endsWith('.md'));
    
    for (const file of files) {
      const filePath = path.join(folderPath, file);
      const content = fs.readFileSync(filePath, 'utf-8');
      const { data: frontmatter } = matter(content);
      
      const relativePath = `${folder}/${file.replace('.md', '')}`;
      const baseName = file.replace('.md', '');
      
      const aliases: string[] = [baseName];
      
      // Add title if different from filename
      if (frontmatter.title && frontmatter.title.toLowerCase() !== baseName.toLowerCase()) {
        aliases.push(frontmatter.title);
      }
      
      // Add explicit aliases
      if (Array.isArray(frontmatter.aliases)) {
        aliases.push(...frontmatter.aliases);
      }
      
      // Register all aliases
      for (const alias of aliases) {
        const key = alias.toLowerCase();
        if (!entries.has(key)) {
          entries.set(key, relativePath);
        }
      }
      
      byPath.set(relativePath, { path: relativePath, aliases });
    }
  }
  
  return { entries, byPath };
}

/**
 * Get all entities sorted by alias length (longest first)
 * This ensures "Justin Dukes" is matched before "Justin"
 */
export function getSortedAliases(index: EntityIndex): Array<{ alias: string; path: string }> {
  const result: Array<{ alias: string; path: string }> = [];
  
  for (const [alias, path] of index.entries) {
    result.push({ alias, path });
  }
  
  // Sort by length descending
  result.sort((a, b) => b.alias.length - a.alias.length);
  
  return result;
}
```

### src/lib/search.test.ts

```typescript
import { afterEach, describe, expect, it, vi } from 'vitest';

const { execFileSyncMock, spawnSyncMock } = vi.hoisted(() => ({
  execFileSyncMock: vi.fn(),
  spawnSyncMock: vi.fn()
}));

vi.mock('child_process', () => ({
  execFileSync: execFileSyncMock,
  spawnSync: spawnSyncMock
}));

async function loadSearchModule() {
  vi.resetModules();
  return await import('./search.js');
}

afterEach(() => {
  vi.clearAllMocks();
});

describe('search qmd dependency', () => {
  it('returns false when qmd is not available', async () => {
    spawnSyncMock.mockReturnValue({ error: new Error('missing') });
    const { hasQmd } = await loadSearchModule();
    expect(hasQmd()).toBe(false);
  });

  it('throws when searching without qmd installed', async () => {
    spawnSyncMock.mockReturnValue({ error: new Error('missing') });
    const { SearchEngine, QmdUnavailableError } = await loadSearchModule();
    const engine = new SearchEngine();
    expect(() => engine.search('hello')).toThrow(QmdUnavailableError);
  });

  it('converts qmd results and applies filters', async () => {
    spawnSyncMock.mockReturnValue({ error: undefined });
    execFileSyncMock.mockReturnValue(
      JSON.stringify([
        {
          docid: '1',
          score: 10,
          file: 'qmd://vault/projects/demo.md',
          title: 'Demo',
          snippet: '@@ -1,2 @@ (1 before, 2 after)\nLine1\nLine2\nLine3\nLine4'
        },
        {
          docid: '2',
          score: 5,
          file: 'qmd://vault/notes/other.md',
          title: 'Other',
          snippet: 'Other snippet'
        }
      ])
    );

    const { SearchEngine } = await loadSearchModule();
    const engine = new SearchEngine();
    engine.setCollection('vault');
    engine.setVaultPath('/vault');
    engine.setCollectionRoot('/vault');
    engine.addDocument({
      id: 'projects/demo',
      path: '/vault/projects/demo.md',
      category: 'projects',
      title: 'Demo',
      content: 'content',
      frontmatter: {},
      links: [],
      tags: ['keep'],
      modified: new Date()
    });

    const results = engine.search('hello', {
      tags: ['keep'],
      category: 'projects',
      limit: 5
    });

    expect(results).toHaveLength(1);
    expect(results[0].document.id).toBe('projects/demo');
    expect(results[0].document.path).toBe('/vault/projects/demo.md');
    expect(results[0].score).toBe(1);
    expect(results[0].snippet).not.toContain('@@');
    expect(results[0].snippet).toContain('Line1');
  });

  it('parses qmd output from error streams', async () => {
    spawnSyncMock.mockReturnValue({ error: undefined });
    execFileSyncMock.mockImplementation(() => {
      const err: any = new Error('qmd failed');
      err.stdout =
        'noise\n[{"docid":"1","score":2,"file":"qmd://vault/notes/a.md","title":"A","snippet":"hi"}]';
      throw err;
    });

    const { SearchEngine } = await loadSearchModule();
    const engine = new SearchEngine();
    engine.setCollectionRoot('/vault');
    engine.setVaultPath('/vault');

    const results = engine.search('fallback', { limit: 1 });
    expect(results).toHaveLength(1);
    expect(results[0].document.path).toBe('/vault/notes/a.md');
  });
});
```

### src/lib/search.ts

```typescript
/**
 * ClawVault Search Engine - qmd Backend
 * Uses qmd CLI for BM25 and vector search
 */

import { execFileSync, spawnSync } from 'child_process';
import * as path from 'path';
import { Document, SearchResult, SearchOptions } from '../types.js';

export const QMD_INSTALL_URL = 'https://github.com/tobi/qmd';
export const QMD_INSTALL_COMMAND = 'bun install -g github:tobi/qmd';
const QMD_NOT_INSTALLED_MESSAGE = `ClawVault requires qmd. Install: ${QMD_INSTALL_COMMAND}`;

export class QmdUnavailableError extends Error {
  constructor(message: string = QMD_NOT_INSTALLED_MESSAGE) {
    super(message);
    this.name = 'QmdUnavailableError';
  }
}

/**
 * QMD search result format
 */
interface QmdResult {
  docid: string;
  score: number;
  file: string;
  title: string;
  snippet: string;
}

function ensureJsonArgs(args: string[]): string[] {
  return args.includes('--json') ? args : [...args, '--json'];
}

function tryParseJson(raw: string): unknown | null {
  try {
    return JSON.parse(raw);
  } catch {
    return null;
  }
}

function extractJsonPayload(raw: string): string | null {
  const start = raw.search(/[\[{]/);
  if (start === -1) return null;
  const end = Math.max(raw.lastIndexOf(']'), raw.lastIndexOf('}'));
  if (end <= start) return null;
  return raw.slice(start, end + 1);
}

function parseQmdOutput(raw: string): QmdResult[] {
  const trimmed = raw.trim();
  if (!trimmed) return [];

  const direct = tryParseJson(trimmed);
  const extracted = direct ? null : extractJsonPayload(trimmed);
  const parsed = direct ?? (extracted ? tryParseJson(extracted) : null);

  if (!parsed) {
    throw new Error('qmd returned non-JSON output. Ensure qmd supports --json.');
  }

  if (Array.isArray(parsed)) {
    return parsed as QmdResult[];
  }

  if (parsed && typeof parsed === 'object') {
    const candidate = (parsed as { results?: unknown; items?: unknown; data?: unknown; }).results
      ?? (parsed as { results?: unknown; items?: unknown; data?: unknown; }).items
      ?? (parsed as { results?: unknown; items?: unknown; data?: unknown; }).data;

    if (Array.isArray(candidate)) {
      return candidate as QmdResult[];
    }
  }

  throw new Error('qmd returned an unexpected JSON shape.');
}

function ensureQmdAvailable(): void {
  if (!hasQmd()) {
    throw new QmdUnavailableError();
  }
}

/**
 * Execute qmd command and return parsed JSON
 */
function execQmd(args: string[]): QmdResult[] {
  ensureQmdAvailable();
  const finalArgs = ensureJsonArgs(args);

  try {
    const result = execFileSync('qmd', finalArgs, {
      encoding: 'utf-8',
      stdio: ['ignore', 'pipe', 'pipe'],
      maxBuffer: 10 * 1024 * 1024 // 10MB
    });

    return parseQmdOutput(result);
  } catch (err: any) {
    if (err?.code === 'ENOENT') {
      throw new QmdUnavailableError();
    }

    const output = [err?.stdout, err?.stderr].filter(Boolean).join('\n');
    if (output) {
      try {
        return parseQmdOutput(output);
      } catch {
        // Fall through to throw a helpful error
      }
    }

    const message = err?.message ? `qmd failed: ${err.message}` : 'qmd failed';
    throw new Error(message);
  }
}

/**
 * Check if qmd is available
 */
export function hasQmd(): boolean {
  const result = spawnSync('qmd', ['--version'], { stdio: 'ignore' });
  return !result.error;
}

/**
 * Trigger qmd update (reindex)
 */
export function qmdUpdate(collection?: string): void {
  ensureQmdAvailable();
  const args = ['update'];
  if (collection) {
    args.push('-c', collection);
  }
  execFileSync('qmd', args, { stdio: 'inherit' });
}

/**
 * Trigger qmd embed (create/update vector embeddings)
 */
export function qmdEmbed(collection?: string): void {
  ensureQmdAvailable();
  const args = ['embed'];
  if (collection) {
    args.push('-c', collection);
  }
  execFileSync('qmd', args, { stdio: 'inherit' });
}

/**
 * QMD Search Engine - wraps qmd CLI
 */
export class SearchEngine {
  private documents: Map<string, Document> = new Map();
  private collection: string = 'clawvault';
  private vaultPath: string = '';
  private collectionRoot: string = '';

  /**
   * Set the collection name (usually vault name)
   */
  setCollection(name: string): void {
    this.collection = name;
  }

  /**
   * Set the vault path for file resolution
   */
  setVaultPath(vaultPath: string): void {
    this.vaultPath = vaultPath;
  }

  /**
   * Set the collection root for qmd:// URI resolution
   */
  setCollectionRoot(root: string): void {
    this.collectionRoot = path.resolve(root);
  }

  /**
   * Add or update a document in the local cache
   * Note: qmd indexing happens via qmd update command
   */
  addDocument(doc: Document): void {
    this.documents.set(doc.id, doc);
  }

  /**
   * Remove a document from the local cache
   */
  removeDocument(id: string): void {
    this.documents.delete(id);
  }

  /**
   * No-op for qmd - indexing is managed externally
   */
  rebuildIDF(): void {
    // qmd handles this
  }

  /**
   * BM25 search via qmd
   */
  search(query: string, options: SearchOptions = {}): SearchResult[] {
    return this.runQmdQuery('search', query, options);
  }

  /**
   * Vector/semantic search via qmd vsearch
   */
  vsearch(query: string, options: SearchOptions = {}): SearchResult[] {
    return this.runQmdQuery('vsearch', query, options);
  }

  /**
   * Combined search with query expansion (qmd query command)
   */
  query(query: string, options: SearchOptions = {}): SearchResult[] {
    return this.runQmdQuery('query', query, options);
  }

  private runQmdQuery(command: 'search' | 'vsearch' | 'query', query: string, options: SearchOptions): SearchResult[] {
    const {
      limit = 10,
      minScore = 0,
      category,
      tags,
      fullContent = false
    } = options;

    if (!query.trim()) return [];

    const args = [
      command,
      query,
      '-n', String(limit * 2),
      '--json'
    ];

    if (this.collection) {
      args.push('-c', this.collection);
    }

    const qmdResults = execQmd(args);

    return this.convertResults(qmdResults, {
      limit,
      minScore,
      category,
      tags,
      fullContent
    });
  }

  /**
   * Convert qmd results to ClawVault SearchResult format
   */
  private convertResults(
    qmdResults: QmdResult[], 
    options: SearchOptions
  ): SearchResult[] {
    const { limit = 10, minScore = 0, category, tags, fullContent = false } = options;
    
    const results: SearchResult[] = [];
    
    // Normalize scores - qmd uses different scales
    const maxScore = qmdResults[0]?.score || 1;
    
    for (const qr of qmdResults) {
      // Extract file path from qmd:// URI
      const filePath = this.qmdUriToPath(qr.file);
      const relativePath = this.vaultPath 
        ? path.relative(this.vaultPath, filePath)
        : filePath;
      
      // Get document from cache or create minimal one
      const docId = relativePath.replace(/\.md$/, '');
      let doc = this.documents.get(docId);
      
      // Determine category from path
      const parts = relativePath.split(path.sep);
      const docCategory = parts.length > 1 ? parts[0] : 'root';
      
      // Apply category filter
      if (category && docCategory !== category) continue;
      
      // Apply tag filter (only if we have the document cached)
      if (tags && tags.length > 0 && doc) {
        const docTags = new Set(doc.tags);
        if (!tags.some(t => docTags.has(t))) continue;
      }
      
      // Normalize score to 0-1 range
      const normalizedScore = maxScore > 0 ? qr.score / maxScore : 0;
      
      // Apply min score filter
      if (normalizedScore < minScore) continue;
      
      // Create document if not cached
      if (!doc) {
        doc = {
          id: docId,
          path: filePath,
          category: docCategory,
          title: qr.title || path.basename(relativePath, '.md'),
          content: '', // Content loaded separately if needed
          frontmatter: {},
          links: [],
          tags: [],
          modified: new Date()
        };
      }
      
      results.push({
        document: fullContent ? doc : { ...doc, content: '' },
        score: normalizedScore,
        snippet: this.cleanSnippet(qr.snippet),
        matchedTerms: [] // qmd doesn't provide this
      });
      
      if (results.length >= limit) break;
    }
    
    return results;
  }

  /**
   * Convert qmd:// URI to file path
   */
  private qmdUriToPath(uri: string): string {
    // qmd://collection/path/to/file.md -> actual path
    if (uri.startsWith('qmd://')) {
      const withoutScheme = uri.slice(6); // Remove 'qmd://'
      const slashIndex = withoutScheme.indexOf('/');
      if (slashIndex > -1) {
        // Get collection name and relative path
        const relativePath = withoutScheme.slice(slashIndex + 1);

        const root = this.collectionRoot || this.vaultPath;
        if (root) {
          return path.join(root, relativePath);
        }

        return relativePath;
      }
    }
    
    // Return as-is if not a qmd:// URI
    return uri;
  }

  /**
   * Clean up qmd snippet format
   */
  private cleanSnippet(snippet: string): string {
    if (!snippet) return '';
    
    // Remove diff-style markers like "@@ -2,4 @@ (1 before, 67 after)"
    return snippet
      .replace(/@@ [-+]?\d+,?\d* @@ \([^)]+\)/g, '')
      .trim()
      .split('\n')
      .slice(0, 3)
      .join('\n')
      .slice(0, 300);
  }

  /**
   * Get all cached documents
   */
  getAllDocuments(): Document[] {
    return [...this.documents.values()];
  }

  /**
   * Get document count
   */
  get size(): number {
    return this.documents.size;
  }

  /**
   * Clear the local document cache
   */
  clear(): void {
    this.documents.clear();
  }

  /**
   * Export documents for persistence
   */
  export(): { documents: Document[]; } {
    return {
      documents: [...this.documents.values()]
    };
  }

  /**
   * Import from persisted data
   */
  import(data: { documents: Document[]; }): void {
    this.clear();
    for (const doc of data.documents) {
      this.addDocument(doc);
    }
  }
}

/**
 * Find wiki-links in content
 */
export function extractWikiLinks(content: string): string[] {
  const matches = content.match(/\[\[([^\]]+)\]\]/g) || [];
  return matches.map(m => m.slice(2, -2).toLowerCase());
}

/**
 * Find tags in content (#tag format)
 */
export function extractTags(content: string): string[] {
  const matches = content.match(/#[\w-]+/g) || [];
  return [...new Set(matches.map(m => m.slice(1).toLowerCase()))];
}
```

### src/lib/session-repair.ts

```typescript
/**
 * Session transcript repair logic
 * 
 * Repairs corrupted OpenClaw session transcripts by:
 * 1. Finding aborted tool_use blocks (stopReason: "aborted", partialJson present)
 * 2. Finding orphaned tool_result messages that reference non-existent tool_use IDs
 * 3. Removing both the aborted entries and orphaned results
 * 4. Relinking parent chain references
 */

import * as fs from 'fs';

export interface TranscriptEntry {
  type: 'session' | 'message' | 'compaction' | 'custom' | 'thinking_level_change' | string;
  id: string;
  parentId: string | null;
  timestamp: string;
  message?: {
    role: 'user' | 'assistant' | 'toolResult' | 'system';
    content: Array<{
      type: string;
      id?: string;
      name?: string;
      arguments?: unknown;
      toolCallId?: string;
      toolUseId?: string;
      partialJson?: string;
      text?: string;
    }>;
    stopReason?: string;
    errorMessage?: string;
  };
  summary?: string;
  customType?: string;
  data?: unknown;
  thinkingLevel?: string;
}

export interface ToolUseInfo {
  id: string;
  lineNumber: number;
  entryId: string;
  isAborted: boolean;
  isPartial: boolean;
  name?: string;
}

export interface CorruptedEntry {
  lineNumber: number;
  entryId: string;
  type: 'aborted_tool_use' | 'orphaned_tool_result';
  toolUseId: string;
  description: string;
}

export interface ParentRelink {
  lineNumber: number;
  entryId: string;
  oldParentId: string;
  newParentId: string;
}

export interface RepairResult {
  sessionId: string;
  totalLines: number;
  corruptedEntries: CorruptedEntry[];
  parentRelinks: ParentRelink[];
  removedCount: number;
  relinkedCount: number;
  backupPath?: string;
  repaired: boolean;
}

/**
 * Parse a JSONL file into transcript entries with line numbers
 */
export function parseTranscript(filePath: string): Array<{ line: number; entry: TranscriptEntry; raw: string }> {
  const content = fs.readFileSync(filePath, 'utf-8');
  const lines = content.split('\n').filter(line => line.trim());
  
  const entries: Array<{ line: number; entry: TranscriptEntry; raw: string }> = [];
  
  for (let i = 0; i < lines.length; i++) {
    const raw = lines[i];
    try {
      const entry = JSON.parse(raw) as TranscriptEntry;
      entries.push({ line: i + 1, entry, raw });
    } catch {
      // Skip malformed lines
      console.warn(`Warning: Could not parse line ${i + 1}`);
    }
  }
  
  return entries;
}

/**
 * Extract all tool_use IDs from assistant messages
 */
export function extractToolUses(
  entries: Array<{ line: number; entry: TranscriptEntry }>
): Map<string, ToolUseInfo> {
  const toolUses = new Map<string, ToolUseInfo>();
  
  for (const { line, entry } of entries) {
    if (entry.type !== 'message') continue;
    if (entry.message?.role !== 'assistant') continue;
    
    const isAborted = entry.message.stopReason === 'aborted';
    const content = entry.message.content || [];
    
    for (const block of content) {
      // Check for various tool call block types
      if (block.type === 'toolCall' || block.type === 'tool_use' || block.type === 'functionCall') {
        if (block.id) {
          const isPartial = !!block.partialJson;
          toolUses.set(block.id, {
            id: block.id,
            lineNumber: line,
            entryId: entry.id,
            isAborted: isAborted || isPartial,
            isPartial,
            name: block.name
          });
        }
      }
    }
  }
  
  return toolUses;
}

/**
 * Find orphaned tool_result messages that reference non-existent or aborted tool_use IDs
 */
export function findCorruptedEntries(
  entries: Array<{ line: number; entry: TranscriptEntry }>,
  toolUses: Map<string, ToolUseInfo>
): {
  corrupted: CorruptedEntry[];
  entriesToRemove: Set<string>;
} {
  const corrupted: CorruptedEntry[] = [];
  const entriesToRemove = new Set<string>();
  
  // First, mark aborted tool_uses for removal
  for (const [toolId, info] of toolUses) {
    if (info.isAborted) {
      corrupted.push({
        lineNumber: info.lineNumber,
        entryId: info.entryId,
        type: 'aborted_tool_use',
        toolUseId: toolId,
        description: `Aborted tool_use${info.name ? ` (${info.name})` : ''} with id: ${toolId}`
      });
      entriesToRemove.add(info.entryId);
    }
  }
  
  // Find orphaned tool_results
  for (const { line, entry } of entries) {
    if (entry.type !== 'message') continue;
    if (entry.message?.role !== 'toolResult') continue;
    
    // Get the tool_use ID this result references
    const content = entry.message.content || [];
    let toolCallId: string | undefined;
    
    // Check the message-level toolCallId (common pattern)
    const msg = entry.message as { toolCallId?: string; toolUseId?: string };
    toolCallId = msg.toolCallId || msg.toolUseId;
    
    // Also check content blocks for toolCallId
    if (!toolCallId) {
      for (const block of content) {
        if (block.toolCallId || block.toolUseId) {
          toolCallId = block.toolCallId || block.toolUseId;
          break;
        }
      }
    }
    
    if (!toolCallId) continue;
    
    // Check if the referenced tool_use exists and is valid
    const toolUse = toolUses.get(toolCallId);
    
    if (!toolUse || toolUse.isAborted) {
      corrupted.push({
        lineNumber: line,
        entryId: entry.id,
        type: 'orphaned_tool_result',
        toolUseId: toolCallId,
        description: toolUse
          ? `Orphaned tool_result references aborted tool_use: ${toolCallId}`
          : `Orphaned tool_result references non-existent tool_use: ${toolCallId}`
      });
      entriesToRemove.add(entry.id);
    }
  }
  
  return { corrupted, entriesToRemove };
}

/**
 * Compute parent chain relinks after removing entries
 */
export function computeParentRelinks(
  entries: Array<{ line: number; entry: TranscriptEntry }>,
  entriesToRemove: Set<string>
): ParentRelink[] {
  const relinks: ParentRelink[] = [];
  
  // Build a map of entry ID to its parent ID
  const entryParents = new Map<string, string | null>();
  for (const { entry } of entries) {
    entryParents.set(entry.id, entry.parentId);
  }
  
  // For each entry that references a removed entry as parent, find the next valid ancestor
  for (const { line, entry } of entries) {
    if (entriesToRemove.has(entry.id)) continue; // Skip entries being removed
    if (!entry.parentId) continue;
    if (!entriesToRemove.has(entry.parentId)) continue; // Parent is valid
    
    // Find the next valid ancestor
    let newParentId: string | null = entry.parentId;
    while (newParentId && entriesToRemove.has(newParentId)) {
      newParentId = entryParents.get(newParentId) || null;
    }
    
    if (newParentId !== entry.parentId) {
      relinks.push({
        lineNumber: line,
        entryId: entry.id,
        oldParentId: entry.parentId,
        newParentId: newParentId || 'null'
      });
    }
  }
  
  return relinks;
}

/**
 * Analyze a session transcript for corruption without modifying it
 */
export function analyzeSession(filePath: string): RepairResult {
  const entries = parseTranscript(filePath);
  
  // Extract session ID from first entry
  const sessionEntry = entries.find(e => e.entry.type === 'session');
  const sessionId = sessionEntry?.entry.id || 'unknown';
  
  const toolUses = extractToolUses(entries);
  const { corrupted, entriesToRemove } = findCorruptedEntries(entries, toolUses);
  const parentRelinks = computeParentRelinks(entries, entriesToRemove);
  
  return {
    sessionId,
    totalLines: entries.length,
    corruptedEntries: corrupted,
    parentRelinks,
    removedCount: entriesToRemove.size,
    relinkedCount: parentRelinks.length,
    repaired: false
  };
}

/**
 * Repair a session transcript
 */
export function repairSession(
  filePath: string,
  options: { backup?: boolean; dryRun?: boolean } = {}
): RepairResult {
  const { backup = true, dryRun = false } = options;
  
  const entries = parseTranscript(filePath);
  
  // Extract session ID from first entry
  const sessionEntry = entries.find(e => e.entry.type === 'session');
  const sessionId = sessionEntry?.entry.id || 'unknown';
  
  const toolUses = extractToolUses(entries);
  const { corrupted, entriesToRemove } = findCorruptedEntries(entries, toolUses);
  const parentRelinks = computeParentRelinks(entries, entriesToRemove);
  
  if (corrupted.length === 0) {
    return {
      sessionId,
      totalLines: entries.length,
      corruptedEntries: [],
      parentRelinks: [],
      removedCount: 0,
      relinkedCount: 0,
      repaired: false
    };
  }
  
  if (dryRun) {
    return {
      sessionId,
      totalLines: entries.length,
      corruptedEntries: corrupted,
      parentRelinks,
      removedCount: entriesToRemove.size,
      relinkedCount: parentRelinks.length,
      repaired: false
    };
  }
  
  // Create backup if requested
  let backupPath: string | undefined;
  if (backup) {
    const timestamp = new Date().toISOString()
      .replace(/[:.]/g, '')
      .replace('T', '-')
      .slice(0, 15);
    backupPath = `${filePath}.backup-${timestamp}`;
    fs.copyFileSync(filePath, backupPath);
  }
  
  // Build relink map for quick lookup
  const relinkMap = new Map<string, string | null>();
  for (const relink of parentRelinks) {
    relinkMap.set(relink.entryId, relink.newParentId === 'null' ? null : relink.newParentId);
  }
  
  // Write repaired transcript
  const repairedLines: string[] = [];
  
  for (const { entry, raw } of entries) {
    // Skip removed entries
    if (entriesToRemove.has(entry.id)) continue;
    
    // Apply relinks if needed
    if (relinkMap.has(entry.id)) {
      const newEntry = { ...entry, parentId: relinkMap.get(entry.id) };
      repairedLines.push(JSON.stringify(newEntry));
    } else {
      repairedLines.push(raw);
    }
  }
  
  fs.writeFileSync(filePath, repairedLines.join('\n') + '\n');
  
  return {
    sessionId,
    totalLines: entries.length,
    corruptedEntries: corrupted,
    parentRelinks,
    removedCount: entriesToRemove.size,
    relinkedCount: parentRelinks.length,
    backupPath,
    repaired: true
  };
}
```

### src/lib/session-utils.ts

```typescript
/**
 * Session discovery utilities for OpenClaw transcripts
 */

import * as fs from 'fs';
import * as path from 'path';
import * as os from 'os';

export interface SessionInfo {
  sessionId: string;
  sessionKey: string;
  agentId: string;
  filePath: string;
  updatedAt?: number;
}

export interface SessionsStore {
  [sessionKey: string]: {
    sessionId: string;
    updatedAt?: number;
    [key: string]: unknown;
  };
}

/**
 * Get the OpenClaw agents directory
 */
export function getOpenClawAgentsDir(): string {
  return path.join(os.homedir(), '.openclaw', 'agents');
}

/**
 * Get the sessions directory for an agent
 */
export function getSessionsDir(agentId: string): string {
  return path.join(getOpenClawAgentsDir(), agentId, 'sessions');
}

/**
 * Get the path to sessions.json for an agent
 */
export function getSessionsJsonPath(agentId: string): string {
  return path.join(getSessionsDir(agentId), 'sessions.json');
}

/**
 * Get the path to a session JSONL file
 */
export function getSessionFilePath(agentId: string, sessionId: string): string {
  return path.join(getSessionsDir(agentId), `${sessionId}.jsonl`);
}

/**
 * List all available agents
 */
export function listAgents(): string[] {
  const agentsDir = getOpenClawAgentsDir();
  if (!fs.existsSync(agentsDir)) {
    return [];
  }
  
  return fs.readdirSync(agentsDir)
    .filter(name => {
      const sessionsDir = getSessionsDir(name);
      return fs.existsSync(sessionsDir) && fs.statSync(sessionsDir).isDirectory();
    });
}

/**
 * Load sessions.json for an agent
 */
export function loadSessionsStore(agentId: string): SessionsStore | null {
  const sessionsJsonPath = getSessionsJsonPath(agentId);
  if (!fs.existsSync(sessionsJsonPath)) {
    return null;
  }
  
  try {
    const content = fs.readFileSync(sessionsJsonPath, 'utf-8');
    return JSON.parse(content) as SessionsStore;
  } catch {
    return null;
  }
}

/**
 * Find the current/main session for an agent
 */
export function findMainSession(agentId: string): SessionInfo | null {
  const store = loadSessionsStore(agentId);
  if (!store) return null;
  
  // Look for the main session key pattern
  const mainKey = `agent:${agentId}:main`;
  const entry = store[mainKey];
  
  if (entry?.sessionId) {
    const filePath = getSessionFilePath(agentId, entry.sessionId);
    if (fs.existsSync(filePath)) {
      return {
        sessionId: entry.sessionId,
        sessionKey: mainKey,
        agentId,
        filePath,
        updatedAt: entry.updatedAt
      };
    }
  }
  
  return null;
}

/**
 * Find a session by ID
 */
export function findSessionById(agentId: string, sessionId: string): SessionInfo | null {
  const filePath = getSessionFilePath(agentId, sessionId);
  if (!fs.existsSync(filePath)) {
    return null;
  }
  
  const store = loadSessionsStore(agentId);
  let sessionKey: string | undefined;
  let updatedAt: number | undefined;
  
  if (store) {
    for (const [key, entry] of Object.entries(store)) {
      if (entry.sessionId === sessionId) {
        sessionKey = key;
        updatedAt = entry.updatedAt;
        break;
      }
    }
  }
  
  return {
    sessionId,
    sessionKey: sessionKey || `agent:${agentId}:unknown`,
    agentId,
    filePath,
    updatedAt
  };
}

/**
 * List all sessions for an agent
 */
export function listSessions(agentId: string): SessionInfo[] {
  const sessionsDir = getSessionsDir(agentId);
  if (!fs.existsSync(sessionsDir)) {
    return [];
  }
  
  const store = loadSessionsStore(agentId);
  const sessions: SessionInfo[] = [];
  
  const files = fs.readdirSync(sessionsDir)
    .filter(f => f.endsWith('.jsonl') && !f.includes('.backup') && !f.includes('.deleted') && !f.includes('.corrupted'));
  
  for (const file of files) {
    const sessionId = file.replace('.jsonl', '');
    const filePath = path.join(sessionsDir, file);
    
    let sessionKey = `agent:${agentId}:unknown`;
    let updatedAt: number | undefined;
    
    if (store) {
      for (const [key, entry] of Object.entries(store)) {
        if (entry.sessionId === sessionId) {
          sessionKey = key;
          updatedAt = entry.updatedAt;
          break;
        }
      }
    }
    
    sessions.push({
      sessionId,
      sessionKey,
      agentId,
      filePath,
      updatedAt
    });
  }
  
  return sessions.sort((a, b) => (b.updatedAt || 0) - (a.updatedAt || 0));
}

/**
 * Create a backup of a session file
 */
export function backupSession(filePath: string): string {
  const timestamp = new Date().toISOString()
    .replace(/[:.]/g, '')
    .replace('T', '-')
    .slice(0, 15);
  
  const backupPath = `${filePath}.backup-${timestamp}`;
  fs.copyFileSync(filePath, backupPath);
  return backupPath;
}
```

### src/lib/template-engine.test.ts

```typescript
import { afterEach, describe, expect, it, vi } from 'vitest';
import { buildTemplateVariables, renderTemplate } from './template-engine.js';

afterEach(() => {
  vi.useRealTimers();
});

describe('template engine', () => {
  it('interpolates variables in frontmatter and body', () => {
    vi.useFakeTimers();
    vi.setSystemTime(new Date('2026-02-03T10:11:12Z'));

    const vars = buildTemplateVariables({ title: 'Alpha', type: 'decision' });
    const template = `---
title: "{{title}}"
date: {{date}}
type: {{type}}
---
# {{title}}
{{datetime}}
`;

    const output = renderTemplate(template, vars);
    expect(output).toContain('title: "Alpha"');
    expect(output).toContain('date: 2026-02-03');
    expect(output).toContain('type: decision');
    expect(output).toContain('2026-02-03T10:11:12.000Z');
  });

  it('leaves unknown tokens untouched', () => {
    const vars = buildTemplateVariables({ title: 'Alpha', type: 'note' }, new Date('2026-02-03T00:00:00Z'));
    const output = renderTemplate('Hello {{unknown}}', vars);
    expect(output).toBe('Hello {{unknown}}');
  });
});
```

### src/lib/template-engine.ts

```typescript
export interface TemplateVariables {
  title: string;
  date: string;
  datetime: string;
  type: string;
}

export function buildTemplateVariables(
  input: Partial<TemplateVariables> = {},
  now: Date = new Date()
): TemplateVariables {
  const datetime = input.datetime ?? now.toISOString();
  const date = input.date ?? datetime.split('T')[0];

  return {
    title: input.title ?? '',
    type: input.type ?? '',
    date,
    datetime
  };
}

export function renderTemplate(template: string, variables: TemplateVariables): string {
  return template.replace(/\{\{\s*([a-zA-Z0-9_-]+)\s*\}\}/g, (match, key) => {
    const value = variables[key as keyof TemplateVariables];
    return value !== undefined ? String(value) : match;
  });
}
```

### src/lib/time.ts

```typescript
export function formatAge(ms: number): string {
  if (!Number.isFinite(ms)) return 'unknown';
  const seconds = Math.max(0, Math.floor(ms / 1000));
  const minutes = Math.floor(seconds / 60);
  const hours = Math.floor(minutes / 60);
  const days = Math.floor(hours / 24);

  if (days > 0) return `${days}d ${hours % 24}h`;
  if (hours > 0) return `${hours}h ${minutes % 60}m`;
  if (minutes > 0) return `${minutes}m ${seconds % 60}s`;
  return `${seconds}s`;
}
```

### src/lib/vault.ts

```typescript
/**
 * ClawVault - The elephant's memory
 */

import * as fs from 'fs';
import * as path from 'path';
import { fileURLToPath } from 'url';
import matter from 'gray-matter';
import { glob } from 'glob';
import {
  VaultConfig,
  VaultMeta,
  Document,
  SearchResult,
  SearchOptions,
  StoreOptions,
  SyncOptions,
  SyncResult,
  DEFAULT_CATEGORIES,
  Category,
  MemoryType,
  TYPE_TO_CATEGORY,
  HandoffDocument,
  SessionRecap
} from '../types.js';
import { SearchEngine, extractWikiLinks, extractTags, hasQmd, qmdUpdate, qmdEmbed, QmdUnavailableError } from './search.js';

const CONFIG_FILE = '.clawvault.json';
const INDEX_FILE = '.clawvault-index.json';

export class ClawVault {
  private config: VaultConfig;
  private search: SearchEngine;
  private initialized: boolean = false;

  constructor(vaultPath: string) {
    if (!hasQmd()) {
      throw new QmdUnavailableError();
    }
    this.config = {
      path: path.resolve(vaultPath),
      name: path.basename(vaultPath),
      categories: DEFAULT_CATEGORIES,
      qmdCollection: undefined,
      qmdRoot: undefined
    };
    this.search = new SearchEngine();
    this.applyQmdConfig();
  }

  /**
   * Initialize a new vault
   */
  async init(options: Partial<VaultConfig> = {}): Promise<void> {
    if (!hasQmd()) {
      throw new QmdUnavailableError();
    }
    const vaultPath = this.config.path;
    
    // Merge options
    this.config = { ...this.config, ...options };
    this.applyQmdConfig();
    
    // Create vault directory
    if (!fs.existsSync(vaultPath)) {
      fs.mkdirSync(vaultPath, { recursive: true });
    }

    // Create category directories
    for (const category of this.config.categories) {
      const catPath = path.join(vaultPath, category);
      if (!fs.existsSync(catPath)) {
        fs.mkdirSync(catPath, { recursive: true });
      }
    }

    // Create templates
    await this.createTemplates();

    // Create README
    const readmePath = path.join(vaultPath, 'README.md');
    if (!fs.existsSync(readmePath)) {
      fs.writeFileSync(readmePath, this.generateReadme());
    }

    // Save config
    const configPath = path.join(vaultPath, CONFIG_FILE);
    const meta: VaultMeta = {
      name: this.config.name,
      version: '1.0.0',
      created: new Date().toISOString(),
      lastUpdated: new Date().toISOString(),
      categories: this.config.categories,
      documentCount: 0,
      qmdCollection: this.getQmdCollection(),
      qmdRoot: this.getQmdRoot()
    };
    fs.writeFileSync(configPath, JSON.stringify(meta, null, 2));

    this.initialized = true;
  }

  /**
   * Load an existing vault
   */
  async load(): Promise<void> {
    if (!hasQmd()) {
      throw new QmdUnavailableError();
    }
    const vaultPath = this.config.path;
    const configPath = path.join(vaultPath, CONFIG_FILE);

    if (!fs.existsSync(configPath)) {
      throw new Error(`Not a ClawVault: ${vaultPath} (missing ${CONFIG_FILE})`);
    }

    const meta: VaultMeta = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
    this.config.name = meta.name;
    this.config.categories = meta.categories;
    this.config.qmdCollection = meta.qmdCollection;
    this.config.qmdRoot = meta.qmdRoot;

    if (!meta.qmdCollection || !meta.qmdRoot) {
      meta.qmdCollection = meta.qmdCollection || meta.name;
      meta.qmdRoot = meta.qmdRoot || this.config.path;
      fs.writeFileSync(configPath, JSON.stringify(meta, null, 2));
    }

    // Configure search engine with vault info
    this.applyQmdConfig(meta);

    // Index all documents (local cache)
    await this.reindex();
    this.initialized = true;
  }

  /**
   * Reindex all documents
   */
  async reindex(): Promise<number> {
    this.search.clear();
    
    const files = await glob('**/*.md', {
      cwd: this.config.path,
      ignore: ['**/node_modules/**', '**/.*']
    });

    for (const file of files) {
      const doc = await this.loadDocument(file);
      if (doc) {
        this.search.addDocument(doc);
      }
    }

    // Save index
    await this.saveIndex();

    return this.search.size;
  }

  /**
   * Load a document from disk
   */
  private async loadDocument(relativePath: string): Promise<Document | null> {
    try {
      const fullPath = path.join(this.config.path, relativePath);
      const content = fs.readFileSync(fullPath, 'utf-8');
      const { data: frontmatter, content: body } = matter(content);
      const stats = fs.statSync(fullPath);

      const parts = relativePath.split(path.sep);
      const category = parts.length > 1 ? parts[0] : 'root';
      const filename = path.basename(relativePath, '.md');

      return {
        id: relativePath.replace(/\.md$/, ''),
        path: fullPath,
        category,
        title: (frontmatter.title as string) || filename,
        content: body,
        frontmatter,
        links: extractWikiLinks(body),
        tags: extractTags(body),
        modified: stats.mtime
      };
    } catch (err) {
      console.error(`Error loading ${relativePath}:`, err);
      return null;
    }
  }

  /**
   * Store a new document
   */
  async store(options: StoreOptions): Promise<Document> {
    const { 
      category, 
      title, 
      content, 
      frontmatter = {}, 
      overwrite = false,
      qmdUpdate: triggerUpdate = false,
      qmdEmbed: triggerEmbed = false
    } = options;

    // Create filename from title
    const filename = this.slugify(title) + '.md';
    const relativePath = path.join(category, filename);
    const fullPath = path.join(this.config.path, relativePath);

    // Check if exists
    if (fs.existsSync(fullPath) && !overwrite) {
      throw new Error(`Document already exists: ${relativePath}. Use overwrite: true to replace.`);
    }

    // Ensure category directory exists
    const categoryPath = path.join(this.config.path, category);
    if (!fs.existsSync(categoryPath)) {
      fs.mkdirSync(categoryPath, { recursive: true });
    }

    // Build frontmatter with date
    const fm = {
      title,
      date: new Date().toISOString().split('T')[0],
      ...frontmatter
    };

    // Write file
    const fileContent = matter.stringify(content, fm);
    fs.writeFileSync(fullPath, fileContent);

    // Load and index the document
    const doc = await this.loadDocument(relativePath);
    if (doc) {
      this.search.addDocument(doc);
      await this.saveIndex();
    }

    // Trigger qmd reindex if requested
    if (triggerUpdate || triggerEmbed) {
      qmdUpdate(this.getQmdCollection());
      if (triggerEmbed) {
        qmdEmbed(this.getQmdCollection());
      }
    }

    return doc!;
  }

  /**
   * Quick store to inbox
   */
  async capture(note: string, title?: string): Promise<Document> {
    const autoTitle = title || `note-${Date.now()}`;
    return this.store({
      category: 'inbox',
      title: autoTitle,
      content: note
    });
  }

  /**
   * Search the vault (BM25 via qmd)
   */
  async find(query: string, options: SearchOptions = {}): Promise<SearchResult[]> {
    return this.search.search(query, options);
  }

  /**
   * Semantic/vector search (via qmd vsearch)
   */
  async vsearch(query: string, options: SearchOptions = {}): Promise<SearchResult[]> {
    return this.search.vsearch(query, options);
  }

  /**
   * Combined search with query expansion (via qmd query)
   */
  async query(query: string, options: SearchOptions = {}): Promise<SearchResult[]> {
    return this.search.query(query, options);
  }

  /**
   * Get a document by ID or path
   */
  async get(idOrPath: string): Promise<Document | null> {
    // Normalize path
    const normalized = idOrPath.replace(/\.md$/, '');
    const docs = this.search.getAllDocuments();
    return docs.find(d => d.id === normalized) || null;
  }

  /**
   * List documents in a category
   */
  async list(category?: string): Promise<Document[]> {
    const docs = this.search.getAllDocuments();
    if (category) {
      return docs.filter(d => d.category === category);
    }
    return docs;
  }

  /**
   * Sync vault to another location (for Obsidian on Windows, etc.)
   */
  async sync(options: SyncOptions): Promise<SyncResult> {
    const { target, deleteOrphans = false, dryRun = false } = options;
    const result: SyncResult = {
      copied: [],
      deleted: [],
      unchanged: [],
      errors: []
    };

    // Get all source files
    const sourceFiles = await glob('**/*.md', {
      cwd: this.config.path,
      ignore: ['**/node_modules/**']
    });

    // Ensure target exists
    if (!dryRun && !fs.existsSync(target)) {
      fs.mkdirSync(target, { recursive: true });
    }

    // Copy files
    for (const file of sourceFiles) {
      const sourcePath = path.join(this.config.path, file);
      const targetPath = path.join(target, file);

      try {
        const sourceStats = fs.statSync(sourcePath);
        let shouldCopy = true;

        if (fs.existsSync(targetPath)) {
          const targetStats = fs.statSync(targetPath);
          if (sourceStats.mtime <= targetStats.mtime) {
            result.unchanged.push(file);
            shouldCopy = false;
          }
        }

        if (shouldCopy) {
          if (!dryRun) {
            const targetDir = path.dirname(targetPath);
            if (!fs.existsSync(targetDir)) {
              fs.mkdirSync(targetDir, { recursive: true });
            }
            fs.copyFileSync(sourcePath, targetPath);
          }
          result.copied.push(file);
        }
      } catch (err) {
        result.errors.push(`${file}: ${err}`);
      }
    }

    // Handle orphans in target
    if (deleteOrphans) {
      const targetFiles = await glob('**/*.md', { cwd: target });
      const sourceSet = new Set(sourceFiles);
      
      for (const file of targetFiles) {
        if (!sourceSet.has(file)) {
          if (!dryRun) {
            fs.unlinkSync(path.join(target, file));
          }
          result.deleted.push(file);
        }
      }
    }

    return result;
  }

  /**
   * Get vault statistics
   */
  async stats(): Promise<{
    documents: number;
    categories: { [key: string]: number };
    links: number;
    tags: string[];
  }> {
    const docs = this.search.getAllDocuments();
    const categories: { [key: string]: number } = {};
    const allTags = new Set<string>();
    let totalLinks = 0;

    for (const doc of docs) {
      categories[doc.category] = (categories[doc.category] || 0) + 1;
      totalLinks += doc.links.length;
      doc.tags.forEach(t => allTags.add(t));
    }

    return {
      documents: docs.length,
      categories,
      links: totalLinks,
      tags: [...allTags].sort()
    };
  }

  /**
   * Get all categories
   */
  getCategories(): Category[] {
    return this.config.categories;
  }

  /**
   * Check if vault is initialized
   */
  isInitialized(): boolean {
    return this.initialized;
  }

  /**
   * Get vault path
   */
  getPath(): string {
    return this.config.path;
  }

  /**
   * Get vault name
   */
  getName(): string {
    return this.config.name;
  }

  /**
   * Get qmd collection name
   */
  getQmdCollection(): string {
    return this.config.qmdCollection || this.config.name;
  }

  /**
   * Get qmd collection root
   */
  getQmdRoot(): string {
    return this.config.qmdRoot || this.config.path;
  }

  // === Memory Type System ===

  /**
   * Store a memory with type classification
   * Automatically routes to correct category based on type
   */
  async remember(
    type: MemoryType,
    title: string,
    content: string,
    frontmatter: Record<string, unknown> = {}
  ): Promise<Document> {
    const category = TYPE_TO_CATEGORY[type];
    return this.store({
      category,
      title,
      content,
      frontmatter: { ...frontmatter, memoryType: type }
    });
  }

  // === Handoff System ===

  /**
   * Create a session handoff document
   * Call this before context death or long pauses
   */
  async createHandoff(handoff: Omit<HandoffDocument, 'created'>): Promise<Document> {
    const now = new Date();
    const dateStr = now.toISOString().split('T')[0];
    const timeStr = now.toISOString().split('T')[1].slice(0, 5).replace(':', '');
    
    const fullHandoff: HandoffDocument = {
      ...handoff,
      created: now.toISOString()
    };

    const content = this.formatHandoff(fullHandoff);
    
    // Filter out undefined values to avoid yaml dump errors
    const frontmatter: Record<string, unknown> = {
      type: 'handoff',
      workingOn: handoff.workingOn,
      blocked: handoff.blocked,
      nextSteps: handoff.nextSteps
    };
    if (handoff.sessionKey) frontmatter.sessionKey = handoff.sessionKey;
    if (handoff.feeling) frontmatter.feeling = handoff.feeling;
    if (handoff.decisions) frontmatter.decisions = handoff.decisions;
    if (handoff.openQuestions) frontmatter.openQuestions = handoff.openQuestions;
    
    return this.store({
      category: 'handoffs',
      title: `handoff-${dateStr}-${timeStr}`,
      content,
      frontmatter
    });
  }

  /**
   * Format handoff as readable markdown
   */
  private formatHandoff(h: HandoffDocument): string {
    let md = `# Session Handoff\n\n`;
    md += `**Created:** ${h.created}\n`;
    if (h.sessionKey) md += `**Session:** ${h.sessionKey}\n`;
    if (h.feeling) md += `**Feeling:** ${h.feeling}\n`;
    md += `\n`;
    
    md += `## Working On\n`;
    h.workingOn.forEach(w => md += `- ${w}\n`);
    md += `\n`;
    
    md += `## Blocked\n`;
    if (h.blocked.length === 0) md += `- Nothing currently blocked\n`;
    else h.blocked.forEach(b => md += `- ${b}\n`);
    md += `\n`;
    
    md += `## Next Steps\n`;
    h.nextSteps.forEach(n => md += `- ${n}\n`);
    
    if (h.decisions && h.decisions.length > 0) {
      md += `\n## Decisions Made\n`;
      h.decisions.forEach(d => md += `- ${d}\n`);
    }
    
    if (h.openQuestions && h.openQuestions.length > 0) {
      md += `\n## Open Questions\n`;
      h.openQuestions.forEach(q => md += `- ${q}\n`);
    }
    
    return md;
  }

  // === Session Recap (Bootstrap Hook) ===

  /**
   * Generate a session recap - who I was
   * Call this on bootstrap to restore context
   */
  async generateRecap(options: { handoffLimit?: number; brief?: boolean } = {}): Promise<SessionRecap> {
    const { handoffLimit = 3, brief = false } = options;
    
    // Get recent handoffs
    const handoffDocs = await this.list('handoffs');
    const recentHandoffs = handoffDocs
      .sort((a, b) => b.modified.getTime() - a.modified.getTime())
      .slice(0, handoffLimit)
      .map(doc => this.parseHandoff(doc));
    
    // Get active projects
    const projectDocs = await this.list('projects');
    const activeProjects = projectDocs
      .filter(d => d.frontmatter.status !== 'completed' && d.frontmatter.status !== 'archived')
      .map(d => d.title);
    
    // Get pending commitments
    const commitmentDocs = await this.list('commitments');
    const pendingCommitments = commitmentDocs
      .filter(d => d.frontmatter.status !== 'done')
      .map(d => d.title);
    
    // Get recent decisions (new!)
    const decisionDocs = await this.list('decisions');
    const recentDecisions = decisionDocs
      .sort((a, b) => b.modified.getTime() - a.modified.getTime())
      .slice(0, brief ? 3 : 5)
      .map(d => d.title);
    
    // Get recent lessons
    const lessonDocs = await this.list('lessons');
    const recentLessons = lessonDocs
      .sort((a, b) => b.modified.getTime() - a.modified.getTime())
      .slice(0, brief ? 3 : 5)
      .map(d => d.title);
    
    // Get key relationships (skip in brief mode)
    let keyRelationships: string[] = [];
    if (!brief) {
      const peopleDocs = await this.list('people');
      keyRelationships = peopleDocs
        .filter(d => d.frontmatter.importance === 'high' || d.frontmatter.role)
        .map(d => `${d.title}${d.frontmatter.role ? ` (${d.frontmatter.role})` : ''}`);
    }
    
    // Derive emotional arc from recent handoffs
    const feelings = recentHandoffs
      .map(h => h.feeling)
      .filter(Boolean);
    const emotionalArc = feelings.length > 0 ? feelings.join(' → ') : undefined;
    
    return {
      generated: new Date().toISOString(),
      recentHandoffs,
      activeProjects,
      pendingCommitments,
      recentDecisions,
      recentLessons,
      keyRelationships,
      emotionalArc
    };
  }

  /**
   * Format recap as readable markdown for injection
   */
  formatRecap(recap: SessionRecap, options: { brief?: boolean } = {}): string {
    const { brief = false } = options;
    
    let md = `# Who I Was\n\n`;
    md += `*Generated: ${recap.generated}*\n\n`;
    
    if (recap.emotionalArc) {
      md += `**Emotional arc:** ${recap.emotionalArc}\n\n`;
    }
    
    if (recap.recentHandoffs.length > 0) {
      md += `## Recent Sessions\n`;
      for (const h of recap.recentHandoffs) {
        if (brief) {
          // Compact format for brief mode
          md += `- **${h.created.split('T')[0]}:** ${h.workingOn.slice(0, 2).join(', ')}`;
          if (h.nextSteps.length > 0) md += ` → ${h.nextSteps[0]}`;
          md += `\n`;
        } else {
          md += `\n### ${h.created.split('T')[0]}\n`;
          md += `**Working on:** ${h.workingOn.join(', ')}\n`;
          if (h.blocked.length > 0) md += `**Blocked:** ${h.blocked.join(', ')}\n`;
          md += `**Next:** ${h.nextSteps.join(', ')}\n`;
        }
      }
      md += `\n`;
    }
    
    if (recap.activeProjects.length > 0) {
      md += `## Active Projects\n`;
      recap.activeProjects.forEach(p => md += `- ${p}\n`);
      md += `\n`;
    }
    
    if (recap.pendingCommitments.length > 0) {
      md += `## Pending Commitments\n`;
      recap.pendingCommitments.forEach(c => md += `- ${c}\n`);
      md += `\n`;
    }
    
    if (recap.recentDecisions && recap.recentDecisions.length > 0) {
      md += `## Recent Decisions\n`;
      recap.recentDecisions.forEach(d => md += `- ${d}\n`);
      md += `\n`;
    }
    
    if (recap.recentLessons.length > 0) {
      md += `## Recent Lessons\n`;
      recap.recentLessons.forEach(l => md += `- ${l}\n`);
      md += `\n`;
    }
    
    if (!brief && recap.keyRelationships.length > 0) {
      md += `## Key People\n`;
      recap.keyRelationships.forEach(r => md += `- ${r}\n`);
    }
    
    return md;
  }

  /**
   * Parse a handoff document back into structured form
   */
  private parseHandoff(doc: Document): HandoffDocument {
    return {
      created: doc.frontmatter.date as string || doc.modified.toISOString(),
      sessionKey: doc.frontmatter.sessionKey as string,
      workingOn: (doc.frontmatter.workingOn as string[]) || [],
      blocked: (doc.frontmatter.blocked as string[]) || [],
      nextSteps: (doc.frontmatter.nextSteps as string[]) || [],
      decisions: doc.frontmatter.decisions as string[] | undefined,
      openQuestions: doc.frontmatter.openQuestions as string[] | undefined,
      feeling: doc.frontmatter.feeling as string
    };
  }

  // === Private helpers ===

  private applyQmdConfig(meta?: VaultMeta): void {
    const collection = meta?.qmdCollection || this.config.qmdCollection || this.config.name;
    const root = meta?.qmdRoot || this.config.qmdRoot || this.config.path;

    this.config.qmdCollection = collection;
    this.config.qmdRoot = root;

    this.search.setVaultPath(this.config.path);
    this.search.setCollection(collection);
    this.search.setCollectionRoot(root);
  }

  private slugify(text: string): string {
    return text
      .toLowerCase()
      .replace(/[^\w\s-]/g, '')
      .replace(/\s+/g, '-')
      .replace(/-+/g, '-')
      .trim();
  }

  private async saveIndex(): Promise<void> {
    const indexPath = path.join(this.config.path, INDEX_FILE);
    const data = this.search.export();
    fs.writeFileSync(indexPath, JSON.stringify(data, null, 2));

    // Update config
    const configPath = path.join(this.config.path, CONFIG_FILE);
    if (fs.existsSync(configPath)) {
      const meta: VaultMeta = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
      meta.lastUpdated = new Date().toISOString();
      meta.documentCount = this.search.size;
      fs.writeFileSync(configPath, JSON.stringify(meta, null, 2));
    }
  }

  private async createTemplates(): Promise<void> {
    const templatesPath = path.join(this.config.path, 'templates');
    if (!fs.existsSync(templatesPath)) {
      fs.mkdirSync(templatesPath, { recursive: true });
    }

    const moduleDir = path.dirname(fileURLToPath(import.meta.url));
    const candidates = [
      path.resolve(moduleDir, '../templates'),
      path.resolve(moduleDir, '../../templates')
    ];
    const builtinDir = candidates.find(dir => fs.existsSync(dir) && fs.statSync(dir).isDirectory());
    if (!builtinDir) return;

    for (const entry of fs.readdirSync(builtinDir, { withFileTypes: true })) {
      if (!entry.isFile() || !entry.name.endsWith('.md')) continue;
      if (entry.name === 'daily.md') continue;
      const sourcePath = path.join(builtinDir, entry.name);
      const targetPath = path.join(templatesPath, entry.name);
      if (!fs.existsSync(targetPath)) {
        fs.copyFileSync(sourcePath, targetPath);
      }
    }
  }

  private generateReadme(): string {
    return `# ${this.config.name} 🐘

An elephant never forgets.

## Structure

${this.config.categories.map(c => `- \`/${c}/\` — ${this.getCategoryDescription(c)}`).join('\n')}

## Quick Search

\`\`\`bash
clawvault search "query"
\`\`\`

## Quick Capture

\`\`\`bash
clawvault store --category inbox --title "note" --content "..."
\`\`\`

---

*Managed by [ClawVault](https://github.com/Versatly/clawvault)*
`;
  }

  private getCategoryDescription(category: string): string {
    const descriptions: { [key: string]: string } = {
      // Memory type categories (Benthic's taxonomy)
      facts: 'Raw information, data points, things that are true',
      feelings: 'Emotional states, reactions, energy levels',
      decisions: 'Choices made with context and reasoning',
      lessons: 'What I learned, insights, patterns observed',
      commitments: 'Promises, goals, obligations to fulfill',
      preferences: 'Likes, dislikes, how I want things',
      people: 'Relationships, one file per person',
      projects: 'Active work, ventures, ongoing efforts',
      // System categories
      handoffs: 'Session bridges — what I was doing, what comes next',
      transcripts: 'Session summaries and logs',
      goals: 'Long-term and short-term objectives',
      patterns: 'Recurring behaviors (→ lessons)',
      inbox: 'Quick capture → process later',
      templates: 'Templates for each document type'
    };
    return descriptions[category] || category;
  }
}

/**
 * Find and open the nearest vault (walks up directory tree)
 */
export async function findVault(startPath: string = process.cwd()): Promise<ClawVault | null> {
  let current = path.resolve(startPath);
  
  while (current !== path.dirname(current)) {
    const configPath = path.join(current, CONFIG_FILE);
    if (fs.existsSync(configPath)) {
      const vault = new ClawVault(current);
      await vault.load();
      return vault;
    }
    current = path.dirname(current);
  }
  
  return null;
}

/**
 * Create a new vault
 */
export async function createVault(vaultPath: string, options: Partial<VaultConfig> = {}): Promise<ClawVault> {
  const vault = new ClawVault(vaultPath);
  await vault.init(options);
  return vault;
}
```

### src/types.ts

```typescript
/**
 * ClawVault Types - The elephant's memory structure
 */

export interface VaultConfig {
  /** Root path of the vault */
  path: string;
  /** Name of the vault */
  name: string;
  /** Categories to create on init */
  categories: string[];
  /** qmd collection name (defaults to vault name if not set) */
  qmdCollection?: string;
  /** Root path for qmd collection (defaults to vault path) */
  qmdRoot?: string;
  /** Custom templates path (optional) */
  templatesPath?: string;
}

export interface VaultMeta {
  name: string;
  version: string;
  created: string;
  lastUpdated: string;
  categories: string[];
  documentCount: number;
  /** qmd collection name (defaults to vault name if not set) */
  qmdCollection?: string;
  /** Root path for qmd collection (defaults to vault path) */
  qmdRoot?: string;
}

export interface Document {
  /** Unique ID (relative path without extension) */
  id: string;
  /** Full file path */
  path: string;
  /** Category (folder name) */
  category: string;
  /** Document title */
  title: string;
  /** Raw content */
  content: string;
  /** Frontmatter metadata */
  frontmatter: Record<string, unknown>;
  /** Extracted wiki-links [[like-this]] */
  links: string[];
  /** Tags extracted from content */
  tags: string[];
  /** Last modified timestamp */
  modified: Date;
}

export interface SearchResult {
  /** Document that matched */
  document: Document;
  /** Relevance score (0-1) */
  score: number;
  /** Matching snippet */
  snippet: string;
  /** Which terms matched */
  matchedTerms: string[];
}

export interface SearchOptions {
  /** Max results to return */
  limit?: number;
  /** Minimum score threshold (0-1) */
  minScore?: number;
  /** Filter by category */
  category?: string;
  /** Filter by tags */
  tags?: string[];
  /** Include full content in results */
  fullContent?: boolean;
}

export interface StoreOptions {
  /** Category to store in */
  category: string;
  /** Document title (used for filename) */
  title: string;
  /** Content body */
  content: string;
  /** Frontmatter metadata */
  frontmatter?: Record<string, unknown>;
  /** Override existing file */
  overwrite?: boolean;
  /** Trigger qmd update after storing */
  qmdUpdate?: boolean;
  /** Trigger qmd embed after storing (implies qmdUpdate) */
  qmdEmbed?: boolean;
}

export interface SyncOptions {
  /** Target directory to sync to */
  target: string;
  /** Delete files in target not in source */
  deleteOrphans?: boolean;
  /** Dry run - don't actually sync */
  dryRun?: boolean;
}

export interface SyncResult {
  copied: string[];
  deleted: string[];
  unchanged: string[];
  errors: string[];
}

export type Category = 
  | 'preferences'
  | 'decisions'
  | 'patterns'
  | 'people'
  | 'projects'
  | 'goals'
  | 'transcripts'
  | 'inbox'
  | 'templates'
  | 'facts'
  | 'feelings'
  | 'lessons'
  | 'commitments'
  | 'handoffs'
  | string;

export const DEFAULT_CATEGORIES: Category[] = [
  'preferences',
  'decisions',
  'patterns',
  'people',
  'projects',
  'goals',
  'transcripts',
  'inbox',
  'templates'
];

/**
 * Memory Type Taxonomy (Benthic's 8 categories)
 * Knowing WHAT KIND of thing helps you know WHERE to put it
 */
export type MemoryType = 
  | 'fact'        // Raw information, data points
  | 'feeling'     // Emotional states, reactions, moods
  | 'decision'    // Choices made with reasoning
  | 'lesson'      // What I learned, insights, patterns
  | 'commitment'  // Promises, goals, obligations
  | 'preference'  // Likes, dislikes, how I want things
  | 'relationship'// People, connections, dynamics
  | 'project';    // Active work, ventures, ongoing efforts

export const MEMORY_TYPES: MemoryType[] = [
  'fact', 'feeling', 'decision', 'lesson', 
  'commitment', 'preference', 'relationship', 'project'
];

/**
 * Memory type to category mapping
 */
export const TYPE_TO_CATEGORY: Record<MemoryType, Category> = {
  fact: 'facts',
  feeling: 'feelings',
  decision: 'decisions',
  lesson: 'lessons',
  commitment: 'commitments',
  preference: 'preferences',
  relationship: 'people',
  project: 'projects'
};

/**
 * Handoff document - bridges sessions
 */
export interface HandoffDocument {
  /** When this handoff was created */
  created: string;
  /** Session key or identifier */
  sessionKey?: string;
  /** What I was working on */
  workingOn: string[];
  /** What is currently blocked */
  blocked: string[];
  /** What comes next */
  nextSteps: string[];
  /** Emotional state/energy */
  feeling?: string;
  /** Key decisions made */
  decisions?: string[];
  /** Open questions */
  openQuestions?: string[];
}

/**
 * Session recap - who I was when I woke up
 */
export interface SessionRecap {
  /** When recap was generated */
  generated: string;
  /** Recent handoffs (last N) */
  recentHandoffs: HandoffDocument[];
  /** Active projects */
  activeProjects: string[];
  /** Pending commitments */
  pendingCommitments: string[];
  /** Recent decisions made */
  recentDecisions?: string[];
  /** Recent lessons learned */
  recentLessons: string[];
  /** Key relationships to remember */
  keyRelationships: string[];
  /** Current emotional arc */
  emotionalArc?: string;
}

export const DEFAULT_CONFIG: Partial<VaultConfig> = {
  categories: DEFAULT_CATEGORIES
};
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "lib": ["ES2022"],
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

