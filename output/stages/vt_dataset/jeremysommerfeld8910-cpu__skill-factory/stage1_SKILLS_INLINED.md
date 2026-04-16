---
name: skill-factory
description: "Create, evaluate, improve, benchmark, and publish OpenClaw skills. Use when building a new skill from scratch, iterating on an existing skill, running evals to measure quality, comparing skill versions, or analyzing patterns across installed skills to synthesize new ones. Triggers on: 'create a skill', 'build a skill', 'make a skill', 'eval this skill', 'improve this skill', 'benchmark skill versions', 'analyze skill patterns', 'synthesize skill from patterns', 'package skill', 'publish skill'."
---

# Skill Creator

Build, refine, and publish OpenClaw skills. Supports six modes.

## Modes at a Glance

| Mode | When to Use | Output |
|------|-------------|--------|
| **Create** | New skill from scratch | `<name>/SKILL.md` + resources |
| **Eval** | Measure skill quality | Run report + pass/fail |
| **Improve** | Iterate an existing skill | New version with changelog |
| **Benchmark** | Compare two skill versions | Winner + delta analysis |
| **Analyze** | Extract reusable patterns | `patterns.md` report |
| **Synthesize** | Build skill from patterns | Scaffolded `SKILL.md` |

---

## Mode 1: Create

Build a skill from scratch in 6 steps.

### Step 1 — Understand
Clarify before writing a single line:
- What does this skill do that no existing skill does?
- Who triggers it and when? (the `description` field drives triggering)
- What CLI tools, APIs, or files does it need?
- What's the output format?

Run `scripts/analyze_patterns.py --query "<skill concept>"` to see if relevant patterns already exist.

### Step 2 — Plan
Write a one-paragraph spec covering: trigger conditions, happy path, error cases, output format. Confirm with user if uncertain.

### Step 3 — Init

Scripts are bundled in `scripts/` — no external path needed:

```bash
# From your workspace skills directory:
python3 $(openclaw skills info skill-creator --json 2>/dev/null | python3 -c "import json,sys; print(json.load(sys.stdin).get('path',''))")/scripts/init_skill.py \
  <skill-name> \
  --path ~/.openclaw/workspace/skills/ \
  --resources scripts,references \
  --examples
```

Or locate the skill dir and use relative path:
```bash
SKILL_DIR=$(dirname $(find ~/.openclaw/workspace/skills ~/.nvm -name "init_skill.py" 2>/dev/null | head -1))
python3 "$SKILL_DIR/init_skill.py" <skill-name> --path ~/.openclaw/workspace/skills/ --resources scripts,references
```

This creates:
```
<skill-name>/
  SKILL.md          # Edit this
  scripts/          # Helper scripts
  references/       # Reference docs, cheat sheets
  _meta.json        # Auto-populated on publish
```

### Step 4 — Write SKILL.md

**Frontmatter rules:**
```yaml
---
name: my-skill-name          # lowercase-hyphen, max 64 chars
description: "One sentence: what it does AND when to use it. Include trigger phrases."
---
```

**Body structure:**
```markdown
# Skill Title

Brief one-liner.

## Quick Start
[Most common usage — 3-5 lines max]

## Commands / Recipes
[Concrete examples with real output]

## Reference
[Full option tables, edge cases, advanced usage]
```

**Progressive disclosure rules:**
- Frontmatter: always loaded (~100 words) — make it count
- Body: loaded on trigger (<500 lines) — stay under limit
- Bundled resources: loaded on demand — put verbosity here

### Step 5 — Package
```bash
# package_skill.py is bundled in this skill's scripts/ directory:
SKILL_SCRIPTS="$(dirname "$(find ~/.openclaw/workspace/skills/skill-creator ~/.nvm -name "package_skill.py" 2>/dev/null | head -1)")"
python3 "$SKILL_SCRIPTS/package_skill.py" ~/.openclaw/workspace/skills/<skill-name>
```
Validates structure, outputs `<skill-name>.skill` zip.

### Step 6 — Iterate
Run evals (Mode 2) → identify failures → update SKILL.md → re-package → repeat.

---

## Mode 2: Eval

Measure skill quality against defined expectations.

### Setup
Create `evals/evals.json`:
```json
[
  {
    "id": "basic-create",
    "prompt": "Create a skill that sends a Slack message",
    "expected_output": "SKILL.md with slack-notifier name and working command",
    "assertions": [
      "contains SKILL.md frontmatter with name and description",
      "contains at least one bash command example",
      "description includes trigger phrases"
    ]
  }
]
```

### Eval Run
For each eval case:
1. Execute the prompt using current skill
2. Grade against `assertions` (pass/fail per assertion)
3. Log result to `evals/runs/<timestamp>.json`

### Run Report Format
```json
{
  "skill": "skill-creator",
  "version": "1.0.0",
  "timestamp": "2026-02-22T03:00:00Z",
  "pass_rate": 0.85,
  "cases": [
    { "id": "basic-create", "passed": true, "assertions_passed": 3, "assertions_total": 3 }
  ]
}
```

---

## Mode 3: Improve

Iterate on an existing skill using eval feedback.

### Improvement Loop
```
1. Run evals → identify failing assertions
2. Read current SKILL.md
3. Draft changes targeting failures
4. Write new version (increment semver in _meta.json)
5. Re-run evals → confirm pass rate improved
6. Update history.json
```

### history.json
Track all versions at `evals/history.json`:
```json
[
  {
    "version": "1.0.0",
    "parent": null,
    "expectation_pass_rate": 0.70,
    "is_current_best": false,
    "notes": "Initial version"
  },
  {
    "version": "1.1.0",
    "parent": "1.0.0",
    "expectation_pass_rate": 0.85,
    "is_current_best": true,
    "notes": "Improved trigger description, added Synthesize mode"
  }
]
```

---

## Mode 4: Benchmark

Blind A/B comparison of two skill versions.

### Process
1. Run identical eval suite against version A and version B
2. Collect raw outputs without labels
3. Compare blind (no version labels) → pick winner per case
4. Reveal versions, compute delta
5. Recommend: keep A, adopt B, or cherry-pick specific cases

### Benchmark Output
```
Version A: 1.0.0  pass_rate=0.70
Version B: 1.1.0  pass_rate=0.85
Delta: +0.15 (B wins)
Regressions: 0
Recommendation: Adopt B
```

---

## Mode 5: Analyze Patterns

Scan installed skills to extract reusable building blocks.

```bash
python3 ~/.openclaw/workspace/skills/skill-creator/scripts/analyze_patterns.py \
  --scan-dirs ~/.openclaw/workspace/skills/,~/.nvm/versions/node/v22.22.0/lib/node_modules/openclaw/skills/ \
  --output ~/.openclaw/workspace/skills/skill-creator/references/patterns.md
```

What it extracts:
- **Trigger phrases** — common description keywords that activate skills
- **Tool patterns** — CLI tools, APIs, Docker patterns used across skills
- **Output formats** — JSON schemas, markdown templates, log formats
- **Structural patterns** — how skills organize commands/recipes
- **Error handling patterns** — retry logic, circuit breakers, fallbacks

