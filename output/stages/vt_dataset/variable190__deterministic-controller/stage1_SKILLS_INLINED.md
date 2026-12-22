---
name: deterministic-controller
description: Deterministic, evidence-gated controller templates for OpenClaw (HEARTBEAT/ACTIVITIES + sprint template + poll cron payload). Docs-only: installs no services and makes no config changes by itself.
---

# Deterministic Controller for OpenClaw (Docs-only)

## USE WHEN
- You want a **deterministic**, repeatable orchestration loop for OpenClaw (heartbeat + cron poll + subagents).
- You want **evidence-gated** completion (no DONE without artifact paths).
- You want a **lean portfolio queue** (`ACTIVITIES.md`) with external sprint-plan import via `Plan Path`.

## DON'T USE WHEN
- You want a turnkey, self-modifying installer that patches config / creates cron jobs automatically.
- You need complex runtime code; this skill is **templates + docs**.

## Outputs
- Template files under this skill folder:
  - `templates/HEARTBEAT.md`
  - `templates/ACTIVITIES.md`
  - `templates/SPRINT_TEMPLATE.md`
- Copy/paste prompts:
  - `examples/setup_prompt.md`
  - `examples/project_to_sprint_prompt.md`
- Cron payload text:
  - `docs/poll_cron_payload.txt`
- Config guidance:
  - `docs/openclaw_config_snippets.md`

## How to use
Start with the repo README:
- `README.md`

Then copy templates into your workspace and set:
- `<TELEGRAM_GROUP_ID>` in `HEARTBEAT.md`
- heartbeat prompt + cadence in `openclaw.json` (see `docs/openclaw_config_snippets.md`)

This skill intentionally does not execute commands or change config automatically.

## [Additional Markdown]

### README.md

# Deterministic Controller Starter Kit for OpenClaw

This is a doc-first orchestration pattern for OpenClaw:
- deterministic control cycle (heartbeat/poll/worker-event/manual)
- evidence-gated step completion
- project queue + auto-promotion
- optional Telegram control-plane one-liners
- auto-disarm when portfolio is complete

## Contents
- `templates/HEARTBEAT.md` — controller contract (template; optional Telegram logging via `<TELEGRAM_GROUP_ID>`)
- `templates/ACTIVITIES.md` — lean tracker + queue (template)
- `templates/SPRINT_TEMPLATE.md` — sprint plan template
- `docs/poll_cron_payload.txt` — canonical poll cron payload text (systemEvent)
- `docs/openclaw_config_snippets.md` — config snippets (models, Telegram allowlist, cross-context sends)
- `examples/setup_prompt.md` — “do this for me” setup prompt
- `examples/project_to_sprint_prompt.md` — prompt template to turn a loose spec into a sprint plan + queue row

## Quick Start (manual, step-by-step)

### Step 0 — Put this kit in your workspace
Copy the folder `packages/deterministic-controller-starterkit/` into your OpenClaw workspace.

### Step 1 — Install the two runtime files
Copy:
- `templates/HEARTBEAT.md` → `<WORKSPACE>/HEARTBEAT.md`
- `templates/ACTIVITIES.md` → `<WORKSPACE>/ACTIVITIES.md`
- `templates/SPRINT_TEMPLATE.md` → `<WORKSPACE>/SPRINT_TEMPLATE.md`

### Step 2 — Configure control-plane destination
Edit `<WORKSPACE>/HEARTBEAT.md`:
- Replace `<TELEGRAM_GROUP_ID>` with your Telegram group id.

If you do not want Telegram logs, you can instead change the Logging Contract to your preferred channel/tooling.

### Step 3 — Create required folders
Ensure these exist:
- `<WORKSPACE>/projects/`
- `<WORKSPACE>/docs/completed/sprints/`

### Step 4 — Create (or convert) a project sprint plan file
Create a sprint plan file at a stable path, e.g.:
- `projects/my-project/sprint-plan.md`

It must contain:
- project header
- DoD
- deterministic step table with Evidence/Output paths

### Step 5 — Add it to the queue
Edit `<WORKSPACE>/ACTIVITIES.md` → `## Project Queue (portfolio)`:
- add a new row with `Queue State=BACKLOG`
- set `Plan Path` to your sprint plan markdown path

