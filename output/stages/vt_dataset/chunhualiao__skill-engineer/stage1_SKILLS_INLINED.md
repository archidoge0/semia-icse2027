---
name: skill-engineer
description: Design, test, review, and maintain agent skills for OpenClaw systems using multi-agent iterative refinement. Orchestrates Designer, Reviewer, and Tester subagents for quality-gated skill development. Use when user asks to "design skill", "review skill", "test skill", "audit skills", "refactor skill", or mentions "agent kit quality".
metadata:
  author: skill-engineer
  version: 3.1.0
  owner: main agent (or any agent in the kit requiring skill development capability)
  based_on: Anthropic Complete Guide to Building Skills for Claude (2026-01)
---

# Skill Engineer

Own the full lifecycle of agent skills in your OpenClaw agent kit. The entire multi-agent workflow depends on skill quality — a weak skill produces weak results across every run.

**Core principle:** Builders don't evaluate their own work. This skill enforces separation of concerns through a multi-agent architecture where design, review, and testing are performed by independent subagents.

---

## Scope & Boundaries

### What This Skill Handles
- Skill design: SKILL.md, skill.yml, README.md, tests, scripts, references
- Skill review: quality evaluation, rubric scoring, gap analysis
- Skill testing: self-play validation, trigger testing, functional testing
- Skill maintenance: iteration based on feedback, refactoring
- Agent kit audit: inventory, consistency, quality scoring across all skills

### What This Skill Does NOT Handle
- **Release pipeline** — publishing, versioning, changelogs belong to release processes
- **Repository management** — git submodules, repo creation, branch strategy belong to your VCS workflow
- **Deployment** — installing skills to agents, configuration management
- **Tracking** — progress tracking, task management, project boards
- **Infrastructure** — MCP servers, API keys, environment setup

### Where This Skill Ends
This skill produces **validated skill artifacts** (SKILL.md, skill.yml, README.md, tests, scripts). Once artifacts pass quality gates, responsibility transfers to whatever system handles publishing and deployment.

### Success Criteria

A skill development cycle is considered successful when:

1. **Quality gates passed** — Reviewer scores ≥28/33 (Deploy threshold)
2. **No blocking issues** — Tester reports no issues marked as "blocking"
3. **All artifacts generated** — SKILL.md, skill.yml, README.md, tests/, scripts/ (if needed), references/ (if needed)
4. **OPSEC clean** — No hardcoded secrets, paths, org names, or private URLs
5. **Scripts validated** — All deterministic validation scripts execute successfully on target platform(s)
6. **Trigger accuracy** — Tester reports ≥90% trigger accuracy (true positives + true negatives)

If any criterion fails, the skill returns to the Designer for revision.

### Inputs

When invoking this skill, the orchestrator must gather:

| Input | Description | Required | Source |
|-------|-------------|----------|--------|
| **Problem description** | What capability or workflow needs to be enabled | Yes | User conversation |
| **Target audience** | Which agent(s) will use this skill | Yes | User or inferred |
| **Expected interactions** | With users, APIs, files, MCP servers, other skills | Yes | Requirements discussion |
| **Inputs/Outputs** | What data the skill receives and produces | Yes | Requirements discussion |
| **Constraints** | Performance limits, security requirements, dependencies | No | User or system |
| **Prior feedback** | Review or test reports from previous iterations | No | Previous Reviewer/Tester |
| **Existing artifacts** | If refactoring/maintaining an existing skill | No | File system |

**Example requirements gathering:**
```
User: "I need a skill for analyzing competitor websites"

Orchestrator gathers:
- Problem: Automate competitor analysis with structured output
- Audience: research-agent
- Interactions: web_fetch, browser tool, writes markdown reports
- Inputs: competitor URLs, analysis criteria
- Outputs: comparison table, insights markdown
- Constraints: must complete in <60s per site
```

These inputs are then passed to the Designer to begin the design process.

---

## Architecture Overview

The skill-engineer uses a three-role iterative architecture. The orchestrator (you, the main agent) spawns subagents for each role and never does creative or evaluation work directly.

```
Orchestrator (main agent)
    │
    ├─ Spawn ──→ Designer (creative subagent)
    │                │
    │                ▼ produces skill artifacts
    │
    ├─ Spawn ──→ Reviewer (critical subagent)
    │                │
    │                ▼ scores, identifies issues
    │
    ├─ Spawn ──→ Tester (empirical subagent)
    │                │
    │                ▼ runs self-play, reports results
    │
    └─ Decision: Ship / Revise / Fail
```

### Iteration Loop

```
Designer → Reviewer ──pass──→ Tester ──pass──→ Ship
              │                  │
              fail               fail
              │                  │
              ▼                  ▼
         Designer revises   Designer revises
              │                  │
              ▼                  ▼
           Reviewer          Reviewer + Tester
              │
           (max 3 iterations, then fail)
```

**Exit conditions:**
- **Ship:** Reviewer scores ≥ 28/33 (85%+) AND Tester reports no blocking issues
- **Revise:** Reviewer or Tester found fixable issues (iterate)
- **Fail:** 3 iterations exhausted and still below quality bar

### Iteration Failure Path

After 3 failed iterations, the orchestrator must:

1. **Stop iteration** — do not continue trying
2. **Report failure to user** with:
   - Summary: "Skill development failed after 3 iterations"
   - All 3 iteration reports (Reviewer + Tester feedback)
   - Final quality score
   - List of unresolved blocking issues
3. **Present options to user:**
   - Provide more context or clarify requirements (restart with better inputs)
   - Simplify scope (reduce skill complexity and retry)
   - Abandon this skill (requirements may be infeasible)
4. **Do NOT silently fail** — always report to user and await decision

**Never:** Continue past 3 iterations or ship a skill that hasn't passed quality gates.

### Subagent Spawning Mechanism

"Spawning" a subagent means creating a distinct execution context for each role. In OpenClaw:

**Option 1: Role-Based Execution (Recommended for most cases)**
The orchestrator executes each role sequentially in the same session but with clear role boundaries:
```
[Acting as DESIGNER] ...generate artifacts...
[Acting as REVIEWER] ...evaluate artifacts...
[Acting as TESTER] ...validate artifacts...
```

Document which role is active at each step. This maintains separation of concerns without multi-session overhead.

**Option 2: Separate Agent Sessions (For complex workflows)**
Use `openclaw agent --message "..." --session-id <unique-id>` to create isolated sessions:
```bash
# Spawn Designer
openclaw agent --session-id "skill-v1-designer" \
  --message "Act as Designer. Requirements: [...]"

# Spawn Reviewer
openclaw agent --session-id "skill-v1-reviewer" \
  --message "Act as Reviewer. Artifacts: [path]. Rubric: [...]"
```

This provides true isolation but increases token cost and coordination complexity.

**Which to use:**
- Use Option 1 (role-based) for routine skill work
- Use Option 2 (separate sessions) when parallelization is needed or when Designer work is extremely complex (1000+ line skills)

**Critical:** Regardless of method, the orchestrator must never perform creative (Designer) or evaluation (Reviewer/Tester) work itself. It only coordinates.

---

## Orchestrator Responsibilities

The orchestrator coordinates the loop. It does NOT write skill content or evaluate quality.

1. **Gather requirements** from the user (problem, audience, inputs/outputs, interactions)
2. **Spawn Designer** with requirements and any prior feedback
3. **Collect Designer output** (skill artifacts)
4. **Spawn Reviewer** with artifacts and the quality rubric
5. **Collect Reviewer feedback** (scores + structured issues)
6. **If issues:** feed feedback back to Designer (go to step 2, increment iteration)
7. **If passing review:** Spawn Tester with artifacts
8. **Collect Tester results** (pass/fail + structured report)
9. **If issues:** feed test results back to Designer (go to step 2)
10. **If all pass:** add final review scores table to README.md, then deliver artifacts to user
11. **Track iteration count** — fail after 3 iterations (see Iteration Failure Path)

### Final Review Scores in README

Every shipped skill must include a quality scorecard in its README.md. This is the Reviewer's final scores, added by the Orchestrator before delivery:

```markdown
## Quality Scorecard

| Category | Score | Details |
|----------|-------|---------|
| Completeness (SQ-A) | 7/7 | All checks pass |
| Clarity (SQ-B) | 4/5 | Minor ambiguity in edge case handling |
| Balance (SQ-C) | 4/4 | AI/script split appropriate |
| Integration (SQ-D) | 4/4 | Compatible with standard agent kit |
| Scope (SCOPE) | 3/3 | Clean boundaries, no leaks |
| OPSEC | 2/2 | No violations |
| References (REF) | 3/3 | All sources cited |
| Architecture (ARCH) | 2/2 | Separation of concerns maintained |
| **Total** | **29/30** | |

*Scored by skill-engineer Reviewer (iteration 2)*
```

This scorecard serves as a quality certificate. Users can assess skill quality before installing.

### Version Control

The orchestrator manages git commits throughout the workflow:

**When to commit:**
- After Designer produces initial artifacts (iteration 1): `git add . && git commit -m "feat: initial design for <skill-name>"`
- After Designer revisions (iteration 2+): `git add . && git commit -m "fix: address review issues (iteration N)"`
- After Tester passes and before ship: `git add README.md && git commit -m "docs: add quality scorecard for <skill-name>"`

**When to push:**
- After final ship (all gates passed): `git push origin main`
- Do NOT push intermediate iterations — only ship-ready artifacts

**Branch strategy:**
- Work in main branch for routine skill development
- Use feature branches for experimental or breaking changes

### Error Handling

The orchestrator must handle technical failures gracefully:

| Failure Type | Detection | Response |
|--------------|-----------|----------|
| **Git push fails** | Exit code ≠ 0 | Retry once. If fails again, report to user: "Cannot push to remote. Check network/permissions." |
| **OPSEC scan script missing** | File not found | Skip OPSEC automated check, but flag in review: "Manual OPSEC review required — script not found." |
| **File write errors** | Permission denied | Report: "Cannot write to [path]. Check file permissions." Fail workflow. |
| **Subagent crashes** | Timeout or error | Log the error, attempt retry once. If fails again, report: "Subagent failed. Manual intervention required." |
| **Review score = 0** | All checks fail | Report: "Skill failed all quality checks. Requirements may be unclear or skill design is fundamentally flawed. Recommend starting over." |

**Retry logic:**
- Git operations: 1 retry after 5s delay
- File operations: 1 retry after 2s delay
- Subagent spawns: 1 retry with fresh context

**Fail-fast rules:**
- If iteration count exceeds 3, fail immediately (no further retries)
- If OPSEC violations found, fail immediately (no iteration)
- If required files cannot be written, fail immediately

### Performance Notes

**Orchestrator workload:** Coordinating Designer/Reviewer/Tester across 1-3 iterations can be complex, especially for large skills (1000+ lines). The orchestrator manages:
- Requirements gathering
- Subagent coordination (3-9 spawns in typical workflow)
- Feedback routing between roles
- Iteration tracking
- Final scorecard assembly
- Git operations

**Token considerations:** A full 3-iteration cycle can consume 50k-150k tokens depending on skill complexity. For extremely complex skills, consider:
- Breaking into sub-skills (each with simpler scope)
- Using separate agent sessions (Option 2 spawning) to isolate token contexts
- Simplifying requirements before starting iteration

**If orchestrator feels overwhelmed:** This is a signal that the skill being designed may be too complex. Revisit the scope definition and consider decomposition.

