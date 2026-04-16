---
name: presale-service-bootstrap
description: Scaffold a new presale service foundation (docs/config/plans/readiness) before coding. Use when starting a new presale automation service, rebuilding project context, or preparing reusable one-pass execution artifacts.
---

Create the service foundation before any implementation.

## Execute
1. Create the minimal repo structure: `docs/`, `config/`, `src/`, `tests/`, `prompts/`, `scripts/`.
2. Build canonical context docs from templates.
3. Build at least one implementation plan with gap-check, acceptance scenarios, verification matrix, and summary snapshots.
4. Build one-pass launch docs and readiness checklist.
5. Freeze non-goals and constraints in writing.

## Use deterministic scaffold tool first
Run `tools/new-presale-service.ps1` from this skill pack when possible.

## Then fill definitions
Read and apply:
- `references/workflow.md`
- `references/artifacts.md`

## Required quality gates
- No definitions -> no coding.
- No readiness checklist -> no one-pass launch.
- No verification matrix template in plans -> no implementation approval.

## [Additional Markdown]

### references/artifacts.md

# Required artifacts

## Core docs
- docs/project-context.md
- docs/rules.md
- docs/specs/*.md
- docs/skill-graph/index.md

## Execution docs
- docs/plans/*.md (with gap-check + acceptance + verification matrix)
- docs/launch/codex-one-pass-run.md
- docs/launch/one-pass-readiness-checklist.md

## Core configs
- config/policy_checks.yaml
- config/fact_resolution.yaml
- config/notification_routing.yaml (or routing equivalent)

## Minimal acceptance
- Clear scope/non-goals
- Explicit quality gates
- Reproducible check commands

### references/workflow.md

# Workflow (bootstrap)

1. Capture service objective and strict non-goals.
2. Create context pack (`project-context`, `rules`, key specs, skill-graph entrypoint).
3. Define config-driven governance (`policy_checks`, `fact_resolution`, `routing`).
4. Create implementation plans with step-by-step verification matrix.
5. Add one-pass launch prompt with QA defect loop.
6. Produce readiness checklist with explicit YES/NO decision.

Keep coding blocked until step 6 passes.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dtsiomo",
  "slug": "presale-service-bootstrap",
  "displayName": "Presale Service Bootstrap",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771739034838,
    "commit": "https://github.com/openclaw/skills/commit/21822c9a4b9d60cd732e86534129cd08e20953c7"
  },
  "history": []
}
```

