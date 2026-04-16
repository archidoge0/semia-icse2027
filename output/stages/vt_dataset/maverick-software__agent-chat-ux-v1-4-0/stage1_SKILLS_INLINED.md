---
name: agent-chat-ux
version: 1.4.0
author: Charles Sears
description: "Multi-agent UX for OpenClaw Control UI — agent selector, per-agent sessions, session history viewer with search, agent-filtered Sessions tab with friendly names, Create Agent wizard, emoji picker, and backend agent CRUD."
---

# agent-chat-ux

**name:** agent-chat-ux  
**version:** 1.4.0  
**author:** Charles Sears  
**description:** Multi-agent UX for OpenClaw Control UI — agent selector, per-agent sessions, session history viewer with search, agent-filtered Sessions tab with friendly names, Create Agent wizard, emoji picker, and backend agent CRUD.

---

## ⚠️ Security & Transparency Notes

Before applying this skill's patches, be aware of the following:

### Credential Access (`agents.wizard`)

The AI Wizard backend (`agents.wizard` RPC) calls the configured model provider API directly via HTTP. To do this it needs an API key. It resolves credentials in this exact order:

1. **Default config auth** — uses it if the resolved mode is `api-key` (most common)
2. **Auth profile store** — searches for the first `api_key`-type profile matching the provider. Reads only `provider` and `type` fields to find it; does not log or return values.
3. **Environment variable** — `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` as a last resort

> **If you don't want the wizard reading your auth store**, set `ANTHROPIC_API_KEY` in your environment and ensure your default auth profile is already `api-key` mode — step 2 is skipped entirely in that case.

### External API Calls

`agents.wizard` makes a single HTTP POST to:
- `https://api.anthropic.com/v1/messages` (Anthropic models)
- `https://api.openai.com/v1/chat/completions` (OpenAI-compatible models)

No other outbound calls. The call carries your user-supplied description and nothing else from your system.

### Patch Scope

These patches modify **only** agent-related files:

| Patch | File modified | What it changes |
|---|---|---|
| `schema-agents.txt` | `src/gateway/protocol/schema/agents-models-skills.ts` | Adds `emoji` optional param to `AgentsUpdateParamsSchema` |
| `server-agents.txt` | `src/gateway/server-methods/agents.ts` | Adds `agents.wizard` RPC; fixes `agents.update` to write `- Emoji:` (not `- Avatar:`) so emoji edits persist correctly |
| `app-main.txt` | `ui/src/ui/app.ts` | Adds 19 `@state()` fields: 10 for Create Agent/Wizard + 9 for edit agent, delete agent |
| `app-render.txt` | `ui/src/ui/app-render.ts` | Wires create/wizard props + edit agent save handler (sends `emoji` param, not `avatar`; evicts identity cache after save) |
| `app-render-helpers.txt` | `ui/src/ui/app-render.helpers.ts` | Agent selector dropdown in chat header (uses `resolveAgentEmoji()` for correct emoji), per-agent session filter, `+` New Session button |
| `agents-view.txt` | `ui/src/ui/views/agents.ts` | Create Agent panel (manual + wizard modes, 103-emoji picker); Edit agent inline form (name/emoji/workspace); Delete agent with confirmation; always-editable Overview |
| `agents-utils.txt` | `ui/src/ui/views/agents-utils.ts` | `buildModelOptionsMulti()` for multi-select fallback dropdown |
| `agents-panels-cron.txt` | `ui/src/ui/views/agents-panels-status-files.ts` | Cron Jobs tab Scheduler card now shows agent-specific job count and next-wake (not global gateway stats) |

Each patch is scoped to a single concern. If any patch file modifies more than the files listed above, stop — you have an outdated copy.

### LLM Output Validation

Wizard model output is parsed as JSON and validated before use:
- Must be a JSON object with `name` (string), `emoji` (string), `soul` (string)
- `name` is capped at 100 characters, `emoji` at 10
- `soul` must be ≥ 20 characters
- Empty or non-JSON responses are rejected with a user-visible error — nothing is auto-created

### Source Code Modification

This skill applies `git apply` patches against `~/openclaw` and requires a UI + gateway rebuild. Changes are persistent. **Always backup before patching:**

```bash
cd ~/openclaw && git stash  # or git branch backup/pre-agent-ux
```

---

## What This Skill Adds

### 1. Agent Selector Dropdown in Chat Header
When multiple agents are configured, a dropdown appears **left of the session dropdown** in the chat header. Selecting an agent switches to that agent's most recent session (or falls back to a fresh webchat key for that agent). The session dropdown automatically filters to show **only sessions belonging to the selected agent**.

### 2. Per-Agent Session Filtering (Sorted Newest First)
Sessions are now scoped to the active agent and sorted newest-first. No more mixing other agents' cron jobs and subagent sessions into the current chat's session picker.

### 3. + New Session Button in Chat Header
A `+` icon button sits right of the session dropdown, allowing new sessions to be started without typing `/new`.

### 4. Create Agent Panel (Manual + AI Wizard)
The Agents tab gains a **+ Create Agent** button that expands a panel with two modes:

**Manual mode:**
- Agent name
- Workspace path (auto-generated from name if left blank)
- Emoji picker (see below)

**AI Wizard mode:**
- Describe the agent in plain English
- Click "Generate Agent" — AI generates name, emoji, and full SOUL.md
- Review the preview, then click "✅ Create This Agent"

After creation, the agents list **and** config form are both refreshed automatically — no "not found in config" error, no manual reload needed.

### 5. Emoji Picker Dropdown
The emoji field in Create Agent and Edit Agent forms is a **dropdown with 103 curated emojis** grouped into 5 categories (Tech & AI, People & Roles, Animals, Nature & Elements, Objects & Symbols), each showing the emoji and its name. A large live preview shows the selected emoji next to the dropdown.

### 6. Edit Agent Inline (Agents Overview)
The Agents Overview card now shows editable inputs directly — no toggle needed:
- **Name**, **Emoji** (dropdown, 103 emojis), **Workspace** are always editable
- Changes activate the bottom **Save** button — no separate inline Save/Cancel
- Emoji is saved as `- Emoji:` in IDENTITY.md (last-wins override of creation value); identity cache is evicted after save so changes appear immediately
- Edit uses the `emoji` param of `agents.update` (not `avatar`) so the correct IDENTITY.md key is written

### 7. Delete Agent
- 🗑️ **Delete** button appears in the Overview header for non-default agents
- Inline confirmation dialog before deletion; hidden for the main/default agent

### 8. Agent-Specific Cron Stats
The **Scheduler** card on the Cron Jobs tab previously showed global gateway stats (total job count, global next wake). Now:
- **Jobs** → count of cron jobs targeting *this agent only*
- **Next wake** → earliest `nextRunAtMs` across this agent's jobs (`n/a` if no jobs)
- **Subtitle** → "Agent cron scheduling status." (was "Gateway cron status.")
This means agents with no crons correctly show `Jobs: 0` / `Next wake: n/a`.

