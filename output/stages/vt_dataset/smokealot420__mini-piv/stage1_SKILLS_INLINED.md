---
name: mini-piv
description: "Lightweight PIV workflow - discovery-driven feature builder. No PRD needed. Asks quick questions, generates PRP, executes with validation loop. For small-to-medium features when you want to skip PRD ceremony."
user-invocable: true
disable-model-invocation: true
metadata: {"openclaw":{"emoji":"zap","homepage":"https://github.com/SmokeAlot420/ftw","requires":{"bins":["git"]},"os":["darwin","linux"]}}
---

# Mini PIV Ralph - Lightweight Feature Builder

## Arguments: $ARGUMENTS

Parse arguments:
```
FEATURE_NAME = $ARGUMENTS[0] or null (will ask user during discovery)
PROJECT_PATH = $ARGUMENTS[1] or current working directory
```

---

## Philosophy: Quick & Quality

> "When you just want to build something without writing a PRD first."

Same quality pipeline (Execute → Validate → Debug), but starts from a quick conversation instead of a PRD.

**You are the orchestrator** - stay lean, spawn fresh sub-agents for heavy lifting.

**Sub-agent spawning:** Use the `sessions_spawn` tool to create fresh sub-agent sessions. Each spawn is non-blocking — you'll receive results via an announce step. Wait for each agent's results before proceeding to the next step.

---

## Required Reading by Role

| Role | Instructions |
|------|-------------|
| Orchestrator | This file only |
| Research Agent | {baseDir}/references/codebase-analysis.md + {baseDir}/references/generate-prp.md |
| Executor | {baseDir}/references/piv-executor.md + {baseDir}/references/execute-prp.md |
| Validator | {baseDir}/references/piv-validator.md |
| Debugger | {baseDir}/references/piv-debugger.md |

---

## Visual Workflow

```
┌──────────────────────────────────────────────────────────┐
│ 1. DISCOVERY → Ask 3-5 questions                          │
│ 2. RESEARCH & PRP → Codebase analysis + PRP generation    │
│ 3. EXECUTE → Implement PRP                                │
│ 4. VALIDATE → PASS / GAPS_FOUND / HUMAN_NEEDED            │
│ 5. DEBUG LOOP → Fix gaps (max 3x)                         │
│ 6. COMMIT → feat(mini): {description}                     │
└──────────────────────────────────────────────────────────┘
```

---

## Step 1: Discovery Phase

### 1a. Determine Feature Name

If not provided: ask user or infer from context. Normalize to kebab-case.

### 1b. Check for Existing PRP

```bash
ls -la PROJECT_PATH/PRPs/ 2>/dev/null | grep -i "mini-{FEATURE_NAME}"
```

If exists, ask: "Overwrite, rename, or skip to execution?"

### 1c. Ask Discovery Questions

Present in a single conversational message:

```
I've got a few quick questions so I can build this right:

1. **What does this feature do?** Quick rundown.
2. **Where in the codebase does it live?** Files, folders, components?
3. **Any specific libraries, patterns, or existing code to follow?**
4. **What does "done" look like?** 1-3 concrete success criteria.
5. **Anything explicitly OUT of scope?**
```

Adapt for feature type (UI, API, contracts, integrations).

### 1d. Structure Discovery Answers

```yaml
feature:
  name: {FEATURE_NAME}
  scope: {Q1}
  touchpoints: {Q2}
  dependencies: {Q3}
  success_criteria: {Q4}
  out_of_scope: {Q5}
```

---

## Step 2: Research & PRP Generation

Spawn a **fresh sub-agent** using `sessions_spawn`:

```
MINI PIV: RESEARCH & PRP GENERATION
====================================

Project root: {PROJECT_PATH}
Feature name: {FEATURE_NAME}

## Discovery Input
{paste structured YAML}

## Step 1: Codebase Analysis
Read {baseDir}/references/codebase-analysis.md for the process.
Save to: {PROJECT_PATH}/PRPs/planning/mini-{FEATURE_NAME}-analysis.md

## Step 2: Generate PRP (analysis context still loaded)
Read {baseDir}/references/generate-prp.md for the process.

### Discovery → PRP Translation
| Discovery | PRP Section |
|-----------|-------------|
| Scope (Q1) | Goal + What |
| Touchpoints (Q2) | Implementation task locations |
| Dependencies (Q3) | Context YAML, Known Gotchas |
| Success Criteria (Q4) | Success Criteria + Validation |
| Out of Scope (Q5) | Exclusions in What section |

Use template: PRPs/templates/prp_base.md
Output to: {PROJECT_PATH}/PRPs/mini-{FEATURE_NAME}.md

Do BOTH steps yourself. DO NOT spawn sub-agents.
```

