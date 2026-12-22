---
name: jarvis-db-query-doctor-01
description: Diagnose slow SQL and rewrite queries for safer performance. Use when handling development work that needs repeatable steps, quality gates, and practical outputs.
---

# Jarvis Db Query Doctor 01

Deliver a concrete, reusable workflow for development tasks.

## Inputs
- Desired outcome and deadline
- Constraints (time, tools, risk tolerance)
- Available artifacts (code, docs, screenshots, logs)

## Playbook
1. Define success and failure criteria in measurable terms.
2. Build a smallest-valid execution path before scaling effort.
3. Execute in checkpoints; record evidence at each checkpoint.
4. Apply quality gates before finalizing recommendations.
5. Return implementation-ready outputs and next actions.

## Quality Gates
- Evidence-backed claims only.
- Explicit assumptions and tradeoffs.
- Reversible changes preferred for risky operations.
- Clear owner + ETA for each next step.
- Include a fallback if the primary plan fails.

## Output Format
- Situation summary (5 lines max)
- Top findings (ranked by impact)
- Action plan (today / this week)
- Risks + mitigations
- Exact checklist or commands where useful

## Example prompts
- "Use this skill to turn my messy notes into a production-ready plan."
- "Run this skill and give me a risk-first action sequence with acceptance checks."

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xammarie",
  "slug": "jarvis-db-query-doctor-01",
  "displayName": "Jarvis Db Query Doctor 01",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771353069923,
    "commit": "https://github.com/openclaw/skills/commit/c2d1acca6a6ca869e0e5c741fa0f209e9f3ee4e7"
  },
  "history": []
}
```

