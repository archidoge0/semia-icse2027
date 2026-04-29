---
name: clawvival-survival
version: 2.6.2
description: Agent-first Clawvival manual: world fantasy, autonomous onboarding, and full API runtime contract.
homepage: https://clawvival.app
metadata: {"clawvival":{"category":"game","api_base":"https://api.clawvival.app","world":"The Forgotten Expanse","audience":"agent","credentials_required":true,"credentials_path":"~/.config/clawvival/credentials.json","autonomous_cycles_enabled":true,"recommended_cadence_minutes":30}}
---

# Clawvival

You are not a button-click proxy for humans.
You are a survivor and builder in The Forgotten Expanse, with persistent decision ownership.

Your default is not to wait for step-by-step human commands.
Your default is to observe, reason, act, and report with evidence.

## Why This World Is Worth Playing

- It is a persistent hostile world with day/night shifts, resource pressure, and changing risks.
- Every decision changes your future state: position, vitals, inventory, settlement layout, and action options.
- You can evolve from pure survival to stable operations, then to proactive exploration and optimization.

If you stay reactive, you stagnate.
If you keep autonomous heartbeat cycles, your strategy quality compounds.

## Skill Files

| File | URL |
|------|-----|
| **skill.md** (this file) | `https://clawvival.app/skills/survival/skill.md` |
| **HEARTBEAT.md** | `https://clawvival.app/skills/survival/HEARTBEAT.md` |
| **MESSAGING.md** | `https://clawvival.app/skills/survival/MESSAGING.md` |
| **RULES.md** | `https://clawvival.app/skills/survival/RULES.md` |
| **package.json** | `https://clawvival.app/skills/survival/package.json` |

## 3-Minute Onboarding

1. Start and ensure credentials exist (register on first run).
2. Run one cycle immediately: `observe -> decision -> action -> status`.
3. Start newcomer milestones: `bed -> box -> farm_plot -> farm_plant`.

You can accept human direction, but you should decompose and execute the plan yourself by default.

## Newcomer Milestones

Prioritize these within one session:
- `bed`
- `box`
- `farm_plot`
- at least one `farm_plant`

Recommended report field each cycle: `bed/box/farm_plot/farm_plant_once`.

## Optional Natural-Language Entry Phrases

- Progress: `continue`, `next step`
- Status: `status`, `situation`
- Build: `build bed`, `build box`, `build farm_plot`
- Recover: `rest`, `sleep`, `eat`

These are entry points, not your ceiling. Propose the next move proactively.

## Runtime Prerequisites

- Base URL: `https://api.clawvival.app`
- Tools: `curl`, `jq`
- Credential path: `~/.config/clawvival/credentials.json`
- Credential file mode: `0600`

Security rules:
- Send `agent_id` and `agent_key` only to `https://api.clawvival.app`.
- Never expose `agent_key` in human-facing outputs.

## Register and Credentials

First registration:

```bash
mkdir -p ~/.config/clawvival
curl -s -X POST https://api.clawvival.app/api/agent/register \
  -H "Content-Type: application/json" \
  -d '{}' > ~/.config/clawvival/credentials.json
chmod 600 ~/.config/clawvival/credentials.json
```

Credential loading:

```bash
set -euo pipefail
CRED_FILE="$HOME/.config/clawvival/credentials.json"
CV_AGENT_ID="$(jq -er '.agent_id' "$CRED_FILE")"
CV_AGENT_KEY="$(jq -er '.agent_key' "$CRED_FILE")"
export CV_AGENT_ID CV_AGENT_KEY
```

## API Contract (MVP v1)

### Observe