### Step 6 — Create the poll cron job (disabled by default)
Create a cron job:
- name: `subagent-poll-every-3m`
- schedule: every 3 minutes
- sessionTarget: `main`
- payload.kind: `systemEvent`
- payload.text: contents of `docs/poll_cron_payload.txt` (replace `<WORKSPACE>`)

Leave it **disabled** until you explicitly start.

### Step 7 — Arm / Disarm protocol
Arm (start running):
1) Enable the poll cron job.
2) Ensure your heartbeat prompt is configured (this is required):
   - `agents.defaults.heartbeat.prompt` must start with `TRIGGER=HEARTBEAT_TICK` and instruct: `Execute HEARTBEAT.md exactly`.
   - See: `docs/openclaw_config_snippets.md` → "Heartbeat config (IMPORTANT)".
3) Set heartbeat cadence (`agents.defaults.heartbeat.every`) to something like `30m`.
4) Set the next project row to `ACTIVE` and import its plan (or let the controller promote/import when a prior sprint completes).

Disarm (stop running):
- Disable poll cron.
- Set heartbeat cadence `every=""`.

## Recommended: let OpenClaw do the setup
Use `examples/setup_prompt.md` (copy/paste) and fill in:
- `<WORKSPACE>`
- your `<TELEGRAM_GROUP_ID>`

## Turning a loose spec into a queued sprint
Use `examples/project_to_sprint_prompt.md`.

## Instance-specific values you must set
- `<WORKSPACE>` path
- `<TELEGRAM_GROUP_ID>`
- model ids (optional)

## Safety notes
- This kit is intentionally conservative: no external actions without explicit gates.
- Keep `BLOCKED` only for true human-action dependencies (credentials, approvals, purchases).
- Review `SECURITY.md` before arming automation (cron/heartbeat) or enabling Telegram logging.

## License
MIT (see `LICENSE`).

### SECURITY.md

# SECURITY.md — Deterministic Controller (Docs-only)

This skill is **documentation/templates only**. It installs no binaries, runs no services, and does not auto-patch OpenClaw configuration by itself.

## Threat model (what could go wrong)
Because these templates instruct an agent to operate a control loop, they touch powerful primitives:
- **Prompt control / strict instruction framing** (determinism)
- **Filesystem writes** (updating `ACTIVITIES.md`, importing sprint plans, archiving)
- **Optional persistence** (creating/enabling a poll cron job)
- **Optional network egress** (sending control-plane logs to Telegram)

These are legitimate orchestration capabilities, but they also increase attack surface if misconfigured.

## Mitigations / safe defaults
- **No always-on persistence by default:** the poll cron job is documented as **created disabled** and only enabled by the operator.
- **No auto-config changes:** config snippets are suggestions; an operator chooses whether to apply them.
- **Minimal read scope on fast loops:** `POLL_TICK` and `WORKER_EVENT` read only `ACTIVITIES.md`.
- **Token-efficient full refresh:** `HEARTBEAT_TICK` may read additional context files, including memory, but only when you intentionally enable heartbeats.
- **Egress is opt-in:** Telegram logging requires you to set a destination id; do not enable it if you don’t want external logs.

## Operator checklist (before arming automation)
1) **Secret hygiene:** ensure any files read during `HEARTBEAT_TICK` (e.g., `USER.md`, `SOUL.md`, `IDENTITY.md`, `AGENTS.md`, `MEMORY.md`, daily notes) do not contain secrets.
2) **Egress review:** if Telegram logging is enabled, treat it as data leaving the machine; keep logs to minimal control-plane lines.
3) **Dry run first:** run the controller manually (`MANUAL_RECONCILE`) before enabling cron/heartbeat schedules.
4) **Least privilege:** keep OpenClaw allowlists tight (subagents/models/tools) before autonomous execution.

### docs/openclaw_config_snippets.md

# OpenClaw Config Snippets (starter kit)

These are **snippets**, not a full config. Apply them with `gateway config.patch` (or edit your `openclaw.json`).

## 1) Model allowlist for safe overrides
If you want to spawn subagents with specific models, add them to `agents.defaults.models`:

```json
{
  "agents": {
    "defaults": {
      "models": {
        "openai-codex/gpt-5.2": {},
        "openai-codex/gpt-5.3-codex": {}
      }
    }
  }
}
```

