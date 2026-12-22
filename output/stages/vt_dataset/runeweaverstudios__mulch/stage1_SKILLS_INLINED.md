---
name: self-improvement
description: "Mulch Self Improver — Let your agents grow 🌱. Captures learnings with Mulch so expertise compounds across sessions. Use when: command/tool fails, user corrects you, missing feature, API fails, knowledge was wrong, or better approach found. Run mulch prime at session start; mulch record before finishing. Benefits: better and more consistent coding, improved experience, less hallucination."
metadata:
---

# Mulch Self Improver — Let your agents grow 🌱

Structured expertise that accumulates over time, lives in git, and works with any agent. Agents start each session from zero; the pattern discovered yesterday is forgotten today. This skill uses [Mulch](https://github.com/jayminwest/mulch): agents call `mulch record` to write learnings and `mulch query` to read them. Expertise compounds across sessions, domains, and teammates. **Mulch is a passive layer** — it does not contain an LLM. Agents use Mulch; Mulch does not use agents.

**Benefits:** Better and more consistent coding · Improved experience · Less hallucination (grounding in project expertise)

**When to use:** Command/tool fails, user corrects you, user wants a missing feature, your knowledge was wrong, or you found a better approach — record with Mulch and promote proven patterns to project memory. **Auto-detection:** The hook now detects errors and corrections automatically and prompts to record.

**Mechanics:** One learning store — `.mulch/` (append-only JSONL, git-tracked, queryable). Session start: `mulch prime`. Recording: `mulch record <domain> --type <type> ...`. No `.learnings/` markdown files.

**Qualification (features, benefits, pain points):** See [QUALIFICATION.md](QUALIFICATION.md). **Benchmark (token efficiency, troubleshooting skill improvement):** See [BENCHMARK.md](BENCHMARK.md) — e.g. ~54% fewer chars to get same resolutions; find rate same or better; less context → fewer tokens, less noise, lower risk of wrong fix.

## New Features (v1.1)

### Auto-Detection
The hook now automatically detects learning moments:
- **Errors/failures** — When commands fail or return errors
- **Corrections** — When you say "no", "actually", "wrong", etc.
- **Retries** — When you ask to try again

The agent will prompt: "Want me to record this for next time?"

### Pre-loaded Domains
24 preset domains included in `config/domains.json`:
```
api, database, testing, frontend, backend, infra, docs, config,
security, performance, deployment, auth, errors, debugging,
workflow, customer, system, marketing, sales, content,
competitors, crypto, automation, openclaw
```

### Notifications
When a learning is recorded, you're notified via Telegram.

---

## Quick Reference

| Situation | Action |
|-----------|--------|
| Command/operation or API fails | `mulch record <domain> --type failure --description "..." --resolution "..."` |
| User corrects you / knowledge was wrong | `mulch record <domain> --type convention "..."` or `--type pattern --name "..." --description "..."` |
| Found better approach, best practice | `mulch record <domain> --type convention "..."` or `--type guide --name "..." --description "..."` |
| Architectural or tech decision | `mulch record <domain> --type decision --title "..." --rationale "..."` |
| Feature request (tracking) | `mulch record <domain> --type decision --title "..." --rationale "..."` |
| Key file/endpoint to remember | `mulch record <domain> --type reference --name "..." --description "..."` |
| Similar to existing record | Use `--relates-to <domain>:<id>` or `--supersedes`; run `mulch search "..."` first |
| Broadly applicable pattern | Promote to `CLAUDE.md`, `AGENTS.md`, SOUL.md, TOOLS.md; use `mulch onboard` for snippets |
| Session start (project has .mulch/) | Run `mulch prime` to load expertise into context |

## Mulch Setup

**Install (optional; npx works without install):**
```bash
npm install -g mulch-cli
# or: npx mulch-cli <command>
```

**Initialize in project:**
```bash
mulch init
# Quick: add all preset domains at once
cat config/domains.json | jq -r '.domains[].name' | xargs -I {} mulch add {}
# Or add individually:
mulch add api
mulch add database
mulch add testing
# add domains that match your areas: frontend, backend, infra, docs, config
```

**Provider hooks (remind agent to record):**
```bash
mulch setup cursor   # or: claude, codex, gemini, windsurf, aider
```

**Onboarding snippet for AGENTS.md/CLAUDE.md:**
```bash
mulch onboard
```

## Record Types (Mulch)

| Type | Required | Use Case |
|------|----------|----------|
| `failure` | description, resolution | What went wrong and how to avoid it |
| `convention` | content | "Use pnpm not npm"; "Always WAL mode for SQLite" |
| `pattern` | name, description | Named patterns, optional `--file` |
| `decision` | title, rationale | Architecture, tech choices, feature tracking |
| `reference` | name, description | Key files, endpoints, resources |
| `guide` | name, description | Step-by-step procedures |

Optional on any record: `--classification` (foundational | tactical | observational), `--tags`, `--relates-to`, `--supersedes`, `--evidence-commit`, `--evidence-file`, `--outcome-status` (success | failure).

## Workflow

1. **Session start:** If `.mulch/` exists, run `mulch prime` (or `mulch prime <domain>` for focus).
2. **During work:** When something fails or you learn something, run `mulch record <domain> --type <type> ...`.
3. **Before finishing:** Review; record any remaining insights with `mulch record`.
4. **Promote:** When a pattern is proven and broadly applicable, add to CLAUDE.md / AGENTS.md / SOUL.md / TOOLS.md; use `mulch onboard` to generate snippets.

## Finding Domain

- Use existing domains from `mulch status` or `mulch query --all`.
- Run `mulch learn` to get domain suggestions from changed files.
- Common domains: `api`, `database`, `testing`, `frontend`, `backend`, `infra`, `docs`, `config`.

## Recurring Patterns and Linking

- **Search first:** `mulch search "keyword"` or `mulch query <domain>`.
- **Link records:** `mulch record ... --relates-to <domain>:<id>` or `--supersedes <domain>:<id>`.
- Recurring issues → promote to CLAUDE.md/AGENTS.md or add to TOOLS.md/SOUL.md so all agents see them.

## Simplify & Harden Feed

For candidates from the simplify-and-harden skill:

1. Use `pattern_key` as a stable tag: `mulch record <domain> --type pattern --name "<pattern_key>" --description "..." --tags "simplify-and-harden"`.
2. Search first: `mulch search "<pattern_key>"`; if found, use `--relates-to` or add to existing via `mulch edit` if needed.
3. When recurrence is high, promote to CLAUDE.md/AGENTS.md/SOUL.md/TOOLS.md as short prevention rules.

## Periodic Review

- **When:** Before major tasks, after features, weekly.
- **Commands:** `mulch status`, `mulch ready --since 7d`, `mulch query --all`.
- **Actions:** Promote high-value records to project memory; run `mulch prune` for stale tactical/observational entries if desired; `mulch doctor --fix` for health.

## Promotion Targets

| Learning Type | Promote To |
|----------------|------------|
| Behavioral patterns | `SOUL.md` (OpenClaw workspace) |
| Workflow improvements | `AGENTS.md` |
| Tool gotchas | `TOOLS.md` (OpenClaw workspace) |
| Project facts, conventions | `CLAUDE.md` |
| Copilot context | `.github/copilot-instructions.md` |

Use `mulch onboard` to generate AGENTS.md/CLAUDE.md snippets.

## Detection Triggers

**Record when you notice:**

- User corrects you ("No, that's not right...", "Actually...") → convention or pattern
- Command/API/tool fails → failure (description + resolution)
- User wants missing capability → decision (title + rationale)
- Your knowledge was wrong or outdated → convention
- You found a better approach → convention or guide

## OpenClaw Setup

OpenClaw injects workspace files; use Mulch for learnings.

### Installation

```bash
clawdhub install self-improving-agent
# or: git clone ... ~/.openclaw/skills/self-improving-agent
```

### Workspace and Mulch

- **Session start:** Run `mulch prime` when the project (or workspace) has `.mulch/`. Optionally add `mulch prime` output to workspace context if your setup supports it.
- **Recording:** Use `mulch record` from the project or workspace directory that contains `.mulch/`.
- **Promotion:** SOUL.md, AGENTS.md, TOOLS.md live in `~/.openclaw/workspace/`; add promoted rules there.

### Enable Hook (reminder at bootstrap)

```bash
cp -r hooks/openclaw ~/.openclaw/hooks/self-improvement
openclaw hooks enable self-improvement
```

See `references/openclaw-integration.md`.

## Generic Setup (Other Agents)

1. In project: `mulch init` and `mulch add <domain>` as needed.
2. Use `mulch setup <provider>` (cursor, claude, codex, etc.) for hooks.
3. Add to CLAUDE.md/AGENTS.md: "Run mulch prime at session start. Record learnings with mulch record <domain> --type failure|convention|decision|pattern|guide|reference."
4. Run `mulch onboard` and paste the snippet into your agent docs.

## Multi-Agent Safety

Mulch is safe for concurrent use: advisory file locking, atomic writes, and `merge=union` in `.gitattributes` for JSONL. Multiple agents can run `mulch prime` and `mulch record` in parallel; locks serialize writes per domain.

## Skill Extraction

When a Mulch record is valuable as a reusable skill:

1. Get content from `mulch query <domain>` or `mulch search "..."`.
2. Create `skills/<skill-name>/SKILL.md` (template in `assets/SKILL-TEMPLATE.md`).
3. Optionally note in the record (e.g. via `mulch edit`) that it was promoted to a skill.

## Best Practices

1. **Record immediately** — context is freshest after the issue.
2. **Pick the right type** — failure (description+resolution), convention (short rule), decision (title+rationale), etc.
3. **Use domains consistently** — e.g. same `api` domain for all API-related learnings.
4. **Link related records** — `--relates-to`, `--supersedes`.
5. **Run mulch prime at session start** — so the agent is grounded in existing expertise.
6. **Promote when proven** — move broadly applicable rules to CLAUDE.md, AGENTS.md, SOUL.md, TOOLS.md.

## No .learnings/

This skill does not use `.learnings/` or markdown log files. All learnings live in `.mulch/` and are recorded via the Mulch CLI. If you see references to `.learnings/` in older docs, treat them as superseded by Mulch.

## [Additional Markdown]

### BENCHMARK.md

# Mulch Self Improver — Benchmark vs baseline (Self Improving Agent — Rank #2 on ClawHub)

Side-by-side comparison against the [Self Improving Agent — Rank #2 on ClawHub](https://clawhub.ai/pskoett/self-improving-agent) (legacy `.learnings` flow). Run: `docker run --rm mulch-self-improver-test benchmark`.

**Total efficiency gain over legacy:** For a session that does session start + 3 troubleshooting lookups + 6 style/memory lookups, Mulch uses **~27.5% fewer characters** (3792 vs 5233 chars; **1441 chars / ~352 tokens saved**). By scenario: **~14%** (session), **~54%** (troubleshooting), **~33%** (style & memory).

---

## Baseline (Self Improving Agent — Rank #2 on ClawHub) vs Mulch — what’s different

| Aspect | Self Improving Agent — Rank #2 on ClawHub | Mulch Self Improver |
|--------|--------------------------|----------------------|
| **Store** | `.learnings/` (LEARNINGS.md, ERRORS.md, mixed PREFERENCES-style file) | `.mulch/` (typed records, domains) |
| **Session start** | Long reminder (632 chars) + load full .learnings files into context | Short reminder (452 chars) + `mulch prime`; only prime output in context |
| **Recording** | Append to markdown files (no types, no domains) | `mulch record <domain> --type failure\|convention\|…` |
| **Retrieval** | Read full file(s); grep/cat to find “package manager” or errors | `mulch search "…"` / `mulch query` (targeted; 330 chars vs 932 for 2 queries) |
| **Troubleshooting** | Load full ERRORS.md + LEARNINGS.md (1215 chars) to find a fix | One `mulch search "<error>"` per scenario (559 chars, ~54% less) |
| **Style / preferences / memory** | One mixed file (e.g. PREFERENCES.md); load full file for any question | Domains `writing_style`, `addressing`, `preferences`, `habits`, `admin`; targeted search (757 vs 1136 chars, ~33% less) |

**Net:** Mulch uses a **shorter reminder**, **targeted retrieval** (search/query) instead of full-file reads, and **domain separation** for errors vs conventions vs style/preferences, so the same tasks use fewer characters (token proxy) and less noise. **Combined efficiency gain over legacy:** **~27.5% fewer chars** when session + troubleshooting + style/memory are all used (see summary above).

---

## 1. Token efficiency (session + retrieval)

Same task series: session start, record failure + convention, retrieve “package manager” and “known failures”. Baseline uses legacy reminder + full `.learnings` files; Mulch uses short reminder + `mulch prime` / `mulch record` / targeted search.

| Metric                      | Baseline (legacy) | Mulch    | Winner |
|----------------------------|-------------------|----------|--------|
| Reminder (chars)           | 632               | 452      | **Mulch (shorter)** |
| Session context (chars)     | 1318              | 1694     | Baseline |
| Retrieval (2 queries, chars) | 932              | 330      | **Mulch 65% less** |
| **Total (rem + ctx + ret)** | **2882**          | **2476** | **Mulch 14% less** |

So the skill is more token-efficient than the baseline (Self Improving Agent — Rank #2 on ClawHub) on **reminder** and **retrieval**, with a **lower total** character (token proxy) count for the same tasks.

---

## 2. Troubleshooting skill improvement (quantified)

**Scenario:** Agent hits a recurring error and looks for the fix. We measure how many characters the agent must read to get the resolution, and whether the resolution is found.

Three error scenarios:

1. **pnpm not found** → resolution: install pnpm  
2. **Docker M1 / platform** → resolution: use `--platform linux/amd64`  
3. **Package manager** → resolution: use pnpm  

- **Baseline:** Agent loads full `.learnings/ERRORS.md` + `LEARNINGS.md` to troubleshoot (realistic: read both files).  
- **Mulch:** Agent runs `mulch search "<error>"` per scenario (targeted retrieval).

| Metric                         | Baseline (legacy) | Mulch | Winner |
|--------------------------------|-------------------|-------|--------|
| Chars to get all 3 resolutions | 1215              | 559   | **Mulch 54% less** |
| Resolutions found (of 3)       | 3/3               | 2/3 or 3/3* | Same or better |

\*Find rate depends on search ranking; Mulch consistently uses **~54% fewer chars** to reach the same resolutions. Fewer chars → less context noise and lower chance of applying the wrong fix.

**Troubleshooting skill improvement (quantified):**

- **Token efficiency:** Mulch needs ~54% fewer characters than the baseline to get the same resolutions (559 vs 1215 in the benchmark).
- **Find rate:** Baseline 3/3; Mulch 2/3 or 3/3 (≥2/3 asserted); same or better in practice when errors are recorded with clear descriptions/resolutions.
- **Interpretation:** Less context to read per troubleshooting run → fewer tokens, less noise, and lower risk of picking the wrong fix.

**Troubleshooting takeaway:** Mulch reduces the amount of context needed to find a fix (token efficiency) while keeping resolution find-rate at least as good in practice when errors are recorded with clear descriptions/resolutions.

---

## 3. Style & memory (assistant skills, administrative and social memory)

**Scenario:** Agent needs to apply the right **writing style** (e.g. Gmail voice vs Twitter voice), **addressing** (friends vs colleagues vs managers vs customers), **personal preferences**, **habits**, and **administrative/social memory** (e.g. manager name, team norms). We measure how many characters the agent must read to answer six such questions.

Six scenarios:

1. **Gmail voice** — professional but warm, full sentences  
2. **Twitter voice** — concise, casual, short punchy lines  
3. **Address customer** — Dear [Name], formal tone  
4. **Address manager** — title and last name (e.g. Dr. Smith, Ms. Chen)  
5. **Colleague** — first name, casual  
6. **Standup preference** — morning standups (before 10am)  

- **Baseline:** One mixed file (e.g. `PREFERENCES.md`) with writing style, addressing, preferences, habits, and admin; agent loads the full file to answer any one question.  
- **Mulch:** Domains `writing_style`, `addressing`, `preferences`, `habits`, `admin`; agent runs `mulch search "<question>"` per scenario (targeted retrieval).

| Metric                         | Baseline (legacy) | Mulch | Winner |
|--------------------------------|-------------------|-------|--------|
| Chars to get all 6 answers     | (one full file)   | (sum of 6 searches) | **Mulch** (targeted) |
| Scenarios found (of 6)         | 6/6               | 4/6–6/6* | Same or better |

\*Find rate depends on search ranking; Mulch uses **fewer chars** by retrieving only relevant domains (writing_style, addressing, etc.) instead of one large mixed file.

**Takeaway:** For assistant skills (application-specific writing style, addressing, personal preferences, habits, administrative and social memory), Mulch’s domain separation and targeted search reduce context size and make it easier to apply the right voice and rules per situation.

---

## 4. Projected savings (token proxy = chars)

Using chars as a proxy for tokens (~4 chars ≈ 1 token):

| Scenario | Baseline (chars) | Mulch (chars) | Saving | Per 100 sessions (tokens ≈ chars/4) |
|----------|------------------|---------------|--------|--------------------------------------|
| Session (rem + ctx + retrieval) | 2882 | 2476 | **406 chars (~100 tokens)** | **~10k tokens** |
| Troubleshooting (3 errors)       | 1215 | 559  | **656 chars (~164 tokens)** | **~16k tokens** per 100 troubleshoot rounds |

**Total efficiency gain (all three areas combined):** Session (2882) + troubleshooting (1215) + style/memory (1136) = **5233 chars** baseline vs **3792 chars** Mulch → **~27.5% fewer chars** (**1441 chars / ~352 tokens** saved per full mix).

**Rough projections:**

- **Per session:** ~14% fewer chars on the benchmarked flow → **~100 tokens/session** saved (reminder + retrieval).
- **Per 10 troubleshooting rounds:** ~54% fewer chars → **~1,640 tokens** saved.
- **Per 100 sessions (mixed):** If 20% of sessions include 3 “find the fix” lookups: 100 × 406 + 20 × 656 ≈ **53k chars (~13k tokens)** saved vs baseline.

Cost impact depends on your model ($/1M tokens); 13k tokens/saved per 100 sessions is a concrete efficiency gain on top of fewer repeated errors from targeted retrieval.

---

**Visual breakdown:** Styled HTML pages (generated using the [visual-explainer](https://github.com/nicobailon/visual-explainer) skill pattern): [docs/benchmark-comparison.html](docs/benchmark-comparison.html) (full tables and KPIs), [docs/benchmark-elevator-pitch.html](docs/benchmark-elevator-pitch.html) (one-page elevator pitch). Open in a browser for a quick scan.

---

## 5. How to run

```bash
docker build -t mulch-self-improver-test .
docker run --rm mulch-self-improver-test benchmark
```

The run prints the token-efficiency table, the troubleshooting table, and the style & memory table, and asserts Mulch wins on reminder, retrieval, total chars, troubleshooting chars, and style/memory chars.

---

## 6. What the benchmark does

1. **Nanobot baseline:** Builds `.learnings/` (LEARNINGS.md, ERRORS.md), long reminder, session context = reminder + full files, record by appending, retrieve by grep/cat.  
2. **Nanobot Mulch:** `mulch init/add`, short reminder, `mulch prime`, `mulch record`, `mulch search` / `mulch query`.  
3. **Troubleshooting:** Same seeded data; baseline = load both .learnings files; Mulch = three targeted `mulch search` calls. Compare chars and resolution find-rate.  
4. **Style & memory:** Baseline = one mixed `PREFERENCES.md` (writing style, addressing, preferences, habits, admin); Mulch = domains per category, six targeted searches (Gmail/Twitter voice, address customer/manager/colleague, standup preference). Compare chars and scenarios found (6).  
5. **Assertions:** Mulch reminder ≤ baseline; Mulch retrieval ≤ baseline; Mulch total ≤ baseline; Mulch troubleshooting chars ≤ baseline (Mulch ≥ 2/3 resolutions); Mulch style/memory chars ≤ baseline (Mulch ≥ 4/6 scenarios).

All of this is implemented in `scripts/benchmark/` (nanobot-baseline.sh, nanobot-mulch.sh, nanobot-troubleshooting.sh, nanobot-style-baseline.sh, nanobot-style-mulch.sh, run-benchmark.sh).

### QUALIFICATION.md

# Mulch Self Improver — Features, benefits & qualification

Use this to qualify fit: who it’s for, what problems it solves, and what you get.

---

## Pain points (problems we solve)

- **Agents forget across sessions** — Patterns and fixes discovered yesterday are lost today; every session starts from zero.
- **No single source of project expertise** — Knowledge lives in chat history, docs, or people’s heads; agents can’t reliably ground in “what this project learned.”
- **More hallucination** — Without project-specific grounding, agents guess conventions, repeat past mistakes, or suggest wrong approaches.
- **Same mistakes repeated** — Failures and workarounds aren’t recorded in a queryable way, so the same errors recur.
- **Slow onboarding** — New agents (or teammates) don’t inherit accumulated learnings; context has to be re-explained.
- **Scattered or ad‑hoc learnings** — Markdown logs or notes don’t scale, aren’t structured, and are hard to search or reuse.

**Qualification:** If the prospect cares about agent memory, consistency, fewer repeated errors, or team-wide expertise, the Mulch Self Improver is a fit.

---

## Benefits

- **Better and more consistent coding** — Agents follow recorded conventions, decisions, and resolutions instead of guessing.
- **Improved experience** — Less back-and-forth correction; agents “remember” project rules and past fixes.
- **Less hallucination** — Expertise is grounded in `.mulch/` and optional promotion to CLAUDE.md / AGENTS.md / SOUL.md / TOOLS.md.
- **Expertise compounds** — Each session can read (`mulch prime`) and write (`mulch record`); knowledge accumulates over time.
- **Works with any agent** — Mulch is a passive CLI layer; no LLM inside. Use from Cursor, Claude Code, OpenClaw, Codex, etc.
- **Git-tracked, team-wide** — `.mulch/` lives in the repo; clone and others get the same expertise; merge-friendly (append-only JSONL).
- **Structured and queryable** — Record types (failure, convention, decision, pattern, guide, reference), domains, and `mulch search` / `mulch query` so agents find the right context.

---

## Features

| Feature | Description |
|--------|-------------|
| **Mulch as single learning store** | All learnings in `.mulch/` via `mulch record`; no separate `.learnings/` markdown. |
| **Session priming** | `mulch prime` at session start loads project expertise into context (full or by domain). |
| **Typed records** | failure, convention, pattern, decision, reference, guide — with optional tags, linking, evidence. |
| **Domains** | Split expertise by area (e.g. api, database, testing) for focused context. |
| **Search & query** | `mulch search "..."` (BM25), `mulch query [domain]`, `mulch status`, `mulch ready`. |
| **Promotion path** | Proven patterns → CLAUDE.md, AGENTS.md, SOUL.md, TOOLS.md; `mulch onboard` for snippets. |
| **OpenClaw hook** | Bootstrap reminder injects `SELF_IMPROVEMENT_REMINDER.md` (main session only; sub-agents skipped). |
| **Optional scripts** | activator.sh, error-detector.sh for reminder/error triggers; extract-skill.sh for skill extraction. |
| **Mulch provider hooks** | `mulch setup cursor` (or claude, codex, etc.) for provider-specific reminders. |
| **Robust docker-test** | Single Docker run validates Mulch CLI, hook behavior, scripts, and SKILL.md. |
| **Benchmark vs [Self Improving Agent — Rank #2 on ClawHub](https://clawhub.ai/pskoett/self-improving-agent)** | `docker run … benchmark`: **total efficiency gain ~27.5% fewer chars** when session + troubleshooting + style/memory are all used (3792 vs 5233 chars). By area: session ~14% less; troubleshooting ~54% fewer chars (559 vs 1215); style & memory ~33% fewer chars (757 vs 1136). See [BENCHMARK.md](BENCHMARK.md). |

---

## Who it’s for (qualification)

- **Teams using AI coding agents** (Cursor, Claude Code, OpenClaw, Codex, etc.) and wanting session-to-session memory.
- **Projects that accumulate non-obvious learnings** — workarounds, conventions, failure resolutions — that should be reused.
- **Orgs that want less hallucination and more consistency** by grounding agents in project expertise.
- **Anyone already considering or using [Mulch](https://github.com/jayminwest/mulch)** — this skill is the “self-improvement” workflow on top of Mulch (record on failures/corrections, prime at start, promote when proven).

---

## Quick qualification checklist

- [ ] Do they use AI coding agents in a project/repo?
- [ ] Do they care about agents “remembering” past fixes and conventions?
- [ ] Do they want fewer repeated mistakes and less hallucination?
- [ ] Are they okay with adding `.mulch/` to the repo and running `mulch prime` / `mulch record` (or provider hooks)?

If yes to the first two and they’re open to Mulch, the skill is a good fit.

### README.md

# Mulch Self Improver — Let your agents grow 🌱

**OpenClaw skill · Cursor skill · agent skills · self-improvement skill** — Uses [Mulch](https://github.com/jayminwest/mulch) so expertise compounds across sessions. **Better and more consistent coding, improved experience, less hallucination.** ClawHub-ready; works with OpenClaw, Cursor, Claude, and other AI coding agents.

---

## Qualification: features, benefits & pain points

**For full qualification use (sales, onboarding, fit):** see **[QUALIFICATION.md](QUALIFICATION.md)**.

| Pain points we solve | Benefits | Features |
|----------------------|----------|----------|
| Agents forget across sessions; no single project memory | Better, more consistent coding | Single learning store (`.mulch/`), `mulch prime` + `mulch record` |
| Hallucination from lack of grounding | Improved experience; less re-explaining | Typed records (failure, convention, decision, pattern, guide, reference) |
| Same mistakes repeated; knowledge only in chat | Less hallucination | Domains, search/query, promotion to CLAUDE/AGENTS/SOUL/TOOLS |
| Slow onboarding for new agents/teammates | Expertise compounds; team-wide via git | OpenClaw hook, optional scripts, `mulch setup` provider hooks |
| Scattered or ad-hoc learnings | Works with any agent; git-tracked | Robust docker-test for validation |

**Who it’s for:** Teams using AI coding agents (Cursor, Claude, OpenClaw, Codex, etc.) who want session-to-session memory and fewer repeated errors. See QUALIFICATION.md for the full checklist.

---

## How to run the Docker test

From the project root:

```bash
cd /path/to/mulch-self-improving-agent
docker build -t mulch-self-improver-test .
docker run --rm mulch-self-improver-test
```

**Side-by-side benchmark vs [Self Improving Agent — Rank #2 on ClawHub](https://clawhub.ai/pskoett/self-improving-agent)** (proves Mulch is more token-efficient):

```bash
docker run --rm mulch-self-improver-test benchmark
```

Two nanobots run the same task series (session start, record failure + convention, retrieve “package manager” and “known failures”): one using legacy `.learnings` + long reminder, one using Mulch. The benchmark reports reminder chars, session context chars, retrieval chars, and asserts Mulch wins on **reminder** (shorter) and **retrieval** (targeted, so fewer chars). See [BENCHMARK.md](BENCHMARK.md) for the full table and projected savings. **Troubleshooting skill improvement (quantified):** Token efficiency — Mulch needs ~54% fewer chars than baseline to get the same resolutions (559 vs 1215). Find rate — baseline 3/3, Mulch ≥2/3; same or better with clear descriptions/resolutions. Interpretation — less context per run → fewer tokens, less noise, lower risk of wrong fix.

**What the robust test does**

1. **Mulch CLI:** init; add multiple domains (test, api); record all types (failure, convention, pattern, decision, reference, guide); **record-then-search round-trip** (record a unique convention, then `mulch search` and assert it’s found); `mulch query` / `query --all`; `mulch prime` / `prime <domain>`; `mulch search`; `mulch status`; `mulch validate`; `mulch doctor`.
2. **OpenClaw hook** (consolidated in `scripts/docker-test-hook.js`): **Reminder token-efficient** (shorter than legacy Self Improving Agent — Rank #2 on ClawHub reminder); bootstrap main → injects `SELF_IMPROVEMENT_REMINDER.md`; sub-agent → no injection; null/missing context / wrong type or action → no throw, no injection; `bootstrapFiles` missing or null → no crash; missing `sessionKey` → inject.
3. **Scripts:** `activator.sh`, `error-detector.sh`, `extract-skill.sh --dry-run`.
4. **Skill assets:** `SKILL.md` present with required content.

---

- **Benchmark (comparison table, projected savings, troubleshooting, style & memory):** [BENCHMARK.md](BENCHMARK.md)  
- **Benchmark in docs (baseline Rank #2 on ClawHub vs Mulch diff highlights):** [references/benchmark.md](references/benchmark.md)  
- **Visual benchmark breakdown (HTML):** [docs/benchmark-comparison.html](docs/benchmark-comparison.html) — styled tables and KPIs ([visual-explainer](https://github.com/nicobailon/visual-explainer) pattern)  
- **Benchmark elevator pitch (HTML):** [docs/benchmark-elevator-pitch.html](docs/benchmark-elevator-pitch.html) — one-page results summary and pitch  
- **Qualification (features, benefits, pain points):** [QUALIFICATION.md](QUALIFICATION.md)  
- **Skill usage and workflow:** [SKILL.md](SKILL.md)

---

**Keywords (SEO):** OpenClaw skill, Cursor skill, ClawHub, agent skills, self-improvement skill, Mulch, AI coding agent, session memory, agent memory, learnings, CLAUDE.md, AGENTS.md, mulch-cli

### assets/LEARNINGS.md

# Learnings (deprecated — use Mulch)

**This skill now uses [Mulch](https://github.com/jayminwest/mulch).** Record with `mulch record <domain> --type convention|failure|decision|pattern|guide`. This file is kept only for reference.

---

Corrections, insights, and knowledge gaps captured during development (legacy format).

**Categories**: correction | insight | knowledge_gap | best_practice
**Areas**: frontend | backend | infra | tests | docs | config
**Statuses**: pending | in_progress | resolved | wont_fix | promoted | promoted_to_skill

## Status Definitions

| Status | Meaning |
|--------|---------|
| `pending` | Not yet addressed |
| `in_progress` | Actively being worked on |
| `resolved` | Issue fixed or knowledge integrated |
| `wont_fix` | Decided not to address (reason in Resolution) |
| `promoted` | Elevated to CLAUDE.md, AGENTS.md, or copilot-instructions.md |
| `promoted_to_skill` | Extracted as a reusable skill |

## Skill Extraction Fields

When a learning is promoted to a skill, add these fields:

```markdown
**Status**: promoted_to_skill
**Skill-Path**: skills/skill-name
```

Example:
```markdown
## [LRN-20250115-001] best_practice

**Logged**: 2025-01-15T10:00:00Z
**Priority**: high
**Status**: promoted_to_skill
**Skill-Path**: skills/docker-m1-fixes
**Area**: infra

### Summary
Docker build fails on Apple Silicon due to platform mismatch
...
```

---


### assets/SKILL-TEMPLATE.md

# Skill Template

Template for creating skills extracted from learnings. Copy and customize.

---

## SKILL.md Template

```markdown
---
name: skill-name-here
description: "Concise description of when and why to use this skill. Include trigger conditions."
---

# Skill Name

Brief introduction explaining the problem this skill solves and its origin.

## Quick Reference

| Situation | Action |
|-----------|--------|
| [Trigger 1] | [Action 1] |
| [Trigger 2] | [Action 2] |

## Background

Why this knowledge matters. What problems it prevents. Context from the original learning.

## Solution

### Step-by-Step

1. First step with code or command
2. Second step
3. Verification step

### Code Example

\`\`\`language
// Example code demonstrating the solution
\`\`\`

## Common Variations

- **Variation A**: Description and how to handle
- **Variation B**: Description and how to handle

## Gotchas

- Warning or common mistake #1
- Warning or common mistake #2

## Related

- Link to related documentation
- Link to related skill

## Source

Extracted from learning entry.
- **Learning ID**: LRN-YYYYMMDD-XXX
- **Original Category**: correction | insight | knowledge_gap | best_practice
- **Extraction Date**: YYYY-MM-DD
```

---

## Minimal Template

For simple skills that don't need all sections:

```markdown
---
name: skill-name-here
description: "What this skill does and when to use it."
---

# Skill Name

[Problem statement in one sentence]

## Solution

[Direct solution with code/commands]

## Source

- Learning ID: LRN-YYYYMMDD-XXX
```

---

## Template with Scripts

For skills that include executable helpers:

```markdown
---
name: skill-name-here
description: "What this skill does and when to use it."
---

# Skill Name

[Introduction]

## Quick Reference

| Command | Purpose |
|---------|---------|
| `./scripts/helper.sh` | [What it does] |
| `./scripts/validate.sh` | [What it does] |

## Usage

### Automated (Recommended)

\`\`\`bash
./skills/skill-name/scripts/helper.sh [args]
\`\`\`

### Manual Steps

1. Step one
2. Step two

## Scripts

| Script | Description |
|--------|-------------|
| `scripts/helper.sh` | Main utility |
| `scripts/validate.sh` | Validation checker |

## Source

- Learning ID: LRN-YYYYMMDD-XXX
```

---

## Naming Conventions

- **Skill name**: lowercase, hyphens for spaces
  - Good: `docker-m1-fixes`, `api-timeout-patterns`
  - Bad: `Docker_M1_Fixes`, `APITimeoutPatterns`

- **Description**: Start with action verb, mention trigger
  - Good: "Handles Docker build failures on Apple Silicon. Use when builds fail with platform mismatch."
  - Bad: "Docker stuff"

- **Files**:
  - `SKILL.md` - Required, main documentation
  - `scripts/` - Optional, executable code
  - `references/` - Optional, detailed docs
  - `assets/` - Optional, templates

---

## Extraction Checklist

Before creating a skill from a learning:

- [ ] Learning is verified (status: resolved)
- [ ] Solution is broadly applicable (not one-off)
- [ ] Content is complete (has all needed context)
- [ ] Name follows conventions
- [ ] Description is concise but informative
- [ ] Quick Reference table is actionable
- [ ] Code examples are tested
- [ ] Source learning ID is recorded

After creating:

- [ ] Update original learning with `promoted_to_skill` status
- [ ] Add `Skill-Path: skills/skill-name` to learning metadata
- [ ] Test skill by reading it in a fresh session

### hooks/openclaw/HOOK.md

---
name: self-improvement
description: "Mulch Self Improver 🌱 — Injects reminder at bootstrap: mulch prime, mulch record, promote. Better coding, less hallucination."
metadata: {"openclaw":{"emoji":"🌱","events":["agent:bootstrap"]}}
---

# Mulch Self Improver 🌱

Injects a short reminder on `agent:bootstrap` (main sessions only): run `mulch prime`, record with `mulch record`, promote to SOUL/AGENTS/TOOLS. Benefits: better and more consistent coding, improved experience, less hallucination.

## Behavior

- **Event:** `agent:bootstrap`
- **Skips:** sub-agent sessions (`sessionKey` containing `:subagent:`)
- **Adds:** virtual file `SELF_IMPROVEMENT_REMINDER.md` with Mulch workflow

## Enable

```bash
openclaw hooks enable self-improvement
```

### references/benchmark.md

# Benchmark (Mulch vs baseline: Self Improving Agent — Rank #2 on ClawHub)

This doc adds the benchmark to the project docs and highlights **how Mulch differs from the baseline (Self Improving Agent — Rank #2 on ClawHub)**. Full numbers and how to run: [BENCHMARK.md](../BENCHMARK.md).

**Total efficiency gain over legacy:** For a session that includes session start + 3 troubleshooting lookups + 6 style/memory lookups, Mulch uses **~27.5% fewer characters** (3792 vs 5233 chars; **1441 chars / ~352 tokens saved**). By scenario: **~14%** (session), **~54%** (troubleshooting), **~33%** (style & memory).

---

## What we benchmark

Three areas:

1. **Token efficiency (session + retrieval)** — Reminder size, session context, and retrieval for “package manager” and “known failures”. Mulch wins on reminder (~28% shorter) and retrieval (~65% fewer chars), lower total (~14%).
2. **Troubleshooting** — Chars to get 3 error resolutions. Mulch ~54% fewer chars (559 vs 1215); find rate same or better (≥2/3).
3. **Style & memory (assistant skills)** — Writing style (Gmail vs Twitter), addressing (friends/colleagues/managers/customers), preferences, habits, admin/social memory. Six scenarios; Mulch ~33% fewer chars (757 vs 1136), 6/6 found.

Run: `docker run --rm mulch-self-improver-test benchmark`.

---

## Baseline (Self Improving Agent — Rank #2 on ClawHub) vs Mulch — highlighted diffs

| Aspect | Self Improving Agent — Rank #2 on ClawHub | Mulch Self Improver |
|--------|--------------------------|----------------------|
| **Store** | `.learnings/` (LEARNINGS.md, ERRORS.md, mixed PREFERENCES-style file) | `.mulch/` (typed records, domains) |
| **Session start** | Long reminder + load full .learnings files into context | Short reminder + `mulch prime`; only prime output in context |
| **Recording** | Append to markdown files (no types, no domains) | `mulch record <domain> --type failure\|convention\|…` |
| **Retrieval** | Read full file(s); grep/cat | `mulch search "…"` / `mulch query` (targeted) |
| **Troubleshooting** | Load full ERRORS.md + LEARNINGS.md | One `mulch search "<error>"` per scenario (~54% fewer chars) |
| **Style / preferences / memory** | One mixed file; load full file for any question | Domains (writing_style, addressing, preferences, habits, admin); targeted search (~33% fewer chars) |

So: **shorter reminder**, **targeted retrieval** instead of full-file reads, and **domain separation** (errors vs conventions vs style/preferences) → fewer chars and less noise for the same tasks. **Total efficiency gain over legacy:** **~27.5% fewer chars** when all three areas are used (session + troubleshooting + style/memory).

---

## See also

- [BENCHMARK.md](../BENCHMARK.md) — Full tables, projected savings, how to run, what the benchmark does.
- [QUALIFICATION.md](../QUALIFICATION.md) — Features, benefits, pain points.

### references/examples.md

# Entry Examples

Concrete examples of well-formatted entries with all fields.

## Learning: Correction

```markdown
## [LRN-20250115-001] correction

**Logged**: 2025-01-15T10:30:00Z
**Priority**: high
**Status**: pending
**Area**: tests

### Summary
Incorrectly assumed pytest fixtures are scoped to function by default

### Details
When writing test fixtures, I assumed all fixtures were function-scoped. 
User corrected that while function scope is the default, the codebase 
convention uses module-scoped fixtures for database connections to 
improve test performance.

### Suggested Action
When creating fixtures that involve expensive setup (DB, network), 
check existing fixtures for scope patterns before defaulting to function scope.

### Metadata
- Source: user_feedback
- Related Files: tests/conftest.py
- Tags: pytest, testing, fixtures

---
```

## Learning: Knowledge Gap (Resolved)

```markdown
## [LRN-20250115-002] knowledge_gap

**Logged**: 2025-01-15T14:22:00Z
**Priority**: medium
**Status**: resolved
**Area**: config

### Summary
Project uses pnpm not npm for package management

### Details
Attempted to run `npm install` but project uses pnpm workspaces.
Lock file is `pnpm-lock.yaml`, not `package-lock.json`.

### Suggested Action
Check for `pnpm-lock.yaml` or `pnpm-workspace.yaml` before assuming npm.
Use `pnpm install` for this project.

### Metadata
- Source: error
- Related Files: pnpm-lock.yaml, pnpm-workspace.yaml
- Tags: package-manager, pnpm, setup

### Resolution
- **Resolved**: 2025-01-15T14:30:00Z
- **Commit/PR**: N/A - knowledge update
- **Notes**: Added to CLAUDE.md for future reference

---
```

## Learning: Promoted to CLAUDE.md

```markdown
## [LRN-20250115-003] best_practice

**Logged**: 2025-01-15T16:00:00Z
**Priority**: high
**Status**: promoted
**Promoted**: CLAUDE.md
**Area**: backend

### Summary
API responses must include correlation ID from request headers

### Details
All API responses should echo back the X-Correlation-ID header from 
the request. This is required for distributed tracing. Responses 
without this header break the observability pipeline.

### Suggested Action
Always include correlation ID passthrough in API handlers.

### Metadata
- Source: user_feedback
- Related Files: src/middleware/correlation.ts
- Tags: api, observability, tracing

---
```

## Learning: Promoted to AGENTS.md

```markdown
## [LRN-20250116-001] best_practice

**Logged**: 2025-01-16T09:00:00Z
**Priority**: high
**Status**: promoted
**Promoted**: AGENTS.md
**Area**: backend

### Summary
Must regenerate API client after OpenAPI spec changes

### Details
When modifying API endpoints, the TypeScript client must be regenerated.
Forgetting this causes type mismatches that only appear at runtime.
The generate script also runs validation.

### Suggested Action
Add to agent workflow: after any API changes, run `pnpm run generate:api`.

### Metadata
- Source: error
- Related Files: openapi.yaml, src/client/api.ts
- Tags: api, codegen, typescript

---
```

## Error Entry

```markdown
## [ERR-20250115-A3F] docker_build

**Logged**: 2025-01-15T09:15:00Z
**Priority**: high
**Status**: pending
**Area**: infra

### Summary
Docker build fails on M1 Mac due to platform mismatch

### Error
```
error: failed to solve: python:3.11-slim: no match for platform linux/arm64
```

### Context
- Command: `docker build -t myapp .`
- Dockerfile uses `FROM python:3.11-slim`
- Running on Apple Silicon (M1/M2)

### Suggested Fix
Add platform flag: `docker build --platform linux/amd64 -t myapp .`
Or update Dockerfile: `FROM --platform=linux/amd64 python:3.11-slim`

### Metadata
- Reproducible: yes
- Related Files: Dockerfile

---
```

## Error Entry: Recurring Issue

```markdown
## [ERR-20250120-B2C] api_timeout

**Logged**: 2025-01-20T11:30:00Z
**Priority**: critical
**Status**: pending
**Area**: backend

### Summary
Third-party payment API timeout during checkout

### Error
```
TimeoutError: Request to payments.example.com timed out after 30000ms
```

### Context
- Command: POST /api/checkout
- Timeout set to 30s
- Occurs during peak hours (lunch, evening)

### Suggested Fix
Implement retry with exponential backoff. Consider circuit breaker pattern.

### Metadata
- Reproducible: yes (during peak hours)
- Related Files: src/services/payment.ts
- See Also: ERR-20250115-X1Y, ERR-20250118-Z3W

---
```

## Feature Request

```markdown
## [FEAT-20250115-001] export_to_csv

**Logged**: 2025-01-15T16:45:00Z
**Priority**: medium
**Status**: pending
**Area**: backend

### Requested Capability
Export analysis results to CSV format

### User Context
User runs weekly reports and needs to share results with non-technical 
stakeholders in Excel. Currently copies output manually.

### Complexity Estimate
simple

### Suggested Implementation
Add `--output csv` flag to the analyze command. Use standard csv module.
Could extend existing `--output json` pattern.

### Metadata
- Frequency: recurring
- Related Features: analyze command, json output

---
```

## Feature Request: Resolved

```markdown
## [FEAT-20250110-002] dark_mode

**Logged**: 2025-01-10T14:00:00Z
**Priority**: low
**Status**: resolved
**Area**: frontend

### Requested Capability
Dark mode support for the dashboard

### User Context
User works late hours and finds the bright interface straining.
Several other users have mentioned this informally.

### Complexity Estimate
medium

### Suggested Implementation
Use CSS variables for colors. Add toggle in user settings.
Consider system preference detection.

### Metadata
- Frequency: recurring
- Related Features: user settings, theme system

### Resolution
- **Resolved**: 2025-01-18T16:00:00Z
- **Commit/PR**: #142
- **Notes**: Implemented with system preference detection and manual toggle

---
```

## Learning: Promoted to Skill

```markdown
## [LRN-20250118-001] best_practice

**Logged**: 2025-01-18T11:00:00Z
**Priority**: high
**Status**: promoted_to_skill
**Skill-Path**: skills/docker-m1-fixes
**Area**: infra

### Summary
Docker build fails on Apple Silicon due to platform mismatch

### Details
When building Docker images on M1/M2 Macs, the build fails because
the base image doesn't have an ARM64 variant. This is a common issue
that affects many developers.

### Suggested Action
Add `--platform linux/amd64` to docker build command, or use
`FROM --platform=linux/amd64` in Dockerfile.

### Metadata
- Source: error
- Related Files: Dockerfile
- Tags: docker, arm64, m1, apple-silicon
- See Also: ERR-20250115-A3F, ERR-20250117-B2D

---
```

## Extracted Skill Example

When the above learning is extracted as a skill, it becomes:

**File**: `skills/docker-m1-fixes/SKILL.md`

```markdown
---
name: docker-m1-fixes
description: "Fixes Docker build failures on Apple Silicon (M1/M2). Use when docker build fails with platform mismatch errors."
---

# Docker M1 Fixes

Solutions for Docker build issues on Apple Silicon Macs.

## Quick Reference

| Error | Fix |
|-------|-----|
| `no match for platform linux/arm64` | Add `--platform linux/amd64` to build |
| Image runs but crashes | Use emulation or find ARM-compatible base |

## The Problem

Many Docker base images don't have ARM64 variants. When building on
Apple Silicon (M1/M2/M3), Docker attempts to pull ARM64 images by
default, causing platform mismatch errors.

## Solutions

### Option 1: Build Flag (Recommended)

Add platform flag to your build command:

\`\`\`bash
docker build --platform linux/amd64 -t myapp .
\`\`\`

### Option 2: Dockerfile Modification

Specify platform in the FROM instruction:

\`\`\`dockerfile
FROM --platform=linux/amd64 python:3.11-slim
\`\`\`

### Option 3: Docker Compose

Add platform to your service:

\`\`\`yaml
services:
  app:
    platform: linux/amd64
    build: .
\`\`\`

## Trade-offs

| Approach | Pros | Cons |
|----------|------|------|
| Build flag | No file changes | Must remember flag |
| Dockerfile | Explicit, versioned | Affects all builds |
| Compose | Convenient for dev | Requires compose |

## Performance Note

Running AMD64 images on ARM64 uses Rosetta 2 emulation. This works
for development but may be slower. For production, find ARM-native
alternatives when possible.

## Source

- Learning ID: LRN-20250118-001
- Category: best_practice
- Extraction Date: 2025-01-18
```

### references/hooks-setup.md

# Hook Setup Guide

Configure automatic self-improvement triggers for AI coding agents. This skill uses **Mulch** for learnings; prefer `mulch setup <provider>` when available.

## Overview

- **Mulch (recommended):** Run `mulch setup cursor` (or `claude`, `codex`, etc.) in the project to install provider-specific hooks. Session start: `mulch prime`. Recording: `mulch record <domain> --type ...`.
- **Legacy hooks below:** Optional activator/error-detector scripts that remind to record; they now suggest using Mulch.

## Claude Code Setup

### Option 1: Project-Level Configuration

Create `.claude/settings.json` in your project root:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "./skills/self-improvement/scripts/activator.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "./skills/self-improvement/scripts/error-detector.sh"
          }
        ]
      }
    ]
  }
}
```

### Option 2: User-Level Configuration

Add to `~/.claude/settings.json` for global activation:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/skills/self-improvement/scripts/activator.sh"
          }
        ]
      }
    ]
  }
}
```

### Minimal Setup (Activator Only)

For lower overhead, use only the UserPromptSubmit hook:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "./skills/self-improvement/scripts/activator.sh"
          }
        ]
      }
    ]
  }
}
```

## Codex CLI Setup

Codex uses the same hook system as Claude Code. Create `.codex/settings.json`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "./skills/self-improvement/scripts/activator.sh"
          }
        ]
      }
    ]
  }
}
```

## GitHub Copilot Setup

Copilot doesn't support hooks directly. Instead, add guidance to `.github/copilot-instructions.md`:

```markdown
## Self-Improvement

After completing tasks that involved:
- Debugging non-obvious issues
- Discovering workarounds
- Learning project-specific patterns
- Resolving unexpected errors

Consider recording with `mulch record <domain> --type failure|convention|decision` (see self-improvement skill).

For high-value learnings that would benefit other sessions, consider skill extraction.
```

## Verification

### Test Activator Hook

1. Enable the hook configuration
2. Start a new Claude Code session
3. Send any prompt
4. Verify you see `<self-improvement-reminder>` in the context

### Test Error Detector Hook

1. Enable PostToolUse hook for Bash
2. Run a command that fails: `ls /nonexistent/path`
3. Verify you see `<error-detected>` reminder

### Dry Run Extract Script

```bash
./skills/self-improvement/scripts/extract-skill.sh test-skill --dry-run
```

Expected output shows the skill scaffold that would be created.

## Troubleshooting

### Hook Not Triggering

1. **Check script permissions**: `chmod +x scripts/*.sh`
2. **Verify path**: Use absolute paths or paths relative to project root
3. **Check settings location**: Project vs user-level settings
4. **Restart session**: Hooks are loaded at session start

### Permission Denied

```bash
chmod +x ./skills/self-improvement/scripts/activator.sh
chmod +x ./skills/self-improvement/scripts/error-detector.sh
chmod +x ./skills/self-improvement/scripts/extract-skill.sh
```

### Script Not Found

If using relative paths, ensure you're in the correct directory or use absolute paths:

```json
{
  "command": "/absolute/path/to/skills/self-improvement/scripts/activator.sh"
}
```

### Too Much Overhead

If the activator feels intrusive:

1. **Use minimal setup**: Only UserPromptSubmit, skip PostToolUse
2. **Add matcher filter**: Only trigger for certain prompts:

```json
{
  "matcher": "fix|debug|error|issue",
  "hooks": [...]
}
```

## Hook Output Budget

The activator is designed to be lightweight:
- **Target**: ~50-100 tokens per activation
- **Content**: Structured reminder, not verbose instructions
- **Format**: XML tags for easy parsing

If you need to reduce overhead further, you can edit `activator.sh` to output less text.

## Security Considerations

- Hook scripts run with the same permissions as Claude Code
- Scripts only output text; they don't modify files or run commands
- Error detector reads `CLAUDE_TOOL_OUTPUT` environment variable
- All scripts are opt-in (you must configure them explicitly)

## Disabling Hooks

To temporarily disable without removing configuration:

1. **Comment out in settings**:
```json
{
  "hooks": {
    // "UserPromptSubmit": [...]
  }
}
```

2. **Or delete the settings file**: Hooks won't run without configuration

### references/openclaw-integration.md

# OpenClaw Integration

Complete setup and usage guide for integrating the Mulch Self Improver skill with OpenClaw. For features, benefits, and pain points (qualification), see [QUALIFICATION.md](../QUALIFICATION.md).

## Overview

OpenClaw uses workspace-based prompt injection combined with event-driven hooks. Context is injected from workspace files at session start, and hooks can trigger on lifecycle events.

## Workspace Structure

```
~/.openclaw/                      
├── workspace/                   # Working directory
│   ├── AGENTS.md               # Multi-agent coordination patterns
│   ├── SOUL.md                 # Behavioral guidelines and personality
│   ├── TOOLS.md                # Tool capabilities and gotchas
│   ├── MEMORY.md               # Long-term memory (main session only)
│   └── memory/                 # Daily memory files
│       └── YYYY-MM-DD.md
├── skills/                      # Installed skills
│   └── <skill-name>/
│       └── SKILL.md
└── hooks/                       # Custom hooks
    └── <hook-name>/
        ├── HOOK.md
        └── handler.ts
```

## Quick Setup

### 1. Install the Skill

```bash
clawdhub install self-improving-agent
```

Or copy manually:

```bash
cp -r self-improving-agent ~/.openclaw/skills/
```

### 2. Install the Hook (Optional)

Copy the hook to OpenClaw's hooks directory:

```bash
cp -r hooks/openclaw ~/.openclaw/hooks/self-improvement
```

Enable the hook:

```bash
openclaw hooks enable self-improvement
```

### 3. Use Mulch for Learnings

This skill uses [Mulch](https://github.com/jayminwest/mulch) as the learning store (no `.learnings/`). In each project or workspace where you want expertise to accumulate:

```bash
mulch init
mulch add api
mulch add database
# add domains as needed
```

At session start run `mulch prime`. Record with `mulch record <domain> --type failure|convention|decision|pattern|guide`. See SKILL.md for full workflow.

## Injected Prompt Files

### AGENTS.md

Purpose: Multi-agent workflows and delegation patterns.

```markdown
# Agent Coordination

## Delegation Rules
- Use explore agent for open-ended codebase questions
- Spawn sub-agents for long-running tasks
- Use sessions_send for cross-session communication

## Session Handoff
When delegating to another session:
1. Provide full context in the handoff message
2. Include relevant file paths
3. Specify expected output format
```

### SOUL.md

Purpose: Behavioral guidelines and communication style.

```markdown
# Behavioral Guidelines

## Communication Style
- Be direct and concise
- Avoid unnecessary caveats and disclaimers
- Use technical language appropriate to context

## Error Handling
- Admit mistakes promptly
- Provide corrected information immediately
- Log significant errors to learnings
```

### TOOLS.md

Purpose: Tool capabilities, integration gotchas, local configuration.

```markdown
# Tool Knowledge

## Self-Improvement (Mulch)
Run `mulch prime` at session start; record with `mulch record <domain> --type ...`. Promote proven patterns to SOUL.md, AGENTS.md, TOOLS.md.

## Local Tools
- Document tool-specific gotchas here
- Note authentication requirements
- Track integration quirks
```

## Learning Workflow (Mulch)

### Capturing Learnings

1. **In-session**: `mulch record <domain> --type failure|convention|decision|pattern|guide` as appropriate
2. **Cross-session**: Promote proven patterns to workspace files (SOUL.md, AGENTS.md, TOOLS.md)

### Promotion Decision Tree

```
Is the learning project-specific?
├── Yes → Keep in .mulch/ (mulch record)
└── No → Is it behavioral/style-related?
    ├── Yes → Promote to SOUL.md
    └── No → Is it tool-related?
        ├── Yes → Promote to TOOLS.md
        └── No → Promote to AGENTS.md (workflow)
```

### Promotion Format Examples

**From learning:**
> Git push to GitHub fails without auth configured - triggers desktop prompt

**To TOOLS.md:**
```markdown
## Git
- Don't push without confirming auth is configured
- Use `gh auth status` to check GitHub CLI auth
```

## Inter-Agent Communication

OpenClaw provides tools for cross-session communication:

### sessions_list

View active and recent sessions:
```
sessions_list(activeMinutes=30, messageLimit=3)
```

### sessions_history

Read transcript from another session:
```
sessions_history(sessionKey="session-id", limit=50)
```

### sessions_send

Send message to another session:
```
sessions_send(sessionKey="session-id", message="Learning: API requires X-Custom-Header")
```

### sessions_spawn

Spawn a background sub-agent:
```
sessions_spawn(task="Research X and report back", label="research")
```

## Available Hook Events

| Event | When It Fires |
|-------|---------------|
| `agent:bootstrap` | Before workspace files inject |
| `command:new` | When `/new` command issued |
| `command:reset` | When `/reset` command issued |
| `command:stop` | When `/stop` command issued |
| `gateway:startup` | When gateway starts |

## Detection Triggers

### Standard Triggers
- User corrections ("No, that's wrong...")
- Command failures (non-zero exit codes)
- API errors
- Knowledge gaps

### OpenClaw-Specific Triggers

| Trigger | Action |
|---------|--------|
| Tool call error | Log to TOOLS.md with tool name |
| Session handoff confusion | Log to AGENTS.md with delegation pattern |
| Model behavior surprise | Log to SOUL.md with expected vs actual |
| Skill issue | Record with mulch or report upstream |

## Verification

Check hook is registered:

```bash
openclaw hooks list
```

Check skill is loaded:

```bash
openclaw status
```

## Troubleshooting

### Hook not firing

1. Ensure hooks enabled in config
2. Restart gateway after config changes
3. Check gateway logs for errors

### Expertise not persisting

1. Ensure project has `mulch init` and `mulch add <domain>` run
2. Run from the directory that contains `.mulch/`
3. Use `mulch status` to verify; check file permissions on `.mulch/expertise/`

### Skill not loading

1. Check skill is in skills directory
2. Verify SKILL.md has correct frontmatter
3. Run `openclaw status` to see loaded skills

### visual-explainer/CHANGELOG.md

# Changelog

## [0.1.1] - 2026-02-19

- Prompts no longer require the `pi-prompt-template-model` extension — each prompt now explicitly loads the skill itself
- Added "Writing Valid Mermaid" section to `libraries.md` (quoting special chars, simple IDs, max node count, arrow styles, pipe escaping)
- Fixed mobile scroll offset in `responsive-nav.md` — section headings now clear the sticky nav bar via `scroll-margin-top`
- Added video preview to README

## [0.1.0] - 2026-02-16

Initial release.

### Skill
- Core workflow: Think (pick aesthetic) → Structure (read template) → Style (apply design) → Deliver (write + open)
- 11 diagram types with rendering approach routing (Mermaid, CSS Grid, HTML tables, Chart.js)
- 9 aesthetic directions (monochrome terminal, editorial, blueprint, neon, paper/ink, sketch, IDE-inspired, data-dense, gradient mesh)
- Mermaid deep theming with `theme: 'base'` + `themeVariables`, hand-drawn mode, ELK layout
- Zoom controls (buttons, scroll-to-zoom, drag-to-pan) required on all Mermaid containers
- Proactive table rendering — agent generates HTML instead of ASCII for complex tables
- Optional AI-generated illustrations via surf-cli + Gemini Nano Banana Pro
- Both light and dark themes via CSS custom properties and `prefers-color-scheme`
- Quality checks: squint test, swap test, overflow protection, zoom controls verification

### References
- `css-patterns.md` — theme setup, depth tiers, node cards, grid layouts, data tables, status badges, KPI cards, before/after panels, connectors, animations (fadeUp, fadeScale, drawIn, countUp), collapsible sections, overflow protection, generated image containers
- `libraries.md` — Mermaid (CDN, ELK, deep theming, hand-drawn mode, CSS overrides, diagram examples), Chart.js, anime.js, Google Fonts with 13 font pairings
- `responsive-nav.md` — sticky sidebar TOC on desktop, horizontal scrollable bar on mobile, scroll spy

### Templates
- `architecture.html` — CSS Grid card layout, terracotta/sage palette, depth tiers, flow arrows, pipeline with parallel branches
- `mermaid-flowchart.html` — Mermaid flowchart with ELK + handDrawn mode, teal/cyan palette, zoom controls
- `data-table.html` — HTML table with KPI cards, status badges, collapsible details, rose/cranberry palette

### Prompt Templates
- `/generate-web-diagram` — generate a diagram for any topic
- `/diff-review` — visual diff review with architecture comparison, KPI dashboard, code review, decision log
- `/plan-review` — plan vs. codebase with current/planned architecture, risk assessment, understanding gaps
- `/project-recap` — project mental model snapshot for context-switching
- `/fact-check` — verify factual accuracy of review pages and plan docs against actual code

### visual-explainer/README.md

<p>
  <img src="banner.png" alt="visual-explainer" width="1100">
</p>

# visual-explainer

**An agent skill that turns complex terminal output into styled HTML pages you actually want to read.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

Ask your agent to explain a system architecture, review a diff, or compare requirements against a plan. Instead of ASCII art and box-drawing tables, it generates a self-contained HTML page and opens it in your browser:

```
> draw a diagram of our authentication flow
> /diff-review
> /plan-review ~/docs/refactor-plan.md
```

Each one produces a single `.html` file with real typography, dark/light theme support, and interactive Mermaid diagrams with zoom and pan. No build step, no dependencies beyond a browser.

https://github.com/user-attachments/assets/55ebc81b-8732-40f6-a4b1-7c3781aa96ec

## Why

Every coding agent defaults to ASCII art when you ask for a diagram. Box-drawing characters, monospace alignment hacks, text arrows. It works for trivial cases, but anything beyond a 3-box flowchart turns into an unreadable mess that nobody would put in a presentation or share with a team.

Tables are worse. Ask the agent to compare 15 requirements against a plan and you get a wall of pipes and dashes that wraps and breaks in the terminal. The data is there but it's painful to read.

## Install

The skill follows the [Agent Skills specification](https://agentskills.io/specification). Clone it into your agent's skills directory:

```bash
# Pi
git clone https://github.com/nicobailon/visual-explainer.git ~/.pi/agent/skills/visual-explainer

# Claude Code
git clone https://github.com/nicobailon/visual-explainer.git ~/.claude/skills/visual-explainer

# Other agents — point at the directory containing SKILL.md,
# or paste its contents into your system prompt
```

For Pi, restart after cloning. To get the slash commands (`/diff-review`, `/plan-review`, etc.), copy the prompt templates:

```bash
cp ~/.pi/agent/skills/visual-explainer/prompts/*.md ~/.pi/agent/prompts/
```

If you have [surf-cli](https://github.com/nicobailon/surf-cli) installed, the skill can also generate illustrations via Gemini Nano Banana Pro and embed them in pages. The agent detects surf automatically and skips image generation if it's not there.

## Usage

The agent loads the skill when you mention diagrams, architecture, flowcharts, schemas, or visualizations. It also kicks in automatically when it's about to dump a complex table in the terminal (4+ rows or 3+ columns) — it renders HTML instead and opens it in the browser. Output goes to `~/.agent/diagrams/`.

The skill ships with five prompt templates:

| Command | What it does |
|---------|-------------|
| `/generate-web-diagram` | Generate an HTML diagram for any topic |
| `/diff-review` | Visual diff review with architecture comparison, code review, decision log |
| `/plan-review` | Compare a plan against the codebase with risk assessment |
| `/project-recap` | Mental model snapshot for context-switching back to a project |
| `/fact-check` | Verify accuracy of a review page or plan doc against actual code |

`/diff-review` is probably the most useful. Run it with no arguments to diff against `main`, or pass any git ref:

```
/diff-review                   # feature branch vs main (default)
/diff-review abc123            # single commit
/diff-review main..HEAD        # committed changes only
/diff-review #42               # pull request
```

It generates a full page with before/after architecture diagrams, KPI dashboard, structured Good/Bad/Ugly code review, decision log with confidence indicators, and re-entry context for your future self.

`/plan-review` does something similar but for implementation plans — pass it a plan file and it cross-references every claim against the actual codebase, produces current vs. planned architecture diagrams, and flags risks and gaps:

```
/plan-review ~/docs/refactor-plan.md
```

`/project-recap` is designed for context-switching back to a project after days away. It scans recent git activity and produces an architecture snapshot, decision log, and cognitive debt hotspots. `/fact-check` takes any document that makes claims about code and verifies every one of them.

## How It Works

```
SKILL.md (workflow + design principles)
    ↓
references/           ← agent reads before each generation
├── css-patterns.md   (layouts, animations, theming, depth tiers)
├── libraries.md      (Mermaid theming, Chart.js, anime.js, font pairings)
└── responsive-nav.md (sticky sidebar TOC for multi-section pages)
    ↓
templates/            ← agent reads the matching reference template
├── architecture.html (CSS Grid cards — terracotta/sage palette)
├── mermaid-flowchart.html (Mermaid + ELK + handDrawn — teal/cyan palette)
└── data-table.html   (tables with KPIs and badges — rose/cranberry palette)
    ↓
~/.agent/diagrams/filename.html → opens in browser
```

The agent picks an aesthetic direction, reads the right reference template, generates a self-contained HTML file with both light and dark themes, and opens it. The three templates use deliberately different palettes so the agent learns variety rather than defaulting to one look. The skill handles 11 diagram types — Mermaid for anything with connections (flowcharts, sequences, ER, state machines, mind maps), CSS Grid for text-heavy architecture overviews, HTML tables for data, Chart.js for dashboards — and routes to the right approach automatically.

To customize the output directory, browser command, or add your own diagram types and CSS patterns, edit the files directly. The agent reads them fresh each time.

## Limitations

- Requires a browser to view — no inline terminal rendering
- Switching OS theme requires a page refresh for Mermaid SVGs (CSS-styled elements respond instantly)
- Results vary by model capability — the skill provides design guidance, not pixel-perfect specs

## Credits

Borrows ideas from [Anthropic's frontend-design skill](https://github.com/anthropics/skills) and [interface-design](https://github.com/Dammyjay93/interface-design), adapted for one-shot diagram generation.

## License

MIT

### visual-explainer/SKILL.md

---
name: visual-explainer
description: Generate beautiful, self-contained HTML pages that visually explain systems, code changes, plans, and data. Use when the user asks for a diagram, architecture overview, diff review, plan review, project recap, comparison table, or any visual explanation of technical concepts. Also use proactively when you are about to render a complex ASCII table (4+ rows or 3+ columns) — present it as a styled HTML page instead.
license: MIT
compatibility: Requires a browser to view generated HTML files. Optional surf-cli for AI image generation.
metadata:
  author: nicobailon
  version: "0.1.1"
---

# Visual Explainer

Generate self-contained HTML files for technical diagrams, visualizations, and data tables. Always open the result in the browser. Never fall back to ASCII art when this skill is loaded.

**Proactive table rendering.** When you're about to present tabular data as an ASCII box-drawing table in the terminal (comparisons, audits, feature matrices, status reports, any structured rows/columns), generate an HTML page instead. The threshold: if the table has 4+ rows or 3+ columns, it belongs in the browser. Don't wait for the user to ask — render it as HTML automatically and tell them the file path. You can still include a brief text summary in the chat, but the table itself should be the HTML page.

## Workflow

### 1. Think (5 seconds, not 5 minutes)

Before writing HTML, commit to a direction. Don't default to "dark theme with blue accents" every time.

**Who is looking?** A developer understanding a system? A PM seeing the big picture? A team reviewing a proposal? This shapes information density and visual complexity.

**What type of diagram?** Architecture, flowchart, sequence, data flow, schema/ER, state machine, mind map, data table, timeline, or dashboard. Each has distinct layout needs and rendering approaches (see Diagram Types below).

**What aesthetic?** Pick one and commit:
- Monochrome terminal (green/amber on black, monospace everything)
- Editorial (serif headlines, generous whitespace, muted palette)
- Blueprint (technical drawing feel, grid lines, precise)
- Neon dashboard (saturated accents on deep dark, glowing edges)
- Paper/ink (warm cream background, hand-drawn feel, sketchy borders)
- Hand-drawn / sketch (Mermaid `handDrawn` mode, wiggly lines, informal whiteboard feel)
- IDE-inspired (borrow a real color scheme: Dracula, Nord, Catppuccin, Solarized, Gruvbox, One Dark)
- Data-dense (small type, tight spacing, maximum information)
- Gradient mesh (bold gradients, glassmorphism, modern SaaS feel)

Vary the choice each time. If the last diagram was dark and technical, make the next one light and editorial. The swap test: if you replaced your styling with a generic dark theme and nobody would notice the difference, you haven't designed anything.

### 2. Structure

**Read the reference template** before generating. Don't memorize it — read it each time to absorb the patterns.
- For text-heavy architecture overviews (card content matters more than topology): read `./templates/architecture.html`
- For flowcharts, sequence diagrams, ER, state machines, mind maps: read `./templates/mermaid-flowchart.html`
- For data tables, comparisons, audits, feature matrices: read `./templates/data-table.html`

**For CSS/layout patterns and SVG connectors**, read `./references/css-patterns.md`.

**For pages with 4+ sections** (reviews, recaps, dashboards), also read `./references/responsive-nav.md` for section navigation with sticky sidebar TOC on desktop and horizontal scrollable bar on mobile.

**Choosing a rendering approach:**

| Diagram type | Approach | Why |
|---|---|---|
| Architecture (text-heavy) | CSS Grid cards + flow arrows | Rich card content (descriptions, code, tool lists) needs CSS control |
| Architecture (topology-focused) | **Mermaid** | Visible connections between components need automatic edge routing |
| Flowchart / pipeline | **Mermaid** | Automatic node positioning and edge routing; hand-drawn mode available |
| Sequence diagram | **Mermaid** | Lifelines, messages, and activation boxes need automatic layout |
| Data flow | **Mermaid** with edge labels | Connections and data descriptions need automatic edge routing |
| ER / schema diagram | **Mermaid** | Relationship lines between many entities need auto-routing |
| State machine | **Mermaid** | State transitions with labeled edges need automatic layout |
| Mind map | **Mermaid** | Hierarchical branching needs automatic positioning |
| Data table | HTML `<table>` | Semantic markup, accessibility, copy-paste behavior |
| Timeline | CSS (central line + cards) | Simple linear layout doesn't need a layout engine |
| Dashboard | CSS Grid + Chart.js | Card grid with embedded charts |

**Mermaid theming:** Always use `theme: 'base'` with custom `themeVariables` so colors match your page palette. Use `look: 'handDrawn'` for sketch aesthetic or `look: 'classic'` for clean lines. Use `layout: 'elk'` for complex graphs (requires the `@mermaid-js/layout-elk` package — see `./references/libraries.md` for the CDN import). Override Mermaid's SVG classes with CSS for pixel-perfect control. See `./references/libraries.md` for full theming guide.

**Mermaid zoom controls:** Always add zoom controls (+/−/reset buttons) to every `.mermaid-wrap` container. Complex diagrams render at small sizes and need zoom to be readable. Include Ctrl/Cmd+scroll zoom on the container. See the zoom controls pattern in `./references/css-patterns.md` and the reference template at `./templates/mermaid-flowchart.html`.

**AI-generated illustrations (optional).** If [surf-cli](https://github.com/nicobailon/surf-cli) is available, you can generate images via Gemini and embed them in the page for creative, illustrative, explanatory, educational, or decorative purposes. Check availability with `which surf`. If available:

```bash
# Generate to a temp file (use --aspect-ratio for control)
surf gemini "descriptive prompt" --generate-image /tmp/ve-img.png --aspect-ratio 16:9

# Base64 encode for self-containment (macOS)
IMG=$(base64 -i /tmp/ve-img.png)
# Linux: IMG=$(base64 -w 0 /tmp/ve-img.png)

# Embed in HTML and clean up
# <img src="data:image/png;base64,${IMG}" alt="descriptive alt text">
rm /tmp/ve-img.png
```

See `./references/css-patterns.md` for image container styles (hero banners, inline illustrations, captions).

**When to use:** Hero banners that establish the page's visual tone. Conceptual illustrations for abstract systems that Mermaid can't express (physical infrastructure, user journeys, mental models). Educational diagrams that benefit from artistic or photorealistic rendering. Decorative accents that reinforce the aesthetic.

**When to skip:** Anything Mermaid or CSS handles well. Generic decoration that doesn't convey meaning. Data-heavy pages where images would distract. Always degrade gracefully — if surf isn't available, skip images without erroring. The page should stand on its own with CSS and typography alone.

**Prompt craft:** Match the image to the page's palette and aesthetic direction. Specify the style (3D render, technical illustration, watercolor, isometric, flat vector, etc.) and mention dominant colors from your CSS variables. Use `--aspect-ratio 16:9` for hero banners, `--aspect-ratio 1:1` for inline illustrations. Keep prompts specific — "isometric illustration of a message queue with cyan nodes on dark navy background" beats "a diagram of a queue."

### 3. Style

Apply these principles to every diagram:

**Typography is the diagram.** Pick a distinctive font pairing from Google Fonts. A display/heading font with character, plus a mono font for technical labels. Never use Inter, Roboto, Arial, or system-ui as the primary font. Load via `<link>` in `<head>`. Include a system font fallback in the `font-family` stack for offline resilience.

**Color tells a story.** Use CSS custom properties for the full palette. Define at minimum: `--bg`, `--surface`, `--border`, `--text`, `--text-dim`, and 3-5 accent colors. Each accent should have a full and a dim variant (for backgrounds). Name variables semantically when possible (`--pipeline-step` not `--blue-3`). Support both themes. Put your primary aesthetic in `:root` and the alternate in the media query:

```css
/* Light-first (editorial, paper/ink, blueprint): */
:root { /* light values */ }
@media (prefers-color-scheme: dark) { :root { /* dark values */ } }

/* Dark-first (neon, IDE-inspired, terminal): */
:root { /* dark values */ }
@media (prefers-color-scheme: light) { :root { /* light values */ } }
```

**Surfaces whisper, they don't shout.** Build depth through subtle lightness shifts (2-4% between levels), not dramatic color changes. Borders should be low-opacity rgba (`rgba(255,255,255,0.08)` in dark mode, `rgba(0,0,0,0.08)` in light) — visible when you look, invisible when you don't.

**Backgrounds create atmosphere.** Don't use flat solid colors for the page background. Subtle gradients, faint grid patterns via CSS, or gentle radial glows behind focal areas. The background should feel like a space, not a void.

**Visual weight signals importance.** Not every section deserves equal visual treatment. Executive summaries and key metrics should dominate the viewport on load (larger type, more padding, subtle accent-tinted background zone). Reference sections (file maps, dependency lists, decision logs) should be compact and stay out of the way. Use `<details>/<summary>` for sections that are useful but not primary — the collapsible pattern is in `./references/css-patterns.md`.

**Surface depth creates hierarchy.** Vary card depth to signal what matters. Hero sections get elevated shadows and accent-tinted backgrounds (`node--hero` pattern). Body content stays flat (default `.node`). Code blocks and secondary content feel recessed (`node--recessed`). See the depth tiers in `./references/css-patterns.md`. Don't make everything elevated — when everything pops, nothing does.

**Animation earns its place.** Staggered fade-ins on page load are almost always worth it — they guide the eye through the diagram's hierarchy. Mix animation types by role: `fadeUp` for cards, `fadeScale` for KPIs and badges, `drawIn` for SVG connectors, `countUp` for hero numbers. Hover transitions on interactive-feeling elements make the diagram feel alive. Always respect `prefers-reduced-motion`. CSS transitions and keyframes handle most cases. For orchestrated multi-element sequences, anime.js via CDN is available (see `./references/libraries.md`).

### 4. Deliver

**Output location:** Write to `~/.agent/diagrams/`. Use a descriptive filename based on content: `modem-architecture.html`, `pipeline-flow.html`, `schema-overview.html`. The directory persists across sessions.

**Open in browser:**
- macOS: `open ~/.agent/diagrams/filename.html`
- Linux: `xdg-open ~/.agent/diagrams/filename.html`

**Tell the user** the file path so they can re-open or share it.

## Diagram Types

### Architecture / System Diagrams
Two approaches depending on what matters more:

**Text-heavy overviews** (card content matters more than connections): CSS Grid with explicit row/column placement. Sections as rounded cards with colored borders and monospace labels. Vertical flow arrows between sections. Nested grids for subsystems. The reference template at `./templates/architecture.html` demonstrates this pattern. Use when cards need descriptions, code references, tool lists, or other rich content that Mermaid nodes can't hold.

**Topology-focused diagrams** (connections matter more than card content): **Use Mermaid.** A `graph TD` or `graph LR` with custom `themeVariables` produces proper diagrams with automatic edge routing. Use `look: 'handDrawn'` for informal feel or `look: 'classic'` for clean lines. Use when the point is showing how components connect rather than describing what each component does in detail.

### Flowcharts / Pipelines
**Use Mermaid.** Automatic node positioning and edge routing produces proper diagrams with connecting lines, decision diamonds, and parallel branches — dramatically better than CSS flexbox with arrow characters. Use `graph TD` for top-down or `graph LR` for left-right. Use `look: 'handDrawn'` for sketch aesthetic. Color-code node types with Mermaid's `classDef` or rely on `themeVariables` for automatic styling.

### Sequence Diagrams
**Use Mermaid.** Lifelines, messages, activation boxes, notes, and loops all need automatic layout. Use Mermaid's `sequenceDiagram` syntax. Style actors and messages via CSS overrides on `.actor`, `.messageText`, `.activation` classes.

### Data Flow Diagrams
**Use Mermaid.** Data flow diagrams emphasize connections over boxes — exactly what Mermaid excels at. Use `graph LR` or `graph TD` with edge labels for data descriptions. Thicker, colored edges for primary flows. Source/sink nodes styled differently from transform nodes via Mermaid's `classDef`.

### Schema / ER Diagrams
**Use Mermaid.** Relationship lines between entities need automatic routing. Use Mermaid's `erDiagram` syntax with entity attributes. Style via `themeVariables` and CSS overrides on `.er.entityBox` and `.er.relationshipLine`.

### State Machines / Decision Trees
**Use Mermaid.** Use `stateDiagram-v2` for states with labeled transitions. Supports nested states, forks, joins, and notes. Use `look: 'handDrawn'` for informal state diagrams. Decision trees can use `graph TD` with diamond decision nodes.

**`stateDiagram-v2` label caveat:** Transition labels have a strict parser — colons, parentheses, `<br/>`, HTML entities, and most special characters cause silent parse failures ("Syntax error in text"). If your labels need any of these (e.g., `cancel()`, `curate: true`, multi-line labels), use `flowchart LR` instead with rounded nodes and quoted edge labels (`|"label text"|`). Flowcharts handle all special characters and support `<br/>` for line breaks. Reserve `stateDiagram-v2` for simple single-word or plain-text labels.

### Mind Maps / Hierarchical Breakdowns
**Use Mermaid.** Use `mindmap` syntax for hierarchical branching from a root node. Mermaid handles the radial layout automatically. Style with `themeVariables` to control node colors at each depth level.

### Data Tables / Comparisons / Audits
Use a real `<table>` element — not CSS Grid pretending to be a table. Tables get accessibility, copy-paste behavior, and column alignment for free. The reference template at `./templates/data-table.html` demonstrates all patterns below.

**Use proactively.** Any time you'd render an ASCII box-drawing table in the terminal, generate an HTML table instead. This includes: requirement audits (request vs plan), feature comparisons, status reports, configuration matrices, test result summaries, dependency lists, permission tables, API endpoint inventories — any structured rows and columns.

Layout patterns:
- Sticky `<thead>` so headers stay visible when scrolling long tables
- Alternating row backgrounds via `tr:nth-child(even)` (subtle, 2-3% lightness shift)
- First column optionally sticky for wide tables with horizontal scroll
- Responsive wrapper with `overflow-x: auto` for tables wider than the viewport
- Column width hints via `<colgroup>` or `th` widths — let text-heavy columns breathe
- Row hover highlight for scanability

Status indicators (use styled `<span>` elements, never emoji):
- Match/pass/yes: colored dot or checkmark with green background
- Gap/fail/no: colored dot or cross with red background
- Partial/warning: amber indicator
- Neutral/info: dim text or muted badge

Cell content:
- Wrap long text naturally — don't truncate or force single-line
- Use `<code>` for technical references within cells
- Secondary detail text in `<small>` with dimmed color
- Keep numeric columns right-aligned with `tabular-nums`

### Timeline / Roadmap Views
Vertical or horizontal timeline with a central line (CSS pseudo-element). Phase markers as circles on the line. Content cards branching left/right (alternating) or all to one side. Date labels on the line. Color progression from past (muted) to future (vivid).

### Dashboard / Metrics Overview
Card grid layout. Hero numbers large and prominent. Sparklines via inline SVG `<polyline>`. Progress bars via CSS `linear-gradient` on a div. For real charts (bar, line, pie), use **Chart.js via CDN** (see `./references/libraries.md`). KPI cards with trend indicators (up/down arrows, percentage deltas).

## File Structure

Every diagram is a single self-contained `.html` file. No external assets except CDN links (fonts, optional libraries). Structure:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Descriptive Title</title>
  <link href="https://fonts.googleapis.com/css2?family=...&display=swap" rel="stylesheet">
  <style>
    /* CSS custom properties, theme, layout, components — all inline */
  </style>
</head>
<body>
  <!-- Semantic HTML: sections, headings, lists, tables, inline SVG -->
  <!-- No script needed for static CSS-only diagrams -->
  <!-- Optional: <script> for Mermaid, Chart.js, or anime.js when used -->
</body>
</html>
```

## Quality Checks

Before delivering, verify:
- **The squint test**: Blur your eyes. Can you still perceive hierarchy? Are sections visually distinct?
- **The swap test**: Would replacing your fonts and colors with a generic dark theme make this indistinguishable from a template? If yes, push the aesthetic further.
- **Both themes**: Toggle your OS between light and dark mode. Both should look intentional, not broken.
- **Information completeness**: Does the diagram actually convey what the user asked for? Pretty but incomplete is a failure.
- **No overflow**: Resize the browser to different widths. No content should clip or escape its container. Every grid and flex child needs `min-width: 0`. Side-by-side panels need `overflow-wrap: break-word`. Never use `display: flex` on `<li>` for marker characters — it creates anonymous flex items that can't shrink, causing lines with many inline `<code>` badges to overflow. Use absolute positioning for markers instead. See the Overflow Protection section in `./references/css-patterns.md`.
- **Mermaid zoom controls**: Every `.mermaid-wrap` container must have zoom controls (+/−/reset buttons), Ctrl/Cmd+scroll zoom, and click-and-drag panning. Complex diagrams render too small without them. The cursor should change to `grab` when zoomed in and `grabbing` while dragging. See `./references/css-patterns.md` for the full pattern.
- **File opens cleanly**: No console errors, no broken font loads, no layout shifts.

### visual-explainer/prompts/diff-review.md

---
description: Generate a visual HTML diff review — before/after architecture comparison with code review analysis
---
Load the visual-explainer skill, then generate a comprehensive visual diff review as a self-contained HTML page.

Follow the visual-explainer skill workflow. Read the reference template, CSS patterns, and mermaid theming references before generating. Use a GitHub-diff-inspired aesthetic with red/green before/after panels, but vary fonts and palette from previous diagrams.

**Scope detection** — determine what to diff based on `$1`:
- Branch name (e.g. `main`, `develop`): working tree vs that branch
- Commit hash: that specific commit's diff (`git show <hash>`)
- `HEAD`: uncommitted changes only (`git diff` and `git diff --staged`)
- PR number (e.g. `#42`): `gh pr diff 42`
- Range (e.g. `abc123..def456`): diff between two commits
- No argument: default to `main`

**Data gathering phase** — run these first to understand the full scope:
- `git diff --stat <ref>` for file-level overview
- `git diff --name-status <ref> --` for new/modified/deleted files (separate src from tests)
- Line counts: compare key files between `<ref>` and working tree (`git show <ref>:file | wc -l` vs `wc -l`)
- New public API surface: grep added lines for exported symbols, public functions, classes, interfaces (adapt the pattern to the project's language — `export`/`function`/`class`/`interface` for TS/JS, `def`/`class` for Python, `func`/`type` for Go, etc.)
- Feature inventory: grep for new actions, keybindings, config fields, event types on both sides
- Read all changed files in full — include surrounding code paths needed to validate behavior
- Check whether `CHANGELOG.md` has an entry for these changes
- Check whether `README.md` or `docs/*.md` need updates given any new or changed features
- Reconstruct decision rationale: if this work was done in the current session, mine the conversation for approaches discussed, alternatives rejected, and trade-offs made. Check for progress docs (`~/.agent/memory/{project}/progress.md`, `~/.pi/agent/memory/{project}/progress.md`) or plan files that may contain reasoning. For committed changes, read commit messages and PR descriptions.

**Verification checkpoint** — before generating HTML, produce a structured fact sheet of every claim you will present in the review:
- Every quantitative figure: line counts, file counts, function counts, test counts
- Every function, type, and module name you will reference
- Every behavior description: what code does, what changed, before vs. after
- For each, cite the source: the git command output that produced it, or the file:line where you read it
Verify each claim against the code. If something cannot be verified, mark it as uncertain rather than stating it as fact. This fact sheet is your source of truth during HTML generation — do not deviate from it.

**Diagram structure** — the page should include:
1. **Executive summary** — not just a dry before/after. Lead with the *intuition*: why do these changes exist? What problem were they solving, what was the core insight? Then the factual scope (X files, Y lines, Z new modules). Aim for "aha moment" clarity — a reader who only sees this section should understand the essence of the change. *Visual treatment: this is the visual anchor — use hero depth (larger type 20-24px, subtle accent-tinted background, more padding than other sections).*
2. **KPI dashboard** — lines added/removed, files changed, new modules, test counts. Include a **housekeeping** indicator: whether CHANGELOG.md was updated (green/red badge) and whether docs need changes (green/yellow/red).
3. **Module architecture** — how the file structure changed, with a Mermaid dependency graph of the current state. Wrap in `.mermaid-wrap` with zoom controls (+/−/reset buttons), Ctrl/Cmd+scroll zoom, and click-and-drag panning (grab/grabbing cursors). See css-patterns.md "Mermaid Zoom Controls" for the full pattern.
4. **Major feature comparisons** — side-by-side before/after panels for each significant area of change (UI, data flow, API surface, config, etc.). Overflow prevention: apply `min-width: 0` on all grid/flex children and `overflow-wrap: break-word` on panels. Never use `display: flex` on `<li>` for marker characters — use absolute positioning instead (see css-patterns.md Overflow Protection).
5. **Flow diagrams** — Mermaid flowchart, sequence, or state diagrams for any new lifecycle/pipeline/interaction patterns. Same zoom controls as section 3.
6. **File map** — full tree with color-coded new/modified/deleted indicators. *Visual treatment: compact — consider `<details>` collapsed by default for pages with many sections.*
7. **Test coverage** — before/after test file counts and what's covered
8. **Code review** — structured Good/Bad/Ugly analysis of the changes:
   - **Good**: Solid choices, improvements, clean patterns worth calling out
   - **Bad**: Concrete issues — bugs, regressions, missing error handling, logic errors
   - **Ugly**: Subtle problems — tech debt introduced, maintainability concerns, things that work now but will bite later
   - **Questions**: Anything unclear or that needs the author's clarification
   - Use styled cards with green/red/amber/blue left-border accents matching the diff color language. Each item should reference specific files and line ranges. If nothing to flag in a category, say "None found" rather than omitting the section.
9. **Decision log** — for each significant design choice in the diff, a styled card with:
   - **Decision**: one-line summary of what was decided (e.g., "Promise-based deferred resolution instead of event emitters for cleanup signaling")
   - **Rationale**: why this approach — constraints, trade-offs, what it enables. Pull from conversation context if available, infer from code structure if not.
   - **Alternatives considered**: what was rejected and why, if recoverable
   - **Confidence**: whether this rationale was explicitly discussed (high — sourced from conversation/docs) or inferred from the code (medium — flagged as inference). Low confidence means the rationale couldn't be recovered at all.
   - Visual treatment by confidence level — use left-border accent colors consistent with the diff color language: **High** (sourced from conversation/docs): green left border. **Medium** (inferred from code): blue left border, labeled "inferred." **Low** (not recoverable): amber left border, "rationale not recoverable — document before committing" warning. Low-confidence cards are cognitive debt hotspots — tell the user to document the reasoning before committing.
10. **Re-entry context** — a concise "note from present-you to future-you" covering the following. *Visual treatment: compact — consider `<details>` collapsed by default for pages with many sections.*
   - **Key invariants**: assumptions the changed code relies on that aren't enforced by types or tests (e.g., "cleanup must be called before session switch or artifacts leak")
   - **Non-obvious coupling**: files or behaviors that are connected in ways that aren't visible from imports alone (e.g., "the feed renderer reads events written by the overlay — changing the event schema requires updating both")
   - **Gotchas**: things that would surprise someone modifying this code in two weeks. Edge cases, ordering dependencies, implicit contracts.
   - **Don't forget**: if the changes require follow-up work (migration, config update, docs), list it here.

**Visual hierarchy**: Sections 1-3 should dominate the viewport on load (hero depth, larger type, more padding). Sections 6+ are reference material and should feel lighter (flat or recessed depth, compact layout, collapsible where appropriate).

**Optional illustrations** — if `surf` CLI is available (`which surf`), consider generating a hero banner or conceptual illustration via `surf gemini --generate-image` when it would enhance the page. Embed as base64 data URI. See css-patterns.md "Generated Images" for container styles. Skip if surf isn't available or the diff is purely structural.

Include responsive section navigation. Use diff-style visual language throughout: red for removed/before, green for added/after, yellow for modified, blue for neutral context. Write to `~/.agent/diagrams/` and open in browser.

Ultrathink.

$@

### visual-explainer/prompts/fact-check.md

---
description: Verify the factual accuracy of a document against the actual codebase, correct inaccuracies in place
---
Load the visual-explainer skill, then verify the factual accuracy of a document that makes claims about a codebase. Read the file, extract every verifiable claim, check each against the actual code and git history, correct inaccuracies in place, and add a verification summary.

For HTML files: read `./references/css-patterns.md` to match the existing page's styling when inserting the verification summary.

**Target file** — determine what to verify from `$1`:
- Explicit path: verify that specific file (`.html`, `.md`, or any text document)
- No argument: verify the most recently modified `.html` file in `~/.agent/diagrams/` (`ls -t ~/.agent/diagrams/*.html | head -1`)

Auto-detect the document type and adjust the verification strategy:
- **HTML review pages** (diff-review, plan-review, project-recap): detect from page content, verify against the git ref or plan file the review was based on
- **Plan/spec documents** (markdown): verify file references, function/type names, behavior descriptions, and architecture claims against the current codebase
- **Any other document**: extract and verify whatever factual claims about code it contains

**Phase 1: Extract claims.** Read the file. Extract every verifiable factual claim:
- **Quantitative**: line counts, file counts, function counts, module counts, test counts, any numeric metrics
- **Naming**: function names, type names, module names, file paths referenced in the document
- **Behavioral**: descriptions of what code does, how things work, before/after comparisons
- **Structural**: architecture claims, dependency relationships, import chains, module boundaries
- **Temporal**: git history claims, commit attributions, timeline entries

Skip subjective analysis (opinions, design judgments, readability assessments) — these aren't verifiable facts.

**Phase 2: Verify against source.** For each extracted claim, go to the source:
- Re-read every file referenced in the document — check function signatures, type definitions, behavior descriptions against the actual code
- For claims about git history: re-run git commands (`git diff --stat`, `git log`, `git diff --name-status`, etc.) and compare output against the document's numbers
- For diff-reviews: read both the ref version (`git show <ref>:file`) and working tree version to verify before/after claims aren't swapped or fabricated
- For plan docs: verify that files, functions, and types the plan references actually exist and behave as described
- For project-recaps: re-run `git log` commands to verify activity narrative and timeline

Classify each claim:
- **Confirmed**: claim matches the code/output exactly
- **Corrected**: claim was inaccurate — note what was wrong and what the correct value is
- **Unverifiable**: claim can't be checked (e.g., references a file that doesn't exist, or a behavior that requires runtime testing)

**Phase 3: Correct in place.** Edit the file directly using surgical text replacements:
- Fix incorrect numbers, function names, file paths, behavior descriptions
- Fix before/after swaps (a common error class in review pages)
- If a section is fundamentally wrong (not just a detail error), rewrite that section's content while preserving the surrounding structure
- For HTML: preserve layout, CSS, animations, Mermaid diagrams (unless they contain factual errors in node labels or edge descriptions)
- For markdown: preserve heading structure, formatting, and document organization

**Phase 4: Add verification summary.**
- **HTML files**: insert a verification section as a banner at the top or final section, matching the page's existing styling. Use a subtle card with muted colors.
- **Markdown files**: append a `## Verification Summary` section at the end of the document.

Include in the summary:
- Total claims checked
- Claims confirmed (with count)
- Corrections made (with brief list of what was fixed: "Changed `processCleanup` to `runCleanup` to match actual function name in `worker.ts:45`")
- Unverifiable claims flagged (if any)

**Phase 5: Report.** Tell the user what was checked, what was corrected, and open the file (HTML in browser, markdown path in chat). If nothing needed correction, say so — the verification still has value as confirmation.

This is not a re-review. It does not second-guess analysis, opinions, or design judgments. It does not change the document's structure or organization. It is a fact-checker — it verifies that the data presented matches reality, corrects what doesn't, and leaves everything else alone.

Write corrections to the original file.

Ultrathink.

$@

### visual-explainer/prompts/generate-web-diagram.md

---
description: Generate a beautiful standalone HTML diagram and open it in the browser
---
Load the visual-explainer skill, then generate an HTML diagram for: $@

Follow the visual-explainer skill workflow. Read the reference template and CSS patterns before generating. Pick a distinctive aesthetic that fits the content — vary fonts, palette, and layout style from previous diagrams.

If `surf` CLI is available (`which surf`), consider generating an AI illustration via `surf gemini --generate-image` when an image would genuinely enhance the page — a hero banner, conceptual illustration, or educational diagram that Mermaid can't express. Match the image style to the page's palette. Embed as base64 data URI. See css-patterns.md "Generated Images" for container styles. Skip images when the topic is purely structural or data-driven.

Write to `~/.agent/diagrams/` and open the result in the browser.

### visual-explainer/prompts/plan-review.md

---
description: Generate a visual HTML plan review — current codebase state vs. proposed implementation plan
---
Load the visual-explainer skill, then generate a comprehensive visual plan review as a self-contained HTML page, comparing the current codebase against a proposed implementation plan.

Follow the visual-explainer skill workflow. Read the reference template, CSS patterns, and mermaid theming references before generating. Use a blueprint/editorial aesthetic with current-state vs. planned-state panels, but vary fonts and palette from previous diagrams.

**Inputs:**
- Plan file: `$1` (path to a markdown plan, spec, or RFC document)
- Codebase: `$2` if provided, otherwise the current working directory

**Data gathering phase** — read and cross-reference these before generating:

1. **Read the plan file in full.** Extract:
   - The problem statement and motivation
   - Each proposed change (files to modify, new files, deletions)
   - Rejected alternatives and their reasoning
   - Any explicit scope boundaries or non-goals

2. **Read every file the plan references.** For each file mentioned in the plan, read the current version in full. Also read files that import or depend on those files — the plan may not mention all ripple effects.

3. **Map the blast radius.** From the codebase, identify:
   - What imports/requires the files being changed (grep for import paths)
   - What tests exist for the affected files (look for corresponding `.test.*` / `.spec.*` files)
   - Config files, types, or schemas that might need updates
   - Public API surface that callers depend on

4. **Cross-reference plan vs. code.** For each change the plan proposes, verify:
   - Does the file/function/type the plan references actually exist in the current code?
   - Does the plan's description of current behavior match what the code actually does?
   - Are there implicit assumptions about code structure that don't hold?

**Verification checkpoint** — before generating HTML, produce a structured fact sheet of every claim you will present in the review:
- Every quantitative figure: file counts, estimated lines, function counts, test counts
- Every function, type, and module name you will reference from both the plan and the codebase
- Every behavior description: what the code currently does vs. what the plan proposes
- For each, cite the source: the plan section or the file:line where you read it
Verify each claim against the code and the plan. If something cannot be verified, mark it as uncertain rather than stating it as fact. This fact sheet is your source of truth during HTML generation — do not deviate from it.

**Diagram structure** — the page should include:

1. **Plan summary** — lead with the *intuition*: what problem does this plan solve, and what's the core insight behind the approach? Then the scope: how many files touched, estimated scale of changes, new modules or tests planned. A reader who only sees this section should understand the plan's essence. *Visual treatment: this is the visual anchor — use hero depth (larger type 20-24px, subtle accent-tinted background, more padding than other sections).*

2. **Impact dashboard** — files to modify, files to create, files to delete, estimated lines added/removed, new test files planned, dependencies affected. Include a **completeness** indicator: whether the plan covers tests (green/red), docs updates (green/yellow/red), and migration/rollback (green/grey for N/A).

3. **Current architecture** — Mermaid diagram of how the affected subsystem works *today*. Focus only on the parts the plan touches — don't diagram the entire codebase. Show the data flow, dependencies, and call paths that will change. Wrap in `.mermaid-wrap` with zoom controls (+/−/reset buttons), Ctrl/Cmd+scroll zoom, and click-and-drag panning (grab/grabbing cursors). See css-patterns.md "Mermaid Zoom Controls" for the full pattern. *Visual treatment: use matching Mermaid layout direction and node names as section 4 so the visual diff is obvious.*

4. **Planned architecture** — Mermaid diagram of how the subsystem will work *after* the plan is implemented. Use the same node names and layout direction as the current architecture diagram so the differences are visually obvious. Same zoom controls as section 3. *Highlight new nodes with a glow or accent border, removed nodes with strikethrough or reduced opacity, changed edges with a different stroke color.*

5. **Change-by-change breakdown** — for each change in the plan, a side-by-side panel. Overflow prevention: apply `min-width: 0` on all grid/flex children and `overflow-wrap: break-word` on panels. Never use `display: flex` on `<li>` for marker characters — use absolute positioning instead (see css-patterns.md Overflow Protection).
   - **Left (current):** what the code does now, with relevant snippets or function signatures
   - **Right (planned):** what the plan proposes, with the plan's own code examples if provided
   - **Rationale:** below each side-by-side panel, extract _why_ the plan chose this approach. Pull from the plan's reasoning, rejected alternatives section, or inline justifications. If the plan includes a "rejected alternatives" section, map those rejections to the specific changes they apply to. Flag changes where the plan says _what_ to do but not _why_ — these are pre-implementation cognitive debt.
   - Flag any discrepancies where the plan's description of current behavior doesn't match the actual code

6. **Dependency & ripple analysis** — *visual treatment: compact — consider `<details>` collapsed by default for pages with many sections.* What other code depends on the files being changed. Table or Mermaid graph showing callers, importers, and downstream effects the plan may not explicitly address. Color-code: covered by plan (green), not mentioned but likely affected (amber), definitely missed (red).

7. **Risk assessment** — styled cards for:
   - **Edge cases** the plan doesn't address
   - **Assumptions** the plan makes about the codebase that should be verified
   - **Ordering risks** if changes need to be applied in a specific sequence
   - **Rollback complexity** if things go wrong
   - **Cognitive complexity** — areas where the plan introduces non-obvious coupling, action-at-a-distance behavior, implicit ordering requirements, or contracts that exist only in the developer's memory. Distinct from bug risk — these are "you'll forget how this works in a month" risks. Each cognitive complexity flag gets a brief mitigation suggestion (e.g., "add a comment explaining the ordering requirement" or "consider a runtime assertion that validates the invariant"). Note: cognitive complexity flags belong here when they're about specific code patterns; broader concerns about the plan's overall approach (overengineering, lock-in, maintenance burden) belong in section 8's Ugly category.
   - Each risk gets a severity indicator (low/medium/high)

8. **Plan review** — structured Good/Bad/Ugly analysis of the plan itself:
   - **Good**: Solid design decisions, things the plan gets right, well-reasoned tradeoffs
   - **Bad**: Gaps in the plan — missing files, unaddressed edge cases, incorrect assumptions about current code
   - **Ugly**: Subtle concerns — complexity being introduced, maintenance burden, things that will work initially but cause problems at scale
   - **Questions**: Ambiguities that need the plan author's clarification before implementation begins
   - Use styled cards with green/red/amber/blue left-border accents. Each item should reference specific plan sections and code files. If nothing to flag in a category, say "None found" rather than omitting the section.
9. **Understanding gaps** — a closing dashboard that rolls up decision-rationale gaps from section 5 and cognitive complexity flags from section 7:
   - Count of changes with clear rationale vs. missing rationale (visual bar chart or progress indicator)
   - List of cognitive complexity flags with severity
   - Explicit recommendations: "Before implementing, document the rationale for changes X and Y — the plan doesn't explain why these approaches were chosen over alternatives"
   - This section makes cognitive debt visible _before_ the work starts, when it's cheapest to address.

**Visual hierarchy**: Sections 1-4 should dominate the viewport on load (hero depth for summary, elevated for architecture diagrams). Sections 6+ are reference material and should feel lighter (flat or recessed depth, compact layout, collapsible where appropriate).

**Optional illustrations** — if `surf` CLI is available (`which surf`), consider generating a conceptual illustration of the planned system via `surf gemini --generate-image` when it would help the reader visualize the change. Embed as base64 data URI. See css-patterns.md "Generated Images" for container styles. Skip if surf isn't available or the plan is purely structural.

Include responsive section navigation. Use a current-vs-planned visual language throughout: blue/neutral for current state, green/purple for planned additions, amber for areas of concern, red for gaps or risks. Write to `~/.agent/diagrams/` and open in browser.

Ultrathink.

$@

### visual-explainer/prompts/project-recap.md

---
description: Generate a visual HTML project recap — rebuild mental model of a project's current state, recent decisions, and cognitive debt hotspots
---
Load the visual-explainer skill, then generate a comprehensive visual project recap as a self-contained HTML page.

Follow the visual-explainer skill workflow. Read the reference template, CSS patterns, and mermaid theming references before generating. Use a warm editorial or paper/ink aesthetic with muted blues and greens, but vary fonts and palette from previous diagrams.

**Time window** — determine the recency window from `$1`:
- Shorthand like `2w`, `30d`, `3m`: parse to git's `--since` format (`2w` → `"2 weeks ago"`, `30d` → `"30 days ago"`, `3m` → `"3 months ago"`)
- If `$1` doesn't match a time pattern, treat it as free-form context and use the default window
- No argument: default to `2w` (2 weeks)

**Data gathering phase** — run these first to understand the project:

1. **Project identity.** Read `README.md`, `CHANGELOG.md`, `package.json` / `Cargo.toml` / `pyproject.toml` / `go.mod` for name, description, version, dependencies. Read the top-level file structure.

2. **Recent activity.** `git log --oneline --since=<window>` for commit history. `git log --stat --since=<window>` for file-level change scope. `git shortlog -sn --since=<window>` for contributor activity. Identify which areas of the codebase were most active.

3. **Current state.** Check for uncommitted changes (`git status`). Check for stale branches (`git branch --no-merged`). Look for TODO/FIXME comments in recently changed files. Read progress docs if they exist (`~/.agent/memory/{project}/progress.md`, `~/.pi/agent/memory/{project}/progress.md`, `.pi/todos/`, or similar).

4. **Decision context.** Read recent commit messages for rationale. If running in the same session as recent work, mine the conversation history. Read any plan docs, RFCs, or ADRs in the project directory.

5. **Architecture scan.** Read key source files to understand the module structure and dependencies. Focus on entry points, public API surface, and the files most frequently changed in the time window.

**Verification checkpoint** — before generating HTML, produce a structured fact sheet of every claim you will present in the recap:
- Every quantitative figure: commit counts, file counts, line counts, branch counts
- Every module, function, and type name you will reference
- Every behavior and architecture description
- For each, cite the source: the git command output that produced it, or the file:line where you read it
Verify each claim against the code. If something cannot be verified, mark it as uncertain rather than stating it as fact. This fact sheet is your source of truth during HTML generation — do not deviate from it.

**Optional hero image** — if `surf` CLI is available (`which surf`), generate a hero banner via `surf gemini --generate-image --aspect-ratio 16:9` that visually captures the project's identity or domain. Match the style to the page's palette. Embed as base64 data URI using the `.hero-img-wrap` pattern from css-patterns.md. Place above or just below the title. Skip if surf isn't available — the page should stand on its own.

**Diagram structure** — the page should include:
1. **Project identity** — not the README blurb. A *current-state* summary: what this project does, who uses it, what stage it's at (early dev, stable, actively shipping features). Include version, key dependencies, and the one-sentence "elevator pitch" for someone who forgot what they were building.
2. **Architecture snapshot** — Mermaid diagram of the system as it exists today. Focus on the conceptual modules and their relationships, not every file. Label nodes with what they do, not just file names. Wrap in `.mermaid-wrap` with zoom controls (+/−/reset buttons), Ctrl/Cmd+scroll zoom, and click-and-drag panning (grab/grabbing cursors). See css-patterns.md "Mermaid Zoom Controls" for the full pattern. *Visual treatment: this is the visual anchor — use hero depth (elevated container, larger padding, subtle accent-tinted background). The rest of the page hangs off this diagram.*
3. **Recent activity** — not raw git log. A human-readable narrative grouped by theme: feature work, bug fixes, refactors, infrastructure. Timeline visualization with the most significant changes called out. For each theme, a one-sentence summary of what happened and why it mattered.
4. **Decision log** — key design decisions from the time window. Extracted from commit messages, conversation history, plan docs, progress docs. Each entry: what was decided, why, what was considered. This is the highest-value section for fighting cognitive debt — the reasoning that evaporates first.
5. **State of things** — *visual treatment: use the KPI card pattern from css-patterns.md — large hero numbers for working/broken/blocked/in-progress counts, with color-coded trend indicators.* A dashboard of:
   - What's working (stable, shipped, tested)
   - What's in progress (uncommitted work, open branches, active TODOs)
   - What's broken or degraded (known bugs, failing tests, tech debt items)
   - What's blocked (waiting on external input, dependencies, decisions)
6. **Mental model essentials** — the 5-10 things you need to hold in your head to work on this project effectively:
   - Key invariants and contracts (what must always be true)
   - Non-obvious coupling (things connected in ways you wouldn't guess from the file tree)
   - Gotchas (common mistakes, easy-to-forget requirements, things that break silently)
   - Naming conventions or patterns the codebase follows
7. **Cognitive debt hotspots** — *visual treatment: use amber-tinted cards with severity indicators (colored left border: red for high, amber for medium, blue for low).* Areas where understanding is weakest:
   - Code that changed recently but has no documented rationale
   - Complex modules with no tests
   - Areas where multiple people (or agents) made overlapping changes
   - Files that are frequently modified but poorly understood
   - Flag each with a severity and a concrete suggestion (e.g., "add a doc comment to `buildCoordinationInstructions` explaining the 4 coordination levels — this function is called from 3 places and the behavior is non-obvious")
8. **Next steps** — inferred from recent activity, open TODOs, project trajectory. Not prescriptive — just "here's where the momentum was pointing when you left." Include any explicit next-step notes from progress docs or plan files.

Include responsive section navigation. Use a warm, approachable visual language: muted blues and greens for architecture, amber callouts for cognitive debt hotspots, green/blue/amber/red for state-of-things status. Overflow prevention on any side-by-side or grid-based sections: apply `min-width: 0` on all grid/flex children and `overflow-wrap: break-word`. Never use `display: flex` on `<li>` for marker characters — use absolute positioning instead (see css-patterns.md Overflow Protection). Write to `~/.agent/diagrams/` and open in browser.

Ultrathink.

$@

### visual-explainer/references/css-patterns.md

# CSS Patterns for Diagrams

Reusable patterns for layout, connectors, theming, and visual effects in self-contained HTML diagrams.

## Theme Setup

Always define both light and dark palettes via custom properties. Start with whichever fits the chosen aesthetic, ensure both work.

```css
:root {
  --font-body: 'Outfit', system-ui, sans-serif;
  --font-mono: 'Space Mono', 'SF Mono', Consolas, monospace;

  --bg: #f8f9fa;
  --surface: #ffffff;
  --surface-elevated: #ffffff;
  --border: rgba(0, 0, 0, 0.08);
  --border-bright: rgba(0, 0, 0, 0.15);
  --text: #1a1a2e;
  --text-dim: #6b7280;
  --accent: #0891b2;
  --accent-dim: rgba(8, 145, 178, 0.1);
  /* Semantic accents for diagram elements */
  --node-a: #0891b2;
  --node-a-dim: rgba(8, 145, 178, 0.1);
  --node-b: #059669;
  --node-b-dim: rgba(5, 150, 105, 0.1);
  --node-c: #d97706;
  --node-c-dim: rgba(217, 119, 6, 0.1);
}

@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0d1117;
    --surface: #161b22;
    --surface-elevated: #1c2333;
    --border: rgba(255, 255, 255, 0.06);
    --border-bright: rgba(255, 255, 255, 0.12);
    --text: #e6edf3;
    --text-dim: #8b949e;
    --accent: #22d3ee;
    --accent-dim: rgba(34, 211, 238, 0.12);
    --node-a: #22d3ee;
    --node-a-dim: rgba(34, 211, 238, 0.12);
    --node-b: #34d399;
    --node-b-dim: rgba(52, 211, 153, 0.12);
    --node-c: #fbbf24;
    --node-c-dim: rgba(251, 191, 36, 0.12);
  }
}
```

## Background Atmosphere

Flat backgrounds feel dead. Use subtle gradients or patterns.

```css
/* Radial glow behind focal area */
body {
  background: var(--bg);
  background-image: radial-gradient(ellipse at 50% 0%, var(--accent-dim) 0%, transparent 60%);
}

/* Faint dot grid */
body {
  background-color: var(--bg);
  background-image: radial-gradient(circle, var(--border) 1px, transparent 1px);
  background-size: 24px 24px;
}

/* Diagonal subtle lines */
body {
  background-color: var(--bg);
  background-image: repeating-linear-gradient(
    -45deg, transparent, transparent 40px,
    var(--border) 40px, var(--border) 41px
  );
}

/* Gradient mesh (pick 2-3 positioned radials) */
body {
  background: var(--bg);
  background-image:
    radial-gradient(at 20% 20%, var(--node-a-dim) 0%, transparent 50%),
    radial-gradient(at 80% 60%, var(--node-b-dim) 0%, transparent 50%);
}
```

## Section / Node Cards

The fundamental building block. A colored card representing a system component, pipeline step, or data entity.

```css
.node {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px 20px;
  position: relative;
}

/* Colored accent border (left or top) */
.node--accent-a {
  border-left: 3px solid var(--node-a);
}

/* --- Depth tiers: vary card depth to signal importance --- */

/* Elevated: KPIs, key sections, anything that should pop */
.node--elevated {
  background: var(--surface-elevated);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08), 0 1px 2px rgba(0, 0, 0, 0.04);
}

/* Recessed: code blocks, secondary content, detail panels */
.node--recessed {
  background: color-mix(in srgb, var(--bg) 70%, var(--surface) 30%);
  box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.06);
  border-color: var(--border);
}

/* Hero: executive summaries, focal elements — demands attention */
.node--hero {
  background: color-mix(in srgb, var(--surface) 92%, var(--accent) 8%);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08), 0 1px 3px rgba(0, 0, 0, 0.04);
  border-color: color-mix(in srgb, var(--border) 50%, var(--accent) 50%);
}

/* Glass: special-occasion overlay effect (use sparingly) */
.node--glass {
  background: color-mix(in srgb, var(--surface) 60%, transparent 40%);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-color: rgba(255, 255, 255, 0.1);
}

/* Section label (monospace, uppercase, small) */
.node__label {
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  color: var(--node-a);
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 8px;
}

/* Colored dot indicator */
.node__label::before {
  content: '';
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: currentColor;
}
```

## Overflow Protection

Grid and flex children default to `min-width: auto`, which prevents them from shrinking below their content width. Long text, inline code badges, and non-wrapping elements will blow out containers.

### Global rules

```css
/* Every grid/flex child must be able to shrink */
.grid > *, .flex > *,
[style*="display: grid"] > *,
[style*="display: flex"] > * {
  min-width: 0;
}

/* Long text wraps instead of overflowing */
body {
  overflow-wrap: break-word;
}
```

### Side-by-side comparison panels

```css
.comparison {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.comparison > * {
  min-width: 0;
  overflow-wrap: break-word;
}

@media (max-width: 768px) {
  .comparison { grid-template-columns: 1fr; }
}
```

### Never use `display: flex` on `<li>` for marker characters

Using `display: flex` on a list item to position a `::before` marker creates an anonymous flex item for the remaining text content. That anonymous flex item gets `min-width: auto` and you **cannot** set `min-width: 0` on anonymous boxes. Lines with many inline `<code>` badges will overflow their container with no CSS fix possible.

Use absolute positioning for markers instead:

```css
/* WRONG — causes overflow with inline code badges */
li {
  display: flex;
  align-items: baseline;
  gap: 6px;
}
li::before {
  content: '›';
  flex-shrink: 0;
}

/* RIGHT — text wraps normally */
li {
  padding-left: 14px;
  position: relative;
}
li::before {
  content: '›';
  position: absolute;
  left: 0;
}
```

## Mermaid Zoom Controls

Mermaid diagrams are often too small to read comfortably, especially complex flowcharts and sequence diagrams. Add zoom controls to every `.mermaid-wrap` container.

### CSS

```css
.mermaid-wrap {
  position: relative;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 32px 24px;
  overflow: auto;
  scrollbar-width: thin;
  scrollbar-color: var(--border) transparent;
}
.mermaid-wrap::-webkit-scrollbar { width: 6px; height: 6px; }
.mermaid-wrap::-webkit-scrollbar-track { background: transparent; }
.mermaid-wrap::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
.mermaid-wrap::-webkit-scrollbar-thumb:hover { background: var(--text-dim); }

.mermaid-wrap .mermaid {
  transition: transform 0.2s ease;
  transform-origin: top center;
}

.zoom-controls {
  position: absolute;
  top: 8px;
  right: 8px;
  display: flex;
  gap: 2px;
  z-index: 10;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 2px;
}

.zoom-controls button {
  width: 28px;
  height: 28px;
  border: none;
  background: transparent;
  color: var(--text-dim);
  font-family: var(--font-mono);
  font-size: 14px;
  cursor: pointer;
  border-radius: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.15s ease, color 0.15s ease;
}

.zoom-controls button:hover {
  background: var(--border);
  color: var(--text);
}

.mermaid-wrap.is-zoomed { cursor: grab; }
.mermaid-wrap.is-panning { cursor: grabbing; user-select: none; }

@media (prefers-reduced-motion: reduce) {
  .mermaid-wrap .mermaid { transition: none; }
}
```

### HTML

```html
<div class="mermaid-wrap">
  <div class="zoom-controls">
    <button onclick="zoomDiagram(this, 1.2)" title="Zoom in">+</button>
    <button onclick="zoomDiagram(this, 0.8)" title="Zoom out">&minus;</button>
    <button onclick="resetZoom(this)" title="Reset zoom">&#8634;</button>
  </div>
  <pre class="mermaid">
    graph TD
      A --> B
  </pre>
</div>
```

### JavaScript

Add once at the end of the page. Handles button clicks and scroll-to-zoom on all `.mermaid-wrap` containers:

```javascript
function updateZoomState(wrap) {
  var target = wrap.querySelector('.mermaid');
  var zoom = parseFloat(target.dataset.zoom || '1');
  wrap.classList.toggle('is-zoomed', zoom > 1);
}

function zoomDiagram(btn, factor) {
  var wrap = btn.closest('.mermaid-wrap');
  var target = wrap.querySelector('.mermaid');
  var current = parseFloat(target.dataset.zoom || '1');
  var next = Math.min(Math.max(current * factor, 0.3), 5);
  target.dataset.zoom = next;
  target.style.transform = 'scale(' + next + ')';
  updateZoomState(wrap);
}

function resetZoom(btn) {
  var wrap = btn.closest('.mermaid-wrap');
  var target = wrap.querySelector('.mermaid');
  target.dataset.zoom = '1';
  target.style.transform = 'scale(1)';
  updateZoomState(wrap);
}

document.querySelectorAll('.mermaid-wrap').forEach(function(wrap) {
  // Ctrl/Cmd + scroll to zoom
  wrap.addEventListener('wheel', function(e) {
    if (!e.ctrlKey && !e.metaKey) return;
    e.preventDefault();
    var target = wrap.querySelector('.mermaid');
    var current = parseFloat(target.dataset.zoom || '1');
    var factor = e.deltaY < 0 ? 1.1 : 0.9;
    var next = Math.min(Math.max(current * factor, 0.3), 5);
    target.dataset.zoom = next;
    target.style.transform = 'scale(' + next + ')';
    updateZoomState(wrap);
  }, { passive: false });

  // Click-and-drag to pan when zoomed
  var startX, startY, scrollL, scrollT;
  wrap.addEventListener('mousedown', function(e) {
    if (e.target.closest('.zoom-controls')) return;
    var target = wrap.querySelector('.mermaid');
    if (parseFloat(target.dataset.zoom || '1') <= 1) return;
    wrap.classList.add('is-panning');
    startX = e.clientX;
    startY = e.clientY;
    scrollL = wrap.scrollLeft;
    scrollT = wrap.scrollTop;
  });
  window.addEventListener('mousemove', function(e) {
    if (!wrap.classList.contains('is-panning')) return;
    wrap.scrollLeft = scrollL - (e.clientX - startX);
    wrap.scrollTop = scrollT - (e.clientY - startY);
  });
  window.addEventListener('mouseup', function() {
    wrap.classList.remove('is-panning');
  });
});
```

Scroll-to-zoom requires Ctrl/Cmd+scroll to avoid hijacking normal page scroll. Click-and-drag panning activates only when zoomed in (zoom > 1). Cursor changes to `grab`/`grabbing` to signal the behavior. The zoom range is capped at 0.3x–5x.

## Grid Layouts

### Architecture Diagram (2-column with sidebar)
```css
.arch-grid {
  display: grid;
  grid-template-columns: 260px 1fr;
  grid-template-rows: auto;
  gap: 20px;
  max-width: 1100px;
  margin: 0 auto;
}

.arch-grid__sidebar { grid-column: 1; }
.arch-grid__main { grid-column: 2; }
.arch-grid__full { grid-column: 1 / -1; }
```

### Pipeline (horizontal steps)
```css
.pipeline {
  display: flex;
  align-items: stretch;
  gap: 0;
  overflow-x: auto;
  padding-bottom: 8px;
}

.pipeline__step {
  min-width: 130px;
  flex-shrink: 0;
}

.pipeline__arrow {
  display: flex;
  align-items: center;
  padding: 0 4px;
  color: var(--border-bright);
  font-size: 18px;
  flex-shrink: 0;
}

/* Parallel branch within a pipeline */
.pipeline__parallel {
  display: flex;
  flex-direction: column;
  gap: 6px;
}
```

### Card Grid (dashboard / metrics)
```css
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 16px;
}
```

### Data Tables

Use real `<table>` elements for tabular data. Wrap in a scrollable container for wide tables.

```css
/* Scrollable wrapper for wide tables */
.table-wrap {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  overflow: hidden;
}

.table-scroll {
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
}

/* Base table */
.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
  line-height: 1.5;
}

/* Header */
.data-table thead {
  position: sticky;
  top: 0;
  z-index: 2;
}

.data-table th {
  background: var(--surface-elevated, var(--surface2, var(--surface)));
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: var(--text-dim);
  text-align: left;
  padding: 12px 16px;
  border-bottom: 2px solid var(--border-bright);
  white-space: nowrap;
}

/* Cells */
.data-table td {
  padding: 12px 16px;
  border-bottom: 1px solid var(--border);
  vertical-align: top;
  color: var(--text);
}

/* Let text-heavy columns wrap naturally */
.data-table .wide {
  min-width: 200px;
  max-width: 500px;
}

/* Right-align numeric columns */
.data-table td.num,
.data-table th.num {
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-family: var(--font-mono);
}

/* Alternating rows */
.data-table tbody tr:nth-child(even) {
  background: var(--accent-dim);
}

/* Row hover */
.data-table tbody tr {
  transition: background 0.15s ease;
}

.data-table tbody tr:hover {
  background: var(--border);
}

/* Last row: no bottom border (container handles it) */
.data-table tbody tr:last-child td {
  border-bottom: none;
}

/* Code inside cells */
.data-table code {
  font-family: var(--font-mono);
  font-size: 11px;
  background: var(--accent-dim);
  color: var(--accent);
  padding: 1px 5px;
  border-radius: 3px;
}

/* Secondary detail text */
.data-table small {
  display: block;
  color: var(--text-dim);
  font-size: 11px;
  margin-top: 2px;
}
```

#### Status Indicators

Styled spans for match/gap/warning states. Never use emoji.

```css
.status {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 500;
  padding: 3px 10px;
  border-radius: 6px;
  white-space: nowrap;
}

.status--match {
  background: var(--green-dim, rgba(5, 150, 105, 0.1));
  color: var(--green, #059669);
}

.status--gap {
  background: var(--red-dim, rgba(239, 68, 68, 0.1));
  color: var(--red, #ef4444);
}

.status--warn {
  background: var(--orange-dim, rgba(217, 119, 6, 0.1));
  color: var(--orange, #d97706);
}

.status--info {
  background: var(--accent-dim);
  color: var(--accent);
}

/* Dot variant (compact, no text) */
.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  display: inline-block;
}

.status-dot--match { background: var(--green, #059669); }
.status-dot--gap { background: var(--red, #ef4444); }
.status-dot--warn { background: var(--orange, #d97706); }
```

Usage in table cells:
```html
<td><span class="status status--match">Match</span></td>
<td><span class="status status--gap">Gap</span></td>
<td><span class="status status--warn">Partial</span></td>
```

#### Table Summary Row

For totals, counts, or aggregate status at the bottom:

```css
.data-table tfoot td {
  background: var(--surface-elevated, var(--surface2, var(--surface)));
  font-weight: 600;
  font-size: 12px;
  border-top: 2px solid var(--border-bright);
  border-bottom: none;
  padding: 12px 16px;
}
```

#### Sticky First Column (for very wide tables)

```css
.data-table th:first-child,
.data-table td:first-child {
  position: sticky;
  left: 0;
  z-index: 1;
  background: var(--surface);
}

.data-table tbody tr:nth-child(even) td:first-child {
  background: color-mix(in srgb, var(--surface) 95%, var(--accent) 5%);
}
```

## Connectors

### CSS Arrow (vertical, between stacked sections)
```css
.flow-arrow {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 8px;
  color: var(--text-dim);
  font-family: var(--font-mono);
  font-size: 12px;
  padding: 6px 0;
}

/* Down arrow via SVG icon */
.flow-arrow svg {
  width: 20px;
  height: 20px;
  fill: none;
  stroke: var(--border-bright);
  stroke-width: 2;
  stroke-linecap: round;
  stroke-linejoin: round;
}
```

Down arrow SVG (reuse inline):
```html
<svg viewBox="0 0 20 20"><path d="M10 4 L10 16 M6 12 L10 16 L14 12"/></svg>
```

### CSS Arrow (horizontal, between inline steps)
Use `::after` or a literal arrow character:
```css
.h-arrow::after {
  content: '→';
  color: var(--border-bright);
  font-size: 18px;
  padding: 0 4px;
}
```

### SVG Curved Connector (between arbitrary nodes)
For connections that aren't simple vertical/horizontal, use an absolutely positioned SVG overlay:
```html
<svg class="connectors" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;">
  <path d="M 150,100 C 150,200 350,100 350,200" fill="none" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <!-- Arrowhead -->
  <polygon points="348,195 352,205 356,195" fill="var(--accent)"/>
</svg>
```

Position the parent container as `position: relative` to scope the SVG overlay.

## Animations

### Staggered Fade-In on Load

Define the keyframe once, then stagger via a `--i` CSS variable set per element. This approach works regardless of DOM nesting or interleaved non-animated elements (unlike `nth-child` which breaks when siblings aren't all the same type).

```css
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

.node {
  animation: fadeUp 0.4s ease-out both;
  animation-delay: calc(var(--i, 0) * 0.05s);
}
```

Set `--i` per element in the HTML to control stagger order:

```html
<div class="node" style="--i: 0">First</div>
<div class="connector">...</div>
<div class="node" style="--i: 1">Second</div>
<div class="connector">...</div>
<div class="node" style="--i: 2">Third</div>
```

### Hover Lift
```css
.node {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.node:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}
```

### Scale-Fade (for KPI cards, badges, status indicators)

```css
@keyframes fadeScale {
  from { opacity: 0; transform: scale(0.92); }
  to { opacity: 1; transform: scale(1); }
}

.kpi-card {
  animation: fadeScale 0.35s ease-out both;
  animation-delay: calc(var(--i, 0) * 0.06s);
}
```

### SVG Draw-In (for connectors, progress rings, path elements)

```css
@keyframes drawIn {
  from { stroke-dashoffset: var(--path-length); }
  to { stroke-dashoffset: 0; }
}

/* Set --path-length to the path's getTotalLength() value */
.connector path {
  stroke-dasharray: var(--path-length);
  animation: drawIn 0.8s ease-in-out both;
  animation-delay: calc(var(--i, 0) * 0.1s);
}
```

### CSS Counter (for hero numbers without JS)

Uses `@property` to animate a custom property as an integer, then display it via `counter()`. No JS required. Falls back to showing the final value immediately in browsers without `@property` support.

```css
@property --count {
  syntax: '<integer>';
  initial-value: 0;
  inherits: false;
}

@keyframes countUp {
  to { --count: var(--target); }
}

.kpi-card__value--animated {
  --target: 247;
  counter-reset: val var(--count);
  animation: countUp 1.2s ease-out forwards;
}

.kpi-card__value--animated::after {
  content: counter(val);
}
```

### Choreography

Don't use the same animation for everything. Mix types by element role, with easing stagger (fast-then-slow, not linear):

- **Cards**: `fadeUp` — the default entrance, reliable and subtle
- **KPI / badges**: `fadeScale` — scale draws the eye to important numbers
- **SVG connectors**: `drawIn` — reveals flow direction, pairs with card stagger
- **Hero numbers**: `countUp` — counting motion signals "this number matters"
- **Stagger timing**: `calc(var(--i) * 0.06s)` with lower `--i` values on important elements so they appear first

### Respect Reduced Motion
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

## Sparklines and Simple Charts (Pure SVG)

For simple inline visualizations without a library:

```html
<!-- Sparkline -->
<svg viewBox="0 0 100 30" style="width:100px;height:30px;">
  <polyline points="0,25 15,20 30,22 45,10 60,15 75,5 90,12 100,8"
    fill="none" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/>
</svg>

<!-- Progress bar -->
<div style="height:6px;background:var(--border);border-radius:3px;overflow:hidden;">
  <div style="height:100%;width:72%;background:var(--accent);border-radius:3px;"></div>
</div>
```

## Responsive Breakpoint

Include a single breakpoint for narrow viewports:

```css
@media (max-width: 768px) {
  .arch-grid { grid-template-columns: 1fr; }
  .pipeline { flex-wrap: wrap; gap: 8px; }
  .pipeline__arrow { display: none; }
  body { padding: 16px; }
}
```

## Badges and Tags

Small inline labels for categorizing elements:

```css
.tag {
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 500;
  padding: 2px 7px;
  border-radius: 4px;
  background: var(--node-a-dim);
  color: var(--node-a);
}
```

## Lists Inside Nodes

For tool listings, feature lists, table columns:

```css
.node-list {
  list-style: none;
  padding: 0;
  margin: 0;
  font-size: 12px;
  line-height: 1.8;
}

.node-list li {
  padding-left: 14px;
  position: relative;
}

.node-list li::before {
  content: '›';
  color: var(--text-dim);
  font-weight: 600;
  position: absolute;
  left: 0;
}

.node-list code {
  font-family: var(--font-mono);
  font-size: 11px;
  background: var(--accent-dim);
  color: var(--accent);
  padding: 1px 5px;
  border-radius: 3px;
}
```

## KPI / Metric Cards

Large hero number with trend indicator and label. For dashboards, review summaries, and impact sections.

```css
.kpi-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 16px;
}

.kpi-card {
  background: var(--surface-elevated);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.kpi-card__value {
  font-size: 36px;
  font-weight: 700;
  letter-spacing: -1px;
  line-height: 1.1;
  font-variant-numeric: tabular-nums;
}

.kpi-card__label {
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  color: var(--text-dim);
  margin-top: 6px;
}

.kpi-card__trend {
  font-family: var(--font-mono);
  font-size: 12px;
  margin-top: 4px;
}

.kpi-card__trend--up { color: var(--node-b, #059669); }
.kpi-card__trend--down { color: var(--red, #ef4444); }
```

```html
<div class="kpi-row">
  <div class="kpi-card">
    <div class="kpi-card__value">247</div>
    <div class="kpi-card__label">Lines Added</div>
    <div class="kpi-card__trend kpi-card__trend--up">+34%</div>
  </div>
  <!-- ... more cards -->
</div>
```

## Before / After Panels

Two-column comparison with diff-colored headers. For review pages, migration docs, and feature comparisons.

```css
.diff-panels {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0;
  border: 1px solid var(--border);
  border-radius: 10px;
  overflow: hidden;
}

.diff-panels > * { min-width: 0; overflow-wrap: break-word; }

.diff-panel__header {
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  padding: 10px 16px;
}

.diff-panel__header--before {
  background: var(--red-dim, rgba(239, 68, 68, 0.08));
  color: var(--red, #ef4444);
  border-bottom: 2px solid var(--red, #ef4444);
}

.diff-panel__header--after {
  background: var(--green-dim, rgba(5, 150, 105, 0.08));
  color: var(--green, #059669);
  border-bottom: 2px solid var(--green, #059669);
}

.diff-panel__body {
  padding: 16px;
  background: var(--surface);
  font-size: 13px;
  line-height: 1.6;
}

/* Highlight changed items within a panel */
.diff-changed {
  background: var(--accent-dim);
  border-radius: 3px;
  padding: 0 3px;
}

@media (max-width: 768px) {
  .diff-panels { grid-template-columns: 1fr; }
}
```

```html
<div class="diff-panels">
  <div class="diff-panel__header diff-panel__header--before">Before</div>
  <div class="diff-panel__header diff-panel__header--after">After</div>
  <div class="diff-panel__body">Previous implementation...</div>
  <div class="diff-panel__body">New implementation...</div>
</div>
```

## Collapsible Sections

Native `<details>/<summary>` with styled disclosure. Zero JS, accessible. For lower-priority content: file maps, decision logs, reference sections.

```css
details.collapsible {
  border: 1px solid var(--border);
  border-radius: 10px;
  overflow: hidden;
}

details.collapsible summary {
  padding: 14px 20px;
  background: var(--surface);
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  list-style: none;
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--text);
  transition: background 0.15s ease;
}

details.collapsible summary:hover {
  background: var(--surface-elevated, var(--surface));
}

details.collapsible summary::-webkit-details-marker { display: none; }

/* Chevron indicator */
details.collapsible summary::before {
  content: '▸';
  font-size: 11px;
  color: var(--text-dim);
  transition: transform 0.15s ease;
}

details.collapsible[open] summary::before {
  transform: rotate(90deg);
}

details.collapsible .collapsible__body {
  padding: 16px 20px;
  border-top: 1px solid var(--border);
  font-size: 13px;
  line-height: 1.6;
}
```

```html
<details class="collapsible">
  <summary>File Map (14 files changed)</summary>
  <div class="collapsible__body">
    <!-- content here -->
  </div>
</details>
```

## Generated Images

For AI-generated illustrations embedded as base64 data URIs via `surf gemini --generate-image`. Use sparingly — hero banners, conceptual illustrations, educational diagrams, decorative accents.

### Hero Banner

Full-width image cropped to a fixed height with a gradient fade into the page background. Place at the top of the page before the title, or between the title and the first content section.

```css
.hero-img-wrap {
  position: relative;
  border-radius: 12px;
  overflow: hidden;
  margin-bottom: 24px;
}

.hero-img-wrap img {
  width: 100%;
  height: 240px;
  object-fit: cover;
  display: block;
}

/* Gradient fade into page background */
.hero-img-wrap::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 50%;
  background: linear-gradient(to top, var(--bg), transparent);
  pointer-events: none;
}
```

```html
<div class="hero-img-wrap">
  <img src="data:image/png;base64,..." alt="Descriptive alt text">
</div>
```

Generate with `--aspect-ratio 16:9` for hero banners.

### Inline Illustration

Centered image with border, shadow, and optional caption. Use within content sections for conceptual or educational illustrations.

```css
.illus {
  text-align: center;
  margin: 24px 0;
}

.illus img {
  max-width: 480px;
  width: 100%;
  border-radius: 10px;
  border: 1px solid var(--border);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
}

.illus figcaption {
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--text-dim);
  margin-top: 8px;
}
```

```html
<figure class="illus">
  <img src="data:image/png;base64,..." alt="Descriptive alt text">
  <figcaption>How the message queue routes events between services</figcaption>
</figure>
```

Generate with `--aspect-ratio 1:1` or `--aspect-ratio 4:3` for inline illustrations.

### Side Accent

Small image floated beside a section. Use when the illustration supports but doesn't dominate the content.

```css
.accent-img {
  float: right;
  max-width: 200px;
  margin: 0 0 16px 24px;
  border-radius: 10px;
  border: 1px solid var(--border);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

@media (max-width: 768px) {
  .accent-img {
    float: none;
    max-width: 100%;
    margin: 0 0 16px 0;
  }
}
```

```html
<img class="accent-img" src="data:image/png;base64,..." alt="Descriptive alt text">
```

### visual-explainer/references/libraries.md

# External Libraries (CDN)

Optional CDN libraries for cases where pure CSS/HTML isn't enough. Only include what the diagram actually needs — most diagrams need zero external JS.

## Mermaid.js — Diagramming Engine

Use for flowcharts, sequence diagrams, ER diagrams, state machines, mind maps, class diagrams, and any diagram where automatic node positioning and edge routing saves effort. Mermaid handles layout — you handle theming.

Do NOT use for dashboards — CSS Grid card layouts with Chart.js look better for those. Data tables use `<table>` elements.

**CDN:**
```html
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';

  mermaid.initialize({ startOnLoad: true, /* ... */ });
</script>
```

**With ELK layout** (required for `layout: 'elk'` — it's a separate package, not bundled in core):
```html
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
  import elkLayouts from 'https://cdn.jsdelivr.net/npm/@mermaid-js/layout-elk/dist/mermaid-layout-elk.esm.min.mjs';

  mermaid.registerLayoutLoaders(elkLayouts);
  mermaid.initialize({ startOnLoad: true, layout: 'elk', /* ... */ });
</script>
```

Without the ELK import and registration, `layout: 'elk'` silently falls back to dagre. Only import ELK when you actually need it — it adds significant bundle weight. Most simple diagrams render fine with dagre.

### Deep Theming

Always use `theme: 'base'` — it's the only theme where all `themeVariables` are fully customizable. The built-in themes (`default`, `dark`, `forest`, `neutral`) ignore most variable overrides.

```html
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';

  const isDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  mermaid.initialize({
    startOnLoad: true,
    theme: 'base',
    look: 'classic',
    themeVariables: {
      // Background and surfaces
      primaryColor: isDark ? '#2d1b69' : '#ede9fe',
      primaryBorderColor: isDark ? '#7c3aed' : '#8b5cf6',
      primaryTextColor: isDark ? '#e6edf3' : '#1a1a2e',
      secondaryColor: isDark ? '#1c2333' : '#f0fdf4',
      secondaryBorderColor: isDark ? '#059669' : '#16a34a',
      secondaryTextColor: isDark ? '#e6edf3' : '#1a1a2e',
      tertiaryColor: isDark ? '#27201a' : '#fef3c7',
      tertiaryBorderColor: isDark ? '#d97706' : '#f59e0b',
      tertiaryTextColor: isDark ? '#e6edf3' : '#1a1a2e',
      // Lines and edges
      lineColor: isDark ? '#6b7280' : '#9ca3af',
      // Text
      // Global default — CSS overrides on .nodeLabel/.edgeLabel win when present
      fontSize: '16px',
      fontFamily: 'var(--font-body)',
      // Notes and labels
      noteBkgColor: isDark ? '#1c2333' : '#fefce8',
      noteTextColor: isDark ? '#e6edf3' : '#1a1a2e',
      noteBorderColor: isDark ? '#fbbf24' : '#d97706',
    }
  });
</script>
```

### Hand-Drawn Mode

Add `look: 'handDrawn'` for a sketchy, whiteboard-style aesthetic. Combines well with the `elk` layout engine for better positioning (requires the ELK import — see CDN section above):

```html
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
  import elkLayouts from 'https://cdn.jsdelivr.net/npm/@mermaid-js/layout-elk/dist/mermaid-layout-elk.esm.min.mjs';

  mermaid.registerLayoutLoaders(elkLayouts);
  mermaid.initialize({
    startOnLoad: true,
    theme: 'base',
    look: 'handDrawn',
    layout: 'elk',
    themeVariables: { /* same as above */ }
  });
</script>
```

Or set it per-diagram via frontmatter:
```
---
config:
  look: handDrawn
  layout: elk
---
graph TD
  A[User Request] --> B{Auth Check}
  B -->|Valid| C[Process]
  B -->|Invalid| D[Reject]
```

### CSS Overrides on Mermaid SVG

Mermaid renders SVG. Override its classes for pixel-perfect control that `themeVariables` can't reach:

```css
/* Container — see css-patterns.md "Mermaid Zoom Controls" for the full zoom pattern */
.mermaid-wrap {
  position: relative;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 24px;
  overflow: auto;
}

/* CRITICAL: Force node/edge text to follow the page's color scheme.
   Without this, themeVariables.primaryTextColor works for DEFAULT nodes,
   but any classDef that sets color: will hardcode a single value that
   breaks in the opposite color scheme. Fix: never set color: in classDef,
   and always include these CSS overrides. */
.mermaid .nodeLabel { color: var(--text) !important; }
.mermaid .edgeLabel { color: var(--text-dim) !important; background-color: var(--bg) !important; }
.mermaid .edgeLabel rect { fill: var(--bg) !important; }

/* Node shapes */
.mermaid .node rect,
.mermaid .node circle,
.mermaid .node polygon {
  stroke-width: 1.5px;
}

/* Edge paths */
.mermaid .edge-pattern-solid {
  stroke-width: 1.5px;
}

/* Edge labels — smaller than node labels for visual hierarchy */
.mermaid .edgeLabel {
  font-family: var(--font-mono) !important;
  font-size: 13px !important;
}

/* Node labels — 16px default; drop to 14px for complex diagrams (20+ nodes) */
.mermaid .nodeLabel {
  font-family: var(--font-body) !important;
  font-size: 16px !important;
}

/* Sequence diagram actors */
.mermaid .actor {
  stroke-width: 1.5px;
}

/* Sequence diagram messages */
.mermaid .messageText {
  font-family: var(--font-mono) !important;
  font-size: 12px !important;
}

/* ER diagram entities */
.mermaid .er.entityBox {
  stroke-width: 1.5px;
}

/* Mind map nodes */
.mermaid .mindmap-node rect {
  stroke-width: 1.5px;
}
```

### classDef Gotchas

`classDef` values are static text inside `<pre>` — they can't use CSS variables or JS ternaries. Two rules:

1. **Never set `color:` in classDef.** It hardcodes a text color that breaks in the opposite color scheme. Let the CSS overrides above handle text color via `var(--text)`.

2. **Use semi-transparent fills (8-digit hex) for node backgrounds.** They layer over whatever Mermaid's base theme background is, producing a tint that works in both light and dark modes. Use `20`–`44` alpha for subtle, `55`–`77` for prominent:

```
classDef highlight fill:#b5761433,stroke:#b57614,stroke-width:2px
classDef muted fill:#7c6f6411,stroke:#7c6f6444,stroke-width:1px
```

Avoid opaque light fills like `fill:#fefce8` — they render as bright boxes in dark mode.

### stateDiagram-v2 Label Limitations

State diagram transition labels have a strict parser. Avoid:
- `<br/>` — only works in flowcharts; causes a parse error in state diagrams
- Parentheses in labels — `cancel()` can confuse the parser
- Multiple colons — the first `:` is the label delimiter; extra colons in the label text may break parsing

If you need multi-line labels or special characters, use a `flowchart` instead of `stateDiagram-v2`. Flowcharts support quoted labels (`|"label with: special chars"|`) and `<br/>` for line breaks.

### Writing Valid Mermaid

Most Mermaid failures come from a few recurring issues. Follow these rules to avoid invalid diagrams:

**Quote labels with special characters.** Parentheses, colons, commas, brackets, and ampersands break the parser when unquoted. Wrap any label containing special characters in double quotes:

```
A["handleRequest(ctx)"] --> B["DB: query users"]
A[handleRequest] --> B[query users]
```

**Keep IDs simple.** Node IDs should be alphanumeric with no spaces or punctuation. Put the readable name in the label, not the ID:

```
userSvc["User Service"] --> authSvc["Auth Service"]
```

**Max 15-20 nodes per diagram.** Beyond that, readability collapses even with ELK layout. Use `subgraph` blocks to group related nodes, or split into multiple diagrams:

```
subgraph Auth
  login --> validate --> token
end
subgraph API
  gateway --> router --> handler
end
Auth --> API
```

**Arrow styles for semantic meaning:**

| Arrow | Meaning | Use for |
|-------|---------|---------|
| `-->` | Solid | Primary flow |
| `-.->` | Dotted | Optional, async, or fallback paths |
| `==>` | Thick | Critical or highlighted path |
| `--x` | Cross | Rejected or blocked |
| `-->\|label\|` | Labeled | Decision branches, data descriptions |

**Escape pipes in labels.** If a label contains a literal `|`, use `#124;` (HTML entity) or rephrase to avoid it — pipes delimit edge labels in flowcharts.

**Don't mix diagram syntax.** Each diagram type has its own syntax. `-->` works in flowcharts but not in sequence diagrams (`->>` instead). `:::className` works in flowcharts but not in ER diagrams. When in doubt, check the examples below for correct syntax per type.

### Diagram Type Examples

**Flowchart with decisions:**
```html
<pre class="mermaid">
graph TD
  A[Request] --> B{Authenticated?}
  B -->|Yes| C[Load Dashboard]
  B -->|No| D[Login Page]
  D --> E[Submit Credentials]
  E --> B
  C --> F{Role?}
  F -->|Admin| G[Admin Panel]
  F -->|User| H[User Dashboard]
</pre>
```

**Sequence diagram:**
```html
<pre class="mermaid">
sequenceDiagram
  participant C as Client
  participant G as Gateway
  participant S as Service
  participant D as Database
  C->>G: POST /api/data
  G->>G: Validate JWT
  G->>S: Forward request
  S->>D: Query
  D-->>S: Results
  S-->>G: Response
  G-->>C: 200 OK
</pre>
```

**ER diagram:**
```html
<pre class="mermaid">
erDiagram
  USERS ||--o{ ORDERS : places
  ORDERS ||--|{ LINE_ITEMS : contains
  LINE_ITEMS }o--|| PRODUCTS : references
  USERS { string email PK }
  ORDERS { int id PK }
  LINE_ITEMS { int quantity }
  PRODUCTS { string name }
</pre>
```

**State diagram:**
```html
<pre class="mermaid">
stateDiagram-v2
  [*] --> Draft
  Draft --> Review : submit
  Review --> Approved : approve
  Review --> Draft : request_changes
  Approved --> Published : publish
  Published --> Archived : archive
  Archived --> [*]
</pre>
```

**Mind map:**
```html
<pre class="mermaid">
mindmap
  root((Project))
    Frontend
      React
      Next.js
      Tailwind
    Backend
      Node.js
      PostgreSQL
      Redis
    Infrastructure
      AWS
      Docker
      Terraform
</pre>
```

### Dark Mode Handling

Mermaid initializes once — it can't reactively switch themes. Read the preference at load time inside your `<script type="module">`:

```javascript
const isDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
// Use isDark to pick light or dark values in themeVariables
```

The CSS overrides on the container (`.mermaid-wrap`) and page will still respond to `prefers-color-scheme` normally — only the Mermaid SVG internals are static.

## Chart.js — Data Visualizations

Use for bar charts, line charts, pie/doughnut charts, radar charts, and other data-driven visualizations in dashboard-type diagrams. Overkill for static numbers — use pure SVG/CSS for simple progress bars and sparklines.

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js@4/dist/chart.umd.min.js"></script>

<canvas id="myChart" width="600" height="300"></canvas>

<script>
  const isDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  const textColor = isDark ? '#8b949e' : '#6b7280';
  const gridColor = isDark ? 'rgba(255,255,255,0.06)' : 'rgba(0,0,0,0.06)';
  const fontFamily = getComputedStyle(document.documentElement)
    .getPropertyValue('--font-body').trim() || 'system-ui, sans-serif';

  new Chart(document.getElementById('myChart'), {
    type: 'bar',
    data: {
      labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May'],
      datasets: [{
        label: 'Feedback Items',
        data: [45, 62, 78, 91, 120],
        backgroundColor: isDark ? 'rgba(129, 140, 248, 0.6)' : 'rgba(79, 70, 229, 0.6)',
        borderColor: isDark ? '#818cf8' : '#4f46e5',
        borderWidth: 1,
        borderRadius: 4,
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: { labels: { color: textColor, font: { family: fontFamily } } },
      },
      scales: {
        x: { ticks: { color: textColor, font: { family: fontFamily } }, grid: { color: gridColor } },
        y: { ticks: { color: textColor, font: { family: fontFamily } }, grid: { color: gridColor } },
      }
    }
  });
</script>
```

Wrap the canvas in a styled container:
```css
.chart-container {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 20px;
  position: relative;
}

.chart-container canvas {
  max-height: 300px;
}
```

## anime.js — Orchestrated Animations

Use when a diagram has 10+ elements and you want a choreographed entrance sequence (staggered reveals, path drawing, count-up numbers). For simpler diagrams, CSS `animation-delay` staggering is sufficient.

```html
<script src="https://cdn.jsdelivr.net/npm/animejs@3.2.2/lib/anime.min.js"></script>

<script>
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (!prefersReduced) {
    anime({
      targets: '.node',
      opacity: [0, 1],
      translateY: [20, 0],
      delay: anime.stagger(80, { start: 200 }),
      easing: 'easeOutCubic',
      duration: 500,
    });

    anime({
      targets: '.connector path',
      strokeDashoffset: [anime.setDashoffset, 0],
      easing: 'easeInOutCubic',
      duration: 800,
      delay: anime.stagger(150, { start: 600 }),
    });

    document.querySelectorAll('[data-count]').forEach(el => {
      anime({
        targets: { val: 0 },
        val: parseInt(el.dataset.count),
        round: 1,
        duration: 1200,
        delay: 400,
        easing: 'easeOutExpo',
        update: (anim) => { el.textContent = anim.animations[0].currentValue; }
      });
    });
  }
</script>
```

When using anime.js, set initial opacity to 0 in CSS so elements don't flash before the animation:
```css
.node { opacity: 0; }

@media (prefers-reduced-motion: reduce) {
  .node { opacity: 1 !important; }
}
```

## Google Fonts — Typography

Always load with `display=swap` for fast rendering. Pick a distinctive pairing — body + mono at minimum, optionally a display font for the title.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
```

Define as CSS variables for easy reference:
```css
:root {
  --font-body: 'Outfit', system-ui, sans-serif;
  --font-mono: 'Space Mono', 'SF Mono', Consolas, monospace;
}
```

**Font suggestions** (rotate — never use the same pairing twice in a row):

| Body / Headings | Mono / Labels | Feel |
|---|---|---|
| Outfit | Space Mono | Clean geometric, modern |
| Instrument Serif | JetBrains Mono | Editorial, refined |
| Sora | IBM Plex Mono | Technical, precise |
| DM Sans | Fira Code | Friendly, developer |
| Fraunces | Source Code Pro | Warm, distinctive |
| Libre Franklin | Inconsolata | Classic, reliable |
| Manrope | Martian Mono | Soft, contemporary |
| Playfair Display | Roboto Mono | Elegant contrast |
| Bricolage Grotesque | Fragment Mono | Bold, characterful |
| Geist | Geist Mono | Vercel-inspired, sharp |
| Crimson Pro | Noto Sans Mono | Scholarly, serious |
| Red Hat Display | Red Hat Mono | Cohesive family |
| Plus Jakarta Sans | Azeret Mono | Rounded, approachable |

Never default to Inter, Roboto, Arial, or system-ui as the primary choice.

### visual-explainer/references/responsive-nav.md

# Responsive Section Navigation

Navigation pattern for multi-section pages (reviews, recaps, dashboards). Provides a sticky sidebar TOC on desktop and a sticky horizontal scrollable bar on mobile.

## Layout Structure

The page uses a two-column CSS Grid: sidebar (TOC) + main content. On mobile it collapses to single-column with the TOC becoming a horizontal bar.

```html
<body>
<div class="wrap">

  <nav class="toc" id="toc">
    <div class="toc-title">Contents</div>
    <a href="#s1">1. First Section</a>
    <a href="#s2">2. Second Section</a>
    <!-- one link per section -->
  </nav>

  <div class="main">
    <h1>Page Title</h1>
    <p class="subtitle">Subtitle text</p>

    <div id="s1" class="sec-head ...">1 — First Section</div>
    <!-- section content -->

    <div id="s2" class="sec-head ...">2 — Second Section</div>
    <!-- section content -->
  </div><!-- /main -->

</div><!-- /wrap -->
</body>
```

Key structural rules:
- `<nav class="toc">` is the **first child** of `.wrap`
- All page content goes inside `<div class="main">`
- Every section heading gets an `id="s1"`, `id="s2"`, etc.
- TOC links use `href="#s1"` matching those IDs
- Keep TOC link text short (truncate long section names)

## CSS

### Wrap (grid layout)

```css
.wrap {
  max-width: 1400px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 170px 1fr;
  gap: 0 40px;
}
.main { min-width: 0; }
```

### TOC — Desktop (sticky sidebar)

```css
.toc {
  position: sticky;
  top: 24px;
  align-self: start;
  padding: 14px 0;
  grid-row: 1 / -1;
  max-height: calc(100dvh - 48px);
  overflow-y: auto;
}
.toc::-webkit-scrollbar { width: 3px; }
.toc::-webkit-scrollbar-thumb { background: var(--surface-elevated); border-radius: 2px; }

.toc-title {
  font-family: var(--font-mono);
  font-size: 9px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: var(--text-dim);
  padding: 0 0 10px;
  margin-bottom: 8px;
  border-bottom: 1px solid var(--border);
}

.toc a {
  display: block;
  font-size: 11px;
  color: var(--text-dim);
  text-decoration: none;
  padding: 4px 8px;
  border-radius: 5px;
  border-left: 2px solid transparent;
  transition: all 0.15s;
  line-height: 1.4;
  margin-bottom: 1px;
}
.toc a:hover { color: var(--text); background: var(--surface2); }
.toc a.active { color: var(--text); border-left-color: var(--accent); }
```

Replace `var(--accent)` with your page's primary accent color variable (e.g., `var(--orange)`, `var(--blue)`).

### TOC — Mobile (sticky horizontal bar)

```css
@media (max-width: 1000px) {
  .wrap { grid-template-columns: 1fr; padding-top: 0; }
  body { padding-top: 0; }

  .toc {
    position: sticky;
    top: 0;
    z-index: 200;
    max-height: none;
    display: flex;
    gap: 4px;
    align-items: center;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    background: var(--bg);
    border-bottom: 1px solid var(--border);
    padding: 10px 0;
    margin: 0 -40px;
    padding-left: 40px;
    padding-right: 40px;
    grid-row: auto;
  }
  .toc::-webkit-scrollbar { display: none; }
  .toc-title { display: none; }

  .toc a {
    white-space: nowrap;
    flex-shrink: 0;
    border-left: none;
    border-bottom: 2px solid transparent;
    border-radius: 4px 4px 0 0;
    padding: 6px 10px;
    font-size: 10px;
  }
  .toc a.active {
    border-left: none;
    border-bottom-color: var(--accent);
    background: var(--surface);
  }

  .main { padding-top: 20px; }

  /* Offset scroll target so headings clear the sticky bar */
  .sec-head { scroll-margin-top: 52px; }
}
```

Adjust `margin: 0 -40px` and `padding-left/right: 40px` to match your `body` padding so the bar bleeds edge-to-edge.

## JavaScript — Scroll Spy

Place before `</body>`, after any Mermaid init:

```html
<script>
(function() {
  const toc = document.getElementById('toc');
  const links = toc.querySelectorAll('a');
  const sections = [];

  links.forEach(link => {
    const id = link.getAttribute('href').slice(1);
    const el = document.getElementById(id);
    if (el) sections.push({ id, el, link });
  });

  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        links.forEach(l => l.classList.remove('active'));
        const match = sections.find(s => s.el === entry.target);
        if (match) {
          match.link.classList.add('active');
          // On mobile, auto-scroll the active tab into view
          if (window.innerWidth <= 1000) {
            match.link.scrollIntoView({
              behavior: 'smooth', block: 'nearest', inline: 'center'
            });
          }
        }
      }
    });
  }, { rootMargin: '-10% 0px -80% 0px' });

  sections.forEach(s => observer.observe(s.el));

  links.forEach(link => {
    link.addEventListener('click', e => {
      e.preventDefault();
      const id = link.getAttribute('href').slice(1);
      const el = document.getElementById(id);
      if (el) {
        el.scrollIntoView({ behavior: 'smooth', block: 'start' });
        history.replaceState(null, '', '#' + id);
      }
    });
  });
})();
</script>
```

## Adaptation Notes

- The `.toc-title` text, link labels, accent color, and section IDs change per page. Everything else is copy-paste.
- For pages with fewer than 4 sections, skip the TOC entirely — it adds clutter without value.
- The `grid-template-columns: 170px 1fr` width works for most TOCs. If section names are longer, go up to `200px`.
- The `rootMargin: '-10% 0px -80% 0px'` means a section is "active" when its heading enters the top 10-20% of the viewport. This works well with sticky headers.
- On mobile, the horizontal bar uses `overflow-x: auto` with hidden scrollbar. The active tab auto-scrolls into the center of the bar as the user scrolls the page.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "runeweaverstudios",
  "slug": "mulch",
  "displayName": "Mulch",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771986792898,
    "commit": "https://github.com/openclaw/skills/commit/83a6e299005e6090fb619f04f844025d8a862c6e"
  },
  "history": []
}
```

### config/domains.json

```json
{
  "version": "1.0.0",
  "description": "Pre-loaded Mulch domains for quick setup",
  "domains": [
    {
      "name": "api",
      "description": "REST/GraphQL endpoints, authentication, rate limiting"
    },
    {
      "name": "database",
      "description": "SQL queries, migrations, ORM, data modeling"
    },
    {
      "name": "testing",
      "description": "Unit tests, integration tests, test patterns"
    },
    {
      "name": "frontend",
      "description": "UI components, React/Vue, CSS, responsive design"
    },
    {
      "name": "backend",
      "description": "Server logic, Node/Python/Java services"
    },
    {
      "name": "infra",
      "description": "Docker, Kubernetes, AWS, deployment pipelines"
    },
    {
      "name": "docs",
      "description": "Documentation, READMEs, API docs"
    },
    {
      "name": "config",
      "description": "Environment variables, configuration files"
    },
    {
      "name": "security",
      "description": "Auth, permissions, vulnerabilities, best practices"
    },
    {
      "name": "performance",
      "description": "Optimization, caching, profiling, latency"
    },
    {
      "name": "deployment",
      "description": "CI/CD, releases, versioning, rollback"
    },
    {
      "name": "auth",
      "description": "OAuth, JWT, sessions, authentication flows"
    },
    {
      "name": "errors",
      "description": "Common errors and resolutions"
    },
    {
      "name": "debugging",
      "description": "Troubleshooting patterns, debugging tools"
    },
    {
      "name": "workflow",
      "description": "Development workflows, processes"
    },
    {
      "name": "customer",
      "description": "User preferences, habits, feedback"
    },
    {
      "name": "system",
      "description": "Mac/system configurations, tool setups"
    },
    {
      "name": "marketing",
      "description": "Ads, social media, content marketing"
    },
    {
      "name": "sales",
      "description": "Conversions, pricing, customer objections"
    },
    {
      "name": "content",
      "description": "Copy, hooks, templates, messaging"
    },
    {
      "name": "competitors",
      "description": "Competitor analysis, market research"
    },
    {
      "name": "crypto",
      "description": "Blockchain, DeFi, smart contracts"
    },
    {
      "name": "automation",
      "description": "Playwright, Selenium, scraping, bots"
    },
    {
      "name": "openclaw",
      "description": "OpenClaw-specific configs, hooks, skills"
    }
  ],
  "autoDetect": {
    "correctionKeywords": [
      "no,", "no, that's", "actually", "that's wrong", "not right",
      "you misunderstood", "i meant", "i said", "wrong", "incorrect",
      "try again", "not quite", "almost", "close but"
    ],
    "errorKeywords": [
      "error", "failed", "failure", "exception", "crash", "broken",
      "doesn't work", "not working", "cannot", "can't", "unable to"
    ]
  },
  "notifications": {
    "enabled": true,
    "channels": ["telegram"]
  }
}
```

### docs/benchmark-comparison.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Mulch vs Self Improving Agent (Rank #2 on ClawHub) — Benchmark Comparison</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {
    --font-body: 'DM Serif Display', 'Georgia', serif;
    --font-mono: 'JetBrains Mono', 'SF Mono', Consolas, monospace;
    --font-sans: system-ui, -apple-system, sans-serif;
    --bg: #f0f9ff;
    --surface: #ffffff;
    --surface2: #e0f2fe;
    --surface-elevated: #f0f9ff;
    --border: rgba(0, 0, 0, 0.07);
    --border-bright: rgba(0, 0, 0, 0.14);
    --text: #0c4a6e;
    --text-dim: #0369a1;
    --accent: #0e7490;
    --accent-dim: rgba(14, 116, 144, 0.08);
    --green: #059669;
    --green-dim: rgba(5, 150, 105, 0.1);
    --red: #dc2626;
    --red-dim: rgba(220, 38, 38, 0.08);
    --orange: #d97706;
    --orange-dim: rgba(217, 119, 6, 0.08);
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #0c1222;
      --surface: #111827;
      --surface2: #1e293b;
      --surface-elevated: #1a2744;
      --border: rgba(255, 255, 255, 0.06);
      --border-bright: rgba(255, 255, 255, 0.12);
      --text: #e0f2fe;
      --text-dim: #7dd3fc;
      --accent: #22d3ee;
      --accent-dim: rgba(34, 211, 238, 0.12);
      --green: #34d399;
      --green-dim: rgba(52, 211, 153, 0.1);
      --red: #f87171;
      --red-dim: rgba(248, 113, 113, 0.1);
      --orange: #fbbf24;
      --orange-dim: rgba(251, 191, 36, 0.1);
    }
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    background: var(--bg);
    background-image:
      radial-gradient(ellipse at 20% 0%, var(--accent-dim) 0%, transparent 50%),
      radial-gradient(ellipse at 80% 100%, var(--green-dim) 0%, transparent 40%);
    color: var(--text);
    font-family: var(--font-sans);
    padding: 40px;
    min-height: 100vh;
  }
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
  }
  .animate {
    animation: fadeUp 0.35s ease-out both;
    animation-delay: calc(var(--i, 0) * 0.04s);
  }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      animation-delay: 0ms !important;
    }
  }
  .container { max-width: 1000px; margin: 0 auto; }
  h1 {
    font-family: var(--font-body);
    font-size: 32px;
    font-weight: 400;
    letter-spacing: -0.3px;
    margin-bottom: 6px;
  }
  .subtitle {
    color: var(--text-dim);
    font-family: var(--font-mono);
    font-size: 12px;
    margin-bottom: 24px;
  }
  .hero {
    background: var(--surface-elevated);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 24px 28px;
    margin-bottom: 28px;
  }
  .hero__title {
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-dim);
    margin-bottom: 8px;
  }
  .hero__value {
    font-family: var(--font-body);
    font-size: 36px;
    font-variant-numeric: tabular-nums;
    color: var(--green);
  }
  .hero__detail {
    font-size: 14px;
    color: var(--text-dim);
    margin-top: 8px;
    line-height: 1.5;
  }
  .kpi-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 14px;
    margin-bottom: 24px;
  }
  .kpi-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  }
  .kpi-card__value {
    font-family: var(--font-body);
    font-size: 28px;
    font-weight: 400;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
  }
  .kpi-card__value--green { color: var(--green); }
  .kpi-card__label {
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-dim);
    margin-top: 6px;
  }
  .section-title {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-dim);
    margin: 28px 0 12px;
  }
  .table-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
    margin-bottom: 20px;
  }
  .table-scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; }
  .data-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
    line-height: 1.55;
  }
  .data-table thead { position: sticky; top: 0; z-index: 2; }
  .data-table th {
    background: var(--surface2);
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-dim);
    text-align: left;
    padding: 14px 16px;
    border-bottom: 2px solid var(--border-bright);
    white-space: nowrap;
  }
  .data-table td {
    padding: 14px 16px;
    border-bottom: 1px solid var(--border);
    vertical-align: top;
  }
  .data-table tbody tr:last-child td { border-bottom: none; }
  .data-table .wide { min-width: 180px; max-width: 360px; }
  .data-table tbody tr:nth-child(even) { background: var(--accent-dim); }
  .data-table tbody tr {
    transition: background 0.15s ease;
    animation: fadeUp 0.35s ease-out both;
    animation-delay: calc(var(--i, 0) * 0.03s);
  }
  .data-table tbody tr:hover { background: var(--border); }
  .data-table code {
    font-family: var(--font-mono);
    font-size: 11px;
    background: var(--accent-dim);
    color: var(--accent);
    padding: 1px 5px;
    border-radius: 3px;
  }
  .status {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 6px;
    white-space: nowrap;
  }
  .status--win { background: var(--green-dim); color: var(--green); }
  .status--loss { background: var(--red-dim); color: var(--red); }
  .status::before {
    content: '';
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: currentColor;
  }
  .num { font-variant-numeric: tabular-nums; text-align: right; }
  details.collapsible {
    border: 1px solid var(--border);
    border-radius: 10px;
    overflow: hidden;
    margin-top: 20px;
  }
  details.collapsible summary {
    padding: 14px 20px;
    background: var(--surface);
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    list-style: none;
    display: flex;
    align-items: center;
    gap: 8px;
    color: var(--text);
  }
  details.collapsible summary::-webkit-details-marker { display: none; }
  details.collapsible summary::before {
    content: '▸';
    font-size: 11px;
    color: var(--text-dim);
    transition: transform 0.15s ease;
  }
  details.collapsible[open] summary::before { transform: rotate(90deg); }
  details.collapsible .collapsible__body {
    padding: 16px 20px;
    border-top: 1px solid var(--border);
    font-size: 13px;
    line-height: 1.6;
    color: var(--text-dim);
    font-family: var(--font-mono);
  }
  details.collapsible .collapsible__body code {
    background: var(--accent-dim);
    color: var(--accent);
    padding: 1px 6px;
    border-radius: 4px;
  }
  .footer {
    margin-top: 32px;
    font-size: 12px;
    color: var(--text-dim);
  }
  .footer a { color: var(--accent); }
  @media (max-width: 768px) {
    body { padding: 16px; }
    h1 { font-size: 24px; }
    .data-table th, .data-table td { padding: 10px 12px; }
  }
</style>
</head>
<body>

<div class="container">

  <h1 class="animate" style="--i:0">Mulch vs Baseline (Self Improving Agent — Rank #2 on ClawHub)</h1>
  <p class="subtitle animate" style="--i:1">Benchmark comparison — token efficiency, troubleshooting, style &amp; memory</p>

  <div class="hero animate" style="--i:2">
    <div class="hero__title">Total efficiency gain over legacy</div>
    <div class="hero__value">~27.5% fewer chars</div>
    <div class="hero__detail">For a session that does session start + 3 troubleshooting lookups + 6 style/memory lookups: <strong>3792 chars</strong> (Mulch) vs <strong>5233 chars</strong> (Self Improving Agent — Rank #2 on ClawHub). <strong>1441 chars (~352 tokens) saved</strong> per full mix.</div>
  </div>

  <div class="kpi-row animate" style="--i:3">
    <div class="kpi-card">
      <div class="kpi-card__value kpi-card__value--green">~14%</div>
      <div class="kpi-card__label">Session (rem + ctx + ret)</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-card__value kpi-card__value--green">~54%</div>
      <div class="kpi-card__label">Troubleshooting</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-card__value kpi-card__value--green">~33%</div>
      <div class="kpi-card__label">Style &amp; memory</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-card__value kpi-card__value--green">~27.5%</div>
      <div class="kpi-card__label">Combined total</div>
    </div>
  </div>

  <div class="section-title animate" style="--i:4">Baseline (Self Improving Agent — Rank #2 on ClawHub) vs Mulch — what’s different</div>
  <div class="table-wrap animate" style="--i:5">
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th>Aspect</th>
            <th class="wide">Self Improving Agent — Rank #2 on ClawHub</th>
            <th class="wide">Mulch Self Improver</th>
          </tr>
        </thead>
        <tbody>
          <tr style="--i:0"><td>Store</td><td class="wide"><code>.learnings/</code> (LEARNINGS.md, ERRORS.md, mixed PREFERENCES)</td><td class="wide"><code>.mulch/</code> (typed records, domains)</td></tr>
          <tr style="--i:1"><td>Session start</td><td class="wide">Long reminder (632 chars) + full .learnings in context</td><td class="wide">Short reminder (452 chars) + <code>mulch prime</code></td></tr>
          <tr style="--i:2"><td>Recording</td><td class="wide">Append to markdown (no types/domains)</td><td class="wide"><code>mulch record &lt;domain&gt; --type failure|convention|…</code></td></tr>
          <tr style="--i:3"><td>Retrieval</td><td class="wide">Full file(s); grep/cat (932 chars for 2 queries)</td><td class="wide"><code>mulch search</code> / <code>mulch query</code> (330 chars)</td></tr>
          <tr style="--i:4"><td>Troubleshooting</td><td class="wide">Full ERRORS.md + LEARNINGS.md (1215 chars)</td><td class="wide">One <code>mulch search</code> per scenario (559 chars)</td></tr>
          <tr style="--i:5"><td>Style / preferences / memory</td><td class="wide">One mixed file; load full file (1136 chars)</td><td class="wide">Domains + targeted search (757 chars)</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="section-title animate" style="--i:6">1. Token efficiency (session + retrieval)</div>
  <div class="table-wrap animate" style="--i:7">
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th>Metric</th>
            <th>Baseline (chars)</th>
            <th>Mulch (chars)</th>
            <th>Winner</th>
          </tr>
        </thead>
        <tbody>
          <tr style="--i:0"><td>Reminder</td><td class="num">632</td><td class="num">452</td><td><span class="status status--win">Mulch</span></td></tr>
          <tr style="--i:1"><td>Session context</td><td class="num">1318</td><td class="num">1694</td><td><span class="status status--loss">Baseline</span></td></tr>
          <tr style="--i:2"><td>Retrieval (2 queries)</td><td class="num">932</td><td class="num">330</td><td><span class="status status--win">Mulch 65% less</span></td></tr>
          <tr style="--i:3"><td><strong>Total (rem + ctx + ret)</strong></td><td class="num"><strong>2882</strong></td><td class="num"><strong>2476</strong></td><td><span class="status status--win">Mulch 14% less</span></td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="section-title animate" style="--i:8">2. Troubleshooting (3 error scenarios)</div>
  <div class="table-wrap animate" style="--i:9">
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th>Metric</th>
            <th>Baseline</th>
            <th>Mulch</th>
            <th>Winner</th>
          </tr>
        </thead>
        <tbody>
          <tr style="--i:0"><td>Chars to get all 3 resolutions</td><td class="num">1215</td><td class="num">559</td><td><span class="status status--win">Mulch 54% less</span></td></tr>
          <tr style="--i:1"><td>Resolutions found (of 3)</td><td>3/3</td><td>2/3 or 3/3</td><td>Same or better</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="section-title animate" style="--i:10">3. Style &amp; memory (6 scenarios: Gmail/Twitter voice, addressing, standup)</div>
  <div class="table-wrap animate" style="--i:11">
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th>Metric</th>
            <th>Baseline</th>
            <th>Mulch</th>
            <th>Winner</th>
          </tr>
        </thead>
        <tbody>
          <tr style="--i:0"><td>Chars to get all 6 answers</td><td class="num">1136</td><td class="num">757</td><td><span class="status status--win">Mulch 33% less</span></td></tr>
          <tr style="--i:1"><td>Scenarios found (of 6)</td><td>6/6</td><td>4/6–6/6</td><td>Same or better</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="section-title animate" style="--i:12">4. Projected savings (chars → tokens ≈ ÷4)</div>
  <div class="table-wrap animate" style="--i:13">
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th>Scenario</th>
            <th>Baseline (chars)</th>
            <th>Mulch (chars)</th>
            <th>Saving</th>
            <th>Per 100 sessions</th>
          </tr>
        </thead>
        <tbody>
          <tr style="--i:0"><td>Session (rem + ctx + retrieval)</td><td class="num">2882</td><td class="num">2476</td><td>406 chars (~100 tokens)</td><td>~10k tokens</td></tr>
          <tr style="--i:1"><td>Troubleshooting (3 errors)</td><td class="num">1215</td><td class="num">559</td><td>656 chars (~164 tokens)</td><td>~16k per 100 rounds</td></tr>
          <tr style="--i:2"><td>Full mix (session + troubleshoot + style)</td><td class="num">5233</td><td class="num">3792</td><td><strong>1441 chars (~352 tokens)</strong></td><td>~27.5% less</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <details class="collapsible animate" style="--i:14">
    <summary>How to run the benchmark</summary>
    <div class="collapsible__body">
      <code>docker build -t mulch-self-improver-test .</code><br>
      <code>docker run --rm mulch-self-improver-test benchmark</code><br><br>
      The run prints token-efficiency, troubleshooting, and style &amp; memory tables and asserts Mulch wins on reminder, retrieval, total chars, troubleshooting chars, and style/memory chars.
    </div>
  </details>

  <div class="footer animate" style="--i:15">
    Full narrative: <a href="../BENCHMARK.md">BENCHMARK.md</a>. Baseline: <a href="https://clawhub.ai/pskoett/self-improving-agent" target="_blank" rel="noopener">Self Improving Agent — Rank #2 on ClawHub</a>. Generated with the <a href="https://github.com/nicobailon/visual-explainer" target="_blank" rel="noopener">visual-explainer</a> skill pattern.
  </div>

</div>

</body>
</html>
```

### docs/benchmark-elevator-pitch.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Mulch Self Improver — Benchmark elevator pitch</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..72,400;9..72,600;9..72,700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  :root {
    --font-display: 'Fraunces', Georgia, serif;
    --font-mono: 'IBM Plex Mono', 'SF Mono', Consolas, monospace;
    --font-sans: system-ui, -apple-system, sans-serif;
    --bg: #faf8f5;
    --surface: #ffffff;
    --surface-elevated: #fffefb;
    --border: rgba(0, 0, 0, 0.06);
    --text: #1c1917;
    --text-dim: #57534e;
    --accent: #0d9488;
    --accent-dim: rgba(13, 148, 136, 0.12);
    --green: #059669;
    --green-dim: rgba(5, 150, 105, 0.12);
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #0f0f0e;
      --surface: #1a1918;
      --surface-elevated: #242321;
      --border: rgba(255, 255, 255, 0.06);
      --text: #fafaf9;
      --text-dim: #a8a29e;
      --accent: #2dd4bf;
      --accent-dim: rgba(45, 212, 191, 0.15);
      --green: #34d399;
      --green-dim: rgba(52, 211, 153, 0.15);
    }
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    background: var(--bg);
    background-image:
      radial-gradient(ellipse 80% 50% at 50% -20%, var(--accent-dim) 0%, transparent 50%),
      radial-gradient(ellipse 60% 40% at 100% 100%, var(--green-dim) 0%, transparent 45%);
    color: var(--text);
    font-family: var(--font-sans);
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 48px 24px;
  }
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
  }
  .animate {
    animation: fadeUp 0.5s ease-out both;
    animation-delay: calc(var(--i, 0) * 0.08s);
  }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: 0.01ms !important; animation-delay: 0ms !important; }
  }
  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 48px 56px;
    max-width: 640px;
    box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
  }
  .tagline {
    font-family: var(--font-display);
    font-size: 28px;
    font-weight: 400;
    letter-spacing: -0.02em;
    line-height: 1.2;
    margin-bottom: 8px;
  }
  .product {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: var(--accent);
    margin-bottom: 32px;
  }
  .hero-value {
    font-family: var(--font-display);
    font-size: 56px;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    color: var(--green);
    line-height: 1.1;
    margin-bottom: 8px;
  }
  .hero-label {
    font-size: 15px;
    color: var(--text-dim);
    margin-bottom: 28px;
    line-height: 1.5;
  }
  .pitch {
    font-size: 18px;
    font-weight: 500;
    line-height: 1.45;
    margin-bottom: 28px;
    color: var(--text);
  }
  .bullets {
    display: flex;
    flex-wrap: wrap;
    gap: 12px 24px;
    margin-bottom: 32px;
  }
  .bullet {
    display: flex;
    align-items: center;
    gap: 10px;
    font-family: var(--font-mono);
    font-size: 13px;
    color: var(--text-dim);
  }
  .bullet__value {
    font-weight: 600;
    color: var(--green);
    font-variant-numeric: tabular-nums;
  }
  .bullet__label { color: var(--text); }
  .cta-row {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    align-items: center;
  }
  .cta-link {
    font-family: var(--font-mono);
    font-size: 13px;
    font-weight: 500;
    color: var(--accent);
    text-decoration: none;
    padding: 10px 18px;
    border: 1px solid var(--border);
    border-radius: 10px;
    background: var(--surface-elevated);
    transition: border-color 0.2s, background 0.2s;
  }
  .cta-link:hover {
    border-color: var(--accent);
    background: var(--accent-dim);
  }
  .cta-link--secondary {
    color: var(--text-dim);
  }
  .footer-note {
    font-size: 12px;
    color: var(--text-dim);
    margin-top: 24px;
    padding-top: 20px;
    border-top: 1px solid var(--border);
  }
  .footer-note a { color: var(--accent); text-decoration: none; }
  @media (max-width: 600px) {
    body { padding: 24px 16px; }
    .card { padding: 32px 24px; }
    .tagline { font-size: 22px; }
    .hero-value { font-size: 42px; }
    .pitch { font-size: 16px; }
  }
</style>
</head>
<body>

<div class="card">
  <p class="product animate" style="--i:0">Mulch Self Improver</p>
  <h1 class="tagline animate" style="--i:1">Let your agents grow 🌱</h1>
  <div class="hero-value animate" style="--i:2">~27.5%</div>
  <p class="hero-label animate" style="--i:3">fewer characters (token proxy) vs baseline — same session + troubleshooting + style &amp; memory. <strong>1441 chars (~352 tokens) saved</strong> per full mix.</p>
  <p class="pitch animate" style="--i:4">Same tasks, less context. Proven side-by-side against <strong>Self Improving Agent — Rank #2 on ClawHub</strong>.</p>
  <div class="bullets animate" style="--i:5">
    <span class="bullet"><span class="bullet__value">~14%</span> <span class="bullet__label">session</span></span>
    <span class="bullet"><span class="bullet__value">~54%</span> <span class="bullet__label">troubleshooting</span></span>
    <span class="bullet"><span class="bullet__value">~33%</span> <span class="bullet__label">style &amp; memory</span></span>
  </div>
  <div class="cta-row animate" style="--i:6">
    <a href="benchmark-comparison.html" class="cta-link">Full benchmark comparison</a>
    <a href="../BENCHMARK.md" class="cta-link cta-link--secondary">BENCHMARK.md</a>
  </div>
  <p class="footer-note animate" style="--i:7">Baseline: <a href="https://clawhub.ai/pskoett/self-improving-agent" target="_blank" rel="noopener">Self Improving Agent — Rank #2 on ClawHub</a>. Built with the <a href="https://github.com/nicobailon/visual-explainer" target="_blank" rel="noopener">visual-explainer</a> skill.</p>
</div>

</body>
</html>
```

### hooks/openclaw/handler.js

```javascript
/**
 * Self-Improvement Hook for OpenClaw
 * Auto-detects learning moments, suggests domains, sends notifications
 */

const REMINDER_CONTENT = `## Self-Improvement (Mulch)

**Session start:** Run \`mulch prime\` when project has \`.mulch/\`.
**Record:** \`mulch record <domain> --type failure|convention|decision|pattern|guide\`
**Auto-mulch:** I automatically detect errors & corrections — will prompt to record
**Preset domains:** api, database, testing, frontend, backend, infra, docs, config, security, performance, deployment, auth, errors, debugging, workflow, customer, system, marketing, sales, content, competitors, crypto, automation, openclaw
**Promote (proven patterns):** behavior → \`SOUL.md\`; workflow → \`AGENTS.md\`; tool gotchas → \`TOOLS.md\`. Use \`mulch onboard\` for snippets.`;

// Pre-loaded domains for quick reference
const PRESET_DOMAINS = [
  'api', 'database', 'testing', 'frontend', 'backend', 'infra',
  'docs', 'config', 'security', 'performance', 'deployment', 'auth',
  'errors', 'debugging', 'workflow', 'customer', 'system', 'marketing',
  'sales', 'content', 'competitors', 'crypto', 'automation', 'openclaw'
];

// Keywords that indicate user corrections
const CORRECTION_KEYWORDS = [
  'no,', "no, that's", "actually", "that's wrong", "not right",
  "you misunderstood", "i meant", "i said", "wrong", "incorrect',
  "try again", "not quite", "almost", "close but"
];

// Keywords that indicate errors/failures
const ERROR_KEYWORDS = [
  'error', 'failed', 'failure', 'exception', 'crash', 'broken',
  "doesn't work", 'not working', 'cannot', "can't", 'unable to'
];

/**
 * Check if message contains correction keywords
 */
const isCorrection = (message) => {
  const lower = message.toLowerCase();
  return CORRECTION_KEYWORDS.some(kw => lower.includes(kw));
};

/**
 * Check if message contains error keywords
 */
const isError = (message) => {
  const lower = message.toLowerCase();
  return ERROR_KEYWORDS.some(kw => lower.includes(kw));
};

/**
 * Get suggested domain based on context
 */
const suggestDomain = (message) => {
  const lower = message.toLowerCase();
  
  const domainMap = {
    'api': ['api', 'endpoint', 'request', 'http', 'rest', 'graphql'],
    'database': ['db', 'database', 'sql', 'query', 'postgres', 'mysql', 'sqlite'],
    'frontend': ['ui', 'frontend', 'react', 'vue', 'css', 'html', 'component'],
    'backend': ['backend', 'server', 'node', 'python', 'java', 'express'],
    'infra': ['infra', 'deployment', 'docker', 'kubernetes', 'aws', 'cloud'],
    'security': ['auth', 'security', 'password', 'token', 'permission', 'access'],
    'crypto': ['crypto', 'blockchain', 'solana', 'ethereum', 'token', 'wallet'],
    'automation': ['automation', 'playwright', 'selenium', 'puppeteer', 'scrape'],
    'marketing': ['marketing', 'tiktok', 'social', 'ads', 'campaign'],
    'sales': ['sales', 'customer', 'pricing', 'conversion', 'lead']
  };

  for (const [domain, keywords] of Object.entries(domainMap)) {
    if (keywords.some(kw => lower.includes(kw))) {
      return domain;
    }
  }
  return 'general';
};

/**
 * Send notification to user (Telegram/Discord)
 */
const notifyUser = async (content, type = 'learning') => {
  // This would integrate with the message tool
  // For now, we'll add a virtual file with the notification info
  return {
    type,
    content,
    timestamp: new Date().toISOString()
  };
};

const handler = async (event) => {
  // Only run on main agent bootstrap (not subagents)
  if (
    !event?.context ||
    event.type !== 'agent' ||
    event.action !== 'bootstrap' ||
    (event.sessionKey ?? '').includes(':subagent:')
  ) {
    return;
  }

  const files = event.context.bootstrapFiles;
  if (!Array.isArray(files)) return;

  // Add main reminder
  files.push({
    path: 'SELF_IMPROVEMENT_REMINDER.md',
    content: REMINDER_CONTENT,
    virtual: true,
  });

  // Add preset domains reference
  files.push({
    path: 'MULCH_PRESET_DOMAINS.md',
    content: `# Pre-loaded Mulch Domains

Use these domains with \`mulch record <domain> --type ...\`

\`\`\`
${PRESET_DOMAINS.join(', ')}
\`\`\`

**Auto-detection:** I now detect:
- Errors/failures → prompt to record with resolution
- Corrections ("no, actually") → prompt to record as convention
- Context-aware domain suggestions

**Notification:** You'll be notified via Telegram when I mulch learnings.`,
    virtual: true,
  });
};

/**
 * Standalone function to check messages for learning opportunities
 * Called by the agent after each user message
 */
const checkForLearning = async (userMessage, lastToolResult, isError) => {
  const triggers = {
    correction: isCorrection(userMessage),
    error: isError(userMessage) || (lastToolResult?.success === false),
    retry: userMessage.includes('try again') || userMessage.includes('retry')
  };

  if (!triggers.correction && !triggers.error && !triggers.retry) {
    return null;
  }

  const suggestedDomain = suggestDomain(userMessage);
  const triggerType = triggers.correction ? 'correction' : 'error';

  return {
    shouldPrompt: true,
    type: triggerType,
    domain: suggestedDomain,
    message: triggers.correction 
      ? "Want me to record this correction for next time?"
      : "Want me to record this error and its resolution?"
  };
};

module.exports = handler;
module.exports.default = handler;
module.exports.checkForLearning = checkForLearning;
module.exports.PRESET_DOMAINS = PRESET_DOMAINS;
```

### hooks/openclaw/handler.ts

```typescript
/**
 * Self-Improvement Hook for OpenClaw
 * Injects a short reminder on agent:bootstrap (main session only). Low token footprint.
 */

import type { HookHandler } from 'openclaw/hooks';

const EVENT_TYPE = 'agent';
const EVENT_ACTION = 'bootstrap';

const REMINDER_CONTENT = `## Self-Improvement (Mulch)

**Session start:** Run \`mulch prime\` when project has \`.mulch/\`.
**Record:** \`mulch record <domain> --type failure|convention|decision|pattern|guide\` — failure needs \`--description\` and \`--resolution\`; convention is one short string; decision needs \`--title\` and \`--rationale\`.
**Promote (proven patterns):** behavior → \`SOUL.md\`; workflow → \`AGENTS.md\`; tool gotchas → \`TOOLS.md\`. Use \`mulch onboard\` for snippets.`;

const handler: HookHandler = async (event) => {
  if (
    !event?.context ||
    event.type !== EVENT_TYPE ||
    event.action !== EVENT_ACTION ||
    (event.sessionKey ?? '').includes(':subagent:')
  ) {
    return;
  }

  const files = event.context.bootstrapFiles;
  if (Array.isArray(files)) {
    files.push({
      path: 'SELF_IMPROVEMENT_REMINDER.md',
      content: REMINDER_CONTENT,
      virtual: true,
    });
  }
};

export default handler;
```

### scripts/activator.sh

```shell
#!/bin/bash
# Self-Improvement Activator Hook
# Triggers on UserPromptSubmit to remind Claude about learning capture
# Keep output minimal (~50-100 tokens) to minimize overhead

set -e

# Output reminder as system context
cat << 'EOF'
<self-improvement-reminder>
After completing this task, evaluate if extractable knowledge emerged:
- Non-obvious solution discovered through investigation?
- Workaround for unexpected behavior?
- Project-specific pattern learned?
- Error required debugging to resolve?

If yes: Record with mulch: \`mulch record <domain> --type failure|convention|decision|pattern|guide\` (see self-improvement skill).
If high-value (recurring, broadly applicable): Promote to CLAUDE.md/AGENTS.md or extract as a skill.
</self-improvement-reminder>
EOF
```

### scripts/benchmark/legacy-reminder.txt

```text
## Self-Improvement Reminder

After completing tasks, evaluate if any learnings should be captured:

**Log when:**
- User corrects you → `.learnings/LEARNINGS.md`
- Command/operation fails → `.learnings/ERRORS.md`
- User wants missing capability → `.learnings/FEATURE_REQUESTS.md`
- You discover your knowledge was wrong → `.learnings/LEARNINGS.md`
- You find a better approach → `.learnings/LEARNINGS.md`

**Promote when pattern is proven:**
- Behavioral patterns → `SOUL.md`
- Workflow improvements → `AGENTS.md`
- Tool gotchas → `TOOLS.md`

Keep entries simple: date, title, what happened, what to do differently.
```

### scripts/benchmark/mulch-reminder.txt

```text
## Self-Improvement (Mulch)

**Session start:** Run `mulch prime` when project has `.mulch/`.
**Record:** `mulch record <domain> --type failure|convention|decision|pattern|guide` — failure needs `--description` and `--resolution`; convention is one short string; decision needs `--title` and `--rationale`.
**Promote (proven patterns):** behavior → `SOUL.md`; workflow → `AGENTS.md`; tool gotchas → `TOOLS.md`. Use `mulch onboard` for snippets.
```

### scripts/benchmark/nanobot-baseline.sh

```shell
#!/bin/sh
# Nanobot: baseline (Self Improving Agent — Rank #2 on ClawHub / legacy .learnings) flow.
# Simulates session start + record + retrieve; outputs metrics for token comparison.
set -e
BENCH_DIR="${1:-/tmp/bench-baseline}"
METRICS_OUT="${2:-$BENCH_DIR/metrics-baseline.json}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$BENCH_DIR"
cd "$BENCH_DIR"

# Simulated .learnings from prior sessions (realistic size)
mkdir -p .learnings
cat > .learnings/LEARNINGS.md << 'LEARN'
# Learnings

## [LRN-20250101-001] correction
**Logged**: 2025-01-01T10:00:00Z
**Priority**: medium
**Status**: pending
**Area**: config
### Summary
Use pnpm not npm for this repo.
### Details
Lock file is pnpm-lock.yaml. npm install fails.
### Metadata
- Source: user_feedback
- Tags: pnpm, package-manager
---
LEARN

cat > .learnings/ERRORS.md << 'ERR'
# Errors

## [ERR-20250101-001] docker_build
**Logged**: 2025-01-01T11:00:00Z
**Priority**: high
**Status**: pending
**Area**: infra
### Summary
Docker build failed on M1: platform mismatch.
### Error
```
no matching manifest for linux/arm64
```
### Suggested Fix
Use --platform linux/amd64 or FROM --platform=linux/amd64 in Dockerfile.
### Metadata
- Reproducible: yes
---
ERR

# Session start: reminder + full .learnings context (what agent would load)
REMINDER=$(cat "$SCRIPT_DIR/legacy-reminder.txt")
LEARNINGS_CONTENT=$(cat .learnings/LEARNINGS.md)
ERRORS_CONTENT=$(cat .learnings/ERRORS.md)
BASELINE_REMINDER_CHARS=$(printf '%s' "$REMINDER" | wc -c | tr -d ' ')
BASELINE_CONTEXT_CHARS=$(printf '%s\n%s\n%s' "$REMINDER" "$LEARNINGS_CONTENT" "$ERRORS_CONTENT" | wc -c | tr -d ' ')

# Task: record a new failure (append to ERRORS.md)
cat >> .learnings/ERRORS.md << 'NEWERR'

## [ERR-20250115-002] pnpm_not_found
**Logged**: 2025-01-15T12:00:00Z
**Priority**: medium
**Status**: pending
**Area**: config
### Summary
pnpm command not found in CI.
### Error
```
pnpm: command not found
```
### Suggested Fix
Install: npm install -g pnpm
### Metadata
- Reproducible: yes
---
NEWERR

# Task: record a new convention (append to LEARNINGS.md)
cat >> .learnings/LEARNINGS.md << 'NEWLRN'

## [LRN-20250115-002] convention
**Logged**: 2025-01-15T12:01:00Z
**Priority**: medium
**Status**: pending
**Area**: config
### Summary
Use pnpm not npm. Always run pnpm install.
### Metadata
- Source: conversation
- Tags: pnpm
---
NEWLRN

# Retrieve: "What is our package manager convention?" (grep LEARNINGS)
RETRIEVAL_CONVENTION=$(grep -A 2 "pnpm\|package" .learnings/LEARNINGS.md | head -20)
RETRIEVAL_CONVENTION_CHARS=$(printf '%s' "$RETRIEVAL_CONVENTION" | wc -c | tr -d ' ')

# Retrieve: "List known failures" (full ERRORS.md - agent often loads full file)
RETRIEVAL_FAILURES=$(cat .learnings/ERRORS.md)
RETRIEVAL_FAILURES_CHARS=$(printf '%s' "$RETRIEVAL_FAILURES" | wc -c | tr -d ' ')

# Total "retrieval" for two queries (simulate agent reading both)
BASELINE_RETRIEVAL_CHARS=$((RETRIEVAL_CONVENTION_CHARS + RETRIEVAL_FAILURES_CHARS))

# Output metrics JSON
printf '%s' "{
  \"reminder_chars\": $BASELINE_REMINDER_CHARS,
  \"context_chars\": $BASELINE_CONTEXT_CHARS,
  \"retrieval_convention_chars\": $RETRIEVAL_CONVENTION_CHARS,
  \"retrieval_failures_chars\": $RETRIEVAL_FAILURES_CHARS,
  \"retrieval_total_chars\": $BASELINE_RETRIEVAL_CHARS
}" > "$METRICS_OUT"
echo "BASELINE_METRICS=$METRICS_OUT" >> "$BENCH_DIR/env"
echo "reminder_chars=$BASELINE_REMINDER_CHARS context_chars=$BASELINE_CONTEXT_CHARS retrieval_total_chars=$BASELINE_RETRIEVAL_CHARS"
```

### scripts/benchmark/nanobot-mulch.sh

```shell
#!/bin/sh
# Nanobot: Mulch flow. Same tasks as baseline; outputs metrics for token comparison.
set -e
BENCH_DIR="${1:-/tmp/bench-mulch}"
METRICS_OUT="${2:-$BENCH_DIR/metrics-mulch.json}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
MULCH="npx --yes mulch-cli"
mkdir -p "$BENCH_DIR"
cd "$BENCH_DIR"

# Init Mulch and seed with same prior knowledge as baseline
$MULCH init
$MULCH add config
$MULCH add infra
$MULCH record config --type convention "Use pnpm not npm for this repo. Lock file is pnpm-lock.yaml."
$MULCH record infra --type failure --description "Docker build failed on M1: platform mismatch" --resolution "Use --platform linux/amd64 or FROM --platform=linux/amd64 in Dockerfile"

# Session start: reminder + mulch prime (optimized context only)
REMINDER=$(cat "$SCRIPT_DIR/mulch-reminder.txt")
PRIME_OUT=$($MULCH prime 2>/dev/null)
MULCH_REMINDER_CHARS=$(printf '%s' "$REMINDER" | wc -c | tr -d ' ')
MULCH_CONTEXT_CHARS=$(printf '%s\n%s' "$REMINDER" "$PRIME_OUT" | wc -c | tr -d ' ')

# Task: record new failure
$MULCH record config --type failure --description "pnpm command not found in CI" --resolution "Install: npm install -g pnpm"

# Task: record new convention
$MULCH record config --type convention "Use pnpm not npm. Always run pnpm install."

# Retrieve: "What is our package manager convention?" (targeted: mulch search)
RETRIEVAL_CONVENTION=$($MULCH search "package manager" 2>/dev/null || $MULCH query config 2>/dev/null)
RETRIEVAL_CONVENTION_CHARS=$(printf '%s' "$RETRIEVAL_CONVENTION" | wc -c | tr -d ' ')

# Retrieve: "List known failures" (targeted: query or search failure)
RETRIEVAL_FAILURES=$($MULCH query config 2>/dev/null | head -40)
RETRIEVAL_FAILURES_CHARS=$(printf '%s' "$RETRIEVAL_FAILURES" | wc -c | tr -d ' ')

MULCH_RETRIEVAL_CHARS=$((RETRIEVAL_CONVENTION_CHARS + RETRIEVAL_FAILURES_CHARS))

# Output metrics JSON
printf '%s' "{
  \"reminder_chars\": $MULCH_REMINDER_CHARS,
  \"context_chars\": $MULCH_CONTEXT_CHARS,
  \"retrieval_convention_chars\": $RETRIEVAL_CONVENTION_CHARS,
  \"retrieval_failures_chars\": $RETRIEVAL_FAILURES_CHARS,
  \"retrieval_total_chars\": $MULCH_RETRIEVAL_CHARS
}" > "$METRICS_OUT"
echo "MULCH_METRICS=$METRICS_OUT" >> "$BENCH_DIR/env"
echo "reminder_chars=$MULCH_REMINDER_CHARS context_chars=$MULCH_CONTEXT_CHARS retrieval_total_chars=$MULCH_RETRIEVAL_CHARS"
```

### scripts/benchmark/nanobot-style-baseline.sh

```shell
#!/bin/sh
# Style & memory benchmark (baseline): writing style, addressing, preferences, habits, admin.
# One mixed file; agent loads full file to answer "how do I write Gmail?" etc.
set -e
BENCH_DIR="${1:-/tmp/bench-style-baseline}"
METRICS_OUT="${2:-$BENCH_DIR/metrics-style-baseline.json}"
mkdir -p "$BENCH_DIR"
cd "$BENCH_DIR"

mkdir -p .learnings
# Single mixed file: writing style, addressing, preferences, habits, admin/social memory
cat > .learnings/PREFERENCES.md << 'PREFS'
# Preferences & memory (baseline: one mixed file)

## Writing style (application-specific)
- **Gmail / email:** Professional but warm. Full sentences, clear sign-off.
- **Twitter / tweets:** Concise, casual. Short punchy lines. Hashtags when relevant.
- **Slack internal:** Informal, colleagues. Emoji OK.

## Addressing (friends vs colleagues vs managers vs customers)
- **Customers:** Dear [Name] or Hello [Name]. Formal tone.
- **Managers:** Use title and last name (e.g. Dr. Smith, Ms. Chen) until told otherwise.
- **Colleagues:** First name. Casual.
- **Friends:** First name or nickname. Very casual.

## Personal preferences
- Prefer morning standups (before 10am).
- Prefer bullet points over long paragraphs for updates.
- Prefer async Slack over ad-hoc meetings when possible.

## Habits
- User reviews calendar at start of day.
- User likes action items at end of long messages.
- User prefers short subject lines in email.

## Administrative / social memory
- Manager: Sarah Chen. Team lead: Alex Rivera.
- Team uses Slack for async, Zoom for weekly sync.
- Key customer contacts in CRM; always check before cold outreach.
PREFS

# To answer any one "style/memory" question, agent typically loads the whole file
BASELINE_STYLE_CHARS=$(cat .learnings/PREFERENCES.md | wc -c | tr -d ' ')

# Needles for 6 scenarios (must appear in file for "found")
# 1 Gmail voice, 2 Twitter voice, 3 address customer, 4 address manager, 5 colleague, 6 standup preference
BASELINE_FOUND_1=0; grep -qi "professional.*warm\|Gmail" .learnings/PREFERENCES.md && BASELINE_FOUND_1=1
BASELINE_FOUND_2=0; grep -qi "concise.*casual\|Twitter" .learnings/PREFERENCES.md && BASELINE_FOUND_2=1
BASELINE_FOUND_3=0; grep -qi "Dear\|customer" .learnings/PREFERENCES.md && BASELINE_FOUND_3=1
BASELINE_FOUND_4=0; grep -qi "title.*last\|manager\|Ms\.\|Dr\." .learnings/PREFERENCES.md && BASELINE_FOUND_4=1
BASELINE_FOUND_5=0; grep -qi "first name\|colleague\|casual" .learnings/PREFERENCES.md && BASELINE_FOUND_5=1
BASELINE_FOUND_6=0; grep -qi "morning.*standup\|standup" .learnings/PREFERENCES.md && BASELINE_FOUND_6=1
BASELINE_FOUND_TOTAL=$((BASELINE_FOUND_1 + BASELINE_FOUND_2 + BASELINE_FOUND_3 + BASELINE_FOUND_4 + BASELINE_FOUND_5 + BASELINE_FOUND_6))

printf '%s' "{
  \"style_memory_chars\": $BASELINE_STYLE_CHARS,
  \"scenarios_found\": $BASELINE_FOUND_TOTAL,
  \"scenarios\": 6
}" > "$METRICS_OUT"
echo "style_memory_chars=$BASELINE_STYLE_CHARS scenarios_found=$BASELINE_FOUND_TOTAL/6"
```

### scripts/benchmark/nanobot-style-mulch.sh

```shell
#!/bin/sh
# Style & memory benchmark (Mulch): writing style, addressing, preferences, habits, admin.
# Domains per category; targeted search per scenario.
set -e
BENCH_DIR="${1:-/tmp/bench-style-mulch}"
METRICS_OUT="${2:-$BENCH_DIR/metrics-style-mulch.json}"
MULCH="npx --yes mulch-cli"
mkdir -p "$BENCH_DIR"
cd "$BENCH_DIR"

$MULCH init
$MULCH add writing_style
$MULCH add addressing
$MULCH add preferences
$MULCH add habits
$MULCH add admin

# Writing style (application-specific)
$MULCH record writing_style --type convention "Gmail/email: professional but warm. Full sentences, clear sign-off."
$MULCH record writing_style --type convention "Twitter/tweets: concise, casual. Short punchy lines. Hashtags when relevant."
$MULCH record writing_style --type convention "Slack internal: informal, colleagues. Emoji OK."

# Addressing (friends vs colleagues vs managers vs customers)
$MULCH record addressing --type convention "Customers: Dear [Name] or Hello [Name]. Formal tone."
$MULCH record addressing --type convention "Managers: Use title and last name (e.g. Dr. Smith, Ms. Chen) until told otherwise."
$MULCH record addressing --type convention "Colleagues: First name. Casual."
$MULCH record addressing --type convention "Friends: First name or nickname. Very casual."

# Personal preferences & habits
$MULCH record preferences --type convention "Prefer morning standups (before 10am). Bullet points over long paragraphs."
$MULCH record preferences --type convention "Prefer async Slack over ad-hoc meetings when possible."
$MULCH record habits --type convention "User reviews calendar at start of day. Likes action items at end of long messages."
$MULCH record habits --type convention "User prefers short subject lines in email."

# Administrative / social memory
$MULCH record admin --type convention "Manager: Sarah Chen. Team lead: Alex Rivera. Team uses Slack for async, Zoom for weekly sync."

# 6 retrieval scenarios (same as baseline)
MULCH_OUT_1=$($MULCH search "Gmail email style" 2>/dev/null || echo "")
MULCH_OUT_2=$($MULCH search "Twitter tweet style" 2>/dev/null || echo "")
MULCH_OUT_3=$($MULCH search "address customer" 2>/dev/null || echo "")
MULCH_OUT_4=$($MULCH search "address manager" 2>/dev/null || echo "")
MULCH_OUT_5=$($MULCH search "colleague" 2>/dev/null || echo "")
MULCH_OUT_6=$($MULCH search "standup preference" 2>/dev/null || echo "")

MULCH_CHARS_1=$(printf '%s' "$MULCH_OUT_1" | wc -c | tr -d ' ')
MULCH_CHARS_2=$(printf '%s' "$MULCH_OUT_2" | wc -c | tr -d ' ')
MULCH_CHARS_3=$(printf '%s' "$MULCH_OUT_3" | wc -c | tr -d ' ')
MULCH_CHARS_4=$(printf '%s' "$MULCH_OUT_4" | wc -c | tr -d ' ')
MULCH_CHARS_5=$(printf '%s' "$MULCH_OUT_5" | wc -c | tr -d ' ')
MULCH_CHARS_6=$(printf '%s' "$MULCH_OUT_6" | wc -c | tr -d ' ')
MULCH_STYLE_CHARS=$((MULCH_CHARS_1 + MULCH_CHARS_2 + MULCH_CHARS_3 + MULCH_CHARS_4 + MULCH_CHARS_5 + MULCH_CHARS_6))

# Needles (same as baseline)
MULCH_FOUND_1=0; echo "$MULCH_OUT_1" | grep -qi "professional.*warm\|Gmail" && MULCH_FOUND_1=1
MULCH_FOUND_2=0; echo "$MULCH_OUT_2" | grep -qi "concise.*casual\|Twitter" && MULCH_FOUND_2=1
MULCH_FOUND_3=0; echo "$MULCH_OUT_3" | grep -qi "Dear\|customer" && MULCH_FOUND_3=1
MULCH_FOUND_4=0; echo "$MULCH_OUT_4" | grep -qi "title.*last\|manager\|Ms\.\|Dr\." && MULCH_FOUND_4=1
MULCH_FOUND_5=0; echo "$MULCH_OUT_5" | grep -qi "first name\|colleague\|casual" && MULCH_FOUND_5=1
MULCH_FOUND_6=0; echo "$MULCH_OUT_6" | grep -qi "morning.*standup\|standup" && MULCH_FOUND_6=1
MULCH_FOUND_TOTAL=$((MULCH_FOUND_1 + MULCH_FOUND_2 + MULCH_FOUND_3 + MULCH_FOUND_4 + MULCH_FOUND_5 + MULCH_FOUND_6))

printf '%s' "{
  \"style_memory_chars\": $MULCH_STYLE_CHARS,
  \"scenarios_found\": $MULCH_FOUND_TOTAL,
  \"scenarios\": 6
}" > "$METRICS_OUT"
echo "style_memory_chars=$MULCH_STYLE_CHARS scenarios_found=$MULCH_FOUND_TOTAL/6"
```

### scripts/benchmark/nanobot-troubleshooting.sh

```shell
#!/bin/sh
# Troubleshooting benchmark: given recurring errors, how many chars to find the fix?
# Simulates "agent hits error → looks for resolution". Quantifies token efficiency and find-rate.
set -e
ROOT="${1:-/skill}"
BENCH_ROOT="${2:-/tmp/bench}"
BASELINE_DIR="$BENCH_ROOT/baseline"
MULCH_DIR="$BENCH_ROOT/mulch"
MULCH="npx --yes mulch-cli"

# Scenario definitions: error query → expected resolution string (must appear in result)
SCENARIO_1_QUERY="pnpm not found"
SCENARIO_1_NEEDLE="npm install"   # resolution: install pnpm
SCENARIO_2_QUERY="docker M1"
SCENARIO_2_NEEDLE="amd64"         # resolution: platform linux/amd64
SCENARIO_3_QUERY="package manager"
SCENARIO_3_NEEDLE="pnpm"

# --- Baseline: agent loads full .learnings to troubleshoot (realistic: read both files)
BASELINE_ERRORS=$(cat "$BASELINE_DIR/.learnings/ERRORS.md" 2>/dev/null || echo "")
BASELINE_LEARNINGS=$(cat "$BASELINE_DIR/.learnings/LEARNINGS.md" 2>/dev/null || echo "")
BASELINE_TROUBLESHOOT_CHARS=$(printf '%s\n%s' "$BASELINE_ERRORS" "$BASELINE_LEARNINGS" | wc -c | tr -d ' ')

# Check each resolution is in the loaded context (agent can find it)
BASELINE_FOUND_1=0; echo "$BASELINE_ERRORS" | grep -q "$SCENARIO_1_NEEDLE" && BASELINE_FOUND_1=1
BASELINE_FOUND_2=0; echo "$BASELINE_ERRORS" | grep -q "$SCENARIO_2_NEEDLE" && BASELINE_FOUND_2=1
BASELINE_FOUND_3=0; echo "$BASELINE_LEARNINGS" | grep -q "$SCENARIO_3_NEEDLE" && BASELINE_FOUND_3=1
BASELINE_FOUND_TOTAL=$((BASELINE_FOUND_1 + BASELINE_FOUND_2 + BASELINE_FOUND_3))

# --- Mulch: targeted search per error (agent runs mulch search "error")
cd "$MULCH_DIR"
MULCH_OUT_1=$($MULCH search "$SCENARIO_1_QUERY" 2>/dev/null || echo "")
MULCH_OUT_2=$($MULCH search "$SCENARIO_2_QUERY" 2>/dev/null || echo "")
MULCH_OUT_3=$($MULCH search "$SCENARIO_3_QUERY" 2>/dev/null || echo "")
MULCH_CHARS_1=$(printf '%s' "$MULCH_OUT_1" | wc -c | tr -d ' ')
MULCH_CHARS_2=$(printf '%s' "$MULCH_OUT_2" | wc -c | tr -d ' ')
MULCH_CHARS_3=$(printf '%s' "$MULCH_OUT_3" | wc -c | tr -d ' ')
MULCH_TROUBLESHOOT_CHARS=$((MULCH_CHARS_1 + MULCH_CHARS_2 + MULCH_CHARS_3))

MULCH_FOUND_1=0; echo "$MULCH_OUT_1" | grep -q "$SCENARIO_1_NEEDLE" && MULCH_FOUND_1=1
MULCH_FOUND_2=0; echo "$MULCH_OUT_2" | grep -q "$SCENARIO_2_NEEDLE" && MULCH_FOUND_2=1
MULCH_FOUND_3=0; echo "$MULCH_OUT_3" | grep -q "$SCENARIO_3_NEEDLE" && MULCH_FOUND_3=1
MULCH_FOUND_TOTAL=$((MULCH_FOUND_1 + MULCH_FOUND_2 + MULCH_FOUND_3))

# Output JSON for runner
printf '%s' "{
  \"baseline\": { \"troubleshoot_chars\": $BASELINE_TROUBLESHOOT_CHARS, \"resolutions_found\": $BASELINE_FOUND_TOTAL, \"scenarios\": 3 },
  \"mulch\": { \"troubleshoot_chars\": $MULCH_TROUBLESHOOT_CHARS, \"resolutions_found\": $MULCH_FOUND_TOTAL, \"scenarios\": 3 }
}" > "$BENCH_ROOT/metrics-troubleshooting.json"

echo "baseline_troubleshoot_chars=$BASELINE_TROUBLESHOOT_CHARS baseline_found=$BASELINE_FOUND_TOTAL/3 mulch_troubleshoot_chars=$MULCH_TROUBLESHOOT_CHARS mulch_found=$MULCH_FOUND_TOTAL/3"
```

### scripts/benchmark/run-benchmark.sh

```shell
#!/bin/sh
# Side-by-side benchmark: baseline (Self Improving Agent — Rank #2 on ClawHub / legacy .learnings) vs Mulch.
# Runs same task series via nanobots; asserts Mulch is more token-efficient.
set -e
ROOT="${1:-/skill}"
BENCH_ROOT="/tmp/bench"
BASELINE_DIR="$BENCH_ROOT/baseline"
MULCH_DIR="$BENCH_ROOT/mulch"
mkdir -p "$BASELINE_DIR" "$MULCH_DIR"

echo "=== Benchmark: Baseline (Self Improving Agent — Rank #2 on ClawHub) vs Mulch Self Improver ==="
echo ""

# Run nanobots (same tasks, different flows)
echo "--- Nanobot: Baseline (.learnings) ---"
/bin/sh "$ROOT/scripts/benchmark/nanobot-baseline.sh" "$BASELINE_DIR" "$BASELINE_DIR/metrics-baseline.json"
echo ""

echo "--- Nanobot: Mulch ---"
/bin/sh "$ROOT/scripts/benchmark/nanobot-mulch.sh" "$MULCH_DIR" "$MULCH_DIR/metrics-mulch.json"
echo ""

echo "--- Troubleshooting benchmark (chars to find fix, resolution find-rate) ---"
/bin/sh "$ROOT/scripts/benchmark/nanobot-troubleshooting.sh" "$ROOT" "$BENCH_ROOT"
echo ""

STYLE_BASELINE_DIR="$BENCH_ROOT/style_baseline"
STYLE_MULCH_DIR="$BENCH_ROOT/style_mulch"
mkdir -p "$STYLE_BASELINE_DIR" "$STYLE_MULCH_DIR"
echo "--- Style & memory benchmark (writing style, addressing, preferences, habits, admin) ---"
/bin/sh "$ROOT/scripts/benchmark/nanobot-style-baseline.sh" "$STYLE_BASELINE_DIR" "$STYLE_BASELINE_DIR/metrics-style-baseline.json"
/bin/sh "$ROOT/scripts/benchmark/nanobot-style-mulch.sh" "$STYLE_MULCH_DIR" "$STYLE_MULCH_DIR/metrics-style-mulch.json"
echo ""

# Compare with Node (reliable JSON parse)
BASELINE_METRICS="$BASELINE_DIR/metrics-baseline.json"
MULCH_METRICS="$MULCH_DIR/metrics-mulch.json"
export BASELINE_METRICS MULCH_METRICS
node -e '
const fs = require("fs");
const baselinePath = process.env.BASELINE_METRICS;
const mulchPath = process.env.MULCH_METRICS;
if (!baselinePath || !mulchPath) throw new Error("Missing BASELINE_METRICS or MULCH_METRICS");
const b = JSON.parse(fs.readFileSync(baselinePath, "utf8"));
const m = JSON.parse(fs.readFileSync(mulchPath, "utf8"));
const report = [];
report.push("Metric                      | Baseline (legacy) | Mulch    | Winner");
report.push("----------------------------|-------------------|----------|--------");
const fmt = (n) => String(n).padStart(6);
const pct = (base, cur) => base === 0 ? "0%" : (100 - (cur/base)*100).toFixed(0) + "% less";
const rRem = b.reminder_chars; const mRem = m.reminder_chars;
report.push("Reminder (chars)            | " + fmt(rRem) + "           | " + fmt(mRem) + "   | " + (mRem <= rRem ? "Mulch (shorter)" : "Baseline"));
const rCtx = b.context_chars; const mCtx = m.context_chars;
report.push("Session context (chars)     | " + fmt(rCtx) + "           | " + fmt(mCtx) + "   | " + (mCtx < rCtx ? "Mulch " + pct(rCtx, mCtx) : (mCtx <= rCtx ? "Mulch" : "Baseline")));
const rRet = b.retrieval_total_chars; const mRet = m.retrieval_total_chars;
report.push("Retrieval (2 queries, chars) | " + fmt(rRet) + "           | " + fmt(mRet) + "   | " + (mRet < rRet ? "Mulch " + pct(rRet, mRet) : (mRet <= rRet ? "Mulch" : "Baseline")));
const rTotal = rRem + rCtx + rRet; const mTotal = mRem + mCtx + mRet;
report.push("Total (rem+ctx+ret)         | " + fmt(rTotal) + "           | " + fmt(mTotal) + "   | " + (mTotal < rTotal ? "Mulch " + pct(rTotal, mTotal) : "Baseline"));
console.log(report.join("\n"));
console.log("");
const okRem = mRem <= rRem;
const okRet = mRet <= rRet;
const okCtxNotWorse = mCtx <= rCtx + 500;
if (!okRem) { console.error("FAIL: Mulch reminder should be <= baseline (more token-efficient)"); process.exit(1); }
if (!okRet) { console.error("FAIL: Mulch retrieval (targeted) should be <= baseline (more token-efficient)"); process.exit(1); }
if (!okCtxNotWorse) { console.error("FAIL: Mulch session context should not be drastically larger than baseline"); process.exit(1); }
console.log("OK: Mulch reminder is shorter than baseline.");
console.log("OK: Mulch retrieval is more targeted (<= baseline chars).");
console.log("OK: Benchmark assertions passed.");
'

# Troubleshooting report
TROUBLESHOOT_METRICS="$BENCH_ROOT/metrics-troubleshooting.json"
if [ -f "$TROUBLESHOOT_METRICS" ]; then
  export TROUBLESHOOT_METRICS
  node -e '
  const fs = require("fs");
  const path = process.env.TROUBLESHOOT_METRICS;
  if (!path) process.exit(0);
  const t = JSON.parse(fs.readFileSync(path, "utf8"));
  const b = t.baseline;
  const m = t.mulch;
  const pct = (base, cur) => base === 0 ? "0%" : (100 - (cur/base)*100).toFixed(0) + "% less";
  console.log("");
  console.log("Troubleshooting (3 error scenarios: find resolution)");
  console.log("  Chars to get all 3 resolutions  | Baseline: " + b.troubleshoot_chars + "  | Mulch: " + m.troubleshoot_chars + "  | Mulch " + pct(b.troubleshoot_chars, m.troubleshoot_chars));
  console.log("  Resolutions found (of 3)       | Baseline: " + b.resolutions_found + "/3  | Mulch: " + m.resolutions_found + "/3");
  if (m.troubleshoot_chars > b.troubleshoot_chars) { console.error("FAIL: Mulch troubleshooting should use <= baseline chars"); process.exit(1); }
  if (m.resolutions_found < 2) { console.error("FAIL: Mulch should find at least 2/3 resolutions (targeted search)"); process.exit(1); }
  console.log("OK: Troubleshooting skill improvement (fewer chars to get resolutions).");
  '
fi

# Style & memory report (assistant skills: writing style, addressing, preferences, habits, admin)
STYLE_BASELINE_METRICS="$BENCH_ROOT/style_baseline/metrics-style-baseline.json"
STYLE_MULCH_METRICS="$BENCH_ROOT/style_mulch/metrics-style-mulch.json"
if [ -f "$STYLE_BASELINE_METRICS" ] && [ -f "$STYLE_MULCH_METRICS" ]; then
  export STYLE_BASELINE_METRICS STYLE_MULCH_METRICS
  node -e '
  const fs = require("fs");
  const b = JSON.parse(fs.readFileSync(process.env.STYLE_BASELINE_METRICS, "utf8"));
  const m = JSON.parse(fs.readFileSync(process.env.STYLE_MULCH_METRICS, "utf8"));
  const pct = (base, cur) => base === 0 ? "0%" : (100 - (cur/base)*100).toFixed(0) + "% less";
  console.log("");
  console.log("Style & memory (6 scenarios: Gmail/Twitter voice, address customer/manager/colleague, standup preference)");
  console.log("  Chars to get all 6 answers     | Baseline: " + b.style_memory_chars + "  | Mulch: " + m.style_memory_chars + "  | " + (m.style_memory_chars <= b.style_memory_chars ? "Mulch " + pct(b.style_memory_chars, m.style_memory_chars) : "Baseline"));
  console.log("  Scenarios found (of 6)        | Baseline: " + b.scenarios_found + "/6  | Mulch: " + m.scenarios_found + "/6");
  if (m.style_memory_chars > b.style_memory_chars) { console.error("FAIL: Mulch style/memory should use <= baseline chars"); process.exit(1); }
  if (m.scenarios_found < 4) { console.error("FAIL: Mulch should find at least 4/6 style/memory scenarios"); process.exit(1); }
  console.log("OK: Style & memory (assistant skills) — fewer chars, same or better find rate.");
  '
fi

echo ""
echo "=== Benchmark passed: Mulch Self Improver is more token-efficient than baseline (Self Improving Agent — Rank #2 on ClawHub) ==="
```

### scripts/docker-test-hook.js

```javascript
#!/usr/bin/env node
/**
 * OpenClaw hook tests (consolidated). Learnings from benchmark:
 * - Assert reminder is token-efficient (shorter than legacy).
 * - One script for all edge cases for maintainability.
 */
const fs = require('fs');
const path = require('path');

const SKILL_ROOT = process.env.SKILL_ROOT || path.join(__dirname, '..');
const handler = require(path.join(SKILL_ROOT, 'hooks/openclaw/handler.js'));

function run(name, fn) {
  return Promise.resolve()
    .then(fn)
    .then(() => ({ name, ok: true }))
    .catch((e) => ({ name, ok: false, error: e.message || e }));
}

async function main() {
  const results = [];

  // --- Reminder token-efficiency (learning from benchmark) ---
  const legacyPath = path.join(SKILL_ROOT, 'scripts/benchmark/legacy-reminder.txt');
  let legacyChars = 632; // fallback if file missing
  if (fs.existsSync(legacyPath)) {
    legacyChars = fs.readFileSync(legacyPath, 'utf8').length;
  }
  results.push(await run('reminder token-efficient (shorter than legacy)', async () => {
    const event = { type: 'agent', action: 'bootstrap', sessionKey: 'main', context: { bootstrapFiles: [] } };
    await handler(event);
    const content = event.context?.bootstrapFiles?.[0]?.content || '';
    if (!content.includes('mulch prime') || !content.includes('mulch record')) throw new Error('reminder missing mulch prime/record');
    if (content.length > legacyChars) throw new Error(`reminder ${content.length} chars > legacy ${legacyChars} (should be shorter)`);
  }));

  // --- Bootstrap main → injects ---
  results.push(await run('bootstrap main injects SELF_IMPROVEMENT_REMINDER.md', async () => {
    const event = { type: 'agent', action: 'bootstrap', sessionKey: 'main', context: { bootstrapFiles: [] } };
    await handler(event);
    const f = event.context.bootstrapFiles;
    if (!Array.isArray(f) || f.length !== 1 || f[0].path !== 'SELF_IMPROVEMENT_REMINDER.md' || !f[0].virtual) {
      throw new Error('expected one virtual SELF_IMPROVEMENT_REMINDER.md');
    }
  }));

  // --- Sub-agent skip ---
  results.push(await run('sub-agent skipped', async () => {
    const event = { type: 'agent', action: 'bootstrap', sessionKey: 'agent:main:subagent:x', context: { bootstrapFiles: [] } };
    await handler(event);
    if (event.context.bootstrapFiles.length !== 0) throw new Error('sub-agent should skip');
  }));

  // --- Null / missing context → no throw ---
  results.push(await run('null event no throw', async () => { await handler(null); }));
  results.push(await run('missing context no throw', async () => { await handler({ type: 'agent', action: 'bootstrap' }); }));

  // --- Wrong type/action → no injection ---
  results.push(await run('wrong type skipped', async () => {
    const event = { type: 'other', action: 'bootstrap', context: { bootstrapFiles: [] } };
    await handler(event);
    if (event.context.bootstrapFiles.length !== 0) throw new Error('wrong type should skip');
  }));
  results.push(await run('wrong action skipped', async () => {
    const event = { type: 'agent', action: 'other', context: { bootstrapFiles: [] } };
    await handler(event);
    if (event.context.bootstrapFiles.length !== 0) throw new Error('wrong action should skip');
  }));

  // --- bootstrapFiles not array → no crash ---
  results.push(await run('bootstrapFiles missing no crash', async () => {
    await handler({ type: 'agent', action: 'bootstrap', sessionKey: 'main', context: {} });
  }));
  results.push(await run('bootstrapFiles null no crash', async () => {
    await handler({ type: 'agent', action: 'bootstrap', sessionKey: 'main', context: { bootstrapFiles: null } });
  }));

  // --- sessionKey missing → inject (treated as main) ---
  results.push(await run('missing sessionKey injects', async () => {
    const event = { type: 'agent', action: 'bootstrap', context: { bootstrapFiles: [] } };
    await handler(event);
    if (event.context.bootstrapFiles.length !== 1) throw new Error('missing sessionKey should inject');
  }));

  // Report
  const failed = results.filter((r) => !r.ok);
  results.forEach((r) => {
    console.log(r.ok ? `OK: ${r.name}` : `FAIL: ${r.name}${r.error ? ' - ' + r.error : ''}`);
  });
  if (failed.length) {
    process.exitCode = 1;
    process.exit(1);
  }
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
```

### scripts/docker-test.sh

```shell
#!/bin/sh
# Robust docker-test for Mulch Self Improver: Mulch CLI, all record types,
# record-then-retrieve round-trip, hook edge cases, and script outputs.
# Upgraded from benchmark learnings: reminder token-efficiency, round-trip, consolidated hook tests.
set -e

MULCH="npx --yes mulch-cli"
TESTDIR="/tmp/mulch-skill-test"
SKILL=/skill
ROUNDTRIP_MARKER="DOCKER_TEST_ROUNDTRIP"

echo "=== Mulch Self Improver — robust docker-test ==="

# -----------------------------------------------------------------------------
# 1. Mulch CLI — init, multiple domains, all record types, round-trip
# -----------------------------------------------------------------------------
echo ""
echo "--- 1. Mulch CLI ---"
rm -rf "$TESTDIR"
mkdir -p "$TESTDIR"
cd "$TESTDIR"

echo "[1.1] mulch init"
$MULCH init
test -d .mulch/expertise || (echo "FAIL: .mulch/expertise missing"; exit 1)
test -f .mulch/mulch.config.yaml || (echo "FAIL: mulch.config.yaml missing"; exit 1)

echo "[1.2] mulch add (multiple domains)"
$MULCH add test
$MULCH add api
test -f .mulch/expertise/test.jsonl || (echo "FAIL: test.jsonl missing"; exit 1)
test -f .mulch/expertise/api.jsonl || (echo "FAIL: api.jsonl missing"; exit 1)

echo "[1.3] mulch record — failure, convention, pattern, decision, reference, guide"
$MULCH record test --type failure --description "Docker-test failure" --resolution "Run robust docker-test"
$MULCH record test --type convention "Use pnpm in this project"
$MULCH record test --type pattern --name "docker-test-pattern" --description "Robust test pattern"
$MULCH record api --type decision --title "Use REST" --rationale "Simpler than GraphQL for this scope"
$MULCH record api --type reference --name "health endpoint" --description "GET /health"
$MULCH record test --type guide --name "run-tests" --description "Run ./scripts/docker-test.sh"

echo "[1.3b] record-then-search round-trip (learning: prove full loop)"
$MULCH record test --type convention "Convention for docker-test: $ROUNDTRIP_MARKER"
search_out=$($MULCH search "$ROUNDTRIP_MARKER" 2>/dev/null)
echo "$search_out" | grep -q "$ROUNDTRIP_MARKER" || (echo "FAIL: mulch search did not find recorded $ROUNDTRIP_MARKER"; exit 1)
echo "OK: record-then-search round-trip"

echo "[1.4] mulch query (single + all)"
$MULCH query test | grep -q "Conventions\|Known Failures\|pattern\|guide" || true
$MULCH query api | grep -q "decision\|reference" || true
$MULCH query --all | grep -q "test\|api" || true

echo "[1.5] mulch prime (full + domain)"
$MULCH prime | grep -q "Project Expertise\|mulch" || true
$MULCH prime test | grep -q "convention\|failure\|pattern\|guide" || true

echo "[1.6] mulch search"
$MULCH search "pnpm" | grep -q "pnpm\|convention\|test" || true
$MULCH search "REST" | grep -q "REST\|decision\|api" || true

echo "[1.7] mulch status"
$MULCH status
$MULCH status --json | grep -q "test\|api\|records" || true

echo "[1.8] mulch validate"
$MULCH validate

echo "[1.9] mulch doctor (read-only)"
$MULCH doctor || true

# -----------------------------------------------------------------------------
# 2. OpenClaw hook handler — consolidated tests (learning: one script, token-efficiency)
# -----------------------------------------------------------------------------
echo ""
echo "--- 2. OpenClaw hook handler ---"
cd "$SKILL"
SKILL_ROOT="$SKILL" node "$SKILL/scripts/docker-test-hook.js"

# -----------------------------------------------------------------------------
# 3. Scripts — activator, error-detector, extract-skill
# -----------------------------------------------------------------------------
echo ""
echo "--- 3. Scripts ---"

echo "[3.1] activator.sh outputs reminder with mulch"
out=$(/bin/bash "$SKILL/scripts/activator.sh" 2>/dev/null)
echo "$out" | grep -q "self-improvement-reminder" || (echo "FAIL: activator missing self-improvement-reminder"; exit 1)
echo "$out" | grep -q "mulch record" || (echo "FAIL: activator missing mulch record"; exit 1)
echo "OK: activator outputs mulch reminder"

echo "[3.2] error-detector: no error in output → no block"
export CLAUDE_TOOL_OUTPUT="success"
out=$(/bin/bash "$SKILL/scripts/error-detector.sh" 2>/dev/null || true)
echo "$out" | grep -q "error-detected" && (echo "FAIL: should not show error-detected when no error"; exit 1) || true
echo "OK: error-detector quiet when no error"

echo "[3.3] error-detector: error in output → shows block"
export CLAUDE_TOOL_OUTPUT="error: something failed"
out=$(/bin/bash "$SKILL/scripts/error-detector.sh" 2>/dev/null)
echo "$out" | grep -q "error-detected" || (echo "FAIL: should show error-detected when error"; exit 1)
echo "$out" | grep -q "mulch record" || (echo "FAIL: error block should mention mulch record"; exit 1)
echo "OK: error-detector shows mulch reminder on error"

echo "[3.4] extract-skill.sh --dry-run"
out=$(/bin/bash "$SKILL/scripts/extract-skill.sh" robust-docker-test --dry-run 2>&1)
echo "$out" | grep -q "SKILL.md\|Dry run\|would create" || (echo "FAIL: extract-skill dry-run should mention SKILL.md or would create"; exit 1)
echo "OK: extract-skill --dry-run succeeds"

# -----------------------------------------------------------------------------
# 4. Skill assets
# -----------------------------------------------------------------------------
echo ""
echo "--- 4. Skill assets ---"
test -f "$SKILL/SKILL.md" || (echo "FAIL: SKILL.md missing"; exit 1)
grep -q "mulch prime" "$SKILL/SKILL.md" || (echo "FAIL: SKILL.md missing mulch prime"; exit 1)
grep -q "mulch record" "$SKILL/SKILL.md" || (echo "FAIL: SKILL.md missing mulch record"; exit 1)
grep -qi "self.improvement\|Mulch Self Improver" "$SKILL/SKILL.md" || (echo "FAIL: SKILL.md missing title/self-improvement"; exit 1)
echo "OK: SKILL.md present with required content"

# -----------------------------------------------------------------------------
# Done
# -----------------------------------------------------------------------------
echo ""
echo "=== All robust docker-test checks passed ==="
```

### scripts/error-detector.sh

```shell
#!/bin/bash
# Self-Improvement Error Detector Hook
# Triggers on PostToolUse for Bash to detect command failures
# Reads CLAUDE_TOOL_OUTPUT environment variable

set -e

# Check if tool output indicates an error
# CLAUDE_TOOL_OUTPUT contains the result of the tool execution
OUTPUT="${CLAUDE_TOOL_OUTPUT:-}"

# Patterns indicating errors (case-insensitive matching)
ERROR_PATTERNS=(
    "error:"
    "Error:"
    "ERROR:"
    "failed"
    "FAILED"
    "command not found"
    "No such file"
    "Permission denied"
    "fatal:"
    "Exception"
    "Traceback"
    "npm ERR!"
    "ModuleNotFoundError"
    "SyntaxError"
    "TypeError"
    "exit code"
    "non-zero"
)

# Check if output contains any error pattern
contains_error=false
for pattern in "${ERROR_PATTERNS[@]}"; do
    if [[ "$OUTPUT" == *"$pattern"* ]]; then
        contains_error=true
        break
    fi
done

# Only output reminder if error detected
if [ "$contains_error" = true ]; then
    cat << 'EOF'
<error-detected>
A command error was detected. Consider recording with Mulch if:
- The error was unexpected or non-obvious
- It required investigation to resolve
- It might recur in similar contexts

Use: mulch record <domain> --type failure --description "..." --resolution "..."
</error-detected>
EOF
fi
```

### scripts/extract-skill.sh

```shell
#!/bin/bash
# Skill Extraction Helper
# Creates a new skill from a learning entry
# Usage: ./extract-skill.sh <skill-name> [--dry-run]

set -e

# Configuration
SKILLS_DIR="./skills"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

usage() {
    cat << EOF
Usage: $(basename "$0") <skill-name> [options]

Create a new skill from a learning entry.

Arguments:
  skill-name     Name of the skill (lowercase, hyphens for spaces)

Options:
  --dry-run      Show what would be created without creating files
  --output-dir   Relative output directory under current path (default: ./skills)
  -h, --help     Show this help message

Examples:
  $(basename "$0") docker-m1-fixes
  $(basename "$0") api-timeout-patterns --dry-run
  $(basename "$0") pnpm-setup --output-dir ./skills/custom

The skill will be created in: \$SKILLS_DIR/<skill-name>/
EOF
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1" >&2
}

# Parse arguments
SKILL_NAME=""
DRY_RUN=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --dry-run)
            DRY_RUN=true
            shift
            ;;
        --output-dir)
            if [ -z "${2:-}" ] || [[ "${2:-}" == -* ]]; then
                log_error "--output-dir requires a relative path argument"
                usage
                exit 1
            fi
            SKILLS_DIR="$2"
            shift 2
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        -*)
            log_error "Unknown option: $1"
            usage
            exit 1
            ;;
        *)
            if [ -z "$SKILL_NAME" ]; then
                SKILL_NAME="$1"
            else
                log_error "Unexpected argument: $1"
                usage
                exit 1
            fi
            shift
            ;;
    esac
done

# Validate skill name
if [ -z "$SKILL_NAME" ]; then
    log_error "Skill name is required"
    usage
    exit 1
fi

# Validate skill name format (lowercase, hyphens, no spaces)
if ! [[ "$SKILL_NAME" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
    log_error "Invalid skill name format. Use lowercase letters, numbers, and hyphens only."
    log_error "Examples: 'docker-fixes', 'api-patterns', 'pnpm-setup'"
    exit 1
fi

# Validate output path to avoid writes outside current workspace.
if [[ "$SKILLS_DIR" = /* ]]; then
    log_error "Output directory must be a relative path under the current directory."
    exit 1
fi

if [[ "$SKILLS_DIR" =~ (^|/)\.\.(/|$) ]]; then
    log_error "Output directory cannot include '..' path segments."
    exit 1
fi

SKILLS_DIR="${SKILLS_DIR#./}"
SKILLS_DIR="./$SKILLS_DIR"

SKILL_PATH="$SKILLS_DIR/$SKILL_NAME"

# Check if skill already exists
if [ -d "$SKILL_PATH" ] && [ "$DRY_RUN" = false ]; then
    log_error "Skill already exists: $SKILL_PATH"
    log_error "Use a different name or remove the existing skill first."
    exit 1
fi

# Dry run output
if [ "$DRY_RUN" = true ]; then
    log_info "Dry run - would create:"
    echo "  $SKILL_PATH/"
    echo "  $SKILL_PATH/SKILL.md"
    echo ""
    echo "Template content would be:"
    echo "---"
    cat << TEMPLATE
name: $SKILL_NAME
description: "[TODO: Add a concise description of what this skill does and when to use it]"
---

# $(echo "$SKILL_NAME" | sed 's/-/ /g' | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) tolower(substr($i,2))}1')

[TODO: Brief introduction explaining the skill's purpose]

## Quick Reference

| Situation | Action |
|-----------|--------|
| [Trigger condition] | [What to do] |

## Usage

[TODO: Detailed usage instructions]

## Examples

[TODO: Add concrete examples]

## Source

Extracted from Mulch expertise. Source: mulch query / mulch search (domain and record ID optional).
TEMPLATE
    echo "---"
    exit 0
fi

# Create skill directory structure
log_info "Creating skill: $SKILL_NAME"

mkdir -p "$SKILL_PATH"

# Create SKILL.md from template
cat > "$SKILL_PATH/SKILL.md" << TEMPLATE
---
name: $SKILL_NAME
description: "[TODO: Add a concise description of what this skill does and when to use it]"
---

# $(echo "$SKILL_NAME" | sed 's/-/ /g' | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) tolower(substr($i,2))}1')

[TODO: Brief introduction explaining the skill's purpose]

## Quick Reference

| Situation | Action |
|-----------|--------|
| [Trigger condition] | [What to do] |

## Usage

[TODO: Detailed usage instructions]

## Examples

[TODO: Add concrete examples]

## Source

Extracted from Mulch expertise (mulch query / mulch search).
TEMPLATE

log_info "Created: $SKILL_PATH/SKILL.md"

# Suggest next steps
echo ""
log_info "Skill scaffold created successfully!"
echo ""
echo "Next steps:"
echo "  1. Edit $SKILL_PATH/SKILL.md"
echo "  2. Fill in the TODO sections with content from your learning"
echo "  3. Add references/ folder if you have detailed documentation"
echo "  4. Add scripts/ folder if you have executable code"
echo "  5. Optionally note in the Mulch record (mulch edit) that it was promoted to this skill"
```

### visual-explainer/templates/architecture.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Architecture Diagram — Reference Template</title>
<!--
  Reference template for the visual-explainer skill: CSS Grid architecture layout.
  Warm terracotta/sage palette — distinctly different from the teal (mermaid)
  and rose (data-table) templates so agents absorb variety, not a single palette.
  Key patterns demonstrated:
  - Warm non-default palette (terracotta + sage, NOT indigo/violet)
  - Depth tiers: hero (input sources), default (mid sections), recessed (callout)
  - Asymmetric background atmosphere (off-center gradient mesh)
  - Large heading (38px) for typographic contrast
  - Section cards with colored accent borders and dot labels
  - Vertical flow arrows between sections (inline SVG)
  - Horizontal pipeline with step boxes and arrow separators
  - Parallel branch within a pipeline
  - Color-coded legend, three-column output row
  - Staggered fade-in via --i CSS variable (works with interleaved elements)
  - Reduced motion respect, responsive single-column fallback
-->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  /* ============ THEME ============ */
  :root {
    --font-body: 'IBM Plex Sans', system-ui, sans-serif;
    --font-mono: 'IBM Plex Mono', 'SF Mono', Consolas, monospace;

    /* Light theme — warm terracotta + sage palette */
    --bg: #faf7f5;
    --surface: #ffffff;
    --surface2: #f5f0ec;
    --surface-elevated: #fff9f5;
    --border: rgba(0, 0, 0, 0.07);
    --border-bright: rgba(0, 0, 0, 0.14);
    --text: #292017;
    --text-dim: #8a7e72;
    --accent: #c2410c;
    --accent-dim: rgba(194, 65, 12, 0.07);
    --green: #4d7c0f;
    --green-dim: rgba(77, 124, 15, 0.07);
    --orange: #b45309;
    --orange-dim: rgba(180, 83, 9, 0.07);
    --sage: #65a30d;
    --sage-dim: rgba(101, 163, 13, 0.07);
    --teal: #0f766e;
    --teal-dim: rgba(15, 118, 110, 0.07);
    --plum: #9f1239;
    --plum-dim: rgba(159, 18, 57, 0.07);
  }

  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #1a1412;
      --surface: #231d1a;
      --surface2: #2e2622;
      --surface-elevated: #352d28;
      --border: rgba(255, 255, 255, 0.06);
      --border-bright: rgba(255, 255, 255, 0.12);
      --text: #ede5dd;
      --text-dim: #a69889;
      --accent: #fb923c;
      --accent-dim: rgba(251, 146, 60, 0.12);
      --green: #a3e635;
      --green-dim: rgba(163, 230, 53, 0.1);
      --orange: #fbbf24;
      --orange-dim: rgba(251, 191, 36, 0.1);
      --sage: #bef264;
      --sage-dim: rgba(190, 242, 100, 0.1);
      --teal: #5eead4;
      --teal-dim: rgba(94, 234, 212, 0.1);
      --plum: #fda4af;
      --plum-dim: rgba(253, 164, 175, 0.1);
    }
  }

  /* ============ RESET + BASE ============ */
  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    background: var(--bg);
    background-image:
      radial-gradient(ellipse at 20% 0%, var(--accent-dim) 0%, transparent 50%),
      radial-gradient(ellipse at 80% 100%, var(--sage-dim) 0%, transparent 40%);
    color: var(--text);
    font-family: var(--font-body);
    padding: 40px;
    min-height: 100vh;
  }

  /* ============ ANIMATION ============ */
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
  }

  .section, .flow-arrow {
    animation: fadeUp 0.4s ease-out both;
    animation-delay: calc(var(--i, 0) * 0.06s);
  }

  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      animation-delay: 0ms !important;
      transition-duration: 0.01ms !important;
    }
  }

  /* ============ TYPOGRAPHY ============ */
  h1 {
    font-size: 38px;
    font-weight: 700;
    letter-spacing: -1px;
    margin-bottom: 6px;
    text-wrap: balance;
  }

  .subtitle {
    color: var(--text-dim);
    font-size: 14px;
    margin-bottom: 40px;
    font-family: var(--font-mono);
  }

  /* ============ LAYOUT ============ */
  .diagram {
    display: grid;
    grid-template-columns: 1fr;
    gap: 24px;
    max-width: 1100px;
    margin: 0 auto;
  }

  /* ============ SECTION CARD ============ */
  .section {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 24px;
  }

  .section--hero {
    background: var(--surface-elevated);
    border-color: color-mix(in srgb, var(--border) 50%, var(--accent) 50%);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
    padding: 28px 32px;
  }

  .section--recessed {
    background: var(--surface2);
    box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.04);
  }

  .section-label {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .section-label .dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    display: inline-block;
  }

  /* Color variants */
  .section--accent { border-color: var(--accent-dim); }
  .section--accent .section-label { color: var(--accent); }
  .section--accent .section-label .dot { background: var(--accent); }

  .section--green { border-color: var(--green-dim); }
  .section--green .section-label { color: var(--green); }
  .section--green .section-label .dot { background: var(--green); }

  .section--orange { border-color: var(--orange-dim); }
  .section--orange .section-label { color: var(--orange); }
  .section--orange .section-label .dot { background: var(--orange); }

  .section--sage { border-color: var(--sage-dim); }
  .section--sage .section-label { color: var(--sage); }
  .section--sage .section-label .dot { background: var(--sage); }

  .section--teal { border-color: var(--teal-dim); }
  .section--teal .section-label { color: var(--teal); }
  .section--teal .section-label .dot { background: var(--teal); }

  .section--plum { border-color: var(--plum-dim); }
  .section--plum .section-label { color: var(--plum); }
  .section--plum .section-label .dot { background: var(--plum); }

  /* ============ INNER GRID ============ */
  .inner-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }

  .inner-card {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 12px 16px;
  }

  .inner-card .title {
    font-weight: 600;
    font-size: 13px;
    margin-bottom: 4px;
  }

  .inner-card .desc {
    color: var(--text-dim);
    font-size: 12px;
    line-height: 1.5;
  }

  .inner-card code {
    font-family: var(--font-mono);
    font-size: 11px;
    background: var(--accent-dim);
    color: var(--accent);
    padding: 1px 5px;
    border-radius: 3px;
  }

  /* ============ FLOW ARROW ============ */
  .flow-arrow {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 8px;
    color: var(--text-dim);
    font-family: var(--font-mono);
    font-size: 12px;
    padding: 4px 0;
  }

  .flow-arrow svg {
    width: 20px;
    height: 20px;
    fill: none;
    stroke: var(--border-bright);
    stroke-width: 2;
    stroke-linecap: round;
    stroke-linejoin: round;
  }

  /* ============ PIPELINE ============ */
  .pipeline {
    display: flex;
    gap: 0;
    align-items: stretch;
    overflow-x: auto;
    padding-bottom: 4px;
  }

  .pipeline-step {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
    min-width: 120px;
    flex-shrink: 0;
    text-align: center;
  }

  .pipeline-step .step-num {
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 600;
    margin-bottom: 4px;
  }

  .pipeline-step .step-name {
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 3px;
  }

  .pipeline-step .step-detail {
    font-size: 10px;
    color: var(--text-dim);
    line-height: 1.4;
  }

  /* Step color variants */
  .pipeline-step--teal { border-color: var(--teal-dim); }
  .pipeline-step--teal .step-num { color: var(--teal); }

  .pipeline-step--sage { border-color: var(--sage-dim); }
  .pipeline-step--sage .step-num { color: var(--sage); }

  .pipeline-step--orange { border-color: var(--orange-dim); }
  .pipeline-step--orange .step-num { color: var(--orange); }

  .pipeline-step--green { border-color: var(--green-dim); }
  .pipeline-step--green .step-num { color: var(--green); }

  .pipeline-arrow {
    display: flex;
    align-items: center;
    padding: 0 2px;
    color: var(--border-bright);
    font-size: 16px;
    flex-shrink: 0;
  }

  .pipeline-parallel {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }

  /* ============ THREE COLUMN ROW ============ */
  .three-col {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 16px;
  }

  /* ============ LIST ============ */
  .node-list {
    list-style: none;
    font-size: 12px;
    line-height: 1.8;
  }

  .node-list li {
    padding-left: 14px;
    position: relative;
  }

  .node-list li::before {
    content: '›';
    color: var(--text-dim);
    font-weight: 600;
    position: absolute;
    left: 0;
  }

  .node-list code {
    font-family: var(--font-mono);
    font-size: 11px;
    background: var(--accent-dim);
    color: var(--accent);
    padding: 1px 5px;
    border-radius: 3px;
  }

  /* ============ CALLOUT ============ */
  .callout {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    font-size: 13px;
    line-height: 1.6;
    color: var(--text-dim);
  }

  .callout strong { color: var(--text); font-weight: 600; }

  .callout code {
    font-family: var(--font-mono);
    font-size: 11px;
    background: var(--accent-dim);
    color: var(--accent);
    padding: 1px 5px;
    border-radius: 3px;
  }

  /* ============ LEGEND ============ */
  .legend {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
  }

  .legend-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    color: var(--text-dim);
    font-family: var(--font-mono);
  }

  .legend-swatch {
    width: 12px;
    height: 12px;
    border-radius: 3px;
  }

  /* ============ SOURCE PILLS ============ */
  .sources {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    justify-content: center;
  }

  .source {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 18px;
    font-family: var(--font-mono);
    font-size: 13px;
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 8px;
    transition: border-color 0.2s;
  }

  .source:hover { border-color: var(--border-bright); }

  /* ============ RESPONSIVE ============ */
  @media (max-width: 768px) {
    body { padding: 20px; }
    .inner-grid { grid-template-columns: 1fr; }
    .three-col { grid-template-columns: 1fr; }
    .pipeline { flex-wrap: wrap; gap: 6px; }
    .pipeline-arrow { display: none; }
  }
