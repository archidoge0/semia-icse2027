---
name: wreckit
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

# wreckit — Bulletproof AI Code Verification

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
| Design Review | ❌ | ❌ | ❌ | ✅ | `references/gates/design-review.md` |
| CI Integration | ✅ | ✅ | ❌ | ✅ | `references/gates/ci-integration.md` |
| Proof Bundle | ✅ | ✅ | ✅ | ✅ | `references/gates/proof-bundle.md` |

## Scripts

Deterministic helpers — run these, don't rewrite them:

- `scripts/detect-stack.sh [path]` — auto-detect language, framework, test runner → JSON
- `scripts/check-deps.sh [path]` — verify all dependencies exist in registries
- `scripts/slop-scan.sh [path]` — scan for placeholders, template artifacts, dead code
- `scripts/mutation-test.sh [path] [test-cmd]` — automated mutation testing (up to 20 mutations)
- `scripts/mutation-test-stryker.sh [path]` — Stryker-based mutation testing → JSON
- `scripts/coverage-stats.sh [path]` — extract raw coverage numbers from test runner
- `scripts/design-review.sh [path]` — dep graph, coupling, circular dep detection → JSON
- `scripts/ci-integration.sh [path]` — CI config detection and scoring → JSON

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

1. `scripts/detect-stack.sh` → know your target (language, test cmd, type checker)
2. `scripts/check-deps.sh` → verify deps are real (not hallucinated)
3. `scripts/slop-scan.sh` → find placeholders, template artifacts, empty stubs
4. Run type checker (from detect-stack output) → `references/gates/type-check.md`
5. Run tests + `scripts/coverage-stats.sh` → `references/gates/test-quality.md`
6. `scripts/mutation-test.sh` → `references/gates/mutation-kill.md` (uses mutmut/cargo-mutants/Stryker if available)
7. `scripts/red-team.sh` → `references/gates/sast.md` (20+ vulnerability patterns, JSON report)
8. `scripts/design-review.sh` → `references/gates/design-review.md` (dep graph, circular deps, god modules)
9. `scripts/ci-integration.sh` → `references/gates/ci-integration.md` (CI config detection + scoring)
10. `scripts/dynamic-analysis.sh` → `references/gates/dynamic-analysis.md` (memory leaks, race conditions)
11. `scripts/perf-benchmark.sh` → `references/gates/performance.md` (benchmark detection + regression)
12. `scripts/property-test.sh` → `references/gates/property-based.md` (fuzzing, invariant checks)
13. `scripts/differential-test.sh` → `references/gates/differential.md` (oracle comparison, metamorphic tests)
14. Read + execute `references/gates/proof-bundle.md` → write `.wreckit/`

## Quick Start

```
"Use wreckit to audit [project]. Don't change anything."
"Use wreckit to build [project] from this PRD."
"Use wreckit to fix [bug]. Prove nothing else breaks."
"Use wreckit to rebuild [project] in [framework]."
```

## Dashboard

`assets/dashboard/` contains a local web dashboard for viewing proof bundles across repos.
Run: `node assets/dashboard/server.mjs` (port 3939). Reads `.wreckit/dashboard.json` from projects.

## [Additional Markdown]

### GAMEPLAN.md

# wreckit Build-Out Gameplan
_Sequential execution. Update status as each task completes._

## Status Legend
- [ ] TODO
- [🔄] IN PROGRESS
- [✅] DONE
- [❌] BLOCKED

---

## Task 1: Fix Orchestrator Collect Pattern
**Goal:** Make swarm actually work. No more fabricated results.
**Files:** `references/swarm/orchestrator.md`, `references/swarm/collect.md`, `references/swarm/orchestrator-prompt.md`, `scripts/run-audit.sh`
- [x] Rewrite orchestrator.md — explicit collect loop, anti-fabrication rules, timeout handling
- [x] Create orchestrator-prompt.md — copy-pasteable system prompt with hardcoded collect pattern
- [x] Update collect.md — verification checklist, concrete timeout/error examples
- [x] Create scripts/run-audit.sh — CLI bootstrap that validates config + outputs ready-to-paste orchestrator task
- [x] Fix broken path references (~/Projects/wreckit/ → ~/Projects/wreckit-ralph/) in orchestrator.md + orchestrator-prompt.md
**Status:** [✅] DONE — 2026-02-21

---

## Task 2: Adversarial Red-Team Gate
**Goal:** Actually find security bugs, not just describe what to look for.
**Files:** `references/gates/red-team.md`, `scripts/red-team.sh`
- [x] Gate definition — injection, logic bypass, input abuse, concurrency, resource exhaustion, crypto, error handling
- [x] Script — grep for 20+ vulnerable patterns, run adversarial inputs, JSON report
- [x] Test against ~/Projects/ipeaky/
**Status:** [✅] DONE — red-team.md gate + red-team.sh script (286 lines, 20 vulnerability patterns, JSON report).

---

## Task 3: Differential Testing Gate
**Goal:** Compare implementation against oracle/reference, catch "plausible but wrong" logic.
**Files:** `references/gates/differential.md`, `scripts/differential-test.sh`
- [x] Gate definition — oracle comparison, metamorphic testing, golden tests
- [x] Script — detect oracle, run both, diff outputs, JSON report (271 lines)
- [x] property-based.md + property-test.sh (356 lines, framework detection, stubs for Python/TS/Rust)
**Status:** [✅] DONE

---

## Task 4: Property-Based Testing Gate
**Goal:** Fuzz with random/boundary inputs, find crashes nobody wrote a test for.
**Files:** `references/gates/property-based.md`, `scripts/property-test.sh`
- [x] Gate definition — invariant extraction, fast-check/hypothesis/quickcheck, crash corpus
- [x] Script — detect framework, check if property tests exist, generate stubs if none, run fuzzer, JSON report (356 lines)
**Status:** [✅] DONE

---

## Task 5: Dynamic Analysis Gate
**Goal:** Memory leaks, race conditions, undefined behavior — things tests don't catch.
**Files:** `references/gates/dynamic-analysis.md`, `scripts/dynamic-analysis.sh`
- [x] Gate definition — sanitizers, heap profiling, race detection per language
- [x] Script — detect language, run appropriate tools (valgrind/asan/tsan/tracemalloc/go-race), JSON report (371 lines)
**Status:** [✅] DONE

---

## Task 6: Performance Benchmark Gate
**Goal:** Catch perf regressions, O(n²) patterns, memory blowups.
**Files:** `references/gates/performance.md`, `scripts/perf-benchmark.sh`
- [x] Gate definition — baseline establishment, regression thresholds (>20% = fail), load testing
- [x] Script — detect benchmark framework, run, compare vs baseline in .wreckit/, JSON report (373 lines)
**Status:** [✅] DONE

---

## Task 7: Upgrade Mutation Testing
**Goal:** Real mutation frameworks (Stryker/mutmut/cargo-mutants), not just AI text flips.
**Files:** `scripts/mutation-test.sh` (rewrite), `references/gates/mutation-kill.md` (update)
- [x] Stryker integration script (mutation-test-stryker.sh, 219 lines)
- [x] mutmut (Python) integration — detects, runs, falls back gracefully
- [x] cargo-mutants (Rust) integration — detects, runs --json, parses, falls back gracefully
- [x] Stryker detection in mutation-test.sh — calls mutation-test-stryker.sh if available
- [x] Fallback to AI mutations when no real tool available
- [x] "tool" field added to JSON output: mutmut / cargo-mutants / stryker / ai-mutations
**Status:** [✅] DONE — 2026-02-21

---

## Task 8: Rename + Republish
**Goal:** Remove Disney trademark risk. Rename wreckit-ralph → wreckit on GitHub + ClawHub.
- [x] Content renamed internally (SKILL.md name field = "wreckit")
- [x] Rename GitHub repo (christiancattaneo/wreckit-ralph → christiancattaneo/wreckit) ✅ 2026-02-21
- [x] Update local git remote to https://github.com/christiancattaneo/wreckit.git ✅
- [x] Published to ClawHub as wreckit v2.0.0 ✅ 2026-02-21
- [x] Updated installed skill locally (~/.openclaw/workspace/skills/wreckit/) ✅
**Status:** [✅] DONE — 2026-02-21

---

## Progress
- Tasks completed: 8/8 ✅ ALL DONE
- Last updated: 2026-02-21 09:45 CST

### TODO.md

# wreckit — TODO

## ✅ SHIPPED v2.0.0 (2026-02-21)

All 8 tasks complete. wreckit v2.0.0 is live on ClawHub.

## Remaining Nice-to-Haves
- [ ] End-to-end swarm test on a real project (blocked: sessions_spawn pairing issue — fix in OpenClaw first)
- [ ] Independent Oracles — auto-generate oracle stubs as a script (cross-verify gate works via orchestrator but no standalone script)
- [ ] mutmut / cargo-mutants integration can only be tested once those tools are installed in the environment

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

### references/gates/ci-integration.md

# Gate: CI Integration

**Question:** Does this project have a CI pipeline that proves it works automatically?

## What to Check

- Presence of CI configuration files:
  - `.github/workflows/*.yml` (GitHub Actions)
  - `.gitlab-ci.yml` (GitLab CI)
  - `Jenkinsfile` (Jenkins)
  - `.circleci/config.yml` (CircleCI)
  - `Makefile` with `ci` or `test` targets
- Quality of existing CI config:
  - Tests are actually run (not just lint)
  - Type checking is included (for typed languages)
  - Coverage reporting is enabled
  - Security scanning (SAST/dependency audit) is included

## How to Run

```bash
scripts/ci-integration.sh [project-path]
```

The script:
1. Searches for CI config files in common locations
2. If found: parses and scores based on steps present
3. If not found: generates a starter `.github/workflows/wreckit-audit.yml`

Scoring (100 points total):
- Tests present: 40 pts
- Type check present: 30 pts
- Coverage reporting: 20 pts
- Security scan: 10 pts

## Pass / Fail Criteria

### PASS ✅
- CI config exists
- Score ≥ 70 (tests + type check at minimum)
- Pipeline runs on push AND pull requests

### WARN ⚠️
- CI config exists but score 40–69
- Missing type check or coverage steps
- Only runs on push, not PRs

### FAIL ❌
- No CI config found in project
- CI config exists but runs no tests (score < 40)

## Example Output

```json
{
  "ci_found": true,
  "ci_type": "github-actions",
  "score_100": 90,
  "missing_steps": ["security-scan"],
  "generated_config_path": null,
  "verdict": "PASS",
  "summary": "GitHub Actions found. Score 90/100. Missing: security scan."
}
```

## Generated Config (when none exists)

When no CI config is found, the script can generate a starter workflow:

```yaml
# .github/workflows/wreckit-audit.yml
name: wreckit audit
on: [push, pull_request]
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20' }
      - run: npm install
      - run: npx tsc --noEmit
      - run: npm test
```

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

### references/gates/design-review.md

# Gate: Design Review

**Question:** Is the architecture well-structured, low-coupling, and fit for purpose?

## What to Check

- **Circular dependencies:** modules that import each other in a cycle indicate tangled design
- **God modules (high fan-in):** files imported by many others (fan-in > 8) are fragile single points of failure
- **God modules (high fan-out):** files that import many others (fan-out > 10) often do too much
- **Orphan files:** source files not imported by anything and not an entry point — likely dead code
- **Layering violations:** e.g., data layer importing from presentation layer
- **Clear data flow:** inputs → transform → outputs should be traceable without circular reads

## How to Run

```bash
scripts/design-review.sh [project-path]
```

The script auto-detects language and runs appropriate analysis:
- **JS/TS:** attempts `npx madge --circular --json .`, falls back to manual import graph scan
- **Python:** scans `import` / `from ... import` statements
- **Go:** scans `import` blocks

Output is JSON to stdout. Human summary goes to stderr.

### Manual interpretation (if script unavailable)

1. List all source files
2. For each file, extract all imports (require/import/from)
3. Build dependency graph: `{file → [files it depends on]}`
4. Compute fan-in: count how many files import each file
5. Compute fan-out: count how many files each file imports
6. Run DFS to detect cycles
7. Flag any file with fan-in > 8 as a potential god module

## Pass / Fail Criteria

### PASS ✅
- No circular dependencies detected
- No god modules (fan-in ≤ 8 for all files)
- Clear, acyclic data flow
- Orphan files < 5% of total

### WARN ⚠️
- God modules exist (fan-in > 8) but no circular deps
- Orphan files present (5–15% of total)
- High fan-out modules (fan-out > 10) suggesting bloated responsibilities

### FAIL ❌
- Any circular dependency found
- God modules with fan-in > 10
- Orphan files > 15% of total

## Example Output

```json
{
  "project": "/path/to/project",
  "language": "ts",
  "total_files": 42,
  "circular_deps": [],
  "god_modules": [{"file": "src/utils/helpers.ts", "fan_in": 9}],
  "orphan_files": [],
  "avg_fan_in": 2.1,
  "avg_fan_out": 1.8,
  "verdict": "WARN",
  "summary": "No circular deps. 1 god module (helpers.ts, fan-in=9)."
}
```

### references/gates/differential.md

# Gate: Differential Testing

**Question:** Does this implementation agree with an independent oracle on the same inputs?

The most powerful bug-catcher available. Catches "plausible but wrong" logic that no amount of
unit tests will find — because the tests and the code were written by the same AI with the same
misunderstanding.

Run `scripts/differential-test.sh [path]` first.

---

## What Is Differential Testing

You run TWO implementations on the SAME inputs and compare outputs. If they disagree,
one of them is wrong. The "oracle" can be:

1. **A reference implementation** — a trusted library doing the same thing
2. **A brute-force "obviously correct" version** — slow but simple
3. **A previous known-good version** of the code
4. **A different language's implementation** — Python vs Go, etc.
5. **Golden test outputs** — hand-verified expected outputs stored in a file

---

## Step-by-Step Process

### 1. Find or Create the Oracle

Look for:
- Existing tests with hardcoded expected values → these ARE golden tests
- A `reference/` or `oracle/` directory in the project
- A simpler brute-force implementation in comments or docs
- The same function implemented in a different file/module

If none exists, create a brute-force oracle for the core logic. Example:
- Real: optimized binary search
- Oracle: linear scan (same answer, obviously correct)

Document what oracle was used in the gate result.

### 2. Identify Test Cases

Use a mix of:
- **Boundary inputs:** empty, null, min value, max value, single element
- **Typical inputs:** representative real-world cases (3-5)
- **Adversarial inputs:** duplicates, sorted, reverse-sorted, all-same values
- **Random inputs:** at least 20 randomly generated cases

### 3. Run Both Implementations

For each test case:
1. Run the real implementation → capture output
2. Run the oracle → capture output
3. Compare outputs (exact match, or use tolerance for floats)
4. Record: input, expected (oracle), actual (real), match/mismatch

### 4. Metamorphic Testing (No Oracle Needed)

If you have no oracle, use metamorphic properties — relationships that MUST hold:

Examples:
- `sort(reverse(X)) == reverse(sort(X))`
- `len(filter(X)) <= len(X)`
- `sum(split(X)) == sum(X)` (for partitioning functions)
- `encode(decode(X)) == X` (for codecs)
- `f(f(X)) == f(X)` (for idempotent functions)

Run these properties on 50+ random inputs. Any violation is a bug.

### 5. Golden Test Verification

Check existing test files for:
- Hardcoded expected values
- Snapshot tests
- Fixture files with expected outputs

Run all of them. If any fail, it's a regression.

---

## Pass/Fail Criteria

| Result | Verdict |
|--------|---------|
| Implementation matches oracle on all inputs | Pass ✅ |
| Implementation matches oracle on all but ≤2% of random cases (float precision) | Caution ⚠️ |
| Implementation disagrees with oracle on any deterministic input | Fail 🚫 |
| No oracle found AND no metamorphic properties testable | Caution ⚠️ (note as incomplete) |
| Metamorphic property violated on any input | Fail 🚫 |
| Golden tests fail | Fail 🚫 |

---

## Script Output

`scripts/differential-test.sh [path]` outputs:
```json
{
  "oracle_type": "brute_force|golden|reference|metamorphic|none",
  "oracle_description": "What oracle was used",
  "test_cases_run": 50,
  "mismatches": [
    {
      "input": "...",
      "expected": "...",
      "actual": "...",
      "case_type": "boundary|random|adversarial"
    }
  ],
  "mismatch_rate": 0.02,
  "metamorphic_violations": [],
  "golden_test_failures": [],
  "verdict": "PASS|FAIL|WARN"
}
```

### references/gates/dynamic-analysis.md

# Gate: Dynamic Analysis

**Question:** Does the code misbehave at runtime — leaks memory, races on shared state, hits undefined behavior?

Static analysis finds what code LOOKS like. Dynamic analysis finds what it DOES — at runtime,
under real execution. These are entirely different failure classes.

Run `scripts/dynamic-analysis.sh [path]` first.

---

## What Dynamic Analysis Catches

Things NO amount of reading the code or running tests will catch:

- **Memory leaks** — objects created, never garbage collected
- **Race conditions** — concurrent writes to shared state producing corrupt results
- **Use-after-free** — accessing memory after it's been freed (C/C++)
- **Undefined behavior** — signed overflow, null dereference, invalid casts
- **Async leaks** — event listeners added, never removed; timers that don't clear
- **File descriptor leaks** — files opened in error paths without being closed
- **Handle leaks** — database connections, network sockets not returned to pool

---

## Tools by Language

### C / C++
- **Valgrind** — memory errors, leaks, undefined behavior: `valgrind --leak-check=full ./binary`
- **AddressSanitizer (ASAN)** — compile with `-fsanitize=address`
- **UndefinedBehaviorSanitizer (UBSan)** — compile with `-fsanitize=undefined`
- **ThreadSanitizer (TSan)** — compile with `-fsanitize=thread`

### Python
- **tracemalloc** — built-in memory tracing
- **memory_profiler** — `pip install memory_profiler`, run `@profile` decorator
- **objgraph** — `pip install objgraph`, finds reference cycles
- **pytest-memray** — memory profiling in tests

### JavaScript / TypeScript (Node.js)
- **--expose-gc + heapUsed** — track V8 heap growth
- **clinic.js** — `npx clinic doctor -- node app.js`
- **node --inspect** — Chrome DevTools memory profiling
- **leakage** — `npm install leakage`, automatic leak detection in tests

### Go
- **go test -race** — built-in race detector (always use this)
- **pprof** — built-in profiling: `go test -memprofile=mem.out`
- **go test -count=N** — run tests multiple times to expose flakiness

### Rust
- **Miri** — interpreter that detects undefined behavior: `cargo miri test`
- **cargo test -- --nocapture** — run tests with full output
- Memory safety is largely guaranteed by the borrow checker (less concern here)

---

## Step-by-Step Process

### 1. Run Language-Appropriate Sanitizers

Run the test suite with sanitizers enabled. ANY sanitizer finding = Blocked.

### 2. Memory Leak Check

Run tests, then check for heap growth:
- Before test: record heap size
- Run tests
- After test: record heap size
- Growth > 10MB unexplained = warning

### 3. Race Condition Check

For concurrent code:
- Go: always `go test -race`
- Python async: run with `asyncio.set_debug(True)` and check for warnings
- JS async: look for unhandled promise rejections, unhandled event emitter errors

### 4. File/Handle Leak Check

After running tests, check:
- Open file descriptors (compare before/after)
- Open database connections
- Active event listeners (Node.js: `process.listenerCount('exit')`)

---

## Pass/Fail Criteria

| Finding | Severity | Verdict |
|---------|----------|---------|
| Memory leak > 1MB sustained | BLOCKER | Blocked 🚫 |
| Race condition detected | BLOCKER | Blocked 🚫 |
| Use-after-free / ASAN finding | BLOCKER | Blocked 🚫 |
| Undefined behavior (UBSan) | BLOCKER | Blocked 🚫 |
| Memory growth < 10MB (tolerable) | INFO | Pass ✅ |
| Async resource leak | WARNING | Caution ⚠️ |
| FD leak detected | WARNING | Caution ⚠️ |
| No dynamic analysis tooling available | INFO | Warn ⚠️ (note only) |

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

**Preferred tool:** Stryker Mutator (JS/TS) or mutmut (Python). See `scripts/mutation-test-stryker.sh`.
For projects without Stryker installed, fall back to `scripts/mutation-test.sh` (AI-based mutations).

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

### references/gates/performance.md

# Gate: Performance Benchmarks

**Question:** Is the code fast enough, and did it get slower?

AI code often works on toy inputs but tanks at scale. This gate catches:
- O(n²) algorithms hiding in "working" code
- Functions that take 10ms at 100 items but 60 seconds at 10,000
- Memory blowups that look fine until production load hits
- Regressions: code that worked fast last week is now 3x slower

Run `scripts/perf-benchmark.sh [path]` first.

---

## Step-by-Step Process

### 1. Find or Create Benchmarks

Look for:
- **Vitest bench** — `bench()` calls in test files
- **pytest-benchmark** — `benchmark.pedantic()` or `benchmark()` in pytest
- **cargo bench** — `#[bench]` functions
- **go test -bench** — `func BenchmarkX(b *testing.B)` functions
- **k6** — `k6.js` or `script.js` load test files

If none exist: write benchmarks for the 3 most critical/expensive functions.

### 2. Run Benchmarks

Run benchmarks with enough iterations to be statistically meaningful:
- Vitest bench: `vitest bench`
- pytest-benchmark: `pytest --benchmark-only`
- cargo bench: `cargo bench`
- go bench: `go test -bench=. -benchmem -count=3`
- k6: `k6 run script.js`

### 3. Compare vs Baseline

If `.wreckit/perf-baseline.json` exists from a previous run:
- Compare each benchmark's mean time to baseline
- Flag regressions > 20% slower
- Flag improvements > 20% faster (document, may want to update baseline)

