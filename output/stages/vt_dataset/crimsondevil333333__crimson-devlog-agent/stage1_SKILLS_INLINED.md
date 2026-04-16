---
name: devlog-skill
description: A standardized journaling skill for OpenClaw agents to track progress, tasks, and project status using dev-log-cli.
---

# DevLog Skill 🦞

A standardized journaling skill for OpenClaw agents to track progress, tasks, and project status using `dev-log-cli`.

## Description
This skill enables agents to maintain a professional developer log. It's designed to capture context, project milestones, and task statuses in a structured SQLite database.

## Requirements
- `dev-log-cli` (installed via `pipx`)

## Links
- **GitHub**: [https://github.com/CrimsonDevil333333/dev-log-cli](https://github.com/CrimsonDevil333333/dev-log-cli)
- **PyPI**: [https://pypi.org/project/dev-log-cli/](https://pypi.org/project/dev-log-cli/)
- **ClawHub**: [https://clawhub.com/skills/devlog-skill](https://clawhub.com/skills/devlog-skill) (Pending Publication)

## Usage

### 📝 Adding Entries
Agents should use this to log significant progress or blockers.
```bash
devlog add "Finished implementing the auth module" --project "Project Alpha" --status "completed" --tags "auth,feature"
```

### 📋 Listing Logs
View recent activity for context.
```bash
devlog list --project "Project Alpha" --limit 5
```

### 📊 Viewing Stats
Check project health and activity.
```bash
devlog stats --project "Project Alpha"
```

### 🔍 Searching
Find historical context on specific topics.
```bash
devlog search "infinite loop"
```

### 🛠️ Editing/Viewing
Detailed inspection or correction of entries.
```bash
devlog view <id>
devlog edit <id>
```

## Internal Setup
The skill includes a `setup.sh` to ensure the CLI is available.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "crimsondevil333333",
  "slug": "crimson-devlog-agent",
  "displayName": "Crimson DevLog",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770280330217,
    "commit": "https://github.com/clawdbot/skills/commit/09e5b824e60cbf8b2bd0936ab9ae31288f7f6761"
  },
  "history": []
}
```

### setup.sh

```shell
#!/bin/bash
# setup.sh - Ensure dev-log-cli is installed for the DevLog Skill

if ! command -v devlog &> /dev/null
then
    echo "devlog not found. Checking for pipx..."
    if ! command -v pipx &> /dev/null
    then
        echo "pipx not found. Attempting to install pipx..."
        python3 -m pip install --user pipx
        python3 -m pipx ensurepath --force
        export PATH="$PATH:$HOME/.local/bin"
        
        if ! command -v pipx &> /dev/null
        then
            echo "Error: Failed to install pipx automatically."
            echo "Please install it manually: https://github.com/pypa/pipx#install-pipx"
            exit 1
        fi
    fi
    
    echo "Installing dev-log-cli via pipx..."
    pipx install dev-log-cli
    
    if command -v devlog &> /dev/null
    then
        echo "✓ dev-log-cli successfully installed and verified!"
    else
        echo "Error: devlog command still not found after installation. Please check your PATH."
        exit 1
    fi
else
    echo "✓ devlog is already installed."
fi
```