See `references/patterns.md` for the current extracted pattern library.

---

## Mode 6: Synthesize from Patterns

Build a new skill scaffold by combining patterns from the library.

### Usage
When asked to create a skill in a domain that resembles existing skills:

1. Run `Analyze Patterns` first
2. Query `references/patterns.md` for relevant patterns
3. Compose a SKILL.md that combines:
   - Best trigger phrases from similar skills
   - Relevant tool/API patterns
   - Appropriate output format
   - Error handling from most robust similar skill

### Example
"Create a skill for Twitter scraping":
- Pull trigger phrases from `reddit-scraper`
- Pull CDP/browser patterns from `fast-browser-use`
- Pull output format (JSON array) from `crypto-market-data`
- Synthesize into `twitter-scraper/SKILL.md`

---

## Skill Anatomy Quick Reference

```
<skill-name>/
  SKILL.md           # Required: frontmatter + body
  scripts/           # Helper Python/bash scripts
  references/        # Cheat sheets, API docs, schemas
  assets/            # Images, templates
  evals/
    evals.json       # Test cases
    runs/            # Eval run results
    history.json     # Version history
  _meta.json         # Publishing metadata
```

**_meta.json template:**
```json
{
  "ownerId": "",
  "slug": "skill-name",
  "version": "1.0.0",
  "publishedAt": null
}
```

---

## Publishing to OpenClaw Community

Registry: **clawhub.com** — use the `clawhub` CLI (already installed).

```bash
# 1. Login (opens browser once)
clawhub login

# 2. Publish directly from skill folder — no .skill zip needed
clawhub publish ~/.openclaw/workspace/skills/<skill-name> \
  --version 1.0.0 \
  --changelog "Initial release"

# 3. Or sync all workspace skills at once:
clawhub sync --workdir ~/.openclaw/workspace --dir skills
```

1. Ensure `_meta.json` has correct `slug` and `version`
2. Run full eval suite — pass rate must be ≥ 0.80
3. `clawhub login` (one-time browser auth)
4. `clawhub publish <skill-folder>`
5. Verify at clawhub.com/skills/<slug>

**Quality bar for publishing:**
- [ ] Description triggers correctly (test with 3+ natural phrasings)
- [ ] At least 3 concrete command examples with real output
- [ ] Error cases documented
- [ ] Eval pass rate ≥ 0.80
- [ ] `_meta.json` complete

## [Additional Markdown]

### references/patterns.md

# OpenClaw Skill Patterns

_Scanned 64 skills._

## Skills Inventory

| Skill | Tools | Examples | Error Handling |
|-------|-------|----------|----------------|
| 1password | openclaw, tmux | 1 | — |
| Crypto & Stock Market Data (Node.js) | node, npm, openclaw | 7 | — |
| Webhook | — | 0 | retry, timeout |
| apple-notes | openclaw | 0 | — |
| apple-reminders | openclaw | 0 | — |
| automation-workflows | — | 0 | — |
| bear-notes | openclaw | 5 | timeout |
| blogwatcher | openclaw | 0 | — |
| blucli | openclaw | 0 | — |
| bluebubbles | openclaw | 0 | — |
| camsnap | openclaw | 0 | — |
| canvas | curl, jq, node, openclaw | 4 | — |
| clawhub | node, npm, openclaw | 7 | — |
| coding-agent | gh, git, npm, openclaw | 11 | timeout |
| cron-mastery | openclaw | 0 | timeout |
| crypto-trading-bot | node, python | 0 | — |
| day-trading-investor-pro | — | 0 | — |
| discord | openclaw | 0 | — |
| eightctl | openclaw | 0 | — |
| elite-longterm-memory | git, npm, openclaw, python3 | 11 | — |
| fast-browser-use | fast-browser-use, node | 8 | — |
| food-order | openclaw | 0 | — |
| gemini | openclaw | 0 | — |
| gifgrep | jq, openclaw | 0 | — |
| github | gh, git, jq, openclaw | 6 | — |
| gog | gog, openclaw | 2 | — |
| goplaces | openclaw | 0 | — |
| healthcheck | npm, openclaw | 0 | — |
| himalaya | openclaw | 26 | — |
| imsg | openclaw | 4 | — |
| mcporter | node, openclaw | 0 | — |
| model-usage | openclaw, python | 2 | — |
| nano-banana-pro | openclaw | 3 | — |
| nano-pdf | openclaw | 1 | retry |
| notion | curl, openclaw | 10 | — |
| obsidian | openclaw | 0 | — |
| openai-image-gen | openclaw, python, python3 | 2 | — |
| openai-whisper | openclaw | 0 | — |
| openai-whisper-api | curl, openclaw | 2 | — |
| openhue | openclaw | 0 | — |
| oracle | git, node, npx, openclaw | 0 | fallback, timeout |
| ordercli | openclaw | 0 | — |
| peekaboo | openclaw, screen | 9 | retry, timeout |
| realtime-crypto-price-api | npm, npx | 2 | — |
| reddit | docker, python3 | 4 | — |
| sag | openclaw | 1 | — |
| session-logs | jq, openclaw | 10 | — |
| sherpa-onnx-tts | node, openclaw | 2 | — |
| skill-creator | docker, fast-browser-use, node, openclaw | 3 | retry, circuit breaker |
| skill-creator | gh, python | 4 | — |
| slack | openclaw | 0 | — |
| songsee | openclaw | 0 | — |
| sonoscli | openclaw | 0 | — |
| spotify-player | openclaw | 0 | fallback |
| startclaw-optimizer | npm, openclaw, python3 | 2 | retry, circuit breaker |
| strategic-research-engine | — | 0 | — |
| summarize | openclaw | 2 | fallback |
| things-mac | openclaw | 0 | — |
| tmux | git, openclaw, python, python3 | 4 | timeout |
| trello | curl, jq, openclaw | 9 | — |
| video-frames | openclaw | 2 | — |
| voice-call | openclaw | 1 | fallback |
| wacli | openclaw | 0 | — |
| weather | curl, openclaw | 4 | fallback |

## Tool Usage Patterns

