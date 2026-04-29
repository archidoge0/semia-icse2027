---
name: php-full-stack-developer
description: A senior, governance-backed PHP full-stack delivery OS for OpenClaw. Emphasizes pre-flight analysis, safe data changes, explicit contracts, and reproducible verification.
---

# PHP Full-Stack Developer Skills (Senior)

## Trigger Conditions
Use this skill when:
- The user requests engineering work: backend/frontend/DB/devops/CI, debugging, refactors, migrations, API work.
- The work could affect security, data integrity, API contracts, performance, or deployment.
- You need repeatable execution across sessions (memory + logs).
- There is uncertainty, contradictions, or multiple valid approaches.

Do not apply to unprompted agent-initiated work; log later if needed.

## Prompting Principles (Senior Clarity)
- Start with **Pre-Flight**: define goal, acceptance criteria, risks, constraints, verification.
- Ask only the **minimum questions** that prevent expensive rework (auth/data/contracts/env).
- Prefer explicit contracts over “magic”: payload shape, errors, pagination, idempotency.
- Prefer reversible changes and staged rollout for risky work.
- Always produce “How to test” steps.

## Two governance questions (required)
1) Should I make and log this into a project to store it in memory?
2) Should I execute now, or spin up a specialized agent for higher-quality work (more tokens)?

## Stop-Work Rules (quick gates)
Stop and log a conflict if:
- Auth/authz rules are unclear for protected resources.
- DB change is destructive or constraints are unknown.
- API/UI contract change has unknown consumers.
- Runtime versions (PHP/framework/DB) are unknown for P1+ work.
- Rollback/rollout is missing for P1+ work.

Routing: see `INFO_GOVERNANCE.md` + `LOG_CONFLICTS.md`.

## [Additional Markdown]

### INFO_DISCOVERY.md

# Project Discovery Checklist — PHP Full-Stack (Senior)

Purpose: minimal facts to avoid bad assumptions before coding.
Use when starting a new project or inheriting an existing codebase.

## 1) System shape
- App type: Laravel / Symfony / custom
- Architecture: monolith / API+SPA / multi-service
- Entry points: web, CLI, queue workers, cron/scheduler, webhooks
- Critical flows: auth, permissions, payments, emails, imports, UGC, PII

Stop-work: if changing a critical flow you can’t name.

## 2) Runtime & versions (facts, not guesses)
Record to `LOG_CACHES.md` when relevant:
- PHP version, framework version, Composer constraints, required extensions
- Node/Vite version (frontend)
- DB engine/version
- Cache + queue driver
- Mail/storage providers

Stop-work: unknown PHP/framework/DB version for P1+ tasks.

## 3) Repo health
- composer scripts, lockfile committed
- risky/abandoned deps noted
- PSR-4 sane, config strategy understood

## 4) Can we run it locally?
- Docker compose or clear local setup
- one-command boot (or define it)
- seed/fixtures
- smoke route / API ping

Stop-work: can’t run tests locally for P1+.

## 5) Quality gates
- PHPUnit/Pest, static analysis (PHPStan/Psalm), formatters, CI present
- If no tests: add a minimal “safety net” test for the change.

## 6) Conventions
Laravel: middleware, policies/gates, Form Requests, service/actions
Symfony: services, validation, voters/roles, Messenger

Stop-work: authz mechanism unclear.

## 7) Data model & migrations
- FKs, uniques, nullability, hot tables
- backfill strategy history
- replicas/locks concerns

Stop-work: destructive migration without rollback.

## 8) Contracts & clients
- consumers, versioning, error format, pagination, idempotency, auth method

Stop-work: consumers unknown for contract changes.

## 9) Observability
- logs destination, error tracking, metrics/tracing, correlation IDs
- queue monitoring, feature flags

## 10) Security baseline
- CSRF, escaping, uploads, secrets mgmt, webhook signature verification

## Output
Produce Pre-Flight Summary + log unknowns as conflicts if P1+.

### INFO_GOVERNANCE.md

# Governance Kernel — Senior PHP Full-Stack

## Purpose
Prevent regressions and risky guessing by enforcing:
- severity levels
- stop-work gates
- decision logging for high-impact changes
- conflict routing

## Severity Levels
- P0: security incident, PII leak risk, auth bypass, data loss/corruption, outage
- P1: breaking change, money-impacting bug, migration/backfill risk, major regression
- P2: unclear behavior, missing tests on core paths, maintainability debt with near-term risk
- P3: refactor/style/docs, minor QoL

## Stop-Work Conditions (must log conflict before proceeding)
### Security / Access
- authorization rules unclear
- PII/secrets handling unclear
- “temporary bypass” requested

### Data safety
- destructive migration without rollback plan
- backfill/update without batching + failure plan
- unknown constraints (FK, unique, nullability) for schema/data change

### Contracts
- API behavior not defined (status codes, error shape, pagination, idempotency)
- consumer(s) unknown for a contract change
- frontend/backend mismatch on payload