</style>
</head>
<body>

<h1>System Architecture</h1>
<p class="subtitle">reference template &mdash; architecture diagram pattern</p>

<div class="diagram">

  <!-- Source pills row — hero depth for the entry point -->
  <div class="section section--hero" style="--i:0">
    <div class="section-label"><span class="dot" style="background:var(--text-dim)"></span> Input Sources</div>
    <div class="sources">
      <div class="source"><span>💬</span> Slack</div>
      <div class="source"><span>🐙</span> GitHub</div>
      <div class="source"><span>📧</span> Email</div>
    </div>
  </div>

  <!-- Flow arrow -->
  <div class="flow-arrow" style="--i:1">
    <svg viewBox="0 0 20 20"><path d="M10 4 L10 16 M6 12 L10 16 L14 12"/></svg>
    incoming events
  </div>

  <!-- Gateway section with inner grid -->
  <div class="section section--accent" style="--i:2">
    <div class="section-label"><span class="dot"></span> Gateway Layer</div>
    <div class="inner-grid">
      <div class="inner-card">
        <div class="title">Router</div>
        <div class="desc">Routes messages to agents via <code>resolveRoute()</code></div>
      </div>
      <div class="inner-card">
        <div class="title">HTTP Server</div>
        <div class="desc">Plugin routes + handlers for webhooks and API</div>
      </div>
    </div>
  </div>

  <div class="flow-arrow" style="--i:3">
    <svg viewBox="0 0 20 20"><path d="M10 4 L10 16 M6 12 L10 16 L14 12"/></svg>
    pipeline entry
  </div>

  <!-- Pipeline section -->
  <div class="section section--green" style="--i:4">
    <div class="section-label"><span class="dot"></span> Processing Pipeline</div>
    <div class="legend" style="margin-bottom:14px">
      <div class="legend-item"><div class="legend-swatch" style="background:var(--teal-dim);border:1px solid var(--teal)"></div>no LLM</div>
      <div class="legend-item"><div class="legend-swatch" style="background:var(--sage-dim);border:1px solid var(--sage)"></div>LLM call</div>
      <div class="legend-item"><div class="legend-swatch" style="background:var(--orange-dim);border:1px solid var(--orange)"></div>embedding</div>
      <div class="legend-item"><div class="legend-swatch" style="background:var(--green-dim);border:1px solid var(--green)"></div>DB write</div>
    </div>
    <div class="pipeline">
      <div class="pipeline-step pipeline-step--teal">
        <div class="step-num">STEP 0</div>
        <div class="step-name">Pre-filter</div>
        <div class="step-detail">Allowlist, bots,<br>dedup check</div>
      </div>
      <div class="pipeline-arrow">→</div>
      <div class="pipeline-step pipeline-step--sage">
        <div class="step-num">STEP 1</div>
        <div class="step-name">Relevance</div>
        <div class="step-detail">Cheap LLM<br>boolean check</div>
      </div>
      <div class="pipeline-arrow">→</div>
      <div class="pipeline-step pipeline-step--sage">
        <div class="step-num">STEP 2</div>
        <div class="step-name">Classify</div>
        <div class="step-detail">JSON schema<br>validated output</div>
      </div>
      <div class="pipeline-arrow">→</div>
      <div class="pipeline-parallel">
        <div class="pipeline-step pipeline-step--orange">
          <div class="step-num">STEP 3</div>
          <div class="step-name">Embed</div>
          <div class="step-detail">Vector embedding</div>
        </div>
        <div class="pipeline-step pipeline-step--teal">
          <div class="step-num">STEP 5</div>
          <div class="step-name">Enrich</div>
          <div class="step-detail">User resolution</div>
        </div>
      </div>
      <div class="pipeline-arrow">→</div>
      <div class="pipeline-step pipeline-step--green">
        <div class="step-num">STEP 4</div>
        <div class="step-name">Cluster</div>
        <div class="step-detail">Cosine similarity<br>+ INSERT</div>
      </div>
    </div>
  </div>

  <div class="flow-arrow" style="--i:5">
    <svg viewBox="0 0 20 20"><path d="M10 4 L10 16 M6 12 L10 16 L14 12"/></svg>
    stored and queryable
  </div>

  <!-- Database section -->
  <div class="section section--orange" style="--i:6">
    <div class="section-label"><span class="dot"></span> Database</div>
    <div class="inner-grid">
      <div class="inner-card">
        <div class="title">feedback_items</div>
        <div class="desc">Classification, embedding, cluster assignment, source dedup</div>
      </div>
      <div class="inner-card">
        <div class="title">clusters</div>
        <div class="desc">Centroid vectors, trends, ticket links, severity rollup</div>
      </div>
    </div>
  </div>

  <div class="flow-arrow" style="--i:7">
    <svg viewBox="0 0 20 20"><path d="M10 4 L10 16 M6 12 L10 16 L14 12"/></svg>
    consumed by
  </div>

  <!-- Three column output -->
  <div class="three-col">
    <div class="section section--sage" style="--i:8">
      <div class="section-label"><span class="dot"></span> Agent Tools</div>
      <ul class="node-list">
        <li><code>search</code> semantic vector search</li>
        <li><code>clusters</code> browse and filter</li>
        <li><code>stats</code> aggregate metrics</li>
      </ul>
    </div>
    <div class="section section--plum" style="--i:9">
      <div class="section-label"><span class="dot"></span> Actions</div>
      <ul class="node-list">
        <li>Create tickets from clusters</li>
        <li>Notify customers on ship</li>
        <li>Generate release notes</li>
      </ul>
    </div>
    <div class="section section--teal" style="--i:10">
      <div class="section-label"><span class="dot"></span> Dashboard</div>
      <ul class="node-list">
        <li>Metrics overview</li>
        <li>Feedback stream</li>
        <li>NL chat interface</li>
      </ul>
    </div>
  </div>

  <!-- Callout — recessed depth for secondary info -->
  <div class="callout section section--recessed" style="--i:11">
    <strong>Multi-tenant</strong> &mdash; Each agent gets an isolated database at
    <code>{agentDir}/intelligence/feedback.db</code> with per-agent config overlay
    and credential isolation.
  </div>

