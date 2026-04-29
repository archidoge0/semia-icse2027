---
name: acli
description: "Reference guide for the Atlassian CLI (acli) - a command-line tool for interacting with Jira Cloud and Atlassian organization administration. Use this skill when the user wants to perform Jira operations (create/edit/search/transition work items, manage projects, boards, sprints, filters, dashboards), administer Atlassian organizations (manage users, authentication), or automate Atlassian workflows from the terminal. Covers all acli commands including: jira workitem (create, edit, search, assign, transition, comment, clone, link, archive), jira project (create, list, update, archive), jira board/sprint, jira filter/dashboard, admin user management, and rovodev (Rovo Dev AI agent). Requires an authenticated acli binary already installed on the system."
required_tools:
  - acli
env_vars:
  - name: API_TOKEN
    description: "Atlassian API token for non-interactive Jira authentication (optional — only needed for CI/automation, not for interactive OAuth login)"
    required: false
  - name: API_KEY
    description: "Atlassian Admin API key for organization administration commands (optional — only needed for admin commands)"
    required: false
---

# Atlassian CLI (acli) Reference

## Prerequisites

This skill requires `acli` to be installed and authenticated. The binary is NOT bundled with this skill.

If acli is not installed, guide the user to: https://developer.atlassian.com/cloud/acli/guides/install-acli/

Verify availability:
```bash
acli --help
```

## Authentication

Check auth status before running commands:
```bash
acli jira auth status
acli admin auth status
```

If not authenticated, there are three methods:

**OAuth (interactive, recommended for users):**
```bash
acli jira auth login --web
```

**API Token (non-interactive, recommended for CI/automation):**
```bash
echo "$API_TOKEN" | acli jira auth login --site "mysite.atlassian.net" --email "user@atlassian.com" --token
```

**Admin API Key (for admin commands only):**
```bash
echo "$API_KEY" | acli admin auth login --email "admin@atlassian.com" --token
```

Switch between accounts:
```bash
acli jira auth switch --site mysite.atlassian.net --email user@atlassian.com
acli admin auth switch --org myorgname
```

## Security

### Secret Handling
- **Never hardcode tokens or API keys in commands.** Always use environment variables (`$API_TOKEN`, `$API_KEY`) or file-based input (`< token.txt`).
- **Never log, echo, or display tokens** in output. Avoid piping secrets through intermediate files that persist on disk.
- **Prefer OAuth (`--web`) for interactive use.** Only use token-based auth for CI/automation where OAuth is not feasible.
- **Do not store tokens in shell history.** If using `echo "$API_TOKEN" | acli ...`, ensure the variable is set in the environment rather than inlined as a literal value.

### Destructive Operations
The following commands are **destructive or irreversible** — always confirm with the user before executing:
- `acli jira workitem delete` — permanently deletes work items
- `acli jira project delete` — permanently deletes a project and all its work items
- `acli admin user delete` — deletes managed user accounts
- `acli admin user deactivate` — deactivates user accounts
- `acli jira field delete` — moves custom fields to trash

These commands are **impactful but reversible**:
- `acli jira workitem archive` / `unarchive`
- `acli jira project archive` / `restore`
- `acli admin user cancel-delete` — cancels pending deletion
- `acli jira field cancel-delete` — restores field from trash

**Agent safety rules:**
1. Never run destructive commands without explicit user confirmation, even if `--yes` is available.
2. When bulk-targeting via `--jql` or `--filter`, first run a search with the same query to show the user what will be affected.
3. Prefer `--json` output to verify targets before applying destructive changes.
4. Do not combine `--yes` with destructive bulk operations unless the user explicitly requests unattended execution.

## Command Structure

```
acli <command> [<subcommand> ...] {MANDATORY FLAGS} [OPTIONAL FLAGS]
```

Four top-level command groups:
- `acli jira` - Jira Cloud operations (workitems, projects, boards, sprints, filters, dashboards, fields)
- `acli admin` - Organization administration (user management, auth)
- `acli rovodev` - Rovo Dev AI coding agent (Beta)
- `acli feedback` - Submit feedback/bug reports