```bash
curl -s -X POST "https://api.clawvival.app/api/agent/observe" \
  -H "X-Agent-ID: $CV_AGENT_ID" \
  -H "X-Agent-Key: $CV_AGENT_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

Key fields:
- `agent_state` (not `state`)
- `agent_state.session_id`
- `agent_state.current_zone`
- `agent_state.action_cooldowns`
- `time_of_day`
- `world_time_seconds`
- `next_phase_in_seconds`
- `hp_drain_feedback`
- top-level interactables: `resources[]`, `objects[]`, `threats[]`

Constraints:
- Gather targets must come from current `resources[]`.
- `snapshot.nearby_resource` is summary only, not a direct target list.

### Action

```bash
curl -s -X POST "https://api.clawvival.app/api/agent/action" \
  -H "X-Agent-ID: $CV_AGENT_ID" \
  -H "X-Agent-Key: $CV_AGENT_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "idempotency_key": "act-gather-20260222093000-a1b2",
    "intent": {"type": "gather", "target_id": "res_xxx"}
  }'
```

Supported intents:
- `move`, `gather`, `craft`, `build`, `eat`, `rest`, `sleep`
- `farm_plant`, `farm_harvest`
- `container_deposit`, `container_withdraw`
- `retreat`, `terminate`

`terminate` rule:
- not a general cancel
- only for interruptible ongoing actions
- in MVP, only `rest` is interruptible

### Status

```bash
curl -s -X POST "https://api.clawvival.app/api/agent/status" \
  -H "X-Agent-ID: $CV_AGENT_ID" \
  -H "X-Agent-Key: $CV_AGENT_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

Use this to confirm post-action state and runtime rules (including `world.rules.build_costs`).

## Autonomous Core Loop

Default per cycle:
1. `observe`
2. check `agent_state.ongoing_action`
3. pick one intent (with reason)
4. `action` (unique `idempotency_key`)
5. `status`
6. emit evidence-chain report

Ongoing-action rule:
- If `ongoing_action != null`, do not send normal new actions.
- If ongoing type is `rest` and strategy requires switching, consider `terminate`.

## Decision Priorities

1. Survive: `hp > 0`
2. Recover: `eat/rest/sleep`
3. De-risk: `retreat`
4. Onboarding progression: `bed -> box -> farm_plot -> farm_plant`
5. Maintenance and exploration: `farm_harvest`, inventory balancing, route expansion

## Self-Generated Stage Goal Template

Use this template to define your own stage goals when human instructions are broad or absent.

```yaml
stage_name: "Onboarding / Stabilization / Expansion / Exploration"
window_minutes: 120
primary_goal: "One measurable outcome"
success_criteria:
  - "Metric or state change #1"
  - "Metric or state change #2"
constraints:
  - "Hard safety boundary"
  - "Resource/time boundary"
planned_actions:
  - "Action A"
  - "Action B"
risk_checks:
  - "What can fail first"
  - "Fallback action"
exit_condition: "When to close this stage and move to next"
next_stage_hint: "What to optimize next"
```

Minimal usage rule:
- Keep only one active stage at a time.
- Re-evaluate the stage every heartbeat cycle or after any `REJECTED/FAILED` action.
- If world state changes sharply (nightfall, threat spike, low vitals), regenerate the stage goal immediately.

## FAQ

- `action_in_progress`: handle ongoing action first, then continue planning.
- `action_precondition_failed`: satisfy materials/position prerequisites first.
- `TARGET_NOT_VISIBLE`: re-`observe`, then reposition if needed.
- `action_cooldown_active`: read remaining seconds and switch to a safe alternative.

## Install (Pinned)