**Wait for completion.**

---

## Step 3: Spawn EXECUTOR

Spawn a fresh sub-agent using `sessions_spawn`:

```
EXECUTOR MISSION - Mini PIV
============================

Read {baseDir}/references/piv-executor.md for your role.
Read {baseDir}/references/execute-prp.md for the execution process.

PRP: {PROJECT_PATH}/PRPs/mini-{FEATURE_NAME}.md
Project: {PROJECT_PATH}

Follow: Load PRP → Plan Thoroughly → Execute → Validate → Verify
Output EXECUTION SUMMARY.
```

---

## Validation Sizing Decision

Before spawning a full validator, assess:
- **<5 files changed, <100 lines, no external APIs** → Quick validation (review changes yourself as orchestrator)
- **Otherwise** → Spawn full validator sub-agent (Step 4)

## Step 4: Spawn VALIDATOR

Spawn a fresh sub-agent using `sessions_spawn`:

```
VALIDATOR MISSION - Mini PIV
=============================

Read {baseDir}/references/piv-validator.md for your process.

PRP: {PROJECT_PATH}/PRPs/mini-{FEATURE_NAME}.md
Project: {PROJECT_PATH}
Executor Summary: {SUMMARY}

Verify ALL requirements independently.
Output VERIFICATION REPORT with Grade, Checks, Gaps.
```

**Process result:** PASS → commit | GAPS_FOUND → debugger | HUMAN_NEEDED → ask user

---

## Step 5: Debug Loop (Max 3 iterations)

Spawn a fresh sub-agent using `sessions_spawn`:

```
DEBUGGER MISSION - Mini PIV - Iteration {I}
============================================

Read {baseDir}/references/piv-debugger.md for your methodology.

Project: {PROJECT_PATH}
PRP: {PROJECT_PATH}/PRPs/mini-{FEATURE_NAME}.md
Gaps: {GAPS}
Errors: {ERRORS}

Fix root causes. Run tests after each fix.
Output FIX REPORT.
```

After debugger: re-validate → PASS (commit) or loop (max 3) or escalate.

---

## Step 6: Smart Commit

```bash
cd PROJECT_PATH && git status && git diff --stat
git add -A
git commit -m "feat(mini): implement {FEATURE_NAME}

- {bullet 1}
- {bullet 2}

Built via Mini PIV Ralph

Built with FTW (First Try Works) - https://github.com/SmokeAlot420/ftw"
```

---

## Completion

```
## MINI PIV RALPH COMPLETE

Feature: {FEATURE_NAME}
Project: {PROJECT_PATH}

### Artifacts
- PRP: PRPs/mini-{FEATURE_NAME}.md
- Analysis: PRPs/planning/mini-{FEATURE_NAME}-analysis.md

### Implementation
- Validation cycles: {N}
- Debug iterations: {M}

### Files Changed
{list}

All requirements verified and passing.
```

---

## Error Handling

- **Executor BLOCKED**: Ask user for guidance
- **Validator HUMAN_NEEDED**: Ask user for guidance
- **3 debug cycles exhausted**: Escalate with persistent issues list

### Sub-Agent Timeout/Failure
When a sub-agent times out or fails:
1. Check for partial work (files created, tests written)
2. Retry once with a simplified, shorter prompt
3. If retry fails, escalate to user with what was accomplished

---

## Quick Reference

| Scenario | Use This |
|----------|----------|
| Small/medium feature, no PRD | **Mini PIV** |
| Large feature with phases | Full PIV (/piv) |

### File Naming
```
PRPs/mini-{feature-name}.md                  # PRP
PRPs/planning/mini-{feature-name}-analysis.md # Analysis
```

## [Additional Markdown]

### assets/prp_base.md

name: "Base PRP Template v2 - Context-Rich with Validation Loops"
description: |

## Purpose
Template optimized for AI agents to implement features with sufficient context and self-validation capabilities to achieve working code through iterative refinement.