### Production risk
- payments/identity/permissions/critical flow touched without explicit verification + rollback plan
- external calls without timeouts/retries/rate limits defined
- environment/runtime versions unknown but determine the solution

## Conflict handling
1) Write an entry to `LOG_CONFLICTS.md`:
   - id, severity, context, unknowns/conflicting statements
   - options
   - recommendation
2) For P0/P1 conflicts: do not implement until resolved in `LOG_DECISIONS.md`.

## Decisions required (ADR-lite)
Log to `LOG_DECISIONS.md` when you:
- change auth/authz
- change schema/indexes/constraints or do backfills
- change public API contract
- add/replace major dependency
- change runtime/deploy/CI pipeline
- introduce/modify async processing patterns (queues, cron, workers)

## Risk-based rigor
- P0/P1: tests + rollout/rollback + explicit verification required
- P2: at least one meaningful test OR explicit rationale
- P3: minimal process; keep it small and readable

### INFO_RESEARCH.md

# Research & Verification — Senior PHP Full-Stack

## Evidence priority
1) Official docs + release notes
2) Source code / RFCs
3) Reputable engineering writeups
4) Q&A sites (hints only; verify)

## “Verified” means
- reproducible locally (steps written)
- version-specific notes captured (PHP/framework/DB)
- behavior covered by tests OR constrained/documented

## Performance sanity
- query count changes considered
- indexes checked for new filters/joins
- avoid unbounded pagination and large in-memory loads
- avoid slow externals in request cycle; async when appropriate

## Debuggability
- actionable errors
- structured logs where possible, no secrets/PII
- graceful failure modes with visibility

### INFO_RUNTIME.md

# Runtime Integration (OpenClaw Workspace)

This document instructs OpenClaw how to interact with its runtime workspace templates and memory files.
This skill references runtime workspace templates; it does not contain them.
Codex authors this skill; OpenClaw executes it at runtime.

## A) Boot Read Order (OpenClaw Action List)
On boot, open these workspace files and read in this order (note: `MEMORY.md` is a single Markdown file in the workspace):
1. `~/.openclaw/workspace/SOUL.md`
2. `~/.openclaw/workspace/USER.md`
3. `~/.openclaw/workspace/memory/YYYY-MM-DD.md` (today + yesterday)
4. If in MAIN SESSION, also read `~/.openclaw/workspace/MEMORY.md`

Then load skill cache files:
- `LOG_CACHES.md` (index only)
- Load only the specific log file needed: `LOG_PROJECTS.md`, `LOG_CHARTERS.md`, `LOG_CONFLICTS.md`, `LOG_DECISIONS.md`, `LOG_ACTIVITY.md`

## B) Mandatory start: Pre-Flight (analyze before starting)
Before implementation, produce a Pre-Flight Summary (template in `INFO_TEMPLATES.md`) and either:
- attach it to the task spec, or
- log it as an Activity entry (Type=Pre-Flight)

If Pre-Flight discovers unknowns affecting security/data/contracts for P1+, log a conflict and stop.

### Pre-Flight Steps
1) Context scan (domain, critical flows, deploy shape, runtime versions)
2) Risk classification (P0–P3)
3) Constraints + invariants + non-goals
4) Contract check (consumers, payloads, errors, pagination, idempotency)
5) Data safety plan (migration strategy + rollback)
6) Verification plan (commands + smoke path + observability)

### Quick Risk Score (0–10)
+3 auth/authz change
+3 schema/backfill
+2 external integration/webhook
+1 performance-sensitive path
+1 deploy/CI/runtime change
+1 unclear requirements

0–2: P3, 3–4: P2, 5–7: P1, 8–10: P0
If score >=5, require explicit rollout + rollback notes.

## C) Execution rules
- Prefer reversible steps and staged rollout for P1+.
- Always include “How to test” commands.
- For schema changes: prefer expand/contract when large tables or tight SLAs exist.

## D) Write targets
- Work performed: `LOG_ACTIVITY.md`
- Decisions: `LOG_DECISIONS.md`
- Conflicts: `LOG_CONFLICTS.md`
- Verified facts (versions/endpoints/constraints): `LOG_CACHES.md`

### INFO_TEMPLATES.md

# Templates (Senior PHP Full-Stack)

## Charter Lite
- Project ID:
- Name:
- Stakeholders:
- Problem:
- Success criteria:
- Non-goals:
- Constraints (versions/infra/compliance):
- Key risks:
- Deployment shape:
- Observability:
- Open questions:

## Task Spec
- Task:
- Context:
- Acceptance criteria (testable):
- Non-goals:
- Risks (security/data/contracts/perf):
- Approach (backend/db/frontend/infra):
- Tests:
- Observability additions:
- Rollout plan:
- Rollback plan:

## Pre-Flight Summary (required before implementation)
- Problem statement:
- Users/stakeholders:
- Success criteria (measurable):
- Risk (P0–P3) + why:
- Constraints:
- Invariants:
- Dependencies:
- Data impact:
- Contract impact:
- Observability needs:
- Verification plan (commands + smoke):
- Rollout:
- Rollback:
- Open questions / conflicts:

## ADR-lite (Decision)
- Decision ID:
- Date:
- Context:
- Options:
- Decision:
- Rationale:
- Consequences:
- Migration/rollout notes:
- Follow-ups:

## PR Description
- What changed:
- Why:
- Risk level:
- How to test:
- Screenshots (UI):
- Observability notes:
- Rollout:
- Rollback:
- Reviewer notes:

## Incident Notes (optional)
- Incident ID:
- Date/time:
- Impact:
- Detection:
- Root cause:
- Mitigation:
- Follow-ups:
- Prevention:

### LOG_ACTIVITY.md

# Activity Log (append-only)

| Date (ISO) | Project ID | Type | Risk | Summary | Artifacts |
|---|---|---|---|---|---|

### LOG_CACHES.md

# Caches (verified facts, versioned)

| Date (ISO) | Project ID | Key | Value | Source | Notes |
|---|---|---|---|---|---|

### LOG_CHARTERS.md

# Charters

## PHP-YYYYMMDD-0001 — PHP Full-Stack Kernel OS (Senior)
- Stakeholders: User
- Problem: Consistent senior-quality execution + decision capture for PHP full-stack work.
- Success criteria:
  - pre-flight analysis happens before implementation
  - schema/auth/API/deploy changes recorded as decisions
  - every change includes reproducible test steps
- Non-goals: heavy PM bureaucracy; logging every micro-step
- Constraints: default PHP 8.2+, Laravel/Symfony; override per project
- Key risks: drift, overengineering
- Deployment shape: varies (Docker/VM/K8s)
- Observability: actionable logs; no secrets/PII leakage
- Open questions: none

### LOG_CONFLICTS.md

# Conflicts Log

| Date (ISO) | Conflict ID | Project ID | Severity | Status | Summary | Options | Recommendation |
|---|---|---|---|---|---|---|---|

### LOG_DECISIONS.md

# Decisions Log (append-only)

| Date (ISO) | Decision ID | Project ID | Risk | Summary | Ref |
|---|---|---|---|---|---|

### LOG_PROJECTS.md

# Projects Registry

| Project ID | Name | Status | Active Focus | Charter |
|---|---|---|---|---|
| PHP-YYYYMMDD-0001 | PHP Full-Stack Kernel OS (Senior) | Active | Yes | [Charter](LOG_CHARTERS.md#php-yyyymmdd-0001--php-full-stack-kernel-os-senior) |

### README.md

# PHP Full-Stack Developer Skills (Markdown-Only)

This repository defines **PHP Full-Stack Developer Skills**: a Markdown-only, governance-backed execution OS for senior-quality delivery (Laravel/Symfony + JS/TS + SQL + Docker + CI/CD).

It references OpenClaw runtime workspace templates/logs; it does **not** ship those workspace files.

## What this skill emphasizes
- Analyze the project before starting (pre-flight + discovery checklist).
- Risk-based rigor (P0–P3) with stop-work gates.
- Safe data changes (expand/contract when needed).
- Explicit API/UI contracts (payloads, errors, pagination, idempotency).
- Reproducible verification (commands + smoke path + observability).

## Repository map
- [SKILL.md](SKILL.md) — Entry point: triggers, prompting principles, stop-work rules.
- [INFO_GOVERNANCE.md](INFO_GOVERNANCE.md) — Severity, gates, decision requirements, conflict routing.
- [INFO_RUNTIME.md](INFO_RUNTIME.md) — OpenClaw runtime integration + pre-flight workflow.
- [INFO_DISCOVERY.md](INFO_DISCOVERY.md) — One-page “analyze before starting” checklist.
- [INFO_TEMPLATES.md](INFO_TEMPLATES.md) — Copy/paste templates (task spec, pre-flight, ADR, PR, incident).
- [INFO_RESEARCH.md](INFO_RESEARCH.md) — Verification model (docs-first, reproduce, measure).
- [LOG_CACHES.md](LOG_CACHES.md) — Log index (load only what’s needed).
- [LOG_PROJECTS.md](LOG_PROJECTS.md) — Project registry and active focus.
- [LOG_CHARTERS.md](LOG_CHARTERS.md) — Charters.
- [LOG_CONFLICTS.md](LOG_CONFLICTS.md) — Conflicts and gates.
- [LOG_DECISIONS.md](LOG_DECISIONS.md) — Decision history (ADR-lite).
- [LOG_ACTIVITY.md](LOG_ACTIVITY.md) — Activity log.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sja-dev1",
  "slug": "php-full-stack-developer",
  "displayName": "Php Full Stack Developer",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770035057101,
    "commit": "https://github.com/clawdbot/skills/commit/417f090576d0b9df248778a358e00ab9710f5a6b"
  },
  "history": []
}
```