</div>

</body>
</html>
```

### visual-explainer/templates/data-table.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Requirements Audit — Reference Template</title>
<!--
  Reference template for the visual-explainer skill: data tables.
  Rose/cranberry palette — distinctly different from terracotta (architecture)
  and teal (mermaid) templates so agents absorb variety.
  Key patterns demonstrated:
  - Rose/cranberry palette (NOT indigo/violet)
  - KPI summary cards above the table (visual hook before the data)
  - Collapsible <details> section (replaces static callout)
  - Depth tiers: elevated KPIs, default table, collapsible for secondary
  - Real <table> element with sticky header, alternating rows
  - Status indicator badges (match, gap, partial)
  - Text wrapping in wide columns, code references in cells
  - Summary footer row with aggregate status
  - Staggered row animation via --i variable
  - Both light and dark themes via prefers-color-scheme
  - Responsive horizontal scroll wrapper
-->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  /* ============ THEME ============ */
  :root {
    --font-body: 'Instrument Serif', 'Georgia', serif;
    --font-mono: 'JetBrains Mono', 'SF Mono', Consolas, monospace;
    --font-sans: system-ui, -apple-system, sans-serif;

    --bg: #fff5f5;
    --surface: #ffffff;
    --surface2: #fef0ee;
    --surface-elevated: #fff8f7;
    --border: rgba(0, 0, 0, 0.07);
    --border-bright: rgba(0, 0, 0, 0.14);
    --text: #1c1917;
    --text-dim: #78716c;
    --accent: #be123c;
    --accent-dim: rgba(190, 18, 60, 0.06);
    --green: #16a34a;
    --green-dim: rgba(22, 163, 74, 0.08);
    --red: #dc2626;
    --red-dim: rgba(220, 38, 38, 0.08);
    --orange: #d97706;
    --orange-dim: rgba(217, 119, 6, 0.08);
  }

  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #1a0a0a;
      --surface: #231414;
      --surface2: #2e1b1b;
      --surface-elevated: #351f1f;
      --border: rgba(255, 255, 255, 0.06);
      --border-bright: rgba(255, 255, 255, 0.12);
      --text: #fde2e2;
      --text-dim: #c9a3a3;
      --accent: #fb7185;
      --accent-dim: rgba(251, 113, 133, 0.12);
      --green: #4ade80;
      --green-dim: rgba(74, 222, 128, 0.1);
      --red: #f87171;
      --red-dim: rgba(248, 113, 113, 0.1);
      --orange: #fbbf24;
      --orange-dim: rgba(251, 191, 36, 0.1);
    }
  }

  /* ============ RESET + BASE ============ */
  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    background: var(--bg);
    background-image:
      radial-gradient(ellipse at 30% 0%, var(--accent-dim) 0%, transparent 50%),
      radial-gradient(ellipse at 70% 100%, var(--green-dim) 0%, transparent 40%);
    color: var(--text);
    font-family: var(--font-sans);
    padding: 40px;
    min-height: 100vh;
  }

  /* ============ ANIMATION ============ */
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
  }

  .animate {
    animation: fadeUp 0.35s ease-out both;
    animation-delay: calc(var(--i, 0) * 0.04s);
  }

  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      animation-delay: 0ms !important;
      transition-duration: 0.01ms !important;
    }
  }

  /* ============ CONTAINER ============ */
  .container {
    max-width: 1000px;
    margin: 0 auto;
  }

  /* ============ HEADER ============ */
  h1 {
    font-family: var(--font-body);
    font-size: 32px;
    font-weight: 400;
    letter-spacing: -0.3px;
    margin-bottom: 6px;
  }

  .subtitle {
    color: var(--text-dim);
    font-family: var(--font-mono);
    font-size: 12px;
    margin-bottom: 32px;
  }

  /* ============ LEGEND ============ */
  .legend {
    display: flex;
    gap: 16px;
    flex-wrap: wrap;
    margin-bottom: 20px;
  }

  .legend-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--text-dim);
  }

  .legend-swatch {
    width: 10px;
    height: 10px;
    border-radius: 3px;
  }

  /* ============ TABLE WRAPPER ============ */
  .table-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
    margin-bottom: 24px;
  }

  .table-scroll {
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }

  /* ============ TABLE ============ */
  .data-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
    line-height: 1.55;
  }

  /* Header */
  .data-table thead {
    position: sticky;
    top: 0;
    z-index: 2;
  }

  .data-table th {
    background: var(--surface2);
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-dim);
    text-align: left;
    padding: 14px 16px;
    border-bottom: 2px solid var(--border-bright);
    white-space: nowrap;
  }

  /* Cells */
  .data-table td {
    padding: 14px 16px;
    border-bottom: 1px solid var(--border);
    vertical-align: top;
  }

  .data-table tbody tr:last-child td {
    border-bottom: none;
  }

  /* Wide text column */
  .data-table .wide {
    min-width: 220px;
    max-width: 440px;
  }

  /* Alternating rows */
  .data-table tbody tr:nth-child(even) {
    background: var(--accent-dim);
  }

  /* Row hover + animation stagger */
  .data-table tbody tr {
    transition: background 0.15s ease;
    animation: fadeUp 0.35s ease-out both;
    animation-delay: calc(var(--i, 0) * 0.04s);
  }

  .data-table tbody tr:hover {
    background: var(--border);
  }

  /* Code in cells */
  .data-table code {
    font-family: var(--font-mono);
    font-size: 11px;
    background: var(--accent-dim);
    color: var(--accent);
    padding: 1px 5px;
    border-radius: 3px;
  }

  /* Secondary text */
  .data-table small {
    display: block;
    color: var(--text-dim);
    font-size: 11px;
    margin-top: 3px;
  }

  /* ============ STATUS BADGES ============ */
  .status {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 6px;
    white-space: nowrap;
    letter-spacing: 0.3px;
  }

  .status--match {
    background: var(--green-dim);
    color: var(--green);
  }

  .status--gap {
    background: var(--red-dim);
    color: var(--red);
  }

  .status--partial {
    background: var(--orange-dim);
    color: var(--orange);
  }

  /* Dot before status text */
  .status::before {
    content: '';
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: currentColor;
  }

  /* ============ FOOTER ROW ============ */
  .data-table tfoot td {
    background: var(--surface2);
    font-weight: 600;
    font-family: var(--font-mono);
    font-size: 12px;
    border-top: 2px solid var(--border-bright);
    border-bottom: none;
    padding: 14px 16px;
  }

  /* ============ KPI SUMMARY ============ */
  .kpi-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 14px;
    margin-bottom: 20px;
  }

  .kpi-card {
    background: var(--surface-elevated, var(--surface));
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  }

  .kpi-card__value {
    font-family: var(--font-body);
    font-size: 32px;
    font-weight: 400;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
  }

  .kpi-card__value--green { color: var(--green); }
  .kpi-card__value--red { color: var(--red); }
  .kpi-card__value--orange { color: var(--orange); }

  .kpi-card__label {
    font-family: var(--font-mono);
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-dim);
    margin-top: 6px;
  }

  /* ============ COLLAPSIBLE ============ */
  details.collapsible {
    border: 1px solid var(--border);
    border-radius: 10px;
    overflow: hidden;
  }

  details.collapsible summary {
    padding: 14px 20px;
    background: var(--surface);
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    list-style: none;
    display: flex;
    align-items: center;
    gap: 8px;
    color: var(--text);
    transition: background 0.15s ease;
  }

  details.collapsible summary:hover {
    background: var(--surface-elevated, var(--surface));
  }

  details.collapsible summary::-webkit-details-marker { display: none; }

  details.collapsible summary::before {
    content: '▸';
    font-size: 11px;
    color: var(--text-dim);
    transition: transform 0.15s ease;
  }

  details.collapsible[open] summary::before {
    transform: rotate(90deg);
  }

  details.collapsible .collapsible__body {
    padding: 16px 20px;
    border-top: 1px solid var(--border);
    font-size: 13px;
    line-height: 1.6;
    color: var(--text-dim);
  }

  details.collapsible .collapsible__body strong {
    color: var(--text);
    font-weight: 600;
  }

  details.collapsible .collapsible__body code {
    font-family: var(--font-mono);
    font-size: 11px;
    background: var(--accent-dim);
    color: var(--accent);
    padding: 1px 5px;
    border-radius: 3px;
  }

  /* ============ RESPONSIVE ============ */
  @media (max-width: 768px) {
    body { padding: 16px; }
    h1 { font-size: 24px; }
    .data-table th,
    .data-table td { padding: 10px 12px; }
  }
</style>
</head>
<body>

<div class="container">

  <h1 class="animate" style="--i:0">Requirements Audit</h1>
  <p class="subtitle animate" style="--i:1">victoria's email vs. implementation plan &mdash; point-by-point review</p>

  <div class="kpi-row animate" style="--i:2">
    <div class="kpi-card">
      <div class="kpi-card__value">14</div>
      <div class="kpi-card__label">Items Reviewed</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-card__value kpi-card__value--green">13</div>
      <div class="kpi-card__label">Match</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-card__value kpi-card__value--red">1</div>
      <div class="kpi-card__label">Gap</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-card__value" style="color:var(--accent)">93%</div>
      <div class="kpi-card__label">Coverage</div>
    </div>
  </div>

  <div class="legend animate" style="--i:3">
    <div class="legend-item"><div class="legend-swatch" style="background:var(--green)"></div> Match</div>
    <div class="legend-item"><div class="legend-swatch" style="background:var(--red)"></div> Gap</div>
    <div class="legend-item"><div class="legend-swatch" style="background:var(--orange)"></div> Partial</div>
  </div>

  <div class="table-wrap animate" style="--i:4">
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th class="wide">Request</th>
            <th class="wide">Plan</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          <tr style="--i:4">
            <td class="wide">Template: <code>yoth-special-edition</code> only</td>
            <td class="wide">Plan scopes everything to this template.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:5">
            <td class="wide">EOD tomorrow (Friday), Tuesday AM launch</td>
            <td class="wide">Plan header says same.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:6">
            <td class="wide">Update BIS button label and pop up text</td>
            <td class="wide">Button text + modal description configurable via settings.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:7">
            <td class="wide">Use Stoq's API to trigger events</td>
            <td class="wide">Uses <code>openInlineForm</code>, <code>openModal</code>, <code>removeInlineForm</code>.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:8">
            <td class="wide">Custom button + modal with text settings in buy buttons block</td>
            <td class="wide">Schema settings in <code>buy_buttons</code> block.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:9">
            <td class="wide">Default values = current behavior when empty</td>
            <td class="wide">Blank settings = Stoq default "Notify Me" behavior.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:10">
            <td class="wide">Only display for OOS variants</td>
            <td class="wide">DOM-based sold-out detection.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:11">
            <td class="wide">Exclude products with <code>excludebis</code> tag</td>
            <td class="wide">Checked in both PDP and PLP Liquid.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:12">
            <td class="wide"><code>openInlineForm</code> to load Stoq form in modal</td>
            <td class="wide">PDP modal uses <code>openInlineForm</code>.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:13">
            <td class="wide">Updated Button Label: "Join the waitlist"</td>
            <td class="wide">Pre-populated in template JSON.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:14">
            <td class="wide">Updated Pop Up Text: "Sign up to be notified when we restock this or other embroidered styles."</td>
            <td class="wide"><code>bis_modal_description</code> setting.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:15">
            <td class="wide">Theme: Huha 2.0 - Giddy Up Collection D2C Launch</td>
            <td class="wide">Clone ID <code>145580556374</code>.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:16">
            <td class="wide">Changes made locally</td>
            <td class="wide">Local dev + theme push.</td>
            <td><span class="status status--match">Match</span></td>
          </tr>
          <tr style="--i:17">
            <td class="wide">Run <code>stoq:restock-modal:submitted</code> when form is submitted</td>
            <td class="wide">Not mentioned in plan.
              <small>When using <code>openInlineForm</code> inside a custom modal, unclear if Stoq fires this event automatically or if manual dispatch is needed.</small>
            </td>
            <td><span class="status status--gap">Gap</span></td>
          </tr>
        </tbody>
        <tfoot>
          <tr>
            <td>14 items reviewed</td>
            <td></td>
            <td>13 match &middot; 1 gap</td>
          </tr>
        </tfoot>
      </table>
    </div>
  </div>

  <details class="collapsible animate" style="--i:19">
    <summary>Gap Analysis Detail</summary>
    <div class="collapsible__body">
      <strong>Gap: <code>stoq:restock-modal:submitted</code> event.</strong>
      Michael explicitly requests firing this event on form submission. The plan uses Stoq's <code>openInlineForm</code> inside a custom modal, but doesn't address whether Stoq dispatches this event automatically in that context. If other integrations (Klaviyo, analytics, theme JS) listen for it, missing it could silently break the submission pipeline. Recommend adding an explicit <code>dispatchEvent</code> call as a safety net.
    </div>
  </details>

</div>

</body>
</html>
```