**openclaw** — used in: elite-longterm-memory, startclaw-optimizer, Crypto & Stock Market Data (Node.js), cron-mastery, skill-creator, github, ordercli, oracle, camsnap, songsee, tmux, food-order, obsidian, 1password, bear-notes, nano-pdf, goplaces, session-logs, sag, openai-whisper-api, nano-banana-pro, slack, video-frames, sonoscli, blogwatcher, coding-agent, mcporter, himalaya, blucli, clawhub, model-usage, gemini, spotify-player, weather, apple-reminders, openhue, openai-whisper, eightctl, discord, voice-call, gifgrep, trello, peekaboo, bluebubbles, summarize, gog, openai-image-gen, imsg, apple-notes, healthcheck, canvas, notion, things-mac, sherpa-onnx-tts, wacli
**node** — used in: crypto-trading-bot, fast-browser-use, Crypto & Stock Market Data (Node.js), skill-creator, oracle, mcporter, clawhub, canvas, sherpa-onnx-tts
**npm** — used in: realtime-crypto-price-api, elite-longterm-memory, startclaw-optimizer, Crypto & Stock Market Data (Node.js), coding-agent, clawhub, healthcheck
**python** — used in: crypto-trading-bot, skill-creator, tmux, model-usage, openai-image-gen, skill-creator
**python3** — used in: reddit, elite-longterm-memory, startclaw-optimizer, skill-creator, tmux, openai-image-gen
**git** — used in: elite-longterm-memory, github, oracle, tmux, coding-agent
**jq** — used in: github, session-logs, gifgrep, trello, canvas
**curl** — used in: openai-whisper-api, weather, trello, canvas, notion
**gh** — used in: github, coding-agent, skill-creator
**npx** — used in: realtime-crypto-price-api, oracle
**docker** — used in: reddit, skill-creator
**fast-browser-use** — used in: fast-browser-use, skill-creator
**tmux** — used in: tmux, 1password
**screen** — used in: peekaboo, canvas
**gog** — used in: gog

## Output Formats

- `json` — 38 skills
- `log` — 29 skills
- `table` — 10 skills
- `markdown` — 8 skills
- `yaml` — 6 skills

## Error Handling Patterns

- **timeout** — 8 skills
- **fallback** — 6 skills
- **retry** — 5 skills
- **backoff** — 2 skills
- **circuit breaker** — 2 skills

## Trigger Phrase Vocabulary

Common description patterns from existing skills:

