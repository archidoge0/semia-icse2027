---
name: Nimrobo
description: Use the Nimrobo CLI for voice screening and matching network operations.
---

# Nimrobo CLI Skill

This skill enables you to use the Nimrobo CLI for voice screening and matching network operations.

## Overview

Nimrobo CLI provides two command platforms:

1. **Voice Commands** (`nimrobo voice`) - Voice-first AI platform for running interviews, screening, and diagnostic conversations via shareable voice-links
2. **Net Commands** (`nimrobo net`) - Matching network for organizations, job posts, applications, and messaging

Both platforms share the same authentication system.

## Key Concepts

### Input Methods

Commands support multiple input methods (in priority order):
1. **CLI Flags** - Direct options like `--name "Value"`
2. **JSON Files** - Use `-f ./data.json` for complex inputs
3. **Stdin** - Use `--stdin` to pipe JSON input
4. **Interactive Mode** - Prompts when flags aren't provided

### Context System (Net Commands)

Net commands support a context system to avoid repeating IDs:

```bash
# Set context
nimrobo net orgs use org_abc123
nimrobo net posts use post_xyz789

# Use "current" to reference stored context
nimrobo net orgs get current
nimrobo net posts applications current

# View/clear context
nimrobo net context show
nimrobo net context clear
```

### Pagination

List commands support `--limit` and `--skip` for pagination:

```bash
nimrobo net posts list --limit 20 --skip 40  # Page 3
```

### JSON Output

Add `--json` to any command for machine-readable output:

```bash
nimrobo net posts list --json
```

## Documentation Files

This skill includes the following documentation files for detailed reference:

| File | Description |
|------|-------------|
| `installation.md` | **Start Here**: Installation, login, and onboarding steps |
| `commands.md` | Quick reference table of all commands |
| `voice-commands.md` | Detailed Voice platform commands with examples |
| `net-commands.md` | Detailed Net platform commands with examples |
| `workflow.md` | Common workflow patterns and examples |

## Common Workflows

### Voice: Run an Interview

```bash
# Create project and generate interview links
nimrobo voice projects create -f interview.json
nimrobo voice projects use proj_abc123
nimrobo voice links create -p default -l "Alice,Bob,Charlie" -e 1_week

# After interviews, get results
nimrobo voice sessions evaluation sess_xyz -t project -p default
nimrobo voice sessions transcript sess_xyz -t project -p default --json
```

### Net: Post a Job

```bash
# Create org and post
nimrobo net orgs create --name "Acme Corp" --use
nimrobo net posts create --title "Senior Engineer" --short-content "Join our team!" --expires "2024-06-01" --org current --use

# Review applications
nimrobo net posts applications current --status pending
nimrobo net applications accept app_123
```

### Net: Apply for Jobs

```bash
# Search and apply
nimrobo net posts list --query "engineer" --filter '{"remote": "remote", "salary_min": 100000}'
nimrobo net posts apply post_xyz --note "I'm excited about this role..."

# Track applications
nimrobo net my applications --status pending
```

## Tips for Automation

1. **Use `--json` flag** for parsing output programmatically
2. **Set context** with `use` commands to avoid repeating IDs
3. **Use JSON files** (`-f`) for complex create/update operations
4. **Check `my summary`** for a quick overview of pending actions
5. **Batch operations** are available for applications (`batch-action`)

## Exit Codes

| Code | Description |
|------|-------------|
| 0 | Success |
| 1 | Error |

## Getting Help

See [installation.md](installation.md) for setup instructions.

```bash
nimrobo --help              # List all commands
nimrobo voice --help        # Voice platform help
nimrobo net --help          # Net platform help
nimrobo <command> --help    # Help for specific command
```

# Onboard (set up profile and org from JSON). run only if the user says to onboard. and follow the instructions as per the response and ask user questions to fill onboarding.
nimrobo onboard

## [Additional Markdown]

### commands.md

# Nimrobo CLI - Command Reference

Quick reference for all Nimrobo CLI commands. Both namespaces share authentication.

---

## Voice Commands (Voice Screening Platform)

### Auth & User
| # | Command | Description |
|---|---------|-------------|
| 1 | `nimrobo login` | Login with API key |
| 2 | `nimrobo logout` | Logout from CLI |
| 3 | `nimrobo status` | Show login status |
| 4 | `nimrobo voice user profile` | Get current user profile |

### Projects
| # | Command | Description |
|---|---------|-------------|
| 5 | `nimrobo voice projects list` | List all projects |
| 6 | `nimrobo voice projects get <projectId>` | Get project details |
| 7 | `nimrobo voice projects create` | Create new project |
| 8 | `nimrobo voice projects update <projectId>` | Update project |
| 9 | `nimrobo voice projects use [projectId]` | Set/view default project |

### Links
| # | Command | Description |
|---|---------|-------------|
| 10 | `nimrobo voice links list` | List voice links |
| 11 | `nimrobo voice links create` | Create voice link(s) |
| 12 | `nimrobo voice links cancel <linkId>` | Cancel project link |
| 13 | `nimrobo voice links update <linkId>` | Update instant link |

### Sessions
| # | Command | Description |
|---|---------|-------------|
| 14 | `nimrobo voice sessions status <sessionId>` | Get session status |
| 15 | `nimrobo voice sessions transcript <sessionId>` | Get transcript |
| 16 | `nimrobo voice sessions audio <sessionId>` | Download audio URL |
| 17 | `nimrobo voice sessions evaluation <sessionId>` | Get evaluation |
| 18 | `nimrobo voice sessions summary <sessionId>` | Get/generate summary |
| 19 | `nimrobo voice sessions summary:regenerate <sessionId>` | Regenerate summary |

---

## Net Commands (Matching Network)

