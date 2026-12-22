---
name: ccsinfo
description: Query and analyze Claude Code session data from a remote server. Use when asked to inspect Claude Code sessions, view conversation history, check tool calls, track tasks, search prompts, or view usage statistics. Requires CCSINFO_SERVER_URL to be set and a ccsinfo server running.
metadata: {"clawdbot":{"requires":{"env":["CCSINFO_SERVER_URL"],"bins":["ccsinfo"]},"install":[{"id":"script","kind":"script","command":"bash scripts/install.sh","bins":["ccsinfo"],"label":"Install ccsinfo CLI"}]}}
---

# ccsinfo - Claude Code Session Info

Access and analyze Claude Code session data from a remote ccsinfo server running on the user's machine.

**Server Repository**: https://github.com/myk-org/ccsinfo

## Requirements

### 1. Server Setup (on the machine with Claude Code data)

The ccsinfo server must be running on the machine that has Claude Code session data.

Install and run the server:
```bash
# Install ccsinfo
uv tool install git+https://github.com/myk-org/ccsinfo.git

# Start the server (accessible on LAN)
ccsinfo serve --host 0.0.0.0 --port 9999
```

The server reads Claude Code session data from `~/.claude/projects/` and exposes it via REST API.

For full server documentation, see: https://github.com/myk-org/ccsinfo

### 2. Client Setup (where this skill runs)

The `ccsinfo` CLI tool must be installed. Check if installed:

```bash
which ccsinfo
```

If not installed, run the installation script:

```bash
bash scripts/install.sh
```

### 3. Configuration

Set the `CCSINFO_SERVER_URL` environment variable to point to your server:

```bash
export CCSINFO_SERVER_URL=http://192.168.1.100:9999
```

Add this to your shell profile (`.bashrc`, `.zshrc`, etc.) to persist across sessions.

## Quick Start

All commands automatically connect to the remote server via `$CCSINFO_SERVER_URL`.

### List recent sessions
```bash
ccsinfo sessions list
```

### Show session details (supports partial ID matching)
```bash
ccsinfo sessions show <session-id>
```

### View conversation messages
```bash
ccsinfo sessions messages <session-id>
```

### Search sessions by content
```bash
ccsinfo search sessions "search term"
```

### View global statistics
```bash
ccsinfo stats global
```

## Common Workflows

### Inspect a specific session

1. List sessions to find the ID:
   ```bash
   ccsinfo sessions list
   ```

2. Show session details:
   ```bash
   ccsinfo sessions show <id>
   ```

3. View messages:
   ```bash
   ccsinfo sessions messages <id>
   ```

4. Check tool calls:
   ```bash
   ccsinfo sessions tools <id>
   ```

### Find sessions by content

```bash
# Search across all sessions
ccsinfo search sessions "refactor"

# Search message content
ccsinfo search messages "fix bug"

# Search prompt history
ccsinfo search history "implement feature"
```

### Track tasks

```bash
# Show all pending tasks
ccsinfo tasks pending

# List tasks for a session
ccsinfo tasks list -s <session-id>

# Show specific task details
ccsinfo tasks show <task-id> -s <session-id>
```

### View statistics and trends

```bash
# Overall usage stats
ccsinfo stats global

# Daily activity breakdown
ccsinfo stats daily

# Analyze trends over time
ccsinfo stats trends
```

### Work with projects

```bash
# List all projects
ccsinfo projects list

# Show project details
ccsinfo projects show <project-id>

# Project statistics
ccsinfo projects stats <project-id>
```

## Output Formats

Most commands support `--json` for machine-readable output:

```bash
ccsinfo sessions list --json
ccsinfo stats global --json
```

This is useful for parsing results programmatically or filtering with `jq`.

## Session ID Matching

Session IDs support partial matching - use the first few characters:

```bash
ccsinfo sessions show a1b2c3  # matches a1b2c3d4-e5f6-7890-abcd-ef1234567890
```

## Reference

For complete command reference, see [cli-commands.md](references/cli-commands.md).

## Troubleshooting

### Check server connectivity
```bash
# Verify server URL is set
echo $CCSINFO_SERVER_URL

# Test connection (list sessions)
ccsinfo sessions list
```

### Verify installation
```bash
# Check if ccsinfo is installed
which ccsinfo

# Check version
ccsinfo --version
```

### Reinstall if needed
```bash
bash scripts/install.sh
```

## [Additional Markdown]

### README.md

# ccsinfo Skill

A Moltbot skill for querying and analyzing Claude Code session data from a remote ccsinfo server.

## Installation

### On the Server (where Claude Code runs)

Run the ccsinfo server:
```bash
ccsinfo serve --host 0.0.0.0 --port 9999
```

### On the Client (where Moltbot runs)

1. **Set the server URL** in your environment or config:
   ```bash
   export CCSINFO_SERVER_URL=http://192.168.10.241:9999
   ```

2. **Install the skill** by placing it in your skills directory

3. **Install the CLI tool** (first time only):
   ```bash
   cd skills/ccsinfo
   bash scripts/install.sh
   ```

## Usage

Once configured, simply ask the agent questions like:

- "Show me my recent Claude Code sessions"
- "What's in session 933fcc44?"
- "Search my Claude sessions for 'refactor'"
- "Show me pending tasks"
- "What are my Claude Code usage stats?"