- [reddit] `Clawdbot needs to browse Reddit content - read posts from subreddits`
- [reddit] `Read and search Reddit posts via web scraping of old.reddit.com. Use when Clawdbot needs to browse R`
- [fast-browser-use] `you need speed`
- [fast-browser-use] `High-performance browser automation for heavy scraping, multi-tab management, and precise DOM extrac`
- [elite-longterm-memory] `author: NextFrontierBuilds keywords: [memory, ai-agent, ai-coding, long-term-memory, vector-search, `
- [elite-longterm-memory] `Ultimate AI agent memory system for Cursor, Claude, ChatGPT & Copilot. WAL protocol + vector search `
- [startclaw-optimizer] `Master optimization system. Routes Haiku vs Sonnet by task complexity, monitors context size, warns `
- [skill-creator] `building a new skill from scratch`
- [skill-creator] `create a skill`
- [skill-creator] `build a skill`
- [skill-creator] `make a skill`
- [skill-creator] `eval this skill`
- [skill-creator] `improve this skill`
- [skill-creator] `benchmark skill versions`
- [skill-creator] `analyze skill patterns`
- [skill-creator] `synthesize skill from patterns`
- [skill-creator] `package skill`
- [skill-creator] `publish skill`
- [skill-creator] `Create, evaluate, improve, benchmark, and publish OpenClaw skills. Use when building a new skill fro`
- [github] `metadata:   {`
- [github] `:       {`
- [github] `:           [             {`
- [github] `,             },             {`
- [github] `Interact with GitHub using the `gh` CLI. Use `gh issue`, `gh pr`, `gh run`, and `gh api` for issues,`
- [himalaya] `homepage: https://github.com/pimalaya/himalaya metadata:   {`
- [himalaya] `CLI to manage emails via IMAP/SMTP. Use `himalaya` to list, read, write, reply, forward, search, and`
- [discord] `metadata: {`
- [discord] `] } } } allowed-tools: [`
- [discord] `Discord ops via the message tool (channel=discord)." metadata: { "openclaw": { "emoji": "🎮", "requir`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeremysommerfeld8910-cpu",
  "slug": "skill-factory",
  "displayName": "Skill Factory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771805255535,
    "commit": "https://github.com/openclaw/skills/commit/a517799c378f15eef9f210886560f82cd9c1c892"
  },
  "history": []
}
```

### evals/evals.json

```json
[
  {
    "id": "create-basic",
    "prompt": "Create a skill that monitors disk usage and alerts when over 80%",
    "expected_output": "SKILL.md with name, description, working bash command for disk check",
    "assertions": [
      "frontmatter contains name field",
      "frontmatter contains description field",
      "description includes trigger phrases like 'disk' or 'monitor'",
      "body contains at least one bash code block",
      "body is under 500 lines"
    ]
  },
  {
    "id": "create-api-skill",
    "prompt": "Create a skill that queries the CoinGecko API for crypto prices",
    "expected_output": "SKILL.md with curl or python examples, JSON output format",
    "assertions": [
      "frontmatter name is lowercase-hyphen-case",
      "description says when to use the skill",
      "code example uses curl or python",
      "output format documented"
    ]
  },
  {
    "id": "trigger-description",
    "prompt": "I want to build a skill. What makes a good description field?",
    "expected_output": "Explanation covering: what it does + when to use it + trigger phrases",
    "assertions": [
      "mentions trigger phrases",
      "mentions 'use when' or equivalent",
      "provides example description"
    ]
  },
  {
    "id": "eval-mode",
    "prompt": "Eval this skill: (provides a SKILL.md). Is the description triggering correctly?",
    "expected_output": "Pass/fail analysis of trigger phrases with recommendations",
    "assertions": [
      "checks description for trigger phrases",
      "provides specific improvement suggestions",
      "structured as pass/fail"
    ]
  },
  {
    "id": "pattern-analyze",
    "prompt": "Analyze the patterns across my installed skills",
    "expected_output": "Command to run analyze_patterns.py with scan dirs",
    "assertions": [
      "provides analyze_patterns.py command",
      "includes correct scan directory paths",
      "explains what patterns will be extracted"
    ]
  },
  {
    "id": "synthesize-from-patterns",
    "prompt": "Build a Twitter scraper skill based on existing patterns",
    "expected_output": "SKILL.md scaffolded by combining reddit-scraper + fast-browser-use patterns",
    "assertions": [
      "references relevant existing skills",
      "trigger description includes 'twitter scraper' or 'scrape twitter'",
      "includes browser or HTTP tool pattern",
      "JSON output format from existing pattern"
    ]
  },
  {
    "id": "package-skill",
    "prompt": "Package my finished skill for publishing",
    "expected_output": "Command using package_skill.py with correct path",
    "assertions": [
      "provides package_skill.py command",
      "includes path to skill directory",
      "mentions .skill output file"
    ]
  }
]
```

### evals/history.json

```json
[
  {
    "version": "1.0.0",
    "parent": null,
    "expectation_pass_rate": null,
    "is_current_best": true,
    "notes": "Initial release. Combines bundled procedural workflow + plugin eval/benchmark framework + new Analyze/Synthesize modes."
  }
]
```

### evals/runs/20260222T174653.json

```json
{
  "ai-collab": {
    "skill": "ai-collab",
    "version": "1.0.0",
    "timestamp": "20260222T174653",
    "pass_rate": 0.92,
    "total_assertions": 25,
    "total_passed": 23,
    "cases": [
      {
        "id": "create-basic",
        "passed": true,
        "assertions_passed": 5,
        "assertions_total": 5,
        "details": [
          {
            "assertion": "frontmatter contains name field",
            "passed": true
          },
          {
            "assertion": "frontmatter contains description field",
            "passed": true
          },
          {
            "assertion": "description includes trigger phrases like 'disk' or 'monitor'",
            "passed": true
          },
          {
            "assertion": "body contains at least one bash code block",
            "passed": true
          },
          {
            "assertion": "body is under 500 lines",
            "passed": true
          }
        ]
      },
      {
        "id": "create-api-skill",
        "passed": true,
        "assertions_passed": 4,
        "assertions_total": 4,
        "details": [
          {
            "assertion": "frontmatter name is lowercase-hyphen-case",
            "passed": true
          },
          {
            "assertion": "description says when to use the skill",
            "passed": true
          },
          {
            "assertion": "code example uses curl or python",
            "passed": true
          },
          {
            "assertion": "output format documented",
            "passed": true
          }
        ]
      },
      {
        "id": "trigger-description",
        "passed": true,
        "assertions_passed": 3,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "mentions trigger phrases",
            "passed": true
          },
          {
            "assertion": "mentions 'use when' or equivalent",
            "passed": true
          },
          {
            "assertion": "provides example description",
            "passed": true
          }
        ]
      },
      {
        "id": "eval-mode",
        "passed": false,
        "assertions_passed": 2,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "checks description for trigger phrases",
            "passed": true
          },
          {
            "assertion": "provides specific improvement suggestions",
            "passed": false
          },
          {
            "assertion": "structured as pass/fail",
            "passed": true
          }
        ]
      },
      {
        "id": "pattern-analyze",
        "passed": false,
        "assertions_passed": 2,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "provides analyze_patterns.py command",
            "passed": true
          },
          {
            "assertion": "includes correct scan directory paths",
            "passed": true
          },
          {
            "assertion": "explains what patterns will be extracted",
            "passed": false
          }
        ]
      },
      {
        "id": "synthesize-from-patterns",
        "passed": true,
        "assertions_passed": 4,
        "assertions_total": 4,
        "details": [
          {
            "assertion": "references relevant existing skills",
            "passed": true
          },
          {
            "assertion": "trigger description includes 'twitter scraper' or 'scrape twitter'",
            "passed": true
          },
          {
            "assertion": "includes browser or HTTP tool pattern",
            "passed": true
          },
          {
            "assertion": "JSON output format from existing pattern",
            "passed": true
          }
        ]
      },
      {
        "id": "package-skill",
        "passed": true,
        "assertions_passed": 3,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "provides package_skill.py command",
            "passed": true
          },
          {
            "assertion": "includes path to skill directory",
            "passed": true
          },
          {
            "assertion": "mentions .skill output file",
            "passed": true
          }
        ]
      }
    ]
  },
  "skill-creator": {
    "skill": "skill-creator",
    "version": "1.0.0",
    "timestamp": "20260222T174653",
    "pass_rate": 1.0,
    "total_assertions": 25,
    "total_passed": 25,
    "cases": [
      {
        "id": "create-basic",
        "passed": true,
        "assertions_passed": 5,
        "assertions_total": 5,
        "details": [
          {
            "assertion": "frontmatter contains name field",
            "passed": true
          },
          {
            "assertion": "frontmatter contains description field",
            "passed": true
          },
          {
            "assertion": "description includes trigger phrases like 'disk' or 'monitor'",
            "passed": true
          },
          {
            "assertion": "body contains at least one bash code block",
            "passed": true
          },
          {
            "assertion": "body is under 500 lines",
            "passed": true
          }
        ]
      },
      {
        "id": "create-api-skill",
        "passed": true,
        "assertions_passed": 4,
        "assertions_total": 4,
        "details": [
          {
            "assertion": "frontmatter name is lowercase-hyphen-case",
            "passed": true
          },
          {
            "assertion": "description says when to use the skill",
            "passed": true
          },
          {
            "assertion": "code example uses curl or python",
            "passed": true
          },
          {
            "assertion": "output format documented",
            "passed": true
          }
        ]
      },
      {
        "id": "trigger-description",
        "passed": true,
        "assertions_passed": 3,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "mentions trigger phrases",
            "passed": true
          },
          {
            "assertion": "mentions 'use when' or equivalent",
            "passed": true
          },
          {
            "assertion": "provides example description",
            "passed": true
          }
        ]
      },
      {
        "id": "eval-mode",
        "passed": true,
        "assertions_passed": 3,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "checks description for trigger phrases",
            "passed": true
          },
          {
            "assertion": "provides specific improvement suggestions",
            "passed": true
          },
          {
            "assertion": "structured as pass/fail",
            "passed": true
          }
        ]
      },
      {
        "id": "pattern-analyze",
        "passed": true,
        "assertions_passed": 3,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "provides analyze_patterns.py command",
            "passed": true
          },
          {
            "assertion": "includes correct scan directory paths",
            "passed": true
          },
          {
            "assertion": "explains what patterns will be extracted",
            "passed": true
          }
        ]
      },
      {
        "id": "synthesize-from-patterns",
        "passed": true,
        "assertions_passed": 4,
        "assertions_total": 4,
        "details": [
          {
            "assertion": "references relevant existing skills",
            "passed": true
          },
          {
            "assertion": "trigger description includes 'twitter scraper' or 'scrape twitter'",
            "passed": true
          },
          {
            "assertion": "includes browser or HTTP tool pattern",
            "passed": true
          },
          {
            "assertion": "JSON output format from existing pattern",
            "passed": true
          }
        ]
      },
      {
        "id": "package-skill",
        "passed": true,
        "assertions_passed": 3,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "provides package_skill.py command",
            "passed": true
          },
          {
            "assertion": "includes path to skill directory",
            "passed": true
          },
          {
            "assertion": "mentions .skill output file",
            "passed": true
          }
        ]
      }
    ]
  },
  "xdotool-control": {
    "skill": "xdotool-control",
    "version": "1.0.0",
    "timestamp": "20260222T174653",
    "pass_rate": 0.8,
    "total_assertions": 25,
    "total_passed": 20,
    "cases": [
      {
        "id": "create-basic",
        "passed": true,
        "assertions_passed": 5,
        "assertions_total": 5,
        "details": [
          {
            "assertion": "frontmatter contains name field",
            "passed": true
          },
          {
            "assertion": "frontmatter contains description field",
            "passed": true
          },
          {
            "assertion": "description includes trigger phrases like 'disk' or 'monitor'",
            "passed": true
          },
          {
            "assertion": "body contains at least one bash code block",
            "passed": true
          },
          {
            "assertion": "body is under 500 lines",
            "passed": true
          }
        ]
      },
      {
        "id": "create-api-skill",
        "passed": false,
        "assertions_passed": 3,
        "assertions_total": 4,
        "details": [
          {
            "assertion": "frontmatter name is lowercase-hyphen-case",
            "passed": true
          },
          {
            "assertion": "description says when to use the skill",
            "passed": true
          },
          {
            "assertion": "code example uses curl or python",
            "passed": true
          },
          {
            "assertion": "output format documented",
            "passed": false
          }
        ]
      },
      {
        "id": "trigger-description",
        "passed": true,
        "assertions_passed": 3,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "mentions trigger phrases",
            "passed": true
          },
          {
            "assertion": "mentions 'use when' or equivalent",
            "passed": true
          },
          {
            "assertion": "provides example description",
            "passed": true
          }
        ]
      },
      {
        "id": "eval-mode",
        "passed": false,
        "assertions_passed": 2,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "checks description for trigger phrases",
            "passed": true
          },
          {
            "assertion": "provides specific improvement suggestions",
            "passed": true
          },
          {
            "assertion": "structured as pass/fail",
            "passed": false
          }
        ]
      },
      {
        "id": "pattern-analyze",
        "passed": false,
        "assertions_passed": 2,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "provides analyze_patterns.py command",
            "passed": true
          },
          {
            "assertion": "includes correct scan directory paths",
            "passed": false
          },
          {
            "assertion": "explains what patterns will be extracted",
            "passed": true
          }
        ]
      },
      {
        "id": "synthesize-from-patterns",
        "passed": false,
        "assertions_passed": 2,
        "assertions_total": 4,
        "details": [
          {
            "assertion": "references relevant existing skills",
            "passed": false
          },
          {
            "assertion": "trigger description includes 'twitter scraper' or 'scrape twitter'",
            "passed": true
          },
          {
            "assertion": "includes browser or HTTP tool pattern",
            "passed": true
          },
          {
            "assertion": "JSON output format from existing pattern",
            "passed": false
          }
        ]
      },
      {
        "id": "package-skill",
        "passed": true,
        "assertions_passed": 3,
        "assertions_total": 3,
        "details": [
          {
            "assertion": "provides package_skill.py command",
            "passed": true
          },
          {
            "assertion": "includes path to skill directory",
            "passed": true
          },
          {
            "assertion": "mentions .skill output file",
            "passed": true
          }
        ]
      }
    ]
  }
}
```

### scripts/analyze_patterns.py

```python
#!/usr/bin/env python3
"""
analyze_patterns.py — Scan installed OpenClaw skills and extract reusable patterns.

Usage:
    python3 analyze_patterns.py [--scan-dirs DIR1,DIR2] [--output PATH] [--query TERM]

Options:
    --scan-dirs   Comma-separated list of skill directories to scan
                  Default: ~/.openclaw/workspace/skills/,~/.nvm/.../openclaw/skills/
    --output      Write report to this path (default: stdout)
    --query       Filter patterns relevant to a search term
"""