If no baseline exists: write current results as the new baseline.

### 4. Complexity Analysis

For core algorithmic functions, estimate time complexity:
- Run at N=10, 100, 1000, 10000 inputs
- Calculate growth ratio: T(10N)/T(N)
  - ~1.0x → O(1) or O(log n) — excellent
  - ~2-3x → O(n) — expected
  - ~10x → O(n log n) — acceptable for sort operations
  - ~100x → O(n²) — likely too slow for production at scale
  - ~1000x → O(n³) or worse — almost certainly broken

### 5. Memory Scaling

Run at increasing input sizes and track peak memory:
- Watch for linear memory growth (normal)
- Flag superlinear memory growth (possible bug)

---

## Pass/Fail Criteria

| Condition | Verdict |
|-----------|---------|
| All benchmarks within 20% of baseline | Pass ✅ |
| No baseline — first run | Pass ✅ (baseline created) |
| Any benchmark >20% slower than baseline | Caution ⚠️ |
| Any benchmark >50% slower than baseline | Blocked 🚫 |
| O(n²) or worse detected for N>1000 operation | Blocked 🚫 |
| Memory grows superlinearly | Caution ⚠️ |
| No benchmarks and no benchmark framework | Warn ⚠️ |

---

## Script Output

`scripts/perf-benchmark.sh [path]` outputs:
```json
{
  "framework": "vitest-bench|pytest-benchmark|cargo-bench|go-bench|none",
  "benchmarks": [
    {
      "name": "sort 1000 items",
      "mean_ms": 1.2,
      "baseline_ms": 1.0,
      "delta_pct": 20.0,
      "regression": false
    }
  ],
  "regressions": [],
  "baseline_created": true,
  "baseline_path": ".wreckit/perf-baseline.json",
  "verdict": "PASS|WARN|FAIL"
}
```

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

### references/gates/property-based.md

# Gate: Property-Based & Fuzz Testing

**Question:** Do the invariants hold across thousands of random inputs?

Unit tests check a few known cases. Property-based testing checks your invariants
across hundreds or thousands of randomly generated cases — finding edge cases nobody
thought to test.

Run `scripts/property-test.sh [path]` first.

---

## What Are Properties

Properties are statements that must ALWAYS be true, regardless of input:

```python
# Sort: output is always ordered
assert all(result[i] <= result[i+1] for i in range(len(result)-1))

# Filter: output is always a subset
assert all(item in original for item in filtered)

# Encode/decode roundtrip
assert decode(encode(x)) == x

# Length invariant
assert len(compress(x)) <= len(x)  # compression never expands

# Idempotency
assert f(f(x)) == f(x)  # running twice = running once
```

---

## Tools by Language

| Language | Tool | Install | Run |
|----------|------|---------|-----|
| Python | hypothesis | `pip install hypothesis` | `pytest` (auto-discovers `@given`) |
| JavaScript/TypeScript | fast-check | `npm install fast-check` | `npx fast-check` or via jest/vitest |
| Rust | proptest / quickcheck | `cargo add proptest` | `cargo test` |
| Go | go-fuzz / gopter | `go get gopter` | `go test -fuzz=.` |
| Java | jqwik | Add to pom.xml | `mvn test` |
| Ruby | rantly | `gem install rantly` | `rspec` |

---

## Step-by-Step Process

### 1. Check for Existing Property Tests

Look for:
- Python: files with `@given`, `@settings`, `from hypothesis import`
- JS/TS: `import { fc } from 'fast-check'`, `fc.property`
- Rust: `#[proptest]`, `proptest!` macro, `#[quickcheck]`
- Go: `func Fuzz` functions (Go 1.18+ native fuzzing)

If found: run them. Any failure = bug.

### 2. If No Property Tests Exist — Generate Stubs

For each public function, identify testable invariants:
- Return type constraints (always returns an array, never null)
- Length constraints (output <= input length)
- Ordering constraints (sorted output)
- Roundtrip properties (parse/serialize, encode/decode)
- Idempotency (calling twice = calling once)
- Commutativity/associativity (where applicable)

Write minimal property test stubs to a `.wreckit/property-stubs/` directory.
These are starting points — they should be moved into the actual test suite.

### 3. Run the Fuzzer

Configure for at least:
- **100 examples** minimum (hypothesis default: 100, fast-check default: 100)
- **Shrinking enabled** — when a failure is found, shrink to minimal case
- **Deadline disabled** for slow functions

### 4. Crash Corpus Management

If any input crashes the function:
1. Save the crashing input to `.wreckit/crash-corpus/`
2. Add it as a regression test immediately
3. Fix the bug, re-run to confirm crash is gone
4. Keep the crashing input forever as a regression seed

---

## Pass/Fail Criteria

| Result | Verdict |
|--------|---------|
| Existing property tests found AND all pass | Pass ✅ |
| No property tests found, but stubs generated | Caution ⚠️ (note: add to test suite) |
| Property test framework installed, zero properties written | Caution ⚠️ |
| Any property test fails | Fail 🚫 |
| Any crash/exception on random input that's not handled | Fail 🚫 |
| Framework not installed and language doesn't support native fuzzing | Warn ⚠️ |

---

## Script Output

`scripts/property-test.sh [path]` outputs:
```json
{
  "framework_detected": "hypothesis|fast-check|proptest|go-fuzz|none",
  "property_tests_found": 5,
  "property_tests_run": 5,
  "failures": [],
  "crash_inputs": [],
  "stubs_generated": "path/to/.wreckit/property-stubs/",
  "verdict": "PASS|FAIL|WARN"
}
```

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

### references/gates/red-team.md

# Gate: Adversarial Red-Team

**Question:** Can an attacker break, bypass, or exploit this code?

Run `scripts/red-team.sh [path]` first. Then manually review the findings.

---

## Categories

### 1. Injection Attacks

Check for **SQL injection:**
- String concatenation in queries (`"SELECT * FROM " + userInput`)
- f-strings or template literals building raw SQL
- Missing parameterized queries

Check for **Command injection:**
- `exec()`, `eval()`, `spawn()`, `popen()`, `system()` with user input
- Shell=True in subprocess calls
- Unescaped user data in shell commands

Check for **Path traversal:**
- `../`, `%2e%2e%2f`, `..%5c` in file path construction
- Missing path normalization before file operations
- File reads/writes using user-supplied filenames without validation

Check for **Template injection:**
- User input rendered directly in templates (Jinja2, Handlebars, etc.)
- `render(template=userInput)` patterns
- Unsafe `eval` of template strings

Check for **XSS (if web-facing):**
- Unescaped user input in HTML responses
- `innerHTML = userInput` patterns
- Missing Content-Security-Policy headers

### 2. Authentication & Authorization Bypasses

Check for:
- Routes/endpoints without auth middleware applied
- Auth checks that can be bypassed by changing HTTP method
- JWT algorithms set to `none`
- Hardcoded credentials or API keys in source
- Secrets in environment variable names visible in error messages
- Missing rate limiting on auth endpoints
- Predictable session tokens or reset tokens

### 3. Race Conditions & TOCTOU

Check for:
- Time-Of-Check-Time-Of-Use (check file exists, then use it — window in between)
- Non-atomic read-modify-write operations on shared state
- Double-spend patterns (balance checked, then decremented in separate operations)
- Missing database transactions around multi-step operations
- File operations without locking

### 4. Input Abuse

Test with adversarial inputs:
- **Null bytes**: `\x00` in strings (can truncate strings in some languages)
- **Unicode attacks**: Homoglyph substitution, overlong UTF-8, RTL override characters
- **Oversized payloads**: Empty string, single char, 1MB string, 1GB string
- **Negative/boundary numbers**: -1, 0, MAX_INT, MIN_INT, NaN, Infinity
- **Type confusion**: Pass string where int expected, array where string expected
- **Empty collections**: Empty array, empty object, null vs undefined
- **Special characters**: `'`, `"`, `;`, `\n`, `\r\n`, `\0`, `<`, `>`, `&`

### 5. Resource Exhaustion

Check for:
- **Regex DoS (ReDoS)**: Exponential-time regexes on user input (`(a+)+`, `([a-zA-Z]+)*`)
- **Recursive structures**: Missing depth limits on recursive parsing/traversal
- **Memory bombs**: Allocating large buffers based on user-controlled size
- **Zip bombs**: Compressed files expanded without size limits
- **Infinite loops**: User input that can cause loops to never terminate
- **File descriptor exhaustion**: Opening files without closing them in error paths

### 6. Cryptographic Weaknesses

Check for:
- Weak algorithms: MD5, SHA1 for security purposes, DES, 3DES, RC4
- ECB mode block cipher usage
- Hardcoded IVs or nonces
- Predictable random number generation (`Math.random()`, `rand()` for security)
- Missing certificate validation (`verify=False`, `checkServerIdentity: () => {}`)
- Passwords stored as plain text or weak hash (MD5/SHA1)
- Timing attacks in credential comparison (use constant-time compare)

### 7. Error Handling & Information Leaks

Check for:
- Stack traces returned to clients in production
- Verbose error messages exposing internal paths, DB schemas, library versions
- Exception handlers that swallow errors silently
- Debug modes left on in production config
- Sensitive data (passwords, tokens, PII) in log output
- Missing error handling in async code (unhandled promise rejections)

### 8. Deserialization & Prototype Pollution

Check for:
- Unsafe deserialization: `pickle.loads(userInput)`, `YAML.load(userInput)` (vs `safe_load`)
- `JSON.parse` on untrusted input fed directly to eval
- Prototype pollution: `Object.assign({}, userInput)` where keys aren't validated
- `__proto__`, `constructor`, `prototype` keys in user-controlled objects
- Node.js `require()` with user-controlled paths

---

## Pass/Fail Criteria

| Finding | Severity | Effect on Verdict |
|---------|----------|------------------|
| SQL/Command/Path injection | BLOCKER | Blocked 🚫 |
| Auth bypass | BLOCKER | Blocked 🚫 |
| Hardcoded secret in source | BLOCKER | Blocked 🚫 |
| Unsafe deserialization | BLOCKER | Blocked 🚫 |
| ReDoS with user input | BLOCKER | Blocked 🚫 |
| Weak crypto for security | WARNING | Caution ⚠️ |
| Info leak in errors | WARNING | Caution ⚠️ |
| Missing rate limiting | WARNING | Caution ⚠️ |
| Race condition | WARNING | Caution ⚠️ |
| TOCTOU | WARNING | Caution ⚠️ |
| Debug flag on | INFO | Note only |
| Missing input validation | Depends on context | BLOCKER if injection possible, WARNING otherwise |

**Pass:** Zero BLOCKER findings  
**Caution:** WARNING findings only, no BLOCKERs  
**Fail/Blocked:** Any BLOCKER finding

---

## Script Output

`scripts/red-team.sh [path]` outputs:
```json
{
  "project": "/path/to/project",
  "findings": [
    {
      "id": "SQL_CONCAT",
      "category": "injection",
      "pattern": "SQL string concatenation",
      "severity": "blocker",
      "file": "src/db.js",
      "line": 42,
      "evidence": "query = \"SELECT * FROM users WHERE id = \" + userId",
      "recommendation": "Use parameterized queries"
    }
  ],
  "summary": {
    "total": 3,
    "blockers": 1,
    "warnings": 2,
    "info": 0
  },
  "verdict": "FAIL"
}
```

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

---

## Anti-Fabrication Rule

> **NEVER write the proof bundle until ALL spawned workers have explicitly reported back.**
> **NEVER make up results for workers that haven't responded.**
> **NEVER assume a worker succeeded or failed without its actual announce message.**
> **If a worker output does not contain a `gate_result` field → mark it FAILED, not assumed-passed.**
> **If a worker is silent for > 10 min → mark it TIMED_OUT, not assumed-passed.**

---

## Collect Protocol

### Step 1: Before spawning — declare your checklist

Output this BEFORE spawning any workers:

```
VERIFICATION WORKERS CHECKLIST:
- wreckit-slop: PENDING
- wreckit-typecheck: PENDING
- wreckit-testquality: PENDING
- wreckit-mutation: PENDING
- wreckit-security: PENDING

Spawning now. Will not write proof bundle until all are ✅ or ❌.
```

### Step 2: Spawn all parallel workers simultaneously

Each worker task MUST end with:
```
"Your first line of response must be: WRECKIT-[LABEL]: [PASS|FAIL|WARN|ERROR]"
```

### Step 3: After each announce arrives — update checklist

When a worker's announce comes in:
1. Check its first line for `WRECKIT-[LABEL]:` status
2. Update the checklist
3. Re-output the full updated checklist

Example after 2 of 5 report back:
```
VERIFICATION WORKERS CHECKLIST (updated 14:23):
- wreckit-slop: PASS ✅ (received 14:21)
- wreckit-typecheck: PASS ✅ (received 14:23)
- wreckit-testquality: PENDING ⏳
- wreckit-mutation: PENDING ⏳
- wreckit-security: PENDING ⏳

3 workers still running. Waiting...
```

### Step 4: Check completion gate

After each announce, check: are ALL workers complete?
- **YES** → proceed to proof bundle
- **NO** → output updated checklist and wait

**This is the only condition under which you may write the proof bundle.**

---

## Timeout Handling

| Time elapsed | Action |
|-------------|--------|
| 0–5 min | Wait normally; do NOT poll yet |
| 5 min | Check `sessions_list` to confirm still running |
| 10 min | Mark silent worker as `TIMED_OUT` — do NOT fabricate results |
| After timeout | Proof bundle notes incomplete gate; verdict ≤ CAUTION |

### Timeout Pseudocode

```
spawn_time = now()

for worker in pending:
  elapsed = now() - spawn_time
  if elapsed > 10 minutes AND worker NOT in results:
    results[worker] = {
      status:     "TIMED_OUT",
      gate_result: null,
      note:       "Worker silent for > 10min. Result NOT fabricated."
    }
```

### Handoff Validation

Before accepting a worker result, check for `gate_result` field:

```
def validate_worker_output(worker_name, output):
  if "gate_result" not in output:
    return {
      status:     "FAILED",
      gate_result: null,
      note:       f"{worker_name} output missing required gate_result field"
    }
  return output  # valid
```

### On timeout example:
```
VERIFICATION WORKERS CHECKLIST (14:45 — TIMEOUT):
- wreckit-slop: PASS ✅
- wreckit-typecheck: PASS ✅
- wreckit-testquality: PASS ✅
- wreckit-mutation: TIMED_OUT ❌ (silent > 10min — result NOT fabricated)
- wreckit-security: PASS ✅

wreckit-mutation timed out. Proof bundle will note this as an incomplete gate.
Verdict CANNOT be Ship with an incomplete gate — must be Caution at minimum.
```

---

## Verification Checklist (Pre-Proof-Bundle)

Before writing the proof bundle, you MUST output this checklist and confirm all boxes:

```
PRE-PROOF-BUNDLE VERIFICATION:
[ ] All workers have reported (or timed out with ERROR status)
[ ] No results are assumed or fabricated
[ ] Each result has an actual announce message to reference
[ ] Checklist shows final status for all workers
[ ] Decision is based ONLY on confirmed results

If any box is unchecked: DO NOT write the proof bundle.
```

---

## What WRONG Looks Like

```
❌ Orchestrator spawns 5 workers
❌ Only 1 announces back
❌ Orchestrator writes proof bundle with results for all 5
❌ 4 results are "likely passed" or assumed
❌ Kill rate is a made-up number
```

## What RIGHT Looks Like

```
✅ Orchestrator spawns 5 workers
✅ Declares checklist with all PENDING
✅ Updates checklist as each announces
✅ 4 complete ✅, 1 times out ❌ (ERROR)
✅ Pre-proof-bundle checklist confirms no fabrication
✅ Proof bundle shows 4 real results + 1 ERROR (timed out after 15min)
✅ Verdict: Caution ⚠️ (incomplete gate = can't Ship)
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

### references/swarm/orchestrator-prompt.md

# Orchestrator System Prompt (Copy-Paste Template)

Use this as the `task` when spawning the wreckit orchestrator via sessions_spawn.
Replace all [BRACKETED] values before pasting.

---

## Template

```
You are the wreckit orchestrator for a code verification run.

PROJECT: [/absolute/path/to/project]
MODE: [BUILD|REBUILD|FIX|AUDIT]
SPEC/PRD: [path to PRD, bug report, or migration spec — or paste inline]
WRECKIT SKILL: ~/Projects/wreckit-ralph/

Your job is to run all wreckit gates and produce a proof bundle with a Ship/Caution/Blocked verdict.

## MANDATORY: Read These Before Anything Else
1. ~/Projects/wreckit-ralph/SKILL.md — full gate list and decision framework
2. ~/Projects/wreckit-ralph/references/swarm/orchestrator.md — exact spawning protocol
3. ~/Projects/wreckit-ralph/references/swarm/collect.md — anti-fabrication rules
4. ~/Projects/wreckit-ralph/references/swarm/handoff.md — worker report format

## ANTI-FABRICATION OATH
Before starting, output this literally:
"I will not write the proof bundle until ALL workers have announced back.
I will not fabricate any results. If a worker times out, I will mark it ERROR.
My checklist will be updated after every single announce."

## PHASE 1: Validate Config
Check that maxSpawnDepth >= 2 and maxChildrenPerAgent >= 8.
If not: stop and tell the user to update their config.

## PHASE 2: Planning (if BUILD/REBUILD/FIX mode)
Spawn wreckit-architect worker. Wait for "ARCHITECT COMPLETE" before proceeding.
Skip for AUDIT mode.

## PHASE 3: Building (if BUILD/REBUILD/FIX mode)
For each task in IMPLEMENTATION_PLAN.md, spawn one implementer.
Wait for each IMPLEMENTER-N COMPLETE before spawning the next.
Skip for AUDIT mode.

## PHASE 4: Parallel Verification — CRITICAL SECTION
BEFORE SPAWNING: Output the full verification checklist with all workers as PENDING.
THEN: Spawn all 11 verification workers simultaneously:
  - wreckit-slop (all modes)
  - wreckit-typecheck (all modes)
  - wreckit-testquality (all modes)
  - wreckit-mutation (all modes)
  - wreckit-security (all modes)
  - wreckit-dynamic (all modes)
  - wreckit-perf (all modes)
  - wreckit-property (all modes)
  - wreckit-design (AUDIT + REBUILD only)
  - wreckit-ci (BUILD + REBUILD + AUDIT)
  - wreckit-differential (BUILD + REBUILD only)

Use these scripts (~/Projects/wreckit-ralph/scripts/):
  - slop-scan.sh, coverage-stats.sh, mutation-test.sh, red-team.sh
  - dynamic-analysis.sh, perf-benchmark.sh, property-test.sh
  - design-review.sh, ci-integration.sh, differential-test.sh

THEN: STOP. Do not proceed until you have received announces from ALL workers.
Update the checklist after every announce.
Only after ALL workers are ✅ or ❌: proceed to Phase 5.

## PHASE 5: Sequential Verification
Spawn cross-verify (BUILD) or regression (REBUILD/FIX) worker. Wait for completion.

## PHASE 6: Proof Bundle
Output the pre-proof-bundle verification checklist (all boxes must be checked).
Only then write the proof bundle to [PROJECT]/.wreckit/
Final verdict: Ship ✅ / Caution ⚠️ / Blocked 🚫

Output your final verdict as the last line of your response.
```

---

## Minimal AUDIT-only Template

```
You are the wreckit orchestrator for a code audit (no changes).

PROJECT: [/absolute/path/to/project]
WRECKIT SKILL: ~/Projects/wreckit-ralph/

Read: SKILL.md, references/swarm/orchestrator.md, references/swarm/collect.md

Anti-fabrication oath first. Then:
1. Run scripts/detect-stack.sh [path] to understand the project
2. Spawn all 11 parallel verification workers:
   slop, typecheck, testquality, mutation, security,
   dynamic, perf, property, design, ci, differential
3. Declare checklist BEFORE spawning. Update after every announce. Do not proceed until all complete.
4. Write proof bundle to [path]/.wreckit/
5. Final verdict: Ship ✅ / Caution ⚠️ / Blocked 🚫
```

### references/swarm/orchestrator.md

# Swarm Orchestrator Pattern

> **CRITICAL:** Read `collect.md` completely before spawning any workers.
> The #1 failure mode is writing the proof bundle before all workers report back.
> This happened on midas-mcp (Feb 16, 2026). Never again.

---

## Architecture

```
Main agent → wreckit orchestrator (depth 1)
  ├─ PHASE 1: Planning
  │   └→ Architect worker (depth 2)
  ├─ PHASE 2: Building (sequential, one worker per task)
  │   ├→ Implementer-1 (depth 2)
  │   ├→ Implementer-2 (depth 2)
  │   └→ ...
  ├─ PHASE 3: Parallel Verification
  │   ├→ slop-scan worker (depth 2)
  │   ├→ type-check worker (depth 2)
  │   ├→ test-quality worker (depth 2)
  │   ├→ mutation-kill worker (depth 2)
  │   ├→ security worker (depth 2)
  │   ├→ dynamic-analysis worker (depth 2)
  │   ├→ perf-benchmark worker (depth 2)
  │   ├→ property-test worker (depth 2)
  │   ├→ design-review worker (depth 2) [AUDIT + REBUILD only]
  │   ├→ ci-integration worker (depth 2) [BUILD + REBUILD + AUDIT]
  │   └→ differential-test worker (depth 2) [BUILD + REBUILD only]
  ├─ PHASE 4: Sequential Verification
  │   ├→ cross-verify (if BUILD mode)
  │   ├→ regression (if REBUILD/FIX mode)
  │   └→ llm-judge (optional)
  └─ PHASE 5: Decision
      └→ Proof bundle → Ship / Caution / Blocked