### My Profile & Data
| # | Command | Description |
|---|---------|-------------|
| 1 | `nimrobo net my profile` | Get current user profile |
| 2 | `nimrobo net my update` | Update profile |
| 3 | `nimrobo net my orgs` | List my organizations |
| 4 | `nimrobo net my posts` | List posts I created |
| 5 | `nimrobo net my applications` | List my applications |
| 6 | `nimrobo net my invites` | List received org invites |
| 7 | `nimrobo net my join-requests` | List my join requests |
| 8 | `nimrobo net my summary` | Get activity summary |

### Users
| # | Command | Description |
|---|---------|-------------|
| 9 | `nimrobo net users get <userId>` | Get user by ID |
| 10 | `nimrobo net users search` | Search users |
| 11 | `nimrobo net users use <userId>` | Set user context |

### Organizations
| # | Command | Description |
|---|---------|-------------|
| 12 | `nimrobo net orgs create` | Create organization |
| 13 | `nimrobo net orgs list` | List organizations |
| 14 | `nimrobo net orgs get [orgId]` | Get organization |
| 15 | `nimrobo net orgs update [orgId]` | Update organization |
| 16 | `nimrobo net orgs delete [orgId]` | Delete organization |
| 17 | `nimrobo net orgs posts [orgId]` | List org posts |
| 18 | `nimrobo net orgs leave [orgId]` | Leave organization |
| 19 | `nimrobo net orgs use <orgId>` | Set org context |
| 20 | `nimrobo net orgs join [orgId]` | Request to join |
| 21 | `nimrobo net orgs accept-invite <inviteId>` | Accept invite |
| 22 | `nimrobo net orgs decline-invite <inviteId>` | Decline invite |
| 23 | `nimrobo net orgs cancel-join-request <requestId>` | Cancel request |

### Organization Management
| # | Command | Description |
|---|---------|-------------|
| 24 | `nimrobo net orgs manage members [orgId]` | List members |
| 25 | `nimrobo net orgs manage remove-member [orgId] <userId>` | Remove member |
| 26 | `nimrobo net orgs manage update-role [orgId] <userId>` | Update role |
| 27 | `nimrobo net orgs manage invite [orgId]` | Send invite |
| 28 | `nimrobo net orgs manage invites [orgId]` | List pending invites |
| 29 | `nimrobo net orgs manage cancel-invite [orgId] <inviteId>` | Cancel invite |
| 30 | `nimrobo net orgs manage join-requests [orgId]` | List join requests |
| 31 | `nimrobo net orgs manage approve-request <requestId>` | Approve request |
| 32 | `nimrobo net orgs manage reject-request <requestId>` | Reject request |

### Posts
| # | Command | Description |
|---|---------|-------------|
| 33 | `nimrobo net posts create` | Create post |
| 34 | `nimrobo net posts list` | List/search posts |
| 35 | `nimrobo net posts get [postId]` | Get post details |
| 36 | `nimrobo net posts update [postId]` | Update post |
| 37 | `nimrobo net posts close [postId]` | Close post |
| 38 | `nimrobo net posts delete [postId]` | Delete post |
| 39 | `nimrobo net posts apply [postId]` | Apply to post |
| 40 | `nimrobo net posts applications [postId]` | List applications |
| 41 | `nimrobo net posts check-applied [postId]` | Check if applied |
| 42 | `nimrobo net posts use <postId>` | Set post context |

### Applications
| # | Command | Description |
|---|---------|-------------|
| 43 | `nimrobo net applications get <applicationId>` | Get application |
| 44 | `nimrobo net applications accept <applicationId>` | Accept application |
| 45 | `nimrobo net applications reject <applicationId>` | Reject application |
| 46 | `nimrobo net applications withdraw <applicationId>` | Withdraw application |
| 47 | `nimrobo net applications batch-action` | Batch accept/reject |

### Channels
| # | Command | Description |
|---|---------|-------------|
| 48 | `nimrobo net channels list` | List channels |
| 49 | `nimrobo net channels get [channelId]` | Get channel |
| 50 | `nimrobo net channels messages [channelId]` | List messages |
| 51 | `nimrobo net channels send [channelId]` | Send message |
| 52 | `nimrobo net channels message [channelId] <messageId>` | Get message |
| 53 | `nimrobo net channels mark-read [channelId] <messageId>` | Mark read |
| 54 | `nimrobo net channels mark-unread [channelId] <messageId>` | Mark unread |
| 55 | `nimrobo net channels read-all [channelId]` | Mark all read |
| 56 | `nimrobo net channels use <channelId>` | Set channel context |

### Context
| # | Command | Description |
|---|---------|-------------|
| 57 | `nimrobo net context show` | Show all context |
| 58 | `nimrobo net context get <type>` | Get context value |
| 59 | `nimrobo net context clear [type]` | Clear context |

---

## Pagination

List commands support pagination via `--limit` and `--skip`:

```bash
# Get first 20 results (default)
nimrobo net posts list

# Get 50 results
nimrobo net posts list --limit 50

# Skip first 20, get next 20 (page 2)
nimrobo net posts list --skip 20 --limit 20

# Page 3
nimrobo net posts list --skip 40 --limit 20
```

**Response format:**
```json
{
  "data": [...],
  "pagination": {
    "limit": 20,
    "skip": 0,
    "has_more": true
  }
}
```

The `has_more` field indicates if more results exist.

---

## Filtering & Sorting

### Common Filter Options

**Status filters:**
```bash
--status active|closed|pending|accepted|rejected|withdrawn
```

**Search query:**
```bash
--query "search term"
```

**Sorting:**
```bash
--sort created_at|expires_at|name
--order asc|desc
```

### Posts Filtering

```bash
# Search by query
nimrobo net posts list --query "senior engineer"

# By status
nimrobo net posts list --status active

# By organization
nimrobo net posts list --org org_abc123

# Include posts already applied to
nimrobo net posts list --include-applied

# Using generic filter for job-specific fields (backend-extracted)
nimrobo net posts list --filter '{"compensation_type": "salary"}'
nimrobo net posts list --filter '{"remote": "remote"}'
nimrobo net posts list --filter '{"salary_min": 100000, "salary_max": 200000}'
nimrobo net posts list --filter '{"experience_min": 3}'
nimrobo net posts list --filter '{"skills": ["typescript", "react"]}'
nimrobo net posts list --filter '{"location_city": "San Francisco"}'

# Combined search with filter
nimrobo net posts list \
  --query "senior engineer" \
  --filter '{"remote": "remote", "salary_min": 100000}' \
  --sort created_at \
  --order desc
```