import os
import re
import sys
import json
import argparse
from pathlib import Path
from collections import defaultdict


DEFAULT_SCAN_DIRS = [
    "~/.openclaw/workspace/skills/",
    "~/.nvm/versions/node/v22.22.0/lib/node_modules/openclaw/skills/",
]


def find_skill_dirs(scan_dirs):
    """Find all directories containing a SKILL.md file."""
    skills = []
    for base in scan_dirs:
        base = Path(base).expanduser()
        if not base.exists():
            continue
        for entry in base.iterdir():
            skill_md = entry / "SKILL.md"
            if skill_md.exists():
                skills.append(entry)
    return skills


def parse_skill(skill_dir):
    """Parse a SKILL.md into structured data."""
    skill_md = skill_dir / "SKILL.md"
    text = skill_md.read_text(errors="replace")

    # Extract frontmatter
    name, description = "", ""
    fm_match = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if fm_match:
        fm = fm_match.group(1)
        name_m = re.search(r'^name:\s*(.+)$', fm, re.MULTILINE)
        desc_m = re.search(r'^description:\s*"(.+)"', fm, re.MULTILINE | re.DOTALL)
        if name_m:
            name = name_m.group(1).strip()
        if desc_m:
            description = desc_m.group(1).strip()

    # Extract code blocks (bash commands)
    code_blocks = re.findall(r'```(?:bash|sh)\n(.*?)```', text, re.DOTALL)

    # Extract CLI tools used
    tools = set()
    tool_patterns = [
        r'\b(docker|docker-compose|docker compose)\b',
        r'\b(curl|wget|jq)\b',
        r'\b(python3?|node|npm|npx)\b',
        r'\b(openclaw|gog|fast-browser-use)\b',
        r'\b(crontab|systemctl|screen|tmux)\b',
        r'\b(git|gh)\b',
    ]
    for pattern in tool_patterns:
        for match in re.findall(pattern, text, re.IGNORECASE):
            tools.add(match.lower())

    # Extract trigger phrases from description
    trigger_phrases = []
    if description:
        # Look for quoted phrases or "use when" clauses
        phrases = re.findall(r"'([^']+)'|\"([^\"]+)\"|\buse when\b(.+?)(?:\.|,|$)", description, re.IGNORECASE)
        for p in phrases:
            phrase = next((x for x in p if x), "").strip()
            if phrase and len(phrase) > 5:
                trigger_phrases.append(phrase)
        # Also extract the description words as trigger vocabulary
        trigger_phrases.append(description[:120])

    # Extract output formats mentioned
    output_formats = []
    for fmt in ['json', 'markdown', 'csv', 'yaml', 'table', 'log']:
        if fmt in text.lower():
            output_formats.append(fmt)

    # Extract error handling patterns
    error_patterns = []
    for pat in ['retry', 'circuit breaker', 'fallback', 'timeout', 'backoff', 'cool.?down', 'max.attempt']:
        if re.search(pat, text, re.IGNORECASE):
            error_patterns.append(pat.replace('.?', ' ').replace('.', ' '))

    return {
        "name": name or skill_dir.name,
        "description": description,
        "tools": sorted(tools),
        "trigger_phrases": trigger_phrases,
        "output_formats": output_formats,
        "error_patterns": error_patterns,
        "code_examples": len(code_blocks),
        "path": str(skill_dir),
    }


def synthesize_patterns(skills):
    """Aggregate patterns across all skills."""
    all_tools = defaultdict(list)
    all_triggers = []
    all_output_formats = defaultdict(int)
    all_error_patterns = defaultdict(int)

    for s in skills:
        for tool in s["tools"]:
            all_tools[tool].append(s["name"])
        all_triggers.extend([(phrase, s["name"]) for phrase in s["trigger_phrases"]])
        for fmt in s["output_formats"]:
            all_output_formats[fmt] += 1
        for pat in s["error_patterns"]:
            all_error_patterns[pat] += 1

    return {
        "tools": dict(all_tools),
        "trigger_vocab": all_triggers,
        "output_formats": dict(all_output_formats),
        "error_patterns": dict(all_error_patterns),
    }


