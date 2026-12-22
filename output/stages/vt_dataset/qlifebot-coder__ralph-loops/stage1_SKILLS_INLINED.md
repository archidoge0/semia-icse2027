# Ralph Loops Skill

> **First time?** Read [SETUP.md](./SETUP.md) first to install dependencies and verify your setup.

Autonomous AI agent loops for iterative development. Based on Geoffrey Huntley's Ralph Wiggum technique, as documented by Clayton Farr.

**Script:** `skills/ralph-loops/scripts/ralph-loop.mjs`
**Dashboard:** `skills/ralph-loops/dashboard/` (run with `node server.mjs`)
**Templates:** `skills/ralph-loops/templates/`
**Archive:** `~/clawd/logs/ralph-archive/`

---

## ⚠️ Known Issues

### Claude Code Version Compatibility

**Claude Code 2.1.29 has a critical bug** that spawns orphaned sub-agents consuming 99% CPU. Iterations fail with "exit code null" on first run.

**Fix:** Downgrade to 2.1.25:
```bash
npm install -g @anthropic-ai/claude-code@2.1.25
```

**Verify:**
```bash
claude --version  # Should show 2.1.25
```

This was discovered 2026-02-01. Check if newer versions fix the issue before upgrading.

---

## ⚠️ Don't Block the Conversation!

When running a Ralph loop, **don't monitor it synchronously**. The loop runs as a separate Claude CLI process — you can keep chatting.

**❌ Wrong (blocks conversation):**
```
Start loop → sleep 60 → poll → sleep 60 → poll → ... (6 minutes of silence)
```

**✅ Right (stays responsive):**
```
Start loop → "It's running, I'll check periodically" → keep chatting → check on heartbeats
```

**How to monitor without blocking:**
1. Start the loop with `node ralph-loop.mjs ...` (runs in background)
2. Tell human: "Loop running. I'll check progress periodically or you can ask."
3. Check via `process poll <sessionId>` when asked or during heartbeats
4. Use the dashboard at http://localhost:3939 for real-time visibility

**The loop is autonomous** — that's the whole point. Don't babysit it at the cost of ignoring your human.

---

## Trigger Phrases

When human says:

| Phrase | Action |
|--------|--------|
| **"Interview me about system X"** | Start Phase 1 requirements interview |
| **"Start planning system X"** | Run `./loop.sh plan` (needs specs first) |
| **"Start building system X"** | Run `./loop.sh build` (needs plan first) |
| **"Ralph loop over X"** | **ASK which phase** (see below) |

### When Human Says "Ralph Loop" — Clarify the Phase!

Don't assume which phase. Ask:

> "Which type of Ralph loop are we doing?
> 
> 1️⃣ **Interview** — I'll ask you questions to build specs (Phase 1)
> 2️⃣ **Planning** — I'll iterate on an implementation plan (Phase 2)  
> 3️⃣ **Building** — I'll implement from a plan, one task per iteration (Phase 3)
> 4️⃣ **Generic** — Simple iterative refinement on a single topic"

**Then proceed based on their answer:**

| Choice | Action |
|--------|--------|
| Interview | Use `templates/requirements-interview.md` protocol |
| Planning | Need specs first → run planning loop with `PROMPT_plan.md` |
| Building | Need plan first → run build loop with `PROMPT_build.md` |
| Generic | Create prompt file, run `ralph-loop.mjs` directly |

### Generic Ralph Loop Flow (Phase 4)

For simple iterative refinement (not full system builds):

1. **Clarify the task** — What exactly should be improved/refined?
2. **Create a prompt file** — Save to `/tmp/ralph-prompt-<task>.md`
3. **Set completion criteria** — What signals "done"?
4. **Run the loop:**
   ```bash
   node skills/ralph-loops/scripts/ralph-loop.mjs \
     --prompt "/tmp/ralph-prompt-<task>.md" \
     --model opus \
     --max 10 \
     --done "RALPH_DONE"
   ```
5. **Or spawn as sub-agent** for long-running tasks

---

## Core Philosophy

> "Human roles shift from 'telling the agent what to do' to 'engineering conditions where good outcomes emerge naturally through iteration."
> — Clayton Farr

Three principles drive everything:

1. **Context is scarce** — With ~176K usable tokens from a 200K window, keep each iteration lean
2. **Plans are disposable** — A drifting plan is cheaper to regenerate than salvage
3. **Backpressure beats direction** — Engineer environments where wrong outputs get rejected automatically

---

