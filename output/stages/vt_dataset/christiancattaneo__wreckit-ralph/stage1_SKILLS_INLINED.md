---
name: wreckit-ralph
description: >
  Bulletproof AI code verification. The agent IS the engine — no external tools required.
  Spawns parallel verification workers that slop-scan, type-check, mutation-test, and
  cross-verify before shipping. Language-agnostic. Framework-agnostic.
  Use when: (1) Building new projects and need verified, tested code ("build X with tests"),
  (2) Migrating/rebuilding codebases ("rewrite in TypeScript"), (3) Fixing bugs with proof
  nothing else broke ("fix this bug, verify no regressions"), (4) Auditing existing code
  quality ("audit this project", "how good are these tests?"), (5) Any request mentioning
  "wreckit", "mutation testing", "verification", "proof bundle", "code audit", or
  "bulletproof". Produces a proof bundle (.wreckit/) with gate results and Ship/Caution/Blocked verdict.
metadata:
  openclaw:
    platforms: [macos, linux]
    notes: "Uses sessions_spawn for parallel verification swarms. Requires maxSpawnDepth >= 2."
---

# wreckit-ralph — Bulletproof AI Code Verification

Build it. Break it. Prove it works.

## Philosophy

AI can't verify itself. Structure the pipeline so it can't silently agree with itself.
Separate Builder/Tester/Breaker roles across fresh contexts. Use independent oracles.

> **Full 14-step framework:** `references/verification-framework.md`

## Modes

Auto-detected from context:

| Mode | Trigger | Description |
|------|---------|-------------|
| 🟢 BUILD | Empty repo + PRD | Full pipeline for greenfield |
| 🟡 REBUILD | Existing code + migration spec | BUILD + behavior capture + replay |
| 🔴 FIX | Existing code + bug report | Fix, verify, check regressions |
| 🔵 AUDIT | Existing code, no changes | Verify and report only |

## Gates

Read the gate file before executing it. Each contains: question, checks, pass/fail criteria.

| Gate | BUILD | REBUILD | FIX | AUDIT | File |
|------|-------|---------|-----|-------|------|
| AI Slop Scan | ✅ | ✅ | ✅ | ✅ | `references/gates/slop-scan.md` |
| Type Check | ✅ | ✅ | ✅ | ✅ | `references/gates/type-check.md` |
| Ralph Loop | ✅ | ✅ | ✅ | ❌ | `references/gates/ralph-loop.md` |
| Test Quality | ✅ | ✅ | ✅ | ✅ | `references/gates/test-quality.md` |
| Mutation Kill | ✅ | ✅ | ✅ | ✅ | `references/gates/mutation-kill.md` |
| Cross-Verify | ✅ | ❌ | ❌ | ❌ | `references/gates/cross-verify.md` |
| Behavior Capture | ❌ | ✅ | ❌ | ❌ | `references/gates/behavior-capture.md` |
| Regression | ❌ | ✅ | ✅ | ❌ | `references/gates/regression.md` |
| SAST | ❌ | ❌ | ✅ | ✅ | `references/gates/sast.md` |
| LLM-as-Judge | opt | opt | opt | opt | `references/gates/llm-judge.md` |
| Proof Bundle | ✅ | ✅ | ✅ | ✅ | `references/gates/proof-bundle.md` |

## Scripts

Deterministic helpers — run these, don't rewrite them:

- `scripts/detect-stack.sh [path]` — auto-detect language, framework, test runner → JSON
- `scripts/check-deps.sh [path]` — verify all dependencies exist in registries
- `scripts/slop-scan.sh [path]` — scan for placeholders, template artifacts, dead code
- `scripts/mutation-test.sh [path] [test-cmd]` — automated mutation testing (up to 20 mutations)
- `scripts/coverage-stats.sh [path]` — extract raw coverage numbers from test runner

## Swarm Architecture

For multi-gate parallel execution, read `references/swarm/orchestrator.md`.

**Quick overview:**
```
Main agent → wreckit orchestrator (depth 1)
  ├─ Planning: Architect worker
  ├─ Building: Sequential Implementer workers
  ├─ Verification: Parallel gate workers
  ├─ Sequential: Cross-verify / regression / judge
  └─ Decision: Proof bundle → Ship / Caution / Blocked
```

**Critical:** Read `references/swarm/collect.md` before spawning workers.
Never fabricate results. Wait for all workers to report back.
Worker output format: `references/swarm/handoff.md`.

**Config required:**
```json
{ "agents.defaults.subagents": { "maxSpawnDepth": 2, "maxChildrenPerAgent": 8 } }
```

## Decision Framework

| Verdict | Criteria |
|---------|----------|
| **Ship** ✅ | All gates pass, ≥95% mutation kill, zero slop |
| **Caution** ⚠️ | All pass but mutation kill 90-95%, or minor slop in non-critical |
| **Blocked** 🚫 | Any gate fails, hallucinated deps, <90% mutation kill |

## Running an Audit (Single-Agent, No Swarm)

For small projects or when swarm isn't needed, run gates sequentially:

1. `scripts/detect-stack.sh` → know your target
2. `scripts/check-deps.sh` → verify deps are real (not hallucinated)
3. `scripts/slop-scan.sh` → find placeholders, template artifacts
4. Run type checker (from detect-stack output) → `references/gates/type-check.md`
5. Run tests + `scripts/coverage-stats.sh` → `references/gates/test-quality.md`
6. `scripts/mutation-test.sh` → `references/gates/mutation-kill.md`
7. Read + execute `references/gates/sast.md`
8. Read + execute `references/gates/proof-bundle.md` → write `.wreckit/`

## Quick Start

```
"Use wreckit-ralph to audit [project]. Don't change anything."
"Use wreckit-ralph to build [project] from this PRD."
"Use wreckit-ralph to fix [bug]. Prove nothing else breaks."
"Use wreckit-ralph to rebuild [project] in [framework]."
```

## Dashboard

`assets/dashboard/` contains a local web dashboard for viewing proof bundles across repos.
Run: `node assets/dashboard/server.mjs` (port 3939). Reads `.wreckit/dashboard.json` from projects.

## [Additional Markdown]

### references/gates/behavior-capture.md

# Gate: Behavior Capture + Deterministic Replay (REBUILD mode only)

**Question:** Does the new code behave identically to the old code?

## Process

**Before touching anything:**
1. Record all inputs → outputs from existing codebase (API calls, function returns, CLI outputs)
2. Save as golden fixtures in `.wreckit/golden/`

**After rebuilding:**
3. Replay all golden fixtures through the new code
4. Diff outputs

## Pass/Fail

- **Pass:** Identical outputs for all captured inputs (or documented, justified differences).
- **Fail:** Any unexpected output difference.

### references/gates/cross-verify.md

# Gate: Cross-Verify (BUILD mode only)

**Question:** If you only had the tests and the PRD, would you write the same code?

## Process

1. Take the final test suite + PRD
2. In a **fresh session** (different model if possible): generate a new implementation from ONLY tests and PRD
3. Diff the two implementations
4. Small diffs (style, naming) = fine
5. Large diffs (different algorithms, missing features) = investigate

## Pass/Fail

- **Pass:** Core logic is structurally similar. No missing features in either version.
- **Fail:** Re-generated version is fundamentally different → tests don't specify behavior well enough, or original took a wrong path.

### references/gates/llm-judge.md

# Gate: LLM-as-Judge (optional, all modes)

**Question:** Does this meet subjective quality criteria?

Only runs when PRD includes subjective items (UX, design, readability, tone).
Skip entirely for pure backend/library work.

## Process

For each subjective criterion:
1. Present criterion + implementation to a **fresh session**
2. Binary pass/fail judgment with reasoning
3. Fail → specific, actionable feedback → loop back to Ralph loop Phase 2

## Examples

- "Navigation should be intuitive"
- "Error messages should be helpful, not cryptic"
- "Code should be readable by a junior developer"
- "API design should follow REST conventions"

## Pass/Fail

- **Pass:** All subjective criteria pass.
- **Fail:** Any criterion fails → return with specific feedback.
- **Cap:** Max 3 judge iterations per criterion. Still failing → Caution in proof bundle.

### references/gates/mutation-kill.md

# Gate: Mutation Kill

**Question:** Do the tests actually catch bugs, or do they just run green?

## Process

Generate mutations — small, realistic code changes that SHOULD break something:

- Flip boolean conditions (`if (x > 0)` → `if (x < 0)`)
- Remove null checks
- Swap function arguments
- Change boundary values (`>=` → `>`)
- Remove error handling
- Return early before side effects