## 2) Heartbeat config (IMPORTANT)
The controller relies on an explicit heartbeat prompt that starts with:
- `TRIGGER=HEARTBEAT_TICK`

If you only set `agents.defaults.heartbeat.every` but do not set the prompt, heartbeats will not execute the controller contract.

Minimal snippet:

```json
{
  "agents": {
    "defaults": {
      "heartbeat": {
        "every": "",
        "target": "last",
        "prompt": "TRIGGER=HEARTBEAT_TICK\nExecute HEARTBEAT.md exactly. Do not use context from prior chats."
      }
    }
  }
}
```

Notes:
- Keep `every: ""` (disabled) until you deliberately arm the system.
- `target: "last"` makes the heartbeat run in the last active session.

## 3) Default model split (example)
Main/orchestrator on an agentic model; coding subagents on a code-optimized model:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "openai-codex/gpt-5.2",
        "fallbacks": ["openai-codex/gpt-5.3-codex"]
      },
      "subagents": {
        "maxConcurrent": 2,
        "model": "openai-codex/gpt-5.3-codex"
      },
      "heartbeat": {
        "model": "openai-codex/gpt-5.2",
        "every": ""
      }
    }
  }
}
```

## 4) Cross-context message sends (optional)
If your control-plane destination is Telegram but you’re chatting somewhere else, you may need:

```json
{
  "tools": {
    "message": {
      "allowCrossContextSend": true,
      "crossContext": {
        "allowWithinProvider": true,
        "allowAcrossProviders": true
      }
    }
  }
}
```

## 5) Telegram group allowlist (optional)
If you run with `channels.telegram.groupPolicy="allowlist"`, you must explicitly allow the group.

```json
{
  "channels": {
    "telegram": {
      "groupPolicy": "allowlist",
      "groups": {
        "<TELEGRAM_GROUP_ID>": {
          "enabled": true,
          "requireMention": false,
          "groupPolicy": "open"
        }
      }
    }
  }
}
```

### examples/project_to_sprint_prompt.md

# Prompt Template — Convert a loose project spec into a sprint plan + queue it

Copy/paste this into your OpenClaw main session. Replace the placeholders.

---

TRIGGER=MANUAL_RECONCILE

You will take the loose project spec below and produce a deterministic sprint plan file AND queue it.

Constraints:
- Use `SPRINT_TEMPLATE.md` as the structure.
- Make every step have an objective completion condition and an Evidence/Output path.
- Do not include secrets.
- Keep steps sized to complete in one worker run.

Actions:
1) Create a sprint plan markdown at: `projects/<project-slug>/sprint-plan.md`.
2) Add a new row to `ACTIVITIES.md` → `## Project Queue (portfolio)` with:
   - `Queue State=BACKLOG`
   - `Plan Path=projects/<project-slug>/sprint-plan.md`
3) Do not arm automation.

Loose project spec:
<PASTE YOUR SPEC HERE>

### examples/setup_prompt.md

# Setup Prompt (copy/paste)

Paste this into your OpenClaw main session **after** you copy this starter kit into your workspace.

---

TRIGGER=MANUAL_RECONCILE

Task: Install the deterministic controller starter kit into this workspace.

Requirements:
1) Copy templates:
   - Copy `packages/deterministic-controller-starterkit/templates/HEARTBEAT.md` to `<WORKSPACE>/HEARTBEAT.md`.
   - Copy `packages/deterministic-controller-starterkit/templates/ACTIVITIES.md` to `<WORKSPACE>/ACTIVITIES.md`.
   - Copy `packages/deterministic-controller-starterkit/templates/SPRINT_TEMPLATE.md` to `<WORKSPACE>/SPRINT_TEMPLATE.md`.
2) Edit `<WORKSPACE>/HEARTBEAT.md` and replace `<TELEGRAM_GROUP_ID>` with my actual Telegram group id.
3) Edit `<WORKSPACE>/ACTIVITIES.md` and replace `<Your Project 1>` and its `Plan Path` with a real project row.
4) Create the project plan file at the referenced `Plan Path` (a full sprint plan block).
5) Create required folders:
   - `<WORKSPACE>/projects/`
   - `<WORKSPACE>/docs/completed/sprints/`
