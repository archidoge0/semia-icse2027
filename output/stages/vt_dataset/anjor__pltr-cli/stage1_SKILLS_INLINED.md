---
name: pltr-cli
description: Helps you work with Palantir Foundry using the pltr CLI. Use this when you need to query datasets, manage orchestration builds, work with ontologies, run SQL queries, manage folders/spaces/projects, copy datasets, or perform admin operations in Foundry. Triggers: Foundry, pltr, dataset, SQL query, ontology, build, schedule, RID.
---

# pltr-cli: Palantir Foundry CLI

This skill helps you use the pltr-cli to interact with Palantir Foundry effectively.

## Compatibility

- **Skill version**: 1.1.0
- **pltr-cli version**: 0.12.0+
- **Python**: 3.9, 3.10, 3.11, 3.12
- **Dependencies**: foundry-platform-sdk >= 1.69.0

## Overview

pltr-cli is a comprehensive CLI with 100+ commands for:
- **Dataset operations**: Get info, list files, download files, manage branches and transactions
- **SQL queries**: Execute queries, export results, manage async queries
- **Ontology**: List ontologies, object types, objects, execute actions and queries
- **Orchestration**: Manage builds, jobs, and schedules
- **Filesystem**: Folders, spaces, projects, resources
- **Admin**: User, group, role management
- **Connectivity**: External connections and data imports
- **MediaSets**: Media file management
- **Language Models**: Interact with Anthropic Claude models and OpenAI embeddings
- **Streams**: Create and manage streaming datasets, publish real-time data
- **Functions**: Execute queries and inspect value types
- **AIP Agents**: Manage AI agents, sessions, and versions
- **Models**: ML model registry for model and version management

## Critical Concepts

### RID-Based API
The Foundry API is **RID-based** (Resource Identifier). Most commands require RIDs:
- **Datasets**: `ri.foundry.main.dataset.{uuid}`
- **Folders**: `ri.compass.main.folder.{uuid}` (root: `ri.compass.main.folder.0`)
- **Builds**: `ri.orchestration.main.build.{uuid}`
- **Schedules**: `ri.orchestration.main.schedule.{uuid}`
- **Ontologies**: `ri.ontology.main.ontology.{uuid}`

Users must know RIDs in advance (from Foundry web UI or previous API calls).

### Authentication
Before using any command, ensure authentication is configured:
```bash
# Configure interactively
pltr configure configure

# Or use environment variables
export FOUNDRY_TOKEN="your-token"
export FOUNDRY_HOST="foundry.company.com"

# Verify connection
pltr verify
```

### Output Formats
All commands support multiple output formats:
```bash
pltr <command> --format table    # Default: Rich table
pltr <command> --format json     # JSON output
pltr <command> --format csv      # CSV format
pltr <command> --output file.csv # Save to file
```

### Profile Selection
Use `--profile` to switch between Foundry instances:
```bash
pltr <command> --profile production
pltr <command> --profile development
```

## Reference Files

Load these files based on the user's task:

| Task Type | Reference File |
|-----------|----------------|
| Setup, authentication, getting started | `reference/quick-start.md` |
| Dataset operations (get, files, branches, transactions) | `reference/dataset-commands.md` |
| SQL queries | `reference/sql-commands.md` |
| Builds, jobs, schedules | `reference/orchestration-commands.md` |
| Ontologies, objects, actions | `reference/ontology-commands.md` |
| Users, groups, roles, orgs | `reference/admin-commands.md` |
| Folders, spaces, projects, resources, permissions | `reference/filesystem-commands.md` |
| Connections, imports | `reference/connectivity-commands.md` |
| Media sets, media items | `reference/mediasets-commands.md` |
| Anthropic Claude models, OpenAI embeddings | `reference/language-models-commands.md` |
| Streaming datasets, real-time data publishing | `reference/streams-commands.md` |
| Functions queries, value types | `reference/functions-commands.md` |
| AIP Agents, sessions, versions | `reference/aip-agents-commands.md` |
| ML model registry, model versions | `reference/models-commands.md` |

## Workflow Files

For common multi-step tasks:

| Workflow | File |
|----------|------|
| Data exploration, SQL analysis, ontology queries | `workflows/data-analysis.md` |
| ETL pipelines, scheduled jobs, data quality | `workflows/data-pipeline.md` |
| Setting up permissions, resource roles, access control | `workflows/permission-management.md` |

## Common Commands Quick Reference

```bash
# Verify setup
pltr verify

# Current user info
pltr admin user current

# Execute SQL query
pltr sql execute "SELECT * FROM my_table LIMIT 10"

# Get dataset info
pltr dataset get ri.foundry.main.dataset.abc123

# List files in dataset
pltr dataset files list ri.foundry.main.dataset.abc123

# Download file from dataset
pltr dataset files get ri.foundry.main.dataset.abc123 "/path/file.csv" "./local.csv"

# Copy dataset to another folder
pltr cp ri.foundry.main.dataset.abc123 ri.compass.main.folder.target456

# List folder contents
pltr folder list ri.compass.main.folder.0  # root folder

# Search builds
pltr orchestration builds search

# Interactive shell mode
pltr shell

# Send message to Claude model
pltr language-models anthropic messages ri.language-models.main.model.xxx \
    --message "Explain this concept"

# Generate embeddings
pltr language-models openai embeddings ri.language-models.main.model.xxx \
    --input "Sample text"

# Create streaming dataset
pltr streams dataset create my-stream \
    --folder ri.compass.main.folder.xxx \
    --schema '{"fieldSchemaList": [{"name": "value", "type": "STRING"}]}'

# Publish record to stream
pltr streams stream publish ri.foundry.main.dataset.xxx \
    --branch master \
    --record '{"value": "hello"}'

# Execute a function query
pltr functions query execute myQuery --parameters '{"limit": 10}'

# Get AIP Agent info
pltr aip-agents get ri.foundry.main.agent.abc123

# List agent sessions
pltr aip-agents sessions list ri.foundry.main.agent.abc123

# Get ML model info
pltr models model get ri.foundry.main.model.abc123

# List model versions
pltr models version list ri.foundry.main.model.abc123
```

## Best Practices

1. **Always verify authentication first**: Run `pltr verify` before starting work
2. **Use appropriate output format**: JSON for programmatic use, CSV for spreadsheets, table for readability
3. **Use async for large queries**: `pltr sql submit` + `pltr sql wait` for long-running queries
4. **Export results**: Use `--output` to save results for further analysis
5. **Use shell mode for exploration**: `pltr shell` provides tab completion and history

## Getting Help

```bash
pltr --help                    # All commands
pltr <command> --help          # Command help
pltr <command> <sub> --help    # Subcommand help
```

## [Additional Markdown]

### README.md

# pltr-cli Claude Code Skill

This directory contains a Claude Code skill for working with Palantir Foundry using the pltr-cli.

## Installation

### Use Within This Repository

The skill is automatically available when using Claude Code in this repository.

### Install Globally

```bash
cp -r claude_skill ~/.claude/skills/pltr
```

## Structure

```
claude_skill/
├── SKILL.md                    # Main skill definition
├── reference/                  # Command references (loaded on-demand)
│   ├── quick-start.md         # Setup and authentication
│   ├── dataset-commands.md    # Dataset operations
│   ├── sql-commands.md        # SQL queries
│   ├── orchestration-commands.md  # Builds, jobs, schedules
│   ├── ontology-commands.md   # Ontology operations
│   ├── admin-commands.md      # User/group management
│   ├── filesystem-commands.md # Folders, spaces, projects
│   ├── connectivity-commands.md   # Connections, imports
│   └── mediasets-commands.md  # Media operations
└── workflows/                  # Common patterns
    ├── data-analysis.md       # Analysis workflows
    ├── data-pipeline.md       # ETL and pipelines
    └── permission-management.md   # Access control
```

## Usage

Ask Claude Code questions about Foundry tasks:

- "How do I query a dataset?"
- "Help me set up a daily build schedule"
- "Grant viewer access to john.doe on my dataset"
- "Execute SQL query to count rows"

Claude will automatically use this skill to provide accurate guidance.

## Documentation

See [docs/user-guide/claude-skill.md](../docs/user-guide/claude-skill.md) for full documentation.

### reference/admin-commands.md

# Admin Commands

User, group, role, and organization management. **Requires admin permissions**.

## User Commands

### List Users

```bash
pltr admin user list [--page-size N] [--page-token TEXT] [--format FORMAT]

# Example
pltr admin user list --page-size 50 --format csv --output users.csv
```

### Get User Info

```bash
pltr admin user get USER_ID [--format FORMAT]

# Example
pltr admin user get john.doe@company.com
```

### Current User

```bash
pltr admin user current [--format FORMAT]

# Example
pltr admin user current --format json
```

### Search Users

```bash
pltr admin user search QUERY [--page-size N] [--format FORMAT]

# Example
pltr admin user search "john" --page-size 20
```

### Get User Markings/Permissions

```bash
pltr admin user markings USER_ID [--format FORMAT]

# Example
pltr admin user markings john.doe@company.com
```

### Revoke User Tokens

```bash
pltr admin user revoke-tokens USER_ID [--confirm]

# Example
pltr admin user revoke-tokens john.doe@company.com --confirm
```

### Delete User

```bash
pltr admin user delete USER_ID [--confirm]

# Example
pltr admin user delete john.doe@company.com --confirm
```

### Batch Get Users

```bash
pltr admin user batch-get USER_IDS...

# Max 500 user IDs

# Example
pltr admin user batch-get user1@company.com user2@company.com user3@company.com
```

## Group Commands

### List Groups

```bash
pltr admin group list [--format FORMAT]

# Example
pltr admin group list
```

### Get Group Info

```bash
pltr admin group get GROUP_ID [--format FORMAT]

# Example
pltr admin group get engineering-team
```

### Search Groups

```bash
pltr admin group search QUERY [--format FORMAT]

# Example
pltr admin group search "engineering"
```

### Create Group

```bash
pltr admin group create NAME [--description TEXT] [--org-rid TEXT]

# Example
pltr admin group create "Data Science Team" --description "Team for ML and analytics"
```

### Delete Group

```bash
pltr admin group delete GROUP_ID [--confirm]

# Example
pltr admin group delete old-team --confirm
```

### Batch Get Groups

```bash
pltr admin group batch-get GROUP_IDS...

# Max 500 group IDs

# Example
pltr admin group batch-get engineering-team data-team security-team
```

## Role Commands

### Get Role Info

```bash
pltr admin role get ROLE_ID [--format FORMAT]

# Example
pltr admin role get admin-role
```

### Batch Get Roles

```bash
pltr admin role batch-get ROLE_IDS...

# Max 500 role IDs

# Example
pltr admin role batch-get admin-role editor-role viewer-role
```

## Organization Commands

### Get Organization Info

```bash
pltr admin org get ORGANIZATION_ID [--format FORMAT]

# Example
pltr admin org get my-organization
```

### Create Organization

```bash
pltr admin org create NAME --enrollment-rid ENROLLMENT_RID [OPTIONS]

# Options:
#   --admin-id TEXT    Admin user IDs (can specify multiple)

# Example
pltr admin org create "New Organization" --enrollment-rid ri.enrollment.main.123 \
  --admin-id admin1@company.com --admin-id admin2@company.com
```

### Replace Organization

```bash
pltr admin org replace ORGANIZATION_RID NAME [OPTIONS]

# Options:
#   --description TEXT    New organization description
#   --confirm             Skip confirmation prompt

# Example
pltr admin org replace ri.compass.main.org.123 "Updated Org Name" \
  --description "Updated description" --confirm
```

### List Available Roles for Organization

```bash
pltr admin org available-roles ORGANIZATION_RID [--page-size N] [--page-token TEXT]

# Example
pltr admin org available-roles ri.compass.main.org.123 --page-size 50
```

## Marking Commands

### List Markings

```bash
pltr admin marking list [--page-size N] [--page-token TEXT] [--format FORMAT]

# Example
pltr admin marking list --format json --output markings.json
```

### Get Marking Info

```bash
pltr admin marking get MARKING_ID [--format FORMAT]

# Example
pltr admin marking get marking-confidential
```

### Create Marking

```bash
pltr admin marking create NAME [OPTIONS]

# Options:
#   --description TEXT    Marking description
#   --category-id TEXT    Category ID for the marking

# Example
pltr admin marking create "Confidential" --description "Confidential data marking"
```

### Replace Marking

```bash
pltr admin marking replace MARKING_ID NAME [OPTIONS]

# Options:
#   --description TEXT    New marking description
#   --confirm             Skip confirmation prompt

# Example
pltr admin marking replace marking-123 "Updated Name" --description "New description" --confirm
```

### Batch Get Markings

```bash
pltr admin marking batch-get MARKING_IDS...

# Max 500 marking IDs

# Example
pltr admin marking batch-get marking-1 marking-2 marking-3
```

## Common Patterns

### Audit users
```bash
# Export all users
pltr admin user list --format csv --output all_users.csv

# Search for admin users
pltr admin user search "admin" --format csv --output admins.csv
```

### User management workflow
```bash
# Get current user info
pltr admin user current

# Check user permissions
pltr admin user markings john.doe@company.com

# Search for specific users
pltr admin user search "data scientist"
```

### Group management
```bash
# List all groups
pltr admin group list --format json --output groups.json

# Create new team group
pltr admin group create "Analytics Team" --description "Business analytics team"

# Get group details
pltr admin group get analytics-team
```