### Organizations Filtering

```bash
nimrobo net orgs list --keyword "tech" --status active --sort name --order asc
```

### Users Search

```bash
nimrobo net users search --keyword "developer" --city "NYC" --country "USA"
```

### Applications Filtering

```bash
# Filter by status
nimrobo net my applications --status pending
nimrobo net posts applications --status accepted

# Search
nimrobo net my applications --keyword "frontend"
```

### Channels Filtering

```bash
nimrobo net channels list --status active --application app_123 --post post_456
```

---

## Filter Values Reference

### Post Filter Keys (for `--filter` JSON)

When filtering posts, you can use these keys in the JSON filter object:

| Key | Values | Example |
|-----|--------|---------|
| `compensation_type` | `salary`, `hourly`, `equity`, `unpaid` | `{"compensation_type": "salary"}` |
| `employment_type` | `full_time`, `part_time`, `contract`, `internship`, `freelance` | `{"employment_type": "full_time"}` |
| `remote` | `remote`, `hybrid`, `onsite` | `{"remote": "remote"}` |
| `education_level` | `high_school`, `bachelors`, `masters`, `phd`, `any` | `{"education_level": "bachelors"}` |
| `salary_min` / `salary_max` | number (USD) | `{"salary_min": 100000}` |
| `hourly_rate_min` / `hourly_rate_max` | number (USD) | `{"hourly_rate_min": 50}` |
| `experience_min` / `experience_max` | number (years) | `{"experience_min": 3}` |
| `skills` | array of strings | `{"skills": ["react", "node"]}` |
| `location_city` | string | `{"location_city": "NYC"}` |
| `location_country` | string | `{"location_country": "USA"}` |
| `urgent` | boolean | `{"urgent": true}` |

### Status Values

| Entity | Statuses |
|--------|----------|
| Application | `pending`, `accepted`, `rejected`, `withdrawn` |
| Post | `active`, `closed` |
| Organization | `active`, `deleted` |
| Channel | `active`, `archived` |

### core.md

# Nimrobo CLI Documentation

## Overview

Nimrobo CLI is a command-line tool for interacting with Nimrobo AI APIs. The CLI provides two command namespaces:

1. **Voice Commands** (`nimrobo voice`) - Voice-first AI platform for running interviews, screening, and diagnostic conversations via shareable voice-links
2. **Net Commands** (`nimrobo net`) - Matching network for organizations, job posts, applications, and messaging

Both command namespaces share the same authentication system.

## Installation

```bash
npm install -g nimrobo-cli
```

## Authentication

All commands require authentication via API key stored at `~/.nimrobo/config.json`.

```bash
# Login
nimrobo login

# Logout  
nimrobo logout

# Check status
nimrobo status

# Onboard (set up profile and org from JSON)
nimrobo onboard --file onboard.json
```

## Configuration

**Config file location:** `~/.nimrobo/config.json`

```json
{
  "API_BASE_URL": "https://app.nimroboai.com/api",
  "NET_API_BASE_URL": "https://net-api.nimroboai.com",
  "API_KEY": "api_...",
  "defaultProject": null,
  "context": {
    "orgId": null,
    "postId": null,
    "channelId": null,
    "userId": null
  }
}
```

## Global Options

| Option | Description |
|--------|-------------|
| `--json` | Output in JSON format (for scripting) |
| `--help` | Show help for command |
| `--version` | Show CLI version |

## Exit Codes

| Code | Description |
|------|-------------|
| 0 | Success |
| 1 | Error |

## Documentation Structure

| Document | Description |
|----------|-------------|
| [commands.md](./commands.md) | Quick reference for all commands |
| [voice-commands.md](./voice-commands.md) | Detailed Voice commands with examples |
| [net-commands.md](./net-commands.md) | Detailed Net commands with examples |
| [workflow.md](./workflow.md) | Common workflow patterns |

## Input Methods

Commands support multiple input methods:

1. **CLI Flags** - Direct options like `--name "Value"`
2. **JSON Files** - Use `-f ./data.json` for complex inputs
3. **Stdin** - Use `--stdin` to pipe JSON input
4. **Interactive Mode** - Prompts for required fields when flags aren't provided

**Priority:** CLI flags > JSON file > Interactive prompts

## Context System (Net Commands)

Net commands support a context system to avoid repeating IDs:

```bash
# Set context
nimrobo net orgs use org_abc123
nimrobo net posts use post_xyz789

# Use "current" to reference stored context
nimrobo net orgs get current
nimrobo net posts applications current

# View context
nimrobo net context show

# Clear context
nimrobo net context clear
```

## Error Handling

Errors include helpful suggestions:

```
✗ Error: Project not found

  Suggestions:
  • Check the project ID is correct
  • Run 'nimrobo projects list' to see available projects
```

### installation.md

# Installation & Setup

## 1. Install

To install the Nimrobo CLI globally via npm:

```bash
npm install -g @nimrobo/cli
```

*Note: Ensure you have Node.js installed.*

## 2. Login

After installation, authenticate with your Nimrobo account:

```bash
nimrobo login
```

This will typically open a browser or prompt for an authentication token.

## 3. Onboarding

Once logged in, run the onboarding command to set up your user profile and initial organization context:

```bash
nimrobo onboard
```

Follow the interactive prompts to complete the setup. This step is required before using other commands like `voice` or `net`.

### net-commands.md

# Net Commands - Detailed Reference

Matching network commands for organizations, posts, applications, and messaging.

---

## My Profile & Data

### my profile

Get your profile.

```bash
nimrobo net my profile
```

