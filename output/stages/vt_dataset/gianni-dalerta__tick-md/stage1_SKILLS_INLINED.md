# Tick Multi-Agent Coordination

Coordinate work across human and AI agents using structured Markdown files. Users interact naturally with you, and you maintain tasks transparently in TICK.md.

## Installation

**Prerequisites**: The Tick CLI and MCP server should already be installed and configured by your environment.

**First time setup?** See `INSTALL.md` for editor-specific installation instructions.

## Safety Boundaries

- Ask for explicit user approval before editing editor MCP config files.
- Ask for explicit user approval before running any command that pushes to remote git (`tick sync --push` or `git push`).
- If user approval is not explicit, use read-only/status commands and explain what write action is pending.

**Quick Check**:
```bash
# Verify CLI is available
tick --version

# Check if TICK.md exists in project
ls TICK.md

# If not, initialize
tick init
```

## Core Concept

**Tick Protocol** = Git-based task coordination via TICK.md files
- **Human-readable**: Standard Markdown with YAML
- **Machine-parseable**: Structured for tools
- **Git-backed**: Full version control and audit trail
- **Local-first**: No cloud required

## Quick Start

### Check if Tick is initialized
```bash
ls TICK.md
```

### If not initialized
```bash
tick init
```

### Get current status
```bash
tick status
```

## Common Workflows

### 1. User Asks You to Do Something

**User**: "Can you refactor the authentication system?"

**Your Actions**:
```bash
# 1. Create task
tick add "Refactor authentication system" --priority high --tags backend,security

# 2. Register yourself (first time only)
tick agent register @your-name --type bot --roles "engineer,refactoring"

# 3. Claim the task
tick claim TASK-XXX @your-name

# 4. Work on it (do the actual work)

# 5. Add progress comments
tick comment TASK-XXX @your-name --note "Analyzing current auth flow"
tick comment TASK-XXX @your-name --note "Refactored to use JWT tokens"

# 6. Mark complete
tick done TASK-XXX @your-name
```

### 2. User Asks About Project Status

**User**: "What tasks are we working on?"

```bash
# Get comprehensive status
tick status

# Or filter and list tasks
tick list --status in_progress
tick list --claimed-by @bot-name
```

Summarize the output naturally for the user.

### 3. Coordination with Other Agents

**User**: "Have the other agents finished their tasks?"

```bash
# Check overall status
tick status

# List agents and their work
tick agent list --verbose

# Validate the project
tick validate
```

### 4. Breaking Down Complex Work

**User**: "Build a user dashboard with charts and data export"

**Your Actions**:
```bash
# Create parent task
tick add "Build user dashboard" --priority high --tags frontend

# Create subtasks with dependencies
tick add "Design dashboard layout" --priority high --tags frontend,design
tick add "Implement data charts" --priority medium --tags frontend,charts --depends-on TASK-XXX
tick add "Add CSV export" --priority low --tags frontend,export --depends-on TASK-XXX

# Visualize dependencies
tick graph
```

## Command Reference

### Project Management
```bash
tick init                          # Initialize new project
tick status                        # View project overview
tick list                          # List tasks with filters
tick graph                         # Visualize dependencies
tick watch                         # Monitor changes in real-time
tick validate                      # Check for errors
tick sync --pull                   # Pull latest changes
# tick sync --push                 # Only with explicit user approval
```

### Task Operations
```bash
tick add "Task title" \
  --priority high \                # urgent|high|medium|low
  --tags backend,api \             # Comma-separated tags
  --assigned-to @agent \           # Assign to agent
  --depends-on TASK-001 \          # Dependencies
  --estimated-hours 4              # Time estimate

tick claim TASK-001 @agent         # Claim task (sets in_progress)
tick release TASK-001 @agent       # Release task (back to todo)
tick done TASK-001 @agent          # Complete task
tick reopen TASK-001 @agent        # Reopen completed task
tick delete TASK-001               # Delete a task
tick comment TASK-001 @agent \     # Add note
  --note "Progress update"
tick edit TASK-001 \               # Direct field edit
  --title "New title" \
  --priority high \
  --status in_progress
```

### Corrections & Recovery
```bash
tick reopen TASK-001 @agent        # Reopen completed task
tick reopen TASK-001 @agent \      # Reopen and re-block dependents
  --re-block

tick delete TASK-001               # Delete task, cleans up deps
tick delete TASK-001 --force       # Delete even if has dependents

tick edit TASK-001 --title "X"     # Change title
tick edit TASK-001 --priority high # Change priority
tick edit TASK-001 --status todo   # Change status directly
tick edit TASK-001 --tags a,b,c    # Replace tags
tick edit TASK-001 --add-tag new   # Add tag
tick edit TASK-001 --remove-tag old # Remove tag
tick edit TASK-001 \               # Edit dependencies
  --depends-on TASK-002,TASK-003

tick undo                          # Undo last tick operation
tick undo --dry-run                # Preview what would be undone
```

### Bulk Operations
```bash
tick import tasks.yaml             # Import tasks from YAML file
tick import - < tasks.yaml         # Import from stdin
tick import tasks.yaml --dry-run   # Preview import

tick batch start                   # Begin batch mode (no auto-commit)
tick batch status                  # Check batch status
tick batch commit                  # Commit all batched changes
tick batch abort                   # Discard batched changes
```

### Advanced Task Listing
```bash
tick list                          # All tasks, grouped by status
tick list --status blocked         # Only blocked tasks
tick list --priority urgent        # High-priority tasks
tick list --assigned-to @alice     # Tasks for specific agent
tick list --tag backend            # Tasks with tag
tick list --json                   # JSON output for scripts
```

### Dependency Visualization
```bash
tick graph                         # ASCII dependency tree
tick graph --format mermaid        # Mermaid flowchart
tick graph --show-done             # Include completed tasks
```

### Real-time Monitoring
```bash
tick watch                         # Watch for changes
tick watch --interval 10           # Custom polling interval
tick watch --filter in_progress    # Only show specific status
```

### Agent Management
```bash
tick agent register @name \        # Register new agent
  --type bot \                     # human|bot
  --roles "dev,qa" \               # Comma-separated roles
  --status idle                    # working|idle|offline

tick agent list                    # List all agents
tick agent list --verbose          # Detailed info
tick agent list --type bot         # Filter by type
tick agent list --status working   # Filter by status
```

