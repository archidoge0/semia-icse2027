---
name: skillcraft
description: Design and build OpenClaw skills. Use when asked to "make/build/craft a skill", extract ad-hoc functionality into a skill, or package scripts/instructions for reuse. Covers OpenClaw-specific integration (tool calling, memory, message routing, cron, canvas, nodes) and ClawHub publishing.
metadata: {"openclaw":{"emoji":"🧶"}}
---
# Skillcraft — OpenClaw Skill Designer

An opinionated guide for creating OpenClaw skills. Focuses on **OpenClaw-specific integration** — message routing, cron scheduling, memory persistence, channel formatting, frontmatter gating — not generic programming advice.

**Docs:** <https://docs.openclaw.ai/tools/skills> · <https://docs.openclaw.ai/tools/creating-skills>

## Model Notes

This skill is written for frontier-class models (Opus, Sonnet). If you're running a cheaper model and find a stage underspecified, expand it yourself — the design sequence is a scaffold, not a script. Cheaper models should:

- Read the pattern files in `{baseDir}/patterns/` more carefully before architecting
- Spend more time on Stage 2 (capability discovery) — enumerate OpenClaw features explicitly
- Be more methodical in Stage 4 (spec) — write out the full structure before implementing
- Consult <https://docs.openclaw.ai> when unsure about any OpenClaw feature

---

## The Design Sequence

### Stage 0: Inventory (Extraction Only)

Skip if building from scratch. Use when packaging existing functionality (scripts, TOOLS.md sections, conversation patterns, repeated instructions) into a skill.

Gather what exists, where it lives, what works, what's fragile. Then proceed to Stage 1.

### Stage 1: Problem Understanding

Work through with the user:

1. **What does this skill do?** (one sentence)
2. **When should it load?** Example phrases, mid-task triggers, scheduled triggers
3. **What does success look like?** Concrete outcomes per example

### Stage 2: Capability Discovery

#### Generalisability

Ask early: **Is this for your setup, or should it work on any OpenClaw instance?**

| Choice | Implications |
|--------|-------------|
| **Universal** | Generic paths, no local assumptions, ClawHub-ready |
| **Particular** | Can reference local skills, tools, workspace config |

#### Skill Synergy (Particular Only)

Scan `<available_skills>` from the system prompt for complementary capabilities. Read promising skills to understand composition opportunities.

#### OpenClaw Features

Review the docs with the skill's needs in mind. Think compositionally — OpenClaw's primitives combine in powerful ways. Key docs to check:

| Need | Doc |
|------|-----|
| Messages | `/concepts/messages` |
| Cron/scheduling | `/automation/cron-jobs` |
| Subagents | `/tools/subagents` |
| Browser | `/tools/browser` |
| Canvas UI | `/tools/` (canvas) |
| Node devices | `/nodes/` |
| Slash commands | `/tools/slash-commands` |

See `{baseDir}/patterns/composable-examples.md` for inspiration on combining these.

### Stage 3: Architecture

Based on Stages 1–2, identify which patterns apply:

| If the skill... | Pattern |
|-----------------|---------|
| Wraps a CLI tool | `{baseDir}/patterns/cli-wrapper.md` |
| Wraps a web API | `{baseDir}/patterns/api-wrapper.md` |
| Monitors and notifies | `{baseDir}/patterns/monitor.md` |

Load all that apply and synthesise. Most skills combine patterns.

**Script vs. instructions split:** Scripts handle deterministic mechanics (API calls, data gathering, file processing). SKILL.md instructions handle judgment (interpreting results, choosing approaches, composing output). The boundary is: could a less intelligent system do this reliably? If yes → script.

### Stage 4: Design Specification

Present proposed architecture for user review:

1. **Skill structure** — files and directories
2. **SKILL.md outline** — sections and key content
3. **Components** — scripts, modules, wrappers
4. **State** — stateless, session-stateful, or persistent (and where it lives)
5. **OpenClaw integration** — which features, how they interact
6. **Secrets** — env vars, keychain, config file (document in setup section, never hardcode)

**State locations:**
- `<workspace>/memory/` — user-facing context
- `{baseDir}/state.json` — skill-internal state (travels with skill)
- `<workspace>/state/<skill>.json` — skill state in common workspace area

If extracting: include migration notes (what moves, what workspace files need updating).

**Validate:** Does it handle all Stage 1 examples? Any contradictions? Edge cases?

Iterate until the user is satisfied. This is where design problems surface cheaply.

### Stage 5: Implementation

**Default: same-session.** Work through the spec with user review at each step. Reserve subagent handoff for complex script subcomponents only — SKILL.md and integration logic stay in the main session.

1. Create skill directory + SKILL.md skeleton (frontmatter + sections)
2. Scripts (if any) — get them working and tested
3. SKILL.md body — complete instructions
4. Test against Stage 1 examples

If extracting: update workspace files, clean up old locations, verify standalone operation.

---

## Crafting the Frontmatter