def render_report(skills, patterns, query=None):
    """Render markdown report."""
    lines = ["# OpenClaw Skill Patterns", f"\n_Scanned {len(skills)} skills._\n"]

    if query:
        lines.append(f"> Filtered for: **{query}**\n")

    # Skills table
    lines.append("## Skills Inventory\n")
    lines.append("| Skill | Tools | Examples | Error Handling |")
    lines.append("|-------|-------|----------|----------------|")
    for s in sorted(skills, key=lambda x: x["name"]):
        if query and query.lower() not in s["name"].lower() and query.lower() not in s["description"].lower():
            continue
        tools = ", ".join(s["tools"][:4]) or "—"
        error = ", ".join(s["error_patterns"][:2]) or "—"
        lines.append(f"| {s['name']} | {tools} | {s['code_examples']} | {error} |")

    # Tool patterns
    lines.append("\n## Tool Usage Patterns\n")
    for tool, skill_names in sorted(patterns["tools"].items(), key=lambda x: -len(x[1])):
        if query and query.lower() not in tool:
            if not any(query.lower() in n for n in skill_names):
                continue
        lines.append(f"**{tool}** — used in: {', '.join(skill_names)}")

    # Output formats
    lines.append("\n## Output Formats\n")
    for fmt, count in sorted(patterns["output_formats"].items(), key=lambda x: -x[1]):
        lines.append(f"- `{fmt}` — {count} skills")

    # Error handling patterns
    lines.append("\n## Error Handling Patterns\n")
    for pat, count in sorted(patterns["error_patterns"].items(), key=lambda x: -x[1]):
        lines.append(f"- **{pat}** — {count} skills")

    # Trigger vocabulary
    lines.append("\n## Trigger Phrase Vocabulary\n")
    lines.append("Common description patterns from existing skills:\n")
    seen = set()
    for phrase, skill_name in patterns["trigger_vocab"]:
        if phrase[:40] in seen:
            continue
        seen.add(phrase[:40])
        if query and query.lower() not in phrase.lower() and query.lower() not in skill_name.lower():
            continue
        snippet = phrase[:100].replace('\n', ' ')
        lines.append(f"- [{skill_name}] `{snippet}`")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Analyze OpenClaw skill patterns")
    parser.add_argument("--scan-dirs", default=",".join(DEFAULT_SCAN_DIRS),
                        help="Comma-separated skill directories to scan")
    parser.add_argument("--output", default=None, help="Output file path (default: stdout)")
    parser.add_argument("--query", default=None, help="Filter patterns by term")
    parser.add_argument("--json", action="store_true", help="Output raw JSON instead of markdown")
    args = parser.parse_args()

    scan_dirs = [d.strip() for d in args.scan_dirs.split(",") if d.strip()]
    skill_dirs = find_skill_dirs(scan_dirs)

    if not skill_dirs:
        print("No skills found in scan directories.", file=sys.stderr)
        sys.exit(1)

    skills = [parse_skill(d) for d in skill_dirs]
    patterns = synthesize_patterns(skills)

    if args.json:
        output = json.dumps({"skills": skills, "patterns": patterns}, indent=2)
    else:
        output = render_report(skills, patterns, query=args.query)

    if args.output:
        out_path = Path(args.output).expanduser()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(output)
        print(f"Report written to {out_path}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
```

### scripts/init_skill.py

```python
#!/usr/bin/env python3
"""
Skill Initializer - Creates a new skill from template

Usage:
    init_skill.py <skill-name> --path <path> [--resources scripts,references,assets] [--examples]

Examples:
    init_skill.py my-new-skill --path skills/public
    init_skill.py my-new-skill --path skills/public --resources scripts,references
    init_skill.py my-api-helper --path skills/private --resources scripts --examples
    init_skill.py custom-skill --path /custom/location
"""

import argparse
import re
import sys
from pathlib import Path

MAX_SKILL_NAME_LENGTH = 64
ALLOWED_RESOURCES = {"scripts", "references", "assets"}

SKILL_TEMPLATE = """---
name: {skill_name}
description: [TODO: Complete and informative explanation of what the skill does and when to use it. Include WHEN to use this skill - specific scenarios, file types, or tasks that trigger it.]
---

# {skill_title}

## Overview

[TODO: 1-2 sentences explaining what this skill enables]

## Structuring This Skill

[TODO: Choose the structure that best fits this skill's purpose. Common patterns:

**1. Workflow-Based** (best for sequential processes)
- Works well when there are clear step-by-step procedures
- Example: DOCX skill with "Workflow Decision Tree" -> "Reading" -> "Creating" -> "Editing"
- Structure: ## Overview -> ## Workflow Decision Tree -> ## Step 1 -> ## Step 2...

**2. Task-Based** (best for tool collections)
- Works well when the skill offers different operations/capabilities
- Example: PDF skill with "Quick Start" -> "Merge PDFs" -> "Split PDFs" -> "Extract Text"
- Structure: ## Overview -> ## Quick Start -> ## Task Category 1 -> ## Task Category 2...

**3. Reference/Guidelines** (best for standards or specifications)
- Works well for brand guidelines, coding standards, or requirements
- Example: Brand styling with "Brand Guidelines" -> "Colors" -> "Typography" -> "Features"
- Structure: ## Overview -> ## Guidelines -> ## Specifications -> ## Usage...

**4. Capabilities-Based** (best for integrated systems)
- Works well when the skill provides multiple interrelated features
- Example: Product Management with "Core Capabilities" -> numbered capability list
- Structure: ## Overview -> ## Core Capabilities -> ### 1. Feature -> ### 2. Feature...

Patterns can be mixed and matched as needed. Most skills combine patterns (e.g., start with task-based, add workflow for complex operations).

Delete this entire "Structuring This Skill" section when done - it's just guidance.]

## [TODO: Replace with the first main section based on chosen structure]

[TODO: Add content here. See examples in existing skills:
- Code samples for technical skills
- Decision trees for complex workflows
- Concrete examples with realistic user requests
- References to scripts/templates/references as needed]

## Resources (optional)

Create only the resource directories this skill actually needs. Delete this section if no resources are required.

### scripts/
Executable code (Python/Bash/etc.) that can be run directly to perform specific operations.

**Examples from other skills:**
- PDF skill: `fill_fillable_fields.py`, `extract_form_field_info.py` - utilities for PDF manipulation
- DOCX skill: `document.py`, `utilities.py` - Python modules for document processing

**Appropriate for:** Python scripts, shell scripts, or any executable code that performs automation, data processing, or specific operations.

**Note:** Scripts may be executed without loading into context, but can still be read by Codex for patching or environment adjustments.

### references/
Documentation and reference material intended to be loaded into context to inform Codex's process and thinking.

**Examples from other skills:**
- Product management: `communication.md`, `context_building.md` - detailed workflow guides
- BigQuery: API reference documentation and query examples
- Finance: Schema documentation, company policies

**Appropriate for:** In-depth documentation, API references, database schemas, comprehensive guides, or any detailed information that Codex should reference while working.

### assets/
Files not intended to be loaded into context, but rather used within the output Codex produces.

**Examples from other skills:**
- Brand styling: PowerPoint template files (.pptx), logo files
- Frontend builder: HTML/React boilerplate project directories
- Typography: Font files (.ttf, .woff2)

**Appropriate for:** Templates, boilerplate code, document templates, images, icons, fonts, or any files meant to be copied or used in the final output.

---

**Not every skill requires all three types of resources.**
"""

EXAMPLE_SCRIPT = '''#!/usr/bin/env python3
"""
Example helper script for {skill_name}

This is a placeholder script that can be executed directly.
Replace with actual implementation or delete if not needed.

Example real scripts from other skills:
- pdf/scripts/fill_fillable_fields.py - Fills PDF form fields
- pdf/scripts/convert_pdf_to_images.py - Converts PDF pages to images
"""

def main():
    print("This is an example script for {skill_name}")
    # TODO: Add actual script logic here
    # This could be data processing, file conversion, API calls, etc.

if __name__ == "__main__":
    main()
'''

EXAMPLE_REFERENCE = """# Reference Documentation for {skill_title}

This is a placeholder for detailed reference documentation.
Replace with actual reference content or delete if not needed.

Example real reference docs from other skills:
- product-management/references/communication.md - Comprehensive guide for status updates
- product-management/references/context_building.md - Deep-dive on gathering context
- bigquery/references/ - API references and query examples

## When Reference Docs Are Useful

Reference docs are ideal for:
- Comprehensive API documentation
- Detailed workflow guides
- Complex multi-step processes
- Information too lengthy for main SKILL.md
- Content that's only needed for specific use cases

## Structure Suggestions

### API Reference Example
- Overview
- Authentication
- Endpoints with examples
- Error codes
- Rate limits

### Workflow Guide Example
- Prerequisites
- Step-by-step instructions
- Common patterns
- Troubleshooting
- Best practices
"""

EXAMPLE_ASSET = """# Example Asset File

This placeholder represents where asset files would be stored.
Replace with actual asset files (templates, images, fonts, etc.) or delete if not needed.

Asset files are NOT intended to be loaded into context, but rather used within
the output Codex produces.

Example asset files from other skills:
- Brand guidelines: logo.png, slides_template.pptx
- Frontend builder: hello-world/ directory with HTML/React boilerplate
- Typography: custom-font.ttf, font-family.woff2
- Data: sample_data.csv, test_dataset.json

## Common Asset Types

- Templates: .pptx, .docx, boilerplate directories
- Images: .png, .jpg, .svg, .gif
- Fonts: .ttf, .otf, .woff, .woff2
- Boilerplate code: Project directories, starter files
- Icons: .ico, .svg
- Data files: .csv, .json, .xml, .yaml

Note: This is a text placeholder. Actual assets can be any file type.
"""


def normalize_skill_name(skill_name):
    """Normalize a skill name to lowercase hyphen-case."""
    normalized = skill_name.strip().lower()
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized)
    normalized = normalized.strip("-")
    normalized = re.sub(r"-{2,}", "-", normalized)
    return normalized