### Security audit script
```bash
#!/bin/bash
# Export users and groups for audit
DATE=$(date +%Y%m%d)

pltr admin user list --format json --output "audit_users_${DATE}.json"
pltr admin group list --format json --output "audit_groups_${DATE}.json"
pltr admin user search "admin" --format csv --output "potential_admins_${DATE}.csv"

echo "Audit files generated for $DATE"
```

### reference/aip-agents-commands.md

# AIP Agents Commands

Commands for managing AIP Agents, their conversation sessions, and version history in Foundry.

## RID Formats
- **Agent**: `ri.foundry.main.agent.{uuid}`
- **Session**: `ri.foundry.main.session.{uuid}`

## Agent Commands

### Get Agent

Get detailed information about an AIP Agent.

```bash
pltr aip-agents get AGENT_RID [OPTIONS]

# Options:
#   --version, -v TEXT      Agent version (e.g., '1.0') [default: latest published]
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Get latest published version of agent
pltr aip-agents get ri.foundry.main.agent.abc123

# Get specific version
pltr aip-agents get ri.foundry.main.agent.abc123 --version 1.5

# Output as JSON
pltr aip-agents get ri.foundry.main.agent.abc123 --format json

# Save to file
pltr aip-agents get ri.foundry.main.agent.abc123 \
    --format json \
    --output agent-info.json
```

## Session Commands

### List Sessions

List conversation sessions for an agent.

**Important:** This only lists sessions created via the API. Sessions created in AIP Agent Studio will not appear.

```bash
pltr aip-agents sessions list AGENT_RID [OPTIONS]

# Options:
#   --page-size INTEGER     Number of sessions per page
#   --max-pages INTEGER     Maximum pages to fetch [default: 1]
#   --all                   Fetch all available sessions (overrides --max-pages)
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# List first page of sessions
pltr aip-agents sessions list ri.foundry.main.agent.abc123

# List all sessions
pltr aip-agents sessions list ri.foundry.main.agent.abc123 --all

# List first 3 pages with 50 sessions each
pltr aip-agents sessions list ri.foundry.main.agent.abc123 \
    --page-size 50 --max-pages 3

# Export to CSV
pltr aip-agents sessions list ri.foundry.main.agent.abc123 \
    --all --format csv --output sessions.csv
```

### Get Session

Get detailed information about a specific conversation session.

```bash
pltr aip-agents sessions get AGENT_RID SESSION_RID [OPTIONS]

# Options:
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Get session details
pltr aip-agents sessions get \
    ri.foundry.main.agent.abc123 \
    ri.foundry.main.session.xyz789

# Export session details to JSON
pltr aip-agents sessions get \
    ri.foundry.main.agent.abc123 \
    ri.foundry.main.session.xyz789 \
    --format json --output session.json
```

## Version Commands

### List Versions

List all versions for an AIP Agent. Versions are returned in descending order (most recent first).

```bash
pltr aip-agents versions list AGENT_RID [OPTIONS]

# Options:
#   --page-size INTEGER     Number of versions per page
#   --max-pages INTEGER     Maximum pages to fetch [default: 1]
#   --all                   Fetch all available versions (overrides --max-pages)
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# List first page of versions
pltr aip-agents versions list ri.foundry.main.agent.abc123

# List all versions
pltr aip-agents versions list ri.foundry.main.agent.abc123 --all

# Export all versions to CSV
pltr aip-agents versions list ri.foundry.main.agent.abc123 \
    --all --format csv --output versions.csv
```

## Session Visibility Note

**API Sessions Only:** The `sessions list` command only shows sessions created through the API. Sessions created interactively in AIP Agent Studio are not visible through this endpoint.

To work with all sessions including those from AIP Agent Studio, use the Foundry web interface.

## Pagination

Both `sessions list` and `versions list` support pagination:

| Option | Description |
|--------|-------------|
| `--page-size N` | Number of items per page |
| `--max-pages N` | Maximum pages to fetch (default: 1) |
| `--all` | Fetch all available items |

```bash
# Fetch first 100 sessions across 2 pages of 50 each
pltr aip-agents sessions list ri.foundry.main.agent.abc123 \
    --page-size 50 --max-pages 2

# Fetch everything
pltr aip-agents sessions list ri.foundry.main.agent.abc123 --all
```

## Common Patterns

### Inspect Agent Before Using

```bash
# Get agent details to understand its capabilities
pltr aip-agents get ri.foundry.main.agent.abc123 --format json

# Check available versions
pltr aip-agents versions list ri.foundry.main.agent.abc123
```

### Export Session History

```bash
# List all sessions and export
pltr aip-agents sessions list ri.foundry.main.agent.abc123 \
    --all \
    --format json \
    --output all-sessions.json

# Get details for specific session
pltr aip-agents sessions get \
    ri.foundry.main.agent.abc123 \
    ri.foundry.main.session.xyz789 \
    --format json \
    --output session-details.json
```

### Track Agent Version History

```bash
# Export complete version history
pltr aip-agents versions list ri.foundry.main.agent.abc123 \
    --all \
    --format csv \
    --output agent-versions.csv
```

### Compare Agent Versions

```bash
# Get specific version details
pltr aip-agents get ri.foundry.main.agent.abc123 --version 1.0 \
    --format json --output v1.json

pltr aip-agents get ri.foundry.main.agent.abc123 --version 2.0 \
    --format json --output v2.json

# Compare with diff
diff v1.json v2.json
```

### reference/connectivity-commands.md

# Connectivity Commands

Manage connections and data imports from external systems.

## Connection Commands

### List Connections

```bash
pltr connectivity connection list [--format FORMAT] [--output FILE]

# Example
pltr connectivity connection list --format json --output connections.json
```

### Get Connection Details

```bash
pltr connectivity connection get CONNECTION_RID [--format FORMAT]

# Example
pltr connectivity connection get ri.conn.main.connection.12345
```

### Create Connection

```bash
pltr connectivity connection create DISPLAY_NAME PARENT_FOLDER_RID [CONFIGURATION] [WORKER] [OPTIONS]

# Options:
#   --config-file TEXT    Path to JSON file with connection configuration
#   --worker-file TEXT    Path to JSON file with worker configuration

# Examples
pltr connectivity connection create "My Database" ri.compass.main.folder.xyz123 \
  '{"type": "jdbc"}' '{"workerType": "default"}'

# Using config files
pltr connectivity connection create "My Database" ri.compass.main.folder.xyz123 \
  --config-file connection-config.json --worker-file worker-config.json
```

### Get Connection Configuration

```bash
pltr connectivity connection get-config CONNECTION_RID [--format FORMAT]

# Example
pltr connectivity connection get-config ri.conn.main.connection.12345 --format json
```

### Update Connection Secrets

```bash
pltr connectivity connection update-secrets CONNECTION_RID --secrets-file FILE

# Secrets must be provided via file for security (avoids shell history exposure)

# Example (secrets.json: {"password": "secret123", "api_key": "abc..."})
pltr connectivity connection update-secrets ri.conn.main.connection.12345 \
  --secrets-file secrets.json
```

### Update Export Settings

```bash
pltr connectivity connection update-export-settings CONNECTION_RID [SETTINGS] [OPTIONS]

# Options:
#   --settings-file TEXT    Path to JSON file with export settings

# Examples
pltr connectivity connection update-export-settings ri.conn.main.connection.12345 \
  '{"enabled": true, "format": "parquet"}'

# Using settings file
pltr connectivity connection update-export-settings ri.conn.main.connection.12345 \
  --settings-file export-settings.json
```

### Upload JDBC Drivers

```bash
pltr connectivity connection upload-jdbc-drivers CONNECTION_RID DRIVER_FILES...

# Upload custom JAR files for JDBC connections

# Example
pltr connectivity connection upload-jdbc-drivers ri.conn.main.connection.12345 \
  driver.jar custom-driver-v2.jar
```

## File Import Commands

### Create File Import

```bash
pltr connectivity import file CONNECTION_RID SOURCE_PATH TARGET_DATASET_RID [OPTIONS]

# Options:
#   --config, -c TEXT    Import config (JSON)
#   --execute            Execute immediately after creation

# Examples
pltr connectivity import file ri.conn.main.connection.123 "/data/sales.csv" ri.foundry.main.dataset.456

pltr connectivity import file ri.conn.main.connection.123 "/data/sales.csv" ri.foundry.main.dataset.456 \
  --config '{"format": "CSV", "delimiter": ",", "header": true}' \
  --execute
```

### List File Imports

```bash
pltr connectivity import list-file [--connection CONNECTION_RID] [--format FORMAT]

# Example
pltr connectivity import list-file --connection ri.conn.main.connection.123
```

### Get File Import Details

```bash
pltr connectivity import get-file IMPORT_RID [--format FORMAT]

# Example
pltr connectivity import get-file ri.import.main.file.12345
```

## Table Import Commands

### Create Table Import

```bash
pltr connectivity import table CONNECTION_RID SOURCE_TABLE TARGET_DATASET_RID [OPTIONS]

# Options:
#   --config, -c TEXT    Import config (JSON)
#   --execute            Execute immediately

# Examples
pltr connectivity import table ri.conn.main.connection.123 "sales_data" ri.foundry.main.dataset.456

pltr connectivity import table ri.conn.main.connection.123 "sales_data" ri.foundry.main.dataset.456 \
  --config '{"sync_mode": "incremental", "primary_key": "id"}' \
  --execute
```

### List Table Imports

```bash
pltr connectivity import list-table [--connection CONNECTION_RID] [--format FORMAT]

# Example
pltr connectivity import list-table --connection ri.conn.main.connection.123
```

### Get Table Import Details

```bash
pltr connectivity import get-table IMPORT_RID [--format FORMAT]

# Example
pltr connectivity import get-table ri.import.main.table.12345
```

## Common Patterns

### Set up daily data import

```bash
# 1. List available connections
pltr connectivity connection list

# 2. Create table import with incremental sync
pltr connectivity import table ri.conn.main.connection.123 "daily_sales" ri.foundry.main.dataset.456 \
  --config '{
    "sync_mode": "incremental",
    "primary_key": "transaction_id",
    "updated_at_column": "last_modified"
  }'

# 3. Execute the import
pltr connectivity import table ri.conn.main.connection.123 "daily_sales" ri.foundry.main.dataset.456 --execute
```

### Bulk file import from S3

```bash
pltr connectivity import file ri.conn.main.s3.123 "/data/2024/sales/*.csv" ri.foundry.main.dataset.456 \
  --config '{
    "format": "CSV",
    "delimiter": ",",
    "compression": "gzip",
    "multiline": true
  }' \
  --execute --format json --output import_results.json
```

### List all imports for a connection

```bash
CONNECTION="ri.conn.main.connection.123"

echo "File imports:"
pltr connectivity import list-file --connection $CONNECTION

echo "Table imports:"
pltr connectivity import list-table --connection $CONNECTION
```

## Import Configuration Options

Common config fields:

```json
{
  "format": "CSV",
  "delimiter": ",",
  "header": true,
  "compression": "gzip",
  "multiline": true,
  "sync_mode": "incremental",
  "primary_key": "id",
  "updated_at_column": "last_modified"
}
```

### reference/dataset-commands.md

# Dataset Commands

## Dataset RID Format
`ri.foundry.main.dataset.{uuid}`

## Get Dataset Info

```bash
pltr dataset get DATASET_RID [--profile PROFILE] [--format FORMAT] [--output FILE]

# Example
pltr dataset get ri.foundry.main.dataset.abc123
pltr dataset get ri.foundry.main.dataset.abc123 --format json --output info.json
```

## Create Dataset

```bash
pltr dataset create NAME [--parent-folder FOLDER_RID] [--profile PROFILE]

# Example
pltr dataset create "My New Dataset"
pltr dataset create "Analysis Results" --parent-folder ri.compass.main.folder.xyz789
```

## Branch Operations

```bash
# List branches
pltr dataset branches list DATASET_RID

# Create branch
pltr dataset branches create DATASET_RID BRANCH_NAME [--parent PARENT_BRANCH]

# Examples
pltr dataset branches list ri.foundry.main.dataset.abc123
pltr dataset branches create ri.foundry.main.dataset.abc123 "feature-branch"
pltr dataset branches create ri.foundry.main.dataset.abc123 "hotfix" --parent development
```

## File Operations

```bash
# List files in dataset
pltr dataset files list DATASET_RID [--branch BRANCH]

# Download file from dataset
pltr dataset files get DATASET_RID FILE_PATH OUTPUT_PATH [--branch BRANCH]

# Examples
pltr dataset files list ri.foundry.main.dataset.abc123
pltr dataset files list ri.foundry.main.dataset.abc123 --branch development

pltr dataset files get ri.foundry.main.dataset.abc123 "/data/results.csv" "./results.csv"
pltr dataset files get ri.foundry.main.dataset.abc123 "/report.pdf" "./report.pdf" --branch feature
```

## Schema Operations

**Note:** `schema get` requires API preview access. If you encounter `ApiFeaturePreviewUsageOnly` errors, use `schema apply` instead.

```bash
# Get dataset schema (requires preview access)
pltr dataset schema get DATASET_RID [--branch BRANCH]

# Apply/infer schema (works for all users)
pltr dataset schema apply DATASET_RID

# Example
pltr dataset schema get ri.foundry.main.dataset.abc123
pltr dataset schema apply ri.foundry.main.dataset.abc123
```