**Example output:**
```
ID:       usr_abc123
Email:    john@example.com
Name:     John Doe
Location: San Francisco, USA
Bio:      Full-stack developer with 8 years experience
```

---

### my update

Update your profile.

**Via CLI flags:**
```bash
nimrobo net my update \
  --name "John Doe" \
  --city "San Francisco" \
  --country "USA" \
  --bio "Full-stack developer specializing in React and Node.js"
```

**Via JSON file:**
```bash
nimrobo net my update -f profile.json
```

**profile.json:**
```json
{
  "name": "John Doe",
  "city": "San Francisco",
  "country": "USA",
  "bio": "Full-stack developer",
  "content": "# About Me\n\nDetailed profile content in markdown..."
}
```

**With content file:**
```bash
nimrobo net my update --content-file ./about.md
```

---

### my orgs

List organizations you're a member of.

```bash
nimrobo net my orgs
nimrobo net my orgs --limit 50 --skip 10
```

**Example output:**
```
ID              Name            Slug            Role     Status
org_abc123      Acme Corp       acme-corp       owner    active
org_def456      Tech Startup    tech-startup    member   active
```

---

### my posts

List posts you created.

```bash
nimrobo net my posts
```

---

### my applications

List your applications.

```bash
nimrobo net my applications
nimrobo net my applications --status pending
nimrobo net my applications --keyword "frontend"
```

---

### my invites

List pending organization invites you received.

```bash
nimrobo net my invites
```

---

### my join-requests

List your pending join requests.

```bash
nimrobo net my join-requests
```

---

### my summary

Get activity summary (useful for agentic AI).

```bash
nimrobo net my summary
```

**Example output:**
```
📬 Unread messages: 5
   Channel ch_abc: 3 unread
   Channel ch_def: 2 unread

📋 Pending applicants: 12
   Senior Developer: 8 pending
   Designer: 4 pending

📝 My applications:
   Pending: 3
   Accepted: 2
   Rejected: 1

📨 Org invites: 1
📤 Join requests to review: 2
```

---

## Users

### users get

Get a user's public profile.

```bash
nimrobo net users get usr_abc123
nimrobo net users get usr_abc123 --use  # Set as context
```

---

### users search

Search for users.

```bash
nimrobo net users search --keyword "developer"
nimrobo net users search --city "NYC" --country "USA"
nimrobo net users search --name "John" --limit 50
```

---

## Organizations

### orgs create

Create an organization.

**Via CLI flags:**
```bash
nimrobo net orgs create \
  --name "Acme Corporation" \
  --description "Leading tech company" \
  --website "https://acme.com" \
  --use  # Set as context
```

**Via JSON file:**
```bash
nimrobo net orgs create -f org.json
```

**org.json:**
```json
{
  "name": "Acme Corporation",
  "description": "Leading tech company",
  "website": "https://acme.com"
}
```

---

### orgs list

List organizations.

```bash
nimrobo net orgs list
nimrobo net orgs list --keyword "tech" --status active
nimrobo net orgs list --sort name --order asc --limit 50
```

---

### orgs get

Get organization details.

```bash
nimrobo net orgs get org_abc123
nimrobo net orgs get current  # Use stored context
nimrobo net orgs get org_abc123 --use  # Set as context
```

---

### orgs update

Update organization.

```bash
nimrobo net orgs update org_abc123 --name "New Name"
nimrobo net orgs update current --description "Updated description"
nimrobo net orgs update -f updates.json
```

---

### orgs delete

Delete organization (owner only).

```bash
nimrobo net orgs delete org_abc123
nimrobo net orgs delete current
```

---

### orgs leave

Leave an organization.

```bash
nimrobo net orgs leave org_abc123
nimrobo net orgs leave current
```

---

### orgs posts

List posts for an organization.

```bash
nimrobo net orgs posts org_abc123
nimrobo net orgs posts current --limit 50
```

---

### orgs use

Set organization as current context.

```bash
nimrobo net orgs use org_abc123
```

---

### orgs join

Request to join an organization.

```bash
nimrobo net orgs join org_abc123
nimrobo net orgs join org_abc123 --message "I'd love to contribute to your team"
```

---

### orgs accept-invite / decline-invite

Respond to organization invites.

```bash
nimrobo net orgs accept-invite inv_abc123
nimrobo net orgs decline-invite inv_abc123
```

---

### orgs cancel-join-request

Cancel your join request.

```bash
nimrobo net orgs cancel-join-request req_abc123
```

---

## Organization Management

### manage members

List organization members.

```bash
nimrobo net orgs manage members org_abc123
nimrobo net orgs manage members current
```

**Example output:**
```
ID              User ID         Name            Role     Joined
mem_abc123      usr_123         John Doe        owner    2024-01-15
mem_def456      usr_456         Jane Smith      admin    2024-02-20
```

---

### manage remove-member

Remove a member from organization.

```bash
nimrobo net orgs manage remove-member org_abc123 usr_def456
nimrobo net orgs manage remove-member current usr_def456
```

---

### manage update-role

Update a member's role.

```bash
nimrobo net orgs manage update-role org_abc123 usr_def456 --role admin
nimrobo net orgs manage update-role current usr_def456 --role member
```

**Roles:** `owner`, `admin`, `member`

---

### manage invite

Send an invite to join organization.

```bash
nimrobo net orgs manage invite org_abc123 --email "new@example.com" --role member
nimrobo net orgs manage invite current --email "admin@example.com" --role admin
```

---

### manage invites

List pending invites.

```bash
nimrobo net orgs manage invites org_abc123
nimrobo net orgs manage invites current
```

---

### manage cancel-invite

Cancel a pending invite.

```bash
nimrobo net orgs manage cancel-invite org_abc123 inv_xyz789
nimrobo net orgs manage cancel-invite current inv_xyz789
```

---

### manage join-requests

List pending join requests.

```bash
nimrobo net orgs manage join-requests org_abc123
nimrobo net orgs manage join-requests current
```