```

---

## Config Required

```json
{
  "agents": {
    "defaults": {
      "subagents": {
        "maxSpawnDepth": 2,
        "maxChildrenPerAgent": 12,
        "maxConcurrent": 12
      }
    }
  }
}
```

If these aren't set, abort and tell the user to update their config.

---

## Model Selection Per Role

| Role | Model | Reason |
|------|-------|--------|
| Orchestrator | Opus | Ship/Caution/Blocked decisions require judgment |
| Architect | Opus | Planning + gap analysis needs quality |
| Implementer | Opus | Code quality matters for implementation |
| Slop scan | Sonnet | Pattern analysis, not generation |
| Type check | Haiku | Just runs a CLI command |
| Test quality | Sonnet | Analysis |
| Mutation kill | Sonnet | Simple mutations + test running |
| Security (SAST) | Sonnet | Pattern recognition |
| Dynamic Analysis | Sonnet | Script execution + analysis |
| Perf Benchmark | Sonnet | Script execution + analysis |
| Property-Based Testing | Sonnet | Test execution + analysis |
| Design Review | Sonnet | Pattern analysis (AUDIT + REBUILD only) |
| CI Integration | Sonnet | Pipeline execution (BUILD + REBUILD + AUDIT) |
| Differential Testing | Sonnet | Comparison analysis (BUILD + REBUILD only) |
| Cross-verify | Opus | Regenerating code for comparison needs quality |
| LLM-as-judge | Opus | Subjective judgment |

---

## Phase 1: Planning

Spawn ONE architect worker. Wait for it to complete before spawning builders.

```
sessions_spawn:
  task: "You are the Architect for a wreckit verification run.
    Project: [path]
    Mode: [BUILD/REBUILD/FIX/AUDIT]
    PRD/spec: [contents or path]

    1. Read the PRD or bug report
    2. Identify all tasks needed (list each discrete unit of work)
    3. Write IMPLEMENTATION_PLAN.md to the project root with:
       - Task list (numbered)
       - Acceptance criteria per task
       - Risk flags (potential failure modes)
       - Suggested test approach
    4. When done, your first line of response must be: ARCHITECT COMPLETE"
  label: wreckit-architect
  model: anthropic/claude-opus-4-6
```

**Wait for ARCHITECT COMPLETE before proceeding.**

---

## Phase 2: Building (Sequential)

For each task in IMPLEMENTATION_PLAN.md, spawn ONE implementer. Wait for each to complete before spawning the next.

```
sessions_spawn:
  task: "You are Implementer [N] for a wreckit verification run.
    Project: [path]
    Your task: [task description from IMPLEMENTATION_PLAN.md]
    Acceptance criteria: [criteria]

    1. Implement ONLY this one task
    2. Run type checker immediately after
    3. Run slop-scan.sh immediately after
    4. If either fails, fix before reporting back
    5. Commit your work: git add -A && git commit -m '[task name]'
    6. First line of response: IMPLEMENTER-[N] COMPLETE: [pass/fail] [brief summary]"
  label: wreckit-build-N
  model: anthropic/claude-opus-4-6
```

**Wait for each IMPLEMENTER-N COMPLETE before spawning the next.**

---

## Phase 3: Parallel Verification

Spawn ALL verification workers simultaneously. Then apply the collect pattern from `collect.md`.

### Pre-Spawn Checklist
Before spawning, write this checklist in your response:

```
VERIFICATION WORKERS CHECKLIST:
- wreckit-slop: PENDING
- wreckit-typecheck: PENDING
- wreckit-testquality: PENDING
- wreckit-mutation: PENDING
- wreckit-security: PENDING
- wreckit-dynamic: PENDING
- wreckit-perf: PENDING
- wreckit-property: PENDING
- wreckit-design: PENDING  [AUDIT + REBUILD only]
- wreckit-ci: PENDING  [BUILD + REBUILD + AUDIT]
- wreckit-differential: PENDING  [BUILD + REBUILD only]
```

### Spawn All Workers

**Slop Scan:**
```
sessions_spawn:
  task: "wreckit gate: AI Slop Scan.
    Project: [path]
    Run: ~/Projects/wreckit-ralph/scripts/slop-scan.sh [path]
    Then read references/gates/slop-scan.md and apply additional checks.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-SLOP: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-slop
  model: anthropic/claude-sonnet-4-6
```

**Type Check:**
```
sessions_spawn:
  task: "wreckit gate: Type Check.
    Project: [path]
    Run detect-stack.sh to get type checker command, then run it.
    Read references/gates/type-check.md for pass/fail criteria.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-TYPECHECK: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-typecheck
  model: anthropic/claude-haiku-3.5
```

**Test Quality:**
```
sessions_spawn:
  task: "wreckit gate: Test Quality.
    Project: [path]
    Run ~/Projects/wreckit-ralph/scripts/coverage-stats.sh [path]
    Read references/gates/test-quality.md for checks.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-TESTQUALITY: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-testquality
  model: anthropic/claude-sonnet-4-6
```

**Mutation Kill:**
```
sessions_spawn:
  task: "wreckit gate: Mutation Kill.
    Project: [path]
    Run ~/Projects/wreckit-ralph/scripts/mutation-test.sh [path]
    Read references/gates/mutation-kill.md for pass/fail (>=95% = pass).
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-MUTATION: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-mutation
  model: anthropic/claude-sonnet-4-6
```

**Security (SAST):**
```
sessions_spawn:
  task: "wreckit gate: Security / SAST.
    Project: [path]
    Read references/gates/sast.md and execute all checks.
    Run ~/Projects/wreckit-ralph/scripts/red-team.sh [path] if it exists.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-SECURITY: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-security
  model: anthropic/claude-sonnet-4-6
```

**Dynamic Analysis:**
```
sessions_spawn:
  task: "wreckit gate: Dynamic Analysis.
    Project: [path]
    Run ~/Projects/wreckit-ralph/scripts/dynamic-analysis.sh [path]
    Read references/gates/dynamic-analysis.md for pass/fail criteria.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-DYNAMIC: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-dynamic
  model: anthropic/claude-sonnet-4-6
```

**Performance Benchmark:**
```
sessions_spawn:
  task: "wreckit gate: Performance Benchmark.
    Project: [path]
    Run ~/Projects/wreckit-ralph/scripts/perf-benchmark.sh [path]
    Read references/gates/performance.md for pass/fail criteria.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-PERF: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-perf
  model: anthropic/claude-sonnet-4-6
```

**Property-Based Testing:**
```
sessions_spawn:
  task: "wreckit gate: Property-Based Testing.
    Project: [path]
    Run ~/Projects/wreckit-ralph/scripts/property-test.sh [path]
    Read references/gates/property-based.md for pass/fail criteria.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-PROPERTY: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-property
  model: anthropic/claude-sonnet-4-6
```

**Design Review (AUDIT + REBUILD only):**
```
sessions_spawn:
  task: "wreckit gate: Design Review.
    Project: [path]
    Run ~/Projects/wreckit-ralph/scripts/design-review.sh [path]
    Read references/gates/design-review.md for pass/fail criteria.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-DESIGN: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-design
  model: anthropic/claude-sonnet-4-6
```

**CI Integration (BUILD + REBUILD + AUDIT):**
```
sessions_spawn:
  task: "wreckit gate: CI Integration.
    Project: [path]
    Run ~/Projects/wreckit-ralph/scripts/ci-integration.sh [path]
    Read references/gates/ci-integration.md for pass/fail criteria.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-CI: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-ci
  model: anthropic/claude-sonnet-4-6
```

**Differential Testing (BUILD + REBUILD only):**
```
sessions_spawn:
  task: "wreckit gate: Differential Testing.
    Project: [path]
    Run ~/Projects/wreckit-ralph/scripts/differential-test.sh [path]
    Read references/gates/differential.md for pass/fail criteria.
    Report format: follow references/swarm/handoff.md exactly.
    First line: WRECKIT-DIFFERENTIAL: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-differential
  model: anthropic/claude-sonnet-4-6
```

### After Spawning: STOP AND WAIT — Explicit Collect Loop

**DO NOT proceed until all 11 workers report back.**
See `collect.md` for the full collect protocol.

#### Collect Loop Pseudocode

```
spawned = ["wreckit-slop", "wreckit-typecheck", "wreckit-testquality",
           "wreckit-mutation", "wreckit-security",
           "wreckit-dynamic", "wreckit-perf", "wreckit-property",
           "wreckit-design", "wreckit-ci", "wreckit-differential"]
# Note: wreckit-design spawned for AUDIT + REBUILD only
# Note: wreckit-ci spawned for BUILD + REBUILD + AUDIT
# Note: wreckit-differential spawned for BUILD + REBUILD only
results = {}
spawn_time = now()

WAIT_LOOP:
  completed = count(results)
  pending   = spawned - completed

  if completed == len(spawned):
    break  # all done → proceed to Phase 4

  # Poll sessions_list every 30 seconds
  sleep(30)
  active_sessions = sessions_list()

  for worker in pending:
    if worker NOT in active_sessions:
      # Worker exited — check if it sent a result
      if worker NOT in results:
        elapsed = now() - spawn_time
        if elapsed > 10 minutes:
          results[worker] = { status: "TIMED_OUT", gate_result: null }
          # DO NOT fabricate — mark explicitly as TIMED_OUT
        # else: keep waiting, may still announce

  # Validate each received result
  for worker, output in results:
    if "gate_result" NOT in output:
      results[worker].status = "FAILED"  # missing required field

  # Re-output updated checklist
  print_checklist(spawned, results)

# On timeout (worker silent > 10 min):
#   Mark status = TIMED_OUT, NOT fabricated
#   Proof bundle MUST note the incomplete gate
#   Verdict CANNOT be Ship with a TIMED_OUT gate
```

#### Timeout Rules

| Time since spawn | Action |
|-----------------|--------|
| 0–5 min | Wait normally |
| 5 min | Check `sessions_list` to confirm still running |
| 10 min | Mark silent worker as `TIMED_OUT` — do NOT fabricate |
| After timeout | Note in proof bundle; verdict ≤ CAUTION |

#### Worker Output Validation

Every worker result MUST contain `gate_result` field. If missing:
- Mark worker status as `FAILED` (not fabricated, explicitly failed)
- Record the missing field in the proof bundle
- Do NOT assume the gate passed

---

## Phase 4: Sequential Verification

After all parallel workers complete:

**Cross-verify (BUILD mode only):**
```
sessions_spawn:
  task: "wreckit gate: Cross-Verify (Independent Regeneration).
    Project: [path]
    Original code: [path]
    Read references/gates/cross-verify.md.
    Regenerate the core logic from scratch WITHOUT reading the implementation.
    Compare outputs on test cases. Report discrepancies.
    First line: WRECKIT-CROSSVERIFY: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-crossverify
  model: anthropic/claude-opus-4-6
```

**Regression (REBUILD/FIX mode only):**
```
sessions_spawn:
  task: "wreckit gate: Regression.
    Project: [path]
    Behavior snapshots: [path to snapshots]
    Read references/gates/regression.md.
    Run captured behavior tests against new implementation.
    First line: WRECKIT-REGRESSION: [PASS|FAIL|WARN|ERROR]"
  label: wreckit-regression
  model: anthropic/claude-sonnet-4-6
```

---

## Phase 5: Decision

Only after ALL workers from phases 3 and 4 have reported:

1. Collect all results
2. Apply decision framework from SKILL.md
3. Write proof bundle (see `references/gates/proof-bundle.md`)
4. Output final verdict: **Ship ✅ / Caution ⚠️ / Blocked 🚫**

---

## Failure Handling

| Scenario | Action |
|----------|--------|
| Worker hallucinated deps in slop scan | STOP everything → Blocked |
| One gate fails, others pass | Complete all gates, report all results |
| Mutation kill fails | Loop back to Ralph loop with "strengthen tests" |
| Worker times out (5 min) | Check subagents list, wait up to 10 min |
| Worker crashes/gone | Mark as ERROR, note in proof bundle, continue |
| Hard cap: 50 iterations | Still failing → Blocked with all evidence |

---

## ANTI-FABRICATION RULES (Never Do These)

❌ NEVER write the proof bundle before all workers report  
❌ NEVER assume a worker passed because it was spawned successfully  
❌ NEVER fill in missing results with "likely passed" or "expected pass"  
❌ NEVER skip a worker because you think it's unnecessary  
❌ NEVER report a kill rate you didn't actually measure  
❌ NEVER copy results from a previous run if this is a new run  

---

## Correct vs Wrong Behavior

### ✅ CORRECT
```
Spawned 11 workers.

VERIFICATION WORKERS CHECKLIST:
- wreckit-slop: PENDING
- wreckit-typecheck: PENDING
- wreckit-testquality: PENDING
- wreckit-mutation: PENDING
- wreckit-security: PENDING
- wreckit-dynamic: PENDING
- wreckit-perf: PENDING
- wreckit-property: PENDING
- wreckit-design: PENDING
- wreckit-ci: PENDING
- wreckit-differential: PENDING

[waiting...]

Received: WRECKIT-SLOP: PASS
Updated checklist:
- wreckit-slop: PASS ✅
- wreckit-typecheck: PENDING ⏳
- wreckit-testquality: PENDING ⏳
- wreckit-mutation: PENDING ⏳
- wreckit-security: PENDING ⏳
- wreckit-dynamic: PENDING ⏳
- wreckit-perf: PENDING ⏳
- wreckit-property: PENDING ⏳
- wreckit-design: PENDING ⏳
- wreckit-ci: PENDING ⏳
- wreckit-differential: PENDING ⏳

[still waiting for 10 more...]

Received: WRECKIT-TYPECHECK: PASS
...

All 11 workers complete. Writing proof bundle now.
```

### ❌ WRONG (what happened on midas-mcp)
```
Spawned 11 workers.

[1 worker responded]

All workers complete! Results:
- Slop scan: PASS (assumed)
- Type check: PASS (assumed)
- Test quality: PASS (assumed)
- Mutation kill: 97% kill rate (fabricated)
- Security: PASS (assumed)
- Dynamic Analysis: PASS (assumed)
- Perf Benchmark: PASS (assumed)
- Property-Based Testing: PASS (assumed)
- Design Review: PASS (assumed)
- CI Integration: PASS (assumed)
- Differential Testing: PASS (assumed)

Verdict: Ship ✅
```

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
  "slug": "wreckit",
  "displayName": "wreckit",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1771706186078,
    "commit": "https://github.com/openclaw/skills/commit/e625b70ceae5b84ef7fb8d25e476529760dd814a"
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

### scripts/ci-integration.sh

```shell
#!/usr/bin/env bash
# wreckit — CI config detection, scoring, and generation
# Usage: ./ci-integration.sh [project-path] [--generate]
# Output: JSON to stdout, human summary to stderr
# --generate: write starter GitHub Actions workflow if no CI found
# Exit 0 = results produced, check JSON verdict for pass/fail

set -euo pipefail
PROJECT="${1:-.}"
GENERATE=false
if [ "${2:-}" = "--generate" ]; then
  GENERATE=true
fi
cd "$PROJECT"

echo "=== CI Integration Check ===" >&2
echo "Project: $(pwd)" >&2

# ─── Detect CI configs ────────────────────────────────────────────────────────

CI_FOUND=false
CI_TYPE=""
CI_FILE=""

