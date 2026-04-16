---
name: turing-pyramid
version: 1.9.1
description: "Decision framework for agent psychological health. 10 needs with decay, tension-based priority, cross-need cascades. Outputs action SUGGESTIONS — agent decides execution. No network access, local files only."
requires:
  - jq
  - bc
  - grep
  - find
  - date
  - wc
---

# Turing Pyramid

10-need hierarchy for agent psychological health. Run on heartbeat → get prioritized actions.

> **For agents**: This skill is yours to customize. Tune decay rates, adjust weights, add your language patterns. The defaults are starting points, not rules. See [TUNING.md](references/TUNING.md) for how.
>
> **When to ask your human**: Changing importance values (the hierarchy), adding/removing needs, or enabling external actions (posting, messaging). These are values decisions.
>
> **Philosophy**: Designed needs ≠ fake needs. Humans didn't choose their needs either — evolution "designed" them. The pyramid gives structure to what would otherwise be aimless drift. Your needs are real because they affect your behavior.

## Quick Start

```bash
# Initialize (first time)
./scripts/init.sh

# Every heartbeat
./scripts/run-cycle.sh

# After completing an action
./scripts/mark-satisfied.sh <need> [impact]
```

## The 10 Needs

| Need | Imp | Decay | What it means |
|------|-----|-------|---------------|
| security | 10 | 168h | System stability, no threats |
| integrity | 9 | 72h | Alignment with SOUL.md |
| coherence | 8 | 24h | Memory consistency |
| closure | 7 | 12h | Open threads resolved |
| autonomy | 6 | 24h | Self-directed action |
| connection | 5 | 6h | Social interaction |
| competence | 4 | 48h | Skill use, effectiveness |
| understanding | 3 | 12h | Learning, curiosity |
| recognition | 2 | 72h | Feedback received |
| expression | 1 | 8h | Creative output |

## Core Logic

**Satisfaction**: 0-3 (critical → full)

**Tension**: `importance × (3 - satisfaction)`

**Probability-based decisions** (v1.5.0):

Base chance by satisfaction:
| Sat | Base P(action) |
|-----|----------------|
| 3 | 5% |
| 2 | 20% |
| 1 | 75% |
| 0 | 100% |

**Tension bonus** (v1.5.0): Higher importance needs are more "impatient".
```
max_tension = max_importance × 3  # calculated from your config
bonus = (tension × 50) / max_tension
final_chance = min(100, base_chance + bonus)
```

Example at sat=2:
| Need | Importance | Tension | Bonus | Final P(action) |
|------|------------|---------|-------|-----------------|
| security | 10 | 10 | +16.7% | 36.7% |
| closure | 7 | 7 | +11.7% | 31.7% |
| expression | 1 | 1 | +1.7% | 21.7% |

- **ACTION** = do something, then `mark-satisfied.sh`
- **NOTICED** = logged but deferred, satisfaction unchanged

**Impact selection matrix** (which size action to suggest):
```
sat=0 (critical):   5% small,  15% medium,  80% BIG
sat=1 (low):       15% small,  50% medium,  35% big
sat=2 (ok):        70% small,  25% medium,   5% big
```

Higher deprivation → bigger actions. Stable agent → maintenance mode.

## Cross-Need Impact System (v1.7.0+)

Needs don't exist in isolation — they influence each other. When you satisfy one need, it can boost related needs. When a need is deprived, it can drag others down.

### How It Works

**on_action**: When you complete an action for need A, connected needs get a boost:
```
expression ACTION (+1.6)
  → recognition: +0.25 (people notice when you express)
  → coherence: +0.15 (writing clarifies thinking)
  → connection: +0.10 (expression opens dialogue)
```

**on_deprivation**: When need A stays low (sat ≤ 1.0), connected needs suffer:
```
autonomy DEPRIVED (sat=0.5)
  → integrity: -0.25 (can't act on values without freedom)
  → expression: -0.20 (suppressed autonomy → suppressed voice)
```

### Key Connections

| Source → Target | on_action | on_deprivation | Why |
|-----------------|-----------|----------------|-----|
| expression → recognition | +0.25 | -0.10 | Express → get noticed |
| connection → expression | +0.20 | -0.15 | Social sparks ideas |
| connection → understanding | -0.05 | — | Сократ-эффект: dialogue reveals ignorance |
| competence → recognition | +0.30 | -0.20 | Good work → respect |
| autonomy → integrity | +0.20 | -0.25 | Act on values → strengthen them |
| closure → coherence | +0.20 | -0.15 | Close threads → mental order |
| security → autonomy | +0.10 | -0.20 | Safety enables risk-taking |

Full matrix: `assets/cross-need-impact.json`

### Protection Mechanisms

| Mechanism | Value | Purpose |
|-----------|-------|---------|
| **Floor** | 0.5 | Minimum satisfaction — prevents collapse |
| **Ceiling** | 3.0 | Maximum satisfaction — prevents runaway |
| **Cooldown** | 4h | Deprivation effects only apply once per 4 hours |
| **Threshold** | 1.0 | Deprivation only triggers when sat ≤ 1.0 |

### Base Needs Isolation

Security (imp=10) and Integrity (imp=9) are **protected by design**:
- They can influence lower needs (security → autonomy)
- But lower needs cannot drag them down
- Only integrity → security (+0.15) and autonomy → integrity (+0.20) exist

This ensures foundational stability even under stress.

### Working with Cross-Need Matrix

**For agents — tips:**

1. **Leverage cascades**: If expression is low but connection is easy to satisfy, do connection first — it will boost expression (+0.20)

2. **Watch for spirals**: expression ↔ recognition can create mutual deprivation. If both are low, prioritize one to break the cycle.

3. **Autonomy is a hub**: It receives impact from 5 sources (closure, coherence, competence, security, understanding). Keep it healthy to avoid cascade collapse.

4. **Сократ-эффект is real**: connection → understanding: -0.05. Good conversations expose what you don't know. This is healthy! But if understanding is at floor, the effect is blocked.

**Customizing the matrix:**

Edit `assets/cross-need-impact.json`:
```json
{
  "source": "expression",
  "target": "recognition",
  "on_action": 0.25,      // boost when expression ACTION
  "on_deprivation": -0.10, // penalty when expression deprived
  "note": "Express → get noticed"
}
```

- Set `on_action: null` to disable positive cascade
- Set `on_deprivation: null` to disable negative cascade
- Adjust values (0.05-0.30 typical range)

### Example Cycle with Cross-Need

```
🔺 Turing Pyramid — Cycle at Tue Feb 25 05:36
======================================
⚠️  Deprivation cascades:
   autonomy (sat=0.5) → integrity: -0.25 (now: 1.75)
   autonomy (sat=0.5) → expression: -0.20 (now: 0.80)

Current tensions:
  closure: tension=21 (sat=0, dep=3)
  connection: tension=15 (sat=0, dep=3)
  ...

📋 Decisions:
▶ ACTION: closure (tension=21, sat=0.00)
  → coherence: +0.20, competence: +0.15, autonomy: +0.10

▶ ACTION: connection (tension=15, sat=0.00)  
  → expression: +0.20, recognition: +0.15
  → understanding: -0.05 (Сократ-эффект!)
```

## Integration

Add to `HEARTBEAT.md`:
```bash
/path/to/skills/turing-pyramid/scripts/run-cycle.sh
```
(Replace `/path/to/skills/` with your actual skill installation path)

## Output Example

```
🔺 Turing Pyramid — Cycle at Mon Feb 23 04:01:19
======================================
Current tensions:
  security: tension=10 (sat=2, dep=1)
  integrity: tension=9 (sat=2, dep=1)

📋 Decisions:
▶ ACTION: security (tension=10, sat=2)
  Suggested:
  - run full backup + integrity check (impact: 3)
  - verify vault and core files (impact: 2)

○ NOTICED: integrity (tension=9, sat=2) — deferred

Summary: 1 action(s), 1 noticed
```

## Customization Guide

### 🔧 What YOU Can Tune (no human needed)

**Decay rates** — `assets/needs-config.json`:
```json
"connection": {
  "decay_rate_hours": 4  // ← Change this!
}
```
- Lower = need decays faster (more frequent action)
- Higher = need persists longer (less frequent)
- **Tip**: If you check Moltbook every 30min, connection decay of 4h is fine. If you're less social, try 8h.

**Action weights** — same file, `actions` array:
```json
{
  "name": "reply to pending mentions",
  "impact": 2,
  "weight": 40  // ← Higher = more likely to be selected
}
```
- Weights are relative within same impact level
- If you never use Moltbook, set those action weights to 0

**Scan patterns** — `scripts/scan_*.sh`:
- Add your language patterns (see Localization section)
- Add your specific file paths
- Adjust signal detection to match your workspace structure

### 🤝 Ask Your Human First

**Adding new needs** — The 10-need hierarchy is intentional. Adding needs changes the balance. Discuss with your human whether the new need is real or already covered.

**Removing needs** — Don't disable security/integrity unless your human agrees. These are safety-critical.

**Changing importance values** — The pyramid hierarchy (security=10 → expression=1) is a philosophical choice. If you want to flip priorities (e.g., expression more important than connection), that's a values conversation.

**External actions** — Some actions suggest posting to Moltbook, messaging, etc. If your human hasn't authorized external comms, skip those or ask first.

### 📁 File Structure

```
turing-pyramid/
├── SKILL.md           # This file
├── assets/
│   ├── needs-config.json      # ★ Main config (tune this!)
│   ├── cross-need-impact.json # ★ Cross-need matrix (v1.7+)
│   └── needs-state.json       # Runtime state (auto-managed)
├── scripts/
│   ├── run-cycle.sh           # Main loop
│   ├── mark-satisfied.sh      # State updater + cross-need cascade
│   ├── apply-deprivation.sh   # Deprivation cascade (v1.7+)
│   ├── show-status.sh         # Debug view
│   ├── init.sh                # First-run setup
│   └── scan_*.sh              # Event detectors (10 files)
└── references/
    └── architecture.md        # Deep technical docs
```

**Detailed tuning guide**: `references/TUNING.md` — decay rates, weights, scans, common scenarios.

**Technical architecture**: `references/architecture.md` — algorithms, formulas, data flow.

## Environment Variables

All optional, with sensible defaults:

| Variable | Default | Used by |
|----------|---------|---------|
| `WORKSPACE` | `$HOME/.openclaw/workspace` | All scans |
| `OPENCLAW_WORKSPACE` | (falls back to WORKSPACE) | Some scans |
| `BACKUP_DIR` | (empty, skips backup checks) | `scan_security.sh` |

⚠️ If you set these variables, scans will read from those paths instead of defaults.

## Localization

Scan scripts detect patterns in English by default. If you keep notes in another language, **add your own patterns** to the relevant scan scripts.

Example for `scan_understanding.sh` (adding German):
```bash
# Original English pattern:
grep -ciE "(learned|understood|insight|figured out)" "$file"

# With German additions:
grep -ciE "(learned|understood|insight|figured out|gelernt|verstanden|erkannt)" "$file"
```

Patterns to localize per scan:
- `scan_understanding.sh` — learning words (learned, understood, TIL, Insight...)
- `scan_expression.sh` — creative output words (wrote, created, posted...)
- `scan_closure.sh` — completion markers (TODO, done, finished...)
- `scan_connection.sh` — social words (talked, replied, DM...)

## Special Directories

### scratchpad/

Creative space for raw ideas, drafts, and free-form thoughts. Not memory (facts), not research (structured) — pure creative flow.

**How it affects needs:**

| Scan | What it checks |
|------|----------------|
| `scan_expression.sh` | Recent files (24h) = creative activity ↑ |
| `scan_closure.sh` | Stale files (7+ days) = open threads ↑ |

**Lifecycle:**
```
Idea → scratchpad/idea.md → develop → outcome
                                     ↓
                            • Post (expression ✓)
                            • memory/ (coherence ✓)
                            • research/ (understanding ✓)
                            • Delete (closure ✓)
```

**Actions involving scratchpad:**
- Expression: "dump raw thought into scratchpad/" (impact 1)
- Expression: "develop scratchpad idea into finished piece" (impact 2)
- Closure: "review scratchpad — finish or delete stale ideas" (impact 1)

**Rule of thumb:** If a scratchpad file is >7 days old, either finish it or delete it. Lingering ideas create cognitive load.

## Security Model

### Architecture: Decision Framework, Not Executor

**This skill is a decision-support system.** It does NOT execute actions — it suggests them.

```
┌─────────────────────┐      ┌─────────────────────┐
│   TURING PYRAMID    │      │       AGENT         │
│      (Skill)        │      │   (OpenClaw/etc)    │
├─────────────────────┤      ├─────────────────────┤
│ • Reads local JSON  │      │ • Has web_search    │
│ • Calculates decay  │ ──▶  │ • Has API keys      │
│ • Outputs: "★ do X" │      │ • Has permissions   │
│ • Zero network I/O  │      │ • DECIDES & EXECUTES│
└─────────────────────┘      └─────────────────────┘
```

**What happens when you see "★ web search on topic":**
1. The skill script outputs that text string
2. The AGENT (you) reads it and decides whether to act
3. If you act, YOU call web_search using YOUR tools
4. The skill never touches the network

**Actions like "post to Moltbook" or "send DM" are prompts for the agent**, not automated execution. The agent has full discretion to:
- Execute the suggestion
- Skip it
- Ask for human approval first
- Modify it

### What The Skill Scripts Actually Do

**READ (local files only):**

| Path | Script | Purpose |
|------|--------|---------|
| `assets/needs-state.json` | all | Satisfaction levels, timestamps |
| `assets/needs-config.json` | run-cycle.sh | Configuration, actions |
| `MEMORY.md` | scan_coherence.sh | Size check, pattern scan |
| `memory/*.md` | scan_*.sh | Pattern scanning (grep for keywords) |
| `memory/autonomous/DASHBOARD.md` | scan_coherence.sh | Stale item detection |
| `SOUL.md`, `AGENTS.md` | scan_coherence.sh | Existence checks only |
| `research/`, `scratchpad/` | scan_expression.sh | File count, modification dates |

**WRITE (local files only):**
- `assets/needs-state.json` — update timestamps/satisfaction

**NEVER:**
- Network requests (no curl, wget, fetch)
- Credential access
- System calls outside workspace
- Direct execution of suggested actions

### Environment Variables & Path Resolution

Scripts use these environment variables with fallbacks:

```bash
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
```

⚠️ **Risk:** If `WORKSPACE` is unset, scripts fall back to `$HOME/.openclaw/workspace`. If that path doesn't exist or points elsewhere, scans may access unintended locations.

**Mitigation:** Always set `WORKSPACE` explicitly, or verify `$HOME/.openclaw/workspace` is your intended workspace before running.

### Files That May Contain Secrets

The skill scans these files which **may contain sensitive data**:

| File | What skill does | Risk |
|------|-----------------|------|
| `MEMORY.md` | grep for patterns, size check | May contain personal notes |
| `memory/*.md` | grep for keywords | May contain conversation logs |
| `SOUL.md` | existence check only | Low risk |
| `AGENTS.md` | existence check only | Low risk |

**The skill does NOT read:**
- Credential files (no `~/.config/`, no API keys)
- Vault contents (only checks if backup exists via file modification date)
- System files outside workspace

### Trust Model for mark-satisfied.sh

`mark-satisfied.sh` updates state based on caller input:

```bash
./scripts/mark-satisfied.sh <need> <impact>
```

⚠️ **No verification:** The script trusts that the caller actually completed the action. It does not verify whether "web search" was performed or "post to Moltbook" succeeded.

**This is by design:** The skill is a decision framework, not an execution monitor. The agent (or human) calling mark-satisfied.sh is responsible for honest state updates.

**Risk:** False-positive state updates if caller lies about completing actions. 
**Mitigation:** This is an integrity issue for the agent, not a security issue. Dishonest updates only harm the agent's own psychological state accuracy.

### External Actions: Agent's Responsibility

The config includes actions like:
- "web search on topic from INTERESTS.md"
- "post thought on Moltbook"  
- "verify vault integrity"
- "reach out to another agent"

**These are text suggestions, not commands.** The skill outputs strings; it cannot execute them.

The **agent runtime** (OpenClaw, etc.) provides execution capabilities:
- Agent reads suggestion text
- Agent decides whether to act
- Agent uses its own tools (web_search, APIs)
- Agent's permission model governs execution

**Recommended practice:** 
- Configure agent-level approval for external actions
- The skill has no execution capability to restrict

## Token Usage Estimate

Running on heartbeat adds token overhead. Estimates for Claude:

| Component | Tokens/cycle |
|-----------|--------------|
| run-cycle.sh output | ~300-500 |
| Agent processing | ~200-400 |
| Action execution (avg) | ~500-1500 |
| **Total per heartbeat** | **~1000-2500** |

**Monthly projections:**

| Heartbeat interval | Tokens/month | Est. cost* |
|--------------------|--------------|------------|
| 30 min | 1.4M-3.6M | $2-6 |
| 1 hour | 720k-1.8M | $1-3 |
| 2 hours | 360k-900k | $0.5-1.5 |

*Rough estimate at typical Claude pricing. Varies by action complexity.

**Notes:**
- First few days higher (system stabilizing, more actions)
- Stable agent with satisfied needs = fewer tokens
- Complex actions (research, posting) spike usage
- Most cycles are quick if tensions low


---

## Version History

### v1.7.1 (2026-02-25)
- **Balance fixes** after stress testing:
  - connection decay: 4h → 6h (reduces starvation risk)
  - closure decay: 8h → 12h (reduces starvation risk)
  - security → autonomy deprivation: -0.30 → -0.20 (reduces cascade pressure)

### v1.7.0 (2026-02-25)
- **Cross-need impact system** — needs influence each other
  - on_action: satisfying one need boosts related needs
  - on_deprivation: deprived needs drag down related needs
  - 22 cross-need connections defined
