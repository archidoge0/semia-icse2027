---
name: sog
description: Standards Ops Gadget — CLI for IMAP/SMTP/CalDAV/CardDAV/WebDAV. Open-standards alternative to gog (Google) and mog (Microsoft).
homepage: https://github.com/visionik/sogcli
metadata: {"clawdbot":{"emoji":"📬","requires":{"bins":["sog"]},"install":[{"id":"go","kind":"go","package":"github.com/visionik/sogcli/cmd/sog@latest","bins":["sog"],"label":"Install sog (go install)"}]}}
---

# sog — Standards Ops Gadget

CLI for IMAP/SMTP/CalDAV/CardDAV/WebDAV.
Open-standards alternative to gog (Google) and mog (Microsoft).

## Quick Start

```bash
sog auth add you@fastmail.com --discover
sog auth test
sog mail list
```

## Global Flags

```
--account, -a    Account email to use ($SOG_ACCOUNT)
--json           JSON output (for scripting)
--plain          TSV output (parseable)
--force          Skip confirmations
--no-input       Never prompt (CI mode)
--verbose, -v    Debug logging
--ai-help        Detailed help text
```

## Authentication

```bash
sog auth add <email> [flags]
  --discover       Auto-discover servers from DNS
  --imap-host      IMAP server hostname
  --imap-port      IMAP port (default: 993)
  --smtp-host      SMTP server hostname
  --smtp-port      SMTP port (default: 587)
  --caldav-url     CalDAV server URL
  --carddav-url    CardDAV server URL
  --webdav-url     WebDAV server URL
  --password       Password (stored in keychain)

sog auth list                    # List accounts
sog auth test [email]            # Test connection
sog auth remove <email>          # Remove account
sog auth password <email>        # Set protocol-specific passwords
  --imap, --smtp, --caldav, --carddav, --webdav
```

## Mail (IMAP/SMTP)

```bash
sog mail list [folder]
  --max N          Maximum messages (default: 20)
  --unseen         Only unread messages

sog mail get <uid>
  --headers        Headers only
  --raw            Raw RFC822 format

sog mail search <query>
  # IMAP SEARCH syntax: FROM, TO, SUBJECT, SINCE, BEFORE, etc.
  # Example: sog mail search "FROM john SINCE 1-Jan-2026"

sog mail send --to <email> --subject <text> [flags]
  --to             Recipient(s)
  --cc             CC recipient(s)
  --bcc            BCC recipient(s)
  --subject        Subject line
  --body           Message body
  --body-file      Read body from file (- for stdin)
  --body-html      HTML body content

sog mail reply <uid> --body <text>
sog mail forward <uid> --to <email>
sog mail move <uid> <folder>
sog mail copy <uid> <folder>
sog mail flag <uid> <flag>       # Flags: seen, flagged, answered, deleted
sog mail unflag <uid> <flag>
sog mail delete <uid>
```

## Folders

```bash
sog folders list
sog folders create <name>
sog folders delete <name>
sog folders rename <old> <new>
```

## Drafts

```bash
sog drafts list
sog drafts create [flags]        # Same flags as mail send
sog drafts send <uid>
sog drafts delete <uid>
```

## Calendar (CalDAV)

```bash
sog cal list [calendar]
  --from           Start date (default: today)
  --to             End date (default: +30d)
  --max            Maximum events

sog cal get <uid>
sog cal search <query>           # Search in title/description/location
sog cal today [calendar]
sog cal week [calendar]

sog cal create <title> --start <datetime> [flags]
  --start          Start time (YYYY-MM-DDTHH:MM or YYYY-MM-DD for all-day)
  --end            End time
  --duration       Duration (1h, 30m)
  --location       Location
  --description    Description

sog cal update <uid> [flags]     # Same flags as create
sog cal delete <uid>
sog cal calendars                # List calendars
```

## Contacts (CardDAV)

```bash
sog contacts list [address-book]
  --max            Maximum contacts

sog contacts get <uid>
sog contacts search <query>      # Search name/email/phone

sog contacts create <name> [flags]
  -e, --email      Email address(es)
  -p, --phone      Phone number(s)
  --org            Organization
  --title          Job title
  --note           Note

sog contacts update <uid> [flags]  # Same flags as create
sog contacts delete <uid>
sog contacts books               # List address books
```

## Tasks (CalDAV VTODO)

```bash
sog tasks list [list]
  --all            Include completed tasks

sog tasks add <title> [flags]
  --due            Due date (YYYY-MM-DD)
  -p, --priority   Priority (1-9, 1=highest)
  -d, --description Description

sog tasks get <uid>
sog tasks update <uid> [flags]   # Same flags as add
sog tasks done <uid>             # Mark complete
sog tasks undo <uid>             # Mark incomplete
sog tasks delete <uid>
sog tasks clear                  # Delete all completed tasks
sog tasks due <date>             # Tasks due by date
sog tasks overdue                # Overdue tasks
sog tasks lists                  # List task lists
```

## Files (WebDAV)

```bash
sog drive ls [path]
  -l               Long format with details
  --all            Show hidden files

sog drive get <path>             # Get file metadata
sog drive download <remote> [local]
sog drive upload <local> [remote]
sog drive mkdir <path>
sog drive delete <path>
sog drive move <src> <dst>
sog drive copy <src> <dst>
sog drive cat <path>             # Output file to stdout
```

## Meeting Invites (iTIP/iMIP)

```bash
sog invite send <summary> <attendees>... --start <datetime> [flags]
  --start          Start time
  --duration       Duration (default: 1h)
  --location       Location
  --description    Description

sog invite reply <file> --status <accept|decline|tentative>
  --comment        Optional comment

sog invite cancel <uid> <attendees>...
sog invite parse <file>          # Parse .ics file
sog invite preview <summary> <attendees>... --start <datetime>
```

## IMAP IDLE

```bash
sog idle [folder]                # Watch for new mail (push notifications)
  --timeout        Timeout in seconds
```

## Output Formats

- Default: Human-readable colored output
- `--json`: One JSON object per line (JSONL)
- `--plain`: Tab-separated values (TSV)

## Examples

```bash
# List recent emails
sog mail list --max 10

# Send an email
sog mail send --to user@example.com --subject "Hello" --body "Hi there"
sog mail send --to user@example.com --subject "Report" --body-file report.md
cat draft.txt | sog mail send --to user@example.com --subject "Hi" --body-file -

# Today's calendar
sog cal today

# Create a meeting with invite
sog invite send "Team Sync" alice@example.com bob@example.com \
  --start "2026-01-25T14:00" --duration 30m --location "Zoom"

# Add a task
sog tasks add "Review PR" --due 2026-01-26 -p 1

# Upload a file
sog drive upload report.pdf /documents/

# Search contacts
sog contacts search "John"
```

## Tested Providers

- **Fastmail** ✅ (full support)

Other standards-compliant providers should work but have not been tested yet.

## Credential Storage

Passwords are stored securely in the native system credential store:

| Platform | Backend |
|----------|---------|
| **macOS** | Keychain |
| **Windows** | Windows Credential Manager |
| **Linux/BSD** | D-Bus Secret Service (GNOME Keyring, KWallet) |

Supports separate passwords per protocol (IMAP, SMTP, CalDAV, CardDAV, WebDAV).

## Notes

- Set `SOG_ACCOUNT=you@example.com` to avoid repeating `--account`
- Part of the Ops Gadget family: gog (Google), mog (Microsoft), sog (Standards)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-01-24

### Changed
- Complete README rewrite to match mog style
- Comprehensive command reference with aliases
- gog/mog compatibility table
- Better organized documentation

### Added
- SKILL.md for Clawdbot integration

## [0.2.0] - 2026-01-24

### Changed

#### CLI Alignment with gog/mog
- `sog drive get` now returns file metadata (was download)
- `sog drive download` for downloading files (was get)
- `sog drive upload` is now primary (put is alias)
- `sog drive ls` is now primary (list is alias)
- `sog drive delete` is now primary (rm, del are aliases)
- `sog drive move` is now primary (mv, rename are aliases)
- `sog drive copy` is now primary (cp is alias)
- `sog tasks undo` is now primary (uncomplete, undone are aliases)
- `sog tasks add` has `create` alias
- `sog tasks done` has `complete` alias
- `sog tasks delete` has `rm`, `del` aliases
- `sog cal list` has `events` alias
- `sog cal get` has `event` alias

#### AI Help
- Changed from subcommand (`sog ai-help`) to flag (`sog --ai-help`)
- `--ai-help` now appears right after `--help` in usage
- Comprehensive documentation for all commands

### Added
- `sog cal search` — Search events by query
- `sog cal update` — Update an event
- `sog contacts update` — Update a contact
- `sog tasks update` — Update a task
- `sog tasks clear` — Clear completed tasks

## [0.1.0] - 2026-01-24

### Added

#### Mail (IMAP/SMTP)
- `sog mail list` — List messages in a folder
- `sog mail get` — Get message by UID
- `sog mail search` — Search messages
- `sog mail send` — Send a message
- `sog mail reply` — Reply to a message
- `sog mail forward` — Forward a message
- `sog mail move` — Move message to folder
- `sog mail copy` — Copy message to folder
- `sog mail flag` — Set message flag
- `sog mail unflag` — Remove message flag
- `sog mail delete` — Delete a message
- `sog folders list/create/delete/rename` — Folder management
- `sog drafts list/create/send/delete` — Draft management
- `sog idle` — Watch for new mail (IMAP IDLE)

#### Calendar (CalDAV)
- `sog cal list` — List events
- `sog cal get` — Get event details
- `sog cal today` — Today's events
- `sog cal week` — This week's events
- `sog cal create` — Create an event
- `sog cal delete` — Delete an event
- `sog cal calendars` — List calendars

#### Contacts (CardDAV)
- `sog contacts list` — List contacts
- `sog contacts get` — Get contact details
- `sog contacts search` — Search contacts
- `sog contacts create` — Create a contact
- `sog contacts delete` — Delete a contact
- `sog contacts books` — List address books

#### Tasks (CalDAV VTODO)
- `sog tasks list` — List tasks
- `sog tasks add` — Add a task
- `sog tasks get` — Get task details
- `sog tasks done` — Mark task complete
- `sog tasks delete` — Delete a task
- `sog tasks due` — Tasks due by date
- `sog tasks overdue` — Overdue tasks
- `sog tasks lists` — List task lists

#### Files (WebDAV)
- `sog drive ls` — List files and folders
- `sog drive get` — Get file metadata
- `sog drive download` — Download a file
- `sog drive upload` — Upload a file
- `sog drive mkdir` — Create a directory
- `sog drive delete` — Delete file or directory
- `sog drive move` — Move/rename file
- `sog drive copy` — Copy file
- `sog drive cat` — Output file contents

#### Meeting Invites (iTIP/iMIP)
- `sog invite send` — Send meeting invitation
- `sog invite reply` — Reply to invitation (accept/decline/tentative)
- `sog invite cancel` — Cancel a meeting
- `sog invite parse` — Parse .ics file
- `sog invite preview` — Preview invite without sending

#### Authentication
- `sog auth add` — Add account with auto-discovery
- `sog auth list` — List configured accounts
- `sog auth test` — Test account connection
- `sog auth remove` — Remove an account
- `sog auth password` — Set protocol-specific passwords
- Secure keychain storage for passwords
- Support for separate passwords per protocol (IMAP, SMTP, CalDAV, CardDAV, WebDAV)

#### Output Formats
- `--json` — JSON output for scripting
- `--plain` — TSV output for parsing
- Colored terminal output (auto-detected)

### Tested Providers
- Fastmail (full support)
- Works with any standards-compliant provider

[0.3.0]: https://github.com/visionik/sogcli/releases/tag/v0.3.0
[0.2.0]: https://github.com/visionik/sogcli/releases/tag/v0.2.0
[0.1.0]: https://github.com/visionik/sogcli/releases/tag/v0.1.0

### README.md

# 📬 sog — Standards Ops Gadget

> **CLI for Open Standards** — Mail, Calendar, Contacts, Tasks, Files via IMAP/SMTP/CalDAV/CardDAV/WebDAV