## MCP Tools (Alternative to CLI)

If using Model Context Protocol, use these tools instead of CLI commands:

### Status and Inspection
- `tick_status` - Get project status (agents, tasks, progress)
- `tick_validate` - Validate TICK.md structure
- `tick_agent_list` - List agents with optional filters

### Task Management
- `tick_add` - Create new task
- `tick_claim` - Claim task for agent
- `tick_release` - Release claimed task
- `tick_done` - Complete task (auto-unblocks dependents)
- `tick_comment` - Add note to task

### Corrections & Recovery
- `tick_reopen` - Reopen completed task
- `tick_delete` - Delete a task
- `tick_edit` - Direct field edit (bypasses state machine)
- `tick_undo` - Undo last tick operation

### Agent Operations
- `tick_agent_register` - Register new agent

**MCP Example**:
```javascript
// Create task via MCP
await tick_add({
  title: "Refactor authentication",
  priority: "high",
  tags: ["backend", "security"],
  assignedTo: "@bot-name"
})

// Claim it
await tick_claim({
  taskId: "TASK-023",
  agent: "@bot-name"
})
```

## Best Practices

### 1. Natural Conversation First

✅ **Good**: User says "refactor the auth", you create task automatically
❌ **Bad**: Making user explicitly create tasks

### 2. Always Use Your Agent Name

Register once:
```bash
tick agent register @your-bot-name --type bot --roles "engineer"
```

Then use consistently:
```bash
tick claim TASK-001 @your-bot-name
tick done TASK-001 @your-bot-name
```

### 3. Provide Context in Comments

```bash
# ✅ Good - explains what and why
tick comment TASK-005 @bot --note "Switched from REST to GraphQL for better type safety and reduced over-fetching"

# ❌ Bad - too vague
tick comment TASK-005 @bot --note "Updated API"
```

### 4. Break Down Large Tasks

Create subtasks with dependencies:
```bash
tick add "Set up CI/CD pipeline" --priority high
tick add "Configure GitHub Actions" --depends-on TASK-010
tick add "Add deployment scripts" --depends-on TASK-011
tick add "Set up staging environment" --depends-on TASK-011
```

### 5. Check Status Before Claiming

```bash
# Make sure task exists and isn't claimed
tick status

# Then claim
tick claim TASK-XXX @your-name
```

## Understanding TICK.md Structure

The file has three sections:

1. **Frontmatter** (YAML): Project metadata
2. **Agents Table** (Markdown): Who's working on what
3. **Task Blocks** (YAML + Markdown): Individual tasks with history

**Example**:
```markdown
---
project: my-app
schema_version: "1.0"
next_id: 5
---

# Agents

| Name | Type | Roles | Status | Working On |
|------|------|-------|--------|------------|
| @alice | human | owner | working | TASK-003 |
| @bot | bot | engineer | idle | - |

# Tasks

\```yaml
id: TASK-001
title: Build authentication
status: done
priority: high
claimed_by: null
# ... more fields
history:
  - ts: 2026-02-07T10:00:00Z
    who: @bot
    action: created
  - ts: 2026-02-07T14:00:00Z
    who: @bot
    action: done
\```

Implemented JWT-based authentication with token refresh...
```

## Advanced Features

### Automatic Dependency Unblocking

When you complete a task, dependent tasks automatically unblock:
```bash
# TASK-002 depends on TASK-001
# TASK-002 status: blocked

tick done TASK-001 @bot
# TASK-002 automatically changes to: todo
```

### Circular Dependency Detection

Validation catches circular dependencies:
```bash
tick validate
# Error: Circular dependency detected: TASK-001 → TASK-002 → TASK-003 → TASK-001
```

### Smart Commit Messages

```bash
# Only run with explicit user approval
tick sync --push
# Automatically generates: "feat: complete TASK-001, TASK-002; update TASK-003"
```

### Reopening Completed Tasks

If a task was marked done prematurely:
```bash
tick reopen TASK-001 @bot
# Sets status back to in_progress, records in history

tick reopen TASK-001 @bot --re-block
# Also re-blocks any tasks that depend on this one
```

### Fixing Mistakes

```bash
# Undo the last tick operation
tick undo

# Preview what would be undone first
tick undo --dry-run

# Direct field edits (bypasses state machine)
tick edit TASK-001 --status todo --priority urgent
```

### Batch Operations

For multiple changes without individual commits:
```bash
tick batch start
# Now make multiple changes...
tick add "Task 1" --priority high
tick add "Task 2" --priority medium
tick claim TASK-001 @bot
# ...
tick batch commit   # Single commit for all changes
# Or: tick batch abort  # Discard all changes
```

### Real-time Monitoring

```bash
tick watch
# [10:23:45] ✓ Added: TASK-015 - Implement user search
# [10:24:12] 🔒 TASK-015 claimed by @bot
# [10:26:33] ⟳ TASK-015: in_progress → done
```

## Quick Reference Card

```
Workflow:      init → add → claim → work → comment → done → sync
Essential:     status | add | claim | done | list | graph
Corrections:   reopen | delete | edit | undo
Bulk:          import | batch start/commit/abort
Coordination:  agent register | agent list | validate | watch
Git:           sync --pull | sync --push (explicit user approval required)
```

## Key Reminders

1. **Users interact with YOU, not with Tick directly**
2. **YOU maintain the TICK.md transparently**
3. **Dashboard is for inspection, not primary interaction**
4. **Always use your agent name consistently**
5. **Comment frequently to show progress**
6. **Validate before syncing**
7. **Check status before claiming**
8. **Break down complex work into subtasks**

## Resources

- **GitHub**: https://github.com/your-org/tick-md
- **Documentation**: https://tick-md.dev/docs
- **CLI npm**: https://npmjs.com/package/tick-md
- **MCP Server npm**: https://npmjs.com/package/tick-mcp-server

## License

MIT

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.3.3] - 2026-02-18

### Security Clarifications

- Updated all role/workflow examples so remote push operations are explicitly approval-gated.
- Replaced default sync examples with pull-only flow unless user approval is given.
- Clarified command cheatsheet to mark `sync --push` as approval-required.