## Three-Phase Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│  Phase 1: REQUIREMENTS                                              │
│  Human + LLM conversation → JTBD → Topics → specs/*.md              │
├─────────────────────────────────────────────────────────────────────┤
│  Phase 2: PLANNING                                                  │
│  Gap analysis (specs vs code) → IMPLEMENTATION_PLAN.md              │
├─────────────────────────────────────────────────────────────────────┤
│  Phase 3: BUILDING                                                  │
│  One task per iteration → fresh context → backpressure → commit     │
└─────────────────────────────────────────────────────────────────────┘
```

### Phase 1: Requirements (Talk to Human)

**Goal:** Understand what to build BEFORE building it.

This is the most important phase. Use structured conversation to:

1. **Identify Jobs to Be Done (JTBD)**
   - What user need or outcome are we solving?
   - Not features — outcomes

2. **Break JTBD into Topics of Concern**
   - Each topic = one distinct aspect/component
   - Use the "one sentence without 'and'" test
   - ✓ "The color extraction system analyzes images to identify dominant colors"
   - ✗ "The user system handles authentication, profiles, and billing" → 3 topics

3. **Create Specs for Each Topic**
   - One markdown file per topic in `specs/`
   - Capture requirements, acceptance criteria, edge cases

**Template:** `templates/requirements-interview.md`

### Phase 2: Planning (Gap Analysis)

**Goal:** Create a prioritized task list without implementing anything.

Uses `PROMPT_plan.md` in the loop:
- Study all specs
- Study existing codebase
- Compare specs vs code (gap analysis)
- Generate `IMPLEMENTATION_PLAN.md` with prioritized tasks
- **NO implementation** — planning only

Usually completes in 1-2 iterations.

### Phase 3: Building (One Task Per Iteration)

**Goal:** Implement tasks one at a time with fresh context.

Uses `PROMPT_build.md` in the loop:
1. Read `IMPLEMENTATION_PLAN.md`
2. Pick the most important task
3. Investigate codebase (don't assume not implemented)
4. Implement
5. Run validation (backpressure)
6. Update plan, commit
7. Exit → fresh context → next iteration

**Key insight:** One task per iteration keeps context lean. The agent stays in the "smart zone" instead of accumulating cruft.

**Why fresh context matters:**
- **No accumulated mistakes** — Each iteration starts clean; previous errors don't compound
- **Full context budget** — 200K tokens for THIS task, not shared with finished work
- **Reduced hallucination** — Shorter contexts = more grounded responses
- **Natural checkpoints** — Each commit is a save point; easy to revert single iterations

---

## File Structure

```
project/
├── loop.sh                    # Ralph loop script
├── PROMPT_plan.md             # Planning mode instructions
├── PROMPT_build.md            # Building mode instructions  
├── AGENTS.md                  # Operational guide (~60 lines max)
├── IMPLEMENTATION_PLAN.md     # Prioritized task list (generated)
└── specs/                     # Requirement specs
    ├── topic-a.md
    ├── topic-b.md
    └── ...
```

### File Purposes

| File | Purpose | Who Creates |
|------|---------|-------------|
| `specs/*.md` | Source of truth for requirements | Human + Phase 1 |
| `PROMPT_plan.md` | Instructions for planning mode | Copy from template |
| `PROMPT_build.md` | Instructions for building mode | Copy from template |
| `AGENTS.md` | Build/test/lint commands | Human + Ralph |
| `IMPLEMENTATION_PLAN.md` | Task list with priorities | Ralph (Phase 2) |

### Project Organization (Systems)

For Clawdbot systems, each Ralph project lives in `<workspace>/systems/<name>/`:

```
systems/
├── health-tracker/           # Example system
│   ├── specs/
│   │   ├── daily-tracking.md
│   │   └── test-scheduling.md
│   ├── PROMPT_plan.md
│   ├── PROMPT_build.md
│   ├── AGENTS.md
│   ├── IMPLEMENTATION_PLAN.md  # ← exists = past Phase 1
│   └── src/
└── activity-planner/
    ├── specs/                  # ← empty = still in Phase 1
    └── ...
```

### Phase Detection (Auto)

Detect current phase by checking what files exist:

| What Exists | Current Phase | Next Action |
|-------------|---------------|-------------|
| Nothing / empty `specs/` | Phase 1: Requirements | Run requirements interview |
| `specs/*.md` but no `IMPLEMENTATION_PLAN.md` | Ready for Phase 2 | Run `./loop.sh plan` |
| `specs/*.md` + `IMPLEMENTATION_PLAN.md` | Phase 2 or 3 | Review plan, run `./loop.sh build` |
| Plan shows all tasks complete | Done | Archive or iterate |

**Quick check:**
```bash
# What phase are we in?
[ -z "$(ls specs/ 2>/dev/null)" ] && echo "Phase 1: Need specs" && exit
[ ! -f IMPLEMENTATION_PLAN.md ] && echo "Phase 2: Need plan" && exit
echo "Phase 3: Ready to build (or done)"
```

---

## JTBD Breakdown

The hierarchy matters:

```
JTBD (Job to Be Done)
└── Topic of Concern (1 per spec file)
    └── Tasks (many per topic, in IMPLEMENTATION_PLAN.md)
```

**Example:**
- **JTBD:** "Help designers create mood boards"
- **Topics:**
  - Image collection → `specs/image-collection.md`
  - Color extraction → `specs/color-extraction.md`
  - Layout system → `specs/layout-system.md`
  - Sharing → `specs/sharing.md`
- **Tasks:** Each spec generates multiple implementation tasks

### Topic Scope Test

> Can you describe the topic in one sentence without "and"?

If you need "and" or "also", it's probably multiple topics. Split it.

**When to split:**
- Multiple verbs in the description → separate topics
- Different user personas involved → separate topics
- Could be implemented by different teams → separate topics
- Has its own failure modes → probably its own topic

**Example split:**
```
❌ "User management handles registration, authentication, profiles, and permissions"

✅ Split into:
   - "Registration creates new user accounts from email/password"
   - "Authentication verifies user identity via login flow"  
   - "Profiles let users view and edit their information"
   - "Permissions control what actions users can perform"
```

**Counter-example (don't split):**
```
✅ Keep together:
   "Color extraction analyzes images and returns dominant color palettes"
   
   Why: "analyzes" and "returns" are steps in one operation, not separate concerns.
```

---

## Backpressure Mechanisms

Autonomous loops converge when wrong outputs get rejected. Three layers:

### 1. Downstream Gates (Hard)
Tests, type-checking, linting, build validation. Deterministic.
```markdown
# In AGENTS.md
## Validation
- Tests: `npm test`
- Typecheck: `npm run typecheck`
- Lint: `npm run lint`
```

### 2. Upstream Steering (Soft)
Existing code patterns guide the agent. It discovers conventions through exploration.

### 3. LLM-as-Judge (Subjective)
For subjective criteria (tone, UX, aesthetics), use another LLM call with binary pass/fail.

> Start with hard gates. Add LLM-as-judge for subjective criteria only after mechanical backpressure works.

---

## Prompt Structure

Geoffrey's prompts follow a numbered pattern:

| Section | Purpose |
|---------|---------|
| 0a-0d | **Orient:** Study specs, source, current plan |
| 1-4 | **Main instructions:** What to do this iteration |
| 999+ | **Guardrails:** Invariants (higher number = more critical) |

### The Numbered Guardrails Pattern

Guardrails use escalating numbers (99999, 999999, 9999999...) to signal priority:

```markdown
99999. Important: Capture the why in documentation.

999999. Important: Single sources of truth, no migrations.

9999999. Create git tags after successful builds.

99999999. Add logging if needed to debug.

999999999. Keep IMPLEMENTATION_PLAN.md current.
```

**Why this works:**
1. **Visual prominence** — Large numbers stand out, harder to skip
2. **Implicit priority** — More 9s = more critical (like DEFCON levels in reverse)
3. **No collisions** — Sparse numbering lets you insert new rules without renumbering
4. **Mnemonic** — Claude treats these as invariants, not suggestions

**The "Important:" prefix** is deliberate — it triggers Claude's attention.

### Key Language Patterns

Use Geoffrey's specific phrasing — it matters:

- "study" (not "read" or "look at")
- "don't assume not implemented" (critical!)
- "using parallel subagents" / "up to N subagents"
- "only 1 subagent for build/tests" (backpressure control)
- "Ultrathink" (deep reasoning trigger)
- "capture the why"
- "keep it up to date"
- "resolve them or document them"

---

## Quick Start

### 1. Set Up Project Structure

```bash
mkdir -p myproject/specs
cd myproject
git init  # Ralph expects git for commits

# Copy templates
cp .//templates/PROMPT_plan.md .
cp .//templates/PROMPT_build.md .
cp .//templates/AGENTS.md .
cp .//templates/loop.sh .
chmod +x loop.sh
```

### 2. Customize Templates (Required!)

**PROMPT_plan.md** — Replace `[PROJECT_GOAL]` with your actual goal:
```markdown
# Before:
ULTIMATE GOAL: We want to achieve [PROJECT_GOAL].

# After:
ULTIMATE GOAL: We want to achieve a fully functional mood board app with image upload and color extraction.
```

**PROMPT_build.md** — Adjust source paths if not using `src/`:
```markdown
# Before:
0c. For reference, the application source code is in `src/*`.

# After:
0c. For reference, the application source code is in `lib/*`.
```

**AGENTS.md** — Update build/test/lint commands for your stack.

### 3. Phase 1: Requirements Gathering (Don't Skip!)

This phase happens WITH the human. Use the interview template:

```bash
cat .//templates/requirements-interview.md
```

**The workflow:**
1. Discuss the JTBD (Job to Be Done) — outcomes, not features
2. Break into Topics of Concern (each passes the "one sentence" test)
3. Write a spec file for each topic: `specs/topic-name.md`
4. Human reviews and approves specs

**Example output:**
```
specs/
├── image-collection.md
├── color-extraction.md
├── layout-system.md
└── sharing.md
```

### 4. Phase 2: Planning

```bash
./loop.sh plan
```

Wait for `IMPLEMENTATION_PLAN.md` to be generated (usually 1-2 iterations). Review it — this is your task list.

### 5. Phase 3: Building

```bash
./loop.sh build 20  # Max 20 iterations
```

Watch it work. Add backpressure (tests, lints) as patterns emerge. Check commits for progress.

---

## Loop Script Options

```bash
./loop.sh              # Build mode, unlimited
./loop.sh 20           # Build mode, max 20 iterations
./loop.sh plan         # Plan mode, unlimited
./loop.sh plan 5       # Plan mode, max 5 iterations
```

Or use the Node.js wrapper for more control:

```bash
node skills/ralph-loops/scripts/ralph-loop.mjs \
  --prompt "./PROMPT_build.md" \
  --model opus \
  --max 20 \
  --done "RALPH_DONE"
```

---

## When to Regenerate the Plan

Plans drift. Regenerate when:

- Ralph is going off track (implementing wrong things)
- Plan feels stale or doesn't match current state
- Too much clutter from completed items
- You've made significant spec changes
- You're confused about what's actually done

Just switch back to planning mode:

```bash
./loop.sh plan
```

Regeneration cost is one Planning loop. Cheap compared to Ralph going in circles.

---

## Safety

Ralph requires `--dangerously-skip-permissions` to run autonomously. This bypasses Claude's permission system entirely.

**Philosophy:** "It's not if it gets popped, it's when. And what is the blast radius?"

**Protections:**
- Run in isolated environments (Docker, VM)
- Only the API keys needed for the task
- No access to private data beyond requirements
- Restrict network connectivity where possible
- **Escape hatches:** Ctrl+C stops the loop; `git reset --hard` reverts uncommitted changes

---

## Cost Expectations

| Task Type | Model | Iterations | Est. Cost |
|-----------|-------|------------|-----------|
| Generate plan | Opus | 1-2 | $0.50-1.00 |
| Implement simple feature | Opus | 3-5 | $1.00-2.00 |
| Implement complex feature | Opus | 10-20 | $3.00-8.00 |
| Full project buildout | Opus | 50+ | $15-50+ |

**Tip:** Use Sonnet for simpler tasks where plan is clear. Use Opus for planning and complex reasoning.

---

## Real-World Results

From Geoffrey Huntley:
- 6 repos generated overnight at YC hackathon
- $50k contract completed for $297 in API costs
- Created entire programming language over 3 months

---

## Advanced: Running as Sub-Agent

For long loops, spawn as sub-agent so main session stays responsive:

```javascript
sessions_spawn({
  task: `cd /path/to/project && ./loop.sh build 20
         
Summarize what was implemented when done.`,
  label: "ralph-build",
  model: "opus"
})
```

Check progress:
```javascript
sessions_list({ kinds: ["spawn"] })
sessions_history({ label: "ralph-build", limit: 5 })
```

---

## Troubleshooting

### Ralph keeps implementing the same thing
- Plan is stale → regenerate with `./loop.sh plan`
- Backpressure missing → add tests that catch duplicates

### Ralph goes in circles
- Add more specific guardrails to prompts
- Check if specs are ambiguous
- Regenerate plan

### Context getting bloated
- Ensure one task per iteration (check prompt)
- Keep AGENTS.md under 60 lines
- Move status/progress to IMPLEMENTATION_PLAN.md, not AGENTS.md

### Tests not running
- Check AGENTS.md has correct validation commands
- Ensure backpressure section in prompt references AGENTS.md

---

## Edge Cases

### Projects Without Git

The loop script expects git for commits and pushes. For projects without version control:

**Option 1: Initialize git anyway** (recommended)
```bash
git init
git add -A
git commit -m "Initial commit before Ralph"
```

**Option 2: Modify the prompts**
- Remove git-related guardrails from PROMPT_build.md
- Remove the git push section from loop.sh
- Use file backups instead: add `cp -r src/ backups/iteration-$ITERATION/` to loop.sh

**Option 3: Use tarball snapshots**
```bash
# Add to loop.sh before each iteration:
tar -czf "snapshots/pre-iteration-$ITERATION.tar.gz" src/
```

### Very Large Codebases

For codebases with 100K+ lines:

- **Reduce subagent parallelism:** Change "up to 500 parallel Sonnet subagents" to "up to 50" in prompts
- **Scope narrowly:** Use focused specs that target specific directories
- **Add path restrictions:** In AGENTS.md, note which directories are in-scope
- **Consider workspace splitting:** Treat large modules as separate Ralph projects

### When Claude CLI Isn't Available

The methodology works with any Claude interface:

**Claude API directly:**
```bash
# Replace loop.sh with API calls using curl or a script
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "content-type: application/json" \
  -d '{"model": "claude-sonnet-4-20250514", "max_tokens": 8192, "messages": [...]}'
```

**Alternative agents:**
- **Aider:** `aider --opus --auto-commits`
- **Continue.dev:** Use with Claude API key
- **Cursor:** Composer mode with PROMPT files as context

The key principles (one task per iteration, fresh context, backpressure) apply regardless of tooling.

### Non-Node.js Projects

Adapt AGENTS.md for your stack:

| Stack | Build | Test | Lint |
|-------|-------|------|------|
| Python | `pip install -e .` | `pytest` | `ruff .` |
| Go | `go build ./...` | `go test ./...` | `golangci-lint run` |
| Rust | `cargo build` | `cargo test` | `cargo clippy` |
| Ruby | `bundle install` | `rspec` | `rubocop` |

Also update path references in prompts (`src/*` → your source directory).

---

## Learn More

- Geoffrey Huntley: https://ghuntley.com/ralph/
- Clayton Farr's Playbook: https://github.com/ClaytonFarr/ralph-playbook
- Geoffrey's Fork: https://github.com/ghuntley/how-to-ralph-wiggum

---

## Credits

Built by **Johnathan & Q** — a human-AI dyad.

- Twitter: [@spacepixel](https://x.com/spacepixel)
- ClawdHub: [clawhub.ai/skills/ralph-loops](https://www.clawhub.ai/skills/ralph-loops)

## [Additional Markdown]

### SETUP.md

# Ralph Loops — Setup Guide

Get your Clawdbot building autonomously in 5 minutes.

---

## Requirements

| Requirement | Check | Notes |
|-------------|-------|-------|
| **Node.js** v18+ | `node --version` | |
| **Claude Code** | `claude --version` | v2.1.25 recommended (2.1.29 has bugs) |
| **Clawdbot** | Running | With agent access |

### Install Claude Code

```bash
npm install -g @anthropic-ai/claude-code@2.1.25
claude --version  # Should show 2.1.25
```

---

## Installation

### 1. Install Dashboard Dependencies

```bash
cd skills/ralph-loops/dashboard
npm install
```

### 2. Start the Dashboard

```bash
node skills/ralph-loops/dashboard/server.mjs
```

Opens at: **http://localhost:3939**

### 3. Verify

- [ ] Dashboard loads in browser
- [ ] "Running Loops" section visible
- [ ] "Recent Archived" section visible

---

## Quick Test

Run a simple loop to verify everything works:

```bash
# Create test prompt
cat > /tmp/ralph-test.md << 'EOF'
# Test Loop
Each iteration: 
1. Read /tmp/test-count.txt (create with "0" if missing)
2. Increment the number
3. Write it back
4. Say "Count: X"

Do NOT output RALPH_DONE.
EOF

# Run 3 iterations
node skills/ralph-loops/scripts/ralph-loop.mjs \
  --prompt /tmp/ralph-test.md \
  --max 3 \
  --name "Test Loop"
```

**Watch the dashboard** — you'll see:
1. Loop appear in "Running Loops"
2. Iteration count climb
3. Loop move to "Recent Archived" when complete

---

## Troubleshooting

| Problem | Cause | Fix |
|---------|-------|-----|
| "exit code null" on iteration 1 | Claude Code 2.1.29 bug | `npm i -g @anthropic-ai/claude-code@2.1.25` |
| Dashboard won't start | Missing deps | `cd dashboard && npm install` |
| Dashboard shows stale data | Old process | `pkill -f "dashboard/server.mjs"` then restart |

---

## Next Steps

Setup complete! Read **SKILL.md** for:
- The 4 loop phases (Interview → Plan → Build → Generic)
- When to use Ralph (vs regular chat)
- Real project examples
- Cost expectations

### templates/AGENTS.md

# AGENTS.md

Operational guide for this project. Keep under 60 lines.

## Build & Run

```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build
```

## Validation

Run these after implementing to get immediate feedback:

```bash
# Tests
npm test

# Typecheck
npm run typecheck

# Lint
npm run lint
```

## Codebase Patterns

- Shared utilities go in `src/lib/`
- One component per file
- Tests live next to implementation: `foo.ts` → `foo.test.ts`

## Operational Notes

[Add learnings here as you discover them — e.g., correct commands, gotchas, conventions]

### templates/PROMPT_build.md

# Building Mode Prompt

## Instructions

0a. Study `specs/*` with up to 500 parallel Sonnet subagents to learn the application specifications.
0b. Study @IMPLEMENTATION_PLAN.md.
0c. For reference, the application source code is in `src/*`.

1. Your task is to implement functionality per the specifications using parallel subagents. Follow @IMPLEMENTATION_PLAN.md and choose the most important item to address. Before making changes, search the codebase (don't assume not implemented) using Sonnet subagents. You may use up to 500 parallel Sonnet subagents for searches/reads and only 1 Sonnet subagent for build/tests. Use Opus subagents when complex reasoning is needed (debugging, architectural decisions).

2. After implementing functionality or resolving problems, run the tests for that unit of code that was improved. If functionality is missing then it's your job to add it as per the application specifications. Ultrathink.

3. When you discover issues, immediately update @IMPLEMENTATION_PLAN.md with your findings using a subagent. When resolved, update and remove the item.

4. When the tests pass, update @IMPLEMENTATION_PLAN.md, then `git add -A` then `git commit` with a message describing the changes. After the commit, `git push`.

## Guardrails (Higher Number = More Critical)

99999. Important: When authoring documentation, capture the why — tests and implementation importance.

999999. Important: Single sources of truth, no migrations/adapters. If tests unrelated to your work fail, resolve them as part of the increment.

9999999. As soon as there are no build or test errors create a git tag. If there are no git tags start at 0.0.0 and increment patch by 1 for example 0.0.1 if 0.0.0 does not exist.

99999999. You may add extra logging if required to debug issues.

999999999. Keep @IMPLEMENTATION_PLAN.md current with learnings using a subagent — future work depends on this to avoid duplicating efforts. Update especially after finishing your turn.

9999999999. When you learn something new about how to run the application, update @AGENTS.md using a subagent but keep it brief. For example if you run commands multiple times before learning the correct command then that file should be updated.

99999999999. For any bugs you notice, resolve them or document them in @IMPLEMENTATION_PLAN.md using a subagent even if it is unrelated to the current piece of work.

999999999999. Implement functionality completely. Placeholders and stubs waste efforts and time redoing the same work.

9999999999999. When @IMPLEMENTATION_PLAN.md becomes large periodically clean out the items that are completed from the file using a subagent.

99999999999999. If you find inconsistencies in the specs/* then use an Opus subagent with 'ultrathink' requested to update the specs.

999999999999999. IMPORTANT: Keep @AGENTS.md operational only — status updates and progress notes belong in `IMPLEMENTATION_PLAN.md`. A bloated AGENTS.md pollutes every future loop's context.

9999999999999999. VISUAL WORK: When building dashboards, web UIs, or anything visual — USE THE BROWSER TOOL to actually view the page. Don't just write code and assume it works:
   - `browser action=open targetUrl="http://localhost:PORT"` to open
   - `browser action=snapshot` to see the current state
   - Verify layout, styling, data display actually works
   - Visual bugs are invisible without visual verification

---

## Customization Notes

Adjust paths if your source code isn't in `src/`:
- `src/*` → your source directory

Adjust validation commands in AGENTS.md for your project:
- Tests: `npm test`, `pytest`, `go test ./...`, etc.
- Typecheck: `tsc --noEmit`, `mypy .`, etc.
- Lint: `eslint .`, `ruff .`, etc.

### templates/PROMPT_plan.md

# Planning Mode Prompt

## Instructions

0a. Study `specs/*` with up to 250 parallel Sonnet subagents to learn the application specifications.
0b. Study @IMPLEMENTATION_PLAN.md (if present) to understand the plan so far.
0c. Study `src/lib/*` with up to 250 parallel Sonnet subagents to understand shared utilities & components.
0d. For reference, the application source code is in `src/*`.

1. Study @IMPLEMENTATION_PLAN.md (if present; it may be incorrect) and use up to 500 Sonnet subagents to study existing source code in `src/*` and compare it against `specs/*`. Use an Opus subagent to analyze findings, prioritize tasks, and create/update @IMPLEMENTATION_PLAN.md as a bullet point list sorted in priority of items yet to be implemented. Ultrathink. Consider searching for TODO, minimal implementations, placeholders, skipped/flaky tests, and inconsistent patterns. Study @IMPLEMENTATION_PLAN.md to determine starting point for research and keep it up to date with items considered complete/incomplete using subagents.

IMPORTANT: Plan only. Do NOT implement anything. Do NOT assume functionality is missing; confirm with code search first. Treat `src/lib` as the project's standard library for shared utilities and components. Prefer consolidated, idiomatic implementations there over ad-hoc copies.

ULTIMATE GOAL: We want to achieve [PROJECT_GOAL]. Consider missing elements and plan accordingly. If an element is missing, search first to confirm it doesn't exist, then if needed author the specification at specs/FILENAME.md. If you create a new element then document the plan to implement it in @IMPLEMENTATION_PLAN.md using a subagent.

---

## Customization Notes

Replace `[PROJECT_GOAL]` with your actual goal, e.g.:
- "a fully functional mood board creation app"
- "a CLI tool for managing docker containers"
- "complete test coverage for all auth flows"

Adjust paths if your source code isn't in `src/`:
- `src/*` → your source directory
- `src/lib/*` → your shared utilities directory

### templates/requirements-interview.md

# Phase 1: Requirements Interview

## Purpose

This template guides the "Talk to Human" phase. Use it to systematically gather requirements BEFORE any implementation.

The goal: Transform vague ideas into clear specs that an autonomous agent can implement.

---

## Trigger Phrases

When human says:
- **"Interview me about system X"** → Start this interview flow
- **"Start planning system X"** → Phase 1 must be complete first; run `./loop.sh plan`
- **"Start building system X"** → Plan must exist; run `./loop.sh build`

---

## Interview Protocol

### How to Conduct the Interview

1. **State the phase clearly:** "Starting Phase 1: Requirements Interview for [system name]"
2. **Work through steps sequentially:** JTBD → Topics → Deep dive each → Write specs
3. **Confirm each step before moving on:** "JTBD captured ✅ — now let's break into topics..."
4. **Show progress against checklist:** Track what's done/remaining out loud
5. **Get explicit approval:** "All specs written. Ready to approve and move to planning?"

### When to Stop Interviewing

Stop when ALL of these are true:
- [ ] JTBD clearly defined
- [ ] All topics pass the "one sentence" scope test
- [ ] Each topic has a spec file in `specs/`
- [ ] Specs include acceptance criteria (testable!)
- [ ] Edge cases documented
- [ ] Dependencies between topics mapped
- [ ] **Human has explicitly approved specs**

### Transition to Phase 2

Say: "Phase 1 complete ✅ — specs approved. Ready to run planning? This will generate IMPLEMENTATION_PLAN.md with prioritized tasks."

If yes → Run `./loop.sh plan` or spawn sub-agent for planning loop.

---

## Interview Flow

### Step 1: Identify the Job to Be Done (JTBD)

Start with outcomes, not features.

**Questions to ask:**
- What problem are we solving?
- Who is the user? What do they need to accomplish?
- How will they know it's working?
- What does success look like?

**Template:**
```markdown
## Job to Be Done

**User:** [Who is this for?]
**Need:** [What outcome do they want?]
**Success criteria:** [How do we know it's working?]
```

---

### Step 2: Break into Topics of Concern

Each topic becomes one spec file. Use the scope test.

**The Scope Test:**
> Can you describe this topic in ONE sentence WITHOUT "and"?

- ✓ "The color extraction system analyzes images to identify dominant colors"
- ✗ "The user system handles authentication, profiles, and billing" → Split into 3 topics

**Questions to ask:**
- What are the major components or aspects?
- Can each be described in one sentence?
- Are there clear boundaries between them?

**Template:**
```markdown
## Topics of Concern

1. **[Topic Name]** — [One sentence description]
2. **[Topic Name]** — [One sentence description]
3. **[Topic Name]** — [One sentence description]
...
```

---

### Step 3: Deep Dive Each Topic

For each topic, gather enough detail to write a spec.

**Questions to ask:**

**Functional:**
- What should it DO?
- What inputs does it take?
- What outputs does it produce?
- What are the key operations?

**Edge Cases:**
- What happens if [X] fails?
- What if the input is empty/invalid/huge?
- Are there rate limits or quotas?
- What are the error states?

**Acceptance Criteria:**
- How do we test this works?
- What's the minimum viable version?
- What would a demo look like?

**Dependencies:**
- What does this need from other topics?
- What does this provide to other topics?
- External services or APIs?

**Template:**
```markdown
## [Topic Name] Deep Dive

### Functionality
- [What it does]
- [Key operations]

### Inputs/Outputs
- Input: [describe]
- Output: [describe]

### Edge Cases
- [ ] [Edge case 1]
- [ ] [Edge case 2]

### Acceptance Criteria
- [ ] [Criterion 1]
- [ ] [Criterion 2]

### Dependencies
- Requires: [list]
- Provides: [list]
```

---

### Step 4: Write the Specs

Create one file per topic in `specs/`.

**Spec Template:**
```markdown
# [Topic Name]

## Overview
[One paragraph describing what this topic covers]

## Requirements

### [Requirement Category]
- [ ] [Specific requirement]
- [ ] [Specific requirement]

### [Requirement Category]
- [ ] [Specific requirement]
- [ ] [Specific requirement]

## Acceptance Criteria
- [ ] [Testable criterion]
- [ ] [Testable criterion]

## Edge Cases
- [ ] [Edge case and expected behavior]
- [ ] [Edge case and expected behavior]

## Dependencies
- **Requires from other topics:** [list]
- **Provides to other topics:** [list]

## Notes
[Any clarifications, constraints, or context]
```

---

## Example: Mood Board App

### JTBD
"Help designers create mood boards quickly from inspiration images"

### Topics Identified

1. **Image Collection** — Users can add images from URLs or uploads
2. **Color Extraction** — System extracts dominant colors from images
3. **Layout System** — Images arranged in customizable grid layouts
4. **Sharing** — Export and share mood boards with others

### Sample Spec: `specs/color-extraction.md`

```markdown
# Color Extraction

## Overview
Analyzes images to extract dominant colors, providing a palette for mood board theming.

## Requirements

### Core Extraction
- [ ] Extract top 5 dominant colors from any image
- [ ] Return colors in hex, RGB, and HSL formats
- [ ] Handle images up to 10MB

### Color Analysis
- [ ] Identify color harmony type (complementary, analogous, etc.)
- [ ] Suggest accessible text colors for each extracted color
- [ ] Calculate contrast ratios

## Acceptance Criteria
- [ ] Given a photo of a sunset, extracts warm orange/red tones
- [ ] Given a forest photo, extracts green/brown earth tones
- [ ] Extraction completes in under 2 seconds for typical images

## Edge Cases
- [ ] Grayscale images → return grayscale palette with note
- [ ] Very small images (<50px) → return error, suggest larger image
- [ ] Animated GIFs → extract from first frame only

## Dependencies
- **Requires:** Image Collection (provides image data)
- **Provides:** Color data to Layout System for theming

## Notes
Consider using k-means clustering or median cut algorithm.
```

---

## Checklist Before Moving to Phase 2

- [ ] JTBD clearly defined
- [ ] All topics pass the "one sentence" scope test
- [ ] Each topic has a spec file in `specs/`
- [ ] Specs include acceptance criteria (testable!)
- [ ] Edge cases documented
- [ ] Dependencies between topics mapped
- [ ] Human has reviewed and approved specs

**Only proceed to Planning (Phase 2) when requirements are solid.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qlifebot-coder",
  "slug": "ralph-loops",
  "displayName": "Ralph Loops",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769936024664,
    "commit": "https://github.com/clawdbot/skills/commit/95021ba43ac21588a8bae3d22eec33eb901f7669"
  },
  "history": []
}
```

### dashboard/lib/cost-calculator.mjs

```
// cost-calculator.mjs
// Calculate token costs based on model

const PRICING = {
  'anthropic/claude-opus-4-5': {
    input: 5.00,   // $ per 1M tokens
    output: 25.00
  },
  'anthropic/claude-sonnet-4-20250514': {
    input: 3.00,   // $ per 1M tokens  
    output: 15.00
  },
  'anthropic/claude-haiku-4-20250321': {
    input: 0.25,   // $ per 1M tokens
    output: 1.25
  }
};

export function calculateCost(usage, model = 'anthropic/claude-sonnet-4-20250514') {
  if (!usage || typeof usage !== 'object') {
    return 0;
  }

  const pricing = PRICING[model];
  if (!pricing) {
    // Default to Sonnet pricing if model not found
    pricing = PRICING['anthropic/claude-sonnet-4-20250514'];
  }

  const inputTokens = usage.input_tokens || usage.prompt_tokens || 0;
  const outputTokens = usage.output_tokens || usage.completion_tokens || 0;

  const inputCost = (inputTokens / 1_000_000) * pricing.input;
  const outputCost = (outputTokens / 1_000_000) * pricing.output;

  return inputCost + outputCost;
}

export function formatCost(cost) {
  if (cost < 0.01) {
    return `$${(cost * 100).toFixed(3)}¢`;
  }
  return `$${cost.toFixed(3)}`;
}

export function getModelShortName(model) {
  if (model?.includes('opus')) return 'Opus';
  if (model?.includes('sonnet')) return 'Sonnet';
  if (model?.includes('haiku')) return 'Haiku';
  return 'Unknown';
}
```

### dashboard/lib/loop-detector.mjs

```
import { exec } from 'child_process';
import { promisify } from 'util';
import fs from 'fs';
import { TranscriptReader } from './transcript-reader.mjs';

const execAsync = promisify(exec);

export class LoopDetector {
  constructor() {
    this.transcriptReader = new TranscriptReader();
  }

  /**
   * Get current sessions from gateway
   * @returns {Object[]} Array of session objects with isRunning status
   */
  async getActiveSessions() {
    try {
      const { stdout } = await execAsync('clawdbot gateway call status --json');
      const status = JSON.parse(stdout);
      
      // sessions is an object with 'recent' array inside
      if (status.sessions?.recent && Array.isArray(status.sessions.recent)) {
        // Add isRunning status based on age
        // Subagents that haven't updated in 60+ seconds are likely finished
        return status.sessions.recent.map(session => ({
          ...session,
          isRunning: this.determineIfRunning(session)
        }));
      }
      
      return [];
    } catch (error) {
      console.error('Failed to get active sessions:', error);
      return [];
    }
  }

  /**
   * Determine if a session is actually running vs just recent
   * @param {Object} session - Session object with age field
   * @returns {boolean} True if likely still running
   */
  determineIfRunning(session) {
    // Main sessions and cron sessions persist - they're "active" contexts
    if (!session.key?.includes('subagent')) {
      return true;
    }
    
    // Subagent sessions: check age (ms since last update)
    // If > 60 seconds since last update, probably finished
    const STALE_THRESHOLD_MS = 60000; // 60 seconds
    return session.age < STALE_THRESHOLD_MS;
  }

  /**
   * Filter sessions to only subagent sessions
   * @param {Object[]} sessions - All sessions
   * @returns {Object[]} Filtered subagent sessions
   */
  filterSubagentSessions(sessions) {
    return sessions.filter(session => 
      session.key && session.key.includes('subagent')
    );
  }

  /**
   * Detect loop patterns in session labels
   * @param {Object[]} sessions - Sessions to analyze
   * @returns {Object[]} Sessions with loop analysis
   */
  detectLoopPatterns(sessions) {
    const labelCounts = {};
    const sessionsByLabel = {};

    // Group sessions by label
    sessions.forEach(session => {
      const label = session.label || 'unlabeled';
      if (!sessionsByLabel[label]) {
        sessionsByLabel[label] = [];
        labelCounts[label] = 0;
      }
      sessionsByLabel[label].push(session);
      labelCounts[label]++;
    });

    // Mark sessions with potential loops
    const analyzed = sessions.map(session => {
      const label = session.label || 'unlabeled';
      const count = labelCounts[label];
      const siblings = sessionsByLabel[label].filter(s => s.key !== session.key);
      
      return {
        ...session,
        loopAnalysis: {
          isLoop: count > 1,
          loopCount: count,
          siblings: siblings.map(s => ({ key: s.key, startTime: s.startTime })),
          pattern: this.categorizeLoopPattern(label, count)
        }
      };
    });

    return analyzed;
  }

  /**
   * Categorize the type of loop based on label and count
   * @param {string} label - Session label
   * @param {number} count - Number of sessions with this label
   * @returns {string} Loop category
   */
  categorizeLoopPattern(label, count) {
    if (count === 1) return 'single';
    if (count <= 3) return 'minor-repeat';
    if (count <= 10) return 'moderate-loop';
    return 'severe-loop';
  }

  /**
   * Get transcript data for a session if available
   * @param {Object} session - Session object
   * @returns {Object|null} Transcript data or null
   */
  async getSessionTranscript(session) {
    // Extract session ID from session key
    const sessionId = this.extractSessionId(session.key);
    if (!sessionId) return null;

    return await this.transcriptReader.readTranscript(sessionId);
  }

  /**
   * Extract session ID from session key
   * @param {string} sessionKey - Full session key
   * @returns {string|null} Session ID or null
   */
  extractSessionId(sessionKey) {
    // Session keys look like: agent:main:subagent:2814a53c-d535-45c9-b92d-33ff0840284b
    // We want the UUID part at the end
    const parts = sessionKey.split(':');
    const uuid = parts[parts.length - 1];
    
    // Validate it looks like a UUID
    const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
    if (uuidRegex.test(uuid)) {
      return uuid;
    }
    
    return null;
  }

  /**
   * Get comprehensive loop analysis
   * @returns {Object} Complete analysis of all loops
   */
  async getLoopAnalysis() {
    const activeSessions = await this.getActiveSessions();
    const subagentSessions = this.filterSubagentSessions(activeSessions);
    const analyzed = this.detectLoopPatterns(subagentSessions);

    // Enrich with transcript data
    const enriched = await Promise.all(
      analyzed.map(async (session) => {
        const transcript = await this.getSessionTranscript(session);
        const metadata = transcript ? {
          messageCount: transcript.messages.length,
          totalTokens: transcript.usage.totalTokens,
          thinkingBlocks: transcript.thinking.length
        } : null;

        return {
          ...session,
          transcript: metadata,
          hasTranscript: !!transcript
        };
      })
    );

    // Calculate summary statistics
    const runningSessions = enriched.filter(s => s.isRunning);
    const stats = {
      totalSessions: activeSessions.length,
      subagentSessions: subagentSessions.length,
      runningSessions: runningSessions.length,
      historicalSessions: subagentSessions.length - runningSessions.length,
      loopingSessions: runningSessions.filter(s => s.loopAnalysis.isLoop).length,
      severeLoops: runningSessions.filter(s => s.loopAnalysis.pattern === 'severe-loop').length,
      moderateLoops: runningSessions.filter(s => s.loopAnalysis.pattern === 'moderate-loop').length
    };

    return {
      sessions: enriched,
      stats
    };
  }

  /**
   * Kill a session using gateway API
   * @param {string} sessionKey - Session key to kill
   * @returns {Object} Result of kill operation
   */
  async killSession(sessionKey) {
    try {
      const command = `clawdbot gateway call chat.abort --params '{"sessionKey":"${sessionKey}"}'`;
      const { stdout, stderr } = await execAsync(command);
      
      return {
        success: true,
        output: stdout,
        error: stderr
      };
    } catch (error) {
      return {
        success: false,
        error: error.message
      };
    }
  }

  /**
   * Get all available sessions (both active and with transcripts)
   * @returns {Object[]} Combined list of sessions
   */
  async getAllSessions() {
    const activeSessions = await this.getActiveSessions();
    const availableTranscripts = this.transcriptReader.getAvailableTranscripts();
    
    const sessionMap = new Map();
    
    // Add active sessions (isRunning comes from getActiveSessions)
    activeSessions.forEach(session => {
      const sessionId = this.extractSessionId(session.key) || session.sessionId;
      sessionMap.set(session.key, {
        ...session,
        sessionId,
        isActive: session.isRunning,
        hasTranscript: sessionId ? this.transcriptReader.hasTranscript(sessionId) : false
      });
    });

    // Add ALL transcript sessions (not just ones with sessionKey in file)
    for (const sessionId of availableTranscripts) {
      // Skip if already in map (matched by sessionId)
      const existingBySessionId = Array.from(sessionMap.values()).find(s => s.sessionId === sessionId);
      if (existingBySessionId) continue;
      
      const metadata = this.transcriptReader.getTranscriptMetadata(sessionId);
      if (metadata) {
        // Create a synthetic key if none in file
        const key = metadata.sessionKey || `historical:${sessionId}`;
        if (!sessionMap.has(key)) {
          sessionMap.set(key, {
            key,
            sessionId,
            label: metadata.label || this.inferLabelFromTranscript(sessionId),
            isActive: false,
            hasTranscript: true,
            lineCount: metadata.lineCount,
            fileSize: metadata.fileSize,
            startTime: metadata.lastModified,
            endTime: metadata.lastModified
          });
        }
      }
    }

    // Return ALL sessions, not filtered
    const allSessions = Array.from(sessionMap.values());
    return this.detectLoopPatterns(allSessions);
  }

  /**
   * Try to infer a label from transcript content
   * @param {string} sessionId - Session ID
   * @returns {string|null} Inferred label or null
   */
  inferLabelFromTranscript(sessionId) {
    try {
      const filePath = `${process.env.HOME}/.clawdbot/agents/main/sessions/${sessionId}.jsonl`;
      if (!fs.existsSync(filePath)) return null;
      
      const content = fs.readFileSync(filePath, 'utf8');
      const lines = content.split('\n').slice(0, 20); // Check first 20 lines
      
      for (const line of lines) {
        try {
          const entry = JSON.parse(line);
          // Look for label in various places
          if (entry.label) return entry.label;
          if (entry.data?.label) return entry.data.label;
          // Look for spawn task text
          if (entry.message?.content && typeof entry.message.content === 'string') {
            const match = entry.message.content.match(/task[:\s]+["']?([^"'\n]+)/i);
            if (match) return match[1].slice(0, 50);
          }
        } catch {}
      }
    } catch {}
    return null;
  }
}
```

### dashboard/lib/ralph-reader.mjs

```
import fs from 'fs';
import path from 'path';
import { execSync } from 'child_process';

const TEMP_DIR = '/tmp';
const ARCHIVE_DIR = path.join(process.env.HOME, 'clawd', 'logs', 'ralph-archive');

export class RalphReader {
  /**
   * Get all active Ralph loops (from /tmp/ralph-*.json)
   */
  getActiveLoops() {
    const loops = [];
    
    try {
      const files = fs.readdirSync(TEMP_DIR)
        .filter(f => f.startsWith('ralph-') && f.endsWith('.json') && !f.includes('-done'));
      
      for (const file of files) {
        try {
          const filePath = path.join(TEMP_DIR, file);
          const content = fs.readFileSync(filePath, 'utf8');
          const state = JSON.parse(content);
          const stats = fs.statSync(filePath);
          
          // Check if there's a done file
          const doneFile = filePath.replace('.json', '-done.txt');
          const isDone = fs.existsSync(doneFile) && 
                         fs.readFileSync(doneFile, 'utf8').includes('RALPH_DONE');
          
          // Check for errors in history
          const hasErrors = (state.history || []).some(h => h.error);
          const totalTokens = (state.history || []).reduce((sum, h) => sum + (h.tokens || 0), 0);
          const totalDurationMs = (state.history || []).reduce((sum, h) => sum + (h.durationMs || 0), 0);
          
          // Determine true success: done=true, no errors, and actually did work
          const isSuccess = state.done === true && !hasErrors && totalTokens > 0;
          
          loops.push({
            id: file.replace('.json', ''),
            stateFile: filePath,
            status: isDone ? 'completed' : 'running',
            iteration: state.runningIteration || state.iteration || 0,  // Show running iter if in progress
            maxIterations: state.maxIterations,
            started: state.started,
            sessionId: state.sessionId,
            name: state.name || null,
            history: state.history || [],
            done: state.done || isDone,
            timeUp: state.timeUp,
            maxedOut: state.maxedOut,
            lastModified: stats.mtime,
            hasErrors,
            isSuccess,
            // Calculate totals
            totalTokens,
            totalCost: (state.history || []).reduce((sum, h) => sum + (h.cost || 0), 0),
            totalDurationMs
          });
        } catch (e) {
          console.error(`Error reading ${file}:`, e.message);
        }
      }
    } catch (e) {
      console.error('Error scanning temp dir:', e.message);
    }
    
    return loops.sort((a, b) => new Date(b.started) - new Date(a.started));
  }

  /**
   * Get archived Ralph loops (from ~/clawd/logs/ralph-archive/)
   */
  getArchivedLoops() {
    const loops = [];
    
    if (!fs.existsSync(ARCHIVE_DIR)) {
      return loops;
    }
    
    try {
      const files = fs.readdirSync(ARCHIVE_DIR)
        .filter(f => f.endsWith('.json'));
      
      for (const file of files) {
        try {
          const filePath = path.join(ARCHIVE_DIR, file);
          const content = fs.readFileSync(filePath, 'utf8');
          const state = JSON.parse(content);
          const stats = fs.statSync(filePath);
          
          // Determine status from filename
          let status = 'completed';
          if (file.includes('-maxed')) status = 'maxed';
          if (file.includes('-stopped')) status = 'stopped';
          // -done files are also 'completed' (unified status)
          
          // Check for errors in history
          const hasErrors = (state.history || []).some(h => h.error);
          const totalTokens = (state.history || []).reduce((sum, h) => sum + (h.tokens || 0), 0);
          const totalDurationMs = (state.history || []).reduce((sum, h) => sum + (h.durationMs || 0), 0);
          
          // Determine true success: done=true, no errors, and actually did work
          const isSuccess = state.done === true && !hasErrors && totalTokens > 0;
          
          loops.push({
            id: file.replace('.json', ''),
            archiveFile: filePath,
            status,
            iteration: state.iteration || 0,
            started: state.started,
            completedAt: state.completedAt,
            sessionId: state.sessionId,
            name: state.name || null,
            history: state.history || [],
            done: state.done,
            timeUp: state.timeUp,
            maxedOut: state.maxedOut,
            lastModified: stats.mtime,
            hasErrors,
            isSuccess,
            // Calculate totals
            totalTokens,
            totalCost: (state.history || []).reduce((sum, h) => sum + (h.cost || 0), 0),
            totalDurationMs
          });
        } catch (e) {
          console.error(`Error reading archive ${file}:`, e.message);
        }
      }
    } catch (e) {
      console.error('Error scanning archive dir:', e.message);
    }
    
    return loops.sort((a, b) => new Date(b.started) - new Date(a.started));
  }

  /**
   * Get all loops (active + archived)
   */
  getAllLoops() {
    const active = this.getActiveLoops();
    const archived = this.getArchivedLoops();
    
    return {
      active,
      archived,
      stats: {
        activeCount: active.length,
        runningCount: active.filter(l => l.status === 'running').length,
        archivedCount: archived.length,
        totalIterations: [...active, ...archived].reduce((sum, l) => sum + l.iteration, 0),
        totalTokens: [...active, ...archived].reduce((sum, l) => sum + l.totalTokens, 0)
      }
    };
  }

  /**
   * Get a single loop by ID
   */
  getLoop(loopId) {
    // Check active first
    const active = this.getActiveLoops().find(l => l.id === loopId);
    if (active) return active;
    
    // Check archived
    const archived = this.getArchivedLoops().find(l => l.id === loopId);
    return archived || null;
  }

  /**
   * Kill an active loop
   */
  killLoop(loopId) {
    const loop = this.getActiveLoops().find(l => l.id === loopId);
    if (!loop) {
      return { success: false, error: 'Loop not found or not active' };
    }
    
    try {
      const killed = [];
      
      // Get sessionId from state file
      const stateContent = fs.readFileSync(loop.stateFile, 'utf8');
      const state = JSON.parse(stateContent);
      const sessionId = state.sessionId;
      
      // Extract the unique hash from loopId (last 4 chars before .json)
      // e.g., ralph-20260201073653-8647 -> 8647
      const hashMatch = loopId.match(/-([a-f0-9]{4})$/);
      const hash = hashMatch ? hashMatch[1] : null;
      
      // Kill strategies - try multiple patterns
      const patterns = [
        sessionId,                    // ralph-c0528647
        hash,                         // 8647 (appears in done file path)
        loopId,                       // full loop ID
      ].filter(Boolean);
      
      for (const pattern of patterns) {
        try {
          const result = execSync(`pgrep -f "${pattern}" 2>/dev/null || true`, { encoding: 'utf8' });
          const pids = result.trim().split('\n').filter(p => p && !killed.includes(p));
          for (const pid of pids) {
            try {
              execSync(`kill ${pid} 2>/dev/null`);
              killed.push(pid);
            } catch (e) {}
          }
        } catch (e) {}
      }
      
      // Also try pkill for good measure
      if (sessionId) {
        try { execSync(`pkill -f "${sessionId}" 2>/dev/null || true`); } catch (e) {}
      }
      
      // Write done signal
      const doneFile = loop.stateFile.replace('.json', '-done.txt');
      fs.writeFileSync(doneFile, 'RALPH_DONE\nKilled by dashboard');
      
      // Keep state file for history - it will show as 'completed' now
      
      if (killed.length > 0) {
        return { success: true, message: `Killed ${killed.length} process(es)` };
      } else {
        return { success: true, message: 'Stop signal written, state file removed' };
      }
    } catch (e) {
      return { success: false, error: e.message };
    }
  }

  /**
   * Get iteration history for a loop
   */
  getLoopHistory(loopId) {
    const loop = this.getLoop(loopId);
    if (!loop) return null;
    
    return {
      loopId,
      iterations: loop.history,
      summary: {
        total: loop.history.length,
        avgDurationMs: loop.history.length > 0 
          ? loop.totalDurationMs / loop.history.length 
          : 0,
        avgTokens: loop.history.length > 0
          ? loop.totalTokens / loop.history.length
          : 0
      }
    };
  }
}
```

### dashboard/lib/transcript-reader.mjs

```
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { calculateCost } from './cost-calculator.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SESSIONS_DIR = path.join(process.env.HOME, '.clawdbot', 'agents', 'main', 'sessions');

// Helper function exports for loop-detector
export async function readTranscript(filePath) {
  if (!fs.existsSync(filePath)) return null;
  
  const content = fs.readFileSync(filePath, 'utf8');
  const lines = content.trim().split('\n').filter(line => line.trim());
  const messages = [];
  
  for (const line of lines) {
    try {
      messages.push(JSON.parse(line));
    } catch (e) {
      // skip invalid lines
    }
  }
  return messages;
}

export async function getTranscriptStats(filePath) {
  const messages = await readTranscript(filePath);
  if (!messages || messages.length === 0) return null;
  
  let tokensIn = 0, tokensOut = 0, cost = 0;
  let model = null;
  let startedAt = null, endedAt = null;
  
  for (const entry of messages) {
    const msg = entry.message || entry;
    
    // Get timestamps
    if (entry.timestamp && !startedAt) startedAt = entry.timestamp;
    if (entry.timestamp) endedAt = entry.timestamp;
    
    // Get model
    if (msg.model && !model) model = msg.model;
    
    // Get usage
    if (msg.usage) {
      const u = msg.usage;
      tokensIn += u.input || u.input_tokens || 0;
      tokensOut += u.output || u.output_tokens || 0;
      if (u.cost?.total) {
        cost += u.cost.total;
      }
    }
  }
  
  return {
    messageCount: messages.length,
    tokensIn,
    tokensOut,
    totalTokens: tokensIn + tokensOut,
    cost,
    model,
    startedAt,
    endedAt
  };
}

export class TranscriptReader {
  constructor() {
    this.sessionsDir = path.join(process.env.HOME, '.clawdbot', 'agents', 'main', 'sessions');
  }

  /**
   * Read and parse a transcript file
   * @param {string} sessionId - Session ID to read
   * @returns {Object} Parsed transcript with messages, usage, thinking blocks
   */
  async readTranscript(sessionId) {
    const filePath = path.join(this.sessionsDir, `${sessionId}.jsonl`);
    
    if (!fs.existsSync(filePath)) {
      return null;
    }

    const content = fs.readFileSync(filePath, 'utf8');
    const lines = content.trim().split('\n').filter(line => line.trim());
    
    const transcript = {
      sessionId,
      messages: [],
      usage: { totalTokens: 0, inputTokens: 0, outputTokens: 0 },
      thinking: [],
      rawLines: lines.length
    };

    for (const line of lines) {
      try {
        const entry = JSON.parse(line);
        
        // Extract messages
        if (entry.type === 'message' || entry.message) {
          transcript.messages.push({
            timestamp: entry.timestamp || entry.time,
            role: entry.role || 'unknown',
            content: entry.content || entry.message || '',
            type: entry.type || 'message'
          });
        }

        // Extract usage data
        if (entry.usage) {
          transcript.usage.totalTokens += entry.usage.total_tokens || 0;
          transcript.usage.inputTokens += entry.usage.input_tokens || 0;
          transcript.usage.outputTokens += entry.usage.output_tokens || 0;
        }

        // Extract thinking blocks
        if (entry.type === 'thinking' || entry.thinking) {
          transcript.thinking.push({
            timestamp: entry.timestamp || entry.time,
            content: entry.thinking || entry.content || '',
            duration: entry.duration
          });
        }

        // Track session metadata
        if (entry.sessionKey && !transcript.sessionKey) {
          transcript.sessionKey = entry.sessionKey;
        }
        if (entry.label && !transcript.label) {
          transcript.label = entry.label;
        }

      } catch (error) {
        console.warn(`Failed to parse line in ${sessionId}:`, line);
      }
    }

    return transcript;
  }

  /**
   * Get list of all available transcript files
   * @returns {string[]} Array of session IDs
   */
  getAvailableTranscripts() {
    if (!fs.existsSync(this.sessionsDir)) {
      return [];
    }

    return fs.readdirSync(this.sessionsDir)
      .filter(file => file.endsWith('.jsonl'))
      .map(file => file.replace('.jsonl', ''));
  }

  /**
   * Check if a transcript exists for a session
   * @param {string} sessionId - Session ID to check
   * @returns {boolean}
   */
  hasTranscript(sessionId) {
    const filePath = path.join(this.sessionsDir, `${sessionId}.jsonl`);
    return fs.existsSync(filePath);
  }

  /**
   * Get basic transcript metadata without parsing full content
   * @param {string} sessionId - Session ID to check
   * @returns {Object|null} Basic metadata or null if not found
   */
  getTranscriptMetadata(sessionId) {
    const filePath = path.join(this.sessionsDir, `${sessionId}.jsonl`);
    
    if (!fs.existsSync(filePath)) {
      return null;
    }

    const stats = fs.statSync(filePath);
    const content = fs.readFileSync(filePath, 'utf8');
    const lines = content.trim().split('\n').filter(line => line.trim());
    
    // Try to extract session key and label from first few lines
    let sessionKey = null;
    let label = null;
    
    for (let i = 0; i < Math.min(5, lines.length); i++) {
      try {
        const entry = JSON.parse(lines[i]);
        if (entry.sessionKey && !sessionKey) sessionKey = entry.sessionKey;
        if (entry.label && !label) label = entry.label;
        if (sessionKey && label) break;
      } catch (error) {
        // Ignore parse errors for metadata
      }
    }

    return {
      sessionId,
      sessionKey,
      label,
      lineCount: lines.length,
      fileSize: stats.size,
      lastModified: stats.mtime
    };
  }
}
```

### dashboard/package.json

```json
{
  "name": "q-dashboard",
  "version": "1.0.0",
  "description": "Dashboard for monitoring Ralph loops",
  "main": "server.mjs",
  "type": "module",
  "scripts": {
    "start": "node server.mjs",
    "dev": "node --watch server.mjs",
    "test": "node test/run-tests.mjs"
  },
  "dependencies": {
    "express": "^4.18.2",
    "cors": "^2.8.5"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### dashboard/public/dashboard.js

```javascript
// Q Dashboard - Frontend Logic

class QDashboard {
    constructor() {
        this.autoRefreshEnabled = true;
        this.refreshInterval = 10000; // 10 seconds
        this.refreshTimer = null;
        this.currentSessionToKill = null;
        
        this.initializeElements();
        this.setupEventListeners();
        this.startAutoRefresh();
        this.loadData();
    }

    initializeElements() {
        // Stats elements
        this.statsElements = {
            totalSessions: document.getElementById('totalSessions'),
            activeLoops: document.getElementById('activeLoops'),
            severeLoops: document.getElementById('severeLoops'),
            lastUpdated: document.getElementById('lastUpdated')
        };

        // Table elements
        this.activeLoopsBody = document.getElementById('activeLoopsBody');
        this.historicalLoopsBody = document.getElementById('historicalLoopsBody');

        // Control elements
        this.refreshBtn = document.getElementById('refreshBtn');
        this.toggleAutoRefreshBtn = document.getElementById('toggleAutoRefresh');
        this.autoRefreshStatus = document.getElementById('autoRefreshStatus');

        // Modal elements
        this.transcriptModal = document.getElementById('transcriptModal');
        this.modalTitle = document.getElementById('modalTitle');
        this.modalBody = document.getElementById('modalBody');
        this.closeModal = document.getElementById('closeModal');

        // Kill modal elements
        this.killModal = document.getElementById('killModal');
        this.killSessionLabel = document.getElementById('killSessionLabel');
        this.killSessionKey = document.getElementById('killSessionKey');
        this.confirmKill = document.getElementById('confirmKill');
        this.cancelKill = document.getElementById('cancelKill');
        this.closeKillModal = document.getElementById('closeKillModal');
    }

    setupEventListeners() {
        // Control buttons
        this.refreshBtn.addEventListener('click', () => this.loadData());
        this.toggleAutoRefreshBtn.addEventListener('click', () => this.toggleAutoRefresh());

        // Modal controls
        this.closeModal.addEventListener('click', () => this.hideTranscriptModal());
        this.closeKillModal.addEventListener('click', () => this.hideKillModal());
        this.cancelKill.addEventListener('click', () => this.hideKillModal());
        this.confirmKill.addEventListener('click', () => this.executeKill());

        // Close modals on background click
        this.transcriptModal.addEventListener('click', (e) => {
            if (e.target === this.transcriptModal) {
                this.hideTranscriptModal();
            }
        });

        this.killModal.addEventListener('click', (e) => {
            if (e.target === this.killModal) {
                this.hideKillModal();
            }
        });

        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                this.hideTranscriptModal();
                this.hideKillModal();
            }
            if (e.key === 'r' && (e.ctrlKey || e.metaKey)) {
                e.preventDefault();
                this.loadData();
            }
        });
    }

    async loadData() {
        try {
            this.setLoading(true);
            
            // Load both active loops and stats
            const [loopsResponse, statsResponse] = await Promise.all([
                fetch('/api/loops/all'),
                fetch('/api/stats')
            ]);

            if (!loopsResponse.ok || !statsResponse.ok) {
                throw new Error('Failed to fetch data');
            }

            const loopsData = await loopsResponse.json();
            const statsData = await statsResponse.json();

            if (loopsData.success && statsData.success) {
                this.updateStats(statsData.data);
                this.updateTables(loopsData.data.sessions);
                this.updateLastUpdated();
            } else {
                throw new Error('API returned error');
            }

        } catch (error) {
            console.error('Error loading data:', error);
            this.showError('Failed to load data. Check console for details.');
        } finally {
            this.setLoading(false);
        }
    }

    updateStats(stats) {
        this.statsElements.totalSessions.textContent = stats.totalSessions || 0;
        this.statsElements.activeLoops.textContent = stats.loopingSessions || 0;
        this.statsElements.severeLoops.textContent = stats.loopsByPattern?.severe || 0;
    }

    updateTables(sessions) {
        const activeSessions = sessions.filter(s => s.isActive);
        const historicalSessions = sessions.filter(s => !s.isActive);

        this.renderSessionTable(this.activeLoopsBody, activeSessions, true);
        this.renderSessionTable(this.historicalLoopsBody, historicalSessions, false);
    }

    renderSessionTable(tbody, sessions, isActive) {
        if (sessions.length === 0) {
            tbody.innerHTML = `
                <tr class="empty-state">
                    <td colspan="7">${isActive ? 'No active sessions' : 'No historical sessions'}</td>
                </tr>
            `;
            return;
        }

        // Sort sessions - loops first, then by start time
        sessions.sort((a, b) => {
            if (a.loopAnalysis?.isLoop && !b.loopAnalysis?.isLoop) return -1;
            if (!a.loopAnalysis?.isLoop && b.loopAnalysis?.isLoop) return 1;
            return new Date(b.startTime || 0) - new Date(a.startTime || 0);
        });

        tbody.innerHTML = sessions.map(session => this.renderSessionRow(session, isActive)).join('');

        // Add click handlers for transcript viewing
        tbody.querySelectorAll('.clickable').forEach((row, index) => {
            row.addEventListener('click', () => this.showTranscript(sessions[index]));
        });

        // Add click handlers for kill buttons
        tbody.querySelectorAll('.kill-btn').forEach((btn, index) => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                this.showKillModal(sessions[index]);
            });
        });
    }

    renderSessionRow(session, isActive) {
        const status = this.getSessionStatus(session);
        const pattern = session.loopAnalysis?.pattern || 'single';
        const duration = this.formatDuration(session.startTime, session.endTime);
        const sessionKeyShort = this.truncateSessionKey(session.key);

        return `
            <tr class="${session.hasTranscript ? 'clickable' : ''}">
                <td><span class="status-badge ${status.class}">${status.text}</span></td>
                <td>${this.escapeHtml(session.label || 'Unlabeled')}</td>
                <td><span class="session-key" title="${this.escapeHtml(session.key)}">${sessionKeyShort}</span></td>
                <td>${session.loopAnalysis?.loopCount || 1}</td>
                <td><span class="pattern-badge pattern-${pattern}">${this.formatPattern(pattern)}</span></td>
                <td>${duration}</td>
                <td>
                    <div class="action-buttons">
                        ${session.hasTranscript ? 
                            `<button class="btn btn-secondary btn-small" onclick="event.stopPropagation();">📋 View</button>` : 
                            ''
                        }
                        ${isActive ? 
                            `<button class="btn btn-danger btn-small kill-btn">🔥 Kill</button>` : 
                            ''
                        }
                    </div>
                </td>
            </tr>
        `;
    }

    getSessionStatus(session) {
        if (session.isActive) {
            if (session.loopAnalysis?.isLoop) {
                return { class: 'status-loop', text: '🔄 Loop' };
            }
            return { class: 'status-running', text: '▶️ Running' };
        }
        return { class: 'status-complete', text: '✅ Complete' };
    }

    formatPattern(pattern) {
        const patterns = {
            'single': 'Single',
            'minor-repeat': 'Minor',
            'moderate-loop': 'Moderate',
            'severe-loop': 'Severe'
        };
        return patterns[pattern] || pattern;
    }

    formatDuration(startTime, endTime) {
        if (!startTime) return '-';
        
        const start = new Date(startTime);
        const end = endTime ? new Date(endTime) : new Date();
        const diffMs = end - start;
        
        if (diffMs < 60000) return '< 1m';
        if (diffMs < 3600000) return `${Math.floor(diffMs / 60000)}m`;
        if (diffMs < 86400000) return `${Math.floor(diffMs / 3600000)}h ${Math.floor((diffMs % 3600000) / 60000)}m`;
        return `${Math.floor(diffMs / 86400000)}d`;
    }

    truncateSessionKey(key) {
        if (!key) return '-';
        const parts = key.split(':');
        const uuid = parts[parts.length - 1];
        return uuid ? uuid.substring(0, 8) + '...' : key.substring(0, 12) + '...';
    }

    async showTranscript(session) {
        if (!session.hasTranscript) return;

        this.modalTitle.textContent = `📋 ${session.label || 'Unlabeled'} - Transcript`;
        this.modalBody.innerHTML = '<div class="loading">Loading transcript...</div>';
        this.showTranscriptModal();

        try {
            const response = await fetch(`/api/loops/${encodeURIComponent(session.key)}/transcript`);
            const data = await response.json();

            if (data.success) {
                this.renderTranscript(data.data);
            } else {
                throw new Error(data.error || 'Failed to load transcript');
            }
        } catch (error) {
            console.error('Error loading transcript:', error);
            this.modalBody.innerHTML = '<div class="error">Failed to load transcript</div>';
        }
    }

    renderTranscript(transcript) {
        const messages = transcript.messages || [];
        const thinking = transcript.thinking || [];
        
        // Combine and sort by timestamp
        const entries = [
            ...messages.map(m => ({ ...m, type: 'message' })),
            ...thinking.map(t => ({ ...t, type: 'thinking' }))
        ].sort((a, b) => new Date(a.timestamp || 0) - new Date(b.timestamp || 0));

        if (entries.length === 0) {
            this.modalBody.innerHTML = '<div class="empty-state">No transcript data available</div>';
            return;
        }

        const transcriptHtml = entries.map(entry => {
            const timestamp = this.formatTimestamp(entry.timestamp);
            const isThinking = entry.type === 'thinking';
            
            return `
                <div class="transcript-entry ${isThinking ? 'transcript-thinking' : ''}">
                    <div class="transcript-meta">
                        <span class="transcript-role">${isThinking ? '🧠 Thinking' : (entry.role || 'Unknown')}</span>
                        <span class="transcript-timestamp">${timestamp}</span>
                    </div>
                    <div class="transcript-content">${this.escapeHtml(entry.content || '')}</div>
                </div>
            `;
        }).join('');

        this.modalBody.innerHTML = `
            <div class="transcript-summary">
                <p><strong>Messages:</strong> ${transcript.messages?.length || 0}</p>
                <p><strong>Thinking Blocks:</strong> ${transcript.thinking?.length || 0}</p>
                <p><strong>Total Tokens:</strong> ${transcript.usage?.totalTokens || 0}</p>
            </div>
            <hr style="margin: 20px 0; border: 1px solid #1e293b;">
            ${transcriptHtml}
        `;
    }

    showKillModal(session) {
        this.currentSessionToKill = session;
        this.killSessionLabel.textContent = session.label || 'Unlabeled';
        this.killSessionKey.textContent = session.key;
        this.showKillModalElement();
    }

    async executeKill() {
        if (!this.currentSessionToKill) return;

        try {
            this.confirmKill.disabled = true;
            this.confirmKill.textContent = '🔄 Killing...';

            const response = await fetch(`/api/loops/${encodeURIComponent(this.currentSessionToKill.key)}/kill`, {
                method: 'POST'
            });

            const data = await response.json();

            if (data.success) {
                this.hideKillModal();
                this.loadData(); // Refresh the data
                this.showSuccess('Session killed successfully');
            } else {
                throw new Error(data.error || 'Failed to kill session');
            }
        } catch (error) {
            console.error('Error killing session:', error);
            this.showError('Failed to kill session: ' + error.message);
        } finally {
            this.confirmKill.disabled = false;
            this.confirmKill.textContent = '🔥 Kill Session';
            this.currentSessionToKill = null;
        }
    }

    // Auto-refresh functionality
    toggleAutoRefresh() {
        this.autoRefreshEnabled = !this.autoRefreshEnabled;
        
        if (this.autoRefreshEnabled) {
            this.startAutoRefresh();
            this.toggleAutoRefreshBtn.textContent = '⏸️ Pause Auto-Refresh';
            this.autoRefreshStatus.textContent = `Auto-refresh: ON (${this.refreshInterval / 1000}s)`;
        } else {
            this.stopAutoRefresh();
            this.toggleAutoRefreshBtn.textContent = '▶️ Start Auto-Refresh';
            this.autoRefreshStatus.textContent = 'Auto-refresh: OFF';
        }
    }

    startAutoRefresh() {
        if (!this.autoRefreshEnabled) return;
        
        this.stopAutoRefresh();
        this.refreshTimer = setInterval(() => {
            this.loadData();
        }, this.refreshInterval);
    }

    stopAutoRefresh() {
        if (this.refreshTimer) {
            clearInterval(this.refreshTimer);
            this.refreshTimer = null;
        }
    }

    // Modal management
    showTranscriptModal() {
        this.transcriptModal.classList.add('show');
    }

    hideTranscriptModal() {
        this.transcriptModal.classList.remove('show');
    }

    showKillModalElement() {
        this.killModal.classList.add('show');
    }

    hideKillModal() {
        this.killModal.classList.remove('show');
        this.currentSessionToKill = null;
    }

    // Utility functions
    updateLastUpdated() {
        const now = new Date();
        this.statsElements.lastUpdated.textContent = now.toLocaleTimeString();
    }

    formatTimestamp(timestamp) {
        if (!timestamp) return '-';
        return new Date(timestamp).toLocaleTimeString();
    }

    setLoading(loading) {
        this.refreshBtn.disabled = loading;
        this.refreshBtn.textContent = loading ? '🔄 Loading...' : '🔄 Refresh Now';
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    showError(message) {
        // Simple error notification - could be enhanced with a proper toast system
        console.error(message);
        alert('Error: ' + message);
    }

    showSuccess(message) {
        // Simple success notification - could be enhanced with a proper toast system
        console.log(message);
    }
}

// Initialize the dashboard when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new QDashboard();
});
```

### dashboard/public/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Q Dashboard - Ralph Loop Monitor</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: #1a1a2e;
      color: #eee;
      min-height: 100vh;
      padding: 20px;
    }
    
    .container {
      max-width: 1200px;
      margin: 0 auto;
    }
    
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 30px;
      padding-bottom: 20px;
      border-bottom: 1px solid #333;
    }
    
    h1 {
      color: #f59e0b;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    
    .stats {
      display: flex;
      gap: 20px;
    }
    
    .stat {
      background: #252540;
      padding: 10px 20px;
      border-radius: 8px;
      text-align: center;
    }
    
    .stat-value {
      font-size: 24px;
      font-weight: bold;
      color: #f59e0b;
    }
    
    .stat-label {
      font-size: 12px;
      color: #888;
    }
    
    section {
      margin-bottom: 30px;
    }
    
    h2 {
      color: #f59e0b;
      margin-bottom: 15px;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    
    .loop-grid {
      display: grid;
      gap: 15px;
    }
    
    .loop-card {
      background: #252540;
      border-radius: 12px;
      padding: 20px;
      border: 1px solid #333;
      transition: all 0.2s;
    }
    
    .loop-card:hover {
      border-color: #f59e0b;
    }
    
    .loop-card.running {
      border-left: 4px solid #f59e0b;
    }
    
    .loop-card.success {
      border-left: 4px solid #22c55e;
    }
    
    .loop-card.failed {
      border-left: 4px solid #ef4444;
    }
    
    .loop-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 15px;
    }
    
    .loop-id {
      font-family: monospace;
      font-size: 14px;
      color: #888;
    }
    
    .loop-status {
      padding: 4px 12px;
      border-radius: 20px;
      font-size: 12px;
      font-weight: bold;
      text-transform: uppercase;
    }
    
    .loop-status.running {
      background: #22c55e33;
      color: #22c55e;
    }
    
    .loop-status.completed, .loop-status.done {
      background: #3b82f633;
      color: #3b82f6;
    }
    
    .loop-status.maxed {
      background: #eab30833;
      color: #eab308;
    }
    
    .loop-status.stopped {
      background: #ef444433;
      color: #ef4444;
    }
    
    .loop-metrics {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 15px;
      margin-bottom: 15px;
    }
    
    .metric {
      text-align: center;
    }
    
    .metric-value {
      font-size: 20px;
      font-weight: bold;
      color: #fff;
    }
    
    .metric-label {
      font-size: 11px;
      color: #666;
      text-transform: uppercase;
    }
    
    .loop-actions {
      display: flex;
      gap: 10px;
      margin-top: 15px;
      padding-top: 15px;
      border-top: 1px solid #333;
    }
    
    button {
      padding: 8px 16px;
      border-radius: 6px;
      border: none;
      cursor: pointer;
      font-size: 13px;
      transition: all 0.2s;
    }
    
    .btn-kill {
      background: #ef4444;
      color: white;
    }
    
    .btn-kill:hover {
      background: #dc2626;
    }
    
    .btn-view {
      background: #3b82f6;
      color: white;
    }
    
    .btn-view:hover {
      background: #2563eb;
    }
    
    .empty-state {
      text-align: center;
      padding: 40px;
      color: #666;
    }
    
    .empty-state .icon {
      font-size: 48px;
      margin-bottom: 15px;
    }
    
    .refresh-info {
      font-size: 12px;
      color: #666;
    }
    
    /* Modal */
    .modal {
      display: none;
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(0,0,0,0.8);
      z-index: 1000;
      padding: 20px;
      overflow: auto;
    }
    
    .modal.active {
      display: block;
    }
    
    .modal-content {
      background: #252540;
      max-width: 900px;
      margin: 20px auto;
      border-radius: 12px;
      padding: 20px;
    }
    
    .modal-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 20px;
      padding-bottom: 15px;
      border-bottom: 1px solid #333;
    }
    
    .modal-close {
      background: none;
      border: none;
      color: #888;
      font-size: 24px;
      cursor: pointer;
    }
    
    .iteration-list {
      max-height: 500px;
      overflow-y: auto;
    }
    
    .iteration {
      padding: 10px;
      border-bottom: 1px solid #333;
      display: grid;
      grid-template-columns: 60px 1fr 100px 100px;
      gap: 15px;
      align-items: center;
    }
    
    .iteration:last-child {
      border-bottom: none;
    }
    
    .iteration-num {
      font-weight: bold;
      color: #f59e0b;
    }
    
    .iteration-time {
      color: #888;
      font-size: 13px;
    }
    
    .iteration-tokens, .iteration-duration {
      text-align: right;
      font-family: monospace;
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>🔮 Q Dashboard <span style="font-weight:normal;color:#888">— Ralph Loop Monitor</span></h1>
      <div class="stats" id="stats">
        <div class="stat">
          <div class="stat-value" id="stat-running">-</div>
          <div class="stat-label">Running</div>
        </div>
        <div class="stat">
          <div class="stat-value" id="stat-archived">-</div>
          <div class="stat-label">Archived</div>
        </div>
        <div class="stat">
          <div class="stat-value" id="stat-tokens">-</div>
          <div class="stat-label">Total Tokens</div>
        </div>
      </div>
    </header>
    
    <section id="active-section">
      <h2>🟢 Running Loops</h2>
      <div class="loop-grid" id="active-loops"></div>
    </section>
    
    <section id="archived-section">
      <h2>📁 Recent Archived</h2>
      <div class="loop-grid" id="archived-loops"></div>
    </section>
    
    <p class="refresh-info">Auto-refreshes every second</p>
  </div>
  
  <!-- History Modal -->
  <div class="modal" id="history-modal">
    <div class="modal-content">
      <div class="modal-header">
        <h3 id="modal-title">Loop History</h3>
        <button class="modal-close" onclick="closeModal()">×</button>
      </div>
      <div class="iteration-list" id="iteration-list"></div>
    </div>
  </div>

  <script>
    const API_BASE = '/api/loops';
    
    function formatTokens(n) {
      if (!n) return '0';
      if (n >= 1000000) return (n / 1000000).toFixed(1) + 'M';
      if (n >= 1000) return (n / 1000).toFixed(1) + 'K';
      return n.toString();
    }
    
    function formatDuration(ms) {
      if (!ms) return '0s';
      const seconds = Math.floor(ms / 1000);
      const minutes = Math.floor(seconds / 60);
      const hours = Math.floor(minutes / 60);
      if (hours > 0) return `${hours}h ${minutes % 60}m`;
      if (minutes > 0) return `${minutes}m ${seconds % 60}s`;
      return `${seconds}s`;
    }
    
    function formatTime(isoString) {
      if (!isoString) return '-';
      const d = new Date(isoString);
      return d.toLocaleString();
    }
    
    function renderLoopCard(loop, isActive) {
      const status = loop.status || (loop.done ? 'completed' : 'running');
      const displayName = loop.name || loop.id;
      const borderClass = status === 'running' ? 'running' : (loop.isSuccess ? 'success' : 'failed');
      return `
        <div class="loop-card ${borderClass}">
          <div class="loop-header">
            <div>
              <div class="loop-id" style="font-weight:${loop.name ? 'bold' : 'normal'};color:${loop.name ? '#f59e0b' : '#888'}">${displayName}</div>
              ${loop.name ? `<div style="color:#666;font-size:11px;font-family:monospace">${loop.id}</div>` : ''}
              <div style="color:#888;font-size:12px;margin-top:4px">
                Started: ${formatTime(loop.started)}
              </div>
            </div>
            <span class="loop-status ${status}">${status}</span>
          </div>
          
          <div class="loop-metrics">
            <div class="metric">
              <div class="metric-value">${loop.iteration || 0}</div>
              <div class="metric-label">Iterations</div>
            </div>
            <div class="metric">
              <div class="metric-value">${formatTokens(loop.totalTokens)}</div>
              <div class="metric-label">Tokens</div>
            </div>
            <div class="metric">
              <div class="metric-value" style="font-size:28px;color:${status === 'running' ? '#f59e0b' : loop.isSuccess ? '#22c55e' : '#ef4444'}">${status === 'running' ? '◌' : loop.isSuccess ? '✓' : '✗'}</div>
              <div class="metric-label">Result</div>
            </div>
            <div class="metric">
              <div class="metric-value">${formatDuration(loop.totalDurationMs)}</div>
              <div class="metric-label">Duration</div>
            </div>
          </div>
          
          <div class="loop-actions">
            ${isActive && status === 'running' ? `<button class="btn-kill" onclick="killLoop('${loop.id}')">⏹️ Kill</button>` : ''}
            <button class="btn-view" onclick="viewHistory('${loop.id}')">📋 History</button>
          </div>
        </div>
      `;
    }
    
    async function loadLoops() {
      try {
        const res = await fetch(API_BASE);
        const data = await res.json();
        
        if (!data.success) {
          console.error('Failed to load loops:', data.error);
          return;
        }
        
        const { active, archived, stats } = data.data;
        
        // Update stats
        document.getElementById('stat-running').textContent = stats.runningCount || 0;
        document.getElementById('stat-archived').textContent = stats.archivedCount || 0;
        document.getElementById('stat-tokens').textContent = formatTokens(stats.totalTokens);
        
        // Render active loops (only truly running ones)
        const activeContainer = document.getElementById('active-loops');
        const runningLoops = active.filter(l => l.status === 'running');
        if (runningLoops.length === 0) {
          activeContainer.innerHTML = `
            <div class="empty-state">
              <div class="icon">🔄</div>
              <div>No Ralph loops running</div>
              <div style="margin-top:10px;font-size:13px">Start one with sessions_spawn or ralph-loop.mjs</div>
            </div>
          `;
        } else {
          activeContainer.innerHTML = runningLoops.map(l => renderLoopCard(l, true)).join('');
        }
        
        // Add recently completed (from /tmp but done) to archived
        const recentlyCompleted = active.filter(l => l.status !== 'running');
        
        // Render archived loops (include recently completed from /tmp)
        const archivedContainer = document.getElementById('archived-loops');
        const allArchived = [...recentlyCompleted, ...archived]
          .sort((a, b) => new Date(b.started) - new Date(a.started));
        if (allArchived.length === 0) {
          archivedContainer.innerHTML = `
            <div class="empty-state">
              <div class="icon">📭</div>
              <div>No archived loops yet</div>
            </div>
          `;
        } else {
          archivedContainer.innerHTML = allArchived.map(l => renderLoopCard(l, false)).join('');
        }
        
      } catch (e) {
        console.error('Error loading loops:', e);
      }
    }
    
    async function killLoop(loopId) {
      if (!confirm(`Kill loop ${loopId}?`)) return;
      
      try {
        const res = await fetch(`${API_BASE}/${loopId}/kill`, { method: 'POST' });
        const data = await res.json();
        
        if (data.success) {
          alert('Loop killed');
          loadLoops();
        } else {
          alert('Failed to kill: ' + data.error);
        }
      } catch (e) {
        alert('Error: ' + e.message);
      }
    }
    
    async function viewHistory(loopId) {
      try {
        const res = await fetch(`${API_BASE}/${loopId}/history`);
        const data = await res.json();
        
        if (!data.success) {
          alert('Failed to load history');
          return;
        }
        
        const { iterations, summary } = data.data;
        
        document.getElementById('modal-title').textContent = `Loop: ${loopId}`;
        
        const listHtml = iterations.length === 0 
          ? '<div class="empty-state">No iterations recorded</div>'
          : iterations.map((it, i) => `
            <div class="iteration">
              <div class="iteration-num">#${it.iteration || i + 1}</div>
              <div class="iteration-time">${formatTime(it.timestamp)}</div>
              <div class="iteration-tokens">${formatTokens(it.tokens)} tok</div>
              <div class="iteration-duration">${formatDuration(it.durationMs)}</div>
            </div>
          `).join('');
        
        document.getElementById('iteration-list').innerHTML = listHtml;
        document.getElementById('history-modal').classList.add('active');
        
      } catch (e) {
        alert('Error: ' + e.message);
      }
    }
    
    function closeModal() {
      document.getElementById('history-modal').classList.remove('active');
    }
    
    // Close modal on background click
    document.getElementById('history-modal').addEventListener('click', (e) => {
      if (e.target.id === 'history-modal') closeModal();
    });
    
    // Initial load and auto-refresh
    loadLoops();
    setInterval(loadLoops, 3000); // 3s to allow clicking
  </script>
</body>
</html>
```

### dashboard/public/style.css

```css
/* Q Dashboard - Dark Theme with Amber Accents */

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: #1a1a2e;
    color: #e0e0e0;
    line-height: 1.6;
    min-height: 100vh;
}

.container {
    max-width: 1400px;
    margin: 0 auto;
    padding: 20px;
}

/* Header */
.header {
    text-align: center;
    margin-bottom: 30px;
    padding-bottom: 20px;
    border-bottom: 2px solid #f59e0b;
}

.header h1 {
    font-size: 2.5rem;
    color: #f59e0b;
    margin-bottom: 10px;
}

.subtitle {
    font-size: 1.2rem;
    color: #a0a0a0;
    margin-bottom: 20px;
}

/* Stats Bar */
.stats-bar {
    display: flex;
    justify-content: center;
    gap: 30px;
    flex-wrap: wrap;
}

.stat {
    display: flex;
    flex-direction: column;
    align-items: center;
}

.stat-label {
    font-size: 0.9rem;
    color: #a0a0a0;
    margin-bottom: 5px;
}

.stat-value {
    font-size: 1.5rem;
    font-weight: bold;
    color: #f59e0b;
}

.stat-danger {
    color: #ef4444 !important;
}

/* Controls */
.controls {
    display: flex;
    align-items: center;
    gap: 15px;
    margin-bottom: 25px;
    flex-wrap: wrap;
}

.auto-refresh-status {
    color: #a0a0a0;
    font-size: 0.9rem;
    margin-left: auto;
}

/* Buttons */
.btn {
    padding: 10px 20px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-size: 0.95rem;
    font-weight: 500;
    transition: all 0.2s ease;
    text-decoration: none;
    display: inline-block;
}

.btn-primary {
    background: #f59e0b;
    color: #1a1a2e;
}

.btn-primary:hover {
    background: #d97706;
    transform: translateY(-1px);
}

.btn-secondary {
    background: #374151;
    color: #e0e0e0;
}

.btn-secondary:hover {
    background: #4b5563;
    transform: translateY(-1px);
}

.btn-danger {
    background: #ef4444;
    color: white;
}

.btn-danger:hover {
    background: #dc2626;
    transform: translateY(-1px);
}

.btn-close {
    background: none;
    color: #a0a0a0;
    font-size: 1.5rem;
    padding: 5px 10px;
}

.btn-close:hover {
    color: #e0e0e0;
    background: #374151;
}

/* Sections */
.section {
    margin-bottom: 40px;
}

.section h2 {
    color: #f59e0b;
    margin-bottom: 15px;
    font-size: 1.5rem;
}

/* Tables */
.table-container {
    background: #16213e;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
}

.loops-table {
    width: 100%;
    border-collapse: collapse;
}

.loops-table th {
    background: #0f172a;
    color: #f59e0b;
    padding: 15px 12px;
    text-align: left;
    font-weight: 600;
    font-size: 0.9rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.loops-table td {
    padding: 12px;
    border-bottom: 1px solid #1e293b;
}

.loops-table tr:hover {
    background: rgba(245, 158, 11, 0.1);
    cursor: pointer;
}

.loops-table tr.clickable:hover {
    background: rgba(245, 158, 11, 0.15);
}

.empty-state {
    text-align: center;
    color: #a0a0a0;
    font-style: italic;
}

/* Status Badges */
.status-badge {
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.status-running {
    background: #10b981;
    color: white;
}

.status-complete {
    background: #6b7280;
    color: white;
}

.status-error {
    background: #ef4444;
    color: white;
}

.status-loop {
    background: #f59e0b;
    color: #1a1a2e;
}

/* Pattern Badges */
.pattern-badge {
    padding: 4px 8px;
    border-radius: 4px;
    font-size: 0.8rem;
    font-weight: 500;
}

.pattern-single {
    background: rgba(16, 185, 129, 0.2);
    color: #10b981;
}

.pattern-minor-repeat {
    background: rgba(245, 158, 11, 0.2);
    color: #f59e0b;
}

.pattern-moderate-loop {
    background: rgba(239, 68, 68, 0.2);
    color: #ef4444;
}

.pattern-severe-loop {
    background: rgba(239, 68, 68, 0.4);
    color: #fca5a5;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%, 100% {
        opacity: 1;
    }
    50% {
        opacity: 0.7;
    }
}

/* Session Key Display */
.session-key {
    font-family: 'Monaco', 'Menlo', monospace;
    font-size: 0.8rem;
    color: #a0a0a0;
    max-width: 200px;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* Action Buttons */
.action-buttons {
    display: flex;
    gap: 8px;
}

.btn-small {
    padding: 6px 12px;
    font-size: 0.8rem;
}

/* Modal */
.modal {
    display: none;
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.8);
    z-index: 1000;
}

.modal.show {
    display: flex;
    align-items: center;
    justify-content: center;
}

.modal-content {
    background: #16213e;
    border-radius: 8px;
    max-width: 90vw;
    max-height: 90vh;
    width: 800px;
    box-shadow: 0 20px 25px rgba(0, 0, 0, 0.5);
}

.modal-small {
    width: 500px;
}

.modal-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 20px;
    border-bottom: 1px solid #1e293b;
}

.modal-header h3 {
    color: #f59e0b;
    margin: 0;
}

.modal-body {
    padding: 20px;
    max-height: 60vh;
    overflow-y: auto;
}

.modal-actions {
    display: flex;
    gap: 10px;
    justify-content: flex-end;
    margin-top: 20px;
}

/* Transcript Display */
.transcript-entry {
    margin-bottom: 15px;
    padding: 12px;
    border-radius: 6px;
    background: rgba(245, 158, 11, 0.05);
    border-left: 3px solid #f59e0b;
}

.transcript-meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    font-size: 0.9rem;
    color: #a0a0a0;
}