---

### manage approve-request / reject-request

Respond to join requests.

```bash
nimrobo net orgs manage approve-request req_abc123 --role member
nimrobo net orgs manage reject-request req_abc123
```

---

## Posts

### posts create

Create a new post.

**Via CLI flags:**
```bash
nimrobo net posts create \
  --title "Senior Backend Engineer" \
  --short-content "We're hiring a senior backend engineer to join our team." \
  --long-content "## About the Role\n\nWe're looking for an experienced engineer..." \
  --expires "2024-06-01" \
  --org current \
  --use
```

**Via JSON file:**
```bash
nimrobo net posts create -f post.json
```

**post.json:**
```json
{
  "title": "Senior Backend Engineer",
  "short_content": "We're hiring a senior backend engineer to join our team.",
  "long_content": "## About the Role\n\nWe're looking for an experienced engineer...",
  "expires": "2024-06-01",
  "org": "org_abc123"
}
```

**With content from files:**
```bash
nimrobo net posts create \
  --title "Senior Engineer" \
  --expires "2024-06-01" \
  --short-content-file ./summary.txt \
  --long-content-file ./job-description.md
```

---

### posts list

List and search posts.

**Basic listing:**
```bash
nimrobo net posts list
```

**With search query:**
```bash
nimrobo net posts list --query "senior engineer"
nimrobo net posts list --query "remote backend developer"
```

**With generic filter (for job-specific fields extracted by backend):**
```bash
# Filter by compensation type
nimrobo net posts list --filter '{"compensation_type": "salary"}'

# Filter by employment type
nimrobo net posts list --filter '{"employment_type": "full_time"}'

# Filter by remote type
nimrobo net posts list --filter '{"remote": "remote"}'

# Filter by salary range (USD)
nimrobo net posts list --filter '{"salary_min": 100000, "salary_max": 200000}'

# Filter by experience
nimrobo net posts list --filter '{"experience_min": 3, "experience_max": 8}'

# Filter by skills
nimrobo net posts list --filter '{"skills": ["react", "typescript"]}'

# Filter by location
nimrobo net posts list --filter '{"location_city": "NYC", "location_country": "USA"}'

# Combined filters
nimrobo net posts list \
  --query "senior engineer" \
  --filter '{"remote": "remote", "salary_min": 120000, "experience_min": 5}' \
  --sort created_at \
  --order desc \
  --limit 50
```

**Filter values reference (for jobs):**
- `compensation_type`: `salary`, `hourly`, `equity`, `unpaid`
- `employment_type`: `full_time`, `part_time`, `contract`, `internship`, `freelance`
- `remote`: `remote`, `hybrid`, `onsite`
- `education_level`: `high_school`, `bachelors`, `masters`, `phd`, `any`

---

### posts get

Get post details.

```bash
nimrobo net posts get post_abc123
nimrobo net posts get current
nimrobo net posts get post_abc123 --use  # Set as context
```

---

### posts update

Update a post.

```bash
nimrobo net posts update post_abc123 --title "Updated Title"
nimrobo net posts update post_abc123 --expires "2024-07-01"
nimrobo net posts update current --short-content "Updated summary"
nimrobo net posts update current --long-content-file ./updated-description.md
```

**Available options:**
- `--title` - Update post title
- `--short-content` - Update short description
- `--short-content-file` - Read short content from file
- `--long-content` - Update long-form content
- `--long-content-file` - Read long content from file
- `--expires` - Update expiration date

---

### posts close

Close a post to new applications.

```bash
nimrobo net posts close post_abc123
nimrobo net posts close current
```

---

### posts delete

Delete a post.

```bash
nimrobo net posts delete post_abc123
```

---

### posts apply

Apply to a post.

**Basic application:**
```bash
nimrobo net posts apply post_abc123
```

**With details:**
```bash
nimrobo net posts apply post_abc123 \
  --note "I'm excited about this opportunity..." \
  --expected-salary 140000 \
  --availability "2024-05-01"
```

**Via JSON file:**
```bash
nimrobo net posts apply post_abc123 -f application.json
```

**application.json:**
```json
{
  "note": "I'm excited about this opportunity...",
  "expected_salary": 140000,
  "availability": "2024-05-01",
  "content_md": "## Why I'm a great fit\n\n..."
}
```

---

### posts applications

List applications for a post (post owner).

```bash
nimrobo net posts applications post_abc123
nimrobo net posts applications current --status pending
nimrobo net posts applications current --keyword "senior"
```

---

### posts check-applied

Check if you applied to a post.

```bash
nimrobo net posts check-applied post_abc123
```

---

## Applications

### applications get

Get application details.

```bash
nimrobo net applications get app_abc123
```

---

### applications accept

Accept an application (creates messaging channel).

```bash
nimrobo net applications accept app_abc123
nimrobo net applications accept app_abc123 \
  --channel-expires "2024-08-01" \
  --context "Interview for Senior Engineer role"
```

---

### applications reject

Reject an application.

```bash
nimrobo net applications reject app_abc123
nimrobo net applications reject app_abc123 --reason "Position filled"
```

---

### applications withdraw

Withdraw your application.

```bash
nimrobo net applications withdraw app_abc123
```

---

### applications batch-action

Accept or reject multiple applications at once.

**Via CLI:**
```bash
nimrobo net applications batch-action \
  --action accept \
  --ids "app_1,app_2,app_3" \
  --channel-expires "2024-08-01"

nimrobo net applications batch-action \
  --action reject \
  --ids "app_4,app_5" \
  --reason "Position filled"
```

**Via JSON file:**
```bash
nimrobo net applications batch-action -f batch.json
```

**batch.json:**
```json
{
  "action": "accept",
  "ids": ["app_1", "app_2", "app_3"],
  "channel_expires": "2024-08-01"
}
```

**Example output:**
```
Batch accept completed

Total requested: 3
Succeeded: 2
Failed: 1

Processed:
Application ID   Action    Channel ID
app_1            accepted  ch_xyz123
app_2            accepted  ch_xyz456

Failed:
Application ID   Error
app_3            Already processed
```