The frontmatter determines discoverability and gating. Format follows the [AgentSkills](https://agentskills.io) spec with OpenClaw extensions.

```yaml
---
name: my-skill
description: [description optimised for discovery — see below]
homepage: https://github.com/user/repo  # optional
metadata: {"openclaw":{"emoji":"🔧","requires":{"bins":["tool"],"env":["API_KEY"]},"primaryEnv":"API_KEY","install":[...]}}
---
```

**Critical:** `metadata` must be a **single-line** JSON object (parser limitation).

### Description — Write for Discovery

The description determines whether the skill gets loaded. Include:
- **Core capability** — what it does
- **Trigger keywords** — terms users would say
- **Contexts** — situations where it applies

Test: would the agent select this skill for each of your Stage 1 example phrases?

### Frontmatter Keys

| Key | Purpose |
|-----|---------|
| `name` | Skill identifier (required) |
| `description` | Discovery text (required) |
| `homepage` | URL for docs/repo |
| `user-invocable` | `true`/`false` — expose as slash command (default: true) |
| `disable-model-invocation` | `true`/`false` — exclude from model prompt (default: false) |
| `command-dispatch` | `tool` — bypass model, dispatch directly to a tool |
| `command-tool` | Tool name for direct dispatch |
| `command-arg-mode` | `raw` — forward raw args to tool |

### Metadata Gating

OpenClaw filters skills at load time using `metadata.openclaw`:

| Field | Effect |
|-------|--------|
| `always: true` | Skip all gates, always load |
| `emoji` | Display in macOS Skills UI |
| `os` | Platform filter (`darwin`, `linux`, `win32`) |
| `requires.bins` | All must exist on PATH |
| `requires.anyBins` | At least one must exist |
| `requires.env` | Env var must exist or be in config |
| `requires.config` | Config paths must be truthy |
| `primaryEnv` | Maps to `skills.entries.<name>.apiKey` |
| `install` | Installer specs for auto-setup (brew/node/go/uv/download) |

**Sandbox note:** `requires.bins` checks the **host** at load time. If sandboxed, the binary must also exist inside the container.

### Token Budget

Each eligible skill adds ~97 chars + name + description + location path to the system prompt. Keep descriptions informative but not bloated — every character costs tokens on every turn.

### Install Specs

```json
"install": [
  {"id": "brew", "kind": "brew", "formula": "tap/tool", "bins": ["tool"], "label": "Install via brew"},
  {"id": "npm", "kind": "node", "package": "tool", "bins": ["tool"]},
  {"id": "uv", "kind": "uv", "package": "tool", "bins": ["tool"]},
  {"id": "go", "kind": "go", "package": "github.com/user/tool@latest", "bins": ["tool"]},
  {"id": "dl", "kind": "download", "url": "https://...", "archive": "tar.gz"}
]
```

## Path Conventions

| Token | Meaning |
|-------|---------|
| `{baseDir}` | This skill's directory (OpenClaw resolves at runtime) |
| `<workspace>/` | Agent's workspace root |

- Use `{baseDir}` for skill-internal references (scripts, state, patterns)
- Use `<workspace>/` for workspace files (TOOLS.md, memory/, etc.)
- Never hardcode absolute paths — workspaces are portable
- For subagent scenarios, include path context in the task description (sandbox mounts differ)

## References

- Pattern files: `{baseDir}/patterns/` (cli-wrapper, api-wrapper, monitor, composable-examples)
- OpenClaw docs: <https://docs.openclaw.ai/tools/skills>
- ClawHub: <https://clawhub.com>

## [Additional Markdown]

### patterns/api-wrapper.md

# Web API Wrapper Pattern

Wrap a web API for use through OpenClaw.

## Execution Methods

| Method | When |
|--------|------|
| `web_fetch` | Simple GET, public endpoints, no auth |
| `exec` + `curl` | Custom headers, POST/PUT/DELETE, auth |
| Script | Repeated calls, response parsing, caching |

## OpenClaw-Specific Concerns

### Polling via Cron
For periodic API checks, use `cron` tool. Document: what endpoint, what constitutes "new" (vs stored state), notification format.

### State & Caching
Store in `{baseDir}/state.json`:
- Incremental polling (last-seen ID/timestamp)
- Response cache with expiry
- Rate limit tracking

### Heavy Processing
Use `sessions_spawn` for large responses or analysis. Include API key env var name in the task context.

### Secrets
**Always environment variables.** Document the requirement in SKILL.md setup section. Never hardcode. Common patterns: env vars (most portable), macOS Keychain, `~/.config/`, 1Password CLI.

## Checklist

- [ ] Execution method chosen (web_fetch / curl / script)
- [ ] Cron polling documented (if periodic)
- [ ] State/cache uses `{baseDir}/` or `<workspace>/`
- [ ] Heavy operations spawn subagents
- [ ] Secrets via environment, documented in setup
- [ ] Output formatting considers channel constraints

### patterns/cli-wrapper.md

# CLI Wrapper Pattern

Wrap a CLI tool for use through OpenClaw.

## OpenClaw-Specific Concerns

### Channel-Aware Output
Output goes to surfaces with different capabilities. Some channels lack markdown tables, long output may need summarising, rich formatting varies. Check `/providers/` docs for the target channel.

### Execution
Use `exec` tool. Always set timeouts (hung CLIs block the agent). For long-running commands, use background mode + `process` tool to poll.

### Scheduled Execution
Use OpenClaw's `cron` tool for periodic runs. Document the cron prompt text and expected behaviour in SKILL.md.

### Heavy Work
Use `sessions_spawn` for output-heavy or long-running operations. Include path context if the subagent needs workspace files (sandbox mounts differ).

### Results Delivery
Use `message` tool to push results to specific channels when completing background work.

### User Preferences
Store user-specific defaults in `<workspace>/TOOLS.md` under a section for the tool.

## State

CLI wrappers are usually stateless. Exceptions:
- **Auth tokens** that expire → `{baseDir}/state.json`
- **Incremental sync** → track last-sync timestamp
- **Rate limits** → remember reset time

## Checklist

- [ ] Timeouts set for all exec calls
- [ ] Output formatting considers channel constraints
- [ ] Cron integration documented (if periodic)
- [ ] Heavy operations spawn subagents
- [ ] User preferences location documented
- [ ] State paths use `{baseDir}/` or `<workspace>/`, never `~/`
- [ ] Subagent path context documented if applicable

### patterns/composable-examples.md

# Composable Pattern Examples

Illustrations of how OpenClaw primitives combine. Use these as inspiration, not templates.

## 1. Visual Monitoring Pipeline
**nodes** `camera_snap` → **image** analysis → state comparison → **message** alert + **canvas** dashboard · **cron** schedules checks

## 2. Parallel Research Aggregator
Parse query into facets → **sessions_spawn** parallel subagents (each using **web_search** / **web_fetch** / **browser**) → parent monitors via **sessions_list** → aggregate → **canvas** presentation

## 3. Location-Aware Context Switcher
**nodes** `location_get` → compare to known locations → trigger context-appropriate behaviours (email summary, calendar brief, automation) · **cron** polls, **memory** tracks history

## 4. Cross-Channel Thread Tracker
**memory_search** finds prior discussions across channels → bridge context ("continuing from your Telegram chat...") → **sessions_send** notifies related sessions

## 5. Scheduled Report Generator
**cron** triggers → **exec** local commands + **browser** authenticated dashboards + **web_fetch** APIs → synthesise → **canvas** render + **message** distribute

## 6. Interactive Approval Workflow
User request → pre-checks → **message** with inline buttons (✅/❌/⏸️) → on defer: **cron** reminder · on approve: execute + log to **memory**

## 7. Adaptive Learning Loop
Perform analysis → present with feedback mechanism → corrections stored in **memory** → adapt prompting from error history → **cron** reviews patterns, proposes skill updates

### patterns/monitor.md

# Monitor Pattern

Watch for conditions and notify.

## Trigger: Cron vs Heartbeat

| Use Cron | Use Heartbeat |
|----------|---------------|
| Precise timing matters | Approximate frequency OK |
| Resource-intensive checks | Quick, lightweight checks |
| Dedicated scheduling | Piggyback on existing heartbeat |
| Needs to wake system | Only when session active |

### Cron
Use `cron` tool. See docs: `/automation/cron-jobs`.

### Heartbeat
Add check instructions to `<workspace>/HEARTBEAT.md` with a time threshold.

## State

Store in `{baseDir}/state.json`:
```json
{
  "lastCheck": "2025-01-20T10:00:00Z",
  "lastValue": 42,
  "lastNotified": "2025-01-20T09:00:00Z"
}
```

## De-duplication

Avoid notification spam:
- **Time-based:** Max once per N hours for same condition
- **Threshold-crossing:** Only on crossing, not while above/below

## Notification

Use `message` tool. Format:
```
🚨 **[Monitor Name]**
Condition: [what happened]
Current: [value]  
Previous: [value]
```

## Checklist

- [ ] Trigger chosen: cron or heartbeat
- [ ] State in `{baseDir}/state.json`
- [ ] De-duplication to prevent spam
- [ ] Notification via `message` with channel
- [ ] Manual check command documented


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jmz1",
  "slug": "skillcraft",
  "displayName": "Skillcraft",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770720461463,
    "commit": "https://github.com/openclaw/skills/commit/0abbe9274d460c063a76e1c3ad781ad1b8944fd7"
  },
  "history": [
    {
      "version": "0.9.1",
      "publishedAt": 1769321134990,
      "commit": "https://github.com/clawdbot/skills/commit/2a1690776fe146f1a78230834f29ba379bffa887"
    },
    {
      "version": "0.9.0",
      "publishedAt": 1769161034953,
      "commit": "https://github.com/clawdbot/skills/commit/79fcb55a6ec6eda4c99eb248c6a617c5ac0c3e2d"
    }
  ]
}
```