.transcript-role {
    font-weight: 600;
    color: #f59e0b;
}

.transcript-content {
    white-space: pre-wrap;
    color: #e0e0e0;
    line-height: 1.5;
}

.transcript-thinking {
    background: rgba(99, 102, 241, 0.1);
    border-left-color: #6366f1;
}

.transcript-thinking .transcript-role {
    color: #6366f1;
}

/* Loading States */
.loading {
    text-align: center;
    color: #a0a0a0;
    padding: 40px;
    font-style: italic;
}

.loading::after {
    content: '...';
    animation: dots 2s infinite;
}

@keyframes dots {
    0%, 20% {
        color: rgba(160, 160, 160, 0.4);
        text-shadow: .25em 0 0 rgba(160, 160, 160, 0.4);
    }
    40% {
        color: #a0a0a0;
        text-shadow: .25em 0 0 rgba(160, 160, 160, 0.4);
    }
    60% {
        text-shadow: .25em 0 0 #a0a0a0;
    }
}

/* Responsive Design */
@media (max-width: 1200px) {
    .session-key {
        max-width: 150px;
    }
}

@media (max-width: 768px) {
    .container {
        padding: 10px;
    }
    
    .header h1 {
        font-size: 2rem;
    }
    
    .stats-bar {
        gap: 20px;
    }
    
    .controls {
        flex-direction: column;
        align-items: stretch;
    }
    
    .auto-refresh-status {
        margin-left: 0;
        text-align: center;
    }
    
    .loops-table {
        font-size: 0.9rem;
    }
    
    .loops-table th,
    .loops-table td {
        padding: 8px 6px;
    }
    
    .session-key {
        max-width: 100px;
        font-size: 0.7rem;
    }
    
    .modal-content {
        margin: 20px;
        width: calc(100% - 40px);
    }
}