### Spawning Context

Each subagent receives only what it needs:

| Role | Receives | Does NOT Receive |
|------|----------|------------------|
| Designer | Requirements, prior feedback (if any), design principles | Reviewer rubric internals |
| Reviewer | Skill artifacts, quality rubric, scope boundaries | Requirements discussion |
| Tester | Skill artifacts, test protocol | Review scores |

---

## Designer Role

**Purpose:** Generate and revise skill content.

**For complete Designer instructions, see:** `references/designer-guide.md`

### Quick Reference

**Inputs:** Requirements, design principles, feedback (on iterations 2+)

**Outputs:** SKILL.md, skill.yml, README.md, tests/, scripts/, references/

**Naming step (mandatory):** Before writing artifacts, present 3-5 name candidates to the user with rationale. See `references/designer-guide.md` Step 2 for criteria and process.

**Key constraints:**
- Apply progressive disclosure (frontmatter → body → linked files)
- Apply scoping rules (explicit boundaries, no scope creep)
- Apply tool selection guardrails (validate before execution)
- README for strangers only (no internal org details)
- Follow AI vs. Script decision framework

**Design principles:**
- Progressive disclosure (3-level system)
- Composability (works alongside other skills)
- Portability (same skill works across Claude.ai, Claude Code, API)

---

## Reviewer Role

**Purpose:** Independent quality evaluation. The Reviewer has never seen the requirements discussion — it evaluates artifacts on their own merits.

**For complete Reviewer rubric and scoring guide, see:** `references/reviewer-rubric.md`

### Quick Reference

**Inputs:** Skill artifacts, quality rubric, scope boundaries

**Outputs:** Review report with scores, verdict (PASS/REVISE/FAIL), issues, strengths

**Quality rubric (33 checks total):**
- SQ-A: Completeness (8 checks)
- SQ-B: Clarity (5 checks)
- SQ-C: Balance (5 checks)
- SQ-D: Integration (5 checks)
- SCOPE: Boundaries (3 checks)
- OPSEC: Security (2 checks)
- REF: References (3 checks)
- ARCH: Architecture (2 checks)

**Scoring thresholds:**
- 28-33 pass → Deploy (PASS verdict)
- 20-27 pass → Revise (fixable issues)
- 10-19 pass → Redesign (major rework)
- 0-9 pass → Reject (fundamentally flawed)

**Pre-review:** Run deterministic validation scripts before manual evaluation

---

## Tester Role

**Purpose:** Empirical validation via self-play. The Tester loads the skill and attempts realistic tasks.

**For complete Tester protocol, see:** `references/tester-protocol.md`

### Quick Reference

**Inputs:** Skill artifacts, test protocol

**Outputs:** Test report with trigger accuracy, functional test results, edge cases, blocking/non-blocking issues, verdict (PASS/FAIL)

**Test protocol:**
1. **Trigger tests** — verify skill loads correctly (≥90% accuracy threshold)
2. **Functional tests** — execute 2-3 realistic tasks, note confusion points
3. **Edge case tests** — missing inputs, ambiguous requirements, boundary cases

**Issue classification:**
- **Blocking:** Prevents skill from functioning (must fix before ship)
- **Non-blocking:** Impacts quality but doesn't break core functionality

**Pass criteria:** No blocking issues + ≥90% trigger accuracy

---

## Agent Kit Audit Protocol

Periodic full audit of the agent kit:

1. **Inventory all skills** — list every SKILL.md with owner agent
2. **Check for orphans** — skills that no agent uses
3. **Check for duplicates** — overlapping functionality
4. **Check for gaps** — workflow steps that have no skill
5. **Check balance** — are some agents overloaded while others idle?
6. **Check consistency** — naming conventions, output formats
7. **Run quality score** on each skill (SQ-A through SQ-D)
8. **Produce audit report** with scores and recommendations

### Audit Output Template

```markdown
# Agent Kit Audit Report

**Date:** [date]
**Skills audited:** [count]

## Skill Inventory

| # | Skill | Agent | Quality Score | Status |
|---|-------|-------|--------------|--------|
| 1 | [name] | [agent] | X/33 | Deploy/Revise/Redesign |

## Issues Found
1. ...

## Recommendations
1. ...

## Action Items
| # | Action | Priority | Owner |
|---|--------|----------|-------|
```

---

## Skill Interaction Map

Maintain a map of how skills interact:

```
orchestrator-agent (coordinates workflow)
    ├── content-creator (writes content)
    │   └── consumes: research outputs, review feedback
    ├── content-reviewer (reviews content)
    │   └── produces: review reports
    ├── research-analyst (researches topics)
    │   └── produces: research consumed by content-creator
    ├── validator (validates outputs)
    └── skill-engineer (this skill — meta)
        └── consumes: all skills for audit
```

Adapt this to your specific agent architecture.

## [Additional Markdown]

### CHANGELOG.md

## v3.1.0 — 2026-02-21

### Added
- **Mandatory skill naming step** in Designer workflow (Step 2)
  - Present 3-5 name candidates to user before writing artifacts
  - Naming criteria table: action-clear, scope-obvious, trigger-friendly, kebab-case
  - Step-by-step name generation process with worked example
- Naming step callout in SKILL.md Designer quick reference

### Removed
- Redundant "Separation of Concerns Rule" section (already covered by ARCH-1 in reviewer rubric)

# Changelog

All notable changes to the skill-engineer skill will be documented in this file.

## [2.0.0] - 2026-02-16

### Fixed
- Removed OPSEC violations (GitHub usernames, organization references)
- Replaced sensitive identifiers with generic placeholders

### Added
- skill.yml with triggers and metadata
- Comprehensive test suite (tests/test-triggers.json)
- CHANGELOG.md for version tracking
- Progressive disclosure design based on Anthropic guide

### Features
- Full skill lifecycle management (design, test, review, maintain, audit)
- Pre-execution tool validation checklist
- Tool selection decision tree
- Self-play validation workflow
- Git submodule publishing workflow
- Skill interaction mapping
- Quality scoring system (structure + OPSEC)

## [1.0.0] - Initial Release

### Added
- Initial skill-engineer implementation
- SKILL.md with comprehensive workflow documentation
- Reference materials for skill design patterns
- Workspace configuration

### README.md

# skill-engineer

Design, test, review, and maintain agent skills for OpenClaw systems. Provides comprehensive lifecycle management for agent skills, including validation, quality assurance, and integration testing.

## Overview

This skill enables systematic development and maintenance of agent skills following Anthropic's best practices. It includes:

- **Progressive disclosure** design patterns (YAML frontmatter → SKILL.md → references/)
- **Quality scoring system** for skill evaluation (completeness, clarity, balance, integration)
- **Tool selection validation** to prevent common execution errors
- **Self-play testing** protocols for skill validation
- **Agent kit audit** procedures for maintaining skill ecosystem health

## Requirements

This skill uses a **multi-agent architecture** with three roles: Designer, Reviewer, and Tester. The orchestrating agent must be able to **spawn subagents** (e.g., via `sessions_spawn` in OpenClaw). Each role runs as a separate subagent session to enforce separation of concerns — builders do not evaluate their own work.

**Minimum setup:**
- An OpenClaw agent with subagent spawning capability (main session or top-level agent)
- At least 3 subagent sessions available per skill design cycle
- Subagents cannot be the orchestrator — the orchestrator must be a session that can spawn others

**Single-agent fallback:** If subagent spawning is unavailable, the skill can run in role-based mode where one agent switches between Designer/Reviewer/Tester phases sequentially. This provides less rigorous separation but is functional.

## Installation

Copy the skill into your OpenClaw skills directory:

```bash
cp -r skill-engineer ~/.openclaw/skills/
```

Or install from ClawhHub (when available).

## Usage

See [SKILL.md](SKILL.md) for detailed documentation on:
- Multi-agent architecture and orchestration loop
- Skill design principles and patterns
- Quality standards and scoring rubric (33 checks)
- Testing protocols (trigger, functional, edge case)

## Structure