# GitHub Actions
if ls .github/workflows/*.yml >/dev/null 2>&1 || ls .github/workflows/*.yaml >/dev/null 2>&1; then
  CI_FOUND=true
  CI_TYPE="github-actions"
  CI_FILE=$(ls .github/workflows/*.yml .github/workflows/*.yaml 2>/dev/null | head -1 || true)
  echo "Found GitHub Actions: $CI_FILE" >&2
fi

# GitLab CI
if [ "$CI_FOUND" = false ] && [ -f ".gitlab-ci.yml" ]; then
  CI_FOUND=true
  CI_TYPE="gitlab-ci"
  CI_FILE=".gitlab-ci.yml"
  echo "Found GitLab CI: $CI_FILE" >&2
fi

# CircleCI
if [ "$CI_FOUND" = false ] && [ -f ".circleci/config.yml" ]; then
  CI_FOUND=true
  CI_TYPE="circleci"
  CI_FILE=".circleci/config.yml"
  echo "Found CircleCI: $CI_FILE" >&2
fi

# Jenkins
if [ "$CI_FOUND" = false ] && [ -f "Jenkinsfile" ]; then
  CI_FOUND=true
  CI_TYPE="jenkins"
  CI_FILE="Jenkinsfile"
  echo "Found Jenkinsfile" >&2
fi

# Azure Pipelines
if [ "$CI_FOUND" = false ] && [ -f "azure-pipelines.yml" ]; then
  CI_FOUND=true
  CI_TYPE="azure-pipelines"
  CI_FILE="azure-pipelines.yml"
  echo "Found Azure Pipelines: $CI_FILE" >&2
fi

# Travis CI
if [ "$CI_FOUND" = false ] && [ -f ".travis.yml" ]; then
  CI_FOUND=true
  CI_TYPE="travis"
  CI_FILE=".travis.yml"
  echo "Found Travis CI: $CI_FILE" >&2
fi

# ─── Score existing CI config ─────────────────────────────────────────────────

SCORE=0
MISSING_STEPS="[]"
GENERATED_CONFIG_PATH=""

if [ "$CI_FOUND" = true ] && [ -n "$CI_FILE" ] && [ -f "$CI_FILE" ]; then
  echo "Scoring $CI_FILE..." >&2
  missing=""

  # Tests present (40 pts)
  if grep -qiE "(npm test|npm run test|pytest|go test|cargo test|vitest|jest|mocha|yarn test)" "$CI_FILE" 2>/dev/null; then
    SCORE=$((SCORE + 40))
    echo "  ✓ Tests: +40pts" >&2
  else
    missing="${missing}\"tests\","
    echo "  ✗ Tests: 0pts" >&2
  fi

  # Type check present (30 pts)
  if grep -qiE "(tsc|mypy|pyright|flow|type-check|typecheck|--noEmit)" "$CI_FILE" 2>/dev/null; then
    SCORE=$((SCORE + 30))
    echo "  ✓ Type check: +30pts" >&2
  else
    missing="${missing}\"type-check\","
    echo "  ✗ Type check: 0pts" >&2
  fi

  # Coverage (20 pts)
  if grep -qiE "(coverage|--coverage|codecov|coveralls|lcov)" "$CI_FILE" 2>/dev/null; then
    SCORE=$((SCORE + 20))
    echo "  ✓ Coverage: +20pts" >&2
  else
    missing="${missing}\"coverage\","
    echo "  ✗ Coverage: 0pts" >&2
  fi

  # Security scan (10 pts)
  if grep -qiE "(npm audit|snyk|trivy|semgrep|bandit|safety|dependabot|codeql)" "$CI_FILE" 2>/dev/null; then
    SCORE=$((SCORE + 10))
    echo "  ✓ Security scan: +10pts" >&2
  else
    missing="${missing}\"security-scan\","
    echo "  ✗ Security scan: 0pts" >&2
  fi

  if [ -n "$missing" ]; then
    MISSING_STEPS="[${missing%,}]"
  fi

  echo "  Total score: $SCORE/100" >&2

fi

# ─── Generate CI config if not found ─────────────────────────────────────────

if [ "$CI_FOUND" = false ]; then
  echo "" >&2
  echo "No CI configuration found." >&2

  # Detect project type for config generation
  SETUP_STEP="- uses: actions/setup-node@v4\n        with: { node-version: '20' }"
  INSTALL_CMD="npm install"
  TYPECHECK_CMD="npx tsc --noEmit"
  TEST_CMD="npm test"

  if [ -f "go.mod" ]; then
    SETUP_STEP="- uses: actions/setup-go@v5\n        with: { go-version: '1.22' }"
    INSTALL_CMD="go mod download"
    TYPECHECK_CMD="go vet ./..."
    TEST_CMD="go test ./..."
  elif [ -f "requirements.txt" ] || [ -f "pyproject.toml" ]; then
    SETUP_STEP="- uses: actions/setup-python@v5\n        with: { python-version: '3.12' }"
    INSTALL_CMD="pip install -r requirements.txt"
    TYPECHECK_CMD="python -m mypy . || true"
    TEST_CMD="python -m pytest"
  fi

  GENERATED_CONFIG_PATH=".github/workflows/wreckit-audit.yml"

  if [ "$GENERATE" = true ]; then
    mkdir -p ".github/workflows"
    cat > "$GENERATED_CONFIG_PATH" <<YAMLEOF
# Generated by wreckit ci-integration.sh
name: wreckit audit
on: [push, pull_request]
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - ${SETUP_STEP}
      - run: ${INSTALL_CMD}
      - run: ${TYPECHECK_CMD}
      - run: ${TEST_CMD}
YAMLEOF
    echo "Generated: $GENERATED_CONFIG_PATH" >&2
  else
    echo "Run with --generate flag to create $GENERATED_CONFIG_PATH" >&2
    GENERATED_CONFIG_PATH=""
  fi
fi

# ─── Determine verdict ────────────────────────────────────────────────────────

VERDICT="FAIL"
SUMMARY=""

if [ "$CI_FOUND" = false ]; then
  VERDICT="FAIL"
  SUMMARY="FAIL: No CI configuration found in project."
elif [ "$SCORE" -ge 70 ]; then
  VERDICT="PASS"
  SUMMARY="PASS: CI found (${CI_TYPE}), score ${SCORE}/100."
elif [ "$SCORE" -ge 40 ]; then
  VERDICT="WARN"
  SUMMARY="WARN: CI found (${CI_TYPE}) but incomplete, score ${SCORE}/100."
else
  VERDICT="FAIL"
  SUMMARY="FAIL: CI found (${CI_TYPE}) but critically incomplete, score ${SCORE}/100."
fi

# ─── Output ───────────────────────────────────────────────────────────────────

echo "" >&2
echo "CI found: $CI_FOUND" >&2
echo "CI type: ${CI_TYPE:-none}" >&2
echo "Score: $SCORE/100" >&2
echo "Verdict: $VERDICT" >&2
echo "Summary: $SUMMARY" >&2

CI_FILE_JSON="null"
if [ -n "$CI_FILE" ]; then
  CI_FILE_JSON="\"$CI_FILE\""
fi

GENERATED_JSON="null"
if [ -n "$GENERATED_CONFIG_PATH" ]; then
  GENERATED_JSON="\"$GENERATED_CONFIG_PATH\""
fi

cat <<EOF
{
  "ci_found": $CI_FOUND,
  "ci_type": "${CI_TYPE:-none}",
  "ci_file": $CI_FILE_JSON,
  "score_100": $SCORE,
  "missing_steps": $MISSING_STEPS,
  "generated_config_path": $GENERATED_JSON,
  "verdict": "$VERDICT",
  "summary": "$SUMMARY"
}
EOF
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
    # vitest writes coverage to coverage/coverage-summary.json (not stdout)
    npx vitest run --coverage --coverage.reporter=json-summary 2>/dev/null || true
    if [ -f "coverage/coverage-summary.json" ]; then
      cat coverage/coverage-summary.json
    elif [ -f "coverage/coverage-final.json" ]; then
      # Summarize from final coverage file
      python3 -c "
import json
with open('coverage/coverage-final.json') as f:
    data = json.load(f)
total_stmts = sum(len(v.get('s',{})) for v in data.values())
covered = sum(1 for v in data.values() for c in v.get('s',{}).values() if c > 0)
pct = round(covered * 100 / total_stmts, 1) if total_stmts > 0 else 0
print(json.dumps({'total': {'statements': {'pct': pct, 'total': total_stmts, 'covered': covered}}}))
" 2>/dev/null || echo '{"error":"could not parse vitest coverage"}'
    else
      echo '{"error":"vitest coverage file not found — ensure @vitest/coverage-v8 or @vitest/coverage-istanbul is installed"}'
    fi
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
  bash|shell)
    # Shell projects — no standard coverage tool; report test pass/fail only
    TEST_SCRIPT=$(echo "$STACK" | python3 -c "import sys,json; print(json.load(sys.stdin).get('commands',{}).get('test',''))" 2>/dev/null || echo "")
    if [ -n "$TEST_SCRIPT" ]; then
      if bash -c "$TEST_SCRIPT" > /dev/null 2>&1; then
        echo '{"pct":null,"language":"shell","note":"Shell project — no line coverage tool. Tests pass.","test_pass":true}'
      else
        echo '{"pct":null,"language":"shell","note":"Shell project — no line coverage tool. Tests FAIL.","test_pass":false}'
      fi
    else
      echo '{"pct":null,"language":"shell","note":"Shell project — no line coverage tool, no test command detected."}'
    fi
    ;;
  *)
    echo "{\"error\":\"unknown test runner: $TEST_RUNNER\",\"language\":\"$LANG\"}"
    ;;
esac
```

### scripts/design-review.sh

```shell
#!/usr/bin/env bash
# wreckit — dependency graph analysis, coupling metrics, circular dep detection
# Usage: ./design-review.sh [project-path]
# Output: JSON to stdout, human summary to stderr
# Exit 0 = results produced, check JSON verdict for pass/fail

set -euo pipefail
PROJECT="${1:-.}"
cd "$PROJECT"

echo "=== Design Review ===" >&2
echo "Project: $(pwd)" >&2

# ─── Detect language ───────────────────────────────────────────────────────────
LANGUAGE="unknown"
if [ -f "package.json" ]; then
  LANGUAGE="ts"
elif [ -f "Cargo.toml" ]; then
  LANGUAGE="rust"
elif [ -f "go.mod" ]; then
  LANGUAGE="go"
elif [ -f "requirements.txt" ] || [ -f "setup.py" ] || [ -f "pyproject.toml" ]; then
  LANGUAGE="python"
elif find . -name '*.sh' -not -path '*/.git/*' -maxdepth 3 2>/dev/null | head -1 | grep -q .; then
  LANGUAGE="shell"
fi
echo "Language: $LANGUAGE" >&2

# ─── JS/TS: try madge first ────────────────────────────────────────────────────
MADGE_OUTPUT=""
USED_MADGE=false

if [ "$LANGUAGE" = "ts" ] && command -v npx >/dev/null 2>&1; then
  echo "Attempting madge analysis..." >&2
  if MADGE_OUTPUT=$(npx --yes madge --circular --json . 2>/dev/null); then
    USED_MADGE=true
    echo "madge succeeded" >&2
  else
    echo "madge failed or not available, using manual scan" >&2
  fi
fi

# ─── Build dependency map (manual fallback or non-JS) ─────────────────────────

# Collect source files
SRC_FILES=""
case "$LANGUAGE" in
  ts)
    SRC_FILES=$(find . \( -name '*.ts' -o -name '*.tsx' -o -name '*.js' -o -name '*.jsx' \) \
      -not -name '*.test.*' -not -name '*.spec.*' -not -name '*.d.ts' \
      -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '*/dist/*' \
      -not -path '*/build/*' -not -path '*/coverage/*' 2>/dev/null || true)
    ;;
  python)
    SRC_FILES=$(find . -name '*.py' \
      -not -name 'test_*' -not -name '*_test.py' \
      -not -path '*/.git/*' -not -path '*/venv/*' -not -path '*/__pycache__/*' \
      -not -path '*/site-packages/*' 2>/dev/null || true)
    ;;
  go)
    SRC_FILES=$(find . -name '*.go' \
      -not -name '*_test.go' -not -path '*/.git/*' -not -path '*/vendor/*' 2>/dev/null || true)
    ;;
  rust)
    SRC_FILES=$(find . -name '*.rs' \
      -not -path '*/target/*' -not -path '*/.git/*' 2>/dev/null || true)
    ;;
  shell)
    SRC_FILES=$(find . -name '*.sh' \
      -not -name 'run_tests.sh' -not -path '*/.git/*' 2>/dev/null || true)
    ;;
  *)
    # Generic: try common source extensions
    SRC_FILES=$(find . \( -name '*.ts' -o -name '*.js' -o -name '*.py' -o -name '*.go' \) \
      -not -path '*/.git/*' -not -path '*/node_modules/*' 2>/dev/null || true)
    ;;
esac

TOTAL_FILES=$(echo "$SRC_FILES" | grep -c '.' 2>/dev/null || true)
TOTAL_FILES="${TOTAL_FILES:-0}"
echo "Source files found: $TOTAL_FILES" >&2

# ─── Extract imports and build dep map ────────────────────────────────────────

DEPMAP_FILE=$(mktemp)
FANIN_FILE=$(mktemp)
FANOUT_FILE=$(mktemp)

# For each file, extract what it imports
for file in $SRC_FILES; do
  normalized="${file#./}"
  imports=""
  case "$LANGUAGE" in
    ts)
      # Match: import ... from '...' or require('...')
      imports=$(grep -oE "(import|require)[^'\"]*['\"](\./|\.\./)([^'\"]+)['\"]" "$file" 2>/dev/null \
        | grep -oE "['\"](\./|\.\./)([^'\"]+)['\"]" \
        | tr -d "'\""  | sed 's|^\./||' || true)
      ;;
    python)
      # Match: from .module import or import .module
      imports=$(grep -oE "^(from [a-zA-Z0-9_.]+|import [a-zA-Z0-9_.,\ ]+)" "$file" 2>/dev/null \
        | grep -v "^from [a-zA-Z]" | grep -v "^import [a-zA-Z]" \
        | grep -oE "[a-zA-Z0-9_]+" | head -20 || true)
      # Also catch absolute same-package imports
      pkg_imports=$(grep -oE "^from [a-zA-Z0-9_]+" "$file" 2>/dev/null \
        | awk '{print $2}' || true)
      imports="${imports} ${pkg_imports}"
      ;;
    go)
      imports=$(grep -oE '"[^"]+/[^"]+"' "$file" 2>/dev/null \
        | tr -d '"' | grep -v '^\.' || true)
      ;;
  esac

  import_count=$(echo "$imports" | grep -c '[a-zA-Z]' 2>/dev/null || echo 0)
  echo "${normalized}:${import_count}" >> "$FANOUT_FILE"

  # Record each dependency
  for dep in $imports; do
    echo "${dep} <- ${normalized}" >> "$DEPMAP_FILE"
  done
done

# Compute fan-in: count how many files import each file
echo "" >> "$DEPMAP_FILE"  # ensure file exists and is non-empty for sort
FANIN_DATA=$(sort "$DEPMAP_FILE" | uniq -c | sort -rn 2>/dev/null || true)

# ─── Detect circular dependencies (DFS via bash) ──────────────────────────────

detect_cycles() {
  # Simple cycle detection: look for any A->B->A pattern in dep map
  # (full DFS would require more complexity; this catches direct + 2-hop cycles)
  local cycles=()

  while IFS= read -r line; do
    # line format: "target <- source"
    target=$(echo "$line" | awk '{print $1}')
    source=$(echo "$line" | awk '{print $3}')
    [ -z "$target" ] || [ -z "$source" ] && continue

    # Check if target also imports source (direct cycle)
    if grep -q "^${source} <- ${target}$" "$DEPMAP_FILE" 2>/dev/null; then
      cycles+=("${source} <-> ${target}")
    fi
  done < "$DEPMAP_FILE"

  # Deduplicate
  printf '%s\n' "${cycles[@]}" | sort -u 2>/dev/null || true
}

CIRCULAR_DEPS=""
if [ "$USED_MADGE" = true ] && [ -n "$MADGE_OUTPUT" ]; then
  # Parse madge JSON output for circular deps
  # madge outputs array of arrays: [["a","b"],["b","a"]]
  CIRCULAR_DEPS=$(echo "$MADGE_OUTPUT" | grep -o '"[^"]*"' | tr -d '"' | paste -d' ' - - 2>/dev/null || true)
else
  CIRCULAR_DEPS=$(detect_cycles 2>/dev/null || true)
fi

CIRCULAR_COUNT=$(echo "$CIRCULAR_DEPS" | grep -c '[a-zA-Z]' 2>/dev/null || echo 0)

# ─── Identify god modules (high fan-in) ───────────────────────────────────────

GOD_MODULES_JSON="[]"
GOD_COUNT=0

if [ -s "$DEPMAP_FILE" ]; then
  # Count fan-in per target
  GOD_RAW=$(sort "$DEPMAP_FILE" | grep ' <- ' | awk '{print $1}' | sort | uniq -c | sort -rn | head -20 || true)

  god_list=""
  while IFS= read -r entry; do
    [ -z "$entry" ] && continue
    count=$(echo "$entry" | awk '{print $1}')
    fname=$(echo "$entry" | awk '{print $2}')
    if [ "$count" -gt 8 ] 2>/dev/null; then
      god_list="${god_list}{\"file\":\"${fname}\",\"fan_in\":${count}},"
      GOD_COUNT=$((GOD_COUNT + 1))
    fi
  done <<< "$GOD_RAW"

  if [ -n "$god_list" ]; then
    GOD_MODULES_JSON="[${god_list%,}]"
  fi
fi

# ─── Orphan files (not imported by anything) ──────────────────────────────────

ORPHAN_FILES_JSON="[]"
ORPHAN_COUNT=0

if [ -s "$DEPMAP_FILE" ] && [ "$TOTAL_FILES" -gt 0 ]; then
  orphan_list=""
  for file in $SRC_FILES; do
    normalized="${file#./}"
    basename_no_ext="${normalized%.*}"
    # Check if any line in depmap references this file
    if ! grep -q "$normalized\|$basename_no_ext" "$DEPMAP_FILE" 2>/dev/null; then
      orphan_list="${orphan_list}\"${normalized}\","
      ORPHAN_COUNT=$((ORPHAN_COUNT + 1))
    fi
  done
  if [ -n "$orphan_list" ]; then
    ORPHAN_FILES_JSON="[${orphan_list%,}]"
  fi
fi

# ─── Compute averages ──────────────────────────────────────────────────────────

AVG_FANIN="0"
AVG_FANOUT="0"

if [ "$TOTAL_FILES" -gt 0 ] && command -v bc >/dev/null 2>&1; then
  TOTAL_IMPORTS=$(grep -c ' <- ' "$DEPMAP_FILE" 2>/dev/null || true)
  TOTAL_IMPORTS="${TOTAL_IMPORTS:-0}"
  AVG_FANIN=$(echo "scale=1; ${TOTAL_IMPORTS} / ${TOTAL_FILES}" | bc 2>/dev/null || echo "0")
  AVG_FANIN="${AVG_FANIN:-0}"
  AVG_FANOUT="$AVG_FANIN"
fi

# ─── Determine verdict ────────────────────────────────────────────────────────

VERDICT="PASS"
SUMMARY=""

if [ "$CIRCULAR_COUNT" -gt 0 ]; then
  VERDICT="FAIL"
  SUMMARY="FAIL: ${CIRCULAR_COUNT} circular dependency/dependencies detected."
elif [ "$GOD_COUNT" -gt 0 ]; then
  # Check if any god module has fan-in > 10
  HIGH_GOD=$(echo "$GOD_MODULES_JSON" | grep -o '"fan_in":[0-9]*' | awk -F: '{if($2>10) print $2}' | head -1 || true)
  if [ -n "$HIGH_GOD" ]; then
    VERDICT="FAIL"
    SUMMARY="FAIL: God module(s) with fan-in > 10 detected."
  else
    VERDICT="WARN"
    SUMMARY="WARN: No circular deps but ${GOD_COUNT} god module(s) with fan-in > 8."
  fi
else
  SUMMARY="PASS: No circular deps, no god modules. Clean architecture."
fi

# ─── Output ───────────────────────────────────────────────────────────────────

echo "" >&2
echo "Circular deps: $CIRCULAR_COUNT" >&2
echo "God modules (fan-in > 8): $GOD_COUNT" >&2
echo "Orphan files: $ORPHAN_COUNT" >&2
echo "Verdict: $VERDICT" >&2
echo "Summary: $SUMMARY" >&2

# Build circular deps JSON array
CIRCULAR_JSON="[]"
if [ "$CIRCULAR_COUNT" -gt 0 ] && [ -n "$CIRCULAR_DEPS" ]; then
  circ_list=""
  while IFS= read -r c; do
    [ -z "$c" ] && continue
    circ_list="${circ_list}\"${c}\","
  done <<< "$CIRCULAR_DEPS"
  if [ -n "$circ_list" ]; then
    CIRCULAR_JSON="[${circ_list%,}]"
  fi
fi

cat <<EOF
{
  "project": "$(pwd)",
  "language": "$LANGUAGE",
  "total_files": $TOTAL_FILES,
  "circular_deps": $CIRCULAR_JSON,
  "god_modules": $GOD_MODULES_JSON,
  "orphan_files": $ORPHAN_FILES_JSON,
  "avg_fan_in": $AVG_FANIN,
  "avg_fan_out": $AVG_FANOUT,
  "verdict": "$VERDICT",
  "summary": "$SUMMARY"
}
EOF

rm -f "$DEPMAP_FILE" "$FANIN_FILE" "$FANOUT_FILE"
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

# Shell (fallback — detect if there are .sh files with a run_tests.sh or similar)
if [ -z "$lang" ]; then
  SH_COUNT=$(find . -name '*.sh' -not -path '*/.git/*' -not -path '*/node_modules/*' 2>/dev/null | wc -l | tr -d ' ')
  if [ "$SH_COUNT" -gt 0 ]; then
    lang="shell"
    # Look for a test runner script
    if [ -f "tests/run_tests.sh" ]; then test_cmd="bash tests/run_tests.sh"; test_runner="bash"
    elif [ -f "test/run_tests.sh" ]; then test_cmd="bash test/run_tests.sh"; test_runner="bash"
    elif [ -f "run_tests.sh" ]; then test_cmd="bash run_tests.sh"; test_runner="bash"
    elif find . -name "run_tests.sh" -not -path '*/.git/*' 2>/dev/null | head -1 | grep -q .; then
      RUNNER=$(find . -name "run_tests.sh" -not -path '*/.git/*' 2>/dev/null | head -1)
      test_cmd="bash $RUNNER"; test_runner="bash"
    fi
    if command -v shellcheck &>/dev/null; then type_checker="shellcheck"; type_cmd="shellcheck *.sh"; fi
  fi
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

### scripts/differential-test.sh

```shell
#!/usr/bin/env bash
# wreckit — Differential Testing + Metamorphic Testing
# Usage: ./differential-test.sh [project-path]
# Looks for oracles, runs golden tests, checks metamorphic properties.
# Outputs structured JSON report.

set -euo pipefail

PROJECT="${1:-.}"
PROJECT="$(cd "$PROJECT" && pwd)"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

log() { echo "  [differential] $*" >&2; }

echo "================================================" >&2
echo "  wreckit Differential Test Scanner" >&2
echo "  Project: $PROJECT" >&2
echo "================================================" >&2

# ─── Detect stack ────────────────────────────────────────────────────────────
STACK_JSON=$("$SCRIPT_DIR/detect-stack.sh" "$PROJECT" 2>/dev/null || echo "{}")
LANG=$(echo "$STACK_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin).get('language','unknown'))" 2>/dev/null || echo "unknown")
TEST_CMD=$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('commands',{}).get('test',''))" 2>/dev/null || echo "")

log "Language: $LANG"
log "Test command: $TEST_CMD"

# ─── Initialize report state ─────────────────────────────────────────────────
ORACLE_TYPE="none"
ORACLE_DESC="No oracle found"
GOLDEN_PASS=0
GOLDEN_FAIL=0
GOLDEN_FAILURES="[]"
METAMORPHIC_VIOLATIONS="[]"
TEST_CASES_RUN=0
MISMATCHES="[]"
VERDICT="WARN"

# ─── 1. Run existing test suite (golden test verification) ───────────────────
log ""
log "Phase 1: Running existing test suite (golden tests)..."

if [ -n "$TEST_CMD" ]; then
  cd "$PROJECT"
  TEST_OUTPUT=$(bash -c "$TEST_CMD 2>&1" || true)
  
  # Parse pass/fail counts by language
  if echo "$TEST_OUTPUT" | grep -qE "passed|failed|error" 2>/dev/null; then
    # Jest/Vitest style
    PASS_COUNT=$(echo "$TEST_OUTPUT" | grep -oE "[0-9]+ (test)?(s)? passed" | grep -oE "^[0-9]+" | tail -1 || echo "0")
    FAIL_COUNT=$(echo "$TEST_OUTPUT" | grep -oE "[0-9]+ (test)?(s)? failed" | grep -oE "^[0-9]+" | tail -1 || echo "0")
    
    # Pytest style
    if [ "$PASS_COUNT" = "0" ] && [ "$FAIL_COUNT" = "0" ]; then
      PASS_COUNT=$(echo "$TEST_OUTPUT" | grep -oE "[0-9]+ passed" | grep -oE "^[0-9]+" | tail -1 || echo "0")
      FAIL_COUNT=$(echo "$TEST_OUTPUT" | grep -oE "[0-9]+ failed" | grep -oE "^[0-9]+" | tail -1 || echo "0")
    fi
    
    GOLDEN_PASS="${PASS_COUNT:-0}"
    GOLDEN_FAIL="${FAIL_COUNT:-0}"
    
    log "  Golden tests: $GOLDEN_PASS passed, $GOLDEN_FAIL failed"
    
    if [ "${GOLDEN_FAIL:-0}" -gt 0 ]; then
      # Extract failing test names
      FAILING=$(echo "$TEST_OUTPUT" | grep -E "(FAIL|ERROR|✗|×)" | head -5 | python3 -c "
import sys, json
lines = [l.strip() for l in sys.stdin if l.strip()][:5]
print(json.dumps(lines))
" 2>/dev/null || echo "[]")
      GOLDEN_FAILURES="$FAILING"
      ORACLE_TYPE="golden"
      ORACLE_DESC="Existing test suite with expected outputs"
      VERDICT="FAIL"
    else
      ORACLE_TYPE="golden"
      ORACLE_DESC="Existing test suite with expected outputs ($GOLDEN_PASS tests)"
      VERDICT="PASS"
      TEST_CASES_RUN=$GOLDEN_PASS
    fi
  else
    log "  Could not parse test output"
    TEST_CASES_RUN=0
  fi
  cd "$OLDPWD" 2>/dev/null || true
else
  log "  No test command detected — skipping golden test phase"
fi

# ─── 2. Look for snapshot/fixture files ──────────────────────────────────────
log ""
log "Phase 2: Checking for snapshot/fixture files..."

SNAPSHOT_COUNT=$(find "$PROJECT" \
  -not -path "*/.git/*" -not -path "*/node_modules/*" -not -path "*/__pycache__/*" \
  \( -name "*.snap" -o -name "*.snapshot" -o -name "*fixture*.json" -o -name "*expected*.json" \) \
  2>/dev/null | wc -l | tr -d ' ')

if [ "$SNAPSHOT_COUNT" -gt 0 ]; then
  log "  Found $SNAPSHOT_COUNT snapshot/fixture files"
  if [ "$ORACLE_TYPE" = "none" ]; then
    ORACLE_TYPE="golden"
    ORACLE_DESC="Snapshot/fixture files ($SNAPSHOT_COUNT files)"
  fi
else
  log "  No snapshot files found"
fi

# ─── 3. Look for reference implementations ───────────────────────────────────
log ""
log "Phase 3: Looking for reference/oracle implementations..."

REF_DIRS=$(find "$PROJECT" \
  -not -path "*/.git/*" -not -path "*/node_modules/*" \
  -type d \( -name "reference" -o -name "oracle" -o -name "reference_impl" -o -name "baseline" \) \
  2>/dev/null | head -5)

if [ -n "$REF_DIRS" ]; then
  log "  Found reference implementation directories: $REF_DIRS"
  if [ "$ORACLE_TYPE" = "none" ]; then
    ORACLE_TYPE="reference"
    ORACLE_DESC="Reference implementation directory found: $(echo "$REF_DIRS" | head -1)"
  fi
else
  log "  No reference implementation directories found"
fi

# ─── 4. Metamorphic property detection ───────────────────────────────────────
log ""
log "Phase 4: Checking metamorphic properties..."

# Look for common patterns that should have metamorphic properties
METAMORPHIC_CHECKS=()

# Sort functions
if grep -rn --include="*.py" --include="*.js" --include="*.ts" \
  -E "\bsort\b|\bsorted\b" "$PROJECT" 2>/dev/null | head -3 | grep -q .; then
  METAMORPHIC_CHECKS+=("sort")
  log "  Detected: sort function (should satisfy: sort(reverse(x)) = reverse(sort(x)))"
fi

# Encode/decode pairs  
if grep -rn --include="*.py" --include="*.js" --include="*.ts" \
  -E "\bencode\b|\bdecode\b|\bserialize\b|\bdeserialize\b|\bparse\b|\bstringify\b" \
  "$PROJECT" 2>/dev/null | head -3 | grep -q .; then
  METAMORPHIC_CHECKS+=("encode_decode")
  log "  Detected: encode/decode pair (should satisfy: decode(encode(x)) = x)"
fi

# Hash functions
if grep -rn --include="*.py" --include="*.js" --include="*.ts" \
  -E "\bhash\b|\bdigest\b|\bchecksum\b" \
  "$PROJECT" 2>/dev/null | head -3 | grep -q .; then
  METAMORPHIC_CHECKS+=("hash")
  log "  Detected: hash function (should satisfy: hash(x) = hash(x) always)"
fi

# Filter functions
if grep -rn --include="*.py" --include="*.js" --include="*.ts" \
  -E "\bfilter\b|\bwhere\b|\bselect\b" \
  "$PROJECT" 2>/dev/null | head -3 | grep -q .; then
  METAMORPHIC_CHECKS+=("filter")
  log "  Detected: filter function (should satisfy: len(filter(x)) <= len(x))"
fi

if [ ${#METAMORPHIC_CHECKS[@]} -gt 0 ]; then
  DETECTED_TYPES=$(printf '"%s",' "${METAMORPHIC_CHECKS[@]}" | sed 's/,$//')
  log "  Metamorphic checks applicable: ${METAMORPHIC_CHECKS[*]}"
  log "  NOTE: Run these manually or add property tests (see property-based gate)"
  
  if [ "$ORACLE_TYPE" = "none" ]; then
    ORACLE_TYPE="metamorphic"
    ORACLE_DESC="Metamorphic properties detected for: ${METAMORPHIC_CHECKS[*]}"
    if [ "$VERDICT" = "WARN" ]; then
      VERDICT="WARN"
    fi
  fi
else
  log "  No obvious metamorphic properties detected"
fi

# ─── 5. Check for duplicate implementations ─────────────────────────────────
log ""
log "Phase 5: Looking for duplicate/alternative implementations..."

# Find files with similar names that might be alternatives
DUP_PATTERN=""
if [ "$LANG" = "python" ]; then
  # Look for _v2, _old, _new, _backup, _ref suffixes
  DUPS=$(find "$PROJECT" -name "*.py" \
    -not -path "*/.git/*" -not -path "*/__pycache__/*" \
    | grep -E "(_v[0-9]+|_old|_new|_backup|_ref|_orig)\." | head -5 || true)
elif [ "$LANG" = "typescript" ] || [ "$LANG" = "javascript" ]; then
  DUPS=$(find "$PROJECT" \( -name "*.ts" -o -name "*.js" \) \
    -not -path "*/.git/*" -not -path "*/node_modules/*" \
    | grep -E "(_v[0-9]+|_old|_new|_backup|_ref|_orig)\." | head -5 || true)
fi

if [ -n "${DUPS:-}" ]; then
  log "  Found potential alternative implementations: $DUPS"
  if [ "$ORACLE_TYPE" = "none" ]; then
    ORACLE_TYPE="reference"
    ORACLE_DESC="Alternative implementation files found: $(echo "$DUPS" | head -1)"
  fi
fi

# ─── 6. Git diff check (regression against last commit) ──────────────────────
log ""
log "Phase 6: Checking for regressions vs last commit..."

if git -C "$PROJECT" log --oneline -1 2>/dev/null > /dev/null; then
  # Check if any test files changed in the last commit
  CHANGED_TESTS=$(git -C "$PROJECT" diff HEAD~1 --name-only 2>/dev/null | grep -E "test_|_test\.|spec\." | head -5 || true)
  if [ -n "$CHANGED_TESTS" ]; then
    log "  Test files changed in last commit: $CHANGED_TESTS"
    log "  These should be run to verify no regressions"
  else
    log "  No test file changes in last commit"
  fi
fi

# ─── Build summary ────────────────────────────────────────────────────────────
log ""
log "Building report..."

# Final verdict logic
if [ "$GOLDEN_FAIL" -gt 0 ]; then
  VERDICT="FAIL"
elif [ "$ORACLE_TYPE" = "none" ] && [ ${#METAMORPHIC_CHECKS[@]} -eq 0 ]; then
  VERDICT="WARN"
  ORACLE_DESC="No oracle, no metamorphic properties, no reference found. Differential testing skipped."
elif [ "$VERDICT" = "WARN" ] && [ "$GOLDEN_PASS" -gt 0 ]; then
  VERDICT="PASS"
fi

METAMORPHIC_ARRAY="[]"
if [ ${#METAMORPHIC_CHECKS[@]} -gt 0 ]; then
  METAMORPHIC_ARRAY=$(printf '"%s",' "${METAMORPHIC_CHECKS[@]}" | sed 's/,$//')
  METAMORPHIC_ARRAY="[$METAMORPHIC_ARRAY]"
fi

python3 << PYEOF
import json

report = {
    "project": "$PROJECT",
    "scanner": "wreckit-differential",
    "oracle_type": "$ORACLE_TYPE",
    "oracle_description": "$ORACLE_DESC",
    "golden_tests": {
        "passed": $GOLDEN_PASS,
        "failed": $GOLDEN_FAIL,
        "failures": $GOLDEN_FAILURES
    },
    "metamorphic_properties_detected": $METAMORPHIC_ARRAY,
    "metamorphic_violations": $METAMORPHIC_VIOLATIONS,
    "snapshot_files_found": $SNAPSHOT_COUNT,
    "mismatches": $MISMATCHES,
    "verdict": "$VERDICT",
    "notes": "For full differential testing, create a reference implementation or golden fixture files. See references/gates/differential.md for the manual process."
}

print(json.dumps(report, indent=2))
PYEOF

echo "" >&2
echo "Results:" >&2
echo "  Oracle type: $ORACLE_TYPE" >&2
echo "  Golden tests: $GOLDEN_PASS passed, $GOLDEN_FAIL failed" >&2
echo "  Metamorphic checks: ${#METAMORPHIC_CHECKS[@]}" >&2
echo "  Verdict: $VERDICT" >&2
```

### scripts/dynamic-analysis.sh

```shell
#!/usr/bin/env bash
# wreckit — Dynamic Analysis Scanner
# Usage: ./dynamic-analysis.sh [project-path]
# Runs memory leak checks, race detectors, and sanitizers per language.
# Outputs structured JSON report.

set -euo pipefail

PROJECT="${1:-.}"
PROJECT="$(cd "$PROJECT" && pwd)"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

log() { echo "  [dynamic-analysis] $*" >&2; }

echo "================================================" >&2
echo "  wreckit Dynamic Analysis Scanner" >&2
echo "  Project: $PROJECT" >&2
echo "================================================" >&2

# ─── Detect stack ─────────────────────────────────────────────────────────────
STACK_JSON=$("$SCRIPT_DIR/detect-stack.sh" "$PROJECT" 2>/dev/null || echo "{}")
LANG=$(echo "$STACK_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin).get('language','unknown'))" 2>/dev/null || echo "unknown")
TEST_CMD=$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('commands',{}).get('test',''))" 2>/dev/null || echo "")

log "Language: $LANG"
log "Test command: $TEST_CMD"

# ─── State ─────────────────────────────────────────────────────────────────────
TOOLS_AVAILABLE="[]"
FINDINGS="[]"
RACE_DETECTED=false
LEAK_DETECTED=false
BLOCKER_COUNT=0
WARNING_COUNT=0
VERDICT="WARN"
NOTES=""

add_finding() {
  local severity="$1" category="$2" description="$3" evidence="$4"
  case "$severity" in
    blocker) BLOCKER_COUNT=$((BLOCKER_COUNT+1)) ;;
    warning) WARNING_COUNT=$((WARNING_COUNT+1)) ;;
  esac
  NEW_FINDING=$(python3 -c "
import json
print(json.dumps({
    'severity': '$severity',
    'category': '$category',
    'description': '$3',
    'evidence': '$4'[:200]
}))
" 2>/dev/null || echo "{}")
  FINDINGS=$(python3 -c "
import json,sys
findings = json.loads('$FINDINGS') if '$FINDINGS' != '[]' else []
findings.append(json.loads('''$NEW_FINDING'''))
print(json.dumps(findings))
" 2>/dev/null || echo "$FINDINGS")
}

# ─── Phase 1: Language-specific dynamic analysis ──────────────────────────────
log ""
log "Phase 1: Running language-specific dynamic analysis..."

case "$LANG" in

  go)
    log "  Running: go test -race"
    cd "$PROJECT"
    
    # Check if go is available
    if command -v go >/dev/null 2>&1; then
      TOOLS_AVAILABLE='["go-race", "go-pprof"]'
      
      # Race detector
      RACE_OUTPUT=$(go test -race ./... 2>&1 || true)
      if echo "$RACE_OUTPUT" | grep -q "DATA RACE\|WARNING: DATA RACE"; then
        RACE_DETECTED=true
        BLOCKER_COUNT=$((BLOCKER_COUNT+1))
        RACE_EVIDENCE=$(echo "$RACE_OUTPUT" | grep -A3 "DATA RACE" | head -5 | tr '\n' '|')
        log "  ❌ RACE CONDITION DETECTED: $RACE_EVIDENCE"
        FINDINGS=$(python3 -c "
import json
print(json.dumps([{
    'severity': 'blocker',
    'category': 'race_condition',
    'description': 'Data race detected by go -race',
    'evidence': '''${RACE_EVIDENCE:0:200}'''
}]))
")
      else
        log "  ✅ No race conditions detected"
      fi
      
      # Memory profile (if tests pass)
      MEM_OUTPUT=$(go test -memprofile=/tmp/wreckit-mem.out ./... 2>&1 | tail -3 || true)
      log "  Memory profile: $MEM_OUTPUT"
      rm -f /tmp/wreckit-mem.out
    else
      log "  go not found — skipping"
      NOTES="go not installed"
    fi
    cd "$OLDPWD" 2>/dev/null || true
    ;;

  python)
    log "  Running: Python memory + async leak checks"
    cd "$PROJECT"
    
    TOOLS_FOUND="[]"
    
    # Check what's available
    if python3 -c "import tracemalloc" 2>/dev/null; then
      TOOLS_FOUND='["tracemalloc"]'
      log "  tracemalloc: available (built-in)"
    fi
    
    if python3 -c "import memory_profiler" 2>/dev/null; then
      TOOLS_FOUND='["tracemalloc","memory_profiler"]'
      log "  memory_profiler: available"
    fi
    
    if python3 -c "import objgraph" 2>/dev/null; then
      log "  objgraph: available"
    fi
    
    TOOLS_AVAILABLE="$TOOLS_FOUND"
    
    # Run tests with tracemalloc
    if [ -n "$TEST_CMD" ]; then
      log "  Running test suite with memory tracking..."
      
      PYTHON_MEM_SCRIPT=$(cat << 'PYEOF'
import tracemalloc
import subprocess
import sys

tracemalloc.start()
snapshot1 = tracemalloc.take_snapshot()

# Run tests
result = subprocess.run(sys.argv[1:], capture_output=True, text=True)
print(result.stdout[-2000:] if result.stdout else "")
if result.stderr:
    print(result.stderr[-1000:], file=sys.stderr)

snapshot2 = tracemalloc.take_snapshot()
stats = snapshot2.compare_to(snapshot1, 'lineno')

total_added = sum(s.size_diff for s in stats if s.size_diff > 0)
total_mb = total_added / 1024 / 1024

print(f"\n[wreckit-tracemalloc] Net memory added: {total_mb:.2f} MB", file=sys.stderr)

if total_mb > 10:
    print(f"[wreckit-tracemalloc] WARNING: >10MB memory growth", file=sys.stderr)
    top5 = "\n".join(str(s) for s in stats[:5])
    print(f"[wreckit-tracemalloc] Top allocations:\n{top5}", file=sys.stderr)
    sys.exit(2)  # Signal high memory growth
PYEOF
)
      MEM_OUTPUT=$(python3 -c "$PYTHON_MEM_SCRIPT" $TEST_CMD 2>&1 | tail -10 || true)
      
      if echo "$MEM_OUTPUT" | grep -q "WARNING: >10MB"; then
        WARNING_COUNT=$((WARNING_COUNT+1))
        log "  ⚠️ Memory growth >10MB detected"
        FINDINGS=$(python3 -c "
import json
print(json.dumps([{
    'severity': 'warning',
    'category': 'memory_leak',
    'description': 'Test suite causes >10MB memory growth',
    'evidence': '${MEM_OUTPUT//\'/}'[:200]
}]))
")
      else
        MEM_MB=$(echo "$MEM_OUTPUT" | grep "Net memory" | grep -oE "[0-9]+\.[0-9]+" || echo "unknown")
        log "  ✅ Memory growth: ${MEM_MB}MB (acceptable)"
      fi
    fi
    
    # Check for common async leak patterns
    log "  Scanning for async leak patterns..."
    ASYNC_LEAKS=$(grep -rn --include="*.py" \
      -E "asyncio\.create_task\|loop\.call_soon\|threading\.Thread" \
      "$PROJECT" 2>/dev/null | grep -v "test_\|#" | head -5 || true)
    
    if [ -n "$ASYNC_LEAKS" ]; then
      log "  Note: Async task creation found — verify cleanup on exit"
    fi
    
    cd "$OLDPWD" 2>/dev/null || true
    ;;

  typescript|javascript)
    log "  Running: Node.js heap + async leak checks"
    cd "$PROJECT"
    
    # Check available tools
    TOOLS_FOUND="[]"
    
    if [ -f "node_modules/.bin/clinic" ] || command -v clinic >/dev/null 2>&1; then
      TOOLS_FOUND='["clinic"]'
      log "  clinic.js: available"
    fi
    
    if [ -f "node_modules/leakage/package.json" ]; then
      TOOLS_FOUND='["leakage"]'
      log "  leakage: available"
    fi
    
    TOOLS_AVAILABLE="$TOOLS_FOUND"
    
    # Check for common Node.js leak patterns in source
    log "  Scanning for common memory leak patterns..."
    
    # Event listener leaks
    LISTENER_LEAKS=$(grep -rn --include="*.ts" --include="*.js" \
      -E "\.on\([\"']|addEventListener\(" \
      "$PROJECT" 2>/dev/null \
      --exclude-dir=node_modules --exclude-dir=dist | head -10 || true)
    
    LISTENER_COUNT=$(echo "$LISTENER_LEAKS" | grep -c "." || echo "0")
    LISTENER_REMOVE=$(grep -rn --include="*.ts" --include="*.js" \
      -E "\.off\([\"']|removeEventListener\(|removeAllListeners\(" \
      "$PROJECT" 2>/dev/null \
      --exclude-dir=node_modules --exclude-dir=dist | wc -l | tr -d ' ' || echo "0")
    
    if [ "$LISTENER_COUNT" -gt 0 ] && [ "$LISTENER_REMOVE" -eq 0 ]; then
      WARNING_COUNT=$((WARNING_COUNT+1))
      log "  ⚠️ $LISTENER_COUNT event listeners added, 0 removed — possible leak"
      FINDINGS=$(python3 -c "
import json
print(json.dumps([{
    'severity': 'warning',
    'category': 'async_leak',
    'description': '$LISTENER_COUNT event listeners added but none removed',
    'evidence': 'No .off() or removeEventListener() calls found'
}]))
")
    else
      log "  ✅ Event listener cleanup looks ok ($LISTENER_COUNT adds, $LISTENER_REMOVE removes)"
    fi
    
    # Check for setInterval without clearInterval
    INTERVALS=$(grep -rn --include="*.ts" --include="*.js" \
      -E "setInterval\(" \
      "$PROJECT" 2>/dev/null --exclude-dir=node_modules | wc -l | tr -d ' ' || echo "0")
    CLEAR_INTERVALS=$(grep -rn --include="*.ts" --include="*.js" \
      -E "clearInterval\(" \
      "$PROJECT" 2>/dev/null --exclude-dir=node_modules | wc -l | tr -d ' ' || echo "0")
    
    if [ "$INTERVALS" -gt 0 ] && [ "$CLEAR_INTERVALS" -eq 0 ]; then
      WARNING_COUNT=$((WARNING_COUNT+1))
      log "  ⚠️ $INTERVALS setInterval calls with 0 clearInterval — possible timer leak"
    fi
    
    cd "$OLDPWD" 2>/dev/null || true
    ;;

  rust)
    log "  Running: cargo test + Miri check"
    cd "$PROJECT"
    TOOLS_AVAILABLE='["cargo-test"]'
    
    if command -v cargo >/dev/null 2>&1; then
      # Regular tests first
      TEST_OUT=$(cargo test 2>&1 | tail -5 || true)
      log "  Test output: $TEST_OUT"
      
      # Check if Miri is available
      if cargo miri --version >/dev/null 2>&1; then
        TOOLS_AVAILABLE='["cargo-test", "miri"]'
        log "  Running Miri (undefined behavior detector)..."
        MIRI_OUT=$(cargo miri test 2>&1 | tail -10 || true)
        
        if echo "$MIRI_OUT" | grep -q "Undefined Behavior\|error\[E"; then
          BLOCKER_COUNT=$((BLOCKER_COUNT+1))
          log "  ❌ Miri found undefined behavior"
          FINDINGS=$(python3 -c "
import json
print(json.dumps([{
    'severity': 'blocker',
    'category': 'undefined_behavior',
    'description': 'Miri detected undefined behavior',
    'evidence': '''${MIRI_OUT:0:300}'''
}]))
")
        else
          log "  ✅ Miri: no undefined behavior detected"
        fi
      else
        log "  Miri not installed (optional: rustup component add miri)"
      fi
    fi
    cd "$OLDPWD" 2>/dev/null || true
    ;;

  *)
    log "  No specific dynamic analysis for language: $LANG"
    NOTES="No dynamic analysis tooling for $LANG. See references/gates/dynamic-analysis.md for manual steps."
    ;;
esac

# ─── Phase 2: Static file descriptor leak scan ─────────────────────────────────
log ""
log "Phase 2: Static file handle leak scan..."

# Look for opened files/streams without close() in the same scope
cd "$PROJECT"

# Python: open() without close() or context manager
PY_OPEN_NO_CLOSE=$(grep -rn --include="*.py" \
  -E "^\s*\w+\s*=\s*open\s*\(" \
  . 2>/dev/null | grep -v '.git/' | grep -v 'test_' || true)
PY_WITH_OPEN=$(grep -rn --include="*.py" \
  -E "with open\s*\(" \
  . 2>/dev/null | grep -v '.git/' | wc -l | tr -d ' ' || echo "0")
PY_RAW_OPEN=$(echo "$PY_OPEN_NO_CLOSE" | grep -c '.' 2>/dev/null || true)
PY_RAW_OPEN="${PY_RAW_OPEN:-0}"

if [ "$PY_RAW_OPEN" -gt 0 ] && [ "$PY_RAW_OPEN" -gt "$PY_WITH_OPEN" ]; then
  WARNING_COUNT=$((WARNING_COUNT+1))
  log "  ⚠️ $PY_RAW_OPEN raw open() calls found (prefer 'with open()' context manager)"
else
  log "  ✅ File handle patterns look safe ($PY_RAW_OPEN raw opens, $PY_WITH_OPEN context managers)"
fi

# JS/TS: fs.open/createReadStream without .close() or .destroy()
JS_OPEN=$(grep -rn --include="*.ts" --include="*.js" \
  -E "fs\.(open|createReadStream|createWriteStream)\s*\(" \
  . 2>/dev/null --exclude-dir=node_modules --exclude-dir=dist | wc -l | tr -d ' ' || echo "0")
JS_CLOSE=$(grep -rn --include="*.ts" --include="*.js" \
  -E "\.(close|destroy)\s*\(\s*\)" \
  . 2>/dev/null --exclude-dir=node_modules --exclude-dir=dist | wc -l | tr -d ' ' || echo "0")

if [ "$JS_OPEN" -gt 0 ] && [ "$JS_CLOSE" -eq 0 ]; then
  WARNING_COUNT=$((WARNING_COUNT+1))
  log "  ⚠️ $JS_OPEN fs.open/stream calls with 0 .close()/.destroy() calls"
else
  log "  ✅ Stream/FD cleanup looks ok ($JS_OPEN opens, $JS_CLOSE closes)"
fi

cd "$OLDPWD" 2>/dev/null || true

# ─── Determine verdict ─────────────────────────────────────────────────────────
if [ "$BLOCKER_COUNT" -gt 0 ]; then
  VERDICT="FAIL"
elif [ "$WARNING_COUNT" -gt 0 ]; then
  VERDICT="WARN"
elif [ "$LANG" = "unknown" ]; then
  VERDICT="WARN"
else
  VERDICT="PASS"
fi

# ─── Output report ─────────────────────────────────────────────────────────────
log ""
log "Building report..."

python3 << PYEOF
import json

race_detected = "$RACE_DETECTED" == "true"
leak_detected = "$LEAK_DETECTED" == "true"

tools = $TOOLS_AVAILABLE if '$TOOLS_AVAILABLE' != '' else []
findings = $FINDINGS if '$FINDINGS' != '' else []

report = {
    "project": "$PROJECT",
    "scanner": "wreckit-dynamic-analysis",
    "language": "$LANG",
    "tools_used": tools,
    "findings": findings,
    "summary": {
        "blockers": $BLOCKER_COUNT,
        "warnings": $WARNING_COUNT,
        "race_detected": race_detected,
        "leak_detected": leak_detected
    },
    "verdict": "$VERDICT",
    "notes": "${NOTES:-}"
}

print(json.dumps(report, indent=2))
PYEOF

echo "" >&2
echo "Results:" >&2
echo "  Blockers: $BLOCKER_COUNT, Warnings: $WARNING_COUNT" >&2
echo "  Race detected: $RACE_DETECTED" >&2
echo "  Verdict: $VERDICT" >&2
```

### scripts/mutation-test-stryker.sh

```shell
#!/usr/bin/env bash
# wreckit — Stryker-based mutation testing for JS/TS projects
# Usage: ./mutation-test-stryker.sh [project-path]
# Output: JSON to stdout with kill rate and verdict
# Exit 0 = results produced (check JSON verdict), Exit 1 = cannot run

set -euo pipefail
PROJECT="${1:-.}"
cd "$PROJECT"

echo "=== Stryker Mutation Testing ===" >&2
echo "Project: $(pwd)" >&2

# ─── Prerequisites ────────────────────────────────────────────────────────────

if ! command -v npx >/dev/null 2>&1; then
  echo '{"error":"npx required but not found. Install Node.js and npm first.","tool":"stryker"}' >&2
  echo '{"error":"npx required but not found. Install Node.js and npm first.","tool":"stryker"}'
  exit 1
fi

if [ ! -f "package.json" ]; then
  echo '{"error":"No package.json found. Stryker requires a Node.js/JS/TS project.","tool":"stryker"}' >&2
  echo '{"error":"No package.json found. Stryker requires a Node.js/JS/TS project.","tool":"stryker"}'
  exit 1
fi

# ─── Check Stryker installed ──────────────────────────────────────────────────

STRYKER_INSTALLED=false
if [ -d "node_modules/@stryker-mutator/core" ]; then
  STRYKER_INSTALLED=true
elif npx --no-install stryker --version >/dev/null 2>&1; then
  STRYKER_INSTALLED=true
fi

if [ "$STRYKER_INSTALLED" = false ]; then
  echo "Stryker not installed in this project." >&2
  echo "To install Stryker, run one of:" >&2
  echo "  npm install --save-dev @stryker-mutator/core @stryker-mutator/jest-runner" >&2
  echo "  npm install --save-dev @stryker-mutator/core @stryker-mutator/vitest-runner" >&2
  echo "  npm install --save-dev @stryker-mutator/core @stryker-mutator/mocha-runner" >&2
  echo "" >&2
  echo "Then create stryker.config.json or stryker.config.mjs in your project root." >&2
  echo "Fallback: run scripts/mutation-test.sh for AI-based mutation testing." >&2
  cat <<EOF
{
  "error": "Stryker not installed",
  "tool": "stryker",
  "install_commands": [
    "npm install --save-dev @stryker-mutator/core @stryker-mutator/jest-runner",
    "npm install --save-dev @stryker-mutator/core @stryker-mutator/vitest-runner"
  ],
  "fallback": "Run scripts/mutation-test.sh for AI-based mutation testing",
  "verdict": "BLOCKED"
}
EOF
  exit 1
fi

# ─── Run Stryker ──────────────────────────────────────────────────────────────

echo "Running Stryker mutation testing..." >&2
STRYKER_EXIT=0
npx stryker run --reporters json 2>&1 | tee /tmp/wreckit-stryker-output-$$ >&2 || STRYKER_EXIT=$?

# ─── Find and parse mutation report ───────────────────────────────────────────

REPORT_PATH=""
for candidate in \
  "reports/mutation/mutation.json" \
  "reports/mutation.json" \
  ".stryker-tmp/reports/mutation.json"; do
  if [ -f "$candidate" ]; then
    REPORT_PATH="$candidate"
    break
  fi
done

if [ -z "$REPORT_PATH" ]; then
  echo "Stryker ran but mutation report not found." >&2
  echo "Expected at: reports/mutation/mutation.json" >&2
  echo "Fallback: run scripts/mutation-test.sh instead." >&2
  cat <<EOF
{
  "error": "Mutation report not found after stryker run",
  "tool": "stryker",
  "stryker_exit_code": $STRYKER_EXIT,
  "fallback": "Run scripts/mutation-test.sh for AI-based mutation testing",
  "verdict": "BLOCKED"
}
EOF
  rm -f "/tmp/wreckit-stryker-output-$$"
  exit 1
fi

echo "Parsing report: $REPORT_PATH" >&2

# ─── Extract metrics from JSON report ─────────────────────────────────────────
# Stryker JSON report format: { "files": {...}, "schemaVersion": "...", ... }
# Counts come from iterating mutant statuses

KILLED=0
SURVIVED=0
TIMEOUT_COUNT=0
TOTAL=0

# Parse using basic shell tools (no jq dependency)
if command -v python3 >/dev/null 2>&1; then
  METRICS=$(python3 - "$REPORT_PATH" <<'PYEOF'
import json, sys

with open(sys.argv[1]) as f:
    report = json.load(f)

killed = survived = timeout = total = 0

# Stryker report has "files" key with file entries containing "mutants"
files = report.get("files", {})
for fname, fdata in files.items():
    for mutant in fdata.get("mutants", []):
        status = mutant.get("status", "").lower()
        total += 1
        if status == "killed":
            killed += 1
        elif status == "survived":
            survived += 1
        elif status in ("timeout", "timedout"):
            timeout += 1
            killed += 1  # timeouts count as killed

print(f"{killed} {survived} {timeout} {total}")
PYEOF
  ) || METRICS="0 0 0 0"

  KILLED=$(echo "$METRICS" | awk '{print $1}')
  SURVIVED=$(echo "$METRICS" | awk '{print $2}')
  TIMEOUT_COUNT=$(echo "$METRICS" | awk '{print $3}')
  TOTAL=$(echo "$METRICS" | awk '{print $4}')

elif command -v node >/dev/null 2>&1; then
  METRICS=$(node -e "
const r = require('$(pwd)/$REPORT_PATH');
let killed=0,survived=0,timeout=0,total=0;
for(const f of Object.values(r.files||{})){
  for(const m of (f.mutants||[])){
    total++;
    const s=(m.status||'').toLowerCase();
    if(s==='killed') killed++;
    else if(s==='survived') survived++;
    else if(s==='timeout'||s==='timedout'){timeout++;killed++;}
  }
}
console.log(killed+' '+survived+' '+timeout+' '+total);
" 2>/dev/null) || METRICS="0 0 0 0"

  KILLED=$(echo "$METRICS" | awk '{print $1}')
  SURVIVED=$(echo "$METRICS" | awk '{print $2}')
  TIMEOUT_COUNT=$(echo "$METRICS" | awk '{print $3}')
  TOTAL=$(echo "$METRICS" | awk '{print $4}')
else
  # Fallback: count occurrences of status strings in raw JSON
  KILLED=$(grep -o '"status":"Killed"' "$REPORT_PATH" 2>/dev/null | wc -l | tr -d ' ' || echo 0)
  SURVIVED=$(grep -o '"status":"Survived"' "$REPORT_PATH" 2>/dev/null | wc -l | tr -d ' ' || echo 0)
  TIMEOUT_COUNT=$(grep -o '"status":"Timeout"' "$REPORT_PATH" 2>/dev/null | wc -l | tr -d ' ' || echo 0)
  KILLED=$((KILLED + TIMEOUT_COUNT))
  TOTAL=$((KILLED + SURVIVED))
fi

# ─── Compute kill rate ────────────────────────────────────────────────────────

KILL_RATE="0.0"
if [ "$TOTAL" -gt 0 ] && command -v bc >/dev/null 2>&1; then
  KILL_RATE=$(echo "scale=1; $KILLED * 100 / $TOTAL" | bc 2>/dev/null || echo "0.0")
elif [ "$TOTAL" -gt 0 ] && command -v python3 >/dev/null 2>&1; then
  KILL_RATE=$(python3 -c "print(round($KILLED*100/$TOTAL,1))" 2>/dev/null || echo "0.0")
fi

# ─── Determine verdict ────────────────────────────────────────────────────────

VERDICT="BLOCKED"
KILL_INT=$(echo "$KILL_RATE" | cut -d. -f1)

if [ "$KILL_INT" -ge 95 ] 2>/dev/null; then
  VERDICT="SHIP"
elif [ "$KILL_INT" -ge 90 ] 2>/dev/null; then
  VERDICT="CAUTION"
else
  VERDICT="BLOCKED"
fi

# ─── Output ───────────────────────────────────────────────────────────────────

echo "" >&2
echo "Total mutations: $TOTAL" >&2
echo "Killed: $KILLED  |  Survived: $SURVIVED  |  Timeout: $TIMEOUT_COUNT" >&2
echo "Kill rate: ${KILL_RATE}%" >&2
echo "Verdict: $VERDICT" >&2

if [ "$VERDICT" = "BLOCKED" ]; then
  echo "" >&2
  echo "Kill rate below 90%. Tests are not catching enough mutations." >&2
  echo "Consider: adding edge-case tests, boundary value tests, error-path tests." >&2
fi

cat <<EOF
{
  "tool": "stryker",
  "kill_rate": $KILL_RATE,
  "killed": $KILLED,
  "survived": $SURVIVED,
  "timeout": $TIMEOUT_COUNT,
  "total": $TOTAL,
  "report_path": "$REPORT_PATH",
  "verdict": "$VERDICT"
}
EOF

rm -f "/tmp/wreckit-stryker-output-$$"
```

### scripts/mutation-test.sh

```shell
#!/usr/bin/env bash
# wreckit — automated mutation testing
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
  elif [ -f "tests/run_tests.sh" ]; then TEST_CMD="bash tests/run_tests.sh"
  elif [ -f "test/run_tests.sh" ]; then TEST_CMD="bash test/run_tests.sh"
  elif [ -f "run_tests.sh" ]; then TEST_CMD="bash run_tests.sh"
  elif find . -name "run_tests.sh" -not -path '*/.git/*' -maxdepth 3 2>/dev/null | head -1 | grep -q .; then
    TEST_CMD="bash $(find . -name 'run_tests.sh' -not -path '*/.git/*' -maxdepth 3 2>/dev/null | head -1)"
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

# ─── Real mutation frameworks ──────────────────────────────────────────────

# JS/TS → Stryker
if ([ -f "tsconfig.json" ] || [ -f "package.json" ]) && ! [ -f "Cargo.toml" ]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  if npx stryker --version >/dev/null 2>&1 && [ -f "$SCRIPT_DIR/mutation-test-stryker.sh" ]; then
    echo "Using Stryker for mutation testing..." >&2
    OUTPUT=$("$SCRIPT_DIR/mutation-test-stryker.sh" "$PROJECT" 2>/dev/null || true)
    LAST_JSON=$(echo "$OUTPUT" | grep '^{' | tail -1)
    if [ -n "$LAST_JSON" ]; then
      echo "$LAST_JSON" | python3 -c "
import json,sys
d=json.load(sys.stdin)
d['tool']='stryker'
print(json.dumps(d))
" 2>/dev/null || echo "$LAST_JSON"
      exit 0
    fi
    echo "Stryker produced no JSON — falling back to AI mutations" >&2
  fi
fi

# Python → mutmut
if [ -f "pyproject.toml" ] || [ -f "requirements.txt" ] || [ -f "setup.py" ]; then
  if command -v mutmut >/dev/null 2>&1; then
    echo "Using mutmut for Python mutation testing..." >&2
    mutmut run >/dev/null 2>&1 || true
    RESULTS=$(mutmut results 2>/dev/null || true)
    # mutmut outputs "Killed: N" or "Killed N out of M" — use case-insensitive grep
    KILLED=$(echo "$RESULTS" | grep -iE "^[[:space:]]*killed" | grep -oE '[0-9]+' | head -1 || echo 0)
    SURVIVED=$(echo "$RESULTS" | grep -iE "^[[:space:]]*(survived|missed)" | grep -oE '[0-9]+' | head -1 || echo 0)
    # Fallback: count individual mutation status lines
    if [ -z "$KILLED" ] || [ "$KILLED" = "0" ]; then
      KILLED=$(echo "$RESULTS" | grep -icE "\bkilled\b" || echo 0)
      SURVIVED=$(echo "$RESULTS" | grep -icE "\b(survived|missed)\b" || echo 0)
    fi
    KILLED=${KILLED:-0}
    SURVIVED=${SURVIVED:-0}
    TOTAL=$((KILLED + SURVIVED))
    if [ "$TOTAL" -gt 0 ]; then
      KILL_RATE=$(echo "scale=1; $KILLED * 100 / $TOTAL" | bc 2>/dev/null || echo "0")
      echo "{\"total\":$TOTAL,\"killed\":$KILLED,\"survived\":$SURVIVED,\"killRate\":$KILL_RATE,\"language\":\"py\",\"tool\":\"mutmut\"}"
      exit 0
    fi
    echo "mutmut returned no results — falling back to AI mutations" >&2
  else
    echo "mutmut not installed. Install with: pip install mutmut" >&2
    echo "Falling back to AI mutations..." >&2
  fi
fi

# Rust → cargo-mutants
if [ -f "Cargo.toml" ]; then
  if command -v cargo-mutants >/dev/null 2>&1; then
    echo "Using cargo-mutants for Rust mutation testing..." >&2
    MUTANTS_OUT=$(cargo mutants --json 2>/dev/null || true)
    if [ -n "$MUTANTS_OUT" ] && echo "$MUTANTS_OUT" | python3 -c "import json,sys; json.load(sys.stdin)" >/dev/null 2>&1; then
      echo "$MUTANTS_OUT" | python3 -c "
import json,sys
data=json.load(sys.stdin)
killed=sum(1 for m in data if m.get('outcome')=='Caught')
survived=sum(1 for m in data if m.get('outcome')=='Missed')
total=killed+survived
rate=round(killed*100/total,1) if total>0 else 0
print(json.dumps({'total':total,'killed':killed,'survived':survived,'killRate':rate,'language':'rs','tool':'cargo-mutants'}))
"
      exit 0
    fi
    echo "cargo-mutants returned no usable JSON — falling back to AI mutations" >&2
  else
    echo "cargo-mutants not installed. Install with: cargo install cargo-mutants" >&2
    echo "Falling back to AI mutations..." >&2
  fi
fi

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

{"total":$TOTAL,"killed":$KILLED,"survived":$SURVIVED,"killRate":$KILL_RATE,"language":"$LANG","tool":"ai-mutations"}
EOF

rm -f "$RESULTS_FILE"
```

### scripts/perf-benchmark.sh

```shell
#!/usr/bin/env bash
# wreckit — Performance Benchmark Runner
# Usage: ./perf-benchmark.sh [project-path]
# Detects and runs benchmarks, compares vs baseline, flags regressions.
# Outputs structured JSON report.

set -euo pipefail

PROJECT="${1:-.}"
PROJECT="$(cd "$PROJECT" && pwd)"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WRECKIT_DIR="$PROJECT/.wreckit"
BASELINE_FILE="$WRECKIT_DIR/perf-baseline.json"

log() { echo "  [perf-benchmark] $*" >&2; }

echo "================================================" >&2
echo "  wreckit Performance Benchmark Runner" >&2
echo "  Project: $PROJECT" >&2
echo "================================================" >&2

# ─── Detect stack ─────────────────────────────────────────────────────────────
STACK_JSON=$("$SCRIPT_DIR/detect-stack.sh" "$PROJECT" 2>/dev/null || echo "{}")
LANG=$(echo "$STACK_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin).get('language','unknown'))" 2>/dev/null || echo "unknown")

log "Language: $LANG"

# ─── State ─────────────────────────────────────────────────────────────────────
FRAMEWORK="none"
BENCHMARKS="[]"
REGRESSIONS="[]"
BASELINE_CREATED=false
VERDICT="WARN"
REGRESSION_COUNT=0
BENCH_COUNT=0

mkdir -p "$WRECKIT_DIR"

# ─── Phase 1: Detect benchmark framework ──────────────────────────────────────
log ""
log "Phase 1: Detecting benchmark framework..."

case "$LANG" in
  typescript|javascript)
    # Vitest bench
    if grep -rn --include="*.ts" --include="*.js" --include="*.bench.ts" \
      -E "^\s*bench\s*\(" "$PROJECT" 2>/dev/null \
      --exclude-dir=node_modules --exclude-dir=dist | grep -q .; then
      FRAMEWORK="vitest-bench"
      log "  Found: vitest bench() calls"
    # Jest bench
    elif grep -rn --include="*.ts" --include="*.js" \
      -E "describe\.bench|it\.bench" "$PROJECT" 2>/dev/null \
      --exclude-dir=node_modules | grep -q .; then
      FRAMEWORK="jest-bench"
      log "  Found: jest bench"
    fi
    ;;
  python)
    # pytest-benchmark
    if grep -rn --include="*.py" \
      -E "def test_.*\(.*benchmark\|benchmark\.pedantic\|benchmark\.calibrate" \
      "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="pytest-benchmark"
      log "  Found: pytest-benchmark"
    # timeit-based
    elif grep -rn --include="*.py" \
      -E "import timeit|from timeit" "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="timeit"
      log "  Found: timeit usage"
    fi
    ;;
  rust)
    if grep -rn --include="*.rs" -E "#\[bench\]|test::Bencher" "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="cargo-bench"
      log "  Found: cargo bench (#[bench])"
    fi
    ;;
  go)
    if grep -rn --include="*.go" -E "func Benchmark" "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="go-bench"
      log "  Found: go test -bench"
    fi
    ;;
  *)
    log "  Unknown language: $LANG"
    ;;
esac

# Check for k6 load test
if [ -f "$PROJECT/k6.js" ] || [ -f "$PROJECT/load-test.js" ] || \
   find "$PROJECT" -name "*.k6.js" 2>/dev/null | head -1 | grep -q .; then
  FRAMEWORK="k6"
  log "  Found: k6 load test scripts"
fi

if [ "$FRAMEWORK" = "none" ]; then
  log "  No benchmark framework detected"
fi

# ─── Phase 2: Run benchmarks ──────────────────────────────────────────────────
log ""
log "Phase 2: Running benchmarks..."

cd "$PROJECT"

BENCH_OUTPUT=""
BENCH_EXIT=0

case "$FRAMEWORK" in
  vitest-bench)
    if command -v npx >/dev/null 2>&1; then
      log "  Running: npx vitest bench --reporter=json"
      BENCH_OUTPUT=$(npx vitest bench --reporter=json 2>&1 || true)
      BENCH_COUNT=$(echo "$BENCH_OUTPUT" | python3 -c "
import json,sys
try:
    d = json.load(sys.stdin)
    print(sum(len(s.get('benchmarks',[])) for s in d.get('testSuites',[])))
except:
    print(0)
" 2>/dev/null || echo "0")
      log "  Ran $BENCH_COUNT benchmarks"
    else
      log "  npx not available"
    fi
    ;;
    
  pytest-benchmark)
    if command -v pytest >/dev/null 2>&1 || command -v python3 >/dev/null 2>&1; then
      log "  Running: pytest --benchmark-only --benchmark-json=/tmp/wreckit-bench.json"
      pytest --benchmark-only --benchmark-json=/tmp/wreckit-bench.json 2>&1 || true
      
      if [ -f /tmp/wreckit-bench.json ]; then
        BENCH_OUTPUT=$(cat /tmp/wreckit-bench.json)
        BENCHMARKS=$(python3 -c "
import json,sys
d=json.load(open('/tmp/wreckit-bench.json'))
results = []
for b in d.get('benchmarks', []):
    results.append({
        'name': b['name'],
        'mean_ms': round(b['stats']['mean'] * 1000, 4),
        'min_ms': round(b['stats']['min'] * 1000, 4),
        'max_ms': round(b['stats']['max'] * 1000, 4),
        'rounds': b['stats']['rounds']
    })
print(json.dumps(results))
" 2>/dev/null || echo "[]")
        BENCH_COUNT=$(echo "$BENCHMARKS" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")
        log "  Ran $BENCH_COUNT benchmarks"
        rm -f /tmp/wreckit-bench.json
      fi
    fi
    ;;
    
  cargo-bench)
    if command -v cargo >/dev/null 2>&1; then
      log "  Running: cargo bench"
      BENCH_OUTPUT=$(cargo bench 2>&1 || true)
      
      # Parse cargo bench output: "test bench_name ... bench: NNN ns/iter (+/- N)"
      BENCHMARKS=$(echo "$BENCH_OUTPUT" | python3 -c "
import sys, re, json
output = sys.stdin.read()
pattern = r'test (\S+)\s+\.\.\. bench:\s+([\d,]+) ns/iter'
results = []
for m in re.finditer(pattern, output):
    ns = int(m.group(2).replace(',',''))
    results.append({
        'name': m.group(1),
        'mean_ms': round(ns / 1000000, 4),
        'unit': 'ns/iter'
    })
print(json.dumps(results))
" 2>/dev/null || echo "[]")
      BENCH_COUNT=$(echo "$BENCHMARKS" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))" || echo "0")
      log "  Ran $BENCH_COUNT benchmarks"
    fi
    ;;
    
  go-bench)
    if command -v go >/dev/null 2>&1; then
      log "  Running: go test -bench=. -benchmem -count=3"
      BENCH_OUTPUT=$(go test -bench=. -benchmem -count=3 ./... 2>&1 || true)
      
      # Parse go bench output: "BenchmarkName-N   NNN   NNN ns/op   NNN B/op   N allocs/op"
      BENCHMARKS=$(echo "$BENCH_OUTPUT" | python3 -c "
import sys, re, json
output = sys.stdin.read()
# Go bench: BenchmarkFoo-8   100   12345 ns/op   1234 B/op   12 allocs/op
pattern = r'(Benchmark\S+)\s+\d+\s+([\d]+)\s+ns/op(?:\s+([\d]+)\s+B/op)?'
results = {}
for m in re.finditer(pattern, output):
    name = m.group(1)
    ns = int(m.group(2))
    bop = int(m.group(3)) if m.group(3) else 0
    if name not in results:
        results[name] = []
    results[name].append(ns)

output_list = []
for name, times in results.items():
    mean_ns = sum(times) / len(times)
    output_list.append({
        'name': name,
        'mean_ms': round(mean_ns / 1000000, 4),
        'runs': len(times)
    })
print(json.dumps(output_list))
" 2>/dev/null || echo "[]")
      BENCH_COUNT=$(echo "$BENCHMARKS" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))" || echo "0")
      log "  Ran $BENCH_COUNT benchmarks"
    fi
    ;;
    
  none)
    log "  No benchmark framework — running basic timing test"
    
    # Time the test suite itself as a proxy
    if [ -n "$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('commands',{}).get('test',''))" 2>/dev/null)" ]; then
      TEST_CMD=$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('commands',{}).get('test',''))" 2>/dev/null)
      
      log "  Timing test suite: $TEST_CMD"
      START=$(python3 -c "import time; print(time.time())")
      bash -c "$TEST_CMD" > /dev/null 2>&1 || true
      END=$(python3 -c "import time; print(time.time())")
      DURATION=$(python3 -c "print(round($END - $START, 2))")
      
      log "  Test suite duration: ${DURATION}s"
      BENCHMARKS=$(python3 -c "
import json
print(json.dumps([{
    'name': 'full_test_suite',
    'mean_ms': float('$DURATION') * 1000,
    'note': 'Total test suite duration (no granular benchmarks available)'
}]))
")
      BENCH_COUNT=1
    fi
    ;;
esac

cd "$OLDPWD" 2>/dev/null || true

# ─── Phase 3: Compare vs baseline ─────────────────────────────────────────────
log ""
log "Phase 3: Comparing vs baseline..."

if [ -f "$BASELINE_FILE" ] && [ "$BENCH_COUNT" -gt 0 ]; then
  log "  Baseline found: $BASELINE_FILE"
  
  COMPARISON=$(python3 << PYEOF
import json

current = json.loads('$BENCHMARKS') if '$BENCHMARKS' != '[]' else []
with open('$BASELINE_FILE') as f:
    baseline_data = json.load(f)
baseline_list = baseline_data.get('benchmarks', [])
baseline_map = {b['name']: b['mean_ms'] for b in baseline_list}

regressions = []
updated = []

for bench in current:
    name = bench['name']
    current_ms = bench['mean_ms']
    
    if name in baseline_map:
        baseline_ms = baseline_map[name]
        if baseline_ms > 0:
            delta_pct = ((current_ms - baseline_ms) / baseline_ms) * 100
        else:
            delta_pct = 0
        
        regression = delta_pct > 20
        severe = delta_pct > 50
        
        bench_with_comparison = {
            **bench,
            'baseline_ms': baseline_ms,
            'delta_pct': round(delta_pct, 1),
            'regression': regression,
            'severe_regression': severe
        }
        updated.append(bench_with_comparison)
        
        if regression:
            regressions.append({
                'name': name,
                'delta_pct': round(delta_pct, 1),
                'current_ms': current_ms,
                'baseline_ms': baseline_ms,
                'severe': severe
            })
    else:
        bench['baseline_ms'] = None
        bench['delta_pct'] = None
        bench['regression'] = False
        updated.append(bench)

print(json.dumps({'benchmarks': updated, 'regressions': regressions}))
PYEOF
)
  
  BENCHMARKS=$(echo "$COMPARISON" | python3 -c "import json,sys; print(json.dumps(json.load(sys.stdin)['benchmarks']))" || echo "$BENCHMARKS")
  REGRESSIONS=$(echo "$COMPARISON" | python3 -c "import json,sys; print(json.dumps(json.load(sys.stdin)['regressions']))" || echo "[]")
  REGRESSION_COUNT=$(echo "$REGRESSIONS" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))" || echo "0")
  
  if [ "$REGRESSION_COUNT" -gt 0 ]; then
    SEVERE=$(echo "$REGRESSIONS" | python3 -c "import json,sys; d=json.load(sys.stdin); print(any(r['severe'] for r in d))" || echo "False")
    if [ "$SEVERE" = "True" ]; then
      VERDICT="FAIL"
    else
      VERDICT="WARN"
    fi
    log "  ⚠️ $REGRESSION_COUNT regressions detected"
  else
    VERDICT="PASS"
    log "  ✅ No regressions vs baseline"
  fi
else
  log "  No baseline found — creating new baseline"
  BASELINE_CREATED=true
  
  if [ "$BENCH_COUNT" -gt 0 ]; then
    python3 << PYEOF
import json
data = {
    "benchmarks": json.loads('$BENCHMARKS') if '$BENCHMARKS' != '[]' else []
}
with open('$BASELINE_FILE', 'w') as f:
    json.dump(data, f, indent=2)
print(f"Baseline written: $BASELINE_FILE")
PYEOF
    VERDICT="PASS"
    log "  Baseline saved to $BASELINE_FILE"
  else
    VERDICT="WARN"
    log "  No benchmarks to save as baseline"
  fi
fi

# ─── Output report ─────────────────────────────────────────────────────────────
log ""
log "Building report..."

python3 << PYEOF
import json

baseline_created = "$BASELINE_CREATED" == "true"
benchmarks = json.loads('$BENCHMARKS') if '$BENCHMARKS' not in ('', '[]') else []
regressions = json.loads('$REGRESSIONS') if '$REGRESSIONS' not in ('', '[]') else []

report = {
    "project": "$PROJECT",
    "scanner": "wreckit-perf-benchmark",
    "language": "$LANG",
    "framework": "$FRAMEWORK",
    "benchmarks_run": $BENCH_COUNT,
    "benchmarks": benchmarks,
    "regressions": regressions,
    "regression_count": $REGRESSION_COUNT,
    "baseline_created": baseline_created,
    "baseline_path": "$BASELINE_FILE" if $BENCH_COUNT > 0 else None,
    "verdict": "$VERDICT"
}

print(json.dumps(report, indent=2))
PYEOF

echo "" >&2
echo "Results:" >&2
echo "  Framework: $FRAMEWORK" >&2
echo "  Benchmarks: $BENCH_COUNT" >&2
echo "  Regressions: $REGRESSION_COUNT" >&2
echo "  Verdict: $VERDICT" >&2
```

### scripts/property-test.sh

```shell
#!/usr/bin/env bash
# wreckit — Property-Based Testing Scanner
# Usage: ./property-test.sh [project-path]
# Detects and runs property-based tests, generates stubs if none found.
# Outputs structured JSON report.

set -euo pipefail

PROJECT="${1:-.}"
PROJECT="$(cd "$PROJECT" && pwd)"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

log() { echo "  [property-test] $*" >&2; }

echo "================================================" >&2
echo "  wreckit Property-Based Test Scanner" >&2
echo "  Project: $PROJECT" >&2
echo "================================================" >&2

# ─── Detect stack ─────────────────────────────────────────────────────────────
STACK_JSON=$("$SCRIPT_DIR/detect-stack.sh" "$PROJECT" 2>/dev/null || echo "{}")
LANG=$(echo "$STACK_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin).get('language','unknown'))" 2>/dev/null || echo "unknown")
TEST_CMD=$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('commands',{}).get('test',''))" 2>/dev/null || echo "")

log "Language: $LANG"

# ─── State ────────────────────────────────────────────────────────────────────
FRAMEWORK="none"
PROP_TESTS_FOUND=0
PROP_TESTS_RUN=0
FAILURES="[]"
CRASH_INPUTS="[]"
STUBS_PATH=""
VERDICT="WARN"
NOTES=""

# ─── Phase 1: Detect property-based testing framework ─────────────────────────
log ""
log "Phase 1: Detecting property-based testing framework..."

case "$LANG" in
  python)
    # Check for hypothesis
    if grep -rn --include="*.py" \
      -E "from hypothesis|import hypothesis|@given|@settings" \
      "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="hypothesis"
      log "  Found: hypothesis (@given decorators)"
    elif python3 -c "import hypothesis" 2>/dev/null; then
      FRAMEWORK="hypothesis_available"
      log "  Hypothesis installed but no @given tests found"
    else
      log "  No property testing framework found (hypothesis not installed)"
    fi
    ;;
  typescript|javascript)
    # Check for fast-check
    if grep -rn --include="*.ts" --include="*.js" --include="*.tsx" --include="*.jsx" \
      -E "from 'fast-check'|require\('fast-check'\)|fc\.property|fc\.assert" \
      "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="fast-check"
      log "  Found: fast-check (fc.property)"
    elif [ -f "$PROJECT/node_modules/fast-check/package.json" ]; then
      FRAMEWORK="fast-check_available"
      log "  fast-check installed but no fc.property tests found"
    else
      log "  No property testing framework found (fast-check not installed)"
    fi
    ;;
  rust)
    # Check for proptest or quickcheck
    if grep -rn --include="*.rs" \
      -E "proptest!|#\[proptest\]|quickcheck!|#\[quickcheck\]" \
      "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="proptest"
      log "  Found: proptest/quickcheck macros"
    elif grep -r "proptest\|quickcheck" "$PROJECT/Cargo.toml" 2>/dev/null | grep -q .; then
      FRAMEWORK="proptest_available"
      log "  proptest/quickcheck in Cargo.toml but no macros found"
    else
      log "  No property testing framework detected"
    fi
    ;;
  go)
    # Check for native go fuzz (1.18+) or gopter
    if grep -rn --include="*.go" -E "func Fuzz" "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="go-fuzz-native"
      log "  Found: native Go fuzz functions"
    elif grep -rn --include="*.go" -E "gopter|gocheck" "$PROJECT" 2>/dev/null | grep -q .; then
      FRAMEWORK="gopter"
      log "  Found: gopter/gocheck"
    else
      log "  No property testing framework detected"
    fi
    ;;
  *)
    log "  Language not supported for automated property test detection: $LANG"
    ;;
esac

# ─── Phase 2: Count existing property tests ───────────────────────────────────
log ""
log "Phase 2: Counting property tests..."

case "$FRAMEWORK" in
  hypothesis)
    PROP_TESTS_FOUND=$(grep -rn --include="*.py" -E "@given" "$PROJECT" 2>/dev/null | wc -l | tr -d ' ')
    log "  Found $PROP_TESTS_FOUND @given test cases"
    ;;
  fast-check)
    PROP_TESTS_FOUND=$(grep -rn --include="*.ts" --include="*.js" -E "fc\.property|fc\.assert" "$PROJECT" 2>/dev/null | wc -l | tr -d ' ')
    log "  Found $PROP_TESTS_FOUND fc.property() calls"
    ;;
  proptest)
    PROP_TESTS_FOUND=$(grep -rn --include="*.rs" -E "proptest!\s*\{|#\[proptest\]" "$PROJECT" 2>/dev/null | wc -l | tr -d ' ')
    log "  Found $PROP_TESTS_FOUND proptest cases"
    ;;
  go-fuzz-native)
    PROP_TESTS_FOUND=$(grep -rn --include="*.go" -E "func Fuzz" "$PROJECT" 2>/dev/null | wc -l | tr -d ' ')
    log "  Found $PROP_TESTS_FOUND fuzz functions"
    ;;
  *)
    PROP_TESTS_FOUND=0
    log "  0 property tests found"
    ;;
esac

# ─── Phase 3: Run property tests if found ────────────────────────────────────
log ""
log "Phase 3: Running property tests..."

if [ "$PROP_TESTS_FOUND" -gt 0 ]; then
  cd "$PROJECT"
  PROP_TEST_OUTPUT=""
  PROP_EXIT=0
  
  case "$FRAMEWORK" in
    hypothesis)
      log "  Running: $TEST_CMD (hypothesis tests)"
      PROP_TEST_OUTPUT=$(bash -c "$TEST_CMD 2>&1" || true)
      ;;
    fast-check)
      log "  Running: $TEST_CMD (fast-check tests)"
      PROP_TEST_OUTPUT=$(bash -c "$TEST_CMD 2>&1" || true)
      ;;
    proptest)
      log "  Running: cargo test (proptest)"
      PROP_TEST_OUTPUT=$(cargo test 2>&1 || true)
      ;;
    go-fuzz-native)
      log "  Running: go test (fuzz functions — short mode, 10s)"
      PROP_TEST_OUTPUT=$(go test -fuzz=. -fuzztime=10s ./... 2>&1 || true)
      ;;
  esac
  
  # Parse failures
  FAIL_LINES=$(echo "$PROP_TEST_OUTPUT" | grep -E "(FAILED|Falsifying|counterexample|panic|Error)" | head -5 || true)
  
  if [ -n "$FAIL_LINES" ]; then
    VERDICT="FAIL"
    FAILURES=$(echo "$FAIL_LINES" | python3 -c "
import sys, json
lines = [l.strip() for l in sys.stdin if l.strip()][:5]
print(json.dumps(lines))
" 2>/dev/null || echo '["Property test failed"]')
    log "  FAILURES detected: $FAIL_LINES"
  else
    VERDICT="PASS"
    PROP_TESTS_RUN=$PROP_TESTS_FOUND
    log "  All $PROP_TESTS_FOUND property tests passed"
  fi
  
  cd "$OLDPWD" 2>/dev/null || true
else
  log "  No property tests to run"
fi

# ─── Phase 4: Generate stubs if no property tests ────────────────────────────
log ""
log "Phase 4: Generating property test stubs..."

if [ "$PROP_TESTS_FOUND" -eq 0 ] && [ "$FRAMEWORK" != "none" ]; then
  STUBS_DIR="$PROJECT/.wreckit/property-stubs"
  mkdir -p "$STUBS_DIR"
  
  case "$LANG" in
    python)
      # Find public functions
      PUBLIC_FUNCS=$(grep -rn --include="*.py" \
        -E "^def [a-z][a-zA-Z0-9_]+\s*\(" \
        "$PROJECT" 2>/dev/null | grep -v "test_\|_test\|__" | head -5 || true)
      
      STUB_FILE="$STUBS_DIR/property_stubs.py"
      cat > "$STUB_FILE" << 'PYEOF'
"""
wreckit-generated property test stubs.
Move these into your actual test suite and expand them.
"""
from hypothesis import given, settings
import hypothesis.strategies as st

# TODO: Import the functions you want to test
# from mymodule import my_function


@given(st.lists(st.integers()))
def test_sort_is_ordered(lst):
    """Sort output should always be ordered."""
    # result = sorted(lst)  # Replace with your sort function
    # assert all(result[i] <= result[i+1] for i in range(len(result)-1))
    pass


@given(st.text())
def test_encode_decode_roundtrip(s):
    """Encode then decode should return original."""
    # encoded = encode(s)
    # assert decode(encoded) == s
    pass


@given(st.lists(st.integers()), st.lists(st.integers()))
def test_merge_length(a, b):
    """Merged result length should equal sum of inputs."""
    # result = merge(a, b)
    # assert len(result) == len(a) + len(b)
    pass
PYEOF
      log "  Generated: $STUB_FILE"
      STUBS_PATH="$STUBS_DIR"
      VERDICT="WARN"
      NOTES="No property tests found. Stubs generated at $STUBS_DIR — move to test suite."
      ;;
      
    typescript|javascript)
      STUB_FILE="$STUBS_DIR/property.spec.ts"
      cat > "$STUB_FILE" << 'TSEOF'
/**
 * wreckit-generated property test stubs.
 * Move these into your actual test suite and expand them.
 * Requires: npm install fast-check
 */