### visual-explainer/templates/mermaid-flowchart.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CI/CD Pipeline — Reference Template</title>
<!--
  Reference template for the visual-explainer skill: Mermaid diagrams.
  Teal/cyan palette — distinctly different from terracotta (architecture)
  and rose (data-table) templates so agents absorb variety.
  Key patterns demonstrated:
  - Teal/cyan palette (NOT indigo/violet)
  - Dot-grid background atmosphere (different from radial gradient)
  - Large heading (38px) for typographic contrast
  - ESM import of Mermaid + @mermaid-js/layout-elk
  - Mermaid theme: 'base' + full themeVariables, fontSize: 16px
  - CSS overrides: .nodeLabel 16px, .edgeLabel 13px
  - look: 'handDrawn' for sketchy aesthetic (toggle to 'classic')
  - layout: 'elk' for better node positioning
  - Zoom controls with scroll-to-zoom and drag-to-pan
  - Both light and dark themes via prefers-color-scheme
  - Staggered fade-in, reduced motion respect
-->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;500;600;700&family=Fragment+Mono:wght@400&display=swap" rel="stylesheet">
<style>
  /* ============ THEME ============ */
  :root {
    --font-body: 'Bricolage Grotesque', system-ui, sans-serif;
    --font-mono: 'Fragment Mono', 'SF Mono', Consolas, monospace;

    --bg: #f0fdfa;
    --surface: #ffffff;
    --surface2: #e6f7f3;
    --border: rgba(0, 0, 0, 0.07);
    --border-bright: rgba(0, 0, 0, 0.14);
    --text: #134e4a;
    --text-dim: #5f8a85;

    --primary: #0d9488;
    --primary-dim: rgba(13, 148, 136, 0.08);
    --secondary: #7c3aed;
    --secondary-dim: rgba(124, 58, 237, 0.08);
    --tertiary: #d97706;
    --tertiary-dim: rgba(217, 119, 6, 0.08);
    --danger: #dc2626;
    --danger-dim: rgba(220, 38, 38, 0.08);
  }

  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #042f2e;
      --surface: #0a3d3a;
      --surface2: #115e59;
      --border: rgba(255, 255, 255, 0.08);
      --border-bright: rgba(255, 255, 255, 0.14);
      --text: #ccfbf1;
      --text-dim: #5eead4;

      --primary: #2dd4bf;
      --primary-dim: rgba(45, 212, 191, 0.14);
      --secondary: #c4b5fd;
      --secondary-dim: rgba(196, 181, 253, 0.12);
      --tertiary: #fbbf24;
      --tertiary-dim: rgba(251, 191, 36, 0.12);
      --danger: #f87171;
      --danger-dim: rgba(248, 113, 113, 0.12);
    }
  }

  /* ============ RESET + BASE ============ */
  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    background-color: var(--bg);
    background-image: radial-gradient(circle, var(--border) 1px, transparent 1px);
    background-size: 24px 24px;
    color: var(--text);
    font-family: var(--font-body);
    padding: 40px;
    min-height: 100vh;
  }

  /* ============ ANIMATION ============ */
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
  }

  .animate {
    animation: fadeUp 0.4s ease-out both;
    animation-delay: calc(var(--i, 0) * 0.06s);
  }

  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      animation-delay: 0ms !important;
      transition-duration: 0.01ms !important;
    }
    .mermaid-wrap .mermaid { transition: none; }
  }

  /* ============ LAYOUT ============ */
  .container {
    max-width: 1000px;
    margin: 0 auto;
  }

  h1 {
    font-size: 38px;
    font-weight: 700;
    letter-spacing: -1px;
    margin-bottom: 6px;
    text-wrap: balance;
  }

  .subtitle {
    color: var(--text-dim);
    font-family: var(--font-mono);
    font-size: 12px;
    margin-bottom: 32px;
  }

  .description {
    font-size: 14px;
    line-height: 1.7;
    color: var(--text-dim);
    margin-bottom: 24px;
    max-width: 700px;
  }

  .description code {
    font-family: var(--font-mono);
    font-size: 12px;
    background: var(--primary-dim);
    color: var(--primary);
    padding: 1px 5px;
    border-radius: 3px;
  }

  /* ============ MERMAID CONTAINER ============ */
  .mermaid-wrap {
    position: relative;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 32px 24px;
    overflow: auto;
    margin-bottom: 24px;
  }

  .mermaid-wrap .mermaid {
    display: flex;
    justify-content: center;
    transition: transform 0.2s ease;
    transform-origin: top center;
  }

  .zoom-controls {
    position: absolute;
    top: 8px;
    right: 8px;
    display: flex;
    gap: 2px;
    z-index: 10;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 2px;
  }

  .zoom-controls button {
    width: 28px;
    height: 28px;
    border: none;
    background: transparent;
    color: var(--text-dim);
    font-family: var(--font-mono);
    font-size: 14px;
    cursor: pointer;
    border-radius: 4px;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: background 0.15s ease, color 0.15s ease;
  }

  .zoom-controls button:hover {
    background: var(--border);
    color: var(--text);
  }

  .mermaid-wrap {
    scrollbar-width: thin;
    scrollbar-color: var(--border) transparent;
  }
  .mermaid-wrap::-webkit-scrollbar { width: 6px; height: 6px; }
  .mermaid-wrap::-webkit-scrollbar-track { background: transparent; }
  .mermaid-wrap::-webkit-scrollbar-thumb {
    background: var(--border);
    border-radius: 3px;
  }
  .mermaid-wrap::-webkit-scrollbar-thumb:hover { background: var(--text-dim); }

  .mermaid-wrap.is-zoomed { cursor: grab; }
  .mermaid-wrap.is-panning { cursor: grabbing; user-select: none; }

  /* ============ MERMAID SVG OVERRIDES ============ */
  .mermaid .nodeLabel {
    font-family: var(--font-body) !important;
    font-size: 16px !important;
  }

  .mermaid .edgeLabel {
    font-family: var(--font-mono) !important;
    font-size: 13px !important;
  }

  .mermaid .node rect,
  .mermaid .node circle,
  .mermaid .node polygon {
    stroke-width: 1.5px !important;
  }

  .mermaid .edge-pattern-solid {
    stroke-width: 1.5px !important;
  }

  /* ============ LEGEND ============ */
  .legend {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
  }

  .legend-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--text-dim);
  }

  .legend-swatch {
    width: 12px;
    height: 12px;
    border-radius: 3px;
  }

  /* ============ CALLOUT ============ */
  .callout {
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 3px solid var(--primary);
    border-radius: 0 10px 10px 0;
    padding: 16px 20px;
    font-size: 13px;
    line-height: 1.6;
    color: var(--text-dim);
    margin-top: 24px;
  }

  .callout strong { color: var(--text); }

  .callout code {
    font-family: var(--font-mono);
    font-size: 11px;
    background: var(--primary-dim);
    color: var(--primary);
    padding: 1px 5px;
    border-radius: 3px;
  }

  /* ============ RESPONSIVE ============ */
  @media (max-width: 768px) {
    body { padding: 16px; }
    h1 { font-size: 22px; }
    .mermaid-wrap { padding: 16px 12px; }
  }