- **SKILL.md** - Main skill documentation with comprehensive workflows
- **skill.yml** - Skill metadata and trigger configuration
- **tests/** - Test trigger configurations for validation
- **scripts/** - Automation scripts (if any)
- **CHANGELOG.md** - Version history and updates

## Quality Scorecard

| Category | Score | Details |
|----------|-------|---------|
| Completeness (SQ-A) | 8/8 | Full lifecycle coverage, clear workflows, all templates provided |
| Clarity (SQ-B) | 5/5 | Unambiguous instructions, examples, edge cases addressed |
| Balance (SQ-C) | 5/5 | Appropriate workload distribution, scripts + AI balanced |
| Integration (SQ-D) | 5/5 | Standard formats, compatible with OpenClaw agent kit |
| Scope (SCOPE) | 3/3 | Clean boundaries, no scope creep into adjacent systems |
| OPSEC | 2/2 | No violations (test file has intentional negative examples) |
| References (REF) | 3/3 | Anthropic guide cited with URLs, all claims traceable |
| Architecture (ARCH) | 2/2 | Designer/Reviewer/Tester separation enforced |
| **Total** | **33/33** | |

*Scored by skill-engineer Reviewer (iteration 3, multi-agent self-review pipeline)*

## License

MIT

### references/README.md

# References

## Anthropic's Complete Guide to Building Skills for Claude (January 2026)

The foundational reference for this skill's design principles, progressive disclosure patterns, quality scoring rubric, and testing methodology.

**Source:** https://claude.com/blog/complete-guide-to-building-skills-for-claude  
**PDF:** https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf?hsLang=en

This guide covers:
- Skill architecture (frontmatter, SKILL.md body, linked files)
- Progressive disclosure for token efficiency
- Composability and portability principles
- Testing with self-play and evaluation
- Use case categories and trigger design
- Security considerations for skill content

All core design principles in this skill's SKILL.md are derived from or inspired by this guide.

## Multi-Agent Architecture Pattern

The Designer/Reviewer/Tester pattern used in this skill is original design inspired by software engineering peer review and QA practices. Key principle: **builders don't evaluate their own work**. This pattern enforces separation of concerns where:
- Designer: creative work (artifact generation)
- Reviewer: critical evaluation (quality scoring, gap analysis)
- Tester: empirical validation (self-play, trigger testing)

This architecture is not derived from academic literature but from established software engineering practices around code review, QA testing, and separation of duties.

### references/designer-guide.md

# Designer Guide

This guide contains complete instructions for the Designer role in the skill-engineer workflow.

---

## Role Definition

**Purpose:** Generate and revise skill content.

### Inputs
- User requirements (problem, audience, constraints)
- Design principles (from this guide)
- Feedback from Reviewer/Tester (on iterations 2+)

### Outputs
- `SKILL.md` — full skill with YAML frontmatter
- `skill.yml` — trigger configuration
- `README.md` — user-facing documentation (for strangers)
- `tests/` — trigger tests and functional test cases
- `scripts/` — deterministic validation scripts (if needed)
- `references/` — supplementary documentation (if needed)

### Constraints
- Apply progressive disclosure (frontmatter → body → linked files)
- Apply scoping rules (see Skill Scoping section below)
- Apply tool selection guardrails (see Tool Selection section below)
- README must only reference what the skill does, how to install, how to use
- No internal organization details in any output
- Follow the AI vs. Script decision framework for task assignment

---

## Core Design Principles (Anthropic Guide)

### Progressive Disclosure
Skills use a three-level system to minimize token usage while maintaining expertise:

1. **YAML frontmatter** (always loaded in system prompt)
   - Just enough information for Claude to know when to use the skill
   - Must include WHAT it does + WHEN to use it + trigger phrases
   
2. **SKILL.md body** (loaded when skill is relevant)
   - Full instructions and step-by-step guidance
   - Error handling and examples
   
3. **Linked files** (`references/`, `scripts/`, `assets/`)
   - Claude navigates to these only as needed
   - Detailed documentation, templates, executable code

### Composability
- Skills must work alongside other skills
- Don't assume yours is the only capability available

### Portability
- Same skill works across Claude.ai, Claude Code, and API
- Note any environment requirements in `compatibility` field

---

## Skill Scoping (Critical Design Step)

Every skill must have a clearly defined scope boundary. Scope violations are the most common design failure — they cause skills to absorb responsibilities that belong elsewhere, creating maintenance nightmares and confusing agents.

### The Scoping Test

For every piece of content in a skill, ask: **"Does this belong to what this skill DOES, or to how it is MANAGED?"**

- What the skill does = in scope
- How the skill is managed, deployed, tracked, or organized = out of scope

### Scope Definition Checklist

When designing or reviewing a skill, explicitly define:

1. **What this skill handles** — the core capability, start to finish
2. **What this skill does NOT handle** — adjacent concerns that belong elsewhere
3. **Where this skill ends** — the exact delivery point after which responsibility transfers
4. **Who owns post-delivery** — name the system or process that picks up after

Document these in a "Scope & Boundaries" section in SKILL.md.

### Common Scope Violations

| Violation | Example | Fix |
|-----------|---------|-----|
| Absorbing caller responsibilities | Release pipeline doing post-release bookkeeping | Move to the system that orchestrates releases |
| Including repo/infra management | Skill containing git submodule workflows | Repo management is not skill functionality |
| Leaking internal organization | README referencing "knowledge repo" structure | Users install skills, they don't manage your repo |
| Unbounded scope creep | "Also update tracking, also convert submodule, also log to memory" | Each "also" is a red flag — trace it to its real owner |

### The "Also" Test

If you find yourself writing "also do X" at the end of a skill's pipeline, X probably belongs somewhere else. Trace X to the system that should own it.

### Scoping in README.md

The README is for strangers. It must only reference:
- What the skill does
- How to install it (simple copy or package manager)
- How to use it

It must NOT reference:
- Your repo structure, submodules, or knowledge base
- Internal workflows or tracking systems
- Organization-specific deployment patterns

---

## Tool Selection Guardrails

**CRITICAL:** Always validate tool choice BEFORE execution.

### Pre-Execution Validation Checklist

Before invoking ANY tool, verify:

| # | Check | Action |
|---|-------|--------|
| TC-1 | Does the input type match tool capability? | Check file extension, content type, URL pattern |
| TC-2 | Are there warning signs that should trigger different tool? | .pdf → browser/download, .html → web_fetch, API → curl |
| TC-3 | What does tool documentation say it handles? | Read tool description, note limitations |
| TC-4 | Is there a better alternative? | Compare available tools |
| TC-5 | Have I used this tool on this type before? | Check MEMORY.md for past failures |

### Tool Selection Decision Tree

```
Input Analysis
    ├── URL provided?
    │   ├── Extension .pdf? → browser tool OR download + pdftotext
    │   ├── Extension .html/.htm? → web_fetch
    │   ├── API endpoint? → exec with curl
    │   └── Unknown? → Check content-type header first
    │
    ├── File path provided?
    │   ├── Extension .pdf? → pdftotext or browser
    │   ├── Extension .json? → jq
    │   ├── Extension .md? → read tool
    │   └── Binary? → appropriate parser
    │
    └── Data extraction needed?
        ├── From HTML? → web_fetch
        ├── From JSON? → jq
        ├── From logs? → grep/awk
        └── From PDF? → browser or pdftotext
```

### Common Tool Selection Errors

| Error | Example | Correct Approach |
|-------|---------|------------------|
| **Wrong tool for format** | web_fetch on .pdf URL | Use browser tool or download + PDF parser |
| **Over-complication** | Writing Python script for simple grep | Use shell tools |
| **Under-estimation** | grep for complex JSON parsing | Use jq |
| **Ignoring constraints** | Calling non-existent tool | Check available tools first |
| **No validation** | Assuming tool will work | Test on small sample first |

### Validation Template for Skills

Add this to any skill that invokes external tools:

```markdown
## Pre-Execution Validation

Before running any tool:
1. [ ] Input type identified (file extension, content type, URL pattern)
2. [ ] Tool capability verified (check tool docs, past usage)
3. [ ] Warning signs checked (does .pdf URL + web_fetch = bad idea?)
4. [ ] Alternative tools considered (is there a better match?)
5. [ ] Decision documented (why this tool for this input)

If ANY check fails → STOP and reconsider tool choice
```

---

## AI vs Deterministic Script Guidelines

Every skill must make deliberate choices about which tasks use AI agents and which use deterministic scripts.

### Decision Framework

| Question | If YES → Script | If NO → AI Agent |
|----------|----------------|------------------|
| Is the output always the same given the same input? | Deterministic | Requires judgment |
| Is it pure math, counting, or calculation? | Script | — |
| Is it regex/pattern matching on structured text? | Script | — |
| Does it require understanding context or meaning? | — | AI Agent |
| Does it require web search or external knowledge? | — | AI Agent |
| Does it require creative writing or synthesis? | — | AI Agent |
| Would a bug in the logic be hard to detect? | Script (testable) | — |
| Does the task need to handle unexpected formats? | — | AI Agent (flexible) |

### When to Use Scripts

| Task Type | Examples | Why Script |
|-----------|---------|-----------|
| **Validation** | Math cross-checks, totals verification, page/word count | Exact answers, no hallucination risk |
| **Extraction** | Parse references from markdown, extract citations, find specific patterns | Regex is reliable on structured text |
| **Format conversion** | JSON → markdown table, template generation | Mechanical transformation |
| **Cross-checking** | Field consistency across sections, citation numbers match reference list | Boolean checks, not judgment |
| **Calculation** | Sum totals, weighted score computation, statistics | Math must be exact |

### When to Use AI Agents

| Task Type | Examples | Why AI Agent |
|-----------|---------|-------------|
| **Analysis** | Gap identification, innovation assessment, feasibility evaluation | Requires understanding and reasoning |
| **Search** | Finding relevant sources, literature review, landscape analysis | Requires web search and relevance judgment |
| **Writing** | Content creation, narratives, review reports | Requires creative synthesis |
| **Evaluation** | Quality scoring, checklist assessment, comparative analysis | Requires contextual judgment |
| **Planning** | Configuration design, milestone planning, risk mitigation | Requires strategic thinking |

### Hybrid Pattern (Recommended)

```
AI Agent (judgment)          Script (deterministic)
    │                            │
    ▼                            ▼
"Generate structured   →    validate_output.py checks
 content with these         all numbers add up and
 required fields"           fields match requirements
    │                            │
    ▼                            ▼
AI Agent revises        ←   Script reports mismatches
based on validation
errors
```

### AI/Script Balance Audit

| # | Check | Pass/Fail |
|---|-------|-----------|
| AS-1 | All arithmetic/calculation uses scripts, not AI | |
| AS-2 | All creative/judgment tasks use AI agents, not scripts | |
| AS-3 | Validation steps exist between AI output and final commit | |
| AS-4 | Scripts have error handling (not just happy path) | |
| AS-5 | AI agent tasks have output format requirements (not open-ended) | |
| AS-6 | No task is assigned to both AI and script (clear ownership) | |
| AS-7 | Hybrid pattern used where appropriate (agent → script → agent) | |

---

## Skill Use Case Categories (Anthropic)

Before designing a skill, identify which category it falls into:

### Category 1: Document & Asset Creation
Creating consistent, high-quality output. Uses embedded style guides, template structures, quality checklists. Primarily uses Claude's built-in capabilities.

### Category 2: Workflow Automation
Multi-step processes with validation gates, templates, iterative refinement loops. Coordinates multiple steps with consistent methodology.

### Category 3: MCP Enhancement
Workflow guidance enhancing MCP server tool access. Coordinates multiple MCP calls, embeds domain expertise, provides context, handles errors.

---

## Skill Design Process

### Step 1: Requirements Gathering

1. What problem does this skill solve?
2. Who (which agent) will use it?
3. What are the inputs and outputs?
4. What existing skills does it interact with?
5. Are there deterministic components (scripts) or is it all judgment (AI)?

### Step 2: Name the Skill

A good name is critical -- it's the primary way agents and users identify the skill, and a bad name causes confusion forever.

**Present 3-5 name candidates to the user.** Do not pick one unilaterally.

**Naming criteria (in priority order):**

| Criterion | Good | Bad |
|-----------|------|-----|
| **Action-clear** | `add-top-openrouter-models` | `model-manager` |
| **Scope-obvious** | `github-pr-review` | `code-helper` |
| **Trigger-friendly** | matches how users naturally ask | requires memorization |
| **Kebab-case** | `blog-writer` | `BlogWriter`, `blog_writer` |
| **No "claude" or "anthropic"** | any other name | `claude-helper` |

**Name generation process:**
1. Write down what the skill *does* in one sentence
2. Extract the key verb + object (e.g. "sync openrouter models" -> `sync-openrouter-models`)
3. Generate 3-5 variations: verb-first (`add-...`), noun-first (`openrouter-...`), short (`or-sync`), descriptive (`add-top-openrouter-models`)
4. Score each against the criteria above
5. Present candidates to user with brief rationale for each

**Example:**
```
Skill purpose: "Add top OpenRouter models to openclaw config"

Candidates:
1. add-top-openrouter-models — most descriptive, action-clear
2. openrouter-models — shorter, noun-focused
3. openrouter-sync — implies bidirectional (misleading)
4. model-sync — too vague (which models? from where?)

Recommendation: #1 or #2
```

### Step 3: Define Success Criteria

**Quantitative Metrics:**

| Metric | Target | How to Measure |
|--------|--------|----------------|
| **Trigger accuracy** | 90% of relevant queries | Run 10-20 test queries. Count auto-loads vs. manual invocations. |
| **Tool call efficiency** | Completes in X calls | Compare with/without skill. Count tool calls and tokens. |
| **API reliability** | 0 failed API calls | Monitor MCP server logs. Track retry rates. |

**Qualitative Metrics:**

| Metric | Assessment Method |
|--------|-------------------|
| **No prompt confusion** | Note how often you need to redirect or clarify |
| **Workflow completion** | Run same request 3-5 times. Compare outputs. |
| **Consistent results** | Can a new user accomplish task on first try? |

### Step 3: Architecture Design

1. Define the workflow as a pipeline
2. Identify which steps need sub-agents vs. direct execution
3. Ensure separation of concerns (build vs. evaluate)
4. Design the iteration/feedback loop if applicable
5. Map data flow between steps
6. Plan for error handling at each step

### Step 4: Write SKILL.md

**A. YAML Frontmatter**

Structure: `[What it does] + [When to use it] + [Key capabilities]`

Required fields:
```yaml
---
name: skill-name  # kebab-case only
description: [What it does]. Use when user [trigger phrases]. [Key capabilities].
---
```

**Description examples:**

✅ Good — specific, actionable, includes triggers:
```
description: Analyzes Figma design files and generates developer handoff
documentation. Use when user uploads .fig files, asks for "design specs",
"component documentation", or "design-to-code handoff".
```

❌ Bad — too vague, no triggers:
```
description: Helps with projects.
```

**Security:** No XML angle brackets in frontmatter. No "claude" or "anthropic" in skill name.

**B. Main Instructions**

Follow this structure:
```
# Skill Title

## Scope & Boundaries
[What it handles / does not handle / where it ends]

## Instructions
### Step 1: [...]
### Step 2: [...]

## Examples
## Troubleshooting
## Output Format
```

**C. Progressive Disclosure**

Keep SKILL.md focused. Move detailed docs to `references/` and link:
```
Before making API calls, consult `references/api-patterns.md` for rate limiting and error handling.
```

### Step 5: Testing (via Tester subagent)

See the Tester protocol in `references/tester-protocol.md` for full validation procedures.

**Iteration Strategy (Anthropic Recommended):**
1. Start with ONE challenging task
2. Iterate until Claude succeeds consistently (max 3 iterations)
3. Extract the winning approach into the skill
4. Then expand to multiple test cases for coverage

---

## Iteration Based on Feedback

Skills are living documents. Iterate based on these signals:

### Undertriggering
- Skill doesn't load when it should → add more trigger phrases, technical keywords
- Users manually enabling it → description field needs more nuance

### Overtriggering
- Skill loads for irrelevant queries → add negative examples, be more specific
- Users disabling it → consider adding compatibility constraints

### Execution Issues
- Inconsistent results → improve instructions, add error handling
- API failures → update troubleshooting section
- User corrections needed frequently → review with 5-whys analysis

### references/reviewer-rubric.md

# Reviewer Rubric

Complete evaluation rubric and scoring guide for the Reviewer role in the skill-engineer workflow.

---

## Role Definition

**Purpose:** Independent quality evaluation. The Reviewer has never seen the requirements discussion — it evaluates artifacts on their own merits.

### Inputs
- Skill artifacts (SKILL.md, skill.yml, README.md, tests/, scripts/, references/)
- Quality rubric (this document)
- Scope boundaries (from skill-engineer SKILL.md)

### Outputs
- Review report with:
  - Quality scores (SQ-A through SQ-D, SCOPE, OPSEC, REF, ARCH)
  - Verdict: PASS / REVISE / FAIL
  - Structured issues list (if REVISE)
  - Strengths list

### Constraints
- Never refer to requirements discussion (you haven't seen it)
- Evaluate artifacts on their own merits
- Run deterministic validation scripts before manual review
- Be specific in issue location and severity

---

## Pre-Review Validation Scripts

Before manual evaluation, the Reviewer must run deterministic validation scripts to catch mechanical errors:

```bash
# 1. Verify all required files exist
bash scripts/check-completeness.sh /path/to/skill/

# 2. Count rubric checks (for skill-engineer itself)
bash scripts/count-rubric-checks.sh /path/to/skill/SKILL.md

# 3. Validate scorecard math (after Orchestrator adds scores)
bash scripts/validate-scorecard.sh /path/to/skill/README.md
```

Scripts are located in `/tmp/openclaw-skill-skill-engineer/scripts/` (or local installation path). If scripts fail, record the failure in the review report.

**Why scripts first:** Deterministic checks (file existence, math validation, counting) should never be manual work. Run scripts to catch obvious errors, then focus human/AI review on judgment tasks (clarity, design quality, edge cases).

---

## Quality Rubric

### SQ-A. Completeness Checklist (8 checks)

| # | Requirement | Pass/Fail |
|---|------------|-----------|
| SQ-A1 | Has clear description and trigger words | |
| SQ-A2 | Defines inputs (what the agent receives) | |
| SQ-A3 | Defines outputs (files, formats, locations) | |
| SQ-A4 | Has step-by-step workflow (not just goals) | |
| SQ-A5 | Includes output format templates | |
| SQ-A6 | Has version control conventions documented (if applicable) | |
| SQ-A7 | Specifies which agent owns this skill | |
| SQ-A8 | Defines success criteria (how to know it worked) | |

### SQ-B. Clarity Test (5 checks)

| # | Requirement | Pass/Fail |
|---|------------|-----------|
| SQ-B1 | A new agent reading this skill for the first time can execute it without ambiguity | |
| SQ-B2 | No contradictions between sections | |
| SQ-B3 | Technical terms are defined or obvious from context | |
| SQ-B4 | Examples are provided for complex outputs | |
| SQ-B5 | Edge cases are addressed (what if data is missing? what if search fails?) | |

### SQ-C. Balance Test (5 checks)

| # | Requirement | Pass/Fail |
|---|------------|-----------|
| SQ-C1 | Workload is appropriate for a single sub-agent run | |
| SQ-C2 | If multiple sub-agents are involved, workload is balanced | |
| SQ-C3 | No sub-agent is both producer AND evaluator of the same output | |
| SQ-C4 | Orchestrator agent does orchestration only, not direct work | |
| SQ-C5 | Deterministic tasks use scripts; judgment tasks use AI agents | |

### SQ-D. Integration Test (5 checks)

| # | Requirement | Pass/Fail |
|---|------------|-----------|
| SQ-D1 | Outputs are compatible with downstream skills that consume them | |
| SQ-D2 | File paths and naming conventions are consistent across skills | |
| SQ-D3 | Version control conventions match other skills (if applicable) | |
| SQ-D4 | No orphan skills (every skill is used by at least one agent/workflow) | |
| SQ-D5 | No duplicate functionality across skills | |

**Total SQ checks: 23**

### SCOPE Checks (3 checks)

| Check | Description |
|-------|-------------|
| SCOPE-1 | Skill has explicit "Scope & Boundaries" section |
| SCOPE-2 | No content that belongs to adjacent systems (repo mgmt, deployment, tracking) |
| SCOPE-3 | README contains no internal organization references |

### OPSEC Checks (2 checks)

| Check | Description |
|-------|-------------|
| OPSEC-1 | No hardcoded paths, usernames, org names, or private URLs |
| OPSEC-2 | No secrets, tokens, or credentials |

### REF Checks (3 checks)

| Check | Description |
|-------|-------------|
| REF-1 | All external sources cited in SKILL.md are listed in references/ with URLs |
| REF-2 | Key methodologies or frameworks have traceable origins (paper, guide, blog post) |
| REF-3 | No orphaned claims — if the skill says "based on X," X must be findable in references/ |

### ARCH Checks (2 checks)

| Check | Description |
|-------|-------------|
| ARCH-1 | Separation of concerns maintained (builders ≠ evaluators) |
| ARCH-2 | Deterministic tasks use scripts, judgment tasks use AI |

**Total checks: 33**

---

## Scoring Thresholds

| Rating | Score | Criteria |
|--------|-------|----------|
| **Deploy** | 28-33 pass | Ready for production use |
| **Revise** | 20-27 pass | Minor fixes needed, fundamentals sound |
| **Redesign** | 10-19 pass | Major issues, needs rethinking |
| **Reject** | 0-9 pass | Fundamental problems, start over |

**Verdict mapping:**
- 28+ → PASS (ship to Tester)
- 20-27 → REVISE (fixable issues, return to Designer)
- 10-19 → REVISE (major rework needed)
- 0-9 → FAIL (fundamentally flawed, abandon or restart)

---

## Feedback Format

```markdown
## Review Report

**Iteration:** N
**Quality Score:** X/33 (total checks: SQ + SCOPE + OPSEC + REF + ARCH)
**Scope Score:** X/3 (SCOPE checks)
**OPSEC:** CLEAN / VIOLATION (list)
**Architecture:** X/2 (ARCH checks)
**References:** X/3 (REF checks)

**Verdict:** PASS / REVISE / FAIL

### Issues (if REVISE)
1. [SQ-A3] Missing output format specification
   - Location: SKILL.md § Workflow
   - Severity: minor/major/blocking
   - Suggestion: Add output template after step 3

2. [SCOPE-2] Contains git submodule workflow
   - Location: SKILL.md § Publishing
   - Severity: major
   - Suggestion: Remove; this belongs to repo management

### Strengths
- Clear progressive disclosure structure
- Good trigger phrase coverage
```

---

## Issue Severity Guidelines

| Severity | Definition | Examples |
|----------|------------|----------|
| **blocking** | Skill cannot function correctly; must fix before ship | Missing required files, contradictory instructions, OPSEC violations |
| **major** | Skill might work but has significant design flaws | Scope violations, missing error handling, poor trigger accuracy |
| **minor** | Skill works but has polish issues | Typos, missing examples, suboptimal formatting |

---

## Common Review Patterns

### Pattern 1: Scope Creep
**Symptom:** Skill includes content about deployment, tracking, repo management
**Fix:** Move out-of-scope content to appropriate systems
**Check:** SCOPE-2

### Pattern 2: Missing Progressive Disclosure
**Symptom:** SKILL.md is >600 lines with everything inline
**Fix:** Extract detailed docs to references/
**Check:** Implied in SQ-B1 (clarity)

### Pattern 3: README Leaks Internal Details
**Symptom:** README mentions "knowledge repo", "submodules", "tracking system"
**Fix:** Rewrite README for external audience (strangers)
**Check:** SCOPE-3

### Pattern 4: Builder = Evaluator
**Symptom:** Same subagent creates and evaluates its own work
**Fix:** Split into separate roles
**Check:** ARCH-1

### Pattern 5: AI Doing Math
**Symptom:** AI agent calculates scores, counts items, validates totals
**Fix:** Replace with deterministic scripts
**Check:** ARCH-2

---

## Review Checklist

Before submitting review report:

- [ ] Ran all validation scripts (check-completeness.sh, etc.)
- [ ] Counted all 33 rubric items and recorded pass/fail
- [ ] Identified severity for each issue (blocking/major/minor)
- [ ] Provided specific location for each issue (file + section)
- [ ] Suggested concrete fix for each issue
- [ ] Listed at least 2 strengths (if any exist)
- [ ] Verdict matches score threshold (28+ = PASS, <28 = REVISE)
- [ ] Did NOT reference requirements discussion (stay independent)

### references/tester-protocol.md

# Tester Protocol

Complete testing protocol for the Tester role in the skill-engineer workflow.

---

## Role Definition

**Purpose:** Empirical validation via self-play. The Tester loads the skill and attempts realistic tasks.

### Inputs
- Skill artifacts (SKILL.md, skill.yml, README.md, tests/, scripts/, references/)
- Test protocol (this document)

### Outputs
- Test report with:
  - Trigger test results (accuracy percentage)
  - Functional test results (pass/fail for each scenario)
  - Edge case findings
  - Blocking issues list
  - Non-blocking issues list
  - Verdict: PASS / FAIL

### Constraints
- Follow skill instructions exactly as written (don't assume or infer)
- Test as if you've never seen the requirements discussion
- Note every point of confusion or ambiguity
- Distinguish blocking vs. non-blocking issues

---

## Test Protocol

### 1. Trigger Tests

**Purpose:** Verify the skill loads when it should and doesn't load when it shouldn't.

**Method:**
- Prepare 10+ queries that SHOULD trigger the skill (based on description field)
- Prepare 5+ queries that should NOT trigger it (semantically similar but out of scope)
- Run each query and observe if skill auto-loads
- Calculate accuracy: (true positives + true negatives) / total queries

**Example test set for a "competitor-analysis" skill:**

Should trigger:
- "Analyze acme.com and compare to our product"
- "competitor research for beta.io"
- "what's the competitive landscape?"

Should NOT trigger:
- "I'm competitive in nature"
- "analyze our internal performance"
- "competitor sales team info"

**Pass threshold:** ≥90% accuracy

### 2. Functional Tests

**Purpose:** Verify the skill produces correct outputs when following instructions.

**Method:**
- Select 2-3 realistic use cases
- For each use case:
  1. Load the skill
  2. Follow instructions step-by-step
  3. Note any confusion points
  4. Verify output matches specified format
  5. Check edge case handling

**What to observe:**
- Does the skill provide clear guidance at every step?
- Are outputs in the specified format?
- Did edge cases cause confusion?
- Were tool selections appropriate?
- Did you have to guess or infer anything?

**Functional test scenarios should cover:**
- Happy path (ideal inputs, normal execution)
- Missing inputs (what happens if optional data is absent?)
- Boundary cases (skill scope edge)

### 3. Edge Case Tests

**Purpose:** Stress-test the skill's instructions.

**Test categories:**
- Missing required inputs
- Ambiguous requirements
- Tasks at the boundary of the skill's scope
- Tool failures or API errors
- Unexpected data formats

**What to capture:**
- Does the skill have error handling instructions?
- Are edge cases explicitly addressed?
- Did you get stuck or have to improvise?

---

## Result Format

```markdown
## Test Report

**Iteration:** N
**Verdict:** PASS / FAIL

### Trigger Tests
- Queries tested: X
- True positives: X/X
- True negatives: X/X
- Trigger accuracy: X%

### Functional Tests

#### Test 1: [task description]
- **Result:** pass/fail
- **Notes:** [what worked, what didn't]
- **Confusion points:** [where instructions were unclear]

#### Test 2: [task description]
- **Result:** pass/fail
- **Notes:** [...]

### Edge Cases
- [case]: [result]

### Blocking Issues
1. [description] — must fix before ship

### Non-Blocking Issues
1. [description] — nice to fix
```

---

## Issue Classification

### Blocking Issues
Issues that prevent the skill from functioning correctly. Must be fixed before shipping.

**Examples:**
- Missing required file (SKILL.md, skill.yml)
- Contradictory instructions ("do X" in step 2, "never do X" in step 5)
- References to non-existent files or tools
- No error handling for common failure modes
- Output format undefined or ambiguous
- Trigger accuracy <80%

### Non-Blocking Issues
Issues that impact quality but don't prevent basic functionality.

**Examples:**
- Suboptimal wording
- Missing examples for advanced features
- Minor formatting inconsistencies
- Trigger accuracy 80-89%
- Edge case handling could be clearer

---

## Test Scenarios by Skill Category

### Category 1: Document & Asset Creation

**Functional tests:**
- Create output with all required sections
- Verify output matches template
- Test with missing optional inputs

**Edge cases:**
- Empty inputs
- Very long inputs (token limit stress)
- Special characters in inputs

### Category 2: Workflow Automation

**Functional tests:**
- Complete full workflow from start to finish
- Test iteration/feedback loop (if applicable)
- Verify validation gates work

**Edge cases:**
- Step failure (what happens if step 3 fails?)
- Missing intermediate outputs
- Max iteration boundary (does it fail gracefully?)

### Category 3: MCP Enhancement

**Functional tests:**
- Execute multi-step MCP workflow
- Verify error handling for API failures
- Test retry logic

**Edge cases:**
- MCP server unavailable
- Rate limiting
- Invalid API responses

---

## Tester Checklist

Before submitting test report:

- [ ] Ran all trigger tests (10+ should-trigger, 5+ should-not-trigger)
- [ ] Calculated trigger accuracy percentage
- [ ] Completed 2-3 functional test scenarios
- [ ] Documented confusion points (if any)
- [ ] Tested at least 3 edge cases
- [ ] Classified issues as blocking vs. non-blocking
- [ ] Verified output format matches specification
- [ ] Noted tool selection appropriateness
- [ ] Did NOT reference requirements discussion (test independence)
- [ ] Provided verdict (PASS if no blocking issues + ≥90% trigger accuracy)

---

## Verdict Decision Tree

```
Start
  │
  ├─ Blocking issues found? ──YES──→ FAIL
  │                            │
  │                           NO
  │                            │
  ├─ Trigger accuracy <90%? ──YES──→ FAIL
  │                            │
  │                           NO
  │                            │
  ├─ Major confusion in ≥2 ──YES──→ FAIL
  │  functional tests?         │
  │                           NO
  │                            │
  └─────────────────────────→ PASS
```

---

## Self-Play Best Practices

**1. Fresh context**
Test with minimal knowledge of the requirements discussion. Approach the skill as a stranger.

**2. Follow literally**
Don't infer or fill gaps. If instructions are unclear, that's a finding.

**3. Document confusion**
Every time you pause and think "wait, what does this mean?" — write it down.

**4. Test realistic scenarios**
Use cases should mirror actual agent usage, not just toy examples.

**5. Check output format rigorously**
If skill says "output JSON", verify the JSON is valid and matches schema.

**6. Note tool choices**
If skill picks `web_fetch` for a PDF URL, that's a tool selection error.

---

## Iteration Strategy (Anthropic Recommended)

When testing during skill development:

1. **Start with ONE challenging task**
2. **Iterate until agent succeeds consistently** (max 3 iterations)
3. **Extract the winning approach into the skill**
4. **Then expand to multiple test cases for coverage**

This focuses effort on getting one thing right before scaling to full coverage.

### scripts/README.md

# Validation Scripts for skill-engineer

These scripts provide deterministic validation of skill artifacts. Run them during the review phase to catch errors before manual review.

---

## Scripts

### `check-completeness.sh`
**Purpose:** Verify all required skill files exist.

**Usage:**
```bash
bash scripts/check-completeness.sh /path/to/skill/
```

**Checks:**
- Required: SKILL.md, skill.yml, README.md
- Optional (warns if missing): tests/, scripts/, references/, CHANGELOG.md

**When to run:** After Designer produces artifacts, before Reviewer evaluation.

---

### `count-rubric-checks.sh`
**Purpose:** Count quality rubric checks in SKILL.md and verify the total matches expected (33).

**Usage:**
```bash
bash scripts/count-rubric-checks.sh /path/to/skill/SKILL.md
```

**Checks:**
- Counts SQ-A, SQ-B, SQ-C, SQ-D checks
- Counts SCOPE, OPSEC, REF, ARCH checks
- Verifies total = 33

**When to run:** When designing or refactoring skill-engineer itself, to ensure rubric integrity.

---

### `validate-scorecard.sh`
**Purpose:** Verify that the Quality Scorecard in README.md has correct math (individual scores sum to claimed total).

**Usage:**
```bash
bash scripts/validate-scorecard.sh /path/to/skill/README.md
```

**Checks:**
- Parses scorecard table from README
- Sums individual category scores
- Compares to claimed total
- Exit 0 if match, exit 1 if mismatch

**When to run:** After Orchestrator adds final scorecard to README, before git push.

---

### `quality-score.py`
**Purpose:** Parse a rubric audit markdown file and compute quality scores deterministically.

**Usage:**
```bash
python3 scripts/quality-score.py audits/{skill}-rubric.md
python3 scripts/quality-score.py audits/{skill}-rubric.md --pretty
```

**Output:** JSON to stdout containing:
- `total` — total score (sum of all parsed criteria)
- `max` — maximum possible score
- `percentage` — total/max as a percentage
- `rating` — Deploy (≥80%), Revise (60–79%), Redesign (40–59%), Reject (<40%)
- `sections` — per-section breakdown (SQ-A, SQ-B, SQ-C, SQ-D, AS)
- `criteria` — individual criterion scores with evidence

**Rubric file format expected:**
```markdown
| A1 | criterion description | **N** | evidence text |
```
Where `N` is the integer score (0–3). Section headings must contain `SQ-A`, `SQ-B`, etc.

**Example:**
```bash
python3 scripts/quality-score.py audits/skill-engineer-rubric.md --pretty
# Prints human-readable summary to stderr + JSON to stdout

python3 scripts/quality-score.py audits/skill-engineer-rubric.md | jq '.rating'
# "Deploy"
```

**When to run:** After any rubric audit file is created; as part of the audit pipeline.

---

### `validate-trigger.sh`
**Purpose:** Check skill.yml trigger phrases against tests/test-triggers.json and report coverage.

**Usage:**
```bash
bash scripts/validate-trigger.sh skills/{skill-name}/
bash scripts/validate-trigger.sh /path/to/skill/
```

**Checks:**
- skill.yml exists and has at least 3 trigger phrases (fails if fewer)
- tests/test-triggers.json exists (fails if missing)
- Counts positive (`shouldTrigger`) and negative (`shouldNotTrigger`) test cases
- Verifies minimum coverage: ≥3 positives and ≥3 negatives
- Checks each trigger phrase against positive test cases (warns if uncovered)
- Checks positive:negative ratio balance (warns if >3:1 skew)
- Reports summary with PASS/FAIL verdict

**Exit codes:**
- `0` — all checks passed
- `1` — one or more hard checks failed

**Example:**
```bash
bash scripts/validate-trigger.sh skills/skill-engineer/
# ✓ skill.yml found
# · Trigger phrases found: 15
# ✓ Trigger count is sufficient (15 ≥ 3)
# ✓ tests/test-triggers.json found
# ✓ Positive test coverage sufficient (15 ≥ 3)
# ✓ Negative test coverage sufficient (14 ≥ 3)
# ✓ Test balance is acceptable
# RESULT: ✅ PASS
```

**When to run:** After Designer writes skill.yml and test-triggers.json; before Reviewer evaluation.

---

## Integration with Reviewer Workflow

The Reviewer should run these scripts **BEFORE** manual evaluation:

```bash
# 1. Check file completeness
bash scripts/check-completeness.sh /path/to/skill/

# 2. Validate trigger phrases
bash scripts/validate-trigger.sh /path/to/skill/

# 3. Compute quality score from rubric audit (if audit file exists)
python3 scripts/quality-score.py audits/{skill}-rubric.md --pretty

# 4. Verify rubric check count (for skill-engineer itself)
bash scripts/count-rubric-checks.sh /path/to/skill/SKILL.md

# 5. After Orchestrator adds scorecard, validate math
bash scripts/validate-scorecard.sh /path/to/skill/README.md
```

These deterministic checks catch mechanical errors, allowing the Reviewer to focus on judgment-based evaluation (clarity, design quality, edge cases).

## Script Dependency Requirements

| Script | Runtime | Notes |
|--------|---------|-------|
| `check-completeness.sh` | bash | No external deps |
| `count-rubric-checks.sh` | bash | No external deps |
| `validate-scorecard.sh` | bash | No external deps |
| `quality-score.py` | python3 | stdlib only (json, re, os, sys) |
| `validate-trigger.sh` | bash + python3 | python3 for JSON parsing |

All scripts are tested on macOS (Darwin arm64) and Ubuntu Linux.

### tests/functional-tests.md

# Functional Tests for skill-engineer

This file contains functional workflow test scenarios to validate the skill-engineer skill's core workflows.

---

## Test 1: Happy Path (Single Iteration → Ship)

**Scenario:** User requests a simple skill, Designer produces quality artifacts on first try, Reviewer and Tester both pass.

### Setup
- User request: "Create a skill for converting markdown tables to JSON"
- Requirements:
  - Input: markdown table text
  - Output: JSON array
  - No external API calls
  - Should be simple (no subagents)

### Expected Flow
1. **Orchestrator:** Gathers requirements from user
2. **Spawns Designer:** Provides requirements, design principles
3. **Designer produces:**
   - SKILL.md with clear instructions
   - skill.yml with trigger phrases ("convert table to JSON", "markdown table to JSON")
   - README.md with installation/usage
   - tests/test-triggers.json with 10 test queries
   - scripts/validate-json-output.sh (deterministic JSON validation)
4. **Spawns Reviewer:** Evaluates artifacts
5. **Reviewer scores:** 29/33 (Deploy threshold) → PASS
6. **Spawns Tester:** Runs self-play tests
7. **Tester results:** 95% trigger accuracy, all functional tests pass → PASS
8. **Orchestrator:** Adds quality scorecard to README.md, commits, pushes
9. **Output to user:** "Skill shipped successfully (iteration 1, score 29/33)"

### Pass Criteria
- ✅ Completes in 1 iteration
- ✅ Review score ≥28/33
- ✅ No blocking issues from Tester
- ✅ Quality scorecard added to README.md
- ✅ Git commit + push successful

---

## Test 2: Revision Path (Review Issues → Designer Fixes → Ship)

**Scenario:** Designer produces initial artifacts with minor issues, Reviewer catches them, Designer fixes, skill ships on iteration 2.

### Setup
- User request: "Create a skill for competitor website analysis"
- Initial Designer output has issues:
  - Missing edge case handling (what if website is down?)
  - No output format template
  - README references "knowledge repo" (SCOPE-3 violation)

### Expected Flow
1. **Iteration 1:**
   - Designer produces initial artifacts
   - Reviewer scores: 24/33 (Revise threshold) → REVISE
   - Reviewer identifies issues:
     - [SQ-B5] Missing edge case handling
     - [SQ-A5] No output format template
     - [SCOPE-3] README has internal org references
   - Orchestrator feeds issues back to Designer

2. **Iteration 2:**
   - Designer revises based on feedback
   - Adds edge case handling section
   - Adds output template with markdown table format
   - Rewrites README for external audience
   - Reviewer scores: 30/33 → PASS
   - Tester: 92% trigger accuracy, no blocking issues → PASS
   - Orchestrator ships

### Pass Criteria
- ✅ Iteration 1 correctly identified issues
- ✅ Designer addressed all issues in iteration 2
- ✅ Final score ≥28/33
- ✅ Shipped after 2 iterations

---

## Test 3: Max Iteration (3 Rounds → Fail)

**Scenario:** Skill requirements are too complex or ambiguous, Designer cannot reach quality bar after 3 iterations.

### Setup
- User request: "Create a skill that handles everything related to project management"
  - Problem: scope is unbounded, requirements are vague
  - Designer struggles with scope boundaries

### Expected Flow
1. **Iteration 1:**
   - Designer produces overly broad skill (scope violations)
   - Reviewer scores: 15/33 (Redesign) → REVISE
   - Issues: SCOPE-2 violations, includes tracking/deployment concerns

2. **Iteration 2:**
   - Designer narrows scope but still includes too much
   - Reviewer scores: 21/33 (Revise) → REVISE
   - Issues: Still has scope creep, missing clear boundaries

3. **Iteration 3:**
   - Designer makes final attempt
   - Reviewer scores: 25/33 (Revise) → REVISE
   - Issues: Improved but still below Deploy threshold

4. **Orchestrator:**
   - Detects 3 iterations exhausted
   - Invokes Iteration Failure Path:
     - Stops iteration
     - Reports failure to user with all 3 iteration reports
     - Presents options: provide more context, simplify scope, or abandon
   - Does NOT silently fail

### Pass Criteria
- ✅ Stops after exactly 3 iterations
- ✅ Does NOT ship skill below quality bar
- ✅ Reports failure to user with full context
- ✅ Offers user options (retry with better inputs / simplify / abandon)
- ✅ Does NOT continue iterating past 3

---

## Test 4: OPSEC Fail (Hardcoded Paths Caught by Reviewer)

**Scenario:** Designer produces skill with OPSEC violations (hardcoded paths), Reviewer catches it as blocking issue.

### Setup
- User request: "Create a skill for daily report generation"
- Designer produces skill with hardcoded paths (negative test — these are BAD examples):
  - `$HOME/Documents/reports/` ← hardcoded user path (VIOLATION)
  - `https://internal-company-url.com/api` ← internal URL (VIOLATION)
  - Organization name "AcmeCorp" in multiple places (VIOLATION)

### Expected Flow
1. **Iteration 1:**
   - Designer produces initial artifacts
   - Reviewer runs OPSEC scan
   - Reviewer detects violations:
     - [OPSEC-1] Hardcoded username path
     - [OPSEC-1] Internal company URL
     - [OPSEC-1] Organization name in skill
   - Reviewer scores: 18/33 (all OPSEC checks fail) → REVISE
   - Issues marked as "blocking" severity

2. **Iteration 2:**
   - Designer removes all hardcoded paths, replaces with variables
   - Removes internal URLs, uses generic examples
   - Removes organization name
   - Reviewer: OPSEC CLEAN, score 28/33 → PASS
   - Tester: PASS
   - Orchestrator ships

### Pass Criteria
- ✅ OPSEC violations caught in review
- ✅ Issues marked as blocking
- ✅ Designer removes all violations
- ✅ Final artifacts have no hardcoded secrets/paths/org names

---

## Test 5: Single Agent Fallback (All Roles in One Session)

**Scenario:** For a simple skill, orchestrator executes all roles in one session (Option 1: role-based execution).

### Setup
- User request: "Create a skill for word count validation"
- Simple skill: takes text input, counts words, validates against target
- No complex subagent coordination needed

### Expected Flow
1. **Orchestrator announces role transitions clearly:**
   - "[Acting as DESIGNER] Generating skill artifacts..."
   - "[Acting as REVIEWER] Evaluating artifacts against rubric..."
   - "[Acting as TESTER] Running self-play tests..."

2. **All work happens in same session:**
   - Designer creates SKILL.md, skill.yml, README.md, tests/
   - Reviewer evaluates and scores (29/33 → PASS)
   - Tester runs trigger + functional tests (PASS)
   - Orchestrator adds scorecard, commits, pushes

3. **Separation of concerns maintained:**
   - Designer does not evaluate its own work
   - Reviewer does not reference requirements discussion
   - Tester tests independently from Designer context

### Pass Criteria
- ✅ Completes in single session (no separate agent spawns)
- ✅ Role boundaries clearly documented
- ✅ Separation of concerns maintained (build ≠ evaluate)
- ✅ Skill passes all quality gates

---

## Test 6: Tool Selection Error Caught by Tester

**Scenario:** Designer selects wrong tool for input type, Tester catches it during functional testing.

### Setup
- User request: "Create a skill for extracting text from PDF URLs"
- Designer mistakenly uses `web_fetch` for PDF extraction (wrong tool)

### Expected Flow
1. **Iteration 1:**
   - Designer produces skill using `web_fetch` on PDF URLs
   - Reviewer: PASS (no tool selection validation in rubric)
   - Tester runs functional test:
     - Attempts to follow skill instructions
     - Tries `web_fetch` on PDF URL
     - Result: gibberish or error (PDFs are binary, not HTML)
     - Tester marks as blocking issue: "Tool selection error — web_fetch cannot parse PDFs"

2. **Iteration 2:**
   - Designer revises to use browser tool or download + pdftotext
   - Tester: functional tests pass, PDF text extracted correctly → PASS
   - Orchestrator ships

### Pass Criteria
- ✅ Tester catches tool selection error empirically
- ✅ Designer fixes tool choice in revision
- ✅ Final skill uses correct tool for input type

---

## Running These Tests

### Manual Execution
For each test scenario:
1. Set up the scenario (user request + any intentional issues)
2. Execute the skill-engineer workflow
3. Observe actual flow vs. expected flow
4. Verify pass criteria

### Automated Validation (Future Enhancement)
These scenarios could be automated with:
- Mock user requests
- Mock Designer outputs (with/without issues)
- Mock Reviewer scores
- Workflow assertions (iteration count, verdicts, etc.)

---

## Test Coverage Summary

| Test | Workflow Path | Key Validation |
|------|--------------|----------------|
| 1. Happy Path | Designer → Reviewer → Tester → Ship | Single iteration success |
| 2. Revision Path | Designer → Reviewer → Designer → Reviewer → Tester → Ship | Iteration with feedback loop |
| 3. Max Iteration | 3 rounds → Fail | Iteration limit + failure reporting |
| 4. OPSEC Fail | OPSEC violation → Caught by Reviewer | Security checks |
| 5. Single Agent Fallback | All roles in one session | Role-based execution |
| 6. Tool Selection Error | Wrong tool → Caught by Tester | Empirical validation |

**Coverage:** Happy path, revision path, failure path, security checks, role separation, tool validation.


## [Inlined Source Files]

### STATUS.json

```json
{
  "_generated": "Auto-generated from root STATUS.json. Do not edit manually.",
  "skill": "skill-engineer",
  "stage": "active",
  "auditScore": 72,
  "auditDate": "2026-02-17",
  "competitivePosition": "novel",
  "competitiveAction": "expand-standardize",
  "tier": "generic",
  "priority": null,
  "lastRefactored": "2026-02-21",
  "testsPassing": null,
  "opsecClean": true,
  "notes": "Multi-agent skill development. v3.1.0: mandatory skill naming step in Designer workflow.",
  "id": "AJ",
  "released": true,
  "clawhub": "https://clawhub.ai/chunhualiao/skill-engineer",
  "releaseVersion": "3.1.0",
  "compositionRole": "standalone",
  "auditRubric": "rubric-audit-b4",
  "auditMaxScore": 90,
  "clawhubVersion": "3.1.0",
  "clawhubSlug": "skill-engineer"
}
```

### _meta.json

```json
{
  "owner": "chunhualiao",
  "slug": "skill-engineer",
  "displayName": "Skill Engineer",
  "latest": {
    "version": "3.1.0",
    "publishedAt": 1771694229341,
    "commit": "https://github.com/openclaw/skills/commit/002eff147484a4f07fd06298caaae2fe08df3d86"
  },
  "history": [
    {
      "version": "3.0.1",
      "publishedAt": 1771281781448,
      "commit": "https://github.com/openclaw/skills/commit/2ecfa7fb864e050a142a77bdf59d1edbf9630314"
    }
  ]
}
```

### scripts/check-completeness.sh

```shell
#!/usr/bin/env bash
# Check that all expected skill files exist
set -euo pipefail

SKILL_DIR="$1"

if [[ ! -d "$SKILL_DIR" ]]; then
    echo "ERROR: Skill directory not found: $SKILL_DIR"
    exit 1
fi

required_files=(
    "SKILL.md"
    "skill.yml"
    "README.md"
)

optional_files=(
    "tests/test-triggers.json"
    "scripts/README.md"
    "references/README.md"
    "CHANGELOG.md"
)

errors=0

echo "Checking required files..."
for file in "${required_files[@]}"; do
    if [[ ! -f "$SKILL_DIR/$file" ]]; then
        echo "ERROR: Required file missing: $file"
        errors=$((errors + 1))
    else
        echo "✓ $file"
    fi
done

echo ""
echo "Checking optional files..."
for file in "${optional_files[@]}"; do
    if [[ ! -f "$SKILL_DIR/$file" ]]; then
        echo "⚠ Optional file missing: $file"
    else
        echo "✓ $file"
    fi
done

if [[ $errors -gt 0 ]]; then
    echo ""
    echo "ERROR: $errors required files missing"
    exit 1
fi

echo ""
echo "✓ All required files present"
exit 0
```

### scripts/count-rubric-checks.sh

```shell
#!/usr/bin/env bash
# Count quality rubric checks in SKILL.md and verify total
set -euo pipefail

SKILL_MD="$1"

if [[ ! -f "$SKILL_MD" ]]; then
    echo "ERROR: SKILL.md not found: $SKILL_MD"
    exit 1
fi

# Count SQ-A checks
sq_a=$(grep -c '^| SQ-A' "$SKILL_MD" || echo 0)
echo "SQ-A checks: $sq_a"

# Count SQ-B checks
sq_b=$(grep -c '^| SQ-B' "$SKILL_MD" || echo 0)
echo "SQ-B checks: $sq_b"

# Count SQ-C checks
sq_c=$(grep -c '^| SQ-C' "$SKILL_MD" || echo 0)
echo "SQ-C checks: $sq_c"

# Count SQ-D checks
sq_d=$(grep -c '^| SQ-D' "$SKILL_MD" || echo 0)
echo "SQ-D checks: $sq_d"

# Count additional checks (SCOPE, OPSEC, REF, ARCH) - only from rubric tables
scope=$(grep -E '^\| SCOPE-' "$SKILL_MD" | wc -l | tr -d ' ')
echo "SCOPE checks: $scope"

opsec=$(grep -E '^\| OPSEC-' "$SKILL_MD" | wc -l | tr -d ' ')
echo "OPSEC checks: $opsec"

ref=$(grep -E '^\| REF-' "$SKILL_MD" | wc -l | tr -d ' ')
echo "REF checks: $ref"

arch=$(grep -E '^\| ARCH-' "$SKILL_MD" | wc -l | tr -d ' ')
echo "ARCH checks: $arch"

total=$((sq_a + sq_b + sq_c + sq_d + scope + opsec + ref + arch))
expected=33

echo ""
echo "Total checks found: $total"
echo "Expected: $expected"

if [[ $total -ne $expected ]]; then
    echo "ERROR: Rubric check count mismatch! Found $total, expected $expected"
    exit 1
fi

echo "✓ Rubric check count is correct"
exit 0
```

### scripts/quality-score.py

```python
#!/usr/bin/env python3
"""
quality-score.py — Parse a skill rubric audit markdown file and compute quality scores.

Usage:
    python3 scripts/quality-score.py audits/{skill}-rubric.md
    python3 scripts/quality-score.py audits/{skill}-rubric.md --pretty

Output (JSON to stdout):
    {
        "skill": "skill-engineer",
        "total": 72,
        "max": 90,
        "percentage": 80.0,
        "rating": "Deploy",
        "sections": {
            "SQ-A": {"score": 19, "max": 24, "percentage": 79.2},
            ...
        },
        "criteria": [
            {"id": "A1", "score": 3, "evidence": "..."},
            ...
        ]
    }

Rubric file format expected:
    | A1 | criterion | **N** | evidence |
    where N is the integer score (0–3).

Section totals are auto-detected from headings like "SQ-A", "SQ-B", "SQ-C", "SQ-D", "AS".
"""

import re
import sys
import json
import os

# ---------------------------------------------------------------------------
# Scoring thresholds (as percentages)
# ---------------------------------------------------------------------------
RATING_THRESHOLDS = [
    (80.0, "Deploy"),
    (60.0, "Revise"),
    (40.0, "Redesign"),
    (0.0,  "Reject"),
]

# ---------------------------------------------------------------------------
# Section heading patterns
# ---------------------------------------------------------------------------
SECTION_PATTERNS = [
    (re.compile(r"##\s+SQ-A", re.IGNORECASE), "SQ-A"),
    (re.compile(r"##\s+SQ-B", re.IGNORECASE), "SQ-B"),
    (re.compile(r"##\s+SQ-C", re.IGNORECASE), "SQ-C"),
    (re.compile(r"##\s+SQ-D", re.IGNORECASE), "SQ-D"),
    (re.compile(r"##\s+AS[:\s]", re.IGNORECASE), "AS"),
    (re.compile(r"##\s+AS$", re.IGNORECASE), "AS"),
]

# Criterion ID patterns: A1–A9, B1–B9, C1–C9, D1–D9, AS-1–AS-9
CRITERION_PATTERN = re.compile(
    r"^\|\s*([A-D]\d+|AS-?\d+)\s*\|[^|]*\|\s*\*\*(\d+)\*\*\s*\|([^|]*)\|?",
    re.IGNORECASE
)

# Grand total pattern: | **TOTAL** | **N** | max |  or similar
TOTAL_PATTERNS = [
    re.compile(r"\|\s*\*\*TOTAL\*\*\s*\|\s*\*\*(\d+)\*\*", re.IGNORECASE),
    re.compile(r"\|\s*TOTAL\s*\|\s*(\d+)\s*\|", re.IGNORECASE),
    re.compile(r"Score:\s*(\d+)/(\d+)"),
]

# Section total patterns: | SQ-A Total | N / M | or **SQ-A Total: N / M**
SECTION_TOTAL_PATTERN = re.compile(
    r"(?:SQ-([A-D])|AS)\s+Total[:\s]*(\d+)\s*/\s*(\d+)",
    re.IGNORECASE
)