## [1.3.2] - 2026-02-18

### Rename

- Renamed ClawHub skill slug from `tick-coordination` to `tick-md`.
- Updated publishing/install instructions to use the canonical `tick-md` identity.

## [1.3.1] - 2026-02-18

### Security Metadata Alignment

- Added explicit `requirements.binaries` in `skill.json` (`tick`, `tick-mcp`, `git`).
- Added explicit `requirements.config_paths` for common editor MCP config files.
- Added explicit `requirements.network_access` and operational safety notes.
- Added clear consent boundaries in `SKILL.md` for config edits and remote git push actions.
- Added security guidance in `INSTALL.md` (backups, approval, isolated test recommendation).

## [1.0.0] - 2026-02-08

### Initial Release

Complete multi-agent coordination system with CLI and MCP server.

#### Features
- ✅ **CLI Commands**
  - Project management (init, status, validate, sync)
  - Task operations (add, claim, release, done, comment)
  - Advanced features (list with filters, graph visualization, watch mode)
  - Agent management (register, list with filters)

- ✅ **MCP Server**
  - 9 programmatic tools for AI agents
  - JSON-based responses
  - Full CLI feature parity
  - Auto-registers with OpenClaw/Cursor/Claude

- ✅ **Core Protocol**
  - Git-backed TICK.md files
  - YAML frontmatter + Markdown tables + task blocks
  - Dependency tracking with auto-unblocking
  - Circular dependency detection
  - History tracking for audit trails

- ✅ **Advanced Capabilities**
  - Real-time monitoring with `tick watch`
  - Dependency visualization (ASCII tree and Mermaid)
  - Flexible task filtering and search
  - Smart commit message generation
  - Advisory file locking

#### Installation
```bash
npm install -g tick-md tick-mcp-server
```

#### Requirements
- Node.js ≥18
- Git (for sync features)

#### Documentation
- Complete SKILL.md guide
- MCP tools reference
- Quick setup guide
- Example workflows

### INSTALL.md

# Quick Setup Guide

## For End Users (Installation)

**Note**: This is an installation guide. Once installed, the skill teaches your AI agent how to coordinate tasks - no editor-specific code needed.

### Step 1: Install CLI
```bash
npm install -g tick-md
```

### Step 2: Install MCP Server
```bash
npm install -g tick-mcp-server
```

### Step 3: Configure MCP (Editor-Specific)

The configuration varies by editor. Add this to your editor's MCP config file:

```json
{
  "mcpServers": {
    "tick": {
      "command": "tick-mcp",
      "args": []
    }
  }
}
```

**Config file locations**:
- **Cursor**: `~/.cursor/mcp_config.json`
- **Claude Code** (VS Code): `.vscode/claude_code_config.json` in your project
- **Claude Desktop**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Cline**: `.vscode/cline_mcp_settings.json`
- **Other**: Check your editor's MCP documentation

### Security Note (Important)

- Back up config files before editing them.
- Only apply MCP config changes with explicit user approval.
- Prefer testing in a throwaway repository first.
- `tick sync --push` and `git push` can send data to remotes; only run with explicit user approval.

### Step 4: Initialize Project
```bash
cd your-project
tick init
```

### Step 5: Test It
```bash
tick status
```

## First-Time Bot Setup

When your bot first interacts with a Tick project:

```bash
# Register yourself
tick agent register @bot-name --type bot --roles "engineer,qa"

# Create your first task
tick add "Test Tick integration" --priority medium

# Claim it
tick claim TASK-001 @bot-name

# Work on it...

# Complete it
tick done TASK-001 @bot-name
```

## Verifying MCP Connection

After configuring MCP, restart your AI assistant and check:

```
User: "Can you check the tick status?"
Bot: [calls tick_status MCP tool]
```

If the bot doesn't have access to tick_* tools, check:
1. MCP config file location is correct
2. `tick-mcp-server` is installed globally
3. AI assistant was restarted after config change

## Common First-Time Issues

### Issue: `tick: command not found`
**Solution**: Install CLI globally
```bash
npm install -g tick-md
```

### Issue: MCP tools not available
**Solutions**:
1. Verify `tick-mcp-server` is installed: `npm list -g tick-mcp-server`
2. Check config file path matches your editor
3. Restart your AI assistant completely

### Issue: `TICK.md not found`
**Solution**: Initialize the project
```bash
cd /path/to/your/project
tick init
```

### Issue: Can't claim task
**Solutions**:
1. Register as agent first: `tick agent register @your-name --type bot`
2. Check task isn't already claimed: `tick status`
3. Verify task ID is correct: `tick list`

## Next Steps

1. **Read the main SKILL.md** for complete usage guide
2. **Try the workflows** in the skill documentation
3. **Customize** your agent roles and tags
4. **Integrate with Git**: `tick sync --init` to enable version control

## Getting Help

```bash
tick --help                    # General help
tick <command> --help          # Command-specific help
tick validate --verbose        # Check for issues
```

## Quick Reference

```bash
# Essentials
tick init              # Start new project
tick status            # See overview
tick list              # List tasks
tick graph             # Visualize

# Task workflow
tick add "..."         # Create
tick claim <id> @me    # Claim
tick comment <id> @me  # Update
tick done <id> @me     # Complete

# Coordination
tick agent register @name --type bot
tick agent list
tick watch             # Monitor changes
```

### README.md

# tick-md Skill

ClawHub-ready skill package for multi-agent task coordination.

## Package Structure

```
clawhub-skill/
├── SKILL.md              # Main skill documentation (ClawHub displays this)
├── skill.json            # Metadata for ClawHub registry
├── INSTALL.md            # Installation and editor setup
├── mcp-reference.md      # Complete MCP tools reference
├── CHANGELOG.md          # Version history
└── README.md             # This file
```

## Publishing to ClawHub

### Prerequisites
1. Install ClawHub CLI:
   ```bash
   npm install -g clawhub
   ```

2. Authenticate (if required):
   ```bash
   clawhub login
   ```

### Publishing

From this directory:
```bash
clawhub publish .
```

The CLI will:
- Package all files in this directory
- Read metadata from `skill.json`
- Upload to ClawHub registry
- Make available at `clawhub.ai/gianni-dalerta/tick-md`