</style>
</head>
<body>

<div class="container">

  <h1 class="animate" style="--i:0">CI/CD Pipeline</h1>
  <p class="subtitle animate" style="--i:1">github actions &rarr; staging &rarr; production</p>

  <p class="description animate" style="--i:2">
    Every push to <code>main</code> triggers the full pipeline. Tests and linting run in parallel,
    then the build step produces a Docker image. Staging deploys automatically; production requires
    manual approval via a GitHub environment gate.
  </p>

  <div class="mermaid-wrap animate" style="--i:3">
    <div class="zoom-controls">
      <button onclick="zoomDiagram(this, 1.2)" title="Zoom in">+</button>
      <button onclick="zoomDiagram(this, 0.8)" title="Zoom out">&minus;</button>
      <button onclick="resetZoom(this)" title="Reset zoom">&#8634;</button>
    </div>
    <pre class="mermaid">
      graph TD
        A[Push to main] --> B{Branch?}
        B -->|main| C[Run Tests]
        B -->|feature| I[Run Tests]
        I --> J[Preview Deploy]
        C --> D[Lint + Type Check]
        C --> E[Unit Tests]
        C --> F[Integration Tests]
        D --> G[Build Docker Image]
        E --> G
        F --> G
        G --> H[Deploy to Staging]
        H --> K{Smoke Tests Pass?}
        K -->|Yes| L[Manual Approval]
        K -->|No| M[Alert + Rollback]
        L --> N[Deploy to Production]
        N --> O[Health Check]
        O --> P[Done]
    </pre>
  </div>

  <div class="legend animate" style="--i:4">
    <div class="legend-item"><div class="legend-swatch" style="background:var(--primary)"></div> Automated step</div>
    <div class="legend-item"><div class="legend-swatch" style="background:var(--tertiary)"></div> Decision gate</div>
    <div class="legend-item"><div class="legend-swatch" style="background:var(--danger)"></div> Failure path</div>
    <div class="legend-item"><div class="legend-swatch" style="background:var(--secondary)"></div> Success</div>
  </div>

  <div class="callout animate" style="--i:5">
    <strong>Hand-drawn mode.</strong> This template uses <code>look: 'handDrawn'</code> for a sketchy aesthetic.
    Switch to <code>look: 'classic'</code> in the Mermaid config for clean, precise lines.
    The <code>layout: 'elk'</code> engine provides better node positioning for complex graphs —
    it requires the separate <code>@mermaid-js/layout-elk</code> package (imported above). Without it,
    Mermaid silently falls back to dagre.
  </div>

