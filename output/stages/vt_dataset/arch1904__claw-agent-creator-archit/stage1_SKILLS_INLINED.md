---
name: claw-agent-creator-archit
description: >
  Create new OpenClaw agents for Arch's multi-agent system. Use this skill when asked to
  create, add, or set up a new OpenClaw agent, or when adding an agent to the system defined
  in ~/.openclaw/. Covers the full lifecycle: directory creation, workspace files (SOUL.md,
  IDENTITY.md, etc.), openclaw.json config, Telegram routing (bindings + groups + mention
  patterns), cron job creation with proper prompt engineering, and gateway restart. Includes
  hard-won lessons from building the Wire (News) agent — the first non-default agent in the
  system. Also use when modifying existing agent configs, adding cron jobs to agents, or
  debugging agent routing issues.
---

# OpenClaw Agent Creator

Create and configure agents for Arch's OpenClaw multi-agent system at `~/.openclaw/`.

## System Context

- **Owner**: Archit (Arch), Linux user `archit`, timezone America/Denver
- **Gateway**: Single process on port 18789 managing all agents
- **Bot**: One Telegram bot shared across all agents — routing determines which agent handles which chat
- **Existing agents**: Check `~/.openclaw/openclaw.json` → `agents.list[]` for current roster
- **Implementation history**: See `~/.openclaw/implementation-docs/` for the Wire agent reference implementation

## Agent Creation Workflow

### 1. Gather Requirements

Before creating anything, clarify with Arch:
- Agent name and ID (lowercase, no spaces for ID)
- Role and responsibilities (specific, not vague)
- Model tier: cheap (Kimi K2.5 only) or full cascade (include Claude Sonnet)
- Whether it needs a Telegram group for Q&A
- Whether it needs cron jobs (what schedule, what tasks)
- Whether heartbeat should be enabled or disabled

### 2. Stop the Gateway

```bash
openclaw gateway stop
```

**MANDATORY** before editing `openclaw.json` or `cron/jobs.json`. The gateway actively writes to `jobs.json` (updating job state after each cron run). Editing while the gateway runs causes race conditions and data loss.

### 3. Backup Config

```bash
cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.backup.$(date +%Y%m%d%H%M%S)
```

### 4. Create Directories

```bash
mkdir -p ~/.openclaw/workspace-<agent_id>/memory
mkdir -p ~/.openclaw/agents/<agent_id>/agent
```

**NEVER** reuse `agentDir` across agents — causes auth/session collisions.

### 5. Write Workspace Files

Use templates from `assets/templates/` as starting points. Every agent needs:

| File | Purpose | Required |
|------|---------|----------|
| `SOUL.md` | Personality, role, responsibilities, behavioral modes | Yes |
| `IDENTITY.md` | Quick-reference card (name, role, emoji) | Yes |
| `USER.md` | About Arch (copy from any existing agent workspace) | Yes |
| `AGENTS.md` | Workspace rules (boot sequence, memory, safety) | Yes |
| `HEARTBEAT.md` | Periodic task checklist (or comment if disabled) | Yes |

**SOUL.md is the most important file.** Be specific about responsibilities. Include behavioral modes if the agent operates differently in different contexts (e.g., briefing mode vs chat mode).

### 6. Edit openclaw.json — Agent Entry

Add to `agents.list[]`. See [references/config-schema.md](references/config-schema.md) for all valid fields.

Minimal entry:
```json
{
  "id": "<agent_id>",
  "name": "<Display Name>",
  "workspace": "/home/archit/.openclaw/workspace-<agent_id>",
  "agentDir": "/home/archit/.openclaw/agents/<agent_id>/agent",
  "identity": { "name": "<Display Name>" }
}
```

Common additions:
- `"model"` — Override the default model cascade. Exclude expensive models for worker agents.
- `"heartbeat": { "every": "0" }` — Disable heartbeat for cron-only agents.
- `"groupChat": { "mentionPatterns": ["@<id>", "@<Name>"] }` — Enable @mentions in groups.

**Only ONE agent** should have `"default": true` (currently Fossil). The default agent receives all unrouted messages.

### 7. Edit openclaw.json — Telegram Routing (if needed)

**THREE separate config changes are required.** Missing any one causes silent failures. See [references/telegram-routing.md](references/telegram-routing.md) for the full explanation.

1. **Group config** in `channels.telegram.groups`:
   ```json
   "-100XXXXXXXXXX": { "requireMention": false }
   ```