### 9. Agents Tab — Model Selector Cleanup
- Removed the redundant read-only "Primary Model" row from the Overview grid (it's already editable in the Model Selection section below)
- **Fallback models** converted from a free-text comma-separated input to a proper **`<select multiple>`** using the same full model catalog as the primary selector
- Added spacing and clear labels between primary and fallback fields
- Small hint "(hold Ctrl/⌘ to select multiple)" on the fallback selector

### 10. Backend — `agents.create` / `agents.update` / `agents.delete` / `agents.wizard`
New RPC handlers wired into the gateway:

| Method | Description |
|--------|-------------|
| `agents.create` | Provisions a new agent entry in config + scaffolds workspace (SOUL.md, AGENTS.md, USER.md) |
| `agents.update` | Patches agent config (name, workspace, model, identity, etc.) |
| `agents.delete` | Removes agent from config |
| `agents.wizard` | Calls the configured LLM to generate name, emoji, and SOUL.md from a plain-text description |

**Auth fix in `agents.wizard`:** Raw HTTP calls to the model API require an `api_key` token, not an OAuth/bearer token. The wizard now falls back to an explicit `api_key` profile (or `ANTHROPIC_API_KEY` env var) when the default resolved auth mode is `oauth` or `token`.

### 11. Session History Viewer (v1.4.0)
A modal overlay accessible from the **Sessions tab** that displays full conversation history for any session:
- **Agent dropdown filter** — scope sessions by agent
- **Session dropdown** — pick a session to view (filtered by agent)
- **Search bar** — debounced full-text search across message content (case-insensitive)
- **Role filter chips** — All / User / Assistant / System / Tool
- **Message timeline** — role icons (👤/🤖/⚙️/🔧), timestamps, and message text
- **Pagination** — "Load More" with count display (100 messages per page)
- Click "History" button on any row in the Sessions tab to open

### 12. Sessions Tab Overhaul (v1.4.0)
The Sessions tab now provides a unified multi-agent experience:
- **Agent filter dropdown** — filter sessions by agent (populated from `agents.list`)
- **Friendly session names** — "Main Session", "Cron: pipedream-token-refresh", "discord:#bot-chat" instead of raw keys like `agent:main:cron:cc63fdb3-...`
- **Agent identity column** — shows agent emoji + identity name (e.g. "🤖 Assistant") using `identity.name` → `name` → `id` fallback chain
- **Raw key shown as subtitle** — full technical key displayed in smaller muted monospace text below the friendly name
- **Label column removed** — redundant since the friendly name already incorporates label/displayName
- **CSS grid layout** — proper column alignment using `grid-template-columns` with proportional widths; headers align precisely with data
- **Empty state** — clear message when an agent has no sessions
- **Session count** — total/filtered count shown in the store info line
- **History button pre-selects** — clicking History on a row opens the modal with agent and session already selected, loading history immediately

### 13. Backend — `sessions.history` RPC (v1.4.0)
New RPC handler that reads full JSONL transcript files:

| Param | Type | Description |
|-------|------|-------------|
| `key` | string | Session key |
| `limit` | number | Max messages (default 200, max 500) |
| `offset` | number | Pagination offset |
| `search` | string | Full-text search filter |
| `rolesFilter` | string[] | Filter by role(s) |

Returns `{key, sessionId, agentId, total, offset, items[{role, text, timestamp}]}`.

---

## Files Changed

| File | Change |
|------|--------|
| `src/gateway/protocol/schema/agents-models-skills.ts` | Adds `emoji` optional param to `AgentsUpdateParamsSchema` |
| `src/gateway/server-methods/agents.ts` | `agents.wizard` RPC; `agents.update` emoji fix (writes `- Emoji:` not `- Avatar:`) |
| `ui/src/ui/app-render.helpers.ts` | Agent dropdown in chat (with `resolveAgentEmoji()`), per-agent session filter, `+` New Session button |
| `ui/src/ui/views/agents.ts` | Create Agent panel, 103-emoji picker, edit/delete agent UI, always-editable Overview |
| `ui/src/ui/views/agents-utils.ts` | `buildModelOptionsMulti()` for multi-select fallback model dropdown |
| `ui/src/ui/views/agents-panels-status-files.ts` | Cron Jobs tab Scheduler card: agent-specific job count + next wake |
| `ui/src/ui/app-render.ts` | Create/wizard props wiring + edit agent save handler (emoji param, cache eviction) + session history modal wiring + agent filter for Sessions tab + agent identity name resolution (`identity.name` fallback chain) + History button agent pre-selection |
| `ui/src/ui/app.ts` | 19 `@state()` fields: create/wizard (10) + edit/delete agent (9) + session history modal (8) + sessions agent filter (1) |
| `ui/src/ui/app-view-state.ts` | Session history modal + sessions agent filter type definitions |
| `ui/src/ui/views/sessions.ts` | Overhauled: friendly names, agent identity column, agent filter dropdown, CSS grid layout, History button, Label column removed |
| `ui/src/ui/views/sessions-history-modal.ts` | **New file:** Session history modal component |
| `src/gateway/protocol/schema/sessions.ts` | `SessionsHistoryParamsSchema` |
| `src/gateway/protocol/schema/types.ts` | `SessionsHistoryParams` type export |
| `src/gateway/protocol/index.ts` | `validateSessionsHistoryParams` + re-exports |
| `src/gateway/server-methods/sessions.ts` | `sessions.history` RPC handler |
| `ui/src/ui/app-chat.ts` | Removed `CHAT_SESSIONS_ACTIVE_MINUTES` time filter (was 120min, now 0 = show all sessions in chat dropdown) |

---

## UI Design & Styling Reference

This section documents the UI design decisions for anyone installing or extending this skill.

### Sessions Tab Layout
Uses **CSS grid** (`display: grid`) instead of the default OpenClaw `.table` flex layout for precise column alignment:

```css
.sessions-grid {
  grid-template-columns: 2fr 1.2fr 0.6fr 0.8fr 1fr 0.8fr 0.8fr auto;
  /* Session | Agent | Kind | Updated | Tokens | Thinking | Reasoning | Actions */
}
```

- **Headers**: 12px uppercase, letter-spacing 0.5px, `var(--text-muted)` color, bottom border
- **Rows**: `display: contents` for grid participation, subtle bottom border, hover highlight at 2% white opacity
- **Session name cell**: Friendly name as bold link (`var(--accent, #6366f1)`), raw key below in 11px muted monospace at 50% opacity
- **Agent column**: 13px text, emoji + identity name (e.g. "🤖 Assistant")
- **Selects**: `max-width: 100px` to prevent overflow

### Session History Modal
Dark overlay modal with the following structure:

```
┌──────────────────────────────────────────────────┐
│  Session History                            [✕]  │
│  [Agent ▼]  [Session ▼]                         │
│  [🔍 Search...]  [All] [User] [Asst] [Sys] [Tool]│
│  ─────────────────────────────────────────────── │
│  👤 User · Feb 23, 10:23 AM                     │
│  Hello, can you help me?                         │
│  ─────────────────────────────────────────────── │
│  🤖 Assistant · Feb 23, 10:23 AM                │
│  Of course! What do you need?                    │
│  ─────────────────────────────────────────────── │
│          [Load More ↓]  Showing 100 of 342       │
└──────────────────────────────────────────────────┘
```

**Key CSS variables used:**
- `var(--bg-card, #1a1a2e)` — modal background
- `var(--border, #333)` — borders
- `var(--accent, #6366f1)` — user role color, active chip
- `var(--text, #e0e0e0)` — message text
- `var(--border-subtle, rgba(255,255,255,0.06))` — message separators

**Role colors:**
| Role | Color |
|------|-------|
| User | `var(--accent, #6366f1)` (indigo) |
| Assistant | `#10b981` (emerald) |
| System | `#f59e0b` (amber) |
| Tool | `#8b5cf6` (violet) |

**Role icons:** 👤 User, 🤖 Assistant, ⚙️ System, 🔧 Tool, 💬 Other

### Session Name Resolution
The friendly name fallback chain:
1. `row.label` (user-set label)
2. `row.displayName` (server-computed, e.g. "discord:#bot-chat")
3. Smart key parsing:
   - `*:main` → "Main Session"
   - `*:cron:*:run:*` → "Cron Run"
   - `*:cron:*` → "Cron Job"
   - `*:subagent:*` → "Subagent"
   - `*:openai:*` → "OpenAI Session"
   - `*:<channel>:direct:<id>` → "Channel · id"
   - `*:<channel>:group:*` → "Channel Group"
4. Raw key as fallback

### Agent Identity Resolution
For the Agent column and dropdowns:
1. `agent.identity.name` (from IDENTITY.md — e.g. "Assistant")
2. `agent.name` (from config — e.g. "main")
3. `agent.id` (raw identifier)

Emoji: `agent.identity.emoji` with "🤖" as fallback.

### Chat Dropdown
The session dropdown in the chat header shows **all sessions** for the selected agent (no time filter). Previously limited to sessions active within 120 minutes, which hid older Discord channels and other sessions.

---

## Installation

This skill requires patching OpenClaw source files and a UI + gateway rebuild.

### Prerequisites
- OpenClaw source at `~/openclaw` (fork or local clone)
- `pnpm` installed (`npm install -g pnpm`)
- Node.js 20+

### Step 1: Apply patches

```bash
cd ~/openclaw

git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/schema-agents.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-view.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-utils.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-panels-cron.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-render-helpers.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-render.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-main.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/server-agents.txt
```

If any patch fails due to upstream drift, apply manually using the patch file as a line-by-line reference.

### Step 1b: Apply v1.4.0 patches (Session History + Sessions Tab Overhaul)

```bash
cd ~/openclaw

# Backend: sessions.history RPC
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-01-sessions-history-rpc.txt

# Sessions tab: friendly names, agent column, agent filter
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-02-sessions-tab-overhaul.txt

# App state + render wiring for history modal
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-03-app-wiring.txt

# New file: session history modal component
cp ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-04-sessions-history-modal.ts \
   ui/src/ui/views/sessions-history-modal.ts

# Chat dropdown: show all sessions (remove 120min active filter)
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-05-chat-sessions-all.txt
```

### Step 2: Rebuild UI

```bash
cd ~/openclaw
pnpm ui:build
```

### Step 3: Rebuild gateway (for backend agent methods)

```bash
cd ~/openclaw
pnpm build
```

### Step 4: Restart gateway

```bash
openclaw gateway restart
```

### Step 5: Verify

1. Open Control UI at `http://localhost:18789`
2. **Chat tab** — agent dropdown appears left of session dropdown (if >1 agent configured); `+` button appears right of session dropdown
3. **Agents tab** — "+ Create Agent" button with Manual and AI Wizard modes
4. **Agents → Overview → Model Selection** — fallback is now a multi-select dropdown
5. Create an agent with the AI Wizard — should generate cleanly and appear in the list with no "not found" error
6. **Agents → Overview** — Name, Emoji, Workspace are editable directly; Save button at bottom activates on any change
7. Change an agent's emoji — after Save it should persist (not revert to the original creation emoji)
8. **Agents → Cron Jobs** — agents with no cron jobs show `Jobs: 0` / `Next wake: n/a` (not the global gateway count)
9. **Sessions tab** — sessions show friendly names (e.g. "Main Session") with agent emoji+name column; agent filter dropdown works
10. **Sessions tab → History button** — opens modal with conversation history, search, and role filter chips
11. **History modal → Agent filter** — changing agent filters the session dropdown; selecting a session loads its messages
12. **Chat dropdown** — session dropdown shows ALL sessions for the selected agent (including older Discord channels, OpenAI sessions, etc. — not just recent ones)

---

## Usage

### Chat: Switching Agents & Sessions
- **Agent dropdown** (left of session): picks the agent; session list updates to show only that agent's sessions
- **Session dropdown**: switches between existing conversations for the selected agent, newest first
- **`+` button**: starts a new session for the current agent (same as `/new`)

### Agents: Create Agent
1. Click **+ Create Agent**
2. **Manual:** enter name, workspace, pick emoji → "Create Agent"
3. **AI Wizard:** describe the agent → "Generate Agent" → review preview → "✅ Create This Agent"

### Agents: Fallback Models
In Model Selection:
- **Primary model** — single dropdown
- **Fallback models** — multi-select (`Ctrl`/`⌘` + click for multiple); these are retried in order when the primary model fails (rate limit, context overflow, etc.)

### Sessions: Viewing History
1. Go to **Sessions** tab
2. Optionally filter by agent using the **Agent** dropdown
3. Click **History** on any session row
4. The modal opens with the full conversation
5. **Search** — type to search across all messages (300ms debounce)
6. **Role chips** — click All/User/Assistant/System/Tool to filter by role
7. **Load More** — pagination loads 100 messages at a time

### Sessions: Agent-Filtered View
The Sessions tab now shows:
- **Session column** — friendly name with raw key as subtitle
- **Agent column** — emoji + name from agent identity
- **Agent filter** — dropdown at top to scope the view per-agent

---

## Architecture Notes

### Session Key Format
`agent:<agentId>:<rest>` — the agent selector reads `parseAgentSessionKey(state.sessionKey).agentId` to determine the active agent and filters the session list accordingly.

### Config Refresh After Creation
After `agents.create` succeeds, the UI calls both `agents.list` (to update the sidebar) and `loadConfig` (to refresh `configForm`). Without the `loadConfig` call, selecting the new agent would show "not found in config" because the config form was stale.

### Wizard Auth Resolution
`agents.wizard` makes a direct HTTP call to the model provider API. Raw HTTP calls require an `api_key` type credential — not an OAuth bearer token. The resolution order is:
1. Default `resolveApiKeyForProvider` result (used if mode is `api-key`)
2. First `api_key`-type profile in the auth store for the provider
3. `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` env var directly

This mirrors the same pattern used in `enhanced-loop-hook.ts`.

### Model Fallbacks
Stored as `model.fallbacks[]` in the agent config. The runtime tries them via `runWithModelFallback()` when the primary model returns an error.

---

## Changelog

### 1.4.0 (2026-02-23)
- **New:** Session History Viewer — modal overlay with full conversation history, full-text search, role filtering (All/User/Assistant/System/Tool), and pagination (100 messages per page)
- **New:** `sessions.history` RPC — reads full JSONL transcripts with search, role filtering, and offset/limit pagination
- **New:** Sessions tab agent filter dropdown — scope view to a single agent
- **New:** Sessions tab agent identity column — shows emoji + name per row
- **Overhaul:** Sessions tab now shows friendly display names ("Main Session", "Cron: pipedream-token-refresh") instead of raw keys (`agent:main:main`, `agent:main:cron:cc63fdb3-...`)
- **Overhaul:** Raw session key shown as muted subtitle under the friendly name for technical reference
- **New:** Empty state for agent-filtered sessions — clear message when an agent has no sessions
- **New:** Session count shown in store info line
- **Replaced:** Verbose + Label columns removed from Sessions tab, replaced by Agent column (better multi-agent UX; label was redundant with friendly name)
- **Design:** CSS grid layout for Sessions tab — proper column alignment using `grid-template-columns` with proportional widths
- **Design:** Agent identity resolution uses `identity.name` → config `name` → agent `id` fallback chain (shows "Assistant" not "Main Agent")
- **Design:** History button pre-selects agent filter and session in modal, loads history immediately
- **Design:** Raw session key shown as muted monospace subtitle for technical reference
- **Fix:** Chat session dropdown now shows ALL sessions (removed `CHAT_SESSIONS_ACTIVE_MINUTES` 120min time filter that was hiding older Discord channels and API sessions)
- **Patches:** 5 patch files in `references/v1.4.0/`

### 1.3.0 (2026-02-19)
- **New:** Edit agent inline — name, emoji, workspace always editable in Overview; single bottom Save button activates on any change; no inline Save/Cancel toggle
- **New:** Delete agent — 🗑️ button with inline confirmation; hidden for default agent
- **New:** `agents-panels-cron.txt` patch — Scheduler card on Cron Jobs tab now shows agent-specific job count and next-wake (`n/a` when no jobs assigned)
- **Fix:** Emoji reverting after save — `agents.update` now accepts an `emoji` param and writes `- Emoji:` to IDENTITY.md; previously wrote `- Avatar:` which was always overridden by the creation-time `- Emoji:` line
- **Fix:** Schema patch added (`schema-agents.txt`) — `AgentsUpdateParamsSchema` now includes optional `emoji` field
- **Fix:** Identity cache eviction after agent save — identity is reloaded immediately so changes are visible without refresh
- **Fix:** Chat dropdown emoji now uses `resolveAgentEmoji()` to correctly pick up IDENTITY.md emoji (not just `agent.identity.emoji`)
- **Expanded:** AGENT_EMOJIS from 60 → 103 entries across all 5 categories

### 1.2.1 (2026-02-19)
- **Critical fix:** Removed out-of-scope props and handlers from `app-render.txt` that referenced state not defined by this skill's `app-main.txt` patch — applying the previous patch would have caused TypeScript errors and runtime crashes
- **Critical fix:** Removed unused import from `app-render.txt`
- **Fix:** Replaced remaining `as any` casts in agent create handlers with typed assertions (`{ ok?: boolean; error?: string } | null`)

### 1.2.0 (2026-02-19)
- **Security:** Added Security & Transparency section to SKILL.md documenting credential access, external calls, patch scope, and LLM output validation
- **Security:** `.metadata.json` now explicitly declares `ANTHROPIC_API_KEY`/`OPENAI_API_KEY` as optional env vars with auth resolution order documented
- **Fix:** Stripped out-of-scope state fields from `app-main.txt` that belonged to an unrelated feature
- **Hardening:** `agents.wizard` JSON parsing now performs structural validation before accepting model output — rejects non-object, missing fields, empty strings, truncated content
- **Hardening:** `name` capped to 100 chars, `emoji` to 10 chars on output to prevent oversized values
- **Metadata:** Added `capabilities` block documenting auth_profile_read, external_api_calls, and source_code_patch with mitigations

### 1.1.0 (2026-02-18)
- **Fix:** AI Wizard 401 error — OAuth token was being passed as `x-api-key`; now falls back to `api_key` profile or env var
- **Fix:** "Agent not found in config" after creation — `loadConfig` now called after `agents.create` in both Manual and Wizard paths
- **New:** Emoji picker dropdown (60 emojis, 5 categories, live preview) replaces free-text emoji input
- Patches refreshed with all fixes included

### 1.0.0 (2026-02-18)
- Initial release
- Agent selector dropdown in chat header
- Per-agent session filtering (newest-first)
- New session button (`+`) in chat header
- Create Agent panel — Manual + AI Wizard modes
- Fallback model multi-select dropdown
- Removed duplicate "Primary Model" display from Agents overview
- `agents.create` / `agents.update` / `agents.delete` / `agents.wizard` backend methods

## [Inlined Source Files]

### .metadata.json

```json
{
  "name": "agent-chat-ux",
  "version": "1.4.0",
  "author": "Charles Sears",
  "description": "Multi-agent UX for OpenClaw Control UI — agent selector, per-agent sessions, session history viewer with search, agent-filtered Sessions tab with friendly names and CSS grid layout, Create Agent wizard, emoji picker, and backend agent CRUD.",
  "tags": ["ui", "agents", "chat", "sessions", "webchat", "models", "wizard", "history"],
  "openclaw_version": ">=2026.2.18",
  "requires_rebuild": true,
  "rebuild_targets": ["ui", "gateway"],
  "patches": [
    "references/schema-agents.txt",
    "references/agents-view.txt",
    "references/agents-utils.txt",
    "references/agents-panels-cron.txt",
    "references/app-render-helpers.txt",
    "references/app-render.txt",
    "references/app-main.txt",
    "references/server-agents.txt",
    "references/v1.4.0/patch-01-sessions-history-rpc.txt",
    "references/v1.4.0/patch-02-sessions-tab-overhaul.txt",
    "references/v1.4.0/patch-03-app-wiring.txt",
    "references/v1.4.0/patch-04-sessions-history-modal.ts",
    "references/v1.4.0/patch-05-chat-sessions-all.txt"
  ],
  "openclaw": {
    "emoji": "🤖",
    "category": "ui",
    "requires": {
      "openclaw": ">=2026.2.18",
      "env": {
        "ANTHROPIC_API_KEY": {
          "description": "Used by agents.wizard as last-resort fallback when no api_key auth profile is configured. The wizard first tries config-resolved auth, then an api_key profile in the auth store, and only falls back to this env var if both are absent. Not required if the default auth profile already resolves to an api-key credential.",
          "required": false
        },
        "OPENAI_API_KEY": {
          "description": "Same as ANTHROPIC_API_KEY but for OpenAI-compatible providers. Only used when the configured default model provider is not Anthropic and no api_key profile is found.",
          "required": false
        }
      }
    },
    "capabilities": {
      "auth_profile_read": {
        "description": "agents.wizard reads the auth profile store to find an api_key-type credential for the configured model provider. It accesses only the provider field and type field of each profile entry to find a matching profile — it does not enumerate or log full credential values.",
        "files": ["references/server-agents.txt"],
        "scope": "read-only, provider-filtered",
        "mitigation": "If you prefer the wizard not access the auth store, set ANTHROPIC_API_KEY (or equivalent) in your environment and the store lookup is skipped when the default auth resolves to api-key mode."
      },
      "external_api_calls": {
        "description": "agents.wizard makes a single HTTP POST to the configured model provider API (api.anthropic.com or api.openai.com) with the user-supplied description as input. No other external calls are made.",
        "files": ["references/server-agents.txt"],
        "endpoints": ["https://api.anthropic.com/v1/messages", "https://api.openai.com/v1/chat/completions"],
        "mitigation": "The wizard only calls the provider matching the configured default model. Review server-agents.txt before patching."
      },
      "source_code_patch": {
        "description": "This skill patches OpenClaw source files and requires rebuilding UI and gateway. Changes are persistent and alter runtime behavior by adding new RPC handlers.",
        "files": ["references/*.txt"],
        "mitigation": "Backup ~/openclaw before applying. Review each patch file before running git apply."
      }
    },
    "securityNotes": {
      "auth_resolution_order": "agents.wizard resolves credentials in this order: (1) default config auth if api-key mode, (2) first api_key profile in auth store for the provider, (3) env var (ANTHROPIC_API_KEY or OPENAI_API_KEY). It does not log or return any credential values.",
      "output_validation": "Model output is parsed as JSON and structurally validated before use — name/emoji/soul must be strings, name ≤100 chars, emoji ≤10 chars, soul ≥20 chars. Non-JSON or structurally invalid responses are rejected with an error.",
      "prompt_injection": "The system prompt instructs the model to return strict JSON. User-supplied description is passed as user content only. Model output is parsed as data, not executed.",
      "scope": "Patches apply only to: agents-models-skills.ts (schema), agents.ts (backend), agents-panels-status-files.ts (cron tab), app.ts (state), app-render.ts, app-render.helpers.ts, views/agents.ts UI, agents-utils.ts."
    }
  },
  "created_at": "2026-02-18",
  "updated_at": "2026-02-23",
  "clawhub_ready": true,
  "fixes": [
    "AI Wizard 401 OAuth auth error",
    "Agent not found in config after creation",
    "Removed out-of-scope state fields from app-main.txt patch",
    "Removed out-of-scope props and handlers from app-render.txt patch",
    "Hardened LLM output parsing with structural validation and field length caps",
    "Agent emoji reverting after save — agents.update now writes - Emoji: (not - Avatar:) so last-wins IDENTITY.md parsing correctly overrides creation-time emoji",
    "Cron Jobs tab showed global gateway job count/next-wake for every agent — now shows agent-specific stats only",
    "v1.4.0: Session history viewer modal with full-text search, role filtering, and pagination",
    "v1.4.0: Sessions tab overhauled — friendly display names instead of raw keys, agent name+emoji column, agent filter dropdown",
    "v1.4.0: New sessions.history RPC for reading full JSONL transcripts with search/pagination",
    "v1.4.0: Removed Verbose column from Sessions tab (replaced by Agent column for better multi-agent UX)"
  ]
}
```

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "agent-chat-ux-v1-4-0",
  "displayName": "AI Creation Wizard  + Agent Management Upgrade",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1771875163579,
    "commit": "https://github.com/openclaw/skills/commit/7f7fb9ae1aff1854a7c3f6814adee2ad1ab2bd5c"
  },
  "history": []
}
```

### references/agents-panels-cron.txt

```text
diff --git a/ui/src/ui/views/agents-panels-status-files.ts b/ui/src/ui/views/agents-panels-status-files.ts
index 23de4cb96..2b8453dd2 100644
--- a/ui/src/ui/views/agents-panels-status-files.ts
+++ b/ui/src/ui/views/agents-panels-status-files.ts
@@ -274,6 +274,16 @@ export function renderAgentCron(params: {
   onRefresh: () => void;
 }) {
   const jobs = params.jobs.filter((job) => job.agentId === params.agentId);
+  const agentNextWakeMs =
+    jobs.length > 0
+      ? jobs.reduce<number | null>((min, job) => {
+          const t = job.state?.nextRunAtMs ?? null;
+          if (t == null) {
+            return min;
+          }
+          return min == null ? t : Math.min(min, t);
+        }, null)
+      : null;
   return html`
     <section class="grid grid-cols-2">
       ${renderAgentContextCard(params.context, "Workspace and scheduling targets.")}
@@ -281,7 +291,7 @@ export function renderAgentCron(params: {
         <div class="row" style="justify-content: space-between;">
           <div>
             <div class="card-title">Scheduler</div>
-            <div class="card-sub">Gateway cron status.</div>
+            <div class="card-sub">Agent cron scheduling status.</div>
           </div>
           <button class="btn btn--sm" ?disabled=${params.loading} @click=${params.onRefresh}>
             ${params.loading ? "Refreshing…" : "Refresh"}
@@ -296,11 +306,11 @@ export function renderAgentCron(params: {
           </div>
           <div class="stat">
             <div class="stat-label">Jobs</div>
-            <div class="stat-value">${params.status?.jobs ?? "n/a"}</div>
+            <div class="stat-value">${jobs.length}</div>
           </div>
           <div class="stat">
             <div class="stat-label">Next wake</div>
-            <div class="stat-value">${formatNextRun(params.status?.nextWakeAtMs ?? null)}</div>
+            <div class="stat-value">${formatNextRun(agentNextWakeMs)}</div>
           </div>
         </div>
         ${
```

### references/agents-utils.txt

```text
diff --git a/ui/src/ui/views/agents-utils.ts b/ui/src/ui/views/agents-utils.ts
index f4f604c5a..03d8b6600 100644
--- a/ui/src/ui/views/agents-utils.ts
+++ b/ui/src/ui/views/agents-utils.ts
@@ -372,6 +372,62 @@ export type ModelInfo = {
   contextWindow?: number;
 };
 
+export function buildModelOptionsMulti(
+  configForm: Record<string, unknown> | null,
+  selected: string[],
+  availableModels?: ModelInfo[],
+) {
+  if (availableModels && availableModels.length > 0) {
+    const providerGroups = new Map<string, ModelInfo[]>();
+    for (const model of availableModels) {
+      const group = providerGroups.get(model.provider) || [];
+      group.push(model);
+      providerGroups.set(model.provider, group);
+    }
+    const priorityProviders = ["anthropic", "openai", "google", "mistral", "cohere"];
+    const sortedProviders = [...providerGroups.keys()].toSorted((a, b) => {
+      const aIdx = priorityProviders.indexOf(a.toLowerCase());
+      const bIdx = priorityProviders.indexOf(b.toLowerCase());
+      if (aIdx !== -1 && bIdx !== -1) return aIdx - bIdx;
+      if (aIdx !== -1) return -1;
+      if (bIdx !== -1) return 1;
+      return a.localeCompare(b);
+    });
+    return sortedProviders.map(
+      (provider) => html`
+        <optgroup label="${provider}">
+          ${(providerGroups.get(provider) ?? []).map((m) => {
+            const value = `${m.provider}/${m.id}`;
+            const ctxLabel = m.contextWindow ? ` (${Math.round(m.contextWindow / 1000)}k ctx)` : "";
+            const label = (m.name || m.id) + ctxLabel;
+            return html`
+              <option value="${value}" ?selected=${selected.includes(value)}>
+                ${label}
+              </option>
+            `;
+          })}
+        </optgroup>
+      `,
+    );
+  }
+  const options = resolveConfiguredModels(configForm);
+  for (const s of selected) {
+    if (s && !options.some((o) => o.value === s)) {
+      options.unshift({ value: s, label: `Current (${s})` });
+    }
+  }
+  if (options.length === 0) {
+    return html`<option value="" disabled>No configured models</option>`;
+  }
+  return options.map(
+    (option) => html`
+      <option value=${option.value} ?selected=${selected.includes(option.value)}>
+        ${option.label}
+      </option>
+    `,
+  );
+}
+
 export function buildModelOptions(
   configForm: Record<string, unknown> | null,
   current?: string | null,
```

### references/agents-view.txt

```text
diff --git a/ui/src/ui/views/agents.ts b/ui/src/ui/views/agents.ts
index 565777d85..64998d561 100644
--- a/ui/src/ui/views/agents.ts
+++ b/ui/src/ui/views/agents.ts
@@ -16,6 +16,14 @@ const AGENT_EMOJIS: Array<{ emoji: string; label: string }> = [
   { emoji: "\u{1F4E1}", label: "Satellite" },
   { emoji: "\u{1F9EC}", label: "DNA" },
   { emoji: "\u{1F510}", label: "Locked" },
+  { emoji: "\u{1F9F2}", label: "Magnet" },
+  { emoji: "\u{1F4F1}", label: "Phone" },
+  { emoji: "\u{1F3A9}", label: "Top Hat" },
+  { emoji: "\u{1F50D}", label: "Search" },
+  { emoji: "\u{1F9EA}", label: "Test Tube" },
+  { emoji: "\u{1F4BE}", label: "Floppy Disk" },
+  { emoji: "\u{1F5A8}\u{FE0F}", label: "Printer" },
+  { emoji: "\u{1F4F7}", label: "Camera" },
   // People & Roles
   { emoji: "\u{1F9D9}", label: "Wizard" },
   { emoji: "\u{1F575}\u{FE0F}", label: "Detective" },
@@ -27,6 +35,15 @@ const AGENT_EMOJIS: Array<{ emoji: string; label: string }> = [
   { emoji: "\u{1F9D1}\u{200D}\u{1F3EB}", label: "Teacher" },
   { emoji: "\u{1F9B8}", label: "Superhero" },
   { emoji: "\u{1F3C4}", label: "Surfer" },
+  { emoji: "\u{1F477}", label: "Construction" },
+  { emoji: "\u{1F9D1}\u{200D}\u{1F373}", label: "Chef" },
+  { emoji: "\u{1F9D1}\u{200D}\u{2695}\u{FE0F}", label: "Doctor" },
+  { emoji: "\u{1F9D1}\u{200D}\u{1F680}", label: "Astronaut" },
+  { emoji: "\u{1F9D1}\u{200D}\u{2696}\u{FE0F}", label: "Judge" },
+  { emoji: "\u{1F9D9}\u{200D}\u{2640}\u{FE0F}", label: "Sorceress" },
+  { emoji: "\u{1F9DD}", label: "Elf" },
+  { emoji: "\u{1F9DB}", label: "Vampire" },
+  { emoji: "\u{1F47D}", label: "Alien" },
   // Animals
   { emoji: "\u{1F43B}", label: "Bear" },
   { emoji: "\u{1F98A}", label: "Fox" },
@@ -42,6 +59,16 @@ const AGENT_EMOJIS: Array<{ emoji: string; label: string }> = [
   { emoji: "\u{1F988}", label: "Shark" },
   { emoji: "\u{1F41D}", label: "Bee" },
   { emoji: "\u{1F98E}", label: "Lizard" },
+  { emoji: "\u{1F99C}", label: "Parrot" },
+  { emoji: "\u{1F43D}", label: "Pig" },
+  { emoji: "\u{1F40D}", label: "Snake" },
+  { emoji: "\u{1F986}", label: "Duck" },
+  { emoji: "\u{1F992}", label: "Giraffe" },
+  { emoji: "\u{1F98F}", label: "Rhino" },
+  { emoji: "\u{1F9A1}", label: "Badger" },
+  { emoji: "\u{1F426}", label: "Bird" },
+  { emoji: "\u{1F54A}\u{FE0F}", label: "Dove" },
+  { emoji: "\u{1F99D}", label: "Raccoon" },
   // Nature & Elements
   { emoji: "\u{1F525}", label: "Fire" },
   { emoji: "\u{2744}\u{FE0F}", label: "Ice" },
@@ -53,6 +80,14 @@ const AGENT_EMOJIS: Array<{ emoji: string; label: string }> = [
   { emoji: "\u{1F4AB}", label: "Dizzy Star" },
   { emoji: "\u{1F308}", label: "Rainbow" },
   { emoji: "\u{1F340}", label: "Clover" },
+  { emoji: "\u{26C8}\u{FE0F}", label: "Storm" },
+  { emoji: "\u{1F32A}\u{FE0F}", label: "Tornado" },
+  { emoji: "\u{1F30B}", label: "Volcano" },
+  { emoji: "\u{1F4A7}", label: "Droplet" },
+  { emoji: "\u{1F343}", label: "Leaves" },
+  { emoji: "\u{1F332}", label: "Evergreen" },
+  { emoji: "\u{1F31A}", label: "New Moon" },
+  { emoji: "\u{2604}\u{FE0F}", label: "Comet" },
   // Objects & Symbols
   { emoji: "\u{1F4DA}", label: "Books" },
   { emoji: "\u{1F4DD}", label: "Memo" },
@@ -66,6 +101,18 @@ const AGENT_EMOJIS: Array<{ emoji: string; label: string }> = [
   { emoji: "\u{1F310}", label: "Globe" },
   { emoji: "\u{1F680}", label: "Rocket" },
   { emoji: "\u{1F6F8}", label: "UFO" },
+  { emoji: "\u{1F4B0}", label: "Money Bag" },
+  { emoji: "\u{1F511}", label: "Key" },
+  { emoji: "\u{1F5E1}\u{FE0F}", label: "Dagger" },
+  { emoji: "\u{1F6E1}\u{FE0F}", label: "Shield" },
+  { emoji: "\u{1FA84}", label: "Magic Wand" },
+  { emoji: "\u{1F9ED}", label: "Compass" },
+  { emoji: "\u{231B}", label: "Hourglass" },
+  { emoji: "\u{1F4E6}", label: "Package" },
+  { emoji: "\u{1F3B2}", label: "Dice" },
+  { emoji: "\u{265F}\u{FE0F}", label: "Chess" },
+  { emoji: "\u{1F52F}", label: "Dotted Star" },
+  { emoji: "\u{1F9E9}", label: "Puzzle" },
 ];
 import type {
   AgentIdentityResult,
@@ -174,6 +221,21 @@ export type AgentsProps = {
   onConfigSave: () => void;
   onModelChange: (agentId: string, modelId: string | null) => void;
   onModelFallbacksChange: (agentId: string, fallbacks: string[]) => void;
+  editAgentName: string;
+  editAgentWorkspace: string;
+  editAgentEmoji: string;
+  editAgentDirty: boolean;
+  editAgentSaving: boolean;
+  editAgentError: string | null;
+  onEditNameChange: (v: string) => void;
+  onEditWorkspaceChange: (v: string) => void;
+  onEditEmojiChange: (v: string) => void;
+  confirmDeleteAgentId: string | null;
+  deleteAgentInProgress: boolean;
+  deleteAgentError: string | null;
+  onDeleteStart: (agentId: string) => void;
+  onDeleteCancel: () => void;
+  onDeleteConfirm: (agentId: string) => void;
   onChannelsRefresh: () => void;
   onCronRefresh: () => void;
   onSkillsFilterChange: (next: string) => void;
@@ -384,6 +446,21 @@ export function renderAgents(props: AgentsProps) {
                         onConfigSave: props.onConfigSave,
                         onModelChange: props.onModelChange,
                         onModelFallbacksChange: props.onModelFallbacksChange,
+                        editAgentName: props.editAgentName,
+                        editAgentWorkspace: props.editAgentWorkspace,
+                        editAgentEmoji: props.editAgentEmoji,
+                        editAgentDirty: props.editAgentDirty,
+                        editAgentSaving: props.editAgentSaving,
+                        editAgentError: props.editAgentError,
+                        onEditNameChange: props.onEditNameChange,
+                        onEditWorkspaceChange: props.onEditWorkspaceChange,
+                        onEditEmojiChange: props.onEditEmojiChange,
+                        confirmDeleteAgentId: props.confirmDeleteAgentId,
+                        deleteAgentInProgress: props.deleteAgentInProgress,
+                        deleteAgentError: props.deleteAgentError,
+                        onDeleteStart: props.onDeleteStart,
+                        onDeleteCancel: props.onDeleteCancel,
+                        onDeleteConfirm: props.onDeleteConfirm,
                       })
                     : nothing
                 }
@@ -557,6 +634,21 @@ function renderAgentOverview(params: {
   onConfigSave: () => void;
   onModelChange: (agentId: string, modelId: string | null) => void;
   onModelFallbacksChange: (agentId: string, fallbacks: string[]) => void;
+  editAgentName: string;
+  editAgentWorkspace: string;
+  editAgentEmoji: string;
+  editAgentDirty: boolean;
+  editAgentSaving: boolean;
+  editAgentError: string | null;
+  onEditNameChange: (v: string) => void;
+  onEditWorkspaceChange: (v: string) => void;
+  onEditEmojiChange: (v: string) => void;
+  confirmDeleteAgentId: string | null;
+  deleteAgentInProgress: boolean;
+  deleteAgentError: string | null;
+  onDeleteStart: (agentId: string) => void;
+  onDeleteCancel: () => void;
+  onDeleteConfirm: (agentId: string) => void;
 }) {
   const {
     agent,
@@ -573,7 +665,23 @@ function renderAgentOverview(params: {
     onConfigSave,
     onModelChange,
     onModelFallbacksChange,
+    editAgentName,
+    editAgentWorkspace,
+    editAgentEmoji,
+    editAgentDirty,
+    editAgentSaving,
+    editAgentError,
+    onEditNameChange,
+    onEditWorkspaceChange,
+    onEditEmojiChange,
+    confirmDeleteAgentId,
+    deleteAgentInProgress,
+    deleteAgentError,
+    onDeleteStart,
+    onDeleteCancel,
+    onDeleteConfirm,
   } = params;
+  const isConfirmingDelete = confirmDeleteAgentId === agent.id;
   const config = resolveAgentConfig(configForm, agent.id);
   const workspaceFromFiles =
     agentFilesList && agentFilesList.agentId === agent.id ? agentFilesList.workspace : null;
@@ -607,33 +715,97 @@ function renderAgentOverview(params: {
       : "";
   const isDefault = Boolean(params.defaultId && agent.id === params.defaultId);
 
+  // When not dirty, inputs show live identity values; when dirty, they show tracked state
+  const displayName = editAgentDirty ? editAgentName : identityName !== "-" ? identityName : "";
+  const displayEmoji = editAgentDirty ? editAgentEmoji : identityEmoji !== "-" ? identityEmoji : "";
+  const displayWorkspace = editAgentDirty
+    ? editAgentWorkspace
+    : workspace !== "default"
+      ? workspace
+      : "";
+
   return html`
     <section class="card">
-      <div class="card-title">Overview</div>
-      <div class="card-sub">Workspace paths and identity metadata.</div>
-      <div class="agents-overview-grid" style="margin-top: 16px;">
-        <div class="agent-kv">
-          <div class="label">Workspace</div>
-          <div class="mono">${workspace}</div>
-        </div>
-        <div class="agent-kv">
-          <div class="label">Identity Name</div>
-          <div>${identityName}</div>
-          ${identityStatus ? html`<div class="agent-kv-sub muted">${identityStatus}</div>` : nothing}
-        </div>
-        <div class="agent-kv">
-          <div class="label">Default</div>
-          <div>${isDefault ? "yes" : "no"}</div>
+      <div class="row" style="justify-content:space-between; align-items:flex-start;">
+        <div>
+          <div class="card-title">Overview</div>
+          <div class="card-sub">Workspace paths and identity metadata.</div>
         </div>
-        <div class="agent-kv">
-          <div class="label">Identity Emoji</div>
-          <div>${identityEmoji}</div>
+        ${
+          isDefault || isConfirmingDelete
+            ? nothing
+            : html`
+          <button class="btn btn--sm" style="color:var(--danger); margin-top:2px;"
+            @click=${() => onDeleteStart(agent.id)}>
+            🗑️ Delete
+          </button>
+        `
+        }
+      </div>
+
+      ${
+        isConfirmingDelete
+          ? html`
+        <div class="callout danger" style="margin-top:16px;">
+          <div style="font-weight:600; margin-bottom:8px;">Delete "${identityName !== "-" ? identityName : agent.id}"?</div>
+          <div style="font-size:13px; margin-bottom:12px; color:var(--muted);">
+            The agent's workspace and session files will be moved to trash. This cannot be undone from the UI.
+          </div>
+          ${deleteAgentError ? html`<div style="color:var(--danger); margin-bottom:8px; font-size:13px;">${deleteAgentError}</div>` : nothing}
+          <div class="row" style="gap:8px;">
+            <button class="btn danger" ?disabled=${deleteAgentInProgress}
+              @click=${() => onDeleteConfirm(agent.id)}>
+              ${deleteAgentInProgress ? "Deleting\u{2026}" : "Yes, Delete"}
+            </button>
+            <button class="btn" ?disabled=${deleteAgentInProgress} @click=${() => onDeleteCancel()}>
+              Cancel
+            </button>
+          </div>
         </div>
-        <div class="agent-kv">
-          <div class="label">Skills Filter</div>
-          <div>${skillFilter ? `${skillCount} selected` : "all skills"}</div>
+      `
+          : html`
+        <div style="margin-top:16px; display:flex; flex-direction:column; gap:12px;">
+          <label class="field">
+            <span>Name</span>
+            <input type="text" .value=${displayName}
+              placeholder="Agent name"
+              ?disabled=${editAgentSaving}
+              @input=${(e: Event) => onEditNameChange((e.target as HTMLInputElement).value)} />
+          </label>
+          <label class="field">
+            <span>Emoji</span>
+            <div style="display:flex; gap:8px; align-items:center;">
+              <div style="font-size:28px; line-height:1; width:36px; text-align:center; flex-shrink:0;">
+                ${displayEmoji || "🤖"}
+              </div>
+              <select style="flex:1;" .value=${displayEmoji}
+                ?disabled=${editAgentSaving}
+                @change=${(e: Event) => onEditEmojiChange((e.target as HTMLSelectElement).value)}>
+                ${AGENT_EMOJIS.map(
+                  ({ emoji, label }) => html`
+                  <option value=${emoji} ?selected=${displayEmoji === emoji}>${emoji} ${label}</option>
+                `,
+                )}
+              </select>
+            </div>
+          </label>
+          <label class="field">
+            <span>Workspace path</span>
+            <input type="text" .value=${displayWorkspace}
+              placeholder="${workspace}"
+              ?disabled=${editAgentSaving}
+              @input=${(e: Event) => onEditWorkspaceChange((e.target as HTMLInputElement).value)} />
+          </label>
+          ${editAgentError ? html`<div class="callout danger" style="margin-top:0;">${editAgentError}</div>` : nothing}
+          <div style="font-size:12px; color:var(--muted); display:flex; gap:10px; flex-wrap:wrap;">
+            <span>Default: ${isDefault ? "yes" : "no"}</span>
+            <span>·</span>
+            <span>Skills: ${skillFilter ? `${skillCount} selected` : "all"}</span>
+            ${identityStatus ? html`<span>·</span><span>${identityStatus}</span>` : nothing}
+          </div>
         </div>
-      </div>
+      `
+      }
 
       <div class="agent-model-select" style="margin-top: 20px;">
         <div class="label">Model Selection</div>
@@ -681,10 +853,10 @@ function renderAgentOverview(params: {
           </button>
           <button
             class="btn btn--sm primary"
-            ?disabled=${configSaving || !configDirty}
+            ?disabled=${configSaving || editAgentSaving || (!configDirty && !editAgentDirty)}
             @click=${onConfigSave}
           >
-            ${configSaving ? "Saving\u{2026}" : "Save"}
+            ${configSaving || editAgentSaving ? "Saving\u{2026}" : "Save"}
           </button>
         </div>
       </div>
```

### references/app-main.txt

```text
diff --git a/ui/src/ui/app.ts b/ui/src/ui/app.ts
index 59c09dbbb..3d23d5469 100644
--- a/ui/src/ui/app.ts
+++ b/ui/src/ui/app.ts
@@ -241,6 +241,15 @@ export class OpenClawApp extends LitElement {
   @state() wizardDescription = "";
   @state() wizardLoading = false;
   @state() wizardResult: { name: string; emoji: string; soul: string } | null = null;
+  @state() editAgentName = "";
+  @state() editAgentWorkspace = "";
+  @state() editAgentEmoji = "";
+  @state() editAgentDirty = false;
+  @state() editAgentSaving = false;
+  @state() editAgentError: string | null = null;
+  @state() confirmDeleteAgentId: string | null = null;
+  @state() deleteAgentInProgress = false;
+  @state() deleteAgentError: string | null = null;
   @state() agentSkillsReport: SkillStatusReport | null = null;
   @state() agentSkillsAgentId: string | null = null;
 
```

### references/app-render-helpers.txt

```text
diff --git a/ui/src/ui/app-render.helpers.ts b/ui/src/ui/app-render.helpers.ts
index e647e3a38..36aa91524 100644
--- a/ui/src/ui/app-render.helpers.ts
+++ b/ui/src/ui/app-render.helpers.ts
@@ -12,6 +12,7 @@ import { iconForTab, pathForTab, titleForTab, type Tab } from "./navigation.ts";
 import type { ThemeTransitionContext } from "./theme-transition.ts";
 import type { ThemeMode } from "./theme.ts";
 import type { SessionsListResult } from "./types.ts";
+import { resolveAgentEmoji } from "./views/agents-utils.ts";
 
 type SessionDefaultsSnapshot = {
   mainSessionKey?: string;
@@ -184,7 +185,7 @@ export function renderChatControls(state: AppViewState) {
           >
             ${agents.map((a) => {
               const name = a.identity?.name?.trim() || a.name?.trim() || a.id;
-              const emoji = a.identity?.emoji?.trim() ?? "";
+              const emoji = resolveAgentEmoji(a, state.agentIdentityById[a.id] ?? null);
               return html`<option value=${a.id} ?selected=${a.id === currentAgentId}>${emoji ? `${emoji} ${name}` : name}</option>`;
             })}
           </select>
```

### references/app-render.txt

```text
diff --git a/ui/src/ui/app-render.ts b/ui/src/ui/app-render.ts
index 286b3f68e..58d0f908e 100644
--- a/ui/src/ui/app-render.ts
+++ b/ui/src/ui/app-render.ts
@@ -596,6 +596,12 @@ export function renderApp(state: AppViewState) {
                   state.agentSkillsReport = null;
                   state.agentSkillsError = null;
                   state.agentSkillsAgentId = null;
+                  // Reset identity edit state when switching agents
+                  state.editAgentName = "";
+                  state.editAgentWorkspace = "";
+                  state.editAgentEmoji = "";
+                  state.editAgentDirty = false;
+                  state.editAgentError = null;
                   void loadAgentIdentity(state, agentId);
                   if (state.agentsPanel === "files") {
                     void loadAgentFiles(state, agentId);
@@ -709,8 +715,128 @@ export function renderApp(state: AppViewState) {
                     removeConfigFormValue(state, [...basePath, "deny"]);
                   }
                 },
-                onConfigReload: () => loadConfig(state),
-                onConfigSave: () => saveConfig(state),
+                onConfigReload: () => {
+                  state.editAgentDirty = false;
+                  state.editAgentError = null;
+                  void loadConfig(state);
+                },
+                onConfigSave: async () => {
+                  const agentId = state.agentsSelectedId;
+                  // Save identity fields first if dirty
+                  if (state.editAgentDirty && agentId) {
+                    state.editAgentSaving = true;
+                    state.editAgentError = null;
+                    try {
+                      const p: Record<string, unknown> = { agentId };
+                      if (state.editAgentName.trim()) {
+                        p.name = state.editAgentName.trim();
+                      }
+                      if (state.editAgentWorkspace.trim()) {
+                        p.workspace = state.editAgentWorkspace.trim();
+                      }
+                      if (state.editAgentEmoji.trim()) {
+                        p.emoji = state.editAgentEmoji.trim();
+                      }
+                      const res = (await state.client?.request("agents.update", p)) as {
+                        ok?: boolean;
+                        error?: string;
+                      } | null;
+                      if (res?.ok) {
+                        state.editAgentDirty = false;
+                        // Refresh agent list so agent.name reflects new config entry name
+                        const list = await state.client?.request("agents.list", {});
+                        state.agentsList = list as typeof state.agentsList;
+                        // Evict stale identity cache and reload from disk
+                        const { [agentId]: _evicted, ...remaining } = state.agentIdentityById;
+                        state.agentIdentityById = remaining as typeof state.agentIdentityById;
+                        void loadAgentIdentity(state, agentId);
+                        // IMPORTANT: agents.update wrote to the config file, changing the
+                        // hash. Reload config now so saveConfig uses the current hash —
+                        // otherwise config.set will fail with a stale-hash error.
+                        await loadConfig(state);
+                      } else {
+                        state.editAgentError =
+                          (res as { ok?: boolean; error?: string } | null)?.error ??
+                          "Failed to save";
+                        state.editAgentSaving = false;
+                        return;
+                      }
+                    } catch (err) {
+                      state.editAgentError = String(err);
+                      state.editAgentSaving = false;
+                      return;
+                    } finally {
+                      state.editAgentSaving = false;
+                    }
+                  }
+                  // Only call saveConfig if the model/config form is actually dirty.
+                  // If only identity fields changed, agents.update already wrote the
+                  // config — calling saveConfig with no model changes is a no-op at
+                  // best and a hash-mismatch error at worst.
+                  if (state.configFormDirty) {
+                    await saveConfig(state);
+                  }
+                },
+                editAgentName: state.editAgentName,
+                editAgentWorkspace: state.editAgentWorkspace,
+                editAgentEmoji: state.editAgentEmoji,
+                editAgentDirty: state.editAgentDirty,
+                editAgentSaving: state.editAgentSaving,
+                editAgentError: state.editAgentError,
+                onEditNameChange: (v) => {
+                  state.editAgentName = v;
+                  state.editAgentDirty = true;
+                },
+                onEditWorkspaceChange: (v) => {
+                  state.editAgentWorkspace = v;
+                  state.editAgentDirty = true;
+                },
+                onEditEmojiChange: (v) => {
+                  state.editAgentEmoji = v;
+                  state.editAgentDirty = true;
+                },
+                confirmDeleteAgentId: state.confirmDeleteAgentId,
+                deleteAgentInProgress: state.deleteAgentInProgress,
+                deleteAgentError: state.deleteAgentError,
+                onDeleteStart: (agentId) => {
+                  state.confirmDeleteAgentId = agentId;
+                  state.deleteAgentError = null;
+                },
+                onDeleteCancel: () => {
+                  state.confirmDeleteAgentId = null;
+                  state.deleteAgentError = null;
+                },
+                onDeleteConfirm: async (agentId) => {
+                  state.deleteAgentInProgress = true;
+                  state.deleteAgentError = null;
+                  try {
+                    const res = (await state.client?.request("agents.delete", { agentId })) as {
+                      ok?: boolean;
+                      error?: string;
+                    } | null;
+                    if (res?.ok) {
+                      state.confirmDeleteAgentId = null;
+                      state.agentsLoading = true;
+                      const list = await state.client?.request("agents.list", {});
+                      state.agentsList = list as typeof state.agentsList;
+                      state.agentsLoading = false;
+                      const remaining = (state.agentsList as { agents?: { id: string }[] } | null)
+                        ?.agents;
+                      if (remaining?.length) {
+                        state.selectedAgentId = remaining[0].id;
+                      }
+                      await loadConfig(state);
+                    } else {
+                      state.deleteAgentError =
+                        (res as { ok?: boolean; error?: string } | null)?.error ??
+                        "Failed to delete";
+                    }
+                  } catch (err) {
+                    state.deleteAgentError = String(err);
+                  } finally {
+                    state.deleteAgentInProgress = false;
+                  }
+                },
                 onChannelsRefresh: () => loadChannels(state, false),
                 onCronRefresh: () => state.loadCron(),
                 onSkillsFilterChange: (next) => (state.skillsFilter = next),
```

### references/schema-agents.txt

```text
diff --git a/src/gateway/protocol/schema/agents-models-skills.ts b/src/gateway/protocol/schema/agents-models-skills.ts
index aaa886dd5..2a578e9af 100644
--- a/src/gateway/protocol/schema/agents-models-skills.ts
+++ b/src/gateway/protocol/schema/agents-models-skills.ts
@@ -71,6 +71,7 @@ export const AgentsUpdateParamsSchema = Type.Object(
     workspace: Type.Optional(NonEmptyString),
     model: Type.Optional(NonEmptyString),
     avatar: Type.Optional(Type.String()),
+    emoji: Type.Optional(Type.String()),
   },
   { additionalProperties: false },
 );
```

### references/server-agents.txt

```text
diff --git a/src/gateway/server-methods/agents.ts b/src/gateway/server-methods/agents.ts
index e230c33c4..ceb311d1a 100644
--- a/src/gateway/server-methods/agents.ts
+++ b/src/gateway/server-methods/agents.ts
@@ -327,6 +327,7 @@ export const agentsHandlers: GatewayRequestHandlers = {
 
     const model = resolveOptionalStringParam(params.model);
     const avatar = resolveOptionalStringParam(params.avatar);
+    const emoji = resolveOptionalStringParam(params.emoji);
 
     const nextConfig = applyAgentConfig(cfg, {
       agentId,
@@ -344,11 +345,28 @@ export const agentsHandlers: GatewayRequestHandlers = {
       await ensureAgentWorkspace({ dir: workspaceDir, ensureBootstrapFiles: !skipBootstrap });
     }
 
-    if (avatar) {
+    // Write name, emoji, and/or avatar to IDENTITY.md so the loaded identity reflects the change.
+    // Parsing uses last-wins, so appending overrides existing values cleanly.
+    // IMPORTANT: emoji must be written as "- Emoji:" (not "- Avatar:") so it overrides the
+    // original "- Emoji:" line set at creation time. agentIdentity.emoji takes higher priority
+    // than agentIdentity.avatar in resolveAgentEmoji(), so using Avatar would never override.
+    const identityName =
+      typeof params.name === "string" && params.name.trim() ? params.name.trim() : null;
+    if (identityName || emoji || avatar) {
       const workspace = workspaceDir ?? resolveAgentWorkspaceDir(nextConfig, agentId);
       await fs.mkdir(workspace, { recursive: true });
       const identityPath = path.join(workspace, DEFAULT_IDENTITY_FILENAME);
-      await fs.appendFile(identityPath, `\n- Avatar: ${sanitizeIdentityLine(avatar)}\n`, "utf-8");
+      const lines: string[] = [];
+      if (identityName) {
+        lines.push(`- Name: ${sanitizeIdentityLine(identityName)}`);
+      }
+      if (emoji) {
+        lines.push(`- Emoji: ${sanitizeIdentityLine(emoji)}`);
+      }
+      if (avatar) {
+        lines.push(`- Avatar: ${sanitizeIdentityLine(avatar)}`);
+      }
+      await fs.appendFile(identityPath, `\n${lines.join("\n")}\n`, "utf-8");
     }
 
     respond(true, { ok: true, agentId }, undefined);
@@ -654,18 +672,66 @@ The SOUL.md should be thoughtful and specific to the agent's purpose. Include se
         text = choices[0]?.message?.content ?? "";
       }
 
-      // Parse JSON from response (strip any markdown fences)
+      // Parse and validate JSON from response (strip any markdown fences first)
       const cleaned = text
         .replace(/```json?\s*/g, "")
         .replace(/```\s*/g, "")
         .trim();
-      const result = JSON.parse(cleaned) as { name: string; emoji: string; soul: string };
+      if (!cleaned) {
+        respond(
+          false,
+          undefined,
+          errorShape(ErrorCodes.INTERNAL_ERROR, "Model returned empty response"),
+        );
+        return;
+      }
+      let parsed: unknown;
+      try {
+        parsed = JSON.parse(cleaned);
+      } catch {
+        wizLog.error("Failed to parse model JSON", { raw: cleaned.slice(0, 200) });
+        respond(
+          false,
+          undefined,
+          errorShape(ErrorCodes.INTERNAL_ERROR, "Model returned non-JSON output"),
+        );
+        return;
+      }
+      // Structural validation — reject if required fields are missing or wrong type
+      if (
+        typeof parsed !== "object" ||
+        parsed === null ||
+        typeof (parsed as Record<string, unknown>).name !== "string" ||
+        typeof (parsed as Record<string, unknown>).emoji !== "string" ||
+        typeof (parsed as Record<string, unknown>).soul !== "string"
+      ) {
+        wizLog.error("Model JSON missing required fields", { parsed });
+        respond(
+          false,
+          undefined,
+          errorShape(
+            ErrorCodes.INTERNAL_ERROR,
+            "Model output missing required fields (name, emoji, soul)",
+          ),
+        );
+        return;
+      }
+      const result = parsed as { name: string; emoji: string; soul: string };
+      // Sanity-check field lengths to catch truncated or empty output
+      if (!result.name.trim() || !result.emoji.trim() || result.soul.length < 20) {
+        respond(
+          false,
+          undefined,
+          errorShape(ErrorCodes.INTERNAL_ERROR, "Model output fields appear empty or truncated"),
+        );
+        return;
+      }
 
       respond(
         true,
         {
-          name: result.name,
-          emoji: result.emoji,
+          name: result.name.trim().slice(0, 100),
+          emoji: result.emoji.trim().slice(0, 10),
           soul: result.soul,
         },
         undefined,
```

### references/v1.4.0/patch-01-sessions-history-rpc.txt

```text
diff --git a/src/gateway/protocol/index.ts b/src/gateway/protocol/index.ts
index 98f1e0e52..66624b4ce 100644
--- a/src/gateway/protocol/index.ts
+++ b/src/gateway/protocol/index.ts
@@ -179,6 +179,8 @@ import {
   SessionsResolveParamsSchema,
   type SessionsUsageParams,
   SessionsUsageParamsSchema,
+  type SessionsHistoryParams,
+  SessionsHistoryParamsSchema,
   type ShutdownEvent,
   ShutdownEventSchema,
   type SkillsBinsParams,
@@ -294,6 +296,8 @@ export const validateSessionsCompactParams = ajv.compile<SessionsCompactParams>(
 );
 export const validateSessionsUsageParams =
   ajv.compile<SessionsUsageParams>(SessionsUsageParamsSchema);
+export const validateSessionsHistoryParams =
+  ajv.compile<SessionsHistoryParams>(SessionsHistoryParamsSchema);
 export const validateConfigGetParams = ajv.compile<ConfigGetParams>(ConfigGetParamsSchema);
 export const validateConfigSetParams = ajv.compile<ConfigSetParams>(ConfigSetParamsSchema);
 export const validateConfigApplyParams = ajv.compile<ConfigApplyParams>(ConfigApplyParamsSchema);
@@ -437,6 +441,7 @@ export {
   SessionsDeleteParamsSchema,
   SessionsCompactParamsSchema,
   SessionsUsageParamsSchema,
+  SessionsHistoryParamsSchema,
   ConfigGetParamsSchema,
   ConfigSetParamsSchema,
   ConfigApplyParamsSchema,
@@ -583,6 +588,7 @@ export type {
   SessionsDeleteParams,
   SessionsCompactParams,
   SessionsUsageParams,
+  SessionsHistoryParams,
   CronJob,
   CronListParams,
   CronStatusParams,
diff --git a/src/gateway/protocol/schema/sessions.ts b/src/gateway/protocol/schema/sessions.ts
index 0b32ef862..2c0fe1975 100644
--- a/src/gateway/protocol/schema/sessions.ts
+++ b/src/gateway/protocol/schema/sessions.ts
@@ -121,3 +121,19 @@ export const SessionsUsageParamsSchema = Type.Object(
   },
   { additionalProperties: false },
 );
+
+export const SessionsHistoryParamsSchema = Type.Object(
+  {
+    /** Session key to load history for. */
+    key: NonEmptyString,
+    /** Max messages to return (default 200, max 500). */
+    limit: Type.Optional(Type.Integer({ minimum: 1, maximum: 500 })),
+    /** Pagination offset (default 0). */
+    offset: Type.Optional(Type.Integer({ minimum: 0 })),
+    /** Text search filter (case-insensitive substring match). */
+    search: Type.Optional(Type.String()),
+    /** Filter by role(s). */
+    rolesFilter: Type.Optional(Type.Array(Type.String())),
+  },
+  { additionalProperties: false },
+);
diff --git a/src/gateway/protocol/schema/types.ts b/src/gateway/protocol/schema/types.ts
index ead66ca78..ac1848a9c 100644
--- a/src/gateway/protocol/schema/types.ts
+++ b/src/gateway/protocol/schema/types.ts
@@ -119,6 +119,7 @@ import type {
   SessionsResetParamsSchema,
   SessionsResolveParamsSchema,
   SessionsUsageParamsSchema,
+  SessionsHistoryParamsSchema,
 } from "./sessions.js";
 import type { PresenceEntrySchema, SnapshotSchema, StateVersionSchema } from "./snapshot.js";
 import type {
@@ -167,6 +168,7 @@ export type SessionsResetParams = Static<typeof SessionsResetParamsSchema>;
 export type SessionsDeleteParams = Static<typeof SessionsDeleteParamsSchema>;
 export type SessionsCompactParams = Static<typeof SessionsCompactParamsSchema>;
 export type SessionsUsageParams = Static<typeof SessionsUsageParamsSchema>;
+export type SessionsHistoryParams = Static<typeof SessionsHistoryParamsSchema>;
 export type ConfigGetParams = Static<typeof ConfigGetParamsSchema>;
 export type ConfigSetParams = Static<typeof ConfigSetParamsSchema>;
 export type ConfigApplyParams = Static<typeof ConfigApplyParamsSchema>;
diff --git a/src/gateway/server-methods/sessions.ts b/src/gateway/server-methods/sessions.ts
index ffe69ba88..8689f739b 100644
--- a/src/gateway/server-methods/sessions.ts
+++ b/src/gateway/server-methods/sessions.ts
@@ -24,6 +24,7 @@ import {
   validateSessionsPreviewParams,
   validateSessionsResetParams,
   validateSessionsResolveParams,
+  validateSessionsHistoryParams,
 } from "../protocol/index.js";
 import {
   archiveFileOnDisk,
@@ -498,4 +499,98 @@ export const sessionsHandlers: GatewayRequestHandlers = {
       undefined,
     );
   },
+
+  "sessions.history": ({ params, respond }) => {
+    if (!assertValidParams(params, validateSessionsHistoryParams, "sessions.history", respond)) {
+      return;
+    }
+    const p = params;
+    const key = requireSessionKey(p.key, respond);
+    if (!key) return;
+
+    const cfg = loadConfig();
+    const storeTarget = resolveGatewaySessionStoreTarget({ cfg, key, scanLegacyKeys: false });
+    const store = loadSessionStore(storeTarget.storePath);
+    const target = resolveGatewaySessionStoreTarget({ cfg, key, store });
+    const entry = target.storeKeys.map((candidate) => store[candidate]).find(Boolean);
+
+    if (!entry?.sessionId) {
+      respond(true, { key, sessionId: "", agentId: target.agentId ?? "", total: 0, offset: 0, items: [] }, undefined);
+      return;
+    }
+
+    const candidates = resolveSessionTranscriptCandidates(
+      entry.sessionId,
+      target.storePath,
+      entry.sessionFile,
+      target.agentId,
+    );
+    const filePath = candidates.find((p) => fs.existsSync(p));
+    if (!filePath) {
+      respond(true, { key, sessionId: entry.sessionId, agentId: target.agentId ?? "", total: 0, offset: 0, items: [] }, undefined);
+      return;
+    }
+
+    const limit = Math.min(p.limit ?? 200, 500);
+    const offset = p.offset ?? 0;
+    const search = typeof p.search === "string" ? p.search.trim().toLowerCase() : "";
+    const rolesFilter = Array.isArray(p.rolesFilter) && p.rolesFilter.length > 0
+      ? new Set(p.rolesFilter.map((r: string) => r.toLowerCase()))
+      : null;
+
+    // Read full JSONL and extract messages
+    type HistoryItem = { role: string; text: string; timestamp: string };
+    const allItems: HistoryItem[] = [];
+    try {
+      const content = fs.readFileSync(filePath, "utf-8");
+      for (const line of content.split("\n")) {
+        if (!line.trim()) continue;
+        try {
+          const parsed = JSON.parse(line);
+          if (parsed?.type !== "message") continue;
+          const msg = parsed?.message;
+          if (!msg || typeof msg !== "object") continue;
+
+          const role: string = msg.role ?? "other";
+          let text = "";
+          if (typeof msg.content === "string") {
+            text = msg.content;
+          } else if (Array.isArray(msg.content)) {
+            text = msg.content
+              .filter((c: { type?: string }) => c?.type === "text")
+              .map((c: { text?: string }) => c?.text ?? "")
+              .join("\n");
+          }
+
+          const timestamp: string = parsed.timestamp ?? "";
+
+          // Apply filters
+          if (rolesFilter && !rolesFilter.has(role.toLowerCase())) continue;
+          if (search && !text.toLowerCase().includes(search)) continue;
+
+          allItems.push({ role, text, timestamp });
+        } catch {
+          // skip malformed lines
+        }
+      }
+    } catch {
+      respond(true, { key, sessionId: entry.sessionId, agentId: target.agentId ?? "", total: 0, offset: 0, items: [] }, undefined);
+      return;
+    }
+
+    const total = allItems.length;
+    const paged = allItems.slice(offset, offset + limit);
+    respond(
+      true,
+      {
+        key,
+        sessionId: entry.sessionId,
+        agentId: target.agentId ?? "",
+        total,
+        offset,
+        items: paged,
+      },
+      undefined,
+    );
+  },
 };
```

### references/v1.4.0/patch-02-sessions-tab-overhaul.txt

```text
diff --git a/ui/src/ui/views/sessions.ts b/ui/src/ui/views/sessions.ts
index 6f0332f62..eea2fe5bd 100644
--- a/ui/src/ui/views/sessions.ts
+++ b/ui/src/ui/views/sessions.ts
@@ -4,6 +4,12 @@ import { pathForTab } from "../navigation.ts";
 import { formatSessionTokens } from "../presenter.ts";
 import type { GatewaySessionRow, SessionsListResult } from "../types.ts";
 
+export type AgentInfo = {
+  id: string;
+  name: string;
+  emoji?: string;
+};
+
 export type SessionsProps = {
   loading: boolean;
   result: SessionsListResult | null;
@@ -13,6 +19,9 @@ export type SessionsProps = {
   includeGlobal: boolean;
   includeUnknown: boolean;
   basePath: string;
+  agents?: AgentInfo[];
+  agentFilter?: string;
+  onAgentFilterChange?: (agentId: string) => void;
   onFiltersChange: (next: {
     activeMinutes: string;
     limit: string;
@@ -30,26 +39,17 @@ export type SessionsProps = {
     },
   ) => void;
   onDelete: (key: string) => void;
+  onViewHistory?: (key: string) => void;
 };
 
 const THINK_LEVELS = ["", "off", "minimal", "low", "medium", "high", "xhigh"] as const;
 const BINARY_THINK_LEVELS = ["", "off", "on"] as const;
-const VERBOSE_LEVELS = [
-  { value: "", label: "inherit" },
-  { value: "off", label: "off (explicit)" },
-  { value: "on", label: "on" },
-  { value: "full", label: "full" },
-] as const;
 const REASONING_LEVELS = ["", "off", "on", "stream"] as const;
 
 function normalizeProviderId(provider?: string | null): string {
-  if (!provider) {
-    return "";
-  }
+  if (!provider) return "";
   const normalized = provider.trim().toLowerCase();
-  if (normalized === "z.ai" || normalized === "z-ai") {
-    return "zai";
-  }
+  if (normalized === "z.ai" || normalized === "z-ai") return "zai";
   return normalized;
 }
 
@@ -62,59 +62,73 @@ function resolveThinkLevelOptions(provider?: string | null): readonly string[] {
 }
 
 function withCurrentOption(options: readonly string[], current: string): string[] {
-  if (!current) {
-    return [...options];
-  }
-  if (options.includes(current)) {
-    return [...options];
-  }
+  if (!current || options.includes(current)) return [...options];
   return [...options, current];
 }
 
-function withCurrentLabeledOption(
-  options: readonly { value: string; label: string }[],
-  current: string,
-): Array<{ value: string; label: string }> {
-  if (!current) {
-    return [...options];
-  }
-  if (options.some((option) => option.value === current)) {
-    return [...options];
-  }
-  return [...options, { value: current, label: `${current} (custom)` }];
-}
-
 function resolveThinkLevelDisplay(value: string, isBinary: boolean): string {
-  if (!isBinary) {
-    return value;
-  }
-  if (!value || value === "off") {
-    return value;
-  }
+  if (!isBinary) return value;
+  if (!value || value === "off") return value;
   return "on";
 }
 
 function resolveThinkLevelPatchValue(value: string, isBinary: boolean): string | null {
-  if (!value) {
-    return null;
-  }
-  if (!isBinary) {
-    return value;
-  }
-  if (value === "on") {
-    return "low";
-  }
+  if (!value) return null;
+  if (!isBinary) return value;
+  if (value === "on") return "low";
   return value;
 }
 
+// ── Session display name resolution ──────────────────────────────
+
+function resolveSessionFriendlyName(key: string, row: GatewaySessionRow): string {
+  const label = row.label?.trim();
+  if (label && label !== key) return label;
+  const dn = row.displayName?.trim();
+  if (dn && dn !== key) return dn;
+  if (key === "main" || key.endsWith(":main")) return "Main Session";
+  if (key.includes(":cron:") && key.includes(":run:")) return "Cron Run";
+  if (key.includes(":cron:")) return "Cron Job";
+  if (key.includes(":subagent:")) return "Subagent";
+  if (key.includes(":openai:")) return "OpenAI Session";
+  const directMatch = key.match(/:([^:]+):direct:(.+)$/);
+  if (directMatch) return `${capitalize(directMatch[1])} · ${directMatch[2]}`;
+  const groupMatch = key.match(/:([^:]+):group:(.+)$/);
+  if (groupMatch) return `${capitalize(groupMatch[1])} Group`;
+  return key;
+}
+
+function capitalize(s: string): string {
+  return s.charAt(0).toUpperCase() + s.slice(1);
+}
+
+function extractAgentId(key: string): string {
+  const match = key.match(/^agent:([^:]+):/);
+  return match ? match[1] : "unknown";
+}
+
+function resolveAgentLabel(agentId: string, agents?: AgentInfo[]): string {
+  if (!agents) return agentId;
+  const agent = agents.find((a) => a.id === agentId);
+  if (agent) return `${agent.emoji ?? "🤖"} ${agent.name}`;
+  return agentId;
+}
+
 export function renderSessions(props: SessionsProps) {
-  const rows = props.result?.sessions ?? [];
+  const allRows = props.result?.sessions ?? [];
+  const agents = props.agents ?? [];
+  const agentFilter = props.agentFilter ?? "";
+
+  const rows = agentFilter
+    ? allRows.filter((row) => extractAgentId(row.key) === agentFilter)
+    : allRows;
+
   return html`
     <section class="card">
       <div class="row" style="justify-content: space-between;">
         <div>
           <div class="card-title">Sessions</div>
-          <div class="card-sub">Active session keys and per-session overrides.</div>
+          <div class="card-sub">Inspect active sessions and adjust per-session defaults.</div>
         </div>
         <button class="btn" ?disabled=${props.loading} @click=${props.onRefresh}>
           ${props.loading ? "Loading…" : "Refresh"}
@@ -122,6 +136,25 @@ export function renderSessions(props: SessionsProps) {
       </div>
 
       <div class="filters" style="margin-top: 14px;">
+        ${agents.length > 0
+          ? html`
+              <label class="field">
+                <span>Agent</span>
+                <select
+                  @change=${(e: Event) =>
+                    props.onAgentFilterChange?.((e.target as HTMLSelectElement).value)}
+                >
+                  <option value="" ?selected=${!agentFilter}>All Agents</option>
+                  ${agents.map(
+                    (a) =>
+                      html`<option value=${a.id} ?selected=${agentFilter === a.id}>
+                        ${a.emoji ?? "🤖"} ${a.name}
+                      </option>`,
+                  )}
+                </select>
+              </label>
+            `
+          : nothing}
         <label class="field">
           <span>Active within (minutes)</span>
           <input
@@ -178,39 +211,86 @@ export function renderSessions(props: SessionsProps) {
         </label>
       </div>
 
-      ${
-        props.error
-          ? html`<div class="callout danger" style="margin-top: 12px;">${props.error}</div>`
-          : nothing
-      }
+      ${props.error
+        ? html`<div class="callout danger" style="margin-top: 12px;">${props.error}</div>`
+        : nothing}
 
       <div class="muted" style="margin-top: 12px;">
         ${props.result ? `Store: ${props.result.path}` : ""}
+        ${agentFilter && rows.length === 0
+          ? ` · No sessions for ${resolveAgentLabel(agentFilter, agents)}`
+          : ` · ${rows.length} session${rows.length !== 1 ? "s" : ""}`}
       </div>
 
-      <div class="table" style="margin-top: 16px;">
-        <div class="table-head">
-          <div>Key</div>
-          <div>Label</div>
+      <div class="sessions-grid" style="margin-top: 16px;">
+        <div class="sessions-grid__head">
+          <div>Session</div>
+          <div>Agent</div>
           <div>Kind</div>
           <div>Updated</div>
           <div>Tokens</div>
           <div>Thinking</div>
-          <div>Verbose</div>
           <div>Reasoning</div>
           <div>Actions</div>
         </div>
-        ${
-          rows.length === 0
-            ? html`
-                <div class="muted">No sessions found.</div>
-              `
-            : rows.map((row) =>
-                renderRow(row, props.basePath, props.onPatch, props.onDelete, props.loading),
-              )
-        }
+        ${rows.length === 0
+          ? html`
+              <div class="muted" style="padding: 16px; grid-column: 1 / -1;">
+                ${agentFilter
+                  ? `No sessions found for ${resolveAgentLabel(agentFilter, agents)}.`
+                  : "No sessions found."}
+              </div>
+            `
+          : rows.map((row) =>
+              renderRow(row, props.basePath, props.onPatch, props.onDelete, props.loading, props.onViewHistory, agents),
+            )}
       </div>
     </section>
+
+    <style>
+      .sessions-grid {
+        display: grid;
+        grid-template-columns: 2fr 1.2fr 0.6fr 0.8fr 1fr 0.8fr 0.8fr auto;
+        gap: 0;
+        font-size: 13px;
+      }
+      .sessions-grid__head {
+        display: contents;
+      }
+      .sessions-grid__head > div {
+        padding: 8px 10px;
+        font-weight: 600;
+        font-size: 12px;
+        text-transform: uppercase;
+        letter-spacing: 0.5px;
+        color: var(--text-muted, #888);
+        border-bottom: 1px solid var(--border, #333);
+      }
+      .sessions-grid__row {
+        display: contents;
+      }
+      .sessions-grid__row > div {
+        padding: 10px 10px;
+        border-bottom: 1px solid var(--border-subtle, rgba(255,255,255,0.06));
+        display: flex;
+        align-items: center;
+      }
+      .sessions-grid__row:hover > div {
+        background: rgba(255,255,255,0.02);
+      }
+      .sessions-grid__row .session-name-cell {
+        flex-direction: column;
+        align-items: flex-start;
+        justify-content: center;
+      }
+      .sessions-grid__row .session-actions {
+        gap: 6px;
+        justify-content: flex-end;
+      }
+      .sessions-grid select {
+        max-width: 100px;
+      }
+    </style>
   `;
 }
 
@@ -220,44 +300,37 @@ function renderRow(
   onPatch: SessionsProps["onPatch"],
   onDelete: SessionsProps["onDelete"],
   disabled: boolean,
+  onViewHistory?: SessionsProps["onViewHistory"],
+  agents?: AgentInfo[],
 ) {
   const updated = row.updatedAt ? formatRelativeTimestamp(row.updatedAt) : "n/a";
   const rawThinking = row.thinkingLevel ?? "";
   const isBinaryThinking = isBinaryThinkingProvider(row.modelProvider);
   const thinking = resolveThinkLevelDisplay(rawThinking, isBinaryThinking);
   const thinkLevels = withCurrentOption(resolveThinkLevelOptions(row.modelProvider), thinking);
-  const verbose = row.verboseLevel ?? "";
-  const verboseLevels = withCurrentLabeledOption(VERBOSE_LEVELS, verbose);
   const reasoning = row.reasoningLevel ?? "";
   const reasoningLevels = withCurrentOption(REASONING_LEVELS, reasoning);
-  const displayName =
-    typeof row.displayName === "string" && row.displayName.trim().length > 0
-      ? row.displayName.trim()
-      : null;
-  const label = typeof row.label === "string" ? row.label.trim() : "";
-  const showDisplayName = Boolean(displayName && displayName !== row.key && displayName !== label);
+
+  const friendlyName = resolveSessionFriendlyName(row.key, row);
+  const agentId = extractAgentId(row.key);
+  const agentLabel = resolveAgentLabel(agentId, agents);
+
   const canLink = row.kind !== "global";
   const chatUrl = canLink
     ? `${pathForTab("chat", basePath)}?session=${encodeURIComponent(row.key)}`
     : null;
 
   return html`
-    <div class="table-row">
-      <div class="mono session-key-cell">
-        ${canLink ? html`<a href=${chatUrl} class="session-link">${row.key}</a>` : row.key}
-        ${showDisplayName ? html`<span class="muted session-key-display-name">${displayName}</span>` : nothing}
-      </div>
-      <div>
-        <input
-          .value=${row.label ?? ""}
-          ?disabled=${disabled}
-          placeholder="(optional)"
-          @change=${(e: Event) => {
-            const value = (e.target as HTMLInputElement).value.trim();
-            onPatch(row.key, { label: value || null });
-          }}
-        />
+    <div class="sessions-grid__row">
+      <div class="session-name-cell">
+        ${canLink
+          ? html`<a href=${chatUrl} class="session-link" style="font-weight: 600; color: var(--accent, #6366f1);">${friendlyName}</a>`
+          : html`<span style="font-weight: 600;">${friendlyName}</span>`}
+        <span class="muted" style="font-size: 11px; opacity: 0.5; font-family: monospace; word-break: break-all;">
+          ${row.key}
+        </span>
       </div>
+      <div style="font-size: 13px;">${agentLabel}</div>
       <div>${row.kind}</div>
       <div>${updated}</div>
       <div>${formatSessionTokens(row)}</div>
@@ -266,32 +339,11 @@ function renderRow(
           ?disabled=${disabled}
           @change=${(e: Event) => {
             const value = (e.target as HTMLSelectElement).value;
-            onPatch(row.key, {
-              thinkingLevel: resolveThinkLevelPatchValue(value, isBinaryThinking),
-            });
+            onPatch(row.key, { thinkingLevel: resolveThinkLevelPatchValue(value, isBinaryThinking) });
           }}
         >
           ${thinkLevels.map(
-            (level) =>
-              html`<option value=${level} ?selected=${thinking === level}>
-                ${level || "inherit"}
-              </option>`,
-          )}
-        </select>
-      </div>
-      <div>
-        <select
-          ?disabled=${disabled}
-          @change=${(e: Event) => {
-            const value = (e.target as HTMLSelectElement).value;
-            onPatch(row.key, { verboseLevel: value || null });
-          }}
-        >
-          ${verboseLevels.map(
-            (level) =>
-              html`<option value=${level.value} ?selected=${verbose === level.value}>
-                ${level.label}
-              </option>`,
+            (level) => html`<option value=${level} ?selected=${thinking === level}>${level || "inherit"}</option>`,
           )}
         </select>
       </div>
@@ -304,17 +356,15 @@ function renderRow(
           }}
         >
           ${reasoningLevels.map(
-            (level) =>
-              html`<option value=${level} ?selected=${reasoning === level}>
-                ${level || "inherit"}
-              </option>`,
+            (level) => html`<option value=${level} ?selected=${reasoning === level}>${level || "inherit"}</option>`,
           )}
         </select>
       </div>
-      <div>
-        <button class="btn danger" ?disabled=${disabled} @click=${() => onDelete(row.key)}>
-          Delete
-        </button>
+      <div class="session-actions">
+        ${onViewHistory
+          ? html`<button class="btn" ?disabled=${disabled} @click=${() => onViewHistory(row.key)}>History</button>`
+          : nothing}
+        <button class="btn danger" ?disabled=${disabled} @click=${() => onDelete(row.key)}>Delete</button>
       </div>
     </div>
   `;
```

### references/v1.4.0/patch-03-app-wiring.txt

```text
diff --git a/ui/src/ui/app-render.ts b/ui/src/ui/app-render.ts
index f9adac183..599bc5b6a 100644
--- a/ui/src/ui/app-render.ts
+++ b/ui/src/ui/app-render.ts
@@ -102,6 +102,7 @@ import { renderNodes } from "./views/nodes.ts";
 import { renderOverview } from "./views/overview.ts";
 import { renderPipedream } from "./views/pipedream.ts";
 import { renderSessions } from "./views/sessions.ts";
+import { renderSessionHistoryModal } from "./views/sessions-history-modal.ts";
 import { renderSkills } from "./views/skills.ts";
 import { renderZapier } from "./views/zapier.ts";
 // import { loadPipedreamState, ... } from "./controllers/pipedream.ts";
@@ -122,6 +123,42 @@ import { renderZapier } from "./views/zapier.ts";
 const AVATAR_DATA_RE = /^data:/i;
 const AVATAR_HTTP_RE = /^https?:\/\//i;
 
+import type { SessionHistoryResult } from "./views/sessions-history-modal.ts";
+
+async function loadSessionHistory(
+  state: AppViewState,
+  key: string,
+  offset = 0,
+  search?: string,
+  roleFilter?: string,
+  append = false,
+) {
+  if (!state.client || !state.connected) return;
+  state.sessionHistoryLoading = true;
+  state.sessionHistoryError = null;
+  try {
+    const params: Record<string, unknown> = { key, limit: 100, offset };
+    if (search) params.search = search;
+    if (roleFilter && roleFilter !== "all") params.rolesFilter = [roleFilter];
+    const res = await state.client.request<SessionHistoryResult>("sessions.history", params);
+    if (res) {
+      if (append && state.sessionHistoryResult) {
+        state.sessionHistoryResult = {
+          ...res,
+          items: [...state.sessionHistoryResult.items, ...res.items],
+          offset: state.sessionHistoryResult.offset,
+        };
+      } else {
+        state.sessionHistoryResult = res;
+      }
+    }
+  } catch (err) {
+    state.sessionHistoryError = String(err);
+  } finally {
+    state.sessionHistoryLoading = false;
+  }
+}
+
 function resolveAssistantAvatarUrl(state: AppViewState): string | undefined {
   const list = state.agentsList?.agents ?? [];
   const parsed = parseAgentSessionKey(state.sessionKey);
@@ -343,6 +380,15 @@ export function renderApp(state: AppViewState) {
                 includeGlobal: state.sessionsIncludeGlobal,
                 includeUnknown: state.sessionsIncludeUnknown,
                 basePath: state.basePath,
+                agents: (state.agentsList?.agents ?? []).map((a: { id: string; name?: string; identity?: { emoji?: string } }) => ({
+                  id: a.id,
+                  name: a.identity?.name ?? a.name ?? a.id,
+                  emoji: a.identity?.emoji,
+                })),
+                agentFilter: state.sessionsAgentFilter ?? "",
+                onAgentFilterChange: (agentId: string) => {
+                  state.sessionsAgentFilter = agentId;
+                },
                 onFiltersChange: (next) => {
                   state.sessionsFilterActive = next.activeMinutes;
                   state.sessionsFilterLimit = next.limit;
@@ -352,10 +398,85 @@ export function renderApp(state: AppViewState) {
                 onRefresh: () => loadSessions(state),
                 onPatch: (key, patch) => patchSession(state, key, patch),
                 onDelete: (key) => deleteSessionAndRefresh(state, key),
+                onViewHistory: (key) => {
+                  // Extract agent from key and pre-select both agent and session
+                  const agentMatch = key.match(/^agent:([^:]+):/);
+                  state.sessionHistoryAgentFilter = agentMatch ? agentMatch[1] : "";
+                  state.sessionHistoryKey = key;
+                  state.sessionHistoryOpen = true;
+                  state.sessionHistoryResult = null;
+                  state.sessionHistorySearch = "";
+                  state.sessionHistoryRoleFilter = "all";
+                  void loadSessionHistory(state, key);
+                },
               })
             : nothing
         }
 
+        ${renderSessionHistoryModal({
+          open: state.sessionHistoryOpen,
+          loading: state.sessionHistoryLoading,
+          error: state.sessionHistoryError,
+          result: state.sessionHistoryResult,
+          agents: (state.agentsList?.agents ?? []).map((a: { id: string; name?: string; identity?: { emoji?: string } }) => ({
+            id: a.id,
+            name: a.identity?.name ?? a.name ?? a.id,
+            emoji: a.identity?.emoji,
+          })),
+          agentFilter: state.sessionHistoryAgentFilter,
+          sessions: (state.sessionsResult?.sessions ?? [])
+            .filter((s: { key: string }) => {
+              if (!state.sessionHistoryAgentFilter) return true;
+              const parsed = s.key.match(/^agent:([^:]+):/);
+              return parsed ? parsed[1] === state.sessionHistoryAgentFilter : false;
+            })
+            .map((s: { key: string; displayName?: string; label?: string }) => ({
+              key: s.key,
+              displayName: s.displayName ?? s.label ?? s.key,
+            })),
+          sessionKey: state.sessionHistoryKey,
+          search: state.sessionHistorySearch,
+          roleFilter: state.sessionHistoryRoleFilter,
+          onClose: () => {
+            state.sessionHistoryOpen = false;
+          },
+          onAgentChange: (agentId: string) => {
+            state.sessionHistoryAgentFilter = agentId;
+            state.sessionHistoryKey = "";
+            state.sessionHistoryResult = null;
+          },
+          onSessionChange: (key: string) => {
+            state.sessionHistoryKey = key;
+            state.sessionHistoryResult = null;
+            state.sessionHistorySearch = "";
+            state.sessionHistoryRoleFilter = "all";
+            if (key) void loadSessionHistory(state, key);
+          },
+          onSearchChange: (search: string) => {
+            state.sessionHistorySearch = search;
+            clearTimeout((state as unknown as Record<string, ReturnType<typeof setTimeout>>).__historySearchTimer);
+            (state as unknown as Record<string, ReturnType<typeof setTimeout>>).__historySearchTimer = setTimeout(() => {
+              if (state.sessionHistoryKey) {
+                state.sessionHistoryResult = null;
+                void loadSessionHistory(state, state.sessionHistoryKey, 0, search, state.sessionHistoryRoleFilter);
+              }
+            }, 300);
+          },
+          onRoleFilterChange: (role: string) => {
+            state.sessionHistoryRoleFilter = role;
+            state.sessionHistoryResult = null;
+            if (state.sessionHistoryKey) {
+              void loadSessionHistory(state, state.sessionHistoryKey, 0, state.sessionHistorySearch, role);
+            }
+          },
+          onLoadMore: () => {
+            if (state.sessionHistoryResult && state.sessionHistoryKey) {
+              const nextOffset = state.sessionHistoryResult.offset + state.sessionHistoryResult.items.length;
+              void loadSessionHistory(state, state.sessionHistoryKey, nextOffset, state.sessionHistorySearch, state.sessionHistoryRoleFilter, true);
+            }
+          },
+        })}
+
         ${renderUsageTab(state)}
 
         ${
diff --git a/ui/src/ui/app-view-state.ts b/ui/src/ui/app-view-state.ts
index 013a29e5b..4bdff76c7 100644
--- a/ui/src/ui/app-view-state.ts
+++ b/ui/src/ui/app-view-state.ts
@@ -155,6 +155,16 @@ export type AppViewState = {
   sessionsFilterLimit: string;
   sessionsIncludeGlobal: boolean;
   sessionsIncludeUnknown: boolean;
+  sessionsAgentFilter: string;
+  // Session history modal
+  sessionHistoryOpen: boolean;
+  sessionHistoryKey: string;
+  sessionHistoryAgentFilter: string;
+  sessionHistorySearch: string;
+  sessionHistoryRoleFilter: string;
+  sessionHistoryLoading: boolean;
+  sessionHistoryError: string | null;
+  sessionHistoryResult: import("./views/sessions-history-modal.ts").SessionHistoryResult | null;
   usageLoading: boolean;
   usageResult: SessionsUsageResult | null;
   usageCostSummary: CostUsageSummary | null;
diff --git a/ui/src/ui/app.ts b/ui/src/ui/app.ts
index 3d23d5469..2669b5ffa 100644
--- a/ui/src/ui/app.ts
+++ b/ui/src/ui/app.ts
@@ -260,6 +260,17 @@ export class OpenClawApp extends LitElement {
   @state() sessionsFilterLimit = "120";
   @state() sessionsIncludeGlobal = true;
   @state() sessionsIncludeUnknown = false;
+  @state() sessionsAgentFilter = "";
+
+  // Session history modal state
+  @state() sessionHistoryOpen = false;
+  @state() sessionHistoryKey = "";
+  @state() sessionHistoryAgentFilter = "";
+  @state() sessionHistorySearch = "";
+  @state() sessionHistoryRoleFilter = "all";
+  @state() sessionHistoryLoading = false;
+  @state() sessionHistoryError: string | null = null;
+  @state() sessionHistoryResult: import("./views/sessions-history-modal.ts").SessionHistoryResult | null = null;
 
   @state() usageLoading = false;
   @state() usageResult: import("./types.js").SessionsUsageResult | null = null;
```

### references/v1.4.0/patch-04-sessions-history-modal.ts

```typescript
import { html, nothing } from "lit";

export type SessionHistoryItem = {
  role: string;
  text: string;
  timestamp: string;
};

export type SessionHistoryResult = {
  key: string;
  sessionId: string;
  agentId: string;
  total: number;
  offset: number;
  items: SessionHistoryItem[];
};

export type SessionHistoryModalProps = {
  open: boolean;
  loading: boolean;
  error: string | null;
  result: SessionHistoryResult | null;
  /** All available agents for the filter dropdown */
  agents: Array<{ id: string; name: string; emoji?: string }>;
  /** Currently selected agent filter (empty = all) */
  agentFilter: string;
  /** All sessions for the filtered agent */
  sessions: Array<{ key: string; displayName?: string }>;
  /** Currently selected session key */
  sessionKey: string;
  /** Search input value */
  search: string;
  /** Active role filter */
  roleFilter: string; // "all" | "user" | "assistant" | "system" | "tool"
  onClose: () => void;
  onAgentChange: (agentId: string) => void;
  onSessionChange: (key: string) => void;
  onSearchChange: (search: string) => void;
  onRoleFilterChange: (role: string) => void;
  onLoadMore: () => void;
};

function roleIcon(role: string): string {
  switch (role) {
    case "user":
      return "👤";
    case "assistant":
      return "🤖";
    case "system":
      return "⚙️";
    case "tool":
    case "toolResult":
      return "🔧";
    default:
      return "💬";
  }
}

function roleLabel(role: string): string {
  switch (role) {
    case "user":
      return "User";
    case "assistant":
      return "Assistant";
    case "system":
      return "System";
    case "tool":
    case "toolResult":
      return "Tool";
    default:
      return role;
  }
}

function formatTimestamp(ts: string): string {
  if (!ts) return "";
  try {
    const d = new Date(ts);
    return d.toLocaleString(undefined, {
      month: "short",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  } catch {
    return ts;
  }
}

const ROLE_FILTERS = ["all", "user", "assistant", "system", "tool"] as const;

export function renderSessionHistoryModal(props: SessionHistoryModalProps) {
  if (!props.open) return nothing;

  const items = props.result?.items ?? [];
  const total = props.result?.total ?? 0;
  const showing = (props.result?.offset ?? 0) + items.length;
  const hasMore = showing < total;

  return html`
    <div
      class="modal-overlay"
      @click=${(e: Event) => {
        if ((e.target as HTMLElement).classList.contains("modal-overlay")) props.onClose();
      }}
    >
      <div class="modal-panel session-history-modal">
        <div class="modal-header">
          <div class="card-title">Session History</div>
          <button class="btn" @click=${props.onClose}>✕</button>
        </div>

        <div class="session-history-filters">
          <label class="field">
            <span>Agent</span>
            <select
              .value=${props.agentFilter}
              @change=${(e: Event) =>
                props.onAgentChange((e.target as HTMLSelectElement).value)}
            >
              <option value="">All Agents</option>
              ${props.agents.map(
                (a) =>
                  html`<option value=${a.id} ?selected=${props.agentFilter === a.id}>
                    ${a.emoji ?? "🤖"} ${a.name || a.id}
                  </option>`,
              )}
            </select>
          </label>

          <label class="field" style="flex: 1;">
            <span>Session</span>
            <select
              .value=${props.sessionKey}
              @change=${(e: Event) =>
                props.onSessionChange((e.target as HTMLSelectElement).value)}
            >
              <option value="">Select a session...</option>
              ${props.sessions.map(
                (s) =>
                  html`<option value=${s.key} ?selected=${props.sessionKey === s.key}>
                    ${s.displayName || s.key}
                  </option>`,
              )}
            </select>
          </label>
        </div>

        <div class="session-history-filters">
          <label class="field" style="flex: 1;">
            <span>Search</span>
            <input
              type="text"
              .value=${props.search}
              placeholder="Search messages..."
              @input=${(e: Event) =>
                props.onSearchChange((e.target as HTMLInputElement).value)}
            />
          </label>

          <div class="session-history-role-chips">
            ${ROLE_FILTERS.map(
              (role) => html`
                <button
                  class="btn btn-sm ${props.roleFilter === role ? "btn-active" : ""}"
                  @click=${() => props.onRoleFilterChange(role)}
                >
                  ${role === "all" ? "All" : roleLabel(role)}
                </button>
              `,
            )}
          </div>
        </div>

        ${props.error
          ? html`<div class="callout danger" style="margin: 12px 0;">${props.error}</div>`
          : nothing}

        <div class="session-history-messages">
          ${props.loading && items.length === 0
            ? html`<div class="muted" style="padding: 24px; text-align: center;">Loading...</div>`
            : items.length === 0 && props.sessionKey
              ? html`<div class="muted" style="padding: 24px; text-align: center;">No messages found.</div>`
              : !props.sessionKey
                ? html`<div class="muted" style="padding: 24px; text-align: center;">Select a session to view history.</div>`
                : nothing}

          ${items.map(
            (item) => html`
              <div class="session-history-msg session-history-msg--${item.role}">
                <div class="session-history-msg-header">
                  <span class="session-history-msg-role">
                    ${roleIcon(item.role)} ${roleLabel(item.role)}
                  </span>
                  <span class="muted">${formatTimestamp(item.timestamp)}</span>
                </div>
                <div class="session-history-msg-text">${item.text}</div>
              </div>
            `,
          )}

          ${hasMore
            ? html`
                <div style="text-align: center; padding: 12px;">
                  <button class="btn" ?disabled=${props.loading} @click=${props.onLoadMore}>
                    ${props.loading ? "Loading..." : `Load More ↓`}
                  </button>
                  <span class="muted" style="margin-left: 8px;">
                    Showing ${showing} of ${total}
                  </span>
                </div>
              `
            : items.length > 0
              ? html`<div class="muted" style="text-align: center; padding: 12px;">
                  ${total} message${total !== 1 ? "s" : ""} total
                </div>`
              : nothing}
        </div>
      </div>
    </div>

    <style>
      .modal-overlay {
        position: fixed;
        inset: 0;
        background: rgba(0, 0, 0, 0.6);
        z-index: 1000;
        display: flex;
        align-items: center;
        justify-content: center;
        backdrop-filter: blur(2px);
      }
      .session-history-modal {
        background: var(--bg-card, #1a1a2e);
        border: 1px solid var(--border, #333);
        border-radius: 12px;
        width: 90vw;
        max-width: 800px;
        max-height: 85vh;
        display: flex;
        flex-direction: column;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
      }
      .modal-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 16px 20px;
        border-bottom: 1px solid var(--border, #333);
      }
      .session-history-filters {
        display: flex;
        gap: 12px;
        padding: 12px 20px;
        align-items: end;
        flex-wrap: wrap;
      }
      .session-history-role-chips {
        display: flex;
        gap: 4px;
        align-items: end;
        padding-bottom: 2px;
      }
      .btn-sm {
        padding: 4px 10px;
        font-size: 12px;
      }
      .btn-active {
        background: var(--accent, #6366f1);
        color: white;
      }
      .session-history-messages {
        flex: 1;
        overflow-y: auto;
        padding: 0 20px 16px;
        min-height: 200px;
      }
      .session-history-msg {
        padding: 10px 0;
        border-bottom: 1px solid var(--border-subtle, rgba(255, 255, 255, 0.06));
      }
      .session-history-msg:last-child {
        border-bottom: none;
      }
      .session-history-msg-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 4px;
      }
      .session-history-msg-role {
        font-weight: 600;
        font-size: 13px;
      }
      .session-history-msg-text {
        font-size: 14px;
        line-height: 1.5;
        white-space: pre-wrap;
        word-break: break-word;
        color: var(--text, #e0e0e0);
        max-height: 300px;
        overflow-y: auto;
      }
      .session-history-msg--user .session-history-msg-role {
        color: var(--accent, #6366f1);
      }
      .session-history-msg--assistant .session-history-msg-role {
        color: #10b981;
      }
      .session-history-msg--system .session-history-msg-role {
        color: #f59e0b;
      }
      .session-history-msg--tool .session-history-msg-role,
      .session-history-msg--toolResult .session-history-msg-role {
        color: #8b5cf6;
      }
    </style>
  `;
}
```

### references/v1.4.0/patch-05-chat-sessions-all.txt

```text
diff --git a/ui/src/ui/app-chat.ts b/ui/src/ui/app-chat.ts
index 1e824fb4f..aef188737 100644
--- a/ui/src/ui/app-chat.ts
+++ b/ui/src/ui/app-chat.ts
@@ -24,7 +24,7 @@ export type ChatHost = {
   refreshSessionsAfterChat: Set<string>;
 };
 
-export const CHAT_SESSIONS_ACTIVE_MINUTES = 120;
+export const CHAT_SESSIONS_ACTIVE_MINUTES = 0;
 
 export function isChatBusy(host: ChatHost) {
   return host.chatSending || Boolean(host.chatRunId);
```