## Common Patterns

### Output Formats
Most list/search commands support: `--json`, `--csv`, and default table output.

### Bulk Operations
Target multiple items via:
- `--key "KEY-1,KEY-2,KEY-3"` - comma-separated keys
- `--jql "project = TEAM AND status = 'To Do'"` - JQL query
- `--filter 10001` - saved filter ID
- `--from-file "items.txt"` - file with keys/IDs (comma/whitespace/newline separated)

Use `--ignore-errors` to continue past failures in bulk operations.
Use `--yes` / `-y` to skip confirmation prompts (useful for automation).

### Pagination
- `--limit N` - max items to return (defaults vary: 30-50)
- `--paginate` - fetch all pages automatically (overrides --limit)

### JSON Templates
Many create/edit commands support `--generate-json` to produce a template, and `--from-json` to consume it:
```bash
acli jira workitem create --generate-json > template.json
# edit template.json
acli jira workitem create --from-json template.json
```

## Quick Reference: Most Common Operations

### Work Items
```bash
# Create
acli jira workitem create --summary "Fix login bug" --project "TEAM" --type "Bug"
acli jira workitem create --summary "New feature" --project "TEAM" --type "Story" --assignee "@me" --label "frontend,p1"

# Search
acli jira workitem search --jql "project = TEAM AND assignee = currentUser()" --json
acli jira workitem search --jql "project = TEAM AND status = 'In Progress'" --fields "key,summary,assignee" --csv

# View
acli jira workitem view KEY-123
acli jira workitem view KEY-123 --json --fields "*all"

# Edit
acli jira workitem edit --key "KEY-123" --summary "Updated title" --assignee "user@atlassian.com"

# Transition
acli jira workitem transition --key "KEY-123" --status "Done"
acli jira workitem transition --jql "project = TEAM AND sprint in openSprints()" --status "In Progress"

# Assign
acli jira workitem assign --key "KEY-123" --assignee "@me"

# Comment
acli jira workitem comment create --key "KEY-123" --body "Work completed"

# Bulk create
acli jira workitem create-bulk --from-csv issues.csv
```

### Projects
```bash
acli jira project list --paginate --json
acli jira project view --key "TEAM" --json
acli jira project create --from-project "TEAM" --key "NEW" --name "New Project"
```

### Boards & Sprints
```bash
acli jira board search --project "TEAM"
acli jira board list-sprints --id 123 --state active
acli jira sprint list-workitems --sprint 1 --board 6
```

## Detailed Command Reference

For complete flag details, parameters, and examples for every command:

- **Jira work item commands** (create, edit, search, assign, transition, comment, clone, link, archive, attachment, watcher): See [references/jira-workitem-commands.md](references/jira-workitem-commands.md)
- **All other commands** (jira project/board/sprint/filter/dashboard/field, admin, rovodev, feedback): See [references/other-commands.md](references/other-commands.md)

## [Additional Markdown]

### references/jira-workitem-commands.md

# Jira Work Item Commands Reference