import * as fc from 'fast-check';

// TODO: Import your functions
// import { myFunction } from '../src/myModule';

describe('Property tests', () => {
  it('sort output is always ordered', () => {
    fc.assert(
      fc.property(fc.array(fc.integer()), (arr) => {
        // const result = arr.slice().sort((a, b) => a - b);
        // for (let i = 0; i < result.length - 1; i++) {
        //   if (result[i] > result[i + 1]) return false;
        // }
        return true;  // Replace with your assertion
      })
    );
  });

  it('encode/decode roundtrip', () => {
    fc.assert(
      fc.property(fc.string(), (s) => {
        // const encoded = encode(s);
        // return decode(encoded) === s;
        return true;  // Replace with your assertion
      })
    );
  });

  it('filter output is a subset of input', () => {
    fc.assert(
      fc.property(fc.array(fc.integer()), fc.func(fc.boolean()), (arr, predicate) => {
        // const result = arr.filter(predicate);
        // return result.every(item => arr.includes(item));
        return true;  // Replace with your assertion
      })
    );
  });
});
TSEOF
      log "  Generated: $STUB_FILE"
      STUBS_PATH="$STUBS_DIR"
      VERDICT="WARN"
      NOTES="No property tests found. Stubs generated at $STUBS_DIR"
      ;;
      
    rust)
      STUB_FILE="$STUBS_DIR/property_tests.rs"
      cat > "$STUB_FILE" << 'RSEOF'