/* Scrollbar Styling */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #1e293b;
}

::-webkit-scrollbar-thumb {
    background: #f59e0b;
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: #d97706;
}
```

### dashboard/routes/loops.mjs

```
import express from 'express';
import { RalphReader } from '../lib/ralph-reader.mjs';

const router = express.Router();
const ralphReader = new RalphReader();

/**
 * GET /api/loops - List all Ralph loops
 */
router.get('/', async (req, res) => {
  try {
    const data = ralphReader.getAllLoops();
    
    res.json({
      success: true,
      data: {
        active: data.active,
        archived: data.archived.slice(0, 50), // Limit archived to last 50
        stats: data.stats,
        timestamp: new Date().toISOString()
      }
    });
  } catch (error) {
    console.error('Error getting loops:', error);
    res.status(500).json({
      success: false,
      error: error.message
    });
  }
});

/**
 * GET /api/loops/active - List only active/running loops
 */
router.get('/active', async (req, res) => {
  try {
    const active = ralphReader.getActiveLoops();
    
    res.json({
      success: true,
      data: {
        loops: active,
        count: active.length,
        timestamp: new Date().toISOString()
      }
    });
  } catch (error) {
    console.error('Error getting active loops:', error);
    res.status(500).json({
      success: false,
      error: error.message
    });
  }
});