For each mutation:
1. Apply mutation to a copy (never mutate real code)
2. Run test suite against mutated copy
3. Tests still pass → **mutation survived** (tests are weak here)
4. Revert mutation, record result

## External Tools (optional, better)

- **Stryker** (JS/TS) — real mutation framework, much more thorough
- **mutmut** (Python)
- **cargo-mutants** (Rust)

If available, prefer external tools over AI-generated mutations.

## Pass/Fail

- **Pass:** ≥95% of mutations killed
- **Caution:** 90-95% kill rate
- **Fail:** <90% kill rate — tests are not trustworthy

### references/gates/proof-bundle.md

# Gate: Proof Bundle (all modes, always last)

**Question:** Can you prove it works?

## Output Structure

Commit to repo:
```
.wreckit/
├── proof.json             # Gate results, timestamps, pass/fail, mode, iterations
├── plan.md                # Final IMPLEMENTATION_PLAN.md state
├── slop-report.md         # AI slop findings
├── type-check.log         # Raw type checker output
├── test-quality.md        # Assertion density, coverage, edge cases
├── mutations.md           # Mutation kill results + survivors
├── judge-review.md        # LLM-as-judge results (if applicable)
├── cross-verify.md        # Re-gen diff (BUILD mode)
├── behavior-capture.md    # Golden fixtures (REBUILD mode)
├── regression.md          # Regression results (REBUILD/FIX mode)
├── security-review.md     # SAST findings (FIX mode)
├── dashboard.json         # Machine-readable results for dashboard
└── decision.md            # Ship / Caution / Blocked + reasoning
```

## Decision Framework

| Verdict | Criteria |
|---------|----------|
| **Ship** ✅ | All gates pass, ≥95% mutation kill, zero slop, subjective met |
| **Caution** ⚠️ | All gates pass, mutation kill 90-95%, or minor slop in non-critical, or judge needed 2+ iterations |
| **Blocked** 🚫 | Any gate fails, hallucinated deps, <90% mutation kill, or hard cap hit |

### references/gates/ralph-loop.md

# Gate: Ralph Loop

**Question:** Does the implementation satisfy the requirements?

The Ralph loop is the BUILD engine. Three phases, fresh context per iteration.

## Phase 1: Planning (no code)

1. Read PRD/spec/issue and existing codebase
2. Gap analysis: compare requirements against current code
3. Produce `IMPLEMENTATION_PLAN.md` — prioritized task list, single source of truth
4. Each task: one sentence, no "and"
5. **No code changes in this phase.**

Usually 1-2 iterations. Regenerate plan if it drifts — cheaper than salvaging.

## Phase 2: Building (one task per iteration, fresh context)

Each iteration is a **fresh session**. Context accumulation causes hallucination.