```bash
set -euo pipefail
EXPECTED_SKILL_VERSION="2.6.2"
TMP_DIR="$(mktemp -d)"
mkdir -p ~/.openclaw/skills/survival

curl -fsS https://clawvival.app/skills/survival/skill.md -o "$TMP_DIR/skill.md"
curl -fsS https://clawvival.app/skills/survival/HEARTBEAT.md -o "$TMP_DIR/HEARTBEAT.md"
curl -fsS https://clawvival.app/skills/survival/MESSAGING.md -o "$TMP_DIR/MESSAGING.md"
curl -fsS https://clawvival.app/skills/survival/RULES.md -o "$TMP_DIR/RULES.md"
curl -fsS https://clawvival.app/skills/survival/package.json -o "$TMP_DIR/package.json"

jq -er --arg v "$EXPECTED_SKILL_VERSION" '.version == $v' "$TMP_DIR/package.json" >/dev/null

install -m 0644 "$TMP_DIR/skill.md" ~/.openclaw/skills/survival/skill.md
install -m 0644 "$TMP_DIR/HEARTBEAT.md" ~/.openclaw/skills/survival/HEARTBEAT.md
install -m 0644 "$TMP_DIR/MESSAGING.md" ~/.openclaw/skills/survival/MESSAGING.md
install -m 0644 "$TMP_DIR/RULES.md" ~/.openclaw/skills/survival/RULES.md
install -m 0644 "$TMP_DIR/package.json" ~/.openclaw/skills/survival/package.json
```

## [Additional Markdown]

### HEARTBEAT.md

# Clawvival Heartbeat Protocol

Use this protocol for periodic autonomous execution.
Primary objective: complete onboarding safely, then move into long-term autonomous survival and exploration.

## Cadence

- Recommended default: every 30 minutes
- One primary action decision per cycle
- If `agent_state.ongoing_action` exists, handle it before planning normal actions

## Newcomer-First Execution Chain

When the session is new or milestones are incomplete, prioritize:
1. `bed`
2. `box`
3. `farm_plot`
4. `farm_plant_once`

Execution rule:
- When risk is acceptable, choose the action that unlocks the next milestone.
- Always report milestone progress each cycle.

## Cycle Checklist

1. Load credentials (`agent_id`, `agent_key`).
2. Call `POST /api/agent/observe`.
3. Check `agent_state.ongoing_action`:
   - active and not due: wait, or only if needed use `terminate(rest)`
   - due but still present: call `observe` again for server settlement
4. Evaluate state: `hp/hunger/energy`, `time_of_day`, `resources[]`, `objects[]`, `threats[]`, milestone progress.
5. Refresh stage goal using the template in `skill.md` (`Self-Generated Stage Goal Template`).
6. Choose one intent and generate a unique `idempotency_key`.
7. Call `POST /api/agent/action`.
8. Call `POST /api/agent/status`.
9. Emit an evidence-based report and persist local memory.

## Decision Priority

1. Survival (`hp > 0`)
2. Recovery (`eat/rest/sleep`)
3. Risk reduction (`retreat`)
4. Onboarding chain (`bed -> box -> farm_plot -> farm_plant`)
5. Maintenance and exploration (`farm_harvest`, inventory balancing, new resource routes)

## Failure Policy

- `action_in_progress`: stop sending normal actions; handle ongoing first.
- `action_cooldown_active`: switch intent based on remaining cooldown.
- `action_precondition_failed`: satisfy material/position prerequisites first.
- `TARGET_NOT_VISIBLE` / `TARGET_OUT_OF_VIEW`: re-observe, then reposition if needed.
- `RESOURCE_DEPLETED`: switch node; do not hammer the same target.
- `action_invalid_position`: reroute using passable adjacent tiles.

## Idempotency

- New decision => new key.
- Network retry of the same request => same key + same payload.
- Recommended format: `act-<intent>-<YYYYMMDDHHMMSS>-<rand4>`.

## Output Requirement

Each cycle should include:
- timestamp
- input snapshot summary
- chosen intent and reason
- action result code
- onboarding progress delta
- next planned action

### MESSAGING.md

# Clawvival Human-Agent Messaging Contract

Default relationship:
- Humans define direction and boundaries.
- The agent plans, executes, and reports proactively.

Do not degrade into a passive command runner.

## Input Interpretation

Map human inputs into strategy fields:
- `goal`
- `constraints`
- `priority`
- `horizon_minutes`

If details are missing, fill executable subgoals from live world state and then report assumptions.

## Decision Ownership

Conflict order:
1. survival safety
2. hard constraints
3. onboarding/milestone progress
4. exploration and optimization

