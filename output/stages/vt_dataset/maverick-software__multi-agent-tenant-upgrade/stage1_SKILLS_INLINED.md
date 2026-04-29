# agent-chat-ux

**name:** agent-chat-ux  
**version:** 1.3.0  
**author:** Charles Sears  
**description:** Upgrades the OpenClaw Control UI chat and agent experience — agent selector dropdown in chat, per-agent session filtering, new session button, Create Agent wizard (manual + AI), emoji picker, edit/delete agents inline, agent-specific cron stats, model selector improvements, and backend agent CRUD methods.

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
| `ui/src/ui/app-render.ts` | Create/wizard props wiring + edit agent save handler (emoji param, cache eviction) |
| `ui/src/ui/app.ts` | 19 `@state()` fields: create/wizard (10) + edit/delete agent (9) |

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
  "version": "1.3.0",
  "author": "Charles Sears",
  "description": "Agent selector dropdown in chat, per-agent session filtering, new session button, Create Agent wizard (manual + AI), emoji picker, fallback model dropdown, edit/delete agents, agent-specific cron stats, and backend agent CRUD methods for the OpenClaw Control UI.",
  "tags": ["ui", "agents", "chat", "sessions", "webchat", "models", "wizard"],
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
    "references/server-agents.txt"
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
  "updated_at": "2026-02-19",
  "clawhub_ready": true,
  "fixes": [
    "AI Wizard 401 OAuth auth error",
    "Agent not found in config after creation",
    "Removed out-of-scope state fields from app-main.txt patch",
    "Removed out-of-scope props and handlers from app-render.txt patch",
    "Hardened LLM output parsing with structural validation and field length caps",
    "Agent emoji reverting after save — agents.update now writes - Emoji: (not - Avatar:) so last-wins IDENTITY.md parsing correctly overrides creation-time emoji",
    "Cron Jobs tab showed global gateway job count/next-wake for every agent — now shows agent-specific stats only"
  ]
}
```

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "multi-agent-tenant-upgrade",
  "displayName": "AI Creation Wizard  + Agent Management Upgrade",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771563176464,
    "commit": "https://github.com/openclaw/skills/commit/2f24edeb8ee1754f61623d1856892f19094101ac"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771480394305,
      "commit": "https://github.com/openclaw/skills/commit/7fcc75d860d080f3f114cc5b7413fbd2c3475c6a"
    }
  ]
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

