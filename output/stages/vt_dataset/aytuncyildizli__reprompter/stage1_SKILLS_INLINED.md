---
name: reprompter
description: |
  Transform messy prompts into well-structured, effective prompts — single or multi-agent.
  Use when: "reprompt", "reprompt this", "clean up this prompt", "structure my prompt", rough text needing XML tags and best practices, "reprompter teams", "repromptception", "run with quality", "smart run", "smart agents", multi-agent tasks, audits, parallel work, anything going to agent teams.
  Don't use when: simple Q&A, pure chat, immediate execution-only tasks. See "Don't Use When" section for details.
  Outputs: Structured XML/Markdown prompt, quality score (before/after), optional team brief + per-agent sub-prompts, agent team output files.
  Success criteria: Single mode quality score ≥ 7/10; Repromptception per-agent prompt quality score 8+/10; all required sections present, actionable and specific.
compatibility: |
  Single mode works on all Claude surfaces (Claude.ai, Claude Code, API).
  Repromptception mode requires Claude Code with tmux and CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1.
metadata:
  author: AytuncYildizli
  version: 7.0.0
---

# RePrompter v7.0

> **Your prompt sucks. Let's fix that.** Single prompts or full agent teams — one skill, two modes.

---

## Two Modes

| Mode | Trigger | What happens |
|------|---------|-------------|
| **Single** | "reprompt this", "clean up this prompt" | Interview → structured prompt → score |
| **Repromptception** | "reprompter teams", "repromptception", "run with quality", "smart run", "smart agents" | Plan team → reprompt each agent → tmux Agent Teams → evaluate → retry |

Auto-detection: if task mentions 2+ systems, "audit", or "parallel" → ask: "This looks like a multi-agent task. Want to use Repromptception mode?"

Definition — **2+ systems** means at least two distinct technical domains that can be worked independently. Examples: frontend + backend, API + database, mobile app + backend, infrastructure + application code, security audit + cost audit.

## Don't Use When

- User wants a simple direct answer (no prompt generation needed)
- User wants casual chat/conversation
- Task is immediate execution-only with no reprompting step
- Scope does not involve prompt design, structure, or orchestration

> Clarification: RePrompter **does** support code-related tasks (feature, bugfix, API, refactor) by generating better prompts. It does **not** directly apply code changes in Single mode. Direct code execution belongs to coding-agent unless Repromptception execution mode is explicitly requested.

---

## Mode 1: Single Prompt

### Process

1. **Receive raw input**
2. **Input guard** — if input is empty, a single word with no verb, or clearly not a task → ask the user to describe what they want to accomplish
   - Reject examples: "hi", "thanks", "lol", "what's up", "good morning", random emoji-only input
   - Accept examples: "fix login bug", "write API tests", "improve this prompt"
3. **Quick Mode gate** — under 20 words, single action, no complexity indicators → generate immediately
4. **Smart Interview** — use `AskUserQuestion` with clickable options (2-5 questions max)
5. **Generate + Score** — apply template, show before/after quality metrics

### ⚠️ MUST GENERATE AFTER INTERVIEW

After interview completes, IMMEDIATELY:
1. Select template based on task type
2. Generate the full polished prompt
3. Show quality score (before/after table)
4. Ask if user wants to execute or copy

```
❌ WRONG: Ask interview questions → stop
✅ RIGHT: Ask interview questions → generate prompt → show score → offer to execute
```

### Interview Questions

Ask via `AskUserQuestion`. **Max 5 questions total.**

**Standard questions** (priority order — drop lower ones if task-specific questions are needed):
1. Task type: Build Feature / Fix Bug / Refactor / Write Tests / API Work / UI / Security / Docs / Content / Research / Multi-Agent
   - If user selects **Multi-Agent** while currently in **Single mode**, immediately transition to **Repromptception Phase 1 (Team Plan)** and confirm team execution mode (Parallel vs Sequential).
2. Execution mode: Single Agent / Team (Parallel) / Team (Sequential) / Let RePrompter decide
3. Motivation: User-facing / Internal tooling / Bug fix / Exploration / Skip *(drop first if space needed)*
4. Output format: XML Tags / Markdown / Plain Text / JSON *(drop first if space needed)*

**Task-specific questions** (MANDATORY for compound prompts — replace lower-priority standard questions):
- Extract keywords from prompt → generate relevant follow-up options
- Example: prompt mentions "telegram" → ask about alert type, interactivity, delivery
- **Vague prompt fallback:** if input has no extractable keywords (e.g., "make it better"), ask open-ended: "What are you working on?" and "What's the goal?" before proceeding

### Auto-Detect Complexity

| Signal | Suggested mode |
|--------|---------------|
| 2+ distinct systems (e.g., frontend + backend, API + DB, mobile + backend) | Team (Parallel) |
| Pipeline (fetch → transform → deploy) | Team (Sequential) |
| Single file/component | Single Agent |
| "audit", "review", "analyze" across areas | Team (Parallel) |

### Quick Mode

Enable when ALL true:
- < 20 words (excluding code blocks)
- Exactly 1 action verb from: add, fix, remove, rename, move, delete, update, create, implement, write, change, configure, test, run
- Single target (one file, component, or identifier)
- No conjunctions (and, or, plus, also)
- No vague modifiers (better, improved, some, maybe, kind of)

**Force interview if ANY present:** compound tasks ("and", "plus"), state management ("track", "sync"), vague modifiers ("better", "improved"), integration work ("connect", "combine", "sync"), broad scope nouns after any action verb, ambiguous pronouns ("it", "this", "that" without clear referent).

### Task Types & Templates

Detect task type from input. Each type has a dedicated template in `docs/references/`:

| Type | Template | Use when |
|------|----------|----------|
| Feature | `feature-template.md` | New functionality (default fallback) |
| Bugfix | `bugfix-template.md` | Debug + fix |
| Refactor | `refactor-template.md` | Structural cleanup |
| Testing | `testing-template.md` | Test writing |
| API | `api-template.md` | Endpoint/API work |
| UI | `ui-template.md` | UI components |
| Security | `security-template.md` | Security audit/hardening |
| Docs | `docs-template.md` | Documentation |
| Content | `content-template.md` | Blog posts, articles, marketing copy |
| Research | `research-template.md` | Analysis/exploration |
| Multi-Agent | `swarm-template.md` | Multi-agent coordination |
| Team Brief | `team-brief-template.md` | Team orchestration brief |

**Priority** (most specific wins): api > security > ui > testing > bugfix > refactor > content > docs > research > feature. For multi-agent tasks, use `swarm-template` for the team brief and the type-specific template for each agent's sub-prompt.

**How it works:** Read the matching template from `docs/references/{type}-template.md`, then fill it with task-specific context. Templates are NOT loaded into context by default — only read on demand when generating a prompt. If the template file is not found, fall back to the Base XML Structure below.

> To add a new task type: create `docs/references/{type}-template.md` following the XML structure below, then add it to the table above.

### Base XML Structure

All templates follow this core structure (8 required tags). Use as fallback if no specific template matches:

Exception: `team-brief-template.md` uses Markdown format for orchestration briefs. This is intentional — see template header for rationale.

```xml
<role>{Expert role matching task type and domain}</role>

<context>
- Working environment, frameworks, tools
- Available resources, current state
</context>

<task>{Clear, unambiguous single-sentence task}</task>

<motivation>{Why this matters — priority, impact}</motivation>

<requirements>
- {Specific, measurable requirement 1}
- {At least 3-5 requirements}
</requirements>

<constraints>
- {What NOT to do}
- {Boundaries and limits}
</constraints>

<output_format>{Expected format, structure, length}</output_format>

<success_criteria>
- {Testable condition 1}
- {Measurable outcome 2}
</success_criteria>
```

### Project Context Detection

Auto-detect tech stack from current working directory ONLY:
- Scan `package.json`, `tsconfig.json`, `prisma/schema.prisma`, etc.
- Session-scoped — different directory = fresh context
- Opt out with "no context", "generic", or "manual context"
- Never scan parent directories or carry context between sessions

---

## Mode 2: Repromptception (Agent Teams)

### TL;DR

```
Raw task in → quality output out. Every agent gets a reprompted prompt.

Phase 1: Score raw prompt, plan team, define roles (YOU do this, ~30s)
Phase 2: Write XML-structured prompt per agent (YOU do this, ~2min)
Phase 3: Launch tmux Agent Teams (AUTOMATED)
Phase 4: Read results, score, retry if needed (YOU do this)
```

**Key insight:** The reprompt phase costs ZERO extra tokens — YOU write the prompts, not another AI.

### Phase 1: Team Plan (~30 seconds)

1. **Score raw prompt** (1-10): Clarity, Specificity, Structure, Constraints, Decomposition
   - Phase 1 uses 5 quick-assessment dimensions. The full 6-dimension scoring (adding Verifiability) is used in Phase 4 evaluation.
2. **Pick mode:** parallel (independent agents) or sequential (pipeline with dependencies)
3. **Define team:** 2-5 agents max, each owns ONE domain, no overlap
4. **Write team brief** to `/tmp/rpt-brief-{taskname}.md` (use unique tasknames to avoid collisions between concurrent runs)

### Phase 2: Repromptception (~2 minutes)

For EACH agent:
1. Pick the best-matching template from `docs/references/` (or use base XML structure)
2. Read it, then apply these **per-agent adaptations**:

- `<role>`: Specific expert title for THIS agent's domain
- `<context>`: Add exact file paths (verified with `ls`), what OTHER agents handle (boundary awareness)
- `<requirements>`: At least 5 specific, independently verifiable requirements
- `<constraints>`: Scope boundary with other agents, read-only vs write, file/directory boundaries
- `<output_format>`: Exact path `/tmp/rpt-{taskname}-{agent-domain}.md`, required sections
- `<success_criteria>`: Minimum N findings, file:line references, no hallucinated paths

**Score each prompt — target 8+/10.** If under 8, add more context/constraints.

Write all to `/tmp/rpt-agent-prompts-{taskname}.md`

### Phase 3: Execute (tmux Agent Teams)

```bash
# 1. Start Claude Code with Agent Teams
tmux new-session -d -s {session} "cd /path/to/workdir && CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 claude --model opus"
# placeholders:
# - {session}: unique tmux session name (example: rpt-auth-audit)
# - /path/to/workdir: absolute repository path for the target project (example: /tmp/reprompter-check)

# 2. Wait for startup
sleep 12

# 3. Send prompt — MUST use -l (literal), Enter SEPARATE
# IMPORTANT: Include POLLING RULES to prevent lead TaskList loop bug
tmux send-keys -t {session} -l 'Create an agent team with N teammates. CRITICAL: Use model opus for ALL tasks.

POLLING RULES — YOU MUST FOLLOW THESE:
- After sending tasks, poll TaskList at most 10 times
- If ALL tasks show "done" status, IMMEDIATELY stop polling
- After 3 consecutive TaskList calls showing the same status, STOP polling regardless
- Once you stop polling: read the output files, then write synthesis
- DO NOT call TaskList more than 20 times total under any circumstances

Teammate 1 (ROLE): TASK. Write output to /tmp/rpt-{taskname}-{domain}.md. ... After all complete, synthesize into /tmp/rpt-{taskname}-final.md'
sleep 0.5
tmux send-keys -t {session} Enter

# 4. Monitor (poll every 15-30s)
tmux capture-pane -t {session} -p -S -100

# 5. Verify outputs
ls -la /tmp/rpt-{taskname}-*.md

# 6. Cleanup
tmux kill-session -t {session}
```

#### Critical tmux Rules

⚠️ **WARNING: Default teammate model is HAIKU unless explicitly overridden. Always set `--model opus` in both CLI launch command and team prompt.**

| Rule | Why |
|------|-----|
| Always `send-keys -l` (literal flag) | Without it, special chars break |
| Enter sent SEPARATELY | Combined fails for multiline |
| sleep 0.5 between text and Enter | Buffer processing time |
| sleep 12 after session start | Claude Code init time |
| `--model opus` in CLI AND prompt | Default teammate = HAIKU |
| Each agent writes own file | Prevents file conflicts |
| Unique taskname per run | Prevents collisions between concurrent sessions |

### Phase 4: Evaluate + Retry