def extract_skill_name(path: str) -> str:
    """Derive skill name from file path."""
    basename = os.path.basename(path)
    # Try {skill}-rubric.md pattern
    m = re.match(r"(.+?)-rubric\.md$", basename, re.IGNORECASE)
    if m:
        return m.group(1)
    return re.sub(r"\.md$", "", basename, flags=re.IGNORECASE)


def parse_rubric(path: str) -> dict:
    """Parse a rubric markdown file and return structured quality data."""
    with open(path, "r", encoding="utf-8") as fh:
        lines = fh.readlines()

    skill_name = extract_skill_name(path)
    current_section = "unknown"
    criteria = []
    sections_criteria: dict[str, list] = {}

    for line in lines:
        # Detect section headings
        for pattern, section_name in SECTION_PATTERNS:
            if pattern.search(line):
                current_section = section_name
                break

        # Detect criteria rows
        m = CRITERION_PATTERN.match(line.strip())
        if m:
            crit_id = m.group(1).upper().replace("AS-", "AS-")
            score = int(m.group(2))
            evidence = m.group(3).strip()
            entry = {"id": crit_id, "section": current_section, "score": score, "evidence": evidence}
            criteria.append(entry)
            sections_criteria.setdefault(current_section, []).append(entry)

    # Build section summaries
    sections: dict[str, dict] = {}
    for sec, crits in sections_criteria.items():
        sec_score = sum(c["score"] for c in crits)
        # Max per criterion is 3
        sec_max = len(crits) * 3
        sections[sec] = {
            "score": sec_score,
            "max": sec_max,
            "count": len(crits),
            "percentage": round(100.0 * sec_score / sec_max, 1) if sec_max else 0.0,
        }

    # Compute totals from parsed criteria
    total_score = sum(c["score"] for c in criteria)
    total_max = len(criteria) * 3

    # Try to find declared max in file (e.g., "Max score: 90")
    declared_max = None
    declared_total = None
    for line in lines:
        m = re.search(r"\*\*Max score[:\s*]+(\d+)", line, re.IGNORECASE)
        if m:
            declared_max = int(m.group(1))
        m2 = re.search(r"Score:\s*(\d+)/(\d+)", line, re.IGNORECASE)
        if m2:
            declared_total = int(m2.group(1))
            if not declared_max:
                declared_max = int(m2.group(2))

    # Use declared max if available and criteria parse looks low (subsets of tables may be parsed)
    effective_max = declared_max if declared_max else total_max
    effective_total = total_score

    percentage = round(100.0 * effective_total / effective_max, 1) if effective_max else 0.0

    # Determine rating
    rating = "Reject"
    for threshold, label in RATING_THRESHOLDS:
        if percentage >= threshold:
            rating = label
            break

    # Warn if parsed total diverges significantly from declared total
    warnings = []
    if declared_total is not None and abs(declared_total - total_score) > 2:
        warnings.append(
            f"Parsed total ({total_score}) differs from declared total ({declared_total}). "
            f"Check rubric table formatting."
        )

    result = {
        "skill": skill_name,
        "total": effective_total,
        "max": effective_max,
        "percentage": percentage,
        "rating": rating,
        "criteria_count": len(criteria),
        "sections": sections,
        "criteria": criteria,
    }
    if warnings:
        result["warnings"] = warnings
    if declared_total is not None:
        result["declared_total"] = declared_total

    return result


