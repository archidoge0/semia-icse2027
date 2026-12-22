---
name: skeall
description: |
  Agent Skills (SKILL.md) builder, auditor, and improver for cross-platform LLM agents.
  Use for "skeall", "build a skill", "create skill", "improve skill", "audit skill",
  "skill review", or any SKILL.md question. Follows agentskills.io standard.
---

# Skeall

Create, improve, and audit Agent Skills following the [Agent Skills open standard](https://agentskills.io). This skill encodes lessons from real-world skill development and cross-platform compatibility testing.

## Quick start

```text
/skeall --create              # Interview, then scaffold new skill
/skeall --improve <path>      # Analyze and improve existing skill
/skeall --scan <path>         # Audit only, no changes (report)
/skeall --scan .              # Audit skill in current directory
/skeall --scan-all            # Batch scan all skills in ~/.claude/skills/
/skeall --scan-all <dir>      # Batch scan all skills in custom directory
/skeall --healthcheck <path>  # Runtime check single skill (orphans, deps, env, URLs)
/skeall --healthcheck-all     # Runtime check all skills in ~/.openclaw/skills/
/skeall --healthcheck-all <dir> # Runtime check all skills in custom directory
```

---

## Mode 1: Create (scaffold a new skill)

### Process

1. Interview the user (ask questions 1-4 always, then 5-6 if user hasn't already specified complexity or distribution scope):
   - What does this skill do? (one sentence)
   - What category? Reference / Task / MCP Enhancement / Hybrid. See [references/advanced-patterns.md](references/advanced-patterns.md)
   - What triggers should activate it? (keywords users would type)
   - Does it accept arguments? (e.g., file path, topic — use `$ARGUMENTS` or `$ARGUMENTS[N]` in body)
   - How complex is it? (single file vs references/ needed)
   - Will this skill be shared? (personal / project / public) — affects README, license, metadata

2. Generate the skill structure:

```text
{skill-name}/
├── SKILL.md                    # Core instructions (always loaded)
├── references/                 # On-demand detail files
│   ├── {topic-1}.md
│   └── {topic-2}.md
└── README.md                   # GitHub-facing (optional)
```

3. Write SKILL.md following these rules:
   - YAML frontmatter with `name` and `description` (see Frontmatter section)
   - Body under 500 lines, under 5000 tokens
   - Instruction-based framing, not persona-based
   - Progressive disclosure: core in SKILL.md, details in references/

4. Show the generated SKILL.md to user for review.

5. Run `--scan` on the generated skill. If any HIGH issues found, fix them before delivering.

**Next step:** "Optimize with reprompter?" (optional, see Reprompter section). Then suggest installing the skill.

---

## Mode 2: Improve (refactor existing skill)

### Process

1. Read SKILL.md first. Read reference files only if scan identifies issues requiring them (broken links, routing table mismatches).
2. Run the scan checklist (see Mode 3).
3. For each issue found, propose a specific before/after edit.
4. Group edits by priority: HIGH first, then MEDIUM, then LOW.
5. Ask user: "Fix all? Review one by one? Or just the HIGHs?" (recommended: fix all HIGHs automatically, review MEDIUMs)
6. Apply approved edits.
7. Re-scan once. If new issues appear, report them but do not enter an infinite fix loop.

**Next step:** "Run `--scan` to verify?" or "Commit changes?"

### Common improvements

| Problem | Fix |
|---------|-----|
| Body over 5000 tokens | Move detail sections to references/ |
| Redundant content | Single source of truth, reference elsewhere |
| Persona-based framing | Switch to instruction-based framing |
| Missing trigger phrases | Add keywords to description field |
| Platform-specific patterns | Replace with universal formatting |
| No progressive disclosure | Add routing table to reference files |

---

## Mode 3: Scan (audit and report)

### Process

1. Read the skill's SKILL.md and directory structure.
2. Check every item in the checklist below.
3. Output a severity-tagged report.

### Report format

```text
## Skill Audit: {skill-name}

Score: X.X/10

STRUCTURE
  [PASS] S1 -- SKILL.md exists at root
  [FAIL] S3 HIGH -- name does not match directory name
  [WARN] S5 MEDIUM -- No references/ directory

FRONTMATTER
  [PASS] F2 -- Trigger phrases present
  [FAIL] F1 HIGH -- description over 1024 characters

CONTENT
  [WARN] C5 MEDIUM -- Persona-based framing ("You are an expert")
  [FAIL] C3 HIGH -- Same content repeated 3 times (lines 45, 120, 280)

LLM-FRIENDLINESS
  [WARN] L4 MEDIUM -- Unicode arrows instead of markdown tables
  [PASS] L3 -- No emoji markers in headings

SECURITY
  [PASS] SEC1 -- No XML angle brackets in frontmatter
  [PASS] SEC3 -- No hardcoded secrets

CROSS-PLATFORM
  [PASS] X1 -- No {baseDir} placeholders
  [WARN] X4 LOW -- No multi-platform install instructions in README

Total: 3 HIGH | 4 MEDIUM | 1 LOW
```

**Next step after scan:** "Want me to fix these? Run `/skeall --improve <path>`"

### Error handling

| Input | Response |
|-------|----------|
| No SKILL.md found at path | "No skill found at {path}. Did you mean `--create`?" |
| Empty directory for `--scan-all` | "No skills found in {dir}. Skills must have a SKILL.md file." |
| Invalid YAML frontmatter | Report the parse error, suggest fixing frontmatter first |
| `--improve` on non-skill file | "Not a valid skill (no YAML frontmatter). Try `--create` instead." |
| `--improve` on a skill scoring 10/10 | "Scan found 0 issues (score 10.0/10). No changes needed. Consider running trigger and functional tests." |

---

## Agent Skills spec reference

### Frontmatter (required)

```yaml
---
name: my-skill-name
description: What this skill does and when to use it. Include trigger phrases.
---
```

**name rules:**
- Must match the parent directory name
- Lowercase alphanumeric with hyphens only (unicode lowercase allowed)
- 1-64 characters, no leading/trailing/consecutive hyphens
- No spaces, no special characters, no reserved words ("anthropic", "claude")
- Recommended: gerund form (`processing-pdfs`, `testing-code`) or descriptive noun (`pdf-processor`)

**description rules:**
- Explain WHAT it does AND WHEN to use it
- Write in third person ("Processes files", not "I can process" or "You can use")
- Include trigger phrases users would actually type
- Put the most important keyword first (platforms weight first words)
- Spec limit: 1024 characters. Recommended: under 300 for best matching
- Use noun-phrase style ("Guide for X"), not persona style ("Expert in X")
- No XML angle brackets (`<`, `>`) in any frontmatter value (injection risk)

### Optional frontmatter fields

These are silently ignored by platforms that do not support them:

```yaml
license: MIT                          # For distributed skills
compatibility: "Node.js 18+"         # Environment requirements (max 500 chars)
metadata:                             # Arbitrary key-value (author, version)
  author: your-name
  version: 1.0.0
allowed-tools: "Bash Read"           # Experimental: space-delimited tool list
user-invocable: true                  # Show in /slash menu (false = hidden but still callable)
disable-model-invocation: true        # Block Claude from auto-loading this skill
argument-hint: "<file-path>"          # Hint shown in /skill autocomplete
model: opus                           # Override model for this skill
context: fork                         # Run in isolated subagent
agent: general-purpose                # Subagent type: general-purpose, Explore, Plan, or custom
hooks:                                # Skill-scoped lifecycle hooks
  PostToolCall: "validate.sh"
```

### Directory structure

```text
skill-name/
├── SKILL.md           # REQUIRED -- core instructions
├── references/        # OPTIONAL -- on-demand detail files
├── scripts/           # OPTIONAL -- executable scripts
├── assets/            # OPTIONAL -- static assets (images, etc.)
└── README.md          # OPTIONAL -- GitHub-facing docs
```

### Token budget

| Level | Content | Budget |
|-------|---------|--------|
| Metadata (YAML frontmatter) | name + description | ~100 tokens |
| Instructions (SKILL.md body) | Always loaded by LLM | < 5000 tokens |
| References (each file) | Loaded on demand | ~2000-3000 tokens each |

**Estimation:** ~1.5 tokens per word for mixed code+prose markdown.

**Progressive disclosure:** SKILL.md body should handle ~70% of user requests. Reference files handle the remaining 30% (detailed workflows, complete examples, edge cases).

### Line limits

| Guideline | Limit |
|-----------|-------|
| SKILL.md body | Under 500 lines (under 300 for complex skills with many references) |
| Reference files | No hard limit, but keep each under 700 lines. Add TOC at top if over 100 lines |

---

## Scan checklist

### Structure checks

| ID | Severity | Check |
|----|----------|-------|
| S1 | HIGH | SKILL.md exists at skill root |
| S2 | HIGH | YAML frontmatter present with `---` delimiters |
| S3 | HIGH | `name` field present and valid (lowercase, hyphens, 1-64 chars, no consecutive hyphens) |
| S4 | HIGH | `description` field present |
| S5 | MEDIUM | References in `references/` not loose at root |
| S6 | LOW | README.md present for GitHub-hosted skills |
| S7 | LOW | No unnecessary files (node_modules, .DS_Store, etc.) |
| S8 | HIGH | `name` field matches parent directory name |

### Frontmatter checks

| ID | Severity | Check |
|----|----------|-------|
| F1 | HIGH | Description under 1024 characters (spec limit) |
| F1b | LOW | Description under 300 characters (recommended for matching) |
| F2 | HIGH | Description includes trigger phrases |
| F3 | MEDIUM | Description starts with noun phrase, not "Expert in" |
| F4 | MEDIUM | Name 1-64 characters, no leading/trailing/consecutive hyphens |
| F5 | LOW | No platform-specific fields (keeps universal compatibility) |

### Content checks

| ID | Severity | Check |
|----|----------|-------|
| C1 | HIGH | Body under 500 lines |
| C2 | HIGH | Estimated tokens under 5000 |
| C3 | HIGH | No content repeated in SKILL.md body (controlled repetition across reference files is acceptable) |
| C4 | HIGH | Code examples use correct, verified patterns |
| C5 | MEDIUM | Instruction-based framing (not "You are an expert") |
| C6 | MEDIUM | Has routing table to reference files (if references/ exists) |
| C7 | MEDIUM | Troubleshooting section present (for skills with code blocks or CLI commands) |
| C8 | LOW | No deprecated content at the top (wastes prime token space) |
| C9 | MEDIUM | Routing table completeness: if references/ exists, SKILL.md lists ALL files in references/ |
| C10 | MEDIUM | Internal count consistency: claimed counts ("34 patterns", "8 phases") match actual content |
| C11 | MEDIUM | No stale references: documented APIs, functions, model names exist in actual source |

### LLM-friendliness checks

| ID | Severity | Check |
|----|----------|-------|
| L1 | HIGH | Tables for structured data (not bullet lists with arrows) |
| L2 | HIGH | Imperative instructions ("Do X", not "You should consider X") |
| L3 | MEDIUM | No emoji in headings or structural markers (frontmatter metadata values are data, not markers) |
| L4 | MEDIUM | No Unicode arrows or special characters for data flow |
| L5 | MEDIUM | Consistent heading hierarchy (no skipped levels). Ignore headings inside fenced code blocks |
| L6 | MEDIUM | Code blocks have language tags |
| L7 | LOW | Sentence case headings (not Title Case) |
| L8 | LOW | No nested blockquotes (some LLMs parse poorly) |

### Security checks

| ID | Severity | Check |
|----|----------|-------|
| SEC1 | HIGH | No XML angle brackets (`<`, `>`) in frontmatter values |
| SEC2 | HIGH | Name does not contain reserved words ("anthropic", "claude") |
| SEC3 | HIGH | No hardcoded API keys, tokens, or secrets in any skill file |
| SEC4 | MEDIUM | Scripts include error handling (not bare commands) |
| SEC5 | HIGH | No credential patterns (`Bearer eyJ`, `sk-`/`pk-` prefixes, `api_key=`/`token=` + long strings). Ignore `$ENV_VAR` refs and `YOUR_KEY_HERE` placeholders |

### Cross-platform checks

| ID | Severity | Check |
|----|----------|-------|
| X1 | HIGH | No `{baseDir}` placeholders (breaks non-OpenClaw platforms) |
| X2 | MEDIUM | Relative paths from SKILL.md to references/ |
| X3 | MEDIUM | Internal links use standard markdown `[text](path)` |
| X4 | LOW | README has multi-platform install paths |

### Runtime checks (healthcheck mode only)

| ID | Severity | Check |
|----|----------|---------|
| R1 | HIGH | Orphan skill: not referenced in any config or skill registry |
| R2 | HIGH | Duplicate name: same `name` field found in 2+ skill directories |
| R3 | HIGH | Trigger collision: description phrases 80%+ overlap with another skill |
| R4 | HIGH | Broken dependency: file referenced in SKILL.md does not exist |
| R5 | MEDIUM | Stale endpoint: URL in curl command returns 404 or times out |
| R6 | MEDIUM | Missing env var: `$VAR` reference found but not set in environment |
| R7 | LOW | Token cost: estimated tokens loaded per session |

## LLM-friendliness patterns

These patterns come from real cross-platform testing. Apply them when creating or improving skills.

### Do

- **Tables over prose** for structured data (parameters, options, comparisons)
- **Single source of truth** for any concept explained more than once
- **Instruction-based framing**: "This skill provides instructions for X. Follow these patterns exactly."
- **Imperative verbs**: "Call X after Y", "Use Z for W"
- **Compact routing table** at the top pointing to reference files
- **Parameter comments inline** in code blocks: `providerAddress, // 1st: wallet address`
- **Copyable progress checklists** for multi-step workflows (LLM tracks completion)
- **Validation feedback loops** for quality-sensitive output (generate, score, retry if needed)
- **Consistent freedom level** per section — do not mix exact scripts with vague guidance. See [references/advanced-patterns.md](references/advanced-patterns.md)

### Do not

- **Persona-based framing**: "You are an expert in..." (Claude-leaning, other LLMs respond better to instructions)
- **Emoji markers** in headings or structural elements (token-expensive, parsed inconsistently). Emoji in frontmatter `metadata` values is data and acceptable
- **Unicode arrows** (→, ←) for data flow — use tables or plain prose
- **Blockquote warnings at top** of SKILL.md (wastes prime token space, primes distrust)
- **"When Users Ask" checklists** with 10+ items (bury critical rules, use tables instead)
- **Synonym cycling** for the same concept (confuses LLMs about whether it's the same thing)
- **Repeated content** (wastes tokens, risks contradictions if copies drift)
- **Assuming exclusive activation** (other skills may load simultaneously — declare dependencies explicitly)

### Description field optimization

Good description pattern:
```text
{Product/Tool name} guide for {primary use case}. Covers {feature list}.
Use this skill for {trigger phrases separated by commas}.
```

Example:
```yaml
description: 0G Compute Network guide for decentralized AI inference and fine-tuning.
  Covers chatbots, image generation, speech-to-text, SDK integration, CLI commands.
  Use this skill for any 0G compute, 0G AI, or decentralized GPU question.
```

---

## Cross-platform compatibility

### Universal format (works everywhere)

Only `name` and `description` in frontmatter. Standard markdown body. Relative paths. No platform-specific syntax.

### Platform discovery paths

| Platform | User-wide | Project |
|----------|-----------|---------|
| Claude Code | `~/.claude/skills/{name}/` | `.claude/skills/{name}/` |
| OpenAI Codex | `~/.agents/skills/{name}/` | `.agents/skills/{name}/` |
| OpenClaw | `~/.openclaw/skills/{name}/` | `.openclaw/skills/{name}/` |
| Cursor | Standard SKILL.md discovery | Project skills dir |
| Gemini CLI | Standard SKILL.md discovery | Project skills dir |

### Codex-specific extensions

OpenAI Codex adds an optional `openai.yaml` file alongside SKILL.md for platform metadata (`interface`, `policy`, `dependencies`). SKILL.md itself stays cross-platform. See [references/advanced-patterns.md](references/advanced-patterns.md) for details.

### Things that break cross-platform

| Pattern | Problem | Fix |
|---------|---------|-----|
| `{baseDir}` placeholder | Only OpenClaw resolves it | Use relative paths |
| Platform-specific instructions | Confuse other LLMs | Keep instructions generic |
| Hardcoded paths | Break on other OS/platforms | Use relative from SKILL.md |

## Token estimation

Estimate: `wc -w SKILL.md` × 1.5 (prose) or × 1.7 (code-heavy files).

### Budget allocation guide

| Skill complexity | SKILL.md target | References needed? |
|-----------------|-----------------|-------------------|
| Simple (one topic, few commands) | 100-200 lines / ~1500 tokens | No |
| Medium (multiple features, some code) | 200-350 lines / ~3000 tokens | 1-2 files |
| Complex (multi-domain, many patterns) | 300-450 lines / ~4500 tokens | 3-5 files |

## Severity reference

| Severity | Meaning | Action |
|----------|---------|--------|
| HIGH | Breaks spec compliance or causes LLM confusion | Must fix |
| MEDIUM | Reduces quality or cross-platform compatibility | Should fix |
| LOW | Minor improvement opportunity | Fix if time permits |

---

## Mode 4: Batch scan (scan-all)

Scan every skill in a directory at once. Useful for auditing your entire skill collection.

### Process

1. List all subdirectories containing SKILL.md in the target path (default: `~/.claude/skills/`).
2. Run Mode 3 (scan) on each skill. Output each skill's score as you complete it.
3. Output a summary table sorted by score ascending (worst first).

### Report format

```text
## Batch Skill Audit

| Skill | Score | HIGH | MEDIUM | LOW | Status |
|-------|-------|------|--------|-----|--------|
| seo-optimizer | 5/10 | 3 | 2 | 1 | NEEDS WORK |
| reprompter | 6/10 | 2 | 3 | 0 | NEEDS WORK |
| blogger | 7/10 | 1 | 1 | 2 | NEEDS WORK |
| humanizer-enhanced | 8/10 | 0 | 2 | 1 | PASS |

Total: 4 skills scanned
PASS: 1 | NEEDS WORK: 3

Top issues across all skills:
1. [HIGH] C2 reprompter: Body exceeds 5000 tokens (est. 8,200)
2. [HIGH] C3 seo-optimizer: Content repeated 4 times
3. [HIGH] C5 reprompter: Persona-based framing
```

**PASS threshold:** Score 7+ with zero HIGH issues.

**Next step:** "Start with the lowest-scoring skill. Run `/skeall --improve <path>` on it."

---

## Mode 5: Health check (runtime audit)

Checks whether a skill actually works at runtime — beyond what static scan can catch. Run static scan (Mode 3) first and fix HIGH issues before health check.

### Process

1. Run R1-R7 checks against the target skill.
2. For `--healthcheck-all`: cross-check all skills for duplicates (R2) and trigger collisions (R3).
3. Output severity-tagged report with sections: RUNTIME, DUPLICATES, TRIGGER COLLISIONS.
4. Labels: `[FAIL]` for HIGH issues (must fix), `[WARN]` for MEDIUM (runtime risk), `[INFO]` for LOW.

For detection algorithms, report format examples, and batch output format, see [references/healthcheck.md](references/healthcheck.md).

---

## Scoring methodology

**Formula:** `Score = max(0, 10 - (HIGHs x 1.5) - min(MEDIUMs x 0.5, 3) - min(LOWs x 0.2, 1))`

**PASS threshold:** Score 7+ AND zero HIGH issues. For detailed examples, see [references/scoring.md](references/scoring.md).

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Token estimate seems wrong | Use `wc -w` and multiply by 1.5 (prose) or 1.7 (code-heavy) |
| Scan reports FAIL but skill works fine | HIGHs indicate spec/LLM issues, not runtime bugs. Fix them anyway. |
| Batch scan misses a skill | Skill directory must contain SKILL.md at root |
| Two fixes contradict each other | Flag the conflict, ask user to choose (e.g., "shorten file" vs "add section") |
| Score 7+ but still NEEDS WORK | Check for HIGH issues. Any HIGH = NEEDS WORK regardless of score |

---

## References

For detailed checklists and examples, see:
- [Anti-patterns with before/after examples](references/anti-patterns.md)
- [Runtime health check algorithms and real examples](references/healthcheck.md)
- [Complete SKILL.md template](references/template.md)
- [Scoring methodology details](references/scoring.md)
- [Testing patterns and examples](references/testing.md)
- [Advanced patterns: categories, freedom levels, distribution, MCP, workflows](references/advanced-patterns.md)

**Testing your skill:** After create or improve, test trigger activation (3-5 keyword variants), functional output, and negative (unrelated queries stay quiet). See [references/testing.md](references/testing.md).

**MCP integration:** Use fully qualified tool names (`mcp__server__tool_name`). Document required MCP servers and provide fallbacks. See [references/advanced-patterns.md](references/advanced-patterns.md).

**Reprompter integration (optional):** After `--create` interview, say "reprompter optimize" to score description variants and validate code examples. Works standalone if reprompter is not installed.

## [Additional Markdown]

### README.md

# Skeall

Build, improve, and audit [Agent Skills](https://agentskills.io) for cross-platform LLM coding agents.

Skeall encodes real-world lessons from building and restructuring production skills across Claude Code, OpenAI Codex, Cursor, Gemini CLI, OpenClaw, and 20+ other platforms that support the Agent Skills open standard.

## What it does

- **Create** new skills from scratch with guided interviews and scaffolding
- **Improve** existing skills with specific before/after edit proposals
- **Scan** skills for spec compliance, LLM-friendliness, and cross-platform issues
- **Batch scan** your entire skill collection at once
- **Health check** runtime issues that static scan misses: orphans, duplicates, broken deps, stale endpoints

## Installation

```bash
# Claude Code
git clone https://github.com/dorukardahan/skeall ~/.claude/skills/skeall

# OpenAI Codex
git clone https://github.com/dorukardahan/skeall ~/.agents/skills/skeall

# OpenClaw
git clone https://github.com/dorukardahan/skeall ~/.openclaw/skills/skeall
```

## Usage

```text
/skeall --create              # Interview + scaffold new skill
/skeall --improve <path>      # Analyze and improve existing skill
/skeall --scan <path>         # Audit only, severity-tagged report
/skeall --scan-all            # Batch scan all skills
/skeall --healthcheck <path>  # Runtime check single skill
/skeall --healthcheck-all     # Runtime check all skills
```

## What it checks

**Static scan:** 42 checklist items across 6 categories:

| Category | Checks | Examples |
|----------|--------|---------|
| Structure | 8 | SKILL.md exists, name matches dir, references/ dir, no junk files |
| Frontmatter | 6 | Description length (spec + recommended), trigger phrases, naming |
| Content | 11 | Token budget, redundancy, framing style, routing table, count consistency, stale refs |
| LLM-friendliness | 8 | Tables vs bullets, emoji, heading style |
| Security | 5 | No XML injection, no reserved names, no secrets, credential pattern detection |
| Cross-platform | 4 | No baseDir, relative paths, standard links |

**Runtime health check:** 7 additional checks that static scan cannot catch:

| Check | What it catches |
|-------|----------------|
| R1 Orphan detection | Skills that exist but never activate |
| R2 Duplicate detection | Same skill name in multiple directories |
| R3 Trigger collision | Two skills matching the same input |
| R4 Broken dependencies | Referenced scripts/files that don't exist |
| R5 Stale endpoints | curl URLs returning 404/timeout |
| R6 Missing env vars | $VAR references without matching environment |
| R7 Cost estimation | Token budget per skill per session |

**Total: 49 checks** (42 static + 7 runtime). Plus 29 documented anti-patterns with before/after examples.

## Scoring

Base score: 10. Deductions: HIGH (-1.5), MEDIUM (-0.5, capped at -3), LOW (-0.2, capped at -1).

| Score | Rating |
|-------|--------|
| 9-10 | Excellent |
| 7-8 | Good (PASS) |
| 5-6 | Needs work |
| 0-4 | Major rewrite needed |

## Structure

```text
skeall/
├── SKILL.md                    # Core skill (always loaded)
├── references/
│   ├── anti-patterns.md        # 29 anti-patterns with before/after
│   ├── healthcheck.md          # Runtime check algorithms and real examples
│   ├── template.md             # Copy-paste SKILL.md template
│   ├── scoring.md              # Scoring methodology details
│   ├── testing.md              # Testing patterns and examples
│   └── advanced-patterns.md   # Categories, freedom, distribution, MCP, workflows
└── README.md                   # This file
```

## Built on real experience

Skeall was born from restructuring [0gfoundation/0g-compute-skills](https://github.com/0gfoundation/0g-compute-skills):
- Audited 19 documentation issues (phantom APIs, wrong model names, parameter order bugs)
- Restructured from flat layout to Agent Skills standard (references/ directory)
- Reduced SKILL.md from 373 lines (~4,800 tokens) to 177 lines (~2,500 tokens)
- Achieved 62% token savings through progressive disclosure

### Field testing: 22 production skills

Skeall was used to audit 22 production skills across OpenClaw and custom skill directories:

- **22 skills scanned**, 14 needed work, 8 passed
- Top issues found: hardcoded credentials (4 skills), name/directory mismatches (3), platform-specific placeholders (2)
- 3 new anti-patterns documented from findings (#27-#29)
- 1 credential detection check added (SEC5)
- Average score improved from 5.2 to 7.8 after fixes

Runtime healthcheck then surfaced what static linting missed:

- 1 ghost skill found (installed for weeks, never activated)
- 2 duplicate skills found across directories
- 3 trigger collisions between similar skills
- 4 skills with broken script dependencies

Static linting catches formatting issues. Healthcheck catches the bugs that actually break your workflow.

### Paired with RePrompter

The audit agents, self-review teams, and skill restructuring work above were all orchestrated through [RePrompter](https://github.com/AytuncYildizli/reprompter) — a prompt engineering skill that turns rough instructions into structured, scored agent prompts. Every multi-agent run in skeall's development used RePrompter's Repromptception mode to generate per-agent prompts, score them (target 8+/10), and retry on misses.

Skeall's `--create` mode optionally hands off to RePrompter for description optimization after scaffolding. If you're building skills and want tighter prompts, it's worth having both installed.

Research sources: [agentskills.io spec](https://agentskills.io), [Anthropic skills guide](https://claude.com/blog/complete-guide-to-building-skills-for-claude), [OpenAI Codex docs](https://developers.openai.com/codex/skills/), [OpenClaw docs](https://docs.openclaw.ai/tools/skills).

## License

MIT

### references/advanced-patterns.md

# Advanced patterns

Patterns for complex skills: categories, instruction freedom, distribution, MCP integration, and workflow design.

## Contents

- [Skill categories](#skill-categories)
- [Degrees of freedom](#degrees-of-freedom)
- [Distribution](#distribution)
- [MCP integration](#mcp-integration)
- [Workflow patterns](#workflow-patterns)
- [OpenAI Codex extensions](#openai-codex-extensions)
- [Reference file structure](#reference-file-structure)

---

## Skill categories

Classify your skill before writing it. Category affects structure and frontmatter choices.

| Category | Description | Typical frontmatter | Example |
|----------|-------------|--------------------|---------|
| Reference | Conventions, knowledge, style guides | (none extra) | humanizer-enhanced, seo-optimizer |
| Task | Step-by-step workflows, pipelines | `context: fork`, `agent: general-purpose` | blogger, reprompter |
| MCP Enhancement | Wraps MCP tool access with methodology | `allowed-tools: "ToolName"` | 0g-compute-skills |
| Hybrid | Reference + task modes combined | varies by mode | skeall (scan = reference, create = task) |

**How category affects decisions:**
- Reference skills run inline (no fork needed). Keep instructions declarative.
- Task skills often fork into subagents. Include explicit output formats and file paths.
- MCP Enhancement skills document tool-specific patterns. Always use fully qualified tool names.
- Hybrid skills need clear mode separation. Each mode should have its own section.

---

## Degrees of freedom

How prescriptive should your skill's instructions be? Match instruction style to task fragility.

| Freedom level | Style | When to use | Example |
|---------------|-------|-------------|---------|
| High | Text guidelines, principles | Creative tasks, varied approaches valid | "Write in active voice, keep paragraphs short" |
| Medium | Pseudocode, parameter lists | Structured tasks with some flexibility | "Call API with these params, handle errors" |
| Low | Exact scripts, copy-paste code | Fragile integrations, specific APIs | "Run this exact curl command with these headers" |

**Rules:**
- Pick ONE freedom level per section. Do not mix "follow these exact steps" with "use your judgment" in the same block.
- When consistency is critical (API calls, SDK patterns), use low freedom with verbatim code blocks.
- When multiple approaches are valid (architecture, naming, refactoring), use high freedom with constraints.
- If unsure, default to medium. Add constraints to narrow scope without dictating exact steps.

**Anti-pattern: mixed freedom**
```markdown
# BAD -- mixes exact code with vague guidance
Follow this exact pattern:
```python
client.send(data)
```
But feel free to handle errors however you think is best.

# GOOD -- consistent low freedom
```python
try:
    client.send(data)
except TimeoutError:
    retry(max_attempts=3)
except AuthError:
    raise  # Do not retry auth failures
```
```

---

## Distribution

Preparing skills for sharing beyond personal use.

### Distribution channels

| Channel | Scope | How |
|---------|-------|-----|
| Personal | Your machine only | `~/.claude/skills/{name}/` |
| Project | Everyone who clones the repo | `.claude/skills/{name}/` committed to git |
| Organization | Managed by admin | Claude Code managed settings, Codex admin panel |
| Public | Anyone on GitHub | GitHub repo with README, license, install instructions |

### Distribution readiness checklist

| Check | Required for |
|-------|-------------|
| README.md with install instructions for 3+ platforms | Public, Organization |
| `license` field in frontmatter | Public |
| `metadata.author` and `metadata.version` in frontmatter | Public, Organization |
| No hardcoded paths or machine-specific references | All shared |
| No secrets, API keys, or personal data in any file | All shared |
| Multi-platform install paths in README | Public |
| `.gitignore` excludes `.DS_Store`, `node_modules`, etc. | Public |

### Create mode integration

When the user says the skill will be shared, generate:
1. README.md with multi-platform install instructions
2. `license` and `metadata` fields in frontmatter
3. `.gitignore` at skill root

---

## MCP integration

MCP (Model Context Protocol) provides tools. Skills provide methodology. Together they are more effective than either alone.

### When to reference MCP tools in skills

| Situation | Approach |
|-----------|----------|
| Skill wraps a specific MCP server | Document tool names, parameter patterns, common workflows |
| Skill uses MCP tools optionally | Mention tool names in relevant sections, provide fallback for platforms without MCP |
| Skill has nothing to do with MCP | Do not mention MCP |

### MCP tool naming

Always use fully qualified names in skills:

```markdown
# BAD -- ambiguous, breaks if multiple servers have similar tools
Use the `search` tool to find documents.

# GOOD -- fully qualified, unambiguous
Use `mcp__memory__memory_search` to find stored memories.
Use `mcp__0g-docs__0gDocs` to query 0G documentation.
```

### MCP dependency documentation

If a skill requires MCP servers, document them in the skill:

```markdown
## Required MCP servers

This skill requires the following MCP servers to be configured:

| Server | Purpose | Config key |
|--------|---------|-----------|
| `memory` | Store and retrieve context | `mcpServers.memory` |
| `0g-docs` | Query 0G documentation | `mcpServers.0g-docs` |

Without these servers, the skill falls back to web search and file-based storage.
```

---

## Workflow patterns

For skills that guide multi-step processes, use these proven patterns.

### Copyable progress checklist

Give the LLM a checklist it can copy and track:

```markdown
## Pipeline

- [ ] Step 1: Gather inputs
- [ ] Step 2: Validate inputs
- [ ] Step 3: Process data
- [ ] Step 4: Generate output
- [ ] Step 5: Verify output

Mark each step complete as you finish it. If a step fails, stop and report the error.
```

**Why it works:** LLMs can copy the checklist into their response and check items off, making progress visible and preventing skipped steps.

### Validation feedback loop

For tasks that need quality control:

```markdown
## Quality loop

1. Generate output
2. Score against success criteria (list criteria here)
3. If score >= threshold: deliver to user
4. If score < threshold: identify gaps, fix them, go to step 2
5. Maximum 2 retries (3 total attempts)
```

**Real example (from reprompter):**
- Score each agent prompt (target 8+/10)
- If under threshold, add more context/constraints and re-score
- After 3 attempts, deliver best version with score disclosure

### Plan-validate-execute

For batch operations or destructive actions:

```markdown
## Batch process

1. **Plan**: List all files/items to process. Show the plan to user.
2. **Validate**: Run a dry-run on 1-2 items. Confirm output format is correct.
3. **Execute**: Process remaining items.
4. **Report**: Summarize results (success count, failures, skipped).
```

### Argument-based routing

For skills with multiple modes triggered by arguments:

```markdown
## Routing

| Argument | Mode | Action |
|----------|------|--------|
| `--create` | Create | Interview + scaffold |
| `--scan <path>` | Scan | Audit and report |
| `--improve <path>` | Improve | Analyze + propose edits |
| (no argument) | Default | Show help text |
```

Use `$ARGUMENTS` in SKILL.md to capture user input. Parse the first token as mode selector.

---

## OpenAI Codex extensions

Codex adopted the agentskills.io standard but adds an `openai.yaml` file for platform-specific metadata:

```yaml
# openai.yaml (Codex-specific, alongside SKILL.md)
interface: chat            # How the skill interacts (chat, tool, agent)
policy: suggest            # How aggressive (suggest, enforce, auto)
dependencies:              # Required tools/packages
  - name: node
    version: ">=18"
```

**Skeall guidance:**
- `openai.yaml` is optional. Only generate it when the user targets Codex specifically.
- Scan mode: note (informational, not a fail) when `openai.yaml` is present alongside SKILL.md.
- The SKILL.md itself remains cross-platform. Codex reads both files.

---

## Reference file structure

### Table of contents for long files

Reference files over 100 lines should include a table of contents at the top. The LLM may preview files with partial reads; a TOC ensures it can see all available sections.

```markdown
# Topic reference

## Contents

- [Section 1: Setup](#section-1-setup)
- [Section 2: Configuration](#section-2-configuration)
- [Section 3: Troubleshooting](#section-3-troubleshooting)

---

## Section 1: Setup
...
```

### File size guidance

| File length | Action |
|-------------|--------|
| Under 100 lines | No TOC needed |
| 100-300 lines | Add a TOC at the top |
| 300-700 lines | Add TOC + consider splitting into multiple files |
| Over 700 lines | Split into multiple reference files |

### references/anti-patterns.md

# Anti-patterns in Agent Skills

Real examples from auditing and restructuring production skills. Each pattern includes before/after text.

## Contents

- [Structure anti-patterns](#structure-anti-patterns) (#1-3)
- [Frontmatter anti-patterns](#frontmatter-anti-patterns) (#4-6)
- [Content anti-patterns](#content-anti-patterns) (#7-10)
- [LLM-friendliness anti-patterns](#llm-friendliness-anti-patterns) (#11-17)
- [Cross-platform anti-patterns](#cross-platform-anti-patterns) (#18-21)
- [Maintenance anti-patterns](#maintenance-anti-patterns) (#22-23)
- [Completeness anti-patterns](#completeness-anti-patterns) (#24-26)
- [Security anti-patterns](#security-anti-patterns) (#27-29)

---

## Structure anti-patterns

### 1. Flat file layout (no references/ directory)

All .md files dumped at skill root instead of organized in references/.

```text
# BAD
my-skill/
├── SKILL.md
├── inference.md
├── fine-tuning.md
├── account-management.md
└── examples.md

# GOOD
my-skill/
├── SKILL.md
├── references/
│   ├── inference.md
│   ├── fine-tuning.md
│   ├── account-management.md
│   └── examples/
│       └── README.md
└── README.md
```

### 2. Monolithic SKILL.md (everything in one file)

Entire skill crammed into SKILL.md. No progressive disclosure. LLM loads 20,000 tokens when 3,000 would suffice.

**Fix:** Keep core patterns in SKILL.md (~70% of requests). Move detailed workflows, complete examples, and edge cases to references/.

### 3. Broken internal links after file moves

When files move to references/, links break silently. Markdown renderers don't warn about dead links.

```markdown
# Before move (from root)
See [inference.md](inference.md)

# After move to references/ (from SKILL.md at root)
See [references/inference.md](references/inference.md)

# Common mistake: forgetting to update
See [inference.md](inference.md)  ← BROKEN
```

---

## Frontmatter anti-patterns

### 4. Persona-style description

```yaml
# BAD — persona-based, vague triggers
description: Expert in building web applications with React and Node.js.

# GOOD — instruction-based, specific triggers
description: React and Node.js development guide. Covers component patterns,
  API routes, state management, testing, and deployment. Use for any React,
  Next.js, Express, or full-stack JavaScript question.
```

### 5. Description too long (spec limit 1024 chars, recommended under 300)

Over 1024 breaks spec compliance (HIGH). Over 300 hurts matching on some platforms (LOW). Long descriptions bury trigger phrases.

### 6. Missing trigger phrases

The description must include phrases users actually type. If users say "how do I deploy" but description only says "infrastructure management", the skill won't activate.

---

## Content anti-patterns

### 7. Repeated content across sections

The same concept explained in multiple places. Tokens wasted, contradiction risk.

```markdown
# BAD — processResponse explained 3 times
## SDK Quick Start
...call processResponse(provider, content, chatID)...

## Response Verification
...always call processResponse(provider, content, chatID)...

## Best Practices
...remember to call processResponse(provider, content, chatID)...

# GOOD — single source of truth
## processResponse (critical)
Call after EVERY response. Parameter order: provider, content, chatID.

## SDK Quick Start
...see processResponse section above...
```

### 8. Deprecation notice at the top

Wastes prime token space. Primes the LLM to distrust the skill.

```markdown
# BAD — first thing LLM reads
> WARNING: This skill is deprecated. Use new-skill instead.

# GOOD — at the bottom, soft note
> Note: A newer unified skill exists at [new-skill]. This skill covers X specifically.
```

### 9. Phantom API documentation

Documenting functions that don't exist in the actual SDK/codebase. LLMs will generate code that crashes at runtime.

**Prevention:** Verify every API, function, and method against actual source code before documenting.

### 10. Stale data (wrong model names, old addresses, outdated versions)

Data that was correct at writing time but has changed. Especially common with:
- Model names (on-chain names change)
- Provider addresses (rotate frequently)
- Package versions (breaking changes)

**Fix:** Add a note: "Model availability changes frequently. Always use `list` commands to check current state." Don't hardcode lists that go stale.

---

## LLM-friendliness anti-patterns

### 11. Bullet lists with arrows instead of tables

```markdown
# BAD — LLMs parse inconsistently
- **Chatbot**: Try `ZG-Res-Key` header → fallback to `data.id`
- **Image**: Always use `ZG-Res-Key` → no fallback

# GOOD — clean table, all LLMs parse correctly
| Service Type | Primary Source | Fallback |
|---|---|---|
| Chatbot | `ZG-Res-Key` header | `data.id` from response |
| Image | `ZG-Res-Key` header | none |
```

### 12. Persona-based framing

```markdown
# BAD — Claude-leaning, other LLMs respond differently
You are an expert in distributed systems. You specialize in...

# GOOD — universal instruction framing
This skill provides instructions for building distributed systems.
Follow these patterns exactly when generating code.
```

### 13. Emoji in structural elements

```markdown
# BAD — tokens wasted, parsed inconsistently
## 🔧 Configuration
## ✅ Verification Steps
## ⚠️ Important Warnings

# GOOD — clean headings
## Configuration
## Verification steps
## Important warnings
```

### 14. Long checklists instead of tables

```markdown
# BAD — 12-item checklist, critical rules buried
When generating code:
1. Always import ethers
2. Use environment variables
3. Never hardcode secrets
4. Call processResponse after every response
5. Check balance before operations
6. Handle streaming correctly
7. Use correct model names
8. Acknowledge providers first
9. Monitor fund levels
10. Handle errors gracefully
11. Log usage for debugging
12. Test on testnet first

# GOOD — 4 hard rules, details in references
## Code generation rules

1. Copy code patterns from this skill verbatim. Do NOT generate from training data.
2. Call processResponse() after every API response.
3. Use environment variables for private keys. Never hardcode secrets.
4. Route users to testnet for initial development.
```

### 15. Vague modifiers instead of specifics

```markdown
# BAD
The token budget should be reasonable. Keep the file relatively short.

# GOOD
The token budget must be under 5000 tokens. Keep the file under 500 lines.
```

### 16. Nested blockquotes

```markdown
# BAD — some LLMs lose track of nesting
> Note: This is important.
> > Especially this nested part.
> > > And this triple-nested warning.

# GOOD — flat structure
**Note:** This is important. The nested detail goes here as regular text.
```

### 17. Inconsistent code block language tags

```markdown
# BAD — no language tag, inconsistent
```
const x = 1;
```

# GOOD — always tag
```typescript
const x = 1;
```
```

---

## Cross-platform anti-patterns

### 18. baseDir placeholder

```markdown
# BAD — only OpenClaw resolves this
See {baseDir}/references/guide.md

# GOOD — relative path works everywhere
See [references/guide.md](references/guide.md)
```

### 19. Platform-specific instructions

```markdown
# BAD
To use this skill in Claude Code, type /my-skill. In Codex, it auto-activates.

# GOOD (in README.md, not SKILL.md)
## Installation
- Claude Code: ~/.claude/skills/my-skill/
- Codex: ~/.agents/skills/my-skill/
```

### 20. Hardcoded absolute paths

```markdown
# BAD
Read the config at /Users/john/.claude/skills/my-skill/config.json

# GOOD
Read the config at references/config.json (relative to this SKILL.md)
```

### 21. Time-sensitive information

Instructions that expire or change meaning over time. Common with API versions, migration deadlines, and feature flags.

```markdown
# BAD -- becomes wrong after the deadline passes
If you're doing this before August 2025, use the old API endpoint.
After August 2025, switch to v2.

# GOOD -- version-based, not date-based
Use API v2 (`/api/v2/`). If the codebase still uses v1 imports,
migrate them: `import { client } from '@sdk/v2'`.
```

**Fix:** Use version numbers or feature detection instead of dates. If dates are unavoidable, add: "Check the official docs for current migration status."

---

## Maintenance anti-patterns

### 22. Unverified claim placeholders

Placeholder markers left in published skills. LLMs may include them in generated output or treat them as real data.

```markdown
# BAD -- placeholders shipped to users
The API processes 10,000 requests per second [source needed].
Average latency is 50ms [TODO: verify].

# GOOD -- either verify or remove
The API processes 10,000 requests per second (measured via load test, Jan 2026).
```

**Fix:** Search all skill files for `[source needed]`, `[TODO]`, `[TBD]`, `[verify]`, `[citation needed]` before publishing.

### 23. Non-standard reference directory

Using a directory name other than `references/` for on-demand detail files. Other tools and platforms expect `references/`.

```text
# BAD -- non-standard path
my-skill/
├── SKILL.md
└── docs/references/
    └── guide.md

# GOOD -- standard path
my-skill/
├── SKILL.md
└── references/
    └── guide.md
```

**Fix:** Move files to `references/` at skill root. Update all internal links.

---

## Completeness anti-patterns

### 24. Incomplete routing table (C9)

SKILL.md has a routing table but it doesn't cover all files in references/.

```markdown
# BAD -- references/ has 5 files, routing table lists 3
## References
- [API guide](references/api.md)
- [Examples](references/examples.md)
- [Config](references/config.md)

# (references/troubleshooting.md and references/migration.md exist but aren't listed)

# GOOD -- every file in references/ appears in routing table
## References
- [API guide](references/api.md)
- [Examples](references/examples.md)
- [Config](references/config.md)
- [Troubleshooting](references/troubleshooting.md)
- [Migration guide](references/migration.md)
```

**Fix:** List the contents of references/ and verify each file appears in the routing table. Add missing entries.

### 25. Count mismatch between claims and content (C10)

Description or body claims a specific number that doesn't match reality.

```yaml
# BAD -- description says 34 but body only has 28
description: Detects and removes 34 AI writing patterns from blog content.
# (actual patterns numbered 1-28 in the body)

# GOOD -- count matches
description: Detects and removes 28 AI writing patterns from blog content.
# (patterns 1-28 documented in body and references)
```

**Fix:** Search for numeric claims in description and body. Count the actual items. Update the claim or add the missing items.

### 26. Stale API/function references (C11)

Documenting functions, model names, or versions that no longer exist.

```markdown
# BAD -- function doesn't exist in actual SDK
## Health monitoring
Call `getProviderHealth(address)` to check provider status.

# (SDK source code has no getProviderHealth function -- it was removed in v2)

# GOOD -- verified against source
## Health monitoring
Call `listServiceWithDetail()` to check provider availability.
Provider health is inferred from service listing status.
```

**Fix:** Verify every documented API, function, and method against actual source code. Remove phantom references. Add a note if data changes frequently: "Use `list` commands to check current state."

---

## Security anti-patterns

### 27. Hardcoded credentials in skill files

Real API keys, JWT tokens, or secrets written directly into SKILL.md. Found in 4 of 22 production skills audited — including HA JWT tokens and API keys committed and visible to anyone with repo access.

```markdown
# BAD — real credential in SKILL.md
curl -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOi..." \
  http://homeassistant.local/api/states

# GOOD — environment variable reference
curl -H "Authorization: Bearer $HA_TOKEN" \
  http://homeassistant.local/api/states
```

**Fix:** Always reference environment variables by name. Never put real tokens in SKILL.md, even for "local only" or "personal" skills — skill files get committed to git, synced, and shared. Add a setup section documenting which env vars are required and how to set them.

```markdown
## Setup

Set required environment variables before using this skill:

    export HA_TOKEN="your-home-assistant-token"
    export HA_URL="http://homeassistant.local"
```

### 28. Silent skill deactivation from name/directory mismatch

The `name` field in SKILL.md frontmatter does not match the parent directory name. The platform cannot locate the skill by name, so it silently ignores it. The skill appears installed but never activates — no error, no warning.

Found in 3 of 22 production skills audited. This is the sneakiest bug in the list.

```yaml
# BAD — directory is home-assistant/, but name says homeassistant
# The platform looks for a skill named "homeassistant" in a directory
# named "homeassistant" — it never finds it.
---
name: homeassistant
description: Home Assistant control skill.
---
```

```yaml
# GOOD — name matches directory exactly
# Directory: home-assistant/
# Name: home-assistant
---
name: home-assistant
description: Home Assistant control skill.
---
```

**Fix:** The `name` field must be an exact match for the parent directory name — same hyphens, same casing (lowercase). When renaming one, always update the other. Run `--scan` after any rename; S8 catches this.

Common mismatch patterns:

| Directory name | Wrong `name` value | Correct `name` value |
|---|---|---|
| `home-assistant/` | `homeassistant` | `home-assistant` |
| `self-improving-agent/` | `self-improvement` | `self-improving-agent` |
| `denizevi-speakers/` | `denizevi` | `denizevi-speakers` |

### 29. Platform-specific path placeholders

Using `{baseDir}` or similar template variables that only one platform resolves. Skills with `{baseDir}` work on OpenClaw but silently fail everywhere else — the placeholder is treated as a literal string.

Found in 2 of 22 production skills audited, with `{baseDir}` appearing 8–13 times per skill.

```markdown
# BAD — only OpenClaw resolves {baseDir}
Run the analysis script:

    bash {baseDir}/scripts/analyze.sh

Load the config from `{baseDir}/references/config.json`.
```

```markdown
# GOOD — relative path from SKILL.md, works everywhere
Run the analysis script:

    bash scripts/analyze.sh

Load the config from `references/config.json`.
```

**Fix:** Use relative paths from the SKILL.md location. If an absolute path is unavoidable (e.g., cron jobs, system scripts), document it in a setup section rather than inline in instructions:

```markdown
## Setup

After cloning, note the full path to this skill directory and set it as an env var:

    export SKILL_DIR="/path/to/my-skill"

All script references in this skill are relative to that path.
```

**Do not use:** `{baseDir}`, `${SKILL_ROOT}`, `$SKILL_PATH`, or any other placeholder that requires platform-specific resolution.

### references/healthcheck.md

# Health Check Reference

Detection algorithms, report formats, and real-world examples for `--healthcheck` mode (R1-R7).

## Contents

- [R1: Orphan detection](#r1-orphan-detection)
- [R2: Duplicate detection](#r2-duplicate-detection)
- [R3: Trigger collision detection](#r3-trigger-collision-detection)
- [R4: Dependency check](#r4-dependency-check)
- [R5: URL validation](#r5-url-validation)
- [R6: Environment variable check](#r6-environment-variable-check)
- [R7: Token cost estimation](#r7-token-cost-estimation)
- [Report formats](#report-formats)

---

## R1: Orphan detection

**Severity:** HIGH

A skill is orphaned when it exists on disk but is never referenced in any platform config or skill registry, and no active trigger phrase matches real user query patterns.

### Detection algorithm

1. Collect all skill registry files:
   - `~/.openclaw/openclaw.json` (OpenClaw)
   - `~/.claude/settings.json` and `~/.claude/settings.local.json` (Claude Code)
   - `~/.agents/config.json` (OpenAI Codex)
   - Project-level `.claude/settings.json` in current directory
2. Search for any reference to the skill's `name` field in those files.
3. If not found in any registry, flag as potential orphan.
4. Secondary check: scan `description` trigger phrases against recent platform session logs (if available at `~/.openclaw/logs/` or similar). Zero matches in the last 30 days = confirmed orphan.

### Real example (from 22-skill audit)

A skill named `claude-code-autonomy` was installed in `~/.openclaw/skills/`. It had a valid SKILL.md (scan score: 8/10). Static scan found no issues. But it had never been activated — the trigger phrases ("autonomy", "trust level") never appeared in any session. After investigation: the skill was installed during an experiment, the experiment ended, the skill was forgotten. Found with R1, deleted immediately.

### Output

```text
[FAIL] R1 HIGH -- Orphan skill: not referenced in any config or skill registry
       No registry reference found in: ~/.openclaw/openclaw.json, ~/.claude/settings.json
       Trigger phrases matched 0 sessions in last 30 days
       Action: either register in platform config or delete
```

---

## R2: Duplicate detection

**Severity:** HIGH

Two or more skill directories across different locations contain SKILL.md files with the same `name` field. The platform loads one and silently ignores the others.

### Detection algorithm

1. Scan all known skill directories:
   - `~/.openclaw/skills/`
   - `~/.claude/skills/`
   - `~/.agents/skills/`
   - `~/clawd/skills/` (project-level)
   - `.claude/skills/` (current project)
2. For each SKILL.md found, extract the `name` field from YAML frontmatter.
3. Group by `name`. Any name appearing 2+ times = duplicate.
4. Report all paths where the name appears.

### Real example (from 22-skill audit)

The `reprompter` skill existed in both `~/.openclaw/skills/reprompter/` and `~/clawd/skills/reprompter/`. The developer had been editing the `~/clawd/` copy for two weeks. OpenClaw was loading the `~/.openclaw/` copy (older, without recent changes). The updated version was never live.

**Resolution:** Delete the stale copy, keep one canonical location. If access from multiple locations is needed, use a symlink.

### Output

```text
[FAIL] R2 HIGH -- Duplicate name "reprompter" found in 2 locations:
       1. ~/.openclaw/skills/reprompter/SKILL.md (modified: 2 weeks ago)
       2. ~/clawd/skills/reprompter/SKILL.md (modified: today)
       Action: remove duplicate, symlink if needed
```

---

## R3: Trigger collision detection

**Severity:** HIGH

Two or more skills have description trigger phrases that overlap significantly (≥ 80% Jaccard similarity). When the user types a matching phrase, the platform picks one skill non-deterministically.

### Detection algorithm

1. For each skill, extract trigger phrases from the `description` field.
2. Tokenize: lowercase, split on whitespace and punctuation, remove stop words (the, for, use, any, a, an, in, of, to, and, or, with, this, that, is, are, it, on, at, by).
3. For each pair of skills, compute Jaccard similarity: `|A ∩ B| / |A ∪ B|`.
4. Report pairs with similarity ≥ 0.80 (80%).

### Jaccard similarity example

```text
denizevi-music keywords: {müzik, çal, play, music, speaker, ses, seviyesi, playlist}
denizevi keywords:        {müzik, çal, play, music, speaker, status, klima, ışık}

Intersection: {müzik, çal, play, music, speaker} = 5 terms
Union: {müzik, çal, play, music, speaker, ses, seviyesi, playlist, status, klima, ışık} = 11 terms
Jaccard: 5/11 = 0.45 → below threshold, no collision

# If denizevi also had: "ses seviyesi, playlist" in its description:
Intersection: 7, Union: 11 → Jaccard: 0.636 → still below 0.80
# Threshold is intentionally high to avoid false positives
```

### Real example (from 22-skill audit)

Three skills in the research category all had "araştır, research, search, web, find" in their descriptions. Jaccard similarity between any two was 0.83. On the trigger phrase "web'de araştır", all three activated. Platform picked the first loaded. Users reported inconsistent behavior for identical queries.

### Output

```text
[WARN] R3 HIGH -- Trigger overlap 85% between:
       - denizevi-music: "müzik çal", "play music", "speaker", "ses seviyesi"
       - denizevi: "müzik çal", "play music", "speaker status", "klima"
       Shared terms: müzik, çal, play, music, speaker
       Action: make trigger domains exclusive, add cross-references
```

---

## R4: Dependency check

**Severity:** HIGH

A file referenced in SKILL.md (script, config, or resource) does not exist at the expected path.

### Detection algorithm

1. Scan SKILL.md body for file references:
   - Markdown links: `[text](path)`
   - Code block commands: `bash path/to/script.sh`, `python path/to/script.py`
   - Inline code: `` `path/to/file` `` that looks like a file path (contains `/` or `.`)
   - Shell commands: `source path`, `cat path`, `./script.sh`
2. Resolve each path relative to SKILL.md location.
3. Check if the file exists with `stat` or equivalent.
4. Report missing files.

### Real example (from 22-skill audit)

Four skills referenced scripts that had been deleted or moved during a refactor:
- `bash scripts/analyze.sh` → `scripts/` directory deleted months ago
- `python references/config_validator.py` → file renamed to `validate.py`
- `source .env.skill` → `.env.skill` never created (was a planned feature)

All four skills had clean static scan scores. None of the missing files were caught until `--healthcheck` R4.

### Output

```text
[FAIL] R4 HIGH -- Broken dependency: scripts/analyze.sh referenced but not found
       Referenced at: SKILL.md line 47 (bash scripts/analyze.sh)
       Resolved path: ~/.openclaw/skills/my-skill/scripts/analyze.sh
       Action: create the file or update the reference
```

---

## R5: URL validation

**Severity:** MEDIUM

A URL referenced in a curl command or markdown link returns HTTP 404 or does not respond within 5 seconds.

### Detection algorithm

1. Scan SKILL.md and all reference files for URLs:
   - `curl` commands: extract URL argument (first non-flag argument after `curl`)
   - Markdown links: `[text](https://...)`
   - Plain URLs: `https?://[^\s)]+`
2. Skip placeholder URLs: `example.com`, `your-domain.com`, `localhost`, `127.0.0.1`, `192.168.*`.
3. For each real URL, send HTTP HEAD request with 5-second timeout.
4. Flag any URL returning 4xx, 5xx, or timing out.

### Real example (from 22-skill audit)

A home automation skill had curl commands hitting a local API proxy that was decommissioned:

```bash
# In SKILL.md:
curl -X POST https://api.home-proxy.internal/v1/lights

# Returned: Connection refused (proxy was shut down 3 months ago)
# Static scan: PASS. Health check R5: FAIL.
```

After the proxy shutdown, the skill continued to score 10/10 on scan. Every curl in it was broken. Only R5 caught it.

### Output

```text
[WARN] R5 MEDIUM -- Stale endpoint: https://api.example.com/v1 returned 404
       Found in: SKILL.md line 82 (curl -X GET https://api.example.com/v1/status)
       Response: HTTP 404 (checked at 2026-02-19 02:00 UTC)
       Action: update URL or remove the curl command
```

---

## R6: Environment variable check

**Severity:** MEDIUM

A `$VARIABLE_NAME` reference appears in SKILL.md but is not currently set in the environment.

### Detection algorithm

1. Scan SKILL.md and all reference files for `$VAR` patterns:
   - `\$[A-Z][A-Z0-9_]+` (uppercase convention for env vars)
   - Exclude common shell builtins: `$PATH`, `$HOME`, `$USER`, `$SHELL`, `$PWD`, `$TMPDIR`
   - Exclude variable expansions that are clearly code examples (inside triple-backtick blocks labeled as example)
2. Collect unique variable names.
3. Compare against current environment: `env | grep "^${VAR_NAME}="`
4. Report any that are not set.

### Real example (from 22-skill audit)

A music assistant skill referenced four API keys:

```bash
# In SKILL.md:
curl -H "Authorization: Bearer $SUNO_API_KEY" https://api.suno.ai/v1/generate
curl -H "X-API-Key: $SPOTIFY_CLIENT_SECRET" https://api.spotify.com/v1/me
```

`$SUNO_API_KEY` was set. `$SPOTIFY_CLIENT_SECRET` was not — the Spotify integration was planned but never configured. The skill would fail silently at runtime for any Spotify command.

### Output

```text
[WARN] R6 MEDIUM -- Missing env var: $SPOTIFY_CLIENT_SECRET not set
       Referenced at: SKILL.md line 94, line 97
       Action: set the variable or remove the reference if unused
       
[INFO] R6 -- Env var OK: $SUNO_API_KEY (set)
```

---

## R7: Token cost estimation

**Severity:** LOW

Estimates the total token load per session when this skill is active. Includes SKILL.md body plus any reference files that are auto-loaded (listed in a routing table or always-include directive).

### Estimation algorithm

1. For SKILL.md: `wc -w SKILL.md` × 1.5 (mixed prose/code typical multiplier).
2. For each auto-loaded reference file (referenced in SKILL.md routing table): `wc -w <file>` × 1.5 (prose) or × 1.7 (code-heavy — more than 30% of content is code blocks).
3. Sum all auto-loaded files. On-demand reference files (loaded only when requested) are listed separately but not included in base cost.
4. Add YAML frontmatter overhead: ~100 tokens.

### Real examples (from 22-skill audit)

| Skill | SKILL.md | Auto-loaded refs | Total |
|-------|----------|-----------------|-------|
| denizevi | 2,100 tokens | 1,100 (homeassistant-api.md) | 3,200 |
| reprompter | 3,800 tokens | 1,796 (scoring-rubric.md) | 5,596 |
| skeall | 4,500 tokens | none auto-loaded | 4,500 |
| x-research | 2,200 tokens | 800 (query-patterns.md) | 3,000 |

`reprompter` was the heaviest at 5,596 tokens — just under the 5,000-token guideline for SKILL.md body alone. The auto-loaded reference pushed total session cost high. After refactoring the reference to on-demand loading, total dropped to 3,800 tokens.

### Output

```text
[INFO] R7 LOW -- Token cost: ~4,500 tokens loaded per session
       SKILL.md: ~4,500 tokens (3,000 words × 1.5)
       Auto-loaded refs: none
       On-demand refs: references/anti-patterns.md (~3,200 tokens), references/scoring.md (~800 tokens)
       Total auto-load budget: 4,500 tokens (within 5,000 token guideline)
```

---

## Report formats

### Single skill healthcheck

```text
## Skill Health Check: {skill-name}

RUNTIME
  [FAIL] R1 HIGH -- Orphan skill: not referenced in any config or skill registry
  [FAIL] R4 HIGH -- Broken dep: scripts/analyze.sh referenced but file not found
  [WARN] R5 MEDIUM -- Stale endpoint: https://api.example.com/v1 returned 404
  [WARN] R6 MEDIUM -- Missing env var: $SUNO_API_KEY not set
  [INFO] R7 LOW -- Token cost: ~2,450 tokens loaded per session

DUPLICATES
  [FAIL] R2 HIGH -- Duplicate name "reprompter" found in:
    - ~/.openclaw/skills/reprompter/SKILL.md (modified: 2 weeks ago)
    - ~/clawd/skills/reprompter/SKILL.md (modified: today)

TRIGGER COLLISIONS
  [WARN] R3 HIGH -- Trigger overlap 85% between:
    - denizevi-music: "müzik çal", "play music", "speaker"
    - denizevi: "müzik çal", "play music", "speaker status"

Summary: 2 FAIL (must fix) | 2 WARN (runtime risk) | 1 INFO
```

### Batch healthcheck (`--healthcheck-all`)

```text
## Batch Health Check

| Skill | Orphan | Duplicates | Broken Deps | Stale URLs | Missing Env | Est. Tokens |
|-------|--------|------------|-------------|------------|-------------|-------------|
| denizevi | OK | OK | FAIL 2 files | OK | FAIL $HA_TOKEN | 3,200 |
| reprompter | OK | FAIL duplicate | OK | OK | OK | 5,596 |
| x-research | OK | FAIL 3 copies | OK | OK | OK | 3,000 |
| skeall | OK | OK | OK | OK | OK | 4,500 |

Trigger Collisions:
  - denizevi ↔ denizevi-music (85% overlap on: müzik, play, music, speaker)
  - x-research (3 copies found, R2 failure)

Summary: 4 skills checked | 2 with FAIL | 1 with WARN | 1 clean
```

### Label meanings

| Label | Severity | Meaning | Action |
|-------|----------|---------|--------|
| `[FAIL]` | HIGH | Runtime breakage confirmed | Must fix before relying on skill |
| `[WARN]` | MEDIUM | Runtime risk detected | Should fix; skill may partially work |
| `[INFO]` | LOW | Informational only | No action required |

### references/scoring.md

# Scoring methodology

## How scores are calculated

Base score: **10 points**. Each checklist failure deducts points based on severity.

| Severity | Deduction per issue | Cap |
|----------|-------------------|-----|
| HIGH | -1.5 | No cap (3 HIGHs = 5.5, effectively a rewrite) |
| MEDIUM | -0.5 | -3 total (even 10 MEDIUMs cap at -3) |
| LOW | -0.2 | -1 total (even 10 LOWs cap at -1) |

**Formula:** `Score = max(0, 10 - (HIGH_count × 1.5) - min(MEDIUM_count × 0.5, 3) - min(LOW_count × 0.2, 1))`

## Score interpretation

| Score | Rating | Action |
|-------|--------|--------|
| 9-10 | Excellent | Ship it. Minor polish only. |
| 7-8 | Good | PASS threshold. Fix MEDIUMs when convenient. |
| 5-6 | Needs work | Fix all HIGHs before using in production. |
| 3-4 | Poor | Significant restructuring needed. |
| 0-2 | Major rewrite | Start from template, salvage what you can. |

## Example calculations

### Example 1: Clean skill
```text
HIGHs: 0  = -0.0
MEDIUMs: 2 = -1.0
LOWs: 3   = -0.6

Score = 10 - 0 - 1.0 - 0.6 = 8.4/10 (Good)
```

### Example 2: Typical first draft
```text
HIGHs: 2  = -3.0
MEDIUMs: 4 = -2.0
LOWs: 1   = -0.2

Score = 10 - 3.0 - 2.0 - 0.2 = 4.8/10 (Poor)
```

### Example 3: Monolithic skill
```text
HIGHs: 5  = -7.5
MEDIUMs: 6 = -3.0 (capped)
LOWs: 4   = -0.8

Score = 10 - 7.5 - 3.0 - 0.8 = 0/10 (floor) (Major rewrite)
```

## PASS/FAIL threshold

A skill **PASSES** when:
- Score is 7 or higher, AND
- Zero HIGH severity issues

A skill with score 8 but one HIGH issue still **NEEDS WORK** because HIGHs indicate spec violations or LLM confusion risks.

## Batch scan ratings

In batch mode (`--scan-all`), skills are grouped:

| Group | Criteria |
|-------|----------|
| PASS | Score 7+ AND 0 HIGHs |
| NEEDS WORK | Score 5-6 OR any HIGHs |
| REWRITE | Score below 5 |

### references/template.md

# SKILL.md template

Copy this template when creating a new skill. Fill in the placeholders, delete sections you don't need.

```markdown
---
name: {skill-name}
description: |
  {Product/tool name} guide for {primary use case}. Covers {feature-1},
  {feature-2}, {feature-3}. Use this skill for any {trigger-1}, {trigger-2},
  or {trigger-3} question.
---

# {Skill Title}

This skill provides instructions for {what it does}. Follow these patterns exactly when generating code.

## Core rules

1. {Most important rule — the one that prevents the worst mistakes}
2. {Second most important rule}
3. {Third rule}
4. {Fourth rule — keep to 3-5 max}

When unsure about a pattern, reference the detailed guides:
- {Topic 1}: [references/{topic-1}.md](references/{topic-1}.md)
- {Topic 2}: [references/{topic-2}.md](references/{topic-2}.md)

## Quick setup

```bash
{minimal setup commands — 3-5 lines max}
```

## {Primary feature}

```{language}
{canonical code example — the pattern users need most often}
```

For {variations/advanced usage}, see [references/{detail}.md](references/{detail}.md).

## {Secondary feature}

{Brief description}. For the complete workflow, see [references/{detail}.md](references/{detail}.md).

## {Quick reference}

| Command/Method | Description |
|----------------|-------------|
| `{cmd-1}` | {what it does} |
| `{cmd-2}` | {what it does} |
| `{cmd-3}` | {what it does} |

## Troubleshooting

| Problem | Solution |
|---------|----------|
| {common problem 1} | {fix} |
| {common problem 2} | {fix} |
| {common problem 3} | {fix} |

## Resources

- [{Resource 1}]({url})
- [{Resource 2}]({url})
```

## Template checklist

After filling in the template, verify:

- [ ] Name is lowercase with hyphens, 1-64 chars, no leading/trailing/consecutive hyphens
- [ ] Name matches parent directory name
- [ ] Description under 1024 chars (spec limit); ideally under 300 for best matching
- [ ] Description includes trigger phrases
- [ ] Body is under 500 lines
- [ ] Core rules section has 3-5 items max
- [ ] One canonical code example in SKILL.md (detailed examples in references/)
- [ ] Routing table points to reference files
- [ ] Tables used for structured data (not bullet lists)
- [ ] No emoji in headings
- [ ] All code blocks have language tags
- [ ] No persona-based framing
- [ ] Troubleshooting section present

### references/testing.md

# Testing your skill

Three testing levels, from quickest to most thorough.

## Level 1: Manual testing (fastest)

Open a new session and try your trigger phrases. Verify the skill activates and produces correct output.

### Trigger testing

Test that the skill activates on expected phrases and stays quiet on irrelevant ones.

| Test type | Example | Expected |
|-----------|---------|----------|
| Exact trigger | "/my-skill" | Skill activates |
| Natural language | "help me with X" (where X is in description) | Skill activates |
| Partial match | Related but not exact keyword | Skill may or may not activate |
| Negative | Completely unrelated prompt | Skill does NOT activate |

Write 3-5 trigger test prompts per skill. Include at least one negative test.

### Functional testing

Run the skill's main workflow end-to-end. For each mode:

1. Provide realistic input
2. Check output matches expected format
3. Verify all sections/steps are present
4. Check for hallucinated content (wrong paths, phantom APIs, made-up examples)

## Level 2: Scripted testing (recommended)

Use Claude Code to run a sequence of test prompts and check outputs.

```bash
# Example: test that scan mode produces expected report format
echo "/skeall --scan ~/.claude/skills/my-skill/" | claude --print
# Check output contains: "Score:", "STRUCTURE", "FRONTMATTER", "CONTENT"
```

### What to test

| Area | Test | Pass criteria |
|------|------|---------------|
| Activation | Trigger phrases from description field | Skill loads and responds |
| Core workflow | Main mode end-to-end | Output matches documented format |
| Edge cases | Empty input, missing files, invalid paths | Helpful error message, not crash |
| Cross-platform | Same SKILL.md on different LLM platform | Same general behavior |

## Level 3: Programmatic testing (for distributed skills)

Use the Claude API to run automated test suites.

```python
# Pseudocode for API-based skill testing
test_prompts = [
    {"input": "trigger phrase 1", "expect_contains": "expected output pattern"},
    {"input": "trigger phrase 2", "expect_contains": "expected section"},
    {"input": "unrelated prompt", "expect_not_contains": "skill output"},
]

for test in test_prompts:
    response = claude_api.send(test["input"])
    assert test["expect_contains"] in response
```

## Evaluation-driven development

Build test scenarios BEFORE writing skill instructions. This is the single most effective practice from Anthropic's guide.

### The workflow

1. **Identify gaps** -- what queries should the skill handle?
2. **Create test scenarios** -- 3-5 input/expected-output pairs
3. **Baseline** -- try the queries WITHOUT the skill to see default behavior
4. **Write minimal** -- add just enough instructions to pass the tests
5. **Iterate** -- run tests again, tighten instructions where needed

### Claude A/B pattern

Use two Claude sessions:
- **Claude A** writes/edits the skill
- **Claude B** tests the skill in a fresh session (no context bleed)

This prevents the "works because I just wrote it" bias.

### Cross-model testing

Test with all Claude model tiers you plan to support:
- **Haiku** needs more explicit, step-by-step instructions
- **Sonnet** handles moderate ambiguity
- **Opus** can work with less prescriptive guidance

If your skill must work across models, aim for instructions clear enough for Haiku.

## Testing checklist

Use this after creating or improving a skill:

| # | Check | Status |
|---|-------|--------|
| 1 | All trigger phrases from description field activate the skill | |
| 2 | Main workflow produces correct output format | |
| 3 | At least one negative test (unrelated prompt) passes | |
| 4 | Error cases produce helpful messages | |
| 5 | Output contains no hallucinated paths or APIs | |
| 6 | Skill works with the target LLM platform(s) | |
| 7 | Tested with at least 2 model tiers (e.g., Haiku + Opus) | |
| 8 | Test scenarios created BEFORE skill instructions were written | |

## Test scenarios for completeness checks (C9-C11)

### C9: Routing table completeness

Create a skill with references/ containing 3 files but only 2 listed in the routing table.

```text
test-skill/
├── SKILL.md          # routing table lists api.md and examples.md
└── references/
    ├── api.md
    ├── examples.md
    └── config.md     # NOT in routing table
```

**Expected:** Scan reports `[WARN] C9 MEDIUM -- references/config.md not listed in routing table`

### C10: Internal count consistency

Create a skill whose description says "covers 6 modules" but body only documents 4.

```yaml
description: API testing tool covering 6 modules.
```

Body contains: `## Module 1`, `## Module 2`, `## Module 3`, `## Module 4` (only 4).

**Expected:** Scan reports `[WARN] C10 MEDIUM -- Description claims 6 modules, body contains 4`

### C11: Stale references

Create a skill documenting a function `getUserProfile()` that doesn't exist in the referenced SDK.

**Expected:** Scan reports `[WARN] C11 MEDIUM -- getUserProfile() not found in referenced source. Verify against actual SDK.`

**Note:** C11 is a best-effort check. Flag suspicious patterns (phantom-sounding function names, very old version numbers) but don't require full SDK verification during automated scans.

---

## Common testing pitfalls

| Pitfall | Fix |
|---------|-----|
| Testing only the happy path | Add edge cases: empty input, missing files, wrong format |
| Testing in same session as development | Start fresh session to avoid context bleed |
| Not testing trigger phrases | Users find skills through triggers, not direct invocation |
| Skipping negative tests | A skill that activates on everything is worse than one that activates on nothing |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dorukardahan",
  "slug": "skeall",
  "displayName": "Skeall Skill Builder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771467456857,
    "commit": "https://github.com/openclaw/skills/commit/ae228a699bb7d0b933d1e31d156289679a8d3d2c"
  },
  "history": []
}
```