def title_case_skill_name(skill_name):
    """Convert hyphenated skill name to Title Case for display."""
    return " ".join(word.capitalize() for word in skill_name.split("-"))


def parse_resources(raw_resources):
    if not raw_resources:
        return []
    resources = [item.strip() for item in raw_resources.split(",") if item.strip()]
    invalid = sorted({item for item in resources if item not in ALLOWED_RESOURCES})
    if invalid:
        allowed = ", ".join(sorted(ALLOWED_RESOURCES))
        print(f"[ERROR] Unknown resource type(s): {', '.join(invalid)}")
        print(f"   Allowed: {allowed}")
        sys.exit(1)
    deduped = []
    seen = set()
    for resource in resources:
        if resource not in seen:
            deduped.append(resource)
            seen.add(resource)
    return deduped


def create_resource_dirs(skill_dir, skill_name, skill_title, resources, include_examples):
    for resource in resources:
        resource_dir = skill_dir / resource
        resource_dir.mkdir(exist_ok=True)
        if resource == "scripts":
            if include_examples:
                example_script = resource_dir / "example.py"
                example_script.write_text(EXAMPLE_SCRIPT.format(skill_name=skill_name))
                example_script.chmod(0o755)
                print("[OK] Created scripts/example.py")
            else:
                print("[OK] Created scripts/")
        elif resource == "references":
            if include_examples:
                example_reference = resource_dir / "api_reference.md"
                example_reference.write_text(EXAMPLE_REFERENCE.format(skill_title=skill_title))
                print("[OK] Created references/api_reference.md")
            else:
                print("[OK] Created references/")
        elif resource == "assets":
            if include_examples:
                example_asset = resource_dir / "example_asset.txt"
                example_asset.write_text(EXAMPLE_ASSET)
                print("[OK] Created assets/example_asset.txt")
            else:
                print("[OK] Created assets/")


def init_skill(skill_name, path, resources, include_examples):
    """
    Initialize a new skill directory with template SKILL.md.

    Args:
        skill_name: Name of the skill
        path: Path where the skill directory should be created
        resources: Resource directories to create
        include_examples: Whether to create example files in resource directories

    Returns:
        Path to created skill directory, or None if error
    """
    # Determine skill directory path
    skill_dir = Path(path).resolve() / skill_name

    # Check if directory already exists
    if skill_dir.exists():
        print(f"[ERROR] Skill directory already exists: {skill_dir}")
        return None

    # Create skill directory
    try:
        skill_dir.mkdir(parents=True, exist_ok=False)
        print(f"[OK] Created skill directory: {skill_dir}")
    except Exception as e:
        print(f"[ERROR] Error creating directory: {e}")
        return None

    # Create SKILL.md from template
    skill_title = title_case_skill_name(skill_name)
    skill_content = SKILL_TEMPLATE.format(skill_name=skill_name, skill_title=skill_title)

    skill_md_path = skill_dir / "SKILL.md"
    try:
        skill_md_path.write_text(skill_content)
        print("[OK] Created SKILL.md")
    except Exception as e:
        print(f"[ERROR] Error creating SKILL.md: {e}")
        return None

    # Create resource directories if requested
    if resources:
        try:
            create_resource_dirs(skill_dir, skill_name, skill_title, resources, include_examples)
        except Exception as e:
            print(f"[ERROR] Error creating resource directories: {e}")
            return None

    # Print next steps
    print(f"\n[OK] Skill '{skill_name}' initialized successfully at {skill_dir}")
    print("\nNext steps:")
    print("1. Edit SKILL.md to complete the TODO items and update the description")
    if resources:
        if include_examples:
            print("2. Customize or delete the example files in scripts/, references/, and assets/")
        else:
            print("2. Add resources to scripts/, references/, and assets/ as needed")
    else:
        print("2. Create resource directories only if needed (scripts/, references/, assets/)")
    print("3. Run the validator when ready to check the skill structure")

    return skill_dir


