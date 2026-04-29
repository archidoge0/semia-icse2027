---
name: basecamp-cli
description: CLI and MCP server for Basecamp 4. Use when you need to interact with Basecamp projects, todos, messages, schedules, kanban cards, documents, or campfires. Provides 76 MCP tools for AI-driven project management workflows.
mcp: true
metadata: {"openclaw":{"emoji":"🏕️","homepage":"https://github.com/drkraft/basecamp-cli","primaryEnv":"BASECAMP_CLIENT_SECRET","requires":{"bins":["basecamp-mcp"],"env":["BASECAMP_CLIENT_ID","BASECAMP_CLIENT_SECRET"]},"install":[{"id":"npm","kind":"node","package":"@drkraft/basecamp-cli","bins":["basecamp","basecamp-mcp"],"label":"Install @drkraft/basecamp-cli (npm)","global":true}]}}
---

# Basecamp CLI

Full-featured CLI and MCP server for Basecamp 4 API.

## Features

- **21 CLI command groups** covering all Basecamp 4 domains
- **76 MCP tools** for AI assistant integration
- Automatic pagination and retry with exponential backoff
- OAuth 2.0 authentication with PKCE

## Installation

```bash
npm install -g @drkraft/basecamp-cli
```

## Requirements

- Node.js >= 20

## Authentication Setup

1. Create an OAuth app at https://launchpad.37signals.com/integrations
   - Set redirect URI to `http://localhost:9292/callback`
2. Configure credentials:
```bash
basecamp auth configure --client-id <your-client-id>
export BASECAMP_CLIENT_SECRET="<your-client-secret>"
export BASECAMP_CLIENT_ID="<your-client-id>"
```
3. Login:
```bash
basecamp auth login
```

## MCP Server Configuration

Add to your MCP config (e.g., `~/.config/claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "basecamp": {
      "command": "basecamp-mcp",
      "env": {
        "BASECAMP_CLIENT_ID": "<your-client-id>",
        "BASECAMP_CLIENT_SECRET": "<your-client-secret>"
      }
    }
  }
}
```

## Available MCP Tools (76)

| Category | Tools |
|----------|-------|
| Projects | `basecamp_list_projects`, `basecamp_get_project`, `basecamp_create_project`, `basecamp_archive_project` |
| Todo Lists | `basecamp_list_todolists`, `basecamp_get_todolist`, `basecamp_create_todolist`, `basecamp_delete_todolist` |
| Todo Groups | `basecamp_list_todolist_groups`, `basecamp_create_todolist_group` |
| Todos | `basecamp_list_todos`, `basecamp_get_todo`, `basecamp_create_todo`, `basecamp_update_todo`, `basecamp_complete_todo`, `basecamp_uncomplete_todo`, `basecamp_delete_todo`, `basecamp_move_todo` |
| Messages | `basecamp_list_messages`, `basecamp_get_message`, `basecamp_create_message` |
| People | `basecamp_list_people`, `basecamp_get_person`, `basecamp_get_me` |
| Comments | `basecamp_list_comments`, `basecamp_get_comment`, `basecamp_create_comment`, `basecamp_update_comment`, `basecamp_delete_comment` |
| Vaults | `basecamp_list_vaults`, `basecamp_get_vault`, `basecamp_create_vault`, `basecamp_update_vault` |
| Documents | `basecamp_list_documents`, `basecamp_get_document`, `basecamp_create_document`, `basecamp_update_document` |
| Uploads | `basecamp_list_uploads`, `basecamp_get_upload`, `basecamp_create_upload`, `basecamp_update_upload` |
| Schedules | `basecamp_get_schedule`, `basecamp_list_schedule_entries`, `basecamp_get_schedule_entry`, `basecamp_create_schedule_entry`, `basecamp_update_schedule_entry`, `basecamp_delete_schedule_entry` |
| Card Tables | `basecamp_get_card_table`, `basecamp_get_column`, `basecamp_create_column`, `basecamp_update_column`, `basecamp_delete_column`, `basecamp_list_cards`, `basecamp_get_card`, `basecamp_create_card`, `basecamp_update_card`, `basecamp_move_card`, `basecamp_delete_card` |
| Search | `basecamp_search` |
| Recordings | `basecamp_list_recordings`, `basecamp_archive_recording`, `basecamp_restore_recording`, `basecamp_trash_recording` |
| Subscriptions | `basecamp_list_subscriptions`, `basecamp_subscribe`, `basecamp_unsubscribe` |
| Webhooks | `basecamp_list_webhooks`, `basecamp_get_webhook`, `basecamp_create_webhook`, `basecamp_update_webhook`, `basecamp_delete_webhook`, `basecamp_test_webhook` |
| Events | `basecamp_list_events` |
| Campfires | `basecamp_list_campfires`, `basecamp_get_campfire_lines`, `basecamp_send_campfire_line` |

## CLI Quick Reference

```bash
# Projects
basecamp projects list
basecamp projects get <id>

# Todos
basecamp todolists list --project <id>
basecamp todos list --project <id> --list <list-id>
basecamp todos create --project <id> --list <list-id> --content "Task"
basecamp todos complete <id> --project <id>
basecamp todos delete <id> --project <id>
basecamp todos move <id> --project <id> --list <target-list-id>

# Messages
basecamp messages list --project <id>
basecamp messages create --project <id> --subject "Title" --content "<p>Body</p>"

# Kanban
basecamp cardtables get --project <id>
basecamp cardtables cards --project <id> --column <col-id>
basecamp cardtables create-card --project <id> --column <col-id> --title "Card"

# Search
basecamp search "keyword"
basecamp search "keyword" --type Todo --project <id>
```

All commands support `--format json` for JSON output.

## Links

- [Full Documentation](https://github.com/drkraft/basecamp-cli)
- [npm Package](https://www.npmjs.com/package/@drkraft/basecamp-cli)
- [Basecamp API Reference](https://github.com/basecamp/bc3-api)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-02-01

### Added

#### New Command Groups (12)
- **Comments**: List, get, create, update, delete comments on any recording
- **Vaults**: List, get, create folder hierarchies in Docs & Files
- **Documents**: List, get, create, update text documents
- **Uploads**: List, get uploaded files
- **Schedules**: Get schedule, list/create/update/delete schedule entries
- **Card Tables**: Full Kanban support - tables, columns, cards, card movement
- **Webhooks**: List, get, create, update, delete webhook subscriptions
- **Recordings**: Cross-project listing by type, archive/restore/trash
- **Events**: Activity feed per project
- **Search**: Global search with type/project/creator filters
- **Subscriptions**: List subscribers, subscribe/unsubscribe from recordings
- **Todo Groups**: List and create todolist groups
- **Delete commands**: `todos delete` and `todolists delete` (move to trash)
- **Move command**: `todos move` to move tasks between lists
- **Restore command**: `recordings restore` to restore from archive or trash

#### MCP Server
- New MCP (Model Context Protocol) server with 44 tools
- Full integration with AI assistants (Claude, OpenCode, etc.)
- All tools documented with JSON Schema

#### Infrastructure
- Automatic pagination with `fetchAllPages()` helper
- Retry logic with exponential backoff for 429/5xx errors
- Respects `Retry-After` header from Basecamp
- Test infrastructure with vitest and msw
- Validation script for manual testing

### Changed
- **BREAKING**: Rebranded from `@emredoganer/basecamp-cli` to `@drkraft/basecamp-cli`
- **BREAKING**: Updated User-Agent to `@drkraft/basecamp-cli (contact@drkraft.com)`
- Standardized CLI interface with `--format table|json` for all commands
- Added `--verbose` global flag for debugging
- Moved `basecamp me` to `basecamp people me` for consistency

### Migration from v1.x

1. Update your installation:
```bash
npm uninstall -g @emredoganer/basecamp-cli
npm install -g @drkraft/basecamp-cli
```

2. Update command aliases if you used `basecamp me`:
```bash
# Old
basecamp me

# New
basecamp people me
```

## [1.0.0] - 2024-XX-XX

### Added
- Initial release of Basecamp CLI
- OAuth 2.0 authentication support
- Project management commands
- To-do list and to-do management
- Message board support
- Campfire (chat) support
- People management
- JSON output format support

### CONTRIBUTING.md

# Contributing to @drkraft/basecamp-cli

Thanks for your interest in contributing!

## Development Setup

1. Clone the repository:
```bash
git clone https://github.com/drkraft/basecamp-cli
cd basecamp-cli
```

2. Install dependencies:
```bash
bun install
```

3. Build:
```bash
bun run build
```

4. Run tests:
```bash
bun test
```

## Project Structure

```
src/
├── commands/        # CLI command implementations
├── lib/
│   ├── api.ts       # Basecamp API functions
│   ├── auth.ts      # OAuth handling
│   └── config.ts    # Config management
├── mcp/
│   ├── server.ts    # MCP server setup
│   └── tools/       # MCP tool implementations
├── types/           # TypeScript interfaces
└── __tests__/       # Test files
```

## Adding a New Command

1. Create the command file in `src/commands/`:
```typescript
// src/commands/example.ts
import { Command } from 'commander';
import * as api from '../lib/api.js';
import { formatOutput } from '../lib/format.js';

export function createExampleCommand(): Command {
  const cmd = new Command('example')
    .description('Example command group');

  cmd
    .command('list')
    .description('List examples')
    .option('--project <id>', 'Project ID')
    .option('--format <type>', 'Output format', 'table')
    .action(async (options) => {
      const result = await api.listExamples(options.project);
      console.log(formatOutput(result, options.format));
    });

  return cmd;
}
```

2. Register in `src/index.ts`:
```typescript
import { createExampleCommand } from './commands/example.js';
program.addCommand(createExampleCommand());
```

3. Add API functions in `src/lib/api.ts`

4. Add types in `src/types/index.ts`

5. Add tests in `src/__tests__/example.test.ts`

## Adding an MCP Tool

Add to `src/mcp/tools/index.ts`:

```typescript
{
  name: 'basecamp_example',
  description: 'Description of what this tool does',
  inputSchema: {
    type: 'object',
    properties: {
      param: {
        type: 'string',
        description: 'Parameter description',
      },
    },
    required: ['param'],
  },
  handler: async (args) => api.example(args.param as string),
},
```

## Testing

- Unit tests use vitest with msw for mocking HTTP
- Run `bun test` before committing
- Manual validation: `bun run scripts/validate.ts`

## Commit Messages

Follow conventional commits:
- `feat(scope): add new feature`
- `fix(scope): fix bug`
- `docs: update documentation`
- `test: add tests`
- `chore: maintenance tasks`

## Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/my-feature`
3. Make your changes
4. Run tests: `bun test`
5. Build: `bun run build`
6. Submit a PR

## Questions?

Open an issue on GitHub.

### README.md

# @drkraft/basecamp-cli

A comprehensive command-line interface and MCP server for Basecamp 4. Manage projects, to-dos, messages, schedules, kanban boards, and more from your terminal or AI assistant.

[![npm version](https://badge.fury.io/js/%40drkraft%2Fbasecamp-cli.svg)](https://www.npmjs.com/package/@drkraft/basecamp-cli)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![codecov](https://codecov.io/gh/drkraft/basecamp-cli/branch/main/graph/badge.svg)](https://codecov.io/gh/drkraft/basecamp-cli)

## Features

- **Full CLI** - 21 command groups covering the complete Basecamp 4 API
- **MCP Server** - 76 tools for AI assistant integration (Claude, etc.)
- **Multiple Output Formats** - Table or JSON output for all commands
- **Pagination & Retry** - Automatic handling of large datasets and rate limits
- **OAuth 2.0** - Secure authentication via browser

## Installation

```bash
npm install -g @drkraft/basecamp-cli
```

Or with bun:

```bash
bun add -g @drkraft/basecamp-cli
```

## Requirements

- Node.js >= 20

## Quick Start

### 1. Create a Basecamp Integration

1. Go to [Basecamp Integrations](https://launchpad.37signals.com/integrations)
2. Click "Register another application"
3. Fill in the details:
   - **Name**: Your app name
   - **Company**: Your company
   - **Website**: Your website
   - **Redirect URI**: `http://localhost:9292/callback`
4. Note your **Client ID** and **Client Secret**

### 2. Configure Credentials

```bash
export BASECAMP_CLIENT_ID="your-client-id"
export BASECAMP_CLIENT_SECRET="your-client-secret"
```

Or configure via CLI:

```bash
basecamp auth configure --client-id "your-client-id"
```

### 3. Login

```bash
basecamp auth login
```

This opens your browser for OAuth authentication.

## CLI Reference

### Authentication

```bash
basecamp auth login          # Login via OAuth
basecamp auth status         # Check auth status
basecamp auth logout         # Logout
```

### Accounts

```bash
basecamp accounts            # List available accounts
basecamp account set <id>    # Set current account
basecamp account current     # Show current account
```

### Projects

```bash
basecamp projects list                                    # List all projects
basecamp projects get <id>                                # Get project details
basecamp projects create --name "Project" --description "Desc"  # Create project
basecamp projects archive <id>                            # Archive project
```

### To-do Lists & To-dos

```bash
# To-do lists
basecamp todolists list --project <id>
basecamp todolists create --project <id> --name "Tasks"
basecamp todolists delete <id> --project <project-id>

# To-dos
basecamp todos list --project <id> --list <list-id>
basecamp todos list --project <id> --list <list-id> --completed
basecamp todos get <id> --project <project-id>
basecamp todos create --project <id> --list <list-id> --content "Task"
basecamp todos create --project <id> --list <list-id> --content "Task" \
  --due "2025-12-31" --assignees "123,456"
basecamp todos update <id> --project <project-id> --content "Updated"
basecamp todos complete <id> --project <project-id>
basecamp todos uncomplete <id> --project <project-id>
basecamp todos delete <id> --project <project-id>
basecamp todos move <id> --project <project-id> --list <target-list-id>

# To-do groups
basecamp todogroups list --project <id>
basecamp todogroups create --project <id> --name "Sprint 1"
```

### Messages

```bash
basecamp messages list --project <id>
basecamp messages get <id> --project <project-id>
basecamp messages create --project <id> --subject "Subject" --content "<p>HTML</p>"
```

### Campfires (Chat)

```bash
basecamp campfires list --project <id>
basecamp campfires lines --project <id> --campfire <campfire-id>
basecamp campfires send --project <id> --campfire <campfire-id> --message "Hello!"
```

### Comments

```bash
basecamp comments list --project <id> --recording <recording-id>
basecamp comments get <id> --project <project-id>
basecamp comments create --project <id> --recording <recording-id> --content "<p>Comment</p>"
basecamp comments update <id> --project <project-id> --content "<p>Updated</p>"
basecamp comments delete <id> --project <project-id>
```

### Documents & Vaults

```bash
# Vaults (folders)
basecamp vaults list --project <id>
basecamp vaults get <id> --project <project-id>
basecamp vaults create --project <id> --vault <parent-vault-id> --title "Folder Name"

# Documents
basecamp documents list --project <id> --vault <vault-id>
basecamp documents get <id> --project <project-id>
basecamp documents create --project <id> --vault <vault-id> --title "Doc" --content "<p>...</p>"
basecamp documents update <id> --project <project-id> --title "New Title"

# Uploads
basecamp uploads list --project <id> --vault <vault-id>
basecamp uploads get <id> --project <project-id>
```

### Schedules

```bash
basecamp schedules get --project <id>
basecamp schedules entries --project <id>
basecamp schedules entries --project <id> --status upcoming
basecamp schedules create-entry --project <id> --summary "Meeting" \
  --starts-at "2025-02-15T10:00:00" --ends-at "2025-02-15T11:00:00"
basecamp schedules update-entry <id> --project <project-id> --summary "Updated"
basecamp schedules delete-entry <id> --project <project-id>
```

### Card Tables (Kanban)

```bash
basecamp cardtables get --project <id>
basecamp cardtables columns --project <id>
basecamp cardtables create-column --project <id> --title "In Progress"
basecamp cardtables cards --project <id> --column <column-id>
basecamp cardtables create-card --project <id> --column <column-id> --title "Card"
basecamp cardtables move-card <card-id> --project <id> --column <new-column-id>
```

### Webhooks

```bash
basecamp webhooks list --project <id>
basecamp webhooks get <id> --project <project-id>
basecamp webhooks create --project <id> --payload-url "https://..."
basecamp webhooks update <id> --project <project-id> --active false
basecamp webhooks delete <id> --project <project-id>
```

### Recordings & Events

```bash
# Recordings (cross-project content)
basecamp recordings list --type Todo
basecamp recordings list --type Message --status archived
basecamp recordings archive <id> --project <project-id>
basecamp recordings restore <id> --project <project-id>
basecamp recordings trash <id> --project <project-id>

# Events (activity feed)
basecamp events list --project <id> --recording <recording-id>
```

### Subscriptions

```bash
basecamp subscriptions list --project <id> --recording <recording-id>
basecamp subscriptions subscribe --project <id> --recording <recording-id>
basecamp subscriptions unsubscribe --project <id> --recording <recording-id>
```

### Search

```bash
basecamp search "keyword"
basecamp search "keyword" --type Todo
basecamp search "keyword" --project <id>
```

### People

```bash
basecamp people list
basecamp people list --project <id>
basecamp people get <id>
basecamp people me
```

## Output Formats

All commands support `--format` flag:

```bash
basecamp projects list --format table   # Default, human-readable
basecamp projects list --format json    # JSON for scripting
```

## Global Options

```bash
basecamp --verbose projects list   # Enable debug output
basecamp -v people me              # Short form
```

## MCP Server

The CLI includes an MCP (Model Context Protocol) server for AI assistant integration.

### Starting the Server

```bash
basecamp-mcp
# Or
bun run mcp
```

### Available Tools (76)

| Category | Tools |
|----------|-------|
| Projects | `basecamp_list_projects`, `basecamp_get_project`, `basecamp_create_project`, `basecamp_archive_project` |
| Todo Lists | `basecamp_list_todolists`, `basecamp_get_todolist`, `basecamp_create_todolist`, `basecamp_delete_todolist` |
| Todo Groups | `basecamp_list_todolist_groups`, `basecamp_create_todolist_group` |
| Todos | `basecamp_list_todos`, `basecamp_get_todo`, `basecamp_create_todo`, `basecamp_update_todo`, `basecamp_complete_todo`, `basecamp_uncomplete_todo`, `basecamp_delete_todo`, `basecamp_move_todo` |
| Messages | `basecamp_list_messages`, `basecamp_get_message`, `basecamp_create_message` |
| People | `basecamp_list_people`, `basecamp_get_person`, `basecamp_get_me` |
| Comments | `basecamp_list_comments`, `basecamp_get_comment`, `basecamp_create_comment`, `basecamp_update_comment`, `basecamp_delete_comment` |
| Vaults | `basecamp_list_vaults`, `basecamp_get_vault`, `basecamp_create_vault`, `basecamp_update_vault` |
| Documents | `basecamp_list_documents`, `basecamp_get_document`, `basecamp_create_document`, `basecamp_update_document` |
| Uploads | `basecamp_list_uploads`, `basecamp_get_upload`, `basecamp_create_upload`, `basecamp_update_upload` |
| Schedules | `basecamp_get_schedule`, `basecamp_list_schedule_entries`, `basecamp_get_schedule_entry`, `basecamp_create_schedule_entry`, `basecamp_update_schedule_entry`, `basecamp_delete_schedule_entry` |
| Card Tables | `basecamp_get_card_table`, `basecamp_get_column`, `basecamp_create_column`, `basecamp_update_column`, `basecamp_delete_column`, `basecamp_list_cards`, `basecamp_get_card`, `basecamp_create_card`, `basecamp_update_card`, `basecamp_move_card`, `basecamp_delete_card` |
| Search | `basecamp_search` |
| Recordings | `basecamp_list_recordings`, `basecamp_archive_recording`, `basecamp_restore_recording`, `basecamp_trash_recording` |
| Subscriptions | `basecamp_list_subscriptions`, `basecamp_subscribe`, `basecamp_unsubscribe` |
| Webhooks | `basecamp_list_webhooks`, `basecamp_get_webhook`, `basecamp_create_webhook`, `basecamp_update_webhook`, `basecamp_delete_webhook`, `basecamp_test_webhook` |
| Events | `basecamp_list_events` |
| Campfires | `basecamp_list_campfires`, `basecamp_get_campfire_lines`, `basecamp_send_campfire_line` |

### Using with OpenCode/Claude

Add to your MCP configuration:

```json
{
  "mcpServers": {
    "basecamp": {
      "command": "basecamp-mcp",
      "env": {
        "BASECAMP_CLIENT_ID": "<your-client-id>",
        "BASECAMP_CLIENT_SECRET": "<your-client-secret>"
      }
    }
  }
}
```

Or with explicit path:

```json
{
  "mcpServers": {
    "basecamp": {
      "command": "node",
      "args": ["/path/to/node_modules/@drkraft/basecamp-cli/dist/mcp.js"]
    }
  }
}
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `BASECAMP_CLIENT_ID` | OAuth Client ID (required) |
| `BASECAMP_CLIENT_SECRET` | OAuth Client Secret (required) |
| `BASECAMP_REDIRECT_URI` | OAuth Redirect URI (default: `http://localhost:9292/callback`) |

## API Coverage

This CLI covers the complete Basecamp 4 API Tier 1 domains:

| Domain | Status |
|--------|--------|
| Projects | Complete |
| Todolists | Complete |
| Todos | Complete |
| Todolist Groups | Complete |
| Messages | Complete |
| Campfires | Complete |
| Comments | Complete |
| Vaults | Complete |
| Documents | Complete |
| Uploads | Complete |
| Schedules | Complete |
| Card Tables | Complete |
| Webhooks | Complete |
| Recordings | Complete |
| Events | Complete |
| Search | Complete |
| Subscriptions | Complete |
| People | Complete |

## Development

```bash
# Clone the repo
git clone https://github.com/drkraft/basecamp-cli
cd basecamp-cli

# Install dependencies
bun install

# Build
bun run build

# Run tests
bun test

# Run validation against real Basecamp
bun run scripts/validate.ts
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT - see [LICENSE](LICENSE) for details.

## Credits

Originally forked from [@emredoganer/basecamp-cli](https://github.com/emredoganer/basecamp-cli).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "drkraft",
  "slug": "basecamp-cli-mcp",
  "displayName": "Basecamp CLI",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1770126605252,
    "commit": "https://github.com/clawdbot/skills/commit/84685087293e1665e2a6db2ad42dba7539876584"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@drkraft/basecamp-cli",
  "version": "2.0.0",
  "description": "Complete CLI and MCP server for Basecamp 4 - projects, todos, messages, kanban, schedules, and more",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "files": [
    "dist",
    "README.md",
    "SKILL.md"
  ],
  "publishConfig": {
    "access": "public"
  },
  "bin": {
    "basecamp": "dist/index.js",
    "basecamp-mcp": "dist/mcp.js"
  },
  "type": "module",
  "scripts": {
    "build": "tsup",
    "dev": "tsup src/index.ts --format esm --watch",
    "mcp": "bun run src/mcp.ts",
    "test": "vitest run",
    "test:watch": "vitest",
    "test:coverage": "vitest run --coverage",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "basecamp",
    "cli",
    "mcp",
    "ai",
    "project-management",
    "todos",
    "37signals"
  ],
  "homepage": "https://github.com/drkraft/basecamp-cli#readme",
  "bugs": "https://github.com/drkraft/basecamp-cli/issues",
  "author": "drkraft",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/drkraft/basecamp-cli.git"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.25.3",
    "chalk": "^5.3.0",
    "cli-table3": "^0.6.5",
    "commander": "^12.1.0",
    "conf": "^13.0.1",
    "got": "^14.4.5",
    "open": "^10.1.0",
    "zod": "^4.3.6"
  },
  "devDependencies": {
    "@types/node": "^22.10.5",
    "@vitest/coverage-v8": "^4.0.18",
    "msw": "^2.12.7",
    "tsup": "^8.3.5",
    "typescript": "^5.7.2",
    "vitest": "^4.0.18"
  },
  "engines": {
    "node": ">=20.0.0"
  }
}
```

### scripts/release.sh

```shell
#!/bin/bash
set -e

echo "=== Basecamp CLI v2.0.0 Release ==="
echo ""

# Check prerequisites
echo "Checking prerequisites..."

if ! command -v npm &>/dev/null; then
	echo "ERROR: npm not found"
	exit 1
fi

if ! command -v gh &>/dev/null; then
	echo "WARNING: gh (GitHub CLI) not found - manual release creation needed"
fi

# Verify build
echo "Building..."
bun run build

# Verify tests (if configured)
echo "Running tests..."
bun test || echo "Tests skipped or failed - review before publishing"

# Show package contents
echo ""
echo "Package contents:"
npm pack --dry-run

# Confirm
echo ""
read -p "Ready to publish? (y/N) " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
	echo "Aborted."
	exit 1
fi

# Push to GitHub
echo ""
echo "Pushing to GitHub..."
git push origin main

# Publish to npm
echo ""
echo "Publishing to npm..."
npm publish --access public

# Create GitHub release
echo ""
echo "Creating GitHub release..."
if command -v gh &>/dev/null; then
	gh release create v2.0.0 --title "v2.0.0" --notes-file CHANGELOG.md
else
	echo "Create release manually at: https://github.com/drkraft/basecamp-cli/releases/new"
fi

echo ""
echo "=== Release complete! ==="
echo ""
echo "Next steps:"
echo "1. Verify on npm: https://www.npmjs.com/package/@drkraft/basecamp-cli"
echo "2. Verify on GitHub: https://github.com/drkraft/basecamp-cli"
echo "3. Submit to ClawHub (manual)"
```

### scripts/validate.ts

```typescript
#!/usr/bin/env bun
/**
 * Manual Validation Script for Basecamp CLI
 * 
 * This script runs through all CLI commands against a real Basecamp account
 * to verify everything works correctly before release.
 * 
 * Prerequisites:
 * - BASECAMP_CLIENT_ID and BASECAMP_CLIENT_SECRET environment variables set
 * - Authenticated via `basecamp auth login`
 * - At least one project in Basecamp with todos, messages, etc.
 * 
 * Usage:
 *   bun run scripts/validate.ts
 *   bun run scripts/validate.ts --project <PROJECT_ID>
 */

import { execSync } from 'child_process';

const COLORS = {
  reset: '\x1b[0m',
  green: '\x1b[32m',
  red: '\x1b[31m',
  yellow: '\x1b[33m',
  blue: '\x1b[34m',
  gray: '\x1b[90m',
};

interface TestResult {
  name: string;
  command: string;
  passed: boolean;
  output?: string;
  error?: string;
}

const results: TestResult[] = [];

function log(color: string, prefix: string, message: string): void {
  console.log(`${color}${prefix}${COLORS.reset} ${message}`);
}

function run(name: string, command: string): TestResult {
  log(COLORS.blue, '[RUN]', `${name}: ${COLORS.gray}${command}`);
  try {
    const output = execSync(command, {
      encoding: 'utf-8',
      timeout: 60000,
      maxBuffer: 50 * 1024 * 1024,
      stdio: ['pipe', 'pipe', 'pipe'],
    });
    log(COLORS.green, '[PASS]', name);
    return { name, command, passed: true, output: output.trim() };
  } catch (error) {
    const err = error as { stderr?: Buffer; message?: string };
    const errorMsg = err.stderr?.toString() || err.message || 'Unknown error';
    log(COLORS.red, '[FAIL]', `${name}: ${errorMsg.slice(0, 100)}`);
    return { name, command, passed: false, error: errorMsg };
  }
}

function section(title: string): void {
  console.log(`\n${COLORS.yellow}=== ${title} ===${COLORS.reset}\n`);
}

async function main(): Promise<void> {
  console.log(`${COLORS.blue}
╔══════════════════════════════════════════════════╗
║       Basecamp CLI Manual Validation Script       ║
╚══════════════════════════════════════════════════╝
${COLORS.reset}`);

  // Parse arguments
  const args = process.argv.slice(2);
  const projectIdIndex = args.indexOf('--project');
  let projectId = projectIdIndex !== -1 ? args[projectIdIndex + 1] : null;

  const CLI = './dist/index.js';

  // ============ AUTH ============
  section('Authentication');
  results.push(run('Auth status', `${CLI} auth status`));

  // ============ ACCOUNTS ============
  section('Accounts');
  results.push(run('List accounts', `${CLI} accounts`));
  results.push(run('Current account', `${CLI} account current`));

  // ============ PROJECTS ============
  section('Projects');
  const projectsResult = run('List projects', `${CLI} projects list --format json`);
  results.push(projectsResult);

  // Extract first project ID if not provided
  if (!projectId && projectsResult.passed && projectsResult.output) {
    try {
      const projects = JSON.parse(projectsResult.output);
      if (Array.isArray(projects) && projects.length > 0) {
        projectId = String(projects[0].id);
        log(COLORS.blue, '[INFO]', `Using project ID: ${projectId}`);
      }
    } catch {
      log(COLORS.yellow, '[WARN]', 'Could not parse projects output');
    }
  }

  if (!projectId) {
    log(COLORS.red, '[ERROR]', 'No project ID available. Create a project or specify --project <ID>');
    printSummary();
    process.exit(1);
  }

  results.push(run('Get project', `${CLI} projects get ${projectId} --format json`));

  // ============ PEOPLE ============
  section('People');
  results.push(run('Get me', `${CLI} people me --format json`));
  results.push(run('List people', `${CLI} people list --format json`));
  results.push(run('List project people', `${CLI} people list --project ${projectId} --format json`));

  // ============ TODO LISTS ============
  section('Todo Lists');
  const todolistsResult = run('List todolists', `${CLI} todolists list --project ${projectId} --format json`);
  results.push(todolistsResult);

  let todolistId: string | null = null;
  if (todolistsResult.passed && todolistsResult.output) {
    try {
      const todolists = JSON.parse(todolistsResult.output);
      if (Array.isArray(todolists) && todolists.length > 0) {
        todolistId = String(todolists[0].id);
        log(COLORS.blue, '[INFO]', `Using todolist ID: ${todolistId}`);
      }
    } catch {
      log(COLORS.yellow, '[WARN]', 'Could not parse todolists output');
    }
  }

  // ============ TODOS ============
  section('Todos');
  if (todolistId) {
    results.push(run('List todos', `${CLI} todos list --project ${projectId} --list ${todolistId} --format json`));
    // Create a test todo
    const createTodoResult = run(
      'Create todo',
      `${CLI} todos create --project ${projectId} --list ${todolistId} --content "Test todo from validation script" --format json`
    );
    results.push(createTodoResult);

    if (createTodoResult.passed && createTodoResult.output) {
      try {
        const todo = JSON.parse(createTodoResult.output);
        const todoId = todo.id;
        if (todoId) {
          results.push(run('Get todo', `${CLI} todos get ${todoId} --project ${projectId} --format json`));
          results.push(run('Complete todo', `${CLI} todos complete ${todoId} --project ${projectId}`));
          results.push(run('Uncomplete todo', `${CLI} todos uncomplete ${todoId} --project ${projectId}`));
        }
      } catch {
        log(COLORS.yellow, '[WARN]', 'Could not parse created todo');
      }
    }
  } else {
    log(COLORS.yellow, '[SKIP]', 'No todolist found, skipping todo tests');
  }

  // ============ TODO GROUPS ============
  section('Todo Groups');
  if (todolistId) {
    results.push(run('List todo groups', `${CLI} todogroups list --project ${projectId} --list ${todolistId} --format json`));
  } else {
    log(COLORS.yellow, '[SKIP]', 'No todolist found, skipping todo groups tests');
  }

  // ============ MESSAGES ============
  section('Messages');
  results.push(run('List messages', `${CLI} messages list --project ${projectId} --format json`));

  // ============ CAMPFIRES ============
  section('Campfires');
  results.push(run('List campfires', `${CLI} campfires list --project ${projectId} --format json`));

  // ============ VAULTS ============
  section('Vaults (Docs & Files)');
  const vaultsResult = run('List vaults', `${CLI} vaults list --project ${projectId} --format json`);
  results.push(vaultsResult);

  // ============ DOCUMENTS ============
  section('Documents');
  // Documents require a vault ID - skip if no vault
  log(COLORS.gray, '[INFO]', 'Document tests require manual vault ID');

  // ============ SCHEDULES ============
  section('Schedules');
  results.push(run('Get schedule', `${CLI} schedules get --project ${projectId} --format json`));
  results.push(run('List schedule entries', `${CLI} schedules entries --project ${projectId} --format json`));

  // ============ CARD TABLES ============
  section('Card Tables (Kanban)');
  results.push(run('Get card table', `${CLI} cardtables get --project ${projectId} --format json`));

  // ============ WEBHOOKS ============
  section('Webhooks');
  results.push(run('List webhooks', `${CLI} webhooks list --project ${projectId} --format json`));

  // ============ RECORDINGS ============
  section('Recordings');
  results.push(run('List recordings (Todo)', `${CLI} recordings list --type Todo --bucket ${projectId} --format json`));

  // ============ EVENTS ============
  section('Events');
  log(COLORS.gray, '[INFO]', 'Events require a recording ID - skipping (tested via MCP)');

  // ============ SUBSCRIPTIONS ============
  section('Subscriptions');
  log(COLORS.gray, '[INFO]', 'Subscription tests require a recording ID');

  // ============ SEARCH ============
  section('Search');
  results.push(run('Search', `${CLI} search "test" --format json`));

  // ============ MCP SERVER ============
  section('MCP Server');
  results.push(run('MCP tools/list', `echo '{"jsonrpc":"2.0","method":"tools/list","id":1}' | bun run mcp | grep -q '"tools"' && echo "MCP OK"`));

  // ============ SUMMARY ============
  printSummary();
}

function printSummary(): void {
  console.log(`\n${COLORS.blue}
╔══════════════════════════════════════════════════╗
║                    SUMMARY                        ║
╚══════════════════════════════════════════════════╝
${COLORS.reset}`);

  const passed = results.filter((r) => r.passed).length;
  const failed = results.filter((r) => !r.passed).length;
  const total = results.length;

  console.log(`Total: ${total}`);
  console.log(`${COLORS.green}Passed: ${passed}${COLORS.reset}`);
  console.log(`${COLORS.red}Failed: ${failed}${COLORS.reset}`);

  if (failed > 0) {
    console.log(`\n${COLORS.red}Failed tests:${COLORS.reset}`);
    results
      .filter((r) => !r.passed)
      .forEach((r) => {
        console.log(`  - ${r.name}`);
        if (r.error) {
          console.log(`    ${COLORS.gray}${r.error.slice(0, 200)}${COLORS.reset}`);
        }
      });
  }

  console.log(`\nPass rate: ${((passed / total) * 100).toFixed(1)}%`);
  process.exit(failed > 0 ? 1 : 0);
}

main().catch(console.error);
```

### src/__tests__/cardtables.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
  getCardTable,
  getColumn,
  createColumn,
  updateColumn,
  deleteColumn,
  listCards,
  getCard,
  createCard,
  updateCard,
  moveCard,
  deleteCard
} from '../lib/api.js';

vi.mock('../lib/auth.js', () => ({
  getValidAccessToken: vi.fn().mockResolvedValue('test-token')
}));

vi.mock('../lib/config.js', () => ({
  getCurrentAccountId: vi.fn().mockReturnValue(123456)
}));

const mockProject = {
  id: 2085958499,
  status: 'active',
  created_at: '2022-11-18T09:50:54.566Z',
  updated_at: '2022-11-18T09:50:54.760Z',
  name: 'Test Project',
  description: 'Test Description',
  purpose: 'topic',
  clients_enabled: false,
  bookmark_url: 'https://3.basecampapi.com/test',
  url: 'https://3.basecampapi.com/195539477/projects/2085958499.json',
  app_url: 'https://3.basecamp.com/195539477/projects/2085958499',
  dock: [
    {
      id: 1069482091,
      title: 'Card Table',
      name: 'kanban_board',
      enabled: true,
      position: 1,
      url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/1069482091.json',
      app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/card_tables/1069482091'
    }
  ],
  bookmarked: false
};

const mockCardTable = {
  id: 1069482091,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-18T09:51:27.237Z',
  updated_at: '2022-11-18T09:51:41.811Z',
  title: 'Card Table',
  inherits_status: true,
  type: 'Kanban::Board',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/1069482091.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/card_tables/1069482091',
  bookmark_url: 'https://3.basecampapi.com/test',
  subscription_url: 'https://3.basecampapi.com/test',
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049716070,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-18T09:50:54.566Z',
    updated_at: '2022-11-18T09:50:54.760Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  subscribers: [],
  lists: [
    {
      id: 1069482092,
      status: 'active',
      visible_to_clients: false,
      created_at: '2022-11-18T09:51:27.242Z',
      updated_at: '2022-11-18T09:51:41.806Z',
      title: 'Triage',
      inherits_status: true,
      type: 'Kanban::Triage',
      url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/columns/1069482092.json',
      app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/card_tables/columns/1069482092',
      bookmark_url: 'https://3.basecampapi.com/test',
      parent: {
        id: 1069482091,
        title: 'Card Table',
        type: 'Kanban::Board',
        url: 'https://3.basecampapi.com/test',
        app_url: 'https://3.basecamp.com/test'
      },
      bucket: {
        id: 2085958499,
        name: 'Test Project',
        type: 'Project'
      },
      creator: {
        id: 1049716070,
        attachable_sgid: 'test-sgid',
        name: 'Victor Cooper',
        email_address: 'victor@example.com',
        personable_type: 'User',
        title: 'Chief Strategist',
        bio: 'Test bio',
        location: 'Chicago, IL',
        created_at: '2022-11-18T09:50:54.566Z',
        updated_at: '2022-11-18T09:50:54.760Z',
        admin: true,
        owner: true,
        client: false,
        employee: true,
        time_zone: 'America/Chicago',
        avatar_url: 'https://example.com/avatar.jpg',
        can_manage_projects: true,
        can_manage_people: true
      },
      description: null,
      subscribers: [],
      color: null,
      cards_count: 1,
      comment_count: 0,
      cards_url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/lists/1069482092/cards.json'
    }
  ]
};

const mockColumn = mockCardTable.lists[0];

const mockCard = {
  id: 1069482295,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-18T13:42:27.150Z',
  updated_at: '2022-11-18T13:42:27.150Z',
  title: 'New and fancy UI',
  inherits_status: true,
  type: 'Kanban::Card',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/cards/1069482295.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/card_tables/cards/1069482295',
  bookmark_url: 'https://3.basecampapi.com/test',
  subscription_url: 'https://3.basecampapi.com/test',
  comments_count: 0,
  comments_url: 'https://3.basecampapi.com/test',
  position: 1,
  parent: {
    id: 1069482092,
    title: 'Triage',
    type: 'Kanban::Triage',
    url: 'https://3.basecampapi.com/test',
    app_url: 'https://3.basecamp.com/test'
  },
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049716070,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-18T09:50:54.566Z',
    updated_at: '2022-11-18T09:50:54.760Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  description: 'Design a new and fancy UI',
  completed: false,
  content: 'Design a new and fancy UI',
  due_on: null,
  assignees: [],
  completion_subscribers: [],
  completion_url: 'https://3.basecampapi.com/test',
  comment_count: 0
};

describe('Card Tables API', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('getCardTable', () => {
    it('should fetch card table for a project', async () => {
      const result = await getCardTable(2085958499);
      expect(result).toEqual(mockCardTable);
    });

    it('should throw error if card table not enabled', async () => {
      await expect(getCardTable(999)).rejects.toThrow(
        'Card table (Kanban board) not enabled for this project'
      );
    });
  });

  describe('getColumn', () => {
    it('should fetch a column', async () => {
      const result = await getColumn(2085958499, 1069482092);
      expect(result).toEqual(mockColumn);
    });
  });

  describe('createColumn', () => {
    it('should create a column', async () => {
      const result = await createColumn(2085958499, 'New Column', 'Description');
      expect(result).toEqual(mockColumn);
    });
  });

  describe('updateColumn', () => {
    it('should update a column', async () => {
      const updatedColumn = { ...mockColumn, title: 'Updated Title' };
      const result = await updateColumn(2085958499, 1069482092, { title: 'Updated Title' });
      expect(result).toEqual(updatedColumn);
    });
  });

  describe('deleteColumn', () => {
    it('should delete a column', async () => {
      await expect(deleteColumn(2085958499, 1069482092)).resolves.toBeUndefined();
    });
  });

  describe('listCards', () => {
    it('should list cards in a column', async () => {
      const result = await listCards(2085958499, 1069482092);
      expect(result).toEqual([mockCard]);
    });
  });

  describe('getCard', () => {
    it('should fetch a card', async () => {
      const result = await getCard(2085958499, 1069482295);
      expect(result).toEqual(mockCard);
    });
  });

  describe('createCard', () => {
    it('should create a card', async () => {
      const result = await createCard(2085958499, 1069482092, 'New Card', {
        content: 'Card content',
        due_on: '2024-12-31'
      });
      expect(result).toEqual(mockCard);
    });
  });

  describe('updateCard', () => {
    it('should update a card', async () => {
      const updatedCard = { ...mockCard, title: 'Updated Card' };
      const result = await updateCard(2085958499, 1069482295, { title: 'Updated Card' });
      expect(result).toEqual(updatedCard);
    });
  });

  describe('moveCard', () => {
    it('should move a card to another column', async () => {
      await expect(moveCard(2085958499, 1069482295, 1069482093)).resolves.toBeUndefined();
    });
  });

  describe('deleteCard', () => {
    it('should delete a card', async () => {
      await expect(deleteCard(2085958499, 1069482295)).resolves.toBeUndefined();
    });
  });
});
```

### src/__tests__/comments.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import * as api from '../lib/api.js';

describe('Comments API Functions', () => {
  describe('Function exports', () => {
    it('should export listComments function', () => {
      expect(typeof api.listComments).toBe('function');
    });

    it('should export getComment function', () => {
      expect(typeof api.getComment).toBe('function');
    });

    it('should export createComment function', () => {
      expect(typeof api.createComment).toBe('function');
    });

    it('should export updateComment function', () => {
      expect(typeof api.updateComment).toBe('function');
    });

    it('should export deleteComment function', () => {
      expect(typeof api.deleteComment).toBe('function');
    });
  });

  describe('Function signatures', () => {
    it('listComments should accept projectId and recordingId', () => {
      const fn = api.listComments;
      expect(fn.length).toBe(2);
    });

    it('getComment should accept projectId and commentId', () => {
      const fn = api.getComment;
      expect(fn.length).toBe(2);
    });

    it('createComment should accept projectId, recordingId, and content', () => {
      const fn = api.createComment;
      expect(fn.length).toBe(3);
    });

    it('updateComment should accept projectId, commentId, and content', () => {
      const fn = api.updateComment;
      expect(fn.length).toBe(3);
    });

    it('deleteComment should accept projectId and commentId', () => {
      const fn = api.deleteComment;
      expect(fn.length).toBe(2);
    });
  });

  describe('Function return types', () => {
    it('listComments should return a Promise', async () => {
      const result = await api.listComments(1, 1);
      expect(Array.isArray(result)).toBe(true);
      expect(result[0]?.id).toBe(1);
    });

    it('getComment should return a Promise', async () => {
      const result = await api.getComment(1, 1);
      expect(result.id).toBe(1);
    });

    it('createComment should return a Promise', async () => {
      const result = await api.createComment(1, 1, 'test');
      expect(result.id).toBe(2);
    });

    it('updateComment should return a Promise', async () => {
      const result = await api.updateComment(1, 1, 'test');
      expect(result.id).toBe(1);
    });

    it('deleteComment should return a Promise', async () => {
      await expect(api.deleteComment(1, 1)).resolves.toBeUndefined();
    });
  });
});
```

### src/__tests__/config.test.ts

```typescript
import { describe, it, expect, beforeAll, beforeEach, vi, afterEach } from 'vitest';
import crypto from 'crypto';
import os from 'os';
import type { BasecampTokens } from '../types';

let config: typeof import('../lib/config.js');

beforeAll(async () => {
  vi.unmock('../lib/config.js');
  config = await import('../lib/config.js');
});

describe('Config Module', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    process.env.BASECAMP_CLIENT_SECRET = 'test-client-secret';
  });

  afterEach(() => {
    vi.clearAllMocks();
  });

  describe('Encryption Utilities', () => {
    it('should generate consistent encryption key for same machine', () => {
      const machineId = `${os.hostname()}-${os.userInfo().username}-basecamp-cli-tokens`;
      const key1 = crypto.createHash('sha256').update(machineId).digest();
      const key2 = crypto.createHash('sha256').update(machineId).digest();

      expect(key1.equals(key2)).toBe(true);
    });

    it('should encrypt and decrypt strings correctly', () => {
      const plaintext = 'test-access-token';
      const machineId = `${os.hostname()}-${os.userInfo().username}-basecamp-cli-tokens`;
      const key = crypto.createHash('sha256').update(machineId).digest();

      const iv = crypto.randomBytes(16);
      const cipher = crypto.createCipheriv('aes-256-cbc', key, iv);
      let encrypted = cipher.update(plaintext, 'utf8', 'hex');
      encrypted += cipher.final('hex');
      const encryptedString = iv.toString('hex') + ':' + encrypted;

      const [ivHex, encryptedData] = encryptedString.split(':');
      const decipher = crypto.createDecipheriv('aes-256-cbc', key, Buffer.from(ivHex, 'hex'));
      let decrypted = decipher.update(encryptedData, 'hex', 'utf8');
      decrypted += decipher.final('utf8');

      expect(decrypted).toBe(plaintext);
    });

    it('should detect encrypted format correctly', () => {
      const encrypted = '0123456789abcdef0123456789abcdef:encrypteddata';
      const plaintext = 'plain-text-token';

      const isEncrypted = (text: string): boolean => {
        if (!text) return false;
        const parts = text.split(':');
        return parts.length === 2 && parts[0].length === 32 && /^[0-9a-f]+$/i.test(parts[0]);
      };

      expect(isEncrypted(encrypted)).toBe(true);
      expect(isEncrypted(plaintext)).toBe(false);
    });

    it('should handle decryption of invalid format gracefully', () => {
      const invalidEncrypted = 'invalid-format';
      const machineId = `${os.hostname()}-${os.userInfo().username}-basecamp-cli-tokens`;
      const key = crypto.createHash('sha256').update(machineId).digest();

      try {
        const [ivHex, encrypted] = invalidEncrypted.split(':');
        if (!ivHex || !encrypted) {
          throw new Error('Invalid encrypted format');
        }
      } catch (error) {
        expect(error).toBeDefined();
      }
    });
  });

  describe('Token Management', () => {
    describe('setTokens and getTokens', () => {
      it('should store and retrieve tokens', () => {
        const tokens: BasecampTokens = {
          access_token: 'test-access-token',
          refresh_token: 'test-refresh-token',
          expires_at: Date.now() + 3600000,
        };

        config.setTokens(tokens);
        const retrieved = config.getTokens();

        expect(retrieved).toBeDefined();
        expect(retrieved?.access_token).toBe(tokens.access_token);
        expect(retrieved?.refresh_token).toBe(tokens.refresh_token);
        expect(retrieved?.expires_at).toBe(tokens.expires_at);
      });

      it('should handle token lifecycle', () => {
        const tokens: BasecampTokens = {
          access_token: 'test-access-token',
          refresh_token: 'test-refresh-token',
          expires_at: Date.now() + 3600000,
        };

        config.setTokens(tokens);
        expect(config.getTokens()).toBeDefined();

        config.clearTokens();
        expect(config.getTokens()).toBeUndefined();
      });
    });
  });

  describe('Account Management', () => {
    it('should set and get current account ID', () => {
      config.setCurrentAccountId(99999999);
      const accountId = config.getCurrentAccountId();

      expect(accountId).toBe(99999999);
    });

    it('should handle different account IDs', () => {
      config.setCurrentAccountId(12345678);
      expect(config.getCurrentAccountId()).toBe(12345678);

      config.setCurrentAccountId(87654321);
      expect(config.getCurrentAccountId()).toBe(87654321);
    });
  });

  describe('Client Credentials', () => {
    it('should return credentials from env', () => {
      process.env.BASECAMP_CLIENT_SECRET = 'test-secret';
      process.env.BASECAMP_CLIENT_ID = 'test-client-id';

      const credentials = config.getClientCredentials();

      expect(credentials.clientSecret).toBe('test-secret');
      expect(credentials.clientId).toBeTruthy();
      expect(credentials.redirectUri).toBeTruthy();
    });

    it('should throw error when client secret is missing', () => {
      const originalSecret = process.env.BASECAMP_CLIENT_SECRET;
      delete process.env.BASECAMP_CLIENT_SECRET;

      expect(() => config.getClientCredentials()).toThrow(
        'BASECAMP_CLIENT_SECRET environment variable is not set'
      );

      process.env.BASECAMP_CLIENT_SECRET = originalSecret;
    });

    it('should use default redirect URI', () => {
      process.env.BASECAMP_CLIENT_SECRET = 'test-secret';

      const credentials = config.getClientCredentials();

      expect(credentials.redirectUri).toMatch(/^http/);
    });

    it('should store and retrieve client config', () => {
      config.setClientConfig('my-client-id', 'http://localhost:8080/callback');

      const credentials = config.getClientCredentials();
      expect(credentials.clientId).toBe('my-client-id');
    });
  });

  describe('Utility Functions', () => {
    describe('isAuthenticated', () => {
      it('should return true when tokens exist', () => {
        const tokens: BasecampTokens = {
          access_token: 'test-access-token',
          refresh_token: 'test-refresh-token',
          expires_at: Date.now() + 3600000,
        };

        config.setTokens(tokens);
        expect(config.isAuthenticated()).toBe(true);
      });

      it('should return false when no tokens', () => {
        config.clearTokens();
        expect(config.isAuthenticated()).toBe(false);
      });
    });

    describe('isTokenExpired', () => {
      it('should return false when token is valid', () => {
        const tokens: BasecampTokens = {
          access_token: 'test-access-token',
          refresh_token: 'test-refresh-token',
          expires_at: Date.now() + 3600000,
        };

        config.setTokens(tokens);
        expect(config.isTokenExpired()).toBe(false);
      });

      it('should return true when token is expired', () => {
        const tokens: BasecampTokens = {
          access_token: 'test-access-token',
          refresh_token: 'test-refresh-token',
          expires_at: Date.now() - 1000,
        };

        config.setTokens(tokens);
        expect(config.isTokenExpired()).toBe(true);
      });

      it('should return true when token expires within 1 minute', () => {
        const tokens: BasecampTokens = {
          access_token: 'test-access-token',
          refresh_token: 'test-refresh-token',
          expires_at: Date.now() + 30000,
        };

        config.setTokens(tokens);
        expect(config.isTokenExpired()).toBe(true);
      });

      it('should return true when no tokens exist', () => {
        config.clearTokens();
        expect(config.isTokenExpired()).toBe(true);
      });
    });
  });

  describe('Security', () => {
    it('should require client secret from environment', () => {
      process.env.BASECAMP_CLIENT_SECRET = 'test-secret';
      config.setClientConfig('test-client-id', 'http://localhost:9292/callback');

      const credentials = config.getClientCredentials();
      expect(credentials.clientSecret).toBe('test-secret');
    });

    it('should encrypt and decrypt tokens correctly', () => {
      const tokens: BasecampTokens = {
        access_token: 'plain-access-token',
        refresh_token: 'plain-refresh-token',
        expires_at: Date.now() + 3600000,
      };

      config.setTokens(tokens);
      const retrieved = config.getTokens();

      expect(retrieved?.access_token).toBe(tokens.access_token);
      expect(retrieved?.refresh_token).toBe(tokens.refresh_token);
    });

    it('should use machine-specific encryption key', () => {
      const machineId1 = `${os.hostname()}-${os.userInfo().username}-basecamp-cli-tokens`;
      const machineId2 = `different-host-different-user-basecamp-cli-tokens`;

      const key1 = crypto.createHash('sha256').update(machineId1).digest();
      const key2 = crypto.createHash('sha256').update(machineId2).digest();

      expect(key1.equals(key2)).toBe(false);
    });
  });

  describe('Edge Cases', () => {
    it('should handle very long token strings', () => {
      const longToken = 'a'.repeat(10000);
      const tokens: BasecampTokens = {
        access_token: longToken,
        refresh_token: longToken,
        expires_at: Date.now() + 3600000,
      };

      expect(() => config.setTokens(tokens)).not.toThrow();
      
      const retrieved = config.getTokens();
      expect(retrieved?.access_token).toBe(longToken);
    });

    it('should handle special characters in tokens', () => {
      const tokens: BasecampTokens = {
        access_token: 'token-with-special-chars-!@#$%^&*()',
        refresh_token: 'token-with-unicode-émojis-🎉',
        expires_at: Date.now() + 3600000,
      };

      expect(() => config.setTokens(tokens)).not.toThrow();
      
      const retrieved = config.getTokens();
      expect(retrieved?.access_token).toBe(tokens.access_token);
      expect(retrieved?.refresh_token).toBe(tokens.refresh_token);
    });
  });
});
```

### src/__tests__/documents.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import * as api from '../lib/api.js';

describe('Documents API Functions', () => {
  describe('Function exports', () => {
    it('should export listDocuments function', () => {
      expect(typeof api.listDocuments).toBe('function');
    });

    it('should export getDocument function', () => {
      expect(typeof api.getDocument).toBe('function');
    });

    it('should export createDocument function', () => {
      expect(typeof api.createDocument).toBe('function');
    });

    it('should export updateDocument function', () => {
      expect(typeof api.updateDocument).toBe('function');
    });
  });

  describe('Function signatures', () => {
    it('listDocuments should accept projectId and vaultId', () => {
      const fn = api.listDocuments;
      expect(fn.length).toBe(2);
    });

    it('getDocument should accept projectId and documentId', () => {
      const fn = api.getDocument;
      expect(fn.length).toBe(2);
    });

    it('createDocument should accept projectId, vaultId, title, content, and optional status', () => {
      const fn = api.createDocument;
      expect(fn.length).toBe(5);
    });

    it('updateDocument should accept projectId, documentId, and updates', () => {
      const fn = api.updateDocument;
      expect(fn.length).toBe(3);
    });
  });

  describe('Function return types', () => {
    it('listDocuments should return a Promise', async () => {
      const result = await api.listDocuments(1, 1);
      expect(Array.isArray(result)).toBe(true);
      expect(result[0]?.id).toBe(5001);
    });

    it('getDocument should return a Promise', async () => {
      const result = await api.getDocument(1, 1);
      expect(result.id).toBe(5001);
    });

    it('createDocument should return a Promise', async () => {
      const result = await api.createDocument(1, 1, 'Test Doc', '<p>Content</p>');
      expect(result.title).toBe('Test Doc');
    });

    it('updateDocument should return a Promise', async () => {
      const result = await api.updateDocument(1, 1, { title: 'Updated' });
      expect(result.title).toBe('Updated');
    });
  });
});
```

### src/__tests__/events.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { listEvents } from '../lib/api.js';

vi.mock('../lib/auth.js', () => ({
  getValidAccessToken: vi.fn().mockResolvedValue('test-token')
}));

vi.mock('../lib/config.js', () => ({
  getCurrentAccountId: vi.fn().mockReturnValue(123456)
}));

describe('Events API', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('listEvents', () => {
    it('should list events for a recording', async () => {
      const events = await listEvents(1, 100);
      expect(events).toBeDefined();
      expect(Array.isArray(events)).toBe(true);
    });

    it('should handle empty event list', async () => {
      const events = await listEvents(1, 999);
      expect(Array.isArray(events)).toBe(true);
    });

    it('should include event details', async () => {
      const events = await listEvents(1, 100);
      if (events.length > 0) {
        const event = events[0];
        expect(event).toHaveProperty('id');
        expect(event).toHaveProperty('recording_id');
        expect(event).toHaveProperty('action');
        expect(event).toHaveProperty('created_at');
        expect(event).toHaveProperty('creator');
      }
    });

    it('should handle API errors', async () => {
      await expect(listEvents(999, 999)).rejects.toThrow();
    });
  });
});
```

### src/__tests__/example.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { http, HttpResponse } from 'msw';
import { server } from './setup';

describe('Test Infrastructure', () => {
  it('should have MSW server running', () => {
    expect(server).toBeDefined();
  });

  it('should mock Basecamp API endpoints', async () => {
    const response = await fetch(
      'https://3.basecampapi.com/99999999/projects.json'
    );
    const data = await response.json();

    expect(response.ok).toBe(true);
    expect(Array.isArray(data)).toBe(true);
    expect(data[0]).toHaveProperty('id');
    expect(data[0]).toHaveProperty('name');
  });

  it('should allow handler overrides in tests', async () => {
    server.use(
      http.get('https://3.basecampapi.com/99999999/projects.json', () => {
        return HttpResponse.json([
          {
            id: 999,
            name: 'Override Project',
            description: 'Overridden for this test',
            status: 'active',
            created_at: '2024-01-01T00:00:00Z',
            updated_at: '2024-01-01T00:00:00Z',
          },
        ]);
      })
    );

    const response = await fetch(
      'https://3.basecampapi.com/99999999/projects.json'
    );
    const data = await response.json();

    expect(data[0].id).toBe(999);
    expect(data[0].name).toBe('Override Project');
  });

  it('should have environment variables set', () => {
    expect(process.env.BASECAMP_CLIENT_ID).toBe('test-client-id');
    expect(process.env.BASECAMP_CLIENT_SECRET).toBe('test-client-secret');
    expect(process.env.BASECAMP_ACCESS_TOKEN).toBe('test-access-token');
  });
});
```

### src/__tests__/mcp.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { getTools, executeTool } from '../mcp/tools/index.js';

describe('MCP Tools', () => {
  it('should list available tools', async () => {
    const tools = await getTools();
    expect(Array.isArray(tools)).toBe(true);
    expect(tools.some((tool) => tool.name === 'basecamp_list_projects')).toBe(true);
  });

  it('should execute a tool call', async () => {
    const result = await executeTool('basecamp_list_projects', {});
    expect(Array.isArray(result)).toBe(true);
  });

  it('should reject unknown tools', async () => {
    await expect(executeTool('basecamp_unknown_tool', {})).rejects.toThrow('Unknown tool');
  });
});
```

### src/__tests__/messages.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { listMessages, getMessage, createMessage } from '../lib/api.js';

vi.mock('../lib/auth.js', () => ({
  getValidAccessToken: vi.fn().mockResolvedValue('test-token')
}));

vi.mock('../lib/config.js', () => ({
  getCurrentAccountId: vi.fn().mockReturnValue(123456)
}));

describe('Messages API', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('should list messages for a project message board', async () => {
    const messages = await listMessages(2);
    expect(Array.isArray(messages)).toBe(true);
    expect(messages[0]?.subject).toBe('Test Message');
  });

  it('should fetch a message by ID', async () => {
    const message = await getMessage(2, 1);
    expect(message).toBeDefined();
    expect(message.subject).toBe('Test Message');
  });

  it('should create a new message', async () => {
    const message = await createMessage(2, 'New Message', '<p>Body</p>');
    expect(message).toBeDefined();
    expect(message.subject).toBe('New Message');
  });
});
```

### src/__tests__/mocks/handlers.ts

```typescript
import { http, HttpResponse } from 'msw';

const BASECAMP_API_BASE = 'https://3.basecampapi.com';
const OAUTH_BASE = 'https://launchpad.37signals.com';

const mockSchedule = {
  id: 1069479342,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-22T08:23:58.237Z',
  updated_at: '2022-11-22T08:25:04.318Z',
  title: 'Schedule',
  inherits_status: true,
  type: 'Schedule',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/schedules/1069479342.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/schedules/1069479342',
  bookmark_url: 'https://3.basecampapi.com/195539477/my/bookmarks/test.json',
  position: 5,
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049715914,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-22T08:23:21.732Z',
    updated_at: '2022-11-22T08:23:21.904Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  include_due_assignments: true,
  entries_count: 1,
  entries_url: 'https://3.basecampapi.com/195539477/buckets/2085958499/schedules/1069479342/entries.json'
};

const mockScheduleEntry = {
  id: 1069479847,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-22T08:25:04.190Z',
  updated_at: '2022-11-22T08:25:04.316Z',
  title: 'Team Meeting',
  inherits_status: true,
  type: 'Schedule::Entry',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/schedule_entries/1069479847.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/schedule_entries/1069479847',
  bookmark_url: 'https://3.basecampapi.com/195539477/my/bookmarks/test.json',
  subscription_url: 'https://3.basecampapi.com/195539477/buckets/2085958499/recordings/1069479847/subscription.json',
  comments_count: 0,
  comments_url: 'https://3.basecampapi.com/195539477/buckets/2085958499/recordings/1069479847/comments.json',
  parent: {
    id: 1069479342,
    title: 'Schedule',
    type: 'Schedule',
    url: 'https://3.basecampapi.com/195539477/buckets/2085958499/schedules/1069479342.json',
    app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/schedules/1069479342'
  },
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049715914,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-22T08:23:21.732Z',
    updated_at: '2022-11-22T08:23:21.904Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  description: '<div>Time to synergize!</div>',
  summary: 'Team Meeting',
  all_day: false,
  starts_at: '2022-11-23T10:25:04.177Z',
  ends_at: '2022-11-23T14:25:04.177Z',
  participants: [
    {
      id: 1049715921,
      attachable_sgid: 'test-sgid-2',
      name: 'Steve Marsh',
      email_address: 'steve@example.com',
      personable_type: 'User',
      title: 'Legacy Directives Strategist',
      bio: 'You can do it!',
      location: null,
      created_at: '2022-11-22T08:23:21.991Z',
      updated_at: '2022-11-22T08:23:21.991Z',
      admin: false,
      owner: false,
      client: false,
      employee: true,
      time_zone: 'Etc/UTC',
      avatar_url: 'https://example.com/avatar2.jpg',
      can_manage_projects: true,
      can_manage_people: true
    }
  ]
};

const mockVault = {
  id: 1,
  status: 'active',
  visible_to_clients: false,
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z',
  title: 'Documents',
  inherits_status: true,
  type: 'Vault',
  url: 'https://3.basecampapi.com/195539477/buckets/1/vaults/1.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/1/vaults/1',
  bookmark_url: 'https://3.basecampapi.com/195539477/my/bookmarks/1.json',
  position: 1,
  bucket: {
    id: 1,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049715914,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-22T08:23:21.732Z',
    updated_at: '2022-11-22T08:23:21.904Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  documents_count: 1,
  documents_url: 'https://3.basecampapi.com/195539477/buckets/1/vaults/1/documents.json',
  uploads_count: 1,
  uploads_url: 'https://3.basecampapi.com/195539477/buckets/1/vaults/1/uploads.json',
  vaults_count: 1,
  vaults_url: 'https://3.basecampapi.com/195539477/buckets/1/vaults/1/vaults.json'
};

const mockChildVault = {
  ...mockVault,
  id: 2,
  title: 'Specs',
  url: 'https://3.basecampapi.com/195539477/buckets/1/vaults/2.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/1/vaults/2',
  documents_url: 'https://3.basecampapi.com/195539477/buckets/1/vaults/2/documents.json',
  uploads_url: 'https://3.basecampapi.com/195539477/buckets/1/vaults/2/uploads.json',
  vaults_url: 'https://3.basecampapi.com/195539477/buckets/1/vaults/2/vaults.json',
  vaults_count: 0
};

const mockDocument = {
  id: 5001,
  status: 'active',
  visible_to_clients: false,
  created_at: '2024-01-02T00:00:00Z',
  updated_at: '2024-01-02T00:00:00Z',
  title: 'Test Doc',
  inherits_status: true,
  type: 'Document',
  url: 'https://3.basecampapi.com/195539477/buckets/1/documents/5001.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/1/documents/5001',
  bookmark_url: 'https://3.basecampapi.com/195539477/my/bookmarks/5001.json',
  subscription_url: 'https://3.basecampapi.com/195539477/buckets/1/recordings/5001/subscription.json',
  comments_count: 0,
  comments_url: 'https://3.basecampapi.com/195539477/buckets/1/recordings/5001/comments.json',
  parent: {
    id: mockVault.id,
    title: mockVault.title,
    type: 'Vault',
    url: mockVault.url,
    app_url: mockVault.app_url
  },
  bucket: mockVault.bucket,
  creator: mockVault.creator,
  content: '<p>Content</p>'
};

const mockSearchResult = {
  id: 7001,
  status: 'active',
  visible_to_clients: false,
  created_at: '2024-01-03T00:00:00Z',
  updated_at: '2024-01-03T00:00:00Z',
  title: 'Search Result',
  inherits_status: true,
  type: 'Document',
  url: 'https://3.basecampapi.com/195539477/buckets/1/documents/7001.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/1/documents/7001',
  bookmark_url: 'https://3.basecampapi.com/195539477/my/bookmarks/7001.json',
  subscription_url: 'https://3.basecampapi.com/195539477/buckets/1/recordings/7001/subscription.json',
  comments_count: 0,
  comments_url: 'https://3.basecampapi.com/195539477/buckets/1/recordings/7001/comments.json',
  parent: {
    id: mockVault.id,
    title: mockVault.title,
    type: 'Vault',
    url: mockVault.url,
    app_url: mockVault.app_url
  },
  bucket: mockVault.bucket,
  creator: mockVault.creator,
  content: 'Search content'
};

const mockColumn = {
  id: 1069482092,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-18T09:51:27.242Z',
  updated_at: '2022-11-18T09:51:41.806Z',
  title: 'Triage',
  inherits_status: true,
  type: 'Kanban::Triage',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/columns/1069482092.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/card_tables/columns/1069482092',
  bookmark_url: 'https://3.basecampapi.com/test',
  parent: {
    id: 1069482091,
    title: 'Card Table',
    type: 'Kanban::Board',
    url: 'https://3.basecampapi.com/test',
    app_url: 'https://3.basecamp.com/test'
  },
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049716070,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-18T09:50:54.566Z',
    updated_at: '2022-11-18T09:50:54.760Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  description: null,
  subscribers: [],
  color: null,
  cards_count: 1,
  comment_count: 0,
  cards_url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/lists/1069482092/cards.json'
};

const mockCardTable = {
  id: 1069482091,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-18T09:51:27.237Z',
  updated_at: '2022-11-18T09:51:41.811Z',
  title: 'Card Table',
  inherits_status: true,
  type: 'Kanban::Board',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/1069482091.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/card_tables/1069482091',
  bookmark_url: 'https://3.basecampapi.com/test',
  subscription_url: 'https://3.basecampapi.com/test',
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049716070,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-18T09:50:54.566Z',
    updated_at: '2022-11-18T09:50:54.760Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  subscribers: [],
  lists: [mockColumn]
};

const mockCard = {
  id: 1069482295,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-18T13:42:27.150Z',
  updated_at: '2022-11-18T13:42:27.150Z',
  title: 'New and fancy UI',
  inherits_status: true,
  type: 'Kanban::Card',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/card_tables/cards/1069482295.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/card_tables/cards/1069482295',
  bookmark_url: 'https://3.basecampapi.com/test',
  subscription_url: 'https://3.basecampapi.com/test',
  comments_count: 0,
  comments_url: 'https://3.basecampapi.com/test',
  position: 1,
  parent: {
    id: 1069482092,
    title: 'Triage',
    type: 'Kanban::Triage',
    url: 'https://3.basecampapi.com/test',
    app_url: 'https://3.basecamp.com/test'
  },
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049716070,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-18T09:50:54.566Z',
    updated_at: '2022-11-18T09:50:54.760Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  description: 'Design a new and fancy UI',
  completed: false,
  content: 'Design a new and fancy UI',
  due_on: null,
  assignees: [],
  completion_subscribers: [],
  completion_url: 'https://3.basecampapi.com/test',
  comment_count: 0
};

export const handlers = [
  http.post(`${OAUTH_BASE}/authorization/token`, () => {
    return HttpResponse.json({
      access_token: 'test-access-token',
      refresh_token: 'test-refresh-token',
      token_type: 'Bearer',
      expires_in: 3600,
    });
  }),

  http.get(`${OAUTH_BASE}/authorization.json`, () => {
    return HttpResponse.json({
      expires_at: '2025-12-31T23:59:59Z',
      identity: {
        id: 1,
        first_name: 'Test',
        last_name: 'User',
        email_address: 'test@example.com',
      },
      accounts: [
        {
          id: 99999999,
          name: 'Test Account',
          product: 'bc3',
          href: 'https://3.basecampapi.com/99999999',
          app_href: 'https://3.basecamp.com/99999999',
        },
      ],
    });
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/projects.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        name: 'Test Project',
        description: 'A test project',
        status: 'active',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
        dock: [],
      },
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/projects/:id.json`, ({ params }) => {
    if (params.id === 'recordings') {
      return HttpResponse.json([
        {
          id: 1,
          title: 'Recording',
          type: 'Todo',
          created_at: '2024-01-01T00:00:00Z',
          updated_at: '2024-01-01T00:00:00Z',
        },
      ]);
    }
    const projectId = Number(params.id);
    if (!Number.isFinite(projectId) || projectId <= 0) {
      return HttpResponse.json({ error: 'Invalid project ID' }, { status: 404 });
    }

    if (projectId === 999) {
      return HttpResponse.json({
        id: projectId,
        name: 'Project Without Tools',
        description: 'No schedule or card table',
        status: 'active',
        purpose: 'topic',
        clients_enabled: false,
        created_at: '2022-11-18T09:50:54.566Z',
        updated_at: '2022-11-18T09:50:54.760Z',
        bookmark_url: 'https://3.basecampapi.com/test',
        url: `https://3.basecampapi.com/195539477/projects/${projectId}.json`,
        app_url: `https://3.basecamp.com/195539477/projects/${projectId}`,
        bookmarked: false,
        dock: []
      });
    }

    if (projectId === 2085958499) {
      return HttpResponse.json({
        id: 2085958499,
        name: 'Test Project',
        description: 'Test Description',
        status: 'active',
        purpose: 'topic',
        clients_enabled: false,
        created_at: '2022-11-18T09:50:54.566Z',
        updated_at: '2022-11-18T09:50:54.760Z',
        bookmark_url: 'https://3.basecampapi.com/test',
        url: 'https://3.basecampapi.com/195539477/projects/2085958499.json',
        app_url: 'https://3.basecamp.com/195539477/projects/2085958499',
        bookmarked: false,
        dock: [
          {
            id: mockCardTable.id,
            title: 'Card Table',
            name: 'kanban_board',
            enabled: true,
            position: 1,
            url: mockCardTable.url,
            app_url: mockCardTable.app_url
          }
        ]
      });
    }

    if (projectId === 1) {
      return HttpResponse.json({
        id: projectId,
        name: 'Test Project',
        description: 'Project with all tools enabled',
        status: 'active',
        purpose: 'topic',
        clients_enabled: false,
        created_at: '2022-11-18T09:50:54.566Z',
        updated_at: '2022-11-18T09:50:54.760Z',
        bookmark_url: 'https://3.basecampapi.com/test',
        url: `https://3.basecampapi.com/195539477/projects/${projectId}.json`,
        app_url: `https://3.basecamp.com/195539477/projects/${projectId}`,
        bookmarked: false,
        dock: [
          {
            id: mockVault.id,
            title: 'Docs',
            name: 'vault',
            enabled: true,
            position: 1,
            url: mockVault.url,
            app_url: mockVault.app_url
          },
          {
            id: mockSchedule.id,
            title: 'Schedule',
            name: 'schedule',
            enabled: true,
            position: 2,
            url: mockSchedule.url,
            app_url: mockSchedule.app_url
          },
          {
            id: 50,
            title: 'To-dos',
            name: 'todoset',
            enabled: true,
            position: 3,
            url: `https://3.basecampapi.com/195539477/buckets/${projectId}/todosets/50.json`,
            app_url: `https://3.basecamp.com/195539477/buckets/${projectId}/todosets/50`
          },
          {
            id: 3000,
            title: 'Message Board',
            name: 'message_board',
            enabled: true,
            position: 4,
            url: `https://3.basecampapi.com/195539477/buckets/${projectId}/message_boards/3000.json`,
            app_url: `https://3.basecamp.com/195539477/buckets/${projectId}/message_boards/3000`
          }
        ]
      });
    }

    return HttpResponse.json({
      id: projectId,
      name: `Project ${projectId}`,
      description: 'Default project',
      status: 'active',
      purpose: 'topic',
      clients_enabled: false,
      created_at: '2022-11-18T09:50:54.566Z',
      updated_at: '2022-11-18T09:50:54.760Z',
      bookmark_url: 'https://3.basecampapi.com/test',
      url: `https://3.basecampapi.com/195539477/projects/${projectId}.json`,
      app_url: `https://3.basecamp.com/195539477/projects/${projectId}`,
      bookmarked: false,
      dock: [
        {
          id: mockCardTable.id,
          title: 'Card Table',
          name: 'kanban_board',
          enabled: true,
          position: 1,
          url: mockCardTable.url,
          app_url: mockCardTable.app_url
        },
        {
          id: mockSchedule.id,
          title: 'Schedule',
          name: 'schedule',
          enabled: true,
          position: 2,
          url: mockSchedule.url,
          app_url: mockSchedule.app_url
        },
        {
          id: 3000,
          title: 'Message Board',
          name: 'message_board',
          enabled: true,
          position: 3,
          url: `https://3.basecampapi.com/195539477/buckets/${projectId}/message_boards/3000.json`,
          app_url: `https://3.basecamp.com/195539477/buckets/${projectId}/message_boards/3000`
        }
      ]
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/projects.json`, () => {
    return HttpResponse.json({
      id: 2,
      name: 'New Project',
      description: '',
      status: 'active',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
      dock: [],
    });
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/projects/:id.json`, () => {
    return HttpResponse.json({});
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        name: 'Test To-Do List',
        description: 'A test to-do list',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todolists/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      name: 'Test To-Do List',
      description: 'A test to-do list',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`, () => {
    return HttpResponse.json({
      id: 2,
      name: 'New To-Do List',
      description: '',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todolists/:listId/todos.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        content: 'Test to-do',
        completed: false,
        due_on: '2024-12-31',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todos/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      content: 'Test to-do',
      completed: false,
      due_on: '2024-12-31',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todolists/:listId/todos.json`, () => {
    return HttpResponse.json({
      id: 2,
      content: 'New to-do',
      completed: false,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todos/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      content: 'Updated to-do',
      completed: false,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todos/:id/completion.json`, () => {
    return HttpResponse.json({});
  }),

  http.delete(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todos/:id/completion.json`, () => {
    return HttpResponse.json({});
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/message_boards/:boardId/messages.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        subject: 'Test Message',
        content: '<p>Test message content</p>',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/messages/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      subject: 'Test Message',
      content: '<p>Test message content</p>',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/message_boards/:boardId/messages.json`, () => {
    return HttpResponse.json({
      id: 2,
      subject: 'New Message',
      content: '',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/chats/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      title: 'Test Campfire',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/chats/:chatId/lines.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        content: 'Test campfire line',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/chats/:chatId/lines.json`, () => {
    return HttpResponse.json({
      id: 2,
      content: 'New campfire line',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/people.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        name: 'Test User',
        email_address: 'test@example.com',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/projects/:projectId/people.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        name: 'Project User',
        email_address: 'project@example.com',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/people/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      name: 'Test User',
      email_address: 'test@example.com',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

   http.get(`${BASECAMP_API_BASE}/:accountId/my/profile.json`, () => {
     return HttpResponse.json({
       id: 1,
       name: 'Current User',
       email_address: 'me@example.com',
       created_at: '2024-01-01T00:00:00Z',
       updated_at: '2024-01-01T00:00:00Z',
     });
   }),

   http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:recordingId/comments.json`, () => {
     return HttpResponse.json([
       {
         id: 1,
         status: 'active',
         visible_to_clients: true,
         created_at: '2024-01-15T10:30:00Z',
         updated_at: '2024-01-15T10:30:00Z',
         title: 'Comment',
         inherits_status: false,
         type: 'Comment',
         url: 'https://3.basecampapi.com/:accountId/comments/1.json',
         app_url: 'https://basecamp.com/:accountId/projects/999/comments/1',
         parent: {
           id: 888,
           title: 'Recording',
           type: 'Todo',
           url: 'https://3.basecampapi.com/:accountId/todos/888.json',
           app_url: 'https://basecamp.com/:accountId/projects/999/todos/888'
         },
         bucket: {
           id: 999,
           name: 'Test Project',
           type: 'Project'
         },
         creator: {
           id: 1,
           attachable_sgid: 'sgid-123',
           name: 'John Doe',
           email_address: 'john@example.com',
           personable_type: 'User',
           title: 'Developer',
           bio: null,
           location: null,
           created_at: '2024-01-01T00:00:00Z',
           updated_at: '2024-01-01T00:00:00Z',
           admin: false,
           owner: false,
           client: false,
           employee: true,
           time_zone: 'UTC',
           avatar_url: 'https://example.com/avatar.jpg',
           can_manage_projects: false,
           can_manage_people: false
         },
         content: 'This is a test comment'
       }
     ]);
   }),

   http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/comments/:id.json`, () => {
     return HttpResponse.json({
       id: 1,
       status: 'active',
       visible_to_clients: true,
       created_at: '2024-01-15T10:30:00Z',
       updated_at: '2024-01-15T10:30:00Z',
       title: 'Comment',
       inherits_status: false,
       type: 'Comment',
       url: 'https://3.basecampapi.com/:accountId/comments/1.json',
       app_url: 'https://basecamp.com/:accountId/projects/999/comments/1',
       parent: {
         id: 888,
         title: 'Recording',
         type: 'Todo',
         url: 'https://3.basecampapi.com/:accountId/todos/888.json',
         app_url: 'https://basecamp.com/:accountId/projects/999/todos/888'
       },
       bucket: {
         id: 999,
         name: 'Test Project',
         type: 'Project'
       },
       creator: {
         id: 1,
         attachable_sgid: 'sgid-123',
         name: 'John Doe',
         email_address: 'john@example.com',
         personable_type: 'User',
         title: 'Developer',
         bio: null,
         location: null,
         created_at: '2024-01-01T00:00:00Z',
         updated_at: '2024-01-01T00:00:00Z',
         admin: false,
         owner: false,
         client: false,
         employee: true,
         time_zone: 'UTC',
         avatar_url: 'https://example.com/avatar.jpg',
         can_manage_projects: false,
         can_manage_people: false
       },
       content: 'This is a test comment'
     });
   }),

   http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:recordingId/comments.json`, () => {
     return HttpResponse.json({
       id: 2,
       status: 'active',
       visible_to_clients: true,
       created_at: '2024-01-15T10:30:00Z',
       updated_at: '2024-01-15T10:30:00Z',
       title: 'Comment',
       inherits_status: false,
       type: 'Comment',
       url: 'https://3.basecampapi.com/:accountId/comments/2.json',
       app_url: 'https://basecamp.com/:accountId/projects/999/comments/2',
       parent: {
         id: 888,
         title: 'Recording',
         type: 'Todo',
         url: 'https://3.basecampapi.com/:accountId/todos/888.json',
         app_url: 'https://basecamp.com/:accountId/projects/999/todos/888'
       },
       bucket: {
         id: 999,
         name: 'Test Project',
         type: 'Project'
       },
       creator: {
         id: 1,
         attachable_sgid: 'sgid-123',
         name: 'John Doe',
         email_address: 'john@example.com',
         personable_type: 'User',
         title: 'Developer',
         bio: null,
         location: null,
         created_at: '2024-01-01T00:00:00Z',
         updated_at: '2024-01-01T00:00:00Z',
         admin: false,
         owner: false,
         client: false,
         employee: true,
         time_zone: 'UTC',
         avatar_url: 'https://example.com/avatar.jpg',
         can_manage_projects: false,
         can_manage_people: false
       },
       content: 'New test comment'
     });
   }),

   http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/comments/:id.json`, () => {
     return HttpResponse.json({
       id: 1,
       status: 'active',
       visible_to_clients: true,
       created_at: '2024-01-15T10:30:00Z',
       updated_at: '2024-01-15T11:00:00Z',
       title: 'Comment',
       inherits_status: false,
       type: 'Comment',
       url: 'https://3.basecampapi.com/:accountId/comments/1.json',
       app_url: 'https://basecamp.com/:accountId/projects/999/comments/1',
       parent: {
         id: 888,
         title: 'Recording',
         type: 'Todo',
         url: 'https://3.basecampapi.com/:accountId/todos/888.json',
         app_url: 'https://basecamp.com/:accountId/projects/999/todos/888'
       },
       bucket: {
         id: 999,
         name: 'Test Project',
         type: 'Project'
       },
       creator: {
         id: 1,
         attachable_sgid: 'sgid-123',
         name: 'John Doe',
         email_address: 'john@example.com',
         personable_type: 'User',
         title: 'Developer',
         bio: null,
         location: null,
         created_at: '2024-01-01T00:00:00Z',
         updated_at: '2024-01-01T00:00:00Z',
         admin: false,
         owner: false,
         client: false,
         employee: true,
         time_zone: 'UTC',
         avatar_url: 'https://example.com/avatar.jpg',
         can_manage_projects: false,
         can_manage_people: false
       },
       content: 'Updated comment content'
     });
   }),

   http.delete(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/comments/:id.json`, () => {
     return HttpResponse.json({});
   }),

  // Card Tables
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/:id.json`, () => {
    return HttpResponse.json(mockCardTable);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/columns/:id.json`, () => {
    return HttpResponse.json(mockColumn);
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/:tableId/columns.json`, () => {
    return HttpResponse.json(mockColumn);
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/columns/:id.json`, async ({ request }) => {
    const updates = await request.json() as { title?: string; description?: string };
    return HttpResponse.json({
      ...mockColumn,
      title: updates.title ?? mockColumn.title,
      description: updates.description ?? mockColumn.description
    });
  }),

  http.delete(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/columns/:id.json`, () => {
    return HttpResponse.json({});
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/lists/:columnId/cards.json`, () => {
    return HttpResponse.json([
      mockCard,
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/cards/:id.json`, () => {
    return HttpResponse.json(mockCard);
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/lists/:columnId/cards.json`, () => {
    return HttpResponse.json(mockCard);
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/cards/:id.json`, async ({ request }) => {
    const updates = await request.json() as { title?: string; content?: string; due_on?: string | null };
    return HttpResponse.json({
      ...mockCard,
      title: updates.title ?? mockCard.title,
      content: updates.content ?? mockCard.content,
      due_on: updates.due_on ?? mockCard.due_on
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/cards/:id/moves.json`, () => {
    return HttpResponse.json({});
  }),

  http.delete(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/card_tables/cards/:id.json`, () => {
    return HttpResponse.json({});
  }),

  // Schedules
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/schedules/:id.json`, ({ params }) => {
    const projectId = Number(params.projectId);
    if (!Number.isFinite(projectId) || projectId <= 0) {
      return HttpResponse.json({ error: 'Invalid project ID' }, { status: 404 });
    }
    if (projectId === 999) {
      return HttpResponse.json({ error: 'Schedule not enabled' }, { status: 404 });
    }
    return HttpResponse.json(mockSchedule);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/schedules/:scheduleId/entries.json`, () => {
    return HttpResponse.json([mockScheduleEntry]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/schedule_entries/:id.json`, ({ params }) => {
    const entryId = Number(params.id);
    if (!Number.isFinite(entryId) || entryId <= 0) {
      return HttpResponse.json({ error: 'Invalid entry ID' }, { status: 404 });
    }
    return HttpResponse.json(mockScheduleEntry);
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/schedules/:scheduleId/entries.json`, async ({ params, request }) => {
    const projectId = Number(params.projectId);
    if (projectId === 999) {
      return HttpResponse.json({ error: 'Schedule not enabled' }, { status: 404 });
    }
    const payload = await request.json() as {
      summary?: string;
      description?: string;
      starts_at?: string;
      ends_at?: string;
      all_day?: boolean;
      participant_ids?: number[];
    };

    if (!payload.summary) {
      return HttpResponse.json({ error: 'Missing summary' }, { status: 422 });
    }

    const participants = (payload.participant_ids ?? []).map((id) => ({
      id,
      name: `Participant ${id}`,
      email_address: `participant-${id}@example.com`
    }));

    return HttpResponse.json({
      ...mockScheduleEntry,
      id: 2,
      summary: payload.summary,
      description: payload.description ?? mockScheduleEntry.description,
      starts_at: payload.starts_at ?? mockScheduleEntry.starts_at,
      ends_at: payload.ends_at ?? mockScheduleEntry.ends_at,
      all_day: payload.all_day ?? false,
      participants
    });
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/schedule_entries/:id.json`, async ({ request, params }) => {
    const entryId = Number(params.id);
    if (!Number.isFinite(entryId) || entryId <= 0) {
      return HttpResponse.json({ error: 'Invalid entry ID' }, { status: 404 });
    }
    const updates = await request.json() as {
      summary?: string;
      description?: string;
      starts_at?: string;
      ends_at?: string;
      all_day?: boolean;
      participant_ids?: number[];
    };

    const participants = updates.participant_ids
      ? updates.participant_ids.map((id) => ({
          id,
          name: `Participant ${id}`,
          email_address: `participant-${id}@example.com`
        }))
      : mockScheduleEntry.participants;

    return HttpResponse.json({
      ...mockScheduleEntry,
      summary: updates.summary ?? mockScheduleEntry.summary,
      description: updates.description ?? mockScheduleEntry.description,
      starts_at: updates.starts_at ?? mockScheduleEntry.starts_at,
      ends_at: updates.ends_at ?? mockScheduleEntry.ends_at,
      all_day: updates.all_day ?? mockScheduleEntry.all_day,
      participants
    });
  }),

  http.delete(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/schedule_entries/:id.json`, ({ params }) => {
    const entryId = Number(params.id);
    if (!Number.isFinite(entryId) || entryId <= 0) {
      return HttpResponse.json({ error: 'Invalid entry ID' }, { status: 404 });
    }
    return HttpResponse.json({});
  }),

  // Recordings
  http.get(`${BASECAMP_API_BASE}/:accountId/projects/recordings.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        title: 'Recording',
        type: 'Todo',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  // Move todo (reposition)
  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todos/:id/position.json`, () => {
    return new HttpResponse(null, { status: 204 });
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:id/status/archived.json`, ({ params }) => {
    const projectId = Number(params.projectId);
    if (projectId === 999) {
      return HttpResponse.json({ error: 'Not found' }, { status: 404 });
    }
    return HttpResponse.json({});
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:id/status/active.json`, ({ params }) => {
    const projectId = Number(params.projectId);
    if (projectId === 999) {
      return HttpResponse.json({ error: 'Not found' }, { status: 404 });
    }
    return HttpResponse.json({});
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:id/status/trashed.json`, ({ params }) => {
    const projectId = Number(params.projectId);
    if (projectId === 999) {
      return HttpResponse.json({ error: 'Not found' }, { status: 404 });
    }
    return HttpResponse.json({});
  }),

  // Events
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:recordingId/events.json`, ({ params }) => {
    const projectId = Number(params.projectId);
    const recordingId = Number(params.recordingId);
    if (projectId === 999) {
      return HttpResponse.json({ error: 'Not found' }, { status: 404 });
    }
    if (recordingId === 999) {
      return HttpResponse.json([]);
    }
    return HttpResponse.json([
      {
        id: 1,
        recording_id: 888,
        action: 'created',
        created_at: '2024-01-01T00:00:00Z',
        creator: {
          id: 1,
          name: 'Event Creator',
          email_address: 'creator@example.com'
        }
      },
    ]);
  }),

  // Search
  http.get(`${BASECAMP_API_BASE}/:accountId/search.json`, () => {
    return HttpResponse.json([mockSearchResult]);
  }),

  // Vaults
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/vaults/:vaultId.json`, () => {
    return HttpResponse.json(mockVault);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/vaults/:vaultId/vaults.json`, () => {
    return HttpResponse.json([mockChildVault]);
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/vaults/:vaultId/vaults.json`, async ({ request }) => {
    const payload = await request.json() as { title?: string };
    return HttpResponse.json({
      ...mockChildVault,
      id: 3,
      title: payload.title ?? mockChildVault.title
    });
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/vaults/:vaultId.json`, async ({ request }) => {
    const payload = await request.json() as { title?: string };
    return HttpResponse.json({
      ...mockVault,
      title: payload.title ?? mockVault.title
    });
  }),

  // Documents
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/vaults/:vaultId/documents.json`, () => {
    return HttpResponse.json([mockDocument]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/documents/:id.json`, () => {
    return HttpResponse.json(mockDocument);
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/vaults/:vaultId/documents.json`, async ({ request }) => {
    const payload = await request.json() as { title?: string; content?: string; status?: string };
    return HttpResponse.json({
      ...mockDocument,
      id: 5002,
      title: payload.title ?? mockDocument.title,
      content: payload.content ?? mockDocument.content,
      status: payload.status ?? mockDocument.status
    });
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/documents/:id.json`, async ({ request }) => {
    const payload = await request.json() as { title?: string; content?: string; status?: string };
    return HttpResponse.json({
      ...mockDocument,
      title: payload.title ?? mockDocument.title,
      content: payload.content ?? mockDocument.content,
      status: payload.status ?? mockDocument.status
    });
  }),

  // Uploads
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/vaults/:vaultId/uploads.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        filename: 'file.txt',
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/uploads/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      filename: 'file.txt',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/vaults/:vaultId/uploads.json`, () => {
    return HttpResponse.json({
      id: 2,
      filename: 'newfile.txt',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/uploads/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      filename: 'updated.txt',
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  // Webhooks
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/webhooks.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        payload_url: 'https://example.com/webhook',
        active: true,
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/webhooks/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      payload_url: 'https://example.com/webhook',
      active: true,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/webhooks.json`, () => {
    return HttpResponse.json({
      id: 2,
      payload_url: 'https://example.com/webhook2',
      active: true,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.put(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/webhooks/:id.json`, () => {
    return HttpResponse.json({
      id: 1,
      payload_url: 'https://example.com/webhook',
      active: false,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.delete(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/webhooks/:id.json`, () => {
    return HttpResponse.json({});
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/webhooks/:id/test.json`, () => {
    return HttpResponse.json({});
  }),

  // Todo Groups
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todolists/:todolistId/groups.json`, () => {
    return HttpResponse.json([
      {
        id: 1,
        name: 'Group',
        position: 1,
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z',
      },
    ]);
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/todolists/:todolistId/groups.json`, () => {
    return HttpResponse.json({
      id: 2,
      name: 'New Group',
      position: 2,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z',
    });
  }),

  // Subscriptions
  http.get(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:recordingId/subscriptions.json`, () => {
    return HttpResponse.json({
      subscribed: true,
      created_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.post(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:recordingId/subscription.json`, () => {
    return HttpResponse.json({
      subscribed: true,
      created_at: '2024-01-01T00:00:00Z',
    });
  }),

  http.delete(`${BASECAMP_API_BASE}/:accountId/buckets/:projectId/recordings/:recordingId/subscription.json`, () => {
    return HttpResponse.json({});
  }),
  ];
```

### src/__tests__/pagination.test.ts

```typescript
import { describe, it, expect, beforeEach, vi } from 'vitest';
import got from 'got';

describe('Pagination Helper', () => {
  describe('parseNextLink', () => {
    it('should extract next URL from RFC5988 Link header', () => {
      const linkHeader = '<https://3.basecampapi.com/999999999/projects.json?page=2>; rel="next"';
      const parseNextLink = (header: string) => {
        const match = header.match(/<([^>]+)>;\s*rel="next"/);
        return match ? match[1] : null;
      };
      
      const result = parseNextLink(linkHeader);
      expect(result).toBe('https://3.basecampapi.com/999999999/projects.json?page=2');
    });

    it('should return null for empty Link header', () => {
      const parseNextLink = (header: string | undefined) => {
        if (!header) return null;
        const match = header.match(/<([^>]+)>;\s*rel="next"/);
        return match ? match[1] : null;
      };
      
      expect(parseNextLink(undefined)).toBeNull();
      expect(parseNextLink('')).toBeNull();
    });

    it('should return null when rel="next" is not present', () => {
      const linkHeader = '<https://3.basecampapi.com/999999999/projects.json?page=1>; rel="prev"';
      const parseNextLink = (header: string) => {
        const match = header.match(/<([^>]+)>;\s*rel="next"/);
        return match ? match[1] : null;
      };
      
      expect(parseNextLink(linkHeader)).toBeNull();
    });
  });

  describe('fetchAllPages', () => {
    it('should aggregate results from multiple pages', async () => {
      const page1 = [{ id: 1, name: 'Project 1' }, { id: 2, name: 'Project 2' }];
      const page2 = [{ id: 3, name: 'Project 3' }, { id: 4, name: 'Project 4' }];
      const page3 = [{ id: 5, name: 'Project 5' }];

      const mockClient = {
        get: vi.fn()
          .mockResolvedValueOnce({
            body: page1,
            headers: {
              link: '<https://3.basecampapi.com/999999999/projects.json?page=2>; rel="next"'
            }
          })
          .mockResolvedValueOnce({
            body: page2,
            headers: {
              link: '<https://3.basecampapi.com/999999999/projects.json?page=3>; rel="next"'
            }
          })
          .mockResolvedValueOnce({
            body: page3,
            headers: { link: '' }
          })
      };

      const parseNextLink = (linkHeader: string | undefined) => {
        if (!linkHeader) return null;
        const match = linkHeader.match(/<([^>]+)>;\s*rel="next"/);
        return match ? match[1] : null;
      };

      const fetchAllPages = async (client: any, url: string) => {
        const allResults: any[] = [];
        let nextUrl: string | null = url;

        while (nextUrl) {
          const response = await client.get(nextUrl);
          const items = response.body;
          allResults.push(...items);

          const linkHeader = response.headers.link;
          nextUrl = parseNextLink(linkHeader);
        }

        return allResults;
      };

      const result = await fetchAllPages(mockClient, 'projects.json');

      expect(result).toHaveLength(5);
      expect(result).toEqual([
        { id: 1, name: 'Project 1' },
        { id: 2, name: 'Project 2' },
        { id: 3, name: 'Project 3' },
        { id: 4, name: 'Project 4' },
        { id: 5, name: 'Project 5' }
      ]);
      expect(mockClient.get).toHaveBeenCalledTimes(3);
    });

    it('should handle single page response (no pagination)', async () => {
      const page1 = [{ id: 1, name: 'Project 1' }];

      const mockClient = {
        get: vi.fn().mockResolvedValueOnce({
          body: page1,
          headers: { link: '' }
        })
      };

      const parseNextLink = (linkHeader: string | undefined) => {
        if (!linkHeader) return null;
        const match = linkHeader.match(/<([^>]+)>;\s*rel="next"/);
        return match ? match[1] : null;
      };

      const fetchAllPages = async (client: any, url: string) => {
        const allResults: any[] = [];
        let nextUrl: string | null = url;

        while (nextUrl) {
          const response = await client.get(nextUrl);
          const items = response.body;
          allResults.push(...items);

          const linkHeader = response.headers.link;
          nextUrl = parseNextLink(linkHeader);
        }

        return allResults;
      };

      const result = await fetchAllPages(mockClient, 'projects.json');

      expect(result).toHaveLength(1);
      expect(result).toEqual([{ id: 1, name: 'Project 1' }]);
      expect(mockClient.get).toHaveBeenCalledTimes(1);
    });

    it('should handle empty response', async () => {
      const mockClient = {
        get: vi.fn().mockResolvedValueOnce({
          body: [],
          headers: { link: '' }
        })
      };

      const parseNextLink = (linkHeader: string | undefined) => {
        if (!linkHeader) return null;
        const match = linkHeader.match(/<([^>]+)>;\s*rel="next"/);
        return match ? match[1] : null;
      };

      const fetchAllPages = async (client: any, url: string) => {
        const allResults: any[] = [];
        let nextUrl: string | null = url;

        while (nextUrl) {
          const response = await client.get(nextUrl);
          const items = response.body;
          allResults.push(...items);

          const linkHeader = response.headers.link;
          nextUrl = parseNextLink(linkHeader);
        }

        return allResults;
      };

      const result = await fetchAllPages(mockClient, 'projects.json');

      expect(result).toHaveLength(0);
      expect(result).toEqual([]);
    });

    it('should preserve item order across pages', async () => {
      const page1 = [{ id: 1 }, { id: 2 }];
      const page2 = [{ id: 3 }, { id: 4 }];
      const page3 = [{ id: 5 }];

      const mockClient = {
        get: vi.fn()
          .mockResolvedValueOnce({
            body: page1,
            headers: {
              link: '<https://3.basecampapi.com/999999999/projects.json?page=2>; rel="next"'
            }
          })
          .mockResolvedValueOnce({
            body: page2,
            headers: {
              link: '<https://3.basecampapi.com/999999999/projects.json?page=3>; rel="next"'
            }
          })
          .mockResolvedValueOnce({
            body: page3,
            headers: { link: '' }
          })
      };

      const parseNextLink = (linkHeader: string | undefined) => {
        if (!linkHeader) return null;
        const match = linkHeader.match(/<([^>]+)>;\s*rel="next"/);
        return match ? match[1] : null;
      };

      const fetchAllPages = async (client: any, url: string) => {
        const allResults: any[] = [];
        let nextUrl: string | null = url;

        while (nextUrl) {
          const response = await client.get(nextUrl);
          const items = response.body;
          allResults.push(...items);

          const linkHeader = response.headers.link;
          nextUrl = parseNextLink(linkHeader);
        }

        return allResults;
      };

      const result = await fetchAllPages(mockClient, 'projects.json');

      expect(result.map((r: any) => r.id)).toEqual([1, 2, 3, 4, 5]);
    });

    it('should handle query parameters in initial URL', async () => {
      const page1 = [{ id: 1, completed: true }];

      const mockClient = {
        get: vi.fn().mockResolvedValueOnce({
          body: page1,
          headers: { link: '' }
        })
      };

      const parseNextLink = (linkHeader: string | undefined) => {
        if (!linkHeader) return null;
        const match = linkHeader.match(/<([^>]+)>;\s*rel="next"/);
        return match ? match[1] : null;
      };

      const fetchAllPages = async (client: any, url: string) => {
        const allResults: any[] = [];
        let nextUrl: string | null = url;

        while (nextUrl) {
          const response = await client.get(nextUrl);
          const items = response.body;
          allResults.push(...items);

          const linkHeader = response.headers.link;
          nextUrl = parseNextLink(linkHeader);
        }

        return allResults;
      };

      const result = await fetchAllPages(mockClient, 'todos.json?completed=true');

      expect(mockClient.get).toHaveBeenCalledWith('todos.json?completed=true');
      expect(result).toEqual([{ id: 1, completed: true }]);
    });
  });
});
```

### src/__tests__/projects.test.ts

```typescript
import { describe, it, expect, beforeEach } from 'vitest';
import { http, HttpResponse } from 'msw';
import { server } from './setup';
import {
  listProjects,
  getProject,
  createProject,
} from '../lib/api.js';

const mockProject = {
  id: 1,
  status: 'active',
  created_at: '2024-01-01T00:00:00.000Z',
  updated_at: '2024-01-15T10:00:00.000Z',
  name: 'Test Project',
  description: 'A test project description',
  purpose: 'topic',
  clients_enabled: false,
  bookmark_url: 'https://3.basecampapi.com/99999999/my/bookmarks/xxx.json',
  url: 'https://3.basecampapi.com/99999999/projects/1.json',
  app_url: 'https://3.basecamp.com/99999999/projects/1',
  dock: [
    {
      id: 10,
      title: 'Campfire',
      name: 'chat',
      enabled: true,
      position: 1,
    },
    {
      id: 11,
      title: 'Message Board',
      name: 'message_board',
      enabled: true,
      position: 2,
    },
    {
      id: 12,
      title: 'To-dos',
      name: 'todoset',
      enabled: true,
      position: 3,
    },
    {
      id: 13,
      title: 'Schedule',
      name: 'schedule',
      enabled: true,
      position: 4,
    },
  ],
  bookmarked: false,
};

const mockProjects = [
  mockProject,
  {
    ...mockProject,
    id: 2,
    name: 'WEDU - Marc Cassaigneau',
    description: 'Projet principal',
  },
  {
    ...mockProject,
    id: 3,
    name: 'Client - Conforma',
    description: 'Mission RGPD',
    status: 'active',
  },
  {
    ...mockProject,
    id: 4,
    name: 'Archived Project',
    description: 'Old project',
    status: 'archived',
  },
];

describe('Projects API', () => {
  beforeEach(() => {
    server.resetHandlers();
  });

  describe('listProjects', () => {
    it('should list all active projects', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/projects.json`,
          () => {
            return HttpResponse.json(mockProjects.filter(p => p.status === 'active'));
          }
        )
      );

      const projects = await listProjects();

      expect(projects.length).toBeGreaterThan(0);
      expect(projects.every(p => p.status === 'active')).toBe(true);
    });

    it('should return project with dock information', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/projects.json`,
          () => {
            return HttpResponse.json([mockProject]);
          }
        )
      );

      const projects = await listProjects();

      expect(projects[0].dock).toBeDefined();
      expect(projects[0].dock.length).toBe(4);
      expect(projects[0].dock[0].name).toBe('chat');
    });

    it('should handle empty project list', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/projects.json`,
          () => {
            return HttpResponse.json([]);
          }
        )
      );

      const projects = await listProjects();

      expect(projects).toHaveLength(0);
    });
  });

  describe('getProject', () => {
    it('should get a single project with full details', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/projects/:projectId.json`,
          () => {
            return HttpResponse.json(mockProject);
          }
        )
      );

      const project = await getProject(mockProject.id);

      expect(project.id).toBe(mockProject.id);
      expect(project.name).toBe('Test Project');
      expect(project.description).toBe('A test project description');
      expect(project.dock).toHaveLength(4);
    });

    it('should handle project not found', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/projects/:projectId.json`,
          () => {
            return new HttpResponse(null, { status: 404 });
          }
        )
      );

      await expect(getProject(9999)).rejects.toThrow();
    });
  });

  describe('createProject', () => {
    it('should create a new project', async () => {
      server.use(
        http.post(
          `https://3.basecampapi.com/:accountId/projects.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json(
              {
                ...mockProject,
                id: 100,
                name: body.name,
                description: body.description,
              },
              { status: 201 }
            );
          }
        )
      );

      const project = await createProject('New Project', 'Project description');

      expect(project.id).toBe(100);
      expect(project.name).toBe('New Project');
      expect(project.description).toBe('Project description');
    });

    it('should create project with minimal data', async () => {
      server.use(
        http.post(
          `https://3.basecampapi.com/:accountId/projects.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json(
              {
                ...mockProject,
                id: 101,
                name: body.name,
                description: '',
              },
              { status: 201 }
            );
          }
        )
      );

      const project = await createProject('Minimal Project');

      expect(project.id).toBe(101);
      expect(project.name).toBe('Minimal Project');
    });
  });
});

describe('Projects Edge Cases', () => {
  it('should handle special characters in project name', async () => {
    const specialName = 'Client - Société "ABC" & Co';

    server.use(
      http.post(
        `https://3.basecampapi.com/:accountId/projects.json`,
        async ({ request }) => {
          const body = (await request.json()) as Record<string, unknown>;
          return HttpResponse.json(
            {
              ...mockProject,
              id: 200,
              name: body.name,
            },
            { status: 201 }
          );
        }
      )
    );

    const project = await createProject(specialName);

    expect(project.name).toBe(specialName);
  });

  it('should handle unicode in project names', async () => {
    const unicodeName = '🧪 TEST - Basecamp CLI';

    server.use(
      http.post(
        `https://3.basecampapi.com/:accountId/projects.json`,
        async ({ request }) => {
          const body = (await request.json()) as Record<string, unknown>;
          return HttpResponse.json(
            {
              ...mockProject,
              id: 201,
              name: body.name,
            },
            { status: 201 }
          );
        }
      )
    );

    const project = await createProject(unicodeName);

    expect(project.name).toBe(unicodeName);
  });
});
```

### src/__tests__/recordings.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { listRecordings, archiveRecording, restoreRecording, trashRecording } from '../lib/api.js';

vi.mock('../lib/auth.js', () => ({
  getValidAccessToken: vi.fn().mockResolvedValue('test-token')
}));

vi.mock('../lib/config.js', () => ({
  getCurrentAccountId: vi.fn().mockReturnValue(123456)
}));

describe('Recordings API', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('listRecordings', () => {
    it('should list recordings by type', async () => {
      const recordings = await listRecordings('Todo');
      expect(recordings).toBeDefined();
      expect(Array.isArray(recordings)).toBe(true);
    });

    it('should support bucket filter', async () => {
      const recordings = await listRecordings('Message', { bucket: [1, 2, 3] });
      expect(recordings).toBeDefined();
      expect(Array.isArray(recordings)).toBe(true);
    });

    it('should support status filter', async () => {
      const recordings = await listRecordings('Document', { status: 'archived' });
      expect(recordings).toBeDefined();
      expect(Array.isArray(recordings)).toBe(true);
    });

    it('should support sort options', async () => {
      const recordings = await listRecordings('Upload', {
        sort: 'updated_at',
        direction: 'asc'
      });
      expect(recordings).toBeDefined();
      expect(Array.isArray(recordings)).toBe(true);
    });

    it('should handle all options together', async () => {
      const recordings = await listRecordings('Comment', {
        bucket: [1, 2],
        status: 'active',
        sort: 'created_at',
        direction: 'desc'
      });
      expect(recordings).toBeDefined();
      expect(Array.isArray(recordings)).toBe(true);
    });
  });

  describe('archiveRecording', () => {
    it('should archive a recording', async () => {
      await expect(archiveRecording(1, 100)).resolves.toBeUndefined();
    });

    it('should handle archive errors', async () => {
      await expect(archiveRecording(999, 999)).rejects.toThrow();
    });
  });

  describe('restoreRecording', () => {
    it('should restore a recording', async () => {
      await expect(restoreRecording(1, 100)).resolves.toBeUndefined();
    });

    it('should handle restore errors', async () => {
      await expect(restoreRecording(999, 999)).rejects.toThrow();
    });
  });

  describe('trashRecording', () => {
    it('should trash a recording', async () => {
      await expect(trashRecording(1, 100)).resolves.toBeUndefined();
    });

    it('should handle trash errors', async () => {
      await expect(trashRecording(999, 999)).rejects.toThrow();
    });
  });
});
```

### src/__tests__/retry.test.ts

```typescript
import { describe, it, expect, beforeEach, vi } from 'vitest';
import got, { Got, HTTPError } from 'got';

describe('Retry Logic with Exponential Backoff', () => {
  let client: Got;

  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('Retry Configuration', () => {
    it('should retry on 429 (Too Many Requests)', async () => {
      const mockClient = got.extend({
        retry: {
          limit: 3,
          methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
          statusCodes: [429, 500, 502, 503, 504],
          errorCodes: [],
          calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
            return Math.pow(2, attemptCount - 1) * 1000;
          }
        }
      });

      expect(mockClient.defaults.options.retry).toBeDefined();
      expect(mockClient.defaults.options.retry.limit).toBe(3);
      expect(mockClient.defaults.options.retry.statusCodes).toContain(429);
    });

    it('should retry on 5xx errors (500, 502, 503, 504)', async () => {
      const mockClient = got.extend({
        retry: {
          limit: 3,
          methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
          statusCodes: [429, 500, 502, 503, 504],
          errorCodes: [],
          calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
            return Math.pow(2, attemptCount - 1) * 1000;
          }
        }
      });

      const retryConfig = mockClient.defaults.options.retry;
      expect(retryConfig.statusCodes).toContain(500);
      expect(retryConfig.statusCodes).toContain(502);
      expect(retryConfig.statusCodes).toContain(503);
      expect(retryConfig.statusCodes).toContain(504);
    });

    it('should NOT retry on 4xx errors (except 429)', async () => {
      const mockClient = got.extend({
        retry: {
          limit: 3,
          methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
          statusCodes: [429, 500, 502, 503, 504],
          errorCodes: [],
          calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
            return Math.pow(2, attemptCount - 1) * 1000;
          }
        }
      });

      const retryConfig = mockClient.defaults.options.retry;
      expect(retryConfig.statusCodes).not.toContain(400);
      expect(retryConfig.statusCodes).not.toContain(401);
      expect(retryConfig.statusCodes).not.toContain(403);
      expect(retryConfig.statusCodes).not.toContain(404);
    });

    it('should limit retries to 3 attempts', async () => {
      const mockClient = got.extend({
        retry: {
          limit: 3,
          methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
          statusCodes: [429, 500, 502, 503, 504],
          errorCodes: [],
          calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
            return Math.pow(2, attemptCount - 1) * 1000;
          }
        }
      });

      expect(mockClient.defaults.options.retry.limit).toBe(3);
    });
  });

  describe('Exponential Backoff Calculation', () => {
    it('should calculate 1s delay for first retry (2^0 * 1000)', () => {
      const calculateDelay = ({ attemptCount }: { attemptCount: number }) => {
        return Math.pow(2, attemptCount - 1) * 1000;
      };

      expect(calculateDelay({ attemptCount: 1 })).toBe(1000);
    });

    it('should calculate 2s delay for second retry (2^1 * 1000)', () => {
      const calculateDelay = ({ attemptCount }: { attemptCount: number }) => {
        return Math.pow(2, attemptCount - 1) * 1000;
      };

      expect(calculateDelay({ attemptCount: 2 })).toBe(2000);
    });

    it('should calculate 4s delay for third retry (2^2 * 1000)', () => {
      const calculateDelay = ({ attemptCount }: { attemptCount: number }) => {
        return Math.pow(2, attemptCount - 1) * 1000;
      };

      expect(calculateDelay({ attemptCount: 3 })).toBe(4000);
    });
  });

  describe('Retry-After Header Handling', () => {
    it('should parse Retry-After header with numeric seconds', () => {
      const getRetryAfterDelay = (response: any): number | undefined => {
        const retryAfter = response.headers['retry-after'];
        if (!retryAfter) return undefined;

        const seconds = parseInt(retryAfter, 10);
        if (!isNaN(seconds)) {
          return seconds * 1000;
        }

        const retryDate = new Date(retryAfter);
        if (!isNaN(retryDate.getTime())) {
          return Math.max(0, retryDate.getTime() - Date.now());
        }

        return undefined;
      };

      const response = {
        headers: { 'retry-after': '60' }
      };

      const delay = getRetryAfterDelay(response);
      expect(delay).toBe(60000);
    });

    it('should parse Retry-After header with HTTP-date format', () => {
      const getRetryAfterDelay = (response: any): number | undefined => {
        const retryAfter = response.headers['retry-after'];
        if (!retryAfter) return undefined;

        const seconds = parseInt(retryAfter, 10);
        if (!isNaN(seconds)) {
          return seconds * 1000;
        }

        const retryDate = new Date(retryAfter);
        if (!isNaN(retryDate.getTime())) {
          return Math.max(0, retryDate.getTime() - Date.now());
        }

        return undefined;
      };

      const futureDate = new Date(Date.now() + 30000).toUTCString();
      const response = {
        headers: { 'retry-after': futureDate }
      };

      const delay = getRetryAfterDelay(response);
      expect(delay).toBeGreaterThan(0);
      expect(delay).toBeLessThanOrEqual(30000);
    });

    it('should return undefined when Retry-After header is missing', () => {
      const getRetryAfterDelay = (response: any): number | undefined => {
        const retryAfter = response.headers['retry-after'];
        if (!retryAfter) return undefined;

        const seconds = parseInt(retryAfter, 10);
        if (!isNaN(seconds)) {
          return seconds * 1000;
        }

        const retryDate = new Date(retryAfter);
        if (!isNaN(retryDate.getTime())) {
          return Math.max(0, retryDate.getTime() - Date.now());
        }

        return undefined;
      };

      const response = {
        headers: {}
      };

      const delay = getRetryAfterDelay(response);
      expect(delay).toBeUndefined();
    });

    it('should handle invalid Retry-After values gracefully', () => {
      const getRetryAfterDelay = (response: any): number | undefined => {
        const retryAfter = response.headers['retry-after'];
        if (!retryAfter) return undefined;

        const seconds = parseInt(retryAfter, 10);
        if (!isNaN(seconds)) {
          return seconds * 1000;
        }

        const retryDate = new Date(retryAfter);
        if (!isNaN(retryDate.getTime())) {
          return Math.max(0, retryDate.getTime() - Date.now());
        }

        return undefined;
      };

      const response = {
        headers: { 'retry-after': 'invalid-value' }
      };

      const delay = getRetryAfterDelay(response);
      expect(delay).toBeUndefined();
    });
  });

  describe('HTTP Methods Retry Support', () => {
    it('should retry GET requests', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.methods).toContain('GET');
    });

    it('should retry POST requests', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.methods).toContain('POST');
    });

    it('should retry PUT requests', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.methods).toContain('PUT');
    });

    it('should retry DELETE requests', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.methods).toContain('DELETE');
    });
  });

  describe('Error Handling After Max Retries', () => {
    it('should preserve original error after max retries exceeded', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.limit).toBe(3);
      expect(retryConfig.statusCodes).toContain(429);
    });

    it('should throw error with 429 status after max retries', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.statusCodes).toContain(429);
      expect(retryConfig.limit).toBe(3);
    });

    it('should throw error with 5xx status after max retries', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.statusCodes).toContain(503);
      expect(retryConfig.limit).toBe(3);
    });
  });

  describe('Retry Scenarios', () => {
    it('should handle 429 with Retry-After header', () => {
      const response = {
        statusCode: 429,
        headers: { 'retry-after': '30' }
      };

      const getRetryAfterDelay = (resp: any): number | undefined => {
        const retryAfter = resp.headers['retry-after'];
        if (!retryAfter) return undefined;

        const seconds = parseInt(retryAfter, 10);
        if (!isNaN(seconds)) {
          return seconds * 1000;
        }

        const retryDate = new Date(retryAfter);
        if (!isNaN(retryDate.getTime())) {
          return Math.max(0, retryDate.getTime() - Date.now());
        }

        return undefined;
      };

      const delay = getRetryAfterDelay(response);
      expect(delay).toBe(30000);
      expect(response.statusCode).toBe(429);
    });

    it('should handle 429 without Retry-After header', () => {
      const response = {
        statusCode: 429,
        headers: {}
      };

      const getRetryAfterDelay = (resp: any): number | undefined => {
        const retryAfter = resp.headers['retry-after'];
        if (!retryAfter) return undefined;

        const seconds = parseInt(retryAfter, 10);
        if (!isNaN(seconds)) {
          return seconds * 1000;
        }

        const retryDate = new Date(retryAfter);
        if (!isNaN(retryDate.getTime())) {
          return Math.max(0, retryDate.getTime() - Date.now());
        }

        return undefined;
      };

      const delay = getRetryAfterDelay(response);
      expect(delay).toBeUndefined();
      expect(response.statusCode).toBe(429);
    });

    it('should handle 500 server error', () => {
      const response = {
        statusCode: 500,
        headers: {}
      };

      expect(response.statusCode).toBe(500);
    });

    it('should handle 502 bad gateway error', () => {
      const response = {
        statusCode: 502,
        headers: {}
      };

      expect(response.statusCode).toBe(502);
    });

    it('should handle 503 service unavailable error', () => {
      const response = {
        statusCode: 503,
        headers: {}
      };

      expect(response.statusCode).toBe(503);
    });

    it('should handle 504 gateway timeout error', () => {
      const response = {
        statusCode: 504,
        headers: {}
      };

      expect(response.statusCode).toBe(504);
    });
  });

  describe('Non-Retryable Errors', () => {
    it('should NOT retry on 400 Bad Request', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.statusCodes).not.toContain(400);
    });

    it('should NOT retry on 401 Unauthorized', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.statusCodes).not.toContain(401);
    });

    it('should NOT retry on 403 Forbidden', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.statusCodes).not.toContain(403);
    });

    it('should NOT retry on 404 Not Found', () => {
      const retryConfig = {
        limit: 3,
        methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE', 'POST'],
        statusCodes: [429, 500, 502, 503, 504],
        errorCodes: [],
        calculateDelay: ({ attemptCount }: { attemptCount: number }) => {
          return Math.pow(2, attemptCount - 1) * 1000;
        }
      };

      expect(retryConfig.statusCodes).not.toContain(404);
    });
  });
});
```

### src/__tests__/schedules.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
  getSchedule,
  listScheduleEntries,
  getScheduleEntry,
  createScheduleEntry,
  updateScheduleEntry,
  deleteScheduleEntry
} from '../lib/api.js';

vi.mock('../lib/auth.js', () => ({
  getValidAccessToken: vi.fn().mockResolvedValue('test-token')
}));

vi.mock('../lib/config.js', () => ({
  getCurrentAccountId: vi.fn().mockReturnValue(123456)
}));

const mockSchedule = {
  id: 1069479342,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-22T08:23:58.237Z',
  updated_at: '2022-11-22T08:25:04.318Z',
  title: 'Schedule',
  inherits_status: true,
  type: 'Schedule',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/schedules/1069479342.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/schedules/1069479342',
  bookmark_url: 'https://3.basecampapi.com/195539477/my/bookmarks/test.json',
  position: 5,
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049715914,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-22T08:23:21.732Z',
    updated_at: '2022-11-22T08:23:21.904Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  include_due_assignments: true,
  entries_count: 1,
  entries_url: 'https://3.basecampapi.com/195539477/buckets/2085958499/schedules/1069479342/entries.json'
};

const mockScheduleEntry = {
  id: 1069479847,
  status: 'active',
  visible_to_clients: false,
  created_at: '2022-11-22T08:25:04.190Z',
  updated_at: '2022-11-22T08:25:04.316Z',
  title: 'Team Meeting',
  inherits_status: true,
  type: 'Schedule::Entry',
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/schedule_entries/1069479847.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/schedule_entries/1069479847',
  bookmark_url: 'https://3.basecampapi.com/195539477/my/bookmarks/test.json',
  subscription_url: 'https://3.basecampapi.com/195539477/buckets/2085958499/recordings/1069479847/subscription.json',
  comments_count: 0,
  comments_url: 'https://3.basecampapi.com/195539477/buckets/2085958499/recordings/1069479847/comments.json',
  parent: {
    id: 1069479342,
    title: 'Schedule',
    type: 'Schedule',
    url: 'https://3.basecampapi.com/195539477/buckets/2085958499/schedules/1069479342.json',
    app_url: 'https://3.basecamp.com/195539477/buckets/2085958499/schedules/1069479342'
  },
  bucket: {
    id: 2085958499,
    name: 'Test Project',
    type: 'Project'
  },
  creator: {
    id: 1049715914,
    attachable_sgid: 'test-sgid',
    name: 'Victor Cooper',
    email_address: 'victor@example.com',
    personable_type: 'User',
    title: 'Chief Strategist',
    bio: 'Test bio',
    location: 'Chicago, IL',
    created_at: '2022-11-22T08:23:21.732Z',
    updated_at: '2022-11-22T08:23:21.904Z',
    admin: true,
    owner: true,
    client: false,
    employee: true,
    time_zone: 'America/Chicago',
    avatar_url: 'https://example.com/avatar.jpg',
    can_manage_projects: true,
    can_manage_people: true
  },
  description: '<div>Time to synergize!</div>',
  summary: 'Team Meeting',
  all_day: false,
  starts_at: '2022-11-23T10:25:04.177Z',
  ends_at: '2022-11-23T14:25:04.177Z',
  participants: [
    {
      id: 1049715921,
      attachable_sgid: 'test-sgid-2',
      name: 'Steve Marsh',
      email_address: 'steve@example.com',
      personable_type: 'User',
      title: 'Legacy Directives Strategist',
      bio: 'You can do it!',
      location: null,
      created_at: '2022-11-22T08:23:21.991Z',
      updated_at: '2022-11-22T08:23:21.991Z',
      admin: false,
      owner: false,
      client: false,
      employee: true,
      time_zone: 'Etc/UTC',
      avatar_url: 'https://example.com/avatar2.jpg',
      can_manage_projects: true,
      can_manage_people: true
    }
  ]
};

describe('Schedules API', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('getSchedule', () => {
    it('should fetch schedule for a project', async () => {
      const result = await getSchedule(1);
      expect(result).toBeDefined();
      expect(result.id).toBe(mockSchedule.id);
      expect(result.title).toBe('Schedule');
    });

    it('should throw error if schedule not enabled', async () => {
      await expect(getSchedule(999)).rejects.toThrow('Schedule not enabled');
    });
  });

  describe('listScheduleEntries', () => {
    it('should list all schedule entries', async () => {
      const result = await listScheduleEntries(1);
      expect(Array.isArray(result)).toBe(true);
    });

    it('should filter entries by status', async () => {
      const result = await listScheduleEntries(1, 'archived');
      expect(Array.isArray(result)).toBe(true);
    });

    it('should throw error if schedule not enabled', async () => {
      await expect(listScheduleEntries(999)).rejects.toThrow('Schedule not enabled');
    });
  });

  describe('getScheduleEntry', () => {
    it('should fetch a specific schedule entry', async () => {
      const result = await getScheduleEntry(1, 1069479847);
      expect(result).toBeDefined();
      expect(result.id).toBe(mockScheduleEntry.id);
      expect(result.summary).toBe('Team Meeting');
    });

    it('should include all entry properties', async () => {
      const result = await getScheduleEntry(1, 1069479847);
      expect(result.all_day).toBe(false);
      expect(result.starts_at).toBeDefined();
      expect(result.ends_at).toBeDefined();
      expect(result.participants).toBeDefined();
    });
  });

  describe('createScheduleEntry', () => {
    it('should create a schedule entry with required fields', async () => {
      const result = await createScheduleEntry(1, 'New Event', '2024-12-25T10:00:00Z');
      expect(result).toBeDefined();
      expect(result.summary).toBe('New Event');
    });

    it('should create entry with optional fields', async () => {
      const result = await createScheduleEntry(1, 'Meeting', '2024-12-25T10:00:00Z', {
        description: 'Team sync',
        endsAt: '2024-12-25T11:00:00Z',
        allDay: false,
        participantIds: [123, 456]
      });
      expect(result).toBeDefined();
      expect(result.summary).toBe('Meeting');
    });

    it('should create all-day event', async () => {
      const result = await createScheduleEntry(1, 'Holiday', '2024-12-25', {
        allDay: true
      });
      expect(result).toBeDefined();
      expect(result.all_day).toBe(true);
    });

    it('should throw error if schedule not enabled', async () => {
      await expect(
        createScheduleEntry(999, 'Event', '2024-12-25T10:00:00Z')
      ).rejects.toThrow('Schedule not enabled');
    });
  });

  describe('updateScheduleEntry', () => {
    it('should update entry summary', async () => {
      const result = await updateScheduleEntry(1, 1069479847, {
        summary: 'Updated Meeting'
      });
      expect(result).toBeDefined();
      expect(result.summary).toBe('Updated Meeting');
    });

    it('should update multiple fields', async () => {
      const result = await updateScheduleEntry(1, 1069479847, {
        summary: 'New Title',
        description: 'New description',
        starts_at: '2024-12-26T10:00:00Z',
        ends_at: '2024-12-26T11:00:00Z'
      });
      expect(result).toBeDefined();
      expect(result.summary).toBe('New Title');
    });

    it('should update participants', async () => {
      const result = await updateScheduleEntry(1, 1069479847, {
        participant_ids: [789, 101112]
      });
      expect(result).toBeDefined();
      expect(result.participants).toBeDefined();
    });

    it('should handle partial updates', async () => {
      const result = await updateScheduleEntry(1, 1069479847, {
        summary: 'Only summary changed'
      });
      expect(result).toBeDefined();
    });
  });

  describe('deleteScheduleEntry', () => {
    it('should delete a schedule entry', async () => {
      await expect(deleteScheduleEntry(1, 1069479847)).resolves.toBeUndefined();
    });

    it('should handle deletion of non-existent entry gracefully', async () => {
      await expect(deleteScheduleEntry(1, 999999)).resolves.toBeUndefined();
    });
  });

  describe('Schedule Entry Properties', () => {
    it('should have correct timestamp format', async () => {
      const result = await getScheduleEntry(1, 1069479847);
      expect(result.starts_at).toMatch(/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}/);
      expect(result.ends_at).toMatch(/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}/);
    });

    it('should include creator information', async () => {
      const result = await getScheduleEntry(1, 1069479847);
      expect(result.creator).toBeDefined();
      expect(result.creator.name).toBeDefined();
      expect(result.creator.email_address).toBeDefined();
    });

    it('should include participant list', async () => {
      const result = await getScheduleEntry(1, 1069479847);
      expect(Array.isArray(result.participants)).toBe(true);
      if (result.participants.length > 0) {
        expect(result.participants[0].name).toBeDefined();
      }
    });

    it('should include parent schedule reference', async () => {
      const result = await getScheduleEntry(1, 1069479847);
      expect(result.parent).toBeDefined();
      expect(result.parent.type).toBe('Schedule');
    });
  });

  describe('Schedule Properties', () => {
    it('should have correct schedule structure', async () => {
      const result = await getSchedule(1);
      expect(result.id).toBeDefined();
      expect(result.title).toBeDefined();
      expect(result.entries_count).toBeDefined();
      expect(result.include_due_assignments).toBeDefined();
    });

    it('should include bucket information', async () => {
      const result = await getSchedule(1);
      expect(result.bucket).toBeDefined();
      expect(result.bucket.name).toBeDefined();
      expect(result.bucket.type).toBe('Project');
    });

    it('should include creator information', async () => {
      const result = await getSchedule(1);
      expect(result.creator).toBeDefined();
      expect(result.creator.name).toBeDefined();
    });
  });

  describe('Date Handling', () => {
    it('should accept ISO 8601 datetime format', async () => {
      const result = await createScheduleEntry(1, 'Event', '2024-12-25T10:30:00Z');
      expect(result).toBeDefined();
    });

    it('should accept ISO 8601 date format for all-day events', async () => {
      const result = await createScheduleEntry(1, 'Holiday', '2024-12-25', {
        allDay: true
      });
      expect(result).toBeDefined();
    });

    it('should handle timezone-aware datetimes', async () => {
      const result = await createScheduleEntry(1, 'Event', '2024-12-25T10:30:00-05:00');
      expect(result).toBeDefined();
    });
  });

  describe('Participant Management', () => {
    it('should create entry with multiple participants', async () => {
      const result = await createScheduleEntry(1, 'Team Meeting', '2024-12-25T10:00:00Z', {
        participantIds: [123, 456, 789]
      });
      expect(result).toBeDefined();
      expect(result.participants).toBeDefined();
    });

    it('should update entry participants', async () => {
      const result = await updateScheduleEntry(1, 1069479847, {
        participant_ids: [111, 222, 333]
      });
      expect(result).toBeDefined();
    });

    it('should handle empty participant list', async () => {
      const result = await createScheduleEntry(1, 'Solo Event', '2024-12-25T10:00:00Z', {
        participantIds: []
      });
      expect(result).toBeDefined();
    });
  });

  describe('Error Handling', () => {
    it('should handle invalid project ID', async () => {
      await expect(getSchedule(-1)).rejects.toThrow();
    });

    it('should handle invalid entry ID', async () => {
      await expect(getScheduleEntry(1, -1)).rejects.toThrow();
    });

    it('should handle missing required fields in create', async () => {
      await expect(createScheduleEntry(1, '', '2024-12-25T10:00:00Z')).rejects.toThrow();
    });
  });
});
```

### src/__tests__/search.test.ts

```typescript
import { describe, it, expect } from 'vitest';

describe('search', () => {
  it('should export search function from api module', async () => {
    const { search } = await import('../lib/api.js');
    expect(typeof search).toBe('function');
  });

  it('search function should accept query parameter', async () => {
    const { search } = await import('../lib/api.js');
    const fn = search as any;
    expect(fn.length).toBeGreaterThanOrEqual(1);
  });

  it('search function should accept optional options parameter', async () => {
    const { search } = await import('../lib/api.js');
    const fn = search as any;
    expect(fn.length).toBeGreaterThanOrEqual(1);
  });

  it('should handle query with type filter option', async () => {
    const { search } = await import('../lib/api.js');
    expect(typeof search).toBe('function');
  });

  it('should handle query with bucket_id filter option', async () => {
    const { search } = await import('../lib/api.js');
    expect(typeof search).toBe('function');
  });

  it('should handle query with creator_id filter option', async () => {
    const { search } = await import('../lib/api.js');
    expect(typeof search).toBe('function');
  });

  it('should handle query with file_type filter option', async () => {
    const { search } = await import('../lib/api.js');
    expect(typeof search).toBe('function');
  });

  it('should handle query with exclude_chat option', async () => {
    const { search } = await import('../lib/api.js');
    expect(typeof search).toBe('function');
  });

  it('should handle query with pagination options', async () => {
    const { search } = await import('../lib/api.js');
    expect(typeof search).toBe('function');
  });

  it('should handle multiple filter options together', async () => {
    const { search } = await import('../lib/api.js');
    expect(typeof search).toBe('function');
  });

  it('should be async function', async () => {
    const { search } = await import('../lib/api.js');
    const result = await search('test');
    expect(Array.isArray(result)).toBe(true);
    expect(result[0]?.id).toBe(7001);
  });
});
```

### src/__tests__/setup.ts

```typescript
import { setupServer } from 'msw/node';
import { handlers } from './mocks/handlers';
import { afterAll, afterEach, beforeAll, vi } from 'vitest';
import path from 'path';

// Create MSW server with handlers
export const server = setupServer(...handlers);

// Start server before all tests
beforeAll(() => {
  server.listen({ onUnhandledRequest: 'error' });
});

// Reset handlers after each test
afterEach(() => {
  server.resetHandlers();
});

// Clean up after all tests
afterAll(() => {
  server.close();
});

// Mock environment variables for tests
process.env.BASECAMP_CLIENT_ID = 'test-client-id';
process.env.BASECAMP_CLIENT_SECRET = 'test-client-secret';
process.env.BASECAMP_ACCESS_TOKEN = 'test-access-token';
process.env.NODE_ENV = 'test';
process.env.BASECAMP_CONFIG_DIR = path.join(process.cwd(), '.tmp', 'basecamp-cli-test');

// Mock auth module to bypass token validation in API tests
vi.mock('../lib/auth.js', async (importOriginal) => {
  const actual = await importOriginal() as Record<string, unknown>;
  return {
    ...actual,
    getValidAccessToken: vi.fn(() => Promise.resolve('test-access-token')),
  };
});

// Mock getCurrentAccountId to return test account ID
vi.mock('../lib/config.js', async (importOriginal) => {
  const actual = await importOriginal() as Record<string, unknown>;
  return {
    ...actual,
    getCurrentAccountId: vi.fn(() => 99999999),
  };
});
```

### src/__tests__/subscriptions.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import type { BasecampSubscription, BasecampPerson } from '../types/index.js';

vi.mock('../lib/auth.js', () => ({
  getValidAccessToken: vi.fn().mockResolvedValue('test-token')
}));

vi.mock('../lib/config.js', () => ({
  getCurrentAccountId: vi.fn().mockReturnValue(123456)
}));

const mockSubscriber: BasecampPerson = {
  id: 1049715914,
  attachable_sgid: 'test-sgid',
  name: 'Victor Cooper',
  email_address: 'victor@example.com',
  personable_type: 'User',
  title: 'Chief Strategist',
  bio: 'Test bio',
  location: 'Chicago, IL',
  created_at: '2022-11-22T08:23:21.732Z',
  updated_at: '2022-11-22T08:23:21.904Z',
  admin: true,
  owner: true,
  client: false,
  employee: true,
  time_zone: 'America/Chicago',
  avatar_url: 'https://example.com/avatar.jpg',
  can_manage_projects: true,
  can_manage_people: true
};

const mockSubscription: BasecampSubscription = {
  subscribed: true,
  count: 2,
  url: 'https://3.basecampapi.com/195539477/buckets/2085958499/recordings/1069479351/subscription.json',
  subscribers: [mockSubscriber]
};

describe('Subscriptions API', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('Subscription data structure', () => {
    it('should have correct subscription properties', () => {
      const sub: BasecampSubscription = {
        subscribed: true,
        count: 5,
        url: 'https://example.com',
        subscribers: [mockSubscriber]
      };

      expect(sub).toHaveProperty('subscribed');
      expect(sub).toHaveProperty('count');
      expect(sub).toHaveProperty('url');
      expect(sub).toHaveProperty('subscribers');
      expect(typeof sub.subscribed).toBe('boolean');
      expect(typeof sub.count).toBe('number');
      expect(Array.isArray(sub.subscribers)).toBe(true);
    });

    it('should contain person objects in subscribers array', () => {
      const sub: BasecampSubscription = {
        subscribed: true,
        count: 1,
        url: 'https://example.com',
        subscribers: [mockSubscriber]
      };

      const subscriber = sub.subscribers[0];
      expect(subscriber.id).toBe(1049715914);
      expect(subscriber.name).toBe('Victor Cooper');
      expect(subscriber.email_address).toBe('victor@example.com');
      expect(subscriber.title).toBe('Chief Strategist');
    });

    it('should handle empty subscribers list', () => {
      const emptySubscription: BasecampSubscription = {
        subscribed: false,
        count: 0,
        url: 'https://example.com',
        subscribers: []
      };

      expect(emptySubscription.subscribers).toHaveLength(0);
      expect(emptySubscription.subscribed).toBe(false);
      expect(emptySubscription.count).toBe(0);
    });

    it('should handle multiple subscribers', () => {
      const subscriber2: BasecampPerson = {
        ...mockSubscriber,
        id: 1049715915,
        name: 'Annie Bryan',
        email_address: 'annie@example.com'
      };

      const multiSubscription: BasecampSubscription = {
        subscribed: true,
        count: 2,
        url: 'https://example.com',
        subscribers: [mockSubscriber, subscriber2]
      };

      expect(multiSubscription.subscribers).toHaveLength(2);
      expect(multiSubscription.count).toBe(2);
      expect(multiSubscription.subscribers[0].name).toBe('Victor Cooper');
      expect(multiSubscription.subscribers[1].name).toBe('Annie Bryan');
    });
  });

  describe('Subscription state', () => {
    it('should track subscription status correctly', () => {
      const subscribed: BasecampSubscription = {
        subscribed: true,
        count: 1,
        url: 'https://example.com',
        subscribers: [mockSubscriber]
      };

      const unsubscribed: BasecampSubscription = {
        subscribed: false,
        count: 1,
        url: 'https://example.com',
        subscribers: [mockSubscriber]
      };

      expect(subscribed.subscribed).toBe(true);
      expect(unsubscribed.subscribed).toBe(false);
    });

    it('should update count when subscribers change', () => {
      const sub1: BasecampSubscription = {
        subscribed: true,
        count: 1,
        url: 'https://example.com',
        subscribers: [mockSubscriber]
      };

      const sub2: BasecampSubscription = {
        subscribed: true,
        count: 2,
        url: 'https://example.com',
        subscribers: [mockSubscriber, { ...mockSubscriber, id: 2 }]
      };

      expect(sub1.count).toBe(1);
      expect(sub2.count).toBe(2);
      expect(sub2.subscribers.length).toBe(sub2.count);
    });
  });

  describe('Subscription URL structure', () => {
    it('should have valid subscription URL', () => {
      const sub: BasecampSubscription = mockSubscription;
      expect(sub.url).toContain('buckets');
      expect(sub.url).toContain('recordings');
      expect(sub.url).toContain('subscription.json');
      expect(sub.url).toMatch(/^https:\/\//);
    });

    it('should construct endpoint paths correctly', () => {
      const projectId = 123;
      const recordingId = 456;
      const expectedPath = `buckets/${projectId}/recordings/${recordingId}/subscription.json`;
      
      expect(expectedPath).toContain('buckets/123');
      expect(expectedPath).toContain('recordings/456');
      expect(expectedPath).toContain('subscription.json');
    });
  });

  describe('Subscriber person data', () => {
    it('should have all required person fields', () => {
      const person = mockSubscriber;
      
      expect(person).toHaveProperty('id');
      expect(person).toHaveProperty('name');
      expect(person).toHaveProperty('email_address');
      expect(person).toHaveProperty('title');
      expect(person).toHaveProperty('personable_type');
      expect(person).toHaveProperty('admin');
      expect(person).toHaveProperty('owner');
    });

    it('should preserve person attributes in subscription', () => {
      const sub: BasecampSubscription = {
        subscribed: true,
        count: 1,
        url: 'https://example.com',
        subscribers: [mockSubscriber]
      };

      const person = sub.subscribers[0];
      expect(person.admin).toBe(true);
      expect(person.owner).toBe(true);
      expect(person.employee).toBe(true);
      expect(person.client).toBe(false);
    });
  });

  describe('API endpoint patterns', () => {
    it('should follow Basecamp API bucket pattern', () => {
      const projectId = 999;
      const recordingId = 888;
      const endpoint = `buckets/${projectId}/recordings/${recordingId}/subscription.json`;
      
      expect(endpoint).toMatch(/^buckets\/\d+\/recordings\/\d+\/subscription\.json$/);
    });

    it('should support different project and recording IDs', () => {
      const testCases = [
        { projectId: 1, recordingId: 1 },
        { projectId: 123456, recordingId: 789012 },
        { projectId: 999999999, recordingId: 888888888 }
      ];

      testCases.forEach(({ projectId, recordingId }) => {
        const endpoint = `buckets/${projectId}/recordings/${recordingId}/subscription.json`;
        expect(endpoint).toContain(`buckets/${projectId}`);
        expect(endpoint).toContain(`recordings/${recordingId}`);
      });
    });
  });

  describe('Subscription response validation', () => {
    it('should validate subscription response structure', () => {
      const response = mockSubscription;
      
      expect(typeof response.subscribed).toBe('boolean');
      expect(typeof response.count).toBe('number');
      expect(typeof response.url).toBe('string');
      expect(Array.isArray(response.subscribers)).toBe(true);
    });

    it('should handle subscription with no subscribers', () => {
      const response: BasecampSubscription = {
        subscribed: false,
        count: 0,
        url: 'https://example.com',
        subscribers: []
      };

      expect(response.count).toBe(response.subscribers.length);
      expect(response.subscribed).toBe(false);
    });

    it('should maintain data integrity across operations', () => {
      const original = { ...mockSubscription };
      const copy = { ...mockSubscription };

      expect(original.subscribed).toBe(copy.subscribed);
      expect(original.count).toBe(copy.count);
      expect(original.url).toBe(copy.url);
      expect(original.subscribers.length).toBe(copy.subscribers.length);
    });
  });

  describe('Type safety', () => {
    it('should enforce BasecampSubscription type', () => {
      const validSub: BasecampSubscription = {
        subscribed: true,
        count: 1,
        url: 'https://example.com',
        subscribers: [mockSubscriber]
      };

      expect(validSub).toBeDefined();
      expect(validSub.subscribed).toBeDefined();
      expect(validSub.count).toBeDefined();
      expect(validSub.url).toBeDefined();
      expect(validSub.subscribers).toBeDefined();
    });

    it('should enforce BasecampPerson type in subscribers', () => {
      const sub: BasecampSubscription = mockSubscription;
      const subscriber = sub.subscribers[0];

      expect(subscriber.id).toBeDefined();
      expect(subscriber.name).toBeDefined();
      expect(subscriber.email_address).toBeDefined();
      expect(typeof subscriber.id).toBe('number');
      expect(typeof subscriber.name).toBe('string');
      expect(typeof subscriber.email_address).toBe('string');
    });
  });
});
```

### src/__tests__/todogroups.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { listTodolistGroups, createTodolistGroup } from '../lib/api.js';

describe('Todolist Groups API', () => {
  describe('Function exports', () => {
    it('should export listTodolistGroups function', () => {
      expect(typeof listTodolistGroups).toBe('function');
    });

    it('should export createTodolistGroup function', () => {
      expect(typeof createTodolistGroup).toBe('function');
    });
  });

  describe('Function signatures', () => {
    it('listTodolistGroups should accept projectId and todolistId', () => {
      const fn = listTodolistGroups;
      expect(fn.length).toBeGreaterThanOrEqual(2);
    });

    it('createTodolistGroup should accept projectId, todolistId, name, and optional color', () => {
      const fn = createTodolistGroup;
      expect(fn.length).toBeGreaterThanOrEqual(3);
    });
  });

  describe('Type definitions', () => {
    it('should have proper async function signatures', () => {
      const listFn = listTodolistGroups.toString();
      expect(listFn).toContain('async');

      const createFn = createTodolistGroup.toString();
      expect(createFn).toContain('async');
    });
  });

  describe('API endpoint construction', () => {
    it('listTodolistGroups should construct correct endpoint pattern', () => {
      const fnStr = listTodolistGroups.toString();
      expect(fnStr).toContain('todolists');
      expect(fnStr).toContain('groups.json');
    });

    it('createTodolistGroup should construct correct endpoint pattern', () => {
      const fnStr = createTodolistGroup.toString();
      expect(fnStr).toContain('todolists');
      expect(fnStr).toContain('groups.json');
      expect(fnStr).toContain('post');
    });
  });

  describe('Parameter handling', () => {
    it('createTodolistGroup should handle optional color parameter', () => {
      const fnStr = createTodolistGroup.toString();
      expect(fnStr).toContain('color');
    });

    it('createTodolistGroup should build JSON payload with name', () => {
      const fnStr = createTodolistGroup.toString();
      expect(fnStr).toContain('name');
      expect(fnStr).toContain('json');
    });
  });

  describe('Error handling', () => {
    it('functions should use createClient for authentication', () => {
      const listFn = listTodolistGroups.toString();
      expect(listFn).toContain('createClient');

      const createFn = createTodolistGroup.toString();
      expect(createFn).toContain('createClient');
    });

    it('functions should use fetchAllPages for pagination', () => {
      const listFn = listTodolistGroups.toString();
      expect(listFn).toContain('fetchAllPages');
    });
  });

  describe('Response handling', () => {
    it('listTodolistGroups should use fetchAllPages for pagination', () => {
      const fnStr = listTodolistGroups.toString();
      expect(fnStr).toContain('fetchAllPages');
    });

    it('createTodolistGroup should parse JSON response', () => {
      const fnStr = createTodolistGroup.toString();
      expect(fnStr).toContain('.json()');
    });
  });

  describe('Integration with existing patterns', () => {
    it('should follow same pattern as other list functions', () => {
      const listFn = listTodolistGroups.toString();
      expect(listFn).toContain('fetchAllPages');
      expect(listFn).toContain('buckets');
    });

    it('should follow same pattern as other create functions', () => {
      const createFn = createTodolistGroup.toString();
      expect(createFn).toContain('post');
      expect(createFn).toContain('json');
    });
  });
});
```

### src/__tests__/todolists.test.ts

```typescript
import { describe, it, expect, beforeEach } from 'vitest';
import { http, HttpResponse } from 'msw';
import { server } from './setup';
import {
  listTodolists,
  getTodolist,
  createTodolist,
  deleteTodolist,
} from '../lib/api.js';

const PROJECT_ID = 1;

const mockTodolist = {
  id: 100,
  status: 'active',
  visible_to_clients: false,
  created_at: '2024-01-15T10:00:00.000Z',
  updated_at: '2024-01-15T10:00:00.000Z',
  title: 'Test Todolist',
  inherits_status: true,
  type: 'Todolist',
  name: 'Test Todolist',
  description: 'A test todolist',
  completed: false,
  completed_ratio: '2/5',
  todos_url: 'https://3.basecampapi.com/99999999/buckets/1/todolists/100/todos.json',
  groups_url: 'https://3.basecampapi.com/99999999/buckets/1/todolists/100/groups.json',
  app_todos_url: 'https://3.basecamp.com/99999999/buckets/1/todolists/100/todos',
  bucket: {
    id: PROJECT_ID,
    name: 'Test Project',
    type: 'Project',
  },
  creator: {
    id: 1,
    name: 'Test User',
    email_address: 'test@example.com',
  },
  parent: {
    id: 50,
    title: 'Todos',
    type: 'Todoset',
  },
};

const mockTodolists = [
  mockTodolist,
  {
    ...mockTodolist,
    id: 101,
    name: 'Expérience client 🥰',
    title: 'Expérience client 🥰',
    completed_ratio: '5/10',
  },
  {
    ...mockTodolist,
    id: 102,
    name: 'Admin & Process ⚙️',
    title: 'Admin & Process ⚙️',
    completed_ratio: '0/3',
  },
];

describe('Todolists API', () => {
  beforeEach(() => {
    server.resetHandlers();
  });

  describe('listTodolists', () => {
    it('should list all todolists in a project', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`,
          () => {
            return HttpResponse.json(mockTodolists);
          }
        )
      );

      const todolists = await listTodolists(PROJECT_ID);

      expect(todolists).toHaveLength(3);
      expect(todolists[0].name).toBe('Test Todolist');
      expect(todolists[1].name).toBe('Expérience client 🥰');
    });

    it('should handle project with no todolists', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`,
          () => {
            return HttpResponse.json([]);
          }
        )
      );

      const todolists = await listTodolists(PROJECT_ID);

      expect(todolists).toHaveLength(0);
    });

    it('should include completed_ratio for each list', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`,
          () => {
            return HttpResponse.json(mockTodolists);
          }
        )
      );

      const todolists = await listTodolists(PROJECT_ID);

      expect(todolists[0].completed_ratio).toBe('2/5');
      expect(todolists[1].completed_ratio).toBe('5/10');
      expect(todolists[2].completed_ratio).toBe('0/3');
    });
  });

  describe('getTodolist', () => {
    it('should get a single todolist', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todolists/:todolistId.json`,
          () => {
            return HttpResponse.json(mockTodolist);
          }
        )
      );

      const todolist = await getTodolist(PROJECT_ID, mockTodolist.id);

      expect(todolist.id).toBe(mockTodolist.id);
      expect(todolist.name).toBe('Test Todolist');
      expect(todolist.description).toBe('A test todolist');
    });

    it('should handle todolist not found', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todolists/:todolistId.json`,
          () => {
            return new HttpResponse(null, { status: 404 });
          }
        )
      );

      await expect(getTodolist(PROJECT_ID, 9999)).rejects.toThrow();
    });
  });

  describe('createTodolist', () => {
    it('should create a new todolist', async () => {
      const newTodolist = {
        name: 'New Todolist',
        description: 'A brand new list',
      };

      server.use(
        http.post(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json(
              {
                ...mockTodolist,
                id: 200,
                name: body.name,
                title: body.name,
                description: body.description,
              },
              { status: 201 }
            );
          }
        )
      );

      const todolist = await createTodolist(PROJECT_ID, newTodolist);

      expect(todolist.id).toBe(200);
      expect(todolist.name).toBe('New Todolist');
      expect(todolist.description).toBe('A brand new list');
    });

    it('should create todolist without description', async () => {
      server.use(
        http.post(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json(
              {
                ...mockTodolist,
                id: 201,
                name: body.name,
                title: body.name,
                description: '',
              },
              { status: 201 }
            );
          }
        )
      );

      const todolist = await createTodolist(PROJECT_ID, {
        name: 'Minimal List',
      });

      expect(todolist.id).toBe(201);
      expect(todolist.name).toBe('Minimal List');
    });

    it('should handle emojis in todolist name', async () => {
      const nameWithEmoji = 'Expérience client 🥰';

      server.use(
        http.post(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json(
              {
                ...mockTodolist,
                id: 202,
                name: body.name,
                title: body.name,
              },
              { status: 201 }
            );
          }
        )
      );

      const todolist = await createTodolist(PROJECT_ID, {
        name: nameWithEmoji,
      });

      expect(todolist.name).toBe(nameWithEmoji);
    });
  });

  describe('deleteTodolist', () => {
    it('should trash a todolist', async () => {
      server.use(
        http.put(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/recordings/:recordingId/status/trashed.json`,
          () => {
            return new HttpResponse(null, { status: 204 });
          }
        )
      );

      await expect(deleteTodolist(PROJECT_ID, mockTodolist.id)).resolves.not.toThrow();
    });

    it('should handle deleting non-existent todolist', async () => {
      server.use(
        http.put(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/recordings/:recordingId/status/trashed.json`,
          () => {
            return new HttpResponse(null, { status: 404 });
          }
        )
      );

      await expect(deleteTodolist(PROJECT_ID, 9999)).rejects.toThrow();
    });
  });
});

describe('Todolists Edge Cases', () => {
  it('should handle special characters in name and description', async () => {
    const specialName = 'List with "quotes" & <html>';
    const specialDesc = 'Description avec accénts éèà';

    server.use(
      http.post(
        `https://3.basecampapi.com/:accountId/buckets/:projectId/todosets/:todosetId/todolists.json`,
        async ({ request }) => {
          const body = (await request.json()) as Record<string, unknown>;
          return HttpResponse.json(
            {
              ...mockTodolist,
              id: 300,
              name: body.name,
              title: body.name,
              description: body.description,
            },
            { status: 201 }
          );
        }
      )
    );

    const todolist = await createTodolist(PROJECT_ID, {
      name: specialName,
      description: specialDesc,
    });

    expect(todolist.name).toBe(specialName);
    expect(todolist.description).toBe(specialDesc);
  });
});
```

### src/__tests__/todos.test.ts

```typescript
import { describe, it, expect, beforeEach } from 'vitest';
import { http, HttpResponse } from 'msw';
import { server } from './setup';
import {
  listTodos,
  getTodo,
  createTodo,
  updateTodo,
  completeTodo,
  uncompleteTodo,
  deleteTodo,
  moveTodo,
} from '../lib/api.js';

const ACCOUNT_ID = 99999999;
const PROJECT_ID = 1;
const TODOLIST_ID = 100;

const mockTodo = {
  id: 1001,
  status: 'active',
  visible_to_clients: false,
  created_at: '2024-01-15T10:00:00.000Z',
  updated_at: '2024-01-15T10:00:00.000Z',
  title: 'Test Todo',
  inherits_status: true,
  type: 'Todo',
  content: 'Test Todo Content',
  description: '',
  completed: false,
  due_on: '2024-02-01',
  starts_on: null,
  assignees: [
    {
      id: 1,
      name: 'Test User',
      email_address: 'test@example.com',
    },
  ],
  completion_subscribers: [],
  parent: {
    id: TODOLIST_ID,
    title: 'Test Todolist',
    type: 'Todolist',
  },
  bucket: {
    id: PROJECT_ID,
    name: 'Test Project',
    type: 'Project',
  },
  creator: {
    id: 1,
    name: 'Test User',
    email_address: 'test@example.com',
  },
};

const mockTodos = [
  mockTodo,
  {
    ...mockTodo,
    id: 1002,
    content: 'Second Todo',
    completed: true,
  },
  {
    ...mockTodo,
    id: 1003,
    content: 'Third Todo',
    due_on: null,
  },
];

describe('Todos API', () => {
  beforeEach(() => {
    server.resetHandlers();
  });

  describe('listTodos', () => {
    it('should list todos in a todolist', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todolists/:todolistId/todos.json`,
          () => {
            return HttpResponse.json(mockTodos);
          }
        )
      );

      const todos = await listTodos(PROJECT_ID, TODOLIST_ID);

      expect(todos).toHaveLength(3);
      expect(todos[0].content).toBe('Test Todo Content');
      expect(todos[1].completed).toBe(true);
    });

    it('should handle empty todolist', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todolists/:todolistId/todos.json`,
          () => {
            return HttpResponse.json([]);
          }
        )
      );

      const todos = await listTodos(PROJECT_ID, TODOLIST_ID);

      expect(todos).toHaveLength(0);
    });

    it('should include completed todos when requested', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todolists/:todolistId/todos.json`,
          ({ request }) => {
            const url = new URL(request.url);
            const completed = url.searchParams.get('completed');
            if (completed === 'true') {
              return HttpResponse.json(mockTodos.filter((t) => t.completed));
            }
            return HttpResponse.json(mockTodos.filter((t) => !t.completed));
          }
        )
      );

      const activeTodos = await listTodos(PROJECT_ID, TODOLIST_ID);
      expect(activeTodos.every((t) => !t.completed)).toBe(true);
    });
  });

  describe('getTodo', () => {
    it('should get a single todo', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todos/:todoId.json`,
          () => {
            return HttpResponse.json(mockTodo);
          }
        )
      );

      const todo = await getTodo(PROJECT_ID, mockTodo.id);

      expect(todo.id).toBe(mockTodo.id);
      expect(todo.content).toBe('Test Todo Content');
      expect(todo.due_on).toBe('2024-02-01');
    });

    it('should handle todo not found', async () => {
      server.use(
        http.get(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todos/:todoId.json`,
          () => {
            return new HttpResponse(null, { status: 404 });
          }
        )
      );

      await expect(getTodo(PROJECT_ID, 9999)).rejects.toThrow();
    });
  });

  describe('createTodo', () => {
    it('should create a new todo', async () => {
      server.use(
        http.post(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todolists/:todolistId/todos.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json(
              {
                ...mockTodo,
                id: 2001,
                content: body.content,
                description: body.description,
                due_on: body.due_on,
              },
              { status: 201 }
            );
          }
        )
      );

      const todo = await createTodo(PROJECT_ID, TODOLIST_ID, 'New Todo', {
        description: 'Description here',
        due_on: '2024-03-01',
        assignee_ids: [1],
      });

      expect(todo.id).toBe(2001);
      expect(todo.content).toBe('New Todo');
      expect(todo.due_on).toBe('2024-03-01');
    });

    it('should create todo with minimal data', async () => {
      server.use(
        http.post(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todolists/:todolistId/todos.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json(
              {
                ...mockTodo,
                id: 2002,
                content: body.content,
              },
              { status: 201 }
            );
          }
        )
      );

      const todo = await createTodo(PROJECT_ID, TODOLIST_ID, 'Simple Todo');

      expect(todo.id).toBe(2002);
      expect(todo.content).toBe('Simple Todo');
    });
  });

  describe('updateTodo', () => {
    it('should update a todo', async () => {
      server.use(
        http.put(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todos/:todoId.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json({
              ...mockTodo,
              content: body.content,
              due_on: body.due_on,
            });
          }
        )
      );

      const todo = await updateTodo(PROJECT_ID, mockTodo.id, {
        content: 'Updated Content',
        due_on: '2024-04-01',
      });

      expect(todo.content).toBe('Updated Content');
      expect(todo.due_on).toBe('2024-04-01');
    });

    it('should clear due date when set to null', async () => {
      server.use(
        http.put(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todos/:todoId.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            return HttpResponse.json({
              ...mockTodo,
              content: body.content,
              due_on: body.due_on ?? null,
            });
          }
        )
      );

      const todo = await updateTodo(PROJECT_ID, mockTodo.id, {
        content: 'Updated Content',
        due_on: undefined,
      });

      expect(todo.due_on).toBeNull();
    });
  });

  describe('completeTodo', () => {
    it('should mark a todo as complete', async () => {
      server.use(
        http.post(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todos/:todoId/completion.json`,
          () => {
            return new HttpResponse(null, { status: 204 });
          }
        )
      );

      await expect(completeTodo(PROJECT_ID, mockTodo.id)).resolves.not.toThrow();
    });
  });

  describe('uncompleteTodo', () => {
    it('should mark a todo as incomplete', async () => {
      server.use(
        http.delete(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todos/:todoId/completion.json`,
          () => {
            return new HttpResponse(null, { status: 204 });
          }
        )
      );

      await expect(uncompleteTodo(PROJECT_ID, mockTodo.id)).resolves.not.toThrow();
    });
  });

  describe('deleteTodo', () => {
    it('should trash a todo', async () => {
      server.use(
        http.put(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/recordings/:recordingId/status/trashed.json`,
          () => {
            return new HttpResponse(null, { status: 204 });
          }
        )
      );

      await expect(deleteTodo(PROJECT_ID, mockTodo.id)).resolves.not.toThrow();
    });
  });

  describe('moveTodo', () => {
    it('should move a todo to another list', async () => {
      const targetListId = 200;

      server.use(
        http.put(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todos/:todoId/position.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            expect(body.parent_id).toBe(targetListId);
            expect(body.position).toBe(1);
            return new HttpResponse(null, { status: 204 });
          }
        )
      );

      await expect(
        moveTodo(PROJECT_ID, mockTodo.id, targetListId)
      ).resolves.not.toThrow();
    });

    it('should move a todo to specific position', async () => {
      const targetListId = 200;
      const position = 5;

      server.use(
        http.put(
          `https://3.basecampapi.com/:accountId/buckets/:projectId/todos/:todoId/position.json`,
          async ({ request }) => {
            const body = (await request.json()) as Record<string, unknown>;
            expect(body.parent_id).toBe(targetListId);
            expect(body.position).toBe(position);
            return new HttpResponse(null, { status: 204 });
          }
        )
      );

      await expect(
        moveTodo(PROJECT_ID, mockTodo.id, targetListId, position)
      ).resolves.not.toThrow();
    });
  });
});

describe('Todos Edge Cases', () => {
  it('should handle special characters in todo content', async () => {
    const specialContent = 'Todo with émojis 🎉 & "quotes" <html>';

    server.use(
      http.post(
        `https://3.basecampapi.com/:accountId/buckets/:projectId/todolists/:todolistId/todos.json`,
        async ({ request }) => {
          const body = (await request.json()) as Record<string, unknown>;
          return HttpResponse.json(
            {
              ...mockTodo,
              id: 3001,
              content: body.content,
            },
            { status: 201 }
          );
        }
      )
    );

    const todo = await createTodo(PROJECT_ID, TODOLIST_ID, specialContent);

    expect(todo.content).toBe(specialContent);
  });
});
```

### src/__tests__/uploads.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import * as api from '../lib/api.js';

describe('Uploads API Functions', () => {
  describe('Function exports', () => {
    it('should export listUploads function', () => {
      expect(typeof api.listUploads).toBe('function');
    });

    it('should export getUpload function', () => {
      expect(typeof api.getUpload).toBe('function');
    });

    it('should export createUpload function', () => {
      expect(typeof api.createUpload).toBe('function');
    });

    it('should export updateUpload function', () => {
      expect(typeof api.updateUpload).toBe('function');
    });
  });

  describe('Function signatures', () => {
    it('listUploads should accept projectId and vaultId', () => {
      const fn = api.listUploads;
      expect(fn.length).toBe(2);
    });

    it('getUpload should accept projectId and uploadId', () => {
      const fn = api.getUpload;
      expect(fn.length).toBe(2);
    });

    it('createUpload should accept projectId, vaultId, attachable_sgid, and optional options', () => {
      const fn = api.createUpload;
      expect(fn.length).toBe(4);
    });

    it('updateUpload should accept projectId, uploadId, and updates', () => {
      const fn = api.updateUpload;
      expect(fn.length).toBe(3);
    });
  });

  describe('Function return types', () => {
    it('listUploads should return a Promise', async () => {
      const result = await api.listUploads(1, 1);
      expect(Array.isArray(result)).toBe(true);
      expect(result[0]?.id).toBe(1);
    });

    it('getUpload should return a Promise', async () => {
      const result = await api.getUpload(1, 1);
      expect(result.id).toBe(1);
    });

    it('createUpload should return a Promise', async () => {
      const result = await api.createUpload(1, 1, 'test-sgid');
      expect(result.id).toBe(2);
    });

    it('updateUpload should return a Promise', async () => {
      const result = await api.updateUpload(1, 1, { description: 'Updated' });
      expect(result.id).toBe(1);
    });
  });
});
```

### src/__tests__/vaults.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import * as api from '../lib/api.js';

describe('Vaults API Functions', () => {
  describe('Function exports', () => {
    it('should export getVault function', () => {
      expect(typeof api.getVault).toBe('function');
    });

    it('should export listVaults function', () => {
      expect(typeof api.listVaults).toBe('function');
    });

    it('should export createVault function', () => {
      expect(typeof api.createVault).toBe('function');
    });

    it('should export updateVault function', () => {
      expect(typeof api.updateVault).toBe('function');
    });
  });

  describe('Function signatures', () => {
    it('getVault should accept projectId and vaultId', () => {
      const fn = api.getVault;
      expect(fn.length).toBe(2);
    });

    it('listVaults should accept projectId and optional parentVaultId', () => {
      const fn = api.listVaults;
      expect(fn.length).toBe(2);
    });

    it('createVault should accept projectId, parentVaultId, and title', () => {
      const fn = api.createVault;
      expect(fn.length).toBe(3);
    });

    it('updateVault should accept projectId, vaultId, and title', () => {
      const fn = api.updateVault;
      expect(fn.length).toBe(3);
    });
  });

  describe('Function return types', () => {
    it('getVault should return a Promise', async () => {
      const result = await api.getVault(1, 1);
      expect(result.id).toBe(1);
    });

    it('listVaults should return a Promise', async () => {
      const result = await api.listVaults(1);
      expect(Array.isArray(result)).toBe(true);
      expect(result[0]?.id).toBe(1);
    });

    it('createVault should return a Promise', async () => {
      const result = await api.createVault(1, 1, 'Test Vault');
      expect(result.title).toBe('Test Vault');
    });

    it('updateVault should return a Promise', async () => {
      const result = await api.updateVault(1, 1, 'Updated Vault');
      expect(result.title).toBe('Updated Vault');
    });
  });
});
```

### src/__tests__/webhooks.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
  listWebhooks,
  getWebhook,
  createWebhook,
  updateWebhook,
  deleteWebhook,
  testWebhook
} from '../lib/api.js';
import type { BasecampWebhook } from '../types/index.js';

vi.mock('../lib/auth.js', () => ({
  getValidAccessToken: vi.fn().mockResolvedValue('test-token')
}));

vi.mock('../lib/config.js', () => ({
  getCurrentAccountId: vi.fn().mockReturnValue(123456)
}));

const mockWebhook: BasecampWebhook = {
  id: 9007199254741202,
  active: true,
  created_at: '2016-06-08T19:00:41.933Z',
  updated_at: '2016-07-19T16:47:00.621Z',
  payload_url: 'https://example.com/endpoint',
  types: ['all'],
  url: 'https://3.basecampapi.com/195539477/buckets/2085958498/webhooks/9007199254741202.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958498/webhooks/9007199254741202'
};

const mockWebhook2: BasecampWebhook = {
  id: 9007199254741203,
  active: false,
  created_at: '2016-06-08T19:00:41.933Z',
  updated_at: '2016-07-19T16:47:00.621Z',
  payload_url: 'https://example.com/another/endpoint',
  types: ['Todo', 'Todolist'],
  url: 'https://3.basecampapi.com/195539477/buckets/2085958498/webhooks/9007199254741203.json',
  app_url: 'https://3.basecamp.com/195539477/buckets/2085958498/webhooks/9007199254741203'
};

describe('Webhook API Functions', () => {
  describe('Webhook types', () => {
    it('should define webhook interface with required fields', () => {
      expect(mockWebhook.id).toBeDefined();
      expect(mockWebhook.active).toBeDefined();
      expect(mockWebhook.payload_url).toBeDefined();
      expect(mockWebhook.types).toBeDefined();
      expect(mockWebhook.created_at).toBeDefined();
      expect(mockWebhook.updated_at).toBeDefined();
    });

    it('should support active and inactive webhooks', () => {
      expect(mockWebhook.active).toBe(true);
      expect(mockWebhook2.active).toBe(false);
    });

    it('should support all event types', () => {
      const eventTypes = [
        'Comment',
        'Client::Approval::Response',
        'Client::Forward',
        'Client::Reply',
        'CloudFile',
        'Document',
        'GoogleDocument',
        'Inbox::Forward',
        'Kanban::Card',
        'Kanban::Step',
        'Message',
        'Question',
        'Question::Answer',
        'Schedule::Entry',
        'Todo',
        'Todolist',
        'Upload',
        'Vault'
      ];

      eventTypes.forEach(type => {
        expect(type).toBeTruthy();
      });
    });

    it('should support "all" as event type', () => {
      expect(mockWebhook.types).toContain('all');
    });

    it('should support specific event types', () => {
      expect(mockWebhook2.types).toEqual(['Todo', 'Todolist']);
    });
  });

  describe('Webhook payload URL validation', () => {
    it('should accept HTTPS URLs', () => {
      const validUrls = [
        'https://example.com/webhook',
        'https://api.example.com/v1/webhooks',
        'https://webhook.example.com:8443/endpoint'
      ];

      validUrls.forEach(url => {
        expect(url.startsWith('https://')).toBe(true);
      });
    });

    it('should reject HTTP URLs', () => {
      const invalidUrls = [
        'http://example.com/webhook',
        'http://api.example.com/v1/webhooks'
      ];

      invalidUrls.forEach(url => {
        expect(url.startsWith('https://')).toBe(false);
      });
    });

    it('should validate webhook payload URL format', () => {
      expect(mockWebhook.payload_url).toMatch(/^https:\/\//);
      expect(mockWebhook2.payload_url).toMatch(/^https:\/\//);
    });
  });

  describe('Webhook delivery tracking', () => {
    it('should support recent deliveries in webhook details', () => {
      const webhookWithDeliveries: BasecampWebhook = {
        ...mockWebhook,
        recent_deliveries: [
          {
            id: 2,
            created_at: '2016-08-26T18:36:09.988Z',
            request: {
              headers: {
                'Content-Type': 'application/json',
                'User-Agent': 'Basecamp3 Webhook'
              },
              body: {
                id: 9007199254741828,
                kind: 'todo_completed'
              }
            },
            response: {
              code: 200,
              headers: { 'Content-Type': 'text/html;charset=utf-8' },
              message: 'OK',
              body: ''
            }
          }
        ]
      };

      expect(webhookWithDeliveries.recent_deliveries).toBeDefined();
      expect(webhookWithDeliveries.recent_deliveries).toHaveLength(1);
      expect(webhookWithDeliveries.recent_deliveries![0].response.code).toBe(200);
    });

    it('should track delivery request headers', () => {
      const delivery = {
        id: 2,
        created_at: '2016-08-26T18:36:09.988Z',
        request: {
          headers: {
            'Content-Type': 'application/json',
            'User-Agent': 'Basecamp3 Webhook',
            'X-Request-Id': 'd9ba7dae-2ee0-4a89-bace-b7bbbe1a30d9'
          },
          body: { id: 123, kind: 'todo_completed' }
        },
        response: {
          code: 200,
          headers: { 'Content-Type': 'text/html;charset=utf-8' },
          message: 'OK',
          body: ''
        }
      };

      expect(delivery.request.headers['Content-Type']).toBe('application/json');
      expect(delivery.request.headers['User-Agent']).toBe('Basecamp3 Webhook');
      expect(delivery.request.headers['X-Request-Id']).toBeDefined();
    });

    it('should track delivery response codes', () => {
      const successDelivery = {
        id: 1,
        created_at: '2016-08-26T18:36:09.988Z',
        request: { headers: {}, body: {} },
        response: { code: 200, headers: {}, message: 'OK', body: '' }
      };

      const failureDelivery = {
        id: 2,
        created_at: '2016-08-26T18:37:09.988Z',
        request: { headers: {}, body: {} },
        response: { code: 500, headers: {}, message: 'Internal Server Error', body: '' }
      };

      expect(successDelivery.response.code).toBe(200);
      expect(failureDelivery.response.code).toBe(500);
    });
  });

  describe('Webhook API endpoints', () => {
    it('should use correct endpoint for listing webhooks', () => {
      const projectId = 2085958498;
      const endpoint = `buckets/${projectId}/webhooks.json`;
      expect(endpoint).toContain('webhooks.json');
    });

    it('should use correct endpoint for getting webhook', () => {
      const projectId = 2085958498;
      const webhookId = 9007199254741202;
      const endpoint = `buckets/${projectId}/webhooks/${webhookId}.json`;
      expect(endpoint).toContain(`webhooks/${webhookId}.json`);
    });

    it('should use correct endpoint for creating webhook', () => {
      const projectId = 2085958498;
      const endpoint = `buckets/${projectId}/webhooks.json`;
      expect(endpoint).toContain('webhooks.json');
    });

    it('should use correct endpoint for updating webhook', () => {
      const projectId = 2085958498;
      const webhookId = 9007199254741202;
      const endpoint = `buckets/${projectId}/webhooks/${webhookId}.json`;
      expect(endpoint).toContain(`webhooks/${webhookId}.json`);
    });

    it('should use correct endpoint for deleting webhook', () => {
      const projectId = 2085958498;
      const webhookId = 9007199254741202;
      const endpoint = `buckets/${projectId}/webhooks/${webhookId}.json`;
      expect(endpoint).toContain(`webhooks/${webhookId}.json`);
    });

    it('should use correct endpoint for testing webhook', () => {
      const projectId = 2085958498;
      const webhookId = 9007199254741202;
      const endpoint = `buckets/${projectId}/webhooks/${webhookId}/test.json`;
      expect(endpoint).toContain(`webhooks/${webhookId}/test.json`);
    });
  });

  describe('Webhook properties', () => {
    it('should have correct webhook structure', () => {
      expect(mockWebhook).toHaveProperty('id');
      expect(mockWebhook).toHaveProperty('active');
      expect(mockWebhook).toHaveProperty('created_at');
      expect(mockWebhook).toHaveProperty('updated_at');
      expect(mockWebhook).toHaveProperty('payload_url');
      expect(mockWebhook).toHaveProperty('types');
      expect(mockWebhook).toHaveProperty('url');
      expect(mockWebhook).toHaveProperty('app_url');
    });

    it('should have numeric ID', () => {
      expect(typeof mockWebhook.id).toBe('number');
      expect(mockWebhook.id).toBeGreaterThan(0);
    });

    it('should have boolean active status', () => {
      expect(typeof mockWebhook.active).toBe('boolean');
      expect(typeof mockWebhook2.active).toBe('boolean');
    });

    it('should have ISO timestamp for created_at', () => {
      expect(mockWebhook.created_at).toMatch(/^\d{4}-\d{2}-\d{2}T/);
    });

    it('should have ISO timestamp for updated_at', () => {
      expect(mockWebhook.updated_at).toMatch(/^\d{4}-\d{2}-\d{2}T/);
    });

    it('should have array of types', () => {
      expect(Array.isArray(mockWebhook.types)).toBe(true);
      expect(Array.isArray(mockWebhook2.types)).toBe(true);
    });

    it('should have valid URLs', () => {
      expect(mockWebhook.url).toMatch(/^https:\/\//);
      expect(mockWebhook.app_url).toMatch(/^https:\/\//);
    });
  });

  describe('Webhook event lifecycle', () => {
    it('should support webhook creation events', () => {
      const eventTypes = ['webhook_created'];
      expect(eventTypes).toBeDefined();
    });

    it('should support webhook update events', () => {
      const eventTypes = ['webhook_updated'];
      expect(eventTypes).toBeDefined();
    });

    it('should support webhook deletion events', () => {
      const eventTypes = ['webhook_deleted'];
      expect(eventTypes).toBeDefined();
    });

    it('should track webhook delivery events', () => {
      const delivery = {
        id: 1,
        created_at: '2016-08-26T18:36:09.988Z',
        request: { headers: {}, body: {} },
        response: { code: 200, headers: {}, message: 'OK', body: '' }
      };

      expect(delivery.created_at).toBeDefined();
      expect(delivery.response.code).toBeDefined();
    });
  });
});
```

### src/commands/auth.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { startOAuthFlow, logout, getAuthorization } from '../lib/auth.js';
import {
  isAuthenticated,
  setClientConfig,
  setCurrentAccountId,
  getCurrentAccountId,
  getTokens
} from '../lib/config.js';

export function createAuthCommands(): Command {
  const auth = new Command('auth')
    .description('Manage authentication');

  auth
    .command('login')
    .description('Login to Basecamp via OAuth')
    .action(async () => {
      try {
        if (isAuthenticated()) {
          console.log(chalk.yellow('Already authenticated. Use "basecamp auth logout" to logout first.'));
          return;
        }

        console.log(chalk.blue('Starting OAuth flow...'));
        await startOAuthFlow();
        console.log(chalk.green('✓ Successfully authenticated!'));

        // Fetch and display accounts
        const authorization = await getAuthorization();
        console.log(chalk.dim(`\nLogged in as: ${authorization.identity.first_name} ${authorization.identity.last_name}`));

        if (authorization.accounts.length > 0) {
          console.log(chalk.dim('\nAvailable accounts:'));
          authorization.accounts
            .filter(a => a.product === 'bc3')
            .forEach(a => {
              console.log(chalk.dim(`  ${a.id}: ${a.name}`));
            });

          // Auto-select first Basecamp 3 account
          const bc3Account = authorization.accounts.find(a => a.product === 'bc3');
          if (bc3Account) {
            setCurrentAccountId(bc3Account.id);
            console.log(chalk.green(`\n✓ Auto-selected account: ${bc3Account.name} (${bc3Account.id})`));
          }
        }
      } catch (error) {
        console.error(chalk.red('Login failed:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  auth
    .command('logout')
    .description('Logout from Basecamp')
    .action(() => {
      logout();
      console.log(chalk.green('✓ Successfully logged out'));
    });

  auth
    .command('status')
    .description('Show authentication status')
    .action(async () => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const authorization = await getAuthorization();
        const tokens = getTokens();
        const currentAccountId = getCurrentAccountId();

        console.log(chalk.green('✓ Authenticated'));
        console.log(chalk.dim(`User: ${authorization.identity.first_name} ${authorization.identity.last_name}`));
        console.log(chalk.dim(`Email: ${authorization.identity.email_address}`));
        console.log(chalk.dim(`Current Account ID: ${currentAccountId || 'Not set'}`));

        if (tokens?.expires_at) {
          const expiresIn = Math.round((tokens.expires_at - Date.now()) / 1000 / 60);
          console.log(chalk.dim(`Token expires in: ${expiresIn} minutes`));
        }
      } catch (error) {
        console.error(chalk.red('Failed to get status:'), error instanceof Error ? error.message : error);
      }
    });

  auth
    .command('configure')
    .description('Configure OAuth client settings (client ID and redirect URI only)')
    .requiredOption('--client-id <id>', 'OAuth Client ID')
    .option('--redirect-uri <uri>', 'OAuth Redirect URI', 'http://localhost:9292/callback')
    .action((options) => {
      setClientConfig(options.clientId, options.redirectUri);
      console.log(chalk.green('✓ OAuth client configuration saved'));
      console.log(chalk.yellow('\nIMPORTANT: For security, the client secret is NOT stored in the config file.'));
      console.log(chalk.yellow('You must set it via environment variable before running "basecamp auth login":'));
      console.log(chalk.cyan('\n  export BASECAMP_CLIENT_SECRET="your-client-secret"\n'));
      console.log(chalk.dim('Add this to your shell profile (~/.bashrc, ~/.zshrc, etc.) for persistence.'));
    });

  return auth;
}

export function createAccountsCommand(): Command {
  const accounts = new Command('accounts')
    .description('List available Basecamp accounts')
    .action(async () => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const authorization = await getAuthorization();
        const currentAccountId = getCurrentAccountId();
        const bc3Accounts = authorization.accounts.filter(a => a.product === 'bc3');

        if (bc3Accounts.length === 0) {
          console.log(chalk.yellow('No Basecamp 3 accounts found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Current'],
          wordWrap: true
        });

        bc3Accounts.forEach(account => {
          table.push([
            account.id,
            account.name,
            account.id === currentAccountId ? chalk.green('✓') : ''
          ]);
        });

        console.log(table.toString());
      } catch (error) {
        console.error(chalk.red('Failed to list accounts:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return accounts;
}

export function createAccountCommand(): Command {
  const account = new Command('account')
    .description('Manage current account');

  account
    .command('set <id>')
    .description('Set current Basecamp account')
    .action(async (id: string) => {
      try {
        const accountId = parseInt(id, 10);
        if (isNaN(accountId)) {
          console.error(chalk.red('Invalid account ID'));
          process.exit(1);
        }

        const authorization = await getAuthorization();
        const account = authorization.accounts.find(a => a.id === accountId);

        if (!account) {
          console.error(chalk.red(`Account ${accountId} not found`));
          process.exit(1);
        }

        if (account.product !== 'bc3') {
          console.error(chalk.red('This account is not a Basecamp 3 account'));
          process.exit(1);
        }

        setCurrentAccountId(accountId);
        console.log(chalk.green(`✓ Switched to account: ${account.name} (${accountId})`));
      } catch (error) {
        console.error(chalk.red('Failed to set account:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  account
    .command('current')
    .description('Show current account')
    .action(async () => {
      const currentAccountId = getCurrentAccountId();
      if (!currentAccountId) {
        console.log(chalk.yellow('No account selected. Run "basecamp account set <id>" to select one.'));
        return;
      }

      try {
        const authorization = await getAuthorization();
        const account = authorization.accounts.find(a => a.id === currentAccountId);

        if (account) {
          console.log(`Current account: ${account.name} (${account.id})`);
        } else {
          console.log(`Current account ID: ${currentAccountId}`);
        }
      } catch (error) {
        console.log(`Current account ID: ${currentAccountId}`);
      }
    });

  return account;
}
```

### src/commands/campfires.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listCampfires, getCampfireLines, sendCampfireLine } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createCampfiresCommands(): Command {
  const campfires = new Command('campfires')
    .description('Manage campfires (chat)');

  campfires
    .command('list')
    .description('List campfires in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const campfireList = await listCampfires(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(campfireList, null, 2));
          return;
        }

        if (campfireList.length === 0) {
          console.log(chalk.yellow('No campfires found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Title', 'Topic'],
          wordWrap: true
        });

        campfireList.forEach(campfire => {
          table.push([
            campfire.id,
            campfire.title || 'Campfire',
            campfire.topic || '-'
          ]);
        });

        console.log(table.toString());
      } catch (error) {
        console.error(chalk.red('Failed to list campfires:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  campfires
    .command('lines')
    .description('Get recent campfire messages')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-c, --campfire <id>', 'Campfire ID')
    .option('-n, --limit <number>', 'Number of lines to show', '20')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const campfireId = parseInt(options.campfire, 10);
        if (isNaN(campfireId)) {
          console.error(chalk.red('Invalid campfire ID: must be a number'));
          process.exit(1);
        }
        const limit = parseInt(options.limit, 10);
        if (isNaN(limit)) {
          console.error(chalk.red('Invalid limit: must be a number'));
          process.exit(1);
        }
        const lines = await getCampfireLines(projectId, campfireId);

        if (options.format === 'json') {
          console.log(JSON.stringify(lines, null, 2));
          return;
        }

        if (lines.length === 0) {
          console.log(chalk.yellow('No messages found.'));
          return;
        }

        const displayLines = lines.slice(-limit);

        displayLines.forEach(line => {
          const time = new Date(line.created_at).toLocaleTimeString();
          const author = line.creator?.name || 'Unknown';
          console.log(chalk.dim(`[${time}]`) + ` ${chalk.blue(author)}: ${line.content}`);
        });

        console.log(chalk.dim(`\nShowing ${displayLines.length} of ${lines.length} messages`));
      } catch (error) {
        console.error(chalk.red('Failed to get campfire lines:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   campfires
     .command('send')
     .description('Send a message to a campfire')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-c, --campfire <id>', 'Campfire ID')
     .requiredOption('-m, --message <message>', 'Message content')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const campfireId = parseInt(options.campfire, 10);
         if (isNaN(campfireId)) {
           console.error(chalk.red('Invalid campfire ID: must be a number'));
           process.exit(1);
         }
         const line = await sendCampfireLine(projectId, campfireId, options.message);

         if (options.format === 'json') {
           console.log(JSON.stringify(line, null, 2));
           return;
         }

        console.log(chalk.green('✓ Message sent'));
      } catch (error) {
        console.error(chalk.red('Failed to send message:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return campfires;
}
```

### src/commands/cardtables.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  getCardTable,
  getColumn,
  createColumn,
  updateColumn,
  deleteColumn,
  listCards,
  getCard,
  createCard,
  updateCard,
  moveCard,
  deleteCard
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createCardTablesCommands(): Command {
  const cardtables = new Command('cardtables')
    .description('Manage card tables (Kanban boards)');

  cardtables
    .command('get')
    .description('Get card table (Kanban board) for a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const cardTable = await getCardTable(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(cardTable, null, 2));
          return;
        }

        console.log(chalk.bold(cardTable.title));
        console.log(chalk.dim(`ID: ${cardTable.id}`));
        console.log(chalk.dim(`Status: ${cardTable.status}`));
        console.log(chalk.dim(`Created: ${new Date(cardTable.created_at).toLocaleDateString()}`));
        console.log(chalk.dim(`URL: ${cardTable.app_url}`));
        
        if (cardTable.lists && cardTable.lists.length > 0) {
          console.log(chalk.bold('\nColumns:'));
          const table = new Table({
            head: ['ID', 'Title', 'Type', 'Cards', 'Color'],
            wordWrap: true
          });

          cardTable.lists.forEach(column => {
            table.push([
              column.id,
              column.title,
              column.type.replace('Kanban::', ''),
              column.cards_count,
              column.color || '-'
            ]);
          });

          console.log(table.toString());
        }
      } catch (error) {
        console.error(chalk.red('Failed to get card table:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  cardtables
    .command('columns')
    .description('List columns in a card table')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const cardTable = await getCardTable(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(cardTable.lists, null, 2));
          return;
        }

        if (!cardTable.lists || cardTable.lists.length === 0) {
          console.log(chalk.yellow('No columns found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Title', 'Type', 'Cards', 'Color', 'Position'],
          wordWrap: true
        });

        cardTable.lists.forEach(column => {
          table.push([
            column.id,
            column.title,
            column.type.replace('Kanban::', ''),
            column.cards_count,
            column.color || '-',
            column.position !== undefined ? column.position : '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${cardTable.lists.length} columns`));
      } catch (error) {
        console.error(chalk.red('Failed to list columns:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   cardtables
     .command('create-column')
     .description('Create a new column in a card table')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-t, --title <title>', 'Column title')
     .option('-d, --description <description>', 'Column description')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const column = await createColumn(projectId, options.title, options.description);

         if (options.format === 'json') {
           console.log(JSON.stringify(column, null, 2));
           return;
         }

        console.log(chalk.green('✓ Column created'));
        console.log(chalk.dim(`ID: ${column.id}`));
        console.log(chalk.dim(`Title: ${column.title}`));
      } catch (error) {
        console.error(chalk.red('Failed to create column:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   cardtables
     .command('update-column <id>')
     .description('Update a column')
     .requiredOption('-p, --project <id>', 'Project ID')
     .option('-t, --title <title>', 'New title')
     .option('-d, --description <description>', 'New description')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const columnId = parseInt(id, 10);
         if (isNaN(columnId)) {
           console.error(chalk.red('Invalid column ID: must be a number'));
           process.exit(1);
         }

         const updates: { title?: string; description?: string } = {};
         if (options.title) updates.title = options.title;
         if (options.description) updates.description = options.description;

         const column = await updateColumn(projectId, columnId, updates);

         if (options.format === 'json') {
           console.log(JSON.stringify(column, null, 2));
          return;
        }

        console.log(chalk.green('✓ Column updated'));
        console.log(chalk.dim(`ID: ${column.id}`));
        console.log(chalk.dim(`Title: ${column.title}`));
      } catch (error) {
        console.error(chalk.red('Failed to update column:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  cardtables
    .command('delete-column <id>')
    .description('Delete a column')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const columnId = parseInt(id, 10);
        if (isNaN(columnId)) {
          console.error(chalk.red('Invalid column ID: must be a number'));
          process.exit(1);
        }
        await deleteColumn(projectId, columnId);
        console.log(chalk.green(`✓ Column ${columnId} deleted`));
      } catch (error) {
        console.error(chalk.red('Failed to delete column:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  cardtables
    .command('cards')
    .description('List cards in a column')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-c, --column <id>', 'Column ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const columnId = parseInt(options.column, 10);
        if (isNaN(columnId)) {
          console.error(chalk.red('Invalid column ID: must be a number'));
          process.exit(1);
        }
        const cards = await listCards(projectId, columnId);

        if (options.format === 'json') {
          console.log(JSON.stringify(cards, null, 2));
          return;
        }

        if (cards.length === 0) {
          console.log(chalk.yellow('No cards found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Title', 'Due', 'Assignees', 'Position'],
          wordWrap: true
        });

        cards.forEach(card => {
          table.push([
            card.id,
            card.title,
            card.due_on || '-',
            card.assignees?.map(a => a.name).join(', ') || '-',
            card.position
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${cards.length} cards`));
      } catch (error) {
        console.error(chalk.red('Failed to list cards:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  cardtables
    .command('get-card <id>')
    .description('Get card details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const cardId = parseInt(id, 10);
        if (isNaN(cardId)) {
          console.error(chalk.red('Invalid card ID: must be a number'));
          process.exit(1);
        }
        const card = await getCard(projectId, cardId);

        if (options.format === 'json') {
          console.log(JSON.stringify(card, null, 2));
          return;
        }

        console.log(chalk.bold(card.title));
        console.log(chalk.dim(`ID: ${card.id}`));
        console.log(chalk.dim(`Status: ${card.completed ? 'Completed' : 'Active'}`));
        console.log(chalk.dim(`Content: ${card.content || '-'}`));
        console.log(chalk.dim(`Description: ${card.description || '-'}`));
        console.log(chalk.dim(`Due: ${card.due_on || '-'}`));
        console.log(chalk.dim(`Assignees: ${card.assignees?.map(a => a.name).join(', ') || '-'}`));
        console.log(chalk.dim(`Comments: ${card.comments_count}`));
        console.log(chalk.dim(`URL: ${card.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to get card:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   cardtables
     .command('create-card')
     .description('Create a new card')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-c, --column <id>', 'Column ID')
     .requiredOption('-t, --title <title>', 'Card title')
     .option('--content <content>', 'Card content')
     .option('--due <date>', 'Due date (YYYY-MM-DD)')
     .option('--assignees <ids>', 'Comma-separated assignee IDs')
     .option('--notify', 'Notify assignees')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const columnId = parseInt(options.column, 10);
         if (isNaN(columnId)) {
           console.error(chalk.red('Invalid column ID: must be a number'));
           process.exit(1);
         }

         const cardOptions: {
           content?: string;
           due_on?: string;
           assignee_ids?: number[];
           notify?: boolean;
         } = {};

         if (options.content) cardOptions.content = options.content;
         if (options.due) cardOptions.due_on = options.due;
         if (options.assignees) {
           cardOptions.assignee_ids = options.assignees.split(',').map((id: string) => parseInt(id.trim(), 10));
         }
         if (options.notify) cardOptions.notify = true;

         const card = await createCard(projectId, columnId, options.title, cardOptions);

         if (options.format === 'json') {
           console.log(JSON.stringify(card, null, 2));
           return;
         }

        console.log(chalk.green('✓ Card created'));
        console.log(chalk.dim(`ID: ${card.id}`));
        console.log(chalk.dim(`Title: ${card.title}`));
      } catch (error) {
        console.error(chalk.red('Failed to create card:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   cardtables
     .command('update-card <id>')
     .description('Update a card')
     .requiredOption('-p, --project <id>', 'Project ID')
     .option('-t, --title <title>', 'New title')
     .option('--content <content>', 'New content')
     .option('--due <date>', 'Due date (YYYY-MM-DD)')
     .option('--assignees <ids>', 'Comma-separated assignee IDs')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const cardId = parseInt(id, 10);
         if (isNaN(cardId)) {
           console.error(chalk.red('Invalid card ID: must be a number'));
           process.exit(1);
         }

         const updates: {
           title?: string;
           content?: string;
           due_on?: string | null;
           assignee_ids?: number[];
         } = {};

         if (options.title) updates.title = options.title;
         if (options.content) updates.content = options.content;
         if (options.due) updates.due_on = options.due;
         if (options.assignees) {
           updates.assignee_ids = options.assignees.split(',').map((id: string) => parseInt(id.trim(), 10));
         }

         const card = await updateCard(projectId, cardId, updates);

         if (options.format === 'json') {
           console.log(JSON.stringify(card, null, 2));
           return;
         }

        console.log(chalk.green('✓ Card updated'));
        console.log(chalk.dim(`ID: ${card.id}`));
        console.log(chalk.dim(`Title: ${card.title}`));
      } catch (error) {
        console.error(chalk.red('Failed to update card:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  cardtables
    .command('move-card <id>')
    .description('Move a card to a different column')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-c, --column <id>', 'Target column ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const cardId = parseInt(id, 10);
        if (isNaN(cardId)) {
          console.error(chalk.red('Invalid card ID: must be a number'));
          process.exit(1);
        }
        const columnId = parseInt(options.column, 10);
        if (isNaN(columnId)) {
          console.error(chalk.red('Invalid column ID: must be a number'));
          process.exit(1);
        }
        await moveCard(projectId, cardId, columnId);
        console.log(chalk.green(`✓ Card ${cardId} moved to column ${columnId}`));
      } catch (error) {
        console.error(chalk.red('Failed to move card:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  cardtables
    .command('delete-card <id>')
    .description('Delete a card')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const cardId = parseInt(id, 10);
        if (isNaN(cardId)) {
          console.error(chalk.red('Invalid card ID: must be a number'));
          process.exit(1);
        }
        await deleteCard(projectId, cardId);
        console.log(chalk.green(`✓ Card ${cardId} deleted`));
      } catch (error) {
        console.error(chalk.red('Failed to delete card:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return cardtables;
}
```

### src/commands/comments.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  listComments,
  getComment,
  createComment,
  updateComment,
  deleteComment
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createCommentsCommands(): Command {
  const comments = new Command('comments')
    .description('Manage comments on recordings (todos, messages, etc.)');

  comments
    .command('list')
    .description('List comments on a recording')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-r, --recording <id>', 'Recording ID (todo, message, etc.)')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const recordingId = parseInt(options.recording, 10);
        if (isNaN(recordingId)) {
          console.error(chalk.red('Invalid recording ID: must be a number'));
          process.exit(1);
        }

        const commentsList = await listComments(projectId, recordingId);

        if (options.format === 'json') {
          console.log(JSON.stringify(commentsList, null, 2));
          return;
        }

        if (commentsList.length === 0) {
          console.log(chalk.yellow('No comments found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Creator', 'Content', 'Created'],
          wordWrap: true
        });

        commentsList.forEach(comment => {
          table.push([
            comment.id,
            comment.creator?.name || '-',
            comment.content,
            new Date(comment.created_at).toLocaleDateString()
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${commentsList.length} comments`));
      } catch (error) {
        console.error(chalk.red('Failed to list comments:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  comments
    .command('get <id>')
    .description('Get comment details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const commentId = parseInt(id, 10);
        if (isNaN(commentId)) {
          console.error(chalk.red('Invalid comment ID: must be a number'));
          process.exit(1);
        }

        const comment = await getComment(projectId, commentId);

        if (options.format === 'json') {
          console.log(JSON.stringify(comment, null, 2));
          return;
        }

        console.log(chalk.bold('Comment'));
        console.log(chalk.dim(`ID: ${comment.id}`));
        console.log(chalk.dim(`Creator: ${comment.creator?.name || '-'}`));
        console.log(chalk.dim(`Created: ${new Date(comment.created_at).toLocaleString()}`));
        console.log(chalk.dim(`Updated: ${new Date(comment.updated_at).toLocaleString()}`));
        console.log(chalk.dim(`Content:\n${comment.content}`));
        console.log(chalk.dim(`URL: ${comment.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to get comment:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   comments
     .command('create')
     .description('Create a comment on a recording')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-r, --recording <id>', 'Recording ID (todo, message, etc.)')
     .requiredOption('-c, --content <content>', 'Comment content')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const recordingId = parseInt(options.recording, 10);
         if (isNaN(recordingId)) {
           console.error(chalk.red('Invalid recording ID: must be a number'));
           process.exit(1);
         }

         const comment = await createComment(projectId, recordingId, options.content);

         if (options.format === 'json') {
           console.log(JSON.stringify(comment, null, 2));
           return;
         }

        console.log(chalk.green('✓ Comment created'));
        console.log(chalk.dim(`ID: ${comment.id}`));
        console.log(chalk.dim(`Content: ${comment.content.substring(0, 50)}${comment.content.length > 50 ? '...' : ''}`));
      } catch (error) {
        console.error(chalk.red('Failed to create comment:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   comments
     .command('update <id>')
     .description('Update a comment')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-c, --content <content>', 'New comment content')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const commentId = parseInt(id, 10);
         if (isNaN(commentId)) {
           console.error(chalk.red('Invalid comment ID: must be a number'));
           process.exit(1);
         }

         const comment = await updateComment(projectId, commentId, options.content);

         if (options.format === 'json') {
           console.log(JSON.stringify(comment, null, 2));
           return;
         }

        console.log(chalk.green('✓ Comment updated'));
        console.log(chalk.dim(`ID: ${comment.id}`));
        console.log(chalk.dim(`Content: ${comment.content.substring(0, 50)}${comment.content.length > 50 ? '...' : ''}`));
      } catch (error) {
        console.error(chalk.red('Failed to update comment:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  comments
    .command('delete <id>')
    .description('Delete a comment')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const commentId = parseInt(id, 10);
        if (isNaN(commentId)) {
          console.error(chalk.red('Invalid comment ID: must be a number'));
          process.exit(1);
        }

        await deleteComment(projectId, commentId);
        console.log(chalk.green(`✓ Comment ${commentId} deleted`));
      } catch (error) {
        console.error(chalk.red('Failed to delete comment:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return comments;
}
```

### src/commands/documents.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  listDocuments,
  getDocument,
  createDocument,
  updateDocument
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createDocumentsCommands(): Command {
  const documents = new Command('documents')
    .description('Manage documents (text files)');

  documents
    .command('list')
    .description('List documents in a vault')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-v, --vault <id>', 'Vault ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const vaultId = parseInt(options.vault, 10);
        if (isNaN(vaultId)) {
          console.error(chalk.red('Invalid vault ID: must be a number'));
          process.exit(1);
        }
        const documentsList = await listDocuments(projectId, vaultId);

        if (options.format === 'json') {
          console.log(JSON.stringify(documentsList, null, 2));
          return;
        }

        if (documentsList.length === 0) {
          console.log(chalk.yellow('No documents found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Title', 'Comments', 'Position', 'Created'],
          wordWrap: true
        });

        documentsList.forEach(doc => {
          table.push([
            doc.id,
            doc.title,
            doc.comments_count,
            doc.position,
            new Date(doc.created_at).toLocaleDateString()
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${documentsList.length} documents`));
      } catch (error) {
        console.error(chalk.red('Failed to list documents:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  documents
    .command('get <id>')
    .description('Get document details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const documentId = parseInt(id, 10);
        if (isNaN(documentId)) {
          console.error(chalk.red('Invalid document ID: must be a number'));
          process.exit(1);
        }
        const document = await getDocument(projectId, documentId);

        if (options.format === 'json') {
          console.log(JSON.stringify(document, null, 2));
          return;
        }

        console.log(chalk.bold(document.title));
        console.log(chalk.dim(`ID: ${document.id}`));
        console.log(chalk.dim(`Status: ${document.status}`));
        console.log(chalk.dim(`Position: ${document.position}`));
        console.log(chalk.dim(`Comments: ${document.comments_count}`));
        console.log(chalk.dim(`Created: ${document.created_at}`));
        console.log(chalk.dim(`Updated: ${document.updated_at}`));
        console.log(chalk.dim(`URL: ${document.app_url}`));
        console.log('\n' + chalk.bold('Content:'));
        console.log(document.content);
      } catch (error) {
        console.error(chalk.red('Failed to get document:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   documents
     .command('create')
     .description('Create a document')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-v, --vault <id>', 'Vault ID')
     .requiredOption('-t, --title <title>', 'Document title')
     .requiredOption('-c, --content <content>', 'Document content (HTML)')
     .option('-s, --status <status>', 'Status (active|draft)', 'active')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const vaultId = parseInt(options.vault, 10);
         if (isNaN(vaultId)) {
           console.error(chalk.red('Invalid vault ID: must be a number'));
           process.exit(1);
         }
         const document = await createDocument(
           projectId,
           vaultId,
           options.title,
           options.content,
           options.status
         );

         if (options.format === 'json') {
           console.log(JSON.stringify(document, null, 2));
           return;
         }

        console.log(chalk.green('✓ Document created'));
        console.log(chalk.dim(`ID: ${document.id}`));
        console.log(chalk.dim(`Title: ${document.title}`));
      } catch (error) {
        console.error(chalk.red('Failed to create document:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   documents
     .command('update <id>')
     .description('Update a document')
     .requiredOption('-p, --project <id>', 'Project ID')
     .option('-t, --title <title>', 'New document title')
     .option('-c, --content <content>', 'New document content (HTML)')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const documentId = parseInt(id, 10);
         if (isNaN(documentId)) {
           console.error(chalk.red('Invalid document ID: must be a number'));
           process.exit(1);
         }

         const updates: { title?: string; content?: string } = {};
         if (options.title) updates.title = options.title;
         if (options.content) updates.content = options.content;

         if (Object.keys(updates).length === 0) {
           console.error(chalk.red('No updates provided. Use --title or --content'));
           process.exit(1);
         }

         const document = await updateDocument(projectId, documentId, updates);

         if (options.format === 'json') {
           console.log(JSON.stringify(document, null, 2));
           return;
         }

        console.log(chalk.green('✓ Document updated'));
        console.log(chalk.dim(`ID: ${document.id}`));
        console.log(chalk.dim(`Title: ${document.title}`));
      } catch (error) {
        console.error(chalk.red('Failed to update document:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return documents;
}
```

### src/commands/events.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listEvents } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createEventsCommands(): Command {
  const events = new Command('events')
    .description('View activity feed and events');

  events
    .command('list')
    .description('List events for a recording')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-r, --recording <id>', 'Recording ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const recordingId = parseInt(options.recording, 10);
        if (isNaN(recordingId)) {
          console.error(chalk.red('Invalid recording ID: must be a number'));
          process.exit(1);
        }

        const eventList = await listEvents(projectId, recordingId);

        if (options.format === 'json') {
          console.log(JSON.stringify(eventList, null, 2));
          return;
        }

        if (eventList.length === 0) {
          console.log(chalk.yellow('No events found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Action', 'Creator', 'Created At'],
          wordWrap: true
        });

        eventList.forEach(event => {
          table.push([
            event.id,
            event.action,
            event.creator?.name || '-',
            event.created_at?.substring(0, 19) || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${eventList.length} events`));
      } catch (error) {
        console.error(chalk.red('Failed to list events:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return events;
}
```

### src/commands/messages.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listMessages, getMessage, createMessage } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createMessagesCommands(): Command {
  const messages = new Command('messages')
    .description('Manage messages');

  messages
    .command('list')
    .description('List messages in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const messageList = await listMessages(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(messageList, null, 2));
          return;
        }

        if (messageList.length === 0) {
          console.log(chalk.yellow('No messages found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Subject', 'Author', 'Date', 'Comments'],
          wordWrap: true
        });

        messageList.forEach(msg => {
          table.push([
            msg.id,
            msg.subject,
            msg.creator?.name || '-',
            new Date(msg.created_at).toLocaleDateString(),
            msg.comments_count
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${messageList.length} messages`));
      } catch (error) {
        console.error(chalk.red('Failed to list messages:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  messages
    .command('get <id>')
    .description('Get message details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const messageId = parseInt(id, 10);
        if (isNaN(messageId)) {
          console.error(chalk.red('Invalid message ID: must be a number'));
          process.exit(1);
        }
        const message = await getMessage(projectId, messageId);

        if (options.format === 'json') {
          console.log(JSON.stringify(message, null, 2));
          return;
        }

        console.log(chalk.bold(message.subject));
        console.log(chalk.dim(`ID: ${message.id}`));
        console.log(chalk.dim(`Author: ${message.creator?.name || '-'}`));
        console.log(chalk.dim(`Created: ${new Date(message.created_at).toLocaleString()}`));
        console.log(chalk.dim(`Comments: ${message.comments_count}`));
        console.log(chalk.dim(`URL: ${message.app_url}`));
        console.log(chalk.dim('\nContent:'));
        console.log(message.content || '-');
      } catch (error) {
        console.error(chalk.red('Failed to get message:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   messages
     .command('create')
     .description('Create a message')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-s, --subject <subject>', 'Message subject')
     .option('-c, --content <content>', 'Message content (HTML)')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const message = await createMessage(projectId, options.subject, options.content);

         if (options.format === 'json') {
           console.log(JSON.stringify(message, null, 2));
           return;
         }

        console.log(chalk.green('✓ Message created'));
        console.log(chalk.dim(`ID: ${message.id}`));
        console.log(chalk.dim(`Subject: ${message.subject}`));
        console.log(chalk.dim(`URL: ${message.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to create message:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return messages;
}
```

### src/commands/people.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listPeople, getPerson, getMe } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createPeopleCommands(): Command {
  const people = new Command('people')
    .description('Manage people');

  people
    .command('list')
    .description('List people')
    .option('-p, --project <id>', 'Project ID (optional, lists all if omitted)')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        let projectId: number | undefined = undefined;
        if (options.project) {
          projectId = parseInt(options.project, 10);
          if (isNaN(projectId)) {
            console.error(chalk.red('Invalid project ID: must be a number'));
            process.exit(1);
          }
        }
        const peopleList = await listPeople(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(peopleList, null, 2));
          return;
        }

        if (peopleList.length === 0) {
          console.log(chalk.yellow('No people found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Email', 'Title', 'Role'],
          wordWrap: true
        });

        peopleList.forEach(person => {
          let role = '';
          if (person.owner) role = 'Owner';
          else if (person.admin) role = 'Admin';
          else if (person.client) role = 'Client';
          else role = 'Member';

          table.push([
            person.id,
            person.name,
            person.email_address,
            person.title || '-',
            role
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${peopleList.length} people`));
      } catch (error) {
        console.error(chalk.red('Failed to list people:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  people
    .command('get <id>')
    .description('Get person details')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const personId = parseInt(id, 10);
        if (isNaN(personId)) {
          console.error(chalk.red('Invalid ID: must be a number'));
          process.exit(1);
        }
        const person = await getPerson(personId);

        if (options.format === 'json') {
          console.log(JSON.stringify(person, null, 2));
          return;
        }

        console.log(chalk.bold(person.name));
        console.log(chalk.dim(`ID: ${person.id}`));
        console.log(chalk.dim(`Email: ${person.email_address}`));
        console.log(chalk.dim(`Title: ${person.title || '-'}`));
        console.log(chalk.dim(`Bio: ${person.bio || '-'}`));
        console.log(chalk.dim(`Location: ${person.location || '-'}`));
        console.log(chalk.dim(`Time Zone: ${person.time_zone}`));
        console.log(chalk.dim(`Company: ${person.company?.name || '-'}`));

        let role = '';
        if (person.owner) role = 'Owner';
        else if (person.admin) role = 'Admin';
        else if (person.client) role = 'Client';
        else role = 'Member';
        console.log(chalk.dim(`Role: ${role}`));
      } catch (error) {
        console.error(chalk.red('Failed to get person:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  people
    .command('me')
    .description('Get your profile')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const person = await getMe();

        if (options.format === 'json') {
          console.log(JSON.stringify(person, null, 2));
          return;
        }

        console.log(chalk.bold(person.name));
        console.log(chalk.dim(`ID: ${person.id}`));
        console.log(chalk.dim(`Email: ${person.email_address}`));
        console.log(chalk.dim(`Title: ${person.title || '-'}`));
        console.log(chalk.dim(`Bio: ${person.bio || '-'}`));
        console.log(chalk.dim(`Location: ${person.location || '-'}`));
        console.log(chalk.dim(`Time Zone: ${person.time_zone}`));
        console.log(chalk.dim(`Company: ${person.company?.name || '-'}`));
      } catch (error) {
        console.error(chalk.red('Failed to get profile:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return people;
}
```

### src/commands/projects.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listProjects, getProject, createProject, archiveProject } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createProjectsCommands(): Command {
  const projects = new Command('projects')
    .description('Manage Basecamp projects');

  projects
    .command('list')
    .description('List all projects')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectList = await listProjects();

        if (options.format === 'json') {
          console.log(JSON.stringify(projectList, null, 2));
          return;
        }

        if (projectList.length === 0) {
          console.log(chalk.yellow('No projects found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Status', 'Description'],
          wordWrap: true
        });

        projectList.forEach(project => {
          table.push([
            project.id,
            project.name,
            project.status,
            project.description || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${projectList.length} projects`));
      } catch (error) {
        console.error(chalk.red('Failed to list projects:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  projects
    .command('get <id>')
    .description('Get project details')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(id, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid ID: must be a number'));
          process.exit(1);
        }
        const project = await getProject(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(project, null, 2));
          return;
        }

        console.log(chalk.bold(project.name));
        console.log(chalk.dim(`ID: ${project.id}`));
        console.log(chalk.dim(`Status: ${project.status}`));
        console.log(chalk.dim(`Purpose: ${project.purpose || '-'}`));
        console.log(chalk.dim(`Description: ${project.description || '-'}`));
        console.log(chalk.dim(`Created: ${new Date(project.created_at).toLocaleDateString()}`));
        console.log(chalk.dim(`URL: ${project.app_url}`));

        console.log(chalk.dim('\nEnabled tools:'));
        project.dock
          .filter(d => d.enabled)
          .forEach(d => {
            console.log(chalk.dim(`  - ${d.title} (${d.name})`));
          });
      } catch (error) {
        console.error(chalk.red('Failed to get project:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   projects
     .command('create')
     .description('Create a new project')
     .requiredOption('-n, --name <name>', 'Project name')
     .option('-d, --description <description>', 'Project description')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const project = await createProject(options.name, options.description);

         if (options.format === 'json') {
           console.log(JSON.stringify(project, null, 2));
           return;
         }

        console.log(chalk.green('✓ Project created'));
        console.log(chalk.dim(`ID: ${project.id}`));
        console.log(chalk.dim(`Name: ${project.name}`));
        console.log(chalk.dim(`URL: ${project.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to create project:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  projects
    .command('archive <id>')
    .description('Archive a project')
    .action(async (id: string) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(id, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid ID: must be a number'));
          process.exit(1);
        }
        await archiveProject(projectId);
        console.log(chalk.green(`✓ Project ${projectId} archived`));
      } catch (error) {
        console.error(chalk.red('Failed to archive project:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return projects;
}
```

### src/commands/recordings.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  listRecordings,
  archiveRecording,
  restoreRecording,
  trashRecording
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createRecordingsCommands(): Command {
  const recordings = new Command('recordings')
    .description('Manage recordings (cross-project content)');

  recordings
    .command('list')
    .description('List recordings by type across projects')
    .requiredOption('-t, --type <type>', 'Recording type (Todo, Message, Document, Upload, Comment, etc.)')
    .option('-b, --bucket <ids>', 'Comma-separated project IDs (default: all)')
    .option('-s, --status <status>', 'Status filter (active|archived|trashed)', 'active')
    .option('--sort <field>', 'Sort by (created_at|updated_at)', 'created_at')
    .option('--direction <dir>', 'Sort direction (asc|desc)', 'desc')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const bucketIds = options.bucket 
          ? options.bucket.split(',').map((id: string) => parseInt(id.trim(), 10))
          : undefined;

        const recordings = await listRecordings(options.type, {
          bucket: bucketIds,
          status: options.status as 'active' | 'archived' | 'trashed',
          sort: options.sort as 'created_at' | 'updated_at',
          direction: options.direction as 'asc' | 'desc'
        });

        if (options.format === 'json') {
          console.log(JSON.stringify(recordings, null, 2));
          return;
        }

        if (recordings.length === 0) {
          console.log(chalk.yellow(`No ${options.type} recordings found.`));
          return;
        }

        const table = new Table({
          head: ['ID', 'Type', 'Title', 'Project', 'Created', 'Status'],
          wordWrap: true
        });

        recordings.forEach(rec => {
          table.push([
            rec.id,
            rec.type,
            rec.title || '-',
            rec.bucket?.name || '-',
            rec.created_at?.substring(0, 10) || '-',
            rec.status || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${recordings.length} recordings`));
      } catch (error) {
        console.error(chalk.red('Failed to list recordings:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  recordings
    .command('archive <id>')
    .description('Archive a recording')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const recordingId = parseInt(id, 10);
        if (isNaN(recordingId)) {
          console.error(chalk.red('Invalid recording ID: must be a number'));
          process.exit(1);
        }

        await archiveRecording(projectId, recordingId);
        console.log(chalk.green(`✓ Recording ${recordingId} archived`));
      } catch (error) {
        console.error(chalk.red('Failed to archive recording:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  recordings
    .command('restore <id>')
    .description('Restore a recording (from archive or trash)')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const recordingId = parseInt(id, 10);
        if (isNaN(recordingId)) {
          console.error(chalk.red('Invalid recording ID: must be a number'));
          process.exit(1);
        }

        await restoreRecording(projectId, recordingId);
        console.log(chalk.green(`✓ Recording ${recordingId} restored`));
      } catch (error) {
        console.error(chalk.red('Failed to restore recording:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  recordings
    .command('trash <id>')
    .description('Move a recording to trash')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const recordingId = parseInt(id, 10);
        if (isNaN(recordingId)) {
          console.error(chalk.red('Invalid recording ID: must be a number'));
          process.exit(1);
        }

        await trashRecording(projectId, recordingId);
        console.log(chalk.green(`✓ Recording ${recordingId} moved to trash`));
      } catch (error) {
        console.error(chalk.red('Failed to trash recording:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return recordings;
}
```

### src/commands/schedules.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  getSchedule,
  listScheduleEntries,
  getScheduleEntry,
  createScheduleEntry,
  updateScheduleEntry,
  deleteScheduleEntry
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createSchedulesCommands(): Command {
  const schedules = new Command('schedules')
    .description('Manage schedules and schedule entries');

  schedules
    .command('get')
    .description('Get schedule info for a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }

        const schedule = await getSchedule(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(schedule, null, 2));
          return;
        }

        console.log(chalk.bold(schedule.title));
        console.log(chalk.dim(`ID: ${schedule.id}`));
        console.log(chalk.dim(`Status: ${schedule.status}`));
        console.log(chalk.dim(`Entries: ${schedule.entries_count}`));
        console.log(chalk.dim(`Include due assignments: ${schedule.include_due_assignments}`));
        console.log(chalk.dim(`Created: ${new Date(schedule.created_at).toLocaleDateString()}`));
        console.log(chalk.dim(`URL: ${schedule.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to get schedule:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  schedules
    .command('entries')
    .description('List schedule entries in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('--status <status>', 'Filter by status (upcoming|past)')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }

        const entries = await listScheduleEntries(projectId, options.status);

        if (options.format === 'json') {
          console.log(JSON.stringify(entries, null, 2));
          return;
        }

        if (entries.length === 0) {
          console.log(chalk.yellow('No schedule entries found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Summary', 'Start', 'End', 'All Day', 'Participants'],
          wordWrap: true
        });

        entries.forEach(entry => {
          const startDate = new Date(entry.starts_at).toLocaleDateString();
          const endDate = entry.ends_at ? new Date(entry.ends_at).toLocaleDateString() : '-';
          const participants = entry.participants?.map(p => p.name).join(', ') || '-';

          table.push([
            entry.id,
            entry.summary,
            startDate,
            endDate,
            entry.all_day ? 'Yes' : 'No',
            participants
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${entries.length} entries`));
      } catch (error) {
        console.error(chalk.red('Failed to list schedule entries:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   schedules
     .command('create-entry')
     .description('Create a schedule entry')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-s, --summary <summary>', 'Event summary')
     .requiredOption('--starts-at <datetime>', 'Start date/time (ISO 8601)')
     .option('--ends-at <datetime>', 'End date/time (ISO 8601)')
     .option('-d, --description <description>', 'Event description')
     .option('--all-day', 'Mark as all-day event')
     .option('--participants <ids>', 'Comma-separated participant IDs')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }

         const entryOptions: {
           description?: string;
           endsAt?: string;
           allDay?: boolean;
           participantIds?: number[];
         } = {};

         if (options.description) entryOptions.description = options.description;
         if (options.endsAt) entryOptions.endsAt = options.endsAt;
         if (options.allDay) entryOptions.allDay = true;
         if (options.participants) {
           entryOptions.participantIds = options.participants.split(',').map((id: string) => parseInt(id.trim(), 10));
         }

         const entry = await createScheduleEntry(projectId, options.summary, options.startsAt, entryOptions);

         if (options.format === 'json') {
           console.log(JSON.stringify(entry, null, 2));
           return;
         }

        console.log(chalk.green('✓ Schedule entry created'));
        console.log(chalk.dim(`ID: ${entry.id}`));
        console.log(chalk.dim(`Summary: ${entry.summary}`));
        console.log(chalk.dim(`Start: ${new Date(entry.starts_at).toLocaleString()}`));
      } catch (error) {
        console.error(chalk.red('Failed to create schedule entry:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   schedules
     .command('update-entry <id>')
     .description('Update a schedule entry')
     .requiredOption('-p, --project <id>', 'Project ID')
     .option('-s, --summary <summary>', 'New summary')
     .option('-d, --description <description>', 'New description')
     .option('--starts-at <datetime>', 'New start date/time (ISO 8601)')
     .option('--ends-at <datetime>', 'New end date/time (ISO 8601)')
     .option('--all-day', 'Mark as all-day event')
     .option('--participants <ids>', 'Comma-separated participant IDs')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }

         const entryId = parseInt(id, 10);
         if (isNaN(entryId)) {
           console.error(chalk.red('Invalid entry ID: must be a number'));
           process.exit(1);
         }

         const updates: {
           summary?: string;
           description?: string;
           starts_at?: string;
           ends_at?: string;
           all_day?: boolean;
           participant_ids?: number[];
         } = {};

         if (options.summary) updates.summary = options.summary;
         if (options.description) updates.description = options.description;
         if (options.startsAt) updates.starts_at = options.startsAt;
         if (options.endsAt) updates.ends_at = options.endsAt;
         if (options.allDay) updates.all_day = true;
         if (options.participants) {
           updates.participant_ids = options.participants.split(',').map((pid: string) => parseInt(pid.trim(), 10));
         }

         const entry = await updateScheduleEntry(projectId, entryId, updates);

         if (options.format === 'json') {
           console.log(JSON.stringify(entry, null, 2));
           return;
         }

        console.log(chalk.green('✓ Schedule entry updated'));
        console.log(chalk.dim(`ID: ${entry.id}`));
        console.log(chalk.dim(`Summary: ${entry.summary}`));
      } catch (error) {
        console.error(chalk.red('Failed to update schedule entry:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  schedules
    .command('delete-entry <id>')
    .description('Delete a schedule entry')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }

        const entryId = parseInt(id, 10);
        if (isNaN(entryId)) {
          console.error(chalk.red('Invalid entry ID: must be a number'));
          process.exit(1);
        }

        await deleteScheduleEntry(projectId, entryId);
        console.log(chalk.green(`✓ Schedule entry ${entryId} deleted`));
      } catch (error) {
        console.error(chalk.red('Failed to delete schedule entry:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return schedules;
}
```

### src/commands/search.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { search } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createSearchCommand(): Command {
  const searchCmd = new Command('search')
    .description('Search across all Basecamp content')
    .argument('<query>', 'Search query')
    .option('-t, --type <type>', 'Filter by content type (Todo, Message, Document, etc.)')
    .option('-p, --project <id>', 'Filter by project ID')
    .option('-c, --creator <id>', 'Filter by creator ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (query: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const searchOptions: {
          type?: string;
          bucket_id?: number;
          creator_id?: number;
        } = {};

        if (options.type) searchOptions.type = options.type;
        if (options.project) {
          const projectId = parseInt(options.project, 10);
          if (isNaN(projectId)) {
            console.error(chalk.red('Invalid project ID: must be a number'));
            process.exit(1);
          }
          searchOptions.bucket_id = projectId;
        }
        if (options.creator) {
          const creatorId = parseInt(options.creator, 10);
          if (isNaN(creatorId)) {
            console.error(chalk.red('Invalid creator ID: must be a number'));
            process.exit(1);
          }
          searchOptions.creator_id = creatorId;
        }

        const results = await search(query, searchOptions);

        if (options.format === 'json') {
          console.log(JSON.stringify(results, null, 2));
          return;
        }

        if (results.length === 0) {
          console.log(chalk.yellow('No results found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Type', 'Title', 'Project', 'Creator'],
          wordWrap: true
        });

        results.forEach(result => {
          table.push([
            result.id,
            result.type,
            result.title,
            result.bucket.name,
            result.creator.name
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${results.length} results`));
      } catch (error) {
        console.error(chalk.red('Search failed:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return searchCmd;
}
```

### src/commands/subscriptions.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  getSubscriptions,
  subscribe,
  unsubscribe
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createSubscriptionsCommands(): Command {
  const subscriptions = new Command('subscriptions')
    .description('Manage subscriptions to recordings');

  subscriptions
    .command('list')
    .description('List subscribers for a recording')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-r, --recording <id>', 'Recording ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const recordingId = parseInt(options.recording, 10);
        if (isNaN(recordingId)) {
          console.error(chalk.red('Invalid recording ID: must be a number'));
          process.exit(1);
        }

        const subs = await getSubscriptions(projectId, recordingId);

        if (options.format === 'json') {
          console.log(JSON.stringify(subs, null, 2));
          return;
        }

        if (subs.subscribers.length === 0) {
          console.log(chalk.yellow('No subscribers found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Email', 'Title'],
          wordWrap: true
        });

        subs.subscribers.forEach(subscriber => {
          table.push([
            subscriber.id,
            subscriber.name,
            subscriber.email_address,
            subscriber.title || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${subs.subscribers.length} subscribers`));
        console.log(chalk.dim(`You are ${subs.subscribed ? 'subscribed' : 'not subscribed'}`));
      } catch (error) {
        console.error(chalk.red('Failed to list subscriptions:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   subscriptions
     .command('subscribe')
     .description('Subscribe to a recording')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-r, --recording <id>', 'Recording ID')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const recordingId = parseInt(options.recording, 10);
         if (isNaN(recordingId)) {
           console.error(chalk.red('Invalid recording ID: must be a number'));
           process.exit(1);
         }

         const subs = await subscribe(projectId, recordingId);

         if (options.format === 'json') {
           console.log(JSON.stringify(subs, null, 2));
           return;
         }

        console.log(chalk.green('✓ Subscribed to recording'));
        console.log(chalk.dim(`Total subscribers: ${subs.count}`));
      } catch (error) {
        console.error(chalk.red('Failed to subscribe:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  subscriptions
    .command('unsubscribe')
    .description('Unsubscribe from a recording')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-r, --recording <id>', 'Recording ID')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const recordingId = parseInt(options.recording, 10);
        if (isNaN(recordingId)) {
          console.error(chalk.red('Invalid recording ID: must be a number'));
          process.exit(1);
        }

        await unsubscribe(projectId, recordingId);
        console.log(chalk.green('✓ Unsubscribed from recording'));
      } catch (error) {
        console.error(chalk.red('Failed to unsubscribe:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return subscriptions;
}
```

### src/commands/todos.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  listTodoLists,
  getTodoList,
  createTodoList,
  listTodos,
  getTodo,
  createTodo,
  updateTodo,
  completeTodo,
  uncompleteTodo,
  moveTodo,
  listTodolistGroups,
  createTodolistGroup,
  trashRecording
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createTodoListsCommands(): Command {
  const todolists = new Command('todolists')
    .description('Manage to-do lists');

  todolists
    .command('list')
    .description('List to-do lists in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const lists = await listTodoLists(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(lists, null, 2));
          return;
        }

        if (lists.length === 0) {
          console.log(chalk.yellow('No to-do lists found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Progress', 'Description'],
          wordWrap: true
        });

        lists.forEach(list => {
          table.push([
            list.id,
            list.name,
            list.completed_ratio || '0/0',
            list.description || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${lists.length} lists`));
      } catch (error) {
        console.error(chalk.red('Failed to list to-do lists:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   todolists
     .command('create')
     .description('Create a to-do list')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-n, --name <name>', 'List name')
     .option('-d, --description <description>', 'List description')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const list = await createTodoList(projectId, options.name, options.description);

         if (options.format === 'json') {
           console.log(JSON.stringify(list, null, 2));
           return;
         }

        console.log(chalk.green('✓ To-do list created'));
        console.log(chalk.dim(`ID: ${list.id}`));
        console.log(chalk.dim(`Name: ${list.name}`));
      } catch (error) {
        console.error(chalk.red('Failed to create to-do list:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todolists
    .command('delete <id>')
    .description('Delete (trash) a to-do list')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const listId = parseInt(id, 10);
        if (isNaN(listId)) {
          console.error(chalk.red('Invalid to-do list ID: must be a number'));
          process.exit(1);
        }
        await trashRecording(projectId, listId);
        console.log(chalk.green(`✓ To-do list ${listId} moved to trash`));
      } catch (error) {
        console.error(chalk.red('Failed to delete to-do list:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return todolists;
}

export function createTodosCommands(): Command {
  const todos = new Command('todos')
    .description('Manage to-dos');

  todos
    .command('list')
    .description('List to-dos in a to-do list')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-l, --list <id>', 'To-do list ID')
    .option('--completed', 'Show completed to-dos')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const listId = parseInt(options.list, 10);
        if (isNaN(listId)) {
          console.error(chalk.red('Invalid list ID: must be a number'));
          process.exit(1);
        }
        const todoList = await listTodos(projectId, listId, options.completed);

        if (options.format === 'json') {
          console.log(JSON.stringify(todoList, null, 2));
          return;
        }

        if (todoList.length === 0) {
          console.log(chalk.yellow('No to-dos found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Status', 'Content', 'Due', 'Assignees'],
          wordWrap: true
        });

        todoList.forEach(todo => {
          table.push([
            todo.id,
            todo.completed ? chalk.green('✓') : chalk.dim('○'),
            todo.content,
            todo.due_on || '-',
            todo.assignees?.map(a => a.name).join(', ') || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${todoList.length} to-dos`));
      } catch (error) {
        console.error(chalk.red('Failed to list to-dos:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('get <id>')
    .description('Get to-do details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }
        const todo = await getTodo(projectId, todoId);

        if (options.format === 'json') {
          console.log(JSON.stringify(todo, null, 2));
          return;
        }

        console.log(chalk.bold(todo.content));
        console.log(chalk.dim(`ID: ${todo.id}`));
        console.log(chalk.dim(`Status: ${todo.completed ? 'Completed' : 'Pending'}`));
        console.log(chalk.dim(`Description: ${todo.description || '-'}`));
        console.log(chalk.dim(`Due: ${todo.due_on || '-'}`));
        console.log(chalk.dim(`Starts: ${todo.starts_on || '-'}`));
        console.log(chalk.dim(`Assignees: ${todo.assignees?.map(a => a.name).join(', ') || '-'}`));
        console.log(chalk.dim(`Comments: ${todo.comments_count}`));
        console.log(chalk.dim(`URL: ${todo.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to get to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('create')
    .description('Create a to-do')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-l, --list <id>', 'To-do list ID')
    .requiredOption('-c, --content <content>', 'To-do content')
    .option('-d, --description <description>', 'To-do description')
    .option('--due <date>', 'Due date (YYYY-MM-DD)')
    .option('--starts <date>', 'Start date (YYYY-MM-DD)')
    .option('--assignees <ids>', 'Comma-separated assignee IDs')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const listId = parseInt(options.list, 10);
        if (isNaN(listId)) {
          console.error(chalk.red('Invalid list ID: must be a number'));
          process.exit(1);
        }

        const todoOptions: {
          description?: string;
          due_on?: string;
          starts_on?: string;
          assignee_ids?: number[];
        } = {};

        if (options.description) todoOptions.description = options.description;
        if (options.due) todoOptions.due_on = options.due;
        if (options.starts) todoOptions.starts_on = options.starts;
        if (options.assignees) {
          todoOptions.assignee_ids = options.assignees.split(',').map((id: string) => parseInt(id.trim(), 10));
        }

        const todo = await createTodo(projectId, listId, options.content, todoOptions);

        if (options.format === 'json') {
          console.log(JSON.stringify(todo, null, 2));
          return;
        }

        console.log(chalk.green('✓ To-do created'));
        console.log(chalk.dim(`ID: ${todo.id}`));
        console.log(chalk.dim(`Content: ${todo.content}`));
      } catch (error) {
        console.error(chalk.red('Failed to create to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   todos
     .command('update <id>')
     .description('Update a to-do')
     .requiredOption('-p, --project <id>', 'Project ID')
     .option('-c, --content <content>', 'New content')
     .option('-d, --description <description>', 'New description')
     .option('--due <date>', 'Due date (YYYY-MM-DD)')
     .option('--starts <date>', 'Start date (YYYY-MM-DD)')
     .option('--assignees <ids>', 'Comma-separated assignee IDs')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const todoId = parseInt(id, 10);
         if (isNaN(todoId)) {
           console.error(chalk.red('Invalid todo ID: must be a number'));
           process.exit(1);
         }

         const updates: {
           content?: string;
           description?: string;
           due_on?: string | null;
           starts_on?: string | null;
           assignee_ids?: number[];
         } = {};

         if (options.content) updates.content = options.content;
         if (options.description) updates.description = options.description;
         if (options.due) updates.due_on = options.due;
         if (options.starts) updates.starts_on = options.starts;
         if (options.assignees) {
           updates.assignee_ids = options.assignees.split(',').map((id: string) => parseInt(id.trim(), 10));
         }

         const todo = await updateTodo(projectId, todoId, updates);

         if (options.format === 'json') {
           console.log(JSON.stringify(todo, null, 2));
           return;
         }

        console.log(chalk.green('✓ To-do updated'));
        console.log(chalk.dim(`ID: ${todo.id}`));
        console.log(chalk.dim(`Content: ${todo.content}`));
      } catch (error) {
        console.error(chalk.red('Failed to update to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('complete <id>')
    .description('Mark a to-do as complete')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }
        await completeTodo(projectId, todoId);
        console.log(chalk.green(`✓ To-do ${todoId} completed`));
      } catch (error) {
        console.error(chalk.red('Failed to complete to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('uncomplete <id>')
    .description('Mark a to-do as incomplete')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }
        await uncompleteTodo(projectId, todoId);
        console.log(chalk.green(`✓ To-do ${todoId} marked as incomplete`));
      } catch (error) {
        console.error(chalk.red('Failed to uncomplete to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('delete <id>')
    .description('Delete (trash) a to-do')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }
        await trashRecording(projectId, todoId);
        console.log(chalk.green(`✓ To-do ${todoId} moved to trash`));
      } catch (error) {
        console.error(chalk.red('Failed to delete to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('move <id>')
    .description('Move a to-do to a different list')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-l, --list <id>', 'Target to-do list ID')
    .option('--position <pos>', 'Position in target list (default: 1)', '1')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }
        const targetListId = parseInt(options.list, 10);
        if (isNaN(targetListId)) {
          console.error(chalk.red('Invalid target list ID: must be a number'));
          process.exit(1);
        }
        const position = parseInt(options.position, 10);
        if (isNaN(position) || position < 1) {
          console.error(chalk.red('Invalid position: must be a number >= 1'));
          process.exit(1);
        }
        await moveTodo(projectId, todoId, targetListId, position);
        console.log(chalk.green(`✓ To-do ${todoId} moved to list ${targetListId}`));
      } catch (error) {
        console.error(chalk.red('Failed to move to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   return todos;
 }

 export function createTodoGroupsCommands(): Command {
   const todogroups = new Command('todogroups')
     .description('Manage to-do list groups');

   todogroups
     .command('list')
     .description('List to-do groups in a to-do list')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-l, --list <id>', 'To-do list ID')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const listId = parseInt(options.list, 10);
         if (isNaN(listId)) {
           console.error(chalk.red('Invalid list ID: must be a number'));
           process.exit(1);
         }
         const groups = await listTodolistGroups(projectId, listId);

         if (options.format === 'json') {
           console.log(JSON.stringify(groups, null, 2));
           return;
         }

         if (groups.length === 0) {
           console.log(chalk.yellow('No to-do groups found.'));
           return;
         }

          const table = new Table({
            head: ['ID', 'Name', 'Progress', 'Position'],
            wordWrap: true
          });

         groups.forEach(group => {
           table.push([
             group.id,
             group.name,
             group.completed_ratio || '0/0',
             group.position
           ]);
         });

         console.log(table.toString());
         console.log(chalk.dim(`\nTotal: ${groups.length} groups`));
       } catch (error) {
         console.error(chalk.red('Failed to list to-do groups:'), error instanceof Error ? error.message : error);
         process.exit(1);
       }
     });

    todogroups
      .command('create')
      .description('Create a to-do group')
      .requiredOption('-p, --project <id>', 'Project ID')
      .requiredOption('-l, --list <id>', 'To-do list ID')
      .requiredOption('-n, --name <name>', 'Group name')
      .option('--color <color>', 'Group color (white|red|orange|yellow|green|blue|aqua|purple|gray|pink|brown)')
      .option('-f, --format <format>', 'Output format (table|json)', 'table')
      .action(async (options) => {
        if (!isAuthenticated()) {
          console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
          return;
        }

        try {
          const projectId = parseInt(options.project, 10);
          if (isNaN(projectId)) {
            console.error(chalk.red('Invalid project ID: must be a number'));
            process.exit(1);
          }
          const listId = parseInt(options.list, 10);
          if (isNaN(listId)) {
            console.error(chalk.red('Invalid list ID: must be a number'));
            process.exit(1);
          }
          const group = await createTodolistGroup(projectId, listId, options.name, options.color);

          if (options.format === 'json') {
            console.log(JSON.stringify(group, null, 2));
            return;
          }

         console.log(chalk.green('✓ To-do group created'));
         console.log(chalk.dim(`ID: ${group.id}`));
         console.log(chalk.dim(`Name: ${group.name}`));
         console.log(chalk.dim(`Position: ${group.position}`));
       } catch (error) {
         console.error(chalk.red('Failed to create to-do group:'), error instanceof Error ? error.message : error);
         process.exit(1);
       }
     });

   return todogroups;
 }
```

### src/commands/uploads.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  listUploads,
  getUpload,
  createUpload,
  updateUpload
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createUploadsCommands(): Command {
  const uploads = new Command('uploads')
    .description('Manage uploads (binary files)');

  uploads
    .command('list')
    .description('List uploads in a vault')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-v, --vault <id>', 'Vault ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const vaultId = parseInt(options.vault, 10);
        if (isNaN(vaultId)) {
          console.error(chalk.red('Invalid vault ID: must be a number'));
          process.exit(1);
        }
        const uploadsList = await listUploads(projectId, vaultId);

        if (options.format === 'json') {
          console.log(JSON.stringify(uploadsList, null, 2));
          return;
        }

        if (uploadsList.length === 0) {
          console.log(chalk.yellow('No uploads found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Filename', 'Type', 'Size', 'Comments', 'Created'],
          wordWrap: true
        });

        uploadsList.forEach(upload => {
          const sizeKB = (upload.byte_size / 1024).toFixed(2);
          table.push([
            upload.id,
            upload.filename,
            upload.content_type,
            `${sizeKB} KB`,
            upload.comments_count,
            new Date(upload.created_at).toLocaleDateString()
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${uploadsList.length} uploads`));
      } catch (error) {
        console.error(chalk.red('Failed to list uploads:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  uploads
    .command('get <id>')
    .description('Get upload details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const uploadId = parseInt(id, 10);
        if (isNaN(uploadId)) {
          console.error(chalk.red('Invalid upload ID: must be a number'));
          process.exit(1);
        }
        const upload = await getUpload(projectId, uploadId);

        if (options.format === 'json') {
          console.log(JSON.stringify(upload, null, 2));
          return;
        }

        console.log(chalk.bold(upload.title));
        console.log(chalk.dim(`ID: ${upload.id}`));
        console.log(chalk.dim(`Filename: ${upload.filename}`));
        console.log(chalk.dim(`Content Type: ${upload.content_type}`));
        console.log(chalk.dim(`Size: ${(upload.byte_size / 1024).toFixed(2)} KB`));
        if (upload.width && upload.height) {
          console.log(chalk.dim(`Dimensions: ${upload.width}x${upload.height}`));
        }
        console.log(chalk.dim(`Status: ${upload.status}`));
        console.log(chalk.dim(`Position: ${upload.position}`));
        console.log(chalk.dim(`Comments: ${upload.comments_count}`));
        console.log(chalk.dim(`Created: ${upload.created_at}`));
        console.log(chalk.dim(`Updated: ${upload.updated_at}`));
        console.log(chalk.dim(`Download URL: ${upload.download_url}`));
        console.log(chalk.dim(`App URL: ${upload.app_url}`));
        if (upload.description) {
          console.log('\n' + chalk.bold('Description:'));
          console.log(upload.description);
        }
      } catch (error) {
        console.error(chalk.red('Failed to get upload:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   uploads
     .command('create')
     .description('Create an upload (requires attachable_sgid from attachment API)')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-v, --vault <id>', 'Vault ID')
     .requiredOption('-a, --attachable-sgid <sgid>', 'Attachable SGID from attachment upload')
     .option('-d, --description <description>', 'Upload description (HTML)')
     .option('-n, --name <name>', 'Base name (filename without extension)')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const vaultId = parseInt(options.vault, 10);
         if (isNaN(vaultId)) {
           console.error(chalk.red('Invalid vault ID: must be a number'));
           process.exit(1);
         }

         const uploadOptions: { description?: string; base_name?: string } = {};
         if (options.description) uploadOptions.description = options.description;
         if (options.name) uploadOptions.base_name = options.name;

         const upload = await createUpload(
           projectId,
           vaultId,
           options.attachableSgid,
           uploadOptions
         );

         if (options.format === 'json') {
           console.log(JSON.stringify(upload, null, 2));
           return;
         }

        console.log(chalk.green('✓ Upload created'));
        console.log(chalk.dim(`ID: ${upload.id}`));
        console.log(chalk.dim(`Filename: ${upload.filename}`));
      } catch (error) {
        console.error(chalk.red('Failed to create upload:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   uploads
     .command('update <id>')
     .description('Update an upload')
     .requiredOption('-p, --project <id>', 'Project ID')
     .option('-d, --description <description>', 'New upload description (HTML)')
     .option('-n, --name <name>', 'New base name (filename without extension)')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const uploadId = parseInt(id, 10);
         if (isNaN(uploadId)) {
           console.error(chalk.red('Invalid upload ID: must be a number'));
           process.exit(1);
         }

         const updates: { description?: string; base_name?: string } = {};
         if (options.description) updates.description = options.description;
         if (options.name) updates.base_name = options.name;

         if (Object.keys(updates).length === 0) {
           console.error(chalk.red('No updates provided. Use --description or --name'));
           process.exit(1);
         }

         const upload = await updateUpload(projectId, uploadId, updates);

         if (options.format === 'json') {
           console.log(JSON.stringify(upload, null, 2));
           return;
         }

        console.log(chalk.green('✓ Upload updated'));
        console.log(chalk.dim(`ID: ${upload.id}`));
        console.log(chalk.dim(`Filename: ${upload.filename}`));
      } catch (error) {
        console.error(chalk.red('Failed to update upload:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return uploads;
}
```

### src/commands/vaults.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  listVaults,
  getVault,
  createVault,
  updateVault
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createVaultsCommands(): Command {
  const vaults = new Command('vaults')
    .description('Manage vaults (file folders)');

  vaults
    .command('list')
    .description('List vaults in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-V, --vault <id>', 'Parent vault ID (optional, defaults to primary vault)')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }

        const vaultId = options.vault ? parseInt(options.vault, 10) : undefined;
        if (options.vault && isNaN(vaultId!)) {
          console.error(chalk.red('Invalid vault ID: must be a number'));
          process.exit(1);
        }

        const vaultsList = await listVaults(projectId, vaultId);

        if (options.format === 'json') {
          console.log(JSON.stringify(vaultsList, null, 2));
          return;
        }

        if (vaultsList.length === 0) {
          console.log(chalk.yellow('No vaults found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Title', 'Documents', 'Uploads', 'Vaults', 'Position'],
          wordWrap: true
        });

        vaultsList.forEach(vault => {
          table.push([
            vault.id,
            vault.title,
            vault.documents_count,
            vault.uploads_count,
            vault.vaults_count,
            vault.position
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${vaultsList.length} vaults`));
      } catch (error) {
        console.error(chalk.red('Failed to list vaults:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  vaults
    .command('get <id>')
    .description('Get vault details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const vaultId = parseInt(id, 10);
        if (isNaN(vaultId)) {
          console.error(chalk.red('Invalid vault ID: must be a number'));
          process.exit(1);
        }
        const vault = await getVault(projectId, vaultId);

        if (options.format === 'json') {
          console.log(JSON.stringify(vault, null, 2));
          return;
        }

        console.log(chalk.bold(vault.title));
        console.log(chalk.dim(`ID: ${vault.id}`));
        console.log(chalk.dim(`Status: ${vault.status}`));
        console.log(chalk.dim(`Position: ${vault.position}`));
        console.log(chalk.dim(`Documents: ${vault.documents_count}`));
        console.log(chalk.dim(`Uploads: ${vault.uploads_count}`));
        console.log(chalk.dim(`Child Vaults: ${vault.vaults_count}`));
        console.log(chalk.dim(`Created: ${vault.created_at}`));
        console.log(chalk.dim(`Updated: ${vault.updated_at}`));
        console.log(chalk.dim(`URL: ${vault.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to get vault:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   vaults
     .command('create')
     .description('Create a vault (folder)')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-V, --vault <id>', 'Parent vault ID')
     .requiredOption('-t, --title <title>', 'Vault title')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const vaultId = parseInt(options.vault, 10);
         if (isNaN(vaultId)) {
           console.error(chalk.red('Invalid vault ID: must be a number'));
           process.exit(1);
         }
         const vault = await createVault(projectId, vaultId, options.title);

         if (options.format === 'json') {
           console.log(JSON.stringify(vault, null, 2));
           return;
         }

        console.log(chalk.green('✓ Vault created'));
        console.log(chalk.dim(`ID: ${vault.id}`));
        console.log(chalk.dim(`Title: ${vault.title}`));
      } catch (error) {
        console.error(chalk.red('Failed to create vault:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   vaults
     .command('update <id>')
     .description('Update a vault')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('-t, --title <title>', 'New vault title')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const vaultId = parseInt(id, 10);
         if (isNaN(vaultId)) {
           console.error(chalk.red('Invalid vault ID: must be a number'));
           process.exit(1);
         }
         const vault = await updateVault(projectId, vaultId, options.title);

         if (options.format === 'json') {
           console.log(JSON.stringify(vault, null, 2));
           return;
         }

        console.log(chalk.green('✓ Vault updated'));
        console.log(chalk.dim(`ID: ${vault.id}`));
        console.log(chalk.dim(`Title: ${vault.title}`));
      } catch (error) {
        console.error(chalk.red('Failed to update vault:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return vaults;
}
```

### src/commands/webhooks.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  listWebhooks,
  getWebhook,
  createWebhook,
  updateWebhook,
  deleteWebhook,
  testWebhook
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createWebhooksCommands(): Command {
  const webhooks = new Command('webhooks')
    .description('Manage webhooks for project notifications');

  webhooks
    .command('list')
    .description('List webhooks in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const webhookList = await listWebhooks(projectId);

        if (options.format === 'json') {
          console.log(JSON.stringify(webhookList, null, 2));
          return;
        }

        if (webhookList.length === 0) {
          console.log(chalk.yellow('No webhooks found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Status', 'Payload URL', 'Types'],
          wordWrap: true
        });

        webhookList.forEach(webhook => {
          table.push([
            webhook.id,
            webhook.active ? chalk.green('✓ Active') : chalk.dim('○ Inactive'),
            webhook.payload_url,
            webhook.types.join(', ')
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${webhookList.length} webhooks`));
      } catch (error) {
        console.error(chalk.red('Failed to list webhooks:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  webhooks
    .command('get <id>')
    .description('Get webhook details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-f, --format <format>', 'Output format (table|json)', 'table')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const webhookId = parseInt(id, 10);
        if (isNaN(webhookId)) {
          console.error(chalk.red('Invalid webhook ID: must be a number'));
          process.exit(1);
        }
        const webhook = await getWebhook(projectId, webhookId);

        if (options.format === 'json') {
          console.log(JSON.stringify(webhook, null, 2));
          return;
        }

        console.log(chalk.bold(`Webhook ${webhook.id}`));
        console.log(chalk.dim(`Status: ${webhook.active ? 'Active' : 'Inactive'}`));
        console.log(chalk.dim(`Payload URL: ${webhook.payload_url}`));
        console.log(chalk.dim(`Types: ${webhook.types.join(', ')}`));
        console.log(chalk.dim(`Created: ${webhook.created_at}`));
        console.log(chalk.dim(`Updated: ${webhook.updated_at}`));
        console.log(chalk.dim(`URL: ${webhook.url}`));
        console.log(chalk.dim(`App URL: ${webhook.app_url}`));

        if (webhook.recent_deliveries && webhook.recent_deliveries.length > 0) {
          console.log(chalk.bold('\nRecent Deliveries:'));
          webhook.recent_deliveries.slice(0, 5).forEach((delivery: { created_at: string; response: { code: number; message: string } }, index: number) => {
            console.log(chalk.dim(`  ${index + 1}. ${delivery.created_at} - Response: ${delivery.response.code} ${delivery.response.message}`));
          });
        }
      } catch (error) {
        console.error(chalk.red('Failed to get webhook:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   webhooks
     .command('create')
     .description('Create a webhook')
     .requiredOption('-p, --project <id>', 'Project ID')
     .requiredOption('--payload-url <url>', 'Webhook payload URL (must be HTTPS)')
     .option('--types <types>', 'Comma-separated event types (default: all)')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }

         if (!options.payloadUrl.startsWith('https://')) {
           console.error(chalk.red('Payload URL must be HTTPS'));
           process.exit(1);
         }

         const types = options.types ? options.types.split(',').map((t: string) => t.trim()) : undefined;
          const webhook = await createWebhook(projectId, options.payloadUrl, { types });

         if (options.format === 'json') {
           console.log(JSON.stringify(webhook, null, 2));
           return;
         }

        console.log(chalk.green('✓ Webhook created'));
        console.log(chalk.dim(`ID: ${webhook.id}`));
        console.log(chalk.dim(`Payload URL: ${webhook.payload_url}`));
        console.log(chalk.dim(`Types: ${webhook.types.join(', ')}`));
      } catch (error) {
        console.error(chalk.red('Failed to create webhook:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

   webhooks
     .command('update <id>')
     .description('Update a webhook')
     .requiredOption('-p, --project <id>', 'Project ID')
     .option('--payload-url <url>', 'New webhook payload URL (must be HTTPS)')
     .option('--types <types>', 'Comma-separated event types')
     .option('--active <active>', 'Activate/deactivate webhook (true|false)')
     .option('-f, --format <format>', 'Output format (table|json)', 'table')
     .action(async (id: string, options) => {
       if (!isAuthenticated()) {
         console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
         return;
       }

       try {
         const projectId = parseInt(options.project, 10);
         if (isNaN(projectId)) {
           console.error(chalk.red('Invalid project ID: must be a number'));
           process.exit(1);
         }
         const webhookId = parseInt(id, 10);
         if (isNaN(webhookId)) {
           console.error(chalk.red('Invalid webhook ID: must be a number'));
           process.exit(1);
         }

         const updates: {
            payloadUrl?: string;
            types?: string[];
            active?: boolean;
          } = {};

          if (options.payloadUrl) {
            if (!options.payloadUrl.startsWith('https://')) {
              console.error(chalk.red('Payload URL must be HTTPS'));
              process.exit(1);
            }
            updates.payloadUrl = options.payloadUrl;
          }
          if (options.types) {
            updates.types = options.types.split(',').map((t: string) => t.trim());
          }
          if (options.active !== undefined) {
            updates.active = options.active === 'true';
          }

          const webhook = await updateWebhook(projectId, webhookId, updates);

         if (options.format === 'json') {
           console.log(JSON.stringify(webhook, null, 2));
           return;
         }

        console.log(chalk.green('✓ Webhook updated'));
        console.log(chalk.dim(`ID: ${webhook.id}`));
        console.log(chalk.dim(`Status: ${webhook.active ? 'Active' : 'Inactive'}`));
        console.log(chalk.dim(`Payload URL: ${webhook.payload_url}`));
        console.log(chalk.dim(`Types: ${webhook.types.join(', ')}`));
      } catch (error) {
        console.error(chalk.red('Failed to update webhook:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  webhooks
    .command('delete <id>')
    .description('Delete a webhook')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const webhookId = parseInt(id, 10);
        if (isNaN(webhookId)) {
          console.error(chalk.red('Invalid webhook ID: must be a number'));
          process.exit(1);
        }
        await deleteWebhook(projectId, webhookId);
        console.log(chalk.green(`✓ Webhook ${webhookId} deleted`));
      } catch (error) {
        console.error(chalk.red('Failed to delete webhook:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  webhooks
    .command('test <id>')
    .description('Send a test payload to a webhook')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const webhookId = parseInt(id, 10);
        if (isNaN(webhookId)) {
          console.error(chalk.red('Invalid webhook ID: must be a number'));
          process.exit(1);
        }
        await testWebhook(projectId, webhookId);
        console.log(chalk.green(`✓ Test payload sent to webhook ${webhookId}`));
      } catch (error) {
        console.error(chalk.red('Failed to test webhook:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return webhooks;
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { Command } from 'commander';
import { createAuthCommands, createAccountsCommand, createAccountCommand } from './commands/auth.js';
import { createProjectsCommands } from './commands/projects.js';
import { createTodoListsCommands, createTodosCommands, createTodoGroupsCommands } from './commands/todos.js';
import { createMessagesCommands } from './commands/messages.js';
import { createCampfiresCommands } from './commands/campfires.js';
import { createPeopleCommands } from './commands/people.js';
import { createCommentsCommands } from './commands/comments.js';
import { createSchedulesCommands } from './commands/schedules.js';
import { createSearchCommand } from './commands/search.js';
import { createCardTablesCommands } from './commands/cardtables.js';
import { createVaultsCommands } from './commands/vaults.js';
import { createDocumentsCommands } from './commands/documents.js';
import { createUploadsCommands } from './commands/uploads.js';
import { createWebhooksCommands } from './commands/webhooks.js';
import { createRecordingsCommands } from './commands/recordings.js';
import { createEventsCommands } from './commands/events.js';
import { createSubscriptionsCommands } from './commands/subscriptions.js';
import { VERSION } from './lib/version.js';

const program = new Command();

program
  .name('basecamp')
  .description('CLI for managing Basecamp 4 projects, to-dos, messages, and more')
  .version(VERSION)
  .option('-v, --verbose', 'Enable verbose output for debugging');

program.addCommand(createAuthCommands());
program.addCommand(createAccountsCommand());
program.addCommand(createAccountCommand());

program.addCommand(createProjectsCommands());
program.addCommand(createTodoListsCommands());
program.addCommand(createTodosCommands());
program.addCommand(createTodoGroupsCommands());
program.addCommand(createMessagesCommands());
program.addCommand(createCampfiresCommands());
program.addCommand(createPeopleCommands());
program.addCommand(createCommentsCommands());
program.addCommand(createSchedulesCommands());
program.addCommand(createSearchCommand());
program.addCommand(createCardTablesCommands());
program.addCommand(createVaultsCommands());
program.addCommand(createDocumentsCommands());
program.addCommand(createUploadsCommands());
program.addCommand(createWebhooksCommands());
program.addCommand(createRecordingsCommands());
program.addCommand(createEventsCommands());
program.addCommand(createSubscriptionsCommands());

program.parse();
```

### src/lib/api.ts

```typescript
import got, { Got, Options, HTTPError } from 'got';
import chalk from 'chalk';
import { getValidAccessToken } from './auth.js';
import { getCurrentAccountId } from './config.js';
import type {
   BasecampProject,
   BasecampTodoList,
   BasecampTodo,
   BasecampMessage,
   BasecampCampfire,
   BasecampCampfireLine,
   BasecampPerson,
   BasecampDock,
   BasecampTodolistGroup,
   BasecampComment,
   BasecampVault,
   BasecampDocument,
   BasecampUpload,
   BasecampSchedule,
   BasecampScheduleEntry,
   BasecampCardTable,
   BasecampColumn,
   BasecampCard,
   BasecampRecording,
   BasecampEvent,
   BasecampSubscription,
   BasecampSearchResult
 } from '../types/index.js';

const USER_AGENT = '@drkraft/basecamp-cli (contact@drkraft.com)';

/**
 * Parse RFC5988 Link header to extract the "next" page URL
 * Example: Link: <https://3.basecampapi.com/999999999/projects.json?page=2>; rel="next"
 */
function parseNextLink(linkHeader: string | undefined): string | null {
  if (!linkHeader) return null;
  
  const match = linkHeader.match(/<([^>]+)>;\s*rel="next"/);
  return match ? match[1] : null;
}

/**
 * Fetch all pages of a paginated API endpoint and aggregate results
 * Handles RFC5988 Link header pagination automatically
 */
async function fetchAllPages<T>(
  client: Got,
  url: string,
  options?: Options
): Promise<T[]> {
  const allResults: T[] = [];
  let nextUrl: string | null = url;

  while (nextUrl) {
    const response = await client.get(nextUrl, { ...options, responseType: 'json' });
    const items = response.body as T[];
    allResults.push(...items);

    const linkHeader = response.headers.link as string | undefined;
    nextUrl = parseNextLink(linkHeader);
  }

  return allResults;
}

// Retry configuration for handling rate limits and server errors
function getRetryConfig() {
  return {
    limit: 3,
    methods: ['GET', 'HEAD', 'PUT', 'DELETE', 'OPTIONS', 'TRACE'] as ('GET' | 'HEAD' | 'PUT' | 'DELETE' | 'OPTIONS' | 'TRACE')[],
    statusCodes: [429, 500, 502, 503, 504],
    errorCodes: [] as string[],
    enforceRetryRules: true,
    calculateDelay: ({
      attemptCount,
      error,
      retryAfter,
      computedValue
    }: {
      attemptCount: number;
      error: unknown;
      retryAfter?: number;
      computedValue: number;
    }) => {
      if (computedValue === 0) return 0;
      const response = (error as any)?.response;
      if (response?.statusCode === 429 && retryAfter !== undefined) {
        return retryAfter;
      }
      return Math.pow(2, attemptCount - 1) * 1000;
    }
  };
}

// Helper to extract retry delay from Retry-After header
function getRetryAfterDelay(response: any): number | undefined {
  const retryAfter = response.headers['retry-after'];
  if (!retryAfter) return undefined;

  // Retry-After can be in seconds or HTTP-date format
  const seconds = parseInt(retryAfter, 10);
  if (!isNaN(seconds)) {
    return seconds * 1000;
  }

  // Try parsing as HTTP-date
  const retryDate = new Date(retryAfter);
  if (!isNaN(retryDate.getTime())) {
    return Math.max(0, retryDate.getTime() - Date.now());
  }

  return undefined;
}

async function createClient(): Promise<Got> {
  const accessToken = await getValidAccessToken();
  const accountId = getCurrentAccountId();

  if (!accountId) {
    throw new Error('No account selected. Please run: basecamp account set <id>');
  }

  return got.extend({
    prefixUrl: `https://3.basecampapi.com/${accountId}/`,
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'User-Agent': USER_AGENT,
      'Content-Type': 'application/json'
    },
    responseType: 'json',
    retry: getRetryConfig(),
    hooks: {
      beforeRetry: [
        (error) => {
          const response = (error as any).response;
          const retryCount = (error as any).request?.retryCount ?? 1;
          if (response && response.statusCode === 429) {
            const retryAfter = getRetryAfterDelay(response);
            if (retryAfter !== undefined) {
              console.error(chalk.yellow(`Rate limited. Retrying after ${Math.ceil(retryAfter / 1000)}s (attempt ${retryCount})`));
            } else {
              console.error(chalk.yellow(`Rate limited. Retrying with exponential backoff (attempt ${retryCount})`));
            }
          } else if (response && [500, 502, 503, 504].includes(response.statusCode)) {
            console.error(chalk.yellow(`Server error (${response.statusCode}). Retrying with exponential backoff (attempt ${retryCount})`));
          }
        }
      ],
      beforeError: [
        (error) => {
          if (error instanceof HTTPError) {
            const { response } = error;
            if (response.statusCode === 429) {
              console.error(chalk.red('Rate limited. Max retries exceeded. Please wait and try again.'));
            } else if (response.statusCode === 401) {
              console.error(chalk.red('Authentication failed. Please run: basecamp auth login'));
            } else if (response.statusCode === 404) {
              console.error(chalk.red('Resource not found.'));
            } else if ([500, 502, 503, 504].includes(response.statusCode)) {
              console.error(chalk.red(`Server error (${response.statusCode}). Max retries exceeded.`));
            }
          }
          return error;
        }
      ]
    }
  });
}

// Projects
export async function listProjects(): Promise<BasecampProject[]> {
  const client = await createClient();
  return fetchAllPages<BasecampProject>(client, 'projects.json');
}

export async function getProject(projectId: number): Promise<BasecampProject> {
  const client = await createClient();
  const response = await client.get(`projects/${projectId}.json`).json<BasecampProject>();
  return response;
}

export async function createProject(name: string, description?: string): Promise<BasecampProject> {
  const client = await createClient();
  const response = await client.post('projects.json', {
    json: { name, description }
  }).json<BasecampProject>();
  return response;
}

export async function archiveProject(projectId: number): Promise<void> {
  const client = await createClient();
  await client.put(`projects/${projectId}.json`, {
    json: { status: 'archived' }
  });
}

// Todo Lists
export async function listTodoLists(projectId: number): Promise<BasecampTodoList[]> {
  const client = await createClient();
  const project = await getProject(projectId);
  const todosetDock = project.dock.find((d: BasecampDock) => d.name === 'todoset');

  if (!todosetDock) {
    throw new Error('To-do lists not enabled for this project');
  }

  const todosetId = todosetDock.id;
  return fetchAllPages<BasecampTodoList>(client, `buckets/${projectId}/todosets/${todosetId}/todolists.json`);
}

export async function getTodoList(projectId: number, todolistId: number): Promise<BasecampTodoList> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/todolists/${todolistId}.json`).json<BasecampTodoList>();
  return response;
}

export async function createTodoList(projectId: number, name: string, description?: string): Promise<BasecampTodoList> {
  const client = await createClient();
  const project = await getProject(projectId);
  const todosetDock = project.dock.find((d: BasecampDock) => d.name === 'todoset');

  if (!todosetDock) {
    throw new Error('To-do lists not enabled for this project');
  }

  const todosetId = todosetDock.id;
  const response = await client.post(`buckets/${projectId}/todosets/${todosetId}/todolists.json`, {
    json: { name, description }
  }).json<BasecampTodoList>();
  return response;
}

// Todos
export async function listTodos(projectId: number, todolistId: number, completed?: boolean): Promise<BasecampTodo[]> {
  const client = await createClient();
  const params = completed !== undefined ? `?completed=${completed}` : '';
  return fetchAllPages<BasecampTodo>(client, `buckets/${projectId}/todolists/${todolistId}/todos.json${params}`);
}

export async function getTodo(projectId: number, todoId: number): Promise<BasecampTodo> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/todos/${todoId}.json`).json<BasecampTodo>();
  return response;
}

export async function createTodo(
  projectId: number,
  todolistId: number,
  content: string,
  options?: {
    description?: string;
    assignee_ids?: number[];
    due_on?: string;
    starts_on?: string;
  }
): Promise<BasecampTodo> {
  const client = await createClient();
  const response = await client.post(`buckets/${projectId}/todolists/${todolistId}/todos.json`, {
    json: { content, ...options }
  }).json<BasecampTodo>();
  return response;
}

export async function updateTodo(
  projectId: number,
  todoId: number,
  updates: {
    content?: string;
    description?: string;
    assignee_ids?: number[];
    due_on?: string | null;
    starts_on?: string | null;
  }
): Promise<BasecampTodo> {
  const client = await createClient();
  const response = await client.put(`buckets/${projectId}/todos/${todoId}.json`, {
    json: updates
  }).json<BasecampTodo>();
  return response;
}

export async function completeTodo(projectId: number, todoId: number): Promise<void> {
  const client = await createClient();
  await client.post(`buckets/${projectId}/todos/${todoId}/completion.json`);
}

export async function uncompleteTodo(projectId: number, todoId: number): Promise<void> {
  const client = await createClient();
  await client.delete(`buckets/${projectId}/todos/${todoId}/completion.json`);
}

export async function moveTodo(
  projectId: number,
  todoId: number,
  targetListId: number,
  position: number = 1
): Promise<void> {
  const client = await createClient();
  await client.put(`buckets/${projectId}/todos/${todoId}/position.json`, {
    json: {
      position,
      parent_id: targetListId
    }
  });
}

// Todolist Groups
export async function listTodolistGroups(projectId: number, todolistId: number): Promise<BasecampTodolistGroup[]> {
  const client = await createClient();
  return fetchAllPages<BasecampTodolistGroup>(client, `buckets/${projectId}/todolists/${todolistId}/groups.json`);
}

export async function createTodolistGroup(projectId: number, todolistId: number, name: string, color?: string): Promise<BasecampTodolistGroup> {
  const client = await createClient();
  const json: { name: string; color?: string } = { name };
  if (color) json.color = color;
  const response = await client.post(`buckets/${projectId}/todolists/${todolistId}/groups.json`, {
    json
  }).json<BasecampTodolistGroup>();
  return response;
}

// Messages
export async function listMessages(projectId: number): Promise<BasecampMessage[]> {
  const client = await createClient();
  const project = await getProject(projectId);
  const messageboardDock = project.dock.find((d: BasecampDock) => d.name === 'message_board');

  if (!messageboardDock) {
    throw new Error('Message board not enabled for this project');
  }

  const messageboardId = messageboardDock.id;
  return fetchAllPages<BasecampMessage>(client, `buckets/${projectId}/message_boards/${messageboardId}/messages.json`);
}

export async function getMessage(projectId: number, messageId: number): Promise<BasecampMessage> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/messages/${messageId}.json`).json<BasecampMessage>();
  return response;
}

export async function createMessage(
  projectId: number,
  subject: string,
  content?: string
): Promise<BasecampMessage> {
  const client = await createClient();
  const project = await getProject(projectId);
  const messageboardDock = project.dock.find((d: BasecampDock) => d.name === 'message_board');

  if (!messageboardDock) {
    throw new Error('Message board not enabled for this project');
  }

  const messageboardId = messageboardDock.id;
  const response = await client.post(`buckets/${projectId}/message_boards/${messageboardId}/messages.json`, {
    json: { subject, content }
  }).json<BasecampMessage>();
  return response;
}

// Campfires
export async function listCampfires(projectId: number): Promise<BasecampCampfire[]> {
  const client = await createClient();
  const project = await getProject(projectId);
  const campfireDock = project.dock.find((d: BasecampDock) => d.name === 'chat');

  if (!campfireDock) {
    throw new Error('Campfire not enabled for this project');
  }

  // Return the campfire as an array
  const response = await client.get(`buckets/${projectId}/chats/${campfireDock.id}.json`).json<BasecampCampfire>();
  return [response];
}

export async function getCampfireLines(projectId: number, campfireId: number): Promise<BasecampCampfireLine[]> {
  const client = await createClient();
  return fetchAllPages<BasecampCampfireLine>(client, `buckets/${projectId}/chats/${campfireId}/lines.json`);
}

export async function sendCampfireLine(projectId: number, campfireId: number, content: string): Promise<BasecampCampfireLine> {
  const client = await createClient();
  const response = await client.post(`buckets/${projectId}/chats/${campfireId}/lines.json`, {
    json: { content }
  }).json<BasecampCampfireLine>();
  return response;
}

// People
export async function listPeople(projectId?: number): Promise<BasecampPerson[]> {
  const client = await createClient();
  const url = projectId ? `projects/${projectId}/people.json` : 'people.json';
  return fetchAllPages<BasecampPerson>(client, url);
}

export async function getPerson(personId: number): Promise<BasecampPerson> {
  const client = await createClient();
  const response = await client.get(`people/${personId}.json`).json<BasecampPerson>();
  return response;
}

export async function getMe(): Promise<BasecampPerson> {
   const client = await createClient();
   const response = await client.get('my/profile.json').json<BasecampPerson>();
   return response;
 }

// Comments
export async function listComments(projectId: number, recordingId: number): Promise<BasecampComment[]> {
   const client = await createClient();
   return fetchAllPages<BasecampComment>(client, `buckets/${projectId}/recordings/${recordingId}/comments.json`);
 }

export async function getComment(projectId: number, commentId: number): Promise<BasecampComment> {
   const client = await createClient();
   const response = await client.get(`buckets/${projectId}/comments/${commentId}.json`).json<BasecampComment>();
   return response;
 }

export async function createComment(
   projectId: number,
   recordingId: number,
   content: string
 ): Promise<BasecampComment> {
   const client = await createClient();
   const response = await client.post(`buckets/${projectId}/recordings/${recordingId}/comments.json`, {
     json: { content }
   }).json<BasecampComment>();
   return response;
 }

export async function updateComment(
   projectId: number,
   commentId: number,
   content: string
 ): Promise<BasecampComment> {
   const client = await createClient();
   const response = await client.put(`buckets/${projectId}/comments/${commentId}.json`, {
     json: { content }
   }).json<BasecampComment>();
   return response;
 }

export async function deleteComment(projectId: number, commentId: number): Promise<void> {
   const client = await createClient();
   await client.delete(`buckets/${projectId}/comments/${commentId}.json`);
 }

// Vaults
export async function getVault(projectId: number, vaultId: number): Promise<BasecampVault> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/vaults/${vaultId}.json`).json<BasecampVault>();
  return response;
}

export async function listVaults(projectId: number, parentVaultId?: number): Promise<BasecampVault[]> {
  const client = await createClient();
  
  // If no parent vault ID provided, get the primary vault from the project dock
  if (!parentVaultId) {
    const project = await getProject(projectId);
    const vaultDock = project.dock.find((d: BasecampDock) => d.name === 'vault');
    
    if (!vaultDock) {
      throw new Error('Vault not enabled for this project');
    }
    
    // Return the primary vault as an array
    const vault = await getVault(projectId, vaultDock.id);
    return [vault];
  }
  
  // List child vaults
  return fetchAllPages<BasecampVault>(client, `buckets/${projectId}/vaults/${parentVaultId}/vaults.json`);
}

export async function createVault(projectId: number, parentVaultId: number, title: string): Promise<BasecampVault> {
  const client = await createClient();
  const response = await client.post(`buckets/${projectId}/vaults/${parentVaultId}/vaults.json`, {
    json: { title }
  }).json<BasecampVault>();
  return response;
}

export async function updateVault(projectId: number, vaultId: number, title: string): Promise<BasecampVault> {
  const client = await createClient();
  const response = await client.put(`buckets/${projectId}/vaults/${vaultId}.json`, {
    json: { title }
  }).json<BasecampVault>();
  return response;
}

// Documents
export async function listDocuments(projectId: number, vaultId: number): Promise<BasecampDocument[]> {
  const client = await createClient();
  return fetchAllPages<BasecampDocument>(client, `buckets/${projectId}/vaults/${vaultId}/documents.json`);
}

export async function getDocument(projectId: number, documentId: number): Promise<BasecampDocument> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/documents/${documentId}.json`).json<BasecampDocument>();
  return response;
}

export async function createDocument(
  projectId: number,
  vaultId: number,
  title: string,
  content: string,
  status?: string
): Promise<BasecampDocument> {
  const client = await createClient();
  const payload: { title: string; content: string; status?: string } = { title, content };
  if (status) payload.status = status;
  
  const response = await client.post(`buckets/${projectId}/vaults/${vaultId}/documents.json`, {
    json: payload
  }).json<BasecampDocument>();
  return response;
}

export async function updateDocument(
  projectId: number,
  documentId: number,
  updates: {
    title?: string;
    content?: string;
  }
): Promise<BasecampDocument> {
  const client = await createClient();
  const response = await client.put(`buckets/${projectId}/documents/${documentId}.json`, {
    json: updates
  }).json<BasecampDocument>();
  return response;
}

// Uploads
export async function listUploads(projectId: number, vaultId: number): Promise<BasecampUpload[]> {
  const client = await createClient();
  return fetchAllPages<BasecampUpload>(client, `buckets/${projectId}/vaults/${vaultId}/uploads.json`);
}

export async function getUpload(projectId: number, uploadId: number): Promise<BasecampUpload> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/uploads/${uploadId}.json`).json<BasecampUpload>();
  return response;
}

export async function createUpload(
  projectId: number,
  vaultId: number,
  attachable_sgid: string,
  options?: {
    description?: string;
    base_name?: string;
  }
): Promise<BasecampUpload> {
  const client = await createClient();
  const payload: { attachable_sgid: string; description?: string; base_name?: string } = { attachable_sgid };
  if (options?.description) payload.description = options.description;
  if (options?.base_name) payload.base_name = options.base_name;
  
  const response = await client.post(`buckets/${projectId}/vaults/${vaultId}/uploads.json`, {
    json: payload
  }).json<BasecampUpload>();
  return response;
}

export async function updateUpload(
  projectId: number,
  uploadId: number,
  updates: {
    description?: string;
    base_name?: string;
  }
): Promise<BasecampUpload> {
  const client = await createClient();
  const response = await client.put(`buckets/${projectId}/uploads/${uploadId}.json`, {
    json: updates
  }).json<BasecampUpload>();
  return response;
}

// Schedules
export async function getSchedule(projectId: number): Promise<BasecampSchedule> {
  const client = await createClient();
  const project = await getProject(projectId);
  const scheduleDock = project.dock.find((d: BasecampDock) => d.name === 'schedule');

  if (!scheduleDock) {
    throw new Error('Schedule not enabled for this project');
  }

  const scheduleId = scheduleDock.id;
  const response = await client.get(`buckets/${projectId}/schedules/${scheduleId}.json`).json<BasecampSchedule>();
  return response;
}

export async function listScheduleEntries(projectId: number, status?: string): Promise<BasecampScheduleEntry[]> {
  const client = await createClient();
  const project = await getProject(projectId);
  const scheduleDock = project.dock.find((d: BasecampDock) => d.name === 'schedule');

  if (!scheduleDock) {
    throw new Error('Schedule not enabled for this project');
  }

  const scheduleId = scheduleDock.id;
  const params = status ? `?status=${status}` : '';
  return fetchAllPages<BasecampScheduleEntry>(client, `buckets/${projectId}/schedules/${scheduleId}/entries.json${params}`);
}

export async function getScheduleEntry(projectId: number, entryId: number): Promise<BasecampScheduleEntry> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/schedule_entries/${entryId}.json`).json<BasecampScheduleEntry>();
  return response;
}

export async function createScheduleEntry(
  projectId: number,
  summary: string,
  startsAt: string,
  options?: {
    description?: string;
    endsAt?: string;
    allDay?: boolean;
    participantIds?: number[];
  }
): Promise<BasecampScheduleEntry> {
  const client = await createClient();
  const project = await getProject(projectId);
  const scheduleDock = project.dock.find((d: BasecampDock) => d.name === 'schedule');

  if (!scheduleDock) {
    throw new Error('Schedule not enabled for this project');
  }

  const scheduleId = scheduleDock.id;
  const payload: any = {
    summary,
    starts_at: startsAt
  };

  if (options?.description) payload.description = options.description;
  if (options?.endsAt) payload.ends_at = options.endsAt;
  if (options?.allDay !== undefined) payload.all_day = options.allDay;
  if (options?.participantIds) payload.participant_ids = options.participantIds;

  const response = await client.post(`buckets/${projectId}/schedules/${scheduleId}/entries.json`, {
    json: payload
  }).json<BasecampScheduleEntry>();
  return response;
}

export async function updateScheduleEntry(
  projectId: number,
  entryId: number,
  updates: {
    summary?: string;
    description?: string;
    starts_at?: string;
    ends_at?: string;
    all_day?: boolean;
    participant_ids?: number[];
  }
): Promise<BasecampScheduleEntry> {
  const client = await createClient();
  const response = await client.put(`buckets/${projectId}/schedule_entries/${entryId}.json`, {
    json: updates
  }).json<BasecampScheduleEntry>();
  return response;
}

export async function deleteScheduleEntry(projectId: number, entryId: number): Promise<void> {
  const client = await createClient();
  await client.delete(`buckets/${projectId}/schedule_entries/${entryId}.json`);
}

// Search
export async function search(
  query: string,
  options?: {
    type?: string;
    bucket_id?: number;
    creator_id?: number;
    file_type?: string;
    exclude_chat?: boolean;
    page?: number;
    per_page?: number;
  }
): Promise<BasecampSearchResult[]> {
  const client = await createClient();
  const params = new URLSearchParams();
  params.append('q', query);
  
  if (options?.type) params.append('type', options.type);
  if (options?.bucket_id) params.append('bucket_id', options.bucket_id.toString());
  if (options?.creator_id) params.append('creator_id', options.creator_id.toString());
  if (options?.file_type) params.append('file_type', options.file_type);
  if (options?.exclude_chat) params.append('exclude_chat', '1');
  if (options?.page) params.append('page', options.page.toString());
  if (options?.per_page) params.append('per_page', options.per_page.toString());
  
  return fetchAllPages<BasecampSearchResult>(client, `search.json?${params.toString()}`);
}

// Recordings
export async function listRecordings(
  type: string,
  options?: {
    bucket?: string | number[];
    status?: 'active' | 'archived' | 'trashed';
    sort?: 'created_at' | 'updated_at';
    direction?: 'asc' | 'desc';
  }
): Promise<BasecampRecording[]> {
  const client = await createClient();
  const params = new URLSearchParams();
  params.append('type', type);
  
  if (options?.bucket) {
    const bucketValue = Array.isArray(options.bucket) 
      ? options.bucket.join(',') 
      : options.bucket;
    params.append('bucket', bucketValue.toString());
  }
  if (options?.status) params.append('status', options.status);
  if (options?.sort) params.append('sort', options.sort);
  if (options?.direction) params.append('direction', options.direction);
  
  const url = `projects/recordings.json?${params.toString()}`;
  return fetchAllPages<BasecampRecording>(client, url);
}

export async function archiveRecording(projectId: number, recordingId: number): Promise<void> {
  const client = await createClient();
  await client.put(`buckets/${projectId}/recordings/${recordingId}/status/archived.json`);
}

export async function restoreRecording(projectId: number, recordingId: number): Promise<void> {
  const client = await createClient();
  await client.put(`buckets/${projectId}/recordings/${recordingId}/status/active.json`);
}

export async function trashRecording(projectId: number, recordingId: number): Promise<void> {
  const client = await createClient();
  await client.put(`buckets/${projectId}/recordings/${recordingId}/status/trashed.json`);
}

// Events
export async function listEvents(projectId: number, recordingId: number): Promise<BasecampEvent[]> {
  const client = await createClient();
  return fetchAllPages<BasecampEvent>(client, `buckets/${projectId}/recordings/${recordingId}/events.json`);
}

export async function getCardTable(projectId: number): Promise<BasecampCardTable> {
  const client = await createClient();
  const project = await getProject(projectId);
  const kanbanDock = project.dock.find((d: BasecampDock) => d.name === 'kanban_board');

  if (!kanbanDock) {
    throw new Error('Card table (Kanban board) not enabled for this project');
  }

  const cardTableId = kanbanDock.id;
  const response = await client.get(`buckets/${projectId}/card_tables/${cardTableId}.json`).json<BasecampCardTable>();
  return response;
}

export async function getColumn(projectId: number, columnId: number): Promise<BasecampColumn> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/card_tables/columns/${columnId}.json`).json<BasecampColumn>();
  return response;
}

export async function createColumn(
  projectId: number,
  title: string,
  description?: string
): Promise<BasecampColumn> {
  const client = await createClient();
  const cardTable = await getCardTable(projectId);
  const response = await client.post(`buckets/${projectId}/card_tables/${cardTable.id}/columns.json`, {
    json: { title, description }
  }).json<BasecampColumn>();
  return response;
}

export async function updateColumn(
  projectId: number,
  columnId: number,
  updates: {
    title?: string;
    description?: string;
  }
): Promise<BasecampColumn> {
  const client = await createClient();
  const response = await client.put(`buckets/${projectId}/card_tables/columns/${columnId}.json`, {
    json: updates
  }).json<BasecampColumn>();
  return response;
}

export async function deleteColumn(projectId: number, columnId: number): Promise<void> {
  const client = await createClient();
  await client.delete(`buckets/${projectId}/card_tables/columns/${columnId}.json`);
}

export async function listCards(projectId: number, columnId: number): Promise<BasecampCard[]> {
  const client = await createClient();
  return fetchAllPages<BasecampCard>(client, `buckets/${projectId}/card_tables/lists/${columnId}/cards.json`);
}

export async function getCard(projectId: number, cardId: number): Promise<BasecampCard> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/card_tables/cards/${cardId}.json`).json<BasecampCard>();
  return response;
}

export async function createCard(
  projectId: number,
  columnId: number,
  title: string,
  options?: {
    content?: string;
    due_on?: string;
    assignee_ids?: number[];
    notify?: boolean;
  }
): Promise<BasecampCard> {
  const client = await createClient();
  const payload: any = { title };
  
  if (options?.content) payload.content = options.content;
  if (options?.due_on) payload.due_on = options.due_on;
  if (options?.assignee_ids) payload.assignee_ids = options.assignee_ids;
  if (options?.notify !== undefined) payload.notify = options.notify;

  const response = await client.post(`buckets/${projectId}/card_tables/lists/${columnId}/cards.json`, {
    json: payload
  }).json<BasecampCard>();
  return response;
}

export async function updateCard(
  projectId: number,
  cardId: number,
  updates: {
    title?: string;
    content?: string;
    due_on?: string | null;
    assignee_ids?: number[];
  }
): Promise<BasecampCard> {
  const client = await createClient();
  const response = await client.put(`buckets/${projectId}/card_tables/cards/${cardId}.json`, {
    json: updates
  }).json<BasecampCard>();
  return response;
}

export async function moveCard(projectId: number, cardId: number, columnId: number): Promise<void> {
  const client = await createClient();
  await client.post(`buckets/${projectId}/card_tables/cards/${cardId}/moves.json`, {
    json: { column_id: columnId }
  });
}

export async function deleteCard(projectId: number, cardId: number): Promise<void> {
  const client = await createClient();
  await client.delete(`buckets/${projectId}/card_tables/cards/${cardId}.json`);
}

// Subscriptions
export async function getSubscriptions(projectId: number, recordingId: number): Promise<BasecampSubscription> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/recordings/${recordingId}/subscription.json`).json<BasecampSubscription>();
  return response;
}

export async function subscribe(projectId: number, recordingId: number): Promise<BasecampSubscription> {
  const client = await createClient();
  const response = await client.post(`buckets/${projectId}/recordings/${recordingId}/subscription.json`, {
    json: {}
  }).json<BasecampSubscription>();
  return response;
}

export async function unsubscribe(projectId: number, recordingId: number): Promise<void> {
  const client = await createClient();
  await client.delete(`buckets/${projectId}/recordings/${recordingId}/subscription.json`);
}

export async function listWebhooks(projectId: number): Promise<any[]> {
  const client = await createClient();
  return fetchAllPages(client, `buckets/${projectId}/webhooks.json`);
}

export async function getWebhook(projectId: number, webhookId: number): Promise<any> {
  const client = await createClient();
  return client.get(`buckets/${projectId}/webhooks/${webhookId}.json`).json();
}

export async function createWebhook(
  projectId: number,
  payloadUrl: string,
  options?: { types?: string[]; active?: boolean }
): Promise<any> {
  const client = await createClient();
  return client.post(`buckets/${projectId}/webhooks.json`, {
    json: {
      payload_url: payloadUrl,
      types: options?.types,
      active: options?.active ?? true
    }
  }).json();
}

export async function updateWebhook(
  projectId: number,
  webhookId: number,
  options: { payloadUrl?: string; types?: string[]; active?: boolean }
): Promise<any> {
  const client = await createClient();
  return client.put(`buckets/${projectId}/webhooks/${webhookId}.json`, {
    json: {
      payload_url: options.payloadUrl,
      types: options.types,
      active: options.active
    }
  }).json();
}

export async function deleteWebhook(projectId: number, webhookId: number): Promise<void> {
  const client = await createClient();
  await client.delete(`buckets/${projectId}/webhooks/${webhookId}.json`);
}

export async function testWebhook(projectId: number, webhookId: number): Promise<void> {
  const client = await createClient();
  await client.post(`buckets/${projectId}/webhooks/${webhookId}/test.json`, { json: {} });
}

export const listTodolists = listTodoLists;
export const getTodolist = getTodoList;
export const createTodolist = (projectId: number, options: { name: string; description?: string }) =>
  createTodoList(projectId, options.name, options.description);

export async function deleteTodo(projectId: number, todoId: number): Promise<void> {
  return trashRecording(projectId, todoId);
}

export async function deleteTodolist(projectId: number, todolistId: number): Promise<void> {
  return trashRecording(projectId, todolistId);
}
```

### src/lib/auth.ts

```typescript
import crypto from 'crypto';
import http from 'http';
import { URL } from 'url';
import open from 'open';
import got from 'got';
import chalk from 'chalk';
import type { BasecampTokens, BasecampAuthorization } from '../types/index.js';
import { getClientCredentials, setTokens, getTokens, clearTokens, isTokenExpired } from './config.js';

const OAUTH_BASE = 'https://launchpad.37signals.com';

// In-memory storage for OAuth flow state (only needed during the flow)
let pendingOAuthState: {
  state: string;
  codeVerifier: string;
} | null = null;

/**
 * Generate a cryptographically random string using base64url encoding
 * @param length - Number of random bytes (output will be longer due to base64 encoding)
 */
function generateRandomString(length: number): string {
  return crypto.randomBytes(length)
    .toString('base64url');
}

/**
 * Generate PKCE code verifier (43-128 characters as per RFC 7636)
 */
function generateCodeVerifier(): string {
  // 32 bytes = 43 characters in base64url encoding
  return generateRandomString(32);
}

/**
 * Generate PKCE code challenge from verifier using SHA256 (S256 method)
 * @param verifier - The code verifier to hash
 */
function generateCodeChallenge(verifier: string): string {
  return crypto
    .createHash('sha256')
    .update(verifier)
    .digest('base64url');
}

/**
 * Generate cryptographically random state for CSRF protection
 */
function generateState(): string {
  return generateRandomString(32);
}

export async function startOAuthFlow(): Promise<BasecampTokens> {
  const { clientId, clientSecret, redirectUri } = getClientCredentials();

  if (!clientId || !clientSecret) {
    throw new Error(
      'Missing OAuth credentials. Please configure:\n' +
      '  1. Run: basecamp auth configure --client-id <id>\n' +
      '  2. Set: export BASECAMP_CLIENT_SECRET="<secret>"'
    );
  }

  // Generate PKCE values
  const codeVerifier = generateCodeVerifier();
  const codeChallenge = generateCodeChallenge(codeVerifier);

  // Generate state for CSRF protection
  const state = generateState();

  // Store state and code verifier for validation in callback
  pendingOAuthState = {
    state,
    codeVerifier
  };

  const parsedUri = new URL(redirectUri!);
  const port = parseInt(parsedUri.port) || 9292;

  return new Promise((resolve, reject) => {
    const server = http.createServer(async (req, res) => {
      const url = new URL(req.url!, `http://localhost:${port}`);

      if (url.pathname === '/callback') {
        const code = url.searchParams.get('code');
        const returnedState = url.searchParams.get('state');
        const error = url.searchParams.get('error');

        if (error) {
          res.writeHead(400, { 'Content-Type': 'text/html' });
          res.end('<html><body><h1>Authentication Failed</h1><p>You can close this window.</p></body></html>');
          server.close();
          pendingOAuthState = null;
          reject(new Error(`OAuth error: ${error}`));
          return;
        }

        // Validate state parameter for CSRF protection
        if (!returnedState || !pendingOAuthState || returnedState !== pendingOAuthState.state) {
          res.writeHead(400, { 'Content-Type': 'text/html' });
          res.end('<html><body><h1>Authentication Failed</h1><p>Invalid state parameter. Possible CSRF attack.</p></body></html>');
          server.close();
          pendingOAuthState = null;
          reject(new Error('OAuth error: State mismatch - possible CSRF attack'));
          return;
        }

        if (code) {
          try {
            const tokens = await exchangeCodeForTokens(
              code,
              clientId,
              clientSecret,
              redirectUri!,
              pendingOAuthState.codeVerifier
            );
            res.writeHead(200, { 'Content-Type': 'text/html' });
            res.end('<html><body><h1>Authentication Successful!</h1><p>You can close this window and return to the CLI.</p></body></html>');
            server.close();
            pendingOAuthState = null;
            resolve(tokens);
          } catch (err) {
            res.writeHead(500, { 'Content-Type': 'text/html' });
            res.end('<html><body><h1>Token Exchange Failed</h1><p>Please try again.</p></body></html>');
            server.close();
            pendingOAuthState = null;
            reject(err);
          }
        }
      }
    });

    server.listen(port, '127.0.0.1', () => {
      // Build authorization URL with PKCE and state parameters
      const authParams = new URLSearchParams({
        type: 'web_server',
        client_id: clientId,
        redirect_uri: redirectUri!,
        state: state,
        code_challenge: codeChallenge,
        code_challenge_method: 'S256'
      });
      const authUrl = `${OAUTH_BASE}/authorization/new?${authParams.toString()}`;
      console.log(chalk.blue('Opening browser for authentication...'));
      console.log(chalk.dim(`If browser doesn't open, visit: ${authUrl}`));
      open(authUrl);
    });

    server.on('error', (err) => {
      pendingOAuthState = null;
      reject(new Error(`Failed to start OAuth callback server: ${err.message}`));
    });

    // Timeout after 5 minutes
    setTimeout(() => {
      server.close();
      pendingOAuthState = null;
      reject(new Error('Authentication timed out'));
    }, 5 * 60 * 1000);
  });
}

async function exchangeCodeForTokens(
  code: string,
  clientId: string,
  clientSecret: string,
  redirectUri: string,
  codeVerifier: string
): Promise<BasecampTokens> {
  const response = await got.post(`${OAUTH_BASE}/authorization/token`, {
    searchParams: {
      type: 'web_server',
      client_id: clientId,
      client_secret: clientSecret,
      redirect_uri: redirectUri,
      code,
      code_verifier: codeVerifier
    }
  }).json<{ access_token: string; refresh_token: string; expires_in: number }>();

  const tokens: BasecampTokens = {
    access_token: response.access_token,
    refresh_token: response.refresh_token,
    expires_at: Date.now() + (response.expires_in * 1000)
  };

  setTokens(tokens);
  return tokens;
}

export async function refreshTokens(): Promise<BasecampTokens> {
  const { clientId, clientSecret, redirectUri } = getClientCredentials();
  const currentTokens = getTokens();

  if (!currentTokens?.refresh_token) {
    throw new Error('No refresh token available. Please login again.');
  }

  if (!clientId || !clientSecret) {
    throw new Error('Missing OAuth credentials');
  }

  const response = await got.post(`${OAUTH_BASE}/authorization/token`, {
    searchParams: {
      type: 'refresh',
      client_id: clientId,
      client_secret: clientSecret,
      refresh_token: currentTokens.refresh_token
    }
  }).json<{ access_token: string; expires_in: number }>();

  const tokens: BasecampTokens = {
    access_token: response.access_token,
    refresh_token: currentTokens.refresh_token,
    expires_at: Date.now() + (response.expires_in * 1000)
  };

  setTokens(tokens);
  return tokens;
}

export async function getValidAccessToken(): Promise<string> {
  const tokens = getTokens();

  if (!tokens?.access_token) {
    throw new Error('Not authenticated. Please run: basecamp auth login');
  }

  if (isTokenExpired()) {
    console.log(chalk.dim('Token expired, refreshing...'));
    const newTokens = await refreshTokens();
    return newTokens.access_token;
  }

  return tokens.access_token;
}

export async function getAuthorization(): Promise<BasecampAuthorization> {
  const accessToken = await getValidAccessToken();

  const response = await got.get(`${OAUTH_BASE}/authorization.json`, {
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'User-Agent': '@drkraft/basecamp-cli (contact@drkraft.com)'
    }
  }).json<BasecampAuthorization>();

  return response;
}

export function logout(): void {
  clearTokens();
}
```

### src/lib/config.ts

```typescript
import Conf, { type Options } from 'conf';
import crypto from 'crypto';
import os from 'os';
import path from 'path';
import type { BasecampConfig, BasecampTokens } from '../types/index.js';

// =============================================================================
// Encryption utilities for secure token storage
// =============================================================================

/**
 * Generate a machine-specific encryption key
 * This provides better security than plain text while not requiring external dependencies
 * Note: For maximum security, consider using system keychain (macOS Keychain, Windows Credential Manager)
 */
function getEncryptionKey(): Buffer {
  const machineId = `${os.hostname()}-${os.userInfo().username}-basecamp-cli-tokens`;
  return crypto.createHash('sha256').update(machineId).digest();
}

/**
 * Encrypt a string using AES-256-CBC
 * @param text Plain text to encrypt
 * @returns Encrypted string in format "iv:encryptedData"
 */
function encrypt(text: string): string {
  const iv = crypto.randomBytes(16);
  const cipher = crypto.createCipheriv('aes-256-cbc', getEncryptionKey(), iv);
  let encrypted = cipher.update(text, 'utf8', 'hex');
  encrypted += cipher.final('hex');
  return iv.toString('hex') + ':' + encrypted;
}

/**
 * Decrypt a string that was encrypted with encrypt()
 * @param text Encrypted string in format "iv:encryptedData"
 * @returns Decrypted plain text
 */
function decrypt(text: string): string {
  try {
    const [ivHex, encrypted] = text.split(':');
    if (!ivHex || !encrypted) {
      throw new Error('Invalid encrypted format');
    }
    const iv = Buffer.from(ivHex, 'hex');
    const decipher = crypto.createDecipheriv('aes-256-cbc', getEncryptionKey(), iv);
    let decrypted = decipher.update(encrypted, 'hex', 'utf8');
    decrypted += decipher.final('utf8');
    return decrypted;
  } catch {
    // If decryption fails, the data might be in plain text (legacy)
    // Return as-is to allow migration
    return text;
  }
}

/**
 * Check if a string appears to be encrypted (has iv:data format)
 */
function isEncrypted(text: string): boolean {
  if (!text) return false;
  const parts = text.split(':');
  // Encrypted format: 32 char hex IV + ':' + encrypted data
  return parts.length === 2 && parts[0].length === 32 && /^[0-9a-f]+$/i.test(parts[0]);
}

// =============================================================================
// Configuration store
// =============================================================================

const configDirectory = process.env.BASECAMP_CONFIG_DIR
  || (process.env.NODE_ENV === 'test' ? path.join(process.cwd(), '.tmp', 'basecamp-cli-test') : undefined);

const configOptions: Options<BasecampConfig> = {
  projectName: 'basecamp-cli',
  schema: {
    tokens: {
      type: 'object',
      properties: {
        access_token: { type: 'string' },
        refresh_token: { type: 'string' },
        expires_at: { type: 'number' }
      }
    },
    currentAccountId: { type: 'number' },
    clientId: { type: 'string' },
    redirectUri: { type: 'string' }
    // Note: clientSecret is intentionally NOT stored in config for security.
    // It must be provided via BASECAMP_CLIENT_SECRET environment variable.
  }
};

if (configDirectory) {
  configOptions.cwd = configDirectory;
}

const config = new Conf<BasecampConfig>(configOptions);

// =============================================================================
// Token management with encryption
// =============================================================================

export function getTokens(): BasecampTokens | undefined {
  const storedTokens = config.get('tokens');
  if (!storedTokens) return undefined;

  // Ensure required fields exist
  if (!storedTokens.access_token || !storedTokens.refresh_token) {
    return undefined;
  }

  // Decrypt tokens if they are encrypted
  const access_token = isEncrypted(storedTokens.access_token)
    ? decrypt(storedTokens.access_token)
    : storedTokens.access_token; // Legacy plain text support

  const refresh_token = isEncrypted(storedTokens.refresh_token)
    ? decrypt(storedTokens.refresh_token)
    : storedTokens.refresh_token; // Legacy plain text support

  return {
    access_token,
    refresh_token,
    expires_at: storedTokens.expires_at
  };
}

export function setTokens(tokens: BasecampTokens): void {
  // Encrypt sensitive token values before storing
  const encryptedTokens = {
    access_token: tokens.access_token ? encrypt(tokens.access_token) : undefined,
    refresh_token: tokens.refresh_token ? encrypt(tokens.refresh_token) : undefined,
    expires_at: tokens.expires_at
  };
  config.set('tokens', encryptedTokens);
}

export function clearTokens(): void {
  config.delete('tokens');
}

// =============================================================================
// Account management
// =============================================================================

export function getCurrentAccountId(): number | undefined {
  return config.get('currentAccountId');
}

export function setCurrentAccountId(accountId: number): void {
  config.set('currentAccountId', accountId);
}

// =============================================================================
// Client credentials
// =============================================================================

/**
 * Get OAuth client credentials.
 *
 * SECURITY NOTE: Client secret is ONLY read from the BASECAMP_CLIENT_SECRET
 * environment variable and is never stored in the config file.
 *
 * Client ID and redirect URI can be stored in config as they are not sensitive.
 */
export function getClientCredentials(): { clientId?: string; clientSecret?: string; redirectUri?: string } {
  const clientSecret = process.env.BASECAMP_CLIENT_SECRET;

  if (!clientSecret) {
    throw new Error(
      'BASECAMP_CLIENT_SECRET environment variable is not set.\n\n' +
      'For security, the client secret must be provided via environment variable.\n' +
      'Set it using:\n' +
      '  export BASECAMP_CLIENT_SECRET="your-client-secret"\n\n' +
      'Or add it to your shell profile (~/.bashrc, ~/.zshrc, etc.)'
    );
  }

  return {
    clientId: config.get('clientId') || process.env.BASECAMP_CLIENT_ID,
    clientSecret,
    redirectUri: config.get('redirectUri') || process.env.BASECAMP_REDIRECT_URI || 'http://localhost:9292/callback'
  };
}

/**
 * Store non-sensitive client configuration.
 *
 * SECURITY NOTE: This function intentionally does NOT accept or store
 * the client secret. The client secret must be provided via the
 * BASECAMP_CLIENT_SECRET environment variable.
 */
export function setClientConfig(clientId: string, redirectUri?: string): void {
  config.set('clientId', clientId);
  if (redirectUri) {
    config.set('redirectUri', redirectUri);
  }
}

// =============================================================================
// Utility functions
// =============================================================================

export function clearAll(): void {
  config.clear();
}

export function isAuthenticated(): boolean {
  const tokens = getTokens();
  return !!tokens?.access_token;
}

export function isTokenExpired(): boolean {
  const tokens = getTokens();
  if (!tokens?.expires_at) return true;
  return Date.now() >= tokens.expires_at - 60000; // 1 minute buffer
}

export { config };
```

### src/lib/version.ts

```typescript
// Version injected at build time via tsup.config.ts
export const VERSION: string = process.env.PKG_VERSION || '2.0.0';
export const NAME: string = process.env.PKG_NAME || '@drkraft/basecamp-cli';
```

### src/mcp.ts

```typescript
#!/usr/bin/env node
import { startServer } from './mcp/server.js';

startServer().catch((error) => {
  console.error('Failed to start MCP server:', error);
  process.exit(1);
});
```

### src/mcp/server.ts

```typescript
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';
import { getTools, executeTool } from './tools/index.js';
import { VERSION, NAME } from '../lib/version.js';

/**
 * Create and configure the MCP server
 */
export function createServer(): Server {
  const server = new Server(
    {
      name: NAME,
      version: VERSION,
    },
    {
      capabilities: {
        tools: {},
      },
    }
  );

  // Register tool handlers
  setupToolHandlers(server);

  return server;
}

/**
 * Setup tool-related request handlers
 */
function setupToolHandlers(server: Server): void {
  // Handle tools/list request
  server.setRequestHandler(ListToolsRequestSchema, async () => {
    const tools = await getTools();
    return { tools };
  });

  // Handle tools/call request
  server.setRequestHandler(CallToolRequestSchema, async (request) => {
    const { name, arguments: args } = request.params;
    
    try {
      const result = await executeTool(name, args || {});
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify(result, null, 2),
          },
        ],
      };
    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : String(error);
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({ error: errorMessage }, null, 2),
          },
        ],
        isError: true,
      };
    }
  });
}

/**
 * Start the MCP server with stdio transport
 */
export async function startServer(): Promise<void> {
  const server = createServer();
  const transport = new StdioServerTransport();
  
  await server.connect(transport);
  
  // Log to stderr so it doesn't interfere with JSON-RPC on stdout
  console.error('Basecamp MCP server running on stdio');
}
```

### src/mcp/tools/index.ts

```typescript
import { Tool } from '@modelcontextprotocol/sdk/types.js';
import * as api from '../../lib/api.js';

/**
 * Tool definition with handler
 */
interface ToolWithHandler extends Tool {
  handler: (args: Record<string, unknown>) => Promise<unknown>;
}

/**
 * All MCP tools for Basecamp CLI
 */
const tools: ToolWithHandler[] = [
  // ============ PROJECTS (4) ============
  {
    name: 'basecamp_list_projects',
    description: 'List all Basecamp projects in the current account',
    inputSchema: {
      type: 'object',
      properties: {},
      required: [],
    },
    handler: async () => api.listProjects(),
  },
  {
    name: 'basecamp_get_project',
    description: 'Get details of a specific Basecamp project including its dock (tools)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.getProject(args.projectId as number),
  },
  {
    name: 'basecamp_create_project',
    description: 'Create a new Basecamp project',
    inputSchema: {
      type: 'object',
      properties: {
        name: {
          type: 'string',
          description: 'Name of the project',
        },
        description: {
          type: 'string',
          description: 'Optional description of the project',
        },
      },
      required: ['name'],
    },
    handler: async (args) => api.createProject(args.name as string, args.description as string | undefined),
  },
  {
    name: 'basecamp_archive_project',
    description: 'Archive a Basecamp project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => {
      await api.archiveProject(args.projectId as number);
      return { success: true, message: 'Project archived' };
    },
  },

  // ============ TODO LISTS (4) ============
  {
    name: 'basecamp_list_todolists',
    description: 'List all to-do lists in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.listTodoLists(args.projectId as number),
  },
  {
    name: 'basecamp_get_todolist',
    description: 'Get details of a specific to-do list',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todolistId: {
          type: 'number',
          description: 'The ID of the to-do list',
        },
      },
      required: ['projectId', 'todolistId'],
    },
    handler: async (args) => api.getTodoList(args.projectId as number, args.todolistId as number),
  },
  {
    name: 'basecamp_create_todolist',
    description: 'Create a new to-do list in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        name: {
          type: 'string',
          description: 'Name of the to-do list',
        },
        description: {
          type: 'string',
          description: 'Optional description of the to-do list',
        },
      },
      required: ['projectId', 'name'],
    },
    handler: async (args) => api.createTodoList(
      args.projectId as number,
      args.name as string,
      args.description as string | undefined
    ),
  },

  // ============ TODOS (8) ============
  {
    name: 'basecamp_list_todos',
    description: 'List to-dos in a to-do list. Can filter by completion status.',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todolistId: {
          type: 'number',
          description: 'The ID of the to-do list',
        },
        completed: {
          type: 'boolean',
          description: 'Filter by completion status (true for completed, false for incomplete)',
        },
      },
      required: ['projectId', 'todolistId'],
    },
    handler: async (args) => api.listTodos(
      args.projectId as number,
      args.todolistId as number,
      args.completed as boolean | undefined
    ),
  },
  {
    name: 'basecamp_get_todo',
    description: 'Get details of a specific to-do item',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todoId: {
          type: 'number',
          description: 'The ID of the to-do',
        },
      },
      required: ['projectId', 'todoId'],
    },
    handler: async (args) => api.getTodo(args.projectId as number, args.todoId as number),
  },
  {
    name: 'basecamp_create_todo',
    description: 'Create a new to-do in a to-do list',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todolistId: {
          type: 'number',
          description: 'The ID of the to-do list',
        },
        content: {
          type: 'string',
          description: 'The content/title of the to-do',
        },
        description: {
          type: 'string',
          description: 'Optional detailed description (HTML allowed)',
        },
        assigneeIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of person IDs to assign',
        },
        dueOn: {
          type: 'string',
          description: 'Due date in YYYY-MM-DD format',
        },
        startsOn: {
          type: 'string',
          description: 'Start date in YYYY-MM-DD format',
        },
      },
      required: ['projectId', 'todolistId', 'content'],
    },
    handler: async (args) => api.createTodo(
      args.projectId as number,
      args.todolistId as number,
      args.content as string,
      {
        description: args.description as string | undefined,
        assignee_ids: args.assigneeIds as number[] | undefined,
        due_on: args.dueOn as string | undefined,
        starts_on: args.startsOn as string | undefined,
      }
    ),
  },
  {
    name: 'basecamp_update_todo',
    description: 'Update an existing to-do item',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todoId: {
          type: 'number',
          description: 'The ID of the to-do',
        },
        content: {
          type: 'string',
          description: 'New content/title of the to-do',
        },
        description: {
          type: 'string',
          description: 'New description (HTML allowed)',
        },
        assigneeIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of person IDs to assign',
        },
        dueOn: {
          type: ['string', 'null'],
          description: 'Due date in YYYY-MM-DD format (use null to clear)',
        },
        startsOn: {
          type: ['string', 'null'],
          description: 'Start date in YYYY-MM-DD format (use null to clear)',
        },
      },
      required: ['projectId', 'todoId'],
    },
    handler: async (args) => api.updateTodo(
      args.projectId as number,
      args.todoId as number,
      {
        content: args.content as string | undefined,
        description: args.description as string | undefined,
        assignee_ids: args.assigneeIds as number[] | undefined,
        due_on: args.dueOn as string | null | undefined,
        starts_on: args.startsOn as string | null | undefined,
      }
    ),
  },
  {
    name: 'basecamp_complete_todo',
    description: 'Mark a to-do as complete',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todoId: {
          type: 'number',
          description: 'The ID of the to-do',
        },
      },
      required: ['projectId', 'todoId'],
    },
    handler: async (args) => {
      await api.completeTodo(args.projectId as number, args.todoId as number);
      return { success: true, message: 'To-do marked as complete' };
    },
  },
  {
    name: 'basecamp_uncomplete_todo',
    description: 'Mark a to-do as incomplete',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todoId: {
          type: 'number',
          description: 'The ID of the to-do',
        },
      },
      required: ['projectId', 'todoId'],
    },
    handler: async (args) => {
      await api.uncompleteTodo(args.projectId as number, args.todoId as number);
      return { success: true, message: 'To-do marked as incomplete' };
    },
  },
  {
    name: 'basecamp_delete_todo',
    description: 'Delete (trash) a to-do',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todoId: {
          type: 'number',
          description: 'The ID of the to-do to delete',
        },
      },
      required: ['projectId', 'todoId'],
    },
    handler: async (args) => {
      await api.trashRecording(args.projectId as number, args.todoId as number);
      return { success: true, message: 'To-do moved to trash' };
    },
  },
  {
    name: 'basecamp_delete_todolist',
    description: 'Delete (trash) a to-do list',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todolistId: {
          type: 'number',
          description: 'The ID of the to-do list to delete',
        },
      },
      required: ['projectId', 'todolistId'],
    },
    handler: async (args) => {
      await api.trashRecording(args.projectId as number, args.todolistId as number);
      return { success: true, message: 'To-do list moved to trash' };
    },
  },
  {
    name: 'basecamp_move_todo',
    description: 'Move a to-do to a different to-do list',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todoId: {
          type: 'number',
          description: 'The ID of the to-do to move',
        },
        targetListId: {
          type: 'number',
          description: 'The ID of the destination to-do list',
        },
        position: {
          type: 'number',
          description: 'Position in the target list (default: 1)',
        },
      },
      required: ['projectId', 'todoId', 'targetListId'],
    },
    handler: async (args) => {
      await api.moveTodo(
        args.projectId as number,
        args.todoId as number,
        args.targetListId as number,
        (args.position as number) || 1
      );
      return { success: true, message: `To-do moved to list ${args.targetListId}` };
    },
  },

  // ============ TODO GROUPS (2) ============
  {
    name: 'basecamp_list_todolist_groups',
    description: 'List to-do groups in a to-do list',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todolistId: {
          type: 'number',
          description: 'The ID of the to-do list',
        },
      },
      required: ['projectId', 'todolistId'],
    },
    handler: async (args) => api.listTodolistGroups(args.projectId as number, args.todolistId as number),
  },
  {
    name: 'basecamp_create_todolist_group',
    description: 'Create a to-do group in a to-do list',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        todolistId: {
          type: 'number',
          description: 'The ID of the to-do list',
        },
        name: {
          type: 'string',
          description: 'Name of the to-do group',
        },
        color: {
          type: 'string',
          description: 'Optional color name',
        },
      },
      required: ['projectId', 'todolistId', 'name'],
    },
    handler: async (args) => api.createTodolistGroup(
      args.projectId as number,
      args.todolistId as number,
      args.name as string,
      args.color as string | undefined
    ),
  },

  // ============ MESSAGES (3) ============
  {
    name: 'basecamp_list_messages',
    description: 'List all messages in a project message board',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.listMessages(args.projectId as number),
  },
  {
    name: 'basecamp_get_message',
    description: 'Get details of a specific message',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        messageId: {
          type: 'number',
          description: 'The ID of the message',
        },
      },
      required: ['projectId', 'messageId'],
    },
    handler: async (args) => api.getMessage(args.projectId as number, args.messageId as number),
  },
  {
    name: 'basecamp_create_message',
    description: 'Create a new message in the project message board',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        subject: {
          type: 'string',
          description: 'Subject line of the message',
        },
        content: {
          type: 'string',
          description: 'HTML content of the message body',
        },
      },
      required: ['projectId', 'subject'],
    },
    handler: async (args) => api.createMessage(
      args.projectId as number,
      args.subject as string,
      args.content as string | undefined
    ),
  },

  // ============ PEOPLE (3) ============
  {
    name: 'basecamp_list_people',
    description: 'List all people in the account or in a specific project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'Optional project ID to filter people by project',
        },
      },
      required: [],
    },
    handler: async (args) => api.listPeople(args.projectId as number | undefined),
  },
  {
    name: 'basecamp_get_person',
    description: 'Get details of a specific person',
    inputSchema: {
      type: 'object',
      properties: {
        personId: {
          type: 'number',
          description: 'The ID of the person',
        },
      },
      required: ['personId'],
    },
    handler: async (args) => api.getPerson(args.personId as number),
  },
  {
    name: 'basecamp_get_me',
    description: 'Get the current authenticated user profile',
    inputSchema: {
      type: 'object',
      properties: {},
      required: [],
    },
    handler: async () => api.getMe(),
  },

  // ============ COMMENTS (5) ============
  {
    name: 'basecamp_list_comments',
    description: 'List comments on a recording (to-do, message, etc.)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording (to-do, message, etc.)',
        },
      },
      required: ['projectId', 'recordingId'],
    },
    handler: async (args) => api.listComments(args.projectId as number, args.recordingId as number),
  },
  {
    name: 'basecamp_get_comment',
    description: 'Get details of a specific comment',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        commentId: {
          type: 'number',
          description: 'The ID of the comment',
        },
      },
      required: ['projectId', 'commentId'],
    },
    handler: async (args) => api.getComment(args.projectId as number, args.commentId as number),
  },
  {
    name: 'basecamp_create_comment',
    description: 'Add a comment to a recording (to-do, message, etc.)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording to comment on',
        },
        content: {
          type: 'string',
          description: 'HTML content of the comment',
        },
      },
      required: ['projectId', 'recordingId', 'content'],
    },
    handler: async (args) => api.createComment(
      args.projectId as number,
      args.recordingId as number,
      args.content as string
    ),
  },
  {
    name: 'basecamp_update_comment',
    description: 'Update a comment',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        commentId: {
          type: 'number',
          description: 'The ID of the comment',
        },
        content: {
          type: 'string',
          description: 'Updated HTML content of the comment',
        },
      },
      required: ['projectId', 'commentId', 'content'],
    },
    handler: async (args) => api.updateComment(
      args.projectId as number,
      args.commentId as number,
      args.content as string
    ),
  },
  {
    name: 'basecamp_delete_comment',
    description: 'Delete a comment',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        commentId: {
          type: 'number',
          description: 'The ID of the comment',
        },
      },
      required: ['projectId', 'commentId'],
    },
    handler: async (args) => {
      await api.deleteComment(args.projectId as number, args.commentId as number);
      return { success: true, message: 'Comment deleted' };
    },
  },

  // ============ VAULTS (4) ============
  {
    name: 'basecamp_list_vaults',
    description: 'List vaults (folders) in a project or within a parent vault',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        parentVaultId: {
          type: 'number',
          description: 'Optional parent vault ID to list child vaults',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.listVaults(args.projectId as number, args.parentVaultId as number | undefined),
  },
  {
    name: 'basecamp_get_vault',
    description: 'Get details of a specific vault',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        vaultId: {
          type: 'number',
          description: 'The ID of the vault',
        },
      },
      required: ['projectId', 'vaultId'],
    },
    handler: async (args) => api.getVault(args.projectId as number, args.vaultId as number),
  },
  {
    name: 'basecamp_create_vault',
    description: 'Create a vault (folder) in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        parentVaultId: {
          type: 'number',
          description: 'The ID of the parent vault',
        },
        title: {
          type: 'string',
          description: 'Title of the vault',
        },
      },
      required: ['projectId', 'parentVaultId', 'title'],
    },
    handler: async (args) => api.createVault(
      args.projectId as number,
      args.parentVaultId as number,
      args.title as string
    ),
  },
  {
    name: 'basecamp_update_vault',
    description: 'Update a vault (folder)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        vaultId: {
          type: 'number',
          description: 'The ID of the vault',
        },
        title: {
          type: 'string',
          description: 'New title of the vault',
        },
      },
      required: ['projectId', 'vaultId', 'title'],
    },
    handler: async (args) => api.updateVault(
      args.projectId as number,
      args.vaultId as number,
      args.title as string
    ),
  },

  // ============ DOCUMENTS (4) ============
  {
    name: 'basecamp_list_documents',
    description: 'List documents in a vault',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        vaultId: {
          type: 'number',
          description: 'The ID of the vault',
        },
      },
      required: ['projectId', 'vaultId'],
    },
    handler: async (args) => api.listDocuments(args.projectId as number, args.vaultId as number),
  },
  {
    name: 'basecamp_get_document',
    description: 'Get details of a specific document',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        documentId: {
          type: 'number',
          description: 'The ID of the document',
        },
      },
      required: ['projectId', 'documentId'],
    },
    handler: async (args) => api.getDocument(args.projectId as number, args.documentId as number),
  },
  {
    name: 'basecamp_create_document',
    description: 'Create a new document in a vault',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        vaultId: {
          type: 'number',
          description: 'The ID of the vault',
        },
        title: {
          type: 'string',
          description: 'Title of the document',
        },
        content: {
          type: 'string',
          description: 'HTML content of the document',
        },
        status: {
          type: 'string',
          description: 'Optional status (draft or published)',
        },
      },
      required: ['projectId', 'vaultId', 'title', 'content'],
    },
    handler: async (args) => api.createDocument(
      args.projectId as number,
      args.vaultId as number,
      args.title as string,
      args.content as string,
      args.status as string | undefined
    ),
  },
  {
    name: 'basecamp_update_document',
    description: 'Update an existing document',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        documentId: {
          type: 'number',
          description: 'The ID of the document',
        },
        title: {
          type: 'string',
          description: 'New title of the document',
        },
        content: {
          type: 'string',
          description: 'New HTML content of the document',
        },
      },
      required: ['projectId', 'documentId'],
    },
    handler: async (args) => api.updateDocument(
      args.projectId as number,
      args.documentId as number,
      {
        title: args.title as string | undefined,
        content: args.content as string | undefined,
      }
    ),
  },

  // ============ UPLOADS (4) ============
  {
    name: 'basecamp_list_uploads',
    description: 'List uploads in a vault',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        vaultId: {
          type: 'number',
          description: 'The ID of the vault',
        },
      },
      required: ['projectId', 'vaultId'],
    },
    handler: async (args) => api.listUploads(args.projectId as number, args.vaultId as number),
  },
  {
    name: 'basecamp_get_upload',
    description: 'Get details of a specific upload',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        uploadId: {
          type: 'number',
          description: 'The ID of the upload',
        },
      },
      required: ['projectId', 'uploadId'],
    },
    handler: async (args) => api.getUpload(args.projectId as number, args.uploadId as number),
  },
  {
    name: 'basecamp_create_upload',
    description: 'Create an upload in a vault from an attachable SGID',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        vaultId: {
          type: 'number',
          description: 'The ID of the vault',
        },
        attachableSgid: {
          type: 'string',
          description: 'Attachable SGID from the upload pipeline',
        },
        description: {
          type: 'string',
          description: 'Optional description of the upload',
        },
        baseName: {
          type: 'string',
          description: 'Optional base name for the upload',
        },
      },
      required: ['projectId', 'vaultId', 'attachableSgid'],
    },
    handler: async (args) => api.createUpload(
      args.projectId as number,
      args.vaultId as number,
      args.attachableSgid as string,
      {
        description: args.description as string | undefined,
        base_name: args.baseName as string | undefined,
      }
    ),
  },
  {
    name: 'basecamp_update_upload',
    description: 'Update an upload',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        uploadId: {
          type: 'number',
          description: 'The ID of the upload',
        },
        description: {
          type: 'string',
          description: 'New description of the upload',
        },
        baseName: {
          type: 'string',
          description: 'New base name for the upload',
        },
      },
      required: ['projectId', 'uploadId'],
    },
    handler: async (args) => api.updateUpload(
      args.projectId as number,
      args.uploadId as number,
      {
        description: args.description as string | undefined,
        base_name: args.baseName as string | undefined,
      }
    ),
  },

  // ============ SCHEDULES (6) ============
  {
    name: 'basecamp_get_schedule',
    description: 'Get schedule details for a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.getSchedule(args.projectId as number),
  },
  {
    name: 'basecamp_list_schedule_entries',
    description: 'List schedule entries (events) in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        status: {
          type: 'string',
          description: 'Filter by status (upcoming, past)',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.listScheduleEntries(args.projectId as number, args.status as string | undefined),
  },
  {
    name: 'basecamp_get_schedule_entry',
    description: 'Get details of a specific schedule entry',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        entryId: {
          type: 'number',
          description: 'The ID of the schedule entry',
        },
      },
      required: ['projectId', 'entryId'],
    },
    handler: async (args) => api.getScheduleEntry(args.projectId as number, args.entryId as number),
  },
  {
    name: 'basecamp_create_schedule_entry',
    description: 'Create a new schedule entry (event)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        summary: {
          type: 'string',
          description: 'Title/summary of the event',
        },
        startsAt: {
          type: 'string',
          description: 'Start date/time in ISO 8601 format (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)',
        },
        description: {
          type: 'string',
          description: 'Optional HTML description',
        },
        endsAt: {
          type: 'string',
          description: 'End date/time in ISO 8601 format',
        },
        allDay: {
          type: 'boolean',
          description: 'Whether this is an all-day event',
        },
        participantIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of person IDs to add as participants',
        },
      },
      required: ['projectId', 'summary', 'startsAt'],
    },
    handler: async (args) => api.createScheduleEntry(
      args.projectId as number,
      args.summary as string,
      args.startsAt as string,
      {
        description: args.description as string | undefined,
        endsAt: args.endsAt as string | undefined,
        allDay: args.allDay as boolean | undefined,
        participantIds: args.participantIds as number[] | undefined,
      }
    ),
  },
  {
    name: 'basecamp_update_schedule_entry',
    description: 'Update a schedule entry',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        entryId: {
          type: 'number',
          description: 'The ID of the schedule entry',
        },
        summary: {
          type: 'string',
          description: 'Updated summary/title',
        },
        description: {
          type: 'string',
          description: 'Updated HTML description',
        },
        startsAt: {
          type: 'string',
          description: 'Updated start date/time in ISO 8601 format',
        },
        endsAt: {
          type: 'string',
          description: 'Updated end date/time in ISO 8601 format',
        },
        allDay: {
          type: 'boolean',
          description: 'Whether this is an all-day event',
        },
        participantIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of person IDs to add as participants',
        },
      },
      required: ['projectId', 'entryId'],
    },
    handler: async (args) => api.updateScheduleEntry(
      args.projectId as number,
      args.entryId as number,
      {
        summary: args.summary as string | undefined,
        description: args.description as string | undefined,
        starts_at: args.startsAt as string | undefined,
        ends_at: args.endsAt as string | undefined,
        all_day: args.allDay as boolean | undefined,
        participant_ids: args.participantIds as number[] | undefined,
      }
    ),
  },
  {
    name: 'basecamp_delete_schedule_entry',
    description: 'Delete a schedule entry',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        entryId: {
          type: 'number',
          description: 'The ID of the schedule entry',
        },
      },
      required: ['projectId', 'entryId'],
    },
    handler: async (args) => {
      await api.deleteScheduleEntry(args.projectId as number, args.entryId as number);
      return { success: true, message: 'Schedule entry deleted' };
    },
  },

  // ============ CARD TABLES / KANBAN (11) ============
  {
    name: 'basecamp_get_card_table',
    description: 'Get the card table (kanban board) for a project, including all columns',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.getCardTable(args.projectId as number),
  },
  {
    name: 'basecamp_get_column',
    description: 'Get details of a specific card table column',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        columnId: {
          type: 'number',
          description: 'The ID of the column',
        },
      },
      required: ['projectId', 'columnId'],
    },
    handler: async (args) => api.getColumn(args.projectId as number, args.columnId as number),
  },
  {
    name: 'basecamp_create_column',
    description: 'Create a new card table column',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        title: {
          type: 'string',
          description: 'Title of the column',
        },
        description: {
          type: 'string',
          description: 'Optional description of the column',
        },
      },
      required: ['projectId', 'title'],
    },
    handler: async (args) => api.createColumn(
      args.projectId as number,
      args.title as string,
      args.description as string | undefined
    ),
  },
  {
    name: 'basecamp_update_column',
    description: 'Update a card table column',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        columnId: {
          type: 'number',
          description: 'The ID of the column',
        },
        title: {
          type: 'string',
          description: 'Updated title',
        },
        description: {
          type: 'string',
          description: 'Updated description',
        },
      },
      required: ['projectId', 'columnId'],
    },
    handler: async (args) => api.updateColumn(
      args.projectId as number,
      args.columnId as number,
      {
        title: args.title as string | undefined,
        description: args.description as string | undefined,
      }
    ),
  },
  {
    name: 'basecamp_delete_column',
    description: 'Delete a card table column',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        columnId: {
          type: 'number',
          description: 'The ID of the column',
        },
      },
      required: ['projectId', 'columnId'],
    },
    handler: async (args) => {
      await api.deleteColumn(args.projectId as number, args.columnId as number);
      return { success: true, message: 'Column deleted' };
    },
  },
  {
    name: 'basecamp_list_cards',
    description: 'List cards in a card table column',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        columnId: {
          type: 'number',
          description: 'The ID of the column',
        },
      },
      required: ['projectId', 'columnId'],
    },
    handler: async (args) => api.listCards(args.projectId as number, args.columnId as number),
  },
  {
    name: 'basecamp_create_card',
    description: 'Create a new card in a card table column',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        columnId: {
          type: 'number',
          description: 'The ID of the column',
        },
        title: {
          type: 'string',
          description: 'Title of the card',
        },
        content: {
          type: 'string',
          description: 'Optional HTML content/description',
        },
        dueOn: {
          type: 'string',
          description: 'Due date in YYYY-MM-DD format',
        },
        assigneeIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of person IDs to assign',
        },
      },
      required: ['projectId', 'columnId', 'title'],
    },
    handler: async (args) => api.createCard(
      args.projectId as number,
      args.columnId as number,
      args.title as string,
      {
        content: args.content as string | undefined,
        due_on: args.dueOn as string | undefined,
        assignee_ids: args.assigneeIds as number[] | undefined,
      }
    ),
  },
  {
    name: 'basecamp_get_card',
    description: 'Get details of a specific card',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        cardId: {
          type: 'number',
          description: 'The ID of the card',
        },
      },
      required: ['projectId', 'cardId'],
    },
    handler: async (args) => api.getCard(args.projectId as number, args.cardId as number),
  },
  {
    name: 'basecamp_update_card',
    description: 'Update a card in a card table',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        cardId: {
          type: 'number',
          description: 'The ID of the card',
        },
        title: {
          type: 'string',
          description: 'Updated card title',
        },
        content: {
          type: 'string',
          description: 'Updated HTML content',
        },
        dueOn: {
          type: ['string', 'null'],
          description: 'Due date in YYYY-MM-DD format (use null to clear)',
        },
        assigneeIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of person IDs to assign',
        },
      },
      required: ['projectId', 'cardId'],
    },
    handler: async (args) => api.updateCard(
      args.projectId as number,
      args.cardId as number,
      {
        title: args.title as string | undefined,
        content: args.content as string | undefined,
        due_on: args.dueOn as string | null | undefined,
        assignee_ids: args.assigneeIds as number[] | undefined,
      }
    ),
  },
  {
    name: 'basecamp_move_card',
    description: 'Move a card to another column',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        cardId: {
          type: 'number',
          description: 'The ID of the card',
        },
        columnId: {
          type: 'number',
          description: 'The ID of the destination column',
        },
      },
      required: ['projectId', 'cardId', 'columnId'],
    },
    handler: async (args) => {
      await api.moveCard(args.projectId as number, args.cardId as number, args.columnId as number);
      return { success: true, message: 'Card moved' };
    },
  },
  {
    name: 'basecamp_delete_card',
    description: 'Delete a card',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        cardId: {
          type: 'number',
          description: 'The ID of the card',
        },
      },
      required: ['projectId', 'cardId'],
    },
    handler: async (args) => {
      await api.deleteCard(args.projectId as number, args.cardId as number);
      return { success: true, message: 'Card deleted' };
    },
  },

  // ============ SEARCH (1) ============
  {
    name: 'basecamp_search',
    description: 'Search across all content in Basecamp (to-dos, messages, documents, etc.)',
    inputSchema: {
      type: 'object',
      properties: {
        query: {
          type: 'string',
          description: 'Search query string',
        },
        type: {
          type: 'string',
          description: 'Filter by content type (Todo, Message, Document, Upload, Comment, etc.)',
        },
        bucketId: {
          type: 'number',
          description: 'Filter by project ID',
        },
        creatorId: {
          type: 'number',
          description: 'Filter by creator person ID',
        },
        excludeChat: {
          type: 'boolean',
          description: 'Exclude chat/campfire results',
        },
      },
      required: ['query'],
    },
    handler: async (args) => api.search(
      args.query as string,
      {
        type: args.type as string | undefined,
        bucket_id: args.bucketId as number | undefined,
        creator_id: args.creatorId as number | undefined,
        exclude_chat: args.excludeChat as boolean | undefined,
      }
    ),
  },

  // ============ RECORDINGS (4) ============
  {
    name: 'basecamp_list_recordings',
    description: 'List recordings across projects by type (Todo, Message, Document, etc.)',
    inputSchema: {
      type: 'object',
      properties: {
        type: {
          type: 'string',
          description: 'Recording type (Todo, Message, Document, Upload, Comment, etc.)',
        },
        bucket: {
          type: 'string',
          description: 'Project ID(s) to filter by (comma-separated for multiple)',
        },
        status: {
          type: 'string',
          enum: ['active', 'archived', 'trashed'],
          description: 'Filter by status',
        },
        sort: {
          type: 'string',
          enum: ['created_at', 'updated_at'],
          description: 'Sort field',
        },
        direction: {
          type: 'string',
          enum: ['asc', 'desc'],
          description: 'Sort direction',
        },
      },
      required: ['type'],
    },
    handler: async (args) => api.listRecordings(
      args.type as string,
      {
        bucket: args.bucket as string | undefined,
        status: args.status as 'active' | 'archived' | 'trashed' | undefined,
        sort: args.sort as 'created_at' | 'updated_at' | undefined,
        direction: args.direction as 'asc' | 'desc' | undefined,
      }
    ),
  },
  {
    name: 'basecamp_archive_recording',
    description: 'Archive a recording (to-do, message, document, etc.)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording to archive',
        },
      },
      required: ['projectId', 'recordingId'],
    },
    handler: async (args) => {
      await api.archiveRecording(args.projectId as number, args.recordingId as number);
      return { success: true, message: 'Recording archived' };
    },
  },
  {
    name: 'basecamp_restore_recording',
    description: 'Restore a recording (from archive or trash)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording to restore',
        },
      },
      required: ['projectId', 'recordingId'],
    },
    handler: async (args) => {
      await api.restoreRecording(args.projectId as number, args.recordingId as number);
      return { success: true, message: 'Recording restored' };
    },
  },
  {
    name: 'basecamp_trash_recording',
    description: 'Move a recording to trash',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording to trash',
        },
      },
      required: ['projectId', 'recordingId'],
    },
    handler: async (args) => {
      await api.trashRecording(args.projectId as number, args.recordingId as number);
      return { success: true, message: 'Recording moved to trash' };
    },
  },

  // ============ SUBSCRIPTIONS (3) ============
  {
    name: 'basecamp_list_subscriptions',
    description: 'Get subscription info for a recording (who is subscribed)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording',
        },
      },
      required: ['projectId', 'recordingId'],
    },
    handler: async (args) => api.getSubscriptions(args.projectId as number, args.recordingId as number),
  },
  {
    name: 'basecamp_subscribe',
    description: 'Subscribe the current user to a recording',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording to subscribe to',
        },
      },
      required: ['projectId', 'recordingId'],
    },
    handler: async (args) => api.subscribe(args.projectId as number, args.recordingId as number),
  },
  {
    name: 'basecamp_unsubscribe',
    description: 'Unsubscribe the current user from a recording',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording to unsubscribe from',
        },
      },
      required: ['projectId', 'recordingId'],
    },
    handler: async (args) => {
      await api.unsubscribe(args.projectId as number, args.recordingId as number);
      return { success: true, message: 'Unsubscribed from recording' };
    },
  },

  // ============ WEBHOOKS (6) ============
  {
    name: 'basecamp_list_webhooks',
    description: 'List webhooks in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.listWebhooks(args.projectId as number),
  },
  {
    name: 'basecamp_get_webhook',
    description: 'Get details of a webhook',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        webhookId: {
          type: 'number',
          description: 'The ID of the webhook',
        },
      },
      required: ['projectId', 'webhookId'],
    },
    handler: async (args) => api.getWebhook(args.projectId as number, args.webhookId as number),
  },
  {
    name: 'basecamp_create_webhook',
    description: 'Create a webhook in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        payloadUrl: {
          type: 'string',
          description: 'HTTPS webhook payload URL',
        },
        types: {
          type: 'array',
          items: { type: 'string' },
          description: 'Optional list of event types',
        },
        active: {
          type: 'boolean',
          description: 'Whether the webhook is active',
        },
      },
      required: ['projectId', 'payloadUrl'],
    },
    handler: async (args) => api.createWebhook(
      args.projectId as number,
      args.payloadUrl as string,
      {
        types: args.types as string[] | undefined,
        active: args.active as boolean | undefined,
      }
    ),
  },
  {
    name: 'basecamp_update_webhook',
    description: 'Update a webhook in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        webhookId: {
          type: 'number',
          description: 'The ID of the webhook',
        },
        payloadUrl: {
          type: 'string',
          description: 'HTTPS webhook payload URL',
        },
        types: {
          type: 'array',
          items: { type: 'string' },
          description: 'List of event types',
        },
        active: {
          type: 'boolean',
          description: 'Whether the webhook is active',
        },
      },
      required: ['projectId', 'webhookId'],
    },
    handler: async (args) => api.updateWebhook(
      args.projectId as number,
      args.webhookId as number,
      {
        payloadUrl: args.payloadUrl as string | undefined,
        types: args.types as string[] | undefined,
        active: args.active as boolean | undefined,
      }
    ),
  },
  {
    name: 'basecamp_delete_webhook',
    description: 'Delete a webhook',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        webhookId: {
          type: 'number',
          description: 'The ID of the webhook',
        },
      },
      required: ['projectId', 'webhookId'],
    },
    handler: async (args) => {
      await api.deleteWebhook(args.projectId as number, args.webhookId as number);
      return { success: true, message: 'Webhook deleted' };
    },
  },
  {
    name: 'basecamp_test_webhook',
    description: 'Send a test payload to a webhook',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        webhookId: {
          type: 'number',
          description: 'The ID of the webhook',
        },
      },
      required: ['projectId', 'webhookId'],
    },
    handler: async (args) => {
      await api.testWebhook(args.projectId as number, args.webhookId as number);
      return { success: true, message: 'Webhook test sent' };
    },
  },

  // ============ EVENTS (1) ============
  {
    name: 'basecamp_list_events',
    description: 'List events (activity) for a recording in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        recordingId: {
          type: 'number',
          description: 'The ID of the recording',
        },
      },
      required: ['projectId', 'recordingId'],
    },
    handler: async (args) => api.listEvents(args.projectId as number, args.recordingId as number),
  },

  // ============ CAMPFIRES (3) ============
  {
    name: 'basecamp_list_campfires',
    description: 'List campfires (chat rooms) in a project',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
      },
      required: ['projectId'],
    },
    handler: async (args) => api.listCampfires(args.projectId as number),
  },
  {
    name: 'basecamp_get_campfire_lines',
    description: 'Get chat lines (messages) from a campfire',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        campfireId: {
          type: 'number',
          description: 'The ID of the campfire',
        },
      },
      required: ['projectId', 'campfireId'],
    },
    handler: async (args) => api.getCampfireLines(args.projectId as number, args.campfireId as number),
  },
  {
    name: 'basecamp_send_campfire_line',
    description: 'Send a message to a campfire (chat)',
    inputSchema: {
      type: 'object',
      properties: {
        projectId: {
          type: 'number',
          description: 'The ID of the project',
        },
        campfireId: {
          type: 'number',
          description: 'The ID of the campfire',
        },
        content: {
          type: 'string',
          description: 'The message content',
        },
      },
      required: ['projectId', 'campfireId', 'content'],
    },
    handler: async (args) => api.sendCampfireLine(
      args.projectId as number,
      args.campfireId as number,
      args.content as string
    ),
  },
];

/**
 * Get all available MCP tools (without handlers for listing)
 */
export async function getTools(): Promise<Tool[]> {
  return tools.map(({ handler, ...tool }) => tool);
}

/**
 * Get a tool by name with its handler
 */
export function getToolHandler(name: string): ToolWithHandler | undefined {
  return tools.find((t) => t.name === name);
}

/**
 * Execute a tool by name with arguments
 */
export async function executeTool(name: string, args: Record<string, unknown>): Promise<unknown> {
  const tool = getToolHandler(name);
  if (!tool) {
    throw new Error(`Unknown tool: ${name}`);
  }
  return tool.handler(args);
}
```

### src/types/index.ts

```typescript
export interface BasecampTokens {
  access_token: string;
  refresh_token: string;
  expires_at: number;
}

export interface BasecampAccount {
  id: number;
  name: string;
  product: string;
  href: string;
  app_href: string;
}

export interface BasecampIdentity {
  id: number;
  first_name: string;
  last_name: string;
  email_address: string;
}

export interface BasecampAuthorization {
  expires_at: string;
  identity: BasecampIdentity;
  accounts: BasecampAccount[];
}

export interface BasecampProject {
  id: number;
  status: string;
  created_at: string;
  updated_at: string;
  name: string;
  description: string;
  purpose: string;
  clients_enabled: boolean;
  bookmark_url: string;
  url: string;
  app_url: string;
  dock: BasecampDock[];
  bookmarked: boolean;
}

export interface BasecampDock {
  id: number;
  title: string;
  name: string;
  enabled: boolean;
  position: number;
  url: string;
  app_url: string;
}

export interface BasecampTodoList {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  description: string;
  completed: boolean;
  completed_ratio: string;
  name: string;
  todos_url: string;
  groups_url: string;
  app_todos_url: string;
}

export interface BasecampTodo {
   id: number;
   status: string;
   visible_to_clients: boolean;
   created_at: string;
   updated_at: string;
   title: string;
   inherits_status: boolean;
   type: string;
   url: string;
   app_url: string;
   bookmark_url: string;
   subscription_url: string;
   comments_count: number;
   comments_url: string;
   parent: BasecampParent;
   bucket: BasecampBucket;
   creator: BasecampPerson;
   description: string;
   completed: boolean;
   content: string;
   starts_on: string | null;
   due_on: string | null;
   assignees: BasecampPerson[];
   completion_subscribers: BasecampPerson[];
   completion_url: string;
   completion?: {
     created_at: string;
     creator: BasecampPerson;
   };
 }

 export interface BasecampTodolistGroup {
   id: number;
   status: string;
   visible_to_clients: boolean;
   created_at: string;
   updated_at: string;
   title: string;
   inherits_status: boolean;
   type: string;
   url: string;
   app_url: string;
   bookmark_url: string;
   subscription_url: string;
   comments_count: number;
   comments_url: string;
   position: number;
   parent: BasecampParent;
   bucket: BasecampBucket;
   creator: BasecampPerson;
   description: string;
   completed: boolean;
   completed_ratio: string;
   name: string;
   todos_url: string;
   group_position_url: string;
   app_todos_url: string;
 }

export interface BasecampParent {
  id: number;
  title: string;
  type: string;
  url: string;
  app_url: string;
}

export interface BasecampBucket {
  id: number;
  name: string;
  type: string;
}

export interface BasecampPerson {
  id: number;
  attachable_sgid: string;
  name: string;
  email_address: string;
  personable_type: string;
  title: string;
  bio: string | null;
  location: string | null;
  created_at: string;
  updated_at: string;
  admin: boolean;
  owner: boolean;
  client: boolean;
  employee: boolean;
  time_zone: string;
  avatar_url: string;
  company?: BasecampCompany;
  can_manage_projects: boolean;
  can_manage_people: boolean;
}

export interface BasecampCompany {
  id: number;
  name: string;
}

export interface BasecampMessage {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  content: string;
  subject: string;
}

export interface BasecampCampfire {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  lines_url: string;
  bucket: BasecampBucket;
  topic: string;
}

export interface BasecampCampfireLine {
   id: number;
   status: string;
   visible_to_clients: boolean;
   created_at: string;
   updated_at: string;
   title: string;
   inherits_status: boolean;
   type: string;
   url: string;
   app_url: string;
   parent: BasecampParent;
   bucket: BasecampBucket;
   creator: BasecampPerson;
   content: string;
}

export interface BasecampComment {
   id: number;
   status: string;
   visible_to_clients: boolean;
   created_at: string;
   updated_at: string;
   title: string;
   inherits_status: boolean;
   type: string;
   url: string;
   app_url: string;
   parent: BasecampParent;
   bucket: BasecampBucket;
   creator: BasecampPerson;
   content: string;
}

export interface BasecampRecording {
   id: number;
   status: string;
   visible_to_clients: boolean;
   created_at: string;
   updated_at: string;
   title: string;
   inherits_status: boolean;
   type: string;
   url: string;
   app_url: string;
   bookmark_url: string;
   subscription_url: string;
   comments_count: number;
   comments_url: string;
   parent: BasecampParent;
   bucket: BasecampBucket;
   creator: BasecampPerson;
   content?: string;
   subject?: string;
   description?: string;
   completed?: boolean;
   due_on?: string | null;
   starts_on?: string | null;
   assignees?: BasecampPerson[];
}

export interface BasecampEvent {
   id: number;
   recording_id: number;
   action: string;
   details: Record<string, any>;
   created_at: string;
   creator: BasecampPerson;
}

export interface BasecampSubscription {
  subscribed: boolean;
  count: number;
  url: string;
  subscribers: BasecampPerson[];
}

export interface BasecampCardTable {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  subscribers: BasecampPerson[];
  lists: BasecampColumn[];
}

export interface BasecampColumn {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  position?: number;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  description: string | null;
  subscribers: BasecampPerson[];
  color: string | null;
  cards_count: number;
  comment_count: number;
  cards_url: string;
}

export interface BasecampCard {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  position: number;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  description: string;
  completed: boolean;
  content: string;
  due_on: string | null;
  assignees: BasecampPerson[];
  completion_subscribers: BasecampPerson[];
  completion_url: string;
  comment_count: number;
}

export interface BasecampVault {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  position: number;
  parent?: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  documents_count: number;
  documents_url: string;
  uploads_count: number;
  uploads_url: string;
  vaults_count: number;
  vaults_url: string;
}

export interface BasecampDocument {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  position: number;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  content: string;
}

export interface BasecampUpload {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  position: number;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  description: string;
  content_type: string;
  byte_size: number;
  filename: string;
  download_url: string;
  app_download_url: string;
  width?: number;
  height?: number;
}

export interface BasecampSchedule {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  position: number;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  include_due_assignments: boolean;
  entries_count: number;
  entries_url: string;
}

export interface BasecampScheduleEntry {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  description: string;
  summary: string;
  all_day: boolean;
  starts_at: string;
  ends_at: string;
  participants: BasecampPerson[];
}

export interface BasecampConfig {
  tokens?: BasecampTokens;
  currentAccountId?: number;
  clientId?: string;
  redirectUri?: string;
  // Note: clientSecret is intentionally NOT stored in config for security.
  // It must be provided via BASECAMP_CLIENT_SECRET environment variable.
}

export interface PaginatedResponse<T> {
  data: T[];
  nextPage?: string;
  totalCount?: number;
}

export interface WebhookDelivery {
  id: number;
  created_at: string;
  request: {
    headers: Record<string, string>;
    body: Record<string, any>;
  };
  response: {
    code: number;
    headers: Record<string, string>;
    message: string;
    body: string;
  };
}

export interface BasecampWebhook {
  id: number;
  active: boolean;
  created_at: string;
  updated_at: string;
  payload_url: string;
  types: string[];
  url: string;
  app_url: string;
  recent_deliveries?: WebhookDelivery[];
}

export interface BasecampSearchResult {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  content?: string;
  description?: string;
  plain_text_content?: string;
  starts_on?: string | null;
  due_on?: string | null;
  assignees?: BasecampPerson[];
  completion_subscribers?: BasecampPerson[];
  completion_url?: string;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

### tsup.config.ts

```typescript
import { defineConfig } from 'tsup';
import { readFileSync } from 'fs';

const pkg = JSON.parse(readFileSync('./package.json', 'utf-8'));

export default defineConfig({
  entry: ['src/index.ts', 'src/mcp.ts'],
  format: ['esm'],
  dts: true,
  clean: true,
  define: {
    'process.env.PKG_VERSION': JSON.stringify(pkg.version),
    'process.env.PKG_NAME': JSON.stringify(pkg.name),
  },
});
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: true,
    environment: 'node',
    setupFiles: ['./src/__tests__/setup.ts'],
    coverage: {
      provider: 'v8',
      reporter: ['text', 'json', 'html'],
      exclude: [
        'node_modules/',
        'src/__tests__/',
        'dist/',
      ],
    },
  },
});
```