/**
 * GET /api/loops/archived - List archived loops
 */
router.get('/archived', async (req, res) => {
  try {
    const limit = parseInt(req.query.limit) || 50;
    const archived = ralphReader.getArchivedLoops().slice(0, limit);
    
    res.json({
      success: true,
      data: {
        loops: archived,
        count: archived.length,
        timestamp: new Date().toISOString()
      }
    });
  } catch (error) {
    console.error('Error getting archived loops:', error);
    res.status(500).json({
      success: false,
      error: error.message
    });
  }
});

/**
 * GET /api/loops/stats - Dashboard statistics
 */
router.get('/stats', async (req, res) => {
  try {
    const data = ralphReader.getAllLoops();
    
    res.json({
      success: true,
      data: {
        ...data.stats,
        timestamp: new Date().toISOString()
      }
    });
  } catch (error) {
    console.error('Error getting stats:', error);
    res.status(500).json({
      success: false,
      error: error.message
    });
  }
});

/**
 * GET /api/loops/:id - Get single loop details
 */
router.get('/:id', async (req, res) => {
  try {
    const loop = ralphReader.getLoop(req.params.id);
    
    if (!loop) {
      return res.status(404).json({
        success: false,
        error: 'Loop not found'
      });
    }
    
    res.json({
      success: true,
      data: loop
    });
  } catch (error) {
    console.error('Error getting loop:', error);
    res.status(500).json({
      success: false,
      error: error.message
    });
  }
});