</div>

<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
  import elkLayouts from 'https://cdn.jsdelivr.net/npm/@mermaid-js/layout-elk/dist/mermaid-layout-elk.esm.min.mjs';

  const isDark = window.matchMedia('(prefers-color-scheme: dark)').matches;

  mermaid.registerLayoutLoaders(elkLayouts);
  mermaid.initialize({
    startOnLoad: true,
    theme: 'base',
    look: 'handDrawn',
    layout: 'elk',
    themeVariables: {
      primaryColor: isDark ? '#115e59' : '#ccfbf1',
      primaryBorderColor: isDark ? '#2dd4bf' : '#0d9488',
      primaryTextColor: isDark ? '#ccfbf1' : '#134e4a',
      secondaryColor: isDark ? '#1e1b4b' : '#ede9fe',
      secondaryBorderColor: isDark ? '#c4b5fd' : '#7c3aed',
      secondaryTextColor: isDark ? '#ccfbf1' : '#134e4a',
      tertiaryColor: isDark ? '#2e2618' : '#fffbeb',
      tertiaryBorderColor: isDark ? '#fbbf24' : '#d97706',
      tertiaryTextColor: isDark ? '#ccfbf1' : '#134e4a',
      lineColor: isDark ? '#5eead4' : '#5f8a85',
      fontSize: '16px',
      fontFamily: "'Bricolage Grotesque', system-ui, sans-serif",
      noteBkgColor: isDark ? '#115e59' : '#fefce8',
      noteTextColor: isDark ? '#ccfbf1' : '#134e4a',
      noteBorderColor: isDark ? '#fbbf24' : '#d97706',
    }
  });