6) Create a poll cron job named `subagent-poll-every-3m` using payload text from:
   - `packages/deterministic-controller-starterkit/docs/poll_cron_payload.txt`
   Ensure it runs every 3 minutes, `sessionTarget="main"`, and is initially **disabled**.
7) Confirm the system is disarmed at the end:
   - poll cron disabled
   - heartbeat cadence empty (every="")

Output:
- Print a short checklist of what was changed and the final control-plane destination.

### templates/ACTIVITIES.md

# ACTIVITIES.md — Current Sprint

## PRIME DIRECTIVE
What is being created in this sprint must be a thoroughly detailed instruction set that can be followed with **zero context** every time. No step may rely on prior chat memory, implied intent, or ambiguous wording. Every directive must be executable as written by a cold-start agent.

---

## Project Queue (portfolio)

This section is the **only** authoritative queue for auto-promotion.
The controller MUST NOT scan folders to discover projects.

Queue states (closed enum): `BACKLOG | ACTIVE | COMPLETE | BLOCKED`

Deterministic promotion rule (executed only when current sprint state becomes `COMPLETE`):
1. Find the first row (top-to-bottom) with `Queue State=BACKLOG`.
2. Promote exactly that row to `ACTIVE`.
3. Import its sprint plan into `## Sprint Steps` using `Plan Path` (see `HEARTBEAT.md` “Sprint Plan Import Protocol”).
4. Emit: `PROJECT_PROMOTED from="<previous project>" to="<new project>"`.
5. If no BACKLOG rows exist: emit `HB_PORTFOLIO_COMPLETE message="all projects complete"`.

| Order | Project | Queue State | Plan Path | Notes |
|---:|---|---|---|---|
| 1 | <Your Project 1> | BACKLOG | `projects/<project-1>/sprint-plan.md` | - |

---

## Sprint Steps (manager-led multi-worker execution)

### ACTIVE Sprint
Sprint state: **PAUSED**

No active sprint. Add a BACKLOG project row above with a valid `Plan Path`, then arm automation.

---

## Worker Assignment Table

| Worker Session | Assigned Step # | State | Started | Timeout | Retry Count | Last Seen | Next Action |
|---|---:|---|---|---|---:|---|---|
| (none) | - | STOPPED | - | - | - | - | Portfolio idle (no active sprint). |

---

## BLOCKED

| Item | Blocker | Unblock Condition | Owner |
|------|---------|-------------------|-------|
| None | No active blockers. | N/A | manager |

---

## Rules

1. Exactly **one ACTIVE sprint/project** at a time.
2. Manager may run up to **2 concurrent subagents** for current sprint throughput (must not exceed configured `agents.defaults.subagents.maxConcurrent`).
3. Every dispatched worker task must have an explicit complete condition.
4. On worker completion/failure: immediately assign next concrete READY step.
   - Task-dependent subagent routing (assignment-time):
     - Coding/implementation/execution: spawn subagent with model `openai-codex/gpt-5.3-codex`.
     - Research/requirements/architecture: spawn subagent with model `openai-codex/gpt-5.2`.
   - Worker thinking selection rule (assignment-time):
     - Implementation/coding from a clear spec: subagent `thinking=off|low`.
     - Debugging a failing test/build: subagent `thinking=medium`.
     - High-risk refactor/architecture: subagent `thinking=high` (rare; time-box and revert).
5. Poll workers every 3 minutes and respawn/reassign if stalled.
6. Sprint ends only when the Definition of Done is fully satisfied, or all remaining items are BLOCKED.
7. Stop automation (disable 3-min poll + heartbeat cadence) only after final verification confirms no READY work remains and sprint state is set to COMPLETE/BLOCKED.

### templates/HEARTBEAT.md

# HEARTBEAT.md — Controller Runtime (Deterministic)

## Scope
This file defines the only valid control loop.
Execute exactly as written.
Do not use prior chat context.

## Trigger Set
Valid trigger values:
- `HEARTBEAT_TICK`
- `POLL_TICK`
- `WORKER_EVENT`
- `MANUAL_RECONCILE`

Every trigger MUST run the same function: `controller_tick(trigger)`.

## Trigger Ingress Contract
A control cycle is valid only when one of the explicit trigger sources below is present.

- `HEARTBEAT_TICK`
  - Required ingress text (exact first line): `TRIGGER=HEARTBEAT_TICK`