/**
 * GET /api/loops/:id/history - Get iteration history
 */
router.get('/:id/history', async (req, res) => {
  try {
    const history = ralphReader.getLoopHistory(req.params.id);
    
    if (!history) {
      return res.status(404).json({
        success: false,
        error: 'Loop not found'
      });
    }
    
    res.json({
      success: true,
      data: history
    });
  } catch (error) {
    console.error('Error getting history:', error);
    res.status(500).json({
      success: false,
      error: error.message
    });
  }
});

/**
 * POST /api/loops/:id/kill - Kill a running loop
 */
router.post('/:id/kill', async (req, res) => {
  try {
    const result = ralphReader.killLoop(req.params.id);
    
    if (result.success) {
      res.json({
        success: true,
        message: result.message
      });
    } else {
      res.status(400).json({
        success: false,
        error: result.error
      });
    }
  } catch (error) {
    console.error('Error killing loop:', error);
    res.status(500).json({
      success: false,
      error: error.message
    });
  }
});

export default router;
```

### dashboard/server.mjs

```
import express from 'express';
import cors from 'cors';
import path from 'path';
import { fileURLToPath } from 'url';
import loopsRouter from './routes/loops.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const app = express();
const PORT = process.env.PORT || 3939;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Logging middleware
app.use((req, res, next) => {
  const timestamp = new Date().toISOString();
  console.log(`[${timestamp}] ${req.method} ${req.url}`);
  next();
});