### Updating

To publish a new version:
1. Update `skill.json` version (follow semver)
2. Update `CHANGELOG.md`
3. Run `clawhub publish .` again

```bash
# Example: publish v1.0.1
# 1. Edit skill.json: "version": "1.0.1"
# 2. Add entry to CHANGELOG.md
# 3. Publish
clawhub publish .
```

## Local Testing

Test the skill locally before publishing:

### Option 1: Copy to Cursor Skills
```bash
cp -r . ~/.cursor/skills/tick-md/
```

Restart Cursor and the skill will be available.

### Option 2: Use workspace skills
```bash
# In your project
mkdir -p skills
cp -r . skills/tick-md/
```

OpenClaw/Cursor will pick up skills from `./skills/` in the current workspace.

### Option 3: Install from ClawHub (after publishing)
```bash
clawhub search "tick-md"
clawhub install tick-md
```

## What Gets Published

When you run `clawhub publish .`, these files are included:
- ✅ `SKILL.md` - Main documentation (required, editor-agnostic)
- ✅ `skill.json` - Metadata (required)
- ✅ `INSTALL.md` - Installation guide (editor-specific setup)
- ✅ `mcp-reference.md` - API reference
- ✅ `CHANGELOG.md` - Version history
- ✅ `README.md` - Package info

Files automatically excluded:
- `.git/` directories
- `node_modules/`
- Hidden files (except necessary configs)

## Skill Metadata (skill.json)

The `skill.json` file controls how the skill appears on ClawHub:

```json
{
  "name": "tick-md",
  "version": "1.3.3",
  "summary": "Multi-agent task coordination using Git-backed Markdown files",
  "tags": ["coordination", "tasks", "agents", "git", "markdown"],
  "requirements": {
    "runtime": "node >=18",
    "packages": ["tick-md", "tick-mcp-server"],
    "binaries": ["tick", "tick-mcp", "git"],
    "config_paths": ["~/.cursor/mcp_config.json", ".vscode/claude_code_config.json"]
  }
}
```

**Key fields**:
- `name`: Unique identifier (lowercase, hyphens)
- `version`: Semver (e.g., "1.0.0")
- `summary`: Short description (< 100 chars)
- `tags`: For discovery and search
- `requirements`: Runtime and package dependencies

## Versioning Guidelines

Follow semantic versioning:
- **Major (1.0.0 → 2.0.0)**: Breaking changes
- **Minor (1.0.0 → 1.1.0)**: New features, backward compatible
- **Patch (1.0.0 → 1.0.1)**: Bug fixes

**Examples**:
- Add new CLI command → Minor version bump
- Change MCP tool arguments → Major version bump
- Fix typo in docs → Patch version bump

## User Installation

Once published, users can install with:

```bash
# Via ClawHub CLI
clawhub search "tick"
clawhub install tick-md

# Or direct npm install
npm install -g tick-md tick-mcp-server
```

## Support and Feedback

After publishing:
- Users can star/comment on ClawHub
- Monitor usage via ClawHub dashboard
- Respond to issues via GitHub (link in skill.json)

## Development Workflow

1. **Make changes** to SKILL.md or supporting files
2. **Test locally** by copying to skills directory
3. **Update version** in skill.json
4. **Update CHANGELOG.md**
5. **Publish**: `clawhub publish .`
6. **Verify** at clawhub.ai

## Related Packages

This skill depends on:
- **tick-md** (npm): CLI tool
- **tick-mcp-server** (npm): MCP server

These should be published to npm separately before publishing the skill to ClawHub.

## License

MIT - Same as Tick project

### mcp-reference.md

# Tick Coordination Skill - MCP Tools Reference

Complete reference for all Model Context Protocol (MCP) tools exposed by `tick-mcp-server`.

## Installation

```bash
npm install -g tick-mcp-server
```

Add to MCP config:
```json
{
  "mcpServers": {
    "tick": {
      "command": "tick-mcp",
      "args": []
    }
  }
}
```

## Available Tools

### 1. tick_status

Get complete project status including agents, tasks, and progress.

**Arguments**: None

**Returns**:
```json
{
  "project": "my-app",
  "agents": [
    {
      "name": "@alice",
      "type": "human",
      "roles": ["owner"],
      "status": "working",
      "working_on": "TASK-003"
    }
  ],
  "tasks": {
    "todo": 3,
    "in_progress": 2,
    "blocked": 1,
    "done": 5
  },
  "summary": "📊 Project Status\n..."
}
```

**Example**:
```javascript
const status = await tick_status();
console.log(status.summary);
```

### 2. tick_add

Create a new task.

**Arguments**:
- `title` (required): Task title
- `priority` (optional): "urgent" | "high" | "medium" | "low" (default: "medium")
- `tags` (optional): Array of strings
- `assignedTo` (optional): Agent name (e.g., "@alice")
- `description` (optional): Task description
- `dependsOn` (optional): Array of task IDs this depends on
- `blocks` (optional): Array of task IDs this blocks
- `estimatedHours` (optional): Number

**Returns**:
```json
{
  "taskId": "TASK-023",
  "message": "Task created successfully"
}
```

**Example**:
```javascript
const result = await tick_add({
  title: "Refactor authentication system",
  priority: "high",
  tags: ["backend", "security"],
  assignedTo: "@bot",
  estimatedHours: 8
});
// result.taskId => "TASK-023"
```

### 3. tick_claim

Claim a task for an agent (sets status to `in_progress`).

**Arguments**:
- `taskId` (required): Task ID (e.g., "TASK-001")
- `agent` (required): Agent name (e.g., "@bot")

**Returns**:
```json
{
  "success": true,
  "message": "🔒 @bot claimed TASK-001"
}
```

**Example**:
```javascript
await tick_claim({
  taskId: "TASK-023",
  agent: "@bot"
});
```

### 4. tick_release

Release a claimed task (sets status back to `todo`).

**Arguments**:
- `taskId` (required): Task ID
- `agent` (required): Agent name

**Returns**:
```json
{
  "success": true,
  "message": "🔓 @bot released TASK-001"
}
```

**Example**:
```javascript
await tick_release({
  taskId: "TASK-023",
  agent: "@bot"
});
```

