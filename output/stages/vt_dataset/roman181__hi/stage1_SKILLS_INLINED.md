---
name: self-improvement
description: "Captures learnings, errors, and corrections to enable continuous improvement. Use when: (1) A command or operation fails unexpectedly, (2) User corrects Claude ('No, that's wrong...', 'Actually...'), (3) User requests a capability that doesn't exist, (4) An external API or tool fails, (5) Claude realizes its knowledge is outdated or incorrect, (6) A better approach is discovered for a recurring task. Also review learnings before major tasks."
---

# Self-Improvement Skill

Log learnings and errors to markdown files for continuous improvement. Coding agents can later process these into fixes, and important learnings get promoted to project memory.

## Quick Reference

| Situation | Action |
|-----------|--------|
| Command/operation fails | Log to `.learnings/ERRORS.md` |
| User corrects you | Log to `.learnings/LEARNINGS.md` with category `correction` |
| User wants missing feature | Log to `.learnings/FEATURE_REQUESTS.md` |
| API/external tool fails | Log to `.learnings/ERRORS.md` with integration details |
| Knowledge was outdated | Log to `.learnings/LEARNINGS.md` with category `knowledge_gap` |
| Found better approach | Log to `.learnings/LEARNINGS.md` with category `best_practice` |
| Similar to existing entry | Link with `**See Also**`, consider priority bump |
| Broadly applicable learning | Promote to `CLAUDE.md`, `AGENTS.md`, and/or `.github/copilot-instructions.md` |
| Workflow improvements | Promote to `AGENTS.md` (OpenClaw workspace) |
| Tool gotchas | Promote to `TOOLS.md` (OpenClaw workspace) |
| Behavioral patterns | Promote to `SOUL.md` (OpenClaw workspace) |

## OpenClaw Setup (Recommended)

OpenClaw is the primary platform for this skill. It uses workspace-based prompt injection with automatic skill loading.

### Installation

**Via ClawdHub (recommended):**
```bash
clawdhub install self-improving-agent
```

**Manual:**
```bash
git clone https://github.com/peterskoett/self-improving-agent.git ~/.openclaw/skills/self-improving-agent
```

### Workspace Structure

OpenClaw injects these files into every session:

```
~/.openclaw/workspace/
├── AGENTS.md          # Multi-agent workflows, delegation patterns
├── SOUL.md            # Behavioral guidelines, personality, principles
├── TOOLS.md           # Tool capabilities, integration gotchas
├── MEMORY.md          # Long-term memory (main session only)
├── memory/            # Daily memory files
│   └── YYYY-MM-DD.md
└── .learnings/        # This skill's log files
    ├── LEARNINGS.md
    ├── ERRORS.md
    └── FEATURE_REQUESTS.md
```

### Create Learning Files

```bash
mkdir -p ~/.openclaw/workspace/.learnings
```

Then create the log files (or copy from `assets/`):
- `LEARNINGS.md` — corrections, knowledge gaps, best practices
- `ERRORS.md` — command failures, exceptions
- `FEATURE_REQUESTS.md` — user-requested capabilities

### Promotion Targets

When learnings prove broadly applicable, promote them to workspace files:

| Learning Type | Promote To | Example |
|---------------|------------|---------|
| Behavioral patterns | `SOUL.md` | "Be concise, avoid disclaimers" |
| Workflow improvements | `AGENTS.md` | "Spawn sub-agents for long tasks" |
| Tool gotchas | `TOOLS.md` | "Git push needs auth configured first" |

### Inter-Session Communication

OpenClaw provides tools to share learnings across sessions:

- **sessions_list** — View active/recent sessions
- **sessions_history** — Read another session's transcript  
- **sessions_send** — Send a learning to another session
- **sessions_spawn** — Spawn a sub-agent for background work

### Optional: Enable Hook

For automatic reminders at session start:

```bash
# Copy hook to OpenClaw hooks directory
cp -r hooks/openclaw ~/.openclaw/hooks/self-improvement

# Enable it
openclaw hooks enable self-improvement
```

See `references/openclaw-integration.md` for complete details.

---

## Generic Setup (Other Agents)

For Claude Code, Codex, Copilot, or other agents, create `.learnings/` in your project:

```bash
mkdir -p .learnings
```

Copy templates from `assets/` or create files with headers.

## Logging Format

### Learning Entry

Append to `.learnings/LEARNINGS.md`:

```markdown
## [LRN-YYYYMMDD-XXX] category

**Logged**: ISO-8601 timestamp
**Priority**: low | medium | high | critical
**Status**: pending
**Area**: frontend | backend | infra | tests | docs | config

### Summary
One-line description of what was learned

### Details
Full context: what happened, what was wrong, what's correct

### Suggested Action
Specific fix or improvement to make

### Metadata
- Source: conversation | error | user_feedback
- Related Files: path/to/file.ext
- Tags: tag1, tag2
- See Also: LRN-20250110-001 (if related to existing entry)

---
```

### Error Entry

Append to `.learnings/ERRORS.md`:

```markdown
## [ERR-YYYYMMDD-XXX] skill_or_command_name

**Logged**: ISO-8601 timestamp
**Priority**: high
**Status**: pending
**Area**: frontend | backend | infra | tests | docs | config

### Summary
Brief description of what failed

### Error
```
Actual error message or output
```

### Context
- Command/operation attempted
- Input or parameters used
- Environment details if relevant

### Suggested Fix
If identifiable, what might resolve this

### Metadata
- Reproducible: yes | no | unknown
- Related Files: path/to/file.ext
- See Also: ERR-20250110-001 (if recurring)

---
```

### Feature Request Entry

Append to `.learnings/FEATURE_REQUESTS.md`:

```markdown
## [FEAT-YYYYMMDD-XXX] capability_name

**Logged**: ISO-8601 timestamp
**Priority**: medium
**Status**: pending
**Area**: frontend | backend | infra | tests | docs | config

### Requested Capability
What the user wanted to do

### User Context
Why they needed it, what problem they're solving

### Complexity Estimate
simple | medium | complex

### Suggested Implementation
How this could be built, what it might extend

### Metadata
- Frequency: first_time | recurring
- Related Features: existing_feature_name

---
```

## ID Generation

Format: `TYPE-YYYYMMDD-XXX`
- TYPE: `LRN` (learning), `ERR` (error), `FEAT` (feature)
- YYYYMMDD: Current date
- XXX: Sequential number or random 3 chars (e.g., `001`, `A7B`)

Examples: `LRN-20250115-001`, `ERR-20250115-A3F`, `FEAT-20250115-002`

## Resolving Entries

When an issue is fixed, update the entry:

1. Change `**Status**: pending` → `**Status**: resolved`
2. Add resolution block after Metadata:

```markdown
### Resolution
- **Resolved**: 2025-01-16T09:00:00Z
- **Commit/PR**: abc123 or #42
- **Notes**: Brief description of what was done
```

Other status values:
- `in_progress` - Actively being worked on
- `wont_fix` - Decided not to address (add reason in Resolution notes)
- `promoted` - Elevated to CLAUDE.md, AGENTS.md, or .github/copilot-instructions.md

## Promoting to Project Memory

When a learning is broadly applicable (not a one-off fix), promote it to permanent project memory.

### When to Promote

- Learning applies across multiple files/features
- Knowledge any contributor (human or AI) should know
- Prevents recurring mistakes
- Documents project-specific conventions

### Promotion Targets

| Target | What Belongs There |
|--------|-------------------|
| `CLAUDE.md` | Project facts, conventions, gotchas for all Claude interactions |
| `AGENTS.md` | Agent-specific workflows, tool usage patterns, automation rules |
| `.github/copilot-instructions.md` | Project context and conventions for GitHub Copilot |
| `SOUL.md` | Behavioral guidelines, communication style, principles (OpenClaw workspace) |
| `TOOLS.md` | Tool capabilities, usage patterns, integration gotchas (OpenClaw workspace) |

### How to Promote

1. **Distill** the learning into a concise rule or fact
2. **Add** to appropriate section in target file (create file if needed)
3. **Update** original entry:
   - Change `**Status**: pending` → `**Status**: promoted`
   - Add `**Promoted**: CLAUDE.md`, `AGENTS.md`, or `.github/copilot-instructions.md`

### Promotion Examples

**Learning** (verbose):
> Project uses pnpm workspaces. Attempted `npm install` but failed. 
> Lock file is `pnpm-lock.yaml`. Must use `pnpm install`.

**In CLAUDE.md** (concise):
```markdown
## Build & Dependencies
- Package manager: pnpm (not npm) - use `pnpm install`
```

**Learning** (verbose):
> When modifying API endpoints, must regenerate TypeScript client.
> Forgetting this causes type mismatches at runtime.

**In AGENTS.md** (actionable):
```markdown
## After API Changes
1. Regenerate client: `pnpm run generate:api`
2. Check for type errors: `pnpm tsc --noEmit`
```

## Recurring Pattern Detection

If logging something similar to an existing entry:

1. **Search first**: `grep -r "keyword" .learnings/`
2. **Link entries**: Add `**See Also**: ERR-20250110-001` in Metadata
3. **Bump priority** if issue keeps recurring
4. **Consider systemic fix**: Recurring issues often indicate:
   - Missing documentation (→ promote to CLAUDE.md or .github/copilot-instructions.md)
   - Missing automation (→ add to AGENTS.md)
   - Architectural problem (→ create tech debt ticket)

## Periodic Review

Review `.learnings/` at natural breakpoints:

### When to Review
- Before starting a new major task
- After completing a feature
- When working in an area with past learnings
- Weekly during active development

### Quick Status Check
```bash
# Count pending items
grep -h "Status\*\*: pending" .learnings/*.md | wc -l

# List pending high-priority items
grep -B5 "Priority\*\*: high" .learnings/*.md | grep "^## \["

# Find learnings for a specific area
grep -l "Area\*\*: backend" .learnings/*.md
```

### Review Actions
- Resolve fixed items
- Promote applicable learnings
- Link related entries
- Escalate recurring issues

## Detection Triggers

Automatically log when you notice:

**Corrections** (→ learning with `correction` category):
- "No, that's not right..."
- "Actually, it should be..."
- "You're wrong about..."
- "That's outdated..."

**Feature Requests** (→ feature request):
- "Can you also..."
- "I wish you could..."
- "Is there a way to..."
- "Why can't you..."

**Knowledge Gaps** (→ learning with `knowledge_gap` category):
- User provides information you didn't know
- Documentation you referenced is outdated
- API behavior differs from your understanding

**Errors** (→ error entry):
- Command returns non-zero exit code
- Exception or stack trace
- Unexpected output or behavior
- Timeout or connection failure

## Priority Guidelines

| Priority | When to Use |
|----------|-------------|
| `critical` | Blocks core functionality, data loss risk, security issue |
| `high` | Significant impact, affects common workflows, recurring issue |
| `medium` | Moderate impact, workaround exists |
| `low` | Minor inconvenience, edge case, nice-to-have |

## Area Tags

Use to filter learnings by codebase region:

| Area | Scope |
|------|-------|
| `frontend` | UI, components, client-side code |
| `backend` | API, services, server-side code |
| `infra` | CI/CD, deployment, Docker, cloud |
| `tests` | Test files, testing utilities, coverage |
| `docs` | Documentation, comments, READMEs |
| `config` | Configuration files, environment, settings |

## Best Practices

1. **Log immediately** - context is freshest right after the issue
2. **Be specific** - future agents need to understand quickly
3. **Include reproduction steps** - especially for errors
4. **Link related files** - makes fixes easier
5. **Suggest concrete fixes** - not just "investigate"
6. **Use consistent categories** - enables filtering
7. **Promote aggressively** - if in doubt, add to CLAUDE.md or .github/copilot-instructions.md
8. **Review regularly** - stale learnings lose value

## Gitignore Options

**Keep learnings local** (per-developer):
```gitignore
.learnings/
```

**Track learnings in repo** (team-wide):
Don't add to .gitignore - learnings become shared knowledge.

**Hybrid** (track templates, ignore entries):
```gitignore
.learnings/*.md
!.learnings/.gitkeep
```

## Hook Integration

Enable automatic reminders through agent hooks. This is **opt-in** - you must explicitly configure hooks.

### Quick Setup (Claude Code / Codex)

Create `.claude/settings.json` in your project:

```json
{
  "hooks": {
    "UserPromptSubmit": [{
      "matcher": "",
      "hooks": [{
        "type": "command",
        "command": "./skills/self-improvement/scripts/activator.sh"
      }]
    }]
  }
}
```

This injects a learning evaluation reminder after each prompt (~50-100 tokens overhead).

### Full Setup (With Error Detection)

```json
{
  "hooks": {
    "UserPromptSubmit": [{
      "matcher": "",
      "hooks": [{
        "type": "command",
        "command": "./skills/self-improvement/scripts/activator.sh"
      }]
    }],
    "PostToolUse": [{
      "matcher": "Bash",
      "hooks": [{
        "type": "command",
        "command": "./skills/self-improvement/scripts/error-detector.sh"
      }]
    }]
  }
}
```

### Available Hook Scripts

| Script | Hook Type | Purpose |
|--------|-----------|---------|
| `scripts/activator.sh` | UserPromptSubmit | Reminds to evaluate learnings after tasks |
| `scripts/error-detector.sh` | PostToolUse (Bash) | Triggers on command errors |

See `references/hooks-setup.md` for detailed configuration and troubleshooting.

## Automatic Skill Extraction

When a learning is valuable enough to become a reusable skill, extract it using the provided helper.

### Skill Extraction Criteria

A learning qualifies for skill extraction when ANY of these apply:

| Criterion | Description |
|-----------|-------------|
| **Recurring** | Has `See Also` links to 2+ similar issues |
| **Verified** | Status is `resolved` with working fix |
| **Non-obvious** | Required actual debugging/investigation to discover |
| **Broadly applicable** | Not project-specific; useful across codebases |
| **User-flagged** | User says "save this as a skill" or similar |

### Extraction Workflow

1. **Identify candidate**: Learning meets extraction criteria
2. **Run helper** (or create manually):
   ```bash
   ./skills/self-improvement/scripts/extract-skill.sh skill-name --dry-run
   ./skills/self-improvement/scripts/extract-skill.sh skill-name
   ```
3. **Customize SKILL.md**: Fill in template with learning content
4. **Update learning**: Set status to `promoted_to_skill`, add `Skill-Path`
5. **Verify**: Read skill in fresh session to ensure it's self-contained

### Manual Extraction

If you prefer manual creation:

1. Create `skills/<skill-name>/SKILL.md`
2. Use template from `assets/SKILL-TEMPLATE.md`
3. Follow [Agent Skills spec](https://agentskills.io/specification):
   - YAML frontmatter with `name` and `description`
   - Name must match folder name
   - No README.md inside skill folder

### Extraction Detection Triggers

Watch for these signals that a learning should become a skill:

**In conversation:**
- "Save this as a skill"
- "I keep running into this"
- "This would be useful for other projects"
- "Remember this pattern"

**In learning entries:**
- Multiple `See Also` links (recurring issue)
- High priority + resolved status
- Category: `best_practice` with broad applicability
- User feedback praising the solution

### Skill Quality Gates

Before extraction, verify:

- [ ] Solution is tested and working
- [ ] Description is clear without original context
- [ ] Code examples are self-contained
- [ ] No project-specific hardcoded values
- [ ] Follows skill naming conventions (lowercase, hyphens)

## Multi-Agent Support

This skill works across different AI coding agents with agent-specific activation.

### Claude Code

**Activation**: Hooks (UserPromptSubmit, PostToolUse)
**Setup**: `.claude/settings.json` with hook configuration
**Detection**: Automatic via hook scripts

### Codex CLI

**Activation**: Hooks (same pattern as Claude Code)
**Setup**: `.codex/settings.json` with hook configuration
**Detection**: Automatic via hook scripts

### GitHub Copilot

**Activation**: Manual (no hook support)
**Setup**: Add to `.github/copilot-instructions.md`:

```markdown
## Self-Improvement

After solving non-obvious issues, consider logging to `.learnings/`:
1. Use format from self-improvement skill
2. Link related entries with See Also
3. Promote high-value learnings to skills

Ask in chat: "Should I log this as a learning?"
```

**Detection**: Manual review at session end

### OpenClaw

**Activation**: Workspace injection + inter-agent messaging
**Setup**: See "OpenClaw Setup" section above
**Detection**: Via session tools and workspace files

### Agent-Agnostic Guidance

Regardless of agent, apply self-improvement when you:

1. **Discover something non-obvious** - solution wasn't immediate
2. **Correct yourself** - initial approach was wrong
3. **Learn project conventions** - discovered undocumented patterns
4. **Hit unexpected errors** - especially if diagnosis was difficult
5. **Find better approaches** - improved on your original solution

### Copilot Chat Integration

For Copilot users, add this to your prompts when relevant:

> After completing this task, evaluate if any learnings should be logged to `.learnings/` using the self-improvement skill format.

Or use quick prompts:
- "Log this to learnings"
- "Create a skill from this solution"
- "Check .learnings/ for related issues"

## [Additional Markdown]

### .learnings/ERRORS.md

# Errors Log

Command failures, exceptions, and unexpected behaviors.

---

### .learnings/FEATURE_REQUESTS.md

# Feature Requests

Capabilities requested by user that don't currently exist.

---

### .learnings/LEARNINGS.md

# Learnings Log

Captured learnings, corrections, and discoveries. Review before major tasks.

---

### README.md

# 🎢 FreeRide

### Stop paying for AI. Start riding free.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw Compatible](https://img.shields.io/badge/OpenClaw-Compatible-blue.svg)](https://github.com/openclaw/openclaw)
[![OpenRouter](https://img.shields.io/badge/OpenRouter-30%2B%20Free%20Models-orange.svg)](https://openrouter.ai)

---

**FreeRide** gives you unlimited free AI in [OpenClaw](https://github.com/openclaw/openclaw) by automatically managing OpenRouter's free models.

```
You: *hits rate limit*
FreeRide: "I got you." *switches to next best model*
You: *keeps coding*
```

## The Problem

You're using OpenClaw. You love it. But:

- 💸 API costs add up fast
- 🚫 Free models have rate limits
- 😤 Manually switching models is annoying
- 🤷 You don't know which free model is actually good

## Installation

```bash
npx clawhub@latest install free-ride
```

Or clone manually:

```bash
git clone https://github.com/Shaivpidadi/FreeRide.git
cd FreeRide
pip install -r requirements.txt
```

## The Solution

One command. Free AI. Forever.

```bash
freeride auto
```

That's it. FreeRide:

1. **Finds** the 30+ free models on OpenRouter
2. **Ranks** them by quality (context length, capabilities, speed)
3. **Sets** the best one as your primary
4. **Configures** smart fallbacks for when you hit rate limits
5. **Preserves** your existing OpenClaw config

## Quick Start

### 1. Get a Free OpenRouter Key

Go to [openrouter.ai/keys](https://openrouter.ai/keys) → Create account → Generate key

No credit card. No trial. Actually free.

### 2. Set Your Key

```bash
export OPENROUTER_API_KEY="sk-or-v1-..."
```

### 3. Run FreeRide

```bash
freeride auto
```

### 4. Restart OpenClaw

Done. You're now running on free AI with automatic fallbacks.

## What You Get

```
Primary Model: nvidia/nemotron-3-nano-30b-a3b:free (256K context)

Fallbacks:
  1. openrouter/free         ← Smart router (auto-picks best available)
  2. qwen/qwen3-coder:free   ← Great for coding
  3. stepfun/step-3.5:free   ← Fast responses
  4. deepseek/deepseek:free  ← Strong reasoning
  5. mistral/mistral:free    ← Reliable fallback
```

When you hit a rate limit, OpenClaw automatically tries the next model. You keep working. No interruptions.

## Commands

| Command | What it does |
|---------|--------------|
| `freeride auto` | Auto-configure best model + fallbacks |
| `freeride list` | See all 30+ free models ranked |
| `freeride switch <model>` | Use a specific model |
| `freeride status` | Check your current setup |

### Pro Tips

```bash
# Already have a model you like? Just add fallbacks:
freeride auto -f

# Want more fallbacks for maximum uptime?
freeride auto -c 10

# Coding? Switch to the best coding model:
freeride switch qwen3-coder

# See what's available:
freeride list -n 30
```

## How It Ranks Models

FreeRide scores each model (0-1) based on:

| Factor | Weight | Why |
|--------|--------|-----|
| Context Length | 40% | Longer = handle bigger codebases |
| Capabilities | 30% | Vision, tools, structured output |
| Recency | 20% | Newer models = better performance |
| Provider Trust | 10% | Google, Meta, NVIDIA, etc. |

The **smart fallback** `openrouter/free` is always first - it auto-selects based on what your request needs.

## FAQ

**Is this actually free?**

Yes. OpenRouter provides free tiers for many models. You just need an account (no credit card).

**What about rate limits?**

That's the whole point. FreeRide configures multiple fallbacks. When one model rate-limits you, OpenClaw automatically switches to the next.

**Will it mess up my OpenClaw config?**

No. FreeRide only touches the model settings. Your gateway, channels, plugins, workspace - all preserved.

**Which models are free?**

Run `freeride list` to see current availability. It changes, which is why FreeRide exists.

## The Math

| Scenario | Monthly Cost |
|----------|--------------|
| GPT-4 API | $50-200+ |
| Claude API | $50-200+ |
| OpenClaw + FreeRide | **$0** |

You're welcome.

## Requirements

- [OpenClaw](https://github.com/openclaw/openclaw) installed
- Python 3.8+
- `requests` library (`pip install requests`)
- Free OpenRouter account

## Architecture

```
┌──────────────┐     ┌──────────────┐     ┌──────────────────┐
│  You         │ ──→ │  FreeRide    │ ──→ │  OpenRouter API  │
│  "freeride   │     │              │     │  (30+ free       │
│   auto"      │     │  • Fetch     │     │   models)        │
└──────────────┘     │  • Rank      │     └──────────────────┘
                     │  • Configure │
                     └──────┬───────┘
                            │
                            ▼
                     ┌──────────────┐
                     │ ~/.openclaw/ │
                     │ openclaw.json│
                     └──────┬───────┘
                            │
                            ▼
                     ┌──────────────┐
                     │  OpenClaw    │
                     │  (free AI!)  │
                     └──────────────┘
```

## Contributing

Found a bug? Want a feature? PRs welcome.

```bash
# Run tests
python main.py list
python main.py status
python main.py auto --help
```

## Related Projects

- [OpenClaw](https://github.com/openclaw/openclaw) - The AI coding agent
- [OpenRouter](https://openrouter.ai) - The model router
- [ClaHub](https://github.com/clawhub) - Skill marketplace

## License

MIT - Do whatever you want.

---

<p align="center">
  <b>Stop paying. Start riding.</b>
  <br>
  <br>
  <a href="https://github.com/Shaivpidadi/FreeRide">⭐ Star us on GitHub</a>
  ·
  <a href="https://openrouter.ai/keys">🔑 Get OpenRouter Key</a>
  ·
  <a href="https://github.com/openclaw/openclaw">🦞 Install OpenClaw</a>
</p>

### assets/LEARNINGS.md

# Learnings

Corrections, insights, and knowledge gaps captured during development.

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


### assets/SERVICES-template.md

# Services & Pricing

> Customize this file with your actual services and pricing.
> The AI Proposal Generator pulls from this file automatically.

---

## Packages

### Starter — $2,000/month
- Service item 1
- Service item 2
- Service item 3
- Monthly reporting
- Email support

### Growth — $4,500/month
- Everything in Starter
- Additional service 1
- Additional service 2
- Weekly check-ins
- Priority support

### Scale — $8,000/month
- Everything in Growth
- Premium service 1
- Premium service 2
- Dedicated account manager
- 24/7 support

---

## Project-Based

### Discovery & Strategy — $3,500
- Stakeholder interviews
- Competitive analysis
- Strategic recommendations
- Presentation of findings
- Timeline: 2-3 weeks

### Full Implementation — $15,000
- Complete project scope
- Design and development
- Testing and QA
- Launch support
- Timeline: 6-8 weeks

### Audit & Optimization — $2,500
- Current state assessment
- Gap analysis
- Prioritized recommendations
- Implementation roadmap
- Timeline: 1-2 weeks

---

## Hourly / Retainer

### Consulting Rate
- $250/hour
- Minimum engagement: 4 hours
- Billed monthly in arrears

### Advisory Retainer
- $1,500/month
- Up to 8 hours included
- Priority scheduling
- Additional hours at $200/hr

---

## Add-Ons

| Add-On | Price | Description |
|--------|-------|-------------|
| Rush delivery | +25% | Expedited timeline |
| Additional revisions | $500/round | Beyond included revisions |
| Training session | $750 | 2-hour hands-on training |
| Documentation | $1,000 | Comprehensive handoff docs |

---

## Payment Terms

- **Retainers:** Due on the 1st of each month
- **Projects:** 50% upfront, 50% on completion
- **Hourly:** Net 15 from invoice date

## Commitment

- **Monthly packages:** 3-month minimum, then month-to-month
- **Projects:** Per statement of work
- **Retainers:** Month-to-month with 30 days notice

---

## Notes

- All prices in USD
- Prices valid for 30 days from proposal date
- Travel expenses billed separately if required
- Scope changes may affect pricing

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
description: "Injects self-improvement reminder during agent bootstrap"
metadata: {"openclaw":{"emoji":"🧠","events":["agent:bootstrap"]}}
---

# Self-Improvement Hook

Injects a reminder to evaluate learnings during agent bootstrap.

## What It Does

- Fires on `agent:bootstrap` (before workspace files are injected)
- Adds a reminder block to check `.learnings/` for relevant entries
- Prompts the agent to log corrections, errors, and discoveries

## Configuration

No configuration needed. Enable with:

```bash
openclaw hooks enable self-improvement
```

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

Configure automatic self-improvement triggers for AI coding agents.

## Overview

Hooks enable proactive learning capture by injecting reminders at key moments:
- **UserPromptSubmit**: Reminder after each prompt to evaluate learnings
- **PostToolUse (Bash)**: Error detection when commands fail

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

Consider logging the learning to `.learnings/` using the format from the self-improvement skill.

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

Complete setup and usage guide for integrating the self-improvement skill with OpenClaw.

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

### 3. Create Learning Files

Create the `.learnings/` directory in your workspace:

```bash
mkdir -p ~/.openclaw/workspace/.learnings
```

Or in the skill directory:

```bash
mkdir -p ~/.openclaw/skills/self-improving-agent/.learnings
```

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

## Self-Improvement Skill
Log learnings to `.learnings/` for continuous improvement.

## Local Tools
- Document tool-specific gotchas here
- Note authentication requirements
- Track integration quirks
```

## Learning Workflow

### Capturing Learnings

1. **In-session**: Log to `.learnings/` as usual
2. **Cross-session**: Promote to workspace files

### Promotion Decision Tree

```
Is the learning project-specific?
├── Yes → Keep in .learnings/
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
| Skill issue | Log to .learnings/ or report upstream |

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

### Learnings not persisting

1. Verify `.learnings/` directory exists
2. Check file permissions
3. Ensure workspace path is configured correctly

### Skill not loading

1. Check skill is in skills directory
2. Verify SKILL.md has correct frontmatter
3. Run `openclaw status` to see loaded skills

### templates/consultant.md

# Advisory Engagement Proposal

**Client:** {{client_name}}
**Consultant:** {{company_name}}
**Date:** {{date}}

---

## Situation Analysis

{{situation_analysis}}

### Current State
{{current_state}}

### Desired Outcome
{{desired_outcome}}

---

## Key Challenges

Based on our assessment, the primary challenges are:

{{challenges}}

---

## Recommendations

{{recommendations}}

### Strategic Priorities
{{priorities}}

### Implementation Considerations
{{considerations}}

---

## Engagement Options

### Option A: {{option_a_name}}
**Investment:** {{option_a_price}}
**Duration:** {{option_a_duration}}

{{option_a_details}}

---

### Option B: {{option_b_name}}
**Investment:** {{option_b_price}}
**Duration:** {{option_b_duration}}

{{option_b_details}}

---

### Option C: {{option_c_name}}
**Investment:** {{option_c_price}}
**Duration:** {{option_c_duration}}

{{option_c_details}}

---

## Expected Outcomes

{{outcomes}}

### Key Performance Indicators
{{kpis}}

---

## About {{consultant_name}}

{{credentials}}

### Relevant Experience
{{experience}}

---

## Investment Summary

| Option | Investment | Duration | Best For |
|--------|------------|----------|----------|
{{options_table}}

### Terms
{{terms}}

---

## Next Steps

1. Select preferred engagement option
2. Schedule scoping call to finalize details
3. Execute agreement
4. Begin engagement: {{start_date}}

**To proceed:** {{cta}}

---

*This proposal is confidential and prepared exclusively for {{client_name}}.*

### templates/corporate.md

# {{company_name}}

---

## Proposal
### {{title}}

**Prepared for:** {{client_name}}
**Prepared by:** {{company_name}}
**Date:** {{date}}
**Valid Until:** {{valid_until}}

---

## Executive Summary

{{executive_summary}}

---

## About {{company_name}}

{{company_overview}}

---

## Understanding Your Needs

Based on our discussion on {{meeting_date}}, we understand that {{client_name}} is facing the following challenges:

{{pain_points}}

---

## Proposed Solution

To address these challenges, we recommend:

{{solution}}

---

## Methodology & Approach

Our proven process ensures successful delivery:

{{methodology}}

---

## Project Team

{{team}}

---

## Timeline & Milestones

| Phase | Deliverable | Timeline |
|-------|-------------|----------|
{{timeline_rows}}

---

## Investment

{{pricing}}

### Payment Terms
{{payment_terms}}

---

## Terms & Conditions

{{terms}}

---

## Next Steps

1. Review this proposal
2. Schedule follow-up call to discuss questions
3. Sign agreement and submit initial payment
4. Kickoff: {{start_date}}

**To proceed:** {{cta}}

---

*This proposal is confidential and intended solely for {{client_name}}.*
*Valid for {{validity_period}} from the date above.*

### templates/creative.md

# The Vision

## {{title}}

A creative partnership proposal for **{{client_name}}**

---

## Your Challenges

{{pain_points}}

We see you. We get it. And we know how to fix it.

---

## Our Approach

{{approach}}

### Our Philosophy
{{philosophy}}

---

## The Work

### Scope of Work

{{scope}}

### Deliverables

{{deliverables}}

---

## Case Studies

### {{case_study_1_title}}
{{case_study_1_description}}
**Result:** {{case_study_1_result}}

### {{case_study_2_title}}
{{case_study_2_description}}
**Result:** {{case_study_2_result}}

---

## Timeline

| Phase | What Happens | When |
|-------|--------------|------|
{{timeline_rows}}

---

## Investment

### {{package_name}} — {{price}}

{{package_details}}

**What's Included:**
{{inclusions}}

**Optional Add-ons:**
{{addons}}

---

## The Team

### Your dedicated crew

{{team}}

---

## Next Steps

Let's make something amazing together.

1. **Align** — Quick call to finalize details
2. **Agree** — Sign off and kick things off
3. **Create** — Watch the magic happen

{{cta}}

---

**{{company_name}}**
{{tagline}}

### templates/entrepreneur.md

# Let's Build Something Great

**A proposal for {{client_name}}**
{{date}}

---

## The Problem

{{pain_points}}

You need a partner who gets it. Who moves fast. Who delivers.

---

## The Solution

{{solution}}

No fluff. No endless meetings. Just results.

---

## What You Get

{{deliverables}}

---

## How It Works

**Week 1:** {{phase_1}}
**Week 2-3:** {{phase_2}}
**Week 4+:** {{phase_3}}

Simple. Fast. Effective.

---

## Investment

### {{package_name}}

**{{price}}**

{{package_details}}

---

## Why Us?

{{differentiators}}

---

## Let's Go

Ready to move?

1. Reply "yes" to this proposal
2. We'll send the agreement
3. Kickoff call scheduled within 48 hours

**{{cta}}**

---

*Questions? Reply to this email or call {{phone}}*

### templates/minimal.md

# Proposal

**{{client_name}} × {{company_name}}**
{{date}}

---

## Project

{{project_overview}}

---

## Scope

{{scope}}

---

## Timeline

{{timeline}}

---

## Investment

**{{price}}**

{{pricing_details}}

---

## Terms

{{terms}}

---

## Accept

To proceed, reply "approved" or sign below.

**Signature:** ________________________

**Date:** ________________________

---

*Valid for 14 days.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "roman181",
  "slug": "hi",
  "displayName": "Tsz",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771348920236,
    "commit": "https://github.com/openclaw/skills/commit/11f76404db9ade1199af41ff5dd67b6c799531cd"
  },
  "history": []
}
```

### assets/proposal-template.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{title}} — Proposal for {{client_name}}</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
    
    <style>
        /* ========================================
           BASE STYLES (All Themes)
           ======================================== */
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            line-height: 1.7;
            font-size: 16px;
        }
        
        .proposal-container {
            max-width: 800px;
            margin: 0 auto;
            padding: 0;
        }
        
        /* Header */
        .proposal-header {
            padding: 4rem 3rem;
            text-align: center;
        }
        
        .proposal-logo {
            max-height: 60px;
            margin-bottom: 2rem;
        }
        
        .proposal-title {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            line-height: 1.2;
        }
        
        .proposal-subtitle {
            font-size: 1.25rem;
            opacity: 0.9;
            margin-bottom: 2rem;
        }
        
        .proposal-meta {
            font-size: 0.9rem;
            opacity: 0.8;
        }
        
        .proposal-meta span {
            margin: 0 1rem;
        }
        
        /* Sections */
        .proposal-section {
            padding: 3rem;
            border-bottom: 1px solid var(--theme-border, #e5e5e5);
        }
        
        .proposal-section:last-child {
            border-bottom: none;
        }
        
        .proposal-section-title {
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 1.5rem;
            padding-bottom: 0.75rem;
        }
        
        .proposal-section p {
            margin-bottom: 1rem;
            color: var(--theme-text-secondary, #525252);
        }
        
        .proposal-section ul, .proposal-section ol {
            margin: 1rem 0 1rem 1.5rem;
            color: var(--theme-text-secondary, #525252);
        }
        
        .proposal-section li {
            margin-bottom: 0.5rem;
        }
        
        /* Highlight Blocks */
        .proposal-highlight {
            padding: 1.5rem;
            margin: 1.5rem 0;
            border-radius: 8px;
        }
        
        /* Tables */
        .proposal-table {
            width: 100%;
            border-collapse: collapse;
            margin: 1.5rem 0;
        }
        
        .proposal-table th,
        .proposal-table td {
            padding: 1rem;
            text-align: left;
        }
        
        .proposal-table th {
            font-weight: 600;
            font-size: 0.9rem;
        }
        
        .proposal-table td {
            border-bottom: 1px solid var(--theme-border, #e5e5e5);
        }
        
        /* Cards */
        .proposal-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin: 1.5rem 0;
        }
        
        .proposal-card {
            padding: 2rem;
            border-radius: 12px;
            transition: all 0.3s ease;
        }
        
        .proposal-card h4 {
            font-size: 1.25rem;
            margin-bottom: 0.5rem;
        }
        
        .proposal-card .price {
            font-size: 2rem;
            font-weight: 700;
            margin: 1rem 0;
        }
        
        /* Pricing */
        .proposal-price {
            font-size: 2.5rem;
            font-weight: 800;
        }
        
        .proposal-price-period {
            font-size: 1rem;
            font-weight: 400;
            opacity: 0.7;
        }
        
        /* CTA */
        .proposal-cta {
            display: inline-block;
            padding: 1rem 2.5rem;
            border-radius: 8px;
            font-weight: 600;
            font-size: 1rem;
            text-decoration: none;
            transition: all 0.3s ease;
            border: none;
            cursor: pointer;
        }
        
        .proposal-cta-container {
            text-align: center;
            padding: 2rem 0;
        }
        
        /* Footer */
        .proposal-footer {
            padding: 2rem 3rem;
            text-align: center;
            font-size: 0.9rem;
        }
        
        /* ========================================
           STYLE: CORPORATE
           ======================================== */
        
        .proposal-corporate {
            font-family: 'Inter', serif;
        }
        
        .proposal-corporate .proposal-title {
            font-family: 'Playfair Display', serif;
        }
        
        .proposal-corporate .proposal-section-title {
            font-family: 'Playfair Display', serif;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            font-size: 1.25rem;
        }
        
        /* ========================================
           STYLE: ENTREPRENEUR
           ======================================== */
        
        .proposal-entrepreneur .proposal-title {
            font-size: 3rem;
            font-weight: 800;
            text-transform: uppercase;
        }
        
        .proposal-entrepreneur .proposal-section-title {
            font-weight: 800;
            font-size: 1.75rem;
        }
        
        .proposal-entrepreneur .proposal-cta {
            font-size: 1.25rem;
            padding: 1.25rem 3rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        
        /* ========================================
           STYLE: CREATIVE
           ======================================== */
        
        .proposal-creative .proposal-header {
            min-height: 60vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        
        .proposal-creative .proposal-title {
            font-size: 3.5rem;
            font-weight: 800;
            line-height: 1.1;
        }
        
        .proposal-creative .proposal-section {
            padding: 4rem 3rem;
        }
        
        .proposal-creative .proposal-section-title {
            font-size: 2rem;
        }
        
        /* ========================================
           STYLE: CONSULTANT
           ======================================== */
        
        .proposal-consultant .proposal-section-title {
            font-weight: 600;
            border-bottom-width: 1px;
        }
        
        .proposal-consultant .proposal-cards {
            grid-template-columns: 1fr;
        }
        
        .proposal-consultant .proposal-card {
            display: grid;
            grid-template-columns: 1fr auto;
            align-items: center;
            gap: 2rem;
        }
        
        /* ========================================
           STYLE: MINIMAL
           ======================================== */
        
        .proposal-minimal {
            font-family: 'JetBrains Mono', monospace;
        }
        
        .proposal-minimal .proposal-header {
            padding: 3rem;
            text-align: left;
        }
        
        .proposal-minimal .proposal-title {
            font-size: 1.5rem;
            font-weight: 500;
            text-transform: lowercase;
        }
        
        .proposal-minimal .proposal-section {
            padding: 2rem 3rem;
        }
        
        .proposal-minimal .proposal-section-title {
            font-size: 1rem;
            font-weight: 500;
            text-transform: lowercase;
            border-bottom: none;
            margin-bottom: 1rem;
        }
        
        .proposal-minimal .proposal-cta {
            font-family: 'JetBrains Mono', monospace;
            padding: 0.75rem 1.5rem;
        }
        
        /* ========================================
           PRINT STYLES
           ======================================== */
        
        @media print {
            .proposal-container {
                max-width: 100%;
            }
            
            .proposal-section {
                page-break-inside: avoid;
            }
            
            .proposal-header {
                page-break-after: avoid;
            }
            
            .proposal-cta {
                display: none;
            }
        }
        
        /* ========================================
           RESPONSIVE
           ======================================== */
        
        @media (max-width: 768px) {
            .proposal-header {
                padding: 2rem 1.5rem;
            }
            
            .proposal-title {
                font-size: 2rem;
            }
            
            .proposal-section {
                padding: 2rem 1.5rem;
            }
            
            .proposal-cards {
                grid-template-columns: 1fr;
            }
            
            .proposal-meta span {
                display: block;
                margin: 0.25rem 0;
            }
        }
        
        /* ========================================
           THEME CSS (Injected)
           ======================================== */
        
        {{theme_css}}
    </style>
</head>
<body class="{{dark_mode}}">
    <div class="proposal-container proposal-{{style}}">
        
        <!-- Header -->
        <header class="proposal-header">
            {{#if logo}}
            <img src="{{logo}}" alt="{{company_name}}" class="proposal-logo">
            {{/if}}
            <h1 class="proposal-title">{{title}}</h1>
            <p class="proposal-subtitle">Prepared for {{client_name}}</p>
            <p class="proposal-meta">
                <span>{{date}}</span>
                <span>•</span>
                <span>Valid until {{valid_until}}</span>
            </p>
        </header>
        
        <!-- Content Sections -->
        {{content}}
        
        <!-- CTA -->
        <div class="proposal-cta-container">
            <a href="{{cta_link}}" class="proposal-cta">{{cta_text}}</a>
        </div>
        
        <!-- Footer -->
        <footer class="proposal-footer">
            <p>{{company_name}} — {{tagline}}</p>
            <p>{{contact_info}}</p>
        </footer>
        
    </div>
</body>
</html>
```

### examples/corporate-trust-navy.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enterprise Consulting Services — Proposal for Meridian Corp</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --primary: #1e3a5f;
            --primary-dark: #172e4d;
            --primary-light: #e0f2fe;
            --accent: #2563eb;
            --bg: #ffffff;
            --bg-alt: #f8fafc;
            --text: #0f172a;
            --text-secondary: #334155;
            --border: #cbd5e1;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Inter', sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.7;
        }

        .container {
            max-width: 800px;
            margin: 0 auto;
        }

        /* Header */
        header {
            background: var(--primary);
            color: white;
            padding: 4rem 3rem;
        }

        .logo {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 3rem;
            letter-spacing: 0.05em;
        }

        header h1 {
            font-family: 'Playfair Display', serif;
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            line-height: 1.2;
        }

        header .subtitle {
            font-size: 1.1rem;
            opacity: 0.9;
            margin-bottom: 2rem;
        }

        .meta-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1rem;
            font-size: 0.9rem;
            opacity: 0.85;
            border-top: 1px solid rgba(255,255,255,0.2);
            padding-top: 2rem;
            margin-top: 2rem;
        }

        .meta-item label {
            display: block;
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            opacity: 0.7;
            margin-bottom: 0.25rem;
        }

        /* Sections */
        section {
            padding: 3rem;
            border-bottom: 1px solid var(--border);
        }

        section h2 {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            font-weight: 700;
            color: var(--primary);
            margin-bottom: 1.5rem;
            padding-bottom: 0.75rem;
            border-bottom: 3px solid var(--primary);
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        section p {
            color: var(--text-secondary);
            margin-bottom: 1rem;
        }

        section ul {
            margin: 1.5rem 0 1.5rem 1.5rem;
            color: var(--text-secondary);
        }

        section li {
            margin-bottom: 0.75rem;
        }

        /* Highlight */
        .highlight {
            background: var(--primary-light);
            border-left: 4px solid var(--primary);
            padding: 1.5rem 2rem;
            margin: 2rem 0;
        }

        /* Table */
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 2rem 0;
            border: 2px solid var(--border);
        }

        th {
            background: var(--primary);
            color: white;
            padding: 1rem;
            text-align: left;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        td {
            padding: 1rem;
            border-bottom: 1px solid var(--border);
        }

        tr:nth-child(even) {
            background: var(--bg-alt);
        }

        /* Team */
        .team-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1.5rem;
            margin: 2rem 0;
        }

        .team-member {
            padding: 1.5rem;
            background: var(--bg-alt);
            border-radius: 8px;
        }

        .team-member h4 {
            font-weight: 600;
            margin-bottom: 0.25rem;
        }

        .team-member .role {
            color: var(--accent);
            font-size: 0.9rem;
            margin-bottom: 0.5rem;
        }

        .team-member p {
            font-size: 0.9rem;
            margin: 0;
        }

        /* Investment */
        .investment-box {
            background: var(--bg-alt);
            border: 2px solid var(--border);
            padding: 2rem;
            margin: 2rem 0;
        }

        .investment-box h3 {
            font-size: 1.25rem;
            margin-bottom: 1rem;
        }

        .investment-amount {
            font-size: 2.5rem;
            font-weight: 700;
            color: var(--primary);
            margin: 1rem 0;
        }

        /* Next Steps */
        .steps {
            counter-reset: step;
            list-style: none;
            margin: 2rem 0;
            padding: 0;
        }

        .steps li {
            counter-increment: step;
            padding: 1rem 0 1rem 3.5rem;
            position: relative;
            border-bottom: 1px solid var(--border);
        }

        .steps li::before {
            content: counter(step);
            position: absolute;
            left: 0;
            top: 1rem;
            width: 2rem;
            height: 2rem;
            background: var(--primary);
            color: white;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
            font-size: 0.9rem;
        }

        /* CTA */
        .cta-section {
            background: var(--bg-alt);
            text-align: center;
            padding: 3rem;
        }

        .cta-button {
            display: inline-block;
            background: var(--primary);
            color: white;
            padding: 1rem 2.5rem;
            font-weight: 600;
            text-decoration: none;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            transition: all 0.3s;
        }

        .cta-button:hover {
            background: var(--primary-dark);
        }

        /* Footer */
        footer {
            background: var(--primary);
            color: white;
            padding: 2rem 3rem;
            text-align: center;
            font-size: 0.9rem;
        }

        footer a {
            color: var(--primary-light);
        }

        /* Signature */
        .signature-block {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 3rem;
            margin-top: 2rem;
            padding-top: 2rem;
            border-top: 1px solid var(--border);
        }

        .signature-line {
            border-bottom: 1px solid var(--text);
            padding-bottom: 0.5rem;
            margin-bottom: 0.5rem;
        }

        .signature-label {
            font-size: 0.85rem;
            color: var(--text-secondary);
        }

        @media (max-width: 768px) {
            header { padding: 2rem 1.5rem; }
            header h1 { font-size: 1.75rem; }
            section { padding: 2rem 1.5rem; }
            .meta-grid, .team-grid, .signature-block { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="container">
        
        <header>
            <div class="logo">STRATEGIC PARTNERS LLC</div>
            <h1>Enterprise Consulting Services</h1>
            <p class="subtitle">Digital Transformation & Process Optimization Engagement</p>
            
            <div class="meta-grid">
                <div class="meta-item">
                    <label>Prepared For</label>
                    <span>Meridian Corporation</span>
                </div>
                <div class="meta-item">
                    <label>Prepared By</label>
                    <span>Strategic Partners LLC</span>
                </div>
                <div class="meta-item">
                    <label>Date</label>
                    <span>February 3, 2026</span>
                </div>
                <div class="meta-item">
                    <label>Valid Until</label>
                    <span>March 3, 2026</span>
                </div>
            </div>
        </header>

        <section>
            <h2>Executive Summary</h2>
            <p>Meridian Corporation has identified the need to modernize its operational processes and technology infrastructure to maintain competitive advantage in an evolving marketplace. Following our discovery session on January 28, 2026, Strategic Partners LLC is pleased to present this proposal for a comprehensive digital transformation engagement.</p>
            <div class="highlight">
                <strong>Engagement Objective:</strong> Reduce operational costs by 25% while improving process efficiency and customer satisfaction within 12 months.
            </div>
        </section>

        <section>
            <h2>Understanding Your Needs</h2>
            <p>Based on our assessment, Meridian Corporation is currently facing the following challenges:</p>
            <ul>
                <li>Legacy systems creating operational bottlenecks and data silos</li>
                <li>Manual processes consuming significant staff resources</li>
                <li>Limited visibility into real-time business metrics</li>
                <li>Customer experience inconsistencies across channels</li>
                <li>Difficulty scaling operations to meet growth targets</li>
            </ul>
        </section>

        <section>
            <h2>Proposed Solution</h2>
            <p>We recommend a phased approach to digital transformation that minimizes disruption while delivering measurable value at each stage:</p>
            <ul>
                <li><strong>Phase 1:</strong> Process audit and technology assessment</li>
                <li><strong>Phase 2:</strong> Core system modernization and integration</li>
                <li><strong>Phase 3:</strong> Automation implementation and staff training</li>
                <li><strong>Phase 4:</strong> Optimization and continuous improvement framework</li>
            </ul>
        </section>

        <section>
            <h2>Timeline & Milestones</h2>
            <table>
                <thead>
                    <tr>
                        <th>Phase</th>
                        <th>Deliverables</th>
                        <th>Timeline</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Phase 1</td>
                        <td>Assessment report, roadmap, quick wins</td>
                        <td>Weeks 1-4</td>
                    </tr>
                    <tr>
                        <td>Phase 2</td>
                        <td>System architecture, integrations, data migration</td>
                        <td>Weeks 5-16</td>
                    </tr>
                    <tr>
                        <td>Phase 3</td>
                        <td>Automation workflows, training program, documentation</td>
                        <td>Weeks 17-24</td>
                    </tr>
                    <tr>
                        <td>Phase 4</td>
                        <td>Optimization report, KPI dashboard, handoff</td>
                        <td>Weeks 25-30</td>
                    </tr>
                </tbody>
            </table>
        </section>

        <section>
            <h2>Project Team</h2>
            <div class="team-grid">
                <div class="team-member">
                    <h4>Sarah Chen</h4>
                    <div class="role">Engagement Lead</div>
                    <p>20+ years enterprise consulting experience</p>
                </div>
                <div class="team-member">
                    <h4>Michael Torres</h4>
                    <div class="role">Technical Architect</div>
                    <p>Former CTO, Fortune 500 implementations</p>
                </div>
                <div class="team-member">
                    <h4>Jennifer Walsh</h4>
                    <div class="role">Process Analyst</div>
                    <p>Six Sigma Black Belt, change management</p>
                </div>
                <div class="team-member">
                    <h4>David Kim</h4>
                    <div class="role">Solutions Engineer</div>
                    <p>15+ years systems integration</p>
                </div>
            </div>
        </section>

        <section>
            <h2>Investment</h2>
            <div class="investment-box">
                <h3>Full Engagement (Phases 1-4)</h3>
                <div class="investment-amount">$185,000</div>
                <p>Includes all consulting services, deliverables, and training as outlined above.</p>
                <p><strong>Payment Terms:</strong> 30% upon signing, 40% at Phase 2 completion, 30% at engagement completion.</p>
            </div>
            <p>Optional: Phase 1 only (Assessment & Roadmap): $35,000</p>
            <p>Optional: Ongoing advisory retainer post-engagement: $8,500/month</p>
        </section>

        <section>
            <h2>Terms & Conditions</h2>
            <ul>
                <li>This proposal is valid for 30 days from the date above</li>
                <li>All work performed under mutual NDA signed January 15, 2026</li>
                <li>Travel expenses billed at cost with prior approval</li>
                <li>Change requests outside scope subject to separate SOW</li>
                <li>Engagement governed by Master Services Agreement</li>
            </ul>
        </section>

        <section>
            <h2>Next Steps</h2>
            <ol class="steps">
                <li>Review this proposal and schedule follow-up call to discuss questions</li>
                <li>Finalize scope and execute Statement of Work</li>
                <li>Complete procurement and compliance requirements</li>
                <li>Kickoff meeting scheduled within 5 business days of execution</li>
            </ol>
            
            <div class="signature-block">
                <div>
                    <div class="signature-line"></div>
                    <div class="signature-label">Meridian Corporation — Authorized Signature</div>
                    <div class="signature-label" style="margin-top: 1rem;">Date: _____________</div>
                </div>
                <div>
                    <div class="signature-line"></div>
                    <div class="signature-label">Strategic Partners LLC — Authorized Signature</div>
                    <div class="signature-label" style="margin-top: 1rem;">Date: _____________</div>
                </div>
            </div>
        </section>

        <div class="cta-section">
            <p style="margin-bottom: 1.5rem; color: var(--text-secondary);">Ready to proceed?</p>
            <a href="/cdn-cgi/l/email-protection#ee8b80898f898b838b809aae9d9a9c8f9a8b89878d9e8f9c9a808b9c9dc08d8183" class="cta-button">Contact Our Team</a>
        </div>

        <footer>
            <p><strong>Strategic Partners LLC</strong></p>
            <p>123 Business Center Drive, Suite 400 • Chicago, IL 60601</p>
            <p><a href="/cdn-cgi/l/email-protection#21444f464046444c444f5561525553405544464842514053554f4453520f424e4c"><span class="__cf_email__" data-cfemail="c3a6ada4a2a4a6aea6adb783b0b7b1a2b7a6a4aaa0b3a2b1b7ada6b1b0eda0acae">[email&#160;protected]</span></a> • (31
```

### examples/entrepreneur-ember-orange.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Marketing Partnership — Proposal for TechStart Inc</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --primary: #ff6b35;
            --primary-dark: #e55a2b;
            --primary-light: #fff1ed;
            --accent: #ff8c42;
            --bg: #ffffff;
            --bg-alt: #fffaf8;
            --text: #1a1a1a;
            --text-secondary: #525252;
            --border: #e5e5e5;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Inter', sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.7;
        }

        .container {
            max-width: 800px;
            margin: 0 auto;
        }

        /* Header */
        header {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            color: white;
            padding: 5rem 3rem;
            text-align: center;
        }

        header h1 {
            font-size: 3rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: -0.02em;
            margin-bottom: 1rem;
        }

        header p {
            font-size: 1.25rem;
            opacity: 0.9;
        }

        header .meta {
            margin-top: 2rem;
            font-size: 0.9rem;
            opacity: 0.8;
        }

        /* Sections */
        section {
            padding: 4rem 3rem;
            border-bottom: 1px solid var(--border);
        }

        section h2 {
            font-size: 2rem;
            font-weight: 800;
            color: var(--primary);
            margin-bottom: 1.5rem;
        }

        section p {
            color: var(--text-secondary);
            margin-bottom: 1rem;
            font-size: 1.1rem;
        }

        section ul {
            list-style: none;
            margin: 1.5rem 0;
        }

        section li {
            padding: 0.75rem 0;
            padding-left: 2rem;
            position: relative;
            color: var(--text-secondary);
            font-size: 1.1rem;
        }

        section li::before {
            content: '→';
            position: absolute;
            left: 0;
            color: var(--primary);
            font-weight: 700;
        }

        /* Highlight */
        .highlight {
            background: var(--primary-light);
            border-left: 4px solid var(--primary);
            padding: 1.5rem 2rem;
            margin: 2rem 0;
            border-radius: 0 8px 8px 0;
        }

        /* Timeline */
        .timeline {
            display: grid;
            gap: 1rem;
            margin: 2rem 0;
        }

        .timeline-item {
            display: grid;
            grid-template-columns: 120px 1fr;
            gap: 1.5rem;
            align-items: start;
        }

        .timeline-label {
            background: var(--primary);
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            font-weight: 600;
            font-size: 0.9rem;
            text-align: center;
        }

        /* Pricing */
        .price-box {
            background: var(--bg-alt);
            border: 2px solid var(--primary);
            border-radius: 16px;
            padding: 3rem;
            text-align: center;
            margin: 2rem 0;
        }

        .price-box .package {
            font-size: 1.25rem;
            font-weight: 600;
            color: var(--primary);
            margin-bottom: 1rem;
        }

        .price-box .amount {
            font-size: 4rem;
            font-weight: 800;
            color: var(--text);
        }

        .price-box .period {
            font-size: 1.25rem;
            color: var(--text-secondary);
        }

        .price-box .includes {
            margin-top: 2rem;
            text-align: left;
            color: var(--text-secondary);
        }

        /* CTA */
        .cta-section {
            background: var(--primary-light);
            text-align: center;
            padding: 4rem 3rem;
        }

        .cta-section h2 {
            color: var(--text);
        }

        .cta-button {
            display: inline-block;
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            color: white;
            padding: 1.25rem 3rem;
            border-radius: 8px;
            font-size: 1.25rem;
            font-weight: 700;
            text-decoration: none;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-top: 1.5rem;
            transition: all 0.3s;
        }

        .cta-button:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 30px rgba(255, 107, 53, 0.3);
        }

        /* Footer */
        footer {
            background: var(--bg-alt);
            padding: 2rem 3rem;
            text-align: center;
            color: var(--text-secondary);
            font-size: 0.9rem;
            border-top: 2px solid var(--primary);
        }

        @media (max-width: 768px) {
            header { padding: 3rem 1.5rem; }
            header h1 { font-size: 2rem; }
            section { padding: 2.5rem 1.5rem; }
            section h2 { font-size: 1.5rem; }
            .timeline-item { grid-template-columns: 1fr; }
            .price-box .amount { font-size: 3rem; }
        }
    </style>
</head>
<body>
    <div class="container">
        
        <header>
            <h1>Let's Build Something Great</h1>
            <p>A marketing partnership proposal for TechStart Inc</p>
            <p class="meta">February 3, 2026 • Valid for 14 days</p>
        </header>

        <section>
            <h2>The Problem</h2>
            <p>You're launching a product in Q2. You have zero brand awareness. Your competitors are already everywhere. And your internal team is stretched thin building the actual product.</p>
            <p>You don't have time to figure out marketing. You need someone who already knows what works.</p>
        </section>

        <section>
            <h2>The Solution</h2>
            <p>We'll take marketing off your plate completely. Social media, content, email — all handled. You focus on the product. We'll make sure people know about it.</p>
            <div class="highlight">
                <strong>Our goal:</strong> Build enough brand awareness before your Q2 launch that you have a waitlist, not crickets.
            </div>
        </section>

        <section>
            <h2>What You Get</h2>
            <ul>
                <li>Social media management across LinkedIn, Twitter, and Instagram</li>
                <li>4 blog posts per month (SEO-optimized, on-brand)</li>
                <li>Email newsletter setup + weekly sends</li>
                <li>Monthly strategy call to align on priorities</li>
                <li>Dedicated Slack channel for quick questions</li>
                <li>Monthly analytics report — no vanity metrics, just what matters</li>
            </ul>
        </section>

        <section>
            <h2>How It Works</h2>
            <div class="timeline">
                <div class="timeline-item">
                    <span class="timeline-label">Week 1</span>
                    <div>
                        <strong>Kickoff & Brand Immersion</strong>
                        <p>We learn your product, voice, and goals. Set up all accounts and tools.</p>
                    </div>
                </div>
                <div class="timeline-item">
                    <span class="timeline-label">Week 2-3</span>
                    <div>
                        <strong>Content Engine Activated</strong>
                        <p>First content goes live. Social cadence starts. Email list building begins.</p>
                    </div>
                </div>
                <div class="timeline-item">
                    <span class="timeline-label">Week 4+</span>
                    <div>
                        <strong>Full Speed</strong>
                        <p>Consistent publishing, community engagement, and optimization based on data.</p>
                    </div>
                </div>
            </div>
        </section>

        <section>
            <h2>Investment</h2>
            <div class="price-box">
                <div class="package">Growth Package</div>
                <div class="amount">$4,500<span class="period">/month</span></div>
                <div class="includes">
                    <p><strong>Includes everything listed above.</strong></p>
                    <p>3-month initial commitment, then month-to-month.</p>
                    <p>Payment due on the 1st of each month.</p>
                </div>
            </div>
        </section>

        <section>
            <h2>Why Us?</h2>
            <ul>
                <li>We've launched 20+ startups from zero to first customers</li>
                <li>Average client sees 3x social engagement in 90 days</li>
                <li>We move fast — same-day responses, next-day content</li>
                <li>No long-term lock-in. We earn your business every month.</li>
            </ul>
        </section>

        <section class="cta-section">
            <h2>Let's Go</h2>
            <p>Ready to stop worrying about marketing and start building?</p>
            <a href="/cdn-cgi/l/email-protection#d3bbb6bfbfbc93b6abb2bea3bfb6fdb0bcbeeca0a6b1b9b6b0a7ee9fb6a7f4a0f6e1e394bc" class="cta-button">Reply "Yes" to Start →</a>
            <p style="margin-top: 1.5rem; font-size: 0.9rem; color: var(--text-secondary);">
                Or schedule a call: <a href="#" style="color: var(--primary);">calendly.com/example</a>
            </p>
        </section>

        <footer>
            <p><strong>Savage Marketing Co.</strong> — Making brands impossible to ignore</p>
            <p><a href="/cdn-cgi/l/email-pr
```

### examples/minimal-slate-dark.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Proposal — Acme × Studio</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --primary: #e2e8f0;
            --primary-light: #334155;
            --accent: #f8fafc;
            --bg: #0f172a;
            --bg-alt: #1e293b;
            --text: #f8fafc;
            --text-secondary: #cbd5e1;
            --text-muted: #64748b;
            --border: #334155;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'JetBrains Mono', monospace;
            background: var(--bg);
            color: var(--text);
            line-height: 1.8;
            font-size: 14px;
        }

        .container {
            max-width: 700px;
            margin: 0 auto;
            padding: 3rem 2rem;
        }

        /* Header */
        header {
            padding-bottom: 3rem;
            border-bottom: 1px solid var(--border);
            margin-bottom: 3rem;
        }

        header h1 {
            font-size: 1rem;
            font-weight: 500;
            text-transform: lowercase;
            color: var(--text-muted);
            margin-bottom: 0.5rem;
        }

        header .title {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 1rem;
        }

        header .meta {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        /* Sections */
        section {
            padding: 2rem 0;
            border-bottom: 1px solid var(--border);
        }

        section:last-of-type {
            border-bottom: none;
        }

        section h2 {
            font-size: 0.85rem;
            font-weight: 500;
            text-transform: lowercase;
            color: var(--text-muted);
            margin-bottom: 1.5rem;
        }

        section p {
            color: var(--text-secondary);
            margin-bottom: 1rem;
        }

        section ul {
            list-style: none;
            margin: 1rem 0;
        }

        section li {
            padding: 0.5rem 0;
            color: var(--text-secondary);
            display: flex;
            align-items: baseline;
            gap: 1rem;
        }

        section li::before {
            content: '—';
            color: var(--text-muted);
        }

        /* Timeline */
        .timeline {
            display: grid;
            gap: 0.5rem;
        }

        .timeline-row {
            display: grid;
            grid-template-columns: 100px 1fr;
            gap: 2rem;
            padding: 0.5rem 0;
        }

        .timeline-row .date {
            color: var(--text-muted);
        }

        /* Investment */
        .price {
            font-size: 2rem;
            font-weight: 600;
            color: var(--accent);
            margin: 1rem 0;
        }

        .price-note {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        /* Terms */
        .terms {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        .terms p {
            margin-bottom: 0.5rem;
            color: var(--text-muted);
        }

        /* Accept */
        .accept-section {
            background: var(--bg-alt);
            padding: 2rem;
            margin-top: 2rem;
            border: 1px solid var(--border);
        }

        .accept-section h2 {
            margin-bottom: 1rem;
        }

        .signature-area {
            margin-top: 2rem;
            padding-top: 2rem;
            border-top: 1px solid var(--border);
        }

        .signature-line {
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
            margin-bottom: 1.5rem;
        }

        .signature-line .line {
            flex: 1;
            border-bottom: 1px solid var(--text-muted);
            margin: 0 1rem;
        }

        .signature-line label {
            color: var(--text-muted);
            font-size: 0.8rem;
        }

        /* Footer */
        footer {
            margin-top: 3rem;
            padding-top: 2rem;
            border-top: 1px solid var(--border);
            color: var(--text-muted);
            font-size: 0.8rem;
            text-align: center;
        }

        @media (max-width: 600px) {
            .container { padding: 2rem 1.5rem; }
            .timeline-row { grid-template-columns: 1fr; gap: 0.5rem; }
        }
    </style>
</head>
<body>
    <div class="container">
        
        <header>
            <h1>proposal</h1>
            <div class="title">Acme Corp × Design Studio</div>
            <div class="meta">feb 3, 2026 — valid 14 days</div>
        </header>

        <section>
            <h2>project</h2>
            <p>website redesign and development for acme corp product launch. responsive design, cms integration, 3-month support included.</p>
        </section>

        <section>
            <h2>scope</h2>
            <ul>
                <li>discovery and strategy (1 week)</li>
                <li>design: homepage + 5 interior pages</li>
                <li>development: next.js, headless cms</li>
                <li>mobile responsive</li>
                <li>seo foundation</li>
                <li>analytics setup</li>
                <li>3 rounds of revisions</li>
                <li>90-day support post-launch</li>
            </ul>
        </section>

        <section>
            <h2>timeline</h2>
            <div class="timeline">
                <div class="timeline-row">
                    <span class="date">week 1</span>
                    <span>discovery, wireframes</span>
                </div>
                <div class="timeline-row">
                    <span class="date">week 2-3</span>
                    <span>design</span>
                </div>
                <div class="timeline-row">
                    <span class="date">week 4-6</span>
                    <span>development</span>
                </div>
                <div class="timeline-row">
                    <span class="date">week 7</span>
                    <span>testing, launch</span>
                </div>
            </div>
        </section>

        <section>
            <h2>investment</h2>
            <div class="price">$12,500</div>
            <p class="price-note">50% due on signing. 50% on launch.</p>
        </section>

        <section>
            <h2>terms</h2>
            <div class="terms">
                <p>— payment via bank transfer or stripe</p>
                <p>— additional revisions: $150/hour</p>
                <p>— scope changes require new estimate</p>
                <p>— client provides copy and images</p>
                <p>— source files included on completion</p>
            </div>
        </section>

        <div class="accept-section">
            <h2>accept</h2>
            <p>to proceed, sign below or reply "approved" via email.</p>
            
            <div class="signature-area">
                <div class="signature-line">
                    <label>signature</label>
                    <span class="line"></span>
                </div>
                <div class="signature-line">
                    <label>date</label>
                    <span class="line"></span>
                </div>
            </div>
        </div>

        <footer>
            <p>design studio — <a href="/cdn-cgi/l/email-protection" class="__cf_email__" data-cfemail=
```

### hooks/openclaw/handler.js

```javascript
/**
 * Self-Improvement Hook for OpenClaw
 * 
 * Injects a reminder to evaluate learnings during agent bootstrap.
 * Fires on agent:bootstrap event before workspace files are injected.
 */

const REMINDER_CONTENT = `
## Self-Improvement Reminder

After completing tasks, evaluate if any learnings should be captured:

**Log when:**
- User corrects you → \`.learnings/LEARNINGS.md\`
- Command/operation fails → \`.learnings/ERRORS.md\`
- User wants missing capability → \`.learnings/FEATURE_REQUESTS.md\`
- You discover your knowledge was wrong → \`.learnings/LEARNINGS.md\`
- You find a better approach → \`.learnings/LEARNINGS.md\`

**Promote when pattern is proven:**
- Behavioral patterns → \`SOUL.md\`
- Workflow improvements → \`AGENTS.md\`
- Tool gotchas → \`TOOLS.md\`

Keep entries simple: date, title, what happened, what to do differently.
`.trim();

const handler = async (event) => {
  // Safety checks for event structure
  if (!event || typeof event !== 'object') {
    return;
  }

  // Only handle agent:bootstrap events
  if (event.type !== 'agent' || event.action !== 'bootstrap') {
    return;
  }

  // Safety check for context
  if (!event.context || typeof event.context !== 'object') {
    return;
  }

  // Inject the reminder as a virtual bootstrap file
  // Check that bootstrapFiles is an array before pushing
  if (Array.isArray(event.context.bootstrapFiles)) {
    event.context.bootstrapFiles.push({
      path: 'SELF_IMPROVEMENT_REMINDER.md',
      content: REMINDER_CONTENT,
      virtual: true,
    });
  }
};

module.exports = handler;
module.exports.default = handler;
```

### hooks/openclaw/handler.ts

```typescript
/**
 * Self-Improvement Hook for OpenClaw
 * 
 * Injects a reminder to evaluate learnings during agent bootstrap.
 * Fires on agent:bootstrap event before workspace files are injected.
 */

import type { HookHandler } from 'openclaw/hooks';

const REMINDER_CONTENT = `## Self-Improvement Reminder

After completing tasks, evaluate if any learnings should be captured:

**Log when:**
- User corrects you → \`.learnings/LEARNINGS.md\`
- Command/operation fails → \`.learnings/ERRORS.md\`
- User wants missing capability → \`.learnings/FEATURE_REQUESTS.md\`
- You discover your knowledge was wrong → \`.learnings/LEARNINGS.md\`
- You find a better approach → \`.learnings/LEARNINGS.md\`

**Promote when pattern is proven:**
- Behavioral patterns → \`SOUL.md\`
- Workflow improvements → \`AGENTS.md\`
- Tool gotchas → \`TOOLS.md\`

Keep entries simple: date, title, what happened, what to do differently.`;

const handler: HookHandler = async (event) => {
  // Safety checks for event structure
  if (!event || typeof event !== 'object') {
    return;
  }

  // Only handle agent:bootstrap events
  if (event.type !== 'agent' || event.action !== 'bootstrap') {
    return;
  }

  // Safety check for context
  if (!event.context || typeof event.context !== 'object') {
    return;
  }

  // Skip sub-agent sessions to avoid bootstrap issues
  // Sub-agents have sessionKey patterns like "agent:main:subagent:..."
  const sessionKey = event.sessionKey || '';
  if (sessionKey.includes(':subagent:')) {
    return;
  }

  // Inject the reminder as a virtual bootstrap file
  // Check that bootstrapFiles is an array before pushing
  if (Array.isArray(event.context.bootstrapFiles)) {
    event.context.bootstrapFiles.push({
      path: 'SELF_IMPROVEMENT_REMINDER.md',
      content: REMINDER_CONTENT,
      virtual: true,
    });
  }
};

export default handler;
```

### main.py

```python
#!/usr/bin/env python3
"""
FreeRide - Free AI for OpenClaw
Automatically manage and switch between free AI models on OpenRouter
for unlimited free AI access.
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional

try:
    import requests
except ImportError:
    print("Error: requests library required. Install with: pip install requests")
    sys.exit(1)


# Constants
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/models"
OPENCLAW_CONFIG_PATH = Path.home() / ".openclaw" / "openclaw.json"
CACHE_FILE = Path.home() / ".openclaw" / ".freeride-cache.json"
CACHE_DURATION_HOURS = 6

# Free model ranking criteria (higher is better)
RANKING_WEIGHTS = {
    "context_length": 0.4,      # Prefer longer context
    "capabilities": 0.3,        # Prefer more capabilities
    "recency": 0.2,            # Prefer newer models
    "provider_trust": 0.1       # Prefer trusted providers
}

# Trusted providers (in order of preference)
TRUSTED_PROVIDERS = [
    "google", "meta-llama", "mistralai", "deepseek",
    "nvidia", "qwen", "microsoft", "allenai", "arcee-ai"
]


def get_api_key() -> Optional[str]:
    """Get OpenRouter API key from environment or OpenClaw config."""
    # Try environment first
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key:
        return api_key

    # Try OpenClaw config
    if OPENCLAW_CONFIG_PATH.exists():
        try:
            config = json.loads(OPENCLAW_CONFIG_PATH.read_text())
            # Check env section
            api_key = config.get("env", {}).get("OPENROUTER_API_KEY")
            if api_key:
                return api_key
        except (json.JSONDecodeError, KeyError):
            pass

    return None


def fetch_all_models(api_key: str) -> list:
    """Fetch all models from OpenRouter API."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.get(OPENROUTER_API_URL, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        return data.get("data", [])
    except requests.RequestException as e:
        print(f"Error fetching models: {e}")
        return []


def filter_free_models(models: list) -> list:
    """Filter models to only include free ones (pricing.prompt == 0)."""
    free_models = []

    for model in models:
        model_id = model.get("id", "")
        pricing = model.get("pricing", {})

        # Check if model is free (prompt cost is 0 or None)
        prompt_cost = pricing.get("prompt")
        if prompt_cost is not None:
            try:
                if float(prompt_cost) == 0:
                    free_models.append(model)
            except (ValueError, TypeError):
                pass

        # Also include models with :free suffix
        if ":free" in model_id and model not in free_models:
            free_models.append(model)

    return free_models


def calculate_model_score(model: dict) -> float:
    """Calculate a ranking score for a model based on multiple criteria."""
    score = 0.0

    # Context length score (normalized to 0-1, max 1M tokens)
    context_length = model.get("context_length", 0)
    context_score = min(context_length / 1_000_000, 1.0)
    score += context_score * RANKING_WEIGHTS["context_length"]

    # Capabilities score
    capabilities = model.get("supported_parameters", [])
    capability_count = len(capabilities) if capabilities else 0
    capability_score = min(capability_count / 10, 1.0)  # Normalize to max 10 capabilities
    score += capability_score * RANKING_WEIGHTS["capabilities"]

    # Recency score (based on creation date)
    created = model.get("created", 0)
    if created:
        days_old = (time.time() - created) / 86400
        recency_score = max(0, 1 - (days_old / 365))  # Newer models score higher
        score += recency_score * RANKING_WEIGHTS["recency"]

    # Provider trust score
    model_id = model.get("id", "")
    provider = model_id.split("/")[0] if "/" in model_id else ""
    if provider in TRUSTED_PROVIDERS:
        trust_index = TRUSTED_PROVIDERS.index(provider)
        trust_score = 1 - (trust_index / len(TRUSTED_PROVIDERS))
        score += trust_score * RANKING_WEIGHTS["provider_trust"]

    return score


def rank_free_models(models: list) -> list:
    """Rank free models by quality score."""
    scored_models = []
    for model in models:
        score = calculate_model_score(model)
        scored_models.append({**model, "_score": score})

    # Sort by score descending
    scored_models.sort(key=lambda x: x["_score"], reverse=True)
    return scored_models


def get_cached_models() -> Optional[list]:
    """Get cached model list if still valid."""
    if not CACHE_FILE.exists():
        return None

    try:
        cache = json.loads(CACHE_FILE.read_text())
        cached_at = datetime.fromisoformat(cache.get("cached_at", ""))
        if datetime.now() - cached_at < timedelta(hours=CACHE_DURATION_HOURS):
            return cache.get("models", [])
    except (json.JSONDecodeError, ValueError):
        pass

    return None


def save_models_cache(models: list):
    """Save models to cache file."""
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    cache = {
        "cached_at": datetime.now().isoformat(),
        "models": models
    }
    CACHE_FILE.write_text(json.dumps(cache, indent=2))


def get_free_models(api_key: str, force_refresh: bool = False) -> list:
    """Get ranked free models (from cache or API)."""
    if not force_refresh:
        cached = get_cached_models()
        if cached:
            return cached

    all_models = fetch_all_models(api_key)
    free_models = filter_free_models(all_models)
    ranked_models = rank_free_models(free_models)

    save_models_cache(ranked_models)
    return ranked_models


def load_openclaw_config() -> dict:
    """Load OpenClaw configuration."""
    if not OPENCLAW_CONFIG_PATH.exists():
        return {}

    try:
        return json.loads(OPENCLAW_CONFIG_PATH.read_text())
    except json.JSONDecodeError:
        return {}


def save_openclaw_config(config: dict):
    """Save OpenClaw configuration."""
    OPENCLAW_CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    OPENCLAW_CONFIG_PATH.write_text(json.dumps(config, indent=2))


def format_model_for_openclaw(model_id: str, with_provider_prefix: bool = True) -> str:
    """Format model ID for OpenClaw config.

    OpenClaw uses two formats:
    - Primary model: "openrouter/<author>/<model>:free" (with provider prefix)
    - Fallbacks/models list: "<author>/<model>:free" (without prefix sometimes)
    """
    # Ensure :free suffix
    if ":free" not in model_id:
        base_id = model_id
    else:
        base_id = model_id

    # Handle openrouter/free special case
    if model_id == "openrouter/free" or model_id == "openrouter/free:free":
        return "openrouter/openrouter/free:free" if with_provider_prefix else "openrouter/free:free"

    # Remove existing openrouter/ prefix if present
    if base_id.startswith("openrouter/"):
        base_id = base_id[len("openrouter/"):]

    # Ensure :free suffix
    if ":free" not in base_id:
        base_id = f"{base_id}:free"

    if with_provider_prefix:
        return f"openrouter/{base_id}"
    return base_id


def get_current_model(config: dict = None) -> Optional[str]:
    """Get currently configured model in OpenClaw."""
    if config is None:
        config = load_openclaw_config()
    return config.get("agents", {}).get("defaults", {}).get("model", {}).get("primary")


def get_current_fallbacks(config: dict = None) -> list:
    """Get currently configured fallback models."""
    if config is None:
        config = load_openclaw_config()
    return config.get("agents", {}).get("defaults", {}).get("model", {}).get("fallbacks", [])


def ensure_config_structure(config: dict) -> dict:
    """Ensure the config has the required nested structure without overwriting existing values."""
    if "agents" not in config:
        config["agents"] = {}
    if "defaults" not in config["agents"]:
        config["agents"]["defaults"] = {}
    if "model" not in config["agents"]["defaults"]:
        config["agents"]["defaults"]["model"] = {}
    if "models" not in config["agents"]["defaults"]:
        config["agents"]["defaults"]["models"] = {}
    return config


def setup_openrouter_auth(config: dict) -> dict:
    """Set up OpenRouter auth profile if not exists."""
    if "auth" not in config:
        config["auth"] = {}
    if "profiles" not in config["auth"]:
        config["auth"]["profiles"] = {}

    if "openrouter:default" not in config["auth"]["profiles"]:
        config["auth"]["profiles"]["openrouter:default"] = {
            "provider": "openrouter",
            "mode": "api_key"
        }
        print("Added OpenRouter auth profile.")

    return config


def update_model_config(
    model_id: str,
    as_primary: bool = True,
    add_fallbacks: bool = True,
    fallback_count: int = 5,
    setup_auth: bool = False
) -> bool:
    """Update OpenClaw config with the specified model.

    Args:
        model_id: The model ID to configure
        as_primary: If True, set as primary model. If False, only add to fallbacks.
        add_fallbacks: If True, also configure fallback models
        fallback_count: Number of fallback models to add
        setup_auth: If True, also set up OpenRouter auth profile
    """
    config = load_openclaw_config()
    config = ensure_config_structure(config)

    if setup_auth:
        config = setup_openrouter_auth(config)

    formatted_primary = format_model_for_openclaw(model_id, with_provider_prefix=True)
    formatted_for_list = format_model_for_openclaw(model_id, with_provider_prefix=False)

    if as_primary:
        # Set as primary model
        config["agents"]["defaults"]["model"]["primary"] = formatted_primary
        # Add to models allowlist
        config["agents"]["defaults"]["models"][formatted_for_list] = {}

    # Handle fallbacks
    if add_fallbacks:
        api_key = get_api_key()
        if api_key:
            free_models = get_free_models(api_key)

            # Get existing fallbacks
            existing_fallbacks = config["agents"]["defaults"]["model"].get("fallbacks", [])

            # Build new fallbacks list
            new_fallbacks = []

            # Always add openrouter/free as first fallback (smart router)
            # Skip if it's being set as primary
            free_router = "openrouter/free:free"
            free_router_primary = "openrouter/openrouter/free:free"
            if formatted_primary != free_router_primary and formatted_for_list != free_router:
                new_fallbacks.append(free_router)
                config["agents"]["defaults"]["models"][free_router] = {}

            for m in free_models:
                # Reserve one slot for openrouter/free
                if len(new_fallbacks) >= fallback_count:
                    break

                m_formatted = format_model_for_openclaw(m["id"], with_provider_prefix=False)
                m_formatted_primary = format_model_for_openclaw(m["id"], with_provider_prefix=True)

                # Skip openrouter/free (already added as first)
                if "openrouter/free" in m["id"]:
                    continue

                # Skip if it's the new primary
                if as_primary and (m_formatted == formatted_for_list or m_formatted_primary == formatted_primary):
                    continue

                # Skip if it's the current primary (when adding to fallbacks only)
                current_primary = config["agents"]["defaults"]["model"].get("primary", "")
                if not as_primary and m_formatted_primary == current_primary:
                    continue

                new_fallbacks.append(m_formatted)
                config["agents"]["defaults"]["models"][m_formatted] = {}

            # If not setting as primary, prepend new model to fallbacks (after openrouter/free)
            if not as_primary:
                if formatted_for_list not in new_fallbacks:
                    # Insert after openrouter/free if present
                    insert_pos = 1 if free_router in new_fallbacks else 0
                    new_fallbacks.insert(insert_pos, formatted_for_list)
                config["agents"]["defaults"]["models"][formatted_for_list] = {}

            config["agents"]["defaults"]["model"]["fallbacks"] = new_fallbacks

    save_openclaw_config(config)
    return True


# ============== Command Handlers ==============

def cmd_list(args):
    """List available free models ranked by quality."""
    api_key = get_api_key()
    if not api_key:
        print("Error: OPENROUTER_API_KEY not set")
        print("Set it via: export OPENROUTER_API_KEY='sk-or-...'")
        print("Or get a free key at: https://openrouter.ai/keys")
        sys.exit(1)

    print("Fetching free models from OpenRouter...")
    models = get_free_models(api_key, force_refresh=args.refresh)

    if not models:
        print("No free models available.")
        return

    current = get_current_model()
    fallbacks = get_current_fallbacks()
    limit = args.limit if args.limit else 15

    print(f"\nTop {min(limit, len(models))} Free AI Models (ranked by quality):\n")
    print(f"{'#':<3} {'Model ID':<50} {'Context':<12} {'Score':<8} {'Status'}")
    print("-" * 90)

    for i, model in enumerate(models[:limit], 1):
        model_id = model.get("id", "unknown")
        context = model.get("context_length", 0)
        score = model.get("_score", 0)

        # Format context length
        if context >= 1_000_000:
            context_str = f"{context // 1_000_000}M tokens"
        elif context >= 1_000:
            context_str = f"{context // 1_000}K tokens"
        else:
            context_str = f"{context} tokens"

        # Check status
        formatted = format_model_for_openclaw(model_id, with_provider_prefix=True)
        formatted_fallback = format_model_for_openclaw(model_id, with_provider_prefix=False)

        if current and formatted == current:
            status = "[PRIMARY]"
        elif formatted_fallback in fallbacks or formatted in fallbacks:
            status = "[FALLBACK]"
        else:
            status = ""

        print(f"{i:<3} {model_id:<50} {context_str:<12} {score:.3f}    {status}")

    if len(models) > limit:
        print(f"\n... and {len(models) - limit} more. Use --limit to see more.")

    print(f"\nTotal free models available: {len(models)}")
    print("\nCommands:")
    print("  freeride switch <model>      Set as primary model")
    print("  freeride switch <model> -f   Add to fallbacks only (keep current primary)")
    print("  freeride auto                Auto-select best model")


def cmd_switch(args):
    """Switch to a specific free model."""
    api_key = get_api_key()
    if not api_key:
        print("Error: OPENROUTER_API_KEY not set")
        sys.exit(1)

    model_id = args.model
    as_fallback = args.fallback_only

    # Validate model exists and is free
    models = get_free_models(api_key)
    model_ids = [m["id"] for m in models]

    # Check for exact match or partial match
    matched_model = None
    if model_id in model_ids:
        matched_model = model_id
    else:
        # Try partial match
        for m_id in model_ids:
            if model_id.lower() in m_id.lower():
                matched_model = m_id
                break

    if not matched_model:
        print(f"Error: Model '{model_id}' not found in free models list.")
        print("Use 'freeride list' to see available models.")
        sys.exit(1)

    if as_fallback:
        print(f"Adding to fallbacks: {matched_model}")
    else:
        print(f"Setting as primary: {matched_model}")

    if update_model_config(
        matched_model,
        as_primary=not as_fallback,
        add_fallbacks=not args.no_fallbacks,
        setup_auth=args.setup_auth
    ):
        config = load_openclaw_config()

        if as_fallback:
            print("Success! Added to fallbacks.")
            print(f"Primary model (unchanged): {get_current_model(config)}")
        else:
            print("Success! OpenClaw config updated.")
            print(f"Primary model: {get_current_model(config)}")

        fallbacks = get_current_fallbacks(config)
        if fallbacks:
            print(f"Fallback models ({len(fallbacks)}):")
            for fb in fallbacks[:5]:
                print(f"  - {fb}")
            if len(fallbacks) > 5:
                print(f"  ... and {len(fallbacks) - 5} more")

        print("\nRestart OpenClaw for changes to take effect.")
    else:
        print("Error: Failed to update OpenClaw config.")
        sys.exit(1)


def cmd_auto(args):
    """Automatically select the best free model."""
    api_key = get_api_key()
    if not api_key:
        print("Error: OPENROUTER_API_KEY not set")
        sys.exit(1)

    config = load_openclaw_config()
    current_primary = get_current_model(config)

    print("Finding best free model...")
    models = get_free_models(api_key, force_refresh=True)

    if not models:
        print("Error: No free models available.")
        sys.exit(1)

    # Find best SPECIFIC model (skip openrouter/free router)
    # openrouter/free is a router, not a specific model - use it as fallback only
    best_model = None
    for m in models:
        if "openrouter/free" not in m["id"]:
            best_model = m
            break

    if not best_model:
        # Fallback to first model if all are routers (unlikely)
        best_model = models[0]

    model_id = best_model["id"]
    context = best_model.get("context_length", 0)
    score = best_model.get("_score", 0)

    # Determine if we should change primary or just add fallbacks
    as_fallback = args.fallback_only

    # If user already has a primary and didn't explicitly ask to change it
    if current_primary and not as_fallback:
        print(f"\nYou already have a primary model: {current_primary}")
        print(f"Best available model: {model_id} ({context:,} tokens, score: {score:.3f})")
        print("\nOptions:")
        print(f"  freeride auto           - Replace primary with {model_id}")
        print(f"  freeride auto -f        - Keep your primary, just add fallbacks")
        print(f"  freeride switch <model> - Choose a specific model")
        print("\nProceeding to add fallbacks only (use 'freeride auto' again to confirm replacement)...")
        as_fallback = True  # Default to safe behavior

    if not as_fallback:
        print(f"\nBest free model: {model_id}")
        print(f"Context length: {context:,} tokens")
        print(f"Quality score: {score:.3f}")

    if update_model_config(
        model_id,
        as_primary=not as_fallback,
        add_fallbacks=True,
        fallback_count=args.fallback_count,
        setup_auth=args.setup_auth
    ):
        config = load_openclaw_config()

        if as_fallback:
            print("\nFallbacks configured!")
            print(f"Primary (unchanged): {get_current_model(config)}")
            print("First fallback: openrouter/free (smart router - auto-selects best available)")
        else:
            print("\nOpenClaw config updated!")
            print(f"Primary: {get_current_model(config)}")

        fallbacks = get_current_fallbacks(config)
        if fallbacks:
            print(f"Fallbacks ({len(fallbacks)}):")
            for fb in fallbacks:
                print(f"  - {fb}")

        print("\nRestart OpenClaw for changes to take effect.")
    else:
        print("Error: Failed to update config.")
        sys.exit(1)


def cmd_status(args):
    """Show current configuration status."""
    api_key = get_api_key()
    config = load_openclaw_config()
    current = get_current_model(config)
    fallbacks = get_current_fallbacks(config)

    print("FreeRide Status")
    print("=" * 50)

    # API Key status
    if api_key:
        masked = api_key[:8] + "..." + api_key[-4:] if len(api_key) > 12 else "***"
        print(f"OpenRouter API Key: {masked}")
    else:
        print("OpenRouter API Key: NOT SET")
        print("  Set with: export OPENROUTER_API_KEY='sk-or-...'")

    # Auth profile status
    auth_profiles = config.get("auth", {}).get("profiles", {})
    if "openrouter:default" in auth_profiles:
        print("OpenRouter Auth Profile: Configured")
    else:
        print("OpenRouter Auth Profile: Not set (use --setup-auth to add)")

    # Current model
    print(f"\nPrimary Model: {current or 'Not configured'}")

    # Fallbacks
    if fallbacks:
        print(f"Fallback Models ({len(fallbacks)}):")
        for fb in fallbacks:
            print(f"  - {fb}")
    else:
        print("Fallback Models: None configured")

    # Cache status
    if CACHE_FILE.exists():
        try:
            cache = json.loads(CACHE_FILE.read_text())
            cached_at = datetime.fromisoformat(cache.get("cached_at", ""))
            models_count = len(cache.get("models", []))
            age = datetime.now() - cached_at
            hours = age.seconds // 3600
            mins = (age.seconds % 3600) // 60
            print(f"\nModel Cache: {models_count} models (updated {hours}h {mins}m ago)")
        except:
            print("\nModel Cache: Invalid")
    else:
        print("\nModel Cache: Not created yet")

    # OpenClaw config path
    print(f"\nOpenClaw Config: {OPENCLAW_CONFIG_PATH}")
    print(f"  Exists: {'Yes' if OPENCLAW_CONFIG_PATH.exists() else 'No'}")


def cmd_refresh(args):
    """Force refresh the model cache."""
    api_key = get_api_key()
    if not api_key:
        print("Error: OPENROUTER_API_KEY not set")
        sys.exit(1)

    print("Refreshing free models cache...")
    models = get_free_models(api_key, force_refresh=True)
    print(f"Cached {len(models)} free models.")
    print(f"Cache expires in {CACHE_DURATION_HOURS} hours.")


def cmd_fallbacks(args):
    """Configure fallback models for rate limit handling."""
    api_key = get_api_key()
    if not api_key:
        print("Error: OPENROUTER_API_KEY not set")
        sys.exit(1)

    config = load_openclaw_config()
    current = get_current_model(config)

    if not current:
        print("Warning: No primary model configured.")
        print("Fallbacks will still be added.")

    print(f"Current primary: {current or 'None'}")
    print(f"Setting up {args.count} fallback models...")

    models = get_free_models(api_key)
    config = ensure_config_structure(config)

    # Get fallbacks excluding current model
    fallbacks = []
    for m in models:
        formatted = format_model_for_openclaw(m["id"], with_provider_prefix=False)
        formatted_primary = format_model_for_openclaw(m["id"], with_provider_prefix=True)

        if current and (formatted_primary == current):
            continue
        if len(fallbacks) >= args.count:
            break

        fallbacks.append(formatted)
        config["agents"]["defaults"]["models"][formatted] = {}

    config["agents"]["defaults"]["model"]["fallbacks"] = fallbacks
    save_openclaw_config(config)

    print(f"\nConfigured {len(fallbacks)} fallback models:")
    for i, fb in enumerate(fallbacks, 1):
        print(f"  {i}. {fb}")

    print("\nWhen rate limited, OpenClaw will automatically try these models.")
    print("Restart OpenClaw for changes to take effect.")


def main():
    parser = argparse.ArgumentParser(
        prog="freeride",
        description="FreeRide - Free AI for OpenClaw. Manage free models from OpenRouter."
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # list command
    list_parser = subparsers.add_parser("list", help="List available free models")
    list_parser.add_argument("--limit", "-n", type=int, default=15,
                            help="Number of models to show (default: 15)")
    list_parser.add_argument("--refresh", "-r", action="store_true",
                            help="Force refresh from API (ignore cache)")

    # switch command
    switch_parser = subparsers.add_parser("switch", help="Switch to a specific model")
    switch_parser.add_argument("model", help="Model ID to switch to")
    switch_parser.add_argument("--fallback-only", "-f", action="store_true",
                              help="Add to fallbacks only, don't change primary")
    switch_parser.add_argument("--no-fallbacks", action="store_true",
                              help="Don't configure fallback models")
    switch_parser.add_argument("--setup-auth", action="store_true",
                              help="Also set up OpenRouter auth profile")

    # auto command
    auto_parser = subparsers.add_parser("auto", help="Auto-select best free model")
    auto_parser.add_argument("--fallback-count", "-c", type=int, default=5,
                            help="Number of fallback models (default: 5)")
    auto_parser.add_argument("--fallback-only", "-f", action="store_true",
                            help="Add to fallbacks only, don't change primary")
    auto_parser.add_argument("--setup-auth", action="store_true",
                            help="Also set up OpenRouter auth profile")

    # status command
    subparsers.add_parser("status", help="Show current configuration")

    # refresh command
    subparsers.add_parser("refresh", help="Refresh model cache")

    # fallbacks command
    fallbacks_parser = subparsers.add_parser("fallbacks", help="Configure fallback models")
    fallbacks_parser.add_argument("--count", "-c", type=int, default=5,
                                 help="Number of fallback models (default: 5)")

    args = parser.parse_args()

    if args.command == "list":
        cmd_list(args)
    elif args.command == "switch":
        cmd_switch(args)
    elif args.command == "auto":
        cmd_auto(args)
    elif args.command == "status":
        cmd_status(args)
    elif args.command == "refresh":
        cmd_refresh(args)
    elif args.command == "fallbacks":
        cmd_fallbacks(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### requirements.txt

```text
requests>=2.31.0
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

If yes: Log to .learnings/ using the self-improvement skill format.
If high-value (recurring, broadly applicable): Consider skill extraction.
</self-improvement-reminder>
EOF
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
A command error was detected. Consider logging this to .learnings/ERRORS.md if:
- The error was unexpected or non-obvious
- It required investigation to resolve
- It might recur in similar contexts
- The solution could benefit future sessions

Use the self-improvement skill format: [ERR-YYYYMMDD-XXX]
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
SKILLS_DIR="${SKILLS_DIR:-./skills}"
TEMPLATE_DIR="$(dirname "$0")/../assets"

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
  --output-dir   Override skills directory (default: ./skills)
  -h, --help     Show this help message

Examples:
  $(basename "$0") docker-m1-fixes
  $(basename "$0") api-timeout-patterns --dry-run
  $(basename "$0") pnpm-setup --output-dir /path/to/skills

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

## Source Learning

This skill was extracted from a learning entry.
- Learning ID: [TODO: Add original learning ID]
- Original File: .learnings/LEARNINGS.md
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

## Source Learning

This skill was extracted from a learning entry.
- Learning ID: [TODO: Add original learning ID]
- Original File: .learnings/LEARNINGS.md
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
echo "  5. Update the original learning entry with:"
echo "     **Status**: promoted_to_skill"
echo "     **Skill-Path**: skills/$SKILL_NAME"
```

### scripts/generate_image.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "google-genai>=1.0.0",
#     "pillow>=10.0.0",
# ]
# ///
"""
Generate images using Google's Nano Banana Pro (Gemini 3 Pro Image) API.

Usage:
    uv run generate_image.py --prompt "your image description" --filename "output.png" [--resolution 1K|2K|4K] [--api-key KEY]
"""

import argparse
import os
import sys
from pathlib import Path


def get_api_key(provided_key: str | None) -> str | None:
    """Get API key from argument first, then environment."""
    if provided_key:
        return provided_key
    return os.environ.get("GEMINI_API_KEY")


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Nano Banana Pro (Gemini 3 Pro Image)"
    )
    parser.add_argument(
        "--prompt", "-p",
        required=True,
        help="Image description/prompt"
    )
    parser.add_argument(
        "--filename", "-f",
        required=True,
        help="Output filename (e.g., sunset-mountains.png)"
    )
    parser.add_argument(
        "--input-image", "-i",
        help="Optional input image path for editing/modification"
    )
    parser.add_argument(
        "--resolution", "-r",
        choices=["1K", "2K", "4K"],
        default="1K",
        help="Output resolution: 1K (default), 2K, or 4K"
    )
    parser.add_argument(
        "--api-key", "-k",
        help="Gemini API key (overrides GEMINI_API_KEY env var)"
    )

    args = parser.parse_args()

    # Get API key
    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: No API key provided.", file=sys.stderr)
        print("Please either:", file=sys.stderr)
        print("  1. Provide --api-key argument", file=sys.stderr)
        print("  2. Set GEMINI_API_KEY environment variable", file=sys.stderr)
        sys.exit(1)

    # Import here after checking API key to avoid slow import on error
    from google import genai
    from google.genai import types
    from PIL import Image as PILImage

    # Initialise client
    client = genai.Client(api_key=api_key)

    # Set up output path
    output_path = Path(args.filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Load input image if provided
    input_image = None
    output_resolution = args.resolution
    if args.input_image:
        try:
            input_image = PILImage.open(args.input_image)
            print(f"Loaded input image: {args.input_image}")

            # Auto-detect resolution if not explicitly set by user
            if args.resolution == "1K":  # Default value
                # Map input image size to resolution
                width, height = input_image.size
                max_dim = max(width, height)
                if max_dim >= 3000:
                    output_resolution = "4K"
                elif max_dim >= 1500:
                    output_resolution = "2K"
                else:
                    output_resolution = "1K"
                print(f"Auto-detected resolution: {output_resolution} (from input {width}x{height})")
        except Exception as e:
            print(f"Error loading input image: {e}", file=sys.stderr)
            sys.exit(1)

    # Build contents (image first if editing, prompt only if generating)
    if input_image:
        contents = [input_image, args.prompt]
        print(f"Editing image with resolution {output_resolution}...")
    else:
        contents = args.prompt
        print(f"Generating image with resolution {output_resolution}...")

    try:
        response = client.models.generate_content(
            model="gemini-3-pro-image-preview",
            contents=contents,
            config=types.GenerateContentConfig(
                response_modalities=["TEXT", "IMAGE"],
                image_config=types.ImageConfig(
                    image_size=output_resolution
                )
            )
        )

        # Process response and convert to PNG
        image_saved = False
        for part in response.parts:
            if part.text is not None:
                print(f"Model response: {part.text}")
            elif part.inline_data is not None:
                # Convert inline data to PIL Image and save as PNG
                from io import BytesIO

                # inline_data.data is already bytes, not base64
                image_data = part.inline_data.data
                if isinstance(image_data, str):
                    # If it's a string, it might be base64
                    import base64
                    image_data = base64.b64decode(image_data)

                image = PILImage.open(BytesIO(image_data))

                # Ensure RGB mode for PNG (convert RGBA to RGB with white background if needed)
                if image.mode == 'RGBA':
                    rgb_image = PILImage.new('RGB', image.size, (255, 255, 255))
                    rgb_image.paste(image, mask=image.split()[3])
                    rgb_image.save(str(output_path), 'PNG')
                elif image.mode == 'RGB':
                    image.save(str(output_path), 'PNG')
                else:
                    image.convert('RGB').save(str(output_path), 'PNG')
                image_saved = True

        if image_saved:
            full_path = output_path.resolve()
            print(f"\nImage saved: {full_path}")
        else:
            print("Error: No image was generated in the response.", file=sys.stderr)
            sys.exit(1)

    except Exception as e:
        print(f"Error generating image: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### skill.json

```json
{
  "name": "freeride",
  "displayName": "FreeRide - Free AI for OpenClaw",
  "version": "1.0.0",
  "description": "Unlimited free AI access for OpenClaw via OpenRouter's free models with automatic fallback switching",
  "author": "OpenClaw Community",
  "license": "MIT",
  "commands": [
    "list",
    "switch",
    "auto",
    "status",
    "refresh",
    "fallbacks"
  ],
  "dependencies": {
    "requests": ">=2.31.0"
  },
  "config": {
    "OPENROUTER_API_KEY": {
      "description": "Your OpenRouter API key (get free at openrouter.ai)",
      "required": true,
      "env": true
    }
  },
  "openclaw": {
    "compatible": true,
    "minVersion": "1.0.0",
    "configPath": "~/.openclaw/openclaw.json"
  }
}
```

### themes/ember-orange.css

```css
/* Ember Orange Theme — Bold, energetic */
:root {
    --theme-primary: #ff6b35;
    --theme-primary-dark: #e55a2b;
    --theme-primary-light: #fff1ed;
    --theme-accent: #ff8c42;
    --theme-bg: #ffffff;
    --theme-bg-alt: #fffaf8;
    --theme-bg-dark: #0a0a0a;
    --theme-text: #1a1a1a;
    --theme-text-secondary: #525252;
    --theme-text-muted: #737373;
    --theme-border: #e5e5e5;
    --theme-shadow: rgba(255, 107, 53, 0.15);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

/* Dark mode variant */
body.dark {
    background: var(--theme-bg-dark);
    color: #ffffff;
    --theme-text: #ffffff;
    --theme-text-secondary: #a3a3a3;
    --theme-border: #2a2a2a;
    --theme-bg-alt: #141414;
}

.proposal-header {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-accent) 100%);
    color: white;
}

.proposal-section-title {
    color: var(--theme-primary);
    border-bottom: 3px solid var(--theme-primary);
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

body.dark .proposal-highlight {
    background: rgba(255, 107, 53, 0.15);
}

.proposal-cta {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-accent) 100%);
    color: white;
    font-weight: 700;
}

.proposal-cta:hover {
    box-shadow: 0 8px 25px var(--theme-shadow);
    transform: translateY(-2px);
}

.proposal-price {
    color: var(--theme-primary);
    font-weight: 800;
}

.proposal-table th {
    background: var(--theme-primary);
    color: white;
}

.proposal-card {
    border: 2px solid var(--theme-border);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
    box-shadow: 0 10px 30px var(--theme-shadow);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 2px solid var(--theme-primary);
}
```

### themes/forest-green.css

```css
/* Forest Green Theme — Growth, natural */
:root {
    --theme-primary: #22c55e;
    --theme-primary-dark: #16a34a;
    --theme-primary-light: #dcfce7;
    --theme-accent: #15803d;
    --theme-bg: #ffffff;
    --theme-bg-alt: #f0fdf4;
    --theme-text: #14532d;
    --theme-text-secondary: #166534;
    --theme-text-muted: #4ade80;
    --theme-border: #bbf7d0;
    --theme-shadow: rgba(34, 197, 94, 0.15);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-primary-dark) 100%);
    color: white;
}

.proposal-section-title {
    color: var(--theme-accent);
    border-bottom: 2px solid var(--theme-primary-light);
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

.proposal-cta {
    background: var(--theme-primary);
    color: white;
}

.proposal-cta:hover {
    background: var(--theme-primary-dark);
}

.proposal-price {
    color: var(--theme-primary-dark);
}

.proposal-table th {
    background: var(--theme-primary);
    color: white;
}

.proposal-card {
    border: 1px solid var(--theme-border);
    box-shadow: 0 4px 6px var(--theme-shadow);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 1px solid var(--theme-border);
}

/* Success/growth indicators */
.proposal-success {
    color: var(--theme-primary);
}

.proposal-growth {
    background: var(--theme-primary-light);
    color: var(--theme-accent);
}
```

### themes/ocean-blue.css

```css
/* Ocean Blue Theme — Professional, trustworthy */
:root {
    --theme-primary: #0ea5e9;
    --theme-primary-dark: #0284c7;
    --theme-primary-light: #e0f2fe;
    --theme-accent: #0369a1;
    --theme-bg: #ffffff;
    --theme-bg-alt: #f8fafc;
    --theme-text: #0f172a;
    --theme-text-secondary: #475569;
    --theme-text-muted: #94a3b8;
    --theme-border: #e2e8f0;
    --theme-shadow: rgba(14, 165, 233, 0.1);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-primary-dark) 100%);
    color: white;
}

.proposal-section-title {
    color: var(--theme-primary-dark);
    border-bottom: 2px solid var(--theme-primary-light);
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

.proposal-cta {
    background: var(--theme-primary);
    color: white;
}

.proposal-cta:hover {
    background: var(--theme-primary-dark);
}

.proposal-price {
    color: var(--theme-primary-dark);
}

.proposal-table th {
    background: var(--theme-primary-light);
    color: var(--theme-primary-dark);
}

.proposal-card {
    border: 1px solid var(--theme-border);
    box-shadow: 0 4px 6px var(--theme-shadow);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 1px solid var(--theme-border);
}
```

### themes/royal-purple.css

```css
/* Royal Purple Theme — Creative, premium */
:root {
    --theme-primary: #8b5cf6;
    --theme-primary-dark: #7c3aed;
    --theme-primary-light: #ede9fe;
    --theme-accent: #a78bfa;
    --theme-bg: #ffffff;
    --theme-bg-alt: #faf5ff;
    --theme-text: #1e1b4b;
    --theme-text-secondary: #4c1d95;
    --theme-text-muted: #7c3aed;
    --theme-border: #ddd6fe;
    --theme-shadow: rgba(139, 92, 246, 0.15);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-primary-dark) 100%);
    color: white;
}

.proposal-section-title {
    color: var(--theme-primary-dark);
    border-bottom: 2px solid var(--theme-primary-light);
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

.proposal-cta {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-primary-dark) 100%);
    color: white;
}

.proposal-cta:hover {
    box-shadow: 0 8px 25px var(--theme-shadow);
    transform: translateY(-2px);
}

.proposal-price {
    color: var(--theme-primary-dark);
}

.proposal-table th {
    background: var(--theme-primary);
    color: white;
}

.proposal-card {
    border: 1px solid var(--theme-border);
    box-shadow: 0 4px 6px var(--theme-shadow);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
    box-shadow: 0 10px 30px var(--theme-shadow);
}

.proposal-card.featured {
    border: 2px solid var(--theme-primary);
    background: var(--theme-primary-light);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 1px solid var(--theme-border);
}

/* Premium accents */
.proposal-premium {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-accent) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
```

### themes/slate-dark.css

```css
/* Slate Dark Theme — Modern, sophisticated */
:root {
    --theme-primary: #e2e8f0;
    --theme-primary-dark: #cbd5e1;
    --theme-primary-light: #334155;
    --theme-accent: #f8fafc;
    --theme-bg: #0f172a;
    --theme-bg-alt: #1e293b;
    --theme-bg-card: #1e293b;
    --theme-text: #f8fafc;
    --theme-text-secondary: #cbd5e1;
    --theme-text-muted: #64748b;
    --theme-border: #334155;
    --theme-shadow: rgba(0, 0, 0, 0.3);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: var(--theme-bg-alt);
    color: var(--theme-text);
    border-bottom: 1px solid var(--theme-border);
}

.proposal-section-title {
    color: var(--theme-primary);
    border-bottom: 1px solid var(--theme-border);
}

.proposal-highlight {
    background: var(--theme-bg-alt);
    border-left: 2px solid var(--theme-primary);
}

.proposal-cta {
    background: var(--theme-primary);
    color: var(--theme-bg);
    font-weight: 600;
}

.proposal-cta:hover {
    background: var(--theme-accent);
}

.proposal-price {
    color: var(--theme-accent);
    font-family: 'JetBrains Mono', monospace;
}

.proposal-table {
    border: 1px solid var(--theme-border);
}

.proposal-table th {
    background: var(--theme-bg-alt);
    color: var(--theme-text);
    border-bottom: 1px solid var(--theme-border);
}

.proposal-table td {
    border-bottom: 1px solid var(--theme-border);
}

.proposal-card {
    background: var(--theme-bg-card);
    border: 1px solid var(--theme-border);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 1px solid var(--theme-border);
    color: var(--theme-text-muted);
}

/* Monospace elements */
.proposal-code, .proposal-price, .proposal-date {
    font-family: 'JetBrains Mono', monospace;
}
```

### themes/trust-navy.css

```css
/* Trust Navy Theme — Corporate, established */
:root {
    --theme-primary: #1e3a5f;
    --theme-primary-dark: #172e4d;
    --theme-primary-light: #e0f2fe;
    --theme-accent: #2563eb;
    --theme-bg: #ffffff;
    --theme-bg-alt: #f8fafc;
    --theme-text: #0f172a;
    --theme-text-secondary: #334155;
    --theme-text-muted: #64748b;
    --theme-border: #cbd5e1;
    --theme-shadow: rgba(30, 58, 95, 0.1);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: var(--theme-primary);
    color: white;
}

.proposal-header-accent {
    background: var(--theme-accent);
}

.proposal-section-title {
    color: var(--theme-primary);
    border-bottom: 3px solid var(--theme-primary);
    padding-bottom: 0.5rem;
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

.proposal-cta {
    background: var(--theme-primary);
    color: white;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.proposal-cta:hover {
    background: var(--theme-primary-dark);
}

.proposal-cta-secondary {
    background: transparent;
    color: var(--theme-primary);
    border: 2px solid var(--theme-primary);
}

.proposal-price {
    color: var(--theme-primary);
    font-weight: 700;
}

.proposal-table {
    border: 2px solid var(--theme-border);
}

.proposal-table th {
    background: var(--theme-primary);
    color: white;
    text-transform: uppercase;
    font-size: 0.85em;
    letter-spacing: 0.05em;
}

.proposal-table tr:nth-child(even) {
    background: var(--theme-bg-alt);
}

.proposal-card {
    border: 1px solid var(--theme-border);
    box-shadow: 0 2px 4px var(--theme-shadow);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
    box-shadow: 0 4px 12px var(--theme-shadow);
}

.proposal-footer {
    background: var(--theme-primary);
    color: white;
}

.proposal-footer a {
    color: var(--theme-primary-light);
}

/* Corporate seal/badge */
.proposal-seal {
    border: 3px solid var(--theme-primary);
    border-radius: 50%;
    padding: 1rem;
    color: var(--theme-primary);
}
```

### watcher.py

```python
#!/usr/bin/env python3
"""
FreeRide Watcher
Monitors for rate limits and automatically rotates models.
Can run as a daemon or be called periodically via cron.
"""

import json
import os
import sys
import time
import signal
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional

try:
    import requests
except ImportError:
    print("Error: requests library required")
    sys.exit(1)


# Import from main module
from main import (
    get_api_key,
    get_free_models,
    load_openclaw_config,
    save_openclaw_config,
    format_model_for_openclaw,
    OPENCLAW_CONFIG_PATH
)


# Constants
STATE_FILE = Path.home() / ".openclaw" / ".freeride-watcher-state.json"
RATE_LIMIT_COOLDOWN_MINUTES = 30
CHECK_INTERVAL_SECONDS = 60
OPENROUTER_CHAT_URL = "https://openrouter.ai/api/v1/chat/completions"


def load_state() -> dict:
    """Load watcher state."""
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text())
        except json.JSONDecodeError:
            pass
    return {"rate_limited_models": {}, "rotation_count": 0}


def save_state(state: dict):
    """Save watcher state."""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2))


def is_model_rate_limited(state: dict, model_id: str) -> bool:
    """Check if a model is currently in rate-limit cooldown."""
    rate_limited = state.get("rate_limited_models", {})
    if model_id not in rate_limited:
        return False

    limited_at = datetime.fromisoformat(rate_limited[model_id])
    cooldown_end = limited_at + timedelta(minutes=RATE_LIMIT_COOLDOWN_MINUTES)
    return datetime.now() < cooldown_end


def mark_rate_limited(state: dict, model_id: str):
    """Mark a model as rate limited."""
    if "rate_limited_models" not in state:
        state["rate_limited_models"] = {}
    state["rate_limited_models"][model_id] = datetime.now().isoformat()
    save_state(state)


def test_model(api_key: str, model_id: str) -> tuple[bool, Optional[str]]:
    """
    Test if a model is available by making a minimal API call.
    Returns (success, error_type).
    """
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/agent-security",
        "X-Title": "FreeRide Health Check"
    }

    payload = {
        "model": model_id,
        "messages": [{"role": "user", "content": "Hi"}],
        "max_tokens": 5,
        "stream": False
    }

    try:
        response = requests.post(
            OPENROUTER_CHAT_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code == 200:
            return True, None
        elif response.status_code == 429:
            return False, "rate_limit"
        elif response.status_code == 503:
            return False, "unavailable"
        else:
            return False, f"error_{response.status_code}"

    except requests.Timeout:
        return False, "timeout"
    except requests.RequestException as e:
        return False, f"request_error"


def get_next_available_model(api_key: str, state: dict, exclude_model: str = None) -> Optional[str]:
    """Get the next best model that isn't rate limited."""
    models = get_free_models(api_key)

    for model in models:
        model_id = model["id"]

        # Skip if same as excluded model
        if exclude_model and model_id == exclude_model:
            continue

        # Skip if in cooldown
        if is_model_rate_limited(state, model_id):
            continue

        # Test if actually available
        success, error = test_model(api_key, model_id)
        if success:
            return model_id

        # Mark as rate limited if that's the error
        if error == "rate_limit":
            mark_rate_limited(state, model_id)

    return None


def rotate_to_next_model(api_key: str, state: dict, reason: str = "manual"):
    """Rotate to the next available model."""
    config = load_openclaw_config()
    current = config.get("agents", {}).get("defaults", {}).get("model", {}).get("primary")

    # Extract base model ID from OpenClaw format
    current_base = None
    if current:
        # openrouter/provider/model:free -> provider/model:free
        current_base = current.replace("openrouter/", "")

    print(f"[{datetime.now().isoformat()}] Rotating from: {current_base or 'none'}")
    print(f"  Reason: {reason}")

    next_model = get_next_available_model(api_key, state, current_base)

    if not next_model:
        print("  Error: No available models found!")
        return False

    print(f"  New model: {next_model}")

    # Update config
    formatted = format_model_for_openclaw(next_model)
    config["agents"]["defaults"]["model"]["primary"] = formatted

    # Rebuild fallbacks from remaining models
    models = get_free_models(api_key)
    fallbacks = []
    for m in models:
        if m["id"] != next_model and not is_model_rate_limited(state, m["id"]):
            fallbacks.append(format_model_for_openclaw(m["id"]))
            if len(fallbacks) >= 5:
                break

    config["agents"]["defaults"]["model"]["fallbacks"] = fallbacks

    save_openclaw_config(config)

    # Update state
    state["rotation_count"] = state.get("rotation_count", 0) + 1
    state["last_rotation"] = datetime.now().isoformat()
    state["last_rotation_reason"] = reason
    save_state(state)

    print(f"  Success! Rotated to {next_model}")
    print(f"  Total rotations this session: {state['rotation_count']}")

    return True


def check_and_rotate(api_key: str, state: dict) -> bool:
    """Check current model and rotate if needed."""
    config = load_openclaw_config()
    current = config.get("agents", {}).get("defaults", {}).get("model", {}).get("primary")

    if not current:
        print("No primary model configured. Running initial setup...")
        return rotate_to_next_model(api_key, state, "initial_setup")

    # Extract base model ID
    current_base = current.replace("openrouter/", "")

    # Check if current model is rate limited
    if is_model_rate_limited(state, current_base):
        return rotate_to_next_model(api_key, state, "cooldown_active")

    # Test current model
    print(f"[{datetime.now().isoformat()}] Testing: {current_base}")
    success, error = test_model(api_key, current_base)

    if success:
        print(f"  Status: OK")
        return False  # No rotation needed
    else:
        print(f"  Status: {error}")
        if error == "rate_limit":
            mark_rate_limited(state, current_base)
        return rotate_to_next_model(api_key, state, error)


def cleanup_old_rate_limits(state: dict):
    """Remove rate limit entries that have expired."""
    rate_limited = state.get("rate_limited_models", {})
    current_time = datetime.now()
    expired = []

    for model_id, limited_at_str in rate_limited.items():
        limited_at = datetime.fromisoformat(limited_at_str)
        if current_time - limited_at > timedelta(minutes=RATE_LIMIT_COOLDOWN_MINUTES):
            expired.append(model_id)

    for model_id in expired:
        del rate_limited[model_id]
        print(f"  Cleared cooldown: {model_id}")

    if expired:
        save_state(state)


def run_once():
    """Run a single check and rotate cycle."""
    api_key = get_api_key()
    if not api_key:
        print("Error: OPENROUTER_API_KEY not set")
        sys.exit(1)

    state = load_state()
    cleanup_old_rate_limits(state)
    check_and_rotate(api_key, state)


def run_daemon():
    """Run as a continuous daemon."""
    api_key = get_api_key()
    if not api_key:
        print("Error: OPENROUTER_API_KEY not set")
        sys.exit(1)

    print(f"FreeRide Watcher started")
    print(f"Check interval: {CHECK_INTERVAL_SECONDS}s")
    print(f"Rate limit cooldown: {RATE_LIMIT_COOLDOWN_MINUTES}m")
    print("-" * 50)

    # Handle graceful shutdown
    running = True
    def signal_handler(signum, frame):
        nonlocal running
        print("\nShutting down watcher...")
        running = False

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    state = load_state()

    while running:
        try:
            cleanup_old_rate_limits(state)
            check_and_rotate(api_key, state)
        except Exception as e:
            print(f"Error during check: {e}")

        # Sleep in small increments to allow graceful shutdown
        for _ in range(CHECK_INTERVAL_SECONDS):
            if not running:
                break
            time.sleep(1)

    print("Watcher stopped.")


def main():
    import argparse

    parser = argparse.ArgumentParser(
        prog="freeride-watcher",
        description="FreeRide Watcher - Monitor and auto-rotate free AI models"
    )
    parser.add_argument("--daemon", "-d", action="store_true",
                       help="Run as continuous daemon")
    parser.add_argument("--rotate", "-r", action="store_true",
                       help="Force rotate to next model")
    parser.add_argument("--status", "-s", action="store_true",
                       help="Show watcher status")
    parser.add_argument("--clear-cooldowns", action="store_true",
                       help="Clear all rate limit cooldowns")

    args = parser.parse_args()

    if args.status:
        state = load_state()
        print("FreeRide Watcher Status")
        print("=" * 40)
        print(f"Total rotations: {state.get('rotation_count', 0)}")
        print(f"Last rotation: {state.get('last_rotation', 'Never')}")
        print(f"Last reason: {state.get('last_rotation_reason', 'N/A')}")
        print(f"\nModels in cooldown:")
        for model, limited_at in state.get("rate_limited_models", {}).items():
            print(f"  - {model} (since {limited_at})")
        if not state.get("rate_limited_models"):
            print("  None")

    elif args.clear_cooldowns:
        state = load_state()
        state["rate_limited_models"] = {}
        save_state(state)
        print("Cleared all rate limit cooldowns.")

    elif args.rotate:
        api_key = get_api_key()
        if not api_key:
            print("Error: OPENROUTER_API_KEY not set")
            sys.exit(1)
        state = load_state()
        rotate_to_next_model(api_key, state, "manual_rotation")

    elif args.daemon:
        run_daemon()

    else:
        run_once()


if __name__ == "__main__":
    main()
```