## Preview Data

```bash
# Preview dataset contents
pltr dataset preview DATASET_RID [--limit N]

# Examples
pltr dataset preview ri.foundry.main.dataset.abc123
pltr dataset preview ri.foundry.main.dataset.abc123 --limit 50
pltr dataset preview ri.foundry.main.dataset.abc123 --format csv --output preview.csv
```

## Transaction Operations

Transactions provide atomic operations with rollback capability.

```bash
# List transactions
pltr dataset transactions list DATASET_RID [--branch BRANCH]

# Start transaction
pltr dataset transactions start DATASET_RID [--branch BRANCH]

# Check transaction status
pltr dataset transactions status DATASET_RID TRANSACTION_RID

# Commit transaction
pltr dataset transactions commit DATASET_RID TRANSACTION_RID

# Abort transaction
pltr dataset transactions abort DATASET_RID TRANSACTION_RID
```

## View Operations

```bash
# List views
pltr dataset views list DATASET_RID

# Create view
pltr dataset views create DATASET_RID VIEW_NAME [--description TEXT]

# Examples
pltr dataset views list ri.foundry.main.dataset.abc123
pltr dataset views create ri.foundry.main.dataset.abc123 "analysis-view" --description "Monthly analysis"
```

## Copy Datasets

```bash
# Copy dataset to another folder
pltr cp SOURCE_RID TARGET_FOLDER_RID [OPTIONS]

# Options:
#   --branch, -b TEXT     Dataset branch [default: master]
#   --recursive, -r       Required for folders
#   --name-suffix TEXT    Suffix for cloned names [default: -copy]
#   --schema/--no-schema  Copy schemas [default: true]
#   --dry-run             Preview without writing
#   --fail-fast           Stop on first error

# Examples
pltr cp ri.foundry.main.dataset.abc123 ri.compass.main.folder.dest456
pltr cp ri.compass.main.folder.source789 ri.compass.main.folder.dest456 --recursive
pltr cp ri.foundry.main.dataset.abc123 ri.compass.main.folder.dest456 --dry-run
```

## Common Patterns

### Download all files from a dataset
```bash
# List files, then download each
for file in $(pltr dataset files list ri.foundry.main.dataset.abc123 --format json | jq -r '.[].path'); do
  pltr dataset files get ri.foundry.main.dataset.abc123 "$file" "./${file##*/}"
done
```

### Export dataset info to JSON
```bash
pltr dataset get ri.foundry.main.dataset.abc123 --format json --output dataset-info.json
```

### reference/filesystem-commands.md

# Filesystem Commands

Manage folders, spaces, projects, resources, and permissions.

## RID Formats
- Folders: `ri.compass.main.folder.{uuid}` (root: `ri.compass.main.folder.0`)
- Spaces: `ri.compass.main.space.{uuid}`
- Projects: `ri.compass.main.project.{uuid}`
- Resources: Various patterns depending on type

## Folder Commands

### Create Folder

```bash
pltr folder create NAME [--parent-folder FOLDER_RID] [--format FORMAT]

# Default parent is root: ri.compass.main.folder.0

# Example
pltr folder create "My Project"
pltr folder create "Sub Folder" --parent-folder ri.compass.main.folder.xyz123
```

### Get Folder Info

```bash
pltr folder get FOLDER_RID [--format FORMAT] [--output FILE]

# Example
pltr folder get ri.compass.main.folder.abc123
```

### List Folder Contents

```bash
pltr folder list FOLDER_RID [--page-size N] [--format FORMAT]

# Example - List root folder
pltr folder list ri.compass.main.folder.0

# List with pagination
pltr folder list ri.compass.main.folder.abc123 --page-size 50
```

### Batch Get Folders

```bash
pltr folder batch-get FOLDER_RIDS...

# Max 1000 RIDs

# Example
pltr folder batch-get ri.compass.main.folder.abc123 ri.compass.main.folder.def456
```

## Space Commands

### Create Space

```bash
pltr space create DISPLAY_NAME [OPTIONS]

# Required Options:
#   --enrollment-rid, -e     Enrollment Resource Identifier
#   --organization, -org     Organization RID(s) (can specify multiple)
#   --deletion-policy-org    Organization RID(s) for deletion policy (can specify multiple)

# Optional:
#   --description TEXT       Space description

# Example
pltr space create "Data Science Team" \
  --enrollment-rid ri.enrollment.main.enrollment.abc123 \
  --organization ri.compass.main.organization.xyz456 \
  --deletion-policy-org ri.compass.main.organization.xyz456 \
  --description "Space for analytics work"
```

### Get Space

```bash
pltr space get SPACE_RID [--format FORMAT]
```

### List Spaces

```bash
pltr space list [--organization-rid RID] [--page-size N] [--format FORMAT]
```

### Update Space

```bash
pltr space update SPACE_RID [--display-name TEXT] [--description TEXT]
```

### Delete Space

```bash
pltr space delete SPACE_RID [--yes]
```

## Project Commands

### Create Project

```bash
pltr project create DISPLAY_NAME SPACE_RID [OPTIONS]

# Options:
#   --description TEXT         Project description
#   --organization-rids TEXT   Comma-separated org RIDs
#   --default-roles TEXT       Comma-separated default roles

# Example
pltr project create "ML Pipeline" ri.compass.main.space.abc123 \
  --description "Machine learning pipeline project"
```

### Other Project Commands

```bash
pltr project get PROJECT_RID
pltr project list [--space-rid RID]
pltr project update PROJECT_RID [--display-name TEXT] [--description TEXT]
pltr project delete PROJECT_RID [--confirm]
```

### Add Organizations to Project

```bash
pltr project add-orgs PROJECT_RID --org ORG_RID [--org ORG_RID...]

# Example
pltr project add-orgs ri.compass.main.project.abc123 -o ri.compass.main.org.123 -o ri.compass.main.org.456
```

### Remove Organizations from Project

```bash
pltr project remove-orgs PROJECT_RID --org ORG_RID [--org ORG_RID...]

# Example
pltr project remove-orgs ri.compass.main.project.abc123 -o ri.compass.main.org.123
```

### List Project Organizations

```bash
pltr project list-orgs PROJECT_RID [--page-size N] [--format FORMAT]

# Example
pltr project list-orgs ri.compass.main.project.abc123 --format json
```

### Create Project from Template

```bash
pltr project create-from-template --template-rid TEMPLATE_RID --var "name=value" [OPTIONS]

# Options:
#   --template-rid, -t    Template RID (required)
#   --var, -v             Variable values in format 'name=value' (can specify multiple)
#   --description, -d     Project description
#   --org, -o             Organization RIDs (can specify multiple)

# Example
pltr project create-from-template -t ri.template.main.123 \
  -v "project_name=MyProject" \
  -v "environment=production" \
  -d "Project from template"
```

## Resource Commands

### Get Resource

```bash
pltr resource get RESOURCE_RID [--format FORMAT]
```

### List Resources

```bash
pltr resource list [--folder-rid RID] [--resource-type TYPE] [--page-size N]

# Example
pltr resource list --folder-rid ri.compass.main.folder.abc123 --resource-type dataset
```

### Search Resources

```bash
pltr resource search QUERY [--resource-type TYPE] [--folder-rid RID]

# Example
pltr resource search "sales data" --resource-type dataset
```

### Batch Get Resources

```bash
pltr resource batch-get RESOURCE_RIDS...
```

### Resource Metadata

```bash
# Get metadata
pltr resource get-metadata RESOURCE_RID [--format FORMAT]

# Example
pltr resource get-metadata ri.foundry.main.dataset.abc123 --format json
```

## Resource Lifecycle Commands

### Delete Resource (Move to Trash)

```bash
pltr resource delete RESOURCE_RID [--force]

# Example
pltr resource delete ri.foundry.main.dataset.abc123

# Skip confirmation prompt
pltr resource delete ri.foundry.main.dataset.abc123 --force
```

### Restore Resource from Trash

```bash
pltr resource restore RESOURCE_RID

# Example
pltr resource restore ri.foundry.main.dataset.abc123
```

### Permanently Delete Resource

```bash
pltr resource permanently-delete RESOURCE_RID [--force]

# WARNING: This action is irreversible!

# Example
pltr resource permanently-delete ri.foundry.main.dataset.abc123 --force
```

## Resource Markings Commands

### Add Markings to Resource

```bash
pltr resource add-markings RESOURCE_RID --marking MARKING_ID [--marking MARKING_ID...]

# Example - add single marking
pltr resource add-markings ri.foundry.main.dataset.abc123 -m marking-id-1

# Add multiple markings
pltr resource add-markings ri.foundry.main.dataset.abc123 -m marking-id-1 -m marking-id-2
```

### Remove Markings from Resource

```bash
pltr resource remove-markings RESOURCE_RID --marking MARKING_ID [--marking MARKING_ID...]

# Example
pltr resource remove-markings ri.foundry.main.dataset.abc123 -m marking-id-1 -m marking-id-2
```

### List Resource Markings

```bash
pltr resource list-markings RESOURCE_RID [--page-size N] [--format FORMAT]

# Example
pltr resource list-markings ri.foundry.main.dataset.abc123 --format json
```

### Get Access Requirements

```bash
pltr resource access-requirements RESOURCE_RID [--format FORMAT]

# Returns required organizations and markings for accessing a resource

# Example
pltr resource access-requirements ri.foundry.main.dataset.abc123 --format json
```

## Resource Path Operations

### Batch Get Resources by Path

```bash
pltr resource batch-get-by-path PATHS... [--format FORMAT]

# Get multiple resources by their absolute paths (max 1000)

# Example
pltr resource batch-get-by-path "/Org/Project/Dataset1" "/Org/Project/Dataset2"
```

## Resource Role Commands

### Grant Role

```bash
pltr resource-role grant RESOURCE_RID PRINCIPAL_ID PRINCIPAL_TYPE ROLE_NAME

# PRINCIPAL_TYPE: "User" or "Group"

# Examples
pltr resource-role grant ri.foundry.main.dataset.abc123 john.doe User viewer
pltr resource-role grant ri.foundry.main.dataset.abc123 data-team Group editor
```

### Revoke Role

```bash
pltr resource-role revoke RESOURCE_RID PRINCIPAL_ID PRINCIPAL_TYPE ROLE_NAME
```

### List Roles

```bash
pltr resource-role list RESOURCE_RID [--principal-type TYPE]

# Example
pltr resource-role list ri.foundry.main.dataset.abc123 --principal-type User
```

### Get Principal Roles

```bash
pltr resource-role get-principal-roles PRINCIPAL_ID PRINCIPAL_TYPE [--resource-rid RID]

# Example
pltr resource-role get-principal-roles john.doe User
```

### Bulk Grant/Revoke

```bash
# Bulk grant
pltr resource-role bulk-grant RESOURCE_RID '[
  {"principal_id": "john.doe", "principal_type": "User", "role_name": "viewer"},
  {"principal_id": "data-team", "principal_type": "Group", "role_name": "editor"}
]'

# Bulk revoke
pltr resource-role bulk-revoke RESOURCE_RID '[
  {"principal_id": "john.doe", "principal_type": "User", "role_name": "viewer"}
]'
```

### Available Roles

```bash
pltr resource-role available-roles RESOURCE_RID
```

## Common Patterns

### Create workspace structure
```bash
# Create folders
ROOT=$(pltr folder create "Analytics Work" --format json | jq -r '.rid')
pltr folder create "Raw Data" --parent-folder $ROOT
pltr folder create "Processed" --parent-folder $ROOT
pltr folder create "Reports" --parent-folder $ROOT
```

### Set up team permissions
```bash
DATASET="ri.foundry.main.dataset.customer-data"

# Grant team access
pltr resource-role grant $DATASET data-team Group owner
pltr resource-role grant $DATASET analytics-team Group editor

# Grant individual access
pltr resource-role grant $DATASET john.analyst User viewer
```

### Find resources
```bash
# Search for datasets
pltr resource search "sales" --resource-type dataset --format json --output sales.json

# Get resource details
for rid in $(cat sales.json | jq -r '.[].rid'); do
  pltr resource get "$rid" --format json
done
```

### reference/functions-commands.md

# Functions Commands

Commands for executing Functions queries and inspecting value types in Foundry.

## RID Formats
- **Query**: `ri.functions.main.query.{uuid}`
- **Value Type**: `ri.functions.main.value-type.{uuid}`

## Query Commands

### Get Query by API Name

Retrieve query metadata by its API name.

```bash
pltr functions query get QUERY_API_NAME [OPTIONS]

# Options:
#   --version, -v TEXT      Query version (e.g., '1.0.0') [default: latest]
#   --preview               Enable preview mode
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Get latest version of query
pltr functions query get myQuery

# Get specific version
pltr functions query get myQuery --version 1.0.0

# Output as JSON
pltr functions query get myQuery --format json

# Save to file
pltr functions query get myQuery --format json --output query-info.json
```

### Get Query by RID

Retrieve query metadata by its Resource Identifier.

```bash
pltr functions query get-by-rid QUERY_RID [OPTIONS]

# Options:
#   --version, -v TEXT      Query version (e.g., '1.0.0') [default: latest]
#   --preview               Enable preview mode
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Get query by RID
pltr functions query get-by-rid ri.functions.main.query.abc123

# Get specific version
pltr functions query get-by-rid ri.functions.main.query.abc123 --version 1.0.0

# Output as JSON
pltr functions query get-by-rid ri.functions.main.query.abc123 --format json
```