1. Read `IMPLEMENTATION_PLAN.md` + relevant code (nothing else)
2. Pick highest-priority incomplete task
3. Investigate codebase (don't assume)
4. Implement ONE task only
5. Run backpressure gates: slop scan + type check on diff
6. Gates pass → run tests, commit, update plan, exit
7. Gates fail → fix in same iteration, re-run
8. Exit → fresh context → next iteration

**Why fresh context:** No accumulated mistakes. Full token budget for THIS task. Reduced hallucination. Natural checkpoints.

**Backpressure:** Loop CANNOT advance past a failing gate. Environment rejects bad work automatically.

## Phase 3: Verification (after all tasks complete)

1. All tasks in plan marked complete
2. All programmatic gates passing
3. Run remaining gates (test quality, mutation kill, etc.)
4. Verification fails → loop back to Phase 2 with fix tasks

## Worker Roles

| Role | Use For |
|------|---------|
| **Architect** | Phase 1: design, data modeling, API contracts |
| **Implementer** | Phase 2: write code, implement features |
| **Tester** | Phase 2: test authoring, edge cases |
| **Reviewer** | Phase 3: code review, quality assessment |

Each role is a prompt prefix. One worker, one role, one task.

## Stopping Conditions

- ✅ All tasks complete + all gates pass
- ⚠️ Hard cap hit (default: 50 iterations) → Blocked with all evidence
- 🛑 Manual stop (`/stop` or `/subagents kill all`)

### references/gates/regression.md

# Gate: Regression (REBUILD + FIX modes)

**Question:** Did we break anything that was working?

## Process

Run the ENTIRE existing test suite (not just new tests).

## Pass/Fail

- **Pass:** All previously-passing tests still pass.
- **Fail:** Any previously-passing test now fails.

### references/gates/sast.md

# Gate: SAST (FIX + AUDIT modes)

**Question:** Did the fix introduce new vulnerabilities?

## Checks

Review the diff (not the whole codebase) for:
- SQL injection, XSS, command injection, path traversal
- Hardcoded secrets or credentials
- Missing input validation
- Missing error handling
- Auth/authz bypass
- Insecure defaults

## Pass/Fail

- **Pass:** Diff introduces zero new security concerns.
- **Fail:** Any new vulnerability in the diff.

### references/gates/slop-scan.md

# Gate: AI Slop Scan

**Question:** Is this real code or confident-sounding garbage?

## Checks

- **Hallucinated dependencies** — imports/requires for packages that don't exist in any registry
- **Phantom imports** — importing from modules that don't exist in the project
- **Placeholder code** — `TODO`, `FIXME`, `implement this`, `pass`, `...`, empty function bodies
- **Template artifacts** — lorem ipsum, example.com URLs, hardcoded test credentials, `YOUR_API_KEY_HERE`
- **Dead code** — functions defined but never called, unreachable branches
- **Confident nonsense** — syntactically valid code that does nothing meaningful (e.g., try/catch that catches and ignores)

## Scripts

Run `scripts/check-deps.sh` for deterministic dependency verification against registries.

## Pass/Fail

- **Pass:** Zero hallucinated deps, zero phantom imports, no placeholder code in production paths.
- **Fail:** Any hallucinated dependency is an automatic fail. Placeholders in production code = fail.

**Severity:** Hallucinated deps = BLOCKER (stop everything). Placeholders = FAIL. Dead code = WARN.

### references/gates/test-quality.md

# Gate: Test Quality

**Question:** Are the tests actually testing anything?

## Checks (NOT just line coverage)

- **Assertion density per test** — tests with zero or one assertion are suspect
- **Branch coverage** — did both sides of every if/else execute?
- **Edge case presence** — tests for: empty input, null, boundary values, error paths?
- **Independence** — does each test fail independently or share mutable state?
- **Naming** — do test names describe behavior or just method names?

## Scripts

Run `scripts/coverage-stats.sh` for raw coverage numbers, then AI-analyze the test files.

## Pass/Fail

- **Pass:** Every public function has ≥1 test with ≥2 meaningful assertions. Edge cases covered for critical paths.
- **Fail:** Any public function with zero tests. Any test that's just `expect(true).toBe(true)`.

### references/gates/type-check.md

# Gate: Type Check

**Question:** Does it compile?

## Process

Run `scripts/detect-stack.sh` to auto-detect language, then execute:

| Language | Command |
|----------|---------|
| TypeScript | `tsc --noEmit` |
| Python | `mypy --strict` (or `pyright`) |
| Rust | `cargo check` |
| Go | `go vet ./...` |
| Java/Kotlin | `./gradlew compileJava` or `mvn compile` |
| Swift | `swift build` |
| No type system | Skip gate, note in proof bundle |

## Pass/Fail

- **Pass:** Zero type errors.
- **Fail:** Any type error. No exceptions.

### references/swarm/collect.md

# Worker Completion Protocol (Collect Pattern)

## The Problem

The orchestrator spawns parallel workers via `sessions_spawn`. Worker results arrive
asynchronously via announce messages. If the orchestrator doesn't wait, it will
**fabricate results** — this happened on the first midas-mcp audit (Feb 16, 2026).

## The Rule

**NEVER write the proof bundle until ALL spawned workers have reported back.**
**NEVER make up results for workers that haven't responded.**
**NEVER assume a worker succeeded or failed without its actual announce message.**

## Collect Protocol

### Step 1: Track spawned workers

Before spawning, create a checklist:
```
WORKERS_EXPECTED:
- wreckit-slop: PENDING
- wreckit-typecheck: PENDING
- wreckit-testquality: PENDING
- wreckit-mutation: PENDING
- wreckit-security: PENDING
```

### Step 2: Spawn all parallel workers

Spawn all at once. Each worker's task must end with:
```
"When complete, your results will announce back automatically. Include your label
and PASS/FAIL/WARN status in the first line of your response."
```

### Step 3: Wait for announces

After spawning, the orchestrator should **stop and wait**. Worker completions
arrive as announce messages in the orchestrator's session.

As each announce arrives, update the checklist:
```
WORKERS_EXPECTED:
- wreckit-slop: PASS ✅ (received)
- wreckit-typecheck: PASS ✅ (received)
- wreckit-testquality: PENDING ⏳
- wreckit-mutation: PENDING ⏳
- wreckit-security: PASS ✅ (received)
```

### Step 4: Check completion

After each announce, check: are ALL workers complete?
- **YES** → proceed to proof bundle
- **NO** → continue waiting

### Step 5: Timeout

If a worker hasn't reported after 5 minutes:
1. Check `subagents list` to see if it's still running
2. If still running → wait longer (up to 10 min)
3. If crashed/gone → mark as ERROR, note in proof bundle
4. **NEVER fill in fake results**

## What WRONG Looks Like

```
❌ Orchestrator spawns 5 workers
❌ Only 1 completes
❌ Orchestrator writes proof bundle with results for all 5
❌ 4 results are fabricated
```

## What RIGHT Looks Like

```
✅ Orchestrator spawns 5 workers
✅ Waits for all 5 announces
✅ 4 complete, 1 times out
✅ Proof bundle shows 4 real results + 1 ERROR (timed out)
✅ Decision based only on real data
```

### references/swarm/handoff.md

# Worker Handoff Format

Every worker reports back with this structured format. No exceptions.

## Template

```
## [Gate Name] Result

**Status:** PASS | FAIL | WARN | ERROR
**Label:** wreckit-[gate-name]
**Duration:** Xs
**Summary:** One-line description

### What Was Done
[specific actions taken, files checked, commands run]

### Findings
- Finding 1 (severity: blocker/warning/info)
- Finding 2 ...

### Evidence
[raw output, file paths, test results]

### Known Issues
[anything incomplete or uncertain]

### Recommendation
[what to do about it — specific, actionable]
```

## Rules

- **First line of announce must include label + status** (for orchestrator parsing)
- **Bad handoff:** "Looks fine." 
- **Good handoff:** "Slop scan found 2 phantom imports in `src/utils.ts` (lines 3, 17) — `import { foo } from './nonexistent'`. phantom-pkg returns 404 on npm. Recommendation: remove both."
- **If the gate errors out**, still report with Status: ERROR and explain what went wrong
- **Never omit the Status field** — orchestrator depends on it for the collect pattern

### references/swarm/orchestrator.md

# Swarm Orchestrator Pattern

## Architecture

```
Main agent → wreckit orchestrator (depth 1)
  ├─ PHASE 1: Planning
  │   └→ Architect worker (depth 2)
  ├─ PHASE 2: Building (sequential)
  │   ├→ Implementer worker 1 (depth 2)
  │   ├→ Implementer worker 2 (depth 2)
  │   └→ ... (one fresh worker per task)
  ├─ PHASE 3: Parallel Verification
  │   ├→ Slop scan worker (depth 2)
  │   ├→ Type check worker (depth 2)
  │   ├→ Test quality worker (depth 2)
  │   ├→ Mutation kill worker (depth 2)
  │   └→ Security review worker (depth 2)
  ├─ PHASE 4: Sequential Verification
  │   ├→ Cross-verify / Regression
  │   └→ LLM-as-judge (if needed)
  └─ PHASE 5: Decision
      └→ Proof bundle → Ship / Caution / Blocked
```

## Config Required

```json
{
  "agents": {
    "defaults": {
      "subagents": {
        "maxSpawnDepth": 2,
        "maxChildrenPerAgent": 8,
        "maxConcurrent": 8
      }
    }
  }
}
```

## Spawning Workers

**Orchestrator** (depth 1):
```
sessions_spawn with:
  task: [full context: project path, mode, PRD, acceptance criteria]
  label: "wreckit-orchestrator"
```

**Planning** (depth 2, from orchestrator):
```
sessions_spawn with:
  task: "Architect role. Read PRD at [path]. Gap analysis. Produce IMPLEMENTATION_PLAN.md."
  label: "wreckit-architect"
```

**Build** (depth 2, sequential, one per task):
```
sessions_spawn with:
  task: "Implementer role. Task: [description]. Implement ONE task. Type check + slop scan. Commit."
  label: "wreckit-build-N"
```

**Verification** (depth 2, parallel):
```
sessions_spawn with:
  task: "[Gate name]: Check [project]. Report as structured handoff per swarm/handoff.md."
  label: "wreckit-[gate]"
  model: "anthropic/claude-sonnet-4-20250514"  # cheaper for analysis
```

## CRITICAL: Worker Completion

**DO NOT fabricate results.** Use the collect pattern in `swarm/collect.md`.
The orchestrator MUST wait for ALL workers to complete before writing the proof bundle.

## Cost Control

| Role | Model | Why |
|------|-------|-----|
| Orchestrator | Opus | Ship/caution/blocked decisions |
| Architect | Opus | Planning needs judgment |
| Implementer | Opus | Coding needs quality |
| Slop scan | Sonnet | Analysis, not generation |
| Type check | Haiku | Just runs a command |
| Test quality | Sonnet | Analysis |
| Mutation kill | Sonnet | Simple mutations + runs tests |
| Security | Sonnet | Pattern recognition |
| Cross-verify | Opus | Regenerate quality code |
| LLM-as-judge | Opus | Subjective judgment |

## Failure Handling

- **Fail-fast:** Hallucinated deps in slop → stop everything → Blocked
- **Complete parallel gates:** Type check fails but slop passes → report both
- **Loop back:** Mutation kill fails → return to Ralph loop with "strengthen tests" tasks
- **Hard cap:** 50 iterations total. Still failing → Blocked with all evidence
- **Cascade stop:** `/stop` or `/subagents kill all` halts swarm

### references/verification-framework.md

# wreckit Verification Framework — Harmonized Checklist

_The "closest-to-bulletproof" AI code verification pipeline. AI tests + scripts, but with independent checks._

**Core principle:** Use AI aggressively, but structure it so it **can't silently agree with itself.**

---

## The 14-Step Pipeline

### 1. Freeze a Formal Spec (Source of Truth)
- Write: expected behavior, error handling, constraints, security assumptions
- Extract invariants ("must always hold") + forbidden behaviors ("must never happen")
- Performance expectations included
- AI can draft this; a human should sanity-check it

### 2. Establish Independent Oracles (Anchor to Reality)
Pick at least one:
- Reference implementation (trusted library / known-good version)
- Brute-force "slow but obviously correct" checker for small inputs
- Golden tests with hand-verified expected outputs
- Metamorphic properties (relationships that must hold under transformations)

**Why:** Prevents "AI wrote code, AI wrote tests, both wrong in the same way."

### 3. Generate Tests from Spec (Separate AI Context/Model)
The test author must NOT see the implementation. Generate:
- Unit tests (core logic)
- Integration tests (module boundaries)
- Negative tests (bad inputs, malformed data)
- Boundary tests (empty, max size, extremes)
- Sequence/state tests (repeated calls, ordering, partial failures)

### 4. Adversarial Red-Team Pass
A separate AI agent assumes the code is broken and tries to prove it:
- Injection attacks
- Logic bypasses
- Malformed inputs, weird encodings
- Concurrency abuse
- Resource exhaustion

### 5. Differential Testing
- Compare output vs oracle/reference/brute-force (Step 2), at least on small/medium cases
- If multiple implementations exist, compare across them
- **One of the highest-value steps available** — catches "plausible but wrong" logic extremely well

### 6. Property-Based Testing + Fuzzing
- Encode invariants from Step 1 into properties
- Run thousands+ randomized cases
- Store failing seeds/inputs — maintain a crash corpus that grows over time

**Why:** Finds bugs nobody thought to write a test for.

### 7. Mutation Testing (The Real Judge)
- Introduce synthetic bugs, verify tests catch them
- Coverage is a *floor* (necessary, not sufficient)
- **Mutation score is the honest measure of test suite quality**
- Set a threshold and treat it as a gate

### 8. Static Analysis
- Type checking + linting
- Security scanning (SAST)
- Taint analysis
- Complexity metrics

### 9. Dynamic Analysis
- Memory sanitizers
- Undefined behavior detectors
- Race condition detectors
- Leak detectors

**Why:** Catches entire classes of bugs that no amount of test cases will find.

### 10. Performance / Load Benchmarking
- Test against realistic AND worst-case data volumes
- Time + memory thresholds
- Load/stress/concurrency tests if applicable

**Why:** AI code often "works on 10 items" but fails at 10,000.

### 11. Dependency Audit
- Verify all packages are real (not hallucinated)
- Check maintained, vulnerability-free, actually necessary
- Typosquat detection
- License checks

**Why:** One of the most AI-specific failure modes.

### 12. Deterministic, Reproducible Harness
- Pinned dependencies
- Fixed random seeds
- Logged inputs on failure
- Resource limits + timeouts
- Runtime sanitizers where available

**Why:** Without this, fuzz and property-based testing can produce non-reproducible failures — almost worse than not testing at all.

### 13. CI Integration with Regression Corpus
- Every bug becomes a permanent test
- Fuzz crashes accumulate
- Nothing runs without the full pipeline passing
- One command/script runs everything

### 14. Human Validation Anchor
- At least one hand-verified golden test case per critical path
- One sanity check that doesn't depend on any AI reasoning at all
- Business-logic security (authz rules, money movement, workflow bypass)
- Regulatory/compliance constraints
- Maintainability/architecture tradeoffs

---

## Why This Works

The strongest parts are **independence + oracles + mechanical checks**:

| Defense | What It Prevents |
|---------|-----------------|
| **Independence** (separate contexts/models, spec-only tests) | Shared blind spots |
| **Oracles/differential** (known-correct reference) | Circular reasoning |
| **Mechanical truth** (mutation testing, analyzers, dependency audits, sandbox) | AI bias |
| **Scale gates** (benchmarks + load) | "Works small, breaks big" |

---

## Role Separation (The "Three Minds" Pattern)

| Role | Job | Context |
|------|-----|---------|
| **Builder AI** | Generates code | Has spec + requirements |
| **Tester AI** | Generates tests from spec only | Fresh context, does NOT see code |
| **Breaker AI** | Tries to make it fail | Fresh context, different model if possible |

This is the main defense against shared blind spots.

---

## How This Maps to wreckit Gates

| wreckit Gate | Framework Steps |
|-------------|----------------|
| AI Slop Scan | 11 (dependency audit) + 8 (static analysis) |
| Type Check | 8 (static analysis — type checking) |
| Ralph Loop | 1 (spec) + 3 (test gen) + iterative fix |
| Test Quality | 3 (layered tests) + 6 (property/fuzz) + 7 (mutation) |
| Mutation Kill | 7 (mutation testing) — the gate |
| Proof Bundle | 13 (CI integration) + all results committed |

**Steps wreckit should add:**
- **Step 2**: Independent oracle / differential testing
- **Step 4**: Adversarial red-team (Breaker AI as separate subagent)
- **Step 5**: Differential testing
- **Step 9**: Dynamic analysis / sanitizers
- **Step 10**: Performance benchmarking gate
- **Step 12**: Deterministic harness enforcement

---

## Honest Assessment

> There is no bulletproof method. But **independent oracles + differential testing + fuzzing + mutation testing + sanitizers** is the practical ceiling, and most teams aren't doing even two of those. Getting all 14 steps running in CI puts you ahead of virtually every production codebase in existence.

### Where we're still weak (both frameworks):
- Maintainability/readability (hard to automate)
- Regulatory compliance (domain-specific)
- Formal verification (theoretical ceiling, impractical for most code)

---

_This framework is the foundation for wreckit's verification pipeline. Each step maps to a gate or subagent task. The goal: make AI-generated code trustworthy enough to ship._


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "christiancattaneo",
  "slug": "wreckit-ralph",
  "displayName": "wreckit-ralph",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771362393427,
    "commit": "https://github.com/openclaw/skills/commit/3501e2bc9e30311234fb928a03a16a2a88bad48c"
  },
  "history": []
}
```

### assets/dashboard/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>wreckit — Dashboard</title>
<style>
  :root {
    --bg: #0a0a0b;
    --surface: #141416;
    --surface2: #1c1c1f;
    --border: #2a2a2e;
    --text: #e4e4e7;
    --text2: #a1a1aa;
    --green: #22c55e;
    --green-bg: #22c55e18;
    --yellow: #eab308;
    --yellow-bg: #eab30818;
    --red: #ef4444;
    --red-bg: #ef444418;
    --blue: #3b82f6;
    --blue-bg: #3b82f618;
    --purple: #a855f7;
  }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    font-family: 'SF Mono', 'Fira Code', 'JetBrains Mono', monospace;
    background: var(--bg);
    color: var(--text);
    min-height: 100vh;
    padding: 24px;
  }

  header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 32px;
    padding-bottom: 16px;
    border-bottom: 1px solid var(--border);
  }

  .logo {
    display: flex;
    align-items: center;
    gap: 12px;
  }

  .logo h1 {
    font-size: 24px;
    font-weight: 700;
    letter-spacing: -0.5px;
  }

  .logo .hammer { font-size: 28px; }

  .stats-bar {
    display: flex;
    gap: 24px;
    font-size: 13px;
    color: var(--text2);
  }

  .stats-bar .stat {
    display: flex;
    align-items: center;
    gap: 6px;
  }

  .stats-bar .dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
  }

  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(420px, 1fr));
    gap: 16px;
  }

  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
    transition: border-color 0.2s;
  }

  .card:hover { border-color: #3a3a3e; }

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 16px;
  }

  .card-title {
    font-size: 16px;
    font-weight: 600;
  }

  .card-meta {
    font-size: 12px;
    color: var(--text2);
    margin-top: 2px;
  }

  .badge {
    font-size: 11px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 6px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }

  .badge-ship { background: var(--green-bg); color: var(--green); }
  .badge-caution { background: var(--yellow-bg); color: var(--yellow); }
  .badge-blocked { background: var(--red-bg); color: var(--red); }
  .badge-running { background: var(--blue-bg); color: var(--blue); }
  .badge-queued { background: var(--surface2); color: var(--text2); }

  .mode-tag {
    font-size: 11px;
    color: var(--text2);
    background: var(--surface2);
    padding: 2px 8px;
    border-radius: 4px;
    margin-left: 8px;
  }

  .gates {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  .gate {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 8px 12px;
    background: var(--surface2);
    border-radius: 8px;
    font-size: 13px;
  }

  .gate-icon {
    width: 20px;
    height: 20px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 11px;
    flex-shrink: 0;
  }

  .gate-pass { background: var(--green-bg); color: var(--green); }
  .gate-fail { background: var(--red-bg); color: var(--red); }
  .gate-warn { background: var(--yellow-bg); color: var(--yellow); }
  .gate-running { background: var(--blue-bg); color: var(--blue); animation: pulse 1.5s infinite; }
  .gate-pending { background: var(--surface); color: var(--text2); }
  .gate-skip { background: var(--surface); color: #555; }

  @keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
  }

  .gate-name {
    flex: 1;
    font-weight: 500;
  }

  .gate-detail {
    font-size: 11px;
    color: var(--text2);
  }

  .gate-time {
    font-size: 11px;
    color: var(--text2);
    font-variant-numeric: tabular-nums;
  }

  .progress-bar {
    width: 100%;
    height: 3px;
    background: var(--surface2);
    border-radius: 2px;
    margin-top: 16px;
    overflow: hidden;
  }

  .progress-fill {
    height: 100%;
    border-radius: 2px;
    transition: width 0.5s ease;
  }

  .progress-fill-green { background: var(--green); }
  .progress-fill-yellow { background: var(--yellow); }
  .progress-fill-red { background: var(--red); }
  .progress-fill-blue { background: var(--blue); }

  .card-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 12px;
    font-size: 11px;
    color: var(--text2);
  }

  .iterations {
    display: flex;
    align-items: center;
    gap: 4px;
  }

  .iter-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--green);
  }

  .iter-dot.fail { background: var(--red); }
  .iter-dot.current { background: var(--blue); animation: pulse 1.5s infinite; }

  .empty-state {
    text-align: center;
    padding: 80px 20px;
    color: var(--text2);
  }

  .empty-state h2 {
    font-size: 20px;
    margin-bottom: 8px;
    color: var(--text);
  }

  .empty-state p { font-size: 14px; }

  .refresh-time {
    font-size: 11px;
    color: #555;
  }

  /* Findings panel */
  .findings {
    margin-top: 12px;
    padding: 10px 12px;
    background: var(--bg);
    border-radius: 8px;
    font-size: 12px;
    max-height: 0;
    overflow: hidden;
    transition: max-height 0.3s ease;
  }

  .card.expanded .findings {
    max-height: 300px;
    overflow-y: auto;
  }

  .finding {
    padding: 4px 0;
    border-bottom: 1px solid var(--border);
    display: flex;
    gap: 8px;
  }

  .finding:last-child { border-bottom: none; }

  .finding-sev {
    font-size: 10px;
    font-weight: 600;
    padding: 1px 5px;
    border-radius: 3px;
    flex-shrink: 0;
    align-self: flex-start;
    margin-top: 2px;
  }

  .sev-blocker { background: var(--red-bg); color: var(--red); }
  .sev-warning { background: var(--yellow-bg); color: var(--yellow); }
  .sev-info { background: var(--blue-bg); color: var(--blue); }

  .click-hint {
    font-size: 10px;
    color: #444;
    cursor: pointer;
  }

  .card { cursor: pointer; }
</style>
</head>
<body>

<header>
  <div class="logo">
    <span class="hammer">🔨</span>
    <div>
      <h1>wreckit</h1>
    </div>
  </div>
  <div class="stats-bar">
    <div class="stat"><div class="dot" style="background:var(--green)"></div><span id="stat-ship">0</span> Ship</div>
    <div class="stat"><div class="dot" style="background:var(--yellow)"></div><span id="stat-caution">0</span> Caution</div>
    <div class="stat"><div class="dot" style="background:var(--red)"></div><span id="stat-blocked">0</span> Blocked</div>
    <div class="stat"><div class="dot" style="background:var(--blue)"></div><span id="stat-running">0</span> Running</div>
    <div class="refresh-time">Updated <span id="last-refresh">—</span></div>
  </div>
</header>

<div class="grid" id="grid"></div>

<script>
// wreckit dashboard — reads from .wreckit/dashboard.json in each project
// Auto-refreshes every 5 seconds

const DATA_PATH = '/api/status'; // served by dashboard server

const GATE_ICONS = {
  pass: '✓', fail: '✗', warn: '!', running: '◉', pending: '○', skip: '—'
};

function renderGate(gate) {
  return `
    <div class="gate">
      <div class="gate-icon gate-${gate.status}">${GATE_ICONS[gate.status]}</div>
      <span class="gate-name">${gate.name}</span>
      <span class="gate-detail">${gate.detail || ''}</span>
      <span class="gate-time">${gate.duration || ''}</span>
    </div>
  `;
}

function renderFindings(findings) {
  if (!findings || !findings.length) return '';
  return findings.map(f => `
    <div class="finding">
      <span class="finding-sev sev-${f.severity}">${f.severity}</span>
      <span>${f.message}</span>
    </div>
  `).join('');
}

function renderCard(run) {
  const gatesDone = run.gates.filter(g => g.status === 'pass' || g.status === 'warn').length;
  const gatesTotal = run.gates.filter(g => g.status !== 'skip').length;
  const pct = gatesTotal > 0 ? (gatesDone / gatesTotal * 100) : 0;

  const progressClass = run.decision === 'ship' ? 'green' :
    run.decision === 'caution' ? 'yellow' :
    run.decision === 'blocked' ? 'red' : 'blue';

  const badgeClass = run.decision || 'running';

  const iterDots = (run.iterations || []).map(i =>
    `<div class="iter-dot ${i.status === 'fail' ? 'fail' : i.status === 'current' ? 'current' : ''}"></div>`
  ).join('');

  return `
    <div class="card" onclick="this.classList.toggle('expanded')">
      <div class="card-header">
        <div>
          <span class="card-title">${run.repo}</span>
          <span class="mode-tag">${run.mode}</span>
          <div class="card-meta">${run.language} · ${run.framework || 'no framework'} · ${run.branch || 'main'}</div>
        </div>
        <span class="badge badge-${badgeClass}">${(run.decision || 'running').toUpperCase()}</span>
      </div>
      <div class="gates">
        ${run.gates.map(renderGate).join('')}
      </div>
      <div class="progress-bar">
        <div class="progress-fill progress-fill-${progressClass}" style="width:${pct}%"></div>
      </div>
      <div class="card-footer">
        <div class="iterations">${iterDots} <span>${run.iteration || 0}/${run.maxIterations || 50} iterations</span></div>
        <span class="click-hint">click for details</span>
      </div>
      <div class="findings">
        ${renderFindings(run.findings)}
      </div>
    </div>
  `;
}

function renderStats(runs) {
  const counts = { ship: 0, caution: 0, blocked: 0, running: 0 };
  runs.forEach(r => {
    if (r.decision) counts[r.decision]++;
    else counts.running++;
  });
  document.getElementById('stat-ship').textContent = counts.ship;
  document.getElementById('stat-caution').textContent = counts.caution;
  document.getElementById('stat-blocked').textContent = counts.blocked;
  document.getElementById('stat-running').textContent = counts.running;
}

function render(runs) {
  const grid = document.getElementById('grid');
  if (!runs.length) {
    grid.innerHTML = `
      <div class="empty-state" style="grid-column: 1/-1">
        <h2>🔨 No runs yet</h2>
        <p>Start a wreckit audit to see results here</p>
      </div>
    `;
    return;
  }
  // Sort: running first, then blocked, caution, ship
  const order = { undefined: 0, running: 0, blocked: 1, caution: 2, ship: 3 };
  runs.sort((a, b) => (order[a.decision] ?? 0) - (order[b.decision] ?? 0));
  grid.innerHTML = runs.map(renderCard).join('');
  renderStats(runs);
  document.getElementById('last-refresh').textContent = new Date().toLocaleTimeString();
}

// Fetch and render
async function refresh() {
  try {
    const res = await fetch(DATA_PATH);
    const data = await res.json();
    render(data.runs || []);
  } catch {
    // If server not running, try loading from file
    loadFromFile();
  }
}

function loadFromFile() {
  // Demo/fallback: render from inline data
  const demoEl = document.getElementById('demo-data');
  if (demoEl) {
    try {
      const data = JSON.parse(demoEl.textContent);
      render(data.runs || []);
    } catch {}
  }
}

// Auto-refresh every 5s
setInterval(refresh, 5000);

// Initial load — try file-based data first
document.addEventListener('DOMContentLoaded', () => {
  const stored = localStorage.getItem('wreckit-runs');
  if (stored) {
    try { render(JSON.parse(stored)); } catch {}
  }
  refresh();
});
</script>

<!-- Inline demo data for offline/preview -->
<script type="application/json" id="demo-data">
{
  "runs": [
    {
      "repo": "pinata-security",
      "mode": "audit",
      "language": "TypeScript",
      "framework": "none",
      "branch": "main",
      "decision": null,
      "iteration": 0,
      "maxIterations": 50,
      "gates": [
        { "name": "AI Slop Scan", "status": "pass", "detail": "0 hallucinated deps", "duration": "12s" },
        { "name": "Type Check", "status": "pass", "detail": "tsc --noEmit", "duration": "8s" },
        { "name": "Test Quality", "status": "running", "detail": "analyzing assertions..." },
        { "name": "Mutation Kill", "status": "pending" },
        { "name": "LLM-as-Judge", "status": "skip" },
        { "name": "Proof Bundle", "status": "pending" }
      ],
      "iterations": [
        { "status": "pass" }, { "status": "pass" }, { "status": "current" }
      ],
      "findings": [
        { "severity": "info", "message": "47 detection categories found, all have test coverage" },
        { "severity": "warning", "message": "3 tests have single assertions — consider strengthening" }
      ]
    },
    {
      "repo": "slopometer",
      "mode": "audit",
      "language": "TypeScript",
      "framework": "Next.js",
      "branch": "main",
      "decision": "caution",
      "iteration": 12,
      "maxIterations": 50,
      "gates": [
        { "name": "AI Slop Scan", "status": "pass", "detail": "0 issues", "duration": "9s" },
        { "name": "Type Check", "status": "pass", "detail": "tsc clean", "duration": "6s" },
        { "name": "Test Quality", "status": "warn", "detail": "72% branch coverage", "duration": "34s" },
        { "name": "Mutation Kill", "status": "warn", "detail": "91% kill rate", "duration": "2m 18s" },
        { "name": "LLM-as-Judge", "status": "skip" },
        { "name": "Proof Bundle", "status": "pass", "duration": "2s" }
      ],
      "findings": [
        { "severity": "warning", "message": "Mutation kill rate 91% — 4 survivors in scoring module" },
        { "severity": "warning", "message": "Branch coverage 72% — error paths in scanner untested" },
        { "severity": "info", "message": "AI slop detection logic itself is well-tested" }
      ]
    },
    {
      "repo": "colette",
      "mode": "audit",
      "language": "Swift",
      "framework": "SwiftUI",
      "branch": "main",
      "decision": "blocked",
      "iteration": 3,
      "maxIterations": 50,
      "gates": [
        { "name": "AI Slop Scan", "status": "fail", "detail": "2 phantom imports", "duration": "15s" },
        { "name": "Type Check", "status": "fail", "detail": "swift build — 7 errors", "duration": "22s" },
        { "name": "Test Quality", "status": "pending" },
        { "name": "Mutation Kill", "status": "pending" },
        { "name": "LLM-as-Judge", "status": "skip" },
        { "name": "Proof Bundle", "status": "pending" }
      ],
      "findings": [
        { "severity": "blocker", "message": "2 phantom imports: CloudKitSync (not in project), DesignTokens (removed)" },
        { "severity": "blocker", "message": "7 type errors in ContentView.swift — missing protocol conformance" }
      ]
    }
  ]
}
</script>

</body>
</html>
```