The agent will automatically use the ccsinfo CLI to query your remote server.

## Manual CLI Usage

You can also use the CLI directly:

```bash
# List sessions
ccsinfo sessions list

# Show session details
ccsinfo sessions show 933fcc44

# View messages
ccsinfo sessions messages 933fcc44

# Search
ccsinfo search sessions "keyword"

# Stats
ccsinfo stats global
```

## Files

- `SKILL.md` - Main skill instructions
- `scripts/install.sh` - Installs ccsinfo CLI via uv
- `scripts/ccs.sh` - Wrapper script (optional)
- `references/cli-commands.md` - Complete CLI reference

## Package

The skill is packaged as:
- `ccsinfo.skill.tar.gz` - Compressed archive for distribution

## Requirements

- `uv` package manager (for installation)
- `CCSINFO_SERVER_URL` environment variable
- Network access to the ccsinfo server

### references/cli-commands.md

# ccsinfo CLI Commands Reference

Quick reference for common ccsinfo CLI commands. All commands automatically use `$CCSINFO_SERVER_URL` when set.

## Sessions

### List sessions
```bash
ccsinfo sessions list [--active] [--project <id>] [--json]
```

### Show session details
```bash
ccsinfo sessions show <session-id>
```

### View messages
```bash
ccsinfo sessions messages <session-id> [--role user|assistant] [--limit <n>] [--json]
```

### View tool calls
```bash
ccsinfo sessions tools <session-id> [--json]
```

### Active sessions
```bash
ccsinfo sessions active [--json]
```

## Projects

### List projects
```bash
ccsinfo projects list [--json]
```

### Show project details
```bash
ccsinfo projects show <project-id> [--json]
```

### Project statistics
```bash
ccsinfo projects stats <project-id> [--json]
```

## Tasks

### List all tasks
```bash
ccsinfo tasks list [-s <session-id>] [--json]
```

### Show task details
```bash
ccsinfo tasks show <task-id> -s <session-id> [--json]
```

### Pending tasks
```bash
ccsinfo tasks pending [--json]
```

## Statistics

### Global statistics
```bash
ccsinfo stats global [--json]
```

### Daily activity
```bash
ccsinfo stats daily [--json]
```

### Usage trends
```bash
ccsinfo stats trends [--json]
```

## Search

### Search sessions
```bash
ccsinfo search sessions "<query>" [--json]
```

### Search messages
```bash
ccsinfo search messages "<query>" [--json]
```

### Search prompt history
```bash
ccsinfo search history "<query>" [--json]
```

## Common Options

- `--json` or `-j`: Output in JSON format
- `--server-url` or `-s`: Override server URL (defaults to `$CCSINFO_SERVER_URL`)
- `--help` or `-h`: Show help for command
- `--version` or `-v`: Show version

## Session ID Matching

Session IDs support partial matching - you can use the first few characters:
```bash
ccsinfo sessions show a1b2c3  # matches a1b2c3d4-e5f6-7890-abcd-ef1234567890
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "myakove",
  "slug": "ccsinfo",
  "displayName": "Ccsinfo",
  "latest": {
    "version": "0.1.6",
    "publishedAt": 1771149374521,
    "commit": "https://github.com/openclaw/skills/commit/3cad1ee6cc69b91fa9b3a08bdab7ed587b0306cd"
  },
  "history": [
    {
      "version": "0.1.5",
      "publishedAt": 1770985831303,
      "commit": "https://github.com/openclaw/skills/commit/8788d1b6cbcd9d76d65559f814e651095c529051"
    },
    {
      "version": "0.1.4",
      "publishedAt": 1770940912854,
      "commit": "https://github.com/openclaw/skills/commit/690be57e7294cc6e4aef8a94448d22021e91b1ce"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1769632561250,
      "commit": "https://github.com/clawdbot/skills/commit/1132d17278203304dcbfef64719196e9610a17ae"
    }
  ]
}
```

### scripts/ccs.sh

```shell
#!/bin/bash
# Wrapper for ccsinfo CLI with server URL from environment

set -e

# Verify ccsinfo is installed
if ! command -v ccsinfo &> /dev/null; then
    echo "Error: ccsinfo is not installed. Run scripts/install.sh first."
    exit 1
fi

# Verify server URL is set
if [ -z "$CCSINFO_SERVER_URL" ]; then
    echo "Error: CCSINFO_SERVER_URL environment variable is not set."
    echo "Set it with: export CCSINFO_SERVER_URL=http://your-server:port"
    exit 1
fi

# Execute ccsinfo with all arguments passed through
exec ccsinfo "$@"
```

### scripts/install.sh

```shell
#!/bin/bash
set -e

echo "Installing ccsinfo CLI tool..."

# Check if uv is available
if ! command -v uv &> /dev/null; then
    echo "Error: uv is not installed. Please install uv first."
    exit 1
fi

# Install ccsinfo from PyPI
echo "Installing ccsinfo from PyPI..."
uv tool install ccsinfo --upgrade

echo "ccsinfo installed successfully!"
echo "Server URL: $CCSINFO_SERVER_URL"

# Verify installation
if command -v ccsinfo &> /dev/null; then
    echo "Installation verified!"
    ccsinfo --version
else
    echo "Warning: ccsinfo command not found in PATH"
    exit 1
fi
```