## Table of Contents
- [workitem create](#workitem-create)
- [workitem create-bulk](#workitem-create-bulk)
- [workitem edit](#workitem-edit)
- [workitem view](#workitem-view)
- [workitem search](#workitem-search)
- [workitem assign](#workitem-assign)
- [workitem transition](#workitem-transition)
- [workitem delete](#workitem-delete)
- [workitem clone](#workitem-clone)
- [workitem archive](#workitem-archive)
- [workitem unarchive](#workitem-unarchive)
- [workitem comment create](#workitem-comment-create)
- [workitem comment update](#workitem-comment-update)
- [workitem comment delete](#workitem-comment-delete)
- [workitem comment list](#workitem-comment-list)
- [workitem comment visibility](#workitem-comment-visibility)
- [workitem link create](#workitem-link-create)
- [workitem link delete](#workitem-link-delete)
- [workitem link list](#workitem-link-list)
- [workitem link type](#workitem-link-type)
- [workitem attachment list](#workitem-attachment-list)
- [workitem attachment delete](#workitem-attachment-delete)
- [workitem watcher remove](#workitem-watcher-remove)

---

## workitem create

Create a Jira work item.

```
acli jira workitem create [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--summary` | `-s` | string | Work item summary/title |
| `--project` | `-p` | string | Project key |
| `--type` | `-t` | string | Type: Epic, Story, Task, Bug, Subtask |
| `--assignee` | `-a` | string | Email, account ID, `@me`, or `default` |
| `--description` | `-d` | string | Plain text or ADF description |
| `--description-file` | | string | Read description from file |
| `--label` | `-l` | strings | Comma-separated labels |
| `--parent` | | string | Parent work item ID |
| `--from-json` | | string | Read from JSON file |
| `--from-file` | `-f` | string | Read summary/description from file |
| `--generate-json` | | | Generate JSON template |
| `--editor` | `-e` | | Open text editor for summary/description |
| `--json` | | | JSON output |

Examples:
```bash
acli jira workitem create --summary "New Task" --project "TEAM" --type "Task"
acli jira workitem create --summary "Bug report" --project "PROJ" --type "Bug" --assignee "user@atlassian.com" --label "bug,cli"
acli jira workitem create --from-json "workitem.json"
acli jira workitem create --generate-json
```

---

## workitem create-bulk

Bulk create Jira issues from structured data.

```
acli jira workitem create-bulk [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--from-csv` | string | CSV file (columns: summary, projectKey, issueType, description, label, parentIssueId, assignee) |
| `--from-json` | string | JSON file with array of issue objects |
| `--generate-json` | | Output example JSON structure |
| `--ignore-errors` | | Continue past failures |
| `--yes` | | Skip confirmation |

Examples:
```bash
acli jira workitem create-bulk --from-json issues.json
acli jira workitem create-bulk --from-csv issues.csv
acli jira workitem create-bulk --generate-json
```

---

## workitem edit

Modify one or multiple Jira work items.

```
acli jira workitem edit [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | `-k` | string | Comma-separated work item keys |
| `--jql` | | string | JQL query selecting work items |
| `--filter` | | string | Filter ID |
| `--summary` | `-s` | string | New title |
| `--description` | `-d` | string | New description (plain text or ADF) |
| `--description-file` | | string | Read description from file |
| `--assignee` | `-a` | string | Email, account ID, `@me`, or `default` |
| `--remove-assignee` | | | Unassign |
| `--type` | `-t` | string | Change work item type |
| `--labels` | `-l` | string | Modify labels |
| `--remove-labels` | | string | Remove specified labels |
| `--from-json` | | string | Load from JSON file |
| `--generate-json` | | | Create JSON template |
| `--ignore-errors` | | | Continue despite errors |
| `--json` | | | JSON output |
| `--yes` | `-y` | | Skip confirmation |

Examples:
```bash
acli jira workitem edit --key "KEY-1,KEY-2" --summary "New Summary"
acli jira workitem edit --jql "project = TEAM" --assignee "user@atlassian.com"
acli jira workitem edit --filter 10001 --description "Updated description" --yes
acli jira workitem edit --from-json "workitem.json"
```

---

## workitem view

View work item details.

```
acli jira workitem view [key] [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--fields` | `-f` | string | Fields to return. Supports `*all`, `*navigable`, minus prefix to exclude. Default: `key,issuetype,summary,status,assignee,description` |
| `--json` | | | JSON output |
| `--web` | `-w` | | Open in browser |

Examples:
```bash
acli jira workitem view KEY-123
acli jira workitem view KEY-123 --json
acli jira workitem view KEY-123 --fields "summary,comment"
acli jira workitem view KEY-123 --fields "*all" --json
acli jira workitem view KEY-123 --web
```

---

## workitem search

Search for work items using JQL.

```
acli jira workitem search [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--jql` | `-j` | string | JQL query |
| `--filter` | | string | Saved filter ID |
| `--fields` | `-f` | string | Comma-separated fields. Default: `issuetype,key,assignee,priority,status,summary` |
| `--limit` | `-l` | int | Max results |
| `--paginate` | | | Fetch all pages |
| `--count` | | | Return count only |
| `--json` | | | JSON output |
| `--csv` | | | CSV output |
| `--web` | `-w` | | Open in browser |

Examples:
```bash
acli jira workitem search --jql "project = TEAM" --paginate
acli jira workitem search --jql "project = TEAM AND status = 'In Progress'" --json
acli jira workitem search --jql "assignee = currentUser()" --fields "key,summary,status" --csv
acli jira workitem search --jql "project = TEAM" --count
acli jira workitem search --filter 10001
```

---

## workitem assign

Assign work items to users.

```
acli jira workitem assign [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | `-k` | string | Comma-separated keys |
| `--jql` | | string | JQL query |
| `--filter` | | string | Filter ID |
| `--from-file` | `-f` | string | Read keys from file |
| `--assignee` | `-a` | string | Email, account ID, `@me`, or `default` |
| `--remove-assignee` | | | Remove assignee |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |
| `--yes` | `-y` | | Skip confirmation |

Examples:
```bash
acli jira workitem assign --key "KEY-1" --assignee "@me"
acli jira workitem assign --jql "project = TEAM" --assignee "user@atlassian.com"
acli jira workitem assign --key "KEY-1" --remove-assignee
```

---

## workitem transition

Transition work items to another status.

```
acli jira workitem transition [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | `-k` | string | Comma-separated keys |
| `--jql` | | string | JQL query |
| `--filter` | | string | Filter ID |
| `--status` | `-s` | string | Target status name |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |
| `--yes` | `-y` | | Skip confirmation |

Examples:
```bash
acli jira workitem transition --key "KEY-1,KEY-2" --status "Done"
acli jira workitem transition --jql "project = TEAM" --status "In Progress"
acli jira workitem transition --filter 10001 --status "To Do" --yes
```

---

## workitem delete

> **DESTRUCTIVE: This permanently deletes work items. Always confirm with the user before executing. For bulk operations via `--jql` or `--filter`, first run a search to show what will be affected.**

Delete work items.

```
acli jira workitem delete [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | `-k` | string | Comma-separated keys |
| `--jql` | | string | JQL query |
| `--filter` | | string | Filter ID |
| `--from-file` | `-f` | string | Read keys from file |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |
| `--yes` | `-y` | | Skip confirmation |

Examples:
```bash
acli jira workitem delete --key "KEY-1,KEY-2"
acli jira workitem delete --jql "project = TEAM AND status = Done" --yes
```

---

## workitem clone

Clone work items within the same project or across projects/sites.

```
acli jira workitem clone [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | `-k` | string | Comma-separated keys to clone |
| `--jql` | | string | JQL query |
| `--filter` | | string | Filter ID |
| `--from-file` | `-f` | string | Read keys from file |
| `--to-project` | | string | Target project key |
| `--to-site` | | string | Target site (defaults to current) |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |
| `--yes` | `-y` | | Skip confirmation |

Example:
```bash
acli jira workitem clone --key "KEY-1,KEY-2" --to-project "TEAM"
```

---

## workitem archive

Archive work items (read-only, not deleted).

```
acli jira workitem archive [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | `-k` | string | Comma-separated keys |
| `--jql` | | string | JQL query |
| `--filter` | | string | Filter ID |
| `--from-file` | `-f` | string | Read keys from file |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |
| `--yes` | `-y` | | Skip confirmation |

Examples:
```bash
acli jira workitem archive --key "KEY-1,KEY-2"
acli jira workitem archive --jql "project = TEAM AND status = Done" --yes
```

---

## workitem unarchive

Restore archived work items.

```
acli jira workitem unarchive [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | `-k` | string | Comma-separated keys |
| `--from-file` | `-f` | string | Read keys from file |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |
| `--yes` | `-y` | | Skip confirmation |

---

## workitem comment create

Add a comment to work items.

```
acli jira workitem comment create [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | `-k` | string | Comma-separated keys |
| `--jql` | | string | JQL query |
| `--filter` | | string | Filter ID |
| `--body` | `-b` | string | Comment text (plain text or ADF) |
| `--body-file` | `-F` | string | Read comment from file |
| `--editor` | | | Open text editor |
| `--edit-last` | `-e` | | Modify the most recent comment by same author |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |

Examples:
```bash
acli jira workitem comment create --key "KEY-1" --body "This is a comment"
acli jira workitem comment create --jql "project = TEAM" --body-file "comment.txt"
acli jira workitem comment create --key "KEY-1" --editor
```

---

## workitem comment update

Update an existing comment.

```
acli jira workitem comment update [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | | string | Work item key |
| `--id` | | string | Comment ID |
| `--body` | `-b` | string | New comment text |
| `--body-file` | `-F` | string | Read body from file |
| `--body-adf` | | string | Body in ADF format (JSON file) |
| `--notify` | | | Notify users about the change |
| `--visibility-group` | | string | Restrict visibility to group |
| `--visibility-role` | | string | Restrict visibility to role |

Examples:
```bash
acli jira workitem comment update --key TEST-123 --id 10001 --body "Updated text"
acli jira workitem comment update --key TEST-123 --id 10001 --body "Internal" --visibility-role "Administrators"
```

---

## workitem comment delete

Delete a comment from a work item.

```
acli jira workitem comment delete [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--key` | string | Work item key |
| `--id` | string | Comment ID |

Example:
```bash
acli jira workitem comment delete --key TEST-1 --id 10023
```

---

## workitem comment list

List comments on a work item.

```
acli jira workitem comment list [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--key` | string | Work item key (required) |
| `--limit` | int | Max comments per page (default: 50) |
| `--order` | string | Sort: `created`, `updated`, `+created`, `-created` (default: `+created`) |
| `--paginate` | | Fetch all pages |
| `--json` | | JSON output |

Example:
```bash
acli jira workitem comment list --key TEST-123 --json
```

---

## workitem comment visibility

Get available visibility options for comments.

```
acli jira workitem comment visibility [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--role` | | List project roles |
| `--group` | | List available groups |
| `--project` | string | Project key (required with `--role`) |

Examples:
```bash
acli jira workitem comment visibility --role --project PROJ-123
acli jira workitem comment visibility --group
```

---

## workitem link create

Create links between work items.

```
acli jira workitem link create [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--out` | string | Outward work item ID |
| `--in` | string | Inward work item ID |
| `--type` | string | Link type (e.g., `Blocks`, `Cloners`, `Duplicate`) |
| `--from-json` | string | Read link mapping from JSON file |
| `--from-csv` | string | CSV with outward IDs, inward IDs, and link type |
| `--generate-json` | | Show example JSON structure |
| `--ignore-errors` | | Continue past failures |
| `--yes` | | Skip confirmation |

Examples:
```bash
acli jira workitem link create --out KEY-123 --in KEY-456 --type Blocks
acli jira workitem link create --from-json links.json
```

---

## workitem link delete

Delete links between work items.

```
acli jira workitem link delete [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--id` | string | Link ID(s) to delete |
| `--from-json` | string | Read link IDs from JSON |
| `--from-csv` | string | Read link IDs from CSV |
| `--ignore-errors` | | Continue past failures |
| `--yes` | | Skip confirmation |

---

## workitem link list

List all links of a work item.

```
acli jira workitem link list [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--key` | string | Work item key |
| `--json` | | JSON output |

---

## workitem link type

Get available link types.

```
acli jira workitem link type [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--json` | | JSON output |

---

## workitem attachment list

List attachments on a work item.

```
acli jira workitem attachment list [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--key` | string | Work item key |
| `--json` | | JSON output |

---

## workitem attachment delete

> **DESTRUCTIVE: This permanently deletes an attachment. Confirm with the user before executing.**

Delete an attachment.

```
acli jira workitem attachment delete [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--id` | string | Attachment ID |

---

## workitem watcher remove

Remove a watcher from an issue.

```
acli jira workitem watcher remove [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--key` | string | Issue key |
| `--user` | string | Account ID of user to remove |

Example:
```bash
acli jira workitem watcher remove --key TEST-1 --user 5b10ac8d82e05b22cc7d4ef5
```

### references/other-commands.md

# acli Commands Reference (Non-Workitem)

## Table of Contents
- [Jira Project Commands](#jira-project-commands)
- [Jira Board Commands](#jira-board-commands)
- [Jira Sprint Commands](#jira-sprint-commands)
- [Jira Filter Commands](#jira-filter-commands)
- [Jira Dashboard Commands](#jira-dashboard-commands)
- [Jira Field Commands](#jira-field-commands)
- [Admin Auth Commands](#admin-auth-commands)
- [Admin User Commands](#admin-user-commands)
- [Rovodev Commands](#rovodev-commands)
- [Feedback Command](#feedback-command)

---

## Jira Project Commands

### jira project list

List projects visible to the user.

```
acli jira project list [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--limit` | `-l` | int | Max projects (default: 30) |
| `--paginate` | | | Fetch all pages |
| `--recent` | | | Return up to 20 recently-viewed projects |
| `--json` | | | JSON output |

Examples:
```bash
acli jira project list --recent
acli jira project list --paginate --json
acli jira project list --limit 50
```

### jira project view

View project details.

```
acli jira project view [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--key` | | string | Project key |
| `--json` | `-j` | | JSON output |

Examples:
```bash
acli jira project view --key "TEAM"
acli jira project view --key "TEAM" --json
```

### jira project create

Create a Jira project.

```
acli jira project create [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--name` | `-n` | string | Project name |
| `--key` | `-k` | string | Project key |
| `--from-project` | `-f` | string | Clone from existing project (company-managed only) |
| `--description` | `-d` | string | Description |
| `--lead-email` | `-l` | string | Lead user email |
| `--url` | `-u` | string | Project URL |
| `--from-json` | `-j` | string | Read from JSON file |
| `--generate-json` | `-g` | | Generate JSON template |

Examples:
```bash
acli jira project create --from-project "TEAM" --key "NEW" --name "New Project"
acli jira project create --from-project "TEAM" --key "NEW" --name "New Project" --description "desc" --lead-email "user@atlassian.com"
acli jira project create --generate-json
acli jira project create --from-json "project.json"
```

### jira project update

Modify a project's properties.

```
acli jira project update [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--project-key` | `-p` | string | Key of project to update |
| `--key` | `-k` | string | New project key |
| `--name` | `-n` | string | New name |
| `--description` | `-d` | string | New description |
| `--lead-email` | `-l` | string | New lead email |
| `--url` | `-u` | string | New URL |
| `--from-json` | `-j` | string | Read from JSON file |
| `--generate-json` | `-g` | | Generate JSON template |

Examples:
```bash
acli jira project update --project-key "TEAM1" --key "TEAM" --name "New Name"
acli jira project update --project-key "TEAM1" --from-json "project.json"
```

### jira project delete

> **DESTRUCTIVE: This permanently deletes a project and all its work items. Always confirm with the user before executing.**

Delete a project.

```
acli jira project delete [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--key` | string | Project key |

### jira project archive

Archive a project.

```
acli jira project archive [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--key` | string | Project key |

### jira project restore

Restore an archived project.

```
acli jira project restore [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--key` | string | Project key |

---

## Jira Board Commands

### jira board search

Search boards.

```
acli jira board search [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--name` | string | Filter by board name (partial match) |
| `--project` | string | Filter by project key |
| `--type` | string | Filter by type: `scrum`, `kanban`, `simple` |
| `--filter` | string | Filter by filter ID |
| `--orderBy` | string | Order: `name`, `-name`, `+name` |
| `--limit` | int | Max results (default: 50) |
| `--paginate` | | Fetch all pages |
| `--private` | | Include private boards |
| `--json` | | JSON output |
| `--csv` | | CSV output |

Examples:
```bash
acli jira board search --project "TEAM"
acli jira board search --type scrum --json
acli jira board search --name "Sprint" --paginate
```

### jira board list-sprints

List sprints for a board.

```
acli jira board list-sprints [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--id` | string | Board ID (required) |
| `--state` | string | Filter: `future`, `active`, `closed` (comma-separated) |
| `--limit` | int | Max sprints (default: 50) |
| `--paginate` | | Fetch all pages |
| `--json` | | JSON output |
| `--csv` | | CSV output |

Examples:
```bash
acli jira board list-sprints --id 123
acli jira board list-sprints --id 123 --state active,closed
acli jira board list-sprints --id 123 --json
```

---

## Jira Sprint Commands

### jira sprint list-workitems

List work items in a sprint.

```
acli jira sprint list-workitems [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--sprint` | int | Sprint ID (required) |
| `--board` | int | Board ID (required) |
| `--fields` | string | Comma-separated fields (default: `key,issuetype,summary,assignee,priority,status`) |
| `--jql` | string | JQL filter for sprint items |
| `--limit` | int | Max issues per page (default: 50) |
| `--paginate` | | Fetch all pages |
| `--json` | | JSON output |
| `--csv` | | CSV output |

Example:
```bash
acli jira sprint list-workitems --sprint 1 --board 6
```

---

## Jira Filter Commands

### jira filter list

List owned or favourite filters.

```
acli jira filter list [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--my` | | Filters owned by current user |
| `--favourite` | | Favourite filters |
| `--json` | | JSON output |

Examples:
```bash
acli jira filter list --my
acli jira filter list --favourite --json
```

### jira filter search

Search filters.

```
acli jira filter search [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--name` | `-n` | string | Partial name match (case-insensitive) |
| `--owner` | `-e` | string | Filter by owner email |
| `--limit` | `-l` | int | Max results (default: 30) |
| `--paginate` | | | Fetch all pages |
| `--json` | | | JSON output |
| `--csv` | | | CSV output |

Examples:
```bash
acli jira filter search --owner user@atlassian.com --name "report"
acli jira filter search --paginate --csv
```

### jira filter add-favourite

Add a filter as favourite.

```
acli jira filter add-favourite [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--filterId` | string | Filter ID |

### jira filter change-owner

Reassign filter ownership.

```
acli jira filter change-owner [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--id` | | string | Comma-separated filter IDs |
| `--owner` | | string | New owner email |
| `--from-file` | `-f` | string | Read filter IDs from file |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |

Example:
```bash
acli jira filter change-owner --id 123,456 --owner anna@company.com
```

---

## Jira Dashboard Commands

### jira dashboard search

Search dashboards.

```
acli jira dashboard search [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--name` | `-n` | string | Partial name match (case-insensitive) |
| `--owner` | `-e` | string | Filter by owner email |
| `--limit` | `-l` | int | Max results (default: 30) |
| `--paginate` | | | Fetch all pages |
| `--json` | | | JSON output |
| `--csv` | | | CSV output |

Examples:
```bash
acli jira dashboard search
acli jira dashboard search --owner user@atlassian.com --name "report"
acli jira dashboard search --paginate --csv
```

---

## Jira Field Commands

### jira field create

Create a custom field.

```
acli jira field create [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--name` | string | Field name |
| `--type` | string | Field type (e.g., `com.atlassian.jira.plugin.system.customfieldtypes:textfield`) |
| `--description` | string | Field description |
| `--searcherKey` | string | Searcher key |
| `--json` | | JSON output |

Examples:
```bash
acli jira field create --name "Customer Name" --type "com.atlassian.jira.plugin.system.customfieldtypes:textfield"
acli jira field create --name "Priority Level" --type "com.atlassian.jira.plugin.system.customfieldtypes:select" --searcherKey "com.atlassian.jira.plugin.system.customfieldtypes:multiselectsearcher"
```

### jira field delete

> **CAUTION: This moves a custom field to trash. Use `jira field cancel-delete` to restore if needed. Confirm with the user before executing.**

Move a custom field to trash.

```
acli jira field delete [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--id` | string | Custom field ID (e.g., `customfield_12345`) |

### jira field cancel-delete

Restore a field from trash.

```
acli jira field cancel-delete [flags]
```

| Flag | Type | Description |
|------|------|-------------|
| `--id` | string | Custom field ID |

---

## Admin Auth Commands

### admin auth login

Authenticate for admin tasks (requires organization API key).

```
acli admin auth login [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--email` | `-e` | string | Admin email (required) |
| `--token` | | | Read API key from stdin |

Examples:
```bash
acli admin auth login --email admin@atlassian.com --token < token.txt
echo "$API_KEY" | acli admin auth login --email admin@atlassian.com --token
```

> **Note:** Never hardcode API keys in commands. Always use environment variables or file-based input. Prefer `< token.txt` over `echo` to avoid shell history exposure.

### admin auth logout

Log out of admin account.

```
acli admin auth logout
```

### admin auth status

Show admin account status.

```
acli admin auth status
```

### admin auth switch

Switch admin accounts.

```
acli admin auth switch [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--org` | `-o` | string | Organization name |

---

## Admin User Commands

All admin user commands share these common flags for targeting users:

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--email` | `-e` | string | Comma-separated emails |
| `--id` | | string | Comma-separated account IDs |
| `--from-file` | `-f` | string | Read emails/IDs from file |
| `--ignore-errors` | | | Continue past failures |
| `--json` | | | JSON output |

### admin user activate

Activate users.

```
acli admin user activate [flags]
```

Examples:
```bash
acli admin user activate --email john@example.com,anna@example.com
acli admin user activate --id abcd,123
acli admin user activate --from-file users.txt
```

### admin user deactivate

> **CAUTION: This deactivates user accounts, revoking their access. Use `admin user activate` to reverse. Confirm with the user before executing.**

Deactivate users.

```
acli admin user deactivate [flags]
```

### admin user delete

> **DESTRUCTIVE: This deletes managed user accounts. Use `admin user cancel-delete` to cancel pending deletions. Always confirm with the user before executing.**

Delete managed accounts.

```
acli admin user delete [flags]
```

### admin user cancel-delete

Cancel pending account deletion.

```
acli admin user cancel-delete [flags]
```

---

## Rovodev Commands

Rovo Dev is Atlassian's AI coding agent (Beta).

### rovodev auth login

Authenticate for Rovo Dev.

```
acli rovodev auth login [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--email` | `-e` | string | User email |
| `--token` | | | Read token from stdin |

Examples:
```bash
acli rovodev auth login
acli rovodev auth login --email "user@atlassian.com" --token < token.txt
```

### rovodev auth logout

```
acli rovodev auth logout
```

### rovodev auth status

```
acli rovodev auth status
```

---

## Feedback Command

Submit feedback or report issues.

```
acli feedback [flags]
```

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--summary` | `-s` | string | Summary |
| `--details` | `-d` | string | Details |
| `--email` | `-e` | string | Email for response |
| `--attachments` | `-a` | string | Files to attach |
| `--time` | `-t` | string | When problem occurred (e.g., `1h`, `15m`) |

Example:
```bash
acli feedback --summary "Issue with auth" --details "Token expired unexpectedly" --email "user@atlassian.com"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "peetzweg",
  "slug": "atlassian-cli",
  "displayName": "Atlassian aCLI Reference Skill for Jira and Confluence",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771240756327,
    "commit": "https://github.com/openclaw/skills/commit/4aa341744d21b419567458e63e966aeb13cf79b8"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770990979366,
      "commit": "https://github.com/openclaw/skills/commit/fc547024e1070ce140a65ad364df1ea07774e8ad"
    }
  ]
}
```