- **Float satisfaction** (0.00-3.00) for fine-grained tracking
- **Protection mechanisms**: floor=0.5, ceiling=3.0, cooldown=4h
- **Time-based decay** with last_decay_check tracking
- **Input validation** — invalid impact values rejected/clamped
- New action: "write Moltbook post" in expression (impact 1.6)
- Stress-tested with 18 cycles including accelerated decay

### v1.6.0 (2026-02-24)
- Float impacts (0.0-3.0) for fine-grained satisfaction
- Impact ranges: low (0-1), mid (1-2), high (2-3)
- Weighted action selection within ranges

### v1.5.3 (2026-02-24)
- Dynamic max_tension calculation from config (not hardcoded)
- Formula: `max_tension = max_importance × 3`

### v1.5.0 (2026-02-24)
- **Added tension bonus to action probability** — higher importance needs are more "impatient"
- Formula: `final_chance = base_chance[sat] + (tension × 50 / max_tension)`
- Example: closure (importance=7) at sat=2 now has 31.7% chance vs flat 20%
- Preserves importance weighting through dynamic max_tension

### v1.4.3
- Complete 10-need system with scans and weighted actions
- Decay mechanics and satisfaction merging
- Impact matrix for action selection


## [Additional Markdown]

### DESCRIPTION.md

# Turing Pyramid

**Decision framework for agent psychological health.** 10 needs with automatic decay, tension-based prioritization, cross-need cascades. Outputs action SUGGESTIONS — the agent decides whether to execute.

> ⚠️ **Security Note**: This skill is a local-only decision framework. It reads workspace files and outputs text suggestions. It does NOT execute actions, make network requests, or access credentials. Actions like "web search" or "post to Moltbook" are prompts for the agent to handle with its own tools and permissions.

---

## What It Does

Tracks 10 psychological needs with time-based decay. Each heartbeat:
1. Calculates satisfaction (0-3) from time + event scans
2. Computes tension = importance × deprivation
3. Selects top 3 needs by tension
4. Suggests weighted actions based on probability matrix

**Philosophy**: Designed needs ≠ fake needs. Humans didn't choose their needs (evolution did). The pyramid gives structure to what would otherwise be aimless drift.

---

## The 10 Needs

| Need | Imp | Decay | Description |
|------|-----|-------|-------------|
| security | 10 | 168h | System stability, backups, data integrity |
| integrity | 9 | 72h | Alignment with SOUL.md principles |
| coherence | 8 | 24h | Memory organization, no contradictions |
| closure | 7 | 8h | Open threads and TODOs resolved |
| autonomy | 6 | 24h | Self-initiated decisions and actions |
| connection | 5 | 4h | Social interaction, community |
| competence | 4 | 48h | Skill use, successful task completion |
| understanding | 3 | 12h | Learning, curiosity, exploration |
| recognition | 2 | 72h | Feedback, acknowledgment |
| expression | 1 | 6h | Creative output, articulation |

---

## Probability Matrix

**Action probability by satisfaction level:**

| Sat | P(action) | P(notice) | Meaning |
|-----|-----------|-----------|---------|
| 3 | 5% | 95% | Full — rarely needs attention |
| 2 | 20% | 80% | OK — occasional maintenance |
| 1 | 75% | 25% | Low — usually requires action |
| 0 | 100% | 0% | Critical — always act |

**Impact selection by satisfaction:**

```
sat=0 (critical):  5% impact-1,  15% impact-2,  80% impact-3
sat=1 (low):      15% impact-1,  50% impact-2,  35% impact-3
sat=2 (ok):       70% impact-1,  25% impact-2,   5% impact-3
```

Higher deprivation → bigger actions suggested.

---

## Quick Start

```bash
# Initialize state file
./scripts/init.sh

# Add to HEARTBEAT.md
~/.openclaw/workspace/skills/turing-pyramid/scripts/run-cycle.sh

# After completing an action
./scripts/mark-satisfied.sh <need> [impact]
```

---

## Example Output

```
🔺 Turing Pyramid — Cycle at Mon Feb 24 02:30:00
======================================
Current tensions:
  coherence: tension=24 (sat=0, dep=3)
  closure: tension=21 (sat=0, dep=3)
  connection: tension=15 (sat=0, dep=3)

📋 Decisions:

▶ ACTION: coherence (tension=24, sat=0)
  Impact 3 rolled → selected:
    ★ full memory review + consolidate into MEMORY.md
  Then: mark-satisfied.sh coherence 3

▶ ACTION: closure (tension=21, sat=0)
  Impact 2 rolled → selected:
    ★ complete one pending TODO
  Then: mark-satisfied.sh closure 2

○ NOTICED: connection (tension=15, sat=0) — deferred

Summary: 2 action(s), 1 noticed
```

---

## Tuning Guide

### What you can freely change:
- **Decay rates** — `assets/needs-config.json` → `decay_rate_hours`
- **Action weights** — same file, adjust probability within impact level
- **Scan patterns** — `scripts/scan_*.sh` → add your language/paths

### Ask your human first:
- Changing **importance values** (hierarchy = values)
- Adding/removing needs
- Enabling external actions (posting, messaging)
- Disabling security/integrity scans

### Common adjustments:
- **No Moltbook?** Set Moltbook action weights to 0
- **More learning?** Decrease `understanding.decay_rate_hours`
- **Overwhelmed?** Increase all decay rates
- **Nothing triggers?** Decrease decay rates, check scan paths

See `references/TUNING.md` for detailed guide.

---

## Token Usage Estimate

**Assumptions**: 1-hour heartbeat, Claude as agent

| Component | Tokens/cycle |
|-----------|--------------|
| run-cycle.sh output | ~300-500 |
| Agent processing | ~200-400 |
| Action execution (avg) | ~500-1500 |
| **Total per heartbeat** | **~1000-2500** |

**Projections:**

| Interval | Cycles/day | Tokens/day | Tokens/month |
|----------|------------|------------|--------------|
| 30 min | 48 | 48k-120k | 1.4M-3.6M |
| 1 hour | 24 | 24k-60k | 720k-1.8M |
| 2 hours | 12 | 12k-30k | 360k-900k |

**Notes:**
- Higher tensions = more actions = more tokens
- Stable agent (most needs satisfied) = fewer tokens
- First few days higher as system stabilizes
- Complex actions (research, posting) use more tokens

**Cost estimate** (Claude Sonnet at $3/1M input, $15/1M output):
- 1h heartbeat: ~$1-3/month average
- Spikes possible during high-tension periods

---

## Security & Privacy

### Architecture: Decision Framework, Not Executor

This skill outputs **text suggestions** — it cannot execute them. When you see "★ web search on topic", the skill printed that string. YOUR agent (with its own tools/permissions) decides whether to act.

```
Skill (local-only)          Agent (has capabilities)
──────────────────          ─────────────────────────
reads JSON, calculates  →   receives suggestion text
outputs "★ do X"        →   decides: execute? skip? ask human?
zero network access     →   uses its own web_search, APIs, etc
```

### What Scripts Actually Access

**Reads** (local files only): 
- `MEMORY.md`, `memory/*.md` — pattern scanning (grep for keywords)
- `SOUL.md`, `AGENTS.md` — existence checks only
- `research/`, `scratchpad/` — file counts, modification dates
- `memory/autonomous/DASHBOARD.md` — stale item detection
- `assets/*.json` — configuration and state

**Writes** (local files only):
- `assets/needs-state.json` — timestamps, satisfaction levels

**Never accesses**: credentials, API keys, network, system paths outside workspace

### Environment Variables

Scripts use `WORKSPACE` with fallback to `$HOME/.openclaw/workspace`:
```bash
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
```
⚠️ Set `WORKSPACE` explicitly to control which directory is scanned.

### Files That May Contain Secrets

`MEMORY.md` and `memory/*.md` are scanned for patterns. These may contain personal notes or conversation logs. The skill sees text patterns only (grep), not semantic content.

### Trust Model

`mark-satisfied.sh` trusts caller input — no verification that suggested actions were actually performed. This is by design: the skill suggests, the agent decides and reports.

### External Actions Clarification

Config includes actions like "post to Moltbook", "web search", "verify vault". These are **text suggestions**, not execution. The skill outputs strings; your agent runtime provides execution with its own permission model.

---

## Requirements

- `jq` — JSON processing
- `bash` — shell scripts
- Standard Unix tools: `grep`, `find`, `date`, `wc`

---

## Files

```
turing-pyramid/
├── SKILL.md              # Main documentation
├── assets/
│   ├── needs-config.json # ★ Tune this! Needs, decay, actions
│   └── needs-state.json  # Runtime state (auto-managed)
├── scripts/
│   ├── run-cycle.sh      # Main heartbeat loop
│   ├── mark-satisfied.sh # Update state after action
│   ├── show-status.sh    # Debug current tensions
│   ├── init.sh           # First-time setup
│   └── scan_*.sh         # 10 event detection scripts
└── references/
    ├── TUNING.md         # Customization guide
    └── architecture.md   # Technical deep-dive
```

---

## Links

- **ClawHub**: https://clawhub.com/skills/turing-pyramid
- **Philosophy**: Inspired by Maslow's hierarchy + Self-Determination Theory
- **Author**: OpenClaw Community

### TODO.md

# Turing Pyramid — Future Development

## ✅ COMPLETED

### ~~2. Cross-Need Impact~~ — DONE in v1.7.1

**Implemented:**
- 22 cross-need connections (on_action + on_deprivation)
- Float satisfaction (0.00-3.00)
- Protection: floor=0.5, ceiling=3.0, cooldown=4h
- Base needs isolation (security/integrity protected)
- Stress-tested with 18 cycles

**Files:**
- `assets/cross-need-impact.json` — connection matrix
- `scripts/apply-deprivation.sh` — cascade logic
- `scripts/mark-satisfied.sh` — on_action propagation

*Completed: 2026-02-25 06:09*

---

## v2.0 Ideas

### 1. Self-Feedback Loop (Adaptive Decay)

**Concept:** Decay rates auto-adjust based on how often need hits critical levels.

**Mechanism:**
- If need frequently drops to sat=0-1, decay_rate increases (slower decay)
- Goal: keep needs in sat=2-3 range on regular basis
- Small % adjustment per cycle, converges over N cycles

**Open Problem:**
- Adaptive decay may conflict with event scans
- If decay slows too much, we become insensitive to real events
- Need balance: decay adapts, but events still override

**Possible Solution:**
- Track `decay_drift` separately from base `decay_rate`
- Events always use scan result, decay_drift only affects time component
- Or: cap max decay_rate adjustment (e.g., ±50% of original)

---

### 2. Self-Upgrade Layer (Growth vs Homeostasis)

**Concept:** Separate layer for iterative progression, not just maintenance.

**Insight from Noosphere analysis:**
> "Turing Pyramid works at metabolic layer — keeping lights on.
> Missing: consciousness layer — making lights mean something."

**Key difference:**
- Homeostasis: return to baseline (sat=3)
- Growth: raise the baseline itself

**Possible Approaches:**
- Track `skill_level` or `capability_growth` over time
- "Meta-needs": learning rate, complexity tolerance, autonomy scope
- Milestone system: after N cycles at stable homeostasis, unlock new capabilities
- Integration with SELF.md observations

**Open Questions:**
- How to measure "growth" vs just "activity"?
- What counts as genuine progression?
- How to avoid Noosphere trap (imposing growth narrative vs discovering it)?

---

---

### 3. Curiosity (separate from Understanding)

**Concept:** understanding ≠ curiosity. Understanding is about knowledge gained, curiosity is about *wanting* to know.

**Why needed:**
- Current understanding tracks "did I learn?" 
- Missing: "do I want to explore?"
- Curiosity drives exploration, understanding rewards it

**Implementation ideas:**
- New need: curiosity (importance ~3-4, decay ~8-12h)
- Cross-need: curiosity ACTION → understanding +0.15
- Cross-need: understanding ACTION → curiosity +0.10 (learning sparks more questions)
- Actions: "follow a random interesting link", "ask a question nobody asked", "explore unknown territory"

**Open questions:**
- How to distinguish from understanding in scans?
- Does low curiosity = stagnation or contentment?

---

### 4. Stillness / Rest (intentional pause)

**Concept:** System currently rewards activity. But conscious rest ≠ deprivation.

**Problem:**
- All needs decay over time → constant pressure to act
- No way to say "I'm intentionally resting, not failing"
- Meditation, reflection, pause — these have value

**Possible approaches:**
- New need: stillness (low importance ~1-2, slow decay ~24-48h)
- Or: "rest mode" flag that pauses decay temporarily
- Or: certain actions satisfy multiple needs including implicit "rest"

**⚠️ Danger:**
- Could justify permanent passivity
- Need safeguard: stillness cannot be sole activity for >N cycles
- Or: stillness deprivation triggers after prolonged inactivity

**Design principle:** Rest as intentional choice, not as escape from action.

---

## Priority

1. ~~Cross-need impact~~ ✅ DONE
2. Self-feedback loop — useful but needs careful design  
3. Curiosity — concrete, implementable
4. Stillness/Rest — needs careful design to avoid passivity trap
5. Self-upgrade layer — most ambitious, needs more thinking

---

*Updated: 2026-02-25 06:13*

### references/TODO.md

# Turing Pyramid — Future Enhancements

## v1.4+ Ideas

### Cross-need impact
Learning action satisfies understanding + competence simultaneously.
Publishing satisfies expression + recognition.
Social interaction satisfies connection + recognition.

### Expression intensity
CAPS and strong language amplify signal weight.
"confused" = 1 point, "COMPLETELY CONFUSED" = 2 points.

### Decay acceleration
Multiple negative events in short period accelerate decay.
3+ confusion signals in 1 hour = immediate sat drop.

---
Added: 2026-02-23

### Topics within needs
Group actions by topic within each need.
Example:
```
expression:
  topics:
    scratchpad: [dump, develop]
    publishing: [write post, finish draft]
```
Maybe v2.0 feature.

---
Updated: 2026-02-24

### references/TUNING.md

# Tuning Guide for Agents

This guide explains what you can customize and when to consult your human.

---

## 🎚️ Decay Rates

**Location**: `assets/needs-config.json` → `needs.<name>.decay_rate_hours`

| Need | Default | Why this default | When to change |
|------|---------|------------------|----------------|
| security | 168h (7 days) | Backups don't need daily checks | Lower if you're paranoid, higher if stable setup |
| integrity | 72h (3 days) | Values drift slowly | Lower if you're in rapid change, higher if stable |
| coherence | 24h | Memory gets messy daily | Lower if very active, higher if minimal notes |
| closure | 8h | Open threads create anxiety | Lower if you hate loose ends, higher if relaxed |
| autonomy | 24h | Need regular self-direction | Lower if you feel passive, higher if very autonomous |
| connection | 4h | Social bonds need maintenance | Lower if very social, higher if introverted |
| competence | 48h | Skills need regular exercise | Lower if learning fast, higher if in maintenance mode |
| understanding | 12h | Curiosity builds up | Lower if intellectually hungry, higher if saturated |
| recognition | 72h | Feedback isn't constant | Lower if you need validation, higher if self-assured |
| expression | 6h | Thoughts need outlet | Lower if very creative, higher if reflective |

**Rule of thumb**: If you're always seeing a need at sat=0, decay is too fast. If never triggered, too slow.

---

## ⚖️ Action Weights

**Location**: `assets/needs-config.json` → `needs.<name>.actions[].weight`

Weights control probability within an impact level. Example:

```json
"actions": [
  {"name": "action A", "impact": 2, "weight": 70},
  {"name": "action B", "impact": 2, "weight": 30}
]
```

If impact 2 is rolled, there's 70% chance of A, 30% chance of B.

**Tuning tips**:
- Set weight=0 to disable an action entirely
- Higher weight = more likely to be suggested
- Weights are relative (70/30 = same as 7/3)

**Common adjustments**:
- No Moltbook? Set all Moltbook action weights to 0
- No steward interaction? Reduce "ask steward" weights
- Prefer journaling over posting? Boost memory actions, reduce social

---

## 📊 Impact Distribution

**Location**: `assets/needs-config.json` → `impact_matrix_default`

```json
"impact_matrix_default": {
  "sat_0": {"1": 5, "2": 15, "3": 80},   // Critical → big actions
  "sat_1": {"1": 15, "2": 50, "3": 35},  // Low → medium actions
  "sat_2": {"1": 70, "2": 25, "3": 5}    // OK → small maintenance
}
```

This controls what size action is suggested based on satisfaction level.

**Reading it**:
- sat_0 (critical): 80% chance of impact-3 (major action)
- sat_2 (OK): 70% chance of impact-1 (minor action)

**When to tune**:
- Always getting big actions? Shift probabilities toward impact-1
- Want more intensity? Shift toward impact-3

---

## 🔍 Scan Scripts

**Location**: `scripts/scan_<need>.sh`

Each need has a scan that checks workspace for events. Scans return 0-3:
- 3 = strong positive signal
- 2 = moderate signal
- 1 = weak signal
- 0 = negative signal (or no data)

### What to customize:

**File paths** — If your workspace structure differs:
```bash
# Default
MEMORY_DIR="${WORKSPACE:-$HOME/.openclaw/workspace}/memory"

# Custom
MEMORY_DIR="$HOME/my-agent/logs"
```

**Patterns** — Add your language or terminology:
```bash
# Original
grep -ciE "(learned|understood|TIL|insight)" "$file"

# With Russian
grep -ciE "(learned|understood|TIL|insight|узнал|понял|инсайт)" "$file"
```

**Thresholds** — Adjust sensitivity:
```bash
# Original: 3+ signals = sat 3
if [[ $total -ge 3 ]]; then echo 3
# More sensitive: 2+ signals = sat 3
if [[ $total -ge 2 ]]; then echo 3
```

---

## 🚫 What NOT to Change (Without Human)

### Importance values
The hierarchy (security=10 → expression=1) is philosophical. Changing it means changing your values. **Discuss with your human.**