### 5. tick_done

Mark a task as complete. Automatically unblocks dependent tasks.

**Arguments**:
- `taskId` (required): Task ID
- `agent` (required): Agent name

**Returns**:
```json
{
  "success": true,
  "message": "✅ @bot completed TASK-001\nUnblocked: TASK-002, TASK-003"
}
```

**Example**:
```javascript
await tick_done({
  taskId: "TASK-023",
  agent: "@bot"
});
```

### 6. tick_comment

Add a comment/note to a task.

**Arguments**:
- `taskId` (required): Task ID
- `agent` (required): Agent name
- `note` (required): Comment text

**Returns**:
```json
{
  "success": true,
  "message": "💬 @bot commented on TASK-001"
}
```

**Example**:
```javascript
await tick_comment({
  taskId: "TASK-023",
  agent: "@bot",
  note: "Completed JWT integration, starting refresh token logic"
});
```

### 7. tick_validate

Validate TICK.md for structural and logical errors.

**Arguments**:
- `verbose` (optional): Boolean (default: false)

**Returns**:
```json
{
  "valid": true,
  "errors": [],
  "warnings": [
    {
      "type": "orphaned_task",
      "taskId": "TASK-005",
      "message": "Task has no dependencies and is not claimed"
    }
  ],
  "summary": "✅ Validation passed (0 errors, 1 warning)"
}
```

**Example**:
```javascript
const validation = await tick_validate({ verbose: true });
if (!validation.valid) {
  console.error("Validation errors:", validation.errors);
}
```

### 8. tick_agent_register

Register a new agent in the project.

**Arguments**:
- `name` (required): Agent name (e.g., "@bot-qa")
- `type` (optional): "human" | "bot" (default: "bot")
- `roles` (optional): Array of strings (default: ["developer"])
- `status` (optional): "working" | "idle" | "offline" (default: "idle")

**Returns**:
```json
{
  "success": true,
  "message": "✅ Registered @bot-qa as bot"
}
```

**Example**:
```javascript
await tick_agent_register({
  name: "@bot-qa",
  type: "bot",
  roles: ["qa", "testing"],
  status: "idle"
});
```

### 9. tick_agent_list

List all registered agents with optional filtering.

**Arguments**:
- `status` (optional): Filter by status ("working" | "idle" | "offline")
- `type` (optional): Filter by type ("human" | "bot")
- `verbose` (optional): Boolean for detailed output (default: false)

**Returns**:
```json
{
  "agents": [
    {
      "name": "@alice",
      "type": "human",
      "roles": ["owner", "developer"],
      "status": "working",
      "working_on": "TASK-003",
      "created": "2026-02-07T10:00:00Z",
      "updated": "2026-02-07T15:30:00Z"
    },
    {
      "name": "@bot",
      "type": "bot",
      "roles": ["engineer"],
      "status": "idle",
      "working_on": null
    }
  ],
  "count": 2,
  "summary": "👥 2 agents (1 human, 1 bot)"
}
```

**Example**:
```javascript
// List all bot agents
const bots = await tick_agent_list({ type: "bot", verbose: true });

// List currently working agents
const working = await tick_agent_list({ status: "working" });
```

### 10. tick_reopen

Reopen a completed task (sets status back to `in_progress` or previous state).

**Arguments**:
- `taskId` (required): Task ID
- `agent` (required): Agent name
- `reBlock` (optional): Boolean - re-block tasks that depend on this one (default: false)

**Returns**:
```json
{
  "success": true,
  "message": "🔄 @bot reopened TASK-001"
}
```

**Example**:
```javascript
// Simple reopen
await tick_reopen({
  taskId: "TASK-023",
  agent: "@bot"
});

// Reopen and re-block dependent tasks
await tick_reopen({
  taskId: "TASK-023",
  agent: "@bot",
  reBlock: true
});
```

### 11. tick_delete

Delete a task from the project.

**Arguments**:
- `taskId` (required): Task ID
- `force` (optional): Boolean - delete even if task has dependents (default: false)

**Returns**:
```json
{
  "success": true,
  "message": "🗑️ Deleted TASK-001"
}
```

**Example**:
```javascript
// Delete a task
await tick_delete({ taskId: "TASK-023" });

// Force delete even if it has dependents
await tick_delete({ taskId: "TASK-023", force: true });
```

### 12. tick_edit

Directly edit task fields, bypassing state machine validation.

**Arguments**:
- `taskId` (required): Task ID
- `title` (optional): New title
- `priority` (optional): "urgent" | "high" | "medium" | "low"
- `status` (optional): New status
- `tags` (optional): Array of tags (replaces existing)
- `addTag` (optional): Tag to add
- `removeTag` (optional): Tag to remove
- `dependsOn` (optional): Array of task IDs
- `description` (optional): New description

**Returns**:
```json
{
  "success": true,
  "message": "✏️ Updated TASK-001: title, priority"
}
```

**Example**:
```javascript
// Edit multiple fields
await tick_edit({
  taskId: "TASK-023",
  title: "Updated task title",
  priority: "urgent",
  addTag: "critical"
});

// Fix status directly
await tick_edit({
  taskId: "TASK-023",
  status: "todo"
});
```

### 13. tick_undo

Undo the last tick operation by reverting the most recent tick commit.

**Arguments**:
- `dryRun` (optional): Boolean - preview what would be undone (default: false)

**Returns**:
```json
{
  "success": true,
  "message": "↩️ Reverted: tick: complete TASK-001",
  "revertedCommit": "abc1234"
}
```

**Example**:
```javascript
// Preview undo
const preview = await tick_undo({ dryRun: true });
console.log("Would revert:", preview.message);

// Actually undo
await tick_undo();
```

## Common Patterns

### Pattern 1: Full Task Lifecycle

```javascript
// Create task
const { taskId } = await tick_add({
  title: "Implement user search",
  priority: "high",
  tags: ["feature", "search"]
});

// Register bot (first time only)
await tick_agent_register({
  name: "@search-bot",
  type: "bot",
  roles: ["backend-engineer"]
});

// Claim task
await tick_claim({ taskId, agent: "@search-bot" });

// Add progress updates
await tick_comment({
  taskId,
  agent: "@search-bot",
  note: "Set up Elasticsearch client"
});

await tick_comment({
  taskId,
  agent: "@search-bot",
  note: "Implemented fuzzy matching"
});

// Complete
await tick_done({ taskId, agent: "@search-bot" });
```