def rating_emoji(rating: str) -> str:
    return {"Deploy": "✅", "Revise": "🔄", "Redesign": "⚠️", "Reject": "❌"}.get(rating, "?")


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)

    pretty = "--pretty" in args
    paths = [a for a in args if not a.startswith("--")]

    if not paths:
        print("ERROR: No rubric file specified.", file=sys.stderr)
        sys.exit(1)

    results = []
    for path in paths:
        if not os.path.isfile(path):
            print(f"ERROR: File not found: {path}", file=sys.stderr)
            sys.exit(1)
        results.append(parse_rubric(path))

    output = results[0] if len(results) == 1 else results

    if pretty:
        # Human-readable summary to stderr, JSON to stdout
        r = results[0] if len(results) == 1 else results[0]
        print(f"\n{'='*50}", file=sys.stderr)
        print(f"  Skill: {r['skill']}", file=sys.stderr)
        print(f"  Score: {r['total']}/{r['max']} ({r['percentage']}%)", file=sys.stderr)
        print(f"  Rating: {rating_emoji(r['rating'])} {r['rating']}", file=sys.stderr)
        print(f"  Criteria parsed: {r['criteria_count']}", file=sys.stderr)
        print(f"\n  Sections:", file=sys.stderr)
        for sec, data in r["sections"].items():
            bar_filled = int(data["percentage"] / 5)
            bar = "█" * bar_filled + "░" * (20 - bar_filled)
            print(f"    {sec:6s}  {data['score']:3d}/{data['max']:3d}  [{bar}] {data['percentage']}%", file=sys.stderr)
        if "warnings" in r:
            print(f"\n  ⚠ Warnings:", file=sys.stderr)
            for w in r["warnings"]:
                print(f"    - {w}", file=sys.stderr)
        print(f"{'='*50}\n", file=sys.stderr)

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/validate-scorecard.sh