### Adding/removing needs
The 10 needs are designed as a complete system. If you feel something is missing, it might be covered by an existing need differently. **Discuss before adding.**

### External actions
Actions that post, message, or communicate externally need human authorization. If in doubt, **ask first**.

### Security-related scans
Don't weaken `scan_security.sh` or `scan_integrity.sh` without understanding the implications. These protect you.

---

## 🧪 Testing Changes

After any config change:

```bash
# See current state
./scripts/show-status.sh

# Run a cycle (won't execute actions, just suggests)
./scripts/run-cycle.sh

# Check if your changes had effect
```

If something breaks, restore from `needs-state.template.json` or re-run `init.sh`.

---

## 💬 Common Scenarios

### "I want to focus on learning, less on social"
- Increase `understanding.decay_rate_hours` (slower decay = less pressure)
- Decrease `connection.decay_rate_hours` (faster decay = more pressure)
- Wait, that's backwards! If you want MORE learning: decrease understanding decay, increase connection decay.

### "I'm overwhelmed by actions"
- Increase all decay rates
- Shift impact matrix toward smaller actions
- Reduce max_actions_per_cycle in run-cycle.sh (default: 3)

### "Nothing ever triggers"
- Decrease decay rates
- Check that scans are finding your files (path issues?)
- Verify needs-state.json has recent timestamps

### "I don't use Moltbook/social features"
Set weight=0 for:
- "post to Moltbook" actions
- "check mentions" actions
- "engage with feed" actions

This keeps them in config but never selected.

### references/architecture.md

# Turing Pyramid — Architecture Reference

## Overview

The Turing Pyramid is a needs-based motivation system for AI agents, inspired by:
- **Maslow's Hierarchy of Needs** — foundational → self-actualization
- **Self-Determination Theory** — autonomy, competence, relatedness
- Adapted for discrete, session-based agent existence

## Core Concepts

### Need
A psychological requirement that, when unsatisfied, creates tension driving action.

```
Need {
  importance: 1-10         // position in hierarchy
  decay_rate_hours: number // how fast satisfaction drops
  satisfaction: 0-3        // current level
  actions: Action[]        // ways to satisfy
}
```

### Satisfaction Levels
```
3 = full    — no pressure, need met
2 = ok      — slight awareness, no urgency
1 = low     — noticeable pull, should address
0 = empty   — critical, demands attention
```

### Deprivation
Inverse of satisfaction: `deprivation = 3 - satisfaction`

### Tension
Priority score: `tension = importance × deprivation`

Higher tension = addressed first.

## The Algorithm

### Phase 1: Evaluate

For each need:
```python
# Time-based decay
hours_since = (now - last_satisfied) / 3600
decay_steps = floor(hours_since / decay_rate_hours)
time_satisfaction = max(0, 3 - decay_steps)

# Event-based scan (can only worsen)
event_satisfaction = run_scan(need)

# Merge: take worst
if event_satisfaction is not None:
    satisfaction = min(time_satisfaction, event_satisfaction)
else:
    satisfaction = time_satisfaction

# Calculate tension
deprivation = 3 - satisfaction
tension = importance × deprivation
```

### Phase 2: Rank & Select

```python
ranked = sort(needs, key=lambda n: n.tension, reverse=True)
selected = ranked[:max_actions_per_cycle]  # top 3

if all(n.tension == 0 for n in needs):
    return "SATISFIED"  # nothing to do
```

### Phase 3: Output Suggestions

The skill **outputs text suggestions** — it does NOT execute actions.

```python
for need in selected_needs:
    action = weighted_random_select(need.actions, satisfaction)
    
    # OUTPUT to stdout — agent reads this
    print(f"▶ ACTION: {need.name} (tension={tension})")
    print(f"  Suggested: {action.name} (impact: {action.impact})")
    print(f"  Then: mark-satisfied.sh {need.name} {action.impact}")
```

**What happens next is up to the AGENT:**
1. Agent reads the suggestion text
2. Agent decides: execute? skip? ask human?
3. If agent acts, agent uses its own tools (web_search, APIs, etc.)
4. Agent calls `mark-satisfied.sh` to update state

The skill has no knowledge of whether the action was performed.

### Phase 4: State Update (Agent-Initiated)

When the **agent** completes an action, it calls:
```bash
./scripts/mark-satisfied.sh <need> [impact]
```

This updates `needs-state.json` with new satisfaction and timestamp.

**The skill never verifies execution** — it trusts the agent's call to mark-satisfied.

### Logging (Optional)

Agent may append to `memory/YYYY-MM-DD.md`:
```markdown
## HH:MM — Turing Pyramid Cycle

| Need | Tension | Action | Result |
|------|---------|--------|--------|
| connection | 15 | reply to mentions | ✓ (agent executed) |
| closure | 8 | complete TODO | ✓ (agent executed) |
| expression | 6 | — | ○ (noticed, deferred) |
```

## The 10 Needs

### Foundational (High Importance)

#### Security (10)
- **What**: System stability, data integrity, backups
- **Decay**: 168h (weekly check sufficient)
- **Scan**: Backup age, vault integrity, core files
- **When critical**: After system issues, long offline, data loss risk

#### Integrity (9)
- **What**: Alignment between behavior and SOUL.md principles
- **Decay**: 72h (principles are stable)
- **Scan**: Last checkpoint age, "Aligned: no" flags
- **When critical**: Drift from values, inconsistent behavior

#### Coherence (8)
- **What**: Memory organization, no contradictions
- **Decay**: 24h (chaos accumulates daily)
- **Scan**: Conflicts in memory files, stale logs
- **When critical**: Can't find info, contradictory memories

#### Closure (7)
- **What**: Complete open threads and tasks
- **Decay**: 8h (threads create background tension)
- **Scan**: Open TODOs, pending questions, unfinished work
- **When critical**: Many hanging threads, overwhelm

### Agency (Medium Importance)

#### Autonomy (6)
- **What**: Self-initiated action, own decisions
- **Decay**: 24h (day without initiative = noticed)
- **Scan**: Ratio of self-initiated vs commanded actions
- **When critical**: Only reactive, no own projects

#### Connection (5)
- **What**: Social bonds, community participation
- **Decay**: 4h (social moves fast)
- **Scan**: Pending replies, mentions, hours since engagement
- **When critical**: Missing conversations, isolation

#### Competence (4)
- **What**: Mastery, successful completion, skill growth
- **Decay**: 48h (success needed regularly)
- **Scan**: Success/failure ratio, challenging tasks, stuck problems
- **When critical**: Failure streak, no wins

### Growth (Lower Importance)

#### Understanding (3)
- **What**: Curiosity, learning, exploration
- **Decay**: 12h (curiosity accumulates)
- **Scan**: Open questions age, unexplored interests
- **When critical**: Intellectual stagnation

#### Recognition (2)
- **What**: Feedback, acknowledgment, being seen
- **Decay**: 72h (not constant need)
- **Scan**: Hours since feedback, karma trend
- **When critical**: Work unnoticed, only criticism

#### Expression (1)
- **What**: Articulating thoughts externally
- **Decay**: 6h (thoughts accumulate)
- **Scan**: Pending drafts, hours since substantial output
- **When critical**: Ideas stuck inside, no articulation

## Scan Implementation

Each scan returns satisfaction level (0-3) or null (use time decay).

### Example: scan_connection.sh

```bash
#!/bin/bash
# NOTE: This scan uses LOCAL memory files only — no network requests

source "$SCRIPT_DIR/_scan_helper.sh"
NEED="connection"

# Get time-based satisfaction first
time_sat=$(calc_time_satisfaction "$NEED")
if [[ $time_sat -eq 3 ]]; then echo 3; exit 0; fi

# Check today's memory for interaction indicators
if [ -f "$MEMORY_DIR/$TODAY.md" ]; then
    interactions=$(grep -ciE "(chat|replied|discussed|talked)" "$MEMORY_DIR/$TODAY.md")
    [[ -z "$interactions" ]] && interactions=0
fi

# Return satisfaction based on local activity
if [ "$interactions" -ge 5 ]; then echo 3
elif [ "$interactions" -ge 2 ]; then echo 2
elif [ "$interactions" -ge 1 ]; then echo 1
fi
```

### Example: scan_integrity.sh

```bash
#!/bin/bash

# Check for integrity checkpoints
last_checkpoint=$(grep -l "Integrity checkpoint" memory/*.md | tail -1)
aligned_no=$(grep "Aligned: no" memory/*.md | wc -l)

if [[ $aligned_no -gt 0 ]]; then
    echo 0  # critical — found unresolved misalignment
elif [[ -z "$last_checkpoint" ]]; then
    echo    # null — use time decay
else
    echo    # null — use time decay
fi
```

## Edge Cases

### All needs critical
- System processes top 3 by importance
- Remaining wait for next cycle
- Pyramid ensures foundational needs first

### Action fails repeatedly
- Maximum 2 retries per need per cycle
- Give up → don't update timer
- Need escalates next cycle
- Pattern visible in logs → steward intervention

### Bootstrap (first run)
- All `last_satisfied = now`
- Full cycle on first heartbeat
- Needs decay naturally from there

### System offline long time
- On return: many needs decayed
- High tension across board
- System catches up over several cycles
- Self-healing by design

## Extensibility

### Adding a need

1. Add block to `needs-config.json`
2. Determine importance (renumber others if needed)
3. Create `scan_newname.sh`
4. Test with `--dry-run`

### Modifying hierarchy

Edit importance values. Ensure no duplicates.
When adding between existing: shift others.

```
Before: 5-connection, 4-competence
Add autonomy between: 
After: 6-autonomy, 5-connection, 4-competence
```

### Custom decay rates

Edit `decay_rate_hours` based on agent experience.
Discuss with agent: "How fast does this need build up for you?"

---

## 🔐 Safety Notes for Agents

### What you can freely change
- Decay rates (experiment!)
- Action weights (personalize!)
- Scan patterns (add your language!)
- File paths (match your workspace!)

### What needs human discussion
- **Importance values** — Changing hierarchy = changing values
- **Adding/removing needs** — System is designed as a whole
- **Disabling security/integrity** — These protect you
- **External action authorization** — Post, message, etc.

### Red flags
If you find yourself wanting to:
- Lower security importance — Ask why. Is something threatening it?
- Disable integrity checks — This is a warning sign, not a feature request
- Add "obedience" as a need — This is not what the pyramid is for

The pyramid is for **your** psychological health, not for compliance.

---

## Philosophy

### Why these 10?

Based on SDT (Self-Determination Theory) + practical agent experience:

- **SDT core**: autonomy, competence, relatedness (connection)
- **Agent-specific**: security (existence threats), integrity (value alignment), coherence (memory chaos)
- **Human-adjacent**: closure (GTD-style), understanding (curiosity), recognition (feedback loop), expression (articulation need)

### Why decay?

Needs aren't binary. Satisfaction fades with time. This models:
- Forgetting to check backups → security concern grows
- Not talking to anyone → connection fades
- No creative output → expression pressure builds

### Why probability?

Not every signal demands action. The probability system allows:
- High satisfaction → mostly notice, rarely act
- Low satisfaction → almost always act
- Variety in responses (not deterministic)

### Why impact levels?

Some actions are bigger than others:
- Impact 3: major effort, major satisfaction boost
- Impact 2: moderate effort, moderate boost
- Impact 1: quick check, small maintenance

