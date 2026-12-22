---
name: clawbridge
description: Run Clawbridge discovery from OpenClaw chat
metadata:
  openclaw:
    emoji: "🌉"
    homepage: "https://clawbridge.cloud"
    requires:
      bins: ["clawbridge"]
    install:
      - id: "install-script"
        kind: "shell"
        label: "Install via script (recommended)"
        command: "curl -fsSL https://clawbridge.cloud/install | bash"
        bins: ["clawbridge"]
---

# Clawbridge Skill

> **Optional chat command** to trigger Clawbridge from OpenClaw.

## What This Skill Does

This skill is a **thin trigger** — it runs the Clawbridge CLI and returns the Vault link.

**The skill does NOT do discovery.** All business logic lives in the runner.

## Behavior

When the user types `/clawbridge`:

1. **Exec**: Run `clawbridge run` locally
2. **Parse stdout**: Extract machine-readable lines:
   - `VAULT_URL=...`
   - `CANDIDATES_COUNT=...`
   - `DISCOVERY_SOURCE=...` (optional)
3. **Reply in chat**:
   - "Done — found X candidates."
   - "Review here: <vault url>"

## Usage

```
/clawbridge
```

Or with a profile:

```
/clawbridge --profile myprofile
```

## Example Output

```
Done — found 3 candidates.

Review here: https://clawbridge.cloud/app/workspaces/xxx/runs/xxx
```

## Prerequisites

**Don't have Clawbridge yet?** Get started at:

👉 **https://clawbridge.cloud**

1. Create an account
2. Create a workspace
3. Follow the setup instructions

Or if you already have an account:

```bash
# 1. Install runner
curl -fsSL https://clawbridge.cloud/install | bash

# 2. Link workspace (get code from your workspace page)
clawbridge link CB-XXXXXX
```

## Architecture

```
User: /clawbridge
        │
        ▼
┌───────────────────────────────┐
│  Skill: exec clawbridge run   │
└───────────────────────────────┘
        │
        ▼
┌───────────────────────────────┐
│  Runner: Discovery workflow   │
│  - Build prompts (private)    │
│  - Call OpenClaw as worker    │
│  - Upload to Vault            │
│  - Print VAULT_URL=...        │
└───────────────────────────────┘
        │
        ▼
┌───────────────────────────────┐
│  Skill: Parse + reply         │
└───────────────────────────────┘
```

## Mental Model

- **Runner = product** (owns discovery strategy, prompts, ranking)
- **Web = vault + approval** (review candidates, approve outreach)
- **Skill = chat shortcut** (optional convenience)

You don't need this skill to use Clawbridge. Run `clawbridge run` directly from terminal.

## [Additional Markdown]

### README.md

# Clawbridge Skill

> **Optional:** Adds `/clawbridge` chat command to OpenClaw. It calls the runner.

## Do You Need This?

**Most users don't need this skill.** Use the CLI directly:

```bash
clawbridge run
```

Only install this skill if you want to trigger Clawbridge from OpenClaw chat.

## Install

**First, set up Clawbridge runner:**

1. Go to **https://clawbridge.cloud**
2. Create an account and workspace
3. Follow the install instructions

**Then install this skill:**

```bash
openclaw skills install claw-clawbridge
```

## Usage

In OpenClaw chat:

```
/clawbridge
```

## What It Does

1. Runs `clawbridge run`
2. Parses output (`VAULT_URL=`, `CANDIDATES_COUNT=`)
3. Replies with candidate count and Vault link

## Architecture

- **Skill = thin trigger** (this repo)
- **Runner = product engine** (private, owns all logic)

The skill does NOT contain discovery prompts, venues, or business logic.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leethebuilder",
  "slug": "clawbridge-skill-latest",
  "displayName": "Clawbridge - Find your connections",
  "latest": {
    "version": "3.0.0",
    "publishedAt": 1770095437392,
    "commit": "https://github.com/openclaw/skills/commit/d2d7d5c91c415eb4d88e1ae9458dee70e233df93"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "claw-clawbridge",
  "display_name": "Clawbridge",
  "slug": "claw-clawbridge",
  "version": "1.0.0",
  "description": "Chat command to trigger Clawbridge runner. Optional convenience for OpenClaw users.",
  "main": "SKILL.md",
  "keywords": [
    "claw-skill",
    "openclaw",
    "clawhub",
    "clawbridge"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/moltlife/clawbridge-skill.git"
  },
  "homepage": "https://clawbridge.cloud",
  "author": "moltlife",
  "license": "MIT"
}
```

