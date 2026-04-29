---
name: presale-one-pass-orchestrator
description: Run or supervise a one-pass Codex implementation with preflight gates, stepwise plan execution, and strict QA defect loop. Use when executing approved presale plans end-to-end in one controlled run.
---

Run one-pass only after readiness is explicitly approved.

## Preflight
1. Validate all mandatory docs/configs from `project-context`.
2. Validate readiness checklist decision = YES.
3. Validate no open review comments.
4. Stop immediately on any failed gate.

## Execution protocol
1. Follow plan steps in order.
2. After each step, update plan `verification matrix` and `mid-summary`.
3. Keep scope locked; reject out-of-scope additions.

## QA defect loop (mandatory)
Apply process from `references/qa-defect-loop.md`.

## Completion
1. Ensure final summaries exist in all plan files.
2. Produce changed files + reproducible check commands.
3. List risks/debts and open questions.

## [Additional Markdown]

### references/qa-defect-loop.md

# QA Defect Loop

For each plan step:
1. Run the mapped check command from verification matrix.
2. If check fails:
   - mark step BLOCKED in mid-summary,
   - capture defect details (step, command, error, probable cause),
   - fix implementation,
   - re-run the same check.
3. Move to next step only after PASS.

Rules:
- No verification evidence -> no done.
- If preferred test runner is unavailable, use fallback (e.g., unittest) and record it explicitly.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dtsiomo",
  "slug": "presale-one-pass-orchestrator",
  "displayName": "Presale One-pass Orchestrator",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771739037636,
    "commit": "https://github.com/openclaw/skills/commit/d97d0d499120be996e16f1c7d67bdc5a2a65241c"
  },
  "history": []
}
```