### Execute Query by API Name

Execute a query by its API name with parameters.

```bash
pltr functions query execute QUERY_API_NAME [OPTIONS]

# Options:
#   --parameters, -params TEXT  Query parameters as JSON or @file.json
#   --version, -v TEXT          Query version (e.g., '1.0.0') [default: latest]
#   --preview                   Enable preview mode
#   --format, -f TEXT           Output format (table, json, csv)
#   --output, -o TEXT           Output file path
#   --profile, -p TEXT          Profile name

# Examples

# Execute with inline parameters
pltr functions query execute myQuery --parameters '{"limit": 10}'

# Execute with parameters from file
pltr functions query execute myQuery --parameters @params.json

# Execute with complex parameters
pltr functions query execute myQuery --parameters '{
    "limit": 100,
    "filter": "active",
    "config": {"enabled": true}
}'

# Execute specific version
pltr functions query execute myQuery --version 1.0.0 --parameters '{}'

# Save results to file
pltr functions query execute myQuery \
    --parameters '{"limit": 50}' \
    --output results.json
```

### Execute Query by RID

Execute a query by its Resource Identifier with parameters.

```bash
pltr functions query execute-by-rid QUERY_RID [OPTIONS]

# Options:
#   --parameters, -params TEXT  Query parameters as JSON or @file.json
#   --version, -v TEXT          Query version (e.g., '1.0.0') [default: latest]
#   --preview                   Enable preview mode
#   --format, -f TEXT           Output format (table, json, csv)
#   --output, -o TEXT           Output file path
#   --profile, -p TEXT          Profile name

# Examples

# Execute with inline parameters
pltr functions query execute-by-rid ri.functions.main.query.abc123 \
    --parameters '{"limit": 10}'

# Execute with parameters from file
pltr functions query execute-by-rid ri.functions.main.query.abc123 \
    --parameters @params.json

# Execute specific version
pltr functions query execute-by-rid ri.functions.main.query.abc123 \
    --version 1.0.0 \
    --parameters '{}'
```

## Value Type Commands

### Get Value Type

Retrieve value type definition and structure information.

```bash
pltr functions value-type get VALUE_TYPE_RID [OPTIONS]

# Options:
#   --preview               Enable preview mode
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Get value type details
pltr functions value-type get ri.functions.main.value-type.xyz

# Output as JSON
pltr functions value-type get ri.functions.main.value-type.xyz --format json

# Save to file
pltr functions value-type get ri.functions.main.value-type.xyz \
    --format json \
    --output value-type-info.json
```

## Parameter Types

Functions support various parameter types:

### Primitive Types
```json
{
  "stringParam": "hello",
  "intParam": 42,
  "floatParam": 3.14,
  "boolParam": true
}
```

### Array Types
```json
{
  "items": ["a", "b", "c"],
  "numbers": [1, 2, 3]
}
```

### Struct Types
```json
{
  "config": {
    "enabled": true,
    "maxRetries": 3,
    "options": ["fast", "reliable"]
  }
}
```

### Date and Timestamp Types
```json
{
  "startDate": "2024-01-15",
  "timestamp": 1705363200000
}
```

## JSON Input Methods

Parameters can be provided inline or from a file:

```bash
# Inline JSON
--parameters '{"key": "value"}'

# File reference (prefix with @)
--parameters @params.json
```

## API Name vs RID

Functions can be accessed by either:

| Method | Command | When to Use |
|--------|---------|-------------|
| API Name | `execute` / `get` | When you know the query's API name |
| RID | `execute-by-rid` / `get-by-rid` | When you have the Resource Identifier |

API names are human-readable identifiers assigned to queries, while RIDs are unique system identifiers.

## Versioning

Queries can have multiple versions:

```bash
# Execute latest version (default)
pltr functions query execute myQuery --parameters '{}'

# Execute specific version
pltr functions query execute myQuery --version 1.0.0 --parameters '{}'
pltr functions query execute myQuery --version 2.1.0 --parameters '{}'
```

## Common Patterns

### Explore Query Structure Before Execution

```bash
# First, get query metadata to understand parameters
pltr functions query get myQuery --format json

# Then execute with appropriate parameters
pltr functions query execute myQuery --parameters '{"limit": 10}'
```

### Execute and Process Results

```bash
# Execute query and save results
pltr functions query execute myQuery \
    --parameters '{"filter": "active"}' \
    --format json \
    --output results.json

# Process with jq or other tools
cat results.json | jq '.data | length'
```

### Parameterized Query with File Input

```bash
# Create params.json:
# {
#   "startDate": "2024-01-01",
#   "endDate": "2024-01-31",
#   "status": "completed",
#   "limit": 1000
# }

pltr functions query execute monthlyReport --parameters @params.json
```

### reference/language-models-commands.md

# Language Models Commands

Commands for interacting with language models (LLMs) in Foundry, including Anthropic Claude models and OpenAI embeddings.

## Model RID Format
`ri.language-models.main.model.{uuid}`

## Anthropic Claude Commands

### Simple Message (Single-Turn)

Send a single message to an Anthropic Claude model for simple Q&A.

```bash
pltr language-models anthropic messages MODEL_RID --message "MESSAGE" [OPTIONS]

# Options:
#   --message, -m TEXT      User message text (required)
#   --max-tokens INTEGER    Maximum tokens to generate [default: 1024]
#   --system, -s TEXT       System prompt to guide model behavior
#   --temperature, -t FLOAT Sampling temperature (0.0-1.0)
#   --stop TEXT             Stop sequences (can be specified multiple times)
#   --top-k INTEGER         Sample from top K tokens
#   --top-p FLOAT           Nucleus sampling threshold (0.0-1.0)
#   --preview               Enable preview mode
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples
pltr language-models anthropic messages ri.language-models.main.model.abc123 \
    --message "Explain quantum computing"

pltr language-models anthropic messages ri.language-models.main.model.abc123 \
    --message "Write a haiku" \
    --system "You are a poetic assistant" \
    --temperature 0.8 \
    --max-tokens 100

pltr language-models anthropic messages ri.language-models.main.model.abc123 \
    --message "List three items" \
    --stop "." --stop "\n\n"

pltr language-models anthropic messages ri.language-models.main.model.abc123 \
    --message "Summarize AI trends" \
    --output response.json
```

### Advanced Messages (Multi-Turn)

Send complex requests with multi-turn conversations, tool calling, or extended thinking.

```bash
pltr language-models anthropic messages-advanced MODEL_RID --request REQUEST_JSON [OPTIONS]

# Options:
#   --request, -r TEXT      Request JSON (inline or @file.json) - required
#   --preview               Enable preview mode
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Request JSON structure:
# {
#   "messages": [...],      # Required: List of message objects
#   "maxTokens": 1024,      # Required: Maximum tokens to generate
#   "system": [...],        # Optional: System prompt blocks
#   "temperature": 0.7,     # Optional: Sampling temperature
#   "thinking": {...},      # Optional: Extended thinking config
#   "tools": [...],         # Optional: Tool definitions
#   "toolChoice": {...},    # Optional: Tool selection strategy
#   "stopSequences": [...], # Optional: Stop sequences
#   "topK": 40,             # Optional: Top K sampling
#   "topP": 0.95            # Optional: Nucleus sampling
# }
```

#### Multi-Turn Conversation Example

```bash
# Create conversation.json:
# {
#   "messages": [
#     {"role": "user", "content": [{"type": "text", "text": "Hi, I need help with Python"}]},
#     {"role": "assistant", "content": [{"type": "text", "text": "I'd be happy to help! What do you need?"}]},
#     {"role": "user", "content": [{"type": "text", "text": "How do I read a CSV file?"}]}
#   ],
#   "maxTokens": 500
# }

pltr language-models anthropic messages-advanced ri.language-models.main.model.abc123 \
    --request @conversation.json
```

#### Extended Thinking Example

```bash
pltr language-models anthropic messages-advanced ri.language-models.main.model.abc123 \
    --request '{"messages": [{"role": "user", "content": [{"type": "text", "text": "Solve this complex problem"}]}], "maxTokens": 2000, "thinking": {"type": "enabled", "budget": 10000}}'
```

#### Inline with System Prompt

```bash
pltr language-models anthropic messages-advanced ri.language-models.main.model.abc123 \
    --request '{"messages": [{"role": "user", "content": [{"type": "text", "text": "Hi"}]}], "maxTokens": 100, "system": [{"type": "text", "text": "Be concise"}]}'
```

## OpenAI Commands

### Generate Embeddings

Generate embedding vectors for text using OpenAI models.

```bash
pltr language-models openai embeddings MODEL_RID --input INPUT [OPTIONS]

# Options:
#   --input, -i TEXT        Input text(s) - single string, JSON array, or @file.json (required)
#   --dimensions, -d INT    Custom embedding dimensions (not all models support this)
#   --encoding, -e TEXT     Output encoding format: 'float' or 'base64'
#   --preview               Enable preview mode
#   --format, -f TEXT       Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Single text
pltr language-models openai embeddings ri.language-models.main.model.xyz789 \
    --input "Machine learning is fascinating"

# Multiple texts (inline JSON array)
pltr language-models openai embeddings ri.language-models.main.model.xyz789 \
    --input '["Document 1", "Document 2", "Document 3"]'

# Multiple texts from file (texts.json: ["Text 1", "Text 2", "Text 3"])
pltr language-models openai embeddings ri.language-models.main.model.xyz789 \
    --input @texts.json

# Custom dimensions and encoding
pltr language-models openai embeddings ri.language-models.main.model.xyz789 \
    --input "Sample text" \
    --dimensions 1024 \
    --encoding base64

# Save embeddings to file
pltr language-models openai embeddings ri.language-models.main.model.xyz789 \
    --input '["Text 1", "Text 2"]' \
    --output embeddings.json
```

## Response Format

### Anthropic Response

Responses include token usage information:

```json
{
  "content": [
    {"type": "text", "text": "The response text..."}
  ],
  "usage": {
    "inputTokens": 25,
    "outputTokens": 150,
    "totalTokens": 175
  },
  "stopReason": "end_turn",
  "model": "claude-3-sonnet"
}
```

Token usage is displayed prominently:
```
Token usage - Input: 25, Output: 150, Total: 175
```

### OpenAI Embeddings Response

```json
{
  "data": [
    {
      "embedding": [0.0123, -0.0456, ...],
      "index": 0
    }
  ],
  "usage": {
    "promptTokens": 8,
    "totalTokens": 8
  },
  "model": "text-embedding-3-small"
}
```

## JSON Input Methods

Both inline JSON and file references are supported:

```bash
# Inline JSON
--request '{"messages": [...], "maxTokens": 100}'

# File reference (prefix with @)
--request @request.json
--input @texts.json
```

## Common Patterns

### Interactive Chat Session

```bash
# Save each response and build conversation history
pltr language-models anthropic messages ri.language-models.main.model.abc123 \
    --message "Hello!" \
    --output turn1.json

# Then use messages-advanced for follow-up with full history
```

### Batch Embeddings for Semantic Search

```bash
# Generate embeddings for document corpus
pltr language-models openai embeddings ri.language-models.main.model.xyz789 \
    --input @documents.json \
    --output corpus-embeddings.json

# Later: generate embedding for query and compare
pltr language-models openai embeddings ri.language-models.main.model.xyz789 \
    --input "search query" \
    --output query-embedding.json
```

### reference/mediasets-commands.md

# MediaSets Commands

Manage media sets and media content with transaction-based operations.

## RID Formats
- Media Sets: `ri.mediasets.main.media-set.{uuid}`
- Media Items: `ri.mediasets.main.media-item.{uuid}`

## Get Media Item Info

```bash
pltr media-sets get MEDIA_SET_RID MEDIA_ITEM_RID [--preview] [--format FORMAT]

# Example
pltr media-sets get ri.mediasets.main.media-set.abc123 ri.mediasets.main.media-item.def456
```

## Get Media Item by Path

```bash
pltr media-sets get-by-path MEDIA_SET_RID MEDIA_ITEM_PATH [--branch BRANCH] [--preview]

# Example
pltr media-sets get-by-path ri.mediasets.main.media-set.abc123 "/images/photo.jpg"
```

## Get Media Reference

Get embedding reference for a media item:

```bash
pltr media-sets reference MEDIA_SET_RID MEDIA_ITEM_RID [--preview]

# Example
pltr media-sets reference ri.mediasets.main.media-set.abc123 ri.mediasets.main.media-item.def456
```

## Transaction Management

MediaSets use transactions for uploads.

### Create Transaction

```bash
pltr media-sets create MEDIA_SET_RID [--branch BRANCH] [--preview]

# Example
pltr media-sets create ri.mediasets.main.media-set.abc123 --branch main
# Returns: Transaction ID
```

### Commit Transaction

```bash
pltr media-sets commit MEDIA_SET_RID TRANSACTION_ID [--preview] [--yes]

# Example
pltr media-sets commit ri.mediasets.main.media-set.abc123 transaction-id-12345 --yes
```

### Abort Transaction

```bash
pltr media-sets abort MEDIA_SET_RID TRANSACTION_ID [--preview] [--yes]

# Example
pltr media-sets abort ri.mediasets.main.media-set.abc123 transaction-id-12345 --yes
```

## Upload Media

