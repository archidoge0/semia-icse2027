---
name: presale-regulation-auditor
description: Audit regulation freshness and update policy-driven controls without hardcoding. Use when checking if sales/process regulations are outdated, inconsistent with operations, or need config-level updates.
---

Audit regulations as a repeatable config-driven workflow.

## Execute
1. Collect current regulation sources and version dates.
2. Compare each rule against active operational behavior and incidents.
3. Detect stale, conflicting, or non-executable rules.
4. Translate approved changes into config proposals (`policy_checks`, `fact_resolution`, routing impacts).
5. Produce a change report with risk class and rollout recommendation.

## Required output
- Staleness matrix (rule -> status -> evidence).
- Proposed config diffs.
- Backward-compatibility notes.

## Reference
Use `references/regulation-check-workflow.md` for step-by-step audit structure.

## [Additional Markdown]

### references/regulation-check-workflow.md

# Regulation Check Workflow

## Inputs
- Current regulations/procedures
- Incident and exception history
- Existing policy configs

## Steps
1. Build rule inventory (id, owner, last update, enforcement path).
2. Score each rule:
   - актуален,
   - частично устарел,
   - устарел,
   - конфликтует.
3. Map each non-actual rule to one of actions:
   - config update,
   - doc update,
   - process retraining,
   - code change (only if config cannot express it).
4. Create rollout plan with low-risk first.

## Output format
- rule_id
- status
- evidence
- proposed action
- target file
- rollout risk


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dtsiomo",
  "slug": "presale-regulation-auditor",
  "displayName": "Presale Regulation Auditor",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771739040273,
    "commit": "https://github.com/openclaw/skills/commit/7f65460c571f6d8d3785bd97a1102b5241a476a1"
  },
  "history": []
}
```