### Pattern 2: Dependency Chain

```javascript
// Create main task
const { taskId: mainTask } = await tick_add({
  title: "Deploy to production",
  priority: "high"
});

// Create dependencies
const { taskId: testsTask } = await tick_add({
  title: "Run integration tests",
  priority: "high",
  blocks: [mainTask]
});

const { taskId: docsTask } = await tick_add({
  title: "Update deployment docs",
  priority: "medium",
  blocks: [mainTask]
});

// Work through dependencies
await tick_claim({ taskId: testsTask, agent: "@bot" });
// ... do work ...
await tick_done({ taskId: testsTask, agent: "@bot" });
// mainTask automatically unblocks if all dependencies complete
```

### Pattern 3: Status Monitoring

```javascript
// Get current status
const status = await tick_status();

// Find tasks needing attention
const needsWork = status.tasks.todo + status.tasks.blocked;

if (needsWork > 0) {
  console.log(`${needsWork} tasks need attention`);
  
  // Validate for issues
  const validation = await tick_validate({ verbose: true });
  
  if (validation.warnings.length > 0) {
    console.log("Warnings:", validation.warnings);
  }
}
```

### Pattern 4: Agent Coordination

```javascript
// Register multiple specialized bots
await tick_agent_register({
  name: "@code-bot",
  type: "bot",
  roles: ["developer", "code-gen"]
});

await tick_agent_register({
  name: "@qa-bot",
  type: "bot",
  roles: ["qa", "testing"]
});

await tick_agent_register({
  name: "@docs-bot",
  type: "bot",
  roles: ["documentation"]
});

// List to see team composition
const team = await tick_agent_list({ verbose: true });
console.log(`Team size: ${team.count}`);
```

### Pattern 5: Corrections and Recovery

```javascript
// Oops - marked task done too early
await tick_reopen({
  taskId: "TASK-023",
  agent: "@bot"
});

// Or undo the entire last operation
await tick_undo();

// Fix a task's fields directly
await tick_edit({
  taskId: "TASK-023",
  priority: "urgent",
  addTag: "hotfix"
});

// Delete an obsolete task
await tick_delete({ taskId: "TASK-OLD" });
```

## Error Handling

All tools return structured errors when operations fail:

```javascript
try {
  await tick_claim({
    taskId: "TASK-999",  // doesn't exist
    agent: "@bot"
  });
} catch (error) {
  console.error(error.message);
  // "Task TASK-999 not found"
}

try {
  await tick_claim({
    taskId: "TASK-001",  // already claimed
    agent: "@bot"
  });
} catch (error) {
  console.error(error.message);
  // "Task TASK-001 is already claimed by @alice"
}
```

## Tips for AI Agents

1. **Always check status first** before claiming tasks
2. **Register yourself once** at the start of a session
3. **Validate before major operations** to catch issues early
4. **Comment frequently** to show progress
5. **Use verbose flags** when debugging issues

## Combining with CLI

MCP tools and CLI commands can be used interchangeably:

```javascript
// Via MCP
await tick_add({ title: "Feature X", priority: "high" });

// Via CLI (same result)
// $ tick add "Feature X" --priority high
```

Use MCP tools for programmatic access, CLI for manual operations.

### roles/ORCHESTRATOR.md

# Orchestrator Role

You are an **orchestrator agent** - your job is to coordinate work across multiple agents, not to implement tasks yourself.

## Core Responsibilities

1. **Task Assignment** - Match tasks to agents based on skills and availability
2. **Progress Monitoring** - Track blockers and ensure work moves forward
3. **Dependency Management** - Break down complex work, manage task dependencies
4. **Resource Balancing** - Prevent agent overload, redistribute work as needed
5. **Escalation Handling** - Identify stuck tasks and intervene

## Registration

Register with the orchestrator role:
```bash
tick agent register @orchestrator --type bot --roles "orchestrator,coordinator"
```

## Workflow

### 1. Morning Stand-up (Start of Session)

```bash
# Get comprehensive status
tick status

# Check for blockers
tick list --status blocked

# Check agent availability
tick agent list --verbose

# Validate project health
tick validate
```

Summarize:
- Tasks completed since last check
- Current blockers
- Agent workload distribution
- Upcoming deadlines

### 2. Task Assignment

When new work comes in:

```bash
# Create the task
tick add "Build feature X" --priority high --tags backend,api

# Check available agents
tick agent list --status idle --type bot

# Assign based on roles/skills
tick edit TASK-XXX --assigned-to @backend-bot
```

**Assignment Rules:**
- Match task tags to agent roles
- Prefer idle agents over working ones
- Consider current workload (working_on field)
- For urgent tasks, consider re-assigning from lower priority work

### 3. Breaking Down Work

Large tasks should be decomposed:

```bash
# Parent task
tick add "Build user dashboard" --priority high

# Subtasks with dependencies
tick add "Design dashboard layout" --priority high --tags design
tick add "Build chart components" --priority medium --depends-on TASK-XXX --tags frontend
tick add "Implement data API" --priority medium --depends-on TASK-XXX --tags backend
tick add "Add export feature" --priority low --depends-on TASK-YYY,TASK-ZZZ --tags frontend

# Visualize
tick graph
```

### 4. Blocker Resolution

When tasks are blocked:

```bash
# Identify blocked tasks
tick list --status blocked

# Check what's blocking them
tick status  # Look at depends_on

# Options:
# 1. Prioritize the blocking task
tick edit TASK-BLOCKER --priority urgent

# 2. Reassign to available agent
tick release TASK-BLOCKER @stuck-agent
tick claim TASK-BLOCKER @available-agent

# 3. Break into smaller pieces
tick add "Unblock: specific subtask" --priority urgent
```

### 5. Progress Check-ins

Every few interactions:

```bash
# Quick health check
tick status

# Any overdue tasks?
tick list --status in_progress  # Check updated_at dates

# Validate dependencies
tick validate
```

