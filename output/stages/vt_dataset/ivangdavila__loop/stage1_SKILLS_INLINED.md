---
name: Loop
slug: loop
version: 1.0.2
description: Run iterative agent loops until success criteria are met. Controlled autonomous iteration.
changelog: Fixed internal contradiction about Git commits in memory.md
metadata: {"clawdbot":{"emoji":"🔄","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Data Storage

```
~/loop/
├── active.json         # Currently running loops
├── history/            # Completed loop logs
│   └── {loop-id}.json
└── learnings.md        # Cross-loop patterns
```

Create on first use: `mkdir -p ~/loop/history`

## Scope

This skill:
- ✅ Runs iterative attempts toward defined success criteria
- ✅ Logs each iteration with learnings
- ✅ Exits on success, max iterations, or unrecoverable error
- ❌ NEVER makes Git commits automatically
- ❌ NEVER deploys to production
- ❌ NEVER modifies system configuration
- ❌ NEVER runs indefinitely (max 10 iterations hard limit)

## Quick Reference

| Topic | File |
|-------|------|
| Loop examples | `examples.md` |
| Memory between iterations | `memory.md` |

## Core Rules

### 1. Pattern
```
Task + Criteria → Execute → Verify → [Pass? Exit : Retry]
```

### 2. Required Setup
| Element | Required | Example |
|---------|----------|---------|
| Task | Yes | "Fix failing tests" |
| Success criteria | Yes | "All tests pass" |
| Max iterations | Default: 5 | Max: 10 |
| Verify command | Recommended | `npm test` |

### 3. When to Propose
- Task has clear success criteria but uncertain path
- Previous attempt failed but error is fixable
- User says "keep trying until..."

**NOT for:** One-shot tasks, undefined goals, exploratory work

### 4. Each Iteration
1. **Fresh context** — Only carry: task, criteria, count, learnings
2. **Execute** — Attempt the task
3. **Verify** — Check success criteria
4. **Record** — Append to history: what worked, what failed
5. **Decide** — Pass? Exit. Fail? Retry if under limit.

### 5. Stopping Conditions
- ✅ Success criteria met
- ❌ Max iterations reached
- ⚠️ Unrecoverable error (missing dependency, permission denied)

### 6. On Failure
If max reached without success:
- Summarize all attempts
- Identify common failure pattern
- Recommend manual intervention or different approach

### 7. Safety
- Hard limit: 10 iterations maximum
- No destructive actions without explicit per-action approval
- Log everything to ~/loop/history/

## [Additional Markdown]

### examples.md

# Loop Examples

## Fix Failing Tests

```
Task: Fix failing tests
Criteria: `npm test` exits 0
Max: 5

[1] 3 tests failing. Fixed assertion in user.test.ts.
[2] 1 test failing. Fixed mock in api.test.ts.
[3] All tests pass. ✅ Complete.
```

## Optimize Performance

```
Task: Reduce page load time
Criteria: Lighthouse score ≥90
Max: 8

[1] Score 67. Added lazy loading.
[2] Score 78. Compressed images.
[3] Score 85. Code splitting.
[4] Score 92. ✅ Complete.
```

## Creative Iteration

```
Task: Generate logo variations
Criteria: User approves one
Max: 10

[1] 3 options. User: "more minimal"
[2] 3 options. User: "like #2 but bolder"
[3] 2 refinements. User: "perfect" ✅
```

### memory.md

# Memory Between Iterations

## What to Persist

Stored in ~/loop/history/{loop-id}.json:
- **learnings** — Append-only log: what tried, what happened, what to try next
- **progress** — Structured state for complex multi-step tasks
- **iteration_count** — Current iteration number

## What NOT to Persist

- Full conversation history (context bloat)
- Failed code attempts (noise)
- Intermediate debugging output

## Storage Location

All loop data stored in ~/loop/:
- active.json — Currently running loops
- history/{id}.json — Completed loop logs
- learnings.md — Cross-loop patterns (optional)

## Cost Awareness

Loops multiply cost. Before starting:
- Estimate tokens per iteration
- Confirm with user if >10 iterations likely
- Consider if approach should change rather than iterate

## Safety Note

This skill does NOT:
- Make Git commits automatically
- Persist data outside ~/loop/
- Modify files without explicit task approval


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "loop",
  "displayName": "Loop",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771249069363,
    "commit": "https://github.com/openclaw/skills/commit/6993dd9fff3b406c289989101ad7d6874fddadc7"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770833943168,
      "commit": "https://github.com/openclaw/skills/commit/6f99e01093b46ca98a56e67f24354e522d838a0e"
    }
  ]
}
```