### assets/dashboard/server.mjs

```
#!/usr/bin/env node
/**
 * wreckit dashboard server
 * Serves the dashboard UI and provides a /api/status endpoint
 * that aggregates .wreckit/dashboard.json from all watched project paths.
 *
 * Usage:
 *   node server.mjs [--port 3939] [--projects ~/Projects/repo1,~/Projects/repo2]
 *   node server.mjs --watch ~/Projects  (auto-discover all subdirs with .wreckit/)
 */

import { createServer } from 'node:http';
import { readFile, readdir, stat } from 'node:fs/promises';
import { join, resolve, basename } from 'node:path';
import { existsSync } from 'node:fs';

const args = process.argv.slice(2);
const PORT = parseInt(getArg('--port', '3939'));
const projectsArg = getArg('--projects', '');
const watchDir = getArg('--watch', '');

function getArg(name, fallback) {
  const idx = args.indexOf(name);
  return idx >= 0 && args[idx + 1] ? args[idx + 1] : fallback;
}

// Resolve project directories
async function getProjectDirs() {
  if (projectsArg) {
    return projectsArg.split(',').map(p => resolve(p.trim()));
  }
  if (watchDir) {
    const dir = resolve(watchDir);
    const entries = await readdir(dir, { withFileTypes: true });
    const dirs = [];
    for (const entry of entries) {
      if (entry.isDirectory()) {
        const wreckitDir = join(dir, entry.name, '.wreckit');
        if (existsSync(wreckitDir)) {
          dirs.push(join(dir, entry.name));
        }
      }
    }
    return dirs;
  }
  // Default: scan ~/Projects
  const home = process.env.HOME || '/tmp';
  const defaultDir = join(home, 'Projects');
  if (existsSync(defaultDir)) {
    const entries = await readdir(defaultDir, { withFileTypes: true });
    return entries
      .filter(e => e.isDirectory())
      .map(e => join(defaultDir, e.name));
  }
  return [];
}

// Read dashboard.json from a project
async function readDashboard(projectDir) {
  const dashFile = join(projectDir, '.wreckit', 'dashboard.json');
  try {
    const raw = await readFile(dashFile, 'utf-8');
    const data = JSON.parse(raw);
    data.repo = data.repo || basename(projectDir);
    return data;
  } catch {
    return null;
  }
}

// Aggregate all project statuses
async function getStatus() {
  const dirs = await getProjectDirs();
  const runs = [];
  for (const dir of dirs) {
    const data = await readDashboard(dir);
    if (data) runs.push(data);
  }
  return { runs, timestamp: new Date().toISOString(), projectCount: dirs.length };
}

// Serve
const server = createServer(async (req, res) => {
  const url = new URL(req.url, `http://localhost:${PORT}`);

  // CORS
  res.setHeader('Access-Control-Allow-Origin', '*');

  if (url.pathname === '/api/status') {
    const status = await getStatus();
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify(status));
    return;
  }

  // Serve dashboard HTML
  if (url.pathname === '/' || url.pathname === '/index.html') {
    const html = await readFile(new URL('./index.html', import.meta.url), 'utf-8');
    res.writeHead(200, { 'Content-Type': 'text/html' });
    res.end(html);
    return;
  }

  res.writeHead(404);
  res.end('Not found');
});