```bash
pltr media-sets upload MEDIA_SET_RID FILE_PATH MEDIA_ITEM_PATH TRANSACTION_ID [--preview]

# Example
pltr media-sets upload ri.mediasets.main.media-set.abc123 \
  /local/path/image.jpg "/media/images/image.jpg" transaction-id-12345
```

## Download Media

```bash
pltr media-sets download MEDIA_SET_RID MEDIA_ITEM_RID OUTPUT_PATH [OPTIONS]

# Options:
#   --original      Download original version
#   --overwrite     Overwrite existing file
#   --preview       Enable preview mode

# Examples
pltr media-sets download ri.mediasets.main.media-set.abc123 \
  ri.mediasets.main.media-item.def456 /local/download/image.jpg

# Download original version
pltr media-sets download ri.mediasets.main.media-set.abc123 \
  ri.mediasets.main.media-item.def456 /local/download/original.jpg --original
```

## Thumbnail Operations

Generate and retrieve thumbnails for images (200px wide webp format).

### Calculate Thumbnail

Initiate thumbnail generation for an image:

```bash
pltr media-sets thumbnail-calculate MEDIA_SET_RID MEDIA_ITEM_RID [OPTIONS]

# Options:
#   --preview       Enable preview mode
#   --format        Output format (table, json, csv)
#   --output        Output file path

# Example
pltr media-sets thumbnail-calculate ri.mediasets.main.media-set.abc123 \
  ri.mediasets.main.media-item.def456
```

### Retrieve Thumbnail

Download a calculated thumbnail:

```bash
pltr media-sets thumbnail-retrieve MEDIA_SET_RID MEDIA_ITEM_RID OUTPUT_PATH [OPTIONS]

# Options:
#   --preview       Enable preview mode
#   --overwrite     Overwrite existing file

# Example
pltr media-sets thumbnail-retrieve ri.mediasets.main.media-set.abc123 \
  ri.mediasets.main.media-item.def456 /local/thumbnail.webp
```

## Upload Temporary Media

Upload temporary media that will be auto-deleted after 1 hour if not persisted:

```bash
pltr media-sets upload-temp FILE_PATH [OPTIONS]

# Options:
#   --filename      Override filename for the upload
#   --attribution   Attribution string for the media
#   --preview       Enable preview mode
#   --format        Output format (table, json, csv)
#   --output        Output file path

# Example
pltr media-sets upload-temp /local/image.jpg --attribution "Photo by John Doe"
```

## MediaSets Workflow

The typical upload workflow:

```bash
MEDIA_SET="ri.mediasets.main.media-set.abc123"

# 1. Create a transaction
TRANSACTION_ID=$(pltr media-sets create $MEDIA_SET --format json | jq -r '.transaction_id')
echo "Transaction: $TRANSACTION_ID"

# 2. Upload files within the transaction
pltr media-sets upload $MEDIA_SET /local/image1.jpg "/images/image1.jpg" $TRANSACTION_ID
pltr media-sets upload $MEDIA_SET /local/image2.jpg "/images/image2.jpg" $TRANSACTION_ID
pltr media-sets upload $MEDIA_SET /local/doc.pdf "/documents/doc.pdf" $TRANSACTION_ID

# 3. Commit the transaction (makes uploads available)
pltr media-sets commit $MEDIA_SET $TRANSACTION_ID --yes

echo "Upload complete!"
```

## Common Patterns

### Upload single file
```bash
MEDIA_SET="ri.mediasets.main.media-set.abc123"

# Create transaction
TX=$(pltr media-sets create $MEDIA_SET --format json | jq -r '.transaction_id')

# Upload
pltr media-sets upload $MEDIA_SET /path/to/file.jpg "/uploads/file.jpg" $TX

# Commit
pltr media-sets commit $MEDIA_SET $TX --yes
```

### Batch upload with error handling
```bash
MEDIA_SET="ri.mediasets.main.media-set.abc123"
TX=$(pltr media-sets create $MEDIA_SET --format json | jq -r '.transaction_id')

# Upload multiple files
for file in /local/images/*.jpg; do
  filename=$(basename "$file")
  if pltr media-sets upload $MEDIA_SET "$file" "/images/$filename" $TX; then
    echo "Uploaded: $filename"
  else
    echo "Failed: $filename"
    pltr media-sets abort $MEDIA_SET $TX --yes
    exit 1
  fi
done

# Commit if all successful
pltr media-sets commit $MEDIA_SET $TX --yes
```

### Download media by path
```bash
MEDIA_SET="ri.mediasets.main.media-set.abc123"

# Get media item RID by path
ITEM_RID=$(pltr media-sets get-by-path $MEDIA_SET "/images/photo.jpg" --format json | jq -r '.rid')

# Download
pltr media-sets download $MEDIA_SET $ITEM_RID ./downloaded_photo.jpg
```

### reference/models-commands.md

# Models Commands

Commands for managing ML models and model versions in the Foundry model registry.

**Note:** This is distinct from the `language-models` module, which handles LLM chat and embeddings operations.

## RID Formats
- **Model**: `ri.foundry.main.model.{uuid}`
- **Folder**: `ri.compass.main.folder.{uuid}`

## Model Commands

### Create Model

Create a new ML model in the registry.

```bash
pltr models model create NAME --folder FOLDER_RID [OPTIONS]

# Options:
#   --folder, -f TEXT       Parent folder RID (required)
#   --preview               Enable preview mode
#   --format TEXT           Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Create a new model
pltr models model create "fraud-detector" \
    --folder ri.compass.main.folder.xxx

# Create with JSON output
pltr models model create "recommendation-engine" \
    --folder ri.compass.main.folder.xxx \
    --format json

# Save model info to file
pltr models model create "anomaly-detector" \
    --folder ri.compass.main.folder.xxx \
    --output model-info.json
```

### Get Model

Get information about a model.

```bash
pltr models model get MODEL_RID [OPTIONS]

# Options:
#   --preview               Enable preview mode
#   --format TEXT           Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Get model details
pltr models model get ri.foundry.main.model.abc123

# Get as JSON
pltr models model get ri.foundry.main.model.abc123 --format json

# Save to file
pltr models model get ri.foundry.main.model.abc123 \
    --format json \
    --output model-details.json
```

## Version Commands

### Get Model Version

Get information about a specific model version.

```bash
pltr models version get MODEL_RID VERSION_ID [OPTIONS]

# Options:
#   --preview               Enable preview mode
#   --format TEXT           Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# Get specific version
pltr models version get ri.foundry.main.model.abc123 v1.0.0

# Get as JSON
pltr models version get ri.foundry.main.model.abc123 v1.0.0 \
    --format json

# Save to file
pltr models version get ri.foundry.main.model.abc123 v1.0.0 \
    --format json \
    --output version-details.json
```

### List Model Versions

List all versions of a model with pagination support.

```bash
pltr models version list MODEL_RID [OPTIONS]

# Options:
#   --page-size INTEGER     Maximum versions per page
#   --page-token TEXT       Token for fetching next page
#   --preview               Enable preview mode
#   --format TEXT           Output format (table, json, csv)
#   --output, -o TEXT       Output file path
#   --profile, -p TEXT      Profile name

# Examples

# List all versions
pltr models version list ri.foundry.main.model.abc123

# List with pagination
pltr models version list ri.foundry.main.model.abc123 \
    --page-size 50

# Get next page
pltr models version list ri.foundry.main.model.abc123 \
    --page-size 50 \
    --page-token <token-from-previous-response>

# Save to file
pltr models version list ri.foundry.main.model.abc123 \
    --format json \
    --output versions.json
```

## SDK Limitations

**No List All Models:** The SDK does not support listing all models in the registry. You must already know the model RID to retrieve it.

To discover models:
- Use the Foundry web UI
- Use the Ontology API
- Maintain your own inventory of model RIDs

## Pagination

The `version list` command supports pagination via tokens:

```bash
# First page
pltr models version list ri.foundry.main.model.abc123 --page-size 50

# Output includes nextPageToken if more results exist:
# Next page available. Use --page-token <token>

# Fetch next page
pltr models version list ri.foundry.main.model.abc123 \
    --page-size 50 \
    --page-token eyJwYWdlIjogMn0=
```

## Common Patterns

### Create Model and Track Versions

```bash
# 1. Create the model container
pltr models model create "my-ml-model" \
    --folder ri.compass.main.folder.xxx \
    --format json \
    --output model-info.json

# 2. Note the model RID from output for future version operations
cat model-info.json | jq -r '.rid'

# 3. Later: list versions
pltr models version list ri.foundry.main.model.abc123
```

### Export Model Metadata

```bash
# Get model info
pltr models model get ri.foundry.main.model.abc123 \
    --format json \
    --output model.json

# Get all versions
pltr models version list ri.foundry.main.model.abc123 \
    --format json \
    --output versions.json
```

### Get Latest Version Details

```bash
# List versions to see what's available
pltr models version list ri.foundry.main.model.abc123 --format json

# Get details for specific version
pltr models version get ri.foundry.main.model.abc123 v2.1.0 --format json
```

### Compare Model Versions

```bash
# Export two versions for comparison
pltr models version get ri.foundry.main.model.abc123 v1.0.0 \
    --format json --output v1.json

pltr models version get ri.foundry.main.model.abc123 v2.0.0 \
    --format json --output v2.json

# Compare
diff v1.json v2.json
```

## Models vs Language-Models

| Module | Purpose | Use Case |
|--------|---------|----------|
| `models` | ML model registry | Custom ML models, versioning |
| `language-models` | LLM interactions | Chat with Claude, embeddings |

```bash
# ML Model Registry
pltr models model get ri.foundry.main.model.xxx

# LLM Chat
pltr language-models anthropic messages ri.language-models.main.model.yyy \
    --message "Hello"
```

### reference/ontology-commands.md

# Ontology Commands

Work with Foundry ontologies, object types, objects, actions, and queries.

## RID Format
`ri.ontology.main.ontology.{uuid}`

## List Ontologies

```bash
pltr ontology list [--page-size N] [--format FORMAT] [--output FILE]

# Example
pltr ontology list --format table
```

## Get Ontology Details

```bash
pltr ontology get ONTOLOGY_RID [--format FORMAT]

# Example
pltr ontology get ri.ontology.main.ontology.abc123
```

## Object Type Commands

### List Object Types

```bash
pltr ontology object-type-list ONTOLOGY_RID [--format FORMAT]

# Example
pltr ontology object-type-list ri.ontology.main.ontology.abc123
```

### Get Object Type Details

```bash
pltr ontology object-type-get ONTOLOGY_RID OBJECT_TYPE

# OBJECT_TYPE is the API name

# Example
pltr ontology object-type-get ri.ontology.main.ontology.abc123 Employee
```

## Object Commands

### List Objects

```bash
pltr ontology object-list ONTOLOGY_RID OBJECT_TYPE [OPTIONS]

# Options:
#   --page-size INTEGER    Results per page
#   --properties TEXT      Comma-separated properties to include

# Example
pltr ontology object-list ri.ontology.main.ontology.abc123 Employee
pltr ontology object-list ri.ontology.main.ontology.abc123 Employee --properties "name,department,email"
```

### Get Specific Object

```bash
pltr ontology object-get ONTOLOGY_RID OBJECT_TYPE PRIMARY_KEY [--properties TEXT]

# Example
pltr ontology object-get ri.ontology.main.ontology.abc123 Employee "john.doe"
```

### Aggregate Objects

```bash
pltr ontology object-aggregate ONTOLOGY_RID OBJECT_TYPE AGGREGATIONS [OPTIONS]

# AGGREGATIONS is JSON
# Options:
#   --group-by TEXT    Fields to group by (comma-separated)
#   --filter TEXT      Filter criteria (JSON)

# Example - Count by department
pltr ontology object-aggregate ri.ontology.main.ontology.abc123 Employee '{"count": "count"}' --group-by department
```

### List Linked Objects

```bash
pltr ontology object-linked ONTOLOGY_RID OBJECT_TYPE PRIMARY_KEY LINK_TYPE [--properties TEXT]

# Example
pltr ontology object-linked ri.ontology.main.ontology.abc123 Employee "john.doe" worksIn
```

## Action Commands

### Apply Action

```bash
pltr ontology action-apply ONTOLOGY_RID ACTION_TYPE PARAMETERS

# PARAMETERS is JSON

# Example
pltr ontology action-apply ri.ontology.main.ontology.abc123 promoteEmployee '{"employeeId": "john.doe", "newLevel": "senior"}'
```

### Validate Action

Validate parameters without executing:

```bash
pltr ontology action-validate ONTOLOGY_RID ACTION_TYPE PARAMETERS

# Example
pltr ontology action-validate ri.ontology.main.ontology.abc123 promoteEmployee '{"employeeId": "john.doe", "newLevel": "senior"}'
```

## Query Commands

### Execute Predefined Query

```bash
pltr ontology query-execute ONTOLOGY_RID QUERY_NAME [--parameters JSON]

# Example
pltr ontology query-execute ri.ontology.main.ontology.abc123 getEmployeesByDepartment --parameters '{"department": "Engineering"}'
```

## Common Patterns

### Explore an ontology
```bash
ONTOLOGY="ri.ontology.main.ontology.abc123"

# List all object types
pltr ontology object-type-list $ONTOLOGY

# Get details of a specific type
pltr ontology object-type-get $ONTOLOGY Employee

# List objects with specific properties
pltr ontology object-list $ONTOLOGY Employee --properties "name,department,startDate"
```