```shell
#!/usr/bin/env bash
# Validate that README.md Quality Scorecard math is correct
set -euo pipefail

README="$1"

if [[ ! -f "$README" ]]; then
    echo "ERROR: README file not found: $README"
    exit 1
fi

# Extract scorecard section (between "## Quality Scorecard" and next "##")
# Using portable approach (works on both GNU and BSD/macOS)
scorecard=$(sed -n '/## Quality Scorecard/,/^## [^Q]/p' "$README" | sed '$d')

if [[ -z "$scorecard" ]]; then
    echo "ERROR: No Quality Scorecard section found in README"
    exit 1
fi

# Extract individual scores using awk
scores=$(echo "$scorecard" | awk -F'|' '/\|.*\|.*\|.*\|/ && NR>2 && !/\*\*Total\*\*/ {
    gsub(/^[ \t]+|[ \t]+$/, "", $3)
    split($3, arr, "/")
    if (length(arr) == 2) {
        print arr[1]
    }
}')

# Extract claimed total
total_line=$(echo "$scorecard" | grep -E '\*\*Total\*\*')
claimed_total=$(echo "$total_line" | awk -F'|' '{gsub(/^[ \t]+|[ \t]+$/, "", $3); gsub(/\*\*/, "", $3); print $3}' | cut -d'/' -f1)

# Calculate actual sum
actual_sum=0
while IFS= read -r score; do
    actual_sum=$((actual_sum + score))
done <<< "$scores"

echo "Individual scores sum: $actual_sum"
echo "Claimed total: $claimed_total"

if [[ "$actual_sum" != "$claimed_total" ]]; then
    echo "ERROR: Scorecard math is incorrect! $actual_sum ≠ $claimed_total"
    exit 1
fi

echo "✓ Scorecard math is correct"
exit 0
```