---

## Channels

### channels list

List your messaging channels.

```bash
nimrobo net channels list
nimrobo net channels list --status active
nimrobo net channels list --application app_abc123
nimrobo net channels list --post post_xyz789
```

---

### channels get

Get channel details.

```bash
nimrobo net channels get ch_abc123
nimrobo net channels get current
nimrobo net channels get ch_abc123 --use
```

---

### channels messages

List messages in a channel.

```bash
nimrobo net channels messages ch_abc123
nimrobo net channels messages current --limit 50
```

**Example output:**
```
[2024-03-20 10:30:00] John Doe:
  Hi! Thanks for accepting my application.

[2024-03-20 10:35:00] Jane Smith [UNREAD]:
  Great to connect! When are you available for a call?
```

---

### channels send

Send a message.

```bash
nimrobo net channels send ch_abc123 --message "Hello, thanks for reaching out!"
nimrobo net channels send current --message "Looking forward to chatting!"
nimrobo net channels send ch_abc123 --content-file ./message.md
```

---

### channels message

Get a specific message (auto-marks as read).

```bash
nimrobo net channels message ch_abc123 msg_xyz789
nimrobo net channels message current msg_xyz789
```

---

### channels mark-read / mark-unread

Mark message read status.

```bash
nimrobo net channels mark-read ch_abc123 msg_xyz789
nimrobo net channels mark-unread current msg_xyz789
```

---

### channels read-all

Mark all messages in channel as read.

```bash
nimrobo net channels read-all ch_abc123
nimrobo net channels read-all current
```

---

### channels use

Set channel as current context.

```bash
nimrobo net channels use ch_abc123
```

---

## Context Management

### context show

View all stored context.

```bash
nimrobo net context show
```

**Output:**
```
Organization: org_abc123
Post:         post_xyz789
Channel:      ch_123456
User:         (not set)
```

---

### context get

Get specific context value.

```bash
nimrobo net context get org
nimrobo net context get post
nimrobo net context get channel
nimrobo net context get user
```

---

### context clear

Clear stored context.

```bash
nimrobo net context clear        # Clear all
nimrobo net context clear all    # Clear all
nimrobo net context clear org    # Clear org only
nimrobo net context clear post   # Clear post only
```

### voice-commands.md

# Voice Commands - Detailed Reference

Voice screening platform commands for interviews, screening, and diagnostic conversations.

---

## Authentication

### login

Authenticate with your Nimrobo API key.

```bash
nimrobo login
```

**Interactive prompt:**
```
Enter your Nimrobo API key: api_xxxxxxxxxx
✓ Logged in as John Doe (john@example.com)
```

**Example - scripted login:**
```bash
echo "api_your_key_here" | nimrobo login
```

---

### logout

Remove stored credentials.

```bash
nimrobo logout
```

**Output:**
```
✓ Logged out successfully
```

---

### status

Display authentication status and configuration.

```bash
nimrobo status
```

**Example output:**
```
✓ Authenticated as John Doe (john@example.com)
  Default project: my-interview-project (proj_abc123)
  API: https://app.nimroboai.com/api
```

---

## User Commands

### user profile

Display authenticated user's profile.

```bash
nimrobo voice user profile
```

**Example output:**
```
User ID:            usr_abc123
Name:               John Doe
Email:              john@example.com
Profile Completed:  true
Created At:         2024-01-15
Last Login:         2024-03-20
```

**JSON output:**
```bash
nimrobo voice user profile --json
```

---

## Project Commands

### projects list

List all projects.

```bash
nimrobo voice projects list
```

**Example output:**
```
ID              Name                    Time Limit   Created
proj_abc123     Senior Engineer         30 min       2024-01-15
proj_def456     Customer Research       15 min       2024-02-20
proj_ghi789     Product Manager         45 min       2024-03-01
```

---

### projects get

Get detailed project information.

```bash
nimrobo voice projects get <project-id>
```

**Example:**
```bash
nimrobo voice projects get proj_abc123
```

**Output:**
```
ID:               proj_abc123
Name:             Senior Engineer Interview
Description:      Technical screening for senior backend role
Prompt:           You are conducting a technical interview...
Landing Title:    Welcome to your interview
Landing Info:     Please ensure you have a quiet environment
Time Limit:       30 minutes
Evaluator:        Configured
Created:          2024-01-15
Updated:          2024-02-28
```

---

### projects create

Create a new project.

**Via CLI flags:**
```bash
nimrobo voice projects create \
  -n "Engineering Interview" \
  -p "You are a technical interviewer. Ask about system design..." \
  -d "Backend engineer screening" \
  --landing-title "Technical Interview" \
  --landing-info "This interview will take approximately 30 minutes." \
  -t 30
```

**Via JSON file:**
```bash
nimrobo voice projects create -f project.json
```

**project.json:**
```json
{
  "name": "Senior Engineer Interview",
  "prompt": "You are conducting a technical interview for a senior backend engineer position. Ask about system design, coding practices, and past experience.",
  "description": "Interview for senior engineering role",
  "landingPageTitle": "Welcome to your interview",
  "landingPageInfo": "Please ensure you have a quiet environment and a stable internet connection.",
  "timeLimitMinutes": 30,
  "evaluator": {
    "prompt": "Evaluate the candidate on technical skills, communication, and problem-solving ability.",
    "questions": [
      { "id": "technical", "label": "Technical Skills", "type": "number" },
      { "id": "communication", "label": "Communication", "type": "number" },
      { "id": "problem_solving", "label": "Problem Solving", "type": "number" },
      { "id": "notes", "label": "Additional Notes", "type": "text" }
    ]
  }
}
```

**Interactive mode:**
```bash
nimrobo voice projects create
# Prompts for name and prompt
```

---

### projects update

Update an existing project.

**Example - update name and time limit:**
```bash
nimrobo voice projects update proj_abc123 \
  -n "Senior Backend Engineer Interview" \
  -t 45
```

