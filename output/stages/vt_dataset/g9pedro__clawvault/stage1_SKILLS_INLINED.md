---
name: clawvault
version: "2.5.11"
description: Agent memory system with memory graph, context profiles, checkpoint/recover, structured storage, semantic search, and observational memory. Use when: storing/searching memories, preventing context death, graph-aware context retrieval, repairing broken sessions. Don't use when: general file I/O.
author: Versatly
repository: https://github.com/Versatly/clawvault
homepage: https://clawvault.dev
user-invocable: true
always: false
openclaw: {"emoji":"🐘","requires":{"bins":["clawvault","qmd"]}}
requires: {"bins":["clawvault","qmd"],"env_optional":["CLAWVAULT_PATH","OPENCLAW_HOME","OPENCLAW_STATE_DIR","GEMINI_API_KEY"]}
install: [{"id":"node","kind":"node","package":"clawvault","bins":["clawvault"],"label":"Install ClawVault CLI (npm)"},{"id":"qmd","kind":"node","package":"github:tobi/qmd","bins":["qmd"],"label":"Install qmd backend (required for query/context workflows)"}]
metadata: {"openclaw":{"emoji":"🐘","requires":{"bins":["clawvault","qmd"]},"install":[{"id":"node","kind":"node","package":"clawvault","bins":["clawvault"],"label":"Install ClawVault CLI (npm)"},{"id":"qmd","kind":"node","package":"github:tobi/qmd","bins":["qmd"],"label":"Install qmd backend (required for query/context workflows)"}],"env_optional":["CLAWVAULT_PATH","OPENCLAW_HOME","OPENCLAW_STATE_DIR","GEMINI_API_KEY"],"homepage":"https://clawvault.dev"}}
---

# ClawVault 🐘

An elephant never forgets. Structured memory for OpenClaw agents.