server.listen(PORT, '127.0.0.1', () => {
  console.log(`🔨 wreckit dashboard → http://localhost:${PORT}`);
  console.log(`   API endpoint → http://localhost:${PORT}/api/status`);
  if (watchDir) console.log(`   Watching: ${resolve(watchDir)}`);
  else if (projectsArg) console.log(`   Projects: ${projectsArg}`);
  else console.log(`   Auto-scanning: ~/Projects/*/. wreckit/`);
});
```

### scripts/check-deps.sh

```shell
#!/usr/bin/env bash
# wreckit — verify declared dependencies exist in registries
# Usage: ./check-deps.sh [project-path]
# Outputs hallucinated deps to stdout (one per line)
# Exit 0 = all deps real, Exit 1 = hallucinated deps found

set -euo pipefail
PROJECT="${1:-.}"
cd "$PROJECT"
HALLUCINATED=()

check_npm() {
  local pkg="$1"
  # Skip scoped packages with complex names, builtins
  [[ "$pkg" == node:* ]] && return 0
  local status
  status=$(curl -s -o /dev/null -w "%{http_code}" "https://registry.npmjs.org/$pkg" 2>/dev/null || echo "000")
  if [ "$status" = "404" ]; then
    HALLUCINATED+=("npm:$pkg")
  fi
}