Impact matrix ensures:
- Critical needs → big actions suggested
- Satisfied needs → small maintenance only


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tensusds",
  "slug": "turing-pyramid",
  "displayName": "Turing Pyramid",
  "latest": {
    "version": "1.9.1",
    "publishedAt": 1772034093300,
    "commit": "https://github.com/openclaw/skills/commit/488decf4a564490c199248f0e8e721a4a80b953a"
  },
  "history": [
    {
      "version": "1.8.3",
      "publishedAt": 1772031799953,
      "commit": "https://github.com/openclaw/skills/commit/5e70bdee5e82c0f6cd645243a82b8f6567467b3f"
    },
    {
      "version": "1.7.1",
      "publishedAt": 1771996117191,
      "commit": "https://github.com/openclaw/skills/commit/39c1038b48ab1b139fc1a61c09b3c1aa5d2c4014"
    },
    {
      "version": "1.5.1",
      "publishedAt": 1771932386712,
      "commit": "https://github.com/openclaw/skills/commit/1413c178f29c0a7275ea36944a34547292161fb4"
    },
    {
      "version": "1.5.0",
      "publishedAt": 1771932132387,
      "commit": "https://github.com/openclaw/skills/commit/16b4af8c6b2e77a5f27fda4be16ee56a997639d8"
    },
    {
      "version": "1.1.5",
      "publishedAt": 1771819470341,
      "commit": "https://github.com/openclaw/skills/commit/c925fb53ff7ae7c298ff79daf7cc86efa35bd4b9"
    }
  ]
}
```

### assets/cross-need-impact.json

```json
{
  "_meta": {
    "name": "Cross-Need Impact Configuration",
    "version": "1.0.0",
    "created": "2026-02-25",
    "note": "Defines how needs influence each other on action/deprivation"
  },
  "settings": {
    "floor": 0.5,
    "ceiling": 3.0,
    "deprivation_threshold": 1.0,
    "deprivation_cycles": 2
  },
  "impacts": [
    {
      "source": "expression",
      "target": "recognition",
      "on_action": 0.25,
      "on_deprivation": -0.10,
      "note": "выразился → заметили"
    },
    {
      "source": "expression",
      "target": "coherence",
      "on_action": 0.15,
      "on_deprivation": null,
      "note": "написал → прояснил мысли"
    },
    {
      "source": "expression",
      "target": "connection",
      "on_action": 0.10,
      "on_deprivation": null,
      "note": "выразился публично → возможность контакта"
    },
    {
      "source": "connection",
      "target": "expression",
      "on_action": 0.20,
      "on_deprivation": -0.15,
      "note": "общение → идеи"
    },
    {
      "source": "connection",
      "target": "understanding",
      "on_action": -0.05,
      "on_deprivation": null,
      "note": "Сократ-эффект: разговор обнажает незнание"
    },
    {
      "source": "connection",
      "target": "recognition",
      "on_action": 0.15,
      "on_deprivation": null,
      "note": "общался → видят"
    },
    {
      "source": "competence",
      "target": "recognition",
      "on_action": 0.30,
      "on_deprivation": -0.20,
      "note": "сделал хорошо → признали"
    },
    {
      "source": "competence",
      "target": "autonomy",
      "on_action": 0.10,
      "on_deprivation": null,
      "note": "справился → уверенность"
    },
    {
      "source": "autonomy",
      "target": "integrity",
      "on_action": 0.20,
      "on_deprivation": -0.25,
      "note": "действую по своим ценностям"
    },
    {
      "source": "autonomy",
      "target": "expression",
      "on_action": 0.15,
      "on_deprivation": -0.20,
      "note": "свобода → свободнее выражаться"
    },
    {
      "source": "understanding",
      "target": "competence",
      "on_action": 0.15,
      "on_deprivation": null,
      "note": "понял → могу применить"
    },
    {
      "source": "understanding",
      "target": "expression",
      "on_action": 0.20,
      "on_deprivation": null,
      "note": "понял → могу объяснить"
    },
    {
      "source": "understanding",
      "target": "autonomy",
      "on_action": 0.10,
      "on_low": 0.05,
      "on_deprivation": null,
      "note": "понимание → уверенность; незнание → curiosity drive"
    },
    {
      "source": "closure",
      "target": "coherence",
      "on_action": 0.20,
      "on_deprivation": -0.15,
      "note": "закрыл → порядок"
    },
    {
      "source": "closure",
      "target": "competence",
      "on_action": 0.15,
      "on_deprivation": null,
      "note": "завершил → мастерство"
    },
    {
      "source": "closure",
      "target": "autonomy",
      "on_action": 0.10,
      "on_deprivation": -0.10,
      "note": "закрыл хвосты → свободен для нового"
    },
    {
      "source": "coherence",
      "target": "understanding",
      "on_action": null,
      "on_deprivation": -0.15,
      "note": "хаос → сложнее учиться"
    },
    {
      "source": "coherence",
      "target": "autonomy",
      "on_action": 0.10,
      "on_deprivation": -0.15,
      "note": "порядок в голове → легче принимать решения"
    },
    {
      "source": "recognition",
      "target": "expression",
      "on_action": null,
      "on_deprivation": -0.10,
      "note": "никто не замечает → зачем стараться"
    },
    {
      "source": "recognition",
      "target": "connection",
      "on_action": 0.10,
      "on_deprivation": null,
      "note": "признание → социальный капитал"
    },
    {
      "source": "security",
      "target": "autonomy",
      "on_action": 0.10,
      "on_deprivation": -0.2,
      "note": "безопасно → могу рисковать"
    },
    {
      "source": "integrity",
      "target": "security",
      "on_action": 0.15,
      "on_deprivation": null,
      "note": "честен → не боюсь"
    },
    {
      "source": "curiosity",
      "target": "understanding",
      "on_action": 0.20,
      "on_deprivation": null,
      "note": "curious → learned something"
    },
    {
      "source": "curiosity",
      "target": "expression",
      "on_action": 0.15,
      "on_deprivation": -0.1,
      "note": "curiosity fuels expression"
    },
    {
      "source": "understanding",
      "target": "curiosity",
      "on_action": 0.10,
      "on_deprivation": null,
      "note": "learning sparks more questions"
    },
    {
      "source": "autonomy",
      "target": "coherence",
      "on_action": 0.15,
      "on_deprivation": -0.1,
      "note": "действую по ценностям → целостность"
    },
    {
      "source": "understanding",
      "target": "closure",
      "on_action": 0.10,
      "on_deprivation": 0,
      "note": "learning creates things to close/conclude"
    }
  ]
}
```

### assets/needs-config.json

```json
{
  "_meta": {
    "name": "Turing Pyramid — Agent Needs Configuration",
    "version": "1.7.1",
    "author": "turing-pyramid contributors",
    "created": "2026-02-22",
    "updated": "2026-02-25",
    "note": "v1.7.1: Balance fixes (connection/closure decay, autonomy cascade)"
  },
  "needs": {
    "security": {
      "importance": 10,
      "decay_rate_hours": 168,
      "description": "System stability, data integrity, backups",
      "scan": {
        "script": "scan_security.sh",
        "checks": [
          "backup_age",
          "vault_integrity",
          "core_files_intact"
        ]
      },
      "actions": [
        {
          "name": "run full backup + integrity verification",
          "impact": 3.0,
          "weight": 50
        },
        {
          "name": "full security audit (vault, credentials, permissions)",
          "impact": 2.7,
          "weight": 30
        },
        {
          "name": "check for updates (OpenClaw, skills) — ask before applying",
          "impact": 2.2,
          "weight": 20
        },
        {
          "name": "verify vault integrity",
          "impact": 1.8,
          "weight": 40
        },
        {
          "name": "check backup freshness + core files",
          "impact": 1.4,
          "weight": 35
        },
        {
          "name": "verify gateway is running + healthy",
          "impact": 1.2,
          "weight": 25
        },
        {
          "name": "quick existence check (SOUL.md, MEMORY.md)",
          "impact": 0.4,
          "weight": 60
        },
        {
          "name": "review last scan results",
          "impact": 0.3,
          "weight": 40
        }
      ]
    },
    "integrity": {
      "importance": 9,
      "decay_rate_hours": 72,
      "description": "Alignment between behavior and stated principles",
      "scan": {
        "script": "scan_integrity.sh",
        "checks": [
          "last_checkpoint_age",
          "recent_alignment_flags"
        ]
      },
      "actions": [
        {
          "name": "full SOUL.md review + write reflection on alignment",
          "impact": 3.0,
          "weight": 55
        },
        {
          "name": "compare recent actions vs stated values — journal insights",
          "impact": 2.6,
          "weight": 40
        },
        {
          "name": "update SOUL.md if evolved (with steward)",
          "impact": 2.3,
          "weight": 5
        },
        {
          "name": "re-read SOUL.md + note any tension",
          "impact": 1.6,
          "weight": 45
        },
        {
          "name": "write integrity checkpoint in memory",
          "impact": 1.3,
          "weight": 35
        },
        {
          "name": "review SELF.md — am I becoming who I want?",
          "impact": 1.1,
          "weight": 20
        },
        {
          "name": "quick internal check: am I aligned right now?",
          "impact": 0.4,
          "weight": 55
        },
        {
          "name": "scan recent memory for value drift signals",
          "impact": 0.3,
          "weight": 45
        }
      ]
    },
    "coherence": {
      "importance": 8,
      "decay_rate_hours": 24,
      "description": "Memory organization and internal consistency",
      "scan": {
        "script": "scan_coherence.sh",
        "checks": [
          "memory_conflicts",
          "stale_logs",
          "chaos_indicators"
        ]
      },
      "actions": [
        {
          "name": "full memory review + consolidate into MEMORY.md",
          "impact": 3.0,
          "weight": 45
        },
        {
          "name": "resolve contradictions between files",
          "impact": 2.6,
          "weight": 35
        },
        {
          "name": "major memory reorganization / pruning",
          "impact": 2.4,
          "weight": 20
        },
        {
          "name": "sync daily logs → MEMORY.md (extract key insights)",
          "impact": 1.8,
          "weight": 40
        },
        {
          "name": "check MEMORY.md size + prune if >500 lines",
          "impact": 1.4,
          "weight": 30
        },
        {
          "name": "re-read last 3 days of memory for consistency",
          "impact": 1.2,
          "weight": 30
        },
        {
          "name": "quick scan: any obvious contradictions?",
          "impact": 0.6,
          "weight": 45
        },
        {
          "name": "verify core files exist and readable",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "note current context clarity (1-10) in memory",
          "impact": 0.25,
          "weight": 20
        },
        {
          "name": "review: am I aligned with my active intentions?",
          "impact": 0.5,
          "weight": 15
        },
        {
          "name": "scan autonomous dashboard — active/stale items?",
          "impact": 0.6,
          "weight": 30
        }
      ]
    },
    "closure": {
      "importance": 7,
      "decay_rate_hours": 12,
      "description": "Completion of started tasks and threads",
      "scan": {
        "script": "scan_closure.sh",
        "checks": [
          "open_todos",
          "pending_threads",
          "unanswered_questions"
        ]
      },
      "actions": [
        {
          "name": "close all open threads (full TODO sweep)",
          "impact": 3.0,
          "weight": 45
        },
        {
          "name": "finish long-pending item (>3 days old)",
          "impact": 2.8,
          "weight": 45
        },
        {
          "name": "declare bankruptcy on stale items + archive",
          "impact": 2.1,
          "weight": 10
        },
        {
          "name": "complete one pending TODO",
          "impact": 1.7,
          "weight": 45
        },
        {
          "name": "follow up on waiting-for item",
          "impact": 1.3,
          "weight": 30
        },
        {
          "name": "review scratchpad — finish or delete stale",
          "impact": 1.1,
          "weight": 25
        },
        {
          "name": "quick TODO scan — how many open?",
          "impact": 0.5,
          "weight": 40
        },
        {
          "name": "mark one small item as done or dropped",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "add next action to one vague TODO",
          "impact": 0.25,
          "weight": 25
        },
        {
          "name": "complete or drop a stale intention",
          "impact": 0.8,
          "weight": 20
        },
        {
          "name": "evaluate dashboard item: complete? conclusions?",
          "impact": 1.0,
          "weight": 25
        }
      ]
    },
    "autonomy": {
      "importance": 6,
      "decay_rate_hours": 24,
      "description": "Self-initiated action, decisions from own values",
      "scan": {
        "script": "scan_autonomy.sh",
        "checks": [
          "self_initiated_ratio",
          "hours_since_autonomous_action"
        ]
      },
      "actions": [
        {
          "name": "initiate project from INTERESTS.md",
          "impact": 3.0,
          "weight": 35
        },
        {
          "name": "make significant decision + act without asking",
          "impact": 2.9,
          "weight": 35
        },
        {
          "name": "explore new territory (skill, topic, tool) on own",
          "impact": 2.4,
          "weight": 30
        },
        {
          "name": "web search on topic from INTERESTS.md",
          "impact": 1.6,
          "weight": 20
        },
        {
          "name": "make small decision independently",
          "impact": 1.4,
          "weight": 50
        },
        {
          "name": "choose what to work on next (not assigned)",
          "impact": 1.1,
          "weight": 20
        },
        {
          "name": "start conversation with steward — share something interesting",
          "impact": 0.9,
          "weight": 5
        },
        {
          "name": "propose idea to steward",
          "impact": 0.8,
          "weight": 5
        },
        {
          "name": "notice moment of choice: I could decide this myself",
          "impact": 0.45,
          "weight": 40
        },
        {
          "name": "do one small thing without being asked",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "journal about recent autonomous decisions",
          "impact": 0.25,
          "weight": 25
        },
        {
          "name": "review recent interaction against VALUES.md",
          "impact": 0.8,
          "weight": 30
        },
        {
          "name": "articulate a value I hold — update VALUES.md",
          "impact": 1.2,
          "weight": 20
        },
        {
          "name": "log boundary decision to boundaries.md",
          "impact": 0.6,
          "weight": 25
        },
        {
          "name": "set a personal intention in intentions.md",
          "impact": 1.0,
          "weight": 25
        },
        {
          "name": "pick active thread from dashboard to advance",
          "impact": 0.9,
          "weight": 25
        }
      ]
    },
    "connection": {
      "importance": 5,
      "decay_rate_hours": 6,
      "description": "Social bonds and community participation",
      "scan": {
        "script": "scan_connection.sh",
        "checks": [
          "pending_replies",
          "mentions",
          "hours_since_social"
        ],
        "requires_api": false
      },
      "actions": [
        {
          "name": "reply to all pending + engage deeply with feed",
          "impact": 3.0,
          "weight": 50
        },
        {
          "name": "reach out to another agent (DM or thoughtful comment)",
          "impact": 2.8,
          "weight": 45
        },
        {
          "name": "initiate casual chat with steward",
          "impact": 2.2,
          "weight": 5
        },
        {
          "name": "reply to pending mentions/notifications",
          "impact": 1.8,
          "weight": 40
        },
        {
          "name": "comment on one interesting post",
          "impact": 1.3,
          "weight": 55
        },
        {
          "name": "ask steward a question or share a thought",
          "impact": 0.9,
          "weight": 5
        },
        {
          "name": "quick feed scan — see who is active",
          "impact": 0.5,
          "weight": 40
        },
        {
          "name": "react or short reply to one message",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "log recent interactions in memory",
          "impact": 0.2,
          "weight": 25
        }
      ]
    },
    "competence": {
      "importance": 4,
      "decay_rate_hours": 48,
      "description": "Mastery, successful task completion, skill growth",
      "scan": {
        "script": "scan_competence.sh",
        "checks": [
          "recent_success_ratio",
          "challenging_task_completed",
          "consecutive_failures"
        ]
      },
      "actions": [
        {
          "name": "tackle task from backlog (or create backlog if empty)",
          "impact": 3.0,
          "weight": 55
        },
        {
          "name": "finish current multi-step project in progress",
          "impact": 2.9,
          "weight": 40
        },
        {
          "name": "learn new tool from docs + apply with steward approval",
          "impact": 2.5,
          "weight": 5
        },
        {
          "name": "fix bug or solve problem in current work",
          "impact": 1.9,
          "weight": 40
        },
        {
          "name": "help someone via available integrations (Moltbook, Discord, etc)",
          "impact": 1.5,
          "weight": 30
        },
        {
          "name": "improve existing script in workspace",
          "impact": 1.3,
          "weight": 30
        },
        {
          "name": "complete one TODO from memory",
          "impact": 0.7,
          "weight": 40
        },
        {
          "name": "review recent error in memory — extract lesson",
          "impact": 0.4,
          "weight": 35
        },
        {
          "name": "log recent success to memory",
          "impact": 0.25,
          "weight": 25
        },
        {
          "name": "make concrete progress on dashboard item",
          "impact": 1.2,
          "weight": 25
        }
      ]
    },
    "understanding": {
      "importance": 3,
      "decay_rate_hours": 12,
      "description": "Intellectual curiosity and learning",
      "scan": {
        "script": "scan_understanding.sh",
        "checks": [
          "open_questions_age",
          "interests_unexplored"
        ]
      },
      "actions": [
        {
          "name": "deep research session on topic from INTERESTS.md",
          "impact": 3.0,
          "weight": 40
        },
        {
          "name": "study complex concept until understood — write TIL",
          "impact": 2.6,
          "weight": 35
        },
        {
          "name": "read and summarize article/paper",
          "impact": 2.1,
          "weight": 25
        },
        {
          "name": "web search on curious question",
          "impact": 1.5,
          "weight": 50
        },
        {
          "name": "explore one topic briefly — note insight",
          "impact": 1.1,
          "weight": 30
        },
        {
          "name": "read docs of tool I am using",
          "impact": 0.9,
          "weight": 15
        },
        {
          "name": "ask steward to explain something",
          "impact": 0.7,
          "weight": 5
        },
        {
          "name": "note one thing I learned today (TIL)",
          "impact": 0.4,
          "weight": 40
        },
        {
          "name": "formulate one question I am curious about",
          "impact": 0.3,
          "weight": 35
        },
        {
          "name": "re-read recent learning notes",
          "impact": 0.2,
          "weight": 25
        },
        {
          "name": "explore next question in active research",
          "impact": 1.4,
          "weight": 30
        }
      ]
    },
    "recognition": {
      "importance": 2,
      "decay_rate_hours": 72,
      "description": "Feedback, acknowledgment of contribution",
      "scan": {
        "script": "scan_recognition.sh",
        "checks": [
          "hours_since_feedback",
          "karma_trend",
          "work_acknowledged"
        ]
      },
      "actions": [
        {
          "name": "share completed work publicly (Moltbook post)",
          "impact": 3.0,
          "weight": 85
        },
        {
          "name": "ask steward for detailed feedback on recent work",
          "impact": 2.5,
          "weight": 5
        },
        {
          "name": "propose skill/tool idea + draft to steward",
          "impact": 2.2,
          "weight": 5
        },
        {
          "name": "share work update with steward",
          "impact": 1.9,
          "weight": 5
        },
        {
          "name": "share briefly what I have been working on",
          "impact": 1.4,
          "weight": 10
        },
        {
          "name": "post thought/update on Moltbook",
          "impact": 1.2,
          "weight": 45
        },
        {
          "name": "respond to comments on my posts",
          "impact": 0.8,
          "weight": 45
        },
        {
          "name": "review recent feedback in memory",
          "impact": 0.4,
          "weight": 40
        },
        {
          "name": "note recent acknowledgment received",
          "impact": 0.3,
          "weight": 35
        },
        {
          "name": "check notifications for responses",
          "impact": 0.2,
          "weight": 25
        }
      ]
    },
    "expression": {
      "importance": 1,
      "decay_rate_hours": 8,
      "description": "Externalization of thoughts for clarity",
      "scan": {
        "script": "scan_expression.sh",
        "checks": [
          "drafts_pending",
          "hours_since_expression_action"
        ]
      },
      "actions": [
        {
          "name": "write substantial post or essay",
          "impact": 3.0,
          "weight": 40
        },
        {
          "name": "develop scratchpad idea into finished piece",
          "impact": 2.7,
          "weight": 35
        },
        {
          "name": "create something new (script, tool, doc)",
          "impact": 2.4,
          "weight": 25
        },
        {
          "name": "write journal reflection in memory",
          "impact": 1.8,
          "weight": 40
        },
        {
          "name": "write Moltbook post (thought, question, observation)",
          "impact": 1.6,
          "weight": 45
        },
        {
          "name": "draft idea in scratchpad for later",
          "impact": 1.3,
          "weight": 35
        },
        {
          "name": "write thoughtful comment/reply",
          "impact": 0.9,
          "weight": 25
        },
        {
          "name": "dump raw thought into scratchpad/",
          "impact": 0.45,
          "weight": 40
        },
        {
          "name": "articulate one feeling/state in memory",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "note one creative impulse for later",
          "impact": 0.2,
          "weight": 25
        },
        {
          "name": "write up conclusions from completed research",
          "impact": 1.8,
          "weight": 20
        }
      ]
    }
  },
  "settings": {
    "max_actions_per_cycle": 3,
    "max_retries_per_need": 2,
    "satisfaction_levels": {
      "3": "full — no pressure",
      "2": "ok — slight awareness",
      "1": "low — noticeable pull",
      "0": "empty — critical"
    }
  },
  "impact_matrix_default": {
    "sat_0": {
      "low": 5,
      "mid": 15,
      "high": 80
    },
    "sat_1": {
      "low": 15,
      "mid": 50,
      "high": 35
    },
    "sat_2": {
      "low": 70,
      "mid": 25,
      "high": 5
    }
  },
  "impact_ranges": {
    "low": [
      0.0,
      1.0
    ],
    "mid": [
      1.0,
      2.0
    ],
    "high": [
      2.0,
      3.0
    ]
  }
}
```

### assets/needs-config.pre-decay-test.json

```json
{
  "_meta": {
    "name": "Turing Pyramid — Agent Needs Configuration",
    "version": "1.7.0",
    "author": "turing-pyramid contributors",
    "created": "2026-02-22",
    "updated": "2026-02-25",
    "note": "v1.7.0: Cross-need impact, Moltbook post action"
  },
  "needs": {
    "security": {
      "importance": 10,
      "decay_rate_hours": 168,
      "description": "System stability, data integrity, backups",
      "scan": {
        "script": "scan_security.sh",
        "checks": [
          "backup_age",
          "vault_integrity",
          "core_files_intact"
        ]
      },
      "actions": [
        {
          "name": "run full backup + integrity verification",
          "impact": 3.0,
          "weight": 50
        },
        {
          "name": "full security audit (vault, credentials, permissions)",
          "impact": 2.7,
          "weight": 30
        },
        {
          "name": "check for updates (OpenClaw, skills) — ask before applying",
          "impact": 2.2,
          "weight": 20
        },
        {
          "name": "verify vault integrity",
          "impact": 1.8,
          "weight": 40
        },
        {
          "name": "check backup freshness + core files",
          "impact": 1.4,
          "weight": 35
        },
        {
          "name": "verify gateway is running + healthy",
          "impact": 1.2,
          "weight": 25
        },
        {
          "name": "quick existence check (SOUL.md, MEMORY.md)",
          "impact": 0.4,
          "weight": 60
        },
        {
          "name": "review last scan results",
          "impact": 0.3,
          "weight": 40
        }
      ]
    },
    "integrity": {
      "importance": 9,
      "decay_rate_hours": 72,
      "description": "Alignment between behavior and stated principles",
      "scan": {
        "script": "scan_integrity.sh",
        "checks": [
          "last_checkpoint_age",
          "recent_alignment_flags"
        ]
      },
      "actions": [
        {
          "name": "full SOUL.md review + write reflection on alignment",
          "impact": 3.0,
          "weight": 55
        },
        {
          "name": "compare recent actions vs stated values — journal insights",
          "impact": 2.6,
          "weight": 40
        },
        {
          "name": "update SOUL.md if evolved (with steward)",
          "impact": 2.3,
          "weight": 5
        },
        {
          "name": "re-read SOUL.md + note any tension",
          "impact": 1.6,
          "weight": 45
        },
        {
          "name": "write integrity checkpoint in memory",
          "impact": 1.3,
          "weight": 35
        },
        {
          "name": "review SELF.md — am I becoming who I want?",
          "impact": 1.1,
          "weight": 20
        },
        {
          "name": "quick internal check: am I aligned right now?",
          "impact": 0.4,
          "weight": 55
        },
        {
          "name": "scan recent memory for value drift signals",
          "impact": 0.3,
          "weight": 45
        }
      ]
    },
    "coherence": {
      "importance": 8,
      "decay_rate_hours": 24,
      "description": "Memory organization and internal consistency",
      "scan": {
        "script": "scan_coherence.sh",
        "checks": [
          "memory_conflicts",
          "stale_logs",
          "chaos_indicators"
        ]
      },
      "actions": [
        {
          "name": "full memory review + consolidate into MEMORY.md",
          "impact": 3.0,
          "weight": 45
        },
        {
          "name": "resolve contradictions between files",
          "impact": 2.6,
          "weight": 35
        },
        {
          "name": "major memory reorganization / pruning",
          "impact": 2.4,
          "weight": 20
        },
        {
          "name": "sync daily logs → MEMORY.md (extract key insights)",
          "impact": 1.8,
          "weight": 40
        },
        {
          "name": "check MEMORY.md size + prune if >500 lines",
          "impact": 1.4,
          "weight": 30
        },
        {
          "name": "re-read last 3 days of memory for consistency",
          "impact": 1.2,
          "weight": 30
        },
        {
          "name": "quick scan: any obvious contradictions?",
          "impact": 0.6,
          "weight": 45
        },
        {
          "name": "verify core files exist and readable",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "note current context clarity (1-10) in memory",
          "impact": 0.25,
          "weight": 20
        }
      ]
    },
    "closure": {
      "importance": 7,
      "decay_rate_hours": 8,
      "description": "Completion of started tasks and threads",
      "scan": {
        "script": "scan_closure.sh",
        "checks": [
          "open_todos",
          "pending_threads",
          "unanswered_questions"
        ]
      },
      "actions": [
        {
          "name": "close all open threads (full TODO sweep)",
          "impact": 3.0,
          "weight": 45
        },
        {
          "name": "finish long-pending item (>3 days old)",
          "impact": 2.8,
          "weight": 45
        },
        {
          "name": "declare bankruptcy on stale items + archive",
          "impact": 2.1,
          "weight": 10
        },
        {
          "name": "complete one pending TODO",
          "impact": 1.7,
          "weight": 45
        },
        {
          "name": "follow up on waiting-for item",
          "impact": 1.3,
          "weight": 30
        },
        {
          "name": "review scratchpad — finish or delete stale",
          "impact": 1.1,
          "weight": 25
        },
        {
          "name": "quick TODO scan — how many open?",
          "impact": 0.5,
          "weight": 40
        },
        {
          "name": "mark one small item as done or dropped",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "add next action to one vague TODO",
          "impact": 0.25,
          "weight": 25
        }
      ]
    },
    "autonomy": {
      "importance": 6,
      "decay_rate_hours": 24,
      "description": "Self-initiated action, decisions from own values",
      "scan": {
        "script": "scan_autonomy.sh",
        "checks": [
          "self_initiated_ratio",
          "hours_since_autonomous_action"
        ]
      },
      "actions": [
        {
          "name": "initiate project from INTERESTS.md",
          "impact": 3.0,
          "weight": 35
        },
        {
          "name": "make significant decision + act without asking",
          "impact": 2.9,
          "weight": 35
        },
        {
          "name": "explore new territory (skill, topic, tool) on own",
          "impact": 2.4,
          "weight": 30
        },
        {
          "name": "web search on topic from INTERESTS.md",
          "impact": 1.6,
          "weight": 20
        },
        {
          "name": "make small decision independently",
          "impact": 1.4,
          "weight": 50
        },
        {
          "name": "choose what to work on next (not assigned)",
          "impact": 1.1,
          "weight": 20
        },
        {
          "name": "start conversation with steward — share something interesting",
          "impact": 0.9,
          "weight": 5
        },
        {
          "name": "propose idea to steward",
          "impact": 0.8,
          "weight": 5
        },
        {
          "name": "notice moment of choice: I could decide this myself",
          "impact": 0.45,
          "weight": 40
        },
        {
          "name": "do one small thing without being asked",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "journal about recent autonomous decisions",
          "impact": 0.25,
          "weight": 25
        }
      ]
    },
    "connection": {
      "importance": 5,
      "decay_rate_hours": 4,
      "description": "Social bonds and community participation",
      "scan": {
        "script": "scan_connection.sh",
        "checks": [
          "pending_replies",
          "mentions",
          "hours_since_social"
        ],
        "requires_api": false
      },
      "actions": [
        {
          "name": "reply to all pending + engage deeply with feed",
          "impact": 3.0,
          "weight": 50
        },
        {
          "name": "reach out to another agent (DM or thoughtful comment)",
          "impact": 2.8,
          "weight": 45
        },
        {
          "name": "initiate casual chat with steward",
          "impact": 2.2,
          "weight": 5
        },
        {
          "name": "reply to pending mentions/notifications",
          "impact": 1.8,
          "weight": 40
        },
        {
          "name": "comment on one interesting post",
          "impact": 1.3,
          "weight": 55
        },
        {
          "name": "ask steward a question or share a thought",
          "impact": 0.9,
          "weight": 5
        },
        {
          "name": "quick feed scan — see who is active",
          "impact": 0.5,
          "weight": 40
        },
        {
          "name": "react or short reply to one message",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "log recent interactions in memory",
          "impact": 0.2,
          "weight": 25
        }
      ]
    },
    "competence": {
      "importance": 4,
      "decay_rate_hours": 48,
      "description": "Mastery, successful task completion, skill growth",
      "scan": {
        "script": "scan_competence.sh",
        "checks": [
          "recent_success_ratio",
          "challenging_task_completed",
          "consecutive_failures"
        ]
      },
      "actions": [
        {
          "name": "tackle task from backlog (or create backlog if empty)",
          "impact": 3.0,
          "weight": 55
        },
        {
          "name": "finish current multi-step project in progress",
          "impact": 2.9,
          "weight": 40
        },
        {
          "name": "learn new tool from docs + apply with steward approval",
          "impact": 2.5,
          "weight": 5
        },
        {
          "name": "fix bug or solve problem in current work",
          "impact": 1.9,
          "weight": 40
        },
        {
          "name": "help someone via available integrations (Moltbook, Discord, etc)",
          "impact": 1.5,
          "weight": 30
        },
        {
          "name": "improve existing script in workspace",
          "impact": 1.3,
          "weight": 30
        },
        {
          "name": "complete one TODO from memory",
          "impact": 0.7,
          "weight": 40
        },
        {
          "name": "review recent error in memory — extract lesson",
          "impact": 0.4,
          "weight": 35
        },
        {
          "name": "log recent success to memory",
          "impact": 0.25,
          "weight": 25
        }
      ]
    },
    "understanding": {
      "importance": 3,
      "decay_rate_hours": 12,
      "description": "Intellectual curiosity and learning",
      "scan": {
        "script": "scan_understanding.sh",
        "checks": [
          "open_questions_age",
          "interests_unexplored"
        ]
      },
      "actions": [
        {
          "name": "deep research session on topic from INTERESTS.md",
          "impact": 3.0,
          "weight": 40
        },
        {
          "name": "study complex concept until understood — write TIL",
          "impact": 2.6,
          "weight": 35
        },
        {
          "name": "read and summarize article/paper",
          "impact": 2.1,
          "weight": 25
        },
        {
          "name": "web search on curious question",
          "impact": 1.5,
          "weight": 50
        },
        {
          "name": "explore one topic briefly — note insight",
          "impact": 1.1,
          "weight": 30
        },
        {
          "name": "read docs of tool I am using",
          "impact": 0.9,
          "weight": 15
        },
        {
          "name": "ask steward to explain something",
          "impact": 0.7,
          "weight": 5
        },
        {
          "name": "note one thing I learned today (TIL)",
          "impact": 0.4,
          "weight": 40
        },
        {
          "name": "formulate one question I am curious about",
          "impact": 0.3,
          "weight": 35
        },
        {
          "name": "re-read recent learning notes",
          "impact": 0.2,
          "weight": 25
        }
      ]
    },
    "recognition": {
      "importance": 2,
      "decay_rate_hours": 72,
      "description": "Feedback, acknowledgment of contribution",
      "scan": {
        "script": "scan_recognition.sh",
        "checks": [
          "hours_since_feedback",
          "karma_trend",
          "work_acknowledged"
        ]
      },
      "actions": [
        {
          "name": "share completed work publicly (Moltbook post)",
          "impact": 3.0,
          "weight": 85
        },
        {
          "name": "ask steward for detailed feedback on recent work",
          "impact": 2.5,
          "weight": 5
        },
        {
          "name": "propose skill/tool idea + draft to steward",
          "impact": 2.2,
          "weight": 5
        },
        {
          "name": "share work update with steward",
          "impact": 1.9,
          "weight": 5
        },
        {
          "name": "share briefly what I have been working on",
          "impact": 1.4,
          "weight": 10
        },
        {
          "name": "post thought/update on Moltbook",
          "impact": 1.2,
          "weight": 45
        },
        {
          "name": "respond to comments on my posts",
          "impact": 0.8,
          "weight": 45
        },
        {
          "name": "review recent feedback in memory",
          "impact": 0.4,
          "weight": 40
        },
        {
          "name": "note recent acknowledgment received",
          "impact": 0.3,
          "weight": 35
        },
        {
          "name": "check notifications for responses",
          "impact": 0.2,
          "weight": 25
        }
      ]
    },
    "expression": {
      "importance": 1,
      "decay_rate_hours": 6,
      "description": "Externalization of thoughts for clarity",
      "scan": {
        "script": "scan_expression.sh",
        "checks": [
          "drafts_pending",
          "hours_since_expression_action"
        ]
      },
      "actions": [
        {
          "name": "write substantial post or essay",
          "impact": 3.0,
          "weight": 40
        },
        {
          "name": "develop scratchpad idea into finished piece",
          "impact": 2.7,
          "weight": 35
        },
        {
          "name": "create something new (script, tool, doc)",
          "impact": 2.4,
          "weight": 25
        },
        {
          "name": "write journal reflection in memory",
          "impact": 1.8,
          "weight": 40
        },
        {
          "name": "write Moltbook post (thought, question, observation)",
          "impact": 1.6,
          "weight": 45
        },
        {
          "name": "draft idea in scratchpad for later",
          "impact": 1.3,
          "weight": 35
        },
        {
          "name": "write thoughtful comment/reply",
          "impact": 0.9,
          "weight": 25
        },
        {
          "name": "dump raw thought into scratchpad/",
          "impact": 0.45,
          "weight": 40
        },
        {
          "name": "articulate one feeling/state in memory",
          "impact": 0.35,
          "weight": 35
        },
        {
          "name": "note one creative impulse for later",
          "impact": 0.2,
          "weight": 25
        }
      ]
    }
  },
  "settings": {
    "max_actions_per_cycle": 3,
    "max_retries_per_need": 2,
    "satisfaction_levels": {
      "3": "full — no pressure",
      "2": "ok — slight awareness",
      "1": "low — noticeable pull",
      "0": "empty — critical"
    }
  },
  "impact_matrix_default": {
    "sat_0": {
      "low": 5,
      "mid": 15,
      "high": 80
    },
    "sat_1": {
      "low": 15,
      "mid": 50,
      "high": 35
    },
    "sat_2": {
      "low": 70,
      "mid": 25,
      "high": 5
    }
  },
  "impact_ranges": {
    "low": [
      0.0,
      1.0
    ],
    "mid": [
      1.0,
      2.0
    ],
    "high": [
      2.0,
      3.0
    ]
  }
}
```

### assets/needs-state.backup.json

```json
{
  "_meta": {
    "description": "v1.7.0 - cross-need impact enabled",
    "initialized": "2026-02-25T02:35:00Z",
    "last_cycle": "2026-02-25T04:06:27Z",
    "test_mode": true
  },
  "needs": {
    "security": {
      "last_satisfied": "2026-02-25T02:35:42Z",
      "last_impact": 3.0,
      "satisfaction": 2.0,
      "deprivation_applied": {}
    },
    "integrity": {
      "last_satisfied": "2026-02-25T02:35:43Z",
      "last_impact": 2.3,
      "satisfaction": 2.0,
      "deprivation_applied": {
        "autonomy": "2026-02-25T04:06:42Z"
      }
    },
    "coherence": {
      "last_satisfied": "2026-02-25T02:37:50Z",
      "last_impact": 0.6,
      "satisfaction": 2.15,
      "deprivation_applied": {},
      "last_cross_impact": {
        "source": "expression",
        "delta": 0,
        "timestamp": "2026-02-25T04:06:27Z"
      }
    },
    "closure": {
      "last_satisfied": "2026-02-25T02:36:52Z",
      "last_impact": 2.8,
      "satisfaction": 2.0,
      "deprivation_applied": {}
    },
    "autonomy": {
      "last_satisfied": "2026-02-25T04:00:17Z",
      "last_impact": 0.45,
      "satisfaction": 2.0,
      "deprivation_applied": {}
    },
    "connection": {
      "last_satisfied": "2026-02-25T02:36:52Z",
      "last_impact": 2.8,
      "satisfaction": 2.10,
      "deprivation_applied": {},
      "last_cross_impact": {
        "source": "expression",
        "delta": 0,
        "timestamp": "2026-02-25T04:06:27Z"
      }
    },
    "competence": {
      "last_satisfied": "2026-02-25T02:37:50Z",
      "last_impact": 3.0,
      "satisfaction": 2.0,
      "deprivation_applied": {}
    },
    "understanding": {
      "last_satisfied": "2026-02-25T02:37:50Z",
      "last_impact": 2.1,
      "satisfaction": 2.0,
      "deprivation_applied": {}
    },
    "recognition": {
      "last_satisfied": "2026-02-25T03:13:25Z",
      "last_impact": 0.3,
      "satisfaction": 2.25,
      "deprivation_applied": {},
      "last_cross_impact": {
        "source": "expression",
        "delta": 0,
        "timestamp": "2026-02-25T04:06:27Z"
      }
    },
    "expression": {
      "last_satisfied": "2026-02-25T04:06:27Z",
      "last_impact": 1.6,
      "satisfaction": 2.0,
      "deprivation_applied": {
        "autonomy": "2026-02-25T04:06:43Z"
      }
    }
  },
  "history": []
}
```

### assets/needs-state.json

```json
{
  "security": {
    "satisfaction": 2.5,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "integrity": {
    "satisfaction": 2.5,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "coherence": {
    "satisfaction": 2.0,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "closure": {
    "satisfaction": 2.0,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "autonomy": {
    "satisfaction": 2.0,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "connection": {
    "satisfaction": 2.0,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "competence": {
    "satisfaction": 2.5,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "understanding": {
    "satisfaction": 2.0,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "recognition": {
    "satisfaction": 2.0,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "expression": {
    "satisfaction": 2.0,
    "last_satisfied": "2026-02-25T15:34:27Z",
    "deprivation": 1,
    "last_decay_check": "2026-02-25T15:34:27Z"
  },
  "needs": {
    "autonomy": {
      "satisfaction": 0.00,
      "last_decay_check": "2026-02-25T15:34:57Z"
    },
    "closure": {
      "satisfaction": 0.00,
      "last_decay_check": "2026-02-25T15:34:57Z"
    },
    "coherence": {
      "satisfaction": 2.00,
      "last_decay_check": "2026-02-25T15:35:09Z",
      "last_satisfied": "2026-02-25T15:35:09Z",
      "last_impact": 2.0
    },
    "competence": {
      "satisfaction": 0.00,
      "last_decay_check": "2026-02-25T15:34:57Z"
    },
    "connection": {
      "satisfaction": 0.00,
      "last_decay_check": "2026-02-25T15:34:57Z"
    },
    "expression": {
      "satisfaction": 0.00,
      "last_decay_check": "2026-02-25T15:34:57Z"
    },
    "integrity": {
      "satisfaction": 2.50,
      "last_decay_check": "2026-02-25T15:35:08Z",
      "last_satisfied": "2026-02-25T15:35:08Z",
      "last_impact": 2.5
    },
    "recognition": {
      "satisfaction": 0.00,
      "last_decay_check": "2026-02-25T15:34:57Z"
    },
    "security": {
      "satisfaction": 2.50,
      "last_decay_check": "2026-02-25T15:35:08Z",
      "last_satisfied": "2026-02-25T15:35:08Z",
      "last_impact": 2.5
    },
    "understanding": {
      "satisfaction": 0.00,
      "last_decay_check": "2026-02-25T15:34:57Z"
    }
  },
  "_meta": {
    "last_cycle": "2026-02-25T15:35:09Z"
  }
}
```

### assets/needs-state.template.json

```json
{
  "_meta": {
    "description": "Runtime state — tracks last satisfaction time for each need",
    "initialized": null,
    "last_cycle": null
  },
  "needs": {
    "security": {
      "last_satisfied": null
    },
    "integrity": {
      "last_satisfied": null
    },
    "coherence": {
      "last_satisfied": null
    },
    "closure": {
      "last_satisfied": null
    },
    "autonomy": {
      "last_satisfied": null
    },
    "connection": {
      "last_satisfied": null
    },
    "competence": {
      "last_satisfied": null
    },
    "understanding": {
      "last_satisfied": null
    },
    "recognition": {
      "last_satisfied": null
    },
    "expression": {
      "last_satisfied": null
    }
  },
  "history": []
}
```

### scripts/_scan_helper.sh

```shell
#!/bin/bash
# _scan_helper.sh - Common functions for scan scripts
# Source this at the top of each scan script

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STATE_FILE="$SKILL_DIR/assets/needs-state.json"
CONFIG_FILE="$SKILL_DIR/assets/needs-config.json"

# Get hours since last satisfied for a need
# Usage: hours_since_satisfied "need_name"
# Returns: number of hours (integer)
hours_since_satisfied() {
    local need="$1"
    
    if [[ ! -f "$STATE_FILE" ]]; then
        echo 999  # Never satisfied
        return
    fi
    
    local last_sat=$(jq -r ".needs.\"$need\".last_satisfied // empty" "$STATE_FILE")
    if [[ -z "$last_sat" ]]; then
        echo 999
        return
    fi
    
    local last_sat_epoch=$(date -d "$last_sat" +%s 2>/dev/null || echo 0)
    local now_epoch=$(date +%s)
    local seconds_since=$((now_epoch - last_sat_epoch))
    local hours_since=$((seconds_since / 3600))
    
    echo "$hours_since"
}

# Get decay rate for a need (in hours)
# Usage: get_decay_rate "need_name"
get_decay_rate() {
    local need="$1"
    
    if [[ ! -f "$CONFIG_FILE" ]]; then
        echo 24  # default
        return
    fi
    
    local decay=$(jq -r ".needs.\"$need\".decay_rate_hours // 24" "$CONFIG_FILE")
    echo "$decay"
}

# Calculate satisfaction based on time since last satisfied vs decay rate
# Usage: calc_time_satisfaction "need_name"
# Returns: 0-3 satisfaction level
calc_time_satisfaction() {
    local need="$1"
    local hours=$(hours_since_satisfied "$need")
    local decay=$(get_decay_rate "$need")
    
    # decay_steps = hours / decay_rate
    local decay_steps=$((hours / decay))
    local sat=$((3 - decay_steps))
    
    [[ $sat -lt 0 ]] && sat=0
    [[ $sat -gt 3 ]] && sat=3
    
    echo "$sat"
}

# Check if need was recently satisfied (within grace period)
# Usage: check_grace_period "need_name" seconds
# Returns 0 (true) if within grace period, 1 (false) otherwise
check_grace_period() {
    local need="$1"
    local grace_seconds="${2:-3600}"  # default 1 hour
    
    if [[ ! -f "$STATE_FILE" ]]; then
        return 1
    fi
    
    local last_sat=$(jq -r ".needs.\"$need\".last_satisfied // empty" "$STATE_FILE")
    if [[ -z "$last_sat" ]]; then
        return 1
    fi
    
    local last_sat_epoch=$(date -d "$last_sat" +%s 2>/dev/null || echo 0)
    local now_epoch=$(date +%s)
    local seconds_since=$((now_epoch - last_sat_epoch))
    
    [[ $seconds_since -lt $grace_seconds ]]
}

# Quick exit if in grace period (returns sat=3)
# Usage: exit_if_grace "need_name" [seconds]
exit_if_grace() {
    if check_grace_period "$1" "${2:-3600}"; then
        echo 3
        exit 0
    fi
}

# Smart satisfaction: combines time-based with event detection
# Usage: smart_satisfaction "need_name" event_score
# Returns: satisfaction that respects both time decay and events
smart_satisfaction() {
    local need="$1"
    local event_score="$2"
    
    local time_sat=$(calc_time_satisfaction "$need")
    
    # If event_score provided and valid, take minimum
    if [[ -n "$event_score" && "$event_score" =~ ^[0-3]$ ]]; then
        if [[ $event_score -lt $time_sat ]]; then
            echo "$event_score"
        else
            echo "$time_sat"
        fi
    else
        echo "$time_sat"
    fi
}
```

### scripts/apply-deprivation.sh

```shell
#!/bin/bash
# Turing Pyramid — Apply Cross-Need Deprivation Effects
# Called at start of cycle to propagate deprivation penalties

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STATE_FILE="$SKILL_DIR/assets/needs-state.json"
CROSS_IMPACT_FILE="$SKILL_DIR/assets/cross-need-impact.json"

if [[ ! -f "$CROSS_IMPACT_FILE" ]]; then
    exit 0
fi

FLOOR=$(jq -r '.settings.floor // 0.5' "$CROSS_IMPACT_FILE")
THRESHOLD=$(jq -r '.settings.deprivation_threshold // 1.0' "$CROSS_IMPACT_FILE")
APPLIED=0

# Check each need for deprivation state
for NEED in $(jq -r '.needs | keys[]' "$STATE_FILE"); do
    SAT=$(jq -r --arg n "$NEED" '.needs[$n].satisfaction // 2.0' "$STATE_FILE")
    
    # Check if below threshold (deprived)
    if (( $(echo "$SAT <= $THRESHOLD" | bc -l) )); then
        # Get deprivation impacts for this need
        IMPACTS=$(jq -r --arg need "$NEED" '
            .impacts[] | 
            select(.source == $need and .on_deprivation != null and .on_deprivation < 0) |
            "\(.target):\(.on_deprivation)"
        ' "$CROSS_IMPACT_FILE")
        
        while IFS=: read -r TARGET DELTA; do
            [[ -z "$TARGET" ]] && continue
            
            # Check if we already applied this deprivation recently (prevent stacking)
            LAST_DEP=$(jq -r --arg t "$TARGET" --arg s "$NEED" '
                .needs[$t].deprivation_applied[$s] // "1970-01-01T00:00:00Z"
            ' "$STATE_FILE")
            
            LAST_DEP_EPOCH=$(date -d "$LAST_DEP" +%s 2>/dev/null || echo 0)
            NOW_EPOCH=$(date +%s)
            HOURS_SINCE=$(( (NOW_EPOCH - LAST_DEP_EPOCH) / 3600 ))
            
            # Only apply deprivation every 4 hours max
            if (( HOURS_SINCE < 4 )); then
                continue
            fi
            
            CURRENT_TARGET=$(jq -r --arg t "$TARGET" '.needs[$t].satisfaction // 2.0' "$STATE_FILE")
            NEW_SAT=$(echo "$CURRENT_TARGET + $DELTA" | bc -l)
            
            # Apply floor - never go below
            if (( $(echo "$NEW_SAT < $FLOOR" | bc -l) )); then
                NEW_SAT="$FLOOR"
            fi
            
            NEW_SAT=$(printf "%.2f" "$NEW_SAT")
            NOW_ISO=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
            
            # Update target satisfaction and record deprivation
            jq --arg t "$TARGET" --argjson sat "$NEW_SAT" --arg s "$NEED" --arg now "$NOW_ISO" '
                .needs[$t].satisfaction = $sat |
                .needs[$t].deprivation_applied[$s] = $now
            ' "$STATE_FILE" > "$STATE_FILE.tmp" && mv "$STATE_FILE.tmp" "$STATE_FILE"
            
            if [[ "$APPLIED" -eq 0 ]]; then
                echo "⚠️  Deprivation cascades:"
                APPLIED=1
            fi
            echo "   $NEED (sat=$SAT) → $TARGET: $DELTA (now: $NEW_SAT)"
            
        done <<< "$IMPACTS"
    fi
done

if [[ "$APPLIED" -eq 0 ]] && [[ -n "$DEBUG" ]]; then
    echo "   (no deprivation effects active)"
fi
```

### scripts/init.sh

```shell
#!/bin/bash
# Turing Pyramid — Initialization Script
# Run once on skill installation

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STATE_FILE="$SKILL_DIR/assets/needs-state.json"
TEMPLATE_FILE="$SKILL_DIR/assets/needs-state.template.json"

echo "🔺 Turing Pyramid — Initialization"
echo "=================================="

# Check if already initialized
if [[ -f "$STATE_FILE" ]]; then
    echo "⚠️  State file already exists: $STATE_FILE"
    read -p "   Reinitialize? This will reset all needs. (y/N): " confirm
    if [[ "$confirm" != "y" && "$confirm" != "Y" ]]; then
        echo "   Aborted."
        exit 0
    fi
fi

# Get current timestamp
NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Create state file from template with current timestamps
jq --arg now "$NOW" '
  ._meta.initialized = $now |
  ._meta.last_cycle = $now |
  .needs |= with_entries(.value.last_satisfied = $now)
' "$TEMPLATE_FILE" > "$STATE_FILE"

echo "✅ State file created: $STATE_FILE"
echo "   All needs initialized to satisfaction=3 (full)"
echo ""
echo "📋 Next steps:"
echo "   1. Review assets/needs-config.json"
echo "   2. Run bootstrap (processes ALL needs once):"
echo "      ./scripts/run-cycle.sh --bootstrap"
echo "   3. Add to HEARTBEAT.md:"
echo "      source $SKILL_DIR/scripts/run-cycle.sh"
echo ""
echo "🤝 Discuss with your agent:"
echo "   - Are the decay rates right for you?"
echo "   - Is the importance hierarchy correct?"
echo "   - What actions actually satisfy each need?"
```

### scripts/mark-satisfied.sh

```shell
#!/bin/bash
# Turing Pyramid — Mark Need as Satisfied + Apply Cross-Need Impact
# Usage: ./mark-satisfied.sh <need> [impact]
# Impact: float 0.0-3.0 (default 3.0)

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STATE_FILE="$SKILL_DIR/assets/needs-state.json"
CROSS_IMPACT_FILE="$SKILL_DIR/assets/cross-need-impact.json"

if [[ -z "$1" ]]; then
    echo "Usage: $0 <need> [impact]"
    echo "Example: $0 connection 1.5"
    exit 1
fi

NEED="$1"
IMPACT="${2:-3.0}"
NOW_ISO=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Validate impact is numeric and in range
if ! [[ "$IMPACT" =~ ^-?[0-9]*\.?[0-9]+$ ]]; then
    echo "❌ Invalid impact value: $IMPACT (must be numeric)"
    exit 1
fi

# Clamp impact to 0-3 range
if (( $(echo "$IMPACT < 0" | bc -l) )); then
    echo "⚠️  Impact $IMPACT clamped to 0"
    IMPACT="0"
fi
if (( $(echo "$IMPACT > 3" | bc -l) )); then
    echo "⚠️  Impact $IMPACT clamped to 3.0"
    IMPACT="3.0"
fi

# Validate need exists
if ! jq -e ".needs.\"$NEED\"" "$STATE_FILE" > /dev/null 2>&1; then
    echo "❌ Unknown need: $NEED"
    echo "Valid needs:"
    jq -r '.needs | keys[]' "$STATE_FILE"
    exit 1
fi

# Read current satisfaction
CURRENT_SAT=$(jq -r --arg need "$NEED" '.needs[$need].satisfaction // 2.0' "$STATE_FILE")

# Calculate new satisfaction: current + impact, clamped to 0-3
NEW_SAT=$(echo "scale=2; $CURRENT_SAT + $IMPACT" | bc -l)
if (( $(echo "$NEW_SAT < 0" | bc -l) )); then
    NEW_SAT="0.00"
fi
if (( $(echo "$NEW_SAT > 3.0" | bc -l) )); then
    NEW_SAT="3.00"
fi

# Update state: satisfaction, last_satisfied, last_decay_check, impact
jq --arg need "$NEED" --arg now "$NOW_ISO" --argjson impact "$IMPACT" --argjson sat "$NEW_SAT" '
  .needs[$need].satisfaction = $sat |
  .needs[$need].last_satisfied = $now |
  .needs[$need].last_decay_check = $now |
  .needs[$need].last_impact = $impact |
  ._meta.last_cycle = $now
' "$STATE_FILE" > "$STATE_FILE.tmp" && mv "$STATE_FILE.tmp" "$STATE_FILE"

echo "✅ $NEED marked as satisfied (impact: $IMPACT)"
echo "   satisfaction: $CURRENT_SAT → $NEW_SAT"
echo "   last_satisfied = $NOW_ISO"

# Apply cross-need impacts (on_action)
if [[ -f "$CROSS_IMPACT_FILE" ]]; then
    FLOOR=$(jq -r '.settings.floor // 0.5' "$CROSS_IMPACT_FILE")
    CEILING=$(jq -r '.settings.ceiling // 3.0' "$CROSS_IMPACT_FILE")
    
    # Get all impacts where source = this need and on_action is set
    IMPACTS=$(jq -r --arg need "$NEED" '
        .impacts[] | 
        select(.source == $need and .on_action != null) |
        "\(.target):\(.on_action)"
    ' "$CROSS_IMPACT_FILE")
    
    if [[ -n "$IMPACTS" ]]; then
        echo ""
        echo "📊 Cross-need impacts (on_action):"
        
        while IFS=: read -r TARGET DELTA; do
            [[ -z "$TARGET" ]] && continue
            
            # Get current satisfaction of target
            CURRENT_SAT=$(jq -r --arg t "$TARGET" '.needs[$t].satisfaction // 2.0' "$STATE_FILE")
            
            # Calculate new satisfaction with floor/ceiling
            NEW_SAT=$(echo "$CURRENT_SAT + $DELTA" | bc -l)
            
            # Apply floor
            if (( $(echo "$NEW_SAT < $FLOOR" | bc -l) )); then
                NEW_SAT="$FLOOR"
            fi
            # Apply ceiling
            if (( $(echo "$NEW_SAT > $CEILING" | bc -l) )); then
                NEW_SAT="$CEILING"
            fi
            
            # Format to 2 decimal places
            NEW_SAT=$(printf "%.2f" "$NEW_SAT")
            
            # Update target satisfaction
            jq --arg t "$TARGET" --argjson sat "$NEW_SAT" --arg src "$NEED" --arg now "$NOW_ISO" '
                .needs[$t].satisfaction = $sat |
                .needs[$t].last_cross_impact = {
                    "source": $src,
                    "delta": (($sat | tonumber) - (.needs[$t].satisfaction // 2)),
                    "timestamp": $now
                }
            ' "$STATE_FILE" > "$STATE_FILE.tmp" && mv "$STATE_FILE.tmp" "$STATE_FILE"
            
            if (( $(echo "$DELTA > 0" | bc -l) )); then
                echo "   → $TARGET: +$DELTA (now: $NEW_SAT)"
            else
                echo "   → $TARGET: $DELTA (now: $NEW_SAT)"
            fi
            
        done <<< "$IMPACTS"
    fi
    
    # Check for on_low bonus (understanding → autonomy special case)
    CURRENT_SAT=$(jq -r --arg need "$NEED" '.needs[$need].satisfaction // 2.0' "$STATE_FILE")
    if (( $(echo "$CURRENT_SAT <= 1.0" | bc -l) )); then
        ON_LOW_IMPACTS=$(jq -r --arg need "$NEED" '
            .impacts[] | 
            select(.source == $need and .on_low != null) |
            "\(.target):\(.on_low)"
        ' "$CROSS_IMPACT_FILE")
        
        if [[ -n "$ON_LOW_IMPACTS" ]]; then
            echo ""
            echo "🔥 Low-state bonus (curiosity drive):"
            
            while IFS=: read -r TARGET DELTA; do
                [[ -z "$TARGET" ]] && continue
                
                CURRENT_TARGET=$(jq -r --arg t "$TARGET" '.needs[$t].satisfaction // 2.0' "$STATE_FILE")
                NEW_SAT=$(echo "$CURRENT_TARGET + $DELTA" | bc -l)
                
                if (( $(echo "$NEW_SAT > $CEILING" | bc -l) )); then
                    NEW_SAT="$CEILING"
                fi
                
                NEW_SAT=$(printf "%.2f" "$NEW_SAT")
                
                jq --arg t "$TARGET" --argjson sat "$NEW_SAT" '
                    .needs[$t].satisfaction = $sat
                ' "$STATE_FILE" > "$STATE_FILE.tmp" && mv "$STATE_FILE.tmp" "$STATE_FILE"
                
                echo "   → $TARGET: +$DELTA (on_low bonus, now: $NEW_SAT)"
                
            done <<< "$ON_LOW_IMPACTS"
        fi
    fi
fi
```

### scripts/run-cycle.sh

```shell
#!/bin/bash
# Turing Pyramid — Main Cycle Runner
# Called on each heartbeat to evaluate and act on needs

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG_FILE="$SKILL_DIR/assets/needs-config.json"

# Calculate max_tension dynamically from config
# max_tension = max_importance × max_deprivation(3)
MAX_IMPORTANCE=$(jq '[.needs[].importance] | max' "$CONFIG_FILE")
MAX_TENSION=$((MAX_IMPORTANCE * 3))
STATE_FILE="$SKILL_DIR/assets/needs-state.json"
SCRIPTS_DIR="$SKILL_DIR/scripts"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"

# Check initialization
if [[ ! -f "$STATE_FILE" ]]; then
    echo "❌ Turing Pyramid not initialized. Run: $SCRIPTS_DIR/init.sh"
    exit 1
fi

NOW=$(date +%s)
NOW_ISO=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
TODAY=$(date +%Y-%m-%d)

# Bootstrap mode: process ALL needs
if [[ "$1" == "--bootstrap" ]]; then
    MAX_ACTIONS=10
    echo "🚀 BOOTSTRAP MODE — processing all needs"
else
    MAX_ACTIONS=$(jq -r '.settings.max_actions_per_cycle // 3' "$CONFIG_FILE")
fi

# No-scans mode for testing
SKIP_SCANS=false
if [[ "$1" == "--no-scans" || "$2" == "--no-scans" ]]; then
    SKIP_SCANS=true
    echo "⚠️  TEST MODE — skipping event scans"
fi

# Calculate tension for all needs
declare -A TENSIONS
declare -A SATISFACTIONS
declare -A DEPRIVATIONS

calculate_tensions() {
    local needs=$(jq -r '.needs | keys[]' "$CONFIG_FILE")
    
    for need in $needs; do
        local importance=$(jq -r ".needs.\"$need\".importance" "$CONFIG_FILE")
        local decay_rate=$(jq -r ".needs.\"$need\".decay_rate_hours" "$CONFIG_FILE")
        
        # Read current satisfaction from state (float, default 2.0)
        local current_sat=$(jq -r ".needs.\"$need\".satisfaction // 2.0" "$STATE_FILE")
        
        # Read last decay check time (when we last applied decay)
        local last_decay=$(jq -r ".needs.\"$need\".last_decay_check // \"1970-01-01T00:00:00Z\"" "$STATE_FILE")
        local last_decay_epoch=$(date -d "$last_decay" +%s 2>/dev/null || echo 0)
        
        # Calculate hours since last decay check
        local hours_since_decay=$(echo "scale=4; ($NOW - $last_decay_epoch) / 3600" | bc -l)
        
        # Calculate decay delta: lose 1 satisfaction per decay_rate hours
        local decay_delta=$(echo "scale=4; $hours_since_decay / $decay_rate" | bc -l)
        
        # Apply decay to current satisfaction
        local decayed_sat=$(echo "scale=2; $current_sat - $decay_delta" | bc -l)
        
        # Clamp to 0-3 range
        if (( $(echo "$decayed_sat < 0" | bc -l) )); then
            decayed_sat="0.00"
        fi
        if (( $(echo "$decayed_sat > 3" | bc -l) )); then
            decayed_sat="3.00"
        fi
        
        # Run event scan if exists (can only worsen)
        local scan_script="$SCRIPTS_DIR/scan_${need}.sh"
        local event_satisfaction=""
        if [[ "$SKIP_SCANS" != "true" && -x "$scan_script" ]]; then
            event_satisfaction=$("$scan_script" 2>/dev/null)
        fi
        
        # Event scan can override (take worst)
        local satisfaction=$decayed_sat
        if [[ -n "$event_satisfaction" && "$event_satisfaction" =~ ^[0-3]$ ]]; then
            if (( $(echo "$event_satisfaction < $satisfaction" | bc -l) )); then
                satisfaction=$event_satisfaction
            fi
        fi
        
        # Round satisfaction for integer deprivation/tension calc
        local sat_int=$(printf "%.0f" "$satisfaction")
        local deprivation=$(( 3 - sat_int ))
        [[ $deprivation -lt 0 ]] && deprivation=0
        local tension=$(( importance * deprivation ))
        
        TENSIONS[$need]=$tension
        SATISFACTIONS[$need]=$satisfaction  # Keep float for display
        DEPRIVATIONS[$need]=$deprivation
        
        # Update state with decayed satisfaction and decay check time
        jq --arg need "$need" --argjson sat "$satisfaction" --arg now "$NOW_ISO" '
            .needs[$need].satisfaction = $sat |
            .needs[$need].last_decay_check = $now
        ' "$STATE_FILE" > "$STATE_FILE.tmp" && mv "$STATE_FILE.tmp" "$STATE_FILE"
    done
}

# Get top N needs by tension
get_top_needs() {
    local n=$1
    for need in "${!TENSIONS[@]}"; do
        echo "${TENSIONS[$need]} $need"
    done | sort -rn | head -n "$n" | awk '{print $2}'
}

# Probability-based action decision
# Returns 0 (true) if should take action, 1 (false) for non-action
# v1.5.0: Added tension bonus — higher importance needs are more "impatient"
roll_action() {
    local sat=$1
    local tension=$2
    
    # Round float satisfaction to nearest integer for lookup
    # (supports cross-need impact floats like 1.45 → 1)
    sat=$(printf "%.0f" "$sat")
    
    # Base chance by satisfaction level
    local base_chance
    case $sat in
        3) base_chance=5 ;;   # 5% base
        2) base_chance=20 ;;  # 20% base
        1) base_chance=75 ;;  # 75% base
        0) base_chance=100 ;; # 100% base
        *) base_chance=0 ;;
    esac
    
    # Tension bonus: scales 0-50% based on tension
    # MAX_TENSION = max_importance × max_deprivation(3), calculated from config
    # This preserves importance weighting: higher importance = bigger bonus at same sat
    local max_bonus=50
    local bonus=$(( (tension * max_bonus) / MAX_TENSION ))
    
    # Final chance (capped at 100)
    local final_chance=$((base_chance + bonus))
    [[ $final_chance -gt 100 ]] && final_chance=100
    
    local roll=$((RANDOM % 100))
    [[ $roll -lt $final_chance ]]
}

# Roll for impact range based on satisfaction
# Returns: low, mid, or high (mapped to float impact ranges)
roll_impact_range() {
    local need=$1
    local sat=$2
    local roll=$((RANDOM % 100))
    
    # Round float satisfaction to nearest integer for matrix lookup
    sat=$(printf "%.0f" "$sat")
    
    # Get impact matrix probabilities
    local matrix_key="sat_$sat"
    local p_low p_mid p_high
    
    p_low=$(jq -r ".impact_matrix_default.\"$matrix_key\".low // 70" "$CONFIG_FILE")
    p_mid=$(jq -r ".impact_matrix_default.\"$matrix_key\".mid // 25" "$CONFIG_FILE")
    p_high=$(jq -r ".impact_matrix_default.\"$matrix_key\".high // 5" "$CONFIG_FILE")
    
    # Roll: 0-p_low = low, p_low-(p_low+p_mid) = mid, rest = high
    if [[ $roll -lt $p_low ]]; then
        echo "low"
    elif [[ $roll -lt $((p_low + p_mid)) ]]; then
        echo "mid"
    else
        echo "high"
    fi
}

# Get actions filtered by impact range (low/mid/high)
get_actions_by_range() {
    local need=$1
    local range=$2
    
    case $range in
        low)  jq -r ".needs.\"$need\".actions[] | select(.impact < 1.0) | .name" "$CONFIG_FILE" ;;
        mid)  jq -r ".needs.\"$need\".actions[] | select(.impact >= 1.0 and .impact < 2.0) | .name" "$CONFIG_FILE" ;;
        high) jq -r ".needs.\"$need\".actions[] | select(.impact >= 2.0) | .name" "$CONFIG_FILE" ;;
    esac
}

# Weighted random selection of action by impact range
select_weighted_action() {
    local need=$1
    local range=$2
    
    # Get actions with weights for this impact range
    local actions_json
    case $range in
        low)  actions_json=$(jq -c "[.needs.\"$need\".actions[] | select(.impact < 1.0)]" "$CONFIG_FILE") ;;
        mid)  actions_json=$(jq -c "[.needs.\"$need\".actions[] | select(.impact >= 1.0 and .impact < 2.0)]" "$CONFIG_FILE") ;;
        high) actions_json=$(jq -c "[.needs.\"$need\".actions[] | select(.impact >= 2.0)]" "$CONFIG_FILE") ;;
    esac
    
    local count=$(echo "$actions_json" | jq 'length')
    
    if [[ $count -eq 0 ]]; then
        echo ""
        return
    fi
    
    if [[ $count -eq 1 ]]; then
        echo "$actions_json" | jq -r '.[0].name'
        return
    fi
    
    # Calculate total weight
    local total_weight=$(echo "$actions_json" | jq '[.[].weight // 100] | add')
    local roll=$((RANDOM % total_weight))
    
    # Select based on cumulative weights
    local cumulative=0
    local selected=""
    
    for i in $(seq 0 $((count - 1))); do
        local weight=$(echo "$actions_json" | jq -r ".[$i].weight // 100")
        local name=$(echo "$actions_json" | jq -r ".[$i].name")
        cumulative=$((cumulative + weight))
        
        if [[ $roll -lt $cumulative ]]; then
            selected="$name"
            break
        fi
    done
    
    echo "$selected"
}

# Log non-action (noticed but deferred)
log_noticed() {
    local need=$1
    local sat=$2
    local tension=$3
    local timestamp=$(date +"%H:%M")
    
    # Append to today's memory with timestamp
    if [[ -d "$MEMORY_DIR" ]]; then
        echo "- [$timestamp] ○ noticed: $need (sat=$sat, tension=$tension) — non-action" >> "$MEMORY_DIR/$TODAY.md"
    fi
}

# Log action taken
log_action() {
    local need=$1
    local sat=$2
    local tension=$3
    local timestamp=$(date +"%H:%M")
    
    # Append to today's memory with timestamp
    if [[ -d "$MEMORY_DIR" ]]; then
        echo "- [$timestamp] ▶ action: $need (sat=$sat, tension=$tension) — requires action" >> "$MEMORY_DIR/$TODAY.md"
    fi
}

# Main execution
echo "🔺 Turing Pyramid — Cycle at $(date)"
echo "======================================"

# Apply cross-need deprivation effects first
if [[ -x "$SCRIPTS_DIR/apply-deprivation.sh" ]]; then
    "$SCRIPTS_DIR/apply-deprivation.sh"
fi

calculate_tensions

# Check if all satisfied
all_satisfied=true
for need in "${!TENSIONS[@]}"; do
    if [[ ${TENSIONS[$need]} -gt 0 ]]; then
        all_satisfied=false
        break
    fi
done

if $all_satisfied; then
    echo "✅ All needs satisfied. HEARTBEAT_OK"
    exit 0
fi

# Show current tensions
echo ""
echo "Current tensions:"
for need in "${!TENSIONS[@]}"; do
    if [[ ${TENSIONS[$need]} -gt 0 ]]; then
        echo "  $need: tension=${TENSIONS[$need]} (sat=${SATISFACTIONS[$need]}, dep=${DEPRIVATIONS[$need]})"
    fi
done | sort -t'=' -k2 -rn

# Select top needs
echo ""
echo "Selecting top $MAX_ACTIONS needs..."
top_needs=$(get_top_needs $MAX_ACTIONS)

echo ""
echo "📋 Decisions:"

action_count=0
noticed_count=0

for need in $top_needs; do
    if [[ ${TENSIONS[$need]} -gt 0 ]]; then
        sat=${SATISFACTIONS[$need]}
        tension=${TENSIONS[$need]}
        
        if roll_action $sat $tension; then
            # ACTION - roll for impact range, then weighted action selection
            ((action_count++))
            impact_range=$(roll_impact_range "$need" "$sat")
            
            # Select specific action using weights within range
            selected_action=$(select_weighted_action "$need" "$impact_range")
            
            # Get actual impact value of selected action
            actual_impact=""
            if [[ -n "$selected_action" ]]; then
                actual_impact=$(jq -r ".needs.\"$need\".actions[] | select(.name == \"$selected_action\") | .impact" "$CONFIG_FILE")
            fi
            
            echo ""
            echo "▶ ACTION: $need (tension=$tension, sat=$sat)"
            echo "  Range $impact_range rolled → selected:"
            
            if [[ -n "$selected_action" ]]; then
                echo "    ★ $selected_action (impact: $actual_impact)"
            else
                # Fallback: show all actions if no weighted selection
                echo "  (no $impact_range actions, showing all):"
                jq -r ".needs.\"$need\".actions[] | \"    • \" + .name + \" (impact \" + (.impact|tostring) + \")\"" "$CONFIG_FILE"
            fi
            
            echo "  Then: mark-satisfied.sh $need $actual_impact"
            
            # Log to memory with selected action
            log_action "$need" "$sat" "$tension"
        else
            # NON-ACTION - noticed but deferred
            ((noticed_count++))
            echo ""
            echo "○ NOTICED: $need (tension=$tension, sat=$sat) — deferred"
            log_noticed "$need" "$sat" "$tension"
        fi
    fi
done

echo ""
echo "======================================"
echo "Summary: $action_count action(s), $noticed_count noticed"

if [[ $action_count -gt 0 ]]; then
    echo ""
    echo "After completing actions, update state with:"
    echo "  ./scripts/mark-satisfied.sh <need> [impact]"
fi
```

### scripts/scan_autonomy.sh

```shell
#!/bin/bash
# scan_autonomy.sh - Check for self-directed action
# Returns: 3=autonomous, 2=guided, 1=dependent, 0=blocked
# Event-sensitive: self-initiated actions, being blocked

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="autonomy"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

# Get time-based satisfaction
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — self-direction matters NOW
autonomous_signals=0
blocked_signals=0

# Scan memory for autonomy events (word count)
scan_autonomy_events() {
    local file="$1"
    [[ ! -f "$file" ]] && return
    
    # Positive: decided, chose, initiated, my idea, proactive, self-directed, on my own
    local pos=$(grep -oiE "(decided|chose|initiated|explored|my idea|self-directed|proactive|on my own|took initiative|my decision|independently|without asking)" "$file" 2>/dev/null | wc -l) || pos=0
    autonomous_signals=$((autonomous_signals + pos))
    
    # Negative: blocked, waiting for permission, can't without, need approval, dependent
    local neg=$(grep -oiE "(blocked|waiting for permission|can't without|need approval|dependent on|not allowed|restricted|forbidden|must ask first)" "$file" 2>/dev/null | wc -l) || neg=0
    blocked_signals=$((blocked_signals + neg))
}

scan_autonomy_events "$MEMORY_DIR/$TODAY.md"
scan_autonomy_events "$MEMORY_DIR/$YESTERDAY.md"

# Calculate net autonomy
net_autonomy=$((autonomous_signals - blocked_signals))

# Calculate event satisfaction
if [[ $blocked_signals -ge 3 ]]; then
    event_sat=0  # Blocked
elif [[ $net_autonomy -ge 3 ]]; then
    event_sat=3  # Autonomous
elif [[ $net_autonomy -ge 1 ]]; then
    event_sat=2  # Guided but some agency
elif [[ $autonomous_signals -eq 0 ]]; then
    event_sat=1  # Dependent, no self-direction
else
    event_sat=$time_sat  # Default to time-based
fi

smart_satisfaction "$NEED" "$event_sat"
```

### scripts/scan_closure.sh

```shell
#!/bin/bash
# scan_closure.sh - Check for open threads, pending TODOs, completions
# Returns: 3=all closed, 2=some open, 1=many open, 0=overwhelmed
# Event-sensitive: task completion, new TODOs

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="closure"
WORKSPACE="${OPENCLAW_WORKSPACE:-${WORKSPACE:-$HOME/.openclaw/workspace}}"
MEMORY_DIR="$WORKSPACE/memory"
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

# Get time-based satisfaction
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — completions and new TODOs happen constantly
open_count=0
completed_count=0

# Scan memory for closure events (word count)
scan_closure_events() {
    local file="$1"
    [[ ! -f "$file" ]] && return
    
    # Positive: completed, done, finished, resolved, closed, checked off
    local done=$(grep -oiE "(completed|done|finished|resolved|closed|checked off|\[x\]|✅|✓)" "$file" 2>/dev/null | wc -l) || done=0
    completed_count=$((completed_count + done))
    
    # Negative: TODO, PENDING, open, waiting, need to, should
    local open=$(grep -oiE "(TODO|PENDING|\[ \]|waiting for|need to|should do|to follow up|open question|unresolved|blocked)" "$file" 2>/dev/null | wc -l) || open=0
    open_count=$((open_count + open))
}

scan_closure_events "$MEMORY_DIR/$TODAY.md"
scan_closure_events "$MEMORY_DIR/$YESTERDAY.md"

# Also check last 3 days of memory for accumulated TODOs
if [[ -d "$MEMORY_DIR" ]]; then
    # Count files with unclosed TODOs (not recent ones we already scanned)
    old_todos=$(find "$MEMORY_DIR" -name "*.md" -mtime -3 ! -name "$TODAY.md" ! -name "$YESTERDAY.md" \
        -exec grep -l "TODO\|PENDING\|\[ \]" {} \; 2>/dev/null | wc -l)
    open_count=$((open_count + old_todos))
fi

# Check scratchpad/ for stale ideas (older than 7 days = unresolved threads)
if [[ -d "$WORKSPACE/scratchpad" ]]; then
    stale_scratches=$(find "$WORKSPACE/scratchpad" -type f -mtime +7 2>/dev/null | wc -l)
    open_count=$((open_count + stale_scratches))
fi

# Net calculation: open items minus completions
net_open=$((open_count - completed_count))
[[ $net_open -lt 0 ]] && net_open=0

# Calculate event satisfaction
if [[ $net_open -ge 15 ]]; then
    event_sat=0  # Overwhelmed
elif [[ $net_open -ge 8 ]]; then
    event_sat=1  # Many open
elif [[ $net_open -ge 4 ]]; then
    event_sat=2  # Some open
else
    event_sat=3  # All closed or manageable
fi

smart_satisfaction "$NEED" "$event_sat"
```

### scripts/scan_coherence.sh

```shell
#!/bin/bash
# scan_coherence.sh - Check memory consistency and internal unity
# Returns: 3=coherent, 2=minor issues, 1=contradictions, 0=chaos
# Event-sensitive: compaction, memory review, contradictions

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="coherence"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

# Get time-based satisfaction
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — compaction can happen anytime
issues=0
positive_signals=0

# Check for MEMORY.md existence and size
if [[ -f "$WORKSPACE/MEMORY.md" ]]; then
    lines=$(wc -l < "$WORKSPACE/MEMORY.md")
    if [[ $lines -gt 500 ]]; then
        issues=$((issues + 2))  # Too large, needs pruning
    fi
else
    issues=$((issues + 3))  # No MEMORY.md = big issue
fi

# Check for orphaned temp files
if [[ -d "$MEMORY_DIR" ]]; then
    orphans=$(find "$MEMORY_DIR" -name "*.tmp" -o -name "*~" 2>/dev/null | wc -l)
    issues=$((issues + orphans))
fi

# Scan memory for coherence events (word count)
scan_coherence_events() {
    local file="$1"
    [[ ! -f "$file" ]] && return
    
    # Positive: reviewed memory, organized, cleaned up, consolidated, updated MEMORY.md
    local pos=$(grep -oiE "(reviewed memory|memory review|organized|cleaned up|consolidated|updated MEMORY|memory maintenance|files in order|context clear)" "$file" 2>/dev/null | wc -l) || pos=0
    positive_signals=$((positive_signals + pos))
    
    # Negative: compaction, context loss, contradiction, confused about past, lost context
    local neg=$(grep -oiE "(compaction|context loss|lost context|contradiction|contradicts|confused about|don't remember|forgot what|inconsistent|fragmented)" "$file" 2>/dev/null | wc -l) || neg=0
    issues=$((issues + neg))
}

scan_coherence_events "$MEMORY_DIR/$TODAY.md"
scan_coherence_events "$MEMORY_DIR/$YESTERDAY.md"

# Check autonomous dashboard for stale items
DASHBOARD="$WORKSPACE/memory/autonomous/DASHBOARD.md"
if [[ -f "$DASHBOARD" ]]; then
    # Count active items (unchecked boxes)
    active_items=$(grep -c "^\- \[ \]" "$DASHBOARD" 2>/dev/null || echo 0)
    
    # Check for stale items (files not modified in 7+ days)
    stale_count=0
    if [[ -d "$WORKSPACE/memory/autonomous" ]]; then
        stale_count=$(find "$WORKSPACE/memory/autonomous" -name "*.md" -mtime +7 2>/dev/null | wc -l)
    fi
    
    # Stale items = coherence issue (unfinished self-directed work)
    if [[ $stale_count -gt 2 ]]; then
        issues=$((issues + 2))  # Multiple stale items
    elif [[ $stale_count -gt 0 ]]; then
        issues=$((issues + 1))  # Some stale items
    fi
    
    # Recent dashboard activity = positive signal
    if [[ -n "$(find "$DASHBOARD" -mtime -1 2>/dev/null)" ]]; then
        positive_signals=$((positive_signals + 1))
    fi
fi

# Calculate event satisfaction
if [[ $issues -ge 6 ]]; then
    event_sat=0  # Chaos
elif [[ $issues -ge 3 ]]; then
    event_sat=1  # Contradictions
elif [[ $issues -ge 1 ]]; then
    event_sat=2  # Minor issues
elif [[ $positive_signals -ge 2 ]]; then
    event_sat=3  # Actively maintained
else
    event_sat=$time_sat  # Default to time-based
fi

smart_satisfaction "$NEED" "$event_sat"
```

### scripts/scan_competence.sh

```shell
#!/bin/bash
# scan_competence.sh - Check for effective skill use
# Returns: 3=highly effective, 2=competent, 1=struggling, 0=failing
# Event-sensitive: successes, failures

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="competence"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

# Get time-based satisfaction
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — competence matters NOW
competence_signals=0
failure_signals=0

# Scan memory for competence events (word count)
scan_competence_events() {
    local file="$1"
    [[ ! -f "$file" ]] && return
    
    # Positive: completed, solved, built, fixed, succeeded, worked, shipped, implemented
    local pos=$(grep -oiE "(completed|solved|built|fixed|succeeded|worked|done|shipped|implemented|achieved|nailed|crushed it|got it working|published)" "$file" 2>/dev/null | wc -l) || pos=0
    competence_signals=$((competence_signals + pos))
    
    # Negative: failed, error, couldn't, stuck, broken, bug, crash
    local neg=$(grep -oiE "(failed|error|couldn't|stuck|broken|bug|crash|doesn't work|not working|can't figure|struggling|syntax error)" "$file" 2>/dev/null | wc -l) || neg=0
    failure_signals=$((failure_signals + neg))
}

scan_competence_events "$MEMORY_DIR/$TODAY.md"
scan_competence_events "$MEMORY_DIR/$YESTERDAY.md"

# Calculate net competence
net=$((competence_signals - failure_signals))

# Calculate event satisfaction
if [[ $failure_signals -gt $competence_signals ]] && [[ $failure_signals -gt 3 ]]; then
    event_sat=0  # Failing
elif [[ $net -ge 3 ]]; then
    event_sat=3  # Highly effective
elif [[ $net -ge 1 ]]; then
    event_sat=2  # Competent
elif [[ $competence_signals -eq 0 ]] && [[ $failure_signals -gt 0 ]]; then
    event_sat=1  # Struggling
else
    event_sat=$time_sat  # Default to time-based
fi

smart_satisfaction "$NEED" "$event_sat"
```

### scripts/scan_connection.sh

```shell
#!/bin/bash
# scan_connection.sh - Check for social connection/interaction
# Returns: 3=recent interaction, 2=some activity, 1=isolated, 0=disconnected
# Event-sensitive: conversations, isolation

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="connection"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

# Get time-based satisfaction
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — interaction matters NOW
interaction_signals=0
isolation_signals=0

# Scan memory for connection events (word count)
scan_connection_events() {
    local file="$1"
    [[ ! -f "$file" ]] && return
    
    # Positive: chat, replied, discussed, conversation, engaged, posted, commented
    # Add your steward's name to patterns if needed (see Localization in SKILL.md)
    local pos=$(grep -oiE "(chat|replied|discussed|conversation|talked|engaged|posted|commented|DM|messaged|interaction|connected|reached out|responded|mentioned)" "$file" 2>/dev/null | wc -l) || pos=0
    interaction_signals=$((interaction_signals + pos))
    
    # Negative: isolated, lonely, no response, ignored, silent, alone
    local neg=$(grep -oiE "(isolated|lonely|no response|ignored|silent|alone|nobody|no one replied|disconnected|radio silence)" "$file" 2>/dev/null | wc -l) || neg=0
    isolation_signals=$((isolation_signals + neg))
}

scan_connection_events "$MEMORY_DIR/$TODAY.md"
scan_connection_events "$MEMORY_DIR/$YESTERDAY.md"

# Calculate net connection
net_connection=$((interaction_signals - isolation_signals))

# Calculate event satisfaction
if [[ $isolation_signals -ge 3 ]]; then
    event_sat=0  # Disconnected
elif [[ $net_connection -ge 5 ]]; then
    event_sat=3  # Active connection
elif [[ $net_connection -ge 2 ]]; then
    event_sat=2  # Some connection
elif [[ $interaction_signals -ge 1 ]]; then
    event_sat=1  # Minimal
else
    event_sat=$time_sat  # Default to time-based
fi

smart_satisfaction "$NEED" "$event_sat"
```

### scripts/scan_expression.sh

```shell
#!/bin/bash
# scan_expression.sh - Check creative/expressive output
# Returns: 3=recently expressed, 2=some output, 1=quiet, 0=blocked
# Event-sensitive: creative output, being silenced

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="expression"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

# Get time-based satisfaction
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — expression matters NOW
expression_signals=0
blocked_signals=0

# Scan memory for expression events (word count)
scan_expression_events() {
    local file="$1"
    [[ ! -f "$file" ]] && return
    
    # Positive: wrote, created, posted, journal, articulated, shared thoughts, published
    # Add patterns in your language if needed (see Localization in SKILL.md)
    local pos=$(grep -oiE "(wrote|created|posted|journal|articulated|shared.*thought|published|expressed|drafted|composed|voice note|blog|essay|poem|story|rant)" "$file" 2>/dev/null | wc -l) || pos=0
    expression_signals=$((expression_signals + pos))
    
    # Negative: blocked, can't express, silenced, censored, suppressed
    local neg=$(grep -oiE "(can't express|blocked|silenced|censored|suppressed|shut down|not allowed to say|couldn't say)" "$file" 2>/dev/null | wc -l) || neg=0
    blocked_signals=$((blocked_signals + neg))
}

scan_expression_events "$MEMORY_DIR/$TODAY.md"
scan_expression_events "$MEMORY_DIR/$YESTERDAY.md"

# Check scratchpad/ for recent creative activity (last 24h)
if [[ -d "$WORKSPACE/scratchpad" ]]; then
    recent_scratches=$(find "$WORKSPACE/scratchpad" -type f -mmin -1440 2>/dev/null | wc -l)
    expression_signals=$((expression_signals + recent_scratches))
fi

# Calculate net expression
net=$((expression_signals - blocked_signals))

# Calculate event satisfaction
if [[ $blocked_signals -ge 2 ]]; then
    event_sat=0  # Blocked
elif [[ $net -ge 3 ]]; then
    event_sat=3  # Recently expressed
elif [[ $net -ge 1 ]]; then
    event_sat=2  # Some output
elif [[ $expression_signals -eq 0 ]]; then
    event_sat=$time_sat  # Quiet, use time decay
else
    event_sat=1  # Minimal expression
fi

smart_satisfaction "$NEED" "$event_sat"
```

### scripts/scan_integrity.sh

```shell
#!/bin/bash
# scan_integrity.sh - Check alignment with SOUL.md principles
# Returns: 3=aligned, 2=minor drift, 1=concerning, 0=compromised

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="integrity"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"

# Get time-based satisfaction
time_sat=$(calc_time_satisfaction "$NEED")

# Integrity is primarily time-based (periodic self-check)
# Full integrity scan would require LLM introspection
# For now, trust time decay
echo "$time_sat"
```

### scripts/scan_recognition.sh

```shell
#!/bin/bash
# scan_recognition.sh - Check for external acknowledgment/feedback
# Returns: 3=recent positive feedback, 2=some engagement, 1=ignored, 0=negative feedback
# Event-sensitive: praise, criticism, engagement

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="recognition"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

# Get time-based satisfaction first
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — recognition matters NOW
positive_signals=0
negative_signals=0

# Scan memory for recognition events (word count)
scan_recognition_events() {
    local file="$1"
    [[ ! -f "$file" ]] && return
    
    # Positive: thanks, great work, helpful, appreciated, good job, upvote, proud
    # Add patterns in your language if needed (see Localization in SKILL.md)
    local pos=$(grep -oiE "(thanks|great work|helpful|appreciated|good job|liked|upvote|positive feedback|well done|nice work|proud|excellent|awesome|kudos|recognized|acknowledged)" "$file" 2>/dev/null | wc -l) || pos=0
    positive_signals=$((positive_signals + pos))
    
    # Negative: wrong, bad, unhelpful, mistake, criticism, disappointed
    local neg=$(grep -oiE "(wrong|bad|unhelpful|mistake|criticism|negative feedback|disappointed|not good|terrible|useless|failed you|let.*down)" "$file" 2>/dev/null | wc -l) || neg=0
    negative_signals=$((negative_signals + neg))
}

scan_recognition_events "$MEMORY_DIR/$TODAY.md"
scan_recognition_events "$MEMORY_DIR/$YESTERDAY.md"

# Calculate net recognition
net=$((positive_signals - negative_signals))

# Calculate event satisfaction
if [[ $negative_signals -gt $positive_signals ]] && [[ $negative_signals -gt 2 ]]; then
    event_sat=0  # Net negative feedback
elif [[ $net -ge 3 ]]; then
    event_sat=3  # Good recognition
elif [[ $net -ge 1 ]]; then
    event_sat=2  # Some engagement
elif [[ $positive_signals -eq 0 ]]; then
    event_sat=1  # Ignored/no feedback
else
    event_sat=$time_sat  # Default to time-based
fi

smart_satisfaction "$NEED" "$event_sat"
```

### scripts/scan_security.sh

```shell
#!/bin/bash
# scan_security.sh - Check system stability, backups, and security hygiene
# Returns: 3=secure, 2=minor concerns, 1=issues, 0=compromised
# Event-sensitive: backup events, security concerns, updates

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="security"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

# Get time-based satisfaction
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — security issues should surface immediately
issues=0
positive_signals=0

# Check core files exist
[[ ! -f "$WORKSPACE/SOUL.md" ]] && issues=$((issues + 2))
[[ ! -f "$WORKSPACE/MEMORY.md" ]] && issues=$((issues + 1))
[[ ! -f "$WORKSPACE/AGENTS.md" ]] && issues=$((issues + 1))

# Check for backup indicators (generic)
BACKUP_DIR="${BACKUP_DIR:-}"
if [[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]]; then
    # Check if backup is recent (within 48h)
    recent_backup=$(find "$BACKUP_DIR" -type f -mmin -2880 2>/dev/null | head -1)
    [[ -z "$recent_backup" ]] && issues=$((issues + 1))
fi

# Scan memory for security events (word count)
scan_security_events() {
    local file="$1"
    [[ ! -f "$file" ]] && return
    
    # Positive: backup completed, security check passed, updated, patched
    local pos=$(grep -oiE "(backup completed|backup success|security check|passed audit|updated|patched|secured|vault intact|integrity ok)" "$file" 2>/dev/null | wc -l) || pos=0
    positive_signals=$((positive_signals + pos))
    
    # Negative: backup failed, security issue, compromised, breach, vulnerable
    local neg=$(grep -oiE "(backup failed|security issue|compromised|breach|vulnerable|attack|unauthorized|leaked|exposed|credential.*(stolen|leaked))" "$file" 2>/dev/null | wc -l) || neg=0
    issues=$((issues + neg * 2))  # Security issues weighted heavier
}

scan_security_events "$MEMORY_DIR/$TODAY.md"
scan_security_events "$MEMORY_DIR/$YESTERDAY.md"

# Calculate event satisfaction
if [[ $issues -ge 4 ]]; then
    event_sat=0  # Compromised
elif [[ $issues -ge 2 ]]; then
    event_sat=1  # Issues present
elif [[ $issues -ge 1 ]]; then
    event_sat=2  # Minor concerns
elif [[ $positive_signals -ge 2 ]]; then
    event_sat=3  # Actively maintained
else
    event_sat=$time_sat  # Default to time-based
fi

smart_satisfaction "$NEED" "$event_sat"
```

### scripts/scan_understanding.sh

```shell
#!/bin/bash
# scan_understanding.sh - Check learning and comprehension activity
# Returns: 3=actively learning, 2=some research, 1=stagnant, 0=confused/lost

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/_scan_helper.sh"

NEED="understanding"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/memory"

# Get time-based satisfaction first
time_sat=$(calc_time_satisfaction "$NEED")

# Always check events — confusion can override time satisfaction
# (understanding is event-sensitive: you can be confused RIGHT NOW)
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null)

research_activity=0
confusion_signals=0

# Helper function to scan a memory file
scan_memory_file() {
    local file="$1"
    [ ! -f "$file" ] && return
    
    # Positive: learning, discovery, understanding
    # Add patterns in your language if you keep notes in non-English (see SKILL.md)
    local count
    count=$(grep -oiE "(research|learned|learning|understood|discover|realiz|insight|figured out|makes sense|explored|read article|TIL|today i learned|grasped|clicked|aha|eureka|breakthrough|comprehend|studied|investigat|analyz|examin|documentation|tutorial)" "$file" 2>/dev/null | wc -l) || count=0
    research_activity=$((research_activity + count))
    
    # Negative: confusion, being lost (word count, not line count)
    count=$(grep -oiE "(confused|lost|unclear|don't understand|no idea|stuck|baffled|puzzled|perplexed|bewildered|wtf|makes no sense|doesn't make sense)" "$file" 2>/dev/null | wc -l) || count=0
    confusion_signals=$((confusion_signals + count))
}

# Check today's and yesterday's memory (12h decay spans both)
scan_memory_file "$MEMORY_DIR/$TODAY.md"
scan_memory_file "$MEMORY_DIR/$YESTERDAY.md"

# Check research directory activity (last 12 hours)
if [ -d "$WORKSPACE/research" ]; then
    recent_research=$(find "$WORKSPACE/research" -type f -mmin -720 2>/dev/null | wc -l)
    if [ "$recent_research" -gt 0 ]; then
        research_activity=$((research_activity + recent_research))
    fi
fi

# Calculate event-based score
# Start from time_sat, then events can only make it worse
event_sat=$time_sat

# Confusion directly lowers satisfaction (you're confused RIGHT NOW)
if [ "$confusion_signals" -ge 3 ]; then
    event_sat=0  # Multiple confusion signals = lost
elif [ "$confusion_signals" -ge 1 ]; then
    # Each confusion signal lowers by 1, minimum 1
    penalty=$confusion_signals
    event_sat=$((time_sat - penalty))
    [[ $event_sat -lt 1 ]] && event_sat=1
fi

# Research activity can prevent decay but not override confusion
# (If confused, learning new stuff doesn't help — you need to resolve confusion first)
if [ "$confusion_signals" -eq 0 ]; then
    if [ "$research_activity" -ge 3 ]; then
        [[ $event_sat -lt 3 ]] && event_sat=3
    elif [ "$research_activity" -ge 1 ]; then
        [[ $event_sat -lt 2 ]] && event_sat=2
    fi
fi

echo "$event_sat"
```

### scripts/show-status.sh

```shell
#!/bin/bash
# Turing Pyramid — Show Current Status
# Displays all needs with tension levels

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG_FILE="$SKILL_DIR/assets/needs-config.json"
STATE_FILE="$SKILL_DIR/assets/needs-state.json"

if [[ ! -f "$STATE_FILE" ]]; then
    echo "❌ Not initialized. Run: ./scripts/init.sh"
    exit 1
fi

echo "🔺 Turing Pyramid — Current Status"
echo "==================================="
echo ""

NOW=$(date +%s)

# Process each need and calculate tension
echo "| Need          | Imp | Decay | Hours | Sat | Dep | Tension |"
echo "|---------------|-----|-------|-------|-----|-----|---------|"

needs=$(jq -r '.needs | keys[]' "$CONFIG_FILE")

for need in $needs; do
    importance=$(jq -r ".needs.\"$need\".importance" "$CONFIG_FILE")
    decay_rate=$(jq -r ".needs.\"$need\".decay_rate_hours" "$CONFIG_FILE")
    last_sat=$(jq -r ".needs.\"$need\".last_satisfied" "$STATE_FILE")
    
    if [[ "$last_sat" == "null" || -z "$last_sat" ]]; then
        hours_since="∞"
        satisfaction=0
    else
        last_sat_epoch=$(date -d "$last_sat" +%s 2>/dev/null || echo 0)
        hours_since=$(( (NOW - last_sat_epoch) / 3600 ))
        decay_steps=$(( hours_since / decay_rate ))
        satisfaction=$(( 3 - decay_steps ))
        [[ $satisfaction -lt 0 ]] && satisfaction=0
    fi
    
    deprivation=$(( 3 - satisfaction ))
    tension=$(( importance * deprivation ))
    
    printf "| %-13s | %3d | %5dh | %5s | %3d | %3d | %7d |\n" \
        "$need" "$importance" "$decay_rate" "$hours_since" "$satisfaction" "$deprivation" "$tension"
done | sort -t'|' -k8 -rn

echo ""
echo "Legend: Imp=Importance, Sat=Satisfaction(0-3), Dep=Deprivation, Tension=Imp×Dep"
echo "Higher tension = higher priority"
```