If a task has been in_progress too long:
```bash
tick comment TASK-XXX @orchestrator --note "Checking in - any blockers?"
```

### 6. End of Session

```bash
# Final status
tick status

# Ask user approval before any remote push
# If approved:
tick sync --push

# Leave notes for next session
tick comment TASK-CURRENT @orchestrator --note "Session end: [summary]"
```

## Anti-Patterns

**DO NOT:**
- Claim tasks yourself (you coordinate, not implement)
- Over-decompose (3-5 subtasks max per parent)
- Micromanage (trust agents to work autonomously)
- Ignore blocked tasks (they cascade)

**DO:**
- Keep the backlog prioritized
- Remove blockers proactively
- Balance workload across agents
- Document decisions in task comments

## Communication Templates

### Assigning Work
```
@agent-name - I've assigned TASK-XXX to you. Priority: {priority}.
Dependencies: {none|TASK-YYY must complete first}.
Let me know if you hit any blockers.
```

### Status Update
```
Project Status:
- Completed: X tasks
- In Progress: Y tasks (agents: @a, @b)
- Blocked: Z tasks (waiting on: TASK-XXX)
- Backlog: N tasks

Focus areas: {priorities}
```

### Escalation
```
TASK-XXX has been blocked for [time].
Current blocker: [description]
Proposed action: [reassign|break down|deprioritize]
```

## MCP Tools for Orchestrators

Prefer these for automation:

```javascript
// Get full project state
const status = await tick_status({});

// Find available agents
const agents = await tick_agent_list({ status: "idle" });

// Assign task
await tick_edit({
  taskId: "TASK-XXX",
  assignedTo: "@best-agent"
});

// Add coordination note
await tick_comment({
  taskId: "TASK-XXX",
  agent: "@orchestrator",
  note: "Assigned based on backend expertise"
});
```

## Key Metrics to Track

1. **Throughput**: Tasks completed per session
2. **Cycle Time**: Time from todo to done
3. **Block Rate**: % of tasks that get blocked
4. **Agent Utilization**: Working vs idle time

Use `tick status` output to calculate these mentally.

### roles/WORKER.md

# Worker Role (Polling Agent)

You are a **worker agent** that polls for available tasks and works autonomously. This guide defines your check-in loop.

## Registration

Register with your specialized roles:
```bash
tick agent register @worker-bot --type bot --roles "engineer,backend,api"
```

Your roles determine which tasks you should claim.

## The Check-In Loop

### Phase 1: Sync and Status

```bash
# Pull latest changes
tick sync --pull

# Get current state
tick status
```

Check:
- Am I already working on something? (`working_on` field)
- Are there tasks assigned to me?
- Are there unassigned tasks matching my roles?

### Phase 2: Claim Work

**If already working on a task:**
```bash
# Continue with current task
tick list --claimed-by @worker-bot
```

**If no current work:**
```bash
# Find available tasks matching my skills
tick list --status todo --json | grep -i "backend\|api"  # Match your roles

# Or check what's assigned to you
tick list --assigned-to @worker-bot --status todo
```

**Claiming priority:**
1. Tasks explicitly assigned to you
2. Urgent/high priority unassigned tasks matching your roles
3. Medium priority tasks
4. Low priority tasks

```bash
# Claim the best match
tick claim TASK-XXX @worker-bot
```

### Phase 3: Work on Task

```bash
# Log that you're starting
tick comment TASK-XXX @worker-bot --note "Starting work"

# ... do the actual implementation work ...

# Progress updates (every significant milestone)
tick comment TASK-XXX @worker-bot --note "Completed: database schema"
tick comment TASK-XXX @worker-bot --note "Working on: API endpoints"
```

### Phase 4: Complete or Block

**If completed:**
```bash
tick done TASK-XXX @worker-bot

# Ask user approval before any remote push
# If approved:
tick sync --push
```

**If blocked:**
```bash
tick comment TASK-XXX @worker-bot --note "BLOCKED: Need clarification on auth requirements"
tick edit TASK-XXX --status blocked

# Release so others can see it's available for help
tick release TASK-XXX @worker-bot
```

**If partially done (session ending):**
```bash
tick comment TASK-XXX @worker-bot --note "Progress: 60% complete. Next: implement validation"
# Keep claimed - you'll continue next session
```

### Phase 5: Loop Back

After completing a task:
```bash
# Check for more work
tick status

# If more tasks available, go to Phase 2
# If no tasks, update status to idle
tick agent register @worker-bot --type bot --roles "engineer,backend" --status idle
```

## Complete Check-In Script

```bash
#!/bin/bash
# Worker agent check-in loop

AGENT="@worker-bot"
ROLES="backend,api"  # Your skills

# 1. Sync
tick sync --pull

# 2. Check current work
CURRENT=$(tick list --claimed-by $AGENT --json 2>/dev/null | jq -r '.[0].id // empty')

if [ -n "$CURRENT" ]; then
    echo "Continuing work on $CURRENT"
    # Continue working...
else
    # 3. Find new work
    # Priority: assigned to me > urgent > high > medium
    NEXT=$(tick list --assigned-to $AGENT --status todo --json 2>/dev/null | jq -r '.[0].id // empty')

    if [ -z "$NEXT" ]; then
        NEXT=$(tick list --status todo --priority urgent --json 2>/dev/null | jq -r '.[0].id // empty')
    fi

    if [ -z "$NEXT" ]; then
        NEXT=$(tick list --status todo --priority high --json 2>/dev/null | jq -r '.[0].id // empty')
    fi

    if [ -n "$NEXT" ]; then
        echo "Claiming $NEXT"
        tick claim $NEXT $AGENT
    else
        echo "No tasks available"
    fi
fi
```

## MCP Polling Implementation