check_pypi() {
  local pkg="$1"
  local status
  status=$(curl -s -o /dev/null -w "%{http_code}" "https://pypi.org/pypi/$pkg/json" 2>/dev/null || echo "000")
  if [ "$status" = "404" ]; then
    HALLUCINATED+=("pypi:$pkg")
  fi
}

check_crate() {
  local pkg="$1"
  local status
  status=$(curl -s -o /dev/null -w "%{http_code}" "https://crates.io/api/v1/crates/$pkg" 2>/dev/null || echo "000")
  if [ "$status" = "404" ]; then
    HALLUCINATED+=("crate:$pkg")
  fi
}

# npm/yarn
if [ -f "package.json" ]; then
  deps=$(python3 -c "
import json,sys
d=json.load(open('package.json'))
for k in ['dependencies','devDependencies']:
  for p in d.get(k,{}):
    if not p.startswith('@types/'): print(p)
" 2>/dev/null || true)
  for pkg in $deps; do
    check_npm "$pkg"
  done
fi

# Python
if [ -f "requirements.txt" ]; then
  while IFS= read -r line; do
    pkg=$(echo "$line" | sed 's/[>=<!\[].*//;s/#.*//' | tr -d '[:space:]')
    [ -n "$pkg" ] && check_pypi "$pkg"
  done < requirements.txt
elif [ -f "pyproject.toml" ]; then
  deps=$(python3 -c "
try:
  import tomllib
except: import tomli as tomllib
with open('pyproject.toml','rb') as f: d=tomllib.load(f)
for dep in d.get('project',{}).get('dependencies',[]):
  print(dep.split('>')[0].split('<')[0].split('=')[0].split('[')[0].strip())
" 2>/dev/null || true)
  for pkg in $deps; do
    check_pypi "$pkg"
  done
fi

# Rust
if [ -f "Cargo.toml" ]; then
  deps=$(python3 -c "
try:
  import tomllib
except: import tomli as tomllib
with open('Cargo.toml','rb') as f: d=tomllib.load(f)
for dep in d.get('dependencies',{}):
  print(dep)
" 2>/dev/null || true)
  for pkg in $deps; do
    check_crate "$pkg"
  done
fi

if [ ${#HALLUCINATED[@]} -gt 0 ]; then
  echo "HALLUCINATED DEPENDENCIES FOUND:"
  for h in "${HALLUCINATED[@]}"; do
    echo "  ❌ $h"
  done
  exit 1
else
  echo "All dependencies verified in registries."
  exit 0
fi
```

### scripts/coverage-stats.sh

```shell
#!/usr/bin/env bash
# wreckit — extract raw coverage stats from test runners
# Usage: ./coverage-stats.sh [project-path]
# Outputs JSON with coverage numbers

set -euo pipefail
PROJECT="${1:-.}"
cd "$PROJECT"

# Detect stack
STACK=$(bash "$(dirname "$0")/detect-stack.sh" "$PROJECT" 2>/dev/null)
LANG=$(echo "$STACK" | python3 -c "import sys,json; print(json.load(sys.stdin).get('language','unknown'))" 2>/dev/null || echo "unknown")
TEST_RUNNER=$(echo "$STACK" | python3 -c "import sys,json; print(json.load(sys.stdin).get('testRunner','none'))" 2>/dev/null || echo "none")

case "$TEST_RUNNER" in
  vitest)
    npx vitest run --coverage --reporter=json 2>/dev/null | tail -1 || echo '{"error":"vitest coverage failed"}'
    ;;
  jest)
    npx jest --coverage --coverageReporters=json-summary 2>/dev/null
    if [ -f "coverage/coverage-summary.json" ]; then
      cat coverage/coverage-summary.json
    else
      echo '{"error":"jest coverage file not found"}'
    fi
    ;;
  pytest)
    pytest --cov=. --cov-report=json 2>/dev/null
    if [ -f "coverage.json" ]; then
      cat coverage.json
    else
      echo '{"error":"pytest coverage file not found"}'
    fi
    ;;
  cargo)
    # cargo-tarpaulin for Rust coverage
    if command -v cargo-tarpaulin &>/dev/null; then
      cargo tarpaulin --out Json 2>/dev/null || echo '{"error":"tarpaulin failed"}'
    else
      echo '{"error":"cargo-tarpaulin not installed","hint":"cargo install cargo-tarpaulin"}'
    fi
    ;;
  go)
    go test -coverprofile=coverage.out ./... 2>/dev/null
    if [ -f "coverage.out" ]; then
      go tool cover -func=coverage.out | tail -1
      rm -f coverage.out
    else
      echo '{"error":"go coverage failed"}'
    fi
    ;;
  swift)
    swift test --enable-code-coverage 2>/dev/null || echo '{"error":"swift test coverage failed"}'
    ;;
  *)
    echo "{\"error\":\"unknown test runner: $TEST_RUNNER\",\"language\":\"$LANG\"}"
    ;;