[![Go](https://img.shields.io/badge/Go-1.21+-00ADD8?logo=go)](https://go.dev)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

The **open-standards** counterpart to [gog](https://github.com/steipete/gog) (Google) and [mog](https://github.com/visionik/mogcli) (Microsoft). Same patterns, any provider.

---

## ✨ Features

| Module | Protocol | Description |
|--------|----------|-------------|
| 📧 **Mail** | IMAP/SMTP | Search, send, reply, forward, folders, drafts |
| 📅 **Calendar** | CalDAV | Events, create, update, search, today, week |
| 👥 **Contacts** | CardDAV | List, search, create, update, delete |
| ✅ **Tasks** | CalDAV VTODO | Add, complete, due dates, priorities, clear |
| 📁 **Files** | WebDAV | List, upload, download, move, copy, delete |
| 📨 **Invites** | iTIP/iMIP | Send, reply, cancel meeting invitations |

**Extras:**
- 🤖 **AI-friendly** — `--ai-help` outputs comprehensive docs for LLMs
- 🔄 **gog/mog-compatible** — Same flags and patterns for muscle memory
- 🔐 **Secure** — Passwords stored in system keychain

---

## 🚀 Quick Start

```bash
# Install
go install github.com/visionik/sogcli/cmd/sog@latest

# Add account (auto-discovers servers)
sog auth add you@fastmail.com --discover

# Check mail
sog mail list --max 10

# Send email
sog mail send --to bob@example.com --subject "Hello" --body "Hi Bob!"

# Today's calendar
sog cal today

# Create event
sog cal create "Team Meeting" --start "2025-01-15T10:00" --duration 1h

# Add a task
sog tasks add "Review PR" --due 2025-01-16 -p 1

# Upload to WebDAV
sog drive upload ./report.pdf /documents/

# Send meeting invite
sog invite send "Project Kickoff" alice@example.com bob@example.com \
  --start "2025-01-15T14:00" --duration 30m
```

---

## 📦 Installation

```bash
# Go install (recommended)
go install github.com/visionik/sogcli/cmd/sog@latest

# Or clone for development
git clone https://github.com/visionik/sogcli.git
cd sogcli
go build -o sog ./cmd/sog
```

---

## ⚙️ Setup

### 1. Add Account

```bash
# Auto-discover from DNS (recommended)
sog auth add you@fastmail.com --discover

# Or specify servers manually
sog auth add you@example.com \
  --imap-host imap.example.com \
  --smtp-host smtp.example.com \
  --caldav-url https://caldav.example.com/ \
  --carddav-url https://carddav.example.com/ \
  --webdav-url https://webdav.example.com/
```

### 2. Verify

```bash
sog auth test
sog auth list
```

### 3. Protocol-Specific Passwords (if needed)

```bash
sog auth password you@example.com \
  --imap "password1" \
  --smtp "password2" \
  --caldav "password3"
```

---

## 📖 Command Reference

### Global Options

| Option | Description |
|--------|-------------|
| `--account, -a` | Account email to use |
| `--json` | Output JSON (best for scripting) |
| `--plain` | Stable text output (TSV, no colors) |
| `--verbose, -v` | Show extra details |
| `--force` | Skip confirmations |
| `--no-input` | Never prompt (CI mode) |
| `--ai-help` | Full docs for AI agents |

---

### 📧 Mail

```bash
sog mail list [folder]               # List messages
sog mail list --max 10 --unseen      # Recent unread
sog mail get <uid>                   # Read a message
sog mail search "FROM john"          # IMAP search syntax

sog mail send --to X --subject Y --body Z
sog mail send --to X --subject Y --body-file ./message.txt

sog mail reply <uid> --body "Thanks!"
sog mail forward <uid> --to bob@example.com

sog mail move <uid> Archive
sog mail flag <uid> flagged
sog mail delete <uid>

# Folders
sog folders list
sog folders create "Projects"
sog folders rename "Old" "New"

# Drafts
sog drafts list
sog drafts create --to X --subject Y --body Z
sog drafts send <uid>
```

**Alias:** `sog m` → `sog mail`

---

### 📅 Calendar

```bash
sog cal list                         # Upcoming events
sog cal list --from 2025-01-01 --to 2025-01-31
sog cal today                        # Today's events
sog cal week                         # This week
sog cal search "meeting"             # Search events

sog cal create "Meeting" --start "2025-01-15T10:00" --duration 1h
sog cal create "All Day" --start "2025-01-15"  # All-day event

sog cal get <uid>
sog cal update <uid> --title "New Title" --location "Zoom"
sog cal delete <uid>

sog cal calendars                    # List calendars
```

**Alias:** `sog c` → `sog cal`

---

### 📁 Files (WebDAV)

```bash
sog drive ls                         # Root folder
sog drive ls /Documents -l           # Long format
sog drive get /file.pdf              # File metadata

sog drive download /remote/file.pdf ./local.pdf
sog drive upload ./doc.pdf /remote/
sog drive cat /file.txt              # Output to stdout

sog drive mkdir /New-Folder
sog drive move /old.pdf /new.pdf
sog drive copy /src.pdf /dst.pdf
sog drive delete /file.pdf
```

**Alias:** `sog files` → `sog drive`

---

### ✅ Tasks

```bash
sog tasks lists                      # List task lists
sog tasks list                       # Tasks in default list
sog tasks list --all                 # Include completed

sog tasks add "Buy milk"
sog tasks add "Review PR" --due 2025-01-16 -p 1
sog tasks add "Call mom" -d "Birthday reminder"

sog tasks get <uid>
sog tasks update <uid> --title "Updated" --due 2025-01-20
sog tasks done <uid>
sog tasks undo <uid>
sog tasks delete <uid>

sog tasks due tomorrow               # Due by date
sog tasks overdue                    # Overdue tasks
sog tasks clear                      # Clear completed
```

**Alias:** `sog t` → `sog tasks`

---

### 👥 Contacts

```bash
sog contacts list
sog contacts search "john"
sog contacts get <uid>

sog contacts create "John Doe" -e john@example.com -p 555-1234
sog contacts update <uid> --email new@example.com
sog contacts delete <uid>

sog contacts books                   # List address books
```

**Alias:** `sog con` → `sog contacts`

---

### 📨 Meeting Invites

```bash
# Send invitation
sog invite send "Team Sync" alice@example.com bob@example.com \
  --start "2025-01-15T14:00" --duration 30m --location "Zoom"

# Reply to invitation
sog invite reply ./invite.ics --status accept
sog invite reply ./invite.ics --status decline --comment "Can't make it"
sog invite reply ./invite.ics --status tentative

# Cancel meeting
sog invite cancel <uid> alice@example.com bob@example.com

# Parse .ics file
sog invite parse ./meeting.ics

# Preview without sending
sog invite preview "Meeting" alice@example.com --start "2025-01-15T10:00"
```

**Alias:** `sog inv` → `sog invite`

---

### 🔔 IMAP IDLE

```bash
sog idle                             # Watch INBOX for new mail
sog idle "Work"                      # Watch specific folder
sog idle --timeout 300               # 5-minute timeout
```

---

## 🤖 AI-Friendly

Run `sog --ai-help` for comprehensive documentation including:

- All commands with options
- Date/time format specifications
- Examples for every command
- Output format details

---

## 🔄 gog/mog Compatibility

sog follows [gog](https://github.com/steipete/gog) and [mog](https://github.com/visionik/mogcli) patterns:

| Pattern | sog | gog | mog |
|---------|-----|-----|-----|
| Calendar events | `--start`, `--duration` | Same | `--from`, `--to` |
| Task priority | `-p, --priority` | Same | `--important` |
| Output format | `--json`, `--plain` | Same | Same |
| Max results | `--max` | Same | Same |

---

## 🗂️ Configuration

| File | Purpose |
|------|---------|
| `~/.config/sog/config.json` | Account settings |
| System keychain | Passwords (secure) |

**Environment Variables:**

| Variable | Description |
|----------|-------------|
| `SOG_ACCOUNT` | Default account email |

---

## ✅ Tested Providers

| Provider | IMAP/SMTP | CalDAV | CardDAV | WebDAV |
|----------|-----------|--------|---------|--------|
| **Fastmail** | ✅ | ✅ | ✅ | ✅ |

*Other standards-compliant providers should work but have not been tested yet.*

---

## 📄 License

MIT

---

## 👨‍💻 Developed By

**[visionik](mailto:visionik@pobox.com)** and **Vinston 🐺** ([Clawdbot](https://github.com/clawdbot/clawdbot)) using the visionik.md framework/skill.


## [Inlined Source Files]

### Taskfile.yml

```yaml
version: '3'

vars:
  BINARY: sog
  MAIN: ./cmd/sog

tasks:
  default:
    desc: Show available tasks
    cmds:
      - task --list

  build:
    desc: Build the binary
    cmds:
      - go build -o {{.BINARY}} {{.MAIN}}

  install:
    desc: Install to $GOPATH/bin
    cmds:
      - go install {{.MAIN}}

  fmt:
    desc: Format code
    cmds:
      - gofmt -s -w .
      - goimports -w .

  lint:
    desc: Run linters
    cmds:
      - go vet ./...
      - staticcheck ./... || true

  test:
    desc: Run tests
    cmds:
      - go test -v ./...

  test:coverage:
    desc: Run unit tests with coverage
    cmds:
      - go test -coverprofile=coverage.out ./...
      - go tool cover -func=coverage.out
      - go tool cover -html=coverage.out -o coverage.html

  test:integration:
    desc: Run integration tests (requires GreenMail)
    cmds:
      - go test -tags=integration -v ./...

  test:all:
    desc: Run all tests with coverage (target ≥85%)
    cmds:
      - go test -tags=integration -coverprofile=coverage.out ./...
      - go tool cover -func=coverage.out
      - go tool cover -html=coverage.out -o coverage.html

  quality:
    desc: Run all quality checks
    cmds:
      - task: fmt
      - task: lint
      - task: test

  check:
    desc: Pre-commit checks (fmt + lint + test)
    cmds:
      - task: quality

  clean:
    desc: Clean build artifacts
    cmds:
      - rm -f {{.BINARY}} coverage.out coverage.html

  deps:
    desc: Download and tidy dependencies
    cmds:
      - go mod download
      - go mod tidy

  completions:
    desc: Generate shell completions
    cmds:
      - mkdir -p completions
      - ./sog --help-man > completions/sog.1 2>/dev/null || true
      - echo "# Bash: source completions/sog.bash"
      - echo "# Zsh:  source completions/sog.zsh"
      - echo "# Fish: source completions/sog.fish"
```

### _meta.json

```json
{
  "owner": "visionik",
  "slug": "sogcli",
  "displayName": "Sog",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1769419088020,
    "commit": "https://github.com/clawdbot/skills/commit/d31034d0375bc33f20abaf49b010d359d8b6991a"
  },
  "history": []
}
```

### cmd/sog/main.go

```go
// sog - Standards Ops Gadget
//
// Open-standards CLI for mail, calendar, contacts, tasks, and files.
// IMAP/SMTP/CalDAV/CardDAV/WebDAV alternative to gog (Google) and mog (Microsoft).
package main

import (
	"fmt"
	"os"

	"github.com/alecthomas/kong"
	"github.com/visionik/sogcli/internal/cli"
)

var version = "dev"

func main() {
	// Handle --ai-help before kong parsing
	for _, arg := range os.Args[1:] {
		if arg == "--ai-help" || arg == "-ai-help" {
			fmt.Println(cli.AIHelpText)
			os.Exit(0)
		}
	}

	var root cli.Root
	ctx := kong.Parse(&root,
		kong.Name("sog"),
		kong.Description("Standards Ops Gadget — IMAP/SMTP/CalDAV/CardDAV/WebDAV CLI"),
		kong.UsageOnError(),
		kong.Vars{
			"version": version,
		},
		kong.PostBuild(func(k *kong.Kong) error {
			// Add --ai-help to the help text manually
			return nil
		}),
	)

	err := ctx.Run(&root)
	if err != nil {
		fmt.Fprintf(os.Stderr, "error: %v\n", err)
		os.Exit(1)
	}
}
```

### internal/caldav/client.go

```go
// Package caldav provides a CalDAV client for calendar operations.
package caldav

import (
	"context"
	"fmt"
	"net/http"
	"strings"
	"time"

	"github.com/emersion/go-ical"
	"github.com/emersion/go-webdav"
	"github.com/emersion/go-webdav/caldav"
)

// Client wraps a CalDAV client with convenience methods.
type Client struct {
	client   *caldav.Client
	email    string
	calURL   string
	calendar *caldav.Calendar
}

// Config holds CalDAV connection configuration.
type Config struct {
	URL      string // CalDAV server URL
	Email    string // Account email (for auth)
	Password string // Account password
}

// Task represents a VTODO task.
type Task struct {
	UID         string    `json:"uid"`
	Summary     string    `json:"summary"`
	Description string    `json:"description,omitempty"`
	Due         time.Time `json:"due,omitempty"`
	Start       time.Time `json:"start,omitempty"`
	Completed   time.Time `json:"completed,omitempty"`
	Status      string    `json:"status"` // NEEDS-ACTION, IN-PROCESS, COMPLETED, CANCELLED
	Priority    int       `json:"priority,omitempty"` // 1-9, 1=highest
	Percent     int       `json:"percent,omitempty"`  // 0-100
	Categories  []string  `json:"categories,omitempty"`
	ETag        string    `json:"etag,omitempty"`
}

// TaskStatus constants
const (
	TaskStatusNeedsAction = "NEEDS-ACTION"
	TaskStatusInProcess   = "IN-PROCESS"
	TaskStatusCompleted   = "COMPLETED"
	TaskStatusCancelled   = "CANCELLED"
)

// Event represents a calendar event.
type Event struct {
	UID         string    `json:"uid"`
	Summary     string    `json:"summary"`
	Description string    `json:"description,omitempty"`
	Location    string    `json:"location,omitempty"`
	Start       time.Time `json:"start"`
	End         time.Time `json:"end"`
	AllDay      bool      `json:"all_day,omitempty"`
	Organizer   string    `json:"organizer,omitempty"`
	Attendees   []string  `json:"attendees,omitempty"`
	Status      string    `json:"status,omitempty"`
	URL         string    `json:"url,omitempty"`
	ETag        string    `json:"etag,omitempty"`
}

// Calendar represents a calendar.
type Calendar struct {
	Path        string `json:"path"`
	Name        string `json:"name"`
	Description string `json:"description,omitempty"`
	Color       string `json:"color,omitempty"`
}

// Connect establishes a connection to a CalDAV server.
func Connect(cfg Config) (*Client, error) {
	httpClient := webdav.HTTPClientWithBasicAuth(http.DefaultClient, cfg.Email, cfg.Password)

	client, err := caldav.NewClient(httpClient, cfg.URL)
	if err != nil {
		return nil, fmt.Errorf("failed to create CalDAV client: %w", err)
	}

	return &Client{
		client: client,
		email:  cfg.Email,
		calURL: cfg.URL,
	}, nil
}

// Close closes the client connection.
func (c *Client) Close() error {
	// CalDAV is stateless HTTP, nothing to close
	return nil
}

// FindCalendars discovers available calendars.
func (c *Client) FindCalendars(ctx context.Context) ([]Calendar, error) {
	// First find the calendar home set
	principal, err := c.client.FindCurrentUserPrincipal(ctx)
	if err != nil {
		return nil, fmt.Errorf("failed to find principal: %w", err)
	}

	homeSet, err := c.client.FindCalendarHomeSet(ctx, principal)
	if err != nil {
		return nil, fmt.Errorf("failed to find calendar home set: %w", err)
	}

	cals, err := c.client.FindCalendars(ctx, homeSet)
	if err != nil {
		return nil, fmt.Errorf("failed to find calendars: %w", err)
	}

	result := make([]Calendar, 0, len(cals))
	for _, cal := range cals {
		result = append(result, Calendar{
			Path:        cal.Path,
			Name:        cal.Name,
			Description: cal.Description,
		})
	}
	return result, nil
}

// ListEvents retrieves events from a calendar within a time range.
func (c *Client) ListEvents(ctx context.Context, calPath string, start, end time.Time) ([]Event, error) {
	query := &caldav.CalendarQuery{
		CompRequest: caldav.CalendarCompRequest{
			Name: "VCALENDAR",
			Props: []string{
				"VERSION",
			},
			Comps: []caldav.CalendarCompRequest{{
				Name: "VEVENT",
				Props: []string{
					"UID",
					"SUMMARY",
					"DESCRIPTION",
					"LOCATION",
					"DTSTART",
					"DTEND",
					"ORGANIZER",
					"ATTENDEE",
					"STATUS",
					"URL",
				},
			}},
		},
		CompFilter: caldav.CompFilter{
			Name: "VCALENDAR",
			Comps: []caldav.CompFilter{{
				Name:  "VEVENT",
				Start: start,
				End:   end,
			}},
		},
	}

	objects, err := c.client.QueryCalendar(ctx, calPath, query)
	if err != nil {
		return nil, fmt.Errorf("failed to query calendar: %w", err)
	}

	events := make([]Event, 0, len(objects))
	for _, obj := range objects {
		event, err := parseICalEvent(obj.Data)
		if err != nil {
			continue // Skip malformed events
		}
		event.ETag = obj.ETag
		events = append(events, *event)
	}

	return events, nil
}

// GetEvent retrieves a single event by UID.
func (c *Client) GetEvent(ctx context.Context, calPath, uid string) (*Event, error) {
	// Query for the specific UID
	query := &caldav.CalendarQuery{
		CompRequest: caldav.CalendarCompRequest{
			Name: "VCALENDAR",
			Comps: []caldav.CalendarCompRequest{{
				Name: "VEVENT",
			}},
		},
		CompFilter: caldav.CompFilter{
			Name: "VCALENDAR",
			Comps: []caldav.CompFilter{{
				Name: "VEVENT",
				Props: []caldav.PropFilter{{
					Name:      "UID",
					TextMatch: &caldav.TextMatch{Text: uid},
				}},
			}},
		},
	}

	objects, err := c.client.QueryCalendar(ctx, calPath, query)
	if err != nil {
		return nil, fmt.Errorf("failed to query calendar: %w", err)
	}

	if len(objects) == 0 {
		return nil, fmt.Errorf("event not found: %s", uid)
	}

	event, err := parseICalEvent(objects[0].Data)
	if err != nil {
		return nil, err
	}
	event.ETag = objects[0].ETag
	return event, nil
}

// CreateEvent creates a new event.
func (c *Client) CreateEvent(ctx context.Context, calPath string, event *Event) error {
	cal := createICalEvent(event)
	_, err := c.client.PutCalendarObject(ctx, calPath+"/"+event.UID+".ics", cal)
	if err != nil {
		return fmt.Errorf("failed to create event: %w", err)
	}
	return nil
}

// UpdateEvent updates an existing event.
func (c *Client) UpdateEvent(ctx context.Context, calPath string, event *Event) error {
	cal := createICalEvent(event)
	_, err := c.client.PutCalendarObject(ctx, calPath+"/"+event.UID+".ics", cal)
	if err != nil {
		return fmt.Errorf("failed to update event: %w", err)
	}
	return nil
}

// DeleteEvent deletes an event.
func (c *Client) DeleteEvent(ctx context.Context, calPath, uid string) error {
	err := c.client.RemoveAll(ctx, calPath+"/"+uid+".ics")
	if err != nil {
		return fmt.Errorf("failed to delete event: %w", err)
	}
	return nil
}

// Tasks

// ListTasks retrieves tasks from a calendar/task list.
func (c *Client) ListTasks(ctx context.Context, calPath string, includeCompleted bool) ([]Task, error) {
	query := &caldav.CalendarQuery{
		CompRequest: caldav.CalendarCompRequest{
			Name: "VCALENDAR",
			Comps: []caldav.CalendarCompRequest{{
				Name: "VTODO",
				Props: []string{
					"UID", "SUMMARY", "DESCRIPTION", "DUE", "DTSTART",
					"COMPLETED", "STATUS", "PRIORITY", "PERCENT-COMPLETE", "CATEGORIES",
				},
			}},
		},
		CompFilter: caldav.CompFilter{
			Name: "VCALENDAR",
			Comps: []caldav.CompFilter{{
				Name: "VTODO",
			}},
		},
	}

	objects, err := c.client.QueryCalendar(ctx, calPath, query)
	if err != nil {
		return nil, fmt.Errorf("failed to query tasks: %w", err)
	}

	tasks := make([]Task, 0, len(objects))
	for _, obj := range objects {
		task, err := parseICalTask(obj.Data)
		if err != nil {
			continue
		}
		// Filter completed if requested
		if !includeCompleted && task.Status == TaskStatusCompleted {
			continue
		}
		task.ETag = obj.ETag
		tasks = append(tasks, *task)
	}

	return tasks, nil
}

// GetTask retrieves a single task by UID.
func (c *Client) GetTask(ctx context.Context, calPath, uid string) (*Task, error) {
	// Use findTaskByUID which iterates through all tasks
	// This is more compatible with various CalDAV servers
	return c.findTaskByUID(ctx, calPath, uid)
}

// CreateTask creates a new task.
func (c *Client) CreateTask(ctx context.Context, calPath string, task *Task) error {
	cal := createICalTask(task)
	_, err := c.client.PutCalendarObject(ctx, calPath+"/"+task.UID+".ics", cal)
	if err != nil {
		return fmt.Errorf("failed to create task: %w", err)
	}
	return nil
}

// UpdateTask updates an existing task.
func (c *Client) UpdateTask(ctx context.Context, calPath string, task *Task) error {
	cal := createICalTask(task)
	_, err := c.client.PutCalendarObject(ctx, calPath+"/"+task.UID+".ics", cal)
	if err != nil {
		return fmt.Errorf("failed to update task: %w", err)
	}
	return nil
}

// DeleteTask deletes a task.
func (c *Client) DeleteTask(ctx context.Context, calPath, uid string) error {
	err := c.client.RemoveAll(ctx, calPath+"/"+uid+".ics")
	if err != nil {
		return fmt.Errorf("failed to delete task: %w", err)
	}
	return nil
}

// CompleteTask marks a task as completed.
func (c *Client) CompleteTask(ctx context.Context, calPath, uid string) error {
	task, err := c.findTaskByUID(ctx, calPath, uid)
	if err != nil {
		return err
	}
	task.Status = TaskStatusCompleted
	task.Completed = time.Now()
	task.Percent = 100
	return c.UpdateTask(ctx, calPath, task)
}

// UncompleteTask marks a task as not completed.
func (c *Client) UncompleteTask(ctx context.Context, calPath, uid string) error {
	task, err := c.findTaskByUID(ctx, calPath, uid)
	if err != nil {
		return err
	}
	task.Status = TaskStatusNeedsAction
	task.Completed = time.Time{}
	task.Percent = 0
	return c.UpdateTask(ctx, calPath, task)
}

// findTaskByUID finds a task by iterating through all tasks.
// This is a workaround for servers that don't support PropFilter well.
func (c *Client) findTaskByUID(ctx context.Context, calPath, uid string) (*Task, error) {
	tasks, err := c.ListTasks(ctx, calPath, true)
	if err != nil {
		return nil, err
	}
	for _, t := range tasks {
		if t.UID == uid {
			return &t, nil
		}
	}
	return nil, fmt.Errorf("task not found: %s", uid)
}

// parseICalEvent parses an iCalendar VEVENT into an Event.
func parseICalEvent(cal *ical.Calendar) (*Event, error) {
	if cal == nil {
		return nil, fmt.Errorf("nil calendar data")
	}

	for _, child := range cal.Children {
		if child.Name != ical.CompEvent {
			continue
		}

		event := &Event{}

		// UID
		if prop := child.Props.Get(ical.PropUID); prop != nil {
			event.UID = prop.Value
		}

		// Summary
		if prop := child.Props.Get(ical.PropSummary); prop != nil {
			event.Summary = prop.Value
		}

		// Description
		if prop := child.Props.Get(ical.PropDescription); prop != nil {
			event.Description = prop.Value
		}

		// Location
		if prop := child.Props.Get(ical.PropLocation); prop != nil {
			event.Location = prop.Value
		}

		// Organizer
		if prop := child.Props.Get(ical.PropOrganizer); prop != nil {
			event.Organizer = strings.TrimPrefix(prop.Value, "mailto:")
		}

		// Status
		if prop := child.Props.Get(ical.PropStatus); prop != nil {
			event.Status = prop.Value
		}

		// URL
		if prop := child.Props.Get(ical.PropURL); prop != nil {
			event.URL = prop.Value
		}

		// Start time
		if prop := child.Props.Get(ical.PropDateTimeStart); prop != nil {
			t, err := prop.DateTime(time.Local)
			if err == nil {
				event.Start = t
			}
			// Check for all-day event (VALUE=DATE)
			if param := prop.Params.Get(ical.ParamValue); param == "DATE" {
				event.AllDay = true
			}
		}

		// End time
		if prop := child.Props.Get(ical.PropDateTimeEnd); prop != nil {
			t, err := prop.DateTime(time.Local)
			if err == nil {
				event.End = t
			}
		} else if prop := child.Props.Get(ical.PropDuration); prop != nil {
			// Handle DURATION property instead of DTEND
			dur, err := prop.Duration()
			if err == nil && !event.Start.IsZero() {
				event.End = event.Start.Add(dur)
			}
		}

		// Attendees
		for _, prop := range child.Props[ical.PropAttendee] {
			attendee := strings.TrimPrefix(prop.Value, "mailto:")
			event.Attendees = append(event.Attendees, attendee)
		}

		return event, nil
	}

	return nil, fmt.Errorf("no VEVENT found in calendar data")
}

// createICalEvent creates an iCalendar from an Event.
func createICalEvent(event *Event) *ical.Calendar {
	cal := ical.NewCalendar()
	cal.Props.SetText(ical.PropVersion, "2.0")
	cal.Props.SetText(ical.PropProductID, "-//sog//CalDAV Client//EN")

	vevent := ical.NewComponent(ical.CompEvent)
	vevent.Props.SetText(ical.PropUID, event.UID)
	vevent.Props.SetText(ical.PropSummary, event.Summary)

	if event.Description != "" {
		vevent.Props.SetText(ical.PropDescription, event.Description)
	}
	if event.Location != "" {
		vevent.Props.SetText(ical.PropLocation, event.Location)
	}
	if event.URL != "" {
		vevent.Props.SetText(ical.PropURL, event.URL)
	}
	if event.Status != "" {
		vevent.Props.SetText(ical.PropStatus, event.Status)
	}

	// Start and end times
	if event.AllDay {
		startProp := ical.NewProp(ical.PropDateTimeStart)
		startProp.SetDate(event.Start)
		vevent.Props.Set(startProp)

		endProp := ical.NewProp(ical.PropDateTimeEnd)
		endProp.SetDate(event.End)
		vevent.Props.Set(endProp)
	} else {
		startProp := ical.NewProp(ical.PropDateTimeStart)
		startProp.SetDateTime(event.Start)
		vevent.Props.Set(startProp)

		endProp := ical.NewProp(ical.PropDateTimeEnd)
		endProp.SetDateTime(event.End)
		vevent.Props.Set(endProp)
	}

	if event.Organizer != "" {
		vevent.Props.SetText(ical.PropOrganizer, "mailto:"+event.Organizer)
	}

	for _, attendee := range event.Attendees {
		prop := ical.NewProp(ical.PropAttendee)
		prop.Value = "mailto:" + attendee
		vevent.Props.Add(prop)
	}

	// DTSTAMP is required
	dtstamp := ical.NewProp(ical.PropDateTimeStamp)
	dtstamp.SetDateTime(time.Now().UTC())
	vevent.Props.Set(dtstamp)

	cal.Children = append(cal.Children, vevent)
	return cal
}

// parseICalTask parses an iCalendar VTODO into a Task.
func parseICalTask(cal *ical.Calendar) (*Task, error) {
	if cal == nil {
		return nil, fmt.Errorf("nil calendar data")
	}

	for _, child := range cal.Children {
		if child.Name != ical.CompToDo {
			continue
		}

		task := &Task{
			Status: TaskStatusNeedsAction, // Default
		}

		// UID
		if prop := child.Props.Get(ical.PropUID); prop != nil {
			task.UID = prop.Value
		}

		// Summary
		if prop := child.Props.Get(ical.PropSummary); prop != nil {
			task.Summary = prop.Value
		}

		// Description
		if prop := child.Props.Get(ical.PropDescription); prop != nil {
			task.Description = prop.Value
		}

		// Status
		if prop := child.Props.Get(ical.PropStatus); prop != nil {
			task.Status = prop.Value
		}

		// Priority (1-9, 1=highest)
		if prop := child.Props.Get(ical.PropPriority); prop != nil {
			fmt.Sscanf(prop.Value, "%d", &task.Priority)
		}

		// Percent complete
		if prop := child.Props.Get(ical.PropPercentComplete); prop != nil {
			fmt.Sscanf(prop.Value, "%d", &task.Percent)
		}

		// Due date
		if prop := child.Props.Get(ical.PropDue); prop != nil {
			t, err := prop.DateTime(time.Local)
			if err == nil {
				task.Due = t
			}
		}

		// Start date
		if prop := child.Props.Get(ical.PropDateTimeStart); prop != nil {
			t, err := prop.DateTime(time.Local)
			if err == nil {
				task.Start = t
			}
		}

		// Completed date
		if prop := child.Props.Get(ical.PropCompleted); prop != nil {
			t, err := prop.DateTime(time.Local)
			if err == nil {
				task.Completed = t
			}
		}

		// Categories
		if prop := child.Props.Get(ical.PropCategories); prop != nil {
			task.Categories = strings.Split(prop.Value, ",")
		}

		return task, nil
	}

	return nil, fmt.Errorf("no VTODO found in calendar data")
}

// createICalTask creates an iCalendar from a Task.
func createICalTask(task *Task) *ical.Calendar {
	cal := ical.NewCalendar()
	cal.Props.SetText(ical.PropVersion, "2.0")
	cal.Props.SetText(ical.PropProductID, "-//sog//CalDAV Client//EN")

	vtodo := ical.NewComponent(ical.CompToDo)
	vtodo.Props.SetText(ical.PropUID, task.UID)
	vtodo.Props.SetText(ical.PropSummary, task.Summary)

	if task.Description != "" {
		vtodo.Props.SetText(ical.PropDescription, task.Description)
	}

	if task.Status != "" {
		vtodo.Props.SetText(ical.PropStatus, task.Status)
	}

	if task.Priority > 0 {
		priProp := ical.NewProp(ical.PropPriority)
		priProp.Value = fmt.Sprintf("%d", task.Priority)
		vtodo.Props.Set(priProp)
	}

	if task.Percent > 0 {
		pctProp := ical.NewProp(ical.PropPercentComplete)
		pctProp.Value = fmt.Sprintf("%d", task.Percent)
		vtodo.Props.Set(pctProp)
	}

	// Due date
	if !task.Due.IsZero() {
		dueProp := ical.NewProp(ical.PropDue)
		dueProp.SetDateTime(task.Due)
		vtodo.Props.Set(dueProp)
	}

	// Start date
	if !task.Start.IsZero() {
		startProp := ical.NewProp(ical.PropDateTimeStart)
		startProp.SetDateTime(task.Start)
		vtodo.Props.Set(startProp)
	}

	// Completed date
	if !task.Completed.IsZero() {
		completedProp := ical.NewProp(ical.PropCompleted)
		completedProp.SetDateTime(task.Completed)
		vtodo.Props.Set(completedProp)
	}

	// Categories
	if len(task.Categories) > 0 {
		vtodo.Props.SetText(ical.PropCategories, strings.Join(task.Categories, ","))
	}

	// DTSTAMP is required
	dtstamp := ical.NewProp(ical.PropDateTimeStamp)
	dtstamp.SetDateTime(time.Now().UTC())
	vtodo.Props.Set(dtstamp)

	cal.Children = append(cal.Children, vtodo)
	return cal
}
```

### internal/caldav/client_test.go

```go
package caldav

import (
	"strings"
	"testing"
	"time"

	"github.com/emersion/go-ical"
	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestParseICalEvent(t *testing.T) {
	tests := []struct {
		name     string
		icalData string
		want     *Event
		wantErr  bool
	}{
		{
			name: "simple event",
			icalData: `BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Test//Test//EN
BEGIN:VEVENT
UID:test-123@example.com
SUMMARY:Team Meeting
DESCRIPTION:Weekly sync
LOCATION:Conference Room A
DTSTART:20260115T100000Z
DTEND:20260115T110000Z
STATUS:CONFIRMED
END:VEVENT
END:VCALENDAR`,
			want: &Event{
				UID:         "test-123@example.com",
				Summary:     "Team Meeting",
				Description: "Weekly sync",
				Location:    "Conference Room A",
				Status:      "CONFIRMED",
				AllDay:      false,
			},
			wantErr: false,
		},
		{
			name: "all-day event",
			icalData: `BEGIN:VCALENDAR
VERSION:2.0
BEGIN:VEVENT
UID:allday-456@example.com
SUMMARY:Holiday
DTSTART;VALUE=DATE:20260125
DTEND;VALUE=DATE:20260126
END:VEVENT
END:VCALENDAR`,
			want: &Event{
				UID:     "allday-456@example.com",
				Summary: "Holiday",
				AllDay:  true,
			},
			wantErr: false,
		},
		{
			name: "event with attendees",
			icalData: `BEGIN:VCALENDAR
VERSION:2.0
BEGIN:VEVENT
UID:meeting-789@example.com
SUMMARY:Review
ORGANIZER:mailto:boss@example.com
ATTENDEE:mailto:alice@example.com
ATTENDEE:mailto:bob@example.com
DTSTART:20260120T140000Z
DTEND:20260120T150000Z
END:VEVENT
END:VCALENDAR`,
			want: &Event{
				UID:       "meeting-789@example.com",
				Summary:   "Review",
				Organizer: "boss@example.com",
				Attendees: []string{"alice@example.com", "bob@example.com"},
				AllDay:    false,
			},
			wantErr: false,
		},
		{
			name: "empty calendar",
			icalData: `BEGIN:VCALENDAR
VERSION:2.0
END:VCALENDAR`,
			want:    nil,
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cal, err := ical.NewDecoder(strings.NewReader(tt.icalData)).Decode()
			require.NoError(t, err)

			got, err := parseICalEvent(cal)
			if tt.wantErr {
				assert.Error(t, err)
				return
			}
			require.NoError(t, err)

			assert.Equal(t, tt.want.UID, got.UID)
			assert.Equal(t, tt.want.Summary, got.Summary)
			assert.Equal(t, tt.want.Description, got.Description)
			assert.Equal(t, tt.want.Location, got.Location)
			assert.Equal(t, tt.want.Status, got.Status)
			assert.Equal(t, tt.want.AllDay, got.AllDay)
			assert.Equal(t, tt.want.Organizer, got.Organizer)
			assert.Equal(t, tt.want.Attendees, got.Attendees)
		})
	}
}

func TestParseICalEvent_NilCalendar(t *testing.T) {
	_, err := parseICalEvent(nil)
	assert.Error(t, err)
	assert.Contains(t, err.Error(), "nil calendar")
}

func TestCreateICalEvent(t *testing.T) {
	tests := []struct {
		name  string
		event *Event
	}{
		{
			name: "simple event",
			event: &Event{
				UID:         "create-test-1@sog",
				Summary:     "Test Event",
				Description: "A test event",
				Location:    "Test Location",
				Start:       time.Date(2026, 1, 15, 10, 0, 0, 0, time.UTC),
				End:         time.Date(2026, 1, 15, 11, 0, 0, 0, time.UTC),
				AllDay:      false,
			},
		},
		{
			name: "all-day event",
			event: &Event{
				UID:     "create-test-2@sog",
				Summary: "All Day Event",
				Start:   time.Date(2026, 1, 20, 0, 0, 0, 0, time.UTC),
				End:     time.Date(2026, 1, 21, 0, 0, 0, 0, time.UTC),
				AllDay:  true,
			},
		},
		{
			name: "event with attendees",
			event: &Event{
				UID:       "create-test-3@sog",
				Summary:   "Meeting",
				Start:     time.Date(2026, 1, 18, 14, 0, 0, 0, time.UTC),
				End:       time.Date(2026, 1, 18, 15, 0, 0, 0, time.UTC),
				Organizer: "organizer@example.com",
				Attendees: []string{"a@example.com", "b@example.com"},
				Status:    "CONFIRMED",
			},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cal := createICalEvent(tt.event)
			require.NotNil(t, cal)

			// Verify it round-trips
			parsed, err := parseICalEvent(cal)
			require.NoError(t, err)

			assert.Equal(t, tt.event.UID, parsed.UID)
			assert.Equal(t, tt.event.Summary, parsed.Summary)
			assert.Equal(t, tt.event.Description, parsed.Description)
			assert.Equal(t, tt.event.Location, parsed.Location)
			assert.Equal(t, tt.event.AllDay, parsed.AllDay)
			assert.Equal(t, tt.event.Organizer, parsed.Organizer)
			assert.Equal(t, tt.event.Attendees, parsed.Attendees)
		})
	}
}

func TestCalendar_String(t *testing.T) {
	cal := Calendar{
		Path:        "/calendars/user/default",
		Name:        "My Calendar",
		Description: "Personal calendar",
	}

	assert.Equal(t, "/calendars/user/default", cal.Path)
	assert.Equal(t, "My Calendar", cal.Name)
	assert.Equal(t, "Personal calendar", cal.Description)
}

func TestEvent_Fields(t *testing.T) {
	event := Event{
		UID:         "test-uid",
		Summary:     "Test Summary",
		Description: "Test Description",
		Location:    "Test Location",
		Start:       time.Date(2026, 1, 15, 10, 0, 0, 0, time.UTC),
		End:         time.Date(2026, 1, 15, 11, 0, 0, 0, time.UTC),
		AllDay:      false,
		Organizer:   "org@example.com",
		Attendees:   []string{"a@example.com", "b@example.com"},
		Status:      "CONFIRMED",
		URL:         "https://example.com/event",
		ETag:        `"etag-123"`,
	}

	assert.Equal(t, "test-uid", event.UID)
	assert.Equal(t, "Test Summary", event.Summary)
	assert.Equal(t, "Test Description", event.Description)
	assert.Equal(t, "Test Location", event.Location)
	assert.Equal(t, time.Hour, event.End.Sub(event.Start))
	assert.False(t, event.AllDay)
	assert.Equal(t, "org@example.com", event.Organizer)
	assert.Len(t, event.Attendees, 2)
	assert.Equal(t, "CONFIRMED", event.Status)
	assert.Equal(t, "https://example.com/event", event.URL)
	assert.Equal(t, `"etag-123"`, event.ETag)
}

func TestConfig_Fields(t *testing.T) {
	cfg := Config{
		URL:      "https://caldav.example.com/",
		Email:    "user@example.com",
		Password: "secret",
	}

	assert.Equal(t, "https://caldav.example.com/", cfg.URL)
	assert.Equal(t, "user@example.com", cfg.Email)
	assert.Equal(t, "secret", cfg.Password)
}
```

### internal/carddav/client.go

```go
// Package carddav provides a CardDAV client for contact operations.
package carddav

import (
	"context"
	"fmt"
	"net/http"
	"strings"

	"github.com/emersion/go-vcard"
	"github.com/emersion/go-webdav"
	"github.com/emersion/go-webdav/carddav"
)

// Client wraps a CardDAV client with convenience methods.
type Client struct {
	client *carddav.Client
	email  string
	url    string
}

// Config holds CardDAV connection configuration.
type Config struct {
	URL      string // CardDAV server URL
	Email    string // Account email (for auth)
	Password string // Account password
}

// Contact represents a contact/vCard.
type Contact struct {
	UID         string   `json:"uid"`
	FullName    string   `json:"full_name"`
	FirstName   string   `json:"first_name,omitempty"`
	LastName    string   `json:"last_name,omitempty"`
	Emails      []string `json:"emails,omitempty"`
	Phones      []string `json:"phones,omitempty"`
	Org         string   `json:"org,omitempty"`
	Title       string   `json:"title,omitempty"`
	Note        string   `json:"note,omitempty"`
	Birthday    string   `json:"birthday,omitempty"`
	Addresses   []string `json:"addresses,omitempty"`
	URL         string   `json:"url,omitempty"`
	ETag        string   `json:"etag,omitempty"`
}

// AddressBook represents an address book.
type AddressBook struct {
	Path        string `json:"path"`
	Name        string `json:"name"`
	Description string `json:"description,omitempty"`
}

// Connect establishes a connection to a CardDAV server.
func Connect(cfg Config) (*Client, error) {
	httpClient := webdav.HTTPClientWithBasicAuth(http.DefaultClient, cfg.Email, cfg.Password)

	client, err := carddav.NewClient(httpClient, cfg.URL)
	if err != nil {
		return nil, fmt.Errorf("failed to create CardDAV client: %w", err)
	}

	return &Client{
		client: client,
		email:  cfg.Email,
		url:    cfg.URL,
	}, nil
}

// Close closes the client connection.
func (c *Client) Close() error {
	// CardDAV is stateless HTTP, nothing to close
	return nil
}

// FindAddressBooks discovers available address books.
func (c *Client) FindAddressBooks(ctx context.Context) ([]AddressBook, error) {
	// First find the address book home set
	principal, err := c.client.FindCurrentUserPrincipal(ctx)
	if err != nil {
		return nil, fmt.Errorf("failed to find principal: %w", err)
	}

	homeSet, err := c.client.FindAddressBookHomeSet(ctx, principal)
	if err != nil {
		return nil, fmt.Errorf("failed to find address book home set: %w", err)
	}

	books, err := c.client.FindAddressBooks(ctx, homeSet)
	if err != nil {
		return nil, fmt.Errorf("failed to find address books: %w", err)
	}

	result := make([]AddressBook, 0, len(books))
	for _, book := range books {
		result = append(result, AddressBook{
			Path:        book.Path,
			Name:        book.Name,
			Description: book.Description,
		})
	}
	return result, nil
}

// ListContacts retrieves all contacts from an address book.
func (c *Client) ListContacts(ctx context.Context, bookPath string) ([]Contact, error) {
	query := &carddav.AddressBookQuery{
		DataRequest: carddav.AddressDataRequest{
			Props: []string{
				vcard.FieldUID,
				vcard.FieldFormattedName,
				vcard.FieldName,
				vcard.FieldEmail,
				vcard.FieldTelephone,
				vcard.FieldOrganization,
				vcard.FieldTitle,
				vcard.FieldNote,
				vcard.FieldBirthday,
				vcard.FieldAddress,
				vcard.FieldURL,
			},
		},
	}

	objects, err := c.client.QueryAddressBook(ctx, bookPath, query)
	if err != nil {
		return nil, fmt.Errorf("failed to query address book: %w", err)
	}

	contacts := make([]Contact, 0, len(objects))
	for _, obj := range objects {
		contact := parseVCard(obj.Card)
		contact.ETag = obj.ETag
		contacts = append(contacts, contact)
	}

	return contacts, nil
}

// GetContact retrieves a single contact by UID.
func (c *Client) GetContact(ctx context.Context, bookPath, uid string) (*Contact, error) {
	query := &carddav.AddressBookQuery{
		DataRequest: carddav.AddressDataRequest{
			AllProp: true,
		},
		PropFilters: []carddav.PropFilter{{
			Name:        vcard.FieldUID,
			TextMatches: []carddav.TextMatch{{Text: uid}},
		}},
	}

	objects, err := c.client.QueryAddressBook(ctx, bookPath, query)
	if err != nil {
		return nil, fmt.Errorf("failed to query address book: %w", err)
	}

	if len(objects) == 0 {
		return nil, fmt.Errorf("contact not found: %s", uid)
	}

	contact := parseVCard(objects[0].Card)
	contact.ETag = objects[0].ETag
	return &contact, nil
}

// SearchContacts searches for contacts matching a query.
func (c *Client) SearchContacts(ctx context.Context, bookPath, searchQuery string) ([]Contact, error) {
	query := &carddav.AddressBookQuery{
		DataRequest: carddav.AddressDataRequest{
			AllProp: true,
		},
		PropFilters: []carddav.PropFilter{{
			Name:        vcard.FieldFormattedName,
			TextMatches: []carddav.TextMatch{{Text: searchQuery, MatchType: carddav.MatchContains}},
		}},
	}

	objects, err := c.client.QueryAddressBook(ctx, bookPath, query)
	if err != nil {
		return nil, fmt.Errorf("failed to search address book: %w", err)
	}

	contacts := make([]Contact, 0, len(objects))
	for _, obj := range objects {
		contact := parseVCard(obj.Card)
		contact.ETag = obj.ETag
		contacts = append(contacts, contact)
	}

	return contacts, nil
}

// CreateContact creates a new contact.
func (c *Client) CreateContact(ctx context.Context, bookPath string, contact *Contact) error {
	card := createVCard(contact)
	_, err := c.client.PutAddressObject(ctx, bookPath+"/"+contact.UID+".vcf", card)
	if err != nil {
		return fmt.Errorf("failed to create contact: %w", err)
	}
	return nil
}

// UpdateContact updates an existing contact.
func (c *Client) UpdateContact(ctx context.Context, bookPath string, contact *Contact) error {
	card := createVCard(contact)
	_, err := c.client.PutAddressObject(ctx, bookPath+"/"+contact.UID+".vcf", card)
	if err != nil {
		return fmt.Errorf("failed to update contact: %w", err)
	}
	return nil
}

// DeleteContact deletes a contact.
func (c *Client) DeleteContact(ctx context.Context, bookPath, uid string) error {
	err := c.client.RemoveAll(ctx, bookPath+"/"+uid+".vcf")
	if err != nil {
		return fmt.Errorf("failed to delete contact: %w", err)
	}
	return nil
}

// parseVCard parses a vCard into a Contact.
func parseVCard(card vcard.Card) Contact {
	contact := Contact{}

	// UID
	if field := card.Get(vcard.FieldUID); field != nil {
		contact.UID = field.Value
	}

	// Full name (FN)
	if field := card.Get(vcard.FieldFormattedName); field != nil {
		contact.FullName = field.Value
	}

	// Structured name (N) - format: Family;Given;Additional;Prefix;Suffix
	if field := card.Get(vcard.FieldName); field != nil {
		parts := strings.Split(field.Value, ";")
		if len(parts) >= 1 {
			contact.LastName = parts[0]
		}
		if len(parts) >= 2 {
			contact.FirstName = parts[1]
		}
	}

	// Emails
	for _, field := range card[vcard.FieldEmail] {
		contact.Emails = append(contact.Emails, field.Value)
	}

	// Phones
	for _, field := range card[vcard.FieldTelephone] {
		contact.Phones = append(contact.Phones, field.Value)
	}

	// Organization
	if field := card.Get(vcard.FieldOrganization); field != nil {
		contact.Org = field.Value
	}

	// Title
	if field := card.Get(vcard.FieldTitle); field != nil {
		contact.Title = field.Value
	}

	// Note
	if field := card.Get(vcard.FieldNote); field != nil {
		contact.Note = field.Value
	}

	// Birthday
	if field := card.Get(vcard.FieldBirthday); field != nil {
		contact.Birthday = field.Value
	}

	// Addresses
	for _, field := range card[vcard.FieldAddress] {
		addr := field.Value
		// Format address nicely if it has semicolons (vCard format)
		addr = strings.ReplaceAll(addr, ";", ", ")
		addr = strings.Trim(addr, ", ")
		if addr != "" {
			contact.Addresses = append(contact.Addresses, addr)
		}
	}

	// URL
	if field := card.Get(vcard.FieldURL); field != nil {
		contact.URL = field.Value
	}

	return contact
}

// createVCard creates a vCard from a Contact.
func createVCard(contact *Contact) vcard.Card {
	card := make(vcard.Card)

	// Version (required)
	card.SetValue(vcard.FieldVersion, "4.0")

	// UID
	card.SetValue(vcard.FieldUID, contact.UID)

	// Full name (FN) - required
	if contact.FullName != "" {
		card.SetValue(vcard.FieldFormattedName, contact.FullName)
	} else if contact.FirstName != "" || contact.LastName != "" {
		card.SetValue(vcard.FieldFormattedName, strings.TrimSpace(contact.FirstName+" "+contact.LastName))
	}

	// Structured name (N)
	if contact.FirstName != "" || contact.LastName != "" {
		nameField := &vcard.Field{
			Value: contact.LastName + ";" + contact.FirstName + ";;;",
		}
		card.Set(vcard.FieldName, nameField)
	}

	// Emails
	for _, email := range contact.Emails {
		field := &vcard.Field{Value: email}
		card.Add(vcard.FieldEmail, field)
	}

	// Phones
	for _, phone := range contact.Phones {
		field := &vcard.Field{Value: phone}
		card.Add(vcard.FieldTelephone, field)
	}

	// Organization
	if contact.Org != "" {
		card.SetValue(vcard.FieldOrganization, contact.Org)
	}

	// Title
	if contact.Title != "" {
		card.SetValue(vcard.FieldTitle, contact.Title)
	}

	// Note
	if contact.Note != "" {
		card.SetValue(vcard.FieldNote, contact.Note)
	}

	// Birthday
	if contact.Birthday != "" {
		card.SetValue(vcard.FieldBirthday, contact.Birthday)
	}

	// Addresses
	for _, addr := range contact.Addresses {
		field := &vcard.Field{Value: addr}
		card.Add(vcard.FieldAddress, field)
	}

	// URL
	if contact.URL != "" {
		card.SetValue(vcard.FieldURL, contact.URL)
	}

	return card
}
```

### internal/cli/auth.go

```go
package cli

import (
	"fmt"

	"github.com/visionik/sogcli/internal/config"
	"github.com/visionik/sogcli/internal/discover"
	"github.com/visionik/sogcli/internal/imap"
	"github.com/visionik/sogcli/internal/smtp"
)

// AuthCmd handles account management.
type AuthCmd struct {
	Add      AuthAddCmd      `cmd:"" help:"Add an IMAP/SMTP account"`
	List     AuthListCmd     `cmd:"" help:"List configured accounts"`
	Test     AuthTestCmd     `cmd:"" help:"Test account connection"`
	Remove   AuthRemoveCmd   `cmd:"" help:"Remove an account"`
	Password AuthPasswordCmd `cmd:"" help:"Set protocol-specific passwords"`
}

// AuthAddCmd adds a new account.
type AuthAddCmd struct {
	Email      string `arg:"" help:"Email address for the account"`
	IMAPHost   string `help:"IMAP server hostname" name:"imap-host"`
	IMAPPort   int    `help:"IMAP server port" name:"imap-port" default:"993"`
	SMTPHost   string `help:"SMTP server hostname" name:"smtp-host"`
	SMTPPort   int    `help:"SMTP server port" name:"smtp-port" default:"587"`
	CalDAVURL  string `help:"CalDAV server URL (e.g., https://caldav.example.com/)" name:"caldav-url"`
	CardDAVURL string `help:"CardDAV server URL (e.g., https://carddav.example.com/)" name:"carddav-url"`
	WebDAVURL  string `help:"WebDAV server URL (e.g., https://webdav.example.com/)" name:"webdav-url"`
	Password   string `help:"Password (will prompt if not provided)"`
	Discover   bool   `help:"Auto-discover servers from DNS"`
	Insecure   bool   `help:"Skip TLS certificate verification"`
	NoTLS      bool   `help:"Disable TLS (plain text connection)" name:"no-tls"`
	Storage    string `help:"Password storage: keychain or file" default:"keychain" enum:"keychain,file"`
}

// Run executes the auth add command.
func (c *AuthAddCmd) Run(root *Root) error {
	// Set storage type
	if c.Storage == "file" {
		config.SetStorageType(config.StorageFile)
	} else {
		config.SetStorageType(config.StorageKeyring)
	}

	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	// Save storage preference
	cfg.Storage = c.Storage

	// Auto-discover if --discover flag set
	if c.Discover {
		fmt.Printf("Auto-discovering servers for %s...\n", c.Email)
		result, err := discover.Discover(c.Email)
		if err != nil {
			return fmt.Errorf("auto-discover failed: %w", err)
		}
		if result.IMAP != nil && c.IMAPHost == "" {
			c.IMAPHost = result.IMAP.Host
			c.IMAPPort = result.IMAP.Port
			fmt.Printf("  IMAP: %s:%d\n", c.IMAPHost, c.IMAPPort)
		}
		if result.SMTP != nil && c.SMTPHost == "" {
			c.SMTPHost = result.SMTP.Host
			c.SMTPPort = result.SMTP.Port
			fmt.Printf("  SMTP: %s:%d\n", c.SMTPHost, c.SMTPPort)
		}
	}

	// Validate required fields
	if c.IMAPHost == "" {
		return fmt.Errorf("--imap-host is required (or use --discover)")
	}
	if c.SMTPHost == "" {
		return fmt.Errorf("--smtp-host is required (or use --discover)")
	}

	// TODO: Prompt for password if not provided
	if c.Password == "" {
		return fmt.Errorf("--password is required (keyring integration coming soon)")
	}

	acct := config.Account{
		Email: c.Email,
		IMAP: config.ServerConfig{
			Host:     c.IMAPHost,
			Port:     c.IMAPPort,
			TLS:      !c.NoTLS,
			Insecure: c.Insecure,
			NoTLS:    c.NoTLS,
		},
		SMTP: config.ServerConfig{
			Host:     c.SMTPHost,
			Port:     c.SMTPPort,
			TLS:      !c.NoTLS,
			StartTLS: !c.NoTLS,
			Insecure: c.Insecure,
			NoTLS:    c.NoTLS,
		},
		CalDAV: config.CalDAVConfig{
			URL: c.CalDAVURL,
		},
		CardDAV: config.CardDAVConfig{
			URL: c.CardDAVURL,
		},
		WebDAV: config.WebDAVConfig{
			URL: c.WebDAVURL,
		},
	}

	if err := cfg.AddAccount(acct, c.Password); err != nil {
		return fmt.Errorf("failed to add account: %w", err)
	}

	fmt.Printf("Added account: %s (storage: %s)\n", c.Email, c.Storage)
	return nil
}

// AuthListCmd lists configured accounts.
type AuthListCmd struct{}

// Run executes the auth list command.
func (c *AuthListCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	accounts := cfg.ListAccounts()
	if len(accounts) == 0 {
		fmt.Println("No accounts configured. Use 'sog auth add' to add one.")
		return nil
	}

	for _, acct := range accounts {
		marker := "  "
		if acct.Email == cfg.DefaultAccount {
			marker = "* "
		}
		extras := ""
		if acct.CalDAV.URL != "" {
			extras += ", CalDAV: ✓"
		}
		if acct.CardDAV.URL != "" {
			extras += ", CardDAV: ✓"
		}
		if acct.WebDAV.URL != "" {
			extras += ", WebDAV: ✓"
		}
		fmt.Printf("%s%s (IMAP: %s:%d, SMTP: %s:%d%s)\n",
			marker, acct.Email,
			acct.IMAP.Host, acct.IMAP.Port,
			acct.SMTP.Host, acct.SMTP.Port,
			extras)
	}

	return nil
}

// AuthTestCmd tests account connection.
type AuthTestCmd struct {
	Email string `arg:"" optional:"" help:"Account to test (default: default account)"`
}

// Run executes the auth test command.
func (c *AuthTestCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := c.Email
	if email == "" {
		email = root.Account
	}
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified and no default set")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	fmt.Printf("Testing %s...\n", email)

	// Test IMAP
	fmt.Printf("  IMAP %s:%d... ", acct.IMAP.Host, acct.IMAP.Port)
	imapClient, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		fmt.Printf("FAILED: %v\n", err)
	} else {
		fmt.Println("OK")
		imapClient.Close()
	}

	// Test SMTP
	fmt.Printf("  SMTP %s:%d... ", acct.SMTP.Host, acct.SMTP.Port)
	smtpClient := smtp.NewClient(smtp.Config{
		Host:     acct.SMTP.Host,
		Port:     acct.SMTP.Port,
		TLS:      acct.SMTP.TLS,
		StartTLS: acct.SMTP.StartTLS,
		Insecure: acct.SMTP.Insecure,
		NoTLS:    acct.SMTP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err := smtpClient.TestConnection(); err != nil {
		fmt.Printf("FAILED: %v\n", err)
	} else {
		fmt.Println("OK")
	}

	return nil
}

// AuthRemoveCmd removes an account.
type AuthRemoveCmd struct {
	Email string `arg:"" help:"Account to remove"`
	// Note: Uses global --force flag for confirmation skip
}

// Run executes the auth remove command.
func (c *AuthRemoveCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	// TODO: Confirmation prompt if not --force

	if err := cfg.RemoveAccount(c.Email); err != nil {
		return err
	}

	fmt.Printf("Removed account: %s\n", c.Email)
	return nil
}

// AuthPasswordCmd sets protocol-specific passwords.
type AuthPasswordCmd struct {
	Email   string `arg:"" help:"Account email"`
	IMAP    string `help:"Password for IMAP" name:"imap"`
	SMTP    string `help:"Password for SMTP" name:"smtp"`
	CalDAV  string `help:"Password for CalDAV" name:"caldav"`
	CardDAV string `help:"Password for CardDAV" name:"carddav"`
	WebDAV  string `help:"Password for WebDAV" name:"webdav"`
	Default string `help:"Default password (used when protocol-specific not set)" name:"default"`
}

// Run executes the auth password command.
func (c *AuthPasswordCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	// Verify account exists
	if _, err := cfg.GetAccount(c.Email); err != nil {
		return err
	}

	var set []string

	if c.Default != "" {
		if err := config.SetPassword(c.Email, c.Default); err != nil {
			return fmt.Errorf("failed to set default password: %w", err)
		}
		set = append(set, "default")
	}
	if c.IMAP != "" {
		if err := config.SetPasswordForProtocol(c.Email, config.ProtocolIMAP, c.IMAP); err != nil {
			return fmt.Errorf("failed to set IMAP password: %w", err)
		}
		set = append(set, "imap")
	}
	if c.SMTP != "" {
		if err := config.SetPasswordForProtocol(c.Email, config.ProtocolSMTP, c.SMTP); err != nil {
			return fmt.Errorf("failed to set SMTP password: %w", err)
		}
		set = append(set, "smtp")
	}
	if c.CalDAV != "" {
		if err := config.SetPasswordForProtocol(c.Email, config.ProtocolCalDAV, c.CalDAV); err != nil {
			return fmt.Errorf("failed to set CalDAV password: %w", err)
		}
		set = append(set, "caldav")
	}
	if c.CardDAV != "" {
		if err := config.SetPasswordForProtocol(c.Email, config.ProtocolCardDAV, c.CardDAV); err != nil {
			return fmt.Errorf("failed to set CardDAV password: %w", err)
		}
		set = append(set, "carddav")
	}
	if c.WebDAV != "" {
		if err := config.SetPasswordForProtocol(c.Email, config.ProtocolWebDAV, c.WebDAV); err != nil {
			return fmt.Errorf("failed to set WebDAV password: %w", err)
		}
		set = append(set, "webdav")
	}

	if len(set) == 0 {
		return fmt.Errorf("no passwords specified. Use --default, --imap, --smtp, --caldav, --carddav, or --webdav")
	}

	fmt.Printf("Set passwords for %s: %v\n", c.Email, set)
	return nil
}
```

### internal/cli/cal.go

```go
package cli

import (
	"context"
	"fmt"
	"strings"
	"time"

	"github.com/visionik/sogcli/internal/caldav"
	"github.com/visionik/sogcli/internal/config"
)

// CalCmd handles calendar operations.
type CalCmd struct {
	List      CalListCmd      `cmd:"" aliases:"events" help:"List events"`
	Get       CalGetCmd       `cmd:"" aliases:"event" help:"Get event details"`
	Search    CalSearchCmd    `cmd:"" help:"Search events"`
	Today     CalTodayCmd     `cmd:"" help:"Today's events"`
	Week      CalWeekCmd      `cmd:"" help:"This week's events"`
	Create    CalCreateCmd    `cmd:"" help:"Create an event"`
	Update    CalUpdateCmd    `cmd:"" help:"Update an event"`
	Delete    CalDeleteCmd    `cmd:"" help:"Delete an event"`
	Calendars CalCalendarsCmd `cmd:"" help:"List calendars"`
}

// CalListCmd lists events in a calendar.
type CalListCmd struct {
	Calendar string `arg:"" optional:"" help:"Calendar path (default: primary)"`
	From     string `help:"Start date (YYYY-MM-DD or relative: today, tomorrow)" default:"today"`
	To       string `help:"End date (YYYY-MM-DD or relative: +7d, +30d)" default:"+30d"`
	Max      int    `help:"Maximum events to return" default:"50"`
}

// Run executes the cal list command.
func (c *CalListCmd) Run(root *Root) error {
	client, calPath, err := getCalDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.Calendar != "" {
		calPath = c.Calendar
	}

	start, err := parseDate(c.From)
	if err != nil {
		return fmt.Errorf("invalid --from date: %w", err)
	}
	end, err := parseDate(c.To)
	if err != nil {
		return fmt.Errorf("invalid --to date: %w", err)
	}

	ctx := context.Background()
	events, err := client.ListEvents(ctx, calPath, start, end)
	if err != nil {
		return fmt.Errorf("failed to list events: %w", err)
	}

	if len(events) == 0 {
		fmt.Println("No events found.")
		return nil
	}

	// Limit results
	if c.Max > 0 && len(events) > c.Max {
		events = events[:c.Max]
	}

	if root.JSON {
		return outputEventsJSON(events)
	}

	return outputEventsTable(events)
}

// CalTodayCmd lists today's events.
type CalTodayCmd struct {
	Calendar string `arg:"" optional:"" help:"Calendar path (default: primary)"`
}

// Run executes the cal today command.
func (c *CalTodayCmd) Run(root *Root) error {
	cmd := &CalListCmd{
		Calendar: c.Calendar,
		From:     "today",
		To:       "tomorrow",
	}
	return cmd.Run(root)
}

// CalWeekCmd lists this week's events.
type CalWeekCmd struct {
	Calendar string `arg:"" optional:"" help:"Calendar path (default: primary)"`
}

// Run executes the cal week command.
func (c *CalWeekCmd) Run(root *Root) error {
	cmd := &CalListCmd{
		Calendar: c.Calendar,
		From:     "today",
		To:       "+7d",
	}
	return cmd.Run(root)
}

// CalGetCmd gets event details.
type CalGetCmd struct {
	UID      string `arg:"" help:"Event UID"`
	Calendar string `help:"Calendar path (default: primary)"`
}

// Run executes the cal get command.
func (c *CalGetCmd) Run(root *Root) error {
	client, calPath, err := getCalDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.Calendar != "" {
		calPath = c.Calendar
	}

	ctx := context.Background()
	event, err := client.GetEvent(ctx, calPath, c.UID)
	if err != nil {
		return fmt.Errorf("failed to get event: %w", err)
	}

	if root.JSON {
		return outputEventsJSON([]caldav.Event{*event})
	}

	return outputEventDetail(event)
}

// CalSearchCmd searches events.
type CalSearchCmd struct {
	Query    string `arg:"" help:"Search query (matches title, description, location)"`
	Calendar string `help:"Calendar path (default: primary)"`
	From     string `help:"Start date" default:"today"`
	To       string `help:"End date" default:"+365d"`
	Max      int    `help:"Maximum results" default:"50"`
}

// Run executes the cal search command.
func (c *CalSearchCmd) Run(root *Root) error {
	client, calPath, err := getCalDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.Calendar != "" {
		calPath = c.Calendar
	}

	from, err := parseDate(c.From)
	if err != nil {
		return fmt.Errorf("invalid --from: %w", err)
	}
	to, err := parseDate(c.To)
	if err != nil {
		return fmt.Errorf("invalid --to: %w", err)
	}

	ctx := context.Background()
	events, err := client.ListEvents(ctx, calPath, from, to)
	if err != nil {
		return fmt.Errorf("failed to list events: %w", err)
	}

	// Filter by query
	query := strings.ToLower(c.Query)
	var matches []caldav.Event
	for _, e := range events {
		if strings.Contains(strings.ToLower(e.Summary), query) ||
			strings.Contains(strings.ToLower(e.Description), query) ||
			strings.Contains(strings.ToLower(e.Location), query) {
			matches = append(matches, e)
			if len(matches) >= c.Max {
				break
			}
		}
	}

	if len(matches) == 0 {
		fmt.Println("No matching events found.")
		return nil
	}

	if root.JSON {
		return outputEventsJSON(matches)
	}

	return outputEventsTable(matches)
}

// CalCreateCmd creates an event.
type CalCreateCmd struct {
	Title       string   `arg:"" help:"Event title"`
	Start       string   `help:"Start time (YYYY-MM-DDTHH:MM or YYYY-MM-DD for all-day)" required:""`
	End         string   `help:"End time (YYYY-MM-DDTHH:MM or YYYY-MM-DD for all-day)"`
	Duration    string   `help:"Duration (e.g., 1h, 30m) - alternative to --end"`
	Location    string   `help:"Event location"`
	Description string   `help:"Event description"`
	Calendar    string   `help:"Calendar path (default: primary)"`
	Attendees   []string `help:"Attendee email addresses"`
}

// Run executes the cal create command.
func (c *CalCreateCmd) Run(root *Root) error {
	client, calPath, err := getCalDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.Calendar != "" {
		calPath = c.Calendar
	}

	start, allDay, err := parseDateTime(c.Start)
	if err != nil {
		return fmt.Errorf("invalid --start: %w", err)
	}

	var end time.Time
	if c.End != "" {
		end, _, err = parseDateTime(c.End)
		if err != nil {
			return fmt.Errorf("invalid --end: %w", err)
		}
	} else if c.Duration != "" {
		dur, err := time.ParseDuration(c.Duration)
		if err != nil {
			return fmt.Errorf("invalid --duration: %w", err)
		}
		end = start.Add(dur)
	} else if allDay {
		end = start.AddDate(0, 0, 1)
	} else {
		end = start.Add(1 * time.Hour)
	}

	event := &caldav.Event{
		UID:         generateUID(),
		Summary:     c.Title,
		Start:       start,
		End:         end,
		AllDay:      allDay,
		Location:    c.Location,
		Description: c.Description,
		Attendees:   c.Attendees,
	}

	ctx := context.Background()
	if err := client.CreateEvent(ctx, calPath, event); err != nil {
		return fmt.Errorf("failed to create event: %w", err)
	}

	if root.JSON {
		return outputEventsJSON([]caldav.Event{*event})
	}

	fmt.Printf("Created event: %s (%s)\n", event.Summary, event.UID)
	return nil
}

// CalUpdateCmd updates an event.
type CalUpdateCmd struct {
	UID         string `arg:"" help:"Event UID"`
	Title       string `help:"New title"`
	Start       string `help:"New start time"`
	End         string `help:"New end time"`
	Location    string `help:"New location"`
	Description string `help:"New description"`
	Calendar    string `help:"Calendar path (default: primary)"`
}

// Run executes the cal update command.
func (c *CalUpdateCmd) Run(root *Root) error {
	client, calPath, err := getCalDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.Calendar != "" {
		calPath = c.Calendar
	}

	ctx := context.Background()
	event, err := client.GetEvent(ctx, calPath, c.UID)
	if err != nil {
		return fmt.Errorf("failed to get event: %w", err)
	}

	// Apply updates
	if c.Title != "" {
		event.Summary = c.Title
	}
	if c.Start != "" {
		start, allDay, err := parseDateTime(c.Start)
		if err != nil {
			return fmt.Errorf("invalid --start: %w", err)
		}
		event.Start = start
		event.AllDay = allDay
	}
	if c.End != "" {
		end, _, err := parseDateTime(c.End)
		if err != nil {
			return fmt.Errorf("invalid --end: %w", err)
		}
		event.End = end
	}
	if c.Location != "" {
		event.Location = c.Location
	}
	if c.Description != "" {
		event.Description = c.Description
	}

	if err := client.UpdateEvent(ctx, calPath, event); err != nil {
		return fmt.Errorf("failed to update event: %w", err)
	}

	fmt.Printf("Updated event: %s\n", c.UID)
	return nil
}

// CalDeleteCmd deletes an event.
type CalDeleteCmd struct {
	UID      string `arg:"" help:"Event UID"`
	Calendar string `help:"Calendar path (default: primary)"`
}

// Run executes the cal delete command.
func (c *CalDeleteCmd) Run(root *Root) error {
	client, calPath, err := getCalDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.Calendar != "" {
		calPath = c.Calendar
	}

	ctx := context.Background()
	if err := client.DeleteEvent(ctx, calPath, c.UID); err != nil {
		return fmt.Errorf("failed to delete event: %w", err)
	}

	fmt.Printf("Deleted event: %s\n", c.UID)
	return nil
}

// CalCalendarsCmd lists available calendars.
type CalCalendarsCmd struct{}

// Run executes the cal calendars command.
func (c *CalCalendarsCmd) Run(root *Root) error {
	client, _, err := getCalDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	calendars, err := client.FindCalendars(ctx)
	if err != nil {
		return fmt.Errorf("failed to list calendars: %w", err)
	}

	if len(calendars) == 0 {
		fmt.Println("No calendars found.")
		return nil
	}

	if root.JSON {
		return outputCalendarsJSON(calendars)
	}

	fmt.Printf("%-40s %s\n", "PATH", "NAME")
	for _, cal := range calendars {
		fmt.Printf("%-40s %s\n", cal.Path, cal.Name)
	}
	return nil
}

// getCalDAVClient creates a CalDAV client from config.
func getCalDAVClient(root *Root) (*caldav.Client, string, error) {
	cfg, err := config.Load()
	if err != nil {
		return nil, "", fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return nil, "", fmt.Errorf("no account specified. Use --account or set a default")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return nil, "", err
	}

	if acct.CalDAV.URL == "" {
		return nil, "", fmt.Errorf("no CalDAV URL configured for %s. Run: sog auth add %s --caldav-url <url>", email, email)
	}

	password, err := cfg.GetPasswordForProtocol(email, config.ProtocolCalDAV)
	if err != nil {
		return nil, "", fmt.Errorf("failed to get password: %w", err)
	}

	client, err := caldav.Connect(caldav.Config{
		URL:      acct.CalDAV.URL,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return nil, "", fmt.Errorf("failed to connect to CalDAV: %w", err)
	}

	return client, acct.CalDAV.DefaultCalendar, nil
}

// parseDate parses a date string (YYYY-MM-DD, today, tomorrow, +Nd).
func parseDate(s string) (time.Time, error) {
	now := time.Now()
	today := time.Date(now.Year(), now.Month(), now.Day(), 0, 0, 0, 0, now.Location())

	switch strings.ToLower(s) {
	case "today":
		return today, nil
	case "tomorrow":
		return today.AddDate(0, 0, 1), nil
	case "yesterday":
		return today.AddDate(0, 0, -1), nil
	}

	// Relative: +Nd
	if strings.HasPrefix(s, "+") && strings.HasSuffix(s, "d") {
		var days int
		if _, err := fmt.Sscanf(s, "+%dd", &days); err == nil {
			return today.AddDate(0, 0, days), nil
		}
	}

	// ISO date
	t, err := time.Parse("2006-01-02", s)
	if err != nil {
		return time.Time{}, fmt.Errorf("invalid date format: %s (use YYYY-MM-DD, today, tomorrow, or +Nd)", s)
	}
	return t, nil
}

// parseDateTime parses a datetime string (YYYY-MM-DDTHH:MM or YYYY-MM-DD).
func parseDateTime(s string) (time.Time, bool, error) {
	// Try full datetime first
	t, err := time.Parse("2006-01-02T15:04", s)
	if err == nil {
		return t, false, nil
	}

	// Try date only (all-day event)
	t, err = time.Parse("2006-01-02", s)
	if err == nil {
		return t, true, nil
	}

	return time.Time{}, false, fmt.Errorf("invalid datetime format: %s (use YYYY-MM-DDTHH:MM or YYYY-MM-DD)", s)
}

// generateUID generates a unique identifier for an event.
func generateUID() string {
	return fmt.Sprintf("%d@sog", time.Now().UnixNano())
}

// outputEventsJSON outputs events as JSON.
func outputEventsJSON(events []caldav.Event) error {
	for _, e := range events {
		fmt.Printf(`{"uid":"%s","summary":"%s","start":"%s","end":"%s","location":"%s","all_day":%t}`+"\n",
			e.UID, e.Summary, e.Start.Format(time.RFC3339), e.End.Format(time.RFC3339), e.Location, e.AllDay)
	}
	return nil
}

// outputEventsTable outputs events as a table.
func outputEventsTable(events []caldav.Event) error {
	fmt.Printf("%-20s %-12s %-8s %s\n", "DATE", "TIME", "DURATION", "SUMMARY")
	for _, e := range events {
		date := e.Start.Format("2006-01-02 Mon")
		var timeStr, durStr string
		if e.AllDay {
			timeStr = "all-day"
			durStr = ""
		} else {
			timeStr = e.Start.Format("15:04")
			// Handle missing or invalid end time
			if e.End.IsZero() || e.End.Before(e.Start) {
				durStr = "-"
			} else {
				dur := e.End.Sub(e.Start)
				if dur.Hours() >= 1 {
					durStr = fmt.Sprintf("%.0fh", dur.Hours())
				} else {
					durStr = fmt.Sprintf("%.0fm", dur.Minutes())
				}
			}
		}
		summary := e.Summary
		if len(summary) > 40 {
			summary = summary[:37] + "..."
		}
		fmt.Printf("%-20s %-12s %-8s %s\n", date, timeStr, durStr, summary)
	}
	return nil
}

// outputEventDetail outputs a single event in detail.
func outputEventDetail(event *caldav.Event) error {
	fmt.Printf("UID:         %s\n", event.UID)
	fmt.Printf("Summary:     %s\n", event.Summary)
	if event.AllDay {
		fmt.Printf("Date:        %s (all day)\n", event.Start.Format("2006-01-02 Mon"))
	} else {
		fmt.Printf("Start:       %s\n", event.Start.Format("2006-01-02 15:04 Mon"))
		fmt.Printf("End:         %s\n", event.End.Format("2006-01-02 15:04 Mon"))
		fmt.Printf("Duration:    %s\n", event.End.Sub(event.Start))
	}
	if event.Location != "" {
		fmt.Printf("Location:    %s\n", event.Location)
	}
	if event.Description != "" {
		fmt.Printf("Description: %s\n", event.Description)
	}
	if event.Organizer != "" {
		fmt.Printf("Organizer:   %s\n", event.Organizer)
	}
	if len(event.Attendees) > 0 {
		fmt.Printf("Attendees:   %s\n", strings.Join(event.Attendees, ", "))
	}
	if event.Status != "" {
		fmt.Printf("Status:      %s\n", event.Status)
	}
	return nil
}

// outputCalendarsJSON outputs calendars as JSON.
func outputCalendarsJSON(calendars []caldav.Calendar) error {
	for _, c := range calendars {
		fmt.Printf(`{"path":"%s","name":"%s","description":"%s"}`+"\n", c.Path, c.Name, c.Description)
	}
	return nil
}
```

### internal/cli/contacts.go

```go
package cli

import (
	"context"
	"fmt"
	"strings"
	"time"

	"github.com/visionik/sogcli/internal/carddav"
	"github.com/visionik/sogcli/internal/config"
)

// ContactsCmd handles contact operations.
type ContactsCmd struct {
	List   ContactsListCmd   `cmd:"" help:"List contacts"`
	Get    ContactsGetCmd    `cmd:"" help:"Get contact details"`
	Search ContactsSearchCmd `cmd:"" help:"Search contacts"`
	Create ContactsCreateCmd `cmd:"" help:"Create a contact"`
	Update ContactsUpdateCmd `cmd:"" help:"Update a contact"`
	Delete ContactsDeleteCmd `cmd:"" help:"Delete a contact"`
	Books  ContactsBooksCmd  `cmd:"" name:"books" help:"List address books"`
}

// ContactsListCmd lists contacts in an address book.
type ContactsListCmd struct {
	AddressBook string `arg:"" optional:"" help:"Address book path (default: primary)"`
	Max         int    `help:"Maximum contacts to return" default:"100"`
}

// Run executes the contacts list command.
func (c *ContactsListCmd) Run(root *Root) error {
	client, bookPath, err := getCardDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.AddressBook != "" {
		bookPath = c.AddressBook
	}

	ctx := context.Background()
	contacts, err := client.ListContacts(ctx, bookPath)
	if err != nil {
		return fmt.Errorf("failed to list contacts: %w", err)
	}

	if len(contacts) == 0 {
		fmt.Println("No contacts found.")
		return nil
	}

	// Limit results
	if c.Max > 0 && len(contacts) > c.Max {
		contacts = contacts[:c.Max]
	}

	if root.JSON {
		return outputContactsJSON(contacts)
	}

	return outputContactsTable(contacts)
}

// ContactsGetCmd gets contact details.
type ContactsGetCmd struct {
	UID         string `arg:"" help:"Contact UID"`
	AddressBook string `help:"Address book path (default: primary)"`
}

// Run executes the contacts get command.
func (c *ContactsGetCmd) Run(root *Root) error {
	client, bookPath, err := getCardDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.AddressBook != "" {
		bookPath = c.AddressBook
	}

	ctx := context.Background()
	contact, err := client.GetContact(ctx, bookPath, c.UID)
	if err != nil {
		return fmt.Errorf("failed to get contact: %w", err)
	}

	if root.JSON {
		return outputContactsJSON([]carddav.Contact{*contact})
	}

	return outputContactDetail(contact)
}

// ContactsSearchCmd searches for contacts.
type ContactsSearchCmd struct {
	Query       string `arg:"" help:"Search query (name)"`
	AddressBook string `help:"Address book path (default: primary)"`
}

// Run executes the contacts search command.
func (c *ContactsSearchCmd) Run(root *Root) error {
	client, bookPath, err := getCardDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.AddressBook != "" {
		bookPath = c.AddressBook
	}

	ctx := context.Background()
	contacts, err := client.SearchContacts(ctx, bookPath, c.Query)
	if err != nil {
		return fmt.Errorf("failed to search contacts: %w", err)
	}

	if len(contacts) == 0 {
		fmt.Println("No contacts found.")
		return nil
	}

	if root.JSON {
		return outputContactsJSON(contacts)
	}

	return outputContactsTable(contacts)
}

// ContactsCreateCmd creates a contact.
type ContactsCreateCmd struct {
	Name        string   `arg:"" help:"Full name"`
	Email       []string `help:"Email addresses" short:"e"`
	Phone       []string `help:"Phone numbers" short:"p"`
	Org         string   `help:"Organization"`
	Title       string   `help:"Job title"`
	Note        string   `help:"Note"`
	AddressBook string   `help:"Address book path (default: primary)"`
}

// Run executes the contacts create command.
func (c *ContactsCreateCmd) Run(root *Root) error {
	client, bookPath, err := getCardDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.AddressBook != "" {
		bookPath = c.AddressBook
	}

	// Parse name into first/last
	firstName, lastName := parseName(c.Name)

	contact := &carddav.Contact{
		UID:       generateContactUID(),
		FullName:  c.Name,
		FirstName: firstName,
		LastName:  lastName,
		Emails:    c.Email,
		Phones:    c.Phone,
		Org:       c.Org,
		Title:     c.Title,
		Note:      c.Note,
	}

	ctx := context.Background()
	if err := client.CreateContact(ctx, bookPath, contact); err != nil {
		return fmt.Errorf("failed to create contact: %w", err)
	}

	if root.JSON {
		return outputContactsJSON([]carddav.Contact{*contact})
	}

	fmt.Printf("Created contact: %s (%s)\n", contact.FullName, contact.UID)
	return nil
}

// ContactsUpdateCmd updates a contact.
type ContactsUpdateCmd struct {
	UID         string   `arg:"" help:"Contact UID"`
	Name        string   `help:"Full name"`
	Email       []string `help:"Email addresses (replaces existing)" short:"e"`
	Phone       []string `help:"Phone numbers (replaces existing)" short:"p"`
	Org         string   `help:"Organization"`
	Title       string   `help:"Job title"`
	Note        string   `help:"Note"`
	AddressBook string   `help:"Address book path (default: primary)"`
}

// Run executes the contacts update command.
func (c *ContactsUpdateCmd) Run(root *Root) error {
	client, bookPath, err := getCardDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.AddressBook != "" {
		bookPath = c.AddressBook
	}

	ctx := context.Background()
	contact, err := client.GetContact(ctx, bookPath, c.UID)
	if err != nil {
		return fmt.Errorf("failed to get contact: %w", err)
	}

	// Apply updates
	if c.Name != "" {
		contact.FullName = c.Name
		contact.FirstName, contact.LastName = parseName(c.Name)
	}
	if len(c.Email) > 0 {
		contact.Emails = c.Email
	}
	if len(c.Phone) > 0 {
		contact.Phones = c.Phone
	}
	if c.Org != "" {
		contact.Org = c.Org
	}
	if c.Title != "" {
		contact.Title = c.Title
	}
	if c.Note != "" {
		contact.Note = c.Note
	}

	if err := client.UpdateContact(ctx, bookPath, contact); err != nil {
		return fmt.Errorf("failed to update contact: %w", err)
	}

	fmt.Printf("Updated contact: %s\n", c.UID)
	return nil
}

// ContactsDeleteCmd deletes a contact.
type ContactsDeleteCmd struct {
	UID         string `arg:"" help:"Contact UID"`
	AddressBook string `help:"Address book path (default: primary)"`
}

// Run executes the contacts delete command.
func (c *ContactsDeleteCmd) Run(root *Root) error {
	client, bookPath, err := getCardDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.AddressBook != "" {
		bookPath = c.AddressBook
	}

	ctx := context.Background()
	if err := client.DeleteContact(ctx, bookPath, c.UID); err != nil {
		return fmt.Errorf("failed to delete contact: %w", err)
	}

	fmt.Printf("Deleted contact: %s\n", c.UID)
	return nil
}

// ContactsBooksCmd lists available address books.
type ContactsBooksCmd struct{}

// Run executes the contacts books command.
func (c *ContactsBooksCmd) Run(root *Root) error {
	client, _, err := getCardDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	books, err := client.FindAddressBooks(ctx)
	if err != nil {
		return fmt.Errorf("failed to list address books: %w", err)
	}

	if len(books) == 0 {
		fmt.Println("No address books found.")
		return nil
	}

	if root.JSON {
		return outputAddressBooksJSON(books)
	}

	fmt.Printf("%-50s %s\n", "PATH", "NAME")
	for _, book := range books {
		fmt.Printf("%-50s %s\n", book.Path, book.Name)
	}
	return nil
}

// getCardDAVClient creates a CardDAV client from config.
func getCardDAVClient(root *Root) (*carddav.Client, string, error) {
	cfg, err := config.Load()
	if err != nil {
		return nil, "", fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return nil, "", fmt.Errorf("no account specified. Use --account or set a default")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return nil, "", err
	}

	if acct.CardDAV.URL == "" {
		return nil, "", fmt.Errorf("no CardDAV URL configured for %s. Run: sog auth add %s --carddav-url <url>", email, email)
	}

	password, err := cfg.GetPasswordForProtocol(email, config.ProtocolCardDAV)
	if err != nil {
		return nil, "", fmt.Errorf("failed to get password: %w", err)
	}

	client, err := carddav.Connect(carddav.Config{
		URL:      acct.CardDAV.URL,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return nil, "", fmt.Errorf("failed to connect to CardDAV: %w", err)
	}

	return client, acct.CardDAV.DefaultAddressBook, nil
}

// parseName splits a full name into first and last name.
func parseName(fullName string) (first, last string) {
	parts := strings.Fields(fullName)
	if len(parts) == 0 {
		return "", ""
	}
	if len(parts) == 1 {
		return parts[0], ""
	}
	return parts[0], strings.Join(parts[1:], " ")
}

// generateContactUID generates a unique identifier for a contact.
func generateContactUID() string {
	return fmt.Sprintf("%d@sog", time.Now().UnixNano())
}

// outputContactsJSON outputs contacts as JSON.
func outputContactsJSON(contacts []carddav.Contact) error {
	for _, c := range contacts {
		emails := strings.Join(c.Emails, ",")
		phones := strings.Join(c.Phones, ",")
		fmt.Printf(`{"uid":"%s","full_name":"%s","emails":"%s","phones":"%s","org":"%s"}`+"\n",
			c.UID, c.FullName, emails, phones, c.Org)
	}
	return nil
}

// outputContactsTable outputs contacts as a table.
func outputContactsTable(contacts []carddav.Contact) error {
	fmt.Printf("%-30s %-30s %-20s\n", "NAME", "EMAIL", "PHONE")
	for _, c := range contacts {
		name := c.FullName
		if len(name) > 30 {
			name = name[:27] + "..."
		}
		email := ""
		if len(c.Emails) > 0 {
			email = c.Emails[0]
		}
		if len(email) > 30 {
			email = email[:27] + "..."
		}
		phone := ""
		if len(c.Phones) > 0 {
			phone = c.Phones[0]
		}
		fmt.Printf("%-30s %-30s %-20s\n", name, email, phone)
	}
	return nil
}

// outputContactDetail outputs a single contact in detail.
func outputContactDetail(contact *carddav.Contact) error {
	fmt.Printf("UID:       %s\n", contact.UID)
	fmt.Printf("Name:      %s\n", contact.FullName)
	if contact.FirstName != "" || contact.LastName != "" {
		fmt.Printf("           (First: %s, Last: %s)\n", contact.FirstName, contact.LastName)
	}
	if len(contact.Emails) > 0 {
		fmt.Printf("Email:     %s\n", strings.Join(contact.Emails, ", "))
	}
	if len(contact.Phones) > 0 {
		fmt.Printf("Phone:     %s\n", strings.Join(contact.Phones, ", "))
	}
	if contact.Org != "" {
		fmt.Printf("Org:       %s\n", contact.Org)
	}
	if contact.Title != "" {
		fmt.Printf("Title:     %s\n", contact.Title)
	}
	if len(contact.Addresses) > 0 {
		fmt.Printf("Address:   %s\n", strings.Join(contact.Addresses, "; "))
	}
	if contact.Birthday != "" {
		fmt.Printf("Birthday:  %s\n", contact.Birthday)
	}
	if contact.Note != "" {
		fmt.Printf("Note:      %s\n", contact.Note)
	}
	if contact.URL != "" {
		fmt.Printf("URL:       %s\n", contact.URL)
	}
	return nil
}

// outputAddressBooksJSON outputs address books as JSON.
func outputAddressBooksJSON(books []carddav.AddressBook) error {
	for _, b := range books {
		fmt.Printf(`{"path":"%s","name":"%s","description":"%s"}`+"\n", b.Path, b.Name, b.Description)
	}
	return nil
}
```

### internal/cli/drafts.go

```go
package cli

import (
	"fmt"

	"github.com/visionik/sogcli/internal/config"
	"github.com/visionik/sogcli/internal/imap"
)

// DraftsCmd handles draft management.
type DraftsCmd struct {
	List   DraftsListCmd   `cmd:"" help:"List drafts"`
	Create DraftsCreateCmd `cmd:"" help:"Create a draft"`
	Send   DraftsSendCmd   `cmd:"" help:"Send a draft"`
	Delete DraftsDeleteCmd `cmd:"" help:"Delete a draft"`
}

// DraftsListCmd lists drafts.
type DraftsListCmd struct {
	Max int `help:"Maximum drafts to return" default:"20"`
}

// Run executes the drafts list command.
func (c *DraftsListCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	drafts, err := client.ListDrafts(c.Max)
	if err != nil {
		return fmt.Errorf("failed to list drafts: %w", err)
	}

	if len(drafts) == 0 {
		fmt.Println("No drafts found.")
		return nil
	}

	fmt.Printf("%-8s %-12s %-24s %s\n", "UID", "DATE", "TO", "SUBJECT")
	for _, d := range drafts {
		to := d.To
		if len(to) > 24 {
			to = to[:21] + "..."
		}
		subject := d.Subject
		if len(subject) > 50 {
			subject = subject[:47] + "..."
		}
		fmt.Printf("%-8d %-12s %-24s %s\n", d.UID, d.Date, to, subject)
	}

	return nil
}

// DraftsCreateCmd creates a new draft.
type DraftsCreateCmd struct {
	To       string `help:"Recipients (comma-separated)"`
	Subject  string `help:"Subject line"`
	Body     string `help:"Body (plain text)"`
	BodyFile string `help:"Body file path (plain text; '-' for stdin)" name:"body-file"`
}

// Run executes the drafts create command.
func (c *DraftsCreateCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	body := c.Body
	// TODO: Read from file if --body-file specified

	draft := &imap.Message{
		From:    email,
		To:      c.To,
		Subject: c.Subject,
		Body:    body,
	}

	uid, err := client.SaveDraft(draft)
	if err != nil {
		return fmt.Errorf("failed to save draft: %w", err)
	}

	if uid > 0 {
		fmt.Printf("Created draft: UID %d\n", uid)
	} else {
		fmt.Println("Created draft")
	}
	return nil
}

// DraftsSendCmd sends a draft.
type DraftsSendCmd struct {
	UID uint32 `arg:"" help:"Draft UID to send"`
}

// Run executes the drafts send command.
func (c *DraftsSendCmd) Run(root *Root) error {
	// TODO: Fetch draft, send via SMTP, delete draft
	fmt.Printf("Sending draft %d... (not yet implemented)\n", c.UID)
	return nil
}

// DraftsDeleteCmd deletes a draft.
type DraftsDeleteCmd struct {
	UID uint32 `arg:"" help:"Draft UID to delete"`
}

// Run executes the drafts delete command.
func (c *DraftsDeleteCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	if err := client.DeleteDraft(c.UID); err != nil {
		return fmt.Errorf("failed to delete draft: %w", err)
	}

	fmt.Printf("Deleted draft %d\n", c.UID)
	return nil
}
```

### internal/cli/drive.go

```go
package cli

import (
	"context"
	"fmt"
	"os"
	"path"

	"github.com/visionik/sogcli/internal/config"
	"github.com/visionik/sogcli/internal/webdav"
)

// DriveCmd handles file operations.
type DriveCmd struct {
	Ls       DriveListCmd     `cmd:"" aliases:"list" help:"List files and folders"`
	Get      DriveGetCmd      `cmd:"" aliases:"stat,info" help:"Get file/folder metadata"`
	Download DriveDownloadCmd `cmd:"" help:"Download a file"`
	Upload   DriveUploadCmd   `cmd:"" aliases:"put" help:"Upload a file"`
	Mkdir    DriveMkdirCmd    `cmd:"" help:"Create a directory"`
	Delete   DriveDeleteCmd   `cmd:"" aliases:"rm,del" help:"Delete a file or directory"`
	Move     DriveMoveCmd     `cmd:"" aliases:"mv,rename" help:"Move or rename a file"`
	Copy     DriveCopyCmd     `cmd:"" aliases:"cp" help:"Copy a file"`
	Cat      DriveCatCmd      `cmd:"" help:"Output file contents to stdout"`
}

// DriveListCmd lists files.
type DriveListCmd struct {
	Path string `arg:"" optional:"" default:"/" help:"Remote path to list"`
	Long bool   `help:"Long format with details" short:"l"`
	All  bool   `help:"Show hidden files"`
}

// Run executes the drive ls command.
func (c *DriveListCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	files, err := client.List(ctx, c.Path)
	if err != nil {
		return fmt.Errorf("failed to list: %w", err)
	}

	if len(files) == 0 {
		fmt.Println("Empty directory.")
		return nil
	}

	// Filter hidden files
	if !c.All {
		var visible []webdav.FileInfo
		for _, f := range files {
			if !webdav.IsHidden(f.Name) {
				visible = append(visible, f)
			}
		}
		files = visible
	}

	if root.JSON {
		return outputFilesJSON(files)
	}

	if c.Long {
		return outputFilesLong(files)
	}

	return outputFilesShort(files)
}

// DriveGetCmd gets file metadata (like gog drive get).
type DriveGetCmd struct {
	Path string `arg:"" help:"Path to inspect"`
}

// Run executes the drive get command.
func (c *DriveGetCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	info, err := client.Stat(ctx, c.Path)
	if err != nil {
		return fmt.Errorf("failed to get info: %w", err)
	}

	if root.JSON {
		return outputFilesJSON([]webdav.FileInfo{*info})
	}

	fmt.Printf("Path:     %s\n", info.Path)
	fmt.Printf("Name:     %s\n", info.Name)
	fmt.Printf("Type:     %s\n", fileType(info))
	if !info.IsDir {
		fmt.Printf("Size:     %s (%d bytes)\n", webdav.FormatSize(info.Size), info.Size)
	}
	if info.ContentType != "" {
		fmt.Printf("MIME:     %s\n", info.ContentType)
	}
	if !info.Modified.IsZero() {
		fmt.Printf("Modified: %s\n", info.Modified.Format("2006-01-02 15:04:05"))
	}
	if info.ETag != "" {
		fmt.Printf("ETag:     %s\n", info.ETag)
	}
	return nil
}

// DriveDownloadCmd downloads a file.
type DriveDownloadCmd struct {
	Remote string `arg:"" help:"Remote file path"`
	Local  string `arg:"" optional:"" help:"Local path (default: current dir with same name)"`
}

// Run executes the drive download command.
func (c *DriveDownloadCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	local := c.Local
	if local == "" {
		local = path.Base(c.Remote)
	}

	ctx := context.Background()
	if err := client.Download(ctx, c.Remote, local); err != nil {
		return fmt.Errorf("failed to download: %w", err)
	}

	fmt.Printf("Downloaded: %s -> %s\n", c.Remote, local)
	return nil
}

// DriveUploadCmd uploads a file.
type DriveUploadCmd struct {
	Local  string `arg:"" help:"Local file path"`
	Remote string `arg:"" optional:"" help:"Remote path (default: / with same name)"`
}

// Run executes the drive upload command.
func (c *DriveUploadCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	remote := c.Remote
	if remote == "" {
		remote = "/" + path.Base(c.Local)
	}

	ctx := context.Background()
	if err := client.Upload(ctx, c.Local, remote); err != nil {
		return fmt.Errorf("failed to upload: %w", err)
	}

	fmt.Printf("Uploaded: %s -> %s\n", c.Local, remote)
	return nil
}

// DriveMkdirCmd creates a directory.
type DriveMkdirCmd struct {
	Path string `arg:"" help:"Directory path to create"`
}

// Run executes the drive mkdir command.
func (c *DriveMkdirCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	if err := client.Mkdir(ctx, c.Path); err != nil {
		return fmt.Errorf("failed to create directory: %w", err)
	}

	fmt.Printf("Created: %s\n", c.Path)
	return nil
}

// DriveDeleteCmd deletes a file or directory.
type DriveDeleteCmd struct {
	Path string `arg:"" help:"Path to delete"`
}

// Run executes the drive delete command.
func (c *DriveDeleteCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	if err := client.Delete(ctx, c.Path); err != nil {
		return fmt.Errorf("failed to delete: %w", err)
	}

	fmt.Printf("Deleted: %s\n", c.Path)
	return nil
}

// DriveMoveCmd moves/renames a file.
type DriveMoveCmd struct {
	Src string `arg:"" help:"Source path"`
	Dst string `arg:"" help:"Destination path"`
}

// Run executes the drive move command.
func (c *DriveMoveCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	if err := client.Move(ctx, c.Src, c.Dst); err != nil {
		return fmt.Errorf("failed to move: %w", err)
	}

	fmt.Printf("Moved: %s -> %s\n", c.Src, c.Dst)
	return nil
}

// DriveCopyCmd copies a file.
type DriveCopyCmd struct {
	Src string `arg:"" help:"Source path"`
	Dst string `arg:"" help:"Destination path"`
}

// Run executes the drive copy command.
func (c *DriveCopyCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	if err := client.Copy(ctx, c.Src, c.Dst); err != nil {
		return fmt.Errorf("failed to copy: %w", err)
	}

	fmt.Printf("Copied: %s -> %s\n", c.Src, c.Dst)
	return nil
}

// DriveCatCmd outputs file contents.
type DriveCatCmd struct {
	Path string `arg:"" help:"File path"`
}

// Run executes the drive cat command.
func (c *DriveCatCmd) Run(root *Root) error {
	client, err := getWebDAVClient(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	if err := client.DownloadToWriter(ctx, c.Path, os.Stdout); err != nil {
		return fmt.Errorf("failed to read file: %w", err)
	}

	return nil
}

// getWebDAVClient creates a WebDAV client from config.
func getWebDAVClient(root *Root) (*webdav.Client, error) {
	cfg, err := config.Load()
	if err != nil {
		return nil, fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return nil, fmt.Errorf("no account specified. Use --account or set a default")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return nil, err
	}

	if acct.WebDAV.URL == "" {
		return nil, fmt.Errorf("no WebDAV URL configured for %s. Run: sog auth add %s --webdav-url <url>", email, email)
	}

	password, err := cfg.GetPasswordForProtocol(email, config.ProtocolWebDAV)
	if err != nil {
		return nil, fmt.Errorf("failed to get password: %w", err)
	}

	client, err := webdav.Connect(webdav.Config{
		URL:      acct.WebDAV.URL,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return nil, fmt.Errorf("failed to connect to WebDAV: %w", err)
	}

	return client, nil
}

// fileType returns a string describing the file type.
func fileType(info *webdav.FileInfo) string {
	if info.IsDir {
		return "directory"
	}
	return "file"
}

// outputFilesJSON outputs files as JSON.
func outputFilesJSON(files []webdav.FileInfo) error {
	for _, f := range files {
		ftype := "file"
		if f.IsDir {
			ftype = "dir"
		}
		fmt.Printf(`{"path":"%s","name":"%s","type":"%s","size":%d,"modified":"%s"}`+"\n",
			f.Path, f.Name, ftype, f.Size, f.Modified.Format("2006-01-02T15:04:05Z"))
	}
	return nil
}

// outputFilesShort outputs files in short format.
func outputFilesShort(files []webdav.FileInfo) error {
	for _, f := range files {
		name := f.Name
		if f.IsDir {
			name += "/"
		}
		fmt.Println(name)
	}
	return nil
}

// outputFilesLong outputs files in long format.
func outputFilesLong(files []webdav.FileInfo) error {
	for _, f := range files {
		ftype := "-"
		if f.IsDir {
			ftype = "d"
		}
		size := webdav.FormatSize(f.Size)
		if f.IsDir {
			size = "-"
		}
		modified := "-"
		if !f.Modified.IsZero() {
			modified = f.Modified.Format("2006-01-02 15:04")
		}
		name := f.Name
		if f.IsDir {
			name += "/"
		}
		fmt.Printf("%s %8s %16s %s\n", ftype, size, modified, name)
	}
	return nil
}
```

### internal/cli/folders.go

```go
package cli

import (
	"fmt"

	"github.com/visionik/sogcli/internal/config"
	"github.com/visionik/sogcli/internal/imap"
)

// FoldersCmd handles folder management.
type FoldersCmd struct {
	List   FoldersListCmd   `cmd:"" help:"List folders"`
	Create FoldersCreateCmd `cmd:"" help:"Create a folder"`
	Delete FoldersDeleteCmd `cmd:"" help:"Delete a folder"`
	Rename FoldersRenameCmd `cmd:"" help:"Rename a folder"`
}

// FoldersListCmd lists folders.
type FoldersListCmd struct{}

// Run executes the folders list command.
func (c *FoldersListCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified. Use --account or set a default")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	folders, err := client.ListFolders()
	if err != nil {
		return fmt.Errorf("failed to list folders: %w", err)
	}

	for _, f := range folders {
		fmt.Println(f)
	}
	return nil
}

// FoldersCreateCmd creates a folder.
type FoldersCreateCmd struct {
	Name string `arg:"" help:"Folder name to create"`
}

// Run executes the folders create command.
func (c *FoldersCreateCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	if err := client.CreateFolder(c.Name); err != nil {
		return err
	}

	fmt.Printf("Created folder: %s\n", c.Name)
	return nil
}

// FoldersDeleteCmd deletes a folder.
type FoldersDeleteCmd struct {
	Name string `arg:"" help:"Folder name to delete"`
	// Note: Uses global --force flag for confirmation skip
}

// Run executes the folders delete command.
func (c *FoldersDeleteCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	// TODO: Confirmation prompt if not --force

	if err := client.DeleteFolder(c.Name); err != nil {
		return err
	}

	fmt.Printf("Deleted folder: %s\n", c.Name)
	return nil
}

// FoldersRenameCmd renames a folder.
type FoldersRenameCmd struct {
	Old string `arg:"" help:"Current folder name"`
	New string `arg:"" help:"New folder name"`
}

// Run executes the folders rename command.
func (c *FoldersRenameCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	if err := client.RenameFolder(c.Old, c.New); err != nil {
		return err
	}

	fmt.Printf("Renamed folder: %s -> %s\n", c.Old, c.New)
	return nil
}
```

### internal/cli/idle.go

```go
package cli

import (
	"fmt"
	"os"
	"os/exec"
	"os/signal"
	"syscall"

	"github.com/visionik/sogcli/internal/config"
	"github.com/visionik/sogcli/internal/imap"
)

// IdleCmd watches for new mail using IMAP IDLE.
type IdleCmd struct {
	Folder string `help:"Folder to watch" default:"INBOX"`
	Exec   string `help:"Command to execute on new mail (receives subject as arg)"`
}

// Run executes the idle command.
func (c *IdleCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	fmt.Printf("Watching %s for new mail (Ctrl+C to stop)...\n", c.Folder)

	// Handle interrupt
	sigChan := make(chan os.Signal, 1)
	signal.Notify(sigChan, syscall.SIGINT, syscall.SIGTERM)

	go func() {
		<-sigChan
		fmt.Println("\nStopping...")
		client.Close()
		os.Exit(0)
	}()

	// Start IDLE
	err = client.Idle(c.Folder, func(msgNum uint32) {
		fmt.Printf("New message! (count: %d)\n", msgNum)

		if c.Exec != "" {
			cmd := exec.Command("sh", "-c", c.Exec)
			cmd.Stdout = os.Stdout
			cmd.Stderr = os.Stderr
			_ = cmd.Run()
		}
	})

	if err != nil {
		return fmt.Errorf("idle failed: %w", err)
	}

	return nil
}
```

### internal/cli/invite.go

```go
package cli

import (
	"context"
	"fmt"
	"io"
	"os"
	"strings"
	"time"

	"github.com/visionik/sogcli/internal/config"
	"github.com/visionik/sogcli/internal/itip"
	"github.com/visionik/sogcli/internal/smtp"
)

// InviteCmd handles meeting invitation operations.
type InviteCmd struct {
	Send    InviteSendCmd    `cmd:"" help:"Send a meeting invitation"`
	Reply   InviteReplyCmd   `cmd:"" help:"Reply to a meeting invitation"`
	Cancel  InviteCancelCmd  `cmd:"" help:"Cancel a meeting"`
	Parse   InviteParseCmd   `cmd:"" help:"Parse an .ics file"`
	Preview InvitePreviewCmd `cmd:"" help:"Preview invite without sending"`
}

// InviteSendCmd sends a meeting invitation.
type InviteSendCmd struct {
	Summary     string   `arg:"" help:"Meeting title/summary"`
	Attendees   []string `arg:"" help:"Attendee email addresses"`
	Start       string   `help:"Start time (YYYY-MM-DDTHH:MM or 'tomorrow 2pm')" required:""`
	Duration    string   `help:"Duration (e.g., 1h, 30m, 1h30m)" default:"1h"`
	End         string   `help:"End time (alternative to duration)"`
	Location    string   `help:"Meeting location" short:"l"`
	Description string   `help:"Meeting description" short:"d"`
	Organizer   string   `help:"Organizer name"`
}

// Run executes the invite send command.
func (c *InviteSendCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	// Parse start time
	start, _, err := parseDateTime(c.Start)
	if err != nil {
		return fmt.Errorf("invalid start time: %w", err)
	}

	// Calculate end time
	var end time.Time
	if c.End != "" {
		end, _, err = parseDateTime(c.End)
		if err != nil {
			return fmt.Errorf("invalid end time: %w", err)
		}
	} else {
		dur, err := time.ParseDuration(c.Duration)
		if err != nil {
			return fmt.Errorf("invalid duration: %w", err)
		}
		end = start.Add(dur)
	}

	// Build invite
	inv := &itip.Invite{
		Method:      itip.MethodRequest,
		UID:         itip.GenerateUID(getDomain(email)),
		Summary:     c.Summary,
		Description: c.Description,
		Location:    c.Location,
		Start:       start,
		End:         end,
		Organizer: itip.Participant{
			Email: email,
			Name:  c.Organizer,
		},
		Sequence: 0,
		Created:  time.Now().UTC(),
	}

	for _, att := range c.Attendees {
		inv.Attendees = append(inv.Attendees, itip.Participant{
			Email: att,
			RSVP:  true,
		})
	}

	// Generate iCalendar
	icsData, err := itip.CreateInvite(inv)
	if err != nil {
		return fmt.Errorf("failed to create invite: %w", err)
	}

	// Send via SMTP
	if err := sendInviteEmail(cfg, email, inv, icsData); err != nil {
		return fmt.Errorf("failed to send invite: %w", err)
	}

	if root.JSON {
		fmt.Printf(`{"uid":"%s","summary":"%s","start":"%s","end":"%s","attendees":%d}`+"\n",
			inv.UID, inv.Summary, inv.Start.Format(time.RFC3339), inv.End.Format(time.RFC3339), len(inv.Attendees))
		return nil
	}

	fmt.Printf("Sent meeting invite: %s\n", inv.Summary)
	fmt.Printf("  UID: %s\n", inv.UID)
	fmt.Printf("  When: %s - %s\n", inv.Start.Format("Mon Jan 2 15:04"), inv.End.Format("15:04"))
	if inv.Location != "" {
		fmt.Printf("  Where: %s\n", inv.Location)
	}
	fmt.Printf("  Attendees: %s\n", strings.Join(c.Attendees, ", "))
	return nil
}

// InviteReplyCmd replies to a meeting invitation.
type InviteReplyCmd struct {
	File    string `arg:"" help:".ics file or - for stdin"`
	Status  string `help:"Response: accept, decline, tentative" required:"" enum:"accept,decline,tentative"`
	Comment string `help:"Optional comment with response"`
}

// Run executes the invite reply command.
func (c *InviteReplyCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	// Read .ics file
	var data []byte
	if c.File == "-" {
		data, err = io.ReadAll(os.Stdin)
	} else {
		data, err = os.ReadFile(c.File)
	}
	if err != nil {
		return fmt.Errorf("failed to read file: %w", err)
	}

	// Parse invite
	inv, err := itip.ParseInvite(data)
	if err != nil {
		return fmt.Errorf("failed to parse invite: %w", err)
	}

	// Determine status
	var status itip.ParticipantStatus
	switch c.Status {
	case "accept":
		status = itip.StatusAccepted
	case "decline":
		status = itip.StatusDeclined
	case "tentative":
		status = itip.StatusTentative
	}

	// Create reply
	resp := &itip.Response{
		UID: inv.UID,
		Attendee: itip.Participant{
			Email:  email,
			Status: status,
		},
		Organizer: inv.Organizer,
		Status:    status,
		Comment:   c.Comment,
		Sequence:  inv.Sequence,
	}

	replyData, err := itip.CreateReply(resp)
	if err != nil {
		return fmt.Errorf("failed to create reply: %w", err)
	}

	// Send reply to organizer
	if err := sendReplyEmail(cfg, email, inv, resp, replyData); err != nil {
		return fmt.Errorf("failed to send reply: %w", err)
	}

	fmt.Printf("Sent %s reply to: %s\n", c.Status, inv.Organizer.Email)
	fmt.Printf("  Meeting: %s\n", inv.Summary)
	return nil
}

// InviteCancelCmd cancels a meeting.
type InviteCancelCmd struct {
	UID       string   `arg:"" help:"Meeting UID to cancel"`
	Attendees []string `arg:"" help:"Attendee emails to notify"`
}

// Run executes the invite cancel command.
func (c *InviteCancelCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	organizer := itip.Participant{Email: email}
	var attendees []itip.Participant
	for _, att := range c.Attendees {
		attendees = append(attendees, itip.Participant{Email: att})
	}

	cancelData, err := itip.CreateCancel(c.UID, organizer, attendees, 1)
	if err != nil {
		return fmt.Errorf("failed to create cancel: %w", err)
	}

	// Send cancel to all attendees
	if err := sendCancelEmail(cfg, email, c.UID, c.Attendees, cancelData); err != nil {
		return fmt.Errorf("failed to send cancel: %w", err)
	}

	fmt.Printf("Sent cancellation for meeting: %s\n", c.UID)
	fmt.Printf("  Notified: %s\n", strings.Join(c.Attendees, ", "))
	return nil
}

// InviteParseCmd parses an .ics file.
type InviteParseCmd struct {
	File string `arg:"" help:".ics file or - for stdin"`
}

// Run executes the invite parse command.
func (c *InviteParseCmd) Run(root *Root) error {
	var data []byte
	var err error
	if c.File == "-" {
		data, err = io.ReadAll(os.Stdin)
	} else {
		data, err = os.ReadFile(c.File)
	}
	if err != nil {
		return fmt.Errorf("failed to read file: %w", err)
	}

	inv, err := itip.ParseInvite(data)
	if err != nil {
		return fmt.Errorf("failed to parse: %w", err)
	}

	if root.JSON {
		fmt.Printf(`{"method":"%s","uid":"%s","summary":"%s","start":"%s","end":"%s","organizer":"%s","attendees":%d}`+"\n",
			inv.Method, inv.UID, inv.Summary,
			inv.Start.Format(time.RFC3339), inv.End.Format(time.RFC3339),
			inv.Organizer.Email, len(inv.Attendees))
		return nil
	}

	fmt.Printf("Method:    %s\n", inv.Method)
	fmt.Printf("UID:       %s\n", inv.UID)
	fmt.Printf("Summary:   %s\n", inv.Summary)
	fmt.Printf("Start:     %s\n", inv.Start.Format("Mon Jan 2, 2006 15:04 MST"))
	fmt.Printf("End:       %s\n", inv.End.Format("Mon Jan 2, 2006 15:04 MST"))
	if inv.Location != "" {
		fmt.Printf("Location:  %s\n", inv.Location)
	}
	if inv.Description != "" {
		fmt.Printf("Desc:      %s\n", inv.Description)
	}
	fmt.Printf("Organizer: %s", inv.Organizer.Email)
	if inv.Organizer.Name != "" {
		fmt.Printf(" (%s)", inv.Organizer.Name)
	}
	fmt.Println()
	if len(inv.Attendees) > 0 {
		fmt.Println("Attendees:")
		for _, att := range inv.Attendees {
			status := string(att.Status)
			if status == "" {
				status = "NEEDS-ACTION"
			}
			fmt.Printf("  - %s [%s]", att.Email, status)
			if att.Name != "" {
				fmt.Printf(" (%s)", att.Name)
			}
			fmt.Println()
		}
	}
	return nil
}

// InvitePreviewCmd previews an invite without sending.
type InvitePreviewCmd struct {
	Summary     string   `arg:"" help:"Meeting title/summary"`
	Attendees   []string `arg:"" help:"Attendee email addresses"`
	Start       string   `help:"Start time (YYYY-MM-DDTHH:MM)" required:""`
	Duration    string   `help:"Duration (e.g., 1h, 30m)" default:"1h"`
	Location    string   `help:"Meeting location" short:"l"`
	Description string   `help:"Meeting description" short:"d"`
}

// Run executes the invite preview command.
func (c *InvitePreviewCmd) Run(root *Root) error {
	email := root.Account
	if email == "" {
		cfg, _ := config.Load()
		if cfg != nil {
			email = cfg.DefaultAccount
		}
	}
	if email == "" {
		email = "organizer@example.com"
	}

	start, _, err := parseDateTime(c.Start)
	if err != nil {
		return fmt.Errorf("invalid start time: %w", err)
	}

	dur, err := time.ParseDuration(c.Duration)
	if err != nil {
		return fmt.Errorf("invalid duration: %w", err)
	}
	end := start.Add(dur)

	inv := &itip.Invite{
		Method:      itip.MethodRequest,
		UID:         itip.GenerateUID(getDomain(email)),
		Summary:     c.Summary,
		Description: c.Description,
		Location:    c.Location,
		Start:       start,
		End:         end,
		Organizer:   itip.Participant{Email: email},
		Sequence:    0,
		Created:     time.Now().UTC(),
	}

	for _, att := range c.Attendees {
		inv.Attendees = append(inv.Attendees, itip.Participant{Email: att, RSVP: true})
	}

	icsData, err := itip.CreateInvite(inv)
	if err != nil {
		return fmt.Errorf("failed to create invite: %w", err)
	}

	fmt.Println(string(icsData))
	return nil
}

// Helper functions

func getDomain(email string) string {
	parts := strings.Split(email, "@")
	if len(parts) == 2 {
		return parts[1]
	}
	return "sog.local"
}

func sendInviteEmail(cfg *config.Config, from string, inv *itip.Invite, icsData []byte) error {
	acct, err := cfg.GetAccount(from)
	if err != nil {
		return err
	}

	password, err := cfg.GetPasswordForProtocol(from, config.ProtocolSMTP)
	if err != nil {
		return err
	}

	client, err := smtp.Connect(smtp.Config{
		Host:     acct.SMTP.Host,
		Port:     acct.SMTP.Port,
		Email:    from,
		Password: password,
		StartTLS: acct.SMTP.StartTLS,
		TLS:      acct.SMTP.TLS,
	})
	if err != nil {
		return err
	}
	defer client.Close()

	// Build recipient list
	var to []string
	for _, att := range inv.Attendees {
		to = append(to, att.Email)
	}

	// Create message with calendar attachment
	msg := &smtp.Message{
		From:    from,
		To:      to,
		Subject: fmt.Sprintf("Meeting Invitation: %s", inv.Summary),
		Body:    fmt.Sprintf("You have been invited to: %s\n\nWhen: %s - %s\nWhere: %s\n\n%s",
			inv.Summary,
			inv.Start.Format("Mon Jan 2, 2006 15:04"),
			inv.End.Format("15:04"),
			inv.Location,
			inv.Description),
		CalendarData:   icsData,
		CalendarMethod: string(inv.Method),
	}

	return client.Send(context.Background(), msg)
}

func sendReplyEmail(cfg *config.Config, from string, inv *itip.Invite, resp *itip.Response, replyData []byte) error {
	acct, err := cfg.GetAccount(from)
	if err != nil {
		return err
	}

	password, err := cfg.GetPasswordForProtocol(from, config.ProtocolSMTP)
	if err != nil {
		return err
	}

	client, err := smtp.Connect(smtp.Config{
		Host:     acct.SMTP.Host,
		Port:     acct.SMTP.Port,
		Email:    from,
		Password: password,
		StartTLS: acct.SMTP.StartTLS,
		TLS:      acct.SMTP.TLS,
	})
	if err != nil {
		return err
	}
	defer client.Close()

	statusWord := "responded to"
	switch resp.Status {
	case itip.StatusAccepted:
		statusWord = "accepted"
	case itip.StatusDeclined:
		statusWord = "declined"
	case itip.StatusTentative:
		statusWord = "tentatively accepted"
	}

	msg := &smtp.Message{
		From:           from,
		To:             []string{inv.Organizer.Email},
		Subject:        fmt.Sprintf("Re: %s", inv.Summary),
		Body:           fmt.Sprintf("%s has %s your meeting invitation: %s", from, statusWord, inv.Summary),
		CalendarData:   replyData,
		CalendarMethod: string(itip.MethodReply),
	}

	return client.Send(context.Background(), msg)
}

func sendCancelEmail(cfg *config.Config, from string, uid string, attendees []string, cancelData []byte) error {
	acct, err := cfg.GetAccount(from)
	if err != nil {
		return err
	}

	password, err := cfg.GetPasswordForProtocol(from, config.ProtocolSMTP)
	if err != nil {
		return err
	}

	client, err := smtp.Connect(smtp.Config{
		Host:     acct.SMTP.Host,
		Port:     acct.SMTP.Port,
		Email:    from,
		Password: password,
		StartTLS: acct.SMTP.StartTLS,
		TLS:      acct.SMTP.TLS,
	})
	if err != nil {
		return err
	}
	defer client.Close()

	msg := &smtp.Message{
		From:           from,
		To:             attendees,
		Subject:        "Meeting Cancelled",
		Body:           fmt.Sprintf("The meeting has been cancelled.\n\nUID: %s", uid),
		CalendarData:   cancelData,
		CalendarMethod: string(itip.MethodCancel),
	}

	return client.Send(context.Background(), msg)
}
```

### internal/cli/mail.go

```go
package cli

import (
	"context"
	"fmt"
	"io"
	"os"
	"strings"

	"github.com/visionik/sogcli/internal/config"
	"github.com/visionik/sogcli/internal/imap"
	"github.com/visionik/sogcli/internal/smtp"
)

// MailCmd handles reading and sending mail.
type MailCmd struct {
	List    MailListCmd    `cmd:"" help:"List messages in a folder"`
	Get     MailGetCmd     `cmd:"" help:"Get a message by UID"`
	Search  MailSearchCmd  `cmd:"" help:"Search messages"`
	Send    MailSendCmd    `cmd:"" help:"Send a message"`
	Reply   MailReplyCmd   `cmd:"" help:"Reply to a message"`
	Forward MailForwardCmd `cmd:"" help:"Forward a message"`
	Move    MailMoveCmd    `cmd:"" help:"Move a message to another folder"`
	Copy    MailCopyCmd    `cmd:"" help:"Copy a message to another folder"`
	Flag    MailFlagCmd    `cmd:"" help:"Set a flag on a message"`
	Unflag  MailUnflagCmd  `cmd:"" help:"Remove a flag from a message"`
	Delete  MailDeleteCmd  `cmd:"" help:"Delete a message"`
}

// MailListCmd lists messages in a folder.
type MailListCmd struct {
	Folder string `arg:"" optional:"" default:"INBOX" help:"Folder to list"`
	Max    int    `help:"Maximum messages to return" default:"20"`
	Unseen bool   `help:"Only show unread messages"`
}

// Run executes the mail list command.
func (c *MailListCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified. Use --account or set a default")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	messages, err := client.ListMessages(c.Folder, c.Max, c.Unseen)
	if err != nil {
		return fmt.Errorf("failed to list messages: %w", err)
	}

	if len(messages) == 0 {
		fmt.Println("No messages found.")
		return nil
	}

	// Output
	if root.JSON {
		// TODO: Use output formatter
		for _, m := range messages {
			fmt.Printf(`{"uid":%d,"from":"%s","date":"%s","subject":"%s","seen":%t}`+"\n",
				m.UID, m.From, m.Date, m.Subject, m.Seen)
		}
	} else {
		fmt.Printf("%-8s %-12s %-24s %s\n", "UID", "DATE", "FROM", "SUBJECT")
		for _, m := range messages {
			marker := " "
			if !m.Seen {
				marker = "*"
			}
			from := m.From
			if len(from) > 24 {
				from = from[:21] + "..."
			}
			subject := m.Subject
			if len(subject) > 50 {
				subject = subject[:47] + "..."
			}
			fmt.Printf("%s%-7d %-12s %-24s %s\n", marker, m.UID, m.Date, from, subject)
		}
	}

	return nil
}

// MailGetCmd fetches a message by UID.
type MailGetCmd struct {
	UID     uint32 `arg:"" help:"Message UID"`
	Folder  string `help:"Folder containing the message" default:"INBOX"`
	Headers bool   `help:"Show headers only"`
	Raw     bool   `help:"Output raw RFC822 format"`
}

// Run executes the mail get command.
func (c *MailGetCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified. Use --account or set a default")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	msg, err := client.GetMessage(c.Folder, c.UID, c.Headers)
	if err != nil {
		return fmt.Errorf("failed to get message: %w", err)
	}

	if root.JSON {
		fmt.Printf(`{"uid":%d,"from":"%s","date":"%s","subject":"%s","body":"%s"}`+"\n",
			msg.UID, msg.From, msg.Date, msg.Subject, msg.Body)
	} else {
		fmt.Printf("From: %s\n", msg.From)
		fmt.Printf("Date: %s\n", msg.Date)
		fmt.Printf("Subject: %s\n", msg.Subject)
		if !c.Headers && msg.Body != "" {
			fmt.Println("")
			fmt.Println(msg.Body)
		}
	}

	return nil
}

// MailSearchCmd searches messages.
type MailSearchCmd struct {
	Query  string `arg:"" help:"IMAP SEARCH query"`
	Folder string `help:"Folder to search" default:"INBOX"`
	Max    int    `help:"Maximum results" default:"20"`
}

// Run executes the mail search command.
func (c *MailSearchCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified. Use --account or set a default")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	messages, err := client.SearchMessages(c.Folder, c.Query, c.Max)
	if err != nil {
		return fmt.Errorf("failed to search: %w", err)
	}

	if len(messages) == 0 {
		fmt.Println("No messages found.")
		return nil
	}

	if root.JSON {
		for _, m := range messages {
			fmt.Printf(`{"uid":%d,"from":"%s","date":"%s","subject":"%s","seen":%t}`+"\n",
				m.UID, m.From, m.Date, m.Subject, m.Seen)
		}
	} else {
		fmt.Printf("%-8s %-12s %-24s %s\n", "UID", "DATE", "FROM", "SUBJECT")
		for _, m := range messages {
			marker := " "
			if !m.Seen {
				marker = "*"
			}
			from := m.From
			if len(from) > 24 {
				from = from[:21] + "..."
			}
			subject := m.Subject
			if len(subject) > 50 {
				subject = subject[:47] + "..."
			}
			fmt.Printf("%s%-7d %-12s %-24s %s\n", marker, m.UID, m.Date, from, subject)
		}
	}

	return nil
}

// MailSendCmd sends a message.
type MailSendCmd struct {
	To       string `help:"Recipients (comma-separated)" required:""`
	Cc       string `help:"CC recipients (comma-separated)"`
	Bcc      string `help:"BCC recipients (comma-separated)"`
	Subject  string `help:"Subject line" required:""`
	Body     string `help:"Body (plain text)"`
	BodyFile string `help:"Body file path (plain text; '-' for stdin)" name:"body-file"`
}

// Run executes the mail send command.
func (c *MailSendCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified. Use --account or set a default")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	// Get body content
	body := c.Body
	if c.BodyFile != "" {
		var data []byte
		if c.BodyFile == "-" {
			data, err = io.ReadAll(os.Stdin)
		} else {
			data, err = os.ReadFile(c.BodyFile)
		}
		if err != nil {
			return fmt.Errorf("failed to read body: %w", err)
		}
		body = string(data)
	}

	if body == "" {
		return fmt.Errorf("--body or --body-file is required")
	}

	// Parse comma-separated recipients
	to := parseRecipients(c.To)
	cc := parseRecipients(c.Cc)
	bcc := parseRecipients(c.Bcc)

	// Create SMTP client
	smtpClient := smtp.NewClient(smtp.Config{
		Host:     acct.SMTP.Host,
		Port:     acct.SMTP.Port,
		TLS:      acct.SMTP.TLS,
		StartTLS: acct.SMTP.StartTLS,
		Insecure: acct.SMTP.Insecure,
		NoTLS:    acct.SMTP.NoTLS,
		Email:    email,
		Password: password,
	})

	// Send
	msg := &smtp.Message{
		From:    email,
		To:      to,
		Cc:      cc,
		Bcc:     bcc,
		Subject: c.Subject,
		Body:    body,
	}

	if err := smtpClient.Send(context.Background(), msg); err != nil {
		return fmt.Errorf("failed to send: %w", err)
	}

	fmt.Printf("Sent to %v\n", to)
	return nil
}

// parseRecipients splits a comma-separated string into trimmed recipients.
func parseRecipients(s string) []string {
	if s == "" {
		return nil
	}
	parts := strings.Split(s, ",")
	result := make([]string, 0, len(parts))
	for _, p := range parts {
		p = strings.TrimSpace(p)
		if p != "" {
			result = append(result, p)
		}
	}
	return result
}

// MailMoveCmd moves a message to another folder.
type MailMoveCmd struct {
	UID    uint32 `arg:"" help:"Message UID"`
	Folder string `arg:"" help:"Destination folder"`
	From   string `help:"Source folder" default:"INBOX"`
}

// Run executes the mail move command.
func (c *MailMoveCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	if err := client.MoveMessage(c.From, c.UID, c.Folder); err != nil {
		return err
	}

	fmt.Printf("Moved message %d to %s\n", c.UID, c.Folder)
	return nil
}

// MailCopyCmd copies a message to another folder.
type MailCopyCmd struct {
	UID    uint32 `arg:"" help:"Message UID"`
	Folder string `arg:"" help:"Destination folder"`
	From   string `help:"Source folder" default:"INBOX"`
}

// Run executes the mail copy command.
func (c *MailCopyCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	if err := client.CopyMessage(c.From, c.UID, c.Folder); err != nil {
		return err
	}

	fmt.Printf("Copied message %d to %s\n", c.UID, c.Folder)
	return nil
}

// MailFlagCmd sets a flag on a message.
type MailFlagCmd struct {
	UID    uint32 `arg:"" help:"Message UID"`
	Flag   string `arg:"" help:"Flag to set (seen, flagged, answered, deleted, draft)"`
	Folder string `help:"Folder containing the message" default:"INBOX"`
}

// Run executes the mail flag command.
func (c *MailFlagCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	if err := client.SetFlag(c.Folder, c.UID, c.Flag, true); err != nil {
		return err
	}

	fmt.Printf("Set %s flag on message %d\n", c.Flag, c.UID)
	return nil
}

// MailUnflagCmd removes a flag from a message.
type MailUnflagCmd struct {
	UID    uint32 `arg:"" help:"Message UID"`
	Flag   string `arg:"" help:"Flag to remove (seen, flagged, answered, deleted, draft)"`
	Folder string `help:"Folder containing the message" default:"INBOX"`
}

// Run executes the mail unflag command.
func (c *MailUnflagCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	if err := client.SetFlag(c.Folder, c.UID, c.Flag, false); err != nil {
		return err
	}

	fmt.Printf("Removed %s flag from message %d\n", c.Flag, c.UID)
	return nil
}

// MailDeleteCmd deletes a message.
type MailDeleteCmd struct {
	UID    uint32 `arg:"" help:"Message UID"`
	Folder string `help:"Folder containing the message" default:"INBOX"`
}

// Run executes the mail delete command.
func (c *MailDeleteCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	client, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	// TODO: Confirmation prompt if not --force

	if err := client.DeleteMessage(c.Folder, c.UID); err != nil {
		return err
	}

	fmt.Printf("Deleted message %d\n", c.UID)
	return nil
}

// MailReplyCmd replies to a message.
type MailReplyCmd struct {
	UID     uint32 `arg:"" help:"Message UID to reply to"`
	Body    string `help:"Reply body (plain text)" required:""`
	All     bool   `help:"Reply to all recipients" name:"all"`
	Folder  string `help:"Folder containing the message" default:"INBOX"`
}

// Run executes the mail reply command.
func (c *MailReplyCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	// Get original message
	imapClient, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer imapClient.Close()

	original, err := imapClient.GetMessage(c.Folder, c.UID, false)
	if err != nil {
		return fmt.Errorf("failed to get message: %w", err)
	}

	// Build reply
	to := original.From
	subject := original.Subject
	if !strings.HasPrefix(strings.ToLower(subject), "re:") {
		subject = "Re: " + subject
	}

	// Send via SMTP
	smtpClient := smtp.NewClient(smtp.Config{
		Host:     acct.SMTP.Host,
		Port:     acct.SMTP.Port,
		TLS:      acct.SMTP.TLS,
		StartTLS: acct.SMTP.StartTLS,
		Insecure: acct.SMTP.Insecure,
		NoTLS:    acct.SMTP.NoTLS,
		Email:    email,
		Password: password,
	})

	msg := &smtp.Message{
		From:    email,
		To:      []string{to},
		Subject: subject,
		Body:    c.Body,
	}

	if err := smtpClient.Send(context.Background(), msg); err != nil {
		return fmt.Errorf("failed to send: %w", err)
	}

	// Mark original as answered
	_ = imapClient.SetFlag(c.Folder, c.UID, "answered", true)

	fmt.Printf("Replied to %s\n", to)
	return nil
}

// MailForwardCmd forwards a message.
type MailForwardCmd struct {
	UID    uint32 `arg:"" help:"Message UID to forward"`
	To     string `help:"Forward to (comma-separated)" required:""`
	Body   string `help:"Additional message (plain text)"`
	Folder string `help:"Folder containing the message" default:"INBOX"`
}

// Run executes the mail forward command.
func (c *MailForwardCmd) Run(root *Root) error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("failed to load config: %w", err)
	}

	email := root.Account
	if email == "" {
		email = cfg.DefaultAccount
	}
	if email == "" {
		return fmt.Errorf("no account specified")
	}

	acct, err := cfg.GetAccount(email)
	if err != nil {
		return err
	}

	password, err := cfg.GetPassword(email)
	if err != nil {
		return fmt.Errorf("failed to get password: %w", err)
	}

	// Get original message
	imapClient, err := imap.Connect(imap.Config{
		Host:     acct.IMAP.Host,
		Port:     acct.IMAP.Port,
		TLS:      acct.IMAP.TLS,
		Insecure: acct.IMAP.Insecure,
		NoTLS:    acct.IMAP.NoTLS,
		Email:    email,
		Password: password,
	})
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer imapClient.Close()

	original, err := imapClient.GetMessage(c.Folder, c.UID, false)
	if err != nil {
		return fmt.Errorf("failed to get message: %w", err)
	}

	// Build forwarded message
	subject := original.Subject
	if !strings.HasPrefix(strings.ToLower(subject), "fwd:") {
		subject = "Fwd: " + subject
	}

	body := c.Body
	if body != "" {
		body += "\n\n"
	}
	body += "---------- Forwarded message ----------\n"
	body += fmt.Sprintf("From: %s\n", original.From)
	body += fmt.Sprintf("Date: %s\n", original.Date)
	body += fmt.Sprintf("Subject: %s\n\n", original.Subject)
	body += original.Body

	// Send via SMTP
	smtpClient := smtp.NewClient(smtp.Config{
		Host:     acct.SMTP.Host,
		Port:     acct.SMTP.Port,
		TLS:      acct.SMTP.TLS,
		StartTLS: acct.SMTP.StartTLS,
		Insecure: acct.SMTP.Insecure,
		NoTLS:    acct.SMTP.NoTLS,
		Email:    email,
		Password: password,
	})

	to := parseRecipients(c.To)

	msg := &smtp.Message{
		From:    email,
		To:      to,
		Subject: subject,
		Body:    body,
	}

	if err := smtpClient.Send(context.Background(), msg); err != nil {
		return fmt.Errorf("failed to send: %w", err)
	}

	fmt.Printf("Forwarded to %v\n", to)
	return nil
}
```

### internal/cli/mail_test.go

```go
package cli

import (
	"testing"

	"github.com/stretchr/testify/assert"
)

func TestParseRecipients(t *testing.T) {
	tests := []struct {
		input    string
		expected []string
	}{
		{"", nil},
		{"a@example.com", []string{"a@example.com"}},
		{"a@example.com,b@example.com", []string{"a@example.com", "b@example.com"}},
		{"a@example.com, b@example.com", []string{"a@example.com", "b@example.com"}},
		{"  a@example.com  ,  b@example.com  ", []string{"a@example.com", "b@example.com"}},
		{"a@example.com,,b@example.com", []string{"a@example.com", "b@example.com"}},
		{"  ,  ,  ", []string{}},
	}

	for _, tt := range tests {
		t.Run(tt.input, func(t *testing.T) {
			got := parseRecipients(tt.input)
			assert.Equal(t, tt.expected, got)
		})
	}
}
```

### internal/cli/root.go

```go
// Package cli defines the command-line interface for sog.
package cli

import (
	"fmt"
	"os"
)

// Root is the top-level CLI structure.
type Root struct {
	// Global flags (matching gog patterns)
	AIHelp  bool        `name:"ai-help" help:"Show detailed help for AI/LLM agents"`
	Account string      `help:"Account email to use" env:"SOG_ACCOUNT" short:"a"`
	JSON    bool        `help:"Output JSON to stdout (best for scripting)" xor:"format"`
	Plain   bool        `help:"Output stable, parseable text to stdout (TSV; no colors)" xor:"format"`
	Color   string      `help:"Color output: auto|always|never" default:"auto" enum:"auto,always,never"`
	Force   bool        `help:"Skip confirmations for destructive commands"`
	NoInput bool        `help:"Never prompt; fail instead (useful for CI)" name:"no-input"`
	Verbose bool        `help:"Enable verbose logging" short:"v"`
	Version VersionFlag `name:"version" help:"Print version and exit"`

	// Subcommands
	Auth     AuthCmd     `cmd:"" help:"Manage accounts"`
	Mail     MailCmd     `cmd:"" aliases:"m" help:"Read and send mail"`
	Cal      CalCmd      `cmd:"" aliases:"c" help:"Calendar operations (CalDAV)"`
	Contacts ContactsCmd `cmd:"" aliases:"con" help:"Contact operations (CardDAV)"`
	Tasks    TasksCmd    `cmd:"" aliases:"t" help:"Task operations (CalDAV VTODO)"`
	Drive    DriveCmd    `cmd:"" aliases:"files" help:"File operations (WebDAV)"`
	Invite   InviteCmd   `cmd:"" aliases:"inv" help:"Meeting invitations (iTIP/iMIP)"`
	Folders  FoldersCmd  `cmd:"" aliases:"f" help:"Manage folders"`
	Drafts   DraftsCmd   `cmd:"" aliases:"d" help:"Manage drafts"`
	Idle     IdleCmd     `cmd:"" help:"Watch for new mail (IMAP IDLE)"`
}

// VersionFlag handles --version.
type VersionFlag string

// BeforeApply prints version and exits.
func (v VersionFlag) BeforeApply() error {
	fmt.Println(v)
	os.Exit(0)
	return nil
}

// AIHelpText contains the detailed help for AI/LLM agents.
var AIHelpText = `# sog — Standards Ops Gadget

CLI for IMAP/SMTP/CalDAV/CardDAV/WebDAV.
Open-standards alternative to gog (Google) and mog (Microsoft).

## Quick Start

sog auth add you@fastmail.com --discover
sog auth test
sog mail list

## Global Flags

--account, -a    Account email to use ($SOG_ACCOUNT)
--json           JSON output (for scripting)
--plain          TSV output (parseable)
--force          Skip confirmations
--no-input       Never prompt (CI mode)
--verbose, -v    Debug logging
--ai-help        This help text

## Authentication

sog auth add <email> [flags]
  --discover       Auto-discover servers from DNS
  --imap-host      IMAP server hostname
  --imap-port      IMAP port (default: 993)
  --smtp-host      SMTP server hostname
  --smtp-port      SMTP port (default: 587)
  --caldav-url     CalDAV server URL
  --carddav-url    CardDAV server URL
  --webdav-url     WebDAV server URL
  --password       Password (stored in keychain)

sog auth list                    List accounts
sog auth test [email]            Test connection
sog auth remove <email>          Remove account
sog auth password <email>        Set protocol-specific passwords
  --imap, --smtp, --caldav, --carddav, --webdav

## Mail (IMAP/SMTP)

sog mail list [folder]
  --max N          Maximum messages (default: 20)
  --unseen         Only unread messages

sog mail get <uid>
  --headers        Headers only
  --raw            Raw RFC822 format

sog mail search <query>
  IMAP SEARCH syntax: FROM, TO, SUBJECT, SINCE, BEFORE, etc.
  Example: sog mail search "FROM john SINCE 1-Jan-2026"

sog mail send --to <email> --subject <text> [flags]
  --to             Recipient(s)
  --cc             CC recipient(s)
  --bcc            BCC recipient(s)
  --subject        Subject line
  --body           Message body
  --body-file      Read body from file (- for stdin)

sog mail reply <uid> --body <text>
sog mail forward <uid> --to <email>
sog mail move <uid> <folder>
sog mail copy <uid> <folder>
sog mail flag <uid> <flag>       Flags: seen, flagged, answered, deleted
sog mail unflag <uid> <flag>
sog mail delete <uid>

## Folders

sog folders list
sog folders create <name>
sog folders delete <name>
sog folders rename <old> <new>

## Drafts

sog drafts list
sog drafts create [flags]        Same flags as mail send
sog drafts send <uid>
sog drafts delete <uid>

## Calendar (CalDAV)

sog cal list [calendar]
  --from           Start date (default: today)
  --to             End date (default: +30d)
  --max            Maximum events

sog cal get <uid>
sog cal search <query>           Search in title/description/location
sog cal today [calendar]
sog cal week [calendar]

sog cal create <title> --start <datetime> [flags]
  --start          Start time (YYYY-MM-DDTHH:MM or YYYY-MM-DD for all-day)
  --end            End time
  --duration       Duration (1h, 30m)
  --location       Location
  --description    Description

sog cal update <uid> [flags]     Same flags as create
sog cal delete <uid>
sog cal calendars                List calendars

## Contacts (CardDAV)

sog contacts list [address-book]
  --max            Maximum contacts

sog contacts get <uid>
sog contacts search <query>      Search name/email/phone

sog contacts create <name> [flags]
  -e, --email      Email address(es)
  -p, --phone      Phone number(s)
  --org            Organization
  --title          Job title
  --note           Note

sog contacts update <uid> [flags]  Same flags as create
sog contacts delete <uid>
sog contacts books               List address books

## Tasks (CalDAV VTODO)

sog tasks list [list]
  --all            Include completed tasks

sog tasks add <title> [flags]
  --due            Due date (YYYY-MM-DD)
  -p, --priority   Priority (1-9, 1=highest)
  -d, --description Description

sog tasks get <uid>
sog tasks update <uid> [flags]   Same flags as add
sog tasks done <uid>             Mark complete
sog tasks undo <uid>             Mark incomplete
sog tasks delete <uid>
sog tasks clear                  Delete all completed tasks
sog tasks due <date>             Tasks due by date
sog tasks overdue                Overdue tasks
sog tasks lists                  List task lists

## Files (WebDAV)

sog drive ls [path]
  -l               Long format with details
  --all            Show hidden files

sog drive get <path>             Get file metadata
sog drive download <remote> [local]
sog drive upload <local> [remote]
sog drive mkdir <path>
sog drive delete <path>
sog drive move <src> <dst>
sog drive copy <src> <dst>
sog drive cat <path>             Output file to stdout

## Meeting Invites (iTIP/iMIP)

sog invite send <summary> <attendees>... --start <datetime> [flags]
  --start          Start time
  --duration       Duration (default: 1h)
  --location       Location
  --description    Description

sog invite reply <file> --status <accept|decline|tentative>
  --comment        Optional comment

sog invite cancel <uid> <attendees>...
sog invite parse <file>          Parse .ics file
sog invite preview <summary> <attendees>... --start <datetime>

## IMAP IDLE

sog idle [folder]                Watch for new mail (push notifications)
  --timeout        Timeout in seconds

## Output Formats

Default: Human-readable colored output
--json:  One JSON object per line (JSONL)
--plain: Tab-separated values (TSV)

## Environment Variables

SOG_ACCOUNT      Default account email

## Examples

# List recent emails
sog mail list --max 10

# Send an email
sog mail send --to user@example.com --subject "Hello" --body "Hi there"

# Today's calendar
sog cal today

# Create a meeting with invite
sog invite send "Team Sync" alice@example.com bob@example.com \
  --start "2026-01-25T14:00" --duration 30m --location "Zoom"

# Add a task
sog tasks add "Review PR" --due 2026-01-26 -p 1

# Upload a file
sog drive upload report.pdf /documents/

# Search contacts
sog contacts search "John"
`
```

### internal/cli/tasks.go

```go
package cli

import (
	"context"
	"fmt"
	"strings"
	"time"

	"github.com/visionik/sogcli/internal/caldav"
)

// TasksCmd handles task operations.
type TasksCmd struct {
	List    TasksListCmd    `cmd:"" help:"List tasks"`
	Add     TasksAddCmd     `cmd:"" aliases:"create" help:"Add a task"`
	Get     TasksGetCmd     `cmd:"" help:"Get task details"`
	Update  TasksUpdateCmd  `cmd:"" help:"Update a task"`
	Done    TasksDoneCmd    `cmd:"" aliases:"complete" help:"Mark task as complete"`
	Undo    TasksUndoCmd    `cmd:"" aliases:"uncomplete,undone" help:"Mark task as incomplete"`
	Delete  TasksDeleteCmd  `cmd:"" aliases:"rm,del" help:"Delete a task"`
	Clear   TasksClearCmd   `cmd:"" help:"Clear completed tasks"`
	Due     TasksDueCmd     `cmd:"" help:"Tasks due by date"`
	Overdue TasksOverdueCmd `cmd:"" help:"Overdue tasks"`
	Lists   TasksListsCmd   `cmd:"" help:"List task lists (calendars)"`
}

// TasksListCmd lists tasks.
type TasksListCmd struct {
	List      string `arg:"" optional:"" help:"Task list path (default: primary)"`
	All       bool   `help:"Include completed tasks"`
	Max       int    `help:"Maximum tasks to return" default:"50"`
}

// Run executes the tasks list command.
func (c *TasksListCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	ctx := context.Background()
	tasks, err := client.ListTasks(ctx, listPath, c.All)
	if err != nil {
		return fmt.Errorf("failed to list tasks: %w", err)
	}

	if len(tasks) == 0 {
		fmt.Println("No tasks found.")
		return nil
	}

	// Limit results
	if c.Max > 0 && len(tasks) > c.Max {
		tasks = tasks[:c.Max]
	}

	if root.JSON {
		return outputTasksJSON(tasks)
	}

	return outputTasksTable(tasks)
}

// TasksAddCmd adds a new task.
type TasksAddCmd struct {
	Title       string   `arg:"" help:"Task title"`
	Due         string   `help:"Due date (YYYY-MM-DD or YYYY-MM-DDTHH:MM)"`
	Priority    int      `help:"Priority (1-9, 1=highest)" short:"p"`
	Description string   `help:"Task description" short:"d"`
	Categories  []string `help:"Categories/tags" short:"c"`
	List        string   `help:"Task list path (default: primary)"`
}

// Run executes the tasks add command.
func (c *TasksAddCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	task := &caldav.Task{
		UID:         generateTaskUID(),
		Summary:     c.Title,
		Description: c.Description,
		Priority:    c.Priority,
		Categories:  c.Categories,
		Status:      caldav.TaskStatusNeedsAction,
	}

	// Parse due date
	if c.Due != "" {
		due, err := parseTaskDate(c.Due)
		if err != nil {
			return fmt.Errorf("invalid --due: %w", err)
		}
		task.Due = due
	}

	ctx := context.Background()
	if err := client.CreateTask(ctx, listPath, task); err != nil {
		return fmt.Errorf("failed to create task: %w", err)
	}

	if root.JSON {
		return outputTasksJSON([]caldav.Task{*task})
	}

	fmt.Printf("Created task: %s (%s)\n", task.Summary, task.UID)
	return nil
}

// TasksGetCmd gets task details.
type TasksGetCmd struct {
	UID  string `arg:"" help:"Task UID"`
	List string `help:"Task list path (default: primary)"`
}

// Run executes the tasks get command.
func (c *TasksGetCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	ctx := context.Background()
	task, err := client.GetTask(ctx, listPath, c.UID)
	if err != nil {
		return fmt.Errorf("failed to get task: %w", err)
	}

	if root.JSON {
		return outputTasksJSON([]caldav.Task{*task})
	}

	return outputTaskDetail(task)
}

// TasksUpdateCmd updates a task.
type TasksUpdateCmd struct {
	UID         string `arg:"" help:"Task UID"`
	Title       string `help:"New title"`
	Due         string `help:"New due date (YYYY-MM-DD)"`
	Priority    int    `help:"New priority (1-9)" short:"p"`
	Description string `help:"New description" short:"d"`
	List        string `help:"Task list path (default: primary)"`
}

// Run executes the tasks update command.
func (c *TasksUpdateCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	ctx := context.Background()
	task, err := client.GetTask(ctx, listPath, c.UID)
	if err != nil {
		return fmt.Errorf("failed to get task: %w", err)
	}

	// Apply updates
	if c.Title != "" {
		task.Summary = c.Title
	}
	if c.Due != "" {
		due, err := parseTaskDate(c.Due)
		if err != nil {
			return fmt.Errorf("invalid --due: %w", err)
		}
		task.Due = due
	}
	if c.Priority > 0 {
		task.Priority = c.Priority
	}
	if c.Description != "" {
		task.Description = c.Description
	}

	if err := client.UpdateTask(ctx, listPath, task); err != nil {
		return fmt.Errorf("failed to update task: %w", err)
	}

	fmt.Printf("Updated task: %s\n", c.UID)
	return nil
}

// TasksDoneCmd marks a task as complete.
type TasksDoneCmd struct {
	UID  string `arg:"" help:"Task UID"`
	List string `help:"Task list path (default: primary)"`
}

// Run executes the tasks done command.
func (c *TasksDoneCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	ctx := context.Background()
	if err := client.CompleteTask(ctx, listPath, c.UID); err != nil {
		return fmt.Errorf("failed to complete task: %w", err)
	}

	fmt.Printf("Completed task: %s\n", c.UID)
	return nil
}

// TasksUndoCmd marks a task as incomplete.
type TasksUndoCmd struct {
	UID  string `arg:"" help:"Task UID"`
	List string `help:"Task list path (default: primary)"`
}

// Run executes the tasks undo command.
func (c *TasksUndoCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	ctx := context.Background()
	if err := client.UncompleteTask(ctx, listPath, c.UID); err != nil {
		return fmt.Errorf("failed to uncomplete task: %w", err)
	}

	fmt.Printf("Uncompleted task: %s\n", c.UID)
	return nil
}

// TasksDeleteCmd deletes a task.
type TasksDeleteCmd struct {
	UID  string `arg:"" help:"Task UID"`
	List string `help:"Task list path (default: primary)"`
}

// Run executes the tasks delete command.
func (c *TasksDeleteCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	ctx := context.Background()
	if err := client.DeleteTask(ctx, listPath, c.UID); err != nil {
		return fmt.Errorf("failed to delete task: %w", err)
	}

	fmt.Printf("Deleted task: %s\n", c.UID)
	return nil
}

// TasksClearCmd clears completed tasks.
type TasksClearCmd struct {
	List string `help:"Task list path (default: primary)"`
}

// Run executes the tasks clear command.
func (c *TasksClearCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	ctx := context.Background()
	tasks, err := client.ListTasks(ctx, listPath, true) // include completed
	if err != nil {
		return fmt.Errorf("failed to list tasks: %w", err)
	}

	count := 0
	for _, t := range tasks {
		if t.Status == caldav.TaskStatusCompleted {
			if err := client.DeleteTask(ctx, listPath, t.UID); err != nil {
				fmt.Printf("Failed to delete %s: %v\n", t.UID, err)
				continue
			}
			count++
		}
	}

	fmt.Printf("Cleared %d completed tasks\n", count)
	return nil
}

// TasksDueCmd lists tasks due by a date.
type TasksDueCmd struct {
	Date string `arg:"" help:"Due date (YYYY-MM-DD, today, tomorrow, +Nd)"`
	List string `help:"Task list path (default: primary)"`
}

// Run executes the tasks due command.
func (c *TasksDueCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	dueBy, err := parseDate(c.Date)
	if err != nil {
		return fmt.Errorf("invalid date: %w", err)
	}
	// Include the full day
	dueBy = dueBy.AddDate(0, 0, 1)

	ctx := context.Background()
	allTasks, err := client.ListTasks(ctx, listPath, false)
	if err != nil {
		return fmt.Errorf("failed to list tasks: %w", err)
	}

	// Filter by due date
	var tasks []caldav.Task
	for _, t := range allTasks {
		if !t.Due.IsZero() && t.Due.Before(dueBy) {
			tasks = append(tasks, t)
		}
	}

	if len(tasks) == 0 {
		fmt.Println("No tasks due.")
		return nil
	}

	if root.JSON {
		return outputTasksJSON(tasks)
	}

	return outputTasksTable(tasks)
}

// TasksOverdueCmd lists overdue tasks.
type TasksOverdueCmd struct {
	List string `help:"Task list path (default: primary)"`
}

// Run executes the tasks overdue command.
func (c *TasksOverdueCmd) Run(root *Root) error {
	client, listPath, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	if c.List != "" {
		listPath = c.List
	}

	now := time.Now()

	ctx := context.Background()
	allTasks, err := client.ListTasks(ctx, listPath, false)
	if err != nil {
		return fmt.Errorf("failed to list tasks: %w", err)
	}

	// Filter overdue
	var tasks []caldav.Task
	for _, t := range allTasks {
		if !t.Due.IsZero() && t.Due.Before(now) {
			tasks = append(tasks, t)
		}
	}

	if len(tasks) == 0 {
		fmt.Println("No overdue tasks.")
		return nil
	}

	if root.JSON {
		return outputTasksJSON(tasks)
	}

	return outputTasksTable(tasks)
}

// TasksListsCmd lists available task lists.
type TasksListsCmd struct{}

// Run executes the tasks lists command.
func (c *TasksListsCmd) Run(root *Root) error {
	client, _, err := getCalDAVClientForTasks(root)
	if err != nil {
		return err
	}
	defer client.Close()

	ctx := context.Background()
	calendars, err := client.FindCalendars(ctx)
	if err != nil {
		return fmt.Errorf("failed to list task lists: %w", err)
	}

	if len(calendars) == 0 {
		fmt.Println("No task lists found.")
		return nil
	}

	if root.JSON {
		return outputCalendarsJSON(calendars)
	}

	fmt.Printf("%-50s %s\n", "PATH", "NAME")
	for _, cal := range calendars {
		fmt.Printf("%-50s %s\n", cal.Path, cal.Name)
	}
	return nil
}

// getCalDAVClientForTasks creates a CalDAV client from config for task operations.
func getCalDAVClientForTasks(root *Root) (*caldav.Client, string, error) {
	// Reuse the calendar client - tasks are stored in CalDAV
	return getCalDAVClient(root)
}

// parseTaskDate parses a date string for task due dates.
func parseTaskDate(s string) (time.Time, error) {
	// Try datetime first
	t, err := time.Parse("2006-01-02T15:04", s)
	if err == nil {
		return t, nil
	}

	// Try date only (set to end of day)
	t, err = time.Parse("2006-01-02", s)
	if err == nil {
		return t.Add(23*time.Hour + 59*time.Minute), nil
	}

	// Try relative dates
	return parseDate(s)
}

// generateTaskUID generates a unique identifier for a task.
func generateTaskUID() string {
	return fmt.Sprintf("task-%d@sog", time.Now().UnixNano())
}

// outputTasksJSON outputs tasks as JSON.
func outputTasksJSON(tasks []caldav.Task) error {
	for _, t := range tasks {
		dueStr := ""
		if !t.Due.IsZero() {
			dueStr = t.Due.Format(time.RFC3339)
		}
		fmt.Printf(`{"uid":"%s","summary":"%s","status":"%s","due":"%s","priority":%d}`+"\n",
			t.UID, t.Summary, t.Status, dueStr, t.Priority)
	}
	return nil
}

// outputTasksTable outputs tasks as a table.
func outputTasksTable(tasks []caldav.Task) error {
	fmt.Printf("%-4s %-12s %-8s %s\n", "PRI", "DUE", "STATUS", "SUMMARY")
	for _, t := range tasks {
		pri := "-"
		if t.Priority > 0 {
			pri = fmt.Sprintf("%d", t.Priority)
		}
		due := "-"
		if !t.Due.IsZero() {
			due = t.Due.Format("2006-01-02")
		}
		status := statusShort(t.Status)
		summary := t.Summary
		if len(summary) > 50 {
			summary = summary[:47] + "..."
		}
		fmt.Printf("%-4s %-12s %-8s %s\n", pri, due, status, summary)
	}
	return nil
}

// statusShort returns a short status string.
func statusShort(status string) string {
	switch status {
	case caldav.TaskStatusNeedsAction:
		return "TODO"
	case caldav.TaskStatusInProcess:
		return "DOING"
	case caldav.TaskStatusCompleted:
		return "DONE"
	case caldav.TaskStatusCancelled:
		return "CANCEL"
	default:
		return status
	}
}

// outputTaskDetail outputs a single task in detail.
func outputTaskDetail(task *caldav.Task) error {
	fmt.Printf("UID:         %s\n", task.UID)
	fmt.Printf("Summary:     %s\n", task.Summary)
	fmt.Printf("Status:      %s\n", task.Status)
	if task.Priority > 0 {
		fmt.Printf("Priority:    %d\n", task.Priority)
	}
	if !task.Due.IsZero() {
		fmt.Printf("Due:         %s\n", task.Due.Format("2006-01-02 15:04"))
	}
	if !task.Start.IsZero() {
		fmt.Printf("Start:       %s\n", task.Start.Format("2006-01-02 15:04"))
	}
	if !task.Completed.IsZero() {
		fmt.Printf("Completed:   %s\n", task.Completed.Format("2006-01-02 15:04"))
	}
	if task.Percent > 0 {
		fmt.Printf("Progress:    %d%%\n", task.Percent)
	}
	if len(task.Categories) > 0 {
		fmt.Printf("Categories:  %s\n", strings.Join(task.Categories, ", "))
	}
	if task.Description != "" {
		fmt.Printf("Description: %s\n", task.Description)
	}
	return nil
}
```

### internal/config/config.go

```go
// Package config handles sog configuration and account management.
package config

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
)

// Config holds the sog configuration.
type Config struct {
	Accounts       map[string]Account `json:"accounts"`
	DefaultAccount string             `json:"default_account,omitempty"`
	Storage        string             `json:"storage,omitempty"` // keychain or file
	path           string
}

// Account holds configuration for a mail account.
type Account struct {
	Email   string        `json:"email"`
	IMAP    ServerConfig  `json:"imap"`
	SMTP    ServerConfig  `json:"smtp"`
	CalDAV  CalDAVConfig  `json:"caldav,omitempty"`
	CardDAV CardDAVConfig `json:"carddav,omitempty"`
	WebDAV  WebDAVConfig  `json:"webdav,omitempty"`
}

// CalDAVConfig holds CalDAV server configuration.
type CalDAVConfig struct {
	URL             string `json:"url,omitempty"`
	DefaultCalendar string `json:"default_calendar,omitempty"`
}

// CardDAVConfig holds CardDAV server configuration.
type CardDAVConfig struct {
	URL                string `json:"url,omitempty"`
	DefaultAddressBook string `json:"default_address_book,omitempty"`
}

// WebDAVConfig holds WebDAV server configuration.
type WebDAVConfig struct {
	URL string `json:"url,omitempty"`
}

// ServerConfig holds server connection details.
type ServerConfig struct {
	Host       string `json:"host"`
	Port       int    `json:"port"`
	TLS        bool   `json:"tls,omitempty"`
	StartTLS   bool   `json:"starttls,omitempty"`
	Insecure   bool   `json:"insecure,omitempty"`   // Skip TLS cert verification
	NoTLS      bool   `json:"no_tls,omitempty"`     // Disable TLS entirely
}

// configDir returns the config directory path.
func configDir() (string, error) {
	home, err := os.UserHomeDir()
	if err != nil {
		return "", err
	}
	return filepath.Join(home, ".config", "sog"), nil
}

// configPath returns the config file path.
func configPath() (string, error) {
	dir, err := configDir()
	if err != nil {
		return "", err
	}
	return filepath.Join(dir, "config.json"), nil
}

// Load loads the configuration from disk.
func Load() (*Config, error) {
	path, err := configPath()
	if err != nil {
		return nil, err
	}

	cfg := &Config{
		Accounts: make(map[string]Account),
		path:     path,
	}

	data, err := os.ReadFile(path)
	if os.IsNotExist(err) {
		return cfg, nil
	}
	if err != nil {
		return nil, fmt.Errorf("failed to read config: %w", err)
	}

	if err := json.Unmarshal(data, cfg); err != nil {
		return nil, fmt.Errorf("failed to parse config: %w", err)
	}

	cfg.path = path

	// Set storage type from config
	if cfg.Storage == "file" {
		SetStorageType(StorageFile)
	} else {
		SetStorageType(StorageKeyring)
	}

	return cfg, nil
}

// Save writes the configuration to disk.
func (c *Config) Save() error {
	dir := filepath.Dir(c.path)
	if err := os.MkdirAll(dir, 0700); err != nil {
		return fmt.Errorf("failed to create config dir: %w", err)
	}

	data, err := json.MarshalIndent(c, "", "  ")
	if err != nil {
		return fmt.Errorf("failed to marshal config: %w", err)
	}

	if err := os.WriteFile(c.path, data, 0600); err != nil {
		return fmt.Errorf("failed to write config: %w", err)
	}

	return nil
}

// AddAccount adds an account to the configuration.
func (c *Config) AddAccount(acct Account, password string) error {
	if c.Accounts == nil {
		c.Accounts = make(map[string]Account)
	}

	c.Accounts[acct.Email] = acct

	// Set as default if first account
	if c.DefaultAccount == "" {
		c.DefaultAccount = acct.Email
	}

	// Store password in keyring
	if err := SetPassword(acct.Email, password); err != nil {
		return fmt.Errorf("failed to store password: %w", err)
	}

	return c.Save()
}

// GetAccount retrieves an account by email.
func (c *Config) GetAccount(email string) (*Account, error) {
	acct, ok := c.Accounts[email]
	if !ok {
		return nil, fmt.Errorf("account not found: %s", email)
	}
	return &acct, nil
}

// ListAccounts returns all configured accounts.
func (c *Config) ListAccounts() []Account {
	accounts := make([]Account, 0, len(c.Accounts))
	for _, acct := range c.Accounts {
		accounts = append(accounts, acct)
	}
	return accounts
}

// RemoveAccount removes an account from the configuration.
func (c *Config) RemoveAccount(email string) error {
	if _, ok := c.Accounts[email]; !ok {
		return fmt.Errorf("account not found: %s", email)
	}

	delete(c.Accounts, email)

	// Clear default if removed
	if c.DefaultAccount == email {
		c.DefaultAccount = ""
		// Set new default if accounts remain
		for e := range c.Accounts {
			c.DefaultAccount = e
			break
		}
	}

	// Remove from keyring
	_ = DeletePassword(email) // Ignore error

	return c.Save()
}

// GetPassword retrieves the password for an account.
func (c *Config) GetPassword(email string) (string, error) {
	return GetPassword(email)
}

// GetPasswordForProtocol retrieves the password for an account and protocol.
// Falls back to default password if no protocol-specific password is set.
func (c *Config) GetPasswordForProtocol(email string, protocol Protocol) (string, error) {
	return GetPasswordForProtocol(email, protocol)
}
```

### internal/config/config_test.go

```go
package config

import (
	"os"
	"path/filepath"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestConfigLoadEmpty(t *testing.T) {
	// Use temp dir
	tmpDir := t.TempDir()
	origHome := os.Getenv("HOME")
	os.Setenv("HOME", tmpDir)
	defer os.Setenv("HOME", origHome)

	cfg, err := Load()
	require.NoError(t, err)
	assert.NotNil(t, cfg)
	assert.Empty(t, cfg.Accounts)
	assert.Empty(t, cfg.DefaultAccount)
}

func TestConfigAddAccount(t *testing.T) {
	tmpDir := t.TempDir()
	origHome := os.Getenv("HOME")
	os.Setenv("HOME", tmpDir)
	defer os.Setenv("HOME", origHome)

	cfg, err := Load()
	require.NoError(t, err)

	acct := Account{
		Email: "test@example.com",
		IMAP: ServerConfig{
			Host: "imap.example.com",
			Port: 993,
			TLS:  true,
		},
		SMTP: ServerConfig{
			Host:     "smtp.example.com",
			Port:     587,
			StartTLS: true,
		},
	}

	// Note: AddAccount tries to save to keyring which may fail in test
	// We'll test the config part only
	cfg.Accounts[acct.Email] = acct
	cfg.DefaultAccount = acct.Email

	assert.Len(t, cfg.Accounts, 1)
	assert.Equal(t, "test@example.com", cfg.DefaultAccount)

	got, err := cfg.GetAccount("test@example.com")
	require.NoError(t, err)
	assert.Equal(t, "imap.example.com", got.IMAP.Host)
	assert.Equal(t, 993, got.IMAP.Port)
}

func TestConfigGetAccountNotFound(t *testing.T) {
	tmpDir := t.TempDir()
	origHome := os.Getenv("HOME")
	os.Setenv("HOME", tmpDir)
	defer os.Setenv("HOME", origHome)

	cfg, err := Load()
	require.NoError(t, err)

	_, err = cfg.GetAccount("nonexistent@example.com")
	assert.Error(t, err)
	assert.Contains(t, err.Error(), "not found")
}

func TestConfigListAccounts(t *testing.T) {
	tmpDir := t.TempDir()
	origHome := os.Getenv("HOME")
	os.Setenv("HOME", tmpDir)
	defer os.Setenv("HOME", origHome)

	cfg, err := Load()
	require.NoError(t, err)

	// Empty initially
	assert.Empty(t, cfg.ListAccounts())

	// Add accounts
	cfg.Accounts["a@example.com"] = Account{Email: "a@example.com"}
	cfg.Accounts["b@example.com"] = Account{Email: "b@example.com"}

	accounts := cfg.ListAccounts()
	assert.Len(t, accounts, 2)
}

func TestConfigSaveLoad(t *testing.T) {
	tmpDir := t.TempDir()
	origHome := os.Getenv("HOME")
	os.Setenv("HOME", tmpDir)
	defer os.Setenv("HOME", origHome)

	// Create and save
	cfg, err := Load()
	require.NoError(t, err)

	cfg.Accounts["test@example.com"] = Account{
		Email: "test@example.com",
		IMAP: ServerConfig{
			Host: "imap.example.com",
			Port: 993,
		},
	}
	cfg.DefaultAccount = "test@example.com"

	err = cfg.Save()
	require.NoError(t, err)

	// Verify file exists
	configPath := filepath.Join(tmpDir, ".config", "sog", "config.json")
	_, err = os.Stat(configPath)
	require.NoError(t, err)

	// Load again
	cfg2, err := Load()
	require.NoError(t, err)
	assert.Equal(t, "test@example.com", cfg2.DefaultAccount)
	assert.Len(t, cfg2.Accounts, 1)
}

func TestConfigRemoveAccount(t *testing.T) {
	tmpDir := t.TempDir()
	origHome := os.Getenv("HOME")
	os.Setenv("HOME", tmpDir)
	defer os.Setenv("HOME", origHome)

	cfg, err := Load()
	require.NoError(t, err)

	cfg.Accounts["a@example.com"] = Account{Email: "a@example.com"}
	cfg.Accounts["b@example.com"] = Account{Email: "b@example.com"}
	cfg.DefaultAccount = "a@example.com"

	// Remove non-default
	err = cfg.RemoveAccount("b@example.com")
	require.NoError(t, err)
	assert.Len(t, cfg.Accounts, 1)
	assert.Equal(t, "a@example.com", cfg.DefaultAccount)

	// Remove default (should pick new default)
	cfg.Accounts["c@example.com"] = Account{Email: "c@example.com"}
	err = cfg.RemoveAccount("a@example.com")
	require.NoError(t, err)
	assert.Len(t, cfg.Accounts, 1)
	assert.Equal(t, "c@example.com", cfg.DefaultAccount)
}
```

### internal/config/keyring.go

```go
package config

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"strings"

	"github.com/zalando/go-keyring"
)

const serviceName = "sog"

// StorageType represents the credential storage backend.
type StorageType string

const (
	StorageKeyring StorageType = "keychain"
	StorageFile    StorageType = "file"
)

// DefaultStorage is the default storage type.
var DefaultStorage = StorageKeyring

// CurrentStorage holds the active storage type.
var CurrentStorage = DefaultStorage

// SetStorageType sets the storage type for credentials.
func SetStorageType(st StorageType) {
	CurrentStorage = st
}

// Protocol represents a service protocol for password lookup.
type Protocol string

const (
	ProtocolDefault Protocol = ""
	ProtocolIMAP    Protocol = "imap"
	ProtocolSMTP    Protocol = "smtp"
	ProtocolCalDAV  Protocol = "caldav"
	ProtocolCardDAV Protocol = "carddav"
	ProtocolWebDAV  Protocol = "webdav"
)

// credentialsFilePath returns the path to the credentials file.
func credentialsFilePath() (string, error) {
	dir, err := configDir()
	if err != nil {
		return "", err
	}
	return filepath.Join(dir, "credentials.json"), nil
}

// FileCredentials holds credentials stored in a file.
type FileCredentials struct {
	Passwords map[string]string `json:"passwords"`
}

// loadFileCredentials loads credentials from the file.
func loadFileCredentials() (*FileCredentials, error) {
	path, err := credentialsFilePath()
	if err != nil {
		return nil, err
	}

	creds := &FileCredentials{Passwords: make(map[string]string)}

	data, err := os.ReadFile(path)
	if os.IsNotExist(err) {
		return creds, nil
	}
	if err != nil {
		return nil, fmt.Errorf("failed to read credentials: %w", err)
	}

	if err := json.Unmarshal(data, creds); err != nil {
		return nil, fmt.Errorf("failed to parse credentials: %w", err)
	}

	return creds, nil
}

// saveFileCredentials saves credentials to the file.
func saveFileCredentials(creds *FileCredentials) error {
	path, err := credentialsFilePath()
	if err != nil {
		return err
	}

	dir := filepath.Dir(path)
	if err := os.MkdirAll(dir, 0700); err != nil {
		return fmt.Errorf("failed to create config dir: %w", err)
	}

	data, err := json.MarshalIndent(creds, "", "  ")
	if err != nil {
		return fmt.Errorf("failed to marshal credentials: %w", err)
	}

	if err := os.WriteFile(path, data, 0600); err != nil {
		return fmt.Errorf("failed to write credentials: %w", err)
	}

	return nil
}

// SetPassword stores a password using the current storage type.
func SetPassword(email, password string) error {
	switch CurrentStorage {
	case StorageFile:
		return setPasswordFile(email, password)
	default:
		return setPasswordKeyring(email, password)
	}
}

// setPasswordKeyring stores a password in the system keyring.
func setPasswordKeyring(email, password string) error {
	return keyring.Set(serviceName, email, password)
}

// setPasswordFile stores a password in the credentials file.
func setPasswordFile(email, password string) error {
	creds, err := loadFileCredentials()
	if err != nil {
		return err
	}
	creds.Passwords[email] = password
	return saveFileCredentials(creds)
}

// SetPasswordForProtocol stores a protocol-specific password.
func SetPasswordForProtocol(email string, protocol Protocol, password string) error {
	if protocol == ProtocolDefault {
		return SetPassword(email, password)
	}
	key := fmt.Sprintf("%s:%s", email, protocol)
	return SetPassword(key, password)
}

// GetPassword retrieves a password using the current storage type.
// Falls back to environment variable SOG_PASSWORD_<email> if storage fails.
func GetPassword(email string) (string, error) {
	var password string
	var err error

	switch CurrentStorage {
	case StorageFile:
		password, err = getPasswordFile(email)
	default:
		password, err = getPasswordKeyring(email)
	}

	if err == nil {
		return password, nil
	}

	// Fall back to environment variable
	envKey := "SOG_PASSWORD_" + sanitizeEnvKey(email)
	if envPass := os.Getenv(envKey); envPass != "" {
		return envPass, nil
	}

	return "", fmt.Errorf("password not found for %s (tried %s and %s)", email, CurrentStorage, envKey)
}

// getPasswordKeyring retrieves a password from the system keyring.
func getPasswordKeyring(email string) (string, error) {
	return keyring.Get(serviceName, email)
}

// getPasswordFile retrieves a password from the credentials file.
func getPasswordFile(email string) (string, error) {
	creds, err := loadFileCredentials()
	if err != nil {
		return "", err
	}
	password, ok := creds.Passwords[email]
	if !ok {
		return "", fmt.Errorf("password not found in file")
	}
	return password, nil
}

// GetPasswordForProtocol retrieves a protocol-specific password.
// Falls back to: protocol-specific key → default key → environment variable.
func GetPasswordForProtocol(email string, protocol Protocol) (string, error) {
	// Try protocol-specific key first
	if protocol != ProtocolDefault {
		key := fmt.Sprintf("%s:%s", email, protocol)
		password, err := GetPassword(key)
		if err == nil {
			return password, nil
		}

		// Try protocol-specific environment variable
		envKey := fmt.Sprintf("SOG_PASSWORD_%s_%s", sanitizeEnvKey(email), strings.ToUpper(string(protocol)))
		if envPass := os.Getenv(envKey); envPass != "" {
			return envPass, nil
		}
	}

	// Fall back to default password
	return GetPassword(email)
}

// DeletePassword removes a password using the current storage type.
func DeletePassword(email string) error {
	switch CurrentStorage {
	case StorageFile:
		return deletePasswordFile(email)
	default:
		return deletePasswordKeyring(email)
	}
}

// deletePasswordKeyring removes a password from the system keyring.
func deletePasswordKeyring(email string) error {
	return keyring.Delete(serviceName, email)
}

// deletePasswordFile removes a password from the credentials file.
func deletePasswordFile(email string) error {
	creds, err := loadFileCredentials()
	if err != nil {
		return err
	}
	delete(creds.Passwords, email)
	return saveFileCredentials(creds)
}

// DeletePasswordForProtocol removes a protocol-specific password.
func DeletePasswordForProtocol(email string, protocol Protocol) error {
	if protocol == ProtocolDefault {
		return DeletePassword(email)
	}
	key := fmt.Sprintf("%s:%s", email, protocol)
	return DeletePassword(key)
}

// sanitizeEnvKey converts an email to a valid environment variable suffix.
// e.g., "user@example.com" -> "USER_EXAMPLE_COM"
func sanitizeEnvKey(email string) string {
	s := strings.ReplaceAll(email, "@", "_")
	s = strings.ReplaceAll(s, ".", "_")
	s = strings.ReplaceAll(s, "-", "_")
	return strings.ToUpper(s)
}
```

### internal/config/keyring_test.go

```go
package config

import (
	"testing"

	"github.com/stretchr/testify/assert"
)

func TestSanitizeEnvKey(t *testing.T) {
	tests := []struct {
		input    string
		expected string
	}{
		{"user@example.com", "USER_EXAMPLE_COM"},
		{"test@sub.domain.org", "TEST_SUB_DOMAIN_ORG"},
		{"user-name@test.io", "USER_NAME_TEST_IO"},
		{"simple", "SIMPLE"},
	}

	for _, tt := range tests {
		t.Run(tt.input, func(t *testing.T) {
			got := sanitizeEnvKey(tt.input)
			assert.Equal(t, tt.expected, got)
		})
	}
}
```

### internal/discover/discover.go

```go
// Package discover provides email server auto-discovery.
package discover

import (
	"fmt"
	"net"
	"strings"
)

// ServerConfig holds discovered server settings.
type ServerConfig struct {
	Host string
	Port int
}

// Result holds the discovered IMAP and SMTP settings.
type Result struct {
	IMAP *ServerConfig
	SMTP *ServerConfig
}

// Discover attempts to find IMAP and SMTP servers for an email domain.
// It tries SRV records first, then falls back to common hostnames.
func Discover(email string) (*Result, error) {
	parts := strings.Split(email, "@")
	if len(parts) != 2 {
		return nil, fmt.Errorf("invalid email address: %s", email)
	}
	domain := parts[1]

	result := &Result{}

	// Try IMAP SRV records
	if srv := lookupSRV("imaps", "tcp", domain); srv != nil {
		result.IMAP = srv
	} else if srv := lookupSRV("imap", "tcp", domain); srv != nil {
		result.IMAP = srv
	}

	// Try SMTP SRV records
	if srv := lookupSRV("submission", "tcp", domain); srv != nil {
		result.SMTP = srv
	} else if srv := lookupSRV("smtp", "tcp", domain); srv != nil {
		result.SMTP = srv
	}

	// Fall back to common hostnames
	if result.IMAP == nil {
		result.IMAP = tryCommonHosts(domain, []string{
			"imap.%s",
			"mail.%s",
			"imap.mail.%s",
		}, 993)
	}

	if result.SMTP == nil {
		result.SMTP = tryCommonHosts(domain, []string{
			"smtp.%s",
			"mail.%s",
			"smtp.mail.%s",
		}, 587)
	}

	// Check for well-known providers
	result = applyWellKnownProviders(domain, result)

	if result.IMAP == nil && result.SMTP == nil {
		return nil, fmt.Errorf("could not discover servers for %s", domain)
	}

	return result, nil
}

func lookupSRV(service, proto, domain string) *ServerConfig {
	_, addrs, err := net.LookupSRV(service, proto, domain)
	if err != nil || len(addrs) == 0 {
		return nil
	}

	// Use the highest priority (lowest number) server
	srv := addrs[0]
	return &ServerConfig{
		Host: strings.TrimSuffix(srv.Target, "."),
		Port: int(srv.Port),
	}
}

func tryCommonHosts(domain string, patterns []string, defaultPort int) *ServerConfig {
	for _, pattern := range patterns {
		host := fmt.Sprintf(pattern, domain)
		if _, err := net.LookupHost(host); err == nil {
			return &ServerConfig{
				Host: host,
				Port: defaultPort,
			}
		}
	}
	return nil
}

func applyWellKnownProviders(domain string, result *Result) *Result {
	// Google Workspace / Gmail
	if isGoogleDomain(domain) {
		if result.IMAP == nil {
			result.IMAP = &ServerConfig{Host: "imap.gmail.com", Port: 993}
		}
		if result.SMTP == nil {
			result.SMTP = &ServerConfig{Host: "smtp.gmail.com", Port: 587}
		}
	}

	// Microsoft 365 / Outlook
	if isMicrosoftDomain(domain) {
		if result.IMAP == nil {
			result.IMAP = &ServerConfig{Host: "outlook.office365.com", Port: 993}
		}
		if result.SMTP == nil {
			result.SMTP = &ServerConfig{Host: "smtp.office365.com", Port: 587}
		}
	}

	return result
}

func isGoogleDomain(domain string) bool {
	// Check MX records for Google
	mxs, err := net.LookupMX(domain)
	if err != nil {
		return false
	}
	for _, mx := range mxs {
		if strings.Contains(strings.ToLower(mx.Host), "google") ||
			strings.Contains(strings.ToLower(mx.Host), "googlemail") {
			return true
		}
	}
	return domain == "gmail.com" || domain == "googlemail.com"
}

func isMicrosoftDomain(domain string) bool {
	// Check MX records for Microsoft
	mxs, err := net.LookupMX(domain)
	if err != nil {
		return false
	}
	for _, mx := range mxs {
		if strings.Contains(strings.ToLower(mx.Host), "outlook") ||
			strings.Contains(strings.ToLower(mx.Host), "microsoft") {
			return true
		}
	}
	return domain == "outlook.com" || domain == "hotmail.com" || domain == "live.com"
}
```

### internal/discover/discover_test.go

```go
package discover

import (
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestDiscoverGmail(t *testing.T) {
	result, err := Discover("test@gmail.com")
	require.NoError(t, err)
	require.NotNil(t, result)
	
	assert.Equal(t, "imap.gmail.com", result.IMAP.Host)
	assert.Equal(t, 993, result.IMAP.Port)
	assert.Equal(t, "smtp.gmail.com", result.SMTP.Host)
	assert.Equal(t, 587, result.SMTP.Port)
}

func TestDiscoverCustomDomain(t *testing.T) {
	// Test discovery for a domain with mail servers
	result, err := Discover("test@entrenext.com")
	require.NoError(t, err)
	require.NotNil(t, result)
	
	// Should find IMAP and SMTP servers
	require.NotNil(t, result.IMAP)
	require.NotNil(t, result.SMTP)
	assert.NotEmpty(t, result.IMAP.Host)
	assert.NotEmpty(t, result.SMTP.Host)
}

func TestDiscoverInvalidEmail(t *testing.T) {
	_, err := Discover("invalid-email")
	assert.Error(t, err)
}

func TestIsGoogleDomain(t *testing.T) {
	assert.True(t, isGoogleDomain("gmail.com"))
	assert.True(t, isGoogleDomain("googlemail.com"))
}

func TestIsMicrosoftDomain(t *testing.T) {
	assert.True(t, isMicrosoftDomain("outlook.com"))
	assert.True(t, isMicrosoftDomain("hotmail.com"))
	assert.True(t, isMicrosoftDomain("live.com"))
}
```

### internal/imap/client.go

```go
// Package imap provides IMAP client functionality.
package imap

import (
	"crypto/tls"
	"fmt"
	"strings"
	"time"

	"github.com/emersion/go-imap/v2"
	"github.com/emersion/go-imap/v2/imapclient"
)

// Client wraps an IMAP connection.
type Client struct {
	client *imapclient.Client
	email  string
}

// Config holds IMAP connection configuration.
type Config struct {
	Host     string
	Port     int
	TLS      bool
	Insecure bool // Skip TLS cert verification
	NoTLS    bool // Disable TLS entirely
	Email    string
	Password string
}

// Connect establishes an IMAP connection.
func Connect(cfg Config) (*Client, error) {
	addr := fmt.Sprintf("%s:%d", cfg.Host, cfg.Port)

	var client *imapclient.Client
	var err error

	if cfg.NoTLS {
		// Plain text connection
		client, err = imapclient.DialInsecure(addr, nil)
	} else if cfg.TLS {
		// TLS connection
		tlsConfig := &tls.Config{
			ServerName:         cfg.Host,
			InsecureSkipVerify: cfg.Insecure,
		}
		opts := &imapclient.Options{
			TLSConfig: tlsConfig,
		}
		client, err = imapclient.DialTLS(addr, opts)
	} else {
		client, err = imapclient.DialInsecure(addr, nil)
	}
	if err != nil {
		return nil, fmt.Errorf("failed to connect: %w", err)
	}

	// Login
	if err := client.Login(cfg.Email, cfg.Password).Wait(); err != nil {
		client.Close()
		return nil, fmt.Errorf("failed to login: %w", err)
	}

	return &Client{client: client, email: cfg.Email}, nil
}

// Close closes the IMAP connection.
func (c *Client) Close() error {
	if c.client != nil {
		return c.client.Close()
	}
	return nil
}

// ListFolders returns all mailbox names.
func (c *Client) ListFolders() ([]string, error) {
	listCmd := c.client.List("", "*", nil)
	mailboxes, err := listCmd.Collect()
	if err != nil {
		return nil, fmt.Errorf("failed to list folders: %w", err)
	}

	names := make([]string, len(mailboxes))
	for i, mb := range mailboxes {
		names[i] = mb.Mailbox
	}
	return names, nil
}

// Message represents an email message.
type Message struct {
	UID     uint32
	Subject string
	From    string
	To      string
	Date    string
	Seen    bool
	Body    string
}

// ListMessages returns messages from a folder.
func (c *Client) ListMessages(folder string, max int, unseenOnly bool) ([]Message, error) {
	// Select mailbox
	selectData, err := c.client.Select(folder, nil).Wait()
	if err != nil {
		return nil, fmt.Errorf("failed to select folder: %w", err)
	}

	// If no messages, return early
	if selectData.NumMessages == 0 {
		return nil, nil
	}

	// Build sequence set for last N messages
	start := uint32(1)
	if selectData.NumMessages > uint32(max) {
		start = selectData.NumMessages - uint32(max) + 1
	}
	seqSet := imap.SeqSet{}
	seqSet.AddRange(start, selectData.NumMessages)

	// Fetch messages
	fetchOptions := &imap.FetchOptions{
		Flags:    true,
		Envelope: true,
		UID:      true,
	}

	fetchCmd := c.client.Fetch(seqSet, fetchOptions)
	messages := make([]Message, 0, max)

	for {
		msgData := fetchCmd.Next()
		if msgData == nil {
			break
		}

		buf, err := msgData.Collect()
		if err != nil {
			continue
		}

		m := Message{
			UID: uint32(buf.UID),
		}

		if buf.Envelope != nil {
			m.Subject = buf.Envelope.Subject
			m.Date = buf.Envelope.Date.Format("Jan 02")
			if len(buf.Envelope.From) > 0 {
				from := buf.Envelope.From[0]
				if from.Name != "" {
					m.From = from.Name
				} else {
					m.From = from.Addr()
				}
			}
		}

		for _, f := range buf.Flags {
			if f == imap.FlagSeen {
				m.Seen = true
				break
			}
		}

		messages = append(messages, m)
	}

	if err := fetchCmd.Close(); err != nil {
		return nil, fmt.Errorf("failed to fetch: %w", err)
	}

	return messages, nil
}

// GetMessage fetches a single message by UID.
func (c *Client) GetMessage(folder string, uid uint32, headersOnly bool) (*Message, error) {
	// Select mailbox
	_, err := c.client.Select(folder, nil).Wait()
	if err != nil {
		return nil, fmt.Errorf("failed to select folder: %w", err)
	}

	uidSet := imap.UIDSet{}
	uidSet.AddNum(imap.UID(uid))

	fetchOptions := &imap.FetchOptions{
		Flags:    true,
		Envelope: true,
		UID:      true,
	}

	if !headersOnly {
		fetchOptions.BodySection = []*imap.FetchItemBodySection{{}}
	}

	fetchCmd := c.client.Fetch(uidSet, fetchOptions)

	msgData := fetchCmd.Next()
	if msgData == nil {
		return nil, fmt.Errorf("message not found: %d", uid)
	}

	buf, err := msgData.Collect()
	if err != nil {
		return nil, fmt.Errorf("failed to collect message: %w", err)
	}

	m := &Message{
		UID: uint32(buf.UID),
	}

	if buf.Envelope != nil {
		m.Subject = buf.Envelope.Subject
		m.Date = buf.Envelope.Date.String()
		if len(buf.Envelope.From) > 0 {
			m.From = buf.Envelope.From[0].Addr()
		}
		if len(buf.Envelope.To) > 0 {
			m.To = buf.Envelope.To[0].Addr()
		}
	}

	// Extract body
	if len(buf.BodySection) > 0 {
		m.Body = string(buf.BodySection[0].Bytes)
	}

	if err := fetchCmd.Close(); err != nil {
		return nil, fmt.Errorf("failed to fetch: %w", err)
	}

	return m, nil
}

// SearchMessages searches for messages matching the query.
// Query format: IMAP-style search terms (FROM, TO, SUBJECT, SINCE, BEFORE, TEXT, etc.)
// Examples:
//   - "ALL" - all messages (fallback to list)
//   - "FROM viz" - messages from viz
//   - "SUBJECT meeting" - messages with "meeting" in subject
//   - "SINCE 1-Jan-2026" - messages since date
//   - "FROM viz SUBJECT test" - combined search
func (c *Client) SearchMessages(folder, query string, max int) ([]Message, error) {
	// Parse query into search criteria
	criteria, err := parseSearchQuery(query)
	if err != nil {
		return nil, fmt.Errorf("failed to parse query: %w", err)
	}

	// If criteria is nil (ALL), fall back to ListMessages
	if criteria == nil {
		return c.ListMessages(folder, max, false)
	}

	// Select mailbox
	_, err = c.client.Select(folder, nil).Wait()
	if err != nil {
		return nil, fmt.Errorf("failed to select folder: %w", err)
	}

	// Search for messages
	searchCmd := c.client.Search(criteria, nil)
	searchData, err := searchCmd.Wait()
	if err != nil {
		return nil, fmt.Errorf("failed to search: %w", err)
	}

	// Get UIDs
	uids := searchData.AllUIDs()
	if len(uids) == 0 {
		return nil, nil
	}

	// Limit results (take most recent)
	if len(uids) > max {
		uids = uids[len(uids)-max:]
	}

	// Fetch messages
	fetchOptions := &imap.FetchOptions{
		Flags:    true,
		Envelope: true,
		UID:      true,
	}

	uidSet := imap.UIDSet{}
	for _, uid := range uids {
		uidSet.AddNum(uid)
	}

	fetchCmd := c.client.Fetch(uidSet, fetchOptions)
	messages := make([]Message, 0, len(uids))

	for {
		msgData := fetchCmd.Next()
		if msgData == nil {
			break
		}

		buf, err := msgData.Collect()
		if err != nil {
			continue
		}

		m := Message{
			UID: uint32(buf.UID),
		}

		if buf.Envelope != nil {
			m.Subject = buf.Envelope.Subject
			m.Date = buf.Envelope.Date.Format("Jan 02")
			if len(buf.Envelope.From) > 0 {
				from := buf.Envelope.From[0]
				if from.Name != "" {
					m.From = from.Name
				} else {
					m.From = from.Addr()
				}
			}
		}

		for _, f := range buf.Flags {
			if f == imap.FlagSeen {
				m.Seen = true
				break
			}
		}

		messages = append(messages, m)
	}

	if err := fetchCmd.Close(); err != nil {
		return nil, fmt.Errorf("failed to fetch: %w", err)
	}

	return messages, nil
}

// parseSearchQuery parses a simple search query into IMAP search criteria.
// Returns nil criteria for "ALL" to indicate list-all fallback.
func parseSearchQuery(query string) (*imap.SearchCriteria, error) {
	// Special case: ALL returns nil to trigger fallback
	if strings.ToUpper(strings.TrimSpace(query)) == "ALL" {
		return nil, nil
	}
	
	criteria := &imap.SearchCriteria{}
	
	// Simple parser: look for known keywords
	tokens := strings.Fields(query)
	
	for i := 0; i < len(tokens); i++ {
		keyword := strings.ToUpper(tokens[i])
		
		switch keyword {
		case "FROM":
			if i+1 < len(tokens) {
				i++
				criteria.Header = append(criteria.Header, imap.SearchCriteriaHeaderField{
					Key:   "From",
					Value: tokens[i],
				})
			}
		case "TO":
			if i+1 < len(tokens) {
				i++
				criteria.Header = append(criteria.Header, imap.SearchCriteriaHeaderField{
					Key:   "To",
					Value: tokens[i],
				})
			}
		case "SUBJECT":
			if i+1 < len(tokens) {
				i++
				criteria.Header = append(criteria.Header, imap.SearchCriteriaHeaderField{
					Key:   "Subject",
					Value: tokens[i],
				})
			}
		case "TEXT", "BODY":
			if i+1 < len(tokens) {
				i++
				criteria.Text = append(criteria.Text, tokens[i])
			}
		case "UNSEEN", "UNREAD":
			criteria.NotFlag = append(criteria.NotFlag, imap.FlagSeen)
		case "SEEN", "READ":
			criteria.Flag = append(criteria.Flag, imap.FlagSeen)
		case "FLAGGED", "STARRED":
			criteria.Flag = append(criteria.Flag, imap.FlagFlagged)
		case "SINCE":
			if i+1 < len(tokens) {
				i++
				t, err := parseDate(tokens[i])
				if err == nil {
					criteria.Since = t
				}
			}
		case "BEFORE":
			if i+1 < len(tokens) {
				i++
				t, err := parseDate(tokens[i])
				if err == nil {
					criteria.Before = t
				}
			}
		default:
			// Treat as text search
			criteria.Text = append(criteria.Text, tokens[i])
		}
	}
	
	return criteria, nil
}

// parseDate parses common date formats.
func parseDate(s string) (time.Time, error) {
	formats := []string{
		"2-Jan-2006",
		"02-Jan-2006",
		"2006-01-02",
		"01/02/2006",
		"1/2/2006",
	}
	
	for _, format := range formats {
		if t, err := time.Parse(format, s); err == nil {
			return t, nil
		}
	}
	
	return time.Time{}, fmt.Errorf("unable to parse date: %s", s)
}


// MoveMessage moves a message to a different folder.
func (c *Client) MoveMessage(srcFolder string, uid uint32, dstFolder string) error {
	// Select source mailbox
	_, err := c.client.Select(srcFolder, nil).Wait()
	if err != nil {
		return fmt.Errorf("failed to select folder: %w", err)
	}

	uidSet := imap.UIDSet{}
	uidSet.AddNum(imap.UID(uid))

	// Try MOVE command (handles fallback internally)
	moveCmd := c.client.Move(uidSet, dstFolder)
	_, err = moveCmd.Wait()
	if err != nil {
		return fmt.Errorf("failed to move: %w", err)
	}

	return nil
}

// CopyMessage copies a message to a different folder.
func (c *Client) CopyMessage(srcFolder string, uid uint32, dstFolder string) error {
	// Select source mailbox
	_, err := c.client.Select(srcFolder, nil).Wait()
	if err != nil {
		return fmt.Errorf("failed to select folder: %w", err)
	}

	uidSet := imap.UIDSet{}
	uidSet.AddNum(imap.UID(uid))

	copyCmd := c.client.Copy(uidSet, dstFolder)
	_, err = copyCmd.Wait()
	if err != nil {
		return fmt.Errorf("failed to copy: %w", err)
	}

	return nil
}

// SetFlag adds or removes a flag on a message.
func (c *Client) SetFlag(folder string, uid uint32, flag string, add bool) error {
	// Select mailbox
	_, err := c.client.Select(folder, nil).Wait()
	if err != nil {
		return fmt.Errorf("failed to select folder: %w", err)
	}

	uidSet := imap.UIDSet{}
	uidSet.AddNum(imap.UID(uid))

	// Map flag name to IMAP flag
	var imapFlag imap.Flag
	switch strings.ToLower(flag) {
	case "seen", "read":
		imapFlag = imap.FlagSeen
	case "flagged", "starred":
		imapFlag = imap.FlagFlagged
	case "answered", "replied":
		imapFlag = imap.FlagAnswered
	case "deleted":
		imapFlag = imap.FlagDeleted
	case "draft":
		imapFlag = imap.FlagDraft
	default:
		return fmt.Errorf("unknown flag: %s", flag)
	}

	op := imap.StoreFlagsAdd
	if !add {
		op = imap.StoreFlagsDel
	}

	storeFlags := &imap.StoreFlags{
		Op:     op,
		Silent: true,
		Flags:  []imap.Flag{imapFlag},
	}

	storeCmd := c.client.Store(uidSet, storeFlags, nil)
	if err := storeCmd.Close(); err != nil {
		return fmt.Errorf("failed to set flag: %w", err)
	}

	return nil
}

// DeleteMessage marks a message as deleted and expunges.
func (c *Client) DeleteMessage(folder string, uid uint32) error {
	if err := c.SetFlag(folder, uid, "deleted", true); err != nil {
		return err
	}

	// Expunge
	expungeCmd := c.client.Expunge()
	if err := expungeCmd.Close(); err != nil {
		return fmt.Errorf("failed to expunge: %w", err)
	}

	return nil
}

// CreateFolder creates a new mailbox.
func (c *Client) CreateFolder(name string) error {
	createCmd := c.client.Create(name, nil)
	if err := createCmd.Wait(); err != nil {
		return fmt.Errorf("failed to create folder: %w", err)
	}
	return nil
}

// DeleteFolder deletes a mailbox.
func (c *Client) DeleteFolder(name string) error {
	deleteCmd := c.client.Delete(name)
	if err := deleteCmd.Wait(); err != nil {
		return fmt.Errorf("failed to delete folder: %w", err)
	}
	return nil
}

// RenameFolder renames a mailbox.
func (c *Client) RenameFolder(oldName, newName string) error {
	renameCmd := c.client.Rename(oldName, newName)
	if err := renameCmd.Wait(); err != nil {
		return fmt.Errorf("failed to rename folder: %w", err)
	}
	return nil
}


// SaveDraft saves a message to the Drafts folder.
func (c *Client) SaveDraft(msg *Message) (uint32, error) {
	// Build RFC822 message
	var content strings.Builder
	content.WriteString(fmt.Sprintf("From: %s\r\n", msg.From))
	if msg.To != "" {
		content.WriteString(fmt.Sprintf("To: %s\r\n", msg.To))
	}
	content.WriteString(fmt.Sprintf("Subject: %s\r\n", msg.Subject))
	content.WriteString("MIME-Version: 1.0\r\n")
	content.WriteString("Content-Type: text/plain; charset=utf-8\r\n")
	content.WriteString("\r\n")
	content.WriteString(msg.Body)

	msgBytes := []byte(content.String())

	// Append to Drafts with Draft flag
	appendCmd := c.client.Append("Drafts", int64(len(msgBytes)), &imap.AppendOptions{
		Flags: []imap.Flag{imap.FlagDraft},
	})

	if _, err := appendCmd.Write(msgBytes); err != nil {
		return 0, fmt.Errorf("failed to write draft: %w", err)
	}

	if err := appendCmd.Close(); err != nil {
		return 0, fmt.Errorf("failed to close draft: %w", err)
	}

	data, err := appendCmd.Wait()
	if err != nil {
		return 0, fmt.Errorf("failed to save draft: %w", err)
	}

	if data.UID != 0 {
		return uint32(data.UID), nil
	}

	return 0, nil
}

// ListDrafts returns messages from the Drafts folder.
func (c *Client) ListDrafts(max int) ([]Message, error) {
	return c.ListMessages("Drafts", max, false)
}

// DeleteDraft deletes a draft by UID.
func (c *Client) DeleteDraft(uid uint32) error {
	return c.DeleteMessage("Drafts", uid)
}

// Idle starts IMAP IDLE and calls the callback when new mail arrives.

// Idle starts IMAP IDLE and calls the callback when new mail arrives.
// This is a simplified implementation that uses polling with IDLE keepalive.
func (c *Client) Idle(folder string, callback func(msgCount uint32)) error {
	// Select mailbox
	selectData, err := c.client.Select(folder, nil).Wait()
	if err != nil {
		return fmt.Errorf("failed to select folder: %w", err)
	}

	lastCount := selectData.NumMessages

	for {
		// Start IDLE - this blocks until server sends data or timeout
		idleCmd, err := c.client.Idle()
		if err != nil {
			return fmt.Errorf("failed to start idle: %w", err)
		}

		// Wait for IDLE to complete (server sends untagged response or timeout)
		err = idleCmd.Wait()
		if err != nil {
			idleCmd.Close()
			return fmt.Errorf("idle error: %w", err)
		}

		idleCmd.Close()

		// Check for new messages by doing a NOOP
		status, err := c.client.Status(folder, &imap.StatusOptions{
			NumMessages: true,
		}).Wait()
		if err != nil {
			return fmt.Errorf("status error: %w", err)
		}

		if status.NumMessages != nil && *status.NumMessages > lastCount {
			if callback != nil {
				callback(*status.NumMessages)
			}
			lastCount = *status.NumMessages
		}
	}
}
```

### internal/imap/client_test.go

```go
package imap

import (
	"testing"

	"github.com/stretchr/testify/assert"
)

func TestConfigDefaults(t *testing.T) {
	cfg := Config{
		Host:     "imap.example.com",
		Port:     993,
		TLS:      true,
		Email:    "user@example.com",
		Password: "secret",
	}

	assert.Equal(t, "imap.example.com", cfg.Host)
	assert.Equal(t, 993, cfg.Port)
	assert.True(t, cfg.TLS)
	assert.False(t, cfg.Insecure)
	assert.False(t, cfg.NoTLS)
}

func TestConfigInsecure(t *testing.T) {
	cfg := Config{
		Host:     "localhost",
		Port:     3993,
		TLS:      true,
		Insecure: true,
		Email:    "test@localhost",
	}

	assert.True(t, cfg.TLS)
	assert.True(t, cfg.Insecure)
}

func TestConfigNoTLS(t *testing.T) {
	cfg := Config{
		Host:  "localhost",
		Port:  3143,
		NoTLS: true,
		Email: "test@localhost",
	}

	assert.True(t, cfg.NoTLS)
	assert.False(t, cfg.TLS)
}

func TestMessageStruct(t *testing.T) {
	msg := Message{
		UID:     12345,
		Subject: "Test Subject",
		From:    "sender@example.com",
		To:      "recipient@example.com",
		Date:    "Jan 20",
		Seen:    true,
		Body:    "Hello, World!",
	}

	assert.Equal(t, uint32(12345), msg.UID)
	assert.Equal(t, "Test Subject", msg.Subject)
	assert.Equal(t, "sender@example.com", msg.From)
	assert.Equal(t, "recipient@example.com", msg.To)
	assert.Equal(t, "Jan 20", msg.Date)
	assert.True(t, msg.Seen)
	assert.Equal(t, "Hello, World!", msg.Body)
}

func TestMessageUnread(t *testing.T) {
	msg := Message{
		UID:     1,
		Subject: "Unread message",
		Seen:    false,
	}

	assert.False(t, msg.Seen)
}
```

### internal/imap/integration_test.go

```go
//go:build integration

package imap

import (
	"os"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

// Integration tests run against GreenMail
// Run with: go test -tags=integration ./...

func getTestConfig() Config {
	host := os.Getenv("TEST_IMAP_HOST")
	if host == "" {
		host = "localhost"
	}
	return Config{
		Host:     host,
		Port:     3143,
		NoTLS:    true,
		Email:    "integration@test.com",
		Password: "test",
	}
}

func TestIntegrationConnect(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	require.NotNil(t, client)

	err = client.Close()
	assert.NoError(t, err)
}

func TestIntegrationListFolders(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	defer client.Close()

	folders, err := client.ListFolders()
	require.NoError(t, err)
	assert.Contains(t, folders, "INBOX")
}

func TestIntegrationCreateDeleteFolder(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	defer client.Close()

	// Create
	err = client.CreateFolder("TestFolder")
	require.NoError(t, err)

	// Verify exists
	folders, err := client.ListFolders()
	require.NoError(t, err)
	assert.Contains(t, folders, "TestFolder")

	// Delete
	err = client.DeleteFolder("TestFolder")
	require.NoError(t, err)

	// Verify gone
	folders, err = client.ListFolders()
	require.NoError(t, err)
	assert.NotContains(t, folders, "TestFolder")
}

func TestIntegrationListMessages(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	defer client.Close()

	// Just verify it doesn't error - messages may or may not exist
	_, err = client.ListMessages("INBOX", 10, false)
	require.NoError(t, err)
}

func TestIntegrationRenameFolder(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	defer client.Close()

	// Create
	err = client.CreateFolder("OldName")
	require.NoError(t, err)

	// Rename
	err = client.RenameFolder("OldName", "NewName")
	require.NoError(t, err)

	// Verify
	folders, err := client.ListFolders()
	require.NoError(t, err)
	assert.Contains(t, folders, "NewName")
	assert.NotContains(t, folders, "OldName")

	// Cleanup
	err = client.DeleteFolder("NewName")
	require.NoError(t, err)
}

func TestIntegrationSetFlag(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	defer client.Close()

	// Need a message to flag - check if we have any
	messages, err := client.ListMessages("INBOX", 1, false)
	require.NoError(t, err)

	if len(messages) > 0 {
		uid := messages[0].UID
		
		// Set seen flag
		err = client.SetFlag("INBOX", uid, "seen", true)
		require.NoError(t, err)

		// Remove seen flag
		err = client.SetFlag("INBOX", uid, "seen", false)
		require.NoError(t, err)
	}
}

func TestIntegrationCopyMove(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	defer client.Close()

	// Create test folder
	err = client.CreateFolder("CopyTest")
	require.NoError(t, err)
	defer client.DeleteFolder("CopyTest")

	// Check if we have messages to copy
	messages, err := client.ListMessages("INBOX", 1, false)
	require.NoError(t, err)

	if len(messages) > 0 {
		uid := messages[0].UID

		// Copy message
		err = client.CopyMessage("INBOX", uid, "CopyTest")
		require.NoError(t, err)

		// Verify copy exists
		copied, err := client.ListMessages("CopyTest", 10, false)
		require.NoError(t, err)
		assert.NotEmpty(t, copied)
	}
}

func TestIntegrationGetMessage(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	defer client.Close()

	// Check if we have messages
	messages, err := client.ListMessages("INBOX", 1, false)
	require.NoError(t, err)

	if len(messages) > 0 {
		uid := messages[0].UID

		// Get full message
		msg, err := client.GetMessage("INBOX", uid, false)
		require.NoError(t, err)
		assert.NotNil(t, msg)
		assert.Equal(t, uid, msg.UID)

		// Get headers only
		msg, err = client.GetMessage("INBOX", uid, true)
		require.NoError(t, err)
		assert.NotNil(t, msg)
	}
}

func TestIntegrationSearchMessages(t *testing.T) {
	cfg := getTestConfig()

	client, err := Connect(cfg)
	require.NoError(t, err)
	defer client.Close()

	// Test ALL search (fallback)
	_, err = client.SearchMessages("INBOX", "ALL", 10)
	require.NoError(t, err)
	// May have messages or not

	// Test UNSEEN search
	_, err = client.SearchMessages("INBOX", "UNSEEN", 10)
	require.NoError(t, err)

	// Test combined search
	_, err = client.SearchMessages("INBOX", "FROM test SUBJECT test", 10)
	require.NoError(t, err)
}
```

### internal/imap/search_test.go

```go
package imap

import (
	"testing"
	"time"

	"github.com/emersion/go-imap/v2"
	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestParseSearchQueryALL(t *testing.T) {
	criteria, err := parseSearchQuery("ALL")
	require.NoError(t, err)
	assert.Nil(t, criteria) // ALL returns nil for fallback
}

func TestParseSearchQueryAllLowercase(t *testing.T) {
	criteria, err := parseSearchQuery("all")
	require.NoError(t, err)
	assert.Nil(t, criteria)
}

func TestParseSearchQueryFROM(t *testing.T) {
	criteria, err := parseSearchQuery("FROM viz")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	require.Len(t, criteria.Header, 1)
	assert.Equal(t, "From", criteria.Header[0].Key)
	assert.Equal(t, "viz", criteria.Header[0].Value)
}

func TestParseSearchQueryTO(t *testing.T) {
	criteria, err := parseSearchQuery("TO user@example.com")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	require.Len(t, criteria.Header, 1)
	assert.Equal(t, "To", criteria.Header[0].Key)
	assert.Equal(t, "user@example.com", criteria.Header[0].Value)
}

func TestParseSearchQuerySUBJECT(t *testing.T) {
	criteria, err := parseSearchQuery("SUBJECT meeting")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	require.Len(t, criteria.Header, 1)
	assert.Equal(t, "Subject", criteria.Header[0].Key)
	assert.Equal(t, "meeting", criteria.Header[0].Value)
}

func TestParseSearchQueryTEXT(t *testing.T) {
	criteria, err := parseSearchQuery("TEXT important")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Contains(t, criteria.Text, "important")
}

func TestParseSearchQueryBODY(t *testing.T) {
	criteria, err := parseSearchQuery("BODY content")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Contains(t, criteria.Text, "content")
}

func TestParseSearchQueryUNSEEN(t *testing.T) {
	criteria, err := parseSearchQuery("UNSEEN")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Contains(t, criteria.NotFlag, imap.FlagSeen)
}

func TestParseSearchQueryUNREAD(t *testing.T) {
	criteria, err := parseSearchQuery("UNREAD")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Contains(t, criteria.NotFlag, imap.FlagSeen)
}

func TestParseSearchQuerySEEN(t *testing.T) {
	criteria, err := parseSearchQuery("SEEN")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Contains(t, criteria.Flag, imap.FlagSeen)
}

func TestParseSearchQueryFLAGGED(t *testing.T) {
	criteria, err := parseSearchQuery("FLAGGED")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Contains(t, criteria.Flag, imap.FlagFlagged)
}

func TestParseSearchQuerySTARRED(t *testing.T) {
	criteria, err := parseSearchQuery("STARRED")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Contains(t, criteria.Flag, imap.FlagFlagged)
}

func TestParseSearchQuerySINCE(t *testing.T) {
	criteria, err := parseSearchQuery("SINCE 1-Jan-2026")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Equal(t, 2026, criteria.Since.Year())
	assert.Equal(t, time.January, criteria.Since.Month())
	assert.Equal(t, 1, criteria.Since.Day())
}

func TestParseSearchQueryBEFORE(t *testing.T) {
	criteria, err := parseSearchQuery("BEFORE 31-Dec-2025")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Equal(t, 2025, criteria.Before.Year())
	assert.Equal(t, time.December, criteria.Before.Month())
	assert.Equal(t, 31, criteria.Before.Day())
}

func TestParseSearchQueryCombined(t *testing.T) {
	criteria, err := parseSearchQuery("FROM viz SUBJECT meeting UNSEEN")
	require.NoError(t, err)
	require.NotNil(t, criteria)

	// Should have 2 header criteria
	require.Len(t, criteria.Header, 2)

	// Check From
	var hasFrom, hasSubject bool
	for _, h := range criteria.Header {
		if h.Key == "From" && h.Value == "viz" {
			hasFrom = true
		}
		if h.Key == "Subject" && h.Value == "meeting" {
			hasSubject = true
		}
	}
	assert.True(t, hasFrom, "should have FROM criteria")
	assert.True(t, hasSubject, "should have SUBJECT criteria")

	// Should have unseen flag
	assert.Contains(t, criteria.NotFlag, imap.FlagSeen)
}

func TestParseSearchQueryUnknownAsText(t *testing.T) {
	criteria, err := parseSearchQuery("foobar")
	require.NoError(t, err)
	require.NotNil(t, criteria)
	assert.Contains(t, criteria.Text, "foobar")
}

func TestParseDateFormats(t *testing.T) {
	tests := []struct {
		input string
		year  int
		month time.Month
		day   int
	}{
		{"1-Jan-2026", 2026, time.January, 1},
		{"01-Jan-2026", 2026, time.January, 1},
		{"2026-01-15", 2026, time.January, 15},
		{"01/15/2026", 2026, time.January, 15},
		{"1/5/2026", 2026, time.January, 5},
	}

	for _, tt := range tests {
		t.Run(tt.input, func(t *testing.T) {
			got, err := parseDate(tt.input)
			require.NoError(t, err)
			assert.Equal(t, tt.year, got.Year())
			assert.Equal(t, tt.month, got.Month())
			assert.Equal(t, tt.day, got.Day())
		})
	}
}

func TestParseDateInvalid(t *testing.T) {
	_, err := parseDate("not-a-date")
	assert.Error(t, err)
}
```

### internal/itip/itip.go

```go
// Package itip provides iTIP/iMIP meeting invite support.
// iTIP = iCalendar Transport-Independent Interoperability Protocol (RFC 5546)
// iMIP = iCalendar Message-Based Interoperability Protocol (RFC 6047)
package itip

import (
	"bytes"
	"fmt"
	"strings"
	"time"

	ical "github.com/emersion/go-ical"
)

// Method represents an iTIP method.
type Method string

const (
	MethodRequest Method = "REQUEST" // Invite attendees
	MethodReply   Method = "REPLY"   // Respond to invite
	MethodCancel  Method = "CANCEL"  // Cancel meeting
	MethodCounter Method = "COUNTER" // Propose different time
	MethodRefresh Method = "REFRESH" // Request updated info
)

// ParticipantStatus represents attendee participation status.
type ParticipantStatus string

const (
	StatusNeedsAction ParticipantStatus = "NEEDS-ACTION"
	StatusAccepted    ParticipantStatus = "ACCEPTED"
	StatusDeclined    ParticipantStatus = "DECLINED"
	StatusTentative   ParticipantStatus = "TENTATIVE"
)

// Invite represents a meeting invitation.
type Invite struct {
	Method      Method
	UID         string
	Summary     string
	Description string
	Location    string
	Start       time.Time
	End         time.Time
	Organizer   Participant
	Attendees   []Participant
	Sequence    int
	Created     time.Time
	LastMod     time.Time
}

// Participant represents an organizer or attendee.
type Participant struct {
	Email  string
	Name   string
	Status ParticipantStatus
	RSVP   bool
}

// Response represents a reply to an invitation.
type Response struct {
	UID       string
	Attendee  Participant
	Organizer Participant
	Status    ParticipantStatus
	Comment   string
	Sequence  int
}

// CreateInvite creates an iTIP REQUEST for a new meeting.
func CreateInvite(inv *Invite) ([]byte, error) {
	cal := ical.NewCalendar()
	cal.Props.SetText(ical.PropVersion, "2.0")
	cal.Props.SetText(ical.PropProductID, "-//sog//sogcli//EN")
	cal.Props.SetText(ical.PropMethod, string(MethodRequest))

	event := ical.NewComponent(ical.CompEvent)
	event.Props.SetText(ical.PropUID, inv.UID)
	event.Props.SetText(ical.PropSummary, inv.Summary)
	event.Props.SetDateTime(ical.PropDateTimeStart, inv.Start)
	event.Props.SetDateTime(ical.PropDateTimeEnd, inv.End)
	event.Props.SetDateTime(ical.PropDateTimeStamp, time.Now().UTC())
	event.Props.SetDateTime(ical.PropCreated, inv.Created)
	seqProp := ical.NewProp(ical.PropSequence)
	seqProp.Value = fmt.Sprintf("%d", inv.Sequence)
	event.Props.Set(seqProp)

	if inv.Description != "" {
		event.Props.SetText(ical.PropDescription, inv.Description)
	}
	if inv.Location != "" {
		event.Props.SetText(ical.PropLocation, inv.Location)
	}

	// Organizer
	orgProp := ical.NewProp(ical.PropOrganizer)
	orgProp.Value = "mailto:" + inv.Organizer.Email
	if inv.Organizer.Name != "" {
		orgProp.Params.Set(ical.ParamCommonName, inv.Organizer.Name)
	}
	event.Props.Set(orgProp)

	// Attendees
	for _, att := range inv.Attendees {
		attProp := ical.NewProp(ical.PropAttendee)
		attProp.Value = "mailto:" + att.Email
		if att.Name != "" {
			attProp.Params.Set(ical.ParamCommonName, att.Name)
		}
		attProp.Params.Set(ical.ParamParticipationStatus, string(StatusNeedsAction))
		if att.RSVP {
			attProp.Params.Set(ical.ParamRSVP, "TRUE")
		}
		attProp.Params.Set("ROLE", "REQ-PARTICIPANT")
		event.Props.Set(attProp)
	}

	cal.Children = append(cal.Children, event)

	var buf bytes.Buffer
	if err := ical.NewEncoder(&buf).Encode(cal); err != nil {
		return nil, fmt.Errorf("failed to encode invite: %w", err)
	}

	return buf.Bytes(), nil
}

// CreateReply creates an iTIP REPLY for responding to an invitation.
func CreateReply(resp *Response) ([]byte, error) {
	cal := ical.NewCalendar()
	cal.Props.SetText(ical.PropVersion, "2.0")
	cal.Props.SetText(ical.PropProductID, "-//sog//sogcli//EN")
	cal.Props.SetText(ical.PropMethod, string(MethodReply))

	event := ical.NewComponent(ical.CompEvent)
	event.Props.SetText(ical.PropUID, resp.UID)
	event.Props.SetDateTime(ical.PropDateTimeStamp, time.Now().UTC())
	seqProp := ical.NewProp(ical.PropSequence)
	seqProp.Value = fmt.Sprintf("%d", resp.Sequence)
	event.Props.Set(seqProp)

	// Organizer
	orgProp := ical.NewProp(ical.PropOrganizer)
	orgProp.Value = "mailto:" + resp.Organizer.Email
	if resp.Organizer.Name != "" {
		orgProp.Params.Set(ical.ParamCommonName, resp.Organizer.Name)
	}
	event.Props.Set(orgProp)

	// Attendee (the responder)
	attProp := ical.NewProp(ical.PropAttendee)
	attProp.Value = "mailto:" + resp.Attendee.Email
	if resp.Attendee.Name != "" {
		attProp.Params.Set(ical.ParamCommonName, resp.Attendee.Name)
	}
	attProp.Params.Set(ical.ParamParticipationStatus, string(resp.Status))
	event.Props.Set(attProp)

	if resp.Comment != "" {
		event.Props.SetText(ical.PropComment, resp.Comment)
	}

	cal.Children = append(cal.Children, event)

	var buf bytes.Buffer
	if err := ical.NewEncoder(&buf).Encode(cal); err != nil {
		return nil, fmt.Errorf("failed to encode reply: %w", err)
	}

	return buf.Bytes(), nil
}

// CreateCancel creates an iTIP CANCEL to cancel a meeting.
func CreateCancel(uid string, organizer Participant, attendees []Participant, sequence int) ([]byte, error) {
	cal := ical.NewCalendar()
	cal.Props.SetText(ical.PropVersion, "2.0")
	cal.Props.SetText(ical.PropProductID, "-//sog//sogcli//EN")
	cal.Props.SetText(ical.PropMethod, string(MethodCancel))

	event := ical.NewComponent(ical.CompEvent)
	event.Props.SetText(ical.PropUID, uid)
	event.Props.SetDateTime(ical.PropDateTimeStamp, time.Now().UTC())
	seqProp := ical.NewProp(ical.PropSequence)
	seqProp.Value = fmt.Sprintf("%d", sequence)
	event.Props.Set(seqProp)
	statusProp := ical.NewProp(ical.PropStatus)
	statusProp.Value = "CANCELLED"
	event.Props.Set(statusProp)

	// Organizer
	orgProp := ical.NewProp(ical.PropOrganizer)
	orgProp.Value = "mailto:" + organizer.Email
	if organizer.Name != "" {
		orgProp.Params.Set(ical.ParamCommonName, organizer.Name)
	}
	event.Props.Set(orgProp)

	// Attendees
	for _, att := range attendees {
		attProp := ical.NewProp(ical.PropAttendee)
		attProp.Value = "mailto:" + att.Email
		if att.Name != "" {
			attProp.Params.Set(ical.ParamCommonName, att.Name)
		}
		event.Props.Set(attProp)
	}

	cal.Children = append(cal.Children, event)

	var buf bytes.Buffer
	if err := ical.NewEncoder(&buf).Encode(cal); err != nil {
		return nil, fmt.Errorf("failed to encode cancel: %w", err)
	}

	return buf.Bytes(), nil
}

// ParseInvite parses an iCalendar blob and extracts invite information.
func ParseInvite(data []byte) (*Invite, error) {
	dec := ical.NewDecoder(bytes.NewReader(data))
	cal, err := dec.Decode()
	if err != nil {
		return nil, fmt.Errorf("failed to decode iCalendar: %w", err)
	}

	inv := &Invite{}

	// Get method
	if prop := cal.Props.Get(ical.PropMethod); prop != nil {
		inv.Method = Method(prop.Value)
	}

	// Find VEVENT
	for _, child := range cal.Children {
		if child.Name != ical.CompEvent {
			continue
		}

		if prop := child.Props.Get(ical.PropUID); prop != nil {
			inv.UID = prop.Value
		}
		if prop := child.Props.Get(ical.PropSummary); prop != nil {
			inv.Summary = prop.Value
		}
		if prop := child.Props.Get(ical.PropDescription); prop != nil {
			inv.Description = prop.Value
		}
		if prop := child.Props.Get(ical.PropLocation); prop != nil {
			inv.Location = prop.Value
		}
		if prop := child.Props.Get(ical.PropSequence); prop != nil {
			fmt.Sscanf(prop.Value, "%d", &inv.Sequence)
		}

		// Parse times
		if prop := child.Props.Get(ical.PropDateTimeStart); prop != nil {
			if t, err := prop.DateTime(time.UTC); err == nil {
				inv.Start = t
			}
		}
		if prop := child.Props.Get(ical.PropDateTimeEnd); prop != nil {
			if t, err := prop.DateTime(time.UTC); err == nil {
				inv.End = t
			}
		}
		if prop := child.Props.Get(ical.PropCreated); prop != nil {
			if t, err := prop.DateTime(time.UTC); err == nil {
				inv.Created = t
			}
		}

		// Organizer
		if prop := child.Props.Get(ical.PropOrganizer); prop != nil {
			inv.Organizer = parseParticipant(prop)
		}

		// Attendees
		for _, prop := range child.Props.Values(ical.PropAttendee) {
			inv.Attendees = append(inv.Attendees, parseParticipant(&prop))
		}

		break // Only process first VEVENT
	}

	return inv, nil
}

// parseParticipant extracts participant info from an ORGANIZER or ATTENDEE property.
func parseParticipant(prop *ical.Prop) Participant {
	p := Participant{}

	// Extract email from mailto: URI
	email := prop.Value
	if strings.HasPrefix(strings.ToLower(email), "mailto:") {
		email = email[7:]
	}
	p.Email = email

	// Common name
	if cn := prop.Params.Get(ical.ParamCommonName); cn != "" {
		p.Name = cn
	}

	// Participation status
	if ps := prop.Params.Get(ical.ParamParticipationStatus); ps != "" {
		p.Status = ParticipantStatus(ps)
	}

	// RSVP
	if rsvp := prop.Params.Get(ical.ParamRSVP); strings.ToUpper(rsvp) == "TRUE" {
		p.RSVP = true
	}

	return p
}

// GenerateUID generates a unique identifier for a meeting.
func GenerateUID(domain string) string {
	return fmt.Sprintf("%d-%d@%s", time.Now().UnixNano(), time.Now().Unix(), domain)
}
```

### internal/output/formatter.go

```go
// Package output provides output formatting utilities.
package output

import (
	"encoding/json"
	"fmt"
	"io"
	"strings"
)

// Format represents an output format.
type Format int

const (
	// FormatHuman is human-readable output.
	FormatHuman Format = iota
	// FormatJSON is JSON output.
	FormatJSON
	// FormatPlain is plain TSV output.
	FormatPlain
)

// Formatter handles output formatting.
type Formatter struct {
	format Format
	writer io.Writer
}

// New creates a new Formatter.
func New(w io.Writer, json, plain bool) *Formatter {
	f := &Formatter{writer: w, format: FormatHuman}
	if json {
		f.format = FormatJSON
	} else if plain {
		f.format = FormatPlain
	}
	return f
}

// Print outputs data in the configured format.
func (f *Formatter) Print(data any) error {
	switch f.format {
	case FormatJSON:
		return f.printJSON(data)
	case FormatPlain:
		return f.printPlain(data)
	default:
		return f.printHuman(data)
	}
}

func (f *Formatter) printJSON(data any) error {
	enc := json.NewEncoder(f.writer)
	enc.SetIndent("", "  ")
	return enc.Encode(data)
}

func (f *Formatter) printPlain(data any) error {
	// For plain output, convert to TSV-like format
	switch v := data.(type) {
	case []map[string]any:
		for _, row := range v {
			values := make([]string, 0, len(row))
			for _, val := range row {
				values = append(values, fmt.Sprintf("%v", val))
			}
			fmt.Fprintln(f.writer, strings.Join(values, "\t"))
		}
	case map[string]any:
		for k, val := range v {
			fmt.Fprintf(f.writer, "%s\t%v\n", k, val)
		}
	default:
		fmt.Fprintln(f.writer, data)
	}
	return nil
}

func (f *Formatter) printHuman(data any) error {
	// Default: just print
	fmt.Fprintln(f.writer, data)
	return nil
}
```

### internal/output/formatter_test.go

```go
package output

import (
	"bytes"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestFormatterJSON(t *testing.T) {
	var buf bytes.Buffer
	f := New(&buf, true, false)

	data := map[string]any{
		"name":  "test",
		"count": 42,
	}

	err := f.Print(data)
	require.NoError(t, err)

	assert.Contains(t, buf.String(), `"name": "test"`)
	assert.Contains(t, buf.String(), `"count": 42`)
}

func TestFormatterPlainMap(t *testing.T) {
	var buf bytes.Buffer
	f := New(&buf, false, true)

	data := map[string]any{
		"key": "value",
	}

	err := f.Print(data)
	require.NoError(t, err)

	assert.Contains(t, buf.String(), "key\tvalue")
}

func TestFormatterPlainSlice(t *testing.T) {
	var buf bytes.Buffer
	f := New(&buf, false, true)

	data := []map[string]any{
		{"a": "1"},
		{"b": "2"},
	}

	err := f.Print(data)
	require.NoError(t, err)

	output := buf.String()
	assert.Contains(t, output, "1")
	assert.Contains(t, output, "2")
}

func TestFormatterHuman(t *testing.T) {
	var buf bytes.Buffer
	f := New(&buf, false, false)

	err := f.Print("hello world")
	require.NoError(t, err)

	assert.Equal(t, "hello world\n", buf.String())
}

func TestFormatterFormatSelection(t *testing.T) {
	tests := []struct {
		name   string
		json   bool
		plain  bool
		expect Format
	}{
		{"default", false, false, FormatHuman},
		{"json", true, false, FormatJSON},
		{"plain", false, true, FormatPlain},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			var buf bytes.Buffer
			f := New(&buf, tt.json, tt.plain)
			assert.Equal(t, tt.expect, f.format)
		})
	}
}
```

### internal/smtp/client.go

```go
// Package smtp provides SMTP client functionality.
package smtp

import (
	"context"
	"crypto/rand"
	"crypto/tls"
	"encoding/base64"
	"fmt"
	"strings"

	"github.com/emersion/go-sasl"
	"github.com/emersion/go-smtp"
)

// Client wraps SMTP configuration.
type Client struct {
	host     string
	port     int
	tls      bool
	startTLS bool
	insecure bool
	noTLS    bool
	email    string
	password string
}

// Config holds SMTP connection configuration.
type Config struct {
	Host     string
	Port     int
	TLS      bool
	StartTLS bool
	Insecure bool // Skip TLS cert verification
	NoTLS    bool // Disable TLS entirely
	Email    string
	Password string
}

// NewClient creates a new SMTP client.
func NewClient(cfg Config) *Client {
	return &Client{
		host:     cfg.Host,
		port:     cfg.Port,
		tls:      cfg.TLS,
		startTLS: cfg.StartTLS,
		insecure: cfg.Insecure,
		noTLS:    cfg.NoTLS,
		email:    cfg.Email,
		password: cfg.Password,
	}
}

// Connect creates and returns a new SMTP client.
func Connect(cfg Config) (*Client, error) {
	return NewClient(cfg), nil
}

// Close closes the client (no-op for SMTP as connections are per-send).
func (c *Client) Close() error {
	return nil
}

// Message represents an email to send.
type Message struct {
	From           string
	To             []string
	Cc             []string
	Bcc            []string
	Subject        string
	Body           string
	CalendarData   []byte // iCalendar attachment for invites
	CalendarMethod string // iTIP method (REQUEST, REPLY, CANCEL)
}

// Send sends an email message.
func (c *Client) Send(ctx context.Context, msg *Message) error {
	addr := fmt.Sprintf("%s:%d", c.host, c.port)

	// Build recipients list
	recipients := make([]string, 0, len(msg.To)+len(msg.Cc)+len(msg.Bcc))
	recipients = append(recipients, msg.To...)
	recipients = append(recipients, msg.Cc...)
	recipients = append(recipients, msg.Bcc...)

	// Build email content
	var content strings.Builder
	content.WriteString(fmt.Sprintf("From: %s\r\n", msg.From))
	content.WriteString(fmt.Sprintf("To: %s\r\n", strings.Join(msg.To, ", ")))
	if len(msg.Cc) > 0 {
		content.WriteString(fmt.Sprintf("Cc: %s\r\n", strings.Join(msg.Cc, ", ")))
	}
	content.WriteString(fmt.Sprintf("Subject: %s\r\n", msg.Subject))
	content.WriteString("MIME-Version: 1.0\r\n")

	// Handle calendar attachment (iMIP)
	if len(msg.CalendarData) > 0 {
		boundary := generateBoundary()
		method := msg.CalendarMethod
		if method == "" {
			method = "REQUEST"
		}

		content.WriteString(fmt.Sprintf("Content-Type: multipart/alternative; boundary=\"%s\"\r\n", boundary))
		content.WriteString("\r\n")

		// Text part
		content.WriteString(fmt.Sprintf("--%s\r\n", boundary))
		content.WriteString("Content-Type: text/plain; charset=utf-8\r\n")
		content.WriteString("\r\n")
		content.WriteString(msg.Body)
		content.WriteString("\r\n")

		// Calendar part (inline for mail clients)
		content.WriteString(fmt.Sprintf("--%s\r\n", boundary))
		content.WriteString(fmt.Sprintf("Content-Type: text/calendar; charset=utf-8; method=%s\r\n", method))
		content.WriteString("\r\n")
		content.WriteString(string(msg.CalendarData))
		content.WriteString("\r\n")

		// Calendar attachment (for download)
		content.WriteString(fmt.Sprintf("--%s\r\n", boundary))
		content.WriteString(fmt.Sprintf("Content-Type: application/ics; name=\"invite.ics\"\r\n"))
		content.WriteString("Content-Disposition: attachment; filename=\"invite.ics\"\r\n")
		content.WriteString("Content-Transfer-Encoding: base64\r\n")
		content.WriteString("\r\n")
		content.WriteString(base64.StdEncoding.EncodeToString(msg.CalendarData))
		content.WriteString("\r\n")

		content.WriteString(fmt.Sprintf("--%s--\r\n", boundary))
	} else {
		content.WriteString("Content-Type: text/plain; charset=utf-8\r\n")
		content.WriteString("\r\n")
		content.WriteString(msg.Body)
	}

	tlsConfig := &tls.Config{
		ServerName:         c.host,
		InsecureSkipVerify: c.insecure,
	}

	var client *smtp.Client
	var err error

	if c.noTLS {
		client, err = smtp.Dial(addr)
	} else if c.tls {
		client, err = smtp.DialTLS(addr, tlsConfig)
	} else if c.startTLS {
		client, err = smtp.DialStartTLS(addr, tlsConfig)
	} else {
		client, err = smtp.Dial(addr)
	}
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	// Authenticate
	auth := sasl.NewPlainClient("", c.email, c.password)
	if err := client.Auth(auth); err != nil {
		return fmt.Errorf("failed to authenticate: %w", err)
	}

	// Set sender
	if err := client.Mail(msg.From, nil); err != nil {
		return fmt.Errorf("failed to set sender: %w", err)
	}

	// Set recipients
	for _, rcpt := range recipients {
		if err := client.Rcpt(rcpt, nil); err != nil {
			return fmt.Errorf("failed to set recipient %s: %w", rcpt, err)
		}
	}

	// Send data
	wc, err := client.Data()
	if err != nil {
		return fmt.Errorf("failed to start data: %w", err)
	}

	if _, err := wc.Write([]byte(content.String())); err != nil {
		return fmt.Errorf("failed to write data: %w", err)
	}

	if err := wc.Close(); err != nil {
		return fmt.Errorf("failed to close data: %w", err)
	}

	return client.Quit()
}

// generateBoundary generates a random MIME boundary.
func generateBoundary() string {
	b := make([]byte, 16)
	rand.Read(b)
	return fmt.Sprintf("----=_Part_%x", b)
}

// TestConnection tests the SMTP connection.
func (c *Client) TestConnection() error {
	addr := fmt.Sprintf("%s:%d", c.host, c.port)

	var client *smtp.Client
	var err error

	tlsConfig := &tls.Config{
		ServerName:         c.host,
		InsecureSkipVerify: c.insecure,
	}

	if c.noTLS {
		// Plain text connection
		client, err = smtp.Dial(addr)
	} else if c.tls {
		// Direct TLS (SMTPS, port 465)
		client, err = smtp.DialTLS(addr, tlsConfig)
	} else if c.startTLS {
		// STARTTLS (port 587)
		client, err = smtp.DialStartTLS(addr, tlsConfig)
	} else {
		client, err = smtp.Dial(addr)
	}
	if err != nil {
		return fmt.Errorf("failed to connect: %w", err)
	}
	defer client.Close()

	// Authenticate
	auth := sasl.NewPlainClient("", c.email, c.password)
	if err := client.Auth(auth); err != nil {
		return fmt.Errorf("failed to authenticate: %w", err)
	}

	return client.Quit()
}
```

### internal/smtp/client_test.go

```go
package smtp

import (
	"testing"

	"github.com/stretchr/testify/assert"
)

func TestNewClient(t *testing.T) {
	cfg := Config{
		Host:     "smtp.example.com",
		Port:     587,
		TLS:      false,
		StartTLS: true,
		Insecure: false,
		NoTLS:    false,
		Email:    "user@example.com",
		Password: "secret",
	}

	client := NewClient(cfg)

	assert.Equal(t, "smtp.example.com", client.host)
	assert.Equal(t, 587, client.port)
	assert.False(t, client.tls)
	assert.True(t, client.startTLS)
	assert.False(t, client.insecure)
	assert.False(t, client.noTLS)
	assert.Equal(t, "user@example.com", client.email)
	assert.Equal(t, "secret", client.password)
}

func TestNewClientTLS(t *testing.T) {
	cfg := Config{
		Host:     "smtp.example.com",
		Port:     465,
		TLS:      true,
		StartTLS: false,
		Email:    "user@example.com",
		Password: "secret",
	}

	client := NewClient(cfg)

	assert.True(t, client.tls)
	assert.False(t, client.startTLS)
}

func TestNewClientNoTLS(t *testing.T) {
	cfg := Config{
		Host:  "localhost",
		Port:  25,
		NoTLS: true,
		Email: "test@localhost",
	}

	client := NewClient(cfg)

	assert.True(t, client.noTLS)
	assert.False(t, client.tls)
}

func TestMessageRecipients(t *testing.T) {
	msg := &Message{
		From:    "sender@example.com",
		To:      []string{"to1@example.com", "to2@example.com"},
		Cc:      []string{"cc@example.com"},
		Bcc:     []string{"bcc@example.com"},
		Subject: "Test",
		Body:    "Hello",
	}

	// Verify fields are set correctly
	assert.Equal(t, "sender@example.com", msg.From)
	assert.Len(t, msg.To, 2)
	assert.Len(t, msg.Cc, 1)
	assert.Len(t, msg.Bcc, 1)
	assert.Equal(t, "Test", msg.Subject)
	assert.Equal(t, "Hello", msg.Body)
}
```

### internal/smtp/integration_test.go

```go
//go:build integration

package smtp

import (
	"os"
	"testing"

	"github.com/stretchr/testify/require"
)

// Integration tests run against GreenMail
// Run with: go test -tags=integration ./...

func getTestConfig() Config {
	host := os.Getenv("TEST_SMTP_HOST")
	if host == "" {
		host = "localhost"
	}
	return Config{
		Host:     host,
		Port:     3025,
		NoTLS:    true,
		Email:    "sender@test.com",
		Password: "test",
	}
}

func TestIntegrationConnect(t *testing.T) {
	cfg := getTestConfig()
	client := NewClient(cfg)

	err := client.TestConnection()
	require.NoError(t, err)
}

func TestIntegrationSend(t *testing.T) {
	cfg := getTestConfig()
	client := NewClient(cfg)

	msg := &Message{
		From:    "sender@test.com",
		To:      []string{"recipient@test.com"},
		Subject: "Integration Test",
		Body:    "This is a test message from integration tests.",
	}

	err := client.Send(msg)
	require.NoError(t, err)
}

func TestIntegrationSendWithCC(t *testing.T) {
	cfg := getTestConfig()
	client := NewClient(cfg)

	msg := &Message{
		From:    "sender@test.com",
		To:      []string{"to@test.com"},
		Cc:      []string{"cc@test.com"},
		Subject: "Test with CC",
		Body:    "Testing CC recipients.",
	}

	err := client.Send(msg)
	require.NoError(t, err)
}

func TestIntegrationSendWithBCC(t *testing.T) {
	cfg := getTestConfig()
	client := NewClient(cfg)

	msg := &Message{
		From:    "sender@test.com",
		To:      []string{"to@test.com"},
		Bcc:     []string{"bcc@test.com"},
		Subject: "Test with BCC",
		Body:    "Testing BCC recipients.",
	}

	err := client.Send(msg)
	require.NoError(t, err)
}
```

### internal/webdav/client.go

```go
// Package webdav provides a WebDAV client for file operations.
package webdav

import (
	"context"
	"fmt"
	"io"
	"net/http"
	"os"
	"path"
	"strings"
	"time"

	"github.com/emersion/go-webdav"
)

// Client wraps a WebDAV client with convenience methods.
type Client struct {
	client *webdav.Client
	url    string
}

// Config holds WebDAV connection configuration.
type Config struct {
	URL      string // WebDAV server URL
	Email    string // Account email (for auth)
	Password string // Account password
}

// FileInfo represents file/folder metadata.
type FileInfo struct {
	Path        string    `json:"path"`
	Name        string    `json:"name"`
	IsDir       bool      `json:"is_dir"`
	Size        int64     `json:"size,omitempty"`
	ContentType string    `json:"content_type,omitempty"`
	Modified    time.Time `json:"modified,omitempty"`
	ETag        string    `json:"etag,omitempty"`
}

// Connect establishes a connection to a WebDAV server.
func Connect(cfg Config) (*Client, error) {
	httpClient := webdav.HTTPClientWithBasicAuth(http.DefaultClient, cfg.Email, cfg.Password)

	client, err := webdav.NewClient(httpClient, cfg.URL)
	if err != nil {
		return nil, fmt.Errorf("failed to create WebDAV client: %w", err)
	}

	return &Client{
		client: client,
		url:    cfg.URL,
	}, nil
}

// Close closes the client connection.
func (c *Client) Close() error {
	// WebDAV is stateless HTTP, nothing to close
	return nil
}

// List lists files and folders at a path.
func (c *Client) List(ctx context.Context, remotePath string) ([]FileInfo, error) {
	infos, err := c.client.ReadDir(ctx, remotePath, false)
	if err != nil {
		return nil, fmt.Errorf("failed to list directory: %w", err)
	}

	files := make([]FileInfo, 0, len(infos))
	for _, info := range infos {
		fi := FileInfo{
			Path:     info.Path,
			Name:     path.Base(info.Path),
			IsDir:    info.IsDir,
			Size:     info.Size,
			Modified: info.ModTime,
			ETag:     info.ETag,
		}
		if info.MIMEType != "" {
			fi.ContentType = info.MIMEType
		}
		files = append(files, fi)
	}

	return files, nil
}

// Stat gets info about a single file or folder.
func (c *Client) Stat(ctx context.Context, remotePath string) (*FileInfo, error) {
	info, err := c.client.Stat(ctx, remotePath)
	if err != nil {
		return nil, fmt.Errorf("failed to stat: %w", err)
	}

	return &FileInfo{
		Path:        info.Path,
		Name:        path.Base(info.Path),
		IsDir:       info.IsDir,
		Size:        info.Size,
		ContentType: info.MIMEType,
		Modified:    info.ModTime,
		ETag:        info.ETag,
	}, nil
}

// Download downloads a file to a local path.
func (c *Client) Download(ctx context.Context, remotePath, localPath string) error {
	reader, err := c.client.Open(ctx, remotePath)
	if err != nil {
		return fmt.Errorf("failed to open remote file: %w", err)
	}
	defer reader.Close()

	file, err := os.Create(localPath)
	if err != nil {
		return fmt.Errorf("failed to create local file: %w", err)
	}
	defer file.Close()

	_, err = io.Copy(file, reader)
	if err != nil {
		return fmt.Errorf("failed to download file: %w", err)
	}

	return nil
}

// DownloadToWriter downloads a file to an io.Writer.
func (c *Client) DownloadToWriter(ctx context.Context, remotePath string, w io.Writer) error {
	reader, err := c.client.Open(ctx, remotePath)
	if err != nil {
		return fmt.Errorf("failed to open remote file: %w", err)
	}
	defer reader.Close()

	_, err = io.Copy(w, reader)
	if err != nil {
		return fmt.Errorf("failed to download file: %w", err)
	}

	return nil
}

// Upload uploads a local file to a remote path.
func (c *Client) Upload(ctx context.Context, localPath, remotePath string) error {
	file, err := os.Open(localPath)
	if err != nil {
		return fmt.Errorf("failed to open local file: %w", err)
	}
	defer file.Close()

	writer, err := c.client.Create(ctx, remotePath)
	if err != nil {
		return fmt.Errorf("failed to create remote file: %w", err)
	}
	defer writer.Close()

	_, err = io.Copy(writer, file)
	if err != nil {
		return fmt.Errorf("failed to upload file: %w", err)
	}

	return nil
}

// UploadFromReader uploads from an io.Reader to a remote path.
func (c *Client) UploadFromReader(ctx context.Context, remotePath string, r io.Reader) error {
	writer, err := c.client.Create(ctx, remotePath)
	if err != nil {
		return fmt.Errorf("failed to create remote file: %w", err)
	}
	defer writer.Close()

	_, err = io.Copy(writer, r)
	if err != nil {
		return fmt.Errorf("failed to upload file: %w", err)
	}
	return nil
}

// Mkdir creates a directory.
func (c *Client) Mkdir(ctx context.Context, remotePath string) error {
	err := c.client.Mkdir(ctx, remotePath)
	if err != nil {
		return fmt.Errorf("failed to create directory: %w", err)
	}
	return nil
}

// Delete deletes a file or directory.
func (c *Client) Delete(ctx context.Context, remotePath string) error {
	err := c.client.RemoveAll(ctx, remotePath)
	if err != nil {
		return fmt.Errorf("failed to delete: %w", err)
	}
	return nil
}

// Move moves/renames a file or directory.
func (c *Client) Move(ctx context.Context, srcPath, dstPath string) error {
	err := c.client.Move(ctx, srcPath, dstPath, nil)
	if err != nil {
		return fmt.Errorf("failed to move: %w", err)
	}
	return nil
}

// Copy copies a file or directory.
func (c *Client) Copy(ctx context.Context, srcPath, dstPath string) error {
	err := c.client.Copy(ctx, srcPath, dstPath, nil)
	if err != nil {
		return fmt.Errorf("failed to copy: %w", err)
	}
	return nil
}

// FormatSize returns a human-readable file size.
func FormatSize(bytes int64) string {
	const unit = 1024
	if bytes < unit {
		return fmt.Sprintf("%d B", bytes)
	}
	div, exp := int64(unit), 0
	for n := bytes / unit; n >= unit; n /= unit {
		div *= unit
		exp++
	}
	return fmt.Sprintf("%.1f %cB", float64(bytes)/float64(div), "KMGTPE"[exp])
}

// IsHidden returns true if the file is hidden (starts with .)
func IsHidden(name string) bool {
	return strings.HasPrefix(name, ".")
}
```