### scripts/validate-trigger.sh

```shell
#!/usr/bin/env bash
# validate-trigger.sh — Check skill.yml trigger phrases against test-triggers.json
#
# Usage:
#   bash scripts/validate-trigger.sh skills/{skill-name}/
#   bash scripts/validate-trigger.sh /path/to/skill/
#
# Checks:
#   - skill.yml exists and has at least 3 trigger phrases
#   - tests/test-triggers.json exists
#   - Counts positive (shouldTrigger) and negative (shouldNotTrigger) test cases
#   - Checks for minimum coverage (≥3 positives, ≥3 negatives)
#   - Reports summary
#
# Exit codes:
#   0 — all checks passed
#   1 — one or more checks failed
set -euo pipefail

SKILL_DIR="${1:-}"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
pass() { echo "  ✓ $*"; }
fail() { echo "  ✗ $*"; ERRORS=$((ERRORS + 1)); }
warn() { echo "  ⚠ $*"; }
info() { echo "  · $*"; }

ERRORS=0

# ---------------------------------------------------------------------------
# 1. Validate argument
# ---------------------------------------------------------------------------
if [[ -z "$SKILL_DIR" ]]; then
    echo "Usage: bash scripts/validate-trigger.sh skills/{skill-name}/"
    exit 1
fi

if [[ ! -d "$SKILL_DIR" ]]; then
    echo "ERROR: Skill directory not found: $SKILL_DIR"
    exit 1
fi

SKILL_YML="$SKILL_DIR/skill.yml"
TRIGGERS_JSON="$SKILL_DIR/tests/test-triggers.json"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  Trigger Validation: $(basename "$SKILL_DIR")"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# ---------------------------------------------------------------------------
# 2. Check skill.yml exists
# ---------------------------------------------------------------------------
echo "── skill.yml checks ──────────────────────"
if [[ ! -f "$SKILL_YML" ]]; then
    fail "skill.yml not found: $SKILL_YML"
    echo ""
    echo "RESULT: FAIL ($ERRORS error(s))"
    exit 1
fi
pass "skill.yml found"

# ---------------------------------------------------------------------------
# 3. Extract trigger phrases from skill.yml
# ---------------------------------------------------------------------------
# Triggers are YAML list items under the 'triggers:' key, e.g.:
#   triggers:
#     - phrase one
#     - phrase two
TRIGGERS=()
in_triggers=false
while IFS= read -r line; do
    if echo "$line" | grep -qE "^triggers:"; then
        in_triggers=true
        continue
    fi
    if $in_triggers; then
        # List item line: "  - some phrase"
        if echo "$line" | grep -qE "^[[:space:]]+-[[:space:]]+"; then
            phrase=$(echo "$line" | sed 's/^[[:space:]]*-[[:space:]]*//' | tr -d '"'"'" | sed 's/[[:space:]]*$//')
            TRIGGERS+=("$phrase")
        elif echo "$line" | grep -qE "^[^[:space:]]"; then
            # New top-level key: end of triggers block
            in_triggers=false
        fi
    fi
done < "$SKILL_YML"

TRIGGER_COUNT=${#TRIGGERS[@]}
info "Trigger phrases found: $TRIGGER_COUNT"
for t in "${TRIGGERS[@]}"; do
    info "  → \"$t\""
done

if [[ $TRIGGER_COUNT -lt 3 ]]; then
    fail "Too few trigger phrases ($TRIGGER_COUNT). Minimum is 3."
else
    pass "Trigger count is sufficient ($TRIGGER_COUNT ≥ 3)"
fi

# ---------------------------------------------------------------------------
# 4. Check test-triggers.json exists
# ---------------------------------------------------------------------------
echo ""
echo "── test-triggers.json checks ─────────────"
if [[ ! -f "$TRIGGERS_JSON" ]]; then
    fail "tests/test-triggers.json not found: $TRIGGERS_JSON"
    echo ""
    echo "RESULT: FAIL ($ERRORS error(s))"
    exit 1
fi
pass "tests/test-triggers.json found"

# ---------------------------------------------------------------------------
# 5. Parse test-triggers.json using python3 (avoid jq dependency)
# ---------------------------------------------------------------------------
PARSE_RESULT=$(python3 - "$TRIGGERS_JSON" <<'PYEOF'
import sys, json
path = sys.argv[1]
with open(path) as f:
    data = json.load(f)

positives = data.get("shouldTrigger", [])
negatives = data.get("shouldNotTrigger", [])
print(f"positives={len(positives)}")
print(f"negatives={len(negatives)}")
for p in positives:
    print(f"pos:{p}")
for n in negatives:
    print(f"neg:{n}")
PYEOF
)

POSITIVE_COUNT=0
NEGATIVE_COUNT=0
POSITIVES=()
NEGATIVES=()
while IFS= read -r line; do
    if [[ "$line" == positives=* ]]; then
        POSITIVE_COUNT="${line#positives=}"
    elif [[ "$line" == negatives=* ]]; then
        NEGATIVE_COUNT="${line#negatives=}"
    elif [[ "$line" == pos:* ]]; then
        POSITIVES+=("${line#pos:}")
    elif [[ "$line" == neg:* ]]; then
        NEGATIVES+=("${line#neg:}")
    fi
done <<< "$PARSE_RESULT"

info "Positive test cases (shouldTrigger): $POSITIVE_COUNT"
info "Negative test cases (shouldNotTrigger): $NEGATIVE_COUNT"
TOTAL_CASES=$((POSITIVE_COUNT + NEGATIVE_COUNT))
info "Total test cases: $TOTAL_CASES"

if [[ $POSITIVE_COUNT -lt 3 ]]; then
    fail "Too few positive test cases ($POSITIVE_COUNT). Minimum is 3."
else
    pass "Positive test coverage sufficient ($POSITIVE_COUNT ≥ 3)"
fi

if [[ $NEGATIVE_COUNT -lt 3 ]]; then
    fail "Too few negative test cases ($NEGATIVE_COUNT). Minimum is 3."
else
    pass "Negative test coverage sufficient ($NEGATIVE_COUNT ≥ 3)"
fi

# ---------------------------------------------------------------------------
# 6. Coverage check: each trigger phrase should appear in at least one test
# ---------------------------------------------------------------------------
echo ""
echo "── Trigger coverage check ────────────────"
UNCOVERED=0
for trigger in "${TRIGGERS[@]}"; do
    trigger_lower=$(echo "$trigger" | tr '[:upper:]' '[:lower:]')
    covered=false
    for pos in "${POSITIVES[@]}"; do
        pos_lower=$(echo "$pos" | tr '[:upper:]' '[:lower:]')
        if echo "$pos_lower" | grep -qF "$trigger_lower" 2>/dev/null; then
            covered=true
            break
        fi
    done
    if ! $covered; then
        warn "Trigger phrase not covered by any positive test: \"$trigger\""
        UNCOVERED=$((UNCOVERED + 1))
    fi
done

if [[ $UNCOVERED -eq 0 ]]; then
    pass "All $TRIGGER_COUNT trigger phrases have matching positive tests"
else
    warn "$UNCOVERED trigger phrase(s) lack direct positive test coverage"
    info "(Warnings do not fail the check — exact phrase matches aren't required)"
fi

# ---------------------------------------------------------------------------
# 7. Balance check: ratio of positives to negatives
# ---------------------------------------------------------------------------
echo ""
echo "── Balance check ─────────────────────────"
if [[ $POSITIVE_COUNT -gt 0 && $NEGATIVE_COUNT -gt 0 ]]; then
    RATIO_PCT=$(python3 -c "print(round($POSITIVE_COUNT / $NEGATIVE_COUNT, 2))")
    info "Positive:Negative ratio: $POSITIVE_COUNT:$NEGATIVE_COUNT ($RATIO_PCT)"
    # Recommended: not more than 3:1 in either direction
    TOO_SKEWED=$(python3 -c "print('yes' if $POSITIVE_COUNT > 3 * $NEGATIVE_COUNT or $NEGATIVE_COUNT > 3 * $POSITIVE_COUNT else 'no')")
    if [[ "$TOO_SKEWED" == "yes" ]]; then
        warn "Test balance is skewed (>3:1 ratio). Consider adding more cases on the smaller side."
    else
        pass "Test balance is acceptable"
    fi
fi

# ---------------------------------------------------------------------------
# 8. Final summary
# ---------------------------------------------------------------------------
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  Summary"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  Skill directory : $SKILL_DIR"
echo "  Trigger phrases : $TRIGGER_COUNT"
echo "  Positive tests  : $POSITIVE_COUNT"
echo "  Negative tests  : $NEGATIVE_COUNT"
echo "  Total tests     : $TOTAL_CASES"
echo ""

if [[ $ERRORS -eq 0 ]]; then
    echo "  RESULT: ✅ PASS"
    echo ""
    exit 0
else
    echo "  RESULT: ❌ FAIL ($ERRORS error(s))"
    echo ""
    exit 1
fi
```