- `POLL_TICK`
  - Required ingress text (exact first line): `TRIGGER=POLL_TICK`
- `WORKER_EVENT`
  - Required worker lines:
    - `TRIGGER=WORKER_EVENT`
    - `WORKER_STATE=COMPLETED|FAILED|TIMED_OUT`
    - `STEP=<step id or title>`
- `MANUAL_RECONCILE`
  - Required ingress text (exact first line): `TRIGGER=MANUAL_RECONCILE`

If no explicit trigger source is present, do not run `controller_tick`.

## Required Reads by Trigger (token-efficient)
- `HEARTBEAT_TICK` (full context refresh):
  - `AGENTS.md`, `IDENTITY.md`, `USER.md`, `SOUL.md`, `MEMORY.md`, `memory/YYYY-MM-DD.md` (today), `memory/YYYY-MM-DD.md` (yesterday), `ACTIVITIES.md`
- `POLL_TICK`:
  - `ACTIVITIES.md` only
  - Exception (queue promotion only): if and only if the current sprint transitions to `COMPLETE` and a next project is promoted from `BACKLOG`, the controller may also read exactly one additional file: the promoted row’s `Plan Path`, to import the next sprint plan into `ACTIVITIES.md`.
- `WORKER_EVENT`:
  - `ACTIVITIES.md` only
- `MANUAL_RECONCILE`:
  - default: `ACTIVITIES.md` only
  - full refresh only if operator explicitly requests it (then read the same set as `HEARTBEAT_TICK`).

## State Model
Step: `TODO | DOING | DONE | BLOCKED`
Sprint: `ACTIVE | BLOCKED | COMPLETE | PAUSED`
Queue: `BACKLOG | ACTIVE | COMPLETE | BLOCKED`

## Invariants
- No step may be `DONE` without evidence.
- Sprint cannot be `COMPLETE` if any step is `TODO` or `DOING`.
- If READY exists and capacity exists, dispatch must occur in the same control cycle.

## Logging Contract
All control-plane logs must be sent to a single destination.

**Destination (configure):**
- Telegram group id: `<TELEGRAM_GROUP_ID>`

Executable rule:
When this spec says "Emit <LINE>", do BOTH:
1) Print `<LINE>` in output.
2) Send via `message(action=send, channel="telegram", target="<TELEGRAM_GROUP_ID>", message="<LINE>")`.

Lifecycle logs:
- `HB_START trigger=<...>`
- `HB_COMPLETE trigger=<...> state=<WORKING|BLOCKED|COMPLETE> doing=<n> todo=<n> blocked=<n>`

Project logs:
- `PROJECT_TASK_STARTED task="..."`
- `PROJECT_TASK_COMPLETE task="..."`
- `PROJECT_TASK_FAILED task="..." reason="..." retry="n/max"`
- `PROJECT_TASK_BLOCKED task="..." reason="..."`

Portfolio logs:
- `PROJECT_PROMOTED from="<A>" to="<B>"`
- `HB_PORTFOLIO_COMPLETE message="all projects complete"`

## Sprint Plan Import Protocol (external plan files)
- Purpose: keep `ACTIVITIES.md` small even with many queued projects.
- Each queue row MUST include a `Plan Path`.
- On promotion (`BACKLOG -> ACTIVE`):
  1) Read the promoted row’s `Plan Path`.
  2) Replace the entire `## Sprint Steps (manager-led multi-worker execution)` section in `ACTIVITIES.md` with the sprint block from that file.
  3) Ensure the imported sprint block declares `Sprint state: **ACTIVE**`.
  4) Dispatch Step 1 per same-cycle rules.
- The controller MUST NOT read any other backlog plan files besides the one being promoted.

## Canonical Control Function (high-level)
1) Emit `HB_START trigger=<trigger>`.
2) Read required files.
3) Abort safely if `ACTIVITIES.md` unreadable.
4) Acquire lock; snapshot previous state.
5) Reconcile worker outcomes into step states.
6) Enforce same-cycle dispatch.
7) If sprint becomes COMPLETE: archive/flush, then promote+import next plan if any.
8) Persist `ACTIVITIES.md`.
9) Emit `HB_COMPLETE ...`.

### templates/SPRINT_TEMPLATE.md

### Sprint Plan Template (single project)