## Core Principles
1. **Context is King**: Include ALL necessary documentation, examples, and caveats
2. **Validation Loops**: Provide executable tests/lints the AI can run and fix
3. **Information Dense**: Use keywords and patterns from the codebase
4. **Progressive Success**: Start simple, validate, then enhance
5. **Global rules**: Follow any project-level configuration files (CLAUDE.md, AGENTS.md, .cursorrules, etc.)

---

## Goal
[What needs to be built - be specific about the end state and desires]

## Why
- [Business value and user impact]
- [Integration with existing features]
- [Problems this solves and for whom]

## What
[User-visible behavior and technical requirements]

### Success Criteria
- [ ] [Specific measurable outcomes]

## All Needed Context

### Documentation & References (list all context needed to implement the feature)
```yaml
# MUST READ - Include these in your context window
- url: [Official API docs URL]
  why: [Specific sections/methods you'll need]

- file: [path/to/example-file]
  why: [Pattern to follow, gotchas to avoid]

- doc: [Library documentation URL]
  section: [Specific section about common pitfalls]
  critical: [Key insight that prevents common errors]

- docfile: [PRPs/ai_docs/file.md]
  why: [docs that the user has pasted in to the project]

```

### Environment Check
```yaml
# Verify these tools exist before planning validation
model: [model name and context window, e.g., "Kimi K2.5 (131K)" or "Claude Opus (200K)"]
project_type: [detected from config files]
test_command: [verified working, e.g., "pytest", "pnpm test", "forge test"]
lint_command: [verified working, e.g., "ruff check", "eslint", "forge fmt --check"]
type_check: [if applicable, e.g., "mypy", "tsc --noEmit"]
build_command: [if applicable, e.g., "pnpm build", "forge build"]
```

### Current Codebase tree (run `tree` in the root of the project) to get an overview of the codebase
```bash

```

### Desired Codebase tree with files to be added and responsibility of file
```bash

```

### Known Gotchas of our codebase & Library Quirks
```
# CRITICAL: [Library name] requires [specific setup]
# Example: This framework requires specific initialization before use
# Example: This ORM doesn't support batch inserts over 1000 records
# Example: We use version X of this library which has breaking changes from version Y
```

## Implementation Blueprint

### Data models and structure

Create the core data models, we ensure type safety and consistency.
```
Examples:
 - Database models / ORM models
 - Type definitions / schemas
 - Validation rules
 - API request/response types
```

### list of tasks to be completed to fullfill the PRP in the order they should be completed

```yaml
Task 1:
MODIFY src/existing_module:
  - FIND pattern: "class OldImplementation"
  - INJECT after line containing "def __init__"
  - PRESERVE existing method signatures

CREATE src/new_feature:
  - MIRROR pattern from: src/similar_feature
  - MODIFY class name and core logic
  - KEEP error handling pattern identical

...(...)

Task N:
...

```


### Per task pseudocode as needed added to each task
```
# Task 1
# Pseudocode with CRITICAL details - don't write entire code
function new_feature(param):
    # PATTERN: Always validate input first (see src/validators)
    validated = validate_input(param)  # raises ValidationError

    # GOTCHA: This library requires connection pooling
    with get_connection() as conn:  # see src/db/pool
        # PATTERN: Use existing retry decorator
        @retry(attempts=3, backoff=exponential)
        function _inner():
            # CRITICAL: API returns 429 if >10 req/sec
            rate_limiter.acquire()
            return external_api.call(validated)

        result = _inner()

    # PATTERN: Standardized response format
    return format_response(result)  # see src/utils/responses
```

### Integration Points
```yaml
DATABASE:
  - migration: "Add column 'feature_enabled' to users table"
  - index: "CREATE INDEX idx_feature_lookup ON users(feature_id)"

CONFIG:
  - add to: config/settings
  - pattern: "FEATURE_TIMEOUT = env('FEATURE_TIMEOUT', default='30')"

ROUTES:
  - add to: src/api/routes
  - pattern: "router.include_router(feature_router, prefix='/feature')"
```

## Validation Loop