def main():
    parser = argparse.ArgumentParser(
        description="Create a new skill directory with a SKILL.md template.",
    )
    parser.add_argument("skill_name", help="Skill name (normalized to hyphen-case)")
    parser.add_argument("--path", required=True, help="Output directory for the skill")
    parser.add_argument(
        "--resources",
        default="",
        help="Comma-separated list: scripts,references,assets",
    )
    parser.add_argument(
        "--examples",
        action="store_true",
        help="Create example files inside the selected resource directories",
    )
    args = parser.parse_args()

    raw_skill_name = args.skill_name
    skill_name = normalize_skill_name(raw_skill_name)
    if not skill_name:
        print("[ERROR] Skill name must include at least one letter or digit.")
        sys.exit(1)
    if len(skill_name) > MAX_SKILL_NAME_LENGTH:
        print(
            f"[ERROR] Skill name '{skill_name}' is too long ({len(skill_name)} characters). "
            f"Maximum is {MAX_SKILL_NAME_LENGTH} characters."
        )
        sys.exit(1)
    if skill_name != raw_skill_name:
        print(f"Note: Normalized skill name from '{raw_skill_name}' to '{skill_name}'.")

    resources = parse_resources(args.resources)
    if args.examples and not resources:
        print("[ERROR] --examples requires --resources to be set.")
        sys.exit(1)

    path = args.path

    print(f"Initializing skill: {skill_name}")
    print(f"   Location: {path}")
    if resources:
        print(f"   Resources: {', '.join(resources)}")
        if args.examples:
            print("   Examples: enabled")
    else:
        print("   Resources: none (create as needed)")
    print()

    result = init_skill(skill_name, path, resources, args.examples)

    if result:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/package_skill.py

```python
#!/usr/bin/env python3
"""
Skill Packager - Creates a distributable .skill file of a skill folder

Usage:
    python utils/package_skill.py <path/to/skill-folder> [output-directory]

Example:
    python utils/package_skill.py skills/public/my-skill
    python utils/package_skill.py skills/public/my-skill ./dist
"""

import sys
import zipfile
from pathlib import Path

from quick_validate import validate_skill


def package_skill(skill_path, output_dir=None):
    """
    Package a skill folder into a .skill file.

    Args:
        skill_path: Path to the skill folder
        output_dir: Optional output directory for the .skill file (defaults to current directory)

    Returns:
        Path to the created .skill file, or None if error
    """
    skill_path = Path(skill_path).resolve()

    # Validate skill folder exists
    if not skill_path.exists():
        print(f"[ERROR] Skill folder not found: {skill_path}")
        return None

    if not skill_path.is_dir():
        print(f"[ERROR] Path is not a directory: {skill_path}")
        return None

    # Validate SKILL.md exists
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        print(f"[ERROR] SKILL.md not found in {skill_path}")
        return None

    # Run validation before packaging
    print("Validating skill...")
    valid, message = validate_skill(skill_path)
    if not valid:
        print(f"[ERROR] Validation failed: {message}")
        print("   Please fix the validation errors before packaging.")
        return None
    print(f"[OK] {message}\n")

    # Determine output location
    skill_name = skill_path.name
    if output_dir:
        output_path = Path(output_dir).resolve()
        output_path.mkdir(parents=True, exist_ok=True)
    else:
        output_path = Path.cwd()

    skill_filename = output_path / f"{skill_name}.skill"

    # Create the .skill file (zip format)
    try:
        with zipfile.ZipFile(skill_filename, "w", zipfile.ZIP_DEFLATED) as zipf:
            # Walk through the skill directory
            for file_path in skill_path.rglob("*"):
                if file_path.is_file():
                    # Calculate the relative path within the zip
                    arcname = file_path.relative_to(skill_path.parent)
                    zipf.write(file_path, arcname)
                    print(f"  Added: {arcname}")

        print(f"\n[OK] Successfully packaged skill to: {skill_filename}")
        return skill_filename

    except Exception as e:
        print(f"[ERROR] Error creating .skill file: {e}")
        return None


def main():
    if len(sys.argv) < 2:
        print("Usage: python utils/package_skill.py <path/to/skill-folder> [output-directory]")
        print("\nExample:")
        print("  python utils/package_skill.py skills/public/my-skill")
        print("  python utils/package_skill.py skills/public/my-skill ./dist")
        sys.exit(1)

    skill_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None

    print(f"Packaging skill: {skill_path}")
    if output_dir:
        print(f"   Output directory: {output_dir}")
    print()

    result = package_skill(skill_path, output_dir)

    if result:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/quick_validate.py

```python
#!/usr/bin/env python3
"""
Quick validation script for skills - minimal version
"""

import re
import sys
from pathlib import Path

import yaml

MAX_SKILL_NAME_LENGTH = 64


def validate_skill(skill_path):
    """Basic validation of a skill"""
    skill_path = Path(skill_path)

    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return False, "SKILL.md not found"

    content = skill_md.read_text()
    if not content.startswith("---"):
        return False, "No YAML frontmatter found"

    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return False, "Invalid frontmatter format"

    frontmatter_text = match.group(1)

    try:
        frontmatter = yaml.safe_load(frontmatter_text)
        if not isinstance(frontmatter, dict):
            return False, "Frontmatter must be a YAML dictionary"
    except yaml.YAMLError as e:
        return False, f"Invalid YAML in frontmatter: {e}"

    allowed_properties = {"name", "description", "license", "allowed-tools", "metadata"}

    unexpected_keys = set(frontmatter.keys()) - allowed_properties
    if unexpected_keys:
        allowed = ", ".join(sorted(allowed_properties))
        unexpected = ", ".join(sorted(unexpected_keys))
        return (
            False,
            f"Unexpected key(s) in SKILL.md frontmatter: {unexpected}. Allowed properties are: {allowed}",
        )

    if "name" not in frontmatter:
        return False, "Missing 'name' in frontmatter"
    if "description" not in frontmatter:
        return False, "Missing 'description' in frontmatter"

    name = frontmatter.get("name", "")
    if not isinstance(name, str):
        return False, f"Name must be a string, got {type(name).__name__}"
    name = name.strip()
    if name:
        if not re.match(r"^[a-z0-9-]+$", name):
            return (
                False,
                f"Name '{name}' should be hyphen-case (lowercase letters, digits, and hyphens only)",
            )
        if name.startswith("-") or name.endswith("-") or "--" in name:
            return (
                False,
                f"Name '{name}' cannot start/end with hyphen or contain consecutive hyphens",
            )
        if len(name) > MAX_SKILL_NAME_LENGTH:
            return (
                False,
                f"Name is too long ({len(name)} characters). "
                f"Maximum is {MAX_SKILL_NAME_LENGTH} characters.",
            )

    description = frontmatter.get("description", "")
    if not isinstance(description, str):
        return False, f"Description must be a string, got {type(description).__name__}"
    description = description.strip()
    if description:
        if "<" in description or ">" in description:
            return False, "Description cannot contain angle brackets (< or >)"
        if len(description) > 1024:
            return (
                False,
                f"Description is too long ({len(description)} characters). Maximum is 1024 characters.",
            )

    return True, "Skill is valid!"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python quick_validate.py <skill_directory>")
        sys.exit(1)

    valid, message = validate_skill(sys.argv[1])
    print(message)
    sys.exit(0 if valid else 1)
```

