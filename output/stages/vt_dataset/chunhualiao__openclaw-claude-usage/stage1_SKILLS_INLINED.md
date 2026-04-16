---
name: claude-usage
description: Check Claude Max plan usage limits by launching Claude Code and running /usage. Use when the user asks about Claude plan usage, remaining quota, rate limits, or sends /claude_usage.
---

# Claude Usage

Check Claude Max subscription usage by launching Claude Code interactively.

## Requirements

- `expect` must be installed (available at `/usr/bin/expect` on macOS)
- Claude Code CLI must be installed and authenticated

## Procedure

Use `expect` to automate the interactive TUI (the `/usage` command is a terminal UI, not a simple CLI):

1. Run the expect script to launch Claude Code and execute `/usage`:
   ```bash
   expect -c '
   spawn claude
   expect "Welcome"
   send "/usage\r"
   expect "Show plan usage"
   sleep 1
   send "\r"
   expect "Resets"
   '
   ```

2. Parse the output for these metrics:
   - **Current session**: Look for "Current session" line with percentage and reset time
   - **Current week (all models)**: Look for "Current week (all models)" with percentage and reset date
   - **Current week (Sonnet only)**: Look for "Current week (Sonnet only)" with percentage
   - **Extra usage**: Look for "Extra usage" line

3. Strip ANSI escape codes from output before parsing

4. Format and relay the metrics to the user

## Example Output

The expect script returns something like:
```
Current session     ██████████░░░░░░░░░░░░░░░░░ 21% used    Resets 5:59pm (America/Los_Angeles)

Current week (all models)
████████████████████████░░░░░░░░░░░░░ 28% used    Resets Feb 21 at 6am (America/Los_Angeles)

Current week (Sonnet only)
█████████████████████████░░░░░░░░░░░░ 29% used    Resets Feb 21 at 7am (America/Los_Angeles)

Extra usage
Extra usage not enabled • /extra-usage to enable

$50 free extra usage · /extra-usage to enable
```

## Fallback

If `expect` is not available, fall back to:
1. `claude auth status` - shows subscription type (Max/Pro)
2. `~/.claude/stats-cache.json` - shows local session token counts (limited data)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-16

### Added
- Initial release
- Interactive Claude Code usage checking
- Parse and relay Claude Max subscription metrics
- Support for session and weekly usage tracking

### README.md

# claude-usage

Check your Claude Max subscription usage limits via the Claude Code CLI.

## What It Does

This skill launches the Claude Code CLI interactively, runs the `/usage` command, and extracts your current subscription usage metrics including:

- **Current session usage**: percentage used and reset time
- **Current week (all models)**: percentage used and reset date
- **Current week (Sonnet only)**: percentage used (if available)

Perfect for monitoring your Claude API quota without leaving your agent workflow.

## Requirements

- **Claude Code CLI** must be installed and authenticated
  - Install: `npm install -g @anthropic-ai/claude-code` or `brew install anthropic-ai/tap/claude`
  - Authenticate: `claude auth login`
- **Claude Max subscription** (the skill checks Max plan usage)
- **expect** must be installed (available on macOS via `/usr/bin/expect`)

## Installation

### As a standalone skill:

```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/openclaw-community/openclaw-skill-claude-usage.git claude-usage
```

## Usage

Ask your agent:
- "What's my Claude usage?"
- "How much Claude quota do I have left?"
- "Check my Claude Max subscription limits"
- Or send: `/claude_usage`

The agent will:
1. Launch Claude Code CLI using `expect` script automation
2. Execute the `/usage` command automatically
3. Parse the output and strip ANSI codes
4. Return your usage metrics in a readable format

## Example Output

```
Current session: 21% used (Resets 5:59pm PST)
Current week (all models): 28% used (Resets Feb 21 at 6am PST)
Current week (Sonnet only): 29% used (Resets Feb 21 at 7am PST)
Extra usage: $50 free available
```

## Scope & Boundaries

**What this skill handles:**
- Reading Claude Max plan usage from Claude Code CLI
- Parsing and formatting usage metrics for user

**What this skill does NOT handle:**
- Modifying subscription plans or billing
- Enabling/disabling extra usage
- API credit management (separate from Max plan)
- Checking usage for other accounts

**Where it ends:**
- Delivers formatted usage metrics to user
- Does not take any action on the account

## Files

- **SKILL.md** - Main skill documentation with detailed procedure
- **skill.yml** - Skill metadata and configuration
- **tests/test-triggers.json** - Example triggers for testing
- **scripts/** - Executable scripts (placeholder)
- **references/** - Reference documentation (placeholder)

## License

MIT License - See [LICENSE](LICENSE) for details


## [Inlined Source Files]

### STATUS.json

```json
{
  "skill": "claude-usage",
  "stage": "competitive",
  "competitivePosition": "behind",
  "competitiveAction": "deprecate",
  "auditDate": "2026-02-17",
  "auditBatch": "comp-rose-releaser",
  "notes": "Superseded by native /usage command in Claude Code, ccusage CLI (full analytics), CC Usage MCP, and token-budget-monitor. PTY choreography approach is brittle and adds minimal value. Recommend archiving in favor of ccusage integration or expanding token-usage skill."
}
```

### _meta.json

```json
{
  "owner": "chunhualiao",
  "slug": "openclaw-claude-usage",
  "displayName": "Claude Usage Release",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771365626668,
    "commit": "https://github.com/openclaw/skills/commit/189de53611e7f977099ea371962ec04fdedfd618"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771286362355,
      "commit": "https://github.com/openclaw/skills/commit/8ea5d6ba58ae3f9fe4960b2dd77635cdf633e973"
    }
  ]
}
```

### skill.yml

```yaml
name: claude-usage
description: Check Claude Max plan usage limits by launching Claude Code and running /usage. Use when the user asks about Claude plan usage, remaining quota, rate limits, or sends /claude_usage.
version: 1.0.0
author: openclaw-community
category: tools
tags:
  - claude
  - usage
  - monitoring
  - cli
requirements:
  - Claude Code CLI installed and authenticated
  - pty support for interactive sessions
```

### tests/test-triggers.json

```json
[
  {
    "trigger": "What's my Claude usage?",
    "expected_behavior": "Launch Claude Code CLI interactively, send /usage command, parse and return usage metrics"
  },
  {
    "trigger": "/claude_usage",
    "expected_behavior": "Launch Claude Code CLI interactively, send /usage command, parse and return usage metrics"
  },
  {
    "trigger": "How much Claude quota do I have left?",
    "expected_behavior": "Launch Claude Code CLI interactively, send /usage command, parse and return remaining quota information"
  },
  {
    "trigger": "Check my Claude Max subscription limits",
    "expected_behavior": "Launch Claude Code CLI interactively, send /usage command, parse and return subscription limit details"
  }
]
```