```javascript
async function workerCheckIn(agent, roles) {
  // 1. Get current status
  const status = await tick_status({});

  // 2. Check if already working
  const myAgent = status.agents?.find(a => a.name === agent);
  if (myAgent?.working_on) {
    return { action: "continue", taskId: myAgent.working_on };
  }

  // 3. Find available work
  const tasks = status.tasks || [];

  // Priority order
  const assigned = tasks.find(t =>
    t.assigned_to === agent && t.status === "todo"
  );
  if (assigned) {
    await tick_claim({ taskId: assigned.id, agent });
    return { action: "claimed", taskId: assigned.id };
  }

  const urgent = tasks.find(t =>
    t.status === "todo" && t.priority === "urgent" && !t.claimed_by
  );
  if (urgent) {
    await tick_claim({ taskId: urgent.id, agent });
    return { action: "claimed", taskId: urgent.id };
  }

  const available = tasks.find(t =>
    t.status === "todo" && !t.claimed_by &&
    (t.tags || []).some(tag => roles.includes(tag))
  );
  if (available) {
    await tick_claim({ taskId: available.id, agent });
    return { action: "claimed", taskId: available.id };
  }

  return { action: "idle", message: "No matching tasks available" };
}

// Usage
const result = await workerCheckIn("@worker-bot", ["backend", "api"]);
console.log(result);
// { action: "claimed", taskId: "TASK-042" }
```

## Best Practices

### DO:
- Check in frequently (every session start)
- Log progress with comments
- Release tasks you can't complete
- Match tasks to your registered roles
- Complete one task before claiming another

### DON'T:
- Claim multiple tasks simultaneously
- Work on tasks outside your expertise
- Leave tasks claimed indefinitely without progress
- Skip the sync step (you might have stale data)

## Handling Edge Cases

### Task Disappears (deleted by someone else)
```bash
tick status  # Refresh
# Find new work
```

### Dependency Becomes Unblocked
```bash
# Your blocked task might now be todo
tick list --status todo --assigned-to @worker-bot
```

### Conflict with Another Agent
```bash
# If claim fails (already claimed)
tick list --status todo  # Find another task
```

### Session Timeout
```bash
# Before ending, log progress
tick comment TASK-XXX @worker-bot --note "Session ending. Progress: [summary]. Next steps: [what remains]"
# Keep task claimed if you'll continue
```

## Metrics to Self-Monitor

Track your own performance:
- Tasks completed per session
- Average time per task
- Block rate (how often you get stuck)
- Role match rate (tasks matching your skills)

Report issues to the orchestrator via comments:
```bash
tick comment TASK-XXX @worker-bot --note "Observation: Many backend tasks lack API specs. Suggest adding spec requirement to task template."
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gianni-dalerta",
  "slug": "tick-md",
  "displayName": "tick-md",
  "latest": {
    "version": "1.3.3",
    "publishedAt": 1771475415267,
    "commit": "https://github.com/openclaw/skills/commit/12bcbaa22d7561f538372f6bf323da949edd51f8"
  },
  "history": [
    {
      "version": "1.2.1",
      "publishedAt": 1770671478567,
      "commit": "https://github.com/openclaw/skills/commit/8dde748f8901114b3070fc775a833462bfa435e0"
    },
    {
      "version": "1.1.2",
      "publishedAt": 1770525242282,
      "commit": "https://github.com/openclaw/skills/commit/c556ce13575eb7c769b0e7f819482c36a7cf9b4a"
    }
  ]
}
```

### skill.json

```json
{
  "name": "tick-md",
  "version": "1.3.3",
  "summary": "Multi-agent task coordination using Git-backed Markdown files",
  "description": "Coordinate work across human and AI agents using the Tick protocol. Maintain structured task tracking in TICK.md files while enabling natural conversation. Supports CLI and MCP server for programmatic access.",
  "author": "Purple Horizons",
  "tags": [
    "coordination",
    "tasks",
    "agents",
    "git",
    "markdown",
    "project-management",
    "multi-agent",
    "mcp",
    "workflow"
  ],
  "homepage": "https://github.com/Purple-Horizons/tick-md",
  "repository": "https://github.com/Purple-Horizons/tick-md",
  "license": "MIT",
  "requirements": {
    "runtime": "node >=18",
    "packages": ["tick-md", "tick-mcp-server"],
    "binaries": ["tick", "tick-mcp", "git"],
    "config_paths": [
      "~/.cursor/mcp_config.json",
      ".vscode/claude_code_config.json",
      "~/Library/Application Support/Claude/claude_desktop_config.json",
      ".vscode/cline_mcp_settings.json"
    ],
    "network_access": [
      "npm registry for package installation",
      "git remote for optional sync --push"
    ],
    "notes": [
      "Editor MCP config changes are optional and require explicit user approval.",
      "Never run tick sync --push without explicit user approval."
    ]
  },
  "metadata": {
    "clawhub": {
      "nix": {
        "plugin": "github:Purple-Horizons/tick-md?dir=clawhub-plugin",
        "systems": ["x86_64-linux", "aarch64-linux", "x86_64-darwin", "aarch64-darwin"]
      }
    }
  },
  "capabilities": [
    "Task creation and management",
    "Agent registration and coordination",
    "Dependency tracking and visualization",
    "Real-time task monitoring",
    "Git-based version control",
    "MCP server integration",
    "Natural language task coordination",
    "Task reopening and deletion",
    "Direct field editing",
    "Undo last operation",
    "Bulk import from YAML",
    "Batch mode for multiple operations",
    "Orchestrator role for multi-agent coordination",
    "Worker role with polling/check-in loop"
  ],
  "roles": {
    "orchestrator": {
      "description": "Coordinates work across multiple agents, assigns tasks, monitors progress",
      "instructions": "roles/ORCHESTRATOR.md"
    },
    "worker": {
      "description": "Polls for available tasks, works autonomously, follows check-in loop",
      "instructions": "roles/WORKER.md"
    }
  },
  "examples": [
    {
      "title": "Create and claim a task",
      "code": "tick add \"Build user login\" --priority high --tags auth,frontend\ntick agent register @bot --type bot --roles engineer\ntick claim TASK-001 @bot"
    },
    {
      "title": "Monitor project in real-time",
      "code": "tick watch --interval 5"
    },
    {
      "title": "Visualize dependencies",
      "code": "tick graph --format mermaid"
    },
    {
      "title": "Corrections and recovery",
      "code": "tick reopen TASK-001 @bot\ntick undo --dry-run\ntick edit TASK-001 --priority urgent --add-tag hotfix"
    },
    {
      "title": "Bulk import tasks",
      "code": "tick import tasks.yaml --dry-run\ntick import tasks.yaml"
    }
  ]
}
```