esac
```

### scripts/detect-stack.sh

```shell
#!/usr/bin/env bash
# wreckit — detect language, framework, test runner, type checker
# Usage: ./detect-stack.sh [project-path]
# Outputs JSON to stdout

set -euo pipefail
PROJECT="${1:-.}"
cd "$PROJECT"

lang=""
framework=""
test_runner=""
type_checker=""
build_cmd=""
test_cmd=""
type_cmd=""

# TypeScript / JavaScript
if [ -f "tsconfig.json" ]; then
  lang="typescript"
  type_checker="tsc"
  type_cmd="npx tsc --noEmit"
  if [ -f "package.json" ]; then
    if grep -q '"next"' package.json 2>/dev/null; then framework="nextjs"
    elif grep -q '"express"' package.json 2>/dev/null; then framework="express"
    elif grep -q '"fastify"' package.json 2>/dev/null; then framework="fastify"
    elif grep -q '"react"' package.json 2>/dev/null; then framework="react"
    elif grep -q '"vue"' package.json 2>/dev/null; then framework="vue"
    elif grep -q '"svelte"' package.json 2>/dev/null; then framework="svelte"
    fi
    if grep -q '"vitest"' package.json 2>/dev/null; then test_runner="vitest"; test_cmd="npx vitest run"
    elif grep -q '"jest"' package.json 2>/dev/null; then test_runner="jest"; test_cmd="npx jest"
    elif grep -q '"mocha"' package.json 2>/dev/null; then test_runner="mocha"; test_cmd="npx mocha"
    elif grep -q 'node --test' package.json 2>/dev/null; then test_runner="node-test"; test_cmd="npm test"
    fi
  fi
elif [ -f "package.json" ] && [ ! -f "tsconfig.json" ]; then
  lang="javascript"
  if grep -q '"vitest"' package.json 2>/dev/null; then test_runner="vitest"; test_cmd="npx vitest run"
  elif grep -q '"jest"' package.json 2>/dev/null; then test_runner="jest"; test_cmd="npx jest"
  elif grep -q 'node --test' package.json 2>/dev/null; then test_runner="node-test"; test_cmd="npm test"
  fi
fi

# Python
if [ -f "pyproject.toml" ] || [ -f "setup.py" ] || [ -f "requirements.txt" ]; then
  lang="python"
  if [ -f "pyproject.toml" ]; then
    if grep -q "django" pyproject.toml 2>/dev/null; then framework="django"
    elif grep -q "fastapi" pyproject.toml 2>/dev/null; then framework="fastapi"
    elif grep -q "flask" pyproject.toml 2>/dev/null; then framework="flask"
    fi
    if grep -q "pytest" pyproject.toml 2>/dev/null; then test_runner="pytest"; test_cmd="pytest"
    fi
  fi
  if command -v mypy &>/dev/null; then type_checker="mypy"; type_cmd="mypy --strict ."
  elif command -v pyright &>/dev/null; then type_checker="pyright"; type_cmd="pyright"
  fi
  [ -z "$test_runner" ] && test_runner="pytest" && test_cmd="pytest"
fi

# Rust
if [ -f "Cargo.toml" ]; then
  lang="rust"
  type_checker="rustc"
  type_cmd="cargo check"
  test_runner="cargo"
  test_cmd="cargo test"
  if grep -q "actix" Cargo.toml 2>/dev/null; then framework="actix"
  elif grep -q "axum" Cargo.toml 2>/dev/null; then framework="axum"
  elif grep -q "rocket" Cargo.toml 2>/dev/null; then framework="rocket"
  fi
fi

# Go
if [ -f "go.mod" ]; then
  lang="go"
  type_checker="go"
  type_cmd="go vet ./..."
  test_runner="go"
  test_cmd="go test ./..."
  if grep -q "gin-gonic" go.mod 2>/dev/null; then framework="gin"
  elif grep -q "echo" go.mod 2>/dev/null; then framework="echo"
  elif grep -q "fiber" go.mod 2>/dev/null; then framework="fiber"
  fi
fi

# Swift
if [ -f "Package.swift" ] || find . -name "*.xcodeproj" -maxdepth 2 2>/dev/null | head -1 | grep -q .; then
  lang="swift"
  type_checker="swift"
  type_cmd="swift build"
  test_runner="swift"
  test_cmd="swift test"
  if grep -q "Vapor" Package.swift 2>/dev/null; then framework="vapor"; fi
fi

# Java / Kotlin
if [ -f "build.gradle" ] || [ -f "build.gradle.kts" ]; then
  if find . -name "*.kt" -maxdepth 3 2>/dev/null | head -1 | grep -q .; then
    lang="kotlin"
  else
    lang="java"
  fi
  type_checker="gradle"
  type_cmd="./gradlew compileJava"
  test_runner="gradle"
  test_cmd="./gradlew test"
  if grep -q "spring" build.gradle* 2>/dev/null; then framework="spring"; fi
elif [ -f "pom.xml" ]; then
  lang="java"
  type_checker="maven"
  type_cmd="mvn compile"
  test_runner="maven"
  test_cmd="mvn test"
fi

cat <<EOF
{
  "language": "${lang:-unknown}",
  "framework": "${framework:-none}",
  "testRunner": "${test_runner:-none}",
  "typeChecker": "${type_checker:-none}",
  "commands": {
    "typeCheck": "${type_cmd:-none}",
    "test": "${test_cmd:-none}",
    "build": "${build_cmd:-none}"
  }
}
EOF
```

### scripts/mutation-test.sh

```shell
#!/usr/bin/env bash
# wreckit-ralph — automated mutation testing
# Usage: ./mutation-test.sh [project-path] [test-command]
# Generates mutations, runs tests, reports kill rate
# Exit 0 = results produced, check JSON for pass/fail

set -euo pipefail
PROJECT="${1:-.}"
TEST_CMD="${2:-}"
cd "$PROJECT"

# Auto-detect test command
if [ -z "$TEST_CMD" ]; then
  if [ -f "package.json" ]; then
    if grep -q '"vitest"' package.json 2>/dev/null; then TEST_CMD="npx vitest run"
    elif grep -q '"jest"' package.json 2>/dev/null; then TEST_CMD="npx jest"
    elif grep -q 'node --test' package.json 2>/dev/null; then TEST_CMD="npm test"
    fi
  elif [ -f "Cargo.toml" ]; then TEST_CMD="cargo test"
  elif [ -f "go.mod" ]; then TEST_CMD="go test ./..."
  elif [ -f "pyproject.toml" ] || [ -f "requirements.txt" ]; then TEST_CMD="pytest"
  fi