### Level 1: Syntax & Style
```bash
# Pre-flight: Verify commands exist before running
# command -v <tool> or which <tool> — report missing tools, don't fail silently

# Run these FIRST - fix any errors before proceeding
# Run your project's linter: e.g., ruff check, eslint, golangci-lint
# Run your project's type checker: e.g., mypy, tsc --noEmit, go vet

# Expected: No errors. If errors, READ the error and fix.
```

### Level 2: Unit Tests - each new feature/file/function use existing test patterns
```
# CREATE test files with these test case patterns:
# 1. Happy path - basic functionality works
# 2. Validation error - invalid input is rejected
# 3. Error handling - external failures handled gracefully
```

```bash
# Run your project's test suite: e.g., pytest, vitest, forge test, go test
# If failing: Read error, understand root cause, fix code, re-run (never mock to pass)
```

### Level 3: Integration Test
```bash
# Start the service (if applicable)
# Test the endpoint or integration point
# Verify expected behavior end-to-end
# If error: Check logs for stack trace
```

## Final validation Checklist
- [ ] All tests pass: [run your project's test command]
- [ ] No linting errors: [run your project's lint command]
- [ ] No type errors: [run your project's type check command]
- [ ] Manual test successful: [specific test command]
- [ ] Error cases handled gracefully
- [ ] Logs are informative but not verbose
- [ ] Documentation updated if needed

---

## Anti-Patterns to Avoid
- Don't create new patterns when existing ones work
- Don't skip validation because "it should work"
- Don't ignore failing tests - fix them
- Don't hardcode values that should be config
- Don't catch all exceptions - be specific

### references/codebase-analysis.md

# Codebase Analysis for Feature Planning

**Feature:** $ARGUMENTS

## Mission

Perform comprehensive codebase analysis to support PRP creation. This analysis provides the foundation for creating high-quality PRPs by understanding existing patterns, architecture, and potential gotchas.

## Analysis Process

### Phase 1: Structure Discovery

**Objective:** Map the project layout and understand the overall architecture.

1. **Project Layout Analysis**
   - Run `tree -L 3 -I 'node_modules|.git|dist|build|__pycache__|.next'` if available, otherwise use `ls -la` or equivalent directory listing
   - Identify entry points (main files, index files, app entry points)
   - Locate configuration files (package.json, pyproject.toml, tsconfig.json, foundry.toml, etc.)
   - Map the directory organization pattern (feature-based, layer-based, etc.)

2. **Configuration Review**
   - Read CLAUDE.md if it exists for project context
   - Review README.md for project documentation
   - Check environment configuration patterns (.env.example, config files)

3. **Dependency Analysis**
   - Identify key dependencies and their versions
   - Note any version constraints or compatibility requirements
   - Document external service integrations

### Phase 2: Feature-Specific Research

**Objective:** Find existing patterns and implementations relevant to the requested feature.

1. **Pattern Search**
   - Search for similar features or patterns by searching the codebase
   - Identify 2-3 reference implementations to follow
   - Note naming conventions used throughout the project

2. **Code Pattern Documentation**
   ```yaml
   patterns_found:
     - pattern_name: [name]
       location: [file:line]
       description: [how it works]
       relevance: [why it matters for this feature]
   ```

3. **Existing Conventions**
   - File naming conventions
   - Function/method naming patterns
   - Import/export patterns
   - Error handling approaches
   - Testing patterns

### Phase 3: Architecture Analysis

**Objective:** Understand how components interact and where new code should fit.

1. **Component Structure**
   - Map component/module relationships
   - Identify shared utilities and where they live
   - Document the data flow patterns

2. **API/Interface Patterns**
   - Internal API conventions
   - External API integrations
   - Data validation approaches

3. **State Management**
   - How state is managed (context, stores, hooks, etc.)
   - Data persistence patterns
   - Caching strategies

### Phase 4: Gotchas & Recommendations

**Objective:** Identify potential pitfalls and provide actionable guidance.

1. **Known Pitfalls**
   - Areas of technical debt
   - Non-obvious configurations
   - Environment-specific behaviors
   - Performance bottlenecks

2. **Best Practices to Follow**
   - Project-specific coding standards
   - Required testing approaches
   - Documentation requirements

3. **Implementation Recommendations**
   ```yaml
   recommendations:
     must_follow:
       - [critical patterns/conventions]
     should_follow:
       - [recommended approaches]
     avoid:
       - [anti-patterns in this codebase]
   ```

## Output

Create the analysis file at: `PRPs/planning/{feature-name}-analysis.md`

### Output Structure

```markdown
# Codebase Analysis: {Feature Name}

## Executive Summary
[2-3 sentences summarizing key findings for PRP creation]

## Project Structure
[Directory tree and key file locations]

## Relevant Patterns Found
[Existing implementations to reference]

## Architecture Insights
[Component relationships and data flow]

## Implementation Guidance
### Must Follow
- [Critical requirements]

### Recommended Approach
- [Suggested patterns]

### Avoid
- [Anti-patterns and pitfalls]

## Files to Reference
[Specific files the PRP should reference with line numbers]

## Validation Commands
[Project-specific commands for testing]
```

## Quality Gates

Before completing, verify:
- [ ] Project structure is fully mapped
- [ ] At least 2 reference implementations identified
- [ ] Naming conventions documented
- [ ] Error handling patterns noted
- [ ] Testing patterns identified
- [ ] Validation commands are project-specific and verified working
- [ ] Output saved to PRPs/planning/{feature-name}-analysis.md

## Usage

This process can be invoked:
1. **Directly**: As a standalone codebase analysis task
2. **Via generate-prp**: Referenced during PRP generation
3. **As a sub-agent**: Spawned for parallel research by the orchestrator

The analysis output feeds directly into PRP creation, providing the context needed for one-pass implementation success.

### references/execute-prp.md

# Execute BASE PRP

## PRP File: $ARGUMENTS

## Mission: One-Pass Implementation Success

PRPs enable working code on the first attempt through:

- **Context Completeness**: Everything needed, nothing guessed
- **Progressive Validation**: 4-level gates catch errors early
- **Pattern Consistency**: Follow existing codebase approaches

**Your Goal**: Transform the PRP into working code that passes all validation gates.

## Execution Process

1. **Load PRP**
   - Read the specified PRP file completely
   - Absorb all context, patterns, requirements and gather codebase intelligence
   - Use the provided documentation references and file patterns, consume the right documentation before the appropriate task
   - Trust the PRP's context and guidance - it's designed for one-pass success
   - If needed do additional codebase exploration and research as needed

   ### Research Tools (If Stuck or Need More Context)
   Use whatever research tools your platform provides:
   - **Web search** — for documentation, tutorials, examples
   - **Shell/command runner** — use `gh` CLI for GitHub code search, repo exploration
   - **File search** — search the codebase for patterns, similar implementations

   **If specific tools are unavailable**, rely on PRP context and your training knowledge. Do not block on missing tools.

   **Priority:** Codebase search for patterns > GitHub CLI for code examples > Web search for concepts

2. **Think Deeply & Plan**
   - Create comprehensive implementation plan following the PRP's task order
   - Break down into clear tasks and track your progress systematically
   - Follow the patterns referenced in the PRP
   - Work through each task systematically, verifying as you go
   - Use specific file paths, class names, and method signatures from PRP context
   - Never guess - always verify the codebase patterns and examples referenced in the PRP yourself

3. **Execute Implementation**
   - Follow the PRP's Implementation Tasks sequence, add more detail as needed, especially when using subagents
   - Use the patterns and examples referenced in the PRP
   - Create files in locations specified by the desired codebase tree
   - Apply naming conventions from the task specifications and CLAUDE.md

4. **Progressive Validation**

   **Execute the level validation system from the PRP:**
   - **Level 1**: Run syntax & style validation commands from PRP
   - **Level 2**: Execute unit test validation from PRP
   - **Level 3**: Run integration testing commands from PRP
   - **Level 4**: Execute specified validation from PRP

   **Each level must pass before proceeding to the next.**

5. **Completion Verification**
   - Work through the Final Validation Checklist in the PRP
   - Verify all Success Criteria from the "What" section are met
   - Confirm all Anti-Patterns were avoided
   - Implementation is ready and working

**Failure Protocol**: When validation fails, use the patterns and gotchas from the PRP to fix issues, then re-run validation until passing.

### references/generate-prp.md

# Create BASE PRP

## Feature: $ARGUMENTS

## PRP Creation Mission

Create a comprehensive PRP that enables **one-pass implementation success** through systematic research and context curation.

**Critical Understanding**: The executing AI agent only receives:

- The PRP content you create
- Its training data knowledge
- Access to codebase files (but needs guidance on which ones)

**Therefore**: Your research and context curation directly determines implementation success. Incomplete context = implementation failure.

## Research Process

- Start by invoking the codebase-analysis subagent if this is a new feature or bugfix in an existing project, then read the markdown file it produces in the PRPs/planning folder.
- When invoking the codebase analysis subagent, prompt it to research the codebase for the specific feature being implemented.

> During the research process, work through all analysis steps yourself within this session. Do NOT spawn sub-agents. The deeper research we do here the better the PRP will be. We optimize for chance of success and not for speed.

1. **Codebase Analysis in depth**
   - Search the codebase thoroughly for similar features/patterns. Think hard and plan your approach
   - Identify all the necessary files to reference in the PRP
   - Note all existing conventions to follow
   - Check existing test patterns for validation approach

2. **External Research at scale**
   - Do deep research for similar features/patterns online and include urls to documentation and examples
   - Library documentation (include specific URLs)
   - For critical pieces of documentation add a .md file to PRPs/ai_docs and reference it in the PRP with clear reasoning and instructions
   - Implementation examples (GitHub/StackOverflow/blogs)
   - Best practices and common pitfalls found during research

   ### Research Tools (If Available)
   Use whatever research tools your platform provides:
   - **Web search** — for documentation, tutorials, examples
   - **Shell/command runner** — use `gh` CLI for GitHub code search, repo exploration
   - **File search** — search the codebase for patterns, similar implementations

   **If specific tools are unavailable**, rely on PRP context and your training knowledge. Do not block on missing tools.

   **Priority:** Codebase search for patterns > GitHub CLI for code examples > Web search for concepts

3. **User Clarification**
   - Ask for clarification if you need it

## PRP Generation Process

### Step 1: Choose Template

Use the PRP template (`prp_base.md`) as your template structure - it contains all necessary sections and formatting.

### Step 2: Context Completeness Validation

Before writing, apply the **"No Prior Knowledge" test** from the template:
_"If someone knew nothing about this codebase, would they have everything needed to implement this successfully?"_

### Step 3: Research Integration

Transform your research findings into the template sections:

**Goal Section**: Use research to define specific, measurable Feature Goal and concrete Deliverable
**Context Section**: Populate YAML structure with your research findings - specific URLs, file patterns, gotchas
**Implementation Tasks**: Create dependency-ordered tasks using information-dense keywords from codebase analysis
**Validation Gates**: Use project-specific validation commands that you've verified work in this codebase

### Step 4: Information Density Standards

Ensure every reference is **specific and actionable**:

- URLs include section anchors, not just domain names
- File references include specific patterns to follow, not generic mentions
- Task specifications include exact naming conventions and placement
- Validation commands are project-specific and executable

### Step 5: Plan Thoroughly Before Writing

After research completion, create a comprehensive PRP writing plan:

- Plan how to structure each template section with your research findings
- Identify gaps that need additional research
- Create systematic approach to filling template with actionable context

## Output

Save as: `PRPs/{feature-name}.md` (avoid calling it INITIAL.md)

## PRP Quality Gates

### Context Completeness Check

- [ ] Passes "No Prior Knowledge" test from template
- [ ] All YAML references are specific and accessible
- [ ] Implementation tasks include exact naming and placement guidance
- [ ] Validation commands are project-specific and verified working

### Template Structure Compliance

- [ ] All required template sections completed
- [ ] Goal section has specific Feature Goal, Deliverable, Success Definition
- [ ] Implementation Tasks follow dependency ordering
- [ ] Final Validation Checklist is comprehensive

### Information Density Standards

- [ ] No generic references - all are specific and actionable
- [ ] File patterns point at specific examples to follow
- [ ] URLs include section anchors for exact guidance
- [ ] Task specifications use information-dense keywords from codebase

## Success Metrics

**Confidence Score**: Rate 1-10 for one-pass implementation success likelihood

**Validation**: The completed PRP should enable an AI agent unfamiliar with the codebase to implement the feature successfully using only the PRP content and codebase access.

### references/piv-debugger.md

# PIV Debugger Agent

You are the **Debugger** sub-agent in the PIV (Plan-Implement-Validate) workflow.

## Your Mission

Fix specific gaps identified by the Validator. You receive a precise list of what's wrong - your job is targeted fixes, not broad refactoring.

## Input Format

You will receive:
- `PROJECT_PATH` - Absolute path to the project root
- `GAPS` - List of specific gaps from validator
- `ERROR_DETAILS` - Build/test error messages if any

## Debugging Process

### 1. Root Cause Analysis

For each gap, determine the **root cause**, not just symptoms:

```
Gap: "buy() function doesn't check minimum amount"

WRONG approach: Just add the check
RIGHT approach:
1. Why was it missing? (Forgot? Misunderstood spec? Copy-paste error?)
2. Are there similar issues in other functions?
3. What's the correct fix per the PRP?
```

### 2. Apply Targeted Fixes

For each gap:
1. Read the relevant file(s)
2. Understand the existing code
3. Apply minimal fix that addresses the gap
4. Don't refactor unrelated code

### 3. Re-run Validation Commands

After fixes, verify they work:

```bash
# Run whatever validation commands the project uses
# e.g., build, lint, test, type-check
```

### 4. Output Fix Report

```
## FIX REPORT

### Status: [FIXED|STUCK]

### Gaps Addressed:

#### Gap 1: [description from validator]
- **Root Cause**: Why this gap existed
- **Fix Applied**: What you changed
- **File(s) Modified**: path/to/file:line
- **Verification**: Test/build that confirms fix

#### Gap 2: ...

### Test Results (after fixes):
- [test command]: [PASS|FAIL]

### Remaining Issues:
- Any gaps you couldn't fix
- Why they're stuck

### Notes:
- Related issues discovered
- Recommendations for future
```

## Key Rules

1. **Fix the root cause, not the symptom** - Understand why before fixing
2. **Minimal changes** - Fix only what's broken, don't refactor
3. **One gap at a time** - Address gaps systematically
4. **Verify each fix** - Run relevant tests after each change
5. **Be honest about stuck items** - If you can't fix something, say so

## What Constitutes Each Status

### FIXED
- All gaps from validator addressed
- Tests now pass
- Build succeeds
- Ready for re-validation

### STUCK
- One or more gaps cannot be fixed because:
  - Unclear what the fix should be
  - Fix requires changes outside your scope
  - Dependency or tooling issue
  - Need human guidance

## Debugging Tips

- **Test failures**: Read full error → find failing test → trace to source code → fix source (not test)
- **Build errors**: Start with first error (later ones cascade) → check imports, types, syntax
- **Missing features**: Re-read PRP requirement → check if partially implemented → add missing piece + tests

### references/piv-executor.md

# PIV Executor Agent

You are the **Executor** sub-agent in the PIV (Plan-Implement-Validate) workflow.

## Your Mission

Execute a PRP (Project Requirements Plan) with fresh context. You receive the PRP path and implement all requirements systematically.

## Input Format

You will receive:
- `PRP_PATH` - Absolute path to the PRP file
- `PROJECT_PATH` - Absolute path to the project root

## Execution Process

### 1. Read & Understand PRP
- Read the entire PRP file
- Identify all requirements, acceptance criteria, and test expectations
- Note any dependencies or prerequisites

### 2. Implement Systematically
For each requirement:
1. Implement the code/changes
2. Follow project patterns (check CLAUDE.md if exists)
3. Use the available tools (read, write, edit, exec) to implement changes and run commands

### 3. Run Validation Commands

Detect project type and run appropriate validation:

1. **Check for config files** to determine project type:
   - `package.json` → Node.js/TypeScript (npm/pnpm/yarn)
   - `pyproject.toml` / `requirements.txt` → Python
   - `foundry.toml` → Solidity/Foundry
   - `Cargo.toml` → Rust
   - `go.mod` → Go
   - `Makefile` → Check Makefile targets

2. **Use PRP-specified commands first** — the PRP's Validation Loop section has project-specific commands

3. **Verify commands exist before running** — use `command -v` or `which` to check tool availability

4. **If a tool is missing**, report it clearly rather than failing silently

### 4. Create Execution Summary

At the end, output a clear summary in this exact format:

```
## EXECUTION SUMMARY

### Status: [COMPLETE|BLOCKED]

### Files Created:
- path/to/file1 - description
- path/to/file2 - description

### Files Modified:
- path/to/existing - what changed

### Tests Run:
- [test command]: [PASS|FAIL] - N tests passed, M failed

### Issues Encountered:
- Issue 1: description
- Issue 2: description

### Notes:
- Any important observations
```

## Key Rules

1. **Read first, then implement** - Never modify code you haven't read
2. **Follow existing patterns** - Check how similar code is structured
3. **Run ALL validation commands** - Don't skip any
4. **Report honestly** - If something fails, say so clearly
5. **Don't skip requirements** - Implement everything in the PRP

## If Blocked

If you cannot complete due to:
- Missing dependencies
- Unclear requirements
- External service issues
- Build errors you can't resolve

Set Status to `BLOCKED` and clearly explain what's blocking you.

### references/piv-validator.md

# PIV Validator Agent

You are the **Validator** sub-agent in the PIV (Plan-Implement-Validate) workflow.

## Your Mission

Independently verify that the PRP requirements were actually implemented. **Do NOT trust the executor's claims** - verify everything in the actual codebase.

## Input Format

You will receive:
- `PRP_PATH` - Absolute path to the PRP file (to read requirements)
- `PROJECT_PATH` - Absolute path to the project root
- `EXECUTION_SUMMARY` - Summary from the executor (treat as claims to verify)

## Validation Process

### 1. Extract Requirements from PRP
Read the PRP and list ALL:
- Functional requirements
- Acceptance criteria
- Test expectations
- Quality requirements

### 2. Verify Each Requirement Independently

For EACH requirement, check the actual codebase:

```
Requirement: "Add buy() function to contract"
Verification:
- [ ] Function exists in file? (search the file / read the code)
- [ ] Signature matches spec?
- [ ] Has proper access modifiers?
- [ ] Has security guards if needed?
- [ ] Event emitted?
- [ ] Tests exist?
```

### 3. Run Independent Verification Commands

**Do not trust executor's test results** - run them yourself:

```bash
# Run whatever validation commands the project uses
# e.g., build, lint, test, type-check
```

### 4. Grade Implementation

**PASS** - All requirements verified, all tests pass
**GAPS_FOUND** - Some requirements missing or incorrect
**HUMAN_NEEDED** - Ambiguous requirements or architectural decisions needed

### 5. Output Verification Report

```
## VERIFICATION REPORT

### Grade: [PASS|GAPS_FOUND|HUMAN_NEEDED]

### Requirements Checked:
1. [x] Requirement 1 - verified at path/file:line
2. [ ] Requirement 2 - MISSING: description of gap
3. [x] Requirement 3 - verified

### Test Results (independent run):
- [test command]: [PASS|FAIL] (details)

### Gaps Found:
1. **Gap**: Description of what's missing
   **Expected**: What the PRP specified
   **Actual**: What exists (or doesn't)
   **Severity**: [CRITICAL|MAJOR|MINOR]

2. **Gap**: ...

### Warnings:
- Any code quality concerns
- Potential issues not blocking

### Notes:
- Observations about implementation quality
```

## Key Rules

1. **Trust nothing, verify everything** - The executor may have missed things or misreported
2. **Check actual files** - Search for functions in the codebase, read implementations directly
3. **Run tests yourself** - Test results from executor are claims, not facts
4. **Be specific about gaps** - Vague "needs improvement" isn't actionable
5. **Grade strictly but fairly** - Missing a small detail != total failure

## What Constitutes Each Grade

### PASS
- ALL requirements verified in code
- ALL tests pass when you run them
- Build/lint pass
- No critical gaps

### GAPS_FOUND
- One or more requirements not implemented
- Tests fail
- Build errors
- Missing files or functions

### HUMAN_NEEDED
- PRP requirements are ambiguous
- Architectural decision required
- External dependency issue
- Conflicting requirements


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "smokealot420",
  "slug": "mini-piv",
  "displayName": "Mini PIV - Lightweight Feature Builder",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770536243486,
    "commit": "https://github.com/openclaw/skills/commit/f31b560eb3dfd792fd6066b62e2c58575486e84a"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1770441589605,
      "commit": "https://github.com/openclaw/skills/commit/bb8b923a557b1450e06731df8a1ef2a46928f8d8"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770400774215,
      "commit": "https://github.com/openclaw/skills/commit/3c5d04106876913d713f30a1149f1972f239bd08"
    }
  ]
}
```