> **Built for [OpenClaw](https://openclaw.ai)**. Canonical install: npm CLI + hook install + hook enable.

## Security & Transparency

**What this skill does:**
- Reads/writes markdown files in your vault directory (`CLAWVAULT_PATH` or auto-discovered)
- `repair-session` reads and modifies OpenClaw session transcripts (`~/.openclaw/agents/`) — creates backups before writing
- Provides an OpenClaw **hook pack** (`hooks/clawvault/handler.js`) with lifecycle events (`gateway:startup`, `gateway:heartbeat`, `command:new`, `session:start`, `compaction:memoryFlush`, `cron.weekly`). Hook is opt-in and must be installed/enabled.
- `observe --compress` makes LLM API calls (Gemini Flash by default) to compress session transcripts into observations

**Environment variables used:**
- `CLAWVAULT_PATH` — vault location (optional, auto-discovered if not set)
- `OPENCLAW_HOME` / `OPENCLAW_STATE_DIR` — used by `repair-session` to find session transcripts
- `GEMINI_API_KEY` — used by `observe` for LLM compression (optional, only if using observe features)

**No cloud sync — all data stays local. No network calls except LLM API for observe compression.**

**This is a full CLI tool, not instruction-only.** It writes files, registers hooks, and runs code.

**Auditability:** the published ClawHub skill bundle includes `SKILL.md`, `HOOK.md`, and `hooks/clawvault/handler.js` so users can inspect hook behavior before enabling it.

## Install (Canonical)

```bash
npm install -g clawvault
openclaw hooks install clawvault
openclaw hooks enable clawvault

# Verify and reload
openclaw hooks list --verbose
openclaw hooks info clawvault
openclaw hooks check
# restart gateway process
```

`clawhub install clawvault` can install skill guidance, but does not replace explicit hook pack installation.

### Recommended Safe Install Flow

```bash
# 1) Review package metadata before install
npm view clawvault version dist.integrity dist.tarball repository.url

# 2) Install CLI + qmd dependency
npm install -g clawvault@latest
npm install -g github:tobi/qmd

# 3) Install hook pack, but DO NOT enable yet
openclaw hooks install clawvault

# 4) Review hook source locally before enabling
node -e "const fs=require('fs');const p='hooks/clawvault/handler.js';console.log(fs.existsSync(p)?p:'hook file not found in current directory')"
openclaw hooks info clawvault

# 5) Enable only after review
openclaw hooks enable clawvault
openclaw hooks check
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

## Reality Checks Before Use

```bash
# Verify runtime compatibility with current OpenClaw setup
clawvault compat

# Verify qmd is available
qmd --version

# Verify OpenClaw CLI is installed in this shell
openclaw --version
```

ClawVault currently depends on `qmd` for core vault/query flows.

## Current Feature Set

### Memory Graph

ClawVault builds a typed knowledge graph from wiki-links, tags, and frontmatter:

```bash
# View graph summary
clawvault graph

# Refresh graph index
clawvault graph --refresh
```

Graph is stored at `.clawvault/graph-index.json` — schema versioned, incremental rebuild.

### Graph-Aware Context Retrieval

```bash
# Default context (semantic + graph neighbors)
clawvault context "database decision"

# With a profile preset
clawvault context --profile planning "Q1 roadmap"
clawvault context --profile incident "production outage"
clawvault context --profile handoff "session end"

# Auto profile (used by OpenClaw hook)
clawvault context --profile auto "current task"
```

### Context Profiles

| Profile | Purpose |
|---------|---------|
| `default` | Balanced retrieval |
| `planning` | Broader strategic context |
| `incident` | Recent events, blockers, urgent items |
| `handoff` | Session transition context |
| `auto` | Hook-selected profile based on session intent |

### OpenClaw Compatibility Diagnostics

```bash
# Check hook wiring, event routing, handler safety
clawvault compat

# Strict mode for CI
clawvault compat --strict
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

Append this checklist to existing memory instructions. Do not replace your full AGENTS.md behavior unless you intend to.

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

- **qmd not installed** — install qmd, then confirm with `qmd --version`
- **No ClawVault found** — run `clawvault init` or set `CLAWVAULT_PATH`
- **CLAWVAULT_PATH missing** — run `clawvault shell-init` and add to shell rc
- **Too many orphan links** — run `clawvault link --orphans`
- **Inbox backlog warning** — process or archive inbox items
- **"unexpected tool_use_id" error** — run `clawvault repair-session`
- **OpenClaw integration drift** — run `clawvault compat`
- **Hook enable fails / hook not found** — run `openclaw hooks install clawvault`, then `openclaw hooks enable clawvault`, restart gateway, and verify via `openclaw hooks list --verbose`
- **Graph out of date** — run `clawvault graph --refresh`
- **Wrong context for task** — try `clawvault context --profile incident` or `--profile planning`

## Stability Snapshot

- Typecheck passes (`npm run typecheck`)
- Test suite passes (`449/449`)
- Cross-platform path handling hardened for Windows in:
  - qmd URI/document path normalization
  - WebDAV path safety and filesystem resolution
  - shell-init output expectations
- OpenClaw runtime wiring validated by `clawvault compat --strict` (requires local `openclaw` binary for full runtime validation)

## Integration with qmd

ClawVault uses [qmd](https://github.com/tobi/qmd) for search:

```bash
# Install qmd
bun install -g github:tobi/qmd

# Alternative
npm install -g github:tobi/qmd

# Add vault as collection
qmd collection add /path/to/vault --name my-memory --mask "**/*.md"

# Update index
qmd update && qmd embed
```

## Environment Variables

- `CLAWVAULT_PATH` — Default vault path (skips auto-discovery)
- `OPENCLAW_HOME` — OpenClaw home directory (used by repair-session)
- `OPENCLAW_STATE_DIR` — OpenClaw state directory (used by repair-session)
- `GEMINI_API_KEY` — Used by `observe` for LLM-powered compression (optional)

## Links

- npm: https://www.npmjs.com/package/clawvault
- GitHub: https://github.com/Versatly/clawvault
- Issues: https://github.com/Versatly/clawvault/issues

## [Additional Markdown]

### hooks/clawvault/HOOK.md

---
name: clawvault
description: "Context resilience - recovery detection, auto-checkpoint, and session context injection"
metadata:
  openclaw:
    emoji: "🐘"
    events: ["gateway:startup", "gateway:heartbeat", "command:new", "session:start", "compaction:memoryFlush", "cron.weekly"]
    requires:
      bins: ["clawvault"]
---

# ClawVault Hook

Integrates ClawVault's context death resilience into OpenClaw:

- **On gateway startup**: Checks for context death, alerts agent
- **On heartbeat**: Runs cheap threshold checks and observes active sessions when needed
- **On /new command**: Auto-checkpoints before session reset
- **On context compaction**: Forces incremental observation flush before context is lost
- **On session start**: Injects relevant vault context for the initial prompt
- **On weekly cron**: Runs `clawvault reflect` every Sunday midnight (UTC)

## Installation

```bash
npm install -g clawvault
openclaw hooks install clawvault
openclaw hooks enable clawvault

# Verify
openclaw hooks list --verbose
openclaw hooks info clawvault
openclaw hooks check
```

After enabling, restart your OpenClaw gateway process so hook registration reloads.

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

### Session Start

1. Extracts the initial user prompt (`context.initialPrompt` or first user message)
2. Runs `clawvault context "<prompt>" --format json --profile auto -v <vaultPath>`
   - Delegates profile selection to the shared context intent policy (`incident`, `planning`, `handoff`, or `default`)
3. Injects up to 4 relevant context bullets into session messages

Injection format:

```text
[ClawVault] Relevant context for this task:
- <title> (<age>): <snippet>
- <title> (<age>): <snippet>
```

### Event Compatibility

The hook accepts canonical OpenClaw events (`gateway:startup`, `gateway:heartbeat`, `command:new`, `session:start`, `compaction:memoryFlush`, `cron.weekly`) and tolerates alias payload shapes (`event`, `eventName`, `name`, `hook`, `trigger`) to remain robust across runtime wrappers.

## Configuration Notes

The hook auto-detects vault path via:

1. `CLAWVAULT_PATH` environment variable
2. Walking up from cwd to find `.clawvault.json`

If `openclaw hooks enable clawvault` fails with hook-not-found, run `openclaw hooks install clawvault` first and verify discovery with `openclaw hooks list --verbose`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "g9pedro",
  "slug": "clawvault",
  "displayName": "ClawVault",
  "latest": {
    "version": "2.5.13",
    "publishedAt": 1771202098628,
    "commit": "https://github.com/openclaw/skills/commit/931065fc3c101a5cb0da4ea8272913f6ef06f639"
  },
  "history": [
    {
      "version": "2.4.6",
      "publishedAt": 1771160447397,
      "commit": "https://github.com/openclaw/skills/commit/fd0ad2039ee02acf84adf26132a7e5396881254d"
    },
    {
      "version": "2.4.2",
      "publishedAt": 1771066358311,
      "commit": "https://github.com/openclaw/skills/commit/7b6176dbc67f156bc720a5e126c0700812def2be"
    },
    {
      "version": "2.0.4",
      "publishedAt": 1771026280884,
      "commit": "https://github.com/openclaw/skills/commit/ed92501b64eed75563a9d39a0a370e8af162022d"
    },
    {
      "version": "1.12.1",
      "publishedAt": 1770942381827,
      "commit": "https://github.com/openclaw/skills/commit/17e0ffbf95b7363996ce89f1cd00d34379751a5f"
    },
    {
      "version": "1.12.0",
      "publishedAt": 1770940053141,
      "commit": "https://github.com/openclaw/skills/commit/293b7419f1803ebf4df26f281947a35c3a9223b1"
    },
    {
      "version": "1.11.9",
      "publishedAt": 1770922508119,
      "commit": "https://github.com/openclaw/skills/commit/a94c7c26efa41b7b470080ef7a7b610c6cedc912"
    },
    {
      "version": "1.11.6",
      "publishedAt": 1770918662060,
      "commit": "https://github.com/openclaw/skills/commit/9a37c8f6161164eb0a13a5e476cf3388b8ad8578"
    },
    {
      "version": "1.11.4",
      "publishedAt": 1770918057929,
      "commit": "https://github.com/openclaw/skills/commit/a1c1948cb7062111faa38c528ea0a34fc6e5a84d"
    },
    {
      "version": "1.11.3",
      "publishedAt": 1770917359403,
      "commit": "https://github.com/openclaw/skills/commit/c8db5710264b9c7f3b25e53a7bc88d41579f8126"
    },
    {
      "version": "1.11.2",
      "publishedAt": 1770917199567,
      "commit": "https://github.com/openclaw/skills/commit/552cbc9e76006c305afee29ca536537c27c3a984"
    },
    {
      "version": "1.10.2",
      "publishedAt": 1770874251679,
      "commit": "https://github.com/openclaw/skills/commit/cd9b9a3f8f8b1d24ae58485adf348daad3e3625c"
    },
    {
      "version": "1.8.3",
      "publishedAt": 1770686102488,
      "commit": "https://github.com/openclaw/skills/commit/90a5960b6dbfc3de3e9164721b547e3414d99bce"
    },
    {
      "version": "1.5.1",
      "publishedAt": 1770378436001,
      "commit": "https://github.com/openclaw/skills/commit/149becd54940afc3b3720ddb9dcbd16d7c457b8c"
    },
    {
      "version": "1.4.2",
      "publishedAt": 1770344636643,
      "commit": "https://github.com/openclaw/skills/commit/a9de21d55ab19266932dea6449fb718e1e33b613"
    },
    {
      "version": "1.3.2",
      "publishedAt": 1770176476698,
      "commit": "https://github.com/clawdbot/skills/commit/076c1ec700ed392acab93578074587fcc20a82a3"
    },
    {
      "version": "1.3.1",
      "publishedAt": 1769946356016,
      "commit": "https://github.com/clawdbot/skills/commit/4bdf924a3f647b6c42926bdfde435b906a699a49"
    }
  ]
}
```

### hooks/clawvault/handler.js

```javascript
/**
 * ClawVault OpenClaw Hook
 * 
 * Provides automatic context death resilience:
 * - gateway:startup → detect context death, inject recovery info
 * - gateway:heartbeat → cheap active-session threshold checks
 * - command:new → auto-checkpoint before session reset
 * - compaction:memoryFlush → force active-session flush before compaction
 * - session:start → inject relevant context for first user prompt
 * 
 * SECURITY: Uses execFileSync (no shell) to prevent command injection
 */

import { execFileSync } from 'child_process';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';

const MAX_CONTEXT_RESULTS = 4;
const MAX_CONTEXT_PROMPT_LENGTH = 500;
const MAX_CONTEXT_SNIPPET_LENGTH = 220;
const MAX_RECAP_RESULTS = 6;
const MAX_RECAP_SNIPPET_LENGTH = 220;
const EVENT_NAME_SEPARATOR_RE = /[.:/]/g;
const OBSERVE_CURSOR_FILE = 'observe-cursors.json';
const ONE_KIB = 1024;
const ONE_MIB = ONE_KIB * ONE_KIB;
const SMALL_SESSION_THRESHOLD_BYTES = 50 * ONE_KIB;
const MEDIUM_SESSION_THRESHOLD_BYTES = 150 * ONE_KIB;
const LARGE_SESSION_THRESHOLD_BYTES = 300 * ONE_KIB;

// Sanitize string for safe display (prevent prompt injection via control chars)
function sanitizeForDisplay(str) {
  if (typeof str !== 'string') return '';
  // Remove control characters, limit length, escape markdown
  return str
    .replace(/[\x00-\x1f\x7f]/g, '') // Remove control chars
    .replace(/[`*_~\[\]]/g, '\\$&')  // Escape markdown
    .slice(0, 200);                   // Limit length
}

// Sanitize prompt before passing to CLI command
function sanitizePromptForContext(str) {
  if (typeof str !== 'string') return '';
  return str
    .replace(/[\x00-\x1f\x7f]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, MAX_CONTEXT_PROMPT_LENGTH);
}

function sanitizeSessionKey(str) {
  if (typeof str !== 'string') return '';
  const trimmed = str.trim();
  if (!/^agent:[a-zA-Z0-9_-]+:[a-zA-Z0-9:_-]+$/.test(trimmed)) {
    return '';
  }
  return trimmed.slice(0, 200);
}

function extractSessionKey(event) {
  const candidates = [
    event?.sessionKey,
    event?.context?.sessionKey,
    event?.session?.key,
    event?.context?.session?.key,
    event?.metadata?.sessionKey
  ];

  for (const candidate of candidates) {
    const key = sanitizeSessionKey(candidate);
    if (key) return key;
  }

  return '';
}

function extractAgentIdFromSessionKey(sessionKey) {
  const match = /^agent:([^:]+):/.exec(sessionKey);
  if (!match?.[1]) return '';
  const agentId = match[1].trim();
  if (!/^[a-zA-Z0-9_-]{1,100}$/.test(agentId)) return '';
  return agentId;
}

function sanitizeAgentId(agentId) {
  if (typeof agentId !== 'string') return '';
  const normalized = agentId.trim();
  if (!/^[a-zA-Z0-9_-]{1,100}$/.test(normalized)) return '';
  return normalized;
}

function normalizeAbsoluteEnvPath(value) {
  if (typeof value !== 'string') return null;
  const trimmed = value.trim();
  if (!trimmed) return null;
  const resolved = path.resolve(trimmed);
  if (!path.isAbsolute(resolved)) return null;
  return resolved;
}

function getOpenClawAgentsDir() {
  const stateDir = normalizeAbsoluteEnvPath(process.env.OPENCLAW_STATE_DIR);
  if (stateDir) {
    return path.join(stateDir, 'agents');
  }

  const openClawHome = normalizeAbsoluteEnvPath(process.env.OPENCLAW_HOME);
  if (openClawHome) {
    return path.join(openClawHome, 'agents');
  }

  return path.join(os.homedir(), '.openclaw', 'agents');
}

function getObserveCursorPath(vaultPath) {
  return path.join(vaultPath, '.clawvault', OBSERVE_CURSOR_FILE);
}

function loadObserveCursors(vaultPath) {
  const cursorPath = getObserveCursorPath(vaultPath);
  if (!fs.existsSync(cursorPath)) {
    return {};
  }

  try {
    const parsed = JSON.parse(fs.readFileSync(cursorPath, 'utf-8'));
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
      return {};
    }
    return parsed;
  } catch {
    return {};
  }
}

function getScaledObservationThresholdBytes(fileSizeBytes) {
  if (!Number.isFinite(fileSizeBytes) || fileSizeBytes <= 0) {
    return SMALL_SESSION_THRESHOLD_BYTES;
  }
  if (fileSizeBytes < ONE_MIB) {
    return SMALL_SESSION_THRESHOLD_BYTES;
  }
  if (fileSizeBytes <= 5 * ONE_MIB) {
    return MEDIUM_SESSION_THRESHOLD_BYTES;
  }
  return LARGE_SESSION_THRESHOLD_BYTES;
}

function parseSessionIndex(agentId) {
  const sessionsDir = path.join(getOpenClawAgentsDir(), agentId, 'sessions');
  const sessionsJsonPath = path.join(sessionsDir, 'sessions.json');
  if (!fs.existsSync(sessionsJsonPath)) {
    return { sessionsDir, index: {} };
  }

  try {
    const parsed = JSON.parse(fs.readFileSync(sessionsJsonPath, 'utf-8'));
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
      return { sessionsDir, index: {} };
    }
    return { sessionsDir, index: parsed };
  } catch {
    return { sessionsDir, index: {} };
  }
}

function shouldObserveActiveSessions(vaultPath, agentId) {
  const cursors = loadObserveCursors(vaultPath);
  const { sessionsDir, index } = parseSessionIndex(agentId);
  const entries = Object.entries(index);
  if (entries.length === 0) {
    return false;
  }

  for (const [sessionKey, value] of entries) {
    if (!value || typeof value !== 'object') continue;
    const sessionId = typeof value.sessionId === 'string' ? value.sessionId.trim() : '';
    if (!/^[a-zA-Z0-9._-]{1,200}$/.test(sessionId)) continue;

    const filePath = path.join(sessionsDir, `${sessionId}.jsonl`);
    let stat;
    try {
      stat = fs.statSync(filePath);
    } catch {
      continue;
    }
    if (!stat.isFile()) continue;

    const fileSize = stat.size;
    const cursorEntry = cursors[sessionId];
    const previousOffset = Number.isFinite(cursorEntry?.lastObservedOffset)
      ? Math.max(0, Number(cursorEntry.lastObservedOffset))
      : 0;
    const startOffset = previousOffset <= fileSize ? previousOffset : 0;
    const newBytes = Math.max(0, fileSize - startOffset);
    const thresholdBytes = getScaledObservationThresholdBytes(fileSize);

    if (newBytes >= thresholdBytes) {
      console.log(`[clawvault] Active observe trigger: ${sessionKey} (+${newBytes}B >= ${thresholdBytes}B)`);
      return true;
    }
  }

  return false;
}

function extractTextFromMessage(message) {
  if (typeof message === 'string') return message;
  if (!message || typeof message !== 'object') return '';

  const content = message.content ?? message.text ?? message.message;
  if (typeof content === 'string') return content;

  if (Array.isArray(content)) {
    return content
      .map((part) => {
        if (typeof part === 'string') return part;
        if (!part || typeof part !== 'object') return '';
        if (typeof part.text === 'string') return part.text;
        if (typeof part.content === 'string') return part.content;
        return '';
      })
      .filter(Boolean)
      .join(' ');
  }

  return '';
}

function isUserMessage(message) {
  if (typeof message === 'string') return true;
  if (!message || typeof message !== 'object') return false;
  const role = typeof message.role === 'string' ? message.role.toLowerCase() : '';
  const type = typeof message.type === 'string' ? message.type.toLowerCase() : '';
  return role === 'user' || role === 'human' || type === 'user';
}

function extractInitialPrompt(event) {
  const fromContext = sanitizePromptForContext(event?.context?.initialPrompt);
  if (fromContext) return fromContext;

  const candidates = [
    event?.context?.messages,
    event?.context?.initialMessages,
    event?.context?.history,
    event?.messages
  ];

  for (const list of candidates) {
    if (!Array.isArray(list)) continue;
    for (const message of list) {
      if (!isUserMessage(message)) continue;
      const text = sanitizePromptForContext(extractTextFromMessage(message));
      if (text) return text;
    }
  }

  return '';
}

function truncateSnippet(snippet) {
  const safe = sanitizeForDisplay(snippet).replace(/\s+/g, ' ').trim();
  if (safe.length <= MAX_CONTEXT_SNIPPET_LENGTH) return safe;
  return `${safe.slice(0, MAX_CONTEXT_SNIPPET_LENGTH - 3).trimEnd()}...`;
}

function truncateRecapSnippet(snippet) {
  const safe = sanitizeForDisplay(snippet).replace(/\s+/g, ' ').trim();
  if (safe.length <= MAX_RECAP_SNIPPET_LENGTH) return safe;
  return `${safe.slice(0, MAX_RECAP_SNIPPET_LENGTH - 3).trimEnd()}...`;
}

function parseContextJson(output) {
  try {
    const parsed = JSON.parse(output);
    if (!parsed || !Array.isArray(parsed.context)) return [];

    return parsed.context
      .slice(0, MAX_CONTEXT_RESULTS)
      .map((entry) => ({
        title: sanitizeForDisplay(entry?.title || 'Untitled'),
        age: sanitizeForDisplay(entry?.age || 'unknown age'),
        snippet: truncateSnippet(entry?.snippet || '')
      }))
      .filter((entry) => entry.snippet);
  } catch {
    return [];
  }
}

function parseSessionRecapJson(output) {
  try {
    const parsed = JSON.parse(output);
    if (!parsed || !Array.isArray(parsed.messages)) return [];

    return parsed.messages
      .map((entry) => {
        if (!entry || typeof entry !== 'object') return null;
        const role = typeof entry.role === 'string' ? entry.role.toLowerCase() : '';
        if (role !== 'user' && role !== 'assistant') return null;
        const text = truncateRecapSnippet(typeof entry.text === 'string' ? entry.text : '');
        if (!text) return null;
        return {
          role: role === 'user' ? 'User' : 'Assistant',
          text
        };
      })
      .filter(Boolean)
      .slice(-MAX_RECAP_RESULTS);
  } catch {
    return [];
  }
}

function formatSessionContextInjection(recapEntries, memoryEntries) {
  const lines = ['[ClawVault] Session context restored:', '', 'Recent conversation:'];

  if (recapEntries.length === 0) {
    lines.push('- No recent user/assistant turns found for this session.');
  } else {
    for (const entry of recapEntries) {
      lines.push(`- ${entry.role}: ${entry.text}`);
    }
  }

  lines.push('', 'Relevant memories:');
  if (memoryEntries.length === 0) {
    lines.push('- No relevant vault memories found for the current prompt.');
  } else {
    for (const entry of memoryEntries) {
      lines.push(`- ${entry.title} (${entry.age}): ${entry.snippet}`);
    }
  }

  return lines.join('\n');
}

function injectSystemMessage(event, message) {
  if (!event.messages || !Array.isArray(event.messages)) return false;

  if (event.messages.length === 0) {
    event.messages.push(message);
    return true;
  }

  const first = event.messages[0];
  if (first && typeof first === 'object' && !Array.isArray(first)) {
    if ('role' in first || 'content' in first) {
      event.messages.push({ role: 'system', content: message });
      return true;
    }
    if ('type' in first || 'text' in first) {
      event.messages.push({ type: 'system', text: message });
      return true;
    }
  }

  event.messages.push(message);
  return true;
}

function normalizeEventToken(value) {
  if (typeof value !== 'string') return '';
  return value
    .trim()
    .toLowerCase()
    .replace(/\s+/g, '')
    .replace(EVENT_NAME_SEPARATOR_RE, ':');
}

function eventMatches(event, type, action) {
  const normalizedExpected = `${normalizeEventToken(type)}:${normalizeEventToken(action)}`;
  const normalizedType = normalizeEventToken(event?.type);
  const normalizedAction = normalizeEventToken(event?.action);

  if (normalizedType && normalizedAction) {
    if (`${normalizedType}:${normalizedAction}` === normalizedExpected) {
      return true;
    }
  }

  const aliases = [
    event?.event,
    event?.name,
    event?.hook,
    event?.trigger,
    event?.eventName
  ];

  for (const alias of aliases) {
    const normalizedAlias = normalizeEventToken(alias);
    if (!normalizedAlias) continue;
    if (normalizedAlias === normalizedExpected) {
      return true;
    }
  }

  return false;
}

function eventIncludesToken(event, token) {
  const normalizedToken = normalizeEventToken(token);
  if (!normalizedToken) return false;

  const values = [
    event?.type,
    event?.action,
    event?.event,
    event?.name,
    event?.hook,
    event?.trigger,
    event?.eventName
  ];

  return values
    .map((value) => normalizeEventToken(value))
    .filter(Boolean)
    .some((value) => value.includes(normalizedToken));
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
function runClawvault(args, options = {}) {
  const timeoutMs = Number.isFinite(options.timeoutMs) ? Math.max(1000, Number(options.timeoutMs)) : 15000;
  try {
    // Use execFileSync to avoid shell injection
    // Arguments are passed as array, not interpolated into shell
    const output = execFileSync('clawvault', args, {
      encoding: 'utf-8',
      timeout: timeoutMs,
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

function resolveAgentIdForEvent(event) {
  const fromSessionKey = extractAgentIdFromSessionKey(extractSessionKey(event));
  if (fromSessionKey) return fromSessionKey;

  const fromEnv = sanitizeAgentId(process.env.OPENCLAW_AGENT_ID);
  if (fromEnv) return fromEnv;

  return 'main';
}

function runObserverCron(vaultPath, agentId, options = {}) {
  const args = ['observe', '--cron', '--agent', agentId, '-v', vaultPath];
  if (Number.isFinite(options.minNewBytes) && Number(options.minNewBytes) > 0) {
    args.push('--min-new', String(Math.floor(Number(options.minNewBytes))));
  }

  const result = runClawvault(args, { timeoutMs: 120000 });
  if (!result.success) {
    console.warn(`[clawvault] Observer cron failed (${options.reason || 'unknown reason'})`);
    return false;
  }

  if (result.output) {
    console.log(`[clawvault] Observer cron: ${result.output}`);
  } else {
    console.log('[clawvault] Observer cron: complete');
  }
  return true;
}

function extractEventTimestamp(event) {
  const candidates = [
    event?.timestamp,
    event?.scheduledAt,
    event?.time,
    event?.context?.timestamp,
    event?.context?.scheduledAt
  ];
  for (const candidate of candidates) {
    if (!candidate) continue;
    const parsed = new Date(candidate);
    if (!Number.isNaN(parsed.getTime())) {
      return parsed;
    }
  }
  return null;
}

function isSundayMidnightUtc(date) {
  return date.getUTCDay() === 0 && date.getUTCHours() === 0 && date.getUTCMinutes() === 0;
}

async function handleWeeklyReflect(event) {
  const vaultPath = findVaultPath();
  if (!vaultPath) {
    console.log('[clawvault] No vault found, skipping weekly reflection');
    return;
  }

  const timestamp = extractEventTimestamp(event) || new Date();
  if (!isSundayMidnightUtc(timestamp)) {
    console.log('[clawvault] Weekly reflect skipped (not Sunday midnight UTC)');
    return;
  }

  const result = runClawvault(['reflect', '-v', vaultPath], { timeoutMs: 120000 });
  if (!result.success) {
    console.warn('[clawvault] Weekly reflection failed');
    return;
  }
  console.log('[clawvault] Weekly reflection complete');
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
    if (injectSystemMessage(event, alertMsg)) {
      console.warn('[clawvault] Context death detected, alert injected');
    }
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

  const agentId = resolveAgentIdForEvent(event);
  runObserverCron(vaultPath, agentId, {
    minNewBytes: 1,
    reason: 'command:new flush'
  });
}

// Handle session start - inject dynamic context for first prompt
async function handleSessionStart(event) {
  const vaultPath = findVaultPath();
  if (!vaultPath) {
    console.log('[clawvault] No vault found, skipping context injection');
    return;
  }

  const sessionKey = extractSessionKey(event);
  const prompt = extractInitialPrompt(event);
  let recapEntries = [];
  let memoryEntries = [];

  if (sessionKey) {
    console.log('[clawvault] Fetching session recap for context restoration');
    const recapArgs = ['session-recap', sessionKey, '--format', 'json'];
    const agentId = extractAgentIdFromSessionKey(sessionKey);
    if (agentId) {
      recapArgs.push('--agent', agentId);
    }

    const recapResult = runClawvault(recapArgs);
    if (!recapResult.success) {
      console.warn('[clawvault] Session recap lookup failed');
    } else {
      recapEntries = parseSessionRecapJson(recapResult.output);
    }
  } else {
    console.log('[clawvault] No session key found, skipping session recap');
  }

  if (prompt) {
    console.log('[clawvault] Fetching vault memories for session start prompt');
    const contextResult = runClawvault([
      'context',
      prompt,
      '--format', 'json',
      '--profile', 'auto',
      '-v', vaultPath
    ]);

    if (!contextResult.success) {
      console.warn('[clawvault] Context lookup failed');
    } else {
      memoryEntries = parseContextJson(contextResult.output);
    }
  } else {
    console.log('[clawvault] No initial prompt, skipping vault memory lookup');
  }

  if (recapEntries.length === 0 && memoryEntries.length === 0) {
    console.log('[clawvault] No session context available to inject');
    return;
  }

  if (injectSystemMessage(event, formatSessionContextInjection(recapEntries, memoryEntries))) {
    console.log(`[clawvault] Injected session context (${recapEntries.length} recap, ${memoryEntries.length} memories)`);
  } else {
    console.log('[clawvault] No message array available, skipping injection');
  }
}

// Handle heartbeat events - cheap stat-based trigger for active observation
async function handleHeartbeat(event) {
  const vaultPath = findVaultPath();
  if (!vaultPath) {
    console.log('[clawvault] No vault found, skipping heartbeat observation check');
    return;
  }

  const agentId = resolveAgentIdForEvent(event);
  if (!shouldObserveActiveSessions(vaultPath, agentId)) {
    console.log('[clawvault] Heartbeat: no sessions crossed active-observe threshold');
    return;
  }

  runObserverCron(vaultPath, agentId, { reason: 'heartbeat threshold crossed' });
}

// Handle context compaction - force flush any pending session deltas
async function handleContextCompaction(event) {
  const vaultPath = findVaultPath();
  if (!vaultPath) {
    console.log('[clawvault] No vault found, skipping compaction observation');
    return;
  }

  const agentId = resolveAgentIdForEvent(event);
  runObserverCron(vaultPath, agentId, {
    minNewBytes: 1,
    reason: 'context compaction'
  });
}

// Main handler - route events
const handler = async (event) => {
  try {
    if (eventMatches(event, 'gateway', 'startup')) {
      await handleStartup(event);
      return;
    }

    if (
      eventMatches(event, 'cron', 'weekly')
      || eventIncludesToken(event, 'cron:weekly')
    ) {
      await handleWeeklyReflect(event);
      return;
    }

    if (
      eventMatches(event, 'gateway', 'heartbeat')
      || eventMatches(event, 'session', 'heartbeat')
      || eventIncludesToken(event, 'heartbeat')
    ) {
      await handleHeartbeat(event);
      return;
    }

    if (
      eventMatches(event, 'compaction', 'memoryflush')
      || eventMatches(event, 'context', 'compaction')
      || eventMatches(event, 'context', 'compact')
      || eventIncludesToken(event, 'compaction')
      || eventIncludesToken(event, 'memoryflush')
    ) {
      await handleContextCompaction(event);
      return;
    }

    if (eventMatches(event, 'command', 'new')) {
      await handleNew(event);
      return;
    }

    if (eventMatches(event, 'session', 'start')) {
      await handleSessionStart(event);
      return;
    }
  } catch (err) {
    console.error('[clawvault] Hook error:', err.message || 'unknown error');
  }
};

export default handler;
```