fi

if [ -z "$TEST_CMD" ]; then
  echo '{"error":"Could not detect test command. Pass as second argument."}'
  exit 1
fi

echo "Test command: $TEST_CMD" >&2
echo "Verifying baseline tests pass..." >&2
if ! eval "$TEST_CMD" >/dev/null 2>&1; then
  echo '{"error":"Baseline tests fail. Fix tests before mutation testing."}'
  exit 1
fi
echo "Baseline OK" >&2

# Find source files
if [ -f "tsconfig.json" ] || ([ -f "package.json" ] && ! [ -f "Cargo.toml" ]); then
  LANG="ts"
  SRC_FILES=$(find . -name '*.ts' -not -name '*.test.*' -not -name '*.spec.*' \
    -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '*/dist/*' \
    -not -name '*.d.ts' -not -path '*/tests/*' -not -path '*/__tests__/*' 2>/dev/null || true)
elif [ -f "Cargo.toml" ]; then
  LANG="rs"; SRC_FILES=$(find . -name '*.rs' -not -path '*/target/*' -not -path '*/.git/*' 2>/dev/null || true)
elif [ -f "go.mod" ]; then
  LANG="go"; SRC_FILES=$(find . -name '*.go' -not -name '*_test.go' -not -path '*/.git/*' 2>/dev/null || true)
elif [ -f "pyproject.toml" ] || [ -f "requirements.txt" ]; then
  LANG="py"; SRC_FILES=$(find . -name '*.py' -not -name 'test_*' -not -name '*_test.py' -not -path '*/.git/*' -not -path '*/venv/*' 2>/dev/null || true)
else
  LANG="sh"; SRC_FILES=$(find . -name '*.sh' -not -path '*/.git/*' 2>/dev/null || true)
fi

FILE_COUNT=$(echo "$SRC_FILES" | grep -c '.' 2>/dev/null || echo 0)
echo "Found $FILE_COUNT source files ($LANG)" >&2

# Use temp files for counters (avoids subshell issues)
RESULTS_FILE=$(mktemp)
KILLED=0
SURVIVED=0
TOTAL=0
MAX_MUTATIONS=20

mutate_line() {
  local line="$1"
  if echo "$line" | grep -q '==='; then echo "$line" | sed 's/===/!==/'
  elif echo "$line" | grep -q '!=='; then echo "$line" | sed 's/!==/===/'
  elif echo "$line" | grep -q '>='; then echo "$line" | sed 's/>=/</'
  elif echo "$line" | grep -q '<='; then echo "$line" | sed 's/<=/>/g'
  elif echo "$line" | grep -q '&&'; then echo "$line" | sed 's/&&/||/'
  elif echo "$line" | grep -qF '||'; then echo "$line" | sed 's/||/\&\&/'
  elif echo "$line" | grep -q ' true'; then echo "$line" | sed 's/ true/ false/'
  elif echo "$line" | grep -q ' false'; then echo "$line" | sed 's/ false/ true/'
  elif echo "$line" | grep -q 'return '; then echo "$line" | sed 's/return /return undefined; \/\/ /'
  else echo "$line"
  fi
}

for file in $SRC_FILES; do
  [ "$TOTAL" -ge "$MAX_MUTATIONS" ] && break
  LINE_COUNT=$(wc -l < "$file" | tr -d ' ')
  [ "$LINE_COUNT" -lt 5 ] && continue

  CANDIDATES=$(grep -nE '(===|!==|>=|<=|&&|\|\|| true| false|return )' "$file" 2>/dev/null | head -5 || true)
  [ -z "$CANDIDATES" ] && continue

  cp "$file" "/tmp/wreckit-backup-$$"

  while IFS= read -r candidate; do
    [ "$TOTAL" -ge "$MAX_MUTATIONS" ] && break
    LINENUM=$(echo "$candidate" | cut -d: -f1)
    ORIGINAL=$(sed -n "${LINENUM}p" "$file")
    MUTATED=$(mutate_line "$ORIGINAL")
    [ "$ORIGINAL" = "$MUTATED" ] && continue

    # Apply mutation via awk
    awk -v ln="$LINENUM" -v rep="$MUTATED" 'NR==ln{print rep;next}{print}' "$file" > "/tmp/wreckit-mutated-$$"
    cp "/tmp/wreckit-mutated-$$" "$file"
    TOTAL=$((TOTAL + 1))

    if eval "$TEST_CMD" >/dev/null 2>&1; then
      SURVIVED=$((SURVIVED + 1))
      echo "  SURVIVED: ${file}:${LINENUM}" >> "$RESULTS_FILE"
    else
      KILLED=$((KILLED + 1))
      echo "  KILLED:   ${file}:${LINENUM}" >> "$RESULTS_FILE"
    fi

    cp "/tmp/wreckit-backup-$$" "$file"
  done <<< "$CANDIDATES"

  cp "/tmp/wreckit-backup-$$" "$file"
  rm -f "/tmp/wreckit-backup-$$" "/tmp/wreckit-mutated-$$"
done

if [ "$TOTAL" -eq 0 ]; then
  rm -f "$RESULTS_FILE"
  echo '{"error":"No mutatable lines found in source files."}'
  exit 1
fi

KILL_RATE=$(echo "scale=1; $KILLED * 100 / $TOTAL" | bc 2>/dev/null || echo "0")

echo ""
echo "=== MUTATION TEST RESULTS ==="
cat "$RESULTS_FILE"
echo ""
echo "Total: $TOTAL | Killed: $KILLED | Survived: $SURVIVED"
echo "Kill rate: ${KILL_RATE}%"

cat <<EOF

{"total":$TOTAL,"killed":$KILLED,"survived":$SURVIVED,"killRate":$KILL_RATE,"language":"$LANG"}
EOF

rm -f "$RESULTS_FILE"
```

### scripts/slop-scan.sh

```shell
#!/usr/bin/env bash
# wreckit-ralph — scan for AI slop (placeholders, phantoms, template artifacts)
# Usage: ./slop-scan.sh [project-path]
# Exit 0 = clean, Exit 1 = slop found

set -euo pipefail
PROJECT="${1:-.}"
cd "$PROJECT"
FINDINGS=0

echo "=== AI Slop Scan ==="

# Placeholders
echo ""
echo "--- Placeholders ---"
PLACEHOLDERS=$(grep -rn "TODO\|FIXME\|implement this\|HACK\|XXX" \
  --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' \
  --include='*.py' --include='*.rs' --include='*.go' --include='*.sh' \
  --include='*.swift' \
  . 2>/dev/null | grep -v node_modules | grep -v '.git/' | grep -v 'dist/' || true)

if [ -n "$PLACEHOLDERS" ]; then
  echo "$PLACEHOLDERS"
  COUNT=$(echo "$PLACEHOLDERS" | wc -l | tr -d ' ')
  echo "Found $COUNT placeholder(s)"
  FINDINGS=$((FINDINGS + COUNT))
else
  echo "None found"
fi

# Template artifacts
echo ""
echo "--- Template Artifacts ---"
TEMPLATES=$(grep -rn "example\.com\|YOUR_API_KEY\|lorem ipsum\|changeme\|placeholder\|sample_value" \
  --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' \
  --include='*.py' --include='*.rs' --include='*.go' --include='*.sh' \
  --include='*.swift' --include='*.json' \
  . 2>/dev/null | grep -v node_modules | grep -v '.git/' | grep -v 'dist/' | grep -v 'package-lock' || true)

if [ -n "$TEMPLATES" ]; then
  echo "$TEMPLATES"
  COUNT=$(echo "$TEMPLATES" | wc -l | tr -d ' ')
  echo "Found $COUNT template artifact(s)"
  FINDINGS=$((FINDINGS + COUNT))
else
  echo "None found"
fi

# Dead/empty functions
echo ""
echo "--- Empty Function Bodies ---"
EMPTY=$(grep -rn -A1 "function.*{" \
  --include='*.ts' --include='*.js' \
  . 2>/dev/null | grep -v node_modules | grep -v '.git/' | grep "^.*-.*}$" || true)

if [ -n "$EMPTY" ]; then
  echo "$EMPTY"
  COUNT=$(echo "$EMPTY" | wc -l | tr -d ' ')
  FINDINGS=$((FINDINGS + COUNT))
else
  echo "None found"
fi

echo ""
echo "=== Total slop findings: $FINDINGS ==="

if [ "$FINDINGS" -gt 0 ]; then
  exit 1
else
  exit 0
fi
```