### Get employee and their projects
```bash
ONTOLOGY="ri.ontology.main.ontology.abc123"

# Get employee
pltr ontology object-get $ONTOLOGY Employee "john.doe"

# Get linked projects
pltr ontology object-linked $ONTOLOGY Employee "john.doe" worksOn --properties "name,status,deadline"
```

### Department statistics
```bash
pltr ontology object-aggregate ri.ontology.main.ontology.abc123 Employee \
  '{"count": "count", "avg_salary": "avg"}' \
  --group-by department \
  --format csv --output department_stats.csv
```

### Export employees to JSON
```bash
pltr ontology object-list ri.ontology.main.ontology.abc123 Employee \
  --properties "name,department,email,startDate" \
  --format json --output employees.json
```

### reference/orchestration-commands.md

# Orchestration Commands

Manage builds, jobs, and schedules in Foundry.

## RID Formats
- Builds: `ri.orchestration.main.build.{uuid}`
- Jobs: `ri.orchestration.main.job.{uuid}`
- Schedules: `ri.orchestration.main.schedule.{uuid}`

## Build Commands

### Search Builds

```bash
pltr orchestration builds search [--page-size N] [--format FORMAT]

# Example
pltr orchestration builds search --format table
```

### Get Build Details

```bash
pltr orchestration builds get BUILD_RID [--format FORMAT] [--output FILE]

# Example
pltr orchestration builds get ri.orchestration.main.build.abc123 --format json
```

### Create Build

```bash
pltr orchestration builds create TARGET [OPTIONS]

# Options:
#   --branch TEXT             Branch name
#   --force                   Force build even if no changes
#   --abort-on-failure        Abort on failure
#   --notifications/--no-notifications  Enable notifications [default: enabled]

# Example (TARGET is JSON)
pltr orchestration builds create '{"dataset_rid": "ri.foundry.main.dataset.abc"}' --branch main --force
```

### Cancel Build

```bash
pltr orchestration builds cancel BUILD_RID

# Example
pltr orchestration builds cancel ri.orchestration.main.build.abc123
```

### List Jobs in Build

```bash
pltr orchestration builds jobs BUILD_RID [--page-size N] [--format FORMAT]

# Example
pltr orchestration builds jobs ri.orchestration.main.build.abc123
```

### Get Multiple Builds (Batch)

```bash
pltr orchestration builds get-batch BUILD_RIDS

# BUILD_RIDS is comma-separated, max 100

# Example
pltr orchestration builds get-batch "ri.orchestration.main.build.abc,ri.orchestration.main.build.def"
```

## Job Commands

### Get Job Details

```bash
pltr orchestration jobs get JOB_RID [--format FORMAT]

# Example
pltr orchestration jobs get ri.orchestration.main.job.def456
```

### Get Multiple Jobs (Batch)

```bash
pltr orchestration jobs get-batch JOB_RIDS

# JOB_RIDS is comma-separated, max 500

# Example
pltr orchestration jobs get-batch "ri.orchestration.main.job.abc,ri.orchestration.main.job.def"
```

## Schedule Commands

### Get Schedule

```bash
pltr orchestration schedules get SCHEDULE_RID [--preview] [--format FORMAT]

# Example
pltr orchestration schedules get ri.orchestration.main.schedule.ghi789 --preview
```

### Create Schedule

```bash
pltr orchestration schedules create ACTION [OPTIONS]

# Options:
#   --name TEXT          Display name
#   --description TEXT   Schedule description
#   --trigger TEXT       Trigger config (JSON)
#   --preview            Enable preview mode

# ACTION is JSON config

# Example - Daily build at 2 AM
pltr orchestration schedules create '{"type": "BUILD", "target": "ri.foundry.main.dataset.abc"}' \
  --name "Daily Build" \
  --description "Automated daily build" \
  --trigger '{"type": "CRON", "expression": "0 2 * * *"}'
```

### Delete Schedule

```bash
pltr orchestration schedules delete SCHEDULE_RID [--yes]

# Example
pltr orchestration schedules delete ri.orchestration.main.schedule.ghi789 --yes
```

### Pause Schedule

```bash
pltr orchestration schedules pause SCHEDULE_RID

# Example
pltr orchestration schedules pause ri.orchestration.main.schedule.ghi789
```

### Unpause Schedule

```bash
pltr orchestration schedules unpause SCHEDULE_RID

# Example
pltr orchestration schedules unpause ri.orchestration.main.schedule.ghi789
```

### Run Schedule Immediately

```bash
pltr orchestration schedules run SCHEDULE_RID

# Example
pltr orchestration schedules run ri.orchestration.main.schedule.ghi789
```

### Replace Schedule

```bash
pltr orchestration schedules replace SCHEDULE_RID ACTION [OPTIONS]

# Example
pltr orchestration schedules replace ri.orchestration.main.schedule.ghi789 \
  '{"type": "BUILD", "target": "ri.foundry.main.dataset.new"}' \
  --name "Updated Schedule"
```

### List Schedule Runs

```bash
pltr orchestration schedules runs SCHEDULE_RID [--page-size N] [--page-token TEXT] [--format FORMAT]

# List recent execution runs for a schedule

# Example
pltr orchestration schedules runs ri.orchestration.main.schedule.ghi789 --page-size 20
```

## Common Patterns

### Monitor build jobs
```bash
BUILD_RID="ri.orchestration.main.build.abc123"

# Get build status
pltr orchestration builds get $BUILD_RID

# List all jobs
pltr orchestration builds jobs $BUILD_RID --format json --output jobs.json

# Get running jobs
JOB_RIDS=$(cat jobs.json | jq -r '.[] | select(.status == "RUNNING") | .rid' | tr '\n' ',' | sed 's/,$//')
if [ ! -z "$JOB_RIDS" ]; then
  pltr orchestration jobs get-batch "$JOB_RIDS"
fi
```

### Create daily ETL schedule
```bash
pltr orchestration schedules create '{"type": "BUILD", "target": "ri.foundry.main.dataset.etl-pipeline"}' \
  --name "Daily ETL" \
  --description "Run ETL pipeline at 2 AM daily" \
  --trigger '{"type": "CRON", "expression": "0 2 * * *"}'
```

### Pause schedule for maintenance
```bash
# Pause
pltr orchestration schedules pause ri.orchestration.main.schedule.daily-etl

# ... do maintenance ...

# Resume
pltr orchestration schedules unpause ri.orchestration.main.schedule.daily-etl
```

### reference/quick-start.md

# Quick Start & Authentication

## Installation

```bash
# From PyPI (recommended)
pip install pltr-cli

# Or with pipx (isolated)
pipx install pltr-cli

# Verify installation
pltr --version
```

## Authentication Setup

### Token Authentication (Recommended)

1. Get your API token from Foundry web UI (Settings > API Tokens)
2. Configure pltr-cli:

```bash
pltr configure configure
```

Enter:
- Foundry hostname (e.g., `foundry.company.com`)
- Authentication type: `token`
- API token
- Profile name (e.g., `production`)

### Environment Variables (CI/CD)

```bash
export FOUNDRY_TOKEN="your-token"
export FOUNDRY_HOST="foundry.company.com"
```

### OAuth2 Authentication

```bash
pltr configure configure --profile oauth-prod --auth-type oauth \
  --host foundry.company.com \
  --client-id "your-client-id" \
  --client-secret "your-client-secret"
```

## Verify Connection

```bash
pltr verify
# Expected: "Authentication successful!"
```

## Multiple Profiles

```bash
# Configure multiple profiles
pltr configure configure --profile production
pltr configure configure --profile development

# List profiles
pltr configure list-profiles

# Set default profile
pltr configure set-default production

# Use specific profile
pltr verify --profile development
```

## Profile Management

```bash
# List all profiles
pltr configure list-profiles

# Delete profile
pltr configure delete old-profile --force
```

## Output Formats

```bash
pltr <command> --format table    # Rich table (default)
pltr <command> --format json     # JSON
pltr <command> --format csv      # CSV
pltr <command> --output file.csv # Save to file
```

## Interactive Shell

```bash
pltr shell --profile production

# In shell mode:
pltr (production)> admin user current
pltr (production)> sql execute "SELECT 1"
pltr (production)> exit
```

## Shell Completion

```bash
pltr completion install           # Auto-detect shell
pltr completion install --shell zsh
pltr completion install --shell bash
```

## First Commands to Try

```bash
# Check current user
pltr admin user current

# List ontologies
pltr ontology list

# Simple SQL query
pltr sql execute "SELECT 1 as test"

# Search builds
pltr orchestration builds search
```

## Troubleshooting

### Authentication Failed
- Token expired: Regenerate in Foundry web UI
- Wrong hostname: Don't include `https://`
- Network issues: Check VPN connection

### Command Not Found
- Ensure Python scripts directory is in PATH
- Check virtual environment is activated

### reference/sql-commands.md

# SQL Commands

SQL query functionality for executing queries against Foundry datasets.

**Note**: SQL API is in preview mode. All commands default to `--preview`.

## Execute Query (Synchronous)

```bash
pltr sql execute QUERY [OPTIONS]

# Options:
#   --timeout INTEGER         Query timeout in seconds [default: 300]
#   --fallback-branches TEXT  Comma-separated fallback branch IDs
#   --format, -f TEXT         Output format (table, json, csv)
#   --output, -o TEXT         Output file path
#   --profile, -p TEXT        Profile name

# Examples
pltr sql execute "SELECT COUNT(*) FROM my_dataset"
pltr sql execute "SELECT * FROM dataset WHERE category = 'A'" --format csv
pltr sql execute "SELECT * FROM large_table" --timeout 600 --output results.csv
```

## Submit Query (Asynchronous)

For long-running queries, submit without waiting:

```bash
pltr sql submit QUERY [OPTIONS]

# Returns: Query ID

# Example
pltr sql submit "SELECT * FROM huge_dataset"
# Output: Query submitted with ID: abc-123-def
```

## Check Query Status

```bash
pltr sql status QUERY_ID

# Example
pltr sql status abc-123-def
```

## Get Query Results

```bash
pltr sql results QUERY_ID [--format FORMAT] [--output FILE]

# Example
pltr sql results abc-123-def --format json --output results.json
```

## Wait for Query Completion

```bash
pltr sql wait QUERY_ID [--timeout SECONDS] [--format FORMAT]

# Example
pltr sql wait abc-123-def --timeout 3600 --format csv --output results.csv
```

## Cancel Query

```bash
pltr sql cancel QUERY_ID

# Example
pltr sql cancel abc-123-def
```

## Export Query Results

Execute and export in one command:

```bash
pltr sql export QUERY OUTPUT_FILE [OPTIONS]

# Example
pltr sql export "SELECT * FROM dataset WHERE date > '2025-01-01'" analysis.csv
```

## Common Query Patterns

### Count rows
```bash
pltr sql execute "SELECT COUNT(*) FROM my_dataset"
```

### Describe table structure
```bash
pltr sql execute "DESCRIBE my_dataset"
```

### Sample data
```bash
pltr sql execute "SELECT * FROM my_dataset LIMIT 10"
```

### Aggregation with grouping
```bash
pltr sql execute "
  SELECT category, COUNT(*) as count, AVG(value) as avg_value
  FROM my_dataset
  GROUP BY category
  ORDER BY count DESC
" --format csv --output category_stats.csv
```

### Async pattern for large queries
```bash
# Submit query
QUERY_ID=$(pltr sql submit "SELECT * FROM huge_table WHERE complex_condition")
echo "Query ID: $QUERY_ID"

# Check status periodically
pltr sql status $QUERY_ID

# Get results when ready
pltr sql wait $QUERY_ID --format csv --output results.csv
```

### Parallel query execution
```bash
# Submit multiple queries
Q1=$(pltr sql submit "SELECT * FROM table1")
Q2=$(pltr sql submit "SELECT * FROM table2")
Q3=$(pltr sql submit "SELECT * FROM table3")

# Wait for all in parallel
pltr sql wait $Q1 --output results1.csv &
pltr sql wait $Q2 --output results2.csv &
pltr sql wait $Q3 --output results3.csv &
wait
```

### Date filtering
```bash
pltr sql execute "
  SELECT date, metric, value
  FROM time_series_data
  WHERE date >= DATE_SUB(CURRENT_DATE, INTERVAL 30 DAY)
  ORDER BY date
" --format csv --output last_30_days.csv
```

## Best Practices

1. **Start simple**: Test with `LIMIT` before running full queries
2. **Use async for large datasets**: `submit` + `wait` prevents timeouts
3. **Set appropriate timeouts**: Default is 300s, increase for complex queries
4. **Export results**: Use `--output` to save for further analysis
5. **Use JSON for programmatic processing**: `--format json` for parsing

### reference/streams-commands.md

# Streams Commands

Commands for managing streaming datasets and publishing real-time data records to Foundry.

## Dataset and Stream RID Formats
- **Dataset**: `ri.foundry.main.dataset.{uuid}`
- **Folder**: `ri.compass.main.folder.{uuid}`

## Dataset Commands

### Create Streaming Dataset

Create a new streaming dataset with an initial stream.