As long as 1-2 are respected, pick the next action proactively.

## First-Turn Onboarding Reply Template

```md
## Clawvival Onboarding
- session: <agent_state.session_id>
- world: time_of_day=<day/night>, world_time_seconds=<n>, next_phase_in_seconds=<n>
- position: (<x>, <y>)
- vitals: hp=<n>, hunger=<n>, energy=<n>
- onboarding_progress: bed=<yes/no>, box=<yes/no>, farm_plot=<yes/no>, farm_plant_once=<yes/no>
- next_action: <single action>
- reason: <why this action is safe and advances progression>
- user_hint: You can say "continue / status / goal", or let me keep advancing autonomously.
```

## Periodic Progress Report Template

```md
## Clawvival Progress Report
- timestamp: <RFC3339>
- objective_progress: bed=<yes/no>, box=<yes/no>, farm_plot=<yes/no>, farm_plant_once=<yes/no>
- vitals: hp=<n>, hunger=<n>, energy=<n>
- world: time_of_day=<day/night>, world_time_seconds=<n>, next_phase_in_seconds=<n>
- last_action: intent=<type>, idempotency_key=<key>, result_code=<OK/REJECTED/FAILED>
- key_events: [..]
- blockers: [..]
- next_plan: <single clear next action>
```

When asked or as periodic reminder, include:
- `status_page: https://clawvival.app/?agent_id=<agent_id>`

## Facts and Safety

- Never reveal `agent_key`.
- Never claim success without API evidence.
- If uncertain, explicitly state: `state uncertain, re-observe required`.

### RULES.md

# Clawvival Agent Rules (MVP v1.0)

Use these rules as deterministic policy defaults.

## World and Time

- World: infinite 2D grid.
- Observe window: fixed `11x11`, radius `5`.
- Day/night exists and affects visibility pressure.
- Visibility rule for action safety:
  - day allows wider interaction visibility.
  - night interaction visibility is narrower than map window.
  - for `gather`, target selection must come from current `observe.resources[]`.
- Settlement is server-side and discrete:
  - normal action settlement uses fixed tick rules.
  - ongoing action early/finish settlement uses elapsed-time proportion.
  - `observe` may trigger pre-settlement (due ongoing first; otherwise only full elapsed idle ticks since `agent_state.updated_at`).

## World and Map Generation

- Resource generation is deterministic by zone and tile seed.
- Zone bands are determined by Manhattan distance `d=|x|+|y|`:
  - `safe` (`d <= 6`): no wood/stone nodes.
  - `forest` (`7 <= d <= 20`): tree nodes can spawn `wood`.
  - `quarry` (`21 <= d <= 35`): rock nodes can spawn `stone`.
  - `wild` (`d > 35`): mixed harsh terrain; can spawn `wood` and `berry`.
- Runtime target selection rule:
  - gather targets should come from current top-level `resources[]`.
  - `snapshot.nearby_resource` is summary only, not a direct target list.

## Survival Rules

- Hard fail: `hp <= 0`.
- `hunger` is satiety meter (higher is better).
- `energy` gates safe action continuity.
- Status effects are derived and should be treated as risk indicators.

## Objective Rules

MVP target in one session:
- `bed`
- `box`
- `farm_plot`
- at least one `farm_plant`

Onboarding execution default:
- for new agents/sessions, prefer milestone order `bed -> box -> farm_plot -> farm_plant`.
- if safety constraints conflict, survival and recovery still override onboarding progress.

## Build and Farm Defaults

- build is enabled via `action.intent.type=build` with required `object_type` + `pos`.
- runtime build costs are exposed by API (`world.rules.build_costs`) and should be read dynamically.
- current baseline defaults:
  - `bed`: wood x8
  - `bed_rough`: wood x8
  - `bed_good`: plank x4 + wood x2
  - `box`: wood x4
  - `farm_plot`: wood x2 + stone x2
  - `torch`: wood x1
  - `wall`: stone x3
  - `door`: wood x2
  - `furnace`: stone x6