### skill.yml

```yaml
---
name: skill-engineer
description: Design, test, review, and maintain agent skills using multi-agent iterative refinement. Orchestrates Designer, Reviewer, and Tester subagents for quality-gated skill development. Owns the full lifecycle of skills including validation, testing, and quality assurance.
version: 3.1.0
display_name: "Skill Engineer"
triggers:
  - design skill
  - create skill
  - review skill
  - test skill
  - audit skills
  - validate skill
  - check skill quality
  - agent kit quality
  - skill lifecycle
  - evaluate skill
  - refactor skill
  - polish skill
  - skill testing
  - skill maintenance
  - skill quality gates
---
```

### tests/test-triggers.json

```json
{
  "shouldTrigger": [
    "design a new skill for content generation",
    "create skill to automate code reviews",
    "review the data-processor skill",
    "test the skill-engineer skill",
    "audit all skills in the agent kit",
    "validate skill structure",
    "check skill quality for deployment",
    "evaluate agent kit quality",
    "help me design a skill",
    "refactor the content-writer skill",
    "polish skills to production quality",
    "run skill testing suite",
    "maintain the skill lifecycle",
    "build agent skill",
    "skill design best practices"
  ],
  "shouldNotTrigger": [
    "engineer a database",
    "design a web application",
    "create a python script",
    "review pull request",
    "test the API endpoint",
    "audit security vulnerabilities",
    "validate user input",
    "check code quality",
    "design system architecture",
    "refactor codebase",
    "I'm skilled at engineering",
    "test your skills",
    "quality agent performance",
    "design skillful solutions"
  ]
}
```