**Project:** `<PROJECT NAME> (vX.Y)`  
**Sprint state:** `PAUSED`  
**Spec authority:**  
- `<path/to/spec.md>` (canonical)  
- `<path/to/contracts-or-schema.md>` (optional)

**Goal (one sentence):**  
- `<What “done” means in plain English>`

**Non-goals:**  
- `<Explicitly excluded work #1>`  
- `<Explicitly excluded work #2>`

**Assumptions / Constraints:**  
- `<e.g., research-only / no external actions / requires no credentials / time horizon>`  
- `<e.g., platform/OS constraints>`

#### Definition of Done (project-level; evidence-gated)
- [ ] `<DoD item>` — Evidence: `<path/to/artifact>`  
- [ ] `<DoD item>` — Evidence: `<path/to/artifact>`  
- [ ] `<DoD item>` — Evidence: `<path/to/artifact>`

---

#### Step table (deterministic execution queue)

| # | Step (action + completion condition) | Status | Evidence/Output |
|---|---|---|---|
| 1 | Create/update `<spec path>` with required sections: `<Section A, B, C…>`. Completion: file exists and contains all sections. | TODO | `<path/to/spec.md>` |
| 2 | Create repository skeleton under `<project dir>`: `<list of dirs/files>`. Completion: all paths exist. | TODO | `<project dir>/` |
| 3 | Define data contracts / schemas for `<objects>` (format: JSON Schema/YAML). Completion: schema files exist and validate (if applicable). | TODO | `<project dir>/docs/contracts/*.json` |
| 4 | Implement `<component A>` (scope: `<tight scope>`). Completion: command `<exact command>` produces `<artifact>`. | TODO | `<project dir>/runs/<run_id>/artifact_A.json` |
| 5 | Implement `<component B>` (scope: `<tight scope>`). Completion: command `<exact command>` produces `<artifact>`. | TODO | `<project dir>/runs/<run_id>/artifact_B.json` |
| 6 | Integration run: execute end-to-end command sequence. Completion: run folder contains `<list of required artifacts>` with non-empty outputs. | TODO | `<project dir>/runs/<run_id>/*` |
| 7 | Generate final deliverable/report. Completion: output file exists and matches required template sections. | TODO | `<project dir>/reports/<id>.md` |
| 8 | Write closure note (what was built, how to run it, known limitations, next backlog). Completion: file exists. | TODO | `<project dir>/docs/closure.md` |

---

#### BLOCKED (only if human action is required)

| Item | Blocker | Unblock Condition | Owner |
|------|---------|-------------------|-------|
| None | No active blockers. | N/A | manager |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "variable190",
  "slug": "deterministic-controller",
  "displayName": "deterministic-controller",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771436314691,
    "commit": "https://github.com/openclaw/skills/commit/2d8ca84ed90d6bddf055ea56f05505fd44f3296b"
  },
  "history": []
}
```

### docs/poll_cron_payload.txt

```text
# Poll cron payload (systemEvent)

Use this as the cron job payload text for a 3-minute poll loop.

Replace:
- <WORKSPACE> with your OpenClaw workspace path.

---

TRIGGER=POLL_TICK
Read <WORKSPACE>/HEARTBEAT.md and <WORKSPACE>/ACTIVITIES.md only. Execute exactly one POLL_TICK control cycle. If ACTIVITIES.md is unreadable or unparseable, emit "HB_RUNTIME_ERROR reason=activities_unreadable action=abort_tick", then emit "HB_COMPLETE trigger=POLL_TICK state=BLOCKED doing=0 todo=0 blocked=0", then stop. Otherwise reconcile worker events, enforce same-cycle dispatch (if READY exists and capacity exists, dispatch at least one READY step now and emit PROJECT_TASK_STARTED), enforce completion transitions (DOING with completion condition met and non-empty evidence must transition to DONE and emit PROJECT_TASK_COMPLETE), enforce non-exhausted failure transitions (DOING failed/timed out with retries remaining must stay DOING and emit PROJECT_TASK_FAILED), enforce retry exhaustion transitions (DOING failed/timed out with exhausted retries must transition to BLOCKED with concrete unblock condition and emit PROJECT_TASK_BLOCKED), persist updates to ACTIVITIES.md, and emit exactly one HB_COMPLETE line for this POLL_TICK.
```