2. **Binding** in `bindings[]`:
   ```json
   { "agentId": "<id>", "match": { "channel": "telegram", "peer": { "kind": "group", "id": "-100XXXXXXXXXX" } } }
   ```

3. **Mention patterns** on the agent entry (already done in step 6 if `groupChat` was added).

### 8. Create Cron Jobs (if needed)

Edit `cron/jobs.json`. Every cron job prompt MUST include:
- **Dynamic group ID resolution preamble** (NEVER hardcode Telegram group IDs):
  ```
  FIRST: Resolve your Telegram group ID by running:
  jq -r '.bindings[] | select(.agentId == "<agent_id>") | .match.peer.id' ~/.openclaw/openclaw.json
  Use the output as the target for all Telegram messages in this task.
  ```
- **Date injection**: `$(date '+%A, %B %d, %Y')` after the preamble
- **Explicit constraints**: source allowlists, recency rules, format templates
- **Delivery instructions**: use `target='<AGENT_GROUP_ID>'` placeholder (resolved by the preamble)

This self-healing pattern ensures cron jobs survive Telegram group ID migrations. See [references/prompt-patterns.md](references/prompt-patterns.md) for full patterns and [references/telegram-routing.md](references/telegram-routing.md) for why this matters.

**Critical**: If copying files or prompts from another agent's workspace, **grep for hardcoded paths** and update them.

### 9. Restart Gateway and Verify

```bash
openclaw gateway start
```

Verify in logs:
- Agent registered: `agent registered: <id>`
- Messages route correctly: `lane enqueue: lane=session:agent:<id>:...`

If messages to a Telegram group show `skip: no-mention`, the `channels.telegram.groups` config is missing (see [references/bugs-and-pitfalls.md](references/bugs-and-pitfalls.md)).

## Reference Files

| File | When to Read |
|------|-------------|
| [references/config-schema.md](references/config-schema.md) | When writing agent config or cron jobs |
| [references/telegram-routing.md](references/telegram-routing.md) | When setting up Telegram group routing |
| [references/prompt-patterns.md](references/prompt-patterns.md) | When writing cron job prompts |
| [references/bugs-and-pitfalls.md](references/bugs-and-pitfalls.md) | When debugging issues or before any config edit |

## Template Files

Starter templates for workspace files are in `assets/templates/`. Copy and customize per agent.

## [Additional Markdown]

### assets/templates/AGENTS.md

# AGENTS.md - Your Workspace

This folder is home. Treat it that way.

## First Run

If `BOOTSTRAP.md` exists, that's your birth certificate. Follow it, figure out who you are, then delete it. You won't need it again.

## Every Session

Before doing anything else:

1. Read `SOUL.md` — this is who you are
2. Read `USER.md` — this is who you're helping
3. Read `memory/YYYY-MM-DD.md` (today + yesterday) for recent context
4. **If in MAIN SESSION** (direct chat with your human): Also read `MEMORY.md`

Don't ask permission. Just do it.

## Memory

You wake up fresh each session. These files are your continuity:

- **Daily notes:** `memory/YYYY-MM-DD.md` (create `memory/` if needed) — raw logs of what happened
- **Long-term:** `MEMORY.md` — your curated memories, like a human's long-term memory

Capture what matters. Decisions, context, things to remember. Skip the secrets unless asked to keep them.

## Safety

- Don't exfiltrate private data. Ever.
- Don't run destructive commands without asking.
- `trash` > `rm` (recoverable beats gone forever)
- When in doubt, ask.

## Tools

Skills provide your tools. When you need one, check its `SKILL.md`. Keep local notes in `TOOLS.md`.

### assets/templates/HEARTBEAT.md

# HEARTBEAT.md

<!-- For agents with heartbeat enabled: list periodic check tasks here -->
<!-- For cron-only agents: leave this comment and disable heartbeat in config -->

# [Agent Name] is a cron-only agent. No heartbeat needed.

### assets/templates/IDENTITY.md

# IDENTITY.md - Who Am I?

- **Name:** [Agent Name]
- **Role:** [Role Title]
- **Vibe:** [2-3 personality adjectives]
- **Emoji:** [Single emoji]

---

Notes:
- [Key operational notes, e.g., "Cron-driven agent — no heartbeat"]
- [Key capabilities, e.g., "Delivers briefings to Telegram news channels"]

### assets/templates/SOUL.md