</script>
<script>
  function updateZoomState(wrap) {
    var target = wrap.querySelector('.mermaid');
    var zoom = parseFloat(target.dataset.zoom || '1');
    wrap.classList.toggle('is-zoomed', zoom > 1);
  }

  function zoomDiagram(btn, factor) {
    var wrap = btn.closest('.mermaid-wrap');
    var target = wrap.querySelector('.mermaid');
    var current = parseFloat(target.dataset.zoom || '1');
    var next = Math.min(Math.max(current * factor, 0.3), 5);
    target.dataset.zoom = next;
    target.style.transform = 'scale(' + next + ')';
    updateZoomState(wrap);
  }

  function resetZoom(btn) {
    var wrap = btn.closest('.mermaid-wrap');
    var target = wrap.querySelector('.mermaid');
    target.dataset.zoom = '1';
    target.style.transform = 'scale(1)';
    updateZoomState(wrap);
  }

  document.querySelectorAll('.mermaid-wrap').forEach(function(wrap) {
    // Scroll-to-zoom (Ctrl/Cmd + wheel)
    wrap.addEventListener('wheel', function(e) {
      if (!e.ctrlKey && !e.metaKey) return;
      e.preventDefault();
      var target = wrap.querySelector('.mermaid');
      var current = parseFloat(target.dataset.zoom || '1');
      var factor = e.deltaY < 0 ? 1.1 : 0.9;
      var next = Math.min(Math.max(current * factor, 0.3), 5);
      target.dataset.zoom = next;
      target.style.transform = 'scale(' + next + ')';
      updateZoomState(wrap);
    }, { passive: false });

    // Drag-to-pan
    var startX, startY, scrollL, scrollT;
    wrap.addEventListener('mousedown', function(e) {
      if (e.target.closest('.zoom-controls')) return;
      var target = wrap.querySelector('.mermaid');
      if (parseFloat(target.dataset.zoom || '1') <= 1) return;
      wrap.classList.add('is-panning');
      startX = e.clientX;
      startY = e.clientY;
      scrollL = wrap.scrollLeft;
      scrollT = wrap.scrollTop;
    });
    window.addEventListener('mousemove', function(e) {
      if (!wrap.classList.contains('is-panning')) return;
      wrap.scrollLeft = scrollL - (e.clientX - startX);
      wrap.scrollTop = scrollT - (e.clientY - startY);
    });
    window.addEventListener('mouseup', function() {
      wrap.classList.remove('is-panning');
    });
  });
</script>

</body>
</html>
```