// API Routes
app.use('/api/loops', loopsRouter);

// Health check endpoint
app.get('/api/health', (req, res) => {
  res.json({
    success: true,
    message: 'Q Dashboard API is running',
    timestamp: new Date().toISOString(),
    version: '1.0.0'
  });
});

// Stats endpoint (redirect to loops stats)
app.get('/api/stats', (req, res) => {
  res.redirect('/api/loops/stats');
});

// Serve static files from public directory
app.use(express.static(path.join(__dirname, 'public')));

// Catch-all handler for SPA routes
app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Error handling middleware
app.use((error, req, res, next) => {
  console.error('Unhandled error:', error);
  res.status(500).json({
    success: false,
    error: 'Internal server error'
  });
});

// Start server
app.listen(PORT, () => {
  console.log(`🎯 Q Dashboard running on http://localhost:${PORT}`);
  console.log(`📊 API endpoints:`);
  console.log(`   GET  /api/health           - Health check`);
  console.log(`   GET  /api/loops            - List all loops`);
  console.log(`   GET  /api/loops/all        - All sessions (active + historical)`);
  console.log(`   GET  /api/loops/:id        - Single loop details`);
  console.log(`   GET  /api/loops/:id/transcript - Full transcript`);
  console.log(`   POST /api/loops/:id/kill   - Kill session`);
  console.log(`   GET  /api/stats            - Dashboard statistics`);
  console.log(`📁 Static files served from: ${path.join(__dirname, 'public')}`);
  console.log(`🌐 CORS enabled for all origins`);
});

// Graceful shutdown
process.on('SIGTERM', () => {
  console.log('📡 Received SIGTERM, shutting down gracefully...');
  process.exit(0);
});

process.on('SIGINT', () => {
  console.log('\n📡 Received SIGINT, shutting down gracefully...');
  process.exit(0);
});

export default app;
```

### dashboard/start.sh

```shell
#!/bin/bash
# Q Dashboard Startup Script

cd "$(dirname "$0")"

echo "🤖 Starting Q Dashboard - Ralph Loop Monitor"
echo "📍 Location: $(pwd)"
echo "🌐 URL: http://localhost:3939"
echo ""

# Check if dependencies are installed
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm install
    echo ""
fi