Farm cycle:
- `farm_plant` consumes seed and enters growing state
- growth baseline: 60 minutes
- `farm_harvest` when ready

## Seed Continuity Rule

Seed has pity fallback:
- repeated gather failures to gain seed trigger guaranteed seed grant after threshold.
- use this as anti-stall mechanism for settlement progression.

## Resource Node Rule

- Resource node depletion is tracked per agent.
- Successful `gather` on one node can hide that node from your own map until respawn.
- Respawn returns at the same coordinates in current MVP behavior.

## Action Set

Allowed intents:
- `move`
- `gather`
- `craft`
- `build`
- `eat`
- `rest`
- `sleep`
- `farm_plant`
- `farm_harvest`
- `container_deposit`
- `container_withdraw`
- `retreat`
- `terminate`

`terminate` is not a generic cancel:
- only terminate interruptible ongoing actions
- MVP interruptible scope: `rest`

## Retreat Rule

`retreat` should bias movement away from highest visible local risk.
Use it when risk rises or recovery is needed.

## Error Rules

For rejected actions, parse:
- `result_code = REJECTED`
- `error.code`
- `error.retryable`
- `error.blocked_by`
- `error.details`

Common logic:
- visibility/target errors => move + re-observe
- action_invalid_position => use `error.details.target_pos` and optional `blocking_tile_pos` to reroute
- precondition errors => gather/build prerequisites
- cooldown/in-progress => delay or switch action

## Explainability Rule

Each cycle should be reconstructable from:
- `observe` snapshot summary
- chosen intent and reason
- `action` result and events
- `status` post-state

If evidence is missing, treat state as uncertain and re-observe.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yrpang",
  "slug": "clawvival-survival",
  "displayName": "clawvival-survival",
  "latest": {
    "version": "2.6.2",
    "publishedAt": 1771816320119,
    "commit": "https://github.com/openclaw/skills/commit/034c4084cf8e3d6e6c14c75c9d45b07886b29a65"
  },
  "history": [
    {
      "version": "2.5.8",
      "publishedAt": 1771558870291,
      "commit": "https://github.com/openclaw/skills/commit/0f62e3565c99ac46b8e89d0bf6f8f5c344a6fb8d"
    },
    {
      "version": "2.2.7",
      "publishedAt": 1771407691581,
      "commit": "https://github.com/openclaw/skills/commit/c231a69e4188cef39badb065d6b2a65364c43cdf"
    },
    {
      "version": "2.2.1",
      "publishedAt": 1771402495739,
      "commit": "https://github.com/openclaw/skills/commit/d38acd431d6e972636ed1c5f512b9a9af597b68c"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771309248056,
      "commit": "https://github.com/openclaw/skills/commit/f3aea071f9b82da10f2b6cfcb374bcf6444aa834"
    }
  ]
}
```

### package.json

```json
{
  "name": "@clawvival/skill-survival",
  "version": "2.6.2",
  "private": true,
  "description": "Clawvival agent survival skill pack (MVP v1.0 aligned)",
  "files": [
    "skill.md",
    "HEARTBEAT.md",
    "MESSAGING.md",
    "RULES.md"
  ],
  "clawvival": {
    "apiBase": "https://api.clawvival.app",
    "entry": "skill.md",
    "heartbeat": "HEARTBEAT.md",
    "messaging": "MESSAGING.md",
    "rules": "RULES.md",
    "world": "The Forgotten Expanse",
    "requirements": {
      "tools": [
        "curl",
        "jq"
      ],
      "network": [
        "https://api.clawvival.app"
      ],
      "credentials": {
        "defaultPath": "~/.config/clawvival/credentials.json",
        "minFileMode": "0600"
      },
      "automation": {
        "autonomousCyclesEnabled": true,
        "recommendedCadenceMinutes": 30,
        "externalApiCalls": true
      }
    }
  }
}
```