```bash
pltr streams dataset create NAME --folder FOLDER_RID --schema SCHEMA [OPTIONS]

# Options:
#   --folder, -f TEXT       Parent folder RID (required)
#   --schema, -s TEXT       Stream schema as JSON or @file.json (required)
#   --branch, -b TEXT       Branch name [default: master]
#   --compressed            Enable compression
#   --partitions INTEGER    Number of partitions [default: 1]
#   --type TEXT             Stream type: HIGH_THROUGHPUT or LOW_LATENCY [default: LOW_LATENCY]
#   --preview               Enable preview mode
#   --format TEXT           Output format (table, json, csv)
#   --profile, -p TEXT      Profile name

# Examples

# Create basic streaming dataset
pltr streams dataset create my-stream \
    --folder ri.compass.main.folder.xxx \
    --schema '{"fieldSchemaList": [{"name": "value", "type": "STRING"}]}'

# Create from schema file with high throughput
pltr streams dataset create sensor-data \
    --folder ri.compass.main.folder.xxx \
    --schema @schema.json \
    --partitions 5 \
    --type HIGH_THROUGHPUT

# With specific branch
pltr streams dataset create my-stream \
    --folder ri.compass.main.folder.xxx \
    --schema @schema.json \
    --branch develop
```

## Stream Commands

### Create Stream

Create a new stream on a branch of an existing streaming dataset.

```bash
pltr streams stream create DATASET_RID --branch BRANCH --schema SCHEMA [OPTIONS]

# Options:
#   --branch, -b TEXT       Branch name to create stream on (required)
#   --schema, -s TEXT       Stream schema as JSON or @file.json (required)
#   --compressed            Enable compression
#   --partitions INTEGER    Number of partitions [default: 1]
#   --type TEXT             Stream type: HIGH_THROUGHPUT or LOW_LATENCY
#   --preview               Enable preview mode
#   --format TEXT           Output format (table, json, csv)
#   --profile, -p TEXT      Profile name

# Examples

# Create stream on new branch
pltr streams stream create ri.foundry.main.dataset.xxx \
    --branch feature-branch \
    --schema '{"fieldSchemaList": [{"name": "id", "type": "INTEGER"}]}'

# High-throughput stream with multiple partitions
pltr streams stream create ri.foundry.main.dataset.xxx \
    --branch production \
    --schema @schema.json \
    --partitions 10 \
    --type HIGH_THROUGHPUT
```

### Get Stream

Get information about a stream.

```bash
pltr streams stream get DATASET_RID --branch BRANCH [OPTIONS]

# Options:
#   --branch, -b TEXT       Stream branch name (required)
#   --preview               Enable preview mode
#   --format TEXT           Output format (table, json, csv)
#   --profile, -p TEXT      Profile name

# Examples

# Get stream on master branch
pltr streams stream get ri.foundry.main.dataset.xxx --branch master

# Get stream as JSON
pltr streams stream get ri.foundry.main.dataset.xxx \
    --branch feature-branch \
    --format json
```

### Publish Single Record

Publish a single record to a stream.

```bash
pltr streams stream publish DATASET_RID --branch BRANCH --record RECORD [OPTIONS]

# Options:
#   --branch, -b TEXT       Stream branch name (required)
#   --record, -r TEXT       Record data as JSON or @file.json (required)
#   --view TEXT             View RID for partitioning
#   --preview               Enable preview mode
#   --profile, -p TEXT      Profile name

# Examples

# Publish inline record
pltr streams stream publish ri.foundry.main.dataset.xxx \
    --branch master \
    --record '{"id": 123, "name": "test", "timestamp": 1234567890}'

# Publish from file
pltr streams stream publish ri.foundry.main.dataset.xxx \
    --branch master \
    --record @record.json
```

### Publish Batch Records

Publish multiple records to a stream in a batch (more efficient than individual publishes).

```bash
pltr streams stream publish-batch DATASET_RID --branch BRANCH --records RECORDS [OPTIONS]

# Options:
#   --branch, -b TEXT       Stream branch name (required)
#   --records, -r TEXT      Records as JSON array or @file.json (required)
#   --view TEXT             View RID for partitioning
#   --preview               Enable preview mode
#   --profile, -p TEXT      Profile name

# Examples

# Publish multiple records inline
pltr streams stream publish-batch ri.foundry.main.dataset.xxx \
    --branch master \
    --records '[{"id": 1, "name": "alice"}, {"id": 2, "name": "bob"}]'

# Publish from file
pltr streams stream publish-batch ri.foundry.main.dataset.xxx \
    --branch master \
    --records @records.json
```

### Reset Stream

Reset a stream, clearing all existing data. **Warning: This is irreversible!**

```bash
pltr streams stream reset DATASET_RID --branch BRANCH [OPTIONS]

# Options:
#   --branch, -b TEXT       Stream branch name to reset (required)
#   --confirm               Skip confirmation prompt
#   --preview               Enable preview mode
#   --format TEXT           Output format (table, json, csv)
#   --profile, -p TEXT      Profile name

# Examples

# Reset with confirmation prompt
pltr streams stream reset ri.foundry.main.dataset.xxx --branch master

# Skip confirmation (use with caution)
pltr streams stream reset ri.foundry.main.dataset.xxx \
    --branch master \
    --confirm
```

## Schema Format

The schema uses `fieldSchemaList` to define record structure:

```json
{
  "fieldSchemaList": [
    {"name": "id", "type": "INTEGER"},
    {"name": "name", "type": "STRING"},
    {"name": "value", "type": "DOUBLE"},
    {"name": "active", "type": "BOOLEAN"},
    {"name": "timestamp", "type": "TIMESTAMP"}
  ]
}
```

### Supported Field Types
- `STRING` - Text data
- `INTEGER` - 32-bit integer
- `LONG` - 64-bit integer
- `DOUBLE` - Floating-point number
- `BOOLEAN` - True/false
- `TIMESTAMP` - Unix timestamp
- `DATE` - Date value
- `BINARY` - Binary data

## Stream Types

| Type | Description | Use Case |
|------|-------------|----------|
| `LOW_LATENCY` | Optimized for real-time processing | Interactive dashboards, alerts |
| `HIGH_THROUGHPUT` | Optimized for volume | Batch ingestion, sensor data |

## Partitioning

- Each partition handles approximately **5 MB/s** of throughput
- Increase partitions for higher data volumes
- Default is 1 partition

```bash
# High-volume stream with 10 partitions
pltr streams dataset create high-volume-stream \
    --folder ri.compass.main.folder.xxx \
    --schema @schema.json \
    --partitions 10 \
    --type HIGH_THROUGHPUT
```

## Common Patterns

### Create and Populate a Stream

```bash
# 1. Create the streaming dataset
pltr streams dataset create events \
    --folder ri.compass.main.folder.xxx \
    --schema '{"fieldSchemaList": [{"name": "event_id", "type": "STRING"}, {"name": "timestamp", "type": "TIMESTAMP"}, {"name": "data", "type": "STRING"}]}'

# 2. Publish initial records
pltr streams stream publish-batch ri.foundry.main.dataset.xxx \
    --branch master \
    --records @initial-events.json
```

### Continuous Data Ingestion Script

```bash
#!/bin/bash
DATASET_RID="ri.foundry.main.dataset.xxx"
BRANCH="master"

while true; do
    # Generate or fetch new records
    RECORD='{"id": '$RANDOM', "timestamp": '$(date +%s)', "value": '$RANDOM'}'

    pltr streams stream publish "$DATASET_RID" \
        --branch "$BRANCH" \
        --record "$RECORD"

    sleep 1
done
```

### workflows/data-analysis.md

# Data Analysis Workflows

Common patterns for data exploration and analysis with pltr-cli.

## Basic Data Exploration

```bash
# 1. List ontologies to understand data structure
pltr ontology list

# 2. Explore specific ontology
pltr ontology get ri.ontology.main.ontology.abc123

# 3. See available object types
pltr ontology object-type-list ri.ontology.main.ontology.abc123

# 4. Check current user permissions
pltr admin user current

# 5. Search recent builds to understand activity
pltr orchestration builds search
```

## SQL-Based Analysis

### Exploratory Workflow

```bash
# 1. Test connectivity with simple query
pltr sql execute "SELECT 1 as test"

# 2. Explore data structure
pltr sql execute "DESCRIBE my_dataset"

# 3. Sample data
pltr sql execute "SELECT * FROM my_dataset LIMIT 10"

# 4. Run analysis and export
pltr sql execute "
  SELECT category,
         COUNT(*) as total_count,
         AVG(value) as avg_value
  FROM my_dataset
  WHERE date_column >= '2025-01-01'
  GROUP BY category
  ORDER BY total_count DESC
" --format csv --output analysis.csv
```

### Long-Running Queries

```bash
# Submit query asynchronously
QUERY_ID=$(pltr sql submit "SELECT * FROM huge_dataset WHERE complex_condition")
echo "Query ID: $QUERY_ID"

# Check status
pltr sql status $QUERY_ID

# Wait for results
pltr sql wait $QUERY_ID --format csv --output results.csv
```

### Parallel Query Execution

```bash
# Submit multiple queries
Q1=$(pltr sql submit "SELECT * FROM table1")
Q2=$(pltr sql submit "SELECT * FROM table2")
Q3=$(pltr sql submit "SELECT * FROM table3")

# Wait for all in parallel
pltr sql wait $Q1 --output results1.csv &
pltr sql wait $Q2 --output results2.csv &
pltr sql wait $Q3 --output results3.csv &
wait
```

## Ontology-Based Analysis

```bash
ONTOLOGY="ri.ontology.main.ontology.abc123"

# 1. Explore object types
pltr ontology object-type-list $ONTOLOGY

# 2. Get object type details
pltr ontology object-type-get $ONTOLOGY Employee

# 3. List objects with specific properties
pltr ontology object-list $ONTOLOGY Employee \
  --properties "name,department,startDate" \
  --format json --output employees.json

# 4. Get specific object
pltr ontology object-get $ONTOLOGY Employee "john.doe"

# 5. Find linked objects
pltr ontology object-linked $ONTOLOGY Employee "john.doe" worksOn

# 6. Aggregate data
pltr ontology object-aggregate $ONTOLOGY Employee \
  '{"count": "count", "avg_salary": "avg"}' \
  --group-by department \
  --format csv --output department_stats.csv
```

## Dataset Exploration

```bash
DATASET="ri.foundry.main.dataset.abc123"

# Get dataset info
pltr dataset get $DATASET

# List branches
pltr dataset branches list $DATASET

# List files
pltr dataset files list $DATASET

# Get schema
pltr dataset schema get $DATASET

# Preview data
pltr dataset preview $DATASET --limit 10

# Download specific file
pltr dataset files get $DATASET "/data/results.csv" "./local_results.csv"
```

## Time Series Analysis

```bash
# Daily trends (last 30 days)
pltr sql execute "
  SELECT
    DATE(timestamp) as date,
    COUNT(*) as daily_count,
    AVG(value) as daily_average
  FROM time_series_data
  WHERE timestamp >= DATE_SUB(CURRENT_DATE, INTERVAL 30 DAY)
  GROUP BY DATE(timestamp)
  ORDER BY date
" --format csv --output daily_trends.csv

# Weekly aggregation
pltr sql execute "
  SELECT
    YEAR(timestamp) as year,
    WEEK(timestamp) as week,
    SUM(value) as weekly_total
  FROM time_series_data
  WHERE timestamp >= DATE_SUB(CURRENT_DATE, INTERVAL 12 WEEK)
  GROUP BY YEAR(timestamp), WEEK(timestamp)
  ORDER BY year, week
" --format csv --output weekly_analysis.csv
```

## Cohort Analysis

```bash
# User registration cohorts
pltr sql execute "
  SELECT
    DATE_FORMAT(registration_date, '%Y-%m') as cohort_month,
    COUNT(*) as cohort_size
  FROM users
  GROUP BY DATE_FORMAT(registration_date, '%Y-%m')
  ORDER BY cohort_month
"

# Retention analysis
pltr sql execute "
  WITH cohorts AS (
    SELECT
      user_id,
      DATE_FORMAT(MIN(activity_date), '%Y-%m') as cohort_month
    FROM user_activity
    GROUP BY user_id
  )
  SELECT
    c.cohort_month,
    COUNT(DISTINCT c.user_id) as cohort_size,
    COUNT(DISTINCT a.user_id) as active_users
  FROM cohorts c
  LEFT JOIN user_activity a ON c.user_id = a.user_id
    AND a.activity_date >= DATE_SUB(CURRENT_DATE, INTERVAL 30 DAY)
  GROUP BY c.cohort_month
  ORDER BY c.cohort_month
" --format csv --output retention.csv
```

## Interactive Analysis

Use shell mode for exploratory work:

```bash
pltr shell --profile production

# In shell:
pltr> admin user current
pltr> ontology list
pltr> sql execute "SELECT * FROM dataset LIMIT 5"
pltr> sql execute "SELECT category, COUNT(*) FROM dataset GROUP BY category"
pltr> exit
```

## Best Practices

1. **Start simple**: Use `LIMIT` before running full queries
2. **Use async for large data**: `submit` + `wait` prevents timeouts
3. **Export results**: Use `--output` to save for further analysis
4. **Use JSON for scripting**: `--format json` for programmatic processing
5. **Use shell for exploration**: Interactive mode with tab completion

### workflows/data-pipeline.md

# Data Pipeline Workflows

ETL pipelines, scheduled jobs, and data quality workflows.

## ETL Pipeline Script