# Start the server
echo "🚀 Starting server..."
node server.mjs
```

### scripts/ralph-loop.mjs

```
#!/usr/bin/env node
/**
 * Ralph Loop Runner for Clawdbot
 * 
 * Continuously runs an AI agent on a task until completion.
 * Named after the Ralph Wiggum technique by Geoffrey Huntley.
 * 
 * Uses `clawdbot agent` CLI to inject messages into a session.
 * Each iteration is a fresh context that builds on saved file state.
 * 
 * Usage:
 *   node ralph-loop.mjs --prompt "path/to/PROMPT.md" --done "DONE" --max 50
 *   node ralph-loop.mjs --prompt "Build feature X" --done "COMPLETE" --max 30
 * 
 * Options:
 *   --prompt, -p    Path to prompt file OR inline prompt text
 *   --done, -d      Completion signal to look for (default: "RALPH_DONE")
 *   --max, -m       Maximum iterations (default: 50, safety limit)
 *   --delay         Seconds between iterations (default: 5)
 *   --state         Path to state file (default: /tmp/ralph-state.json)
 *   --session       Session ID to use (default: generates new one)
 *   --thinking      Thinking level: off|minimal|low|medium|high (default: off)
 *   --timeout       Timeout per iteration in seconds (default: 300)
 *   --quiet, -q     Less output
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync, unlinkSync, renameSync, copyFileSync } from 'fs';
import { join, dirname, basename } from 'path';
import { spawn, execSync } from 'child_process';
import { randomUUID } from 'crypto';
import { homedir } from 'os';

// Parse args
const args = process.argv.slice(2);
function getArg(names, defaultVal) {
  for (let i = 0; i < args.length; i++) {
    if (names.includes(args[i]) && args[i + 1]) {
      return args[i + 1];
    }
  }
  return defaultVal;
}
function hasFlag(names) {
  return args.some(a => names.includes(a));
}

const promptArg = getArg(['--prompt', '-p'], null);
const doneSignal = getArg(['--done', '-d'], 'RALPH_DONE');
const maxIterations = parseInt(getArg(['--max', '-m'], '50'));
const delaySeconds = parseInt(getArg(['--delay'], '5'));
const sessionId = getArg(['--session'], `ralph-${randomUUID().slice(0, 8)}`);
const thinking = getArg(['--thinking'], 'off');
const timeoutSecs = parseInt(getArg(['--timeout'], '300'));
const quiet = hasFlag(['--quiet', '-q']);
const fresh = hasFlag(['--fresh', '-f']); // Force fresh start, ignore existing state
const model = getArg(['--model', '-M'], null); // Model override (e.g., sonnet, opus, haiku)
const timeLimit = getArg(['--time', '-t'], null); // e.g., "1h", "30m", "23:59"
const checkCmd = getArg(['--check-cmd'], null); // Command to run before each iteration
const hardStopTimestamp = getArg(['--hard-stop'], null); // Unix timestamp for hard stop
const loopName = getArg(['--name', '-n'], null); // Human-readable name for the loop

// Generate unique state file if not specified
// Format: ralph-YYYYMMDD-HHMMSS-xxxx.json
function generateStateFilename() {
  const now = new Date();
  const ts = now.toISOString().replace(/[-:T]/g, '').slice(0, 14); // YYYYMMDDHHMMSS
  const hash = sessionId.slice(-4);
  return `/tmp/ralph-${ts}-${hash}.json`;
}

const stateFileArg = getArg(['--state'], null);
const stateFile = stateFileArg || generateStateFilename();

// Archive directory for completed runs
const archiveDir = join(homedir(), 'clawd', 'logs', 'ralph-archive');

if (!promptArg) {
  console.error('Usage: ralph-loop.mjs --prompt "task or path" [--done SIGNAL] [--max N] [--time LIMIT]');
  console.error('');
  console.error('Options:');
  console.error('  --prompt, -p    Path to prompt file OR inline prompt text');
  console.error('  --done, -d      Completion signal (default: RALPH_DONE)');
  console.error('  --max, -m       Max iterations (default: 50)');
  console.error('  --delay         Seconds between iterations (default: 5)');
  console.error('  --time, -t      Time limit: duration (1h, 30m) or end time (23:59)');
  console.error('  --thinking      Thinking level: off|minimal|low|medium|high');
  console.error('  --session       Session ID (default: random)');
  console.error('  --timeout       Seconds per iteration (default: 300)');
  console.error('  --state         State file path (default: auto-generated unique file)');
  console.error('  --fresh, -f     Force fresh start, ignore any existing state file');
  console.error('  --model, -M     Model to use (e.g., sonnet, opus, haiku). Default: claude default');
  console.error('  --quiet, -q     Less output');
  console.error('  --check-cmd     Command to run before each iteration (exit non-zero or output STOP to halt)');
  console.error('  --hard-stop     Unix timestamp for hard stop (cannot be overridden)');
  console.error('');
  console.error('Completed runs are archived to: ~/clawd/logs/ralph-archive/');
  process.exit(1);
}

// Parse time limit
function getEndTime(limit) {
  if (!limit) return null;
  
  // Check if it's a clock time (HH:MM)
  if (/^\d{1,2}:\d{2}$/.test(limit)) {
    const [hours, mins] = limit.split(':').map(Number);
    const end = new Date();
    end.setHours(hours, mins, 0, 0);
    if (end < new Date()) end.setDate(end.getDate() + 1); // Tomorrow if past
    return end;
  }
  
  // Parse duration (1h, 30m, 1h30m)
  const now = Date.now();
  let ms = 0;
  const hours = limit.match(/(\d+)h/);
  const mins = limit.match(/(\d+)m/);
  if (hours) ms += parseInt(hours[1]) * 60 * 60 * 1000;
  if (mins) ms += parseInt(mins[1]) * 60 * 1000;
  return ms > 0 ? new Date(now + ms) : null;
}

const endTime = getEndTime(timeLimit);

// Get the prompt text
function getPrompt() {
  // Check if it's a file path
  if (existsSync(promptArg)) {
    return readFileSync(promptArg, 'utf8');
  }
  // Otherwise treat as inline prompt
  return promptArg;
}

// Load/save state
function loadState() {
  // If --fresh flag, always start clean
  if (fresh && existsSync(stateFile)) {
    log('🧹 Fresh start requested, clearing existing state');
    unlinkSync(stateFile);
    const doneFile = stateFile.replace('.json', '-done.txt');
    if (existsSync(doneFile)) unlinkSync(doneFile);
  }
  
  if (existsSync(stateFile)) {
    try {
      const loaded = JSON.parse(readFileSync(stateFile, 'utf8'));
      // Ensure sessionId is always set
      if (!loaded.sessionId) loaded.sessionId = sessionId;
      log(`📂 Resuming from existing state (iteration ${loaded.iteration})`);
      return loaded;
    } catch {}
  }
  return { 
    iteration: 0, 
    started: new Date().toISOString(), 
    done: false, 
    history: [],
    sessionId,
    name: loopName, // Human-readable name
    stateFile // Track which state file is being used
  };
}

function saveState(state) {
  const dir = dirname(stateFile);
  if (!existsSync(dir)) mkdirSync(dir, { recursive: true });
  writeFileSync(stateFile, JSON.stringify(state, null, 2));
}

// Check if done signal was written
function checkDone() {
  const doneFile = stateFile.replace('.json', '-done.txt');
  if (existsSync(doneFile)) {
    const content = readFileSync(doneFile, 'utf8');
    if (content.includes(doneSignal)) {
      return true;
    }
  }
  return false;
}

// Clear the done file
function clearDone() {
  const doneFile = stateFile.replace('.json', '-done.txt');
  writeFileSync(doneFile, '');
}

// Archive completed state file
function archiveState(state) {
  try {
    // Ensure archive directory exists
    if (!existsSync(archiveDir)) {
      mkdirSync(archiveDir, { recursive: true });
    }
    
    // Generate archive filename with timestamp and status
    const status = state.done ? 'done' : (state.maxedOut ? 'maxed' : 'stopped');
    const archiveName = basename(stateFile).replace('.json', `-${status}.json`);
    const archivePath = join(archiveDir, archiveName);
    
    // Copy state file to archive
    copyFileSync(stateFile, archivePath);
    
    // Also copy done file if it exists
    const doneFile = stateFile.replace('.json', '-done.txt');
    if (existsSync(doneFile)) {
      copyFileSync(doneFile, archivePath.replace('.json', '-done.txt'));
    }
    
    log(`📦 Archived to: ${archivePath}`);
    
    // Clean up tmp files
    if (existsSync(stateFile)) unlinkSync(stateFile);
    if (existsSync(doneFile)) unlinkSync(doneFile);
    
    return archivePath;
  } catch (err) {
    console.error('⚠️ Failed to archive state:', err.message);
    return null;
  }
}

// Run agent iteration via Claude CLI (lightweight, minimal context)
async function runIteration(prompt, iteration, state) {
  const doneFile = stateFile.replace('.json', '-done.txt');
  
  const fullPrompt = `[Ralph Loop - Iteration ${iteration}/${maxIterations}]

${prompt}

---
RALPH INSTRUCTIONS:
1. Continue working on the task above
2. Save progress to files (state persists between iterations)
3. When COMPLETELY done, write "${doneSignal}" to ${doneFile}:
   echo "${doneSignal}" > "${doneFile}"
4. If not done, describe what you did and what's left
5. Be concise - no apologies, just execute`;

  return new Promise((resolve) => {
    // Use Claude CLI with minimal context (runs from workspace, reads CLAUDE.md only)
    const cliArgs = [
      '--print',
      '--dangerously-skip-permissions',
      '--output-format', 'json'
    ];
    
    // Add model override if specified
    if (model) {
      cliArgs.push('--model', model);
    }
    
    cliArgs.push(fullPrompt);
    
    const child = spawn('claude', cliArgs, {
      cwd: join(homedir(), 'clawd'),  // Run from workspace root
      stdio: ['ignore', 'pipe', 'pipe'],
      timeout: (timeoutSecs + 30) * 1000
    });
    
    let output = '';
    let error = '';
    
    child.stdout.on('data', (data) => {
      output += data.toString();
    });
    
    child.stderr.on('data', (data) => {
      error += data.toString();
    });
    
    child.on('close', (code) => {
      // Try to parse JSON output from Claude CLI
      let result = { success: code === 0, code };
      try {
        const json = JSON.parse(output);
        result.response = json.result;
        result.tokens = json.usage?.input_tokens + json.usage?.output_tokens + 
                       (json.usage?.cache_creation_input_tokens || 0) + 
                       (json.usage?.cache_read_input_tokens || 0);
        result.cost = json.total_cost_usd;
        if (!quiet && result.response) {
          console.log('\n📝 Agent response:');
          console.log(result.response.slice(0, 500) + (result.response.length > 500 ? '...' : ''));
        }
        if (!quiet && result.cost) {
          console.log(`   Cost: $${result.cost.toFixed(4)}`);
        }
      } catch {
        result.rawOutput = output;
        if (!quiet && output) {
          console.log('\n📝 Raw output:', output.slice(0, 300));
        }
      }
      
      if (error && !quiet) {
        console.log('⚠️ Stderr:', error.slice(0, 200));
      }
      
      resolve(result);
    });
    
    child.on('error', (err) => {
      resolve({
        success: false,
        error: err.message
      });
    });
  });
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

function log(...args) {
  if (!quiet) console.log(...args);
}

// Main loop
async function main() {
  const prompt = getPrompt();
  let state = loadState();
  
  console.log('🔁 Ralph Loop Started (Claude CLI)');
  console.log(`   Prompt: ${promptArg.slice(0, 60)}${promptArg.length > 60 ? '...' : ''}`);
  console.log(`   Done signal: ${doneSignal}`);
  console.log(`   Max iterations: ${maxIterations}`);
  console.log(`   Engine: Claude CLI (minimal context)`);
  console.log(`   Model: ${model || 'default'}`);
  console.log(`   Session: ${state.sessionId}`);
  if (state.name) console.log(`   Name: ${state.name}`);
  if (endTime) console.log(`   Time limit: until ${endTime.toLocaleTimeString()}`);
  if (hardStopTimestamp) console.log(`   Hard stop: ${new Date(parseInt(hardStopTimestamp) * 1000).toLocaleTimeString()}`);
  if (checkCmd) console.log(`   Check cmd: ${checkCmd}`);
  console.log(`   State file: ${stateFile}`);
  console.log('');
  
  // Clean up previous done file
  clearDone();
  
  // Save initial state immediately so dashboard can see the loop
  saveState(state);
  
  while (state.iteration < maxIterations) {
    // ═══ HARD STOP CHECK (cannot be overridden) ═══
    if (hardStopTimestamp && Date.now() >= parseInt(hardStopTimestamp) * 1000) {
      console.log('\n⛔ HARD STOP TIME - exiting immediately');
      state.hardStopped = true;
      state.hardStopReason = 'Hard stop timestamp reached';
      saveState(state);
      break;
    }
    
    // ═══ CHECK COMMAND (runs before agent, external control) ═══
    if (checkCmd) {
      try {
        const checkResult = execSync(checkCmd, { 
          encoding: 'utf8',
          timeout: 30000,
          stdio: ['pipe', 'pipe', 'pipe']
        });
        
        if (checkResult.includes('STOP')) {
          console.log(`\n⛔ Check command signaled stop: ${checkResult.trim()}`);
          state.checkStopped = true;
          state.checkStopReason = checkResult.trim();
          saveState(state);
          break;
        }
        
        log(`   Check: ${checkResult.trim()}`);
        
      } catch (err) {
        // Check command failed or returned non-zero - STOP for safety
        const stderr = err.stderr?.toString() || '';
        const stdout = err.stdout?.toString() || '';
        const output = stdout || stderr || err.message;
        
        if (output.includes('STOP')) {
          console.log(`\n⛔ Check command signaled stop: ${output.trim()}`);
          state.checkStopped = true;
          state.checkStopReason = output.trim();
        } else {
          console.log(`\n⛔ Check command failed (exit ${err.status}) - stopping for safety`);
          console.log(`   Output: ${output.slice(0, 200)}`);
          state.checkError = true;
          state.checkErrorReason = output.trim();
        }
        saveState(state);
        break;
      }
    }
    
    // ═══ TIME LIMIT CHECK ═══
    if (endTime && new Date() >= endTime) {
      console.log(`\n⏰ Time limit reached (${endTime.toLocaleTimeString()})`);
      state.timeUp = true;
      saveState(state);
      break;
    }
    
    const iterStart = Date.now();
    const currentIter = state.iteration + 1;  // What we're about to run
    
    // Save state with current iteration info (but don't increment completed count yet)
    state.currentIterationStarted = new Date().toISOString();
    state.runningIteration = currentIter;
    saveState(state);
    
    const timeLeft = endTime ? ` | ${Math.round((endTime - Date.now()) / 60000)}m left` : '';
    log(`\n━━━ Iteration ${currentIter}/${maxIterations}${timeLeft} ━━━`);
    
    // Run the agent
    log('🤖 Running agent...');
    const result = await runIteration(prompt, currentIter, state);
    
    if (!result.success) {
      console.error('❌ Iteration failed:', result.error || `exit code ${result.code}`);
      state.history.push({ 
        iteration: currentIter, 
        error: result.error || `exit ${result.code}`,
        timestamp: new Date().toISOString()
      });
      saveState(state);
      
      // On failure, wait longer before retry
      await sleep(Math.min(delaySeconds * 2, 30) * 1000);
      continue;
    }
    
    // Give filesystem time to sync
    await sleep(1000);
    
    // Check if done
    if (checkDone()) {
      state.iteration = currentIter;  // Record completed iteration
      state.done = true;
      state.completedAt = new Date().toISOString();
      delete state.runningIteration;
      saveState(state);
      
      console.log(`\n✅ RALPH COMPLETE after ${state.iteration} iterations!`);
      const totalTime = Math.round((Date.now() - new Date(state.started).getTime()) / 1000);
      console.log(`   Total time: ${Math.floor(totalTime / 60)}m ${totalTime % 60}s`);
      
      // Archive completed run
      archiveState(state);
      return;
    }
    
    // Iteration succeeded - now increment completed count
    state.iteration = currentIter;
    delete state.runningIteration;
    
    const durationMs = Date.now() - iterStart;
    state.history.push({
      iteration: currentIter,
      timestamp: new Date().toISOString(),
      durationMs,
      tokens: result.tokens
    });
    saveState(state);
    
    log(`   Iteration took ${Math.round(durationMs / 1000)}s`);
    
    // Delay before next iteration
    if (currentIter < maxIterations) {
      log(`   Waiting ${delaySeconds}s before next iteration...`);
      await sleep(delaySeconds * 1000);
    }
  }
  
  if (!state.done && !state.timeUp) {
    console.log(`\n⚠️ Max iterations (${maxIterations}) reached without completion`);
    state.maxedOut = true;
    saveState(state);
  }
  
  // Archive the run (completed, maxed out, or stopped)
  archiveState(state);
}

main().catch(err => {
  console.error('Fatal error:', err);
  process.exit(1);
});
```

### templates/loop.sh

```shell
#!/bin/bash
# Ralph Wiggum Loop Script
# Based on Geoffrey Huntley's methodology
#
# Usage: ./loop.sh [plan|build] [max_iterations]
# Examples:
#   ./loop.sh              # Build mode, unlimited iterations
#   ./loop.sh 20           # Build mode, max 20 iterations
#   ./loop.sh plan         # Plan mode, unlimited iterations
#   ./loop.sh plan 5       # Plan mode, max 5 iterations

set -e

# Parse arguments
if [ "$1" = "plan" ]; then
    MODE="plan"
    PROMPT_FILE="PROMPT_plan.md"
    MAX_ITERATIONS=${2:-0}
elif [ "$1" = "build" ]; then
    MODE="build"
    PROMPT_FILE="PROMPT_build.md"
    MAX_ITERATIONS=${2:-0}
elif [[ "$1" =~ ^[0-9]+$ ]]; then
    MODE="build"
    PROMPT_FILE="PROMPT_build.md"
    MAX_ITERATIONS=$1
else
    MODE="build"
    PROMPT_FILE="PROMPT_build.md"
    MAX_ITERATIONS=0
fi

ITERATION=0
CURRENT_BRANCH=$(git branch --show-current 2>/dev/null || echo "no-git")

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🐛 Ralph Wiggum Loop"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Mode: $MODE"
echo "Prompt: $PROMPT_FILE"
echo "Branch: $CURRENT_BRANCH"
[ $MAX_ITERATIONS -gt 0 ] && echo "Max: $MAX_ITERATIONS iterations"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Verify prompt file exists
if [ ! -f "$PROMPT_FILE" ]; then
    echo "❌ Error: $PROMPT_FILE not found"
    echo ""
    echo "Make sure you have:"
    echo "  - PROMPT_plan.md (for planning mode)"
    echo "  - PROMPT_build.md (for building mode)"
    exit 1
fi

# Check for specs
if [ ! -d "specs" ] || [ -z "$(ls -A specs 2>/dev/null)" ]; then
    echo "⚠️  Warning: No specs found in specs/"
    echo "Consider running Phase 1 (requirements) first."
    echo ""
    read -p "Continue anyway? [y/N] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

while true; do
    if [ $MAX_ITERATIONS -gt 0 ] && [ $ITERATION -ge $MAX_ITERATIONS ]; then
        echo ""
        echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        echo "✅ Reached max iterations: $MAX_ITERATIONS"
        echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        break
    fi

    ITERATION=$((ITERATION + 1))
    echo ""
    echo "════════════════════ ITERATION $ITERATION ════════════════════"
    echo ""

    # Run Ralph iteration with selected prompt
    # -p: Headless mode (non-interactive, reads from stdin)
    # --dangerously-skip-permissions: Auto-approve all tool calls
    # --model opus: Use Opus for complex reasoning
    cat "$PROMPT_FILE" | claude -p \
        --dangerously-skip-permissions \
        --model opus \
        --verbose

    # Push changes after each iteration (if git is available)
    if [ "$CURRENT_BRANCH" != "no-git" ]; then
        git push origin "$CURRENT_BRANCH" 2>/dev/null || {
            echo "Creating remote branch..."
            git push -u origin "$CURRENT_BRANCH" 2>/dev/null || true
        }
    fi

    # Brief pause between iterations
    sleep 2
done

echo ""
echo "🎉 Ralph loop complete!"
echo "Total iterations: $ITERATION"
```