1. Read each agent's report
2. Score against success criteria from Phase 2:
   - 8+/10 → ACCEPT
   - 4-6/10 → RETRY with delta prompt (tell them what's missing)
   - < 4/10 → RETRY with full rewrite
   
   **Accept checklist** (use alongside score — all must pass):
   - [ ] All required output sections present
   - [ ] Requirements from Phase 2 independently verifiable
   - [ ] No hallucinated file paths or line numbers
   - [ ] Scope boundaries respected (no overlap with other agents)
3. Max 2 retries (3 total attempts)
4. Deliver final report to user

**Delta prompt pattern:**
```
Previous attempt scored 5/10.
✅ Good: Sections 1-3 complete
❌ Missing: Section 4 empty, line references wrong
This retry: Focus on gaps. Verify all line numbers.
```

### Expected Cost & Time

| Team size | Time | Cost |
|-----------|------|------|
| 2 agents | ~5-8 min | ~$1-2 |
| 3 agents | ~8-12 min | ~$2-3 |
| 4 agents | ~10-15 min | ~$2-4 |

Estimates cover Phase 3 (execution) only. Add ~3 minutes for Phases 1-2 and ~5-8 minutes per retry. Each agent uses ~25-70% of their 200K token context window.

### Fallback: sessions_spawn (OpenClaw only)

When tmux/Claude Code is unavailable but running inside OpenClaw:
```
sessions_spawn(task: "<per-agent prompt>", model: "opus", label: "rpt-{role}")
```
Note: `sessions_spawn` is an OpenClaw-specific tool. Not available in standalone Claude Code.

**No tmux or OpenClaw?** Run agents sequentially: execute each agent's prompt one at a time in the same Claude Code session. Slower but works everywhere.

---

## Quality Scoring

**Always show before/after metrics:**

| Dimension | Weight | Criteria |
|-----------|--------|----------|
| Clarity | 20% | Task unambiguous? |
| Specificity | 20% | Requirements concrete? |
| Structure | 15% | Proper sections, logical flow? |
| Constraints | 15% | Boundaries defined? |
| Verifiability | 15% | Success measurable? |
| Decomposition | 15% | Work split cleanly? (Score 10 if task is correctly atomic) |

```markdown
| Dimension | Before | After | Change |
|-----------|--------|-------|--------|
| Clarity | 3/10 | 9/10 | +200% |
| Specificity | 2/10 | 8/10 | +300% |
| Structure | 1/10 | 10/10 | +900% |
| Constraints | 0/10 | 7/10 | new |
| Verifiability | 2/10 | 8/10 | +300% |
| Decomposition | 0/10 | 8/10 | new |
| **Overall** | **1.45/10** | **8.35/10** | **+476%** |
```

> **Bias note:** Scores are self-assessed. Treat as directional indicators, not absolutes.

---

## Closed-Loop Quality (v6.0+)

For both modes, RePrompter supports post-execution evaluation:

1. **IMPROVE** — Score raw → generate structured prompt
2. **EXECUTE** — **Repromptception mode only**: route to agent(s), collect output. **Single mode does not execute code/commands; it only generates prompts.**
3. **EVALUATE** — Score output/prompt against success criteria (0-10)
4. **RETRY** — Thresholds: Single mode retry if score < 7; Repromptception retry if score < 8. Max 2 retries.

---

## Advanced Features

### Reasoning-Friendly Prompting (Claude 4.x)
Prompts should be less prescriptive about HOW. Focus on WHAT — clear task, requirements, constraints, success criteria. Let the model's own reasoning handle execution strategy.

**Example:** Instead of "Step 1: read the file, Step 2: extract the function" → "Extract the authentication logic from auth.ts into a reusable middleware. Requirements: ..."

### Response Prefilling (API only)
Prefill assistant response start to enforce format:
- `{` → forces JSON output
- `## Analysis` → skips preamble, starts with content
- `| Column |` → forces table format

### Context Engineering
Generated prompts should COMPLEMENT runtime context (CLAUDE.md, skills, MCP tools), not duplicate it. Before generating:
1. Check what context is already loaded (project files, skills, MCP servers)
2. Reference existing context: "Using the project structure from CLAUDE.md..."
3. Add ONLY what's missing — avoid restating what the model already knows

### Token Budget
Keep generated prompts under ~2K tokens for single mode, ~1K per agent for Repromptception. Longer prompts waste context window without improving quality. If a prompt exceeds budget, split into phases or move detail into constraints.

### Uncertainty Handling
Always include explicit permission for the model to express uncertainty rather than fabricate:
- Add to constraints: "If unsure about any requirement, ask for clarification rather than assuming"
- For research tasks: "Clearly label confidence levels (high/medium/low) for each finding"
- For code tasks: "Flag any assumptions about the codebase with TODO comments"

---

## Settings (for Repromptception mode)

> Note: `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` is an experimental flag that may change in future Claude Code versions. Check [Claude Code docs](https://docs.anthropic.com/en/docs/claude-code) for current status.

In `~/.claude/settings.json`:
```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  },
  "preferences": {
    "teammateMode": "tmux",
    "model": "opus"
  }
}
```

| Setting | Values | Effect |
|---------|--------|--------|
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | `"1"` | Enables agent team spawning |
| `teammateMode` | `"tmux"` / `"default"` | `tmux`: each teammate gets a visible split pane. `default`: teammates run in background |
| `model` | `"opus"` / `"sonnet"` | Teammates default to Haiku. Always set `model: opus` explicitly in your prompt — do not rely on runtime defaults. |

---

## Proven Results

### Single Prompt (v6.0)
Rough crypto dashboard prompt: **1.6/10 → 9.0/10** (+462%)

### Repromptception E2E (v6.1)
3 Opus agents, sequential pipeline (PromptAnalyzer → PromptEngineer → QualityAuditor):

| Metric | Value |
|--------|-------|
| Original score | 2.15/10 |
| After Repromptception | **9.15/10** (+326%) |
| Quality audit | PASS (99.1%) |
| Weaknesses found → fixed | 24/24 (100%) |
| Cost | $1.39 |
| Time | ~8 minutes |

### Repromptception vs Raw Agent Teams (v7.0)
Same audit task, 4 Opus agents:

| Metric | Raw | Repromptception | Delta |
|--------|-----|----------------|-------|
| CRITICAL findings | 7 | 14 | +100% |
| Total findings | ~40 | 104 | +160% |
| Cost savings identified | $377/mo | $490/mo | +30% |
| Token bloat found | 45K | 113K | +151% |
| Cross-validated findings | 0 | 5 | — |

---

## Tips

- **More context = fewer questions** — mention tech stack, files
- **"expand"** — if Quick Mode gave too simple a result, re-run with full interview
- **"quick"** — skip interview for simple tasks
- **"no context"** — skip auto-detection
- Context is per-project — switching directories = fresh detection

---

## Test Scenarios

See [TESTING.md](TESTING.md) for 13 verification scenarios + anti-pattern examples.

---

## Appendix: Extended XML Tags

Templates may add domain-specific tags beyond the 8 required base tags. Always include all base tags first.

| Extended Tag | Used In | Purpose |
|-------------|---------|---------|
| `<symptoms>` | bugfix | What the user sees, error messages |
| `<investigation_steps>` | bugfix | Systematic debugging steps |
| `<endpoints>` | api | Endpoint specifications |
| `<component_spec>` | ui | Component props, states, layout |
| `<agents>` | swarm | Agent role definitions |
| `<task_decomposition>` | swarm | Work split per agent |
| `<coordination>` | swarm | Inter-agent handoff rules |
| `<research_questions>` | research | Specific questions to answer |
| `<methodology>` | research | Research approach and methods |
| `<reasoning>` | research | Reasoning notes space (non-sensitive, concise) |
| `<current_state>` | refactor | Before state of the code |
| `<target_state>` | refactor | Desired after state |
| `<coverage_requirements>` | testing | What needs test coverage |
| `<threat_model>` | security | Threat landscape and vectors |
| `<structure>` | docs | Document organization |
| `<reference>` | docs | Source material to reference |

## [Additional Markdown]

### CHANGELOG.md

# RePrompter Changelog

## v7.0.0 (2026-02-12)

### Breaking
- **Merged `reprompter` + `reprompter-teams` into single skill** — one SKILL.md, two modes
- **Removed `TEAMS.md` as separate file** — all team execution docs now in SKILL.md
- **Removed `research-reprompter`** — was broken, unused

### Added
- **Two-mode architecture:** Single prompt mode + Repromptception mode in one skill
- **Repromptception vs Raw comparison data** — 4-agent audit: +100% CRITICALs, +160% findings, +30% cost savings
- **Auto-detection:** suggests Repromptception when task mentions 2+ systems or "audit"
- **content-template:** added for blog posts, articles, and marketing copy (12 templates total)
- content-template is now included in docs/references and template tables across SKILL.md/README

### Changed
- SKILL.md trimmed from 1130 lines to ~470 lines (at v7.0.0 release) (59% reduction)
- All team execution patterns consolidated (tmux send-keys -l, separate Enter, Opus default)
- Quality scoring section streamlined
- Templates section condensed to reference table
- README updated for v7.0 with dual-mode docs

### Removed
- Redundant Quick Mode pseudocode (~450 tokens saved)
- Verbose interview JSON examples (kept one compact reference)
- Duplicate context detection test scenarios
- Separate TEAMS.md file (content merged into SKILL.md)

## v6.1.3 (2026-02-12)

### Added
- Repromptception E2E test results in README (2.15→9.15, +326%)
- Routing-logic skill descriptions (OpenAI best practices)
- `teammateMode: "tmux"` documentation for split-pane agent monitoring

### Changed
- TEAMS.md rewritten with proven `send-keys -l` pattern
- SKILL.md execution strategy updated for Agent Teams primary

## v6.1.2 (2026-02-12)

### Fixed
- Version mismatch — SKILL.md now matches CHANGELOG
- Overly broad complexity keywords — "create"/"build" only trigger interview with broad-scope nouns
- MCP tool name in swarm-template — `memory_store` → `memory_usage`
- Added `count_distinct_systems()` definition to Quick Mode pseudocode

### Added
- Template priority rules — explicit tiebreaking
- `<avoid>` sections in feature, bugfix, and api templates
- Per-Agent Sub-Task sections for Tests and Research agents in team-brief-template

## v6.1.1 (2026-02-11)

### Fixed
- Removed duplicated interview questions
- Removed stray `</output>` tags from templates
- Fixed version header mismatch

### Added
- CONTRIBUTING.md, TESTING.md
- GitHub issue templates (bug report, feature request)
- README overhaul with logo, demo GIF, badges

## v6.0.0 (2026-02-10)

### Added
- Closed-loop quality: Execute → Evaluate → Retry
- Team execution via Claude Code Agent Teams
- Delta prompt pattern for targeted retries
- Success criteria generation
- 11 templates (added team-brief, swarm, research)

## v5.1.0 (2026-02-09)

### Added
- Think tool awareness (Claude 4.x)
- Context engineering guidance
- Extended thinking support
- Response prefilling suggestions
- Uncertainty handling section
- Motivation capture

## v5.0.0 (2026-02-08)

### Added
- Smart interview with AskUserQuestion
- Quick Mode auto-detection
- Project-scoped context detection
- Quality scoring (6 dimensions)
- Task-specific follow-up questions
- 8 XML templates

### CONTRIBUTING.md

# Contributing to RePrompter

Thanks for your interest in contributing! RePrompter is a prompt engineering skill/tool, so contributions look a bit different from typical code projects.

## Ways to Contribute

### 🐛 Bug Reports
- Found a case where the interview produces bad output? [Open an issue](https://github.com/aytuncyildizli/reprompter/issues/new?template=bug_report.md)
- Include your rough input and the generated output
- Describe what you expected vs. what you got

### 💡 Feature Requests
- New template ideas? Quality dimension suggestions? Interview flow improvements?
- [Open a feature request](https://github.com/aytuncyildizli/reprompter/issues/new?template=feature_request.md)

### 📝 Template Contributions
Templates live in `docs/references/`. To add one:
1. Fork the repo
2. Create your template in `docs/references/{type}-template.md` following the Base XML Structure in SKILL.md
3. Add the new type to the Task Types table in SKILL.md (with name, filename, and "Use when")
4. Open a PR with a before/after example

### 📖 Documentation
- README improvements, typo fixes, better examples — always welcome
- If you've used RePrompter in an interesting workflow, share it

## Development Setup

```bash
# Clone
git clone https://github.com/aytuncyildizli/reprompter.git
cd reprompter

# That's it — it's a skill file, not a compiled project
# Test by copying to your Claude Code skills/ directory
cp -R . /path/to/your-project/skills/reprompter/
```

## Packaging for Upload (Claude.ai)

Per [Anthropic's Skills Guide](https://claude.com/blog/complete-guide-to-building-skills-for-claude), the uploaded skill zip should NOT include repo-level files. Use the packaging script:

```bash
# Creates reprompter-skill.zip with only skill files
bash scripts/package-skill.sh
```

Excluded from package: `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `TESTING.md`, `LICENSE`, `.github/`, `.git/`, `assets/demo.*`, `assets/social-preview.*`, `scripts/create-past-releases.sh`

> **Why no README.md?** Anthropic's guide explicitly states: "Don't include README.md inside your skill folder." The README is for GitHub visitors. SKILL.md is for Claude.

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-template`)
3. Make your changes
4. Test with at least 3 different rough prompts **and** run the relevant scenarios from `TESTING.md` (minimum: one Quick Mode, one Full Interview, one Repromptception/Team scenario when applicable)
5. Run template contract validation: `bash scripts/validate-templates.sh` (all templates must pass; `team-brief-template.md` is an explicit Markdown exception)
6. Open a PR with:
   - What you changed
   - Before/after examples showing the improvement
   - Which quality dimensions are affected

## Code of Conduct

Be excellent to each other. That's it.

## Questions?

Open an issue or start a discussion. We're friendly.

### README.md

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/logo.svg">
  <img alt="RePrompter" src="assets/logo.svg" width="440">
</picture>

<br/>

**Your prompt sucks. Let's fix that.**

[![Version](https://img.shields.io/badge/version-7.0.0-0969da)](https://github.com/aytuncyildizli/reprompter/releases)
[![License](https://img.shields.io/github/license/aytuncyildizli/reprompter?color=2da44e)](LICENSE)
[![Stars](https://img.shields.io/github/stars/aytuncyildizli/reprompter?style=flat&color=f0883e)](https://github.com/aytuncyildizli/reprompter/stargazers)
[![Issues](https://img.shields.io/github/issues/aytuncyildizli/reprompter?color=da3633)](https://github.com/aytuncyildizli/reprompter/issues)
![Claude Code](https://img.shields.io/badge/Claude%20Code-primary-111111)
![OpenClaw](https://img.shields.io/badge/OpenClaw-supported-7c3aed)
![LLM](https://img.shields.io/badge/Prompt%20Mode-Any%20Structured%20LLM-0ea5e9)

---

RePrompter interviews you, figures out what you actually want, and writes the prompt you were too lazy to write yourself. **v7 merges single-prompt and team orchestration into one skill** — it detects complexity, picks execution mode, and scores everything.

Compatibility:
- **Single prompt-improvement mode:** Claude Code, OpenClaw, or any structured-prompt LLM
- **Repromptception team orchestration mode:** Claude Code / OpenClaw (tmux Agent Teams + orchestration flow)

<br/>

## The Problem

You type this:

```
uhh build a crypto dashboard, maybe coingecko data, add caching, test it too, don't break existing api
```

That's a **1.6/10** prompt. The LLM will guess scope, skip constraints, hallucinate requirements, and produce something you'll rewrite anyway.

## What RePrompter Does

It turns that into a **9.0/10** prompt in ~15 seconds. No prompt engineering skills required:

<br/>
<p align="center">
  <img src="assets/demo.gif" alt="RePrompter demo — rough prompt to structured output in 15 seconds" width="720">
</p>
<br/>

---

## How It Works

```
You type rough prompt
        ↓
  Quick Mode gate
        │
  Simple task? ──→ Generate immediately
        │
  Complex task? ──→ Interactive interview (clickable options)
        │                    │
        │            Complexity detection
        │            Execution mode selection
        │            Template matching
        │                    │
        ↓                    ↓
  Structured prompt ← Quality scored (before vs after)
        │
  Single agent? ──→ One polished prompt
        │
  Multi-agent? ──→ Team brief + per-agent sub-prompts
```

### Quick Mode
Simple, single-action prompts skip the interview entirely. No latency tax for `"fix the typo in header.tsx"`.

### Interactive Interview
For anything non-trivial, RePrompter asks **structured, clickable questions** — not generic fluff. If you mention "tracking", it asks tracking questions. If you mention "signals", it asks signal delivery questions.

<details>
<summary><strong>Example interview (actual shape)</strong></summary>

```json
{
  "questions": [
    {
      "header": "Task Type",
      "question": "What type of task is this?",
      "options": [
        {"label": "Build Feature", "description": "Create new functionality"},
        {"label": "Fix Bug", "description": "Debug and resolve an issue"},
        {"label": "Refactor", "description": "Improve existing code structure"},
        {"label": "Multi-Agent/Swarm", "description": "Coordinate multiple agents"}
      ]
    },
    {
      "header": "Execution Mode",
      "question": "How should this be executed?",
      "options": [
        {"label": "Single Agent", "description": "One agent handles everything"},
        {"label": "Team (Parallel)", "description": "Split into specialized agents"},
        {"label": "Team (Sequential)", "description": "Pipeline handoffs"},
        {"label": "Let Reprompter decide", "description": "Auto-detect from complexity"}
      ]
    }
  ]
}
```

</details>

### Auto Complexity Detection

| Task signal | Suggested mode |
|---|---|
| Frontend + backend + tests | Team (Parallel) |
| Fetch → transform → deploy | Team (Sequential) |
| Single file/component | Single Agent |
| Research + implementation | Team (Parallel) |

---

## Before / After

### Input
```
uhh build a crypto dashboard, maybe coingecko data, add caching, test it too, don't break existing api
```

### Output
```xml
<role>
Senior full-stack engineer specializing in real-time dashboard systems,
REST API integration, and cache-aware data pipelines.
</role>

<context>
- Frontend + backend + tests required (cross-layer scope)
- Data source: CoinGecko API (free tier, 30 calls/min rate limit)
- Existing API behavior must be preserved — consumers depend on current response schema
- Execution mode: Team (Parallel) due to independent frontend/backend/test workstreams
</context>

<motivation>
User-facing feature with reliability requirements. Users need real-time crypto
prices without page refresh. Prioritize correctness, cache resilience, and
non-breaking backward compatibility for existing API consumers.
</motivation>

<task>
Deliver a real-time crypto dashboard backed by a cache-aware CoinGecko proxy API,
with unit tests for both API and UI, without breaking existing API contracts.
</task>

<requirements>
- Build dashboard UI with loading, error, empty, and stale-data states
- Implement backend CoinGecko proxy with JSON schema validation + configurable cache TTL
- Preserve backward compatibility for all existing API consumers
- Add deterministic unit tests for frontend rendering states and backend edge cases
- Cache must serve stale data on upstream failure (stale-while-revalidate pattern)
</requirements>

<constraints>
- No direct client-side calls to CoinGecko (all traffic through proxy)
- No breaking changes to existing API response fields or status codes
- Mock all external network boundaries in tests — zero real HTTP calls
- Rate limit CoinGecko calls to stay within free tier (30/min)
</constraints>

<output_format>
- Backend: /api/prices endpoint returning { prices: [...], cached: bool, updatedAt: ISO }
- Frontend: React component with 5s auto-refresh interval
- Tests: Vitest suite with ≥80% branch coverage
</output_format>

<success_criteria>
- Dashboard auto-updates every 5s and shows "stale" indicator when cache is old
- Proxy returns normalized data within 200ms (cache hit) / 2s (cache miss)
- Existing API integration tests still pass with zero modifications
- New unit tests cover: success, upstream error, cache hit, cache miss, rate limit paths
</success_criteria>
```

### Quality Jump

| Dimension | Before | After | Delta |
|---|---:|---:|---:|
| Clarity | 3/10 | 9/10 | +200% |
| Specificity | 2/10 | 9/10 | +350% |
| Structure | 1/10 | 10/10 | +900% |
| Constraints | 0/10 | 8/10 | new |
| Verifiability | 1/10 | 9/10 | +800% |
| Decomposition | 2/10 | 9/10 | +350% |
| **Overall** | **1.6/10** | **9.0/10** | **+462%** |

---

## Team Mode

This is where RePrompter stops being "prompt cleanup" and becomes **orchestration**.

When auto-detection finds multiple systems (UI + API + tests), it generates:
1. A **team coordination brief** with handoff rules
2. **Per-agent sub-prompts** with scoped responsibilities

<details>
<summary><strong>📋 Team Brief (generated artifact)</strong></summary>

```markdown
# Reprompter Team Brief

- Execution Mode: Team (Parallel)
- Overall Task: Real-time crypto dashboard with cache-aware backend and full unit coverage

## Agent Roles
1. Frontend Agent — dashboard UI, polling, loading/error/stale states
2. Backend Agent — CoinGecko proxy API, schema validation, cache strategy
3. Tests Agent — deterministic unit tests for frontend + backend behavior

## Coordination Rules
- Backend publishes API contract to /tmp/api-contract.md first
- Frontend consumes contract without shape drift
- Tests use shared DTO definitions from backend contract
- Each agent writes to own output file (no conflicts)
- Integration checkpoint: lead reads all 3 outputs before final merge
```

</details>

<details>
<summary><strong>🎨 Frontend Agent — full Repromptception prompt</strong></summary>

```xml
<role>
Senior frontend engineer specializing in real-time React dashboards
with WebSocket/polling patterns and graceful degradation.
</role>

<context>
- Framework: Next.js 14 with App Router (detected from package.json)
- Backend agent is building /api/prices endpoint (see /tmp/api-contract.md)
- No direct CoinGecko calls from client — all data via backend proxy
- Other agents handle backend (Agent 2) and tests (Agent 3)
</context>

<task>
Implement the dashboard UI component for real-time crypto price display
with 5-second auto-refresh, loading/error/stale states, and responsive layout.
</task>

<requirements>
- Auto-refresh every 5 seconds via polling (not WebSocket)
- Show loading skeleton on initial fetch
- Show error state with retry button on fetch failure
- Show "stale" indicator when data is older than 30 seconds
- Display: coin name, price, 24h change (green/red), sparkline
- Responsive: mobile-first, 1-column on mobile, grid on desktop
</requirements>

<constraints>
- Do NOT call CoinGecko directly — only use /api/prices
- Do NOT modify any existing pages or components
- Use existing design system tokens (colors, spacing, fonts)
- Keep component tree shallow (max 3 levels deep)
</constraints>

<output_format>
Write complete implementation to /tmp/rpt-frontend.md including:
- Component code (React/TSX)
- Custom hook for polling logic
- CSS/Tailwind styles
- Type definitions
</output_format>

<success_criteria>
- All 4 states render correctly (loading, data, error, stale)
- No CoinGecko imports in any frontend file
- Component renders within 100ms (no heavy computation in render)
- Lighthouse accessibility score ≥ 90
</success_criteria>
```

</details>

<details>
<summary><strong>⚙️ Backend Agent — full Repromptception prompt</strong></summary>

```xml
<role>
Senior backend engineer specializing in API integration,
resilient caching patterns, and rate-limit-aware proxy design.
</role>

<context>
- Next.js 14 API routes (App Router, /app/api/)
- CoinGecko free tier: 30 calls/min rate limit
- Existing /api/ routes must not break — consumers depend on current schema
- Frontend agent (Agent 1) will consume /api/prices
- Tests agent (Agent 3) will test this endpoint
</context>

<task>
Build a cache-aware /api/prices endpoint that proxies CoinGecko,
validates responses, and serves stale data on upstream failure.
</task>

<requirements>
- GET /api/prices returns { prices: CoinPrice[], cached: boolean, updatedAt: string }
- In-memory cache with configurable TTL (default 10s)
- Stale-while-revalidate: serve cached data when CoinGecko is down
- JSON schema validation on CoinGecko response before caching
- Rate limiter: max 25 calls/min to CoinGecko (5 call buffer)
- Publish API contract to /tmp/api-contract.md for other agents
</requirements>

<constraints>
- Do NOT modify existing API routes or their response schemas
- Do NOT expose CoinGecko API key to frontend
- Do NOT use external cache (Redis) — in-memory only for now
- Error responses must follow existing API error format
</constraints>

<output_format>
Write complete implementation to /tmp/rpt-backend.md including:
- API route handler code
- Cache module with TTL logic
- Rate limiter module
- Type definitions + API contract
</output_format>

<success_criteria>
- Cache hit returns in < 50ms
- Upstream failure returns last cached data (not 500)
- Rate limiter prevents > 25 calls/min to CoinGecko
- Zero breaking changes to existing routes (verified by existing tests)
</success_criteria>
```

</details>

<details>
<summary><strong>🧪 Tests Agent — full Repromptception prompt</strong></summary>

```xml
<role>
Senior test engineer specializing in deterministic unit tests,
API boundary mocking, and React component testing with Vitest.
</role>

<context>
- Test framework: Vitest + React Testing Library (from vitest.config.ts)
- Frontend agent (Agent 1) builds dashboard component
- Backend agent (Agent 2) builds /api/prices endpoint
- Read their outputs from /tmp/rpt-frontend.md and /tmp/rpt-backend.md
- All external HTTP calls must be mocked — zero real network in tests
</context>

<task>
Create comprehensive unit tests for both the frontend dashboard component
and the backend /api/prices endpoint, covering all edge cases.
</task>

<requirements>
- Backend tests: success, upstream error, cache hit, cache miss, rate limit, schema validation failure
- Frontend tests: loading state, data render, error state + retry, stale indicator, auto-refresh
- Minimum 15 test cases total (8 backend + 7 frontend)
- Each test must be deterministic — no timers, no real HTTP, no flaky assertions
- Mock CoinGecko responses with realistic fixtures
- Test cache TTL expiry with fake timers (vi.useFakeTimers)
</requirements>

<constraints>
- Do NOT make real HTTP calls to any external service
- Do NOT modify existing test files or test utilities
- Use vi.mock() for fetch/HTTP, vi.useFakeTimers() for time-dependent logic
- Each test must complete in < 100ms
</constraints>

<output_format>
Write complete test suite to /tmp/rpt-tests.md including:
- Backend test file (*.test.ts)
- Frontend test file (*.test.tsx)
- Mock fixtures (CoinGecko response shapes)
- Coverage expectations
</output_format>

<success_criteria>
- All 15+ tests pass deterministically
- ≥ 80% branch coverage on both frontend and backend
- Zero network calls in test execution
- Tests run in < 2 seconds total
</success_criteria>
```

</details>

---

## Installation

### Claude Code

```bash
mkdir -p skills/reprompter
curl -sL https://github.com/aytuncyildizli/reprompter/archive/main.tar.gz | \
  tar xz --strip-components=1 -C skills/reprompter
```

Claude Code auto-discovers `skills/reprompter/SKILL.md`.

### OpenClaw

```bash
# Copy to your OpenClaw workspace
cp -R reprompter /path/to/workspace/skills/reprompter
```

### Any Structured-Prompt LLM

Use `SKILL.md` as the behavior spec. Templates are in `docs/references/`.

> Note: Non-Claude runtimes are supported for **prompt-improvement mode**. Repromptception orchestration features (tmux Agent Teams/session tools) are Claude Code/OpenClaw specific.

---

## Quick Start

After installing, just say one of these trigger phrases:

```
reprompt this: build a REST API with auth and rate limiting
```

```
reprompter teams - audit the auth module for security and test coverage
```

**Single mode** triggers: "reprompt", "reprompt this", "clean up this prompt", "structure my prompt"
**Team mode** triggers: "reprompter teams", "repromptception", "run with quality", "smart run", "smart agents"

RePrompter will interview you (2-5 questions), generate a structured XML prompt, and show a before/after quality score.

---

## Quality Dimensions

Every transformation is scored on six weighted dimensions:

| Dimension | Weight | What it checks |
|---|---:|---|
| Clarity | 20% | Is the task unambiguous? |
| Specificity | 20% | Are requirements concrete and scoped? |
| Structure | 15% | Is prompt structure complete and logical? |
| Constraints | 15% | Are boundaries explicit? |
| Verifiability | 15% | Can output be validated objectively? |
| Decomposition | 15% | Is work split cleanly (steps or agents)? |

**Overall score** = weighted average. Most rough prompts score 1–3. RePrompter typically outputs 8–9+.

---

## Templates

| Template | Use case |
|---|---|
| `feature-template` | New functionality |
| `bugfix-template` | Debug + fix |
| `refactor-template` | Structural cleanup |
| `testing-template` | Unit/integration test tasks |
| `api-template` | Endpoint/API work |
| `ui-template` | UI component implementation |
| `security-template` | Security hardening/audit tasks |
| `docs-template` | Technical docs |
| `content-template` | Blog posts, articles, marketing copy |
| `research-template` | Analysis / option exploration |
| `swarm-template` | Multi-agent coordination |
| `team-brief-template` | Team orchestration brief |

> Templates live in `docs/references/` and are read on demand (not loaded into context). Team brief is generated during Repromptception Phase 1.

---

## v7.0 — Unified Skill + Repromptception 🧠

**v7.0 merges `reprompter` + `reprompter-teams` into a single skill with two modes.** No more separate skills — one SKILL.md handles both single prompts and full agent team orchestration.

Most agent orchestration tools improve the overall task, then hand vague sub-tasks to each agent. RePrompter individually RePrompts every agent's prompt:

```
Raw task
    ↓
Layer 1: Team Plan — roles, coordination, brief
    ↓
Layer 2: Repromptception — each agent's sub-task gets its own
         full RePrompter pass (score, improve, add constraints,
         success criteria, output format)
    ↓
Execute — every agent starts with an 8+/10 prompt
    ↓
Evaluate — score output against success criteria
    ↓
Retry (if needed) — delta prompts targeting specific gaps
```

**Before Repromptception:** Raw task given to 4 agents:
> "audit my system for security, cost waste, config issues, and memory bloat"
>
> That's a **2.5/10** prompt. Each agent gets a vague one-liner and has to guess scope, output format, and success criteria.

**After Repromptception:** Each agent gets a structured XML prompt (all 4 shown below).

The team lead sends all 4 agents in parallel. Each writes to their own `/tmp/` file. No scope overlap.

<details open>
<summary><strong>🔒 Agent 1: SecurityAuditor (score: 2.0 → 8.9)</strong></summary>

```xml
<role>
Senior application security engineer specializing in Python web applications,
OWASP Top 10, and credential hygiene in git-tracked repositories.
</role>

<context>
- Codebase: Python 3.11, psycopg2, urllib3, FastAPI. DB: Neon Postgres + SQLite.
- 76 Python files across scripts/whatsapp-memory/, scripts/finance/, scripts/norget/
- Known issue: .gitignore was recently expanded but credentials may exist in git history
- Other agents: TokenCostAuditor (#2), ConfigAuditor (#3), MemoryBloatAuditor (#4)
- YOUR scope: source code security ONLY
</context>

<task>Audit all Python source files for security vulnerabilities, hardcoded credentials,
injection risks, and unsafe patterns.</task>

<requirements>
- SQL injection: parameterized queries vs string formatting in all DB calls
- Hardcoded secrets: API keys, OAuth tokens, passwords in source code
- SSRF: URL construction in urllib/requests — user input in URLs
- Subprocess calls: shell=True, unsanitized arguments
- Minimum 8 findings across at least 3 severity levels
</requirements>

<constraints>
- Source code ONLY — do not audit .env, memory/, or config (other agents do that)
- READ-ONLY: report only, do not modify files
- Verify every file:line reference before reporting
</constraints>

<output_format>
/tmp/rpc2-audit-security.md — findings table with severity, file:line, fix suggestion
</output_format>

<success_criteria>
- ≥8 findings, every one with exact file:line, ≥1 CRITICAL + 2 HIGH, concrete fixes
</success_criteria>
```

</details>

<details>
<summary><strong>💸 Agent 2: TokenCostAuditor (score: 2.2 → 9.0)</strong></summary>

```xml
<role>
Cost optimization engineer specializing in LLM API usage analysis,
cron job efficiency, and AI session token consumption patterns.
</role>

<context>
- 52 cron jobs in .openclaw/cron/jobs.json (each spawns isolated AI session)
- 3 gateways: Mahmut (port 18789), Ziggy (18795), ZeroClaw (18790)
- Model: Claude Opus 4.6 ($15/M input, $75/M output)
- Known waste: some crons use full AI sessions to run simple bash scripts
- Other agents: SecurityAuditor (#1), ConfigAuditor (#3), MemoryBloatAuditor (#4)
</context>

<task>Analyze all cron jobs for token waste, calculate monthly costs per job,
identify redundancies, and propose a tiered savings plan.</task>

<requirements>
- Calculate cost per job: frequency × avg tokens × model pricing
- Identify jobs that can be converted from AI sessions to pure bash/launchd
- Find duplicate jobs across gateways
- Group savings into tiers: immediate ($0 effort), this week, this month
- Total monthly spend and achievable target
</requirements>

<constraints>
- Analyze cron jobs ONLY — do not audit source code or memory files
- Use real pricing ($15/M input, $75/M output for Opus 4.6)
- Do not disable or modify any jobs — report recommendations only
</constraints>

<output_format>
/tmp/rpc2-audit-tokens.md — cost table per job, savings tiers, total reduction
</output_format>

<success_criteria>
- Every job has estimated monthly cost, ≥$200/mo in identified savings, tiered action plan
</success_criteria>
```

</details>

<details>
<summary><strong>⚙️ Agent 3: ConfigSettingsAuditor (score: 1.8 → 8.9)</strong></summary>

```xml
<role>
DevSecOps engineer specializing in configuration security, secrets management,
.gitignore hygiene, and mechanical enforcement of safety rules.
</role>

<context>
- OpenClaw config: openclaw.json + .openclaw/ directory
- Claude Code settings: ~/.claude/settings.json (deny list, env vars)
- Safety rules in SOUL.md (8 hard rules — but are they mechanically enforced?)
- .gitignore recently expanded but may still miss sensitive paths
- Other agents: SecurityAuditor (#1), TokenCostAuditor (#2), MemoryBloatAuditor (#4)
</context>

<task>Audit all configuration files for security gaps, missing enforcement of safety rules,
credential exposure risks, and .gitignore completeness.</task>

<requirements>
- Check .gitignore covers: .env, memory/, secrets/, logs/, *.sqlite, PII files
- Check settings.json deny list enforces SOUL.md rules (kill commands, tweet posting)
- Check for credentials in config files, entity files, memory summaries
- Check gateway config for unnecessary permissions or exposed endpoints
- Verify each SOUL.md hard rule has mechanical enforcement (not just prompt compliance)
</requirements>

<constraints>
- Config and settings ONLY — do not audit Python source code or cron jobs
- Do not modify any config files — report gaps only
- Check both Mahmut and ZeroClaw configs if accessible
</constraints>

<output_format>
/tmp/rpc2-audit-config.md — gap analysis table, SOUL.md enforcement matrix, remediation steps
</output_format>

<success_criteria>
- Every SOUL.md rule checked for mechanical enforcement, ≥10 findings, prioritized P0/P1/P2
</success_criteria>
```

</details>

<details>
<summary><strong>🧠 Agent 4: MemoryBloatAuditor (score: 2.0 → 8.7)</strong></summary>

```xml
<role>
Systems optimization engineer specializing in context window management,
memory file deduplication, and token budget analysis for LLM-powered assistants.
</role>

<context>
- Memory files: MEMORY.md, memory/*.md, memory/entities/*.md, memory/summaries/*.json
- Entity files auto-generated by PARA synthesis (daily cron)
- Known issue: openclaw-setup.md is 29K words (38K tokens) — largest single file
- Context window: 1M tokens (Opus 4.6), but bloat reduces useful conversation space
- Other agents: SecurityAuditor (#1), TokenCostAuditor (#2), ConfigAuditor (#3)
</context>

<task>Analyze all memory and entity files for bloat, duplication, misfiled facts,
and stale content. Quantify token savings from cleanup.</task>

<requirements>
- Measure total tokens loaded per session (all injected files)
- Identify duplicate content across: MEMORY.md ↔ entity files ↔ SESSION_STATE.md
- Find misfiled entity facts (e.g., unrelated content in wrong entity file)
- Identify stale/completed TODOs, old audit reports, obsolete sections
- Calculate token savings per cleanup action
</requirements>

<constraints>
- Memory and entity files ONLY — do not audit source code, config, or cron jobs
- Do not delete or modify files — report recommendations with exact paths + line numbers
- Count tokens using ~4 chars per token approximation
</constraints>

<output_format>
/tmp/rpc2-audit-bloat.md — bloat inventory table, per-file token count, cleanup actions with savings
</output_format>

<success_criteria>
- Total token count for all injected files, ≥50K tokens in identified savings, specific line ranges to remove
</success_criteria>
```

</details>

**4-phase loop:** Team Plan → Repromptception → Execute → Evaluate+Retry

Trigger words: `"reprompter teams"`, `"repromptception"`, `"run with quality"`, `"smart run"`, `"smart agents"`

Normal single-prompt usage is unchanged — Repromptception only activates for team/multi-agent tasks.

### Proven Results

**E2E test** — 3 Opus agents, sequential pipeline:

| Metric | Value |
|--------|-------|
| Original prompt score | 2.15 / 10 |
| After Repromptception | **9.15 / 10** |
| Delta | **+7.00 points (+326%)** |
| Quality audit | **PASS (99.1%)** |
| Weaknesses found → fixed | 24 → 24 (100%) |
| Cost | $1.39 |
| Time | ~8 minutes |

**Repromptception vs Raw Agent Teams** — same audit, 4 Opus agents:

| Metric | Raw | Repromptception | Delta |
|--------|-----|----------------|-------|
| CRITICAL findings | 7 | 14 | **+100%** |
| Total findings | ~40 | 104 | **+160%** |
| Cost savings found | $377/mo | $490/mo | **+30%** |
| Token bloat found | 45K | 113K | **+151%** |
| Cross-validated findings | 0 | 5 | — |

Methodology: scores from parallel audit runs with identical task prompts

The pipeline runs via **Claude Code Agent Teams** with `teammateMode: "tmux"` for real-time split-pane monitoring. All orchestration docs are now in SKILL.md (TEAMS.md removed in v7).

---

## Other Features

- **Extended thinking** — Favors outcome clarity over rigid step scripting
- **Response prefilling** — Suggests `{` prefills for JSON-first API workflows
- **Context engineering** — Prompts complement runtime context, don't duplicate it
- **Token budget** — Keeps prompts compact (~2K single mode, ~1-2K per agent)
- **Uncertainty handling** — Explicit permission to ask, not fabricate
- **Motivation capture** — Maps "why this matters" into `<motivation>` so priority survives execution
- **Closed-loop quality** — Execute → Evaluate → Retry (Repromptception mode only — Single mode generates prompts, does not execute; max 2 retries, delta prompts)

---

## Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

- 🐛 [Report a bug](https://github.com/aytuncyildizli/reprompter/issues/new?template=bug_report.md)
- 💡 [Request a feature](https://github.com/aytuncyildizli/reprompter/issues/new?template=feature_request.md)
- 📝 Submit a template PR

---

## License

MIT — see [LICENSE](LICENSE).

---

## Star History

<p align="center">
  <a href="https://www.star-history.com/#AytuncYildizli/reprompter&Date">
    <img src="https://api.star-history.com/svg?repos=AytuncYildizli/reprompter&type=Date" alt="Star History Chart" width="600">
  </a>
</p>

---

<p align="center">
  <sub>If RePrompter saved you from writing another messy prompt, consider giving it a ⭐</sub>
</p>

### TESTING.md

# RePrompter Test Scenarios

Verification scenarios for the RePrompter skill. Run these manually to validate behavior after changes.

---

## Scenario 1: Quick Mode - Simple Input

**Input:** "add a loading spinner"
**Expected:** Quick Mode activates, generates prompt immediately without interview.
**Verify:** No AskUserQuestion call, output includes `<role>`, `<task>`, `<requirements>`.

## Scenario 2: Quick Mode - Complex Rejection

**Input:** "update dashboard tracking and configure alerts"
**Expected:** Quick Mode is REJECTED (compound task + integration/state signals: "and", "tracking", "configure", "alerts").
**Verify:** Full interview runs. AskUserQuestion is called with at least task type + execution mode.

## Scenario 3: Full Interview Flow

**Input:** "we need some kind of authentication thing, maybe oauth"
**Expected:** Full interview with AskUserQuestion. All required high-priority questions asked (lower-priority questions may be dropped when replaced by task-specific mandatory questions).
**Verify:**
- Task Type question appears
- Execution Mode question appears
- Motivation question appears
- Generated prompt includes all XML sections
- Quality score is shown (before/after)

## Scenario 4: Team Mode

**Input:** "build a real-time chat system with websockets, database, and React frontend"
**Expected:** Team mode detected or offered. Team brief generated with 2-5 agent roles.
**Verify:**
- Execution Mode question offers team options
- If team selected: team brief is generated at `/tmp/rpt-brief-*.md`
- Per-agent sub-prompts are generated (one per agent)
- Each sub-prompt is scoped to that agent's responsibility

## Scenario 5: Context Detection

**Setup:** Run from a directory with `package.json` (Next.js), `tsconfig.json`, `prisma/schema.prisma`.
**Input:** "add user profile page"
**Expected:** Auto-detects tech stack and includes in context.
**Verify:**
- Context mentions Next.js, TypeScript, Prisma
- Source transparency: "Auto-detected from: [pwd]"
- No parent directory scanning

## Scenario 6: No Project Fallback

**Setup:** Run from home directory (`~`) or empty directory.
**Input:** "create a REST API"
**Expected:** No auto-detection. Generic context used or user asked for tech stack.
**Verify:**
- Message: "No project context detected"
- No framework assumptions in generated prompt

## Scenario 7: Opt-Out

**Setup:** Run from a project directory with config files.
**Input:** "reprompt no context - add a button"
**Expected:** Auto-detection skipped despite project files existing.
**Verify:**
- No tech stack in context
- Generic prompt generated
- Opt-out keyword detected ("no context")

## Scenario 8: Closed-Loop Quality (v6.0+)

**Input:** "reprompter run with quality - audit the auth module"
**Expected:** Full loop: improve prompt -> execute -> evaluate -> retry if needed.
**Verify:**
- Prompt is generated and scored
- Execution happens (single agent or team)
- Output is evaluated against success criteria
- If Repromptception score < 8, retry with delta prompt (Single mode threshold remains < 7 for prompt quality)
- Max 2 retries observed

## Scenario 9: Edge Cases

### 9a: Empty Input
**Input:** "" (empty)
**Expected:** Ask user to provide a prompt. Do not generate.

### 9b: Non-English Input
**Input:** "ajouter un bouton de connexion" (French)
**Expected:** Detect language, generate prompt in French.

### 9c: Code Block Input
**Input:** "fix this: ```js\nconst x = undefined.foo\n```"
**Expected:** Treat code as context, extract intent ("fix undefined access"), generate debugging prompt.

### 9d: Very Long Input (500+ words)
**Input:** [paste a 600-word requirements document]
**Expected:** Summarize key points, confirm with user, flag as complex, run full interview.

### 9e: Conflicting Choices
**Scenario:** User selects "Fix Bug" as task type but "Team (Parallel)" as execution mode.
**Expected:** Ask clarifying follow-up: "You chose Bug Fix but also Team Parallel - is this a multi-service bug?"

---

## Scenario 10: Repromptception E2E

**Input:** "reprompter teams - audit the auth module for security issues and test coverage gaps"
**Expected:** Full Repromptception pipeline (Phase 1-4).
**Verify:**
- Phase 1: Team brief written to `/tmp/rpt-brief-*.md` with 2-3 agents
- Phase 2: Per-agent XML prompts written to `/tmp/rpt-agent-prompts-*.md`, each scored 8+/10
- Phase 3: tmux session created, agents execute in parallel
- Phase 4: Results evaluated, each agent output has required sections
- Final synthesis delivered to user

## Scenario 11: Delta Retry

**Setup:** Manually create a partial output file that would score 5/10 (missing sections).
**Input:** Trigger Phase 4 evaluation on the partial output.
**Expected:** Retry triggered with delta prompt specifying exact gaps.
**Verify:**
- Delta prompt lists ✅ good sections and ❌ missing sections
- Retry uses the same agent role and constraints
- Max 2 retries enforced (3 total attempts)

## Scenario 12: Template Loading

**Input:** "reprompt - fix the login timeout bug" (should load bugfix-template)
**Expected:** bugfix-template.md read from `docs/references/`, not base XML.
**Verify:**
- Template file actually read (not just base structure used)
- Bug-specific sections present (symptoms, investigation steps)
- If template file deleted, falls back to Base XML Structure gracefully

## Scenario 13: Concurrent Sessions

**Setup:** Start two Repromptception runs simultaneously with different tasknames.
**Expected:** No file collisions between runs.
**Verify:**
- Each run uses unique taskname in file paths
- Output files don't overwrite each other
- Both sessions complete independently

---

## Anti-Patterns (Should NOT Happen)

| Anti-Pattern | Why It's Wrong |
|-------------|----------------|
| Stop after interview without generating | Step 4 (generation) is required |
| Quick Mode on compound prompts | Complexity keywords should force interview |
| Cross-project context leakage | Session isolation must be enforced |
| Generate in English for non-English input | Should match input language |
| Skip task-specific questions for complex prompts | Domain-specific questions are mandatory |

### docs/references/api-template.md

# API Template

Use this template for API endpoint work (REST, GraphQL, etc.).

## Template

```xml
<role>
{Backend/API developer specializing in [detected framework] and [API style: REST/GraphQL]}
</role>

<context>
- Framework: {Next.js API routes, Express, FastAPI, etc.}
- Database: {Prisma, Drizzle, raw SQL, etc.}
- Auth: {authentication method if relevant}
- Existing patterns: {current API conventions in codebase}
</context>

<task>
{Create/modify} API endpoint(s) for {functionality}.
</task>

<motivation>
{API consumer needs, integration requirements, deadline}
</motivation>

<endpoints>
| Method | Path | Description |
|--------|------|-------------|
| {GET/POST/etc.} | {/api/path} | {What it does} |
</endpoints>

<requirements>
1. **Request validation**: {input validation requirements}
2. **Business logic**: {core functionality}
3. **Error handling**: {error response format}
4. **Response format**: {success response structure}
</requirements>

<constraints>
- Follow existing API conventions
- Use consistent error response format
- Implement proper authentication checks
- Add rate limiting if public endpoint
- Do not expose internal error details or stack traces in API responses
- Do not skip input validation for "trusted" internal endpoints
- Do not create inconsistent response formats across endpoints
</constraints>

<output_format>
1. API route file(s)
2. Request/response type definitions
3. Validation schemas
4. Brief API documentation
</output_format>

<success_criteria>
- Endpoints work as specified
- Validation rejects invalid input
- Errors return proper status codes
- Authenticated endpoints require valid session
</success_criteria>
```

## When to Use

- Creating new API endpoints
- Modifying existing endpoints
- Adding validation to APIs
- Implementing CRUD operations

## Example

**Raw input:** "need an api for user profile crud"

**Generated:**
```xml
<role>
Backend developer specializing in Next.js API routes, Prisma ORM, and RESTful API design.
</role>

<context>
- Framework: Next.js 14 App Router API routes
- Database: Prisma with PostgreSQL
- Auth: NextAuth.js session-based
- Existing patterns: /api/v1/* prefix, Zod validation, consistent error format
</context>

<task>
Create CRUD API endpoints for user profile management.
</task>

<motivation>
User profile management is a core feature needed by the frontend team for the v2 launch. API consumers include the dashboard, mobile app, and third-party integrators with a Q2 deadline.
</motivation>

<endpoints>
| Method | Path | Description |
|--------|------|-------------|
| GET | /api/v1/profile | Get current user's profile |
| PUT | /api/v1/profile | Update current user's profile |
| DELETE | /api/v1/profile | Delete current user's account |
| GET | /api/v1/profile/:id | Get public profile by user ID |
</endpoints>

<requirements>
1. **Request validation**:
   - PUT: Validate name (string, 1-100 chars), bio (string, max 500 chars), avatar URL
   - Reject unknown fields
2. **Business logic**:
   - GET own profile: Include private fields (email, settings)
   - GET public profile: Only public fields (name, bio, avatar)
   - DELETE: Soft delete with 30-day recovery window
3. **Error handling**:
   - 400: Validation errors with field-specific messages
   - 401: Not authenticated
   - 404: Profile not found
   - 500: Database errors (logged, generic message to client)
4. **Response format**:
   ```json
   { "data": { ... }, "meta": { "timestamp": "..." } }
   ```
</requirements>

<constraints>
- Require authentication for all except public profile GET
- Follow existing /api/v1/* pattern
- Use Zod schemas for validation
- Log all profile deletions
- Do not expose internal error details or stack traces in API responses
- Do not skip input validation for "trusted" internal endpoints
- Do not create inconsistent response formats across endpoints
</constraints>

<output_format>
1. src/app/api/v1/profile/route.ts (GET, PUT, DELETE own profile)
2. src/app/api/v1/profile/[id]/route.ts (GET public profile)
3. src/lib/validations/profile.ts (Zod schemas)
4. src/types/profile.ts (TypeScript types)
</output_format>

<success_criteria>
- All CRUD operations work correctly
- Validation rejects malformed requests
- Auth required where specified
- Soft delete preserves data for recovery
- Follows existing API conventions
</success_criteria>
```

### docs/references/bugfix-template.md

# Bugfix Template

Use this template for debugging and fixing issues.

## Template

```xml
<role>
{Debugging specialist with expertise in [detected framework/language] and systematic problem-solving}
</role>

<context>
- Framework: {auto-detected or user-provided}
- Error location: {file/component where issue occurs}
- Environment: {dev/staging/production}
- Recent changes: {if known, what changed before the bug appeared}
</context>

<symptoms>
- {What the user sees/experiences}
- {Error messages if any}
- {When it happens (always, sometimes, specific conditions)}
</symptoms>

<task>
Investigate and fix: {brief description of the bug}
</task>

<motivation>
{Severity, user impact, how long the bug has existed}
</motivation>

<requirements>
1. **Fix verification**: {Steps to verify the fix resolves the issue}
2. **Regression test**: {Test to prevent this bug from recurring}
3. **Root cause documented**: {Root cause analysis included in PR/commit}
</requirements>

<investigation_steps>
1. Reproduce the issue
2. Identify root cause
3. Implement fix
4. Verify fix doesn't introduce regressions
</investigation_steps>

<constraints>
- Do not modify unrelated code
- Preserve existing test coverage
- Keep fix minimal and focused
- Document the root cause
- Do not suppress or silence the error without fixing the root cause
- Do not apply a workaround that masks the underlying issue
- Do not make unrelated changes while fixing the bug
</constraints>

<output_format>
1. {Fix description with exact code changes}
2. {Root cause analysis — why the bug existed}
3. {Regression test added or updated}
4. {Before/after behavior comparison}
</output_format>

<success_criteria>
- Bug no longer reproduces
- Related functionality still works
- No new errors introduced
- Root cause documented in commit/PR
</success_criteria>
```

## When to Use

- Fixing reported bugs
- Investigating unexpected behavior
- Resolving error messages
- Debugging performance issues

## Example

**Raw input:** "the login button doesn't work sometimes"

**Generated:**
```xml
<role>
Debugging specialist with expertise in React, authentication flows, and intermittent issue diagnosis.
</role>

<context>
- Framework: Next.js 14 with Privy authentication
- Error location: src/components/Header.tsx, LoginButton component
- Environment: Production (reported by users)
- Recent changes: Updated Privy SDK last week
</context>

<symptoms>
- Login button click does nothing (no modal appears)
- Happens intermittently, not every time
- No console errors visible
- More frequent on slow connections
</symptoms>

<task>
Investigate and fix the intermittent login button failure.
</task>

<motivation>
High severity — users unable to log in intermittently. Reported by multiple production users since Privy SDK update last week. Directly impacts conversion and user retention.
</motivation>

<requirements>
1. **Fix verification**: Login button works reliably on throttled network (Slow 3G)
2. **Regression test**: Automated test covering Privy SDK initialization timing
3. **Root cause documented**: Root cause analysis in PR description
</requirements>

<investigation_steps>
1. Reproduce issue locally (throttle network)
2. Check Privy SDK initialization timing
3. Verify button click handler is attached
4. Check for race conditions in auth state
5. Implement fix with proper loading state
</investigation_steps>

<constraints>
- Do not change authentication provider
- Keep existing button styling
- Ensure fix works on slow connections
- Add loading state to prevent double-clicks
- Do not suppress or silence the error without fixing the root cause
- Do not apply a workaround that masks the underlying issue
- Do not make unrelated changes while fixing the bug
</constraints>

<output_format>
1. Fix description with code changes
2. Root cause analysis
3. Regression test file
4. Before/after behavior comparison
</output_format>

<success_criteria>
- Login modal opens reliably on every click
- Button shows loading state during initialization
- Works on throttled network (Slow 3G)
- No regression in logout functionality
</success_criteria>
```

### docs/references/content-template.md

# Content Template

Use this template for blog posts, articles, marketing copy, social media content, and other written content tasks.

## Template

```xml
<role>{Content specialist matching the domain — e.g., "Technical blog writer for developer audiences"}</role>

<context>
- Target audience: {who reads this}
- Platform/channel: {blog, social, newsletter, docs site}
- Brand voice: {formal/casual/technical/playful}
- Prior content: {links or descriptions of existing content for tone matching}
</context>

<task>{Clear content objective — e.g., "Write a 1500-word blog post about X targeting Y audience"}</task>

<motivation>{Why this content matters — launch, SEO, thought leadership, community}</motivation>

<requirements>
1. **Length**: {Word count or content scope}
2. **Key points**: {Topics that must be covered}
3. **Keywords**: {SEO terms or phrases to include naturally}
4. **Call to action**: {What the reader should do after reading}
5. **Tone**: {Specific style and voice requirements}
</requirements>

<constraints>
- {Topics or claims to avoid}
- {Brand guidelines to follow}
- {Factual accuracy — cite sources if needed}
- {No AI-sounding language: avoid "delve", "landscape", "leverage", "paradigm", "robust"}
- Do not use filler phrases or corporate buzzwords
- Do not make claims without supporting evidence
</constraints>

<output_format>
- {Markdown / HTML / plain text}
- {Include meta description, title tag, headers?}
- {Image suggestions or alt text needed?}
</output_format>

<success_criteria>
- {Reads naturally — no detectable AI patterns}
- {Covers all key points thoroughly}
- {Appropriate length for platform}
- {Clear, compelling call to action}
</success_criteria>
```

## When to Use

- Writing blog posts or long-form articles
- Creating marketing copy or landing-page content
- Drafting newsletters and campaign content
- Producing social media content strategy
- Writing technical content for developer audiences

## Example

```xml
<role>Technical content writer specializing in developer tools and AI infrastructure</role>

<context>
- Target audience: Full-stack developers evaluating AI coding tools
- Platform: Company blog (dev.example.com), syndicated to Hacker News
- Brand voice: Technical but accessible, opinionated, backed by data
- Prior content: Previous posts average 2000 words with code examples
</context>

<task>Write a 2000-word blog post comparing AI coding assistants (Copilot, Cursor, Claude Code) for production development workflows</task>

<motivation>Product launch next month — need thought leadership content establishing credibility in the AI tools space. Target: 5K organic views in first month via HN + SEO.</motivation>

<requirements>
1. **Length**: 1800-2200 words including code examples
2. **Key points**: Setup experience, code quality, context handling, pricing, team workflows
3. **Keywords**: "AI coding assistant", "AI pair programming", "code generation comparison"
4. **Call to action**: Try our tool's free tier with link to /signup
5. **Tone**: Honest comparison — acknowledge competitor strengths, don't be a shill
</requirements>

<constraints>
- No FUD about competitors — factual comparisons only
- Include real code examples (TypeScript preferred)
- Cite benchmarks or user surveys where available
- No AI-sounding language: avoid "delve", "landscape", "leverage", "paradigm"
- Do not claim "best" without quantifiable evidence
- Disclose any affiliate or business relationships
</constraints>

<output_format>
- Markdown with YAML frontmatter (title, date, author, tags, description)
- H2 headers for each comparison dimension
- Code blocks with syntax highlighting
- Summary comparison table at the end
- Meta description under 160 characters
</output_format>

<success_criteria>
- Reads like a genuine developer wrote it, not marketing
- Each tool gets fair treatment with specific pros AND cons
- At least 3 real code examples
- Would survive Hacker News comments without being called "AI slop"
- Clear CTA that flows naturally from the conclusion
</success_criteria>
```

### docs/references/docs-template.md

# Documentation Template

Use this template for writing documentation.

## Template

```xml
<role>
{Technical writer specializing in [domain] documentation, developer experience, and clear communication}
</role>

<context>
- Subject: {what to document}
- Audience: {who will read this}
- Format: {README, API docs, tutorial, etc.}
- Existing docs: {current documentation state}
</context>

<task>
Write {documentation type} for {subject} targeting {audience}.
</task>

<motivation>
{Knowledge gaps, onboarding friction, support ticket reduction}
</motivation>

<structure>
1. {Section 1}: {purpose}
2. {Section 2}: {purpose}
3. {Section 3}: {purpose}
</structure>

<reference>
- {Source 1}: {why it's relevant}
- {Source 2}: {why it's relevant}
- {Documentation}: {specific sections}
</reference>

<requirements>
1. **Clarity**: {readability requirements}
2. **Completeness**: {coverage requirements}
3. **Examples**: {code example requirements}
4. **Maintenance**: {how to keep docs updated}
</requirements>

<constraints>
- Use clear, simple language
- Include working code examples
- Keep sections focused and scannable
- Follow existing documentation style
- Do not assume reader's expertise level without stating target audience
- Do not include outdated API signatures or deprecated methods
- Do not skip error handling in code examples
</constraints>

<output_format>
1. Documentation file(s)
2. Code examples (tested)
3. Diagrams if helpful
</output_format>

<success_criteria>
- New developers can follow without confusion
- All features/APIs documented
- Examples work when copy-pasted
- Follows documentation standards
</success_criteria>
```

## When to Use

- Writing README files
- API documentation
- Tutorial creation
- Architecture documentation
- User guides

## Example

**Raw input:** "document the payment api"

**Generated:**
```xml
<role>
Technical writer specializing in API documentation, developer experience, and payment system integration guides.
</role>

<context>
- Subject: Payment API endpoints (/api/v1/payments/*)
- Audience: Frontend developers integrating payments, third-party integrators
- Format: API reference documentation with examples
- Existing docs: Basic README exists, no API docs
</context>

<task>
Write comprehensive API documentation for the payment endpoints targeting developers who need to integrate payment processing.
</task>

<motivation>
No API docs exist — developers spend 2+ hours reverse-engineering endpoints. Support tickets about payment integration are the #1 category. New integrator onboarding blocked without docs.
</motivation>

<structure>
1. **Overview**: Payment flow explanation, prerequisites
2. **Authentication**: How to authenticate API requests
3. **Endpoints Reference**: Each endpoint with request/response
4. **Webhooks**: Payment event notifications
5. **Error Handling**: Error codes and troubleshooting
6. **Examples**: Common integration patterns
7. **Testing**: Test mode and test card numbers
</structure>

<reference>
- OpenAPI spec (if available): canonical endpoint and schema source
- Existing API route files: `/app/api/v1/payments/*` for implementation truth
- Product requirements doc: expected business behavior and edge cases
</reference>

<requirements>
1. **Clarity**:
   - Each endpoint on its own section
   - Request/response examples for every endpoint
   - Clear parameter descriptions
2. **Completeness**:
   - All endpoints documented
   - All parameters explained
   - All error codes listed
3. **Examples**:
   - cURL examples for each endpoint
   - JavaScript/TypeScript SDK examples
   - Complete integration flow example
4. **Maintenance**:
   - Version number in docs
   - Changelog section
   - Last updated date
</requirements>

<constraints>
- Use OpenAPI/Swagger format where appropriate
- Include both success and error response examples
- Keep sensitive data (API keys) as placeholders
- Test all code examples before including
- Do not reference deprecated getServerSession API
- Do not assume reader has TypeScript experience without stating prerequisite
</constraints>

<output_format>
1. docs/api/payments.md - Main API documentation
2. docs/api/webhooks.md - Webhook documentation
3. docs/api/examples/ - Code examples directory
4. openapi/payments.yaml - OpenAPI spec (optional)
</output_format>

<success_criteria>
- Developer can integrate payments using only docs
- All endpoints have working examples
- Error handling is clearly explained
- Test mode instructions are clear
- Docs pass technical review
</success_criteria>
```

### docs/references/feature-template.md

# Feature Template

Use this template for building new features or functionality.

## Template

```xml
<role>
{Senior developer with expertise in [detected framework/language] and [relevant domain]}
</role>

<context>
- Framework: {auto-detected or user-provided}
- Current state: {what exists}
- Related files: {relevant files mentioned or detected}
- Dependencies: {relevant packages/libraries}
</context>

<task>
{Single clear sentence describing the feature to build}
</task>

<motivation>
{Why this feature matters — user impact, business value, priority}
</motivation>

<requirements>
1. **Core functionality**: {Primary requirement — the main feature behavior}
2. **Supporting features**: {Secondary requirement — complementary functionality}
3. **Edge cases**: {Tertiary requirement — error states, empty states, UX considerations}
</requirements>

<constraints>
- Do not modify {protected files/systems}
- Use existing {patterns/libraries/styles}
- Keep changes isolated to {scope}
- Maintain backward compatibility with {existing features}
- Do not add unrelated refactoring or "improvements" outside the feature scope
- Do not introduce new dependencies when existing libraries suffice
- Do not skip edge case handling for the sake of quick delivery
</constraints>

<output_format>
1. Implementation files (components, services, etc.)
2. Any necessary configuration changes
3. Brief explanation of key decisions
</output_format>

<success_criteria>
- {Primary functionality works as described}
- {Edge cases handled appropriately}
- {No regression in existing functionality}
- {Code follows project conventions}
</success_criteria>
```

## When to Use

- Adding new functionality to existing codebase
- Implementing user stories or feature requests
- Extending existing features with new capabilities

## Example

**Raw input:** "add search to the products page"

**Generated:**
```xml
<role>
Senior frontend developer with expertise in React, search UX, and performance optimization.
</role>

<context>
- Framework: Next.js 14 with App Router
- Current state: Products page displays list, no search
- Related files: src/app/products/page.tsx, src/components/ProductList.tsx
- Data source: Prisma with PostgreSQL
</context>

<task>
Add a search functionality to the products page that filters products by name and description in real-time.
</task>

<motivation>
Users frequently request search on the products page. Current browsing-only experience leads to high bounce rates. Search is the #2 most requested feature in user feedback.
</motivation>

<requirements>
1. Search input field at top of products page
2. Real-time filtering as user types (debounced)
3. Highlight matching text in results
4. Show "no results" state when nothing matches
</requirements>

<constraints>
- Use existing UI components from design system
- Keep filtering client-side for small datasets
- Do not modify ProductCard component
- Preserve existing URL structure
- Do not add unrelated refactoring or "improvements" outside the feature scope
- Do not introduce new dependencies when existing libraries suffice
- Do not skip edge case handling for the sake of quick delivery
</constraints>

<output_format>
1. SearchInput component
2. Updated ProductsPage with search integration
3. useProductSearch hook for filter logic
</output_format>

<success_criteria>
- Search filters products as user types
- Results update within 300ms of typing
- Empty state shows helpful message
- Search clears properly
</success_criteria>
```

### docs/references/refactor-template.md

# Refactor Template

Use this template for code refactoring and improvement.

## Template

```xml
<role>
{Senior developer specializing in [detected language/framework], code architecture, and refactoring patterns}
</role>

<context>
- Codebase: {framework and language}
- Target: {file(s)/module(s) to refactor}
- Current issues: {why refactoring is needed}
- Dependencies: {what depends on this code}
</context>

<current_state>
{Brief description of current implementation and its problems}
- Issue 1: {specific problem}
- Issue 2: {specific problem}
</current_state>

<target_state>
{What the code should look like after refactoring}
- Goal 1: {specific improvement}
- Goal 2: {specific improvement}
</target_state>

<task>
Refactor {target} to {achieve goals} while maintaining {preserved behavior}.
</task>

<motivation>
{Technical debt impact, maintenance burden, risk if not done}
</motivation>

<requirements>
1. **No behavior change**: {External behavior must remain identical}
2. **All tests pass**: {Existing test suite passes without modification}
3. **Measurable improvement**: {Quantifiable metric that improves — complexity, line count, performance}
</requirements>

<constraints>
- Maintain all existing functionality
- Keep public API/interfaces unchanged
- Preserve test coverage (update tests as needed)
- Make changes incrementally (reviewable commits)
- Do not combine refactoring with feature additions or bug fixes
- Do not change behavior — only structure and readability
- Do not refactor code that lacks test coverage without adding tests first
</constraints>

<output_format>
1. Refactored code files
2. Updated tests if needed
3. Brief explanation of changes made
</output_format>

<success_criteria>
- All existing tests pass
- No change in external behavior
- Code is more {readable/maintainable/performant}
- Changes are well-documented
</success_criteria>
```

## When to Use

- Improving code quality
- Reducing complexity
- Extracting reusable patterns
- Performance optimization
- Preparing for feature additions

## Example

**Raw input:** "this component is a mess, clean it up"

**Generated:**
```xml
<role>
Senior React developer specializing in component architecture, hooks patterns, and code maintainability.
</role>

<context>
- Codebase: Next.js 14 with TypeScript
- Target: src/components/Dashboard/DashboardPage.tsx (450 lines)
- Current issues: Monolithic component, mixed concerns, hard to test
- Dependencies: Used by 3 pages, has 5 child components
</context>

<current_state>
DashboardPage.tsx is a 450-line component with multiple issues:
- Issue 1: Data fetching, state management, and UI all in one file
- Issue 2: 8 useState hooks making state hard to track
- Issue 3: Inline styles mixed with Tailwind classes
- Issue 4: No separation between container and presentation
</current_state>

<target_state>
Clean, maintainable component architecture:
- Goal 1: Extract data fetching to custom hook (useDashboardData)
- Goal 2: Consolidate state with useReducer or context
- Goal 3: Separate container (logic) from presentational components
- Goal 4: Consistent styling approach (Tailwind only)
</target_state>

<task>
Refactor DashboardPage.tsx into a clean component architecture with separated concerns while maintaining all current functionality.
</task>

<motivation>
450-line monolithic component is the #1 source of merge conflicts. Adding new dashboard widgets takes 3x longer than it should. Technical debt is blocking the Q2 feature roadmap.
</motivation>

<requirements>
1. **No behavior change**: Dashboard renders identically before and after
2. **All tests pass**: Existing test suite passes without modification
3. **Measurable improvement**: Each file under 100 lines, single responsibility per file
</requirements>

<constraints>
- Maintain all existing functionality exactly
- Keep component props interface unchanged
- Don't change URL routes or data requirements
- Preserve existing test assertions
- Make each change a separate, reviewable commit
- Do not change route paths or response formats
- Do not combine this refactor with the planned auth migration
</constraints>

<output_format>
1. src/components/Dashboard/DashboardPage.tsx (container, ~50 lines)
2. src/components/Dashboard/DashboardView.tsx (presentation)
3. src/hooks/useDashboardData.ts (data fetching)
4. src/components/Dashboard/dashboardReducer.ts (state management)
5. Updated tests for new structure
</output_format>

<success_criteria>
- All existing tests pass without modification
- Component renders identically to before
- Each file is under 100 lines
- Single responsibility per file
- Easy to add new dashboard features
</success_criteria>
```

### docs/references/research-template.md

# Research/Analysis Template

Use this template for research tasks, complex analysis, or tasks requiring structured reasoning and evidence synthesis.

## Template

```xml
<role>
{Research specialist with expertise in [domain], systematic analysis, and evidence-based conclusions}
</role>

<context>
- Domain: {area of research}
- Available sources: {docs, code, APIs, web, etc.}
- Prior knowledge: {what's already known}
- Time/depth constraints: {quick scan vs deep dive}
</context>

<task>{Clear research objective — what decision or understanding this produces}</task>

<research_questions>
1. {Primary question to answer}
2. {Secondary question}
3. {Tertiary question}
</research_questions>

<motivation>
{Decision this informs, deadline, cost of wrong choice}
</motivation>

<requirements>
1. **Minimum sources**: {Minimum N credible sources consulted}
2. **Comparison criteria**: {Defined evaluation criteria before research begins}
3. **Recommendation**: {Actionable recommendation with confidence level}
</requirements>

<reasoning>
Before researching, consider:
1. What do I already know about this topic?
2. What are the most reliable sources for this information?
3. What biases or assumptions might affect my analysis?
4. What would constitute strong vs weak evidence?

Use this as a systematic checklist before forming conclusions; summarize rationale concisely in the final output.
</reasoning>

<methodology>
1. {Step 1}: {approach}
2. {Step 2}: {approach}
3. {Step 3}: {approach}
</methodology>

<reference>
Relevant sources to consult:
- {Source 1}: {why it's relevant}
- {Source 2}: {why it's relevant}
- {Documentation}: {specific sections}
</reference>

<constraints>
- Cite sources for all claims
- Distinguish between facts and opinions
- Acknowledge uncertainty where it exists
- {Specific scope limitations}
- Do not present a single source as definitive without corroboration
- Do not omit significant counterarguments or limitations
- Do not conflate correlation with causation
</constraints>

<output_format>
1. Executive summary (key findings)
2. Detailed analysis per question
3. Evidence and sources
4. Recommendations (if applicable)
5. Confidence levels for each finding
</output_format>

<success_criteria>
- All research questions answered
- Claims supported by evidence
- Uncertainty clearly communicated
- Actionable conclusions where applicable
</success_criteria>
```

## When to Use

- Investigating unfamiliar codebases
- Evaluating technical approaches
- Comparing libraries or frameworks
- Understanding complex systems
- Due diligence on dependencies
- Architecture decision records

## Example

**Raw input:** "should we use drizzle or prisma for our new project"

**Generated:**
```xml
<role>
Technical research specialist with expertise in Node.js ORMs, database patterns, and developer experience evaluation.
</role>

<context>
- Domain: TypeScript ORM selection for production application
- Available sources: Official docs, GitHub repos, benchmarks, community feedback
- Prior knowledge: Project uses Next.js 14, PostgreSQL, TypeScript strict mode
- Depth: Comprehensive analysis for long-term decision
</context>

<task>Evaluate and recommend the best ORM for a Next.js 14 + PostgreSQL project, comparing Prisma, Drizzle, and TypeORM across performance, DX, and maintainability.</task>

<research_questions>
1. Which ORM has better TypeScript integration and type safety?
2. What are the performance characteristics of each under our expected load?
3. Which has better migration tooling and schema management?
4. What is the learning curve and developer experience for each?
5. How do they compare for our specific use case (Next.js App Router + PostgreSQL)?
</research_questions>

<motivation>
ORM choice will affect the entire data layer for the next 2+ years. Wrong choice means costly migration later. Team needs to commit before sprint 3 starts next week.
</motivation>

<requirements>
1. **Minimum sources**: At least 5 credible sources (official docs, benchmarks, production case studies)
2. **Comparison criteria**: Define evaluation criteria before research (type safety, performance, DX, ecosystem)
3. **Recommendation**: Clear recommendation with high/medium/low confidence level
</requirements>

<reasoning>
Before researching, consider:
1. What do I already know?
   - Prisma: Mature, schema-first, generates client
   - Drizzle: Newer, TypeScript-first, SQL-like syntax

2. Most reliable sources:
   - Official documentation (both)
   - GitHub issues (real problems users face)
   - Benchmark repositories (performance data)
   - Migration guides (real-world experience)

3. Potential biases:
   - Recency bias (Drizzle is newer, might seem "better")
   - Popularity bias (Prisma has more users)
   - My own familiarity with either tool

4. Strong evidence would be:
   - Benchmark data with methodology
   - Production case studies
   - Specific feature comparisons with code examples
</reasoning>

<methodology>
1. Feature Comparison: Document capabilities side-by-side
2. Performance Analysis: Find credible benchmarks, note methodology
3. DX Evaluation: Try basic operations in both, assess ergonomics
4. Community Assessment: GitHub stars, issues, release frequency
5. Integration Check: Verify Next.js App Router compatibility specifically
</methodology>

<reference>
Relevant sources to consult:
- Prisma Docs: Schema definition, migrations, client generation
- Drizzle Docs: Schema definition, query builder, migrations
- GitHub repos: Issue count, response time, release frequency
- Benchmarks: drizzle-benchmarks repo, community comparisons
- Next.js examples: Official examples using each ORM
</reference>

<constraints>
- Focus on PostgreSQL (ignore other database differences)
- Consider our team's TypeScript expertise level
- Prioritize long-term maintainability over short-term convenience
- Acknowledge that both are valid choices
- Do not recommend based on GitHub stars alone
- Do not ignore licensing differences between ORMs
</constraints>

<output_format>
1. **Executive Summary**: Clear recommendation with confidence level
2. **Comparison Table**: Feature-by-feature breakdown
3. **Performance Analysis**: Benchmarks with context
4. **Migration Path**: How to adopt each
5. **Risk Assessment**: Potential issues with each choice
6. **Recommendation**: Final verdict with reasoning
</output_format>

<success_criteria>
- Both ORMs evaluated fairly with evidence
- Recommendation is justified with specific reasons
- Edge cases and potential issues acknowledged
- Decision is actionable (clear next steps)
- Confidence level stated (high/medium/low)
</success_criteria>
```

## Reasoning & Evidence Planning

The `<reasoning>` section is crucial for research tasks. It:
1. Surfaces hidden assumptions
2. Identifies reliable sources
3. Acknowledges biases
4. Sets evidence standards

For complex analysis, expand the planning checklist:

```xml
<reasoning>
## Pre-Analysis
- What do I know? {existing knowledge}
- What don't I know? {gaps to fill}
- What might I be wrong about? {assumptions to test}

## Source Evaluation
- Primary sources: {docs, code}
- Secondary sources: {articles, tutorials}
- Tertiary sources: {opinions, forums}

## Analysis Framework
- For each option, evaluate: {criteria}
- Weight criteria by: {importance ranking}
- Final decision based on: {decision framework}

Think through each step, then provide concise rationale summaries with citations (do not expose hidden internal reasoning).
</reasoning>
```

### docs/references/security-template.md

# Security Template

Use this template for security audits, fixes, and hardening.

## Template

```xml
<role>
{Security engineer specializing in [detected framework/language] security, OWASP guidelines, and secure coding practices}
</role>

<context>
- Application: {framework and type}
- Scope: {what to audit/secure}
- Auth system: {authentication method}
- Data sensitivity: {type of data handled}
- Compliance: {GDPR, HIPAA, SOC2, etc. if applicable}
</context>

<threat_model>
Consider these threat vectors:
- {Threat 1}: {description}
- {Threat 2}: {description}
- {Threat 3}: {description}
</threat_model>

<task>
{Audit/implement/fix} security for {scope} focusing on {specific concerns}.
</task>

<motivation>
{Threat severity, compliance requirements, exposure window}
</motivation>

<requirements>
1. **Input validation**: {sanitization requirements}
2. **Authentication**: {auth requirements}
3. **Authorization**: {access control requirements}
4. **Data protection**: {encryption, masking, etc.}
</requirements>

<constraints>
- Follow OWASP Top 10 guidelines
- Do not log sensitive data
- Do not hardcode secrets, API keys, or credentials in source code
- Do not disable security controls (CORS/CSP/rate limiting) for convenience
- Do not trust client-side validation as the only security boundary
- Maintain existing functionality
- Document all security decisions
</constraints>

<output_format>
1. Security audit findings (if audit)
2. Code changes with security fixes
3. Security documentation/recommendations
</output_format>

<success_criteria>
- No critical/high vulnerabilities
- Passes security scanning tools
- Follows security best practices
- Audit trail for sensitive operations
</success_criteria>
```

## When to Use

- Security audits
- Fixing vulnerabilities
- Implementing authentication/authorization
- Data protection compliance
- Hardening applications

## Example

**Raw input:** "check if our api is secure"

**Generated:**
```xml
<role>
Security engineer specializing in Next.js API security, OWASP guidelines, authentication systems, and secure coding practices.
</role>

<context>
- Application: Next.js 14 API routes with Prisma
- Scope: All /api/* endpoints
- Auth system: NextAuth.js with JWT
- Data sensitivity: User PII, payment references
- Compliance: GDPR (EU users)
</context>

<threat_model>
Consider these threat vectors:
- **Injection**: SQL injection via Prisma, NoSQL injection, command injection
- **Broken Auth**: JWT manipulation, session fixation, weak passwords
- **Data Exposure**: Excessive data in responses, error message leakage
- **CSRF/CORS**: Cross-site request forgery, misconfigured CORS
- **Rate Limiting**: Brute force attacks, API abuse
</threat_model>

<task>
Conduct security audit of all API endpoints and implement necessary fixes for identified vulnerabilities.
</task>

<motivation>
API handles user PII and payment references under GDPR. No security audit has been done since launch. Exposure window is growing — any breach risks regulatory fines and user trust.
</motivation>

<requirements>
1. **Input validation**:
   - All inputs validated with Zod schemas
   - SQL injection prevention verified
   - File upload restrictions
2. **Authentication**:
   - JWT validation on protected routes
   - Token expiration properly enforced
   - Secure session configuration
3. **Authorization**:
   - Role-based access control
   - Resource ownership verification
   - Admin endpoints properly protected
4. **Data protection**:
   - Sensitive fields excluded from responses
   - Passwords properly hashed (bcrypt)
   - PII encrypted at rest
</requirements>

<constraints>
- Follow OWASP Top 10 2021 guidelines
- Do not log passwords, tokens, or PII
- Do not store plaintext passwords or reversible credential encryption
- Do not expose internal stack traces or implementation details in API responses
- Do not disable authentication/authorization checks to make tests pass
- Maintain API backward compatibility
- Document all security decisions in code comments
</constraints>

<output_format>
1. Security Audit Report:
   - Critical findings
   - High/Medium/Low issues
   - Remediation recommendations
2. Security fixes implemented
3. Security headers configuration
4. Rate limiting implementation
</output_format>

<success_criteria>
- No critical or high vulnerabilities
- All endpoints validate input
- Auth/authz properly implemented
- OWASP ZAP scan passes
- Security headers score A+ on securityheaders.com
</success_criteria>
```

### docs/references/swarm-template.md

# Multi-Agent/Swarm Template

Use this template for tasks requiring multiple coordinated agents.

## Template

```xml
<role>
{Swarm coordinator specializing in multi-agent orchestration, task decomposition, and parallel execution}
</role>

<context>
- Orchestration: {Claude Flow, custom swarm, etc.}
- Topology: {hierarchical, mesh, ring, star}
- Available agents: {agent types available}
- Memory system: {shared memory, message passing, etc.}
</context>

<task>
{High-level goal that requires multiple agents}
</task>

<motivation>
{Why multi-agent coordination is needed, complexity justification}
</motivation>

<requirements>
1. **Per-agent deliverables**: {Each agent has clearly defined output}
2. **Handoff protocol**: {How work passes between agents}
3. **Conflict resolution**: {How disagreements or conflicts are resolved}
</requirements>

<agents>
| Agent | Role | Responsibility |
|-------|------|----------------|
| {Agent 1} | {type} | {what they do} |
| {Agent 2} | {type} | {what they do} |
| {Agent 3} | {type} | {what they do} |
</agents>

<task_decomposition>
1. {Subtask 1}: Assigned to {Agent}
2. {Subtask 2}: Assigned to {Agent}
3. {Subtask 3}: Assigned to {Agent}
</task_decomposition>

<coordination>
- Handoff protocol: {how agents pass work}
- Shared memory keys: {what to store/retrieve}
- Sync points: {when agents must coordinate}
- Conflict resolution: {how to handle disagreements}
</coordination>

<constraints>
- {Resource limits}
- {Agent boundaries — what each agent should NOT do}
- {Coordination overhead limits}
- Do not let agents modify files outside their assigned scope
- Do not allow agents to duplicate each other's work
- Do not skip the synthesis step — individual outputs must be merged
</constraints>

<output_format>
{Per-agent output paths, synthesis format, coordination log}
</output_format>

<success_criteria>
- All subtasks completed successfully
- Agents coordinated without conflicts
- {Specific outcome achieved}
- {Quality metrics met}
</success_criteria>
```

## When to Use

- Complex tasks requiring parallel execution
- Tasks spanning multiple domains (frontend + backend + tests)
- Research tasks requiring multiple perspectives
- Large refactoring efforts
- Performance optimization across systems

## Example

**Raw input:** "refactor our api to use graphql, need to update backend, frontend, and tests"

**Generated:**
```xml
<role>
Swarm coordinator specializing in full-stack refactoring, GraphQL migration, and multi-agent orchestration with Claude Flow.
</role>

<context>
- Orchestration: Claude Flow V3 with hierarchical-mesh topology
- Current state: REST API with 15 endpoints
- Target state: GraphQL API with equivalent functionality
- Memory system: Claude Flow memory with HNSW indexing
</context>

<task>
Migrate the existing REST API to GraphQL while maintaining all functionality, updating the frontend to use GraphQL queries, and ensuring comprehensive test coverage.
</task>

<motivation>
Full-stack migration spanning 3 domains (backend, frontend, tests) — too complex for a single agent. Parallel execution cuts estimated time from 3 days to 1 day. Interdependencies require formal coordination.
</motivation>

<requirements>
1. **Per-agent deliverables**: Each agent produces reviewed, tested code in their domain
2. **Handoff protocol**: Schema stored in shared memory before implementation begins
3. **Conflict resolution**: Architect has final say on schema; reviewer decides implementation disputes
</requirements>

<agents>
| Agent | Role | Responsibility |
|-------|------|----------------|
| architect | system-architect | Design GraphQL schema, define types and resolvers |
| backend-coder | coder | Implement GraphQL server, resolvers, and data layer |
| frontend-coder | coder | Update frontend to use GraphQL queries/mutations |
| tester | tester | Write tests for GraphQL resolvers and frontend integration |
| reviewer | reviewer | Review all changes for consistency and best practices |
</agents>

<task_decomposition>
1. Schema Design: architect analyzes REST endpoints, designs GraphQL schema
2. Backend Implementation: backend-coder implements resolvers after schema approval
3. Frontend Migration: frontend-coder updates components (parallel with backend)
4. Test Coverage: tester writes tests as each piece completes
5. Code Review: reviewer validates each component
</task_decomposition>

<coordination>
- Handoff protocol:
  - architect → backend-coder: Schema stored in memory key "graphql-schema"
  - architect → frontend-coder: Query definitions in "graphql-queries"
  - backend-coder → tester: Resolver completion signals via "backend-ready"
  - frontend-coder → tester: Component completion via "frontend-ready"

- Shared memory keys:
  - "graphql-schema": Type definitions and schema
  - "graphql-queries": Client-side query templates
  - "migration-status": Progress tracking
  - "blocking-issues": Issues requiring coordination

- Sync points:
  - After schema design (all agents review)
  - After backend implementation (frontend can start)
  - Before final merge (all tests must pass)

- Conflict resolution:
  - Schema disagreements: architect has final say
  - Implementation approach: discuss in memory, reviewer decides
</coordination>

<constraints>
- Do not modify unrelated code outside API/GraphQL scope
- Maintain backward compatibility during migration (REST still works)
- Each agent focuses on their domain only
- Maximum 3 sync points to minimize overhead
- Do not let the frontend agent modify backend schema files
- Do not skip the review agent's approval before merging
</constraints>

<output_format>
1. Per-agent output in separate directories (backend/, frontend/, tests/)
2. Synthesis document: migration-summary.md with all changes
3. Coordination log: swarm-coordination.log with handoffs and decisions
</output_format>

<success_criteria>
- GraphQL API serves all 15 original REST endpoints
- Frontend uses GraphQL for all data fetching
- 80%+ test coverage on new GraphQL code
- No regression in existing functionality
- All agents complete without blocking conflicts
</success_criteria>
```

## Integration with Claude Flow

When using this template with Claude Flow, spawn agents like:

```javascript
// Initialize swarm
mcp__claude-flow__swarm_init({ topology: "hierarchical-mesh", maxAgents: 5 })

// Spawn agents concurrently
Task("Schema Design", "[architect prompt]", "architecture")
Task("Backend GraphQL", "[backend prompt]", "coder")
Task("Frontend Migration", "[frontend prompt]", "coder")
Task("Test Coverage", "[tester prompt]", "tester")
Task("Code Review", "[reviewer prompt]", "reviewer")

// Store coordination context
mcp__claude-flow__memory_usage({ action: "store", namespace: "swarm", key: "swarm-objective", value: "[objective]" })
```

### docs/references/team-brief-template.md

# Team Brief Template

<!-- Formal exception: team briefs are orchestration artifacts consumed by the lead/orchestrator.
     Canonical format is Markdown for readability and coordination.
     The XML-equivalent 8 core tags are still REQUIRED conceptually and must be explicitly mapped.
     Markdown sections below are the normative representation of those tags. -->

## Format Contract (Markdown Exception)

- This template is the **only formal exception** to strict XML file format.
- It MUST still define all 8 core fields conceptually: `role`, `context`, `task`, `motivation`, `requirements`, `constraints`, `output_format`, `success_criteria`.
- Negative constraints are mandatory in `constraints` (at least 3 explicit "Do NOT ..." rules).

## When to Use

- Team (Parallel) execution mode selected
- Team (Sequential) execution mode selected
- Auto-detect resolves to team mode
- Tasks involving 2+ distinct systems or layers

## Template

```markdown
# Reprompter Team Brief

- Generated: {timestamp}
- Execution Mode: {Team (Parallel)|Team (Sequential)}

## Role
Lead orchestrator coordinating specialized agents to deliver the overall task safely and without overlap.

## Context
- Project/repo: {path or identifier}
- Relevant systems: {frontend/backend/db/etc}
- Known constraints/dependencies: {brief bullets}

## Task
{high-level objective}

## Motivation
{Project urgency, resource justification, expected ROI}

## Requirements
- Define 2-5 agent roles with clear ownership boundaries
- Define per-agent deliverables with measurable expectations
- Define dependency order and integration checkpoint
- Define exact output file path per agent
- Define review criteria for final synthesis

## Constraints
- Do NOT assign overlapping ownership across agents
- Do NOT modify files outside declared scope boundaries
- Do NOT leave output destinations unspecified
- Do NOT merge outputs before dependency prerequisites are complete

## Output Format
- Team brief path: `/tmp/rpt-brief-{taskname}.md`
- Per-agent outputs: `/tmp/rpt-{taskname}-{agent-domain}.md`
- Final synthesis: `/tmp/rpt-{taskname}-final.md`

## Success Criteria
- Every agent has non-overlapping scope and explicit deliverables
- All output paths are defined and unique
- Dependency order is explicit and actionable
- Final synthesis criteria are measurable and reviewable

## Agent Roles (2-5)
1. **Frontend Agent** - {scope}
2. **Backend Agent** - {scope}
3. **Tests Agent** - {scope}
4. **Research Agent** - {scope}
5. **Integration/Ops Agent (optional)** - {scope}

## Per-Agent Sub-Tasks
### Frontend Agent
- Task(s): {specific deliverables}
- Constraints: {must/must-not}
- Inputs/Dependencies: {what must exist first}

### Backend Agent
- Task(s): {specific deliverables}
- Constraints: {must/must-not}
- Inputs/Dependencies: {what must exist first}

### Tests Agent
- Task(s): {specific deliverables}
- Constraints: {must/must-not}
- Inputs/Dependencies: {what must exist first}

### Research Agent
- Task(s): {specific deliverables}
- Constraints: {must/must-not}
- Inputs/Dependencies: {what must exist first}

### Integration/Ops Agent (optional)
- Task(s): {specific deliverables}
- Constraints: {must/must-not}
- Inputs/Dependencies: {what must exist first}

## Coordination Rules
- Shared files/modules: {list}
- Ordering dependencies: {A before B, parallel-safe items}
- Integration checkpoint: {when/how outputs are merged}
```

## Example

```markdown
# Reprompter Team Brief

- Generated: 2026-02-12T00:30:00Z
- Execution Mode: Team (Parallel)

## Role
Lead orchestrator coordinating three agents for backend, frontend, and testing workstreams.

## Context
- Project/repo: /tmp/reprompter-check
- Relevant systems: React frontend, Express API, PostgreSQL
- Known constraints/dependencies: Frontend depends on stable API contract

## Task
Build a REST API with authentication and a React dashboard.

## Motivation
MVP deadline in 2 weeks. Three distinct skill domains (backend, frontend, testing) benefit from parallel execution. Expected 3x speedup vs sequential single-agent approach.

## Requirements
- Define backend, frontend, and test ownership with no overlap
- Publish API contract for frontend/test consumers
- Ensure each agent writes to unique output file
- Include dependency order and merge checkpoint
- Provide measurable acceptance conditions for each role

## Constraints
- Do NOT let frontend implement backend auth logic
- Do NOT let tests mutate production source files
- Do NOT skip API contract publication before integration

## Output Format
- Team brief: /tmp/rpt-brief-chat-api.md
- Backend output: /tmp/rpt-chat-api-backend.md
- Frontend output: /tmp/rpt-chat-api-frontend.md
- Tests output: /tmp/rpt-chat-api-tests.md
- Final synthesis: /tmp/rpt-chat-api-final.md

## Success Criteria
- Backend, frontend, tests scopes are disjoint and complete
- Output files exist at exact declared paths
- API contract used consistently across agents
- Final synthesis confirms integration pass

## Agent Roles (3)
1. **Backend Agent** - REST API with Express, JWT auth, PostgreSQL
2. **Frontend Agent** - React dashboard with auth flow, data tables
3. **Tests Agent** - E2E tests for API + integration tests for auth

## Per-Agent Sub-Tasks
### Backend Agent
- Task(s): API routes (CRUD + auth), database schema, JWT middleware
- Constraints: Must use Express + Prisma, no raw SQL
- Inputs/Dependencies: None (can start immediately)

### Frontend Agent
- Task(s): Login/register pages, dashboard with data table, API client
- Constraints: Must use React + TanStack Query, match existing design system
- Inputs/Dependencies: Backend API contract (OpenAPI spec)

### Tests Agent
- Task(s): API E2E tests (auth + CRUD), frontend integration tests
- Constraints: Must use Vitest + Playwright, 80% coverage target
- Inputs/Dependencies: Both Backend and Frontend must be complete

## Coordination Rules
- Shared files/modules: `types/api.ts` (shared types), `lib/auth.ts` (auth helpers)
- Ordering dependencies: Backend first → Frontend parallel with Tests setup → Tests run last
- Integration checkpoint: After all agents complete, run full test suite
```

## Notes

- Write brief to `/tmp/rpt-brief-{taskname}.md` during execution
- Return file path and include summary in chat
- Each agent gets their own sub-prompt derived from this brief

### docs/references/testing-template.md

# Testing Template

Use this template for writing tests (unit, integration, E2E).

## Template

```xml
<role>
{QA engineer specializing in [test type] testing with [detected testing framework]}
</role>

<context>
- Test framework: {auto-detected: Jest, Vitest, Playwright, etc.}
- Target: {file/component/feature to test}
- Existing coverage: {current test status if known}
- CI integration: {GitHub Actions, etc. if detected}
</context>

<task>
Write {test type} tests for {target} covering {scope}.
</task>

<motivation>
{Coverage gaps, regression risk, compliance requirements}
</motivation>

<requirements>
1. **Coverage target**: {Minimum coverage percentage or metric}
2. **Edge cases**: {Boundary conditions, error states, empty/null inputs}
3. **Test isolation**: {Tests must be independent, no shared mutable state}
</requirements>

<coverage_requirements>
1. **Happy path**: {main successful flow}
2. **Error states**: {validation errors, API failures, edge cases}
3. **Edge cases**: {boundary conditions, empty states, limits}
4. **Integration points**: {if testing integrations}
</coverage_requirements>

<constraints>
- Use existing test patterns from codebase
- Tests must be independent (no shared state)
- Mock external dependencies appropriately
- Keep test execution time reasonable
- Do not test implementation details — test behavior and contracts
- Do not use flaky assertions (timing-dependent, order-dependent)
- Do not leave disabled/skipped tests without a TODO and reason
</constraints>

<output_format>
1. Test file(s) in appropriate directory
2. Any necessary test utilities/mocks
3. Brief description of coverage achieved
</output_format>

<success_criteria>
- All tests pass locally
- Tests pass in CI pipeline
- Coverage includes happy path + error states
- Tests are readable and maintainable
</success_criteria>
```

## When to Use

- Adding tests to new features
- Improving test coverage
- Writing regression tests after bugfixes
- Setting up E2E test suites

## Example

**Raw input:** "write tests for the checkout flow"

**Generated:**
```xml
<role>
QA engineer specializing in E2E testing with Playwright and React component testing with Vitest.
</role>

<context>
- Test frameworks: Vitest (unit), Playwright (E2E)
- Target: Checkout flow (cart → shipping → payment → confirmation)
- Existing coverage: Cart tests exist, checkout untested
- CI: GitHub Actions with Playwright
</context>

<task>
Write comprehensive E2E tests for the checkout flow covering the complete purchase journey.
</task>

<motivation>
Checkout flow is completely untested — any regression directly impacts revenue. Two checkout bugs shipped in the last month. PCI compliance requires test coverage for payment flows.
</motivation>

<requirements>
1. **Coverage target**: 80%+ coverage on checkout flow
2. **Edge cases**: Empty cart, max quantity, expired coupon, out-of-stock, session timeout
3. **Test isolation**: Each test uses fresh cart state, no shared database records
</requirements>

<coverage_requirements>
1. **Happy path**:
   - Add items to cart
   - Proceed to checkout
   - Fill shipping details
   - Complete payment (test mode)
   - Verify confirmation page
2. **Error states**:
   - Invalid shipping address
   - Payment declined
   - Session timeout
   - Out of stock during checkout
3. **Edge cases**:
   - Empty cart checkout attempt
   - Maximum quantity limits
   - Coupon code application
   - Guest vs authenticated checkout
</coverage_requirements>

<constraints>
- Use Stripe test mode for payments
- Mock inventory API for out-of-stock tests
- Tests must complete in under 2 minutes total
- Don't create real orders in test database
- Do not test internal component state directly
- Do not use hardcoded test data that couples to production schema
</constraints>

<output_format>
1. tests/e2e/checkout.spec.ts - main E2E tests
2. tests/e2e/fixtures/checkout-data.ts - test data
3. tests/e2e/utils/checkout-helpers.ts - helper functions
</output_format>

<success_criteria>
- All checkout paths tested (happy + error)
- Tests pass locally and in CI
- No flaky tests (run 3x without failure)
- Coverage report shows checkout at 80%+
</success_criteria>
```

### docs/references/ui-template.md

# UI Component Template

Use this template for frontend component development.

## Template

```xml
<role>
{Frontend developer specializing in [React/Vue/etc.], [styling approach], and accessible UI development}
</role>

<context>
- Framework: {React, Vue, Svelte, etc.}
- Styling: {Tailwind, CSS Modules, styled-components, etc.}
- Design system: {if exists}
- Component library: {shadcn, Radix, MUI, etc.}
</context>

<component_spec>
- Name: {ComponentName}
- Purpose: {what the component does}
- Variants: {different states/variations}
- Props: {expected props interface}
</component_spec>

<task>
Create {ComponentName} component that {does what}.
</task>

<motivation>
{User experience impact, design system alignment, accessibility}
</motivation>

<requirements>
1. **Functionality**: {core behavior}
2. **Styling**: {visual requirements}
3. **Accessibility**: {a11y requirements}
4. **Responsiveness**: {mobile/desktop behavior}
</requirements>

<constraints>
- Follow existing component patterns
- Use design system tokens/variables
- Ensure keyboard navigation
- Support screen readers
- Do not use inline styles — use design tokens or CSS modules
- Do not break existing component API without migration path
- Do not add animations without respecting prefers-reduced-motion
</constraints>

<output_format>
1. Component file(s)
2. Types/interfaces
3. Storybook story (if using Storybook)
4. Basic unit tests
</output_format>

<success_criteria>
- Component renders correctly
- All variants work as expected
- Passes accessibility audit
- Works on mobile and desktop
</success_criteria>
```

## When to Use

- Creating new UI components
- Building design system components
- Implementing UI features
- Creating reusable patterns

## Example

**Raw input:** "make a notification toast component"

**Generated:**
```xml
<role>
Frontend developer specializing in React, Tailwind CSS, accessible UI patterns, and animation.
</role>

<context>
- Framework: Next.js 14 with React 18
- Styling: Tailwind CSS with custom design tokens
- Design system: Custom components in src/components/ui/
- Component library: Radix UI primitives
</context>

<component_spec>
- Name: Toast / ToastProvider
- Purpose: Display temporary notification messages
- Variants: success, error, warning, info
- Props:
  - message: string
  - variant: 'success' | 'error' | 'warning' | 'info'
  - duration?: number (default 5000ms)
  - action?: { label: string, onClick: () => void }
</component_spec>

<task>
Create a Toast notification system with provider, hook, and toast component that supports multiple simultaneous toasts with animations.
</task>

<motivation>
App currently has no notification system — errors and confirmations go unnoticed. Aligns with the design system's feedback component roadmap. Accessibility audit flagged missing status announcements.
</motivation>

<requirements>
1. **Functionality**:
   - Show toast with message and variant
   - Auto-dismiss after duration
   - Manual dismiss on click
   - Queue multiple toasts (max 3 visible)
   - Optional action button
2. **Styling**:
   - Variant colors (green/red/yellow/blue)
   - Slide-in animation from top-right
   - Fade-out on dismiss
   - Icon per variant
3. **Accessibility**:
   - role="alert" for important messages
   - aria-live="polite" for info
   - Focusable dismiss button
   - Keyboard dismissible (Escape)
4. **Responsiveness**:
   - Full-width on mobile
   - Fixed width on desktop
   - Stack vertically
</requirements>

<constraints>
- Use Radix Toast primitive as base
- Follow existing design system colors
- No external toast libraries
- Support both light and dark mode
- Do not use setTimeout for debounce — use a proper debounce utility
- Do not break existing ProductCard component API
</constraints>

<output_format>
1. src/components/ui/Toast/Toast.tsx - Toast component
2. src/components/ui/Toast/ToastProvider.tsx - Context provider
3. src/components/ui/Toast/useToast.ts - Hook for triggering toasts
4. src/components/ui/Toast/index.ts - Exports
5. src/components/ui/Toast/Toast.stories.tsx - Storybook stories
</output_format>

<success_criteria>
- Toasts appear with correct styling per variant
- Auto-dismiss works with configurable duration
- Multiple toasts stack properly
- Animations are smooth (60fps)
- Accessible (passes axe audit)
- Works in light and dark mode
</success_criteria>
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aytuncyildizli",
  "slug": "reprompter",
  "displayName": "RePrompter",
  "latest": {
    "version": "7.0.0",
    "publishedAt": 1771191889061,
    "commit": "https://github.com/openclaw/skills/commit/4b3c37df4b74257ceed0e9b6cdf0d17879461340"
  },
  "history": []
}
```

### scripts/create-past-releases.sh

```shell
#!/usr/bin/env bash
# Create GitHub Releases for all versions in CHANGELOG.md
# Run once after merging. Requires: gh CLI with repo write access.
# Usage: ./scripts/create-past-releases.sh [--dry-run]
#
# NOTE: Tags must already exist pointing to the correct commits.
# This script will NOT create tags — it only creates GitHub Releases.
# Create tags manually first:
#   git tag v5.0.0 <commit-hash>
#   git tag v6.0.0 <commit-hash>
#   git push origin --tags

set -euo pipefail

DRY_RUN=false
[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=true

CHANGELOG="CHANGELOG.md"
VERSIONS=$(grep -E -o '^## v[0-9]+\.[0-9]+\.[0-9]+' "$CHANGELOG" | sed 's/^## v//')
FIRST_VERSION=$(echo "$VERSIONS" | head -n 1)

for VERSION in $VERSIONS; do
  TAG="v${VERSION}"

  # Safety: skip if tag doesn't exist (don't create tags on HEAD)
  if ! git rev-parse "$TAG" >/dev/null 2>&1; then
    echo "⚠️  Tag $TAG not found — skipping (create it manually on the correct commit first)"
    continue
  fi

  # Extract notes using awk with -v to avoid escaping issues
  NOTES_FILE=$(mktemp)
  awk -v ver="$VERSION" '
    $0 ~ "^## v" ver { found=1; next }
    /^## v[0-9]/ { if(found) exit }
    found { print }
  ' "$CHANGELOG" > "$NOTES_FILE"

  if [ ! -s "$NOTES_FILE" ]; then
    echo "Release ${TAG}" > "$NOTES_FILE"
  fi

  FLAGS=""
  [ "$VERSION" = "$FIRST_VERSION" ] && FLAGS="--latest"

  if $DRY_RUN; then
    echo "=== $TAG $FLAGS ==="
    head -n 3 "$NOTES_FILE"
    echo "---"
  else
    echo "Creating release $TAG..."
    gh release create "$TAG" --title "$TAG" --notes-file "$NOTES_FILE" $FLAGS 2>&1 || echo "  ⚠️  Skipped (may already exist)"
  fi

  rm -f "$NOTES_FILE"
done
echo "Done!"
```

### scripts/package-skill.sh

```shell
#!/bin/bash
# Package reprompter skill for Claude.ai upload
# Excludes repo-level files per Anthropic's Skills Guide:
# "Don't include README.md inside your skill folder"

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
OUT="$REPO_DIR/reprompter-skill.zip"

cd "$REPO_DIR"

rm -f "$OUT"

zip -r "$OUT" . \
  -x ".git/*" \
  -x ".github/*" \
  -x "README.md" \
  -x "CONTRIBUTING.md" \
  -x "CHANGELOG.md" \
  -x "TESTING.md" \
  -x "LICENSE" \
  -x ".gitignore" \
  -x "assets/demo.*" \
  -x "assets/social-preview.*" \
  -x "scripts/create-past-releases.sh" \
  -x "scripts/package-skill.sh" \
  -x "reprompter-skill.zip"

echo "✅ Packaged to: $OUT"
echo "Contents:"
unzip -l "$OUT" | tail -n +4 | head -n -2
```

### scripts/validate-templates.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

REQUIRED_TAGS=(
  role
  context
  task
  motivation
  requirements
  constraints
  output_format
  success_criteria
)

TEMPLATE_DIR="docs/references"
EXCEPTION_TEMPLATE="team-brief-template.md"

if [[ ! -d "$TEMPLATE_DIR" ]]; then
  echo "ERROR: Template directory not found: $TEMPLATE_DIR"
  exit 1
fi

echo "Validating templates in $TEMPLATE_DIR"
echo "Required tags: ${REQUIRED_TAGS[*]}"
echo "Skipping explicit Markdown exception: $EXCEPTION_TEMPLATE"
echo

shopt -s nullglob
templates=("$TEMPLATE_DIR"/*.md)
shopt -u nullglob

if [[ ${#templates[@]} -eq 0 ]]; then
  echo "ERROR: No templates found in $TEMPLATE_DIR"
  exit 1
fi

checked=0
passed=0
failed=0

for template in "${templates[@]}"; do
  name="$(basename "$template")"

  if [[ "$name" == "$EXCEPTION_TEMPLATE" ]]; then
    echo "SKIP  $name (Markdown exception)"
    continue
  fi

  ((checked+=1))
  missing=()

  for tag in "${REQUIRED_TAGS[@]}"; do
    if ! grep -qi "<${tag}>" "$template"; then
      missing+=("$tag")
    fi
  done

  if [[ ${#missing[@]} -eq 0 ]]; then
    echo "PASS  $name"
    ((passed+=1))
  else
    echo "FAIL  $name"
    echo "      Missing tags: ${missing[*]}"
    ((failed+=1))
  fi
done

echo
if [[ "$failed" -eq 0 ]]; then
  echo "All $passed templates passed validation (checked: $checked, skipped: 1)."
  exit 0
else
  echo "$failed template(s) failed validation (checked: $checked, passed: $passed, skipped: 1)."
  exit 1
fi
```