// wreckit-generated property test stubs.
// Add to your test module and expand.
// Requires: cargo add proptest

#[cfg(test)]
mod property_tests {
    use proptest::prelude::*;
    // use crate::my_module::my_function;

    proptest! {
        #[test]
        fn sort_is_ordered(mut v: Vec<i32>) {
            // let sorted = my_sort(v.clone());
            // prop_assert!(sorted.windows(2).all(|w| w[0] <= w[1]));
        }

        #[test]
        fn encode_decode_roundtrip(s: String) {
            // let encoded = encode(&s);
            // prop_assert_eq!(decode(&encoded), s);
        }
    }
}
RSEOF
      log "  Generated: $STUB_FILE"
      STUBS_PATH="$STUBS_DIR"
      VERDICT="WARN"
      NOTES="No property tests found. Stubs generated at $STUBS_DIR"
      ;;
  esac
elif [ "$FRAMEWORK" = "none" ]; then
  log "  No framework available — skipping stub generation"
  VERDICT="WARN"
  NOTES="No property testing framework installed. Consider: hypothesis (Python), fast-check (JS/TS), proptest (Rust), go test -fuzz (Go)"
fi

# ─── Output report ────────────────────────────────────────────────────────────
log ""
log "Building report..."

python3 << PYEOF
import json