**Example - update via file:**
```bash
nimrobo voice projects update proj_abc123 -f updates.json
```

---

### projects use

Set or view default project for convenience.

**Set default:**
```bash
nimrobo voice projects use proj_abc123
```

**View current default:**
```bash
nimrobo voice projects use
```

**Clear default:**
```bash
nimrobo voice projects use --clear
```

**Use default in other commands:**
```bash
nimrobo voice links list -p default
nimrobo voice links create -p default -l "Candidate A" -e 1_week
```

---

## Link Commands

### links list

List voice links.

**List project links:**
```bash
nimrobo voice links list -p proj_abc123
nimrobo voice links list -p default
```

**List instant links:**
```bash
nimrobo voice links list
```

**Example output:**
```
ID              Label           Status   Session ID      Expires
link_abc123     Candidate A     used     sess_xyz789     2024-04-15
link_def456     Candidate B     active   —               2024-04-15
link_ghi789     Candidate C     expired  —               2024-03-01
```

---

### links create

Create voice links.

**Create project links:**
```bash
nimrobo voice links create \
  -p proj_abc123 \
  -l "Alice,Bob,Charlie" \
  -e 1_week
```

**Output:**
```
https://app.nimroboai.com/link/abc123
https://app.nimroboai.com/link/def456
https://app.nimroboai.com/link/ghi789
```

**Create instant links (no project):**
```bash
nimrobo voice links create \
  -l "User Research 1,User Research 2" \
  -e 1_day \
  --prompt "You are conducting user research about product features..." \
  --landing-title "User Research Session" \
  --landing-info "Thank you for participating in our research." \
  -t 15
```

**Via JSON file (project links):**
```bash
nimrobo voice links create -p proj_abc123 -f candidates.json
```

**candidates.json:**
```json
{
  "labels": ["Alice Smith", "Bob Jones", "Charlie Brown"],
  "expiryPreset": "1_week"
}
```

**Via JSON file (instant links):**
```bash
nimrobo voice links create -f research.json
```

**research.json:**
```json
{
  "labels": ["Session 1", "Session 2", "Session 3"],
  "expiryPreset": "1_week",
  "prompt": "You are conducting user research interviews...",
  "landingPageTitle": "User Research",
  "landingPageInfo": "This session will take about 15 minutes.",
  "timeLimitMinutes": 15,
  "evaluator": {
    "prompt": "Summarize key insights from this conversation.",
    "questions": [
      { "id": "satisfaction", "label": "User Satisfaction", "type": "number" },
      { "id": "insights", "label": "Key Insights", "type": "text" }
    ]
  }
}
```

**Expiry presets:** `1_day`, `1_week`, `1_month`

---

### links cancel

Cancel an active project link.

```bash
nimrobo voice links cancel link_abc123 -p proj_xyz789
```

**Note:** Only `active` project links can be cancelled. Instant links cannot be cancelled.

---

### links update

Update an instant voice link.

```bash
nimrobo voice links update link_abc123 \
  -l "New Label" \
  -e 1_month \
  -t 20
```

**Via JSON file:**
```bash
nimrobo voice links update link_abc123 -f update.json
```

**Note:** Only `active` instant links can be updated.

---

## Session Commands

Most session commands require `--type` (project or instant), except `summary` and `summary:regenerate` which use `-p <projectId>` for project sessions or `-i` for instant sessions.

### sessions status

Get session status.

**Project session:**
```bash
nimrobo voice sessions status sess_abc123 -t project -p proj_xyz789
```

**Instant session:**
```bash
nimrobo voice sessions status sess_abc123 -t instant
```

**Example output:**
```
Session ID:     sess_abc123
Type:           project
Project ID:     proj_xyz789
Status:         completed
Agent ID:       agent_123
Created At:     2024-03-20 10:30:00
Updated At:     2024-03-20 10:45:00
Completed At:   2024-03-20 10:45:00
```

---

### sessions transcript

Get conversation transcript.

```bash
nimrobo voice sessions transcript sess_abc123 -t project -p proj_xyz789
nimrobo voice sessions transcript sess_abc123 -t instant
```

**Example output (JSON):**
```bash
nimrobo voice sessions transcript sess_abc123 -t instant --json
```

---

### sessions audio

Get signed URL to download audio recording.

```bash
nimrobo voice sessions audio sess_abc123 -t project -p proj_xyz789
```

**Output:**
```
Audio URL (valid for ~1 hour):
https://storage.example.com/audio/sess_abc123.mp3?signature=...
```

---

### sessions evaluation

Get evaluation results.

```bash
nimrobo voice sessions evaluation sess_abc123 -t project -p proj_xyz789
```

**Example output:**
```
Session ID:         sess_abc123
Type:               project
Evaluation Results: { technical: 8, communication: 9, notes: "Strong candidate" }
Evaluated At:       2024-03-20 11:00:00
Has Error:          false
```

**Note:** Only available after session is `completed`.

---

### sessions summary

Get or trigger summary generation.

**Project session:**
```bash
nimrobo voice sessions summary sess_abc123 -p proj_xyz789
```

**Instant session:**
```bash
nimrobo voice sessions summary sess_abc123 -i
```

**Behavior:**
- If summary exists: Returns the summary (200)
- If not: Triggers generation and returns workflow IDs (202)

---

### sessions summary:regenerate

Force regeneration of summary.

```bash
nimrobo voice sessions summary:regenerate sess_abc123 -p proj_xyz789
nimrobo voice sessions summary:regenerate sess_abc123 -i
```

**Output:**
```
Summary regeneration started
Workflow ID: wf_abc123
Run ID: run_xyz789
```

### workflow.md

# Nimrobo CLI - Workflow Guide

Common workflow patterns for the Nimrobo CLI.

---

## 1. Interview Screening Workflow (Voice)

Set up and run a structured interview process.