```bash
#!/bin/bash
# pipeline.sh - Daily data extraction pipeline

# Set environment
export FOUNDRY_TOKEN="$PRODUCTION_TOKEN"
export FOUNDRY_HOST="foundry.company.com"

# 1. Extract data
echo "Extracting daily sales data..."
pltr sql execute "
  SELECT date, product_id, quantity, revenue
  FROM sales_data
  WHERE date = CURRENT_DATE - 1
" --format csv --output daily_sales.csv

# 2. Extract related data
echo "Extracting product information..."
pltr ontology object-list ri.ontology.main.ontology.products Product \
  --properties "id,name,category,price" \
  --format json --output products.json

# 3. Generate summary report
echo "Generating summary..."
pltr sql execute "
  SELECT
    category,
    SUM(quantity) as total_quantity,
    SUM(revenue) as total_revenue,
    COUNT(DISTINCT product_id) as unique_products
  FROM sales_data s
  JOIN product_data p ON s.product_id = p.id
  WHERE s.date = CURRENT_DATE - 1
  GROUP BY category
  ORDER BY total_revenue DESC
" --format table

echo "Pipeline completed."
```

## Data Quality Monitoring

```bash
#!/bin/bash
# data_quality_check.sh

DATASET="critical_dataset"

# 1. Check for null values
echo "Checking nulls..."
pltr sql execute "
  SELECT
    'null_check' as check_type,
    SUM(CASE WHEN important_field IS NULL THEN 1 ELSE 0 END) as null_count,
    COUNT(*) as total_count
  FROM $DATASET
"

# 2. Check for duplicates
echo "Checking duplicates..."
pltr sql execute "
  SELECT
    'duplicate_check' as check_type,
    COUNT(*) - COUNT(DISTINCT id) as duplicate_count
  FROM $DATASET
"

# 3. Check data freshness
echo "Checking freshness..."
pltr sql execute "
  SELECT
    'freshness_check' as check_type,
    MAX(updated_date) as latest_update,
    DATEDIFF(CURRENT_DATE, MAX(updated_date)) as days_old
  FROM $DATASET
"

# 4. Export data profile
pltr sql execute "
  SELECT
    COUNT(*) as total_rows,
    COUNT(DISTINCT id) as unique_ids,
    MIN(created_date) as earliest_record,
    MAX(created_date) as latest_record
  FROM $DATASET
" --format json --output data_profile.json
```

## CI/CD Data Validation

```bash
#!/bin/bash
# validate_data.sh - Use in CI/CD pipeline
set -e

echo "Validating data quality..."

# Check row counts
ROW_COUNT=$(pltr sql execute "SELECT COUNT(*) as count FROM production_table" --format json | jq -r '.[0].count')

if [ "$ROW_COUNT" -lt 1000 ]; then
  echo "ERROR: Row count too low: $ROW_COUNT"
  exit 1
fi

# Check for nulls
NULL_COUNT=$(pltr sql execute "SELECT COUNT(*) as count FROM production_table WHERE critical_field IS NULL" --format json | jq -r '.[0].count')

if [ "$NULL_COUNT" -gt 0 ]; then
  echo "ERROR: Found $NULL_COUNT null values"
  exit 1
fi

echo "Validation passed!"
```

## Build Management

```bash
# Search recent builds
pltr orchestration builds search

# Get build details
pltr orchestration builds get ri.orchestration.main.build.abc123

# List jobs in build
pltr orchestration builds jobs ri.orchestration.main.build.abc123

# Create new build
pltr orchestration builds create '{"dataset_rid": "ri.foundry.main.dataset.abc"}' \
  --branch production --notifications

# Cancel build if needed
pltr orchestration builds cancel ri.orchestration.main.build.abc123
```

## Schedule Management

### Create Daily Schedule

```bash
pltr orchestration schedules create '{"type": "BUILD", "target": "ri.foundry.main.dataset.daily-data"}' \
  --name "Daily ETL Pipeline" \
  --description "Automated daily data processing" \
  --trigger '{"type": "CRON", "expression": "0 2 * * *"}'
```

### Manage Schedules

```bash
# Get schedule info
pltr orchestration schedules get ri.orchestration.main.schedule.daily-etl

# Run immediately
pltr orchestration schedules run ri.orchestration.main.schedule.daily-etl

# Pause for maintenance
pltr orchestration schedules pause ri.orchestration.main.schedule.daily-etl

# Resume
pltr orchestration schedules unpause ri.orchestration.main.schedule.daily-etl

# Update schedule
pltr orchestration schedules replace ri.orchestration.main.schedule.daily-etl \
  '{"type": "BUILD", "target": "ri.foundry.main.dataset.new-pipeline"}' \
  --name "Updated ETL"

# Delete schedule
pltr orchestration schedules delete ri.orchestration.main.schedule.old-schedule --yes
```

## Job Monitoring

```bash
#!/bin/bash
# monitor_jobs.sh

BUILD_RID="ri.orchestration.main.build.abc123"

# Get build overview
pltr orchestration builds get $BUILD_RID

# List all jobs
pltr orchestration builds jobs $BUILD_RID --format json --output jobs.json

# Get running jobs
JOB_RIDS=$(cat jobs.json | jq -r '.[] | select(.status == "RUNNING") | .rid' | tr '\n' ',' | sed 's/,$//')
if [ ! -z "$JOB_RIDS" ]; then
  pltr orchestration jobs get-batch "$JOB_RIDS"
fi
```

## Scheduled Data Exports

```bash
#!/bin/bash
# daily_report.sh - Run via cron at 6 AM
# 0 6 * * * /path/to/daily_report.sh

DATE=$(date +%Y%m%d)

# Export daily metrics
pltr sql execute "
  SELECT date, total_sales, total_customers, avg_order_value
  FROM daily_metrics
  WHERE date = CURRENT_DATE - 1
" --format csv --output "daily_report_${DATE}.csv"

echo "Report generated: daily_report_${DATE}.csv"
```

## External Data Imports

```bash
# List connections
pltr connectivity connection list

# Create file import
pltr connectivity import file ri.conn.main.connection.123 "/data/sales.csv" ri.foundry.main.dataset.456 \
  --config '{"format": "CSV", "delimiter": ",", "header": true}' \
  --execute

# Create table import with incremental sync
pltr connectivity import table ri.conn.main.connection.123 "daily_sales" ri.foundry.main.dataset.456 \
  --config '{"sync_mode": "incremental", "primary_key": "transaction_id"}' \
  --execute
```

## Best Practices

1. **Use transactions**: For atomic dataset operations
2. **Set appropriate timeouts**: Increase for complex operations
3. **Monitor builds**: Check job status for failures
4. **Use dry-run**: Test copy operations before executing
5. **Log outputs**: Save command outputs for debugging
6. **Verify auth first**: Run `pltr verify` at script start

### workflows/permission-management.md

# Permission Management Workflows

Setting up access control, permissions, and resource roles.

## Space and Project Setup

### Create Team Workspace

```bash
# 1. Get organization info
pltr admin org get my-organization

# 2. Create space (requires enrollment-rid, organization, and deletion-policy-org)
SPACE_RID=$(pltr space create "Data Analytics Team" \
  --enrollment-rid ri.enrollment.main.enrollment.xyz123 \
  --organization ri.compass.main.organization.abc123 \
  --deletion-policy-org ri.compass.main.organization.abc123 \
  --description "Space for analytics and reporting work" \
  --format json | jq -r '.rid')
echo "Created space: $SPACE_RID"

# 3. Create project within space
PROJECT_RID=$(pltr project create "Customer Analytics" --space-rid $SPACE_RID \
  --description "Customer behavior and segmentation analysis" \
  --format json | jq -r '.rid')
echo "Created project: $PROJECT_RID"

# 4. Create folder structure
ROOT_FOLDER=$(pltr folder create "Analytics Work" --format json | jq -r '.rid')
pltr folder create "Raw Data" --parent-folder $ROOT_FOLDER
pltr folder create "Processed Data" --parent-folder $ROOT_FOLDER
pltr folder create "Reports" --parent-folder $ROOT_FOLDER

echo "Workspace setup complete!"
```

## Resource Permission Management

### Check Current Permissions

```bash
DATASET_RID="ri.foundry.main.dataset.customer-data"

# List all permissions
pltr resource-role list $DATASET_RID

# Filter by users only
pltr resource-role list $DATASET_RID --principal-type User

# Check specific user's permissions
pltr resource-role get-principal-roles john.doe User --resource-rid $DATASET_RID
```

### Grant Permissions

```bash
DATASET_RID="ri.foundry.main.dataset.customer-data"

# Grant to individual users
pltr resource-role grant $DATASET_RID john.doe User viewer
pltr resource-role grant $DATASET_RID jane.smith User editor

# Grant to groups
pltr resource-role grant $DATASET_RID data-team Group owner
pltr resource-role grant $DATASET_RID analytics-team Group editor
```

### Bulk Permission Setup

```bash
DATASET_RID="ri.foundry.main.dataset.customer-data"

# Bulk grant multiple permissions
pltr resource-role bulk-grant $DATASET_RID '[
  {"principal_id": "trainee1", "principal_type": "User", "role_name": "viewer"},
  {"principal_id": "trainee2", "principal_type": "User", "role_name": "viewer"},
  {"principal_id": "analyst-team", "principal_type": "Group", "role_name": "editor"},
  {"principal_id": "external-consultant", "principal_type": "User", "role_name": "viewer"}
]'
```

### Revoke Permissions

```bash
DATASET_RID="ri.foundry.main.dataset.customer-data"

# Revoke individual
pltr resource-role revoke $DATASET_RID john.doe User viewer

# Bulk revoke
pltr resource-role bulk-revoke $DATASET_RID '[
  {"principal_id": "old-employee", "principal_type": "User", "role_name": "editor"},
  {"principal_id": "deprecated-team", "principal_type": "Group", "role_name": "viewer"}
]'
```

### Check Available Roles

```bash
# List available roles for resource type
pltr resource-role available-roles ri.foundry.main.dataset.abc123
```

## Permission Audit Script

```bash
#!/bin/bash
# audit_permissions.sh

DATASET_RID="ri.foundry.main.dataset.customer-data"

echo "=== Permission Audit for $DATASET_RID ==="
echo ""

echo "Current permissions:"
pltr resource-role list $DATASET_RID --format table

echo ""
echo "Available roles:"
pltr resource-role available-roles $DATASET_RID --format table

echo ""
echo "Audit complete at $(date)"
```

## User and Group Management

### User Management

```bash
# List all users
pltr admin user list --format csv --output all_users.csv

# Search users
pltr admin user search "data scientist"

# Get user details
pltr admin user get john.doe@company.com

# Check user markings/permissions
pltr admin user markings john.doe@company.com

# Current user info
pltr admin user current
```

### Group Management

```bash
# List groups
pltr admin group list

# Create new group
pltr admin group create "Analytics Team" --description "Business analytics team"

# Get group details
pltr admin group get analytics-team

# Search groups
pltr admin group search "data"

# Delete group
pltr admin group delete old-team --confirm
```

## Resource Organization

### Search and Inspect Resources

```bash
# Search for resources
pltr resource search "sales" --resource-type dataset --format json --output sales.json

# Get details for each resource
for rid in $(cat sales.json | jq -r '.[].rid'); do
  pltr resource get "$rid" --format json
done
```

### Get Resource Metadata

```bash
# Get metadata for a resource
pltr resource get-metadata ri.foundry.main.dataset.sales-analytics --format json
```

## Security Audit

```bash
#!/bin/bash
# security_audit.sh

DATE=$(date +%Y%m%d)

echo "Starting security audit..."

# Export all users
pltr admin user list --format json --output "audit_users_${DATE}.json"

# Export all groups
pltr admin group list --format json --output "audit_groups_${DATE}.json"

# Check admin users
pltr admin user search "admin" --format csv --output "potential_admins_${DATE}.csv"

echo ""
echo "Audit files generated:"
echo "- audit_users_${DATE}.json"
echo "- audit_groups_${DATE}.json"
echo "- potential_admins_${DATE}.csv"
echo ""
echo "Completed at $(date)"
```

## Common Permission Patterns

### Read-Only Access for Analysts

```bash
DATASET="ri.foundry.main.dataset.production-data"

pltr resource-role grant $DATASET analyst-team Group viewer
pltr resource-role grant $DATASET junior-analyst User viewer
```

### Full Access for Data Engineers

```bash
DATASET="ri.foundry.main.dataset.etl-pipeline"

pltr resource-role grant $DATASET data-engineering Group owner
pltr resource-role grant $DATASET lead-engineer User owner
```

### Temporary Access for Contractors

```bash
DATASET="ri.foundry.main.dataset.project-data"

# Grant temporary access
pltr resource-role grant $DATASET contractor@external.com User viewer

# Document for later revocation
echo "contractor@external.com granted viewer access on $(date)" >> access_log.txt
```

## Best Practices

1. **Use groups over individuals**: Easier to manage at scale
2. **Apply least privilege**: Grant minimum required access
3. **Audit regularly**: Export and review permissions periodically
4. **Document access grants**: Keep records of who has access and why
5. **Use bulk operations**: More efficient for multiple changes
6. **Check available roles**: Understand role capabilities before granting


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "anjor",
  "slug": "pltr-cli",
  "displayName": "Palantir Foundry CLI",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769897597061,
    "commit": "https://github.com/clawdbot/skills/commit/8ff28cd550bd73a2daf452332e8bcf8526d8770a"
  },
  "history": []
}
```