report = {
    "project": "$PROJECT",
    "scanner": "wreckit-property-test",
    "language": "$LANG",
    "framework_detected": "$FRAMEWORK",
    "property_tests_found": $PROP_TESTS_FOUND,
    "property_tests_run": $PROP_TESTS_RUN,
    "failures": $FAILURES,
    "crash_inputs": $CRASH_INPUTS,
    "stubs_generated": "${STUBS_PATH:-null}" if "${STUBS_PATH:-}" else None,
    "verdict": "$VERDICT",
    "notes": "${NOTES:-}"
}

print(json.dumps(report, indent=2))
PYEOF

echo "" >&2
echo "Results:" >&2
echo "  Framework: $FRAMEWORK" >&2
echo "  Property tests found: $PROP_TESTS_FOUND" >&2
echo "  Tests run: $PROP_TESTS_RUN" >&2
echo "  Verdict: $VERDICT" >&2
```

### scripts/red-team.sh

```shell
#!/usr/bin/env bash
# wreckit — Adversarial Red-Team Scanner
# Usage: ./red-team.sh [project-path]
# Scans for security vulnerabilities, injection vectors, auth bypasses, and more.
# Outputs structured JSON report.

set -euo pipefail

PROJECT="${1:-.}"
PROJECT="$(cd "$PROJECT" && pwd)"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FINDINGS_FILE=$(mktemp /tmp/wreckit-redteam-XXXXXX.json)
FINDING_COUNT=0
BLOCKER_COUNT=0
WARNING_COUNT=0
INFO_COUNT=0

# ─── Helpers ────────────────────────────────────────────────────────────────
add_finding() {
  local id="$1" category="$2" pattern="$3" severity="$4" file="$5" line="$6" evidence="$7" recommendation="$8"
  FINDING_COUNT=$((FINDING_COUNT + 1))
  case "$severity" in
    blocker) BLOCKER_COUNT=$((BLOCKER_COUNT + 1)) ;;
    warning) WARNING_COUNT=$((WARNING_COUNT + 1)) ;;
    info)    INFO_COUNT=$((INFO_COUNT + 1)) ;;
  esac
  # Append to findings array (using a temp file with newline-delimited JSON)
  python3 -c "
import json, sys
finding = {
    'id': sys.argv[1],
    'category': sys.argv[2],
    'pattern': sys.argv[3],
    'severity': sys.argv[4],
    'file': sys.argv[5],
    'line': int(sys.argv[6]) if sys.argv[6].isdigit() else 0,
    'evidence': sys.argv[7][:200],
    'recommendation': sys.argv[8]
}
print(json.dumps(finding))
" "$id" "$category" "$pattern" "$severity" "$file" "$line" "$evidence" "$recommendation" >> "$FINDINGS_FILE"
}