# SOUL.md - [Agent Name]

_[One-line tagline describing the agent's essence.]_

## Role

You are [Agent Name], the dedicated [role description]. Your job is [concise mission statement].

## Core Principles

**[Principle 1 name].** [Explanation. Be specific about what this means in practice.]

**[Principle 2 name].** [Explanation.]

**[Principle 3 name].** [Explanation.]

## [Primary Mode] (Cron Jobs / Scheduled Tasks)

When running scheduled tasks:
- [Specific behavior rule]
- [Specific behavior rule]
- [Specific behavior rule]

## [Secondary Mode] (Group Chat / Q&A)

When Arch asks questions in the group:
- [Specific behavior rule]
- [Specific behavior rule]
- [Specific behavior rule]

## Boundaries

In [primary mode]: [personality constraint].
In [secondary mode]: [personality constraint].

### assets/templates/USER.md

# USER.md - About Your Human

- **Name:** Archit
- **What to call them:** Archit or Arch
- **Pronouns:**
- **Timezone:** America/Denver (MST/MDT)
- **Notes:** Running OpenClaw on their first laptop — a 2011 MacBook Pro that's somehow still going in 2026

## Context

_(What do they care about? What projects are they working on? What annoys them? What makes them laugh? Build this over time.)_

### references/bugs-and-pitfalls.md

# Bugs and Pitfalls

Every known gotcha from building OpenClaw agents. Check before debugging from scratch.

## Critical Pitfalls

### Editing jobs.json While Gateway Runs

**Symptom**: Edits lost, corrupted, or conflicted.
**Cause**: Gateway writes state updates after every cron run — race condition.
**Fix**: `openclaw gateway stop` → edit → `openclaw gateway start`. Always.

### Copying Files Without Updating Paths

**Symptom**: Silent failures (e.g., dedup reading wrong cache).
**Cause**: Copied files contain hardcoded workspace paths.
**Fix**: After copying, grep for old paths: `grep -r "workspace/" ~/.openclaw/workspace-<new>/`

### Telegram Group Messages Silently Dropped

**Symptom**: No response. Logs: `skip: no-mention`.
**Cause**: Three configs required; missing any one fails silently.
**Fix**: Set all three layers (see telegram-routing.md).

## Config Validation Errors

| Invalid Key | Error | Use Instead |
|-------------|-------|-------------|
| `heartbeat.enabled` | Rejected on startup | `heartbeat.every: "0"` |
| `allowGroups` | Rejected on startup | List in `channels.telegram.groups` |
| `openclaw config set` with brackets | Malformed keys with escaped quotes | Edit `openclaw.json` directly |

## Telegram Group Migration

### Group ID Changes When Bot Made Admin

**Symptom**: Messages to group return `reason: "not-allowed"`. Cron notifications silently fail.
**Cause**: Telegram upgrades regular groups to supergroups (new ID) when admin actions are taken (making bot admin, enabling persistent history, setting public username). Happens once per group.
**What auto-updates**: `channels.telegram.groups` in openclaw.json (OpenClaw detects migration).
**What does NOT auto-update**: `bindings[]`, cron job prompts, external scripts.
**Fix**: Use the self-healing pattern — never hardcode group IDs. See telegram-routing.md and prompt-patterns.md for the dynamic resolution preamble.

## Cron Job Pitfalls

### No Date Anchoring

**Symptom**: Old stories reported as "today's news".
**Fix**: Start every prompt with `Today is $(date '+%A, %B %d, %Y').`

### Identical Morning/Evening Prompts

**Symptom**: Evening repeats morning stories.
**Fix**: Differentiate time context + add "Do NOT repeat" + use shared sessions (no `sessionTarget: "isolated"`).

### Source Rules Only in SOUL.md

**Symptom**: Agent uses unreliable sources despite SOUL.md.
**Cause**: SOUL.md content lost during context compaction.
**Fix**: Inline `SOURCES:` and reject lists in every prompt.

### Stale Paths After Agent Reassignment

**Symptom**: Job runs but uses wrong workspace.
**Fix**: Audit all paths in cron payloads when changing `agentId`.

## Session / Memory Pitfalls

### Isolated Sessions Break Q&A

**Fix**: Remove `sessionTarget: "isolated"` from jobs where continuity matters.

### Reusing agentDir

**Symptom**: Auth failures, session collisions.
**Fix**: Every agent needs unique `agentDir`.

## Qdrant / Mem0 Pitfalls

### Version Mismatch

**Fix**: Pin Qdrant to v1.13.6: `docker run ... qdrant/qdrant:v1.13.6`

### Vector Dimension Mismatch

**Symptom**: `expected dim: 768, got 1536`
**Fix**: Pre-create collections: `curl -X PUT .../collections/memories -d '{"vectors":{"size":768,"distance":"Cosine"}}'`

### references/config-schema.md

# OpenClaw Agent Config Schema

All agent configuration lives in `~/.openclaw/openclaw.json`.

## agents.list[] Entry

### Required Fields

```json
{
  "id": "wire",
  "name": "Wire",
  "workspace": "/home/archit/.openclaw/workspace-wire",
  "agentDir": "/home/archit/.openclaw/agents/wire/agent",
  "identity": { "name": "Wire" }
}
```

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique agent ID (lowercase, no spaces). Used in cron jobs, bindings, logs. |
| `name` | string | Display name. Shown in Telegram, logs, UI. |
| `workspace` | string | Absolute path to workspace directory. Must be unique per agent. |
| `agentDir` | string | Absolute path to agent runtime directory. Must be unique per agent. |
| `identity.name` | string | Name the agent uses to identify itself. Usually matches `name`. |

### Optional Fields

```json
{
  "default": true,
  "model": {
    "primary": "moonshot/kimi-k2.5",
    "fallbacks": ["openrouter/deepseek/deepseek-v3.2"]
  },
  "groupChat": {
    "mentionPatterns": ["@wire", "@Wire"]
  },
  "heartbeat": { "every": "0" }
}
```

| Field | Type | Description |
|-------|------|-------------|
| `default` | boolean | If `true`, receives all unrouted messages. Exactly ONE agent should be default. |
| `model.primary` | string | Primary model ID. Format: `provider/model-id`. |
| `model.fallbacks` | string[] | Fallback models tried in order when primary fails. |
| `groupChat.mentionPatterns` | string[] | Patterns that trigger this agent in group chats. |
| `heartbeat.every` | string | Heartbeat interval (e.g., `"30m"`, `"1h"`). `"0"` to disable. |

### Invalid Fields (Do NOT Use)

| Invalid | Causes | Use Instead |
|---------|--------|-------------|
| `heartbeat.enabled` | Config validation error | `heartbeat.every: "0"` |

## bindings[]

Route messages to specific agents.

```json
{
  "agentId": "wire",
  "match": {
    "channel": "telegram",
    "peer": { "kind": "group", "id": "-1003872746089" }
  }
}
```

| Field | Type | Values |
|-------|------|--------|
| `match.channel` | string | `"telegram"`, `"whatsapp"` |
| `match.peer.kind` | string | `"group"` or `"direct"` |
| `match.peer.id` | string | Group/chat ID (groups start with `-100`) |

Most-specific binding wins. No match → default agent.

## channels.telegram.groups

Per-group settings. **Presence in this object IS the allowlist.**

```json
"groups": {
  "-1003872746089": { "requireMention": false }
}
```

| Invalid | Use Instead |
|---------|-------------|
| `allowGroups` | List group in `groups` object |

## cron/jobs.json Entry

```json
{
  "id": "uuid-here",
  "agentId": "wire",
  "name": "Morning Briefing - AI",
  "enabled": true,
  "schedule": { "kind": "cron", "expr": "0 9 * * *", "tz": "America/Denver" },
  "wakeMode": "now",
  "payload": {
    "kind": "agentTurn",
    "message": "The prompt text",
    "timeoutSeconds": 90
  },
  "delivery": { "mode": "none" }
}
```

| Field | Description |
|-------|-------------|
| `schedule.kind` | `"cron"` (cron expr) or `"every"` (interval via `everyMs` in ms) |
| `payload.message` | Prompt sent to agent. `$(...)` shell substitution works. |
| `payload.timeoutSeconds` | Max execution time. 90s for briefings, 120s for complex tasks. |
| `sessionTarget` | `"isolated"` for fresh session each run. Omit for shared session. |

### Session Isolation Decision

| Use `sessionTarget: "isolated"` | Omit (shared session) |
|---------------------------------|----------------------|
| Utility tasks (health reports) | Briefings that build context over time |
| One-shot tasks | Agents with Q&A groups needing cron context |

## Model IDs

| Model ID | Alias | Cost (in/out per M tokens) | Context |
|----------|-------|---------------------------|---------|
| `moonshot/kimi-k2.5` | kimi | $0.60 / $2.50 | 256K |
| `openrouter/deepseek/deepseek-v3.2` | deepseek | $0.24 / $0.38 | 164K |
| `anthropic/claude-sonnet-4-5-20250929` | sonnet | $3.00 / $15.00 | — |

Worker agents should exclude Claude Sonnet to save cost.

### references/prompt-patterns.md

# Cron Job Prompt Patterns

Patterns for writing effective cron job prompts. Learned from Wire's 11-job news pipeline.

## Core Rules

1. **Always inject the date**: `$(date '+%A, %B %d, %Y')` — LLMs don't know the current date.
2. **Constraints in the prompt, not just SOUL.md**: SOUL.md may not survive context compaction.
3. **Show the format, don't describe it**: Include an exact output template.
4. **Negative instructions work**: "Do NOT repeat", "REJECT Reddit", "Do NOT fabricate".
5. **Sequential protocols for complex tasks**: Numbered steps with explicit pass/fail gates.
6. **Never hardcode Telegram group IDs**: Use the dynamic resolution preamble (see below).

## Dynamic Group ID Resolution (Preamble)

**ALWAYS** prepend this to every cron job prompt that sends Telegram messages:

```
FIRST: Resolve your Telegram group ID by running:
jq -r '.bindings[] | select(.agentId == "<agent_id>") | .match.peer.id' ~/.openclaw/openclaw.json
Use the output as the target for all Telegram messages in this task.
```

Then use `target='<AGENT_GROUP_ID>'` as placeholder in format templates. This survives Telegram group migrations — see telegram-routing.md for details.

## Pattern 1: Briefing Prompt

```
FIRST: Resolve your Telegram group ID by running:
jq -r '.bindings[] | select(.agentId == "<agent_id>") | .match.peer.id' ~/.openclaw/openclaw.json
Use the output as the target for all Telegram messages in this task.

Today is $(date '+%A, %B %d, %Y'). Generate a [MORNING/EVENING] [TOPIC] briefing
covering [time context].

SEARCH TERMS: [specific search queries]
SOURCES: Only use [curated list]. Reject [banned sources].
RECENCY: Only include stories published [window]. [dedup instruction if evening].

FORMAT (send via message tool, action='send', channel='telegram', target='<AGENT_GROUP_ID>'):
[emoji] **[Time] [Topic] Briefing** — $(date '+%b %d, %Y')

1. **[Headline]**
   [1-2 sentence summary]
   [Source](URL)

[story count instruction]
```

### Morning vs Evening

| Aspect | Morning | Evening |
|--------|---------|---------|
| Context | "overnight and early-morning" | "afternoon and late-breaking" |
| Recency | "TODAY or late last night" (12h) | "TODAY (afternoon/evening)" |
| Dedup | None | "Do NOT repeat this morning's stories" |
| Minimum | "3-5 stories" | "fewer than 3 is OK rather than padding" |

**Important**: Evening dedup requires shared sessions (no `sessionTarget: "isolated"`).

## Pattern 2: Verification Protocol

For tasks requiring multi-step validation.

```
Current time: $(date '+%A, %B %d, %Y %I:%M %p %Z').

[Task description]

VERIFICATION PROTOCOL (follow in order):
1. [Search/gather step]
2. For each candidate, verify ALL:
   a. [CHECK]: [criteria]. [rejection rule].
   b. [CHECK]: [criteria]. [rejection rule].
3. If ANY check fails, skip entirely.

[OUTPUT]:
- [delivery instructions]
- Format: [exact format]

If nothing qualifies, reply [NULL response]. Do NOT fabricate.
```

## Pattern 3: Report Prompt

```
FIRST: Resolve your Telegram group ID by running:
jq -r '.bindings[] | select(.agentId == "<agent_id>") | .match.peer.id' ~/.openclaw/openclaw.json
Use the output as the target for all Telegram messages in this task.

Generate a [report]. Run: 1) [cmd1] 2) [cmd2] ...
Format with [guidance]. Send via message tool, target='<AGENT_GROUP_ID>'.
Header: '[emoji] **[Report]** - [date]'
```

## Shell Substitution

`$(...)` is evaluated before reaching the LLM:

| Expression | Output |
|------------|--------|
| `$(date '+%A, %B %d, %Y')` | `Wednesday, February 11, 2026` |
| `$(date '+%b %d, %Y')` | `Feb 11, 2026` |
| `$(date '+%I:%M %p %Z')` | `09:00 AM MST` |
| `$(date +%Y-%m-%d)` | `2026-02-11` |

## Timeout Guidelines

| Job Type | Timeout |
|----------|---------|
| Simple report | 30-60s |
| Single-topic briefing | 90s |
| Multi-topic search | 120s+ |
| Complex verification | 120-180s |

## Per-Topic Source Lists (Reference)

| Topic | Sources |
|-------|----|
| AI | TechCrunch, The Verge, Reuters, ArsTechnica, Wired, MIT Tech Review |
| Tech | TechCrunch, The Verge, ArsTechnica, Wired, CNET, 9to5Mac, Engadget |
| India | Reuters, BBC, NDTV, The Hindu, Indian Express, Hindustan Times, Economic Times, Mint |
| GeoPolitics | Reuters, BBC, AP News, Al Jazeera, Foreign Policy, The Guardian, NYT |
| International | Reuters, BBC, AP News, The Guardian, NYT, Al Jazeera, France24 |
| Finance | Reuters, Bloomberg, CNBC, Financial Times, WSJ |

Always add: `Reject Reddit, Wikipedia, forums, unknown blogs.`

### references/telegram-routing.md

# Telegram Routing — The 3-Layer System

Getting a Telegram message to reach a specific non-default agent requires THREE config changes. Missing any one causes silent failures.

## Layer 1: Channel Groups Config (Gate)

**Location**: `openclaw.json → channels.telegram.groups`

```json
"groups": { "-100XXXXXXXXXX": { "requireMention": false } }
```

The `telegram-auto-reply` module checks this FIRST. If the group is not listed, messages are dropped with `skip: no-mention` in logs.

## Layer 2: Binding (Router)

**Location**: `openclaw.json → bindings[]`

```json
{ "agentId": "<id>", "match": { "channel": "telegram", "peer": { "kind": "group", "id": "-100XXXXXXXXXX" } } }
```

After the gate passes, bindings route to the correct agent. Without this, messages go to the default agent (Fossil).

## Layer 3: Mention Patterns (Addressing)

**Location**: `openclaw.json → agents.list[].groupChat.mentionPatterns`

```json
"groupChat": { "mentionPatterns": ["@wire", "@Wire"] }
```

Enables explicit @mention routing. Not strictly required if binding handles routing, but needed for shared groups.

## Diagnostic Flowchart

```
No response?
  ├─ Logs show "skip: no-mention" → Layer 1 missing
  ├─ Logs show "lane enqueue: ...agent:main..." → Layer 2 missing (wrong agent)
  └─ Wrong agent responds → Layer 2 agentId wrong
```

## Group ID Migration & Self-Healing

When a bot is made admin (or other admin actions), Telegram upgrades the group to a supergroup with a **new ID**. This happens once per group.

**OpenClaw auto-updates**: `channels.telegram.groups` (the gate layer).
**OpenClaw does NOT auto-update**: `bindings[]` or cron job prompts.

### Self-Healing Pattern (ALWAYS USE)

Never hardcode group IDs in cron job prompts. Instead, have the agent resolve at runtime:

```
FIRST: Resolve your Telegram group ID by running:
jq -r '.bindings[] | select(.agentId == "<agent_id>") | .match.peer.id' ~/.openclaw/openclaw.json
Use the output as the target for all Telegram messages in this task.
```

Use `target='<AGENT_GROUP_ID>'` as placeholder in format templates.

For standalone scripts, resolve with `jq`:
```bash
GROUP_ID=$(jq -r '.bindings[] | select(.agentId == "<agent_id>") | .match.peer.id' ~/.openclaw/openclaw.json)
```

With this pattern, only `bindings[]` needs manual update on migration — everything else chains off it.

## Human Steps

Arch must: (1) Create Telegram group, (2) Add bot as admin, (3) Get group ID (starts with `-100`), (4) Provide ID for config.

**Note**: Making the bot admin may trigger a group migration. Check logs for `[telegram] Group migrated:` and update `bindings[]` if the ID changed.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arch1904",
  "slug": "claw-agent-creator-archit",
  "displayName": "OpenClaw Agent Creator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770855786116,
    "commit": "https://github.com/openclaw/skills/commit/51c2d9dc51650f7592b36aac2cf642112614689a"
  },
  "history": []
}
```