```bash
# 1. Login
nimrobo login

# 2. Create interview project
nimrobo voice projects create -f interview.json

# 3. Set as default project
nimrobo voice projects use proj_abc123

# 4. Generate links for candidates
nimrobo voice links create -p default -l "Alice,Bob,Charlie" -e 1_week

# 5. (After interviews) Check session status
nimrobo voice sessions status sess_xyz -t project -p default

# 6. Get evaluation results
nimrobo voice sessions evaluation sess_xyz -t project -p default

# 7. Get transcript
nimrobo voice sessions transcript sess_xyz -t project -p default --json > transcript.json
```

---

## 2. Quick User Research (Voice)

Run instant voice sessions without creating a project.

```bash
# Create instant links with embedded prompt
nimrobo voice links create \
  -l "User1,User2,User3" \
  -e 1_day \
  --prompt "You are conducting user research about our mobile app..." \
  --landing-title "User Research Session" \
  -t 10

# Check results
nimrobo voice sessions status sess_abc -t instant
nimrobo voice sessions summary sess_abc -i
nimrobo voice sessions transcript sess_abc -t instant
```

---

## 3. Job Posting Workflow (Net)

Create and manage posts as an organization.

```bash
# 1. Login (shared auth)
nimrobo login

# 2. Create or select organization
nimrobo net orgs create --name "Acme Corp" --use
# OR
nimrobo net orgs use org_abc123

# 3. Create post
nimrobo net posts create \
  --title "Senior Engineer" \
  --short-content "We're hiring a senior engineer for our backend team." \
  --long-content-file ./job-description.md \
  --expires "2024-06-01" \
  --org current \
  --use

# 4. View incoming applications
nimrobo net posts applications current --status pending

# 5. Accept promising applicants
nimrobo net applications accept app_123
nimrobo net applications accept app_456

# 6. Message accepted candidates
nimrobo net channels list --post current
nimrobo net channels send ch_abc --message "Thanks for applying! Let's schedule a call."

# 7. Close post when done
nimrobo net posts close current
```

---

## 4. Job Seeking Workflow (Net)

Search and apply for jobs.

```bash
# 1. Login and update profile
nimrobo login
nimrobo net my update --name "John Doe" --city "SF" --bio "Senior developer"

# 2. Search for jobs
nimrobo net posts list --query "senior engineer"

# 3. Filter by job attributes (backend-extracted fields)
nimrobo net posts list \
  --query "senior engineer" \
  --filter '{"remote": "remote", "salary_min": 120000}'

# 4. View job details
nimrobo net posts get post_xyz789 --use

# 5. Apply with note
nimrobo net posts apply current \
  --note "I'm excited about this role..." \
  --expected-salary 140000

# 6. Track applications
nimrobo net my applications
nimrobo net my applications --status accepted

# 7. Check messages from employers
nimrobo net my summary
nimrobo net channels messages ch_abc123

# 8. Respond to messages
nimrobo net channels send ch_abc123 --message "Thanks! I'm available tomorrow."
```

---

## 5. Organization Management Workflow (Net)

Manage team members and handle join requests.

```bash
# 1. Set org context
nimrobo net orgs use org_abc123

# 2. View current members
nimrobo net orgs manage members current

# 3. Invite new members
nimrobo net orgs manage invite current --email "new@example.com" --role member
nimrobo net orgs manage invite current --email "lead@example.com" --role admin

# 4. Review join requests
nimrobo net orgs manage join-requests current
nimrobo net orgs manage approve-request req_123 --role member
nimrobo net orgs manage reject-request req_456

# 5. Update member roles
nimrobo net orgs manage update-role current usr_789 --role admin

# 6. Remove member if needed
nimrobo net orgs manage remove-member current usr_xyz
```

---

## 6. Applicant Review Workflow (Net)

Efficiently review and process job applications.

```bash
# 1. Set post context
nimrobo net posts use post_abc123

# 2. Check activity summary
nimrobo net my summary

# 3. List pending applications
nimrobo net posts applications current --status pending

# 4. Review individual applications
nimrobo net applications get app_123
nimrobo net applications get app_456

# 5. Batch process multiple applications
nimrobo net applications batch-action \
  --action accept \
  --ids "app_123,app_456,app_789" \
  --channel-expires "2024-08-01"

nimrobo net applications batch-action \
  --action reject \
  --ids "app_abc,app_def" \
  --reason "Position filled"

# 6. Message accepted applicants
nimrobo net channels list --post current
nimrobo net channels send ch_new1 --message "Congratulations! Let's schedule an interview."
```

---

## Quick Reference: Common Patterns

### Using Context to Avoid Repetition

```bash
# Set contexts once
nimrobo net orgs use org_abc
nimrobo net posts use post_xyz
nimrobo net channels use ch_123

# Then use "current" everywhere
nimrobo net orgs get current
nimrobo net posts applications current
nimrobo net channels messages current
```

### JSON Output for Scripting

```bash
# Get data in JSON format
nimrobo net posts list --json > posts.json
nimrobo net my applications --status accepted --json | jq '.data[].id'
```

### Pagination for Large Lists

```bash
# Page through results
nimrobo net posts list --limit 20 --skip 0   # Page 1
nimrobo net posts list --limit 20 --skip 20  # Page 2
nimrobo net posts list --limit 20 --skip 40  # Page 3
```

### Checking Status Quickly

```bash
# Quick activity overview
nimrobo status
nimrobo net my summary
```

### Batch Operations

```bash
# Create multiple links
nimrobo voice links create -p default -l "A,B,C,D,E" -e 1_week

# Process multiple applications
nimrobo net applications batch-action --action accept --ids "1,2,3"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "virang-nimrobo",
  "slug": "nimrobo",
  "displayName": "Nimrobo",
  "latest": {
    "version": "0.17.0",
    "publishedAt": 1770096739057,
    "commit": "https://github.com/clawdbot/skills/commit/dd3d7129fff54c1a97b91e725f8dd0c9bd5e00e3"
  },
  "history": []
}
```