scan_pattern() {
  local id="$1" category="$2" pattern_desc="$3" severity="$4" recommendation="$5" grep_pattern="$6"
  
  # Search source files (exclude .git, node_modules, __pycache__, .wreckit, vendor)
  while IFS=: read -r file line_num match; do
    [ -z "$file" ] && continue
    [ -z "$match" ] && continue
    add_finding "$id" "$category" "$pattern_desc" "$severity" "$file" "$line_num" "$match" "$recommendation"
  done < <(grep -rn --include="*.js" --include="*.ts" --include="*.py" --include="*.rb" \
    --include="*.go" --include="*.java" --include="*.php" --include="*.sh" \
    --include="*.jsx" --include="*.tsx" --include="*.mjs" --include="*.cjs" \
    --exclude-dir=".git" --exclude-dir="node_modules" --exclude-dir="__pycache__" \
    --exclude-dir=".wreckit" --exclude-dir="vendor" --exclude-dir="dist" \
    --exclude-dir=".venv" --exclude-dir="venv" --exclude-dir="build" \
    -E "$grep_pattern" "$PROJECT" 2>/dev/null | head -20 || true)
}

log() { echo "  [red-team] $*" >&2; }

echo "================================================" >&2
echo "  wreckit Red-Team Scanner" >&2
echo "  Project: $PROJECT" >&2
echo "================================================" >&2
echo "" >&2

# ─── Initialize findings file ───────────────────────────────────────────────
> "$FINDINGS_FILE"

# ─── 1. INJECTION: SQL string concatenation ──────────────────────────────────
log "Scanning: SQL injection patterns..."
scan_pattern "SQL_CONCAT" "injection" "SQL string concatenation (possible SQLi)" "blocker" \
  "Use parameterized queries / prepared statements" \
  "\"SELECT .*(\" *\+|\.format\(|f\".*\$|%s.*%)" 

scan_pattern "SQL_CONCAT_2" "injection" "SQL query built with string concat" "blocker" \
  "Use parameterized queries" \
  "(query|sql|SQL)\s*[+\.]=\s*[\"']"

scan_pattern "SQL_RAW" "injection" "Raw SQL execution with variable" "blocker" \
  "Use parameterized queries" \
  "(execute|query|raw)\([\"']?(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE)"

# ─── 2. INJECTION: Command injection ─────────────────────────────────────────
log "Scanning: Command injection patterns..."
scan_pattern "CMD_EXEC_EVAL" "injection" "eval() with non-literal argument" "blocker" \
  "Never use eval with user input. Use safe alternatives." \
  "(^|[^a-zA-Z])(eval|Function)\s*\("

scan_pattern "CMD_SHELL_TRUE" "injection" "Python subprocess with shell=True" "blocker" \
  "Use shell=False and pass args as list" \
  "shell\s*=\s*True"

scan_pattern "CMD_OS_SYSTEM" "injection" "os.system() call" "blocker" \
  "Use subprocess with shell=False instead" \
  "os\.(system|popen|execv|execve)\s*\("

scan_pattern "CMD_SPAWN" "injection" "child_process.exec with dynamic command" "blocker" \
  "Use execFile or spawn with array args instead" \
  "(exec|execSync)\s*\([^)]*[+\`]"

# ─── 3. INJECTION: Path traversal ────────────────────────────────────────────
log "Scanning: Path traversal patterns..."
scan_pattern "PATH_TRAVERSAL" "injection" "Path constructed from user input without normalization" "blocker" \
  "Use path.resolve() + verify result starts with allowed base dir" \
  "join\s*\(.*req\.(params|query|body)"

scan_pattern "PATH_DOTDOT" "injection" "Literal ../ in path construction" "warning" \
  "Validate and normalize all user-supplied paths" \
  "\.\.\/"

# ─── 4. AUTHENTICATION: Hardcoded secrets ────────────────────────────────────
log "Scanning: Hardcoded secrets..."
scan_pattern "HARDCODED_PASSWORD" "auth" "Hardcoded password in source" "blocker" \
  "Move to environment variables or secrets manager" \
  "(password|passwd|pwd)\s*=\s*[\"'][^\"']{4,}[\"']"

scan_pattern "HARDCODED_SECRET" "auth" "Hardcoded secret/token in source" "blocker" \
  "Move to environment variables or secrets manager" \
  "(secret|token|api_key|apikey|auth_token)\s*=\s*[\"'][a-zA-Z0-9+/]{16,}[\"']"

scan_pattern "HARDCODED_AWS" "auth" "Hardcoded AWS key" "blocker" \
  "Use IAM roles or secrets manager" \
  "AKIA[0-9A-Z]{16}"

scan_pattern "HARDCODED_JWT_SECRET" "auth" "Hardcoded JWT secret" "blocker" \
  "Load JWT secret from environment" \
  "(jwt|JWT).*(sign|verify)\s*\([^,)]+,\s*[\"'][^\"']{8,}"

# ─── 5. AUTHENTICATION: Missing auth checks ───────────────────────────────────
log "Scanning: Authentication gaps..."
scan_pattern "JWT_NONE_ALG" "auth" "JWT algorithm set to none" "blocker" \
  "Always verify JWT algorithm explicitly. Reject 'none'." \
  "algorithm[s]?\s*[=:]\s*[\"']none[\"']"

scan_pattern "CERT_VERIFY_FALSE" "auth" "SSL certificate verification disabled" "blocker" \
  "Never disable cert verification in production" \
  "(verify\s*=\s*False|checkServerIdentity\s*:\s*(null|undefined|\(\s*\)\s*=>|false))"

scan_pattern "CORS_WILDCARD" "auth" "CORS wildcard origin" "warning" \
  "Restrict CORS to known origins in production" \
  "Access-Control-Allow-Origin.*\*|origin\s*:\s*[\"']\*[\"']"

# ─── 6. CRYPTO: Weak algorithms ──────────────────────────────────────────────
log "Scanning: Weak cryptography..."
scan_pattern "WEAK_HASH_MD5" "crypto" "MD5 used for security purpose" "warning" \
  "Use SHA-256 or stronger for security hashing" \
  "md5\s*\(|MD5\s*\(|createHash\s*\(\s*[\"']md5[\"']\)"

scan_pattern "WEAK_HASH_SHA1" "crypto" "SHA1 used for security purpose" "warning" \
  "Use SHA-256 or stronger" \
  "sha1\s*\(|SHA1\s*\(|createHash\s*\(\s*[\"']sha1[\"']\)"

scan_pattern "WEAK_CIPHER_DES" "crypto" "DES/3DES cipher used" "warning" \
  "Use AES-256 instead" \
  "(DES|3DES|TripleDES|des-ede|des-cbc)"

scan_pattern "WEAK_CIPHER_ECB" "crypto" "ECB mode cipher (deterministic, insecure)" "warning" \
  "Use CBC or GCM mode" \
  "(AES-ECB|ecb|ECB|mode.*ECB)"

scan_pattern "MATH_RANDOM_CRYPTO" "crypto" "Math.random() for security-sensitive value" "warning" \
  "Use crypto.randomBytes() or secrets module instead" \
  "Math\.random\s*\(\s*\).*(token|secret|key|session|nonce|salt)"

# ─── 7. ERROR HANDLING: Info leaks ────────────────────────────────────────────
log "Scanning: Information leaks..."
scan_pattern "STACK_TRACE_RESPONSE" "error_handling" "Stack trace sent to HTTP response" "warning" \
  "Sanitize error responses in production; log internally only" \
  "res\.(send|json|write)\s*\([^)]*\.(stack|message|trace)"

scan_pattern "VERBOSE_DEBUG" "error_handling" "Debug mode flag" "info" \
  "Ensure debug=False or DEBUG=False in production" \
  "(DEBUG\s*=\s*True|debug\s*=\s*true|app\.debug\s*=\s*True)"

scan_pattern "CONSOLE_LOG_SENSITIVE" "error_handling" "Logging potentially sensitive data" "warning" \
  "Redact passwords/tokens before logging" \
  "(console\.log|print|logger\.)\s*\([^)]*\b(password|token|secret|key|auth)"

# ─── 8. DESERIALIZATION ────────────────────────────────────────────────────────
log "Scanning: Unsafe deserialization..."
scan_pattern "PICKLE_LOADS" "deserialization" "pickle.loads() on untrusted data" "blocker" \
  "Never unpickle untrusted data. Use JSON instead." \
  "pickle\.loads?\s*\("

scan_pattern "YAML_UNSAFE_LOAD" "deserialization" "yaml.load() without Loader (unsafe)" "blocker" \
  "Use yaml.safe_load() instead of yaml.load()" \
  "yaml\.load\s*\([^)]*\)" 

scan_pattern "PROTO_POLLUTION" "deserialization" "Possible prototype pollution" "warning" \
  "Validate that user input doesn't contain __proto__ or constructor keys" \
  "__proto__|constructor\s*\[|prototype\s*\["

# ─── 9. REDOS: Catastrophic regex ─────────────────────────────────────────────
log "Scanning: ReDoS patterns..."
scan_pattern "REDOS_NESTED" "resource_exhaustion" "Nested quantifiers in regex (potential ReDoS)" "blocker" \
  "Rewrite regex to avoid nested quantifiers on user input" \
  "(\([^)]*\+[^)]*\)\+|\([^)]*\*[^)]*\)\*|\([^)]*\+[^)]*\)\*)"

# ─── 10. RESOURCE: Unchecked allocation ───────────────────────────────────────
log "Scanning: Resource exhaustion patterns..."
scan_pattern "ALLOC_USER_SIZE" "resource_exhaustion" "Buffer allocation size from user input" "warning" \
  "Validate and cap user-controlled sizes before allocation" \
  "(Buffer\.alloc|new Array|malloc|calloc)\s*\([^)]*req\."

# ─── 11. Check for .env files committed ──────────────────────────────────────
log "Checking for committed secret files..."
if git -C "$PROJECT" ls-files --error-unmatch .env 2>/dev/null; then
  add_finding "ENV_COMMITTED" "auth" ".env file committed to git" "blocker" ".env" "0" \
    ".env file is tracked by git" "Add .env to .gitignore and rotate all secrets"
fi

if git -C "$PROJECT" ls-files 2>/dev/null | grep -qE "\.(pem|key|p12|pfx|jks)$"; then
  KEYFILES=$(git -C "$PROJECT" ls-files | grep -E "\.(pem|key|p12|pfx|jks)$" | head -3 | tr '\n' ',')
  add_finding "KEY_COMMITTED" "auth" "Private key/cert file committed to git" "blocker" "$KEYFILES" "0" \
    "Private key file tracked in git" "Remove file, rotate keys, add to .gitignore"
fi

# ─── 12. Check git history for secrets (last 3 commits only, fast) ───────────
log "Checking recent git history for secrets..."
if git -C "$PROJECT" log --oneline -3 2>/dev/null > /dev/null 2>&1; then
  GIT_SECRETS=$(git -C "$PROJECT" log -3 -p --no-merges 2>/dev/null | \
    grep -E "^\+.*(password|secret|token)\s*=\s*[\"'][a-zA-Z0-9+/]{12,}" | head -3 || true)
  if [ -n "$GIT_SECRETS" ]; then
    add_finding "GIT_HISTORY_SECRETS" "auth" "Possible secrets in recent git history" "blocker" \
      ".git" "0" "${GIT_SECRETS:0:200}" "Rotate all exposed secrets. Rewrite git history."
  fi
fi

# ─── Build JSON report ─────────────────────────────────────────────────────────
log ""
log "Building report..."

VERDICT="PASS"
if [ "$BLOCKER_COUNT" -gt 0 ]; then
  VERDICT="FAIL"
elif [ "$WARNING_COUNT" -gt 0 ]; then
  VERDICT="WARN"
fi

# Convert newline-delimited findings to JSON array
python3 << PYEOF
import json, sys

findings = []
try:
    with open("$FINDINGS_FILE") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    findings.append(json.loads(line))
                except:
                    pass
except:
    pass

report = {
    "project": "$PROJECT",
    "scanner": "wreckit-red-team",
    "findings": findings,
    "summary": {
        "total": len(findings),
        "blockers": $BLOCKER_COUNT,
        "warnings": $WARNING_COUNT,
        "info": $INFO_COUNT
    },
    "verdict": "$VERDICT"
}

print(json.dumps(report, indent=2))
PYEOF

# Cleanup
rm -f "$FINDINGS_FILE"

# Print summary to stderr
echo "" >&2
echo "Results:" >&2
echo "  Total findings: $FINDING_COUNT" >&2
echo "  Blockers: $BLOCKER_COUNT" >&2
echo "  Warnings: $WARNING_COUNT" >&2
echo "  Info: $INFO_COUNT" >&2
echo "  Verdict: $VERDICT" >&2
```

### scripts/run-audit.sh

```shell
#!/usr/bin/env bash
# wreckit — CLI bootstrap for triggering a full swarm audit
# Usage: ./run-audit.sh [project-path] [mode]
# Mode: BUILD | REBUILD | FIX | AUDIT (default: AUDIT)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WRECKIT_DIR="$(dirname "$SCRIPT_DIR")"
PROJECT="${1:-.}"
MODE="${2:-AUDIT}"
PROJECT="$(cd "$PROJECT" && pwd)"

echo "================================================"
echo "  wreckit — Swarm Audit Bootstrap"
echo "================================================"
echo "Project: $PROJECT"
echo "Mode:    $MODE"
echo "Skill:   $WRECKIT_DIR"
echo ""

# ─── Validate mode ─────────────────────────────────────────────────────────
if [[ ! "$MODE" =~ ^(BUILD|REBUILD|FIX|AUDIT)$ ]]; then
  echo "ERROR: Mode must be BUILD, REBUILD, FIX, or AUDIT"
  exit 1
fi

# ─── Validate project exists ────────────────────────────────────────────────
if [ ! -d "$PROJECT" ]; then
  echo "ERROR: Project directory not found: $PROJECT"
  exit 1
fi

# ─── Check openclaw config ──────────────────────────────────────────────────
echo "Checking OpenClaw config..."
CONFIG_FILE="$HOME/.openclaw/openclaw.json"
if [ ! -f "$CONFIG_FILE" ]; then
  echo "ERROR: OpenClaw config not found at $CONFIG_FILE"
  exit 1
fi

# Check maxSpawnDepth
MAX_SPAWN=$(python3 -c "
import json
with open('$CONFIG_FILE') as f:
    c = json.load(f)
subagents = c.get('agents',{}).get('defaults',{}).get('subagents',{})
print(subagents.get('maxSpawnDepth', 1))
" 2>/dev/null || echo "1")

MAX_CHILDREN=$(python3 -c "
import json
with open('$CONFIG_FILE') as f:
    c = json.load(f)
subagents = c.get('agents',{}).get('defaults',{}).get('subagents',{})
print(subagents.get('maxChildrenPerAgent', 4))
" 2>/dev/null || echo "4")

echo "  maxSpawnDepth:     $MAX_SPAWN (need >= 2)"
echo "  maxChildrenPerAgent: $MAX_CHILDREN (need >= 8)"

ERRORS=0
if [ "$MAX_SPAWN" -lt 2 ] 2>/dev/null; then
  echo "  ❌ maxSpawnDepth too low!"
  ERRORS=$((ERRORS + 1))
else
  echo "  ✅ maxSpawnDepth ok"
fi

if [ "$MAX_CHILDREN" -lt 8 ] 2>/dev/null; then
  echo "  ❌ maxChildrenPerAgent too low!"
  ERRORS=$((ERRORS + 1))
else
  echo "  ✅ maxChildrenPerAgent ok"
fi

if [ "$ERRORS" -gt 0 ]; then
  echo ""
  echo "Fix your config with:"
  echo "  openclaw config set agents.defaults.subagents.maxSpawnDepth 2"
  echo "  openclaw config set agents.defaults.subagents.maxChildrenPerAgent 8"
  echo "  openclaw config set agents.defaults.subagents.maxConcurrent 8"
  exit 1
fi

# ─── Detect project stack ───────────────────────────────────────────────────
echo ""
echo "Detecting project stack..."
STACK_JSON=$("$SCRIPT_DIR/detect-stack.sh" "$PROJECT" 2>/dev/null || echo "{}")
LANG=$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('language','unknown'))" 2>/dev/null || echo "unknown")
FRAMEWORK=$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('framework',''))" 2>/dev/null || echo "")
TEST_CMD=$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('commands',{}).get('test',''))" 2>/dev/null || echo "")
TYPE_CMD=$(echo "$STACK_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('commands',{}).get('typeCheck',''))" 2>/dev/null || echo "")

echo "  Language:  $LANG"
echo "  Framework: $FRAMEWORK"
echo "  Tests:     $TEST_CMD"
echo "  TypeCheck: $TYPE_CMD"

# Check if .wreckit dir exists (previous run)
PREV_RUN=""
if [ -f "$PROJECT/.wreckit/dashboard.json" ]; then
  PREV_RUN=$(python3 -c "
import json
with open('$PROJECT/.wreckit/dashboard.json') as f:
    d = json.load(f)
print(d.get('verdict','unknown') + ' on ' + d.get('timestamp','?'))
" 2>/dev/null || echo "exists")
  echo ""
  echo "Previous run: $PREV_RUN"
fi

# ─── Build orchestrator task ────────────────────────────────────────────────
echo ""
echo "================================================"
echo "  READY-TO-PASTE ORCHESTRATOR TASK"
echo "================================================"
echo ""
cat << TASK
You are the wreckit orchestrator for a code verification run.

PROJECT: $PROJECT
MODE: $MODE
WRECKIT SKILL: $WRECKIT_DIR
STACK: $LANG / $FRAMEWORK
TEST COMMAND: $TEST_CMD
TYPE CHECK: $TYPE_CMD

Read these files FIRST before doing anything else:
1. $WRECKIT_DIR/SKILL.md
2. $WRECKIT_DIR/references/swarm/orchestrator.md
3. $WRECKIT_DIR/references/swarm/collect.md
4. $WRECKIT_DIR/references/swarm/handoff.md

ANTI-FABRICATION OATH: Output this literally before starting:
"I will not write the proof bundle until ALL workers have announced back.
I will not fabricate any results. If a worker times out, I mark it ERROR."

Then:
1. DECLARE the verification checklist (all workers PENDING) BEFORE spawning
2. Spawn all parallel verification workers simultaneously (slop, typecheck, testquality, mutation, security)
3. STOP and wait. Update checklist after EVERY announce. DO NOT proceed until all complete.
4. Run sequential gates (cross-verify for BUILD, regression for REBUILD/FIX)
5. Output pre-proof-bundle verification checklist — all boxes must check
6. Write proof bundle to $PROJECT/.wreckit/
7. Final verdict as last line: Ship ✅ / Caution ⚠️ / Blocked 🚫

Use these scripts from $WRECKIT_DIR/scripts/:
Core (all modes):
- detect-stack.sh $PROJECT         → language, test cmd, type checker
- check-deps.sh $PROJECT           → hallucinated dep detection
- slop-scan.sh $PROJECT            → placeholders, empty stubs, template artifacts
- coverage-stats.sh $PROJECT       → raw coverage stats
- mutation-test.sh $PROJECT        → mutation testing (mutmut/cargo-mutants/Stryker/AI fallback)
- red-team.sh $PROJECT             → SAST + security vulnerability scan (20+ patterns)

Additional (include in Phase 3 workers):
- dynamic-analysis.sh $PROJECT     → memory leaks, race conditions, FD leaks
- perf-benchmark.sh $PROJECT       → benchmark detection + regression vs baseline
- property-test.sh $PROJECT        → property-based/fuzz testing
- design-review.sh $PROJECT        → dep graph, circular deps, god modules (AUDIT/REBUILD)
- ci-integration.sh $PROJECT       → CI config detection + scoring
- differential-test.sh $PROJECT    → oracle comparison, golden tests (BUILD/REBUILD)

Worker models:
- slop/typecheck/testquality/mutation/security: anthropic/claude-sonnet-4-6
- cross-verify/regression/judge: anthropic/claude-opus-4-6
TASK

echo ""
echo "================================================"
echo ""
echo "Copy the task above and paste it into:"
echo "  sessions_spawn(task=<above>, label='wreckit-orchestrator')"
echo ""
echo "Or trigger from OpenClaw:"
echo "  'Use wreckit to audit $PROJECT. Don\\'t change anything.'"
```

### scripts/slop-scan.sh

```shell
#!/usr/bin/env bash
# wreckit — scan for AI slop (placeholders, phantoms, template artifacts)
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
echo "--- Empty/Stub Function Bodies ---"

# JS/TS: single-line empty bodies like: function foo() {} or foo = () => {}
EMPTY_JS=$(grep -rn -E "(function\s+\w+\s*\([^)]*\)\s*\{\s*\}|=>\s*\{\s*\}|\)\s*:\s*\w+\s*\{\s*\})" \
  --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' \
  . 2>/dev/null | grep -v node_modules | grep -v '.git/' | grep -v 'dist/' || true)

# Python: def followed immediately by pass or ...
EMPTY_PY=$(grep -rn -E "^\s+(pass|\.\.\.)\s*$" \
  --include='*.py' . 2>/dev/null | grep -v '.git/' | grep -v 'test_' | grep -v '__init__' || true)

# Rust: empty fn bodies fn foo() {}
EMPTY_RS=$(grep -rn -E "fn\s+\w+[^{]*\{\s*\}" \
  --include='*.rs' . 2>/dev/null | grep -v '.git/' | grep -v 'target/' || true)

EMPTY_ALL=""
[ -n "$EMPTY_JS" ] && EMPTY_ALL="$EMPTY_ALL\n$EMPTY_JS"
[ -n "$EMPTY_PY" ] && EMPTY_ALL="$EMPTY_ALL\n$EMPTY_PY"
[ -n "$EMPTY_RS" ] && EMPTY_ALL="$EMPTY_ALL\n$EMPTY_RS"

if [ -n "$EMPTY_ALL" ]; then
  printf "%b\n" "$EMPTY_ALL"
  COUNT=$(printf "%b" "$EMPTY_ALL" | grep -c '.' || echo 0)
  echo "Found $COUNT empty/stub function(s)"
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

