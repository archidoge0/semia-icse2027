---
name: nblm
description: Use this skill to query your Google NotebookLM notebooks directly from Claude Code for source-grounded, citation-backed answers from Gemini. Browser automation, library management, persistent auth. Drastically reduced hallucinations through document-only responses.
---

# NotebookLM Quick Commands

Query Google NotebookLM for source-grounded, citation-backed answers.

## Environment

All dependencies and authentication are handled automatically by `run.py`:
- First run creates `.venv` and installs Python/Node.js dependencies
- If Google auth is missing or expired, a browser window opens automatically
- No manual pre-flight steps required

---

## Usage

`/nblm <command> [args]`

## Commands

### Notebook Management
| Command | Description |
|---------|-------------|
| `login` | Authenticate with Google |
| `status` | Show auth and library status |
| `accounts` | List all Google accounts |
| `accounts add` | Add a new Google account |
| `accounts switch <id>` | Switch active account (by index or email) |
| `accounts remove <id>` | Remove an account |
| `local` | List notebooks in local library |
| `remote` | List all notebooks from NotebookLM API |
| `create <name>` | Create a new notebook |
| `delete [--id ID]` | Delete a notebook |
| `rename <name> [--id ID]` | Rename a notebook |
| `summary [--id ID]` | Get AI-generated summary |
| `describe [--id ID]` | Get description and suggested topics |
| `add <url-or-id>` | Add notebook to local library (auto-detects URL vs notebook ID) |
| `activate <id>` | Set active notebook |

### Source Management
| Command | Description |
|---------|-------------|
| `sources [--id ID]` | List sources in notebook |
| `upload <file>` | Upload a single file |
| `upload <folder>` | Sync a folder of files to NotebookLM |
| `upload-zlib <url>` | Download from Z-Library and upload |
| `upload-url <url>` | Add URL as source |
| `upload-youtube <url>` | Add YouTube video as source |
| `upload-text <title> [--content TEXT]` | Add text as source |
| `source-text <source-id>` | Get full indexed text |
| `source-guide <source-id>` | Get AI summary and keywords |
| `source-rename <source-id> <name>` | Rename a source |
| `source-refresh <source-id>` | Re-fetch URL content |
| `source-delete <source-id>` | Delete a source |

**Upload options:**
- `--use-active` - Upload to the currently active notebook
- `--create-new` - Create a new notebook named after the file/folder
- `--notebook-id <id>` - Upload to a specific notebook
- `--dry-run` - Show sync plan without executing (folder sync)
- `--rebuild` - Force rebuild tracking file (folder sync)

**Important:** When user runs upload without specifying a target, ASK them first:
> "Would you like to upload to the active notebook, or create a new notebook?"
Then pass the appropriate flag (`--use-active` or `--create-new`).

### Chat & Audio/Media
| Command | Description |
|---------|-------------|
| `ask <question>` | Query NotebookLM |
| `podcast [--instructions TEXT]` | Generate audio podcast |
| `podcast-status <task-id>` | Check podcast generation status |
| `podcast-download [output-path]` | Download latest podcast |
| `briefing [--instructions TEXT]` | Generate brief audio summary |
| `debate [--instructions TEXT]` | Generate debate-style audio |
| `slides [--instructions TEXT]` | Generate slide deck |
| `slides-download [output-path]` | Download slide deck as PDF |
| `infographic [--instructions TEXT]` | Generate infographic |
| `infographic-download [output-path]` | Download infographic |
| `media-list [--type TYPE]` | List generated media (audio/video/slides/infographic) |
| `media-delete <id>` | Delete a generated media item |

## Command Routing

Based on `$ARGUMENTS`, execute the appropriate command:

$IF($ARGUMENTS,
  Parse the command from: "$ARGUMENTS"

  **login** → `python scripts/run.py auth_manager.py setup --service google`

  **accounts** → `python scripts/run.py auth_manager.py accounts list`

  **accounts add** → `python scripts/run.py auth_manager.py accounts add`

  **accounts switch <id>** → `python scripts/run.py auth_manager.py accounts switch "<id>"`

  **accounts remove <id>** → `python scripts/run.py auth_manager.py accounts remove "<id>"`

  **status** → Run both:
  - `python scripts/run.py auth_manager.py status`
  - `python scripts/run.py notebook_manager.py list`

  **local** → `python scripts/run.py notebook_manager.py list`

  **remote** → `python scripts/run.py nblm_cli.py notebooks`

  **create <name>** → `python scripts/run.py nblm_cli.py create "<name>"`

  **delete [--id ID]** → `python scripts/run.py nblm_cli.py delete <args>`

  **rename <name> [--id ID]** → `python scripts/run.py nblm_cli.py rename "<name>" <args>`

  **summary [--id ID]** → `python scripts/run.py nblm_cli.py summary <args>`

  **describe [--id ID]** → `python scripts/run.py nblm_cli.py describe <args>`

  **add <url-or-id>** → Smart add workflow (auto-detects URL vs notebook ID)

  **activate <id>** → `python scripts/run.py notebook_manager.py activate --id "<id>"`

  **sources [--id ID]** → `python scripts/run.py nblm_cli.py sources <args>`

  **upload <file>** → First ASK user: "Upload to active notebook or create new?" Then:
    - Active: `python scripts/run.py source_manager.py add --file "<file>" --use-active`
    - New: `python scripts/run.py source_manager.py add --file "<file>" --create-new`

  **upload <folder>** → Sync a folder:
    - First ASK user: "Sync to active notebook, create new, or specify notebook?"
    - Active: `python scripts/run.py source_manager.py sync "<folder>" --use-active`
    - New: `python scripts/run.py source_manager.py sync "<folder>" --create-new`
    - Specific: `python scripts/run.py source_manager.py sync "<folder>" --notebook-id ID`
    - Dry-run: `python scripts/run.py source_manager.py sync "<folder>" --dry-run`
    - Rebuild: `python scripts/run.py source_manager.py sync "<folder>" --rebuild`

  **upload-zlib <url>** → First ASK user: "Upload to active notebook or create new?" Then:
    - Active: `python scripts/run.py source_manager.py add --url "<url>" --use-active`
    - New: `python scripts/run.py source_manager.py add --url "<url>" --create-new`

  **upload-url <url>** → `python scripts/run.py nblm_cli.py upload-url "<url>"`

  **upload-youtube <url>** → `python scripts/run.py nblm_cli.py upload-youtube "<url>"`

  **upload-text <title>** → `python scripts/run.py nblm_cli.py upload-text "<title>" <args>`

  **source-text <id>** → `python scripts/run.py nblm_cli.py source-text "<id>"`

  **source-guide <id>** → `python scripts/run.py nblm_cli.py source-guide "<id>"`

  **source-rename <id> <name>** → `python scripts/run.py nblm_cli.py source-rename "<id>" "<name>"`

  **source-refresh <id>** → `python scripts/run.py nblm_cli.py source-refresh "<id>"`

  **source-delete <id>** → `python scripts/run.py nblm_cli.py source-delete "<id>"`

  **ask <question>** → `python scripts/run.py nblm_cli.py ask "<question>"`

  **podcast** → `python scripts/run.py artifact_manager.py generate --format DEEP_DIVE <args>`

  **podcast-status <task-id>** → `python scripts/run.py artifact_manager.py status --task-id "<task-id>"`

  **podcast-download [output-path]** → `python scripts/run.py artifact_manager.py download "<output-path>"`

  **briefing** → `python scripts/run.py artifact_manager.py generate --format BRIEF <args>`

  **debate** → `python scripts/run.py artifact_manager.py generate --format DEBATE <args>`

  **slides** → `python scripts/run.py artifact_manager.py generate-slides <args>`

  **slides-download [output-path]** → `python scripts/run.py artifact_manager.py download "<output-path>" --type slide-deck`

  **infographic** → `python scripts/run.py artifact_manager.py generate-infographic <args>`

  **infographic-download [output-path]** → `python scripts/run.py artifact_manager.py download "<output-path>" --type infographic`

  **media-list [--type TYPE]** → `python scripts/run.py artifact_manager.py list <args>`

  **media-delete <id>** → `python scripts/run.py artifact_manager.py delete "<id>"`

  If command not recognized, show usage help.,

  Show available commands with `/nblm` (no arguments)
)

## Podcast Options

```
/nblm podcast --length DEFAULT --wait --output ./podcast.mp3
/nblm podcast --instructions "Focus on the key findings"
/nblm briefing --wait --output ./summary.mp3
/nblm debate --instructions "Compare the two approaches"
```

| Option | Values |
|--------|--------|
| `--length` | `SHORT`, `DEFAULT`, `LONG` |
| `--instructions` | Custom instructions for the content |
| `--wait` | Wait for generation to complete |
| `--output` | Download path (requires `--wait`) |

## Slide Deck Options

```
/nblm slides --format DETAILED_DECK --wait --output ./presentation.pdf
/nblm slides --instructions "Focus on key diagrams" --format PRESENTER_SLIDES
```

| Option | Values |
|--------|--------|
| `--format` | `DETAILED_DECK`, `PRESENTER_SLIDES` |
| `--length` | `SHORT`, `DEFAULT` |
| `--instructions` | Custom instructions for the content |
| `--wait` | Wait for generation to complete |
| `--output` | Download path (requires `--wait`) |

## Infographic Options

```
/nblm infographic --orientation LANDSCAPE --wait --output ./visual.png
/nblm infographic --instructions "Highlight comparison" --detail-level DETAILED
```

| Option | Values |
|--------|--------|
| `--orientation` | `LANDSCAPE`, `PORTRAIT`, `SQUARE` |
| `--detail-level` | `CONCISE`, `STANDARD`, `DETAILED` |
| `--instructions` | Custom instructions for the content |
| `--wait` | Wait for generation to complete |
| `--output` | Download path (requires `--wait`) |

## Media Generation

| Command | Description | Output |
|---------|-------------|--------|
| `/nblm podcast` | Deep-dive audio discussion | MP3 |
| `/nblm briefing` | Brief audio summary | MP3 |
| `/nblm debate` | Debate-style audio | MP3 |
| `/nblm slides` | Slide deck presentation | PDF |
| `/nblm infographic` | Visual infographic | PNG |

### Examples
```
/nblm podcast --wait --output ./deep-dive.mp3
/nblm briefing --instructions "Focus on chapter 3" --wait
/nblm debate --length LONG --wait --output ./debate.mp3
/nblm slides --instructions "Include key diagrams" --format DETAILED_DECK --wait --output ./presentation.pdf
/nblm infographic --orientation LANDSCAPE --detail-level DETAILED --wait --output ./summary.png
```

### Download & Manage
```
/nblm podcast-download ./my-podcast.mp3
/nblm slides-download ./presentation.pdf
/nblm infographic-download ./visual.png
/nblm media-list                     # List all generated media
/nblm media-list --type audio        # List only audio
/nblm media-delete <id>              # Delete a media item
```

---

# Extended Documentation

## When to Use This Skill

Trigger when user:
- Mentions NotebookLM explicitly
- Shares NotebookLM URL (`https://notebooklm.google.com/notebook/...`)
- Asks to query their notebooks/documentation
- Wants to add documentation to NotebookLM library
- Uses phrases like "ask my NotebookLM", "check my docs", "query my notebook"

## ⚠️ CRITICAL: Add Command - Smart Discovery

The add command now **automatically discovers metadata** from the notebook:

```bash
# Smart Add (auto-discovers name, description, topics)
python scripts/run.py notebook_manager.py add <notebook-id-or-url>

# With optional overrides
python scripts/run.py notebook_manager.py add <id> --name "Custom Name" --topics "custom,topics"
```

**What Smart Add does:**
1. Fetches notebook title from NotebookLM API
2. Queries the notebook content to generate description and topics
3. Adds to local library with discovered metadata

**Supported input formats:**
- Notebook ID: `5fd9f36b-8000-401d-a7a0-7aa3f7832644`
- Full URL: `https://notebooklm.google.com/notebook/5fd9f36b-8000-401d-a7a0-7aa3f7832644`

NEVER manually specify `--name`, `--description`, or `--topics` unless the user explicitly provides them.

## Critical: Always Use run.py Wrapper

**NEVER call scripts directly. ALWAYS use `python scripts/run.py [script]`:**

```bash
# ✅ CORRECT - Always use run.py:
python scripts/run.py auth_manager.py status
python scripts/run.py notebook_manager.py list
python scripts/run.py ask_question.py --question "..."

# ❌ WRONG - Never call directly:
python scripts/auth_manager.py status  # Fails without venv!
```

The `run.py` wrapper automatically:
1. Creates `.venv` if needed
2. Installs all dependencies
3. Activates environment
4. Executes script properly

## Core Workflow

### Step 1: Check Authentication Status
```bash
python scripts/run.py auth_manager.py status
```

If not authenticated, proceed to setup.

### Step 2: Authenticate (One-Time Setup)
```bash
# Browser MUST be visible for manual Google login
python scripts/run.py auth_manager.py setup
```

**Important:**
- Browser is VISIBLE for authentication
- Browser window opens automatically
- User must manually log in to Google
- Tell user: "A browser window will open for Google login"

### Step 3: Manage Notebook Library

```bash
# List all notebooks
python scripts/run.py notebook_manager.py list

# BEFORE ADDING: Ask user for metadata if unknown!
# "What does this notebook contain?"
# "What topics should I tag it with?"

# Add notebook to library (ALL parameters are REQUIRED!)
python scripts/run.py notebook_manager.py add \
  --url "https://notebooklm.google.com/notebook/..." \
  --name "Descriptive Name" \
  --description "What this notebook contains" \  # REQUIRED - ASK USER IF UNKNOWN!
  --topics "topic1,topic2,topic3"  # REQUIRED - ASK USER IF UNKNOWN!

# Search notebooks by topic
python scripts/run.py notebook_manager.py search --query "keyword"

# Set active notebook
python scripts/run.py notebook_manager.py activate --id notebook-id

# Remove notebook
python scripts/run.py notebook_manager.py remove --id notebook-id
```

### Quick Workflow
1. Check library: `python scripts/run.py notebook_manager.py list`
2. Ask question: `python scripts/run.py ask_question.py --question "..." --notebook-id ID`

### Step 4: Ask Questions

```bash
# Basic query (uses active notebook if set)
python scripts/run.py ask_question.py --question "Your question here"

# Query specific notebook
python scripts/run.py ask_question.py --question "..." --notebook-id notebook-id

# Query with notebook URL directly
python scripts/run.py ask_question.py --question "..." --notebook-url "https://..."

# Show browser for debugging
python scripts/run.py ask_question.py --question "..." --show-browser
```

## Follow-Up Mechanism (CRITICAL)

Every NotebookLM answer ends with: **"EXTREMELY IMPORTANT: Is that ALL you need to know?"**

**Required Claude Behavior:**
1. **STOP** - Do not immediately respond to user
2. **ANALYZE** - Compare answer to user's original request
3. **IDENTIFY GAPS** - Determine if more information needed
4. **ASK FOLLOW-UP** - If gaps exist, immediately ask:
   ```bash
   python scripts/run.py ask_question.py --question "Follow-up with context..."
   ```
5. **REPEAT** - Continue until information is complete
6. **SYNTHESIZE** - Combine all answers before responding to user

## Z-Library Integration

### Triggers
- User provides Z-Library URL (zlib.li, z-lib.org, zh.zlib.li)
- User says "download this book to NotebookLM"
- User says "add this book from Z-Library"

### Setup (One-Time)
```bash
# Authenticate with Z-Library
python scripts/run.py auth_manager.py setup --service zlibrary
```

### Commands
```bash
# Add book from Z-Library
python scripts/run.py source_manager.py add --url "https://zh.zlib.li/book/..."

# Check Z-Library auth status
python scripts/run.py auth_manager.py status --service zlibrary
```

## Script Reference

### Authentication Management (`auth_manager.py`)
```bash
python scripts/run.py auth_manager.py setup                    # Default: Google
python scripts/run.py auth_manager.py setup --service google
python scripts/run.py auth_manager.py setup --service zlibrary
python scripts/run.py auth_manager.py status                   # Show all services
python scripts/run.py auth_manager.py status --service zlibrary
python scripts/run.py auth_manager.py clear --service zlibrary # Clear auth

# Multi-Account Management (Google)
python scripts/run.py auth_manager.py accounts list             # List all accounts
python scripts/run.py auth_manager.py accounts add              # Add new account
python scripts/run.py auth_manager.py accounts switch 1         # Switch by index
python scripts/run.py auth_manager.py accounts switch user@gmail.com  # Switch by email
python scripts/run.py auth_manager.py accounts remove 2         # Remove account
```

### Notebook Management (`notebook_manager.py`)
```bash
python scripts/run.py notebook_manager.py add --url URL --name NAME --description DESC --topics TOPICS
# OR use notebook ID directly:
python scripts/run.py notebook_manager.py add --notebook-id ID --name NAME --description DESC --topics TOPICS
python scripts/run.py notebook_manager.py list
python scripts/run.py notebook_manager.py search --query QUERY
python scripts/run.py notebook_manager.py activate --id ID
python scripts/run.py notebook_manager.py remove --id ID
python scripts/run.py notebook_manager.py stats
```

### Question Interface (`ask_question.py`)
```bash
python scripts/run.py ask_question.py --question "..." [--notebook-id ID] [--notebook-url URL] [--show-browser]
```

### Source Manager (`source_manager.py`)
```bash
# Upload to active notebook
python scripts/run.py source_manager.py add --file "/path/to/book.pdf" --use-active

# Create new notebook for upload
python scripts/run.py source_manager.py add --file "/path/to/book.pdf" --create-new

# Upload to specific notebook
python scripts/run.py source_manager.py add --file "/path/to/book.pdf" --notebook-id NOTEBOOK_ID

# Z-Library download and upload
python scripts/run.py source_manager.py add --url "https://zh.zlib.li/book/..." --use-active
python scripts/run.py source_manager.py add --url "https://zh.zlib.li/book/..." --create-new

# Sync a folder (new!)
python scripts/run.py source_manager.py sync "/path/to/docs" --use-active
python scripts/run.py source_manager.py sync "/path/to/docs" --create-new
python scripts/run.py source_manager.py sync "/path/to/docs" --notebook-id NOTEBOOK_ID

# Sync options (new!)
python scripts/run.py source_manager.py sync "/path/to/docs" --dry-run    # Preview only
python scripts/run.py source_manager.py sync "/path/to/docs" --rebuild   # Force re-hash all files
```

**Folder Sync:**
- Scans folder for supported types: PDF, TXT, MD, DOCX, HTML, EPUB
- Tracks sync state internally (no per-folder tracking file to manage)
- Sync strategy: add new, update modified (delete + re-upload), skip unchanged
- Multi-account aware (tracks which Google account was used)
**Note:** One of `--use-active`, `--create-new`, or `--notebook-id` is REQUIRED.
Uploads wait for NotebookLM processing and print progress as `Ready: N/T`. Press Ctrl+C to stop waiting.
Local file uploads use browser automation and require Google authentication.
If browser automation is unavailable, set `NOTEBOOKLM_UPLOAD_MODE=text` to upload extracted text instead (PDFs require `pypdf`).

### Data Cleanup (`cleanup_manager.py`)
```bash
python scripts/run.py cleanup_manager.py                    # Preview cleanup
python scripts/run.py cleanup_manager.py --confirm          # Execute cleanup
python scripts/run.py cleanup_manager.py --preserve-library # Keep notebooks
```

### Watchdog Status (`auth_manager.py`)
```bash
python scripts/run.py auth_manager.py watchdog-status
```

## Environment Management

The virtual environment is automatically managed:
- First run creates `.venv` automatically
- Dependencies install automatically
- Node.js dependencies install automatically
- agent-browser daemon starts on demand and keeps browser state in memory
- daemon stops after 10 minutes of inactivity (any agent-browser command resets the timer)
- set `AGENT_BROWSER_OWNER_PID` to auto-stop when the agent process exits
- `scripts/run.py` sets `AGENT_BROWSER_OWNER_PID` to its parent PID by default
- Everything isolated in skill directory

Manual setup (only if automatic fails):
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
npm install
npm run install-browsers
```

## Data Storage

All data stored in `~/.claude/skills/notebooklm/data/`:
- `library.json` - Notebook metadata (with account associations)
- `auth/google/` - Multi-account Google auth
  - `index.json` - Account index (active account, list)
  - `<n>-<email>.json` - Per-account credentials
- `auth/zlibrary.json` - Z-Library auth state
- `agent_browser/session_id` - Current daemon session ID
- `agent_browser/last_activity.json` - Last activity timestamp for idle shutdown
- `agent_browser/watchdog.pid` - Idle watchdog process ID

**Security:** Protected by `.gitignore`, never commit to git.

## Configuration

Optional `.env` file in skill directory:
```env
HEADLESS=false           # Browser visibility
SHOW_BROWSER=false       # Default browser display
STEALTH_ENABLED=true     # Human-like behavior
TYPING_WPM_MIN=160       # Typing speed
TYPING_WPM_MAX=240
DEFAULT_NOTEBOOK_ID=     # Default notebook
```

## Decision Flow

```
User mentions NotebookLM
    ↓
Check auth → python scripts/run.py auth_manager.py status
    ↓
If not authenticated → python scripts/run.py auth_manager.py setup
    ↓
Check/Add notebook → python scripts/run.py notebook_manager.py list/add (with --description)
    ↓
Activate notebook → python scripts/run.py notebook_manager.py activate --id ID
    ↓
Ask question → python scripts/run.py ask_question.py --question "..."
    ↓
See "Is that ALL you need?" → Ask follow-ups until complete
    ↓
Synthesize and respond to user
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| ModuleNotFoundError | Use `run.py` wrapper |
| Authentication fails | Browser must be visible for setup! --show-browser |
| DAEMON_UNAVAILABLE | Ensure Node.js/npm installed, run `npm install`, retry |
| AUTH_REQUIRED | Run `python scripts/run.py auth_manager.py setup` |
| ELEMENT_NOT_FOUND | Verify notebook URL and re-run with fresh page load |
| Rate limit (50/day) | Wait or add another Google account with `accounts add` |
| Browser crashes | `python scripts/run.py cleanup_manager.py --preserve-library` |
| Notebook not found | Check with `notebook_manager.py list` |

## Best Practices

1. **Always use run.py** - Handles environment automatically
2. **Check auth first** - Before any operations
3. **Follow-up questions** - Don't stop at first answer
4. **Browser visible for auth** - Required for manual login
5. **Include context** - Each question is independent
6. **Synthesize answers** - Combine multiple responses

## Limitations

- No session persistence (each question = new browser)
- Rate limits on free Google accounts (50 queries/day per account; use multiple accounts to increase)
- Manual upload required (user must add docs to NotebookLM)
- Browser overhead (few seconds per question)

## Resources (Skill Structure)

**Important directories and files:**

- `scripts/` - All automation scripts (ask_question.py, notebook_manager.py, etc.)
- `data/` - Local storage for authentication and notebook library
- `references/` - Extended documentation:
  - `api_reference.md` - Detailed API documentation for all scripts
  - `troubleshooting.md` - Common issues and solutions
  - `usage_patterns.md` - Best practices and workflow examples
- `.venv/` - Isolated Python environment (auto-created on first run)
- `.gitignore` - Protects sensitive data from being committed

## [Additional Markdown]

### AUTHENTICATION.md

# Authentication Notes

This skill uses the `agent-browser` daemon to automate NotebookLM. Authentication is handled by a visible browser session and kept in memory by the daemon while it runs. NotebookLM API credentials (token + cookie header) are persisted to `data/auth/google.json` on demand, or supplied via environment variables.

## How Authentication Works

- `auth_manager.py setup` launches a headed browser via the daemon.
- You log in to Google manually.
- The daemon keeps cookies/storage in memory for subsequent commands.
- Cookies and local storage are cached to `data/agent_browser/storage_state.json` for reuse after daemon restarts.
- NotebookLM API credentials are stored in `data/auth/google.json`:
  - `notebooklm_auth_token`
  - `notebooklm_cookies`
- If cached NotebookLM credentials are older than 10 days, the skill attempts an HTTP refresh using stored Google cookies before falling back to the daemon.
- You can also provide credentials via environment variables:
  - `NOTEBOOKLM_AUTH_TOKEN`
  - `NOTEBOOKLM_COOKIES`
- The daemon stops after 10 minutes of inactivity; any agent-browser command resets the timer.
- Set `AGENT_BROWSER_OWNER_PID` to stop the daemon when your agent process exits.
- `scripts/run.py` sets `AGENT_BROWSER_OWNER_PID` to its parent PID by default; override it if your agent runs differently.
- Stopping the daemon ends the active session and requires re-authentication.
- The skill stores minimal metadata in `data/auth_info.json` and `data/agent_browser/session_id`.

## Troubleshooting Authentication

1. **Not authenticated**
   ```bash
   python scripts/run.py auth_manager.py setup
   ```

2. **Reset and re-authenticate**
   ```bash
   python scripts/run.py auth_manager.py clear
   python scripts/run.py auth_manager.py setup
   ```

3. **Refresh NotebookLM API credentials**
   ```bash
   python scripts/run.py auth_manager.py setup
   ```

4. **Use API credentials without the browser daemon**
   ```bash
   export NOTEBOOKLM_AUTH_TOKEN="..."
   export NOTEBOOKLM_COOKIES="SID=...; HSID=..."
   ```

3. **Missing browsers**
   ```bash
   npm install
   npm run install-browsers
   ```

4. **Stop the daemon**
   ```bash
   python scripts/run.py auth_manager.py stop-daemon
   ```

5. **Check watchdog status**
   ```bash
   python scripts/run.py auth_manager.py watchdog-status
   ```

## Security Notes

- All browser activity runs locally.
- The `data/` directory contains sensitive auth metadata. Never commit it.
- Use a dedicated Google account for automation if you prefer extra isolation.

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.1.0] - 2026-01-24

### Changed
- **BREAKING**: Replaced notebooklm-kit (TypeScript) with notebooklm-py (Python) for all NotebookLM API operations
- Migrated source_manager.py and ask_question.py to async
- API-first approach: queries and uploads use notebooklm-py, browser fallback on failure

### Added
- `NotebookLMWrapper` class - thin async wrapper over notebooklm-py
- Token extraction during auth setup (csrf_token, session_id)
- Silent token refresh on auth errors
- Browser fallback for file uploads using agent-browser upload command
- `AGENTS.md` - mirror of CLAUDE.md for all AI agents

### Removed
- `notebooklm_kit_bridge.mjs` - Node.js bridge no longer needed
- `notebooklm_kit_client.py` - replaced by notebooklm_wrapper.py
- `notebooklm-kit` npm dependency

### Added
- NotebookLM kit bridge and client for NotebookLM uploads
- NotebookLM auth token/cookie persistence in `data/auth/google.json`
- Agent-browser helpers for cookie collection and page evaluation
- API fallback for `ask_question.py` via notebooklm-kit when daemon is unavailable
- Environment variable support for `NOTEBOOKLM_AUTH_TOKEN` and `NOTEBOOKLM_COOKIES`
- HTTP-first refresh for NotebookLM auth tokens using stored cookies with a 10-day staleness policy
- Upload progress tracking that waits for NotebookLM source processing to complete
- Text upload fallback when browser automation is unavailable (set `NOTEBOOKLM_UPLOAD_MODE=text`)
- PDF text extraction fallback via `pypdf`

### Fixed
- Z-Library direct download (`/dl/`) links wait for downloads before navigation
- Z-Library auth detection recognizes login/logout indicators
- NotebookLM auth extraction restores saved browser state and persists tokens after setup
- File uploads now use browser automation so the actual file contents are uploaded

## [2.0.0] - 2026-01-18

### Added
- agent-browser CLI integration for faster, token-efficient automation
- Node.js dependency management via `npm install`

### Changed
- Authentication and query flow now use agent-browser sessions
- Python wrapper updated to drive CLI commands with `--session`

### Removed
- Patchright/Playwright-specific browser helpers and state files

## [1.3.0] - 2025-11-21

### Added
- **Modular Architecture** - Refactored codebase for better maintainability
  - New `config.py` - Centralized configuration (paths, selectors, timeouts)
  - New `browser_utils.py` - BrowserFactory and StealthUtils classes
  - Cleaner separation of concerns across all scripts

### Changed
- **Timeout increased to 120 seconds** - Long queries no longer timeout prematurely
  - `ask_question.py`: 30s → 120s
  - `browser_session.py`: 30s → 120s
  - Resolves Issue #4

### Fixed
- **Thinking Message Detection** - Fixed incomplete answers showing placeholder text
  - Now waits for `div.thinking-message` element to disappear before reading answer
  - Answers like "Reviewing the content..." or "Looking for answers..." no longer returned prematurely
  - Works reliably across all languages and NotebookLM UI changes

- **Correct CSS Selectors** - Updated to match current NotebookLM UI
  - Changed from `.response-content, .message-content` to `.to-user-container .message-text-content`
  - Consistent selectors across all scripts

- **Stability Detection** - Improved answer completeness check
  - Now requires 3 consecutive stable polls instead of 1 second wait
  - Prevents truncated responses during streaming

## [1.2.0] - 2025-10-28

### Added
- Initial public release
- NotebookLM integration via browser automation
- Session-based conversations with Gemini 2.5
- Notebook library management
- Knowledge base preparation tools
- Google authentication with persistent sessions

### README.md

<div align="center">

**English** | [中文](README.zh-CN.md)

# nblm

### Your AI Coding Agent's Gateway to NotebookLM

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-purple.svg)](https://github.com/vercel-labs/add-skill)
[![License](https://img.shields.io/github/license/magicseek/nblm)](LICENSE)

<br/>

🧠 **Zero Hallucinations** — Answers grounded exclusively in your documents
<br/>
⚡ **Zero Context Switching** — Ask, upload, generate podcasts & slides from your editor
<br/>
🔌 **Infinite Sources** — Z-Library today, arXiv / Notion / Confluence tomorrow

<br/>

<sub>Works with **Claude Code** · **Cursor** · **Windsurf** · **Codex** · and any [Agent Skills](https://github.com/vercel-labs/add-skill) compatible agent</sub>

<br/>

[Installation](#installation) · [Quick Start](#quick-start) · [Commands](#commands) · [Architecture](#architecture)

</div>

---

## Installation

### Recommended: Using add-skill CLI

```bash
npx add-skill magicseek/nblm
```

This works with any supported agent. To install for a specific agent:

```bash
# Claude Code only
npx add-skill magicseek/nblm -a claude-code

# Global installation (available across all projects)
npx add-skill magicseek/nblm --global

# Multiple agents
npx add-skill magicseek/nblm -a claude-code -a cursor -a opencode
```

### Alternative: Platform-specific initialization

If symlinks created by `add-skill` don't work well in your environment (e.g., Cursor, Windows), you can generate platform-specific files directly:

**macOS / Linux:**
```bash
# Clone the repo
git clone https://github.com/magicseek/nblm ~/.nblm

# Initialize for your AI assistant (run from your project directory)
python ~/.nblm/scripts/run.py init --ai cursor       # Cursor
python ~/.nblm/scripts/run.py init --ai claude       # Claude Code
python ~/.nblm/scripts/run.py init --ai codex        # Codex CLI
python ~/.nblm/scripts/run.py init --ai antigravity  # Antigravity
python ~/.nblm/scripts/run.py init --ai windsurf     # Windsurf
python ~/.nblm/scripts/run.py init --ai copilot      # GitHub Copilot
python ~/.nblm/scripts/run.py init --ai all          # All platforms

# List available platforms
python ~/.nblm/scripts/run.py init --list
```

**Windows (PowerShell):**
```powershell
# Clone the repo
git clone https://github.com/magicseek/nblm $env:USERPROFILE\.nblm

# Initialize for your AI assistant (run from your project directory)
python $env:USERPROFILE\.nblm\scripts\run.py init --ai cursor       # Cursor
python $env:USERPROFILE\.nblm\scripts\run.py init --ai claude       # Claude Code
python $env:USERPROFILE\.nblm\scripts\run.py init --ai codex        # Codex CLI
python $env:USERPROFILE\.nblm\scripts\run.py init --ai antigravity  # Antigravity
python $env:USERPROFILE\.nblm\scripts\run.py init --ai windsurf     # Windsurf
python $env:USERPROFILE\.nblm\scripts\run.py init --ai copilot      # GitHub Copilot
python $env:USERPROFILE\.nblm\scripts\run.py init --ai all          # All platforms

# List available platforms
python $env:USERPROFILE\.nblm\scripts\run.py init --list
```

This generates the appropriate skill/command files in your project directory (e.g., `.cursor/commands/nblm.md`).

### First Run

On first use, nblm automatically:
- Creates an isolated Python environment (`.venv`)
- Installs Python and Node.js dependencies
- Starts the agent-browser daemon as needed

No manual setup required. If Playwright browsers are missing, run `npm run install-browsers` in the skill folder.

---

## Quick Start

### 1. Authenticate with Google (one-time)

```
/nblm login
```

A browser window opens for Google login. This is required once.

### 2. Add a notebook to your library

Go to [notebooklm.google.com](https://notebooklm.google.com) → Create notebook → Upload your docs → Share with "Anyone with link"

```
/nblm add <notebook-url-or-id>
```

nblm automatically queries the notebook to discover its content and metadata.

### 3. Ask questions

```
/nblm ask "What does the documentation say about authentication?"
```

Answers are source-grounded with citations from your uploaded documents.

### 4. Manage your notebooks

```
/nblm local          # List notebooks in your library
/nblm remote         # List all notebooks from NotebookLM API
/nblm status         # Show auth and library status
```

### 5. Upload sources

```
/nblm upload ./document.pdf           # Local file
/nblm upload-url https://example.com  # Web URL
/nblm upload-zlib <z-library-url>     # Z-Library book
```

---

## Commands

<details>
<summary><strong>📚 Notebook Management</strong></summary>

| Command | Description |
|---------|-------------|
| `/nblm login` | Authenticate with Google |
| `/nblm accounts` | List all Google accounts |
| `/nblm accounts add` | Add a new Google account |
| `/nblm accounts switch <id>` | Switch active account (by index or email) |
| `/nblm accounts remove <id>` | Remove an account |
| `/nblm status` | Show auth and library status |
| `/nblm local` | List notebooks in local library |
| `/nblm remote` | List all notebooks from NotebookLM API |
| `/nblm create <name>` | Create a new notebook |
| `/nblm delete [--id ID]` | Delete a notebook |
| `/nblm rename <name> [--id ID]` | Rename a notebook |
| `/nblm summary [--id ID]` | Get AI-generated summary |
| `/nblm describe [--id ID]` | Get description and suggested topics |
| `/nblm add <url-or-id>` | Add notebook to local library |
| `/nblm activate <id>` | Set active notebook |

</details>

<details>
<summary><strong>📄 Source Management</strong></summary>

| Command | Description |
|---------|-------------|
| `/nblm sources [--id ID]` | List sources in notebook |
| `/nblm upload <file>` | Upload local file (PDF, TXT, MD, DOCX) |
| `/nblm upload-zlib <url>` | Download from Z-Library and upload |
| `/nblm upload-url <url>` | Add URL as source |
| `/nblm upload-youtube <url>` | Add YouTube video as source |
| `/nblm upload-text <title> [--content TEXT]` | Add text as source |
| `/nblm source-text <source-id>` | Get full indexed text |
| `/nblm source-guide <source-id>` | Get AI summary and keywords |
| `/nblm source-rename <source-id> <name>` | Rename a source |
| `/nblm source-refresh <source-id>` | Re-fetch URL content |
| `/nblm source-delete <source-id>` | Delete a source |

</details>

<details>
<summary><strong>💬 Chat & Query</strong></summary>

| Command | Description |
|---------|-------------|
| `/nblm ask <question>` | Query NotebookLM |

</details>

<details>
<summary><strong>🎙️ Media Generation</strong></summary>

| Command | Description |
|---------|-------------|
| `/nblm podcast [--instructions TEXT]` | Generate audio podcast (deep-dive) |
| `/nblm podcast-status <task-id>` | Check podcast generation status |
| `/nblm podcast-download [output-path]` | Download latest podcast |
| `/nblm briefing [--instructions TEXT]` | Generate brief audio summary |
| `/nblm debate [--instructions TEXT]` | Generate debate-style audio |
| `/nblm slides [--instructions TEXT]` | Generate slide deck |
| `/nblm slides-download [output-path]` | Download slide deck as PDF |
| `/nblm infographic [--instructions TEXT]` | Generate infographic |
| `/nblm infographic-download [output-path]` | Download infographic |
| `/nblm media-list [--type TYPE]` | List generated media |
| `/nblm media-delete <id>` | Delete a generated media item |

**Media generation options:**

| Option | Values |
|--------|--------|
| `--length` | `SHORT`, `DEFAULT`, `LONG` |
| `--instructions` | Custom instructions for content |
| `--wait` | Wait for generation to complete |
| `--output` | Download path (requires `--wait`) |

</details>

---

## Architecture

nblm uses a hybrid approach combining API-first operations with browser automation fallback:

```
┌─────────────────────────────────────────────────────────────┐
│                        Your Agent                           │
│              (Claude Code / Cursor / OpenCode)              │
└─────────────────────┬───────────────────────────────────────┘
                      │ /nblm commands
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                         nblm                                │
├─────────────────────┬───────────────────────────────────────┤
│   notebooklm-py     │         agent-browser                 │
│   (API operations)  │      (browser automation)             │
│                     │                                       │
│ • Create notebooks  │ • Google authentication               │
│ • Add sources       │ • File uploads (fallback)             │
│ • Chat queries      │ • Z-Library downloads                 │
│ • Generate media    │ • Future non-API sources              │
└─────────────────────┴───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   Google NotebookLM                         │
│            (Gemini-powered document Q&A)                    │
└─────────────────────────────────────────────────────────────┘
```

**Key components:**

| Component | Role |
|-----------|------|
| **[notebooklm-py](https://github.com/teng-lin/notebooklm-py)** | Async Python client for NotebookLM API operations |
| **[agent-browser](https://github.com/vercel-labs/agent-browser)** | Headless browser daemon for auth and non-API sources |
| **scripts/run.py** | Entry point that auto-manages venv and dependencies |

**Data storage** (in `data/`):
- `library.json` — Your notebook metadata (with account associations)
- `auth/google/` — Multi-account Google authentication
  - `index.json` — Account index and active account
  - `<n>-<email>.json` — Per-account credentials
- `auth/zlibrary.json` — Z-Library authentication state

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Skill not found | Verify installation: `ls ~/.claude/skills/nblm/` |
| `ModuleNotFoundError` | Always use `/nblm` commands — they auto-manage the environment |
| Authentication fails | Run `/nblm login` with a visible browser |
| `DAEMON_UNAVAILABLE` | Ensure Node.js is installed, then run `npm install` in the skill folder |
| Rate limit (50/day) | Wait 24 hours or use a different Google account |
| Browser crashes | Run `python scripts/run.py cleanup_manager.py --preserve-library` |

For more details, see [references/troubleshooting.md](references/troubleshooting.md).

---

## Acknowledgments

nblm builds upon the excellent work of these projects:

- **[notebooklm-skill](https://github.com/PleasePrompto/notebooklm-skill)** by PleasePrompto — The original Claude Code skill for NotebookLM integration with browser automation
- **[zlibrary-to-notebooklm](https://github.com/zstmfhy/zlibrary-to-notebooklm)** by zstmfhy — Z-Library to NotebookLM pipeline
- **[notebooklm-py](https://github.com/teng-lin/notebooklm-py)** by teng-lin — Async Python API client for NotebookLM

Additional dependencies:
- **[agent-browser](https://github.com/vercel-labs/agent-browser)** — Headless browser daemon for AI agents
- **[add-skill](https://github.com/vercel-labs/add-skill)** — Universal skill installer for AI coding agents

---

## Limitations

- **Rate limits** — Free tier allows ~50 queries/day per Google account (use multiple accounts to increase limits)
- **No session persistence** — Each query is independent (no "previous answer" context)
- **Manual notebook creation** — You must create notebooks and upload docs via [notebooklm.google.com](https://notebooklm.google.com)

## License

MIT

---

<div align="center">

**nblm** — Source-grounded answers from your documents, directly in your coding agent.

[Report Issue](https://github.com/magicseek/nblm/issues) · [View on GitHub](https://github.com/magicseek/nblm)

</div>

### README.zh-CN.md

<div align="center">

[English](README.md) | **中文**

# nblm

### AI 编程助手通往 NotebookLM 的桥梁

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-purple.svg)](https://github.com/vercel-labs/add-skill)
[![License](https://img.shields.io/github/license/magicseek/nblm)](LICENSE)

<br/>

🧠 **零幻觉** — 答案完全基于你的文档
<br/>
⚡ **零切换** — 在编辑器中提问、上传、生成播客和幻灯片
<br/>
🔌 **无限来源** — 今天是 Z-Library，明天是 arXiv / Notion / Confluence

<br/>

<sub>支持 **Claude Code** · **Cursor** · **Windsurf** · **Codex** · 以及任何兼容 [Agent Skills](https://github.com/vercel-labs/add-skill) 的 AI 助手</sub>

<br/>

[安装](#安装) · [快速开始](#快速开始) · [命令](#命令) · [架构](#架构)

</div>

---

## 安装

### 推荐：使用 add-skill CLI

```bash
npx add-skill magicseek/nblm
```

适用于任何支持的 AI 助手。为特定助手安装：

```bash
# 仅 Claude Code
npx add-skill magicseek/nblm -a claude-code

# 全局安装（跨项目可用）
npx add-skill magicseek/nblm --global

# 多个助手
npx add-skill magicseek/nblm -a claude-code -a cursor -a opencode
```

### 备选：平台特定初始化

如果 `add-skill` 创建的符号链接在你的环境中无法正常工作（如 Cursor、Windows），可以直接生成平台特定文件：

**macOS / Linux:**
```bash
# 克隆仓库
git clone https://github.com/magicseek/nblm ~/.nblm

# 为你的 AI 助手初始化（在项目目录中运行）
python ~/.nblm/scripts/run.py init --ai cursor       # Cursor
python ~/.nblm/scripts/run.py init --ai claude       # Claude Code
python ~/.nblm/scripts/run.py init --ai codex        # Codex CLI
python ~/.nblm/scripts/run.py init --ai antigravity  # Antigravity
python ~/.nblm/scripts/run.py init --ai windsurf     # Windsurf
python ~/.nblm/scripts/run.py init --ai copilot      # GitHub Copilot
python ~/.nblm/scripts/run.py init --ai all          # 所有平台

# 列出可用平台
python ~/.nblm/scripts/run.py init --list
```

**Windows (PowerShell):**
```powershell
# 克隆仓库
git clone https://github.com/magicseek/nblm $env:USERPROFILE\.nblm

# 为你的 AI 助手初始化（在项目目录中运行）
python $env:USERPROFILE\.nblm\scripts\run.py init --ai cursor       # Cursor
python $env:USERPROFILE\.nblm\scripts\run.py init --ai claude       # Claude Code
python $env:USERPROFILE\.nblm\scripts\run.py init --ai codex        # Codex CLI
python $env:USERPROFILE\.nblm\scripts\run.py init --ai antigravity  # Antigravity
python $env:USERPROFILE\.nblm\scripts\run.py init --ai windsurf     # Windsurf
python $env:USERPROFILE\.nblm\scripts\run.py init --ai copilot      # GitHub Copilot
python $env:USERPROFILE\.nblm\scripts\run.py init --ai all          # 所有平台

# 列出可用平台
python $env:USERPROFILE\.nblm\scripts\run.py init --list
```

这会在你的项目目录中生成相应的技能/命令文件（如 `.cursor/commands/nblm.md`）。

### 首次运行

首次使用时，nblm 会自动：
- 创建隔离的 Python 环境（`.venv`）
- 安装 Python 和 Node.js 依赖
- 按需启动 agent-browser 守护进程

无需手动设置。如果缺少 Playwright 浏览器，在技能文件夹中运行 `npm run install-browsers`。

---

## 快速开始

### 1. Google 认证（仅需一次）

```
/nblm login
```

浏览器窗口将打开进行 Google 登录。只需执行一次。

### 2. 添加笔记本到库

前往 [notebooklm.google.com](https://notebooklm.google.com) → 创建笔记本 → 上传文档 → 设置"任何有链接的人"可访问

```
/nblm add <笔记本-url-或-id>
```

nblm 会自动查询笔记本以发现其内容和元数据。

### 3. 提问

```
/nblm ask "文档中关于认证的说明是什么？"
```

答案基于来源，带有上传文档的引用。

### 4. 管理笔记本

```
/nblm local          # 列出库中的笔记本
/nblm remote         # 列出 NotebookLM API 中的所有笔记本
/nblm status         # 显示认证和库状态
```

### 5. 上传来源

```
/nblm upload ./document.pdf           # 本地文件
/nblm upload-url https://example.com  # 网页 URL
/nblm upload-zlib <z-library-url>     # Z-Library 图书
```

---

## 命令

<details>
<summary><strong>📚 笔记本管理</strong></summary>

| 命令 | 说明 |
|------|------|
| `/nblm login` | Google 认证 |
| `/nblm status` | 显示认证和库状态 |
| `/nblm local` | 列出本地库中的笔记本 |
| `/nblm remote` | 列出 NotebookLM API 中的所有笔记本 |
| `/nblm create <名称>` | 创建新笔记本 |
| `/nblm delete [--id ID]` | 删除笔记本 |
| `/nblm rename <名称> [--id ID]` | 重命名笔记本 |
| `/nblm summary [--id ID]` | 获取 AI 生成的摘要 |
| `/nblm describe [--id ID]` | 获取描述和建议主题 |
| `/nblm add <url-或-id>` | 添加笔记本到本地库 |
| `/nblm activate <id>` | 设置活动笔记本 |

</details>

<details>
<summary><strong>📄 来源管理</strong></summary>

| 命令 | 说明 |
|------|------|
| `/nblm sources [--id ID]` | 列出笔记本中的来源 |
| `/nblm upload <文件>` | 上传本地文件（PDF、TXT、MD、DOCX） |
| `/nblm upload-zlib <url>` | 从 Z-Library 下载并上传 |
| `/nblm upload-url <url>` | 添加 URL 作为来源 |
| `/nblm upload-youtube <url>` | 添加 YouTube 视频作为来源 |
| `/nblm upload-text <标题> [--content TEXT]` | 添加文本作为来源 |
| `/nblm source-text <source-id>` | 获取完整索引文本 |
| `/nblm source-guide <source-id>` | 获取 AI 摘要和关键词 |
| `/nblm source-rename <source-id> <名称>` | 重命名来源 |
| `/nblm source-refresh <source-id>` | 重新获取 URL 内容 |
| `/nblm source-delete <source-id>` | 删除来源 |

</details>

<details>
<summary><strong>💬 聊天与查询</strong></summary>

| 命令 | 说明 |
|------|------|
| `/nblm ask <问题>` | 查询 NotebookLM |

</details>

<details>
<summary><strong>🎙️ 媒体生成</strong></summary>

| 命令 | 说明 |
|------|------|
| `/nblm podcast [--instructions TEXT]` | 生成音频播客（深度对话） |
| `/nblm podcast-status <task-id>` | 检查播客生成状态 |
| `/nblm podcast-download [输出路径]` | 下载最新播客 |
| `/nblm briefing [--instructions TEXT]` | 生成简短音频摘要 |
| `/nblm debate [--instructions TEXT]` | 生成辩论式音频 |
| `/nblm slides [--instructions TEXT]` | 生成幻灯片 |
| `/nblm slides-download [输出路径]` | 下载幻灯片 PDF |
| `/nblm infographic [--instructions TEXT]` | 生成信息图 |
| `/nblm infographic-download [输出路径]` | 下载信息图 |
| `/nblm media-list [--type TYPE]` | 列出生成的媒体 |
| `/nblm media-delete <id>` | 删除生成的媒体项 |

**媒体生成选项：**

| 选项 | 值 |
|------|-----|
| `--length` | `SHORT`、`DEFAULT`、`LONG` |
| `--instructions` | 内容的自定义指令 |
| `--wait` | 等待生成完成 |
| `--output` | 下载路径（需配合 `--wait`） |

</details>

---

## 架构

nblm 采用混合方式，优先使用 API 操作，浏览器自动化作为后备：

```
┌─────────────────────────────────────────────────────────────┐
│                       你的 AI 助手                           │
│              (Claude Code / Cursor / OpenCode)              │
└─────────────────────┬───────────────────────────────────────┘
                      │ /nblm 命令
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                         nblm                                │
├─────────────────────┬───────────────────────────────────────┤
│   notebooklm-py     │         agent-browser                 │
│   (API 操作)        │      (浏览器自动化)                    │
│                     │                                       │
│ • 创建笔记本        │ • Google 认证                          │
│ • 添加来源          │ • 文件上传（后备）                      │
│ • 聊天查询          │ • Z-Library 下载                       │
│ • 生成媒体          │ • 未来非 API 来源                      │
└─────────────────────┴───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   Google NotebookLM                         │
│            (Gemini 驱动的文档问答)                           │
└─────────────────────────────────────────────────────────────┘
```

**核心组件：**

| 组件 | 作用 |
|------|------|
| **[notebooklm-py](https://github.com/teng-lin/notebooklm-py)** | NotebookLM API 操作的异步 Python 客户端 |
| **[agent-browser](https://github.com/vercel-labs/agent-browser)** | 用于认证和非 API 来源的无头浏览器守护进程 |
| **scripts/run.py** | 自动管理虚拟环境和依赖的入口点 |

**数据存储**（在 `data/` 目录）：
- `library.json` — 你的笔记本元数据
- `auth/google.json` — Google 认证状态
- `auth/zlibrary.json` — Z-Library 认证状态

---

## 故障排除

| 问题 | 解决方案 |
|------|----------|
| 找不到技能 | 验证安装：`ls ~/.claude/skills/nblm/` |
| `ModuleNotFoundError` | 始终使用 `/nblm` 命令 — 它们会自动管理环境 |
| 认证失败 | 使用可见浏览器运行 `/nblm login` |
| `DAEMON_UNAVAILABLE` | 确保已安装 Node.js，然后在技能文件夹中运行 `npm install` |
| 速率限制（50/天） | 等待 24 小时或使用其他 Google 账号 |
| 浏览器崩溃 | 运行 `python scripts/run.py cleanup_manager.py --preserve-library` |

更多详情，请查看 [references/troubleshooting.md](references/troubleshooting.md)。

---

## 致谢

nblm 基于这些优秀项目构建：

- **[notebooklm-skill](https://github.com/PleasePrompto/notebooklm-skill)** by PleasePrompto — 原始的 Claude Code NotebookLM 集成技能，使用浏览器自动化
- **[zlibrary-to-notebooklm](https://github.com/zstmfhy/zlibrary-to-notebooklm)** by zstmfhy — Z-Library 到 NotebookLM 管道
- **[notebooklm-py](https://github.com/teng-lin/notebooklm-py)** by teng-lin — NotebookLM 异步 Python API 客户端

其他依赖：
- **[agent-browser](https://github.com/vercel-labs/agent-browser)** — AI 助手的无头浏览器守护进程
- **[add-skill](https://github.com/vercel-labs/add-skill)** — AI 编程助手的通用技能安装器

---

## 限制

- **速率限制** — 免费层每个 Google 账号每天约 50 次查询
- **无会话持久化** — 每次查询独立（无"上一个答案"上下文）
- **手动创建笔记本** — 需要通过 [notebooklm.google.com](https://notebooklm.google.com) 创建笔记本和上传文档

## 许可证

MIT

---

<div align="center">

**nblm** — 从你的文档获取基于来源的答案，直接在你的编程助手中使用。

[报告问题](https://github.com/magicseek/nblm/issues) · [在 GitHub 上查看](https://github.com/magicseek/nblm)

</div>

### references/api_reference.md

# nblm API Reference

Complete API documentation for all NotebookLM skill modules.

## Important: Always Use run.py Wrapper

**All commands must use the `run.py` wrapper to ensure proper environment:**

```bash
# ✅ CORRECT:
python scripts/run.py [script_name].py [arguments]

# ❌ WRONG:
python scripts/[script_name].py [arguments]  # Will fail without venv!
```

## Core Scripts

### ask_question.py
Query NotebookLM with automated browser interaction.

```bash
# Basic usage
python scripts/run.py ask_question.py --question "Your question"

# With specific notebook
python scripts/run.py ask_question.py --question "..." --notebook-id notebook-id

# With direct URL
python scripts/run.py ask_question.py --question "..." --notebook-url "https://..."

# Show browser (debugging)
python scripts/run.py ask_question.py --question "..." --show-browser
```

**Parameters:**
- `--question` (required): Question to ask
- `--notebook-id`: Use notebook from library
- `--notebook-url`: Use URL directly
- `--show-browser`: Make browser visible

**Returns:** Answer text with follow-up prompt appended

### notebook_manager.py
Manage notebook library with CRUD operations.

```bash
# Smart Add (discover content first)
python scripts/run.py ask_question.py --question "What is the content of this notebook? What topics are covered? Provide a complete overview briefly and concisely" --notebook-url "[URL]"
# Then add with discovered info
python scripts/run.py notebook_manager.py add \
  --url "https://notebooklm.google.com/notebook/..." \
  --name "Name" \
  --description "Description" \
  --topics "topic1,topic2"

# Direct add (when you know the content)
python scripts/run.py notebook_manager.py add \
  --url "https://notebooklm.google.com/notebook/..." \
  --name "Name" \
  --description "What it contains" \
  --topics "topic1,topic2"

# List notebooks
python scripts/run.py notebook_manager.py list

# Search notebooks
python scripts/run.py notebook_manager.py search --query "keyword"

# Activate notebook
python scripts/run.py notebook_manager.py activate --id notebook-id

# Remove notebook
python scripts/run.py notebook_manager.py remove --id notebook-id

# Show statistics
python scripts/run.py notebook_manager.py stats
```

**Commands:**
- `add`: Add notebook (requires --url, --name, --topics)
- `list`: Show all notebooks
- `search`: Find notebooks by keyword
- `activate`: Set default notebook
- `remove`: Delete from library
- `stats`: Display library statistics

### auth_manager.py
Handle Google authentication and browser state.

```bash
# Setup (browser visible for login)
python scripts/run.py auth_manager.py setup

# Check status
python scripts/run.py auth_manager.py status

# Clear authentication
python scripts/run.py auth_manager.py clear

# Multi-account management
python scripts/run.py auth_manager.py accounts list
python scripts/run.py auth_manager.py accounts add
python scripts/run.py auth_manager.py accounts switch 1
```

**Commands:**
- `setup`: Initial authentication (browser MUST be visible)
- `status`: Check if authenticated
- `clear`: Remove all auth data
- `accounts`: Multi-account management (list, add, switch, remove)

Note: Expired credentials are automatically re-authenticated when running commands.

### cleanup_manager.py
Clean skill data with preservation options.

```bash
# Preview cleanup
python scripts/run.py cleanup_manager.py

# Execute cleanup
python scripts/run.py cleanup_manager.py --confirm

# Keep library
python scripts/run.py cleanup_manager.py --confirm --preserve-library

# Force without prompt
python scripts/run.py cleanup_manager.py --confirm --force
```

**Options:**
- `--confirm`: Actually perform cleanup
- `--preserve-library`: Keep notebook library
- `--force`: Skip confirmation prompt

### artifact_manager.py
Manage audio overviews, podcasts, and other generated artifacts.

```bash
# List all artifacts
python scripts/run.py artifact_manager.py list

# List only audio artifacts
python scripts/run.py artifact_manager.py list --type audio

# Get artifact details
python scripts/run.py artifact_manager.py get <artifact-id>

# Delete an artifact
python scripts/run.py artifact_manager.py delete <artifact-id>

# Generate audio podcast (async - returns immediately)
python scripts/run.py artifact_manager.py generate

# Generate with custom options
python scripts/run.py artifact_manager.py generate \
  --format DEEP_DIVE \
  --length DEFAULT \
  --instructions "Focus on the key findings"

# Generate and wait for completion
python scripts/run.py artifact_manager.py generate --wait

# Generate, wait, and download
python scripts/run.py artifact_manager.py generate --wait --output ./podcast.mp3

# Check generation status
python scripts/run.py artifact_manager.py status --task-id <task-id>

# Download latest audio
python scripts/run.py artifact_manager.py download ./output.mp3

# Download specific artifact
python scripts/run.py artifact_manager.py download ./output.mp3 --artifact-id <id>
```

**Commands:**
- `list`: List all artifacts (filter with `--type`)
- `get`: Get artifact details by ID
- `delete`: Delete an artifact
- `generate`: Generate audio podcast
- `status`: Check generation task status
- `download`: Download artifact to local file

**Generate Options:**
- `--format`: `DEEP_DIVE` (default), `BRIEF`, `CRITIQUE`, `DEBATE`
- `--length`: `SHORT`, `DEFAULT`, `LONG`
- `--instructions`: Custom instructions for the podcast
- `--wait`: Wait for generation to complete
- `--output`: Download path (requires `--wait`)
- `--timeout`: Timeout in seconds (default: 600)

### run.py
Script wrapper that handles environment setup.

```bash
# Usage
python scripts/run.py [script_name].py [arguments]

# Examples
python scripts/run.py auth_manager.py status
python scripts/run.py ask_question.py --question "..."
```

**Automatic actions:**
1. Creates `.venv` if missing
2. Installs dependencies
3. Activates environment
4. Executes target script

## Python API Usage

### Using subprocess with run.py

```python
import subprocess
import json

# Always use run.py wrapper
result = subprocess.run([
    "python", "scripts/run.py", "ask_question.py",
    "--question", "Your question",
    "--notebook-id", "notebook-id"
], capture_output=True, text=True)

answer = result.stdout
```

### Direct imports (after venv exists)

```python
# Only works if venv is already created and activated
from notebook_manager import NotebookLibrary
from auth_manager import AuthManager

library = NotebookLibrary()
notebooks = library.list_notebooks()

auth = AuthManager()
is_auth = auth.is_authenticated()
```

## Data Storage

Location: `~/.claude/skills/notebooklm/data/`

```
data/
├── library.json       # Notebook metadata
├── auth_info.json     # Auth status
└── agent_browser/     # Session metadata
    └── session_id
```

**Security:** Protected by `.gitignore`, never commit.

## Environment Variables

Optional `.env` file configuration is not required for normal usage.

## Error Handling

Common patterns:

```python
# Using run.py prevents most errors
result = subprocess.run([
    "python", "scripts/run.py", "ask_question.py",
    "--question", "Question"
], capture_output=True, text=True)

if result.returncode != 0:
    error = result.stderr
    if "rate limit" in error.lower():
        # Wait or switch accounts
        pass
    elif "not authenticated" in error.lower():
        # Run auth setup
        subprocess.run(["python", "scripts/run.py", "auth_manager.py", "setup"])
```

## Rate Limits

Free Google accounts: 50 queries/day

Solutions:
1. Wait for reset (midnight PST)
2. Switch accounts with `accounts switch`
3. Use multiple Google accounts

## Advanced Patterns

### Parallel Queries

```python
import concurrent.futures
import subprocess

def query(question, notebook_id):
    result = subprocess.run([
        "python", "scripts/run.py", "ask_question.py",
        "--question", question,
        "--notebook-id", notebook_id
    ], capture_output=True, text=True)
    return result.stdout

# Run multiple queries simultaneously
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
    futures = [
        executor.submit(query, q, nb)
        for q, nb in zip(questions, notebooks)
    ]
    results = [f.result() for f in futures]
```

### Batch Processing

```python
def batch_research(questions, notebook_id):
    results = []
    for question in questions:
        result = subprocess.run([
            "python", "scripts/run.py", "ask_question.py",
            "--question", question,
            "--notebook-id", notebook_id
        ], capture_output=True, text=True)
        results.append(result.stdout)
        time.sleep(2)  # Avoid rate limits
    return results
```

## Module Classes

### NotebookLibrary
- `add_notebook(url, name, topics)`
- `list_notebooks()`
- `search_notebooks(query)`
- `get_notebook(notebook_id)`
- `activate_notebook(notebook_id)`
- `remove_notebook(notebook_id)`

### AuthManager
- `is_authenticated()`
- `setup_auth(headless=False)`
- `get_auth_info()`
- `clear_auth()`
- `validate_auth()`

### BrowserSession (internal)
- Handles browser automation
- Manages stealth behavior
- Not intended for direct use

## Best Practices

1. **Always use run.py** - Ensures environment
2. **Check auth first** - Before operations
3. **Handle rate limits** - Implement retries
4. **Include context** - Questions are independent
5. **Clean sessions** - Use cleanup_manager

### references/troubleshooting.md

# nblm Troubleshooting Guide

## Quick Fix Table

| Error | Solution |
|-------|----------|
| ModuleNotFoundError | Use `python scripts/run.py [script].py` |
| Authentication failed | Browser must be visible for setup |
| Browser crash | `python scripts/run.py cleanup_manager.py --preserve-library` |
| Rate limit hit | Wait 1 hour or switch accounts |
| Notebook not found | `python scripts/run.py notebook_manager.py list` |
| Script not working | Always use run.py wrapper |

## Critical: Always Use run.py

Most issues are solved by using the run.py wrapper:

```bash
# ✅ CORRECT - Always:
python scripts/run.py auth_manager.py status
python scripts/run.py ask_question.py --question "..."

# ❌ WRONG - Never:
python scripts/auth_manager.py status  # ModuleNotFoundError!
```

## Common Issues and Solutions

### Authentication Issues

#### Not authenticated error
```
Error: Not authenticated. Please run auth setup first.
```

**Solution:**
```bash
# Check status
python scripts/run.py auth_manager.py status

# Setup authentication (browser MUST be visible!)
python scripts/run.py auth_manager.py setup
# User must manually log in to Google
# Note: Expired auth will automatically trigger re-authentication
```

#### Authentication expires frequently
**Solution:**
```bash
# Clear old authentication
python scripts/run.py cleanup_manager.py --preserve-library

# Fresh authentication setup
python scripts/run.py auth_manager.py setup --timeout 15

# Use persistent browser profile
export PERSIST_AUTH=true
```

#### Google blocks automated login
**Solution:**
1. Use dedicated Google account for automation
2. Enable "Less secure app access" if available
3. ALWAYS use visible browser:
```bash
python scripts/run.py auth_manager.py setup
# Browser MUST be visible - user logs in manually
# NO headless parameter exists - use --show-browser for debugging
```

### Browser Issues

#### Browser crashes or hangs
```
TimeoutError: Waiting for selector failed
```

**Solution:**
```bash
# Kill hanging processes
pkill -f chromium
pkill -f agent-browser

# Clean browser state
python scripts/run.py cleanup_manager.py --confirm --preserve-library

# Re-setup authentication (will auto-reauth if needed)
python scripts/run.py auth_manager.py setup
```

#### Daemon socket stuck
**Solution:**
```bash
pkill -f daemon.js
python - <<'PY'
import tempfile, glob, os
for path in glob.glob(os.path.join(tempfile.gettempdir(), "agent-browser-*.sock")):
    try:
        os.remove(path)
    except OSError:
        pass
PY
```

#### Browser not found error
**Solution:**
```bash
# Install browsers via Playwright
python scripts/run.py auth_manager.py status
# run.py will install Node deps automatically

# Or manual install if needed
cd ~/.claude/skills/notebooklm
source .venv/bin/activate
npm install
npm run install-browsers
```

### Rate Limiting

#### Rate limit exceeded (50 queries/day)
**Solutions:**

**Option 1: Wait**
```bash
# Check when limit resets (usually midnight PST)
date -d "tomorrow 00:00 PST"
```

**Option 2: Switch accounts**
```bash
# Clear current auth
python scripts/run.py auth_manager.py clear

# Login with different account
python scripts/run.py auth_manager.py setup
```

**Option 3: Rotate accounts**
```python
# Use multiple accounts
accounts = [1, 2]  # Account indices
for account_index in accounts:
    # Switch account on rate limit
    subprocess.run(["python", "scripts/run.py", "auth_manager.py", "accounts", "switch", str(account_index)])
```

### Notebook Access Issues

#### Notebook not found
**Solution:**
```bash
# List all notebooks
python scripts/run.py notebook_manager.py list

# Search for notebook
python scripts/run.py notebook_manager.py search --query "keyword"

# Add notebook if missing
python scripts/run.py notebook_manager.py add \
  --url "https://notebooklm.google.com/..." \
  --name "Name" \
  --topics "topics"
```

#### Access denied to notebook
**Solution:**
1. Check if notebook is still shared publicly
2. Re-add notebook with updated URL
3. Verify correct Google account is used

#### Wrong notebook being used
**Solution:**
```bash
# Check active notebook
python scripts/run.py notebook_manager.py list | grep "active"

# Activate correct notebook
python scripts/run.py notebook_manager.py activate --id correct-id
```

### Virtual Environment Issues

#### ModuleNotFoundError
```
ModuleNotFoundError: No module named '...'
```

**Solution:**
```bash
# ALWAYS use run.py - it handles venv automatically!
python scripts/run.py [any_script].py

# run.py will:
# 1. Create .venv if missing
# 2. Install dependencies
# 3. Run the script
```

#### Wrong Python version
**Solution:**
```bash
# Check Python version (needs 3.8+)
python --version

# If wrong version, specify correct Python
python3.8 scripts/run.py auth_manager.py status
```

### Network Issues

#### Connection timeouts
**Solution:**
```bash
# Increase timeout
export TIMEOUT_SECONDS=60

# Check connectivity
ping notebooklm.google.com

# Use proxy if needed
export HTTP_PROXY=http://proxy:port
export HTTPS_PROXY=http://proxy:port
```

### Data Issues

#### Corrupted notebook library
```
JSON decode error when listing notebooks
```

**Solution:**
```bash
# Backup current library
cp ~/.claude/skills/notebooklm/data/library.json library.backup.json

# Reset library
rm ~/.claude/skills/notebooklm/data/library.json

# Re-add notebooks
python scripts/run.py notebook_manager.py add --url ... --name ...
```

#### Disk space full
**Solution:**
```bash
# Check disk usage
df -h ~/.claude/skills/notebooklm/data/

# Clean up
python scripts/run.py cleanup_manager.py --confirm --preserve-library
```

## Debugging Techniques

### Enable verbose logging
```bash
export DEBUG=true
export LOG_LEVEL=DEBUG
python scripts/run.py ask_question.py --question "Test" --show-browser
```

### Test individual components
```bash
# Test authentication
python scripts/run.py auth_manager.py status

# Test notebook access
python scripts/run.py notebook_manager.py list

# Test browser launch
python scripts/run.py ask_question.py --question "test" --show-browser
```

### Save screenshots on error
Use agent-browser directly:
```bash
agent-browser screenshot --full error.png
```

## Recovery Procedures

### Complete reset
```bash
#!/bin/bash
# Kill processes
pkill -f chromium

# Backup library if exists
if [ -f ~/.claude/skills/notebooklm/data/library.json ]; then
    cp ~/.claude/skills/notebooklm/data/library.json ~/library.backup.json
fi

# Clean everything
cd ~/.claude/skills/notebooklm
python scripts/run.py cleanup_manager.py --confirm --force

# Remove venv
rm -rf .venv

# Reinstall (run.py will handle this)
python scripts/run.py auth_manager.py setup

# Restore library if backup exists
if [ -f ~/library.backup.json ]; then
    mkdir -p ~/.claude/skills/notebooklm/data/
    cp ~/library.backup.json ~/.claude/skills/notebooklm/data/library.json
fi
```

### Partial recovery (keep data)
```bash
# Keep auth and library, fix execution
cd ~/.claude/skills/notebooklm
rm -rf .venv

# run.py will recreate venv automatically
python scripts/run.py auth_manager.py status
```

## Error Messages Reference

### Authentication Errors
| Error | Cause | Solution |
|-------|-------|----------|
| Not authenticated | No valid auth | `run.py auth_manager.py setup` |
| Authentication expired | Session old | Auto-reauth triggered on next command |
| Invalid credentials | Wrong account | Check Google account |
| 2FA required | Security challenge | Complete in visible browser |

### Browser Errors
| Error | Cause | Solution |
|-------|-------|----------|
| Browser not found | Chromium missing | Use run.py (auto-installs) |
| Connection refused | Browser crashed | Kill processes, restart |
| Timeout waiting | Page slow | Increase timeout |
| Context closed | Browser terminated | Check logs for crashes |

### Notebook Errors
| Error | Cause | Solution |
|-------|-------|----------|
| Notebook not found | Invalid ID | `run.py notebook_manager.py list` |
| Access denied | Not shared | Re-share in NotebookLM |
| Invalid URL | Wrong format | Use full NotebookLM URL |
| No active notebook | None selected | `run.py notebook_manager.py activate` |

## Prevention Tips

1. **Always use run.py** - Prevents 90% of issues
2. **Regular maintenance** - Clear browser state weekly
3. **Monitor queries** - Track daily count to avoid limits
4. **Backup library** - Export notebook list regularly
5. **Use dedicated account** - Separate Google account for automation

## Getting Help

### Diagnostic information to collect
```bash
# System info
python --version
cd ~/.claude/skills/notebooklm
ls -la

# Skill status
python scripts/run.py auth_manager.py status
python scripts/run.py notebook_manager.py list | head -5

# Check data directory
ls -la ~/.claude/skills/notebooklm/data/
```

### Common questions

**Q: Why doesn't this work in Claude web UI?**
A: Web UI has no network access. Use local Claude Code.

**Q: Can I use multiple Google accounts?**
A: Yes, use `run.py auth_manager.py accounts add` to add accounts and `accounts switch` to switch.

**Q: How to increase rate limit?**
A: Use multiple accounts or upgrade to Google Workspace.

**Q: Is this safe for my Google account?**
A: Use dedicated account for automation. Only accesses NotebookLM.

### references/usage_patterns.md

# nblm Usage Patterns

Advanced patterns for using the NotebookLM skill effectively.

## Critical: Always Use run.py

**Every command must use the run.py wrapper:**
```bash
# ✅ CORRECT:
python scripts/run.py auth_manager.py status
python scripts/run.py ask_question.py --question "..."

# ❌ WRONG:
python scripts/auth_manager.py status  # Will fail!
```

## Pattern 1: Initial Setup

```bash
# 1. Check authentication (using run.py!)
python scripts/run.py auth_manager.py status

# 2. If not authenticated, setup (Browser MUST be visible!)
python scripts/run.py auth_manager.py setup
# Tell user: "Please log in to Google in the browser window"

# 3. Add first notebook - ASK USER FOR DETAILS FIRST!
# Ask: "What does this notebook contain?"
# Ask: "What topics should I tag it with?"
python scripts/run.py notebook_manager.py add \
  --url "https://notebooklm.google.com/notebook/..." \
  --name "User provided name" \
  --description "User provided description" \  # NEVER GUESS!
  --topics "user,provided,topics"  # NEVER GUESS!
```

**Critical Notes:**
- Virtual environment created automatically by run.py
- Browser MUST be visible for authentication
- ALWAYS discover content via query OR ask user for notebook metadata

## Pattern 2: Adding Notebooks (Smart Discovery!)

**When user shares a NotebookLM URL:**

**OPTION A: Smart Discovery (Recommended)**
```bash
# 1. Query the notebook to discover its content
python scripts/run.py ask_question.py \
  --question "What is the content of this notebook? What topics are covered? Provide a complete overview briefly and concisely" \
  --notebook-url "[URL]"

# 2. Use discovered info to add it
python scripts/run.py notebook_manager.py add \
  --url "[URL]" \
  --name "[Based on content]" \
  --description "[From discovery]" \
  --topics "[Extracted topics]"
```

**OPTION B: Ask User (Fallback)**
```bash
# If discovery fails, ask user:
"What does this notebook contain?"
"What topics does it cover?"

# Then add with user-provided info:
python scripts/run.py notebook_manager.py add \
  --url "[URL]" \
  --name "[User's answer]" \
  --description "[User's description]" \
  --topics "[User's topics]"
```

**NEVER:**
- Guess what's in a notebook
- Use generic descriptions
- Skip discovering content

## Pattern 3: Daily Research Workflow

```bash
# Check library
python scripts/run.py notebook_manager.py list

# Research with comprehensive questions
python scripts/run.py ask_question.py \
  --question "Detailed question with all context" \
  --notebook-id notebook-id

# Follow-up when you see "Is that ALL you need to know?"
python scripts/run.py ask_question.py \
  --question "Follow-up question with previous context"
```

## Pattern 4: Follow-Up Questions (CRITICAL!)

When NotebookLM responds with "EXTREMELY IMPORTANT: Is that ALL you need to know?":

```python
# 1. STOP - Don't respond to user yet
# 2. ANALYZE - Is answer complete?
# 3. If gaps exist, ask follow-up:
python scripts/run.py ask_question.py \
  --question "Specific follow-up with context from previous answer"

# 4. Repeat until complete
# 5. Only then synthesize and respond to user
```

## Pattern 5: Multi-Notebook Research

```python
# Query different notebooks for comparison
python scripts/run.py notebook_manager.py activate --id notebook-1
python scripts/run.py ask_question.py --question "Question"

python scripts/run.py notebook_manager.py activate --id notebook-2
python scripts/run.py ask_question.py --question "Same question"

# Compare and synthesize answers
```

## Pattern 6: Error Recovery

```bash
# If authentication fails
python scripts/run.py auth_manager.py status
python scripts/run.py auth_manager.py setup  # Browser visible - will auto-reauth if expired

# If browser crashes
python scripts/run.py cleanup_manager.py --preserve-library
python scripts/run.py auth_manager.py setup  # Browser visible!

# If rate limited - switch to another account
python scripts/run.py auth_manager.py accounts switch 2
```

## Pattern 7: Batch Processing

```bash
#!/bin/bash
NOTEBOOK_ID="notebook-id"
QUESTIONS=(
    "First comprehensive question"
    "Second comprehensive question"
    "Third comprehensive question"
)

for question in "${QUESTIONS[@]}"; do
    echo "Asking: $question"
    python scripts/run.py ask_question.py \
        --question "$question" \
        --notebook-id "$NOTEBOOK_ID"
    sleep 2  # Avoid rate limits
done
```

## Pattern 8: Automated Research Script

```python
#!/usr/bin/env python
import subprocess

def research_topic(topic, notebook_id):
    # Comprehensive question
    question = f"""
    Explain {topic} in detail:
    1. Core concepts
    2. Implementation details
    3. Best practices
    4. Common pitfalls
    5. Examples
    """

    result = subprocess.run([
        "python", "scripts/run.py", "ask_question.py",
        "--question", question,
        "--notebook-id", notebook_id
    ], capture_output=True, text=True)

    return result.stdout
```

## Pattern 9: Notebook Organization

```python
# Organize by domain - with proper metadata
# ALWAYS ask user for descriptions!

# Backend notebooks
add_notebook("Backend API", "Complete API documentation", "api,rest,backend")
add_notebook("Database", "Schema and queries", "database,sql,backend")

# Frontend notebooks
add_notebook("React Docs", "React framework documentation", "react,frontend")
add_notebook("CSS Framework", "Styling documentation", "css,styling,frontend")

# Search by domain
python scripts/run.py notebook_manager.py search --query "backend"
python scripts/run.py notebook_manager.py search --query "frontend"
```

## Pattern 10: Integration with Development

```python
# Query documentation during development
def check_api_usage(api_endpoint):
    result = subprocess.run([
        "python", "scripts/run.py", "ask_question.py",
        "--question", f"Parameters and response format for {api_endpoint}",
        "--notebook-id", "api-docs"
    ], capture_output=True, text=True)

    # If follow-up needed
    if "Is that ALL you need" in result.stdout:
        # Ask for examples
        follow_up = subprocess.run([
            "python", "scripts/run.py", "ask_question.py",
            "--question", f"Show code examples for {api_endpoint}",
            "--notebook-id", "api-docs"
        ], capture_output=True, text=True)

    return combine_answers(result.stdout, follow_up.stdout)
```

## Best Practices

### 1. Question Formulation
- Be specific and comprehensive
- Include all context in each question
- Request structured responses
- Ask for examples when needed

### 2. Notebook Management
- **ALWAYS ask user for metadata**
- Use descriptive names
- Add comprehensive topics
- Keep URLs current

### 3. Performance
- Batch related questions
- Use parallel processing for different notebooks
- Monitor rate limits (50/day)
- Switch accounts if needed

### 4. Error Handling
- Always use run.py to prevent venv issues
- Check auth before operations
- Implement retry logic
- Have fallback notebooks ready

### 5. Security
- Use dedicated Google account
- Never commit data/ directory
- Regularly refresh auth
- Track all access

## Common Workflows for Claude

### Workflow 1: User Sends NotebookLM URL

```python
# 1. Detect URL in message
if "notebooklm.google.com" in user_message:
    url = extract_url(user_message)

    # 2. Check if in library
    notebooks = run("notebook_manager.py list")

    if url not in notebooks:
        # 3. ASK USER FOR METADATA (CRITICAL!)
        name = ask_user("What should I call this notebook?")
        description = ask_user("What does this notebook contain?")
        topics = ask_user("What topics does it cover?")

        # 4. Add with user-provided info
        run(f"notebook_manager.py add --url {url} --name '{name}' --description '{description}' --topics '{topics}'")

    # 5. Use the notebook
    answer = run(f"ask_question.py --question '{user_question}'")
```

### Workflow 2: Research Task

```python
# 1. Understand task
task = "Implement feature X"

# 2. Formulate comprehensive questions
questions = [
    "Complete implementation guide for X",
    "Error handling for X",
    "Performance considerations for X"
]

# 3. Query with follow-ups
for q in questions:
    answer = run(f"ask_question.py --question '{q}'")

    # Check if follow-up needed
    if "Is that ALL you need" in answer:
        # Ask more specific question
        follow_up = run(f"ask_question.py --question 'Specific detail about {q}'")

# 4. Synthesize and implement
```

## Tips and Tricks

1. **Always use run.py** - Prevents all venv issues
2. **Ask for metadata** - Never guess notebook contents
3. **Use verbose questions** - Include all context
4. **Follow up automatically** - When you see the prompt
5. **Monitor rate limits** - 50 queries per day
6. **Batch operations** - Group related queries
7. **Export important answers** - Save locally
8. **Version control notebooks** - Track changes
9. **Test auth regularly** - Before important tasks
10. **Document everything** - Keep notes on notebooks

## Quick Reference

```bash
# Always use run.py!
python scripts/run.py [script].py [args]

# Common operations
run.py auth_manager.py status          # Check auth
run.py auth_manager.py setup           # Login (browser visible!)
run.py notebook_manager.py list        # List notebooks
run.py notebook_manager.py add ...     # Add (ask user for metadata!)
run.py ask_question.py --question ...  # Query
run.py cleanup_manager.py ...          # Clean up
```

**Remember:** When in doubt, use run.py and ask the user for notebook details!


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "magicseek",
  "slug": "nblm",
  "displayName": "NotebookLM Skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771685899941,
    "commit": "https://github.com/openclaw/skills/commit/89eab652e08a2e3e63f06a970d66212664736709"
  },
  "history": []
}
```

### requirements.txt

```text
# nblm Dependencies
# Browser automation now handled by agent-browser (Node.js)

# Environment management
python-dotenv==1.0.0

# Z-Library conversion
ebooklib>=0.18
beautifulsoup4>=4.12.0
lxml>=4.9.0

# PDF text extraction fallback
pypdf>=4.0.0

# NotebookLM API client
notebooklm-py>=0.1.0

# Patchright for Google auth (anti-detection Playwright fork)
patchright>=1.50.0
```

### scripts/__init__.py

```python
#!/usr/bin/env python3
"""
nblm Scripts Package
Provides automatic environment management for all scripts
"""

import os
import sys
import subprocess
from pathlib import Path


def ensure_venv_and_run():
    """
    Ensure virtual environment exists and run the requested script.
    This is called when any script is imported or run directly.
    """
    # Only do this if we're not already in the skill's venv
    skill_dir = Path(__file__).parent.parent
    venv_dir = skill_dir / ".venv"

    # Check if we're in a venv
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )

    # Check if it's OUR venv
    if in_venv:
        venv_path = Path(sys.prefix)
        if venv_path == venv_dir:
            # We're already in the correct venv
            return

    # We need to set up or switch to our venv
    if not venv_dir.exists():
        print("🔧 First-time setup detected...")
        print("   Creating isolated environment for NotebookLM skill...")
        print("   This ensures clean dependency management...")

        # Create venv
        import venv
        venv.create(venv_dir, with_pip=True)

        # Install requirements
        requirements_file = skill_dir / "requirements.txt"
        if requirements_file.exists():
            if os.name == 'nt':  # Windows
                pip_exe = venv_dir / "Scripts" / "pip.exe"
            else:
                pip_exe = venv_dir / "bin" / "pip"

            print("   Installing dependencies in isolated environment...")
            subprocess.run(
                [str(pip_exe), "install", "-q", "-r", str(requirements_file)],
                check=True
            )

            # Install Node.js dependencies if present
            package_json = skill_dir / "package.json"
            if package_json.exists():
                print("   Installing Node.js dependencies...")
                subprocess.run(
                    ["npm", "install"],
                    check=True,
                    capture_output=True,
                    cwd=str(skill_dir)
                )
                subprocess.run(
                    ["npm", "run", "install-browsers"],
                    check=True,
                    capture_output=True,
                    cwd=str(skill_dir)
                )

        print("✅ Environment ready! All dependencies isolated in .venv/")

    # If we're here and not in the venv, we should recommend using the venv
    if not in_venv:
        print("\n⚠️  Running outside virtual environment")
        print("   Recommended: Use scripts/run.py to ensure clean execution")
        print("   Or activate: source .venv/bin/activate")


# Check environment when module is imported
ensure_venv_and_run()
```

### scripts/account_manager.py

```python
#!/usr/bin/env python3
"""
Multi-Account Manager for nblm
Handles multiple Google account credentials with index-based switching.
"""

import json
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional, Dict, Any

from config import (
    GOOGLE_AUTH_DIR,
    GOOGLE_AUTH_INDEX,
    GOOGLE_AUTH_FILE,
    AUTH_DIR,
    LIBRARY_FILE,
)


@dataclass
class AccountInfo:
    """Information about a stored Google account."""
    index: int
    email: str
    file_path: Path
    added_at: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "index": self.index,
            "email": self.email,
            "file": self.file_path.name,
            "added_at": self.added_at,
        }


class AccountManager:
    """Manages multiple Google account credentials."""

    def __init__(self):
        """Initialize AccountManager and run migration if needed."""
        self._ensure_directories()
        self._migrate_if_needed()

    def _ensure_directories(self) -> None:
        """Create necessary directories."""
        GOOGLE_AUTH_DIR.mkdir(parents=True, exist_ok=True)

    def _load_index(self) -> Dict[str, Any]:
        """Load the account index file."""
        if not GOOGLE_AUTH_INDEX.exists():
            return {"version": 2, "active_account": None, "accounts": []}
        try:
            return json.loads(GOOGLE_AUTH_INDEX.read_text())
        except (json.JSONDecodeError, IOError):
            return {"version": 2, "active_account": None, "accounts": []}

    def _save_index(self, data: Dict[str, Any]) -> None:
        """Save the account index file."""
        data["updated_at"] = datetime.now(timezone.utc).isoformat()
        GOOGLE_AUTH_INDEX.write_text(json.dumps(data, indent=2))

    @staticmethod
    def _sanitize_email_for_filename(email: str) -> str:
        """Convert email to filesystem-safe filename component.

        Example: user@gmail.com -> user-gmail-com
        """
        # Remove @ and replace . with -
        sanitized = email.replace("@", "-").replace(".", "-")
        # Remove any other unsafe characters
        sanitized = re.sub(r"[^a-zA-Z0-9-]", "", sanitized)
        return sanitized.lower()

    def _get_account_file_path(self, index: int, email: str) -> Path:
        """Generate the credential file path for an account."""
        sanitized = self._sanitize_email_for_filename(email)
        return GOOGLE_AUTH_DIR / f"{index}-{sanitized}.json"

    def _get_next_index(self) -> int:
        """Get the next available account index."""
        data = self._load_index()
        if not data["accounts"]:
            return 1
        return max(acc["index"] for acc in data["accounts"]) + 1

    def list_accounts(self) -> List[AccountInfo]:
        """List all registered accounts."""
        data = self._load_index()
        accounts = []
        for acc in data["accounts"]:
            file_path = GOOGLE_AUTH_DIR / acc["file"]
            accounts.append(AccountInfo(
                index=acc["index"],
                email=acc["email"],
                file_path=file_path,
                added_at=acc.get("added_at", ""),
            ))
        return sorted(accounts, key=lambda a: a.index)

    def get_active_account(self) -> Optional[AccountInfo]:
        """Get the currently active account."""
        data = self._load_index()
        active_index = data.get("active_account")
        if active_index is None:
            return None
        for acc in data["accounts"]:
            if acc["index"] == active_index:
                file_path = GOOGLE_AUTH_DIR / acc["file"]
                return AccountInfo(
                    index=acc["index"],
                    email=acc["email"],
                    file_path=file_path,
                    added_at=acc.get("added_at", ""),
                )
        return None

    def get_active_auth_file(self) -> Optional[Path]:
        """Get the auth file path for the active account."""
        account = self.get_active_account()
        if account:
            return account.file_path
        return None

    def switch_account(self, identifier: str | int) -> AccountInfo:
        """Switch to a different account by index or email.

        Args:
            identifier: Account index (int) or email (str)

        Returns:
            The newly active AccountInfo

        Raises:
            ValueError: If account not found
        """
        data = self._load_index()
        target_account = None

        # Try to match by index or email
        for acc in data["accounts"]:
            if isinstance(identifier, int) or (isinstance(identifier, str) and identifier.isdigit()):
                if acc["index"] == int(identifier):
                    target_account = acc
                    break
            else:
                if acc["email"].lower() == identifier.lower():
                    target_account = acc
                    break

        if not target_account:
            raise ValueError(f"Account not found: {identifier}")

        # Update active account
        data["active_account"] = target_account["index"]
        self._save_index(data)

        file_path = GOOGLE_AUTH_DIR / target_account["file"]
        return AccountInfo(
            index=target_account["index"],
            email=target_account["email"],
            file_path=file_path,
            added_at=target_account.get("added_at", ""),
        )

    def get_account_by_index(self, index: int) -> Optional[AccountInfo]:
        """Get account by index."""
        data = self._load_index()
        for acc in data["accounts"]:
            if acc["index"] == index:
                file_path = GOOGLE_AUTH_DIR / acc["file"]
                return AccountInfo(
                    index=acc["index"],
                    email=acc["email"],
                    file_path=file_path,
                    added_at=acc.get("added_at", ""),
                )
        return None

    def get_account_by_email(self, email: str) -> Optional[AccountInfo]:
        """Get account by email."""
        data = self._load_index()
        for acc in data["accounts"]:
            if acc["email"].lower() == email.lower():
                file_path = GOOGLE_AUTH_DIR / acc["file"]
                return AccountInfo(
                    index=acc["index"],
                    email=acc["email"],
                    file_path=file_path,
                    added_at=acc.get("added_at", ""),
                )
        return None

    def account_exists(self, email: str) -> bool:
        """Check if an account with this email already exists."""
        return self.get_account_by_email(email) is not None

    def add_account(self, email: str, credentials: Dict[str, Any]) -> AccountInfo:
        """Add a new account with credentials.

        Args:
            email: The Google account email
            credentials: The auth credentials dict (cookies, tokens, etc.)

        Returns:
            The newly created AccountInfo

        Raises:
            ValueError: If account already exists
        """
        if self.account_exists(email):
            raise ValueError(f"Account already exists: {email}")

        # Get next index
        index = self._get_next_index()
        file_path = self._get_account_file_path(index, email)

        # Save credentials
        file_path.write_text(json.dumps(credentials, indent=2))

        # Update index
        data = self._load_index()
        data["accounts"].append({
            "index": index,
            "email": email,
            "file": file_path.name,
            "added_at": datetime.now(timezone.utc).isoformat(),
        })

        # Set as active if first account
        if data["active_account"] is None:
            data["active_account"] = index

        self._save_index(data)

        return AccountInfo(
            index=index,
            email=email,
            file_path=file_path,
            added_at=datetime.now(timezone.utc).isoformat(),
        )

    def remove_account(self, identifier: str | int) -> bool:
        """Remove an account by index or email.

        Args:
            identifier: Account index (int) or email (str)

        Returns:
            True if removed, False if not found
        """
        data = self._load_index()
        target_idx = None
        target_file = None
        target_index = None

        for i, acc in enumerate(data["accounts"]):
            if isinstance(identifier, int) or (isinstance(identifier, str) and str(identifier).isdigit()):
                if acc["index"] == int(identifier):
                    target_idx = i
                    target_file = acc["file"]
                    target_index = acc["index"]
                    break
            else:
                if acc["email"].lower() == str(identifier).lower():
                    target_idx = i
                    target_file = acc["file"]
                    target_index = acc["index"]
                    break

        if target_idx is None:
            return False

        # Remove from index
        data["accounts"].pop(target_idx)

        # Handle active account removal
        if data["active_account"] == target_index:
            if data["accounts"]:
                # Switch to first remaining account
                data["active_account"] = data["accounts"][0]["index"]
            else:
                data["active_account"] = None

        self._save_index(data)

        # Delete credential file
        file_path = GOOGLE_AUTH_DIR / target_file
        if file_path.exists():
            file_path.unlink()

        return True

    def update_account_credentials(self, index: int, credentials: Dict[str, Any]) -> bool:
        """Update credentials for an existing account.

        Used for re-authentication.
        """
        account = self.get_account_by_index(index)
        if not account:
            return False

        account.file_path.write_text(json.dumps(credentials, indent=2))
        return True

    def get_account_credentials(self, index: int) -> Optional[Dict[str, Any]]:
        """Load credentials for an account."""
        account = self.get_account_by_index(index)
        if not account or not account.file_path.exists():
            return None
        try:
            return json.loads(account.file_path.read_text())
        except (json.JSONDecodeError, IOError):
            return None

    def _migrate_if_needed(self) -> bool:
        """Migrate from single-account to multi-account structure if needed.

        Returns True if migration was performed.
        """
        # Check if old structure exists and new structure doesn't
        old_auth_file = AUTH_DIR / "google.json"

        if not old_auth_file.exists():
            return False

        # Check if already migrated (index file exists with accounts)
        data = self._load_index()
        if data["accounts"]:
            return False

        print("🔄 Migrating to multi-account structure...")

        # Load old credentials
        try:
            old_creds = json.loads(old_auth_file.read_text())
        except (json.JSONDecodeError, IOError) as e:
            print(f"   ⚠️ Could not read old auth file: {e}")
            return False

        # Extract email from credentials
        email = self._extract_email_from_credentials(old_creds)
        if not email:
            # Don't create placeholder accounts - keep legacy file until proper auth
            print("   ⚠️ Could not extract email from existing credentials")
            print("   ℹ️ Legacy google.json will remain active")
            print("   ℹ️ Run 'auth_manager.py accounts add' to migrate with proper email")
            return False
        else:
            print(f"   ✓ Detected existing account: {email}")

        # Create new account entry
        index = 1
        file_path = self._get_account_file_path(index, email)

        # Move credentials to new location
        file_path.write_text(json.dumps(old_creds, indent=2))
        print(f"   ✓ Migrated credentials to {file_path.name}")

        # Update index
        data["accounts"].append({
            "index": index,
            "email": email,
            "file": file_path.name,
            "added_at": datetime.now(timezone.utc).isoformat(),
        })
        data["active_account"] = index
        self._save_index(data)

        # Remove old file
        old_auth_file.unlink()
        print("   ✓ Removed legacy google.json")

        # Migrate library.json notebooks to include account association
        self._migrate_library_notebooks(index, email)

        print("   ✓ Migration complete!")
        return True

    def _migrate_library_notebooks(self, account_index: int, account_email: str) -> None:
        """Add account association to existing notebooks in library.json."""
        if not LIBRARY_FILE.exists():
            return

        try:
            data = json.loads(LIBRARY_FILE.read_text())
        except (json.JSONDecodeError, IOError):
            return

        notebooks = data.get("notebooks", {})
        updated_count = 0

        for notebook_id, notebook in notebooks.items():
            if notebook.get("account_index") is None:
                notebook["account_index"] = account_index
                notebook["account_email"] = account_email
                updated_count += 1

        if updated_count > 0:
            data["notebooks"] = notebooks
            data["updated_at"] = datetime.now(timezone.utc).isoformat()
            LIBRARY_FILE.write_text(json.dumps(data, indent=2))
            print(f"   ✓ Updated {updated_count} notebooks with account association")

    def _extract_email_from_credentials(self, creds: Dict[str, Any]) -> Optional[str]:
        """Extract email address from stored credentials.

        Looks in cookies for Google account identifiers.
        """
        cookies = creds.get("cookies", [])

        # Look for SAPISID or similar cookies that might contain email hints
        for cookie in cookies:
            name = cookie.get("name", "").upper()
            value = cookie.get("value", "")

            # Some Google cookies encode the email
            if name in ("GMAIL_AT", "GMAIL_RTT"):
                # These cookies sometimes contain email-like patterns
                email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', value)
                if email_match:
                    return email_match.group(0)

        # Check localStorage origins for email
        origins = creds.get("origins", [])
        for origin in origins:
            local_storage = origin.get("localStorage", [])
            for item in local_storage:
                value = item.get("value", "")
                if "@" in value and "google" in value.lower():
                    email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', value)
                    if email_match:
                        return email_match.group(0)

        return None
```

### scripts/agent_browser_client.py

```python
#!/usr/bin/env python3
"""
Agent Browser Client for nblm
Python client that communicates with agent-browser daemon via Unix socket
"""

import json
import os
import re
import socket
import subprocess
import time
import sys
import tempfile
from urllib.parse import urlparse
from pathlib import Path
from typing import Optional, Dict, Any

from config import (
    AGENT_BROWSER_ACTIVITY_FILE,
    AGENT_BROWSER_STATE_FILE,
    AGENT_BROWSER_WATCHDOG_PID_FILE,
    AGENT_BROWSER_SOCKET_DIR,
    DEFAULT_SESSION_ID,
    SKILL_DIR
)


class AgentBrowserError(Exception):
    """Structured error for agent-browser operations"""

    def __init__(self, code: str, message: str, recovery: str, snapshot: str = None):
        self.code = code
        self.message = message
        self.recovery = recovery
        self.snapshot = snapshot
        super().__init__(f"[{code}] {message}")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "code": self.code,
            "message": self.message,
            "recovery": self.recovery,
            "snapshot": self.snapshot
        }


class AgentBrowserClient:
    """Python client for agent-browser daemon"""

    def __init__(self, session_id: str = None, headed: bool = False):
        self.session_id = session_id or DEFAULT_SESSION_ID
        self.socket_path = AGENT_BROWSER_SOCKET_DIR / f"agent-browser-{self.session_id}.sock"
        self.socket: Optional[socket.socket] = None
        self._buffer = b""
        self._command_id = 0
        self.headed = headed
        self._started_daemon = False

    def connect(self) -> bool:
        """Connect to daemon, starting it if necessary"""
        daemon_running = self._daemon_is_running()

        if self.headed and daemon_running:
            self._stop_daemon()
            daemon_running = False

        if not daemon_running:
            self._start_daemon()
            self._started_daemon = True

        try:
            self.socket = self._connect_socket()
            self.launch(headless=not self.headed)
            self.restore_storage_state()
            return True
        except ConnectionRefusedError:
            raise AgentBrowserError(
                code="DAEMON_UNAVAILABLE",
                message="Cannot connect to browser daemon",
                recovery="Check Node.js installation, ensure agent-browser is installed"
            )

    def disconnect(self):
        """Close connection to daemon without stopping it"""
        if self.socket:
            try:
                self.socket.close()
            except Exception:
                pass
            self.socket = None

    def shutdown(self, timeout: int = 5) -> bool:
        """Request daemon shutdown for this session"""
        is_running = bool(self.socket) or self._daemon_is_running()
        if not is_running:
            return False

        if self.socket:
            try:
                self._send_command("close")
            except AgentBrowserError:
                pass
            self.disconnect()
        else:
            sock = None
            try:
                sock = self._connect_socket(timeout=timeout)
                response = self._send_command_on_socket(sock, "close")
                if not response.get("success", False):
                    raise AgentBrowserError(
                        code="CLI_ERROR",
                        message=str(response.get("error", "Unknown error")),
                        recovery="Retry the shutdown command"
                    )
            finally:
                if sock:
                    try:
                        sock.close()
                    except Exception:
                        pass

        self._await_socket_gone(timeout)
        return True

    def launch(self, headless: bool = True) -> Dict[str, Any]:
        """Launch browser in daemon

        Args:
            headless: Run in headless mode
        """
        params = {"headless": headless}
        return self._send_command("launch", params)

    def _daemon_is_running(self) -> bool:
        """Check if daemon socket exists and is responsive"""
        if not self.socket_path.exists():
            return False
        try:
            test_socket = self._connect_socket(timeout=1)
            test_socket.close()
            return True
        except Exception:
            return False

    def _connect_socket(self, timeout: int = 120) -> socket.socket:
        """Create a configured socket connection to the daemon"""
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect(str(self.socket_path))
        return sock

    def _start_daemon(self):
        """Start the agent-browser daemon"""
        print("🚀 Starting browser daemon...")

        env = os.environ.copy()
        env["AGENT_BROWSER_SESSION"] = self.session_id

        daemon_script = SKILL_DIR / "node_modules" / "agent-browser" / "dist" / "daemon.js"

        if not daemon_script.exists():
            raise AgentBrowserError(
                code="DAEMON_UNAVAILABLE",
                message="agent-browser daemon script not found",
                recovery="Run 'npm install' in the skill directory"
            )

        subprocess.Popen(
            ["node", str(daemon_script)],
            cwd=str(SKILL_DIR),
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        # Wait for daemon to be ready
        for _ in range(30):  # 30 second timeout
            time.sleep(1)
            if self._daemon_is_running():
                print("✅ Daemon started")
                return

        raise AgentBrowserError(
            code="DAEMON_UNAVAILABLE",
            message="Daemon failed to start within timeout",
            recovery="Check Node.js installation and agent-browser dependency"
        )

    def _stop_daemon(self):
        """Stop the daemon for this session"""
        self.shutdown(timeout=5)

    def _send_command(self, action: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Send command to daemon and receive response"""
        if not self.socket:
            raise AgentBrowserError(
                code="NOT_CONNECTED",
                message="Not connected to daemon",
                recovery="Call connect() first"
            )

        self._record_activity()
        self._command_id += 1
        command = {"id": str(self._command_id), "action": action}
        if params:
            command.update(params)

        # Send JSON terminated by newline
        message = json.dumps(command) + "\n"
        self.socket.sendall(message.encode())

        # Read response
        response = self._read_response()
        if not response.get("success", False):
            raise AgentBrowserError(
                code="CLI_ERROR",
                message=str(response.get("error", "Unknown error")),
                recovery="Retry the command or restart the daemon"
            )

        return response.get("data", {})

    def _send_command_on_socket(self, sock: socket.socket, action: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Send command over a provided socket and return raw response"""
        self._command_id += 1
        command = {"id": str(self._command_id), "action": action}
        if params:
            command.update(params)

        message = json.dumps(command) + "\n"
        sock.sendall(message.encode())

        buffer = b""
        while True:
            if b"\n" in buffer:
                line, _ = buffer.split(b"\n", 1)
                return json.loads(line.decode())

            chunk = sock.recv(65536)
            if not chunk:
                raise AgentBrowserError(
                    code="CONNECTION_CLOSED",
                    message="Daemon closed connection",
                    recovery="Retry the command or restart the daemon"
                )
            buffer += chunk

    def _read_response(self) -> Dict[str, Any]:
        """Read JSON response from daemon"""
        while True:
            # Check buffer for complete message
            if b"\n" in self._buffer:
                line, self._buffer = self._buffer.split(b"\n", 1)
                return json.loads(line.decode())

            # Read more data
            try:
                chunk = self.socket.recv(65536)
                if not chunk:
                    raise AgentBrowserError(
                        code="CONNECTION_CLOSED",
                        message="Daemon closed connection",
                        recovery="Reconnect to daemon"
                    )
                self._buffer += chunk
            except socket.timeout:
                raise AgentBrowserError(
                    code="TIMEOUT",
                    message="Daemon response timeout",
                    recovery="Operation took too long, try again"
                )

    def _await_socket_gone(self, timeout: int = 5) -> bool:
        """Wait for the daemon socket to be removed"""
        deadline = time.time() + timeout
        while time.time() < deadline:
            if not self.socket_path.exists():
                return True
            time.sleep(0.1)
        return False

    def get_storage_state(self, state_path: Optional[Path] = None) -> dict:
        """Get complete Playwright storage state (cookies + origins)"""
        temp_path = None
        target_path = state_path
        if target_path is None:
            fd, temp_name = tempfile.mkstemp(prefix="agent-browser-state-", suffix=".json")
            os.close(fd)
            temp_path = Path(temp_name)
            target_path = temp_path

        try:
            self._send_command("state_save", {"path": str(target_path)})
            return json.loads(target_path.read_text())
        except Exception:
            return {}
        finally:
            if temp_path:
                try:
                    temp_path.unlink()
                except Exception:
                    pass

    def set_storage_state(self, state: dict) -> bool:
        """Restore storage state from saved Playwright state"""
        if not state:
            return False

        cookies = state.get("cookies") or []
        if cookies:
            self._set_cookies(cookies)

        for origin_data in state.get("origins", []) or []:
            origin = origin_data.get("origin")
            if not origin:
                continue

            local_storage = origin_data.get("localStorage") or []
            session_storage = origin_data.get("sessionStorage") or []

            if not local_storage and not session_storage:
                continue

            # Navigate and wait for load state, then additional delay for stability
            self.navigate(origin, wait_until="load")
            # Additional wait to ensure execution context is fully stable after any JS execution
            self._send_command("wait", {"timeout": 3000})
            for item in local_storage:
                key = item.get("name")
                value = item.get("value")
                if key is None or value is None:
                    continue
                self._send_command(
                    "storage_set",
                    {"type": "local", "key": key, "value": value}
                )
            for item in session_storage:
                key = item.get("name")
                value = item.get("value")
                if key is None or value is None:
                    continue
                self._send_command(
                    "storage_set",
                    {"type": "session", "key": key, "value": value}
                )

        return True

    def save_storage_state(self, state_path: Path = AGENT_BROWSER_STATE_FILE) -> bool:
        """Persist Playwright storage state to disk"""
        try:
            payload = self.get_storage_state()
            if not payload:
                return False
            state_path.parent.mkdir(parents=True, exist_ok=True)
            with open(state_path, "w") as handle:
                json.dump(payload, handle)
            return True
        except Exception:
            return False

    def restore_storage_state(self, state_path: Path = AGENT_BROWSER_STATE_FILE) -> bool:
        """Restore Playwright storage state from disk"""
        if not state_path.exists():
            return False
        try:
            payload = json.loads(state_path.read_text())
        except Exception:
            return False
        return self.set_storage_state(payload)

    def _record_activity(self):
        """Record activity and ensure the watchdog is running"""
        try:
            AGENT_BROWSER_ACTIVITY_FILE.parent.mkdir(parents=True, exist_ok=True)
            payload = {"timestamp": time.time()}
            owner_pid = None
            env_owner_pid = os.environ.get("AGENT_BROWSER_OWNER_PID")
            if env_owner_pid and env_owner_pid.isdigit():
                owner_pid = int(env_owner_pid)
            else:
                existing_owner_pid = self._read_existing_owner_pid()
                if existing_owner_pid is not None and self._pid_is_alive(existing_owner_pid):
                    owner_pid = existing_owner_pid
            if owner_pid is not None:
                payload["owner_pid"] = owner_pid
            with open(AGENT_BROWSER_ACTIVITY_FILE, "w") as handle:
                json.dump(payload, handle)
        except Exception:
            return

        try:
            self._ensure_watchdog()
        except Exception:
            pass

    def _read_existing_owner_pid(self) -> Optional[int]:
        """Read the previously recorded owner PID if available."""
        try:
            if not AGENT_BROWSER_ACTIVITY_FILE.exists():
                return None
            payload = json.loads(AGENT_BROWSER_ACTIVITY_FILE.read_text())
        except Exception:
            return None

        owner_pid = payload.get("owner_pid")
        if isinstance(owner_pid, int):
            return owner_pid
        if isinstance(owner_pid, str) and owner_pid.isdigit():
            return int(owner_pid)
        return None

    def _ensure_watchdog(self):
        """Start the idle watchdog if needed"""
        existing_pid = self._read_watchdog_pid()
        if existing_pid and self._pid_is_alive(existing_pid):
            return

        env = os.environ.copy()
        env["AGENT_BROWSER_SESSION"] = self.session_id

        watchdog_script = SKILL_DIR / "scripts" / "daemon_watchdog.py"
        if not watchdog_script.exists():
            return

        process = subprocess.Popen(
            [sys.executable, str(watchdog_script)],
            cwd=str(SKILL_DIR),
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        self._write_watchdog_pid(process.pid)

    def _read_watchdog_pid(self) -> Optional[int]:
        """Read watchdog PID from disk if present"""
        try:
            if AGENT_BROWSER_WATCHDOG_PID_FILE.exists():
                return int(AGENT_BROWSER_WATCHDOG_PID_FILE.read_text().strip())
        except Exception:
            return None
        return None

    def _write_watchdog_pid(self, pid: int):
        """Write watchdog PID to disk"""
        try:
            AGENT_BROWSER_WATCHDOG_PID_FILE.parent.mkdir(parents=True, exist_ok=True)
            AGENT_BROWSER_WATCHDOG_PID_FILE.write_text(str(pid))
        except Exception:
            pass

    def _pid_is_alive(self, pid: int) -> bool:
        """Check whether a PID is alive"""
        if pid <= 0:
            return False
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
        return True

    def _get_cookies(self) -> list:
        """Return all cookies from the current context"""
        return self.get_cookies()

    def get_cookies(self, urls: Optional[object] = None) -> list:
        """Return cookies for the provided URL(s) or all cookies when omitted"""
        params = {}
        if urls:
            if isinstance(urls, (list, tuple)):
                params["urls"] = list(urls)
            else:
                params["urls"] = [str(urls)]
        response = self._send_command("cookies_get", params or None)
        return response.get("cookies", [])

    def evaluate(self, script: str):
        """Evaluate a script in the page context and return the result"""
        response = self._send_command("evaluate", {"script": script})
        return response.get("result")

    def _set_cookies(self, cookies: list):
        """Set cookies on the current context"""
        if not cookies:
            return
        self._send_command("cookies_set", {"cookies": cookies})

    def _get_local_storage(self) -> dict:
        """Return localStorage for the current origin"""
        response = self._send_command("storage_get", {"type": "local"})
        return response.get("data", {}) or {}

    def _set_local_storage(self, local_storage: dict):
        """Set localStorage entries on the current origin"""
        if not local_storage:
            return
        for key, value in local_storage.items():
            self._send_command(
                "storage_set",
                {"type": "local", "key": key, "value": value}
            )

    def _get_origin(self) -> Optional[str]:
        """Return origin for the current page"""
        response = self._send_command("url")
        url = response.get("url")
        if not url:
            return None
        parsed = urlparse(url)
        if not parsed.scheme or not parsed.netloc:
            return None
        return f"{parsed.scheme}://{parsed.netloc}"

    # === Browser Actions ===

    def navigate(self, url: str, wait_until: Optional[str] = None) -> Dict[str, Any]:
        """Navigate to URL"""
        print(f"🌐 Navigating to {url[:50]}...")
        params = {"url": url}
        if wait_until:
            params["waitUntil"] = wait_until
        elif self._started_daemon:
            params["waitUntil"] = "domcontentloaded"
        response = self._send_command("navigate", params)
        return response

    def snapshot(self, prune: bool = True, interactive: bool = False) -> str:
        """Get accessibility tree snapshot of current page"""
        params = {"compact": prune}
        if interactive:
            params["interactive"] = True
        response = self._send_command("snapshot", params)

        return response.get("snapshot", "")

    def click(self, ref: str) -> Dict[str, Any]:
        """Click element by ref"""
        print(f"🖱️ Clicking ref={ref}")
        response = self._send_command("click", {"selector": f"@{ref}"})
        return response

    def fill(self, ref: str, text: str) -> Dict[str, Any]:
        """Fill input field by ref (clears first)"""
        print(f"⌨️ Filling ref={ref}")
        response = self._send_command("fill", {"selector": f"@{ref}", "value": text})
        return response

    def upload(self, selector: str, files) -> Dict[str, Any]:
        """Upload file(s) using an input selector"""
        file_list = files if isinstance(files, list) else [files]
        print(f"📤 Uploading {len(file_list)} file(s)")
        response = self._send_command("upload", {"selector": selector, "files": file_list})
        return response

    def type_text(self, ref: str, text: str, submit: bool = False) -> Dict[str, Any]:
        """Type text into element (appends to existing)"""
        print(f"⌨️ Typing into ref={ref}")
        response = self._send_command("type", {"selector": f"@{ref}", "text": text})
        if submit:
            self.press_key("Enter")
        return response

    def press_key(self, key: str) -> Dict[str, Any]:
        """Press keyboard key"""
        response = self._send_command("press", {"key": key})
        return response

    def wait_for(self, timeout: int = 30) -> Dict[str, Any]:
        """Wait for time in seconds"""
        response = self._send_command("wait", {"timeout": timeout * 1000})
        return response

    def wait_for_load(self, state: str = "networkidle") -> Dict[str, Any]:
        """Wait for page load state (load, domcontentloaded, networkidle)."""
        return self._send_command("wait", {"load": state})

    def wait_for_selector(self, selector: str, timeout_ms: int = 10000, state: str = "attached") -> Dict[str, Any]:
        """Wait for a selector to appear in the DOM."""
        params = {"selector": selector, "timeout": timeout_ms, "state": state}
        return self._send_command("wait", params)

    # === Utility Methods ===

    def check_auth(self, snapshot: str = None) -> bool:
        """Check if current page indicates authentication is needed"""
        if snapshot is None:
            snapshot = self.snapshot()

        auth_field_indicators = (
            "email or phone",
            "password",
            "username",
        )
        auth_action_indicators = (
            "sign in",
            "log in",
            "login",
            "choose an account",
            "select an account",
            "use another account",
            "signed out",
        )

        for line in snapshot.splitlines():
            line_lower = line.strip().lower()
            if not line_lower:
                continue

            if "textbox" in line_lower:
                if any(indicator in line_lower for indicator in auth_field_indicators):
                    return True

            is_action_line = (
                line_lower.startswith("heading")
                or "button" in line_lower
                or "link" in line_lower
            )
            if is_action_line and any(indicator in line_lower for indicator in auth_action_indicators):
                return True

        return False

    def find_ref_by_role(self, snapshot: str, role: str, hint: str = None) -> Optional[str]:
        """Parse snapshot to find element ref by role and optional text hint"""
        for line in snapshot.split('\n'):
            line_lower = line.lower()
            if role.lower() in line_lower:
                if hint is None or hint.lower() in line_lower:
                    match = re.search(r'\[ref=(\w+)\]', line)
                    if match:
                        return match.group(1)
        return None

    def find_refs_by_role(self, snapshot: str, role: str) -> list:
        """Find all refs matching a role"""
        refs = []
        for line in snapshot.split('\n'):
            if role.lower() in line.lower():
                match = re.search(r'\[ref=(\w+)\]', line)
                if match:
                    refs.append(match.group(1))
        return refs


if __name__ == "__main__":
    print("Agent Browser Client - Use with ask_question.py")
```

### scripts/artifact_manager.py

```python
#!/usr/bin/env python3
"""
Artifact Manager for NotebookLM
Manages audio overviews, podcasts, and other generated artifacts.
"""

import argparse
import asyncio
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from notebooklm_wrapper import NotebookLMWrapper, NotebookLMError
from notebook_manager import NotebookLibrary


def json_serializer(obj):
    """Custom JSON serializer for objects not serializable by default."""
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def get_notebook_id(notebook_id: Optional[str] = None) -> str:
    """Get notebook ID from argument or active notebook."""
    if notebook_id:
        # Check if it's a library ID or direct NotebookLM ID
        library = NotebookLibrary()
        notebook = library.get_notebook(notebook_id)
        if notebook:
            url = notebook.get("url", "")
            if "notebook/" in url:
                parts = url.split("notebook/")
                if len(parts) > 1:
                    return parts[1].split("/")[0].split("?")[0]
        # Assume it's a direct NotebookLM ID
        return notebook_id

    # Use active notebook
    library = NotebookLibrary()
    active = library.get_active_notebook()
    if not active:
        raise ValueError("No active notebook. Run: python scripts/run.py notebook_manager.py activate --id <id>")

    url = active.get("url", "")
    if "notebook/" in url:
        parts = url.split("notebook/")
        if len(parts) > 1:
            return parts[1].split("/")[0].split("?")[0]
    raise ValueError(f"Cannot extract notebook ID from URL: {url}")


async def cmd_list(args):
    """List all artifacts in a notebook."""
    notebook_id = get_notebook_id(args.notebook_id)
    async with NotebookLMWrapper() as wrapper:
        artifacts = await wrapper.list_artifacts(notebook_id, artifact_type=args.type)

        if not artifacts:
            print("No artifacts found.")
            return

        print(f"\n🎨 Artifacts in notebook ({len(artifacts)} total):\n")
        for artifact in artifacts:
            status_icon = "✅" if artifact.get("status") == "completed" else "⏳"
            print(f"  {status_icon} [{artifact['type']}] {artifact.get('title', 'Untitled')}")
            print(f"     ID: {artifact['artifact_id']}")
            if artifact.get('created_at'):
                print(f"     Created: {artifact['created_at']}")
            if artifact.get('url'):
                print(f"     URL: {artifact['url']}")
            print()


async def cmd_get(args):
    """Get details of a specific artifact."""
    notebook_id = get_notebook_id(args.notebook_id)
    async with NotebookLMWrapper() as wrapper:
        artifact = await wrapper.get_artifact(notebook_id, args.artifact_id)
        print(json.dumps(artifact, indent=2, ensure_ascii=False, default=json_serializer))


async def cmd_delete(args):
    """Delete an artifact."""
    notebook_id = get_notebook_id(args.notebook_id)
    async with NotebookLMWrapper() as wrapper:
        await wrapper.delete_artifact(notebook_id, args.artifact_id)
        print(f"✅ Deleted artifact: {args.artifact_id}")


async def cmd_generate_audio(args):
    """Generate an audio overview (podcast) from notebook content."""
    notebook_id = get_notebook_id(args.notebook_id)

    async with NotebookLMWrapper() as wrapper:
        print("🎙️ Starting audio generation...")
        print(f"   Format: {args.format}")
        print(f"   Length: {args.length}")
        if args.instructions:
            print(f"   Instructions: {args.instructions[:50]}...")

        result = await wrapper.generate_audio(
            notebook_id,
            instructions=args.instructions or "",
            audio_format=args.format,
            audio_length=args.length,
        )

        task_id = result.get("task_id")
        print(f"   Task ID: {task_id}")

        if args.wait:
            print("\n⏳ Waiting for generation to complete...")
            final = await wrapper.wait_for_audio(
                notebook_id,
                task_id,
                timeout=args.timeout,
                poll_interval=10,
            )

            if final.get("is_complete"):
                print("✅ Audio generation complete!")
                if args.output:
                    print(f"📥 Downloading to: {args.output}")
                    path = await wrapper.download_audio(notebook_id, args.output, task_id)
                    print(f"✅ Saved to: {path}")
                elif final.get("url"):
                    print(f"🔗 URL: {final['url']}")
            elif final.get("is_failed"):
                print(f"❌ Generation failed: {final.get('error', 'Unknown error')}")
                sys.exit(1)
        else:
            print("\n💡 Use --wait to wait for completion, or check status with:")
            print(f"   python scripts/run.py artifact_manager.py status --task-id {task_id}")
            print(json.dumps(result, indent=2))


async def cmd_generate_slides(args):
    """Generate a slide deck from notebook content."""
    notebook_id = get_notebook_id(args.notebook_id)

    async with NotebookLMWrapper() as wrapper:
        print("📊 Starting slide deck generation...")
        print(f"   Format: {args.format}")
        print(f"   Length: {args.length}")
        if args.instructions:
            print(f"   Instructions: {args.instructions[:50]}...")

        result = await wrapper.generate_slide_deck(
            notebook_id,
            instructions=args.instructions or "",
            slide_format=args.format,
            slide_length=args.length,
        )

        task_id = result.get("task_id")
        print(f"   Task ID: {task_id}")

        if args.wait:
            print("\n⏳ Waiting for generation to complete...")
            final = await wrapper.wait_for_audio(
                notebook_id,
                task_id,
                timeout=args.timeout,
                poll_interval=10,
            )

            if final.get("is_complete"):
                print("✅ Slide deck generation complete!")
                if args.output:
                    print(f"📥 Downloading to: {args.output}")
                    path = await wrapper.download_slide_deck(notebook_id, args.output, task_id)
                    print(f"✅ Saved to: {path}")
                elif final.get("url"):
                    print(f"🔗 URL: {final['url']}")
            elif final.get("is_failed"):
                print(f"❌ Generation failed: {final.get('error', 'Unknown error')}")
                sys.exit(1)
        else:
            print("\n💡 Use --wait to wait for completion, or check status with:")
            print(f"   python scripts/run.py artifact_manager.py status --task-id {task_id}")
            print(json.dumps(result, indent=2))


async def cmd_generate_infographic(args):
    """Generate an infographic from notebook content."""
    notebook_id = get_notebook_id(args.notebook_id)

    async with NotebookLMWrapper() as wrapper:
        print("🖼️ Starting infographic generation...")
        print(f"   Orientation: {args.orientation}")
        print(f"   Detail Level: {args.detail_level}")
        if args.instructions:
            print(f"   Instructions: {args.instructions[:50]}...")

        result = await wrapper.generate_infographic(
            notebook_id,
            instructions=args.instructions or "",
            orientation=args.orientation,
            detail_level=args.detail_level,
        )

        task_id = result.get("task_id")
        print(f"   Task ID: {task_id}")

        if args.wait:
            print("\n⏳ Waiting for generation to complete...")
            final = await wrapper.wait_for_audio(
                notebook_id,
                task_id,
                timeout=args.timeout,
                poll_interval=10,
            )

            if final.get("is_complete"):
                print("✅ Infographic generation complete!")
                if args.output:
                    print(f"📥 Downloading to: {args.output}")
                    path = await wrapper.download_infographic(notebook_id, args.output, task_id)
                    print(f"✅ Saved to: {path}")
                elif final.get("url"):
                    print(f"🔗 URL: {final['url']}")
            elif final.get("is_failed"):
                print(f"❌ Generation failed: {final.get('error', 'Unknown error')}")
                sys.exit(1)
        else:
            print("\n💡 Use --wait to wait for completion, or check status with:")
            print(f"   python scripts/run.py artifact_manager.py status --task-id {task_id}")
            print(json.dumps(result, indent=2))


async def cmd_status(args):
    """Check status of an audio generation task."""
    notebook_id = get_notebook_id(args.notebook_id)
    async with NotebookLMWrapper() as wrapper:
        status = await wrapper.get_audio_status(notebook_id, args.task_id)

        if status.get("is_complete"):
            print("✅ Generation complete!")
            if status.get("url"):
                print(f"🔗 URL: {status['url']}")
        elif status.get("is_failed"):
            print(f"❌ Generation failed: {status.get('error', 'Unknown error')}")
        else:
            progress = status.get("progress")
            if progress:
                print(f"⏳ In progress: {progress}%")
            else:
                print(f"⏳ Status: {status.get('status', 'processing')}")

        if args.json:
            print(json.dumps(status, indent=2, ensure_ascii=False))


async def cmd_download(args):
    """Download an artifact to local file."""
    notebook_id = get_notebook_id(args.notebook_id)

    async with NotebookLMWrapper() as wrapper:
        print(f"📥 Downloading {args.type} artifact...")

        if args.artifact_id:
            path = await wrapper.download_artifact(
                notebook_id,
                args.artifact_id,
                args.output,
                artifact_type=args.type,
            )
        else:
            # Download latest audio if no artifact ID specified
            if args.type == "audio":
                path = await wrapper.download_audio(notebook_id, args.output)
            else:
                print(f"❌ Please specify --artifact-id for {args.type} downloads")
                sys.exit(1)

        print(f"✅ Downloaded to: {path}")


def main():
    parser = argparse.ArgumentParser(
        description="Manage NotebookLM artifacts (audio, video, slides, infographics)"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # List command
    p = subparsers.add_parser("list", help="List all artifacts in a notebook")
    p.add_argument("--notebook-id", help="Notebook ID (uses active if not specified)")
    p.add_argument(
        "--type",
        choices=["audio", "video", "slide-deck", "infographic"],
        help="Filter by artifact type",
    )

    # Get command
    p = subparsers.add_parser("get", help="Get artifact details")
    p.add_argument("artifact_id", help="Artifact ID")
    p.add_argument("--notebook-id", help="Notebook ID")

    # Delete command
    p = subparsers.add_parser("delete", help="Delete an artifact")
    p.add_argument("artifact_id", help="Artifact ID")
    p.add_argument("--notebook-id", help="Notebook ID")

    # Generate audio command
    p = subparsers.add_parser("generate", help="Generate audio overview (podcast)")
    p.add_argument("--notebook-id", help="Notebook ID")
    p.add_argument("--instructions", help="Custom instructions for the podcast")
    p.add_argument(
        "--format",
        choices=["DEEP_DIVE", "BRIEF", "CRITIQUE", "DEBATE"],
        default="DEEP_DIVE",
        help="Podcast format (default: DEEP_DIVE)",
    )
    p.add_argument(
        "--length",
        choices=["SHORT", "DEFAULT", "LONG"],
        default="DEFAULT",
        help="Audio length (default: DEFAULT)",
    )
    p.add_argument("--wait", action="store_true", help="Wait for generation to complete")
    p.add_argument("--output", "-o", help="Download path (requires --wait)")
    p.add_argument("--timeout", type=int, default=600, help="Timeout in seconds (default: 600)")

    # Generate slides command
    p = subparsers.add_parser("generate-slides", help="Generate slide deck presentation")
    p.add_argument("--notebook-id", help="Notebook ID")
    p.add_argument("--instructions", help="Custom instructions for the slide deck")
    p.add_argument(
        "--format",
        choices=["DETAILED_DECK", "PRESENTER_SLIDES"],
        default="DETAILED_DECK",
        help="Slide format (default: DETAILED_DECK)",
    )
    p.add_argument(
        "--length",
        choices=["SHORT", "DEFAULT"],
        default="DEFAULT",
        help="Slide deck length (default: DEFAULT)",
    )
    p.add_argument("--wait", action="store_true", help="Wait for generation to complete")
    p.add_argument("--output", "-o", help="Download path (requires --wait)")
    p.add_argument("--timeout", type=int, default=600, help="Timeout in seconds (default: 600)")

    # Generate infographic command
    p = subparsers.add_parser("generate-infographic", help="Generate infographic")
    p.add_argument("--notebook-id", help="Notebook ID")
    p.add_argument("--instructions", help="Custom instructions for the infographic")
    p.add_argument(
        "--orientation",
        choices=["LANDSCAPE", "PORTRAIT", "SQUARE"],
        default="LANDSCAPE",
        help="Infographic orientation (default: LANDSCAPE)",
    )
    p.add_argument(
        "--detail-level",
        choices=["CONCISE", "STANDARD", "DETAILED"],
        default="STANDARD",
        help="Detail level (default: STANDARD)",
    )
    p.add_argument("--wait", action="store_true", help="Wait for generation to complete")
    p.add_argument("--output", "-o", help="Download path (requires --wait)")
    p.add_argument("--timeout", type=int, default=600, help="Timeout in seconds (default: 600)")

    # Status command
    p = subparsers.add_parser("status", help="Check audio generation status")
    p.add_argument("--task-id", required=True, help="Task ID from generate command")
    p.add_argument("--notebook-id", help="Notebook ID")
    p.add_argument("--json", action="store_true", help="Output as JSON")

    # Download command
    p = subparsers.add_parser("download", help="Download an artifact")
    p.add_argument("output", help="Output file path")
    p.add_argument("--artifact-id", help="Artifact ID (uses latest if not specified for audio)")
    p.add_argument("--notebook-id", help="Notebook ID")
    p.add_argument(
        "--type",
        choices=["audio", "video", "slide-deck", "infographic"],
        default="audio",
        help="Artifact type (default: audio)",
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        print("\n📚 Examples:")
        print("  # List all artifacts")
        print("  python scripts/run.py artifact_manager.py list")
        print()
        print("  # Generate a podcast and wait for completion")
        print("  python scripts/run.py artifact_manager.py generate --wait --output podcast.mp3")
        print()
        print("  # Generate with custom instructions")
        print('  python scripts/run.py artifact_manager.py generate --instructions "Focus on key findings" --format BRIEF')
        print()
        print("  # Download latest audio")
        print("  python scripts/run.py artifact_manager.py download ./my-podcast.mp3")
        return 1

    cmd_map = {
        "list": cmd_list,
        "get": cmd_get,
        "delete": cmd_delete,
        "generate": cmd_generate_audio,
        "generate-slides": cmd_generate_slides,
        "generate-infographic": cmd_generate_infographic,
        "status": cmd_status,
        "download": cmd_download,
    }

    try:
        asyncio.run(cmd_map[args.command](args))
        return 0
    except NotebookLMError as e:
        print(f"❌ [{e.code}]: {e.message}")
        if e.recovery:
            print(f"🔧 Recovery: {e.recovery}")
        return 1
    except ValueError as e:
        print(f"❌ Error: {e}")
        return 1
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/ask_question.py

```python
#!/usr/bin/env python3
"""
NotebookLM Question Interface
Uses agent-browser for token-efficient browser automation
"""

import argparse
import asyncio
import json
import os
import sys
import time
import re
from typing import Optional
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent))

from auth_manager import AuthManager
from account_manager import AccountManager
from notebook_manager import NotebookLibrary
from agent_browser_client import AgentBrowserClient, AgentBrowserError
from notebooklm_wrapper import NotebookLMWrapper, NotebookLMError


# Follow-up reminder for comprehensive research
FOLLOW_UP_REMINDER = (
    "\n\n---\n"
    "**Is that ALL you need to know?** "
    "You can ask another question! Review the user's original request. "
    "If anything is unclear or missing, ask a comprehensive follow-up question "
    "(each question opens a fresh context)."
)

PENDING_PHRASES = (
    "thinking",
    "loading",
    "getting the gist",
    "gathering the facts",
    "consulting your sources",
    "scanning the text",
    "reading your inputs",
)
PENDING_LINE_RE = re.compile(
    r"^(?:thinking|loading|getting the gist|gathering the facts|consulting your sources|scanning the text|reading your inputs)(?:[\s.!?]*)$|^[A-Za-z][A-Za-z\s'’]{0,60}\.{3,}$",
    re.IGNORECASE
)


def find_input_ref(client: AgentBrowserClient, snapshot: str) -> str:
    """Find the query input element ref"""
    # Prefer the main chat input; skip disabled fields.
    for line in snapshot.split('\n'):
        line_lower = line.lower()
        if "textbox" in line_lower and "query box" in line_lower and "disabled" not in line_lower:
            match = re.search(r'\[ref=(\w+)\]', line)
            if match:
                return match.group(1)

    # Try common patterns for NotebookLM input
    for hint in ("ask", "query", "message", "chat"):
        input_ref = client.find_ref_by_role(snapshot, "textbox", hint)
        if input_ref:
            return input_ref

    # Fallback: find any enabled textbox
    for line in snapshot.split('\n'):
        line_lower = line.lower()
        if "textbox" in line_lower and "disabled" not in line_lower:
            match = re.search(r'\[ref=(\w+)\]', line)
            if match:
                return match.group(1)

    return None


def wait_for_answer(client: AgentBrowserClient, question: str, timeout: int = 120) -> str:
    """Wait for NotebookLM answer to stabilize"""
    deadline = time.time() + timeout
    last_snapshot = None
    stable_count = 0
    last_answer = None
    stable_answer_count = 0

    while time.time() < deadline:
        snapshot = client.snapshot()
        snapshot_lower = snapshot.lower()
        answer = extract_answer(snapshot, question)
        filtered_answer = ""
        if answer and answer != snapshot:
            filtered_answer = _strip_pending_lines(answer)
        question_only = _is_question_only_answer(filtered_answer, question)
        has_answer = bool(filtered_answer) and not question_only

        # Check if still thinking
        pending_in_snapshot = False
        if answer and answer != snapshot:
            if question_only or (not has_answer and _answer_has_pending_line(answer)):
                pending_in_snapshot = True
        if not pending_in_snapshot:
            pending_in_snapshot = any(marker in snapshot_lower for marker in PENDING_PHRASES)
        if pending_in_snapshot and not has_answer:
            time.sleep(1)
            continue

        if has_answer:
            if filtered_answer == last_answer:
                stable_answer_count += 1
                if stable_answer_count >= 2:
                    return filtered_answer
            else:
                last_answer = filtered_answer
                stable_answer_count = 0
        else:
            stable_answer_count = 0

        # Check for stability
        if snapshot == last_snapshot:
            stable_count += 1
            if stable_count >= 3:
                final_answer = extract_answer(snapshot, question)
                filtered_final = _strip_pending_lines(final_answer) if final_answer != snapshot else ""
                return filtered_final or final_answer
        else:
            stable_count = 0
            last_snapshot = snapshot

        time.sleep(1)

    raise AgentBrowserError(
        code="TIMEOUT",
        message=f"No response within {timeout} seconds",
        recovery="Try again or check if notebook is accessible"
    )


def _strip_pending_lines(answer: str) -> str:
    """Remove placeholder status lines from a candidate answer."""
    if not answer:
        return ""
    lines = [line.strip() for line in answer.splitlines() if line.strip()]
    filtered = [line for line in lines if not PENDING_LINE_RE.match(line)]
    return "\n".join(filtered).strip()


def _answer_has_pending_line(answer: str) -> bool:
    """Return True if the answer contains a pending status line."""
    if not answer:
        return False
    for line in answer.splitlines():
        stripped = line.strip()
        if stripped and PENDING_LINE_RE.match(stripped):
            return True
    return False


def _is_question_only_answer(answer: str, question: str) -> bool:
    """Return True if the answer only echoes the question."""
    if not answer:
        return False
    question_norm = question.strip().lower()
    if not question_norm:
        return False
    lines = [line.strip() for line in answer.splitlines() if line.strip()]
    if not lines:
        return False
    return all(line.lower() == question_norm for line in lines)


def extract_answer(snapshot: str, question: str) -> str:
    """Extract the latest answer from accessibility snapshot"""
    lines = [line.rstrip() for line in snapshot.split('\n') if line.strip()]
    question_lower = question.lower()
    start_idx = None

    def normalize(line: str) -> str:
        return line.lstrip('- ').lstrip().lstrip("'").strip()

    for idx, line in enumerate(lines):
        normalized = normalize(line)
        if normalized.lower().startswith('heading ') and question_lower in normalized.lower():
            start_idx = idx

    if start_idx is None:
        return snapshot

    def extract_text(line: str) -> Optional[str]:
        normalized = normalize(line)
        if normalized.startswith(("button", "link", "textbox", "contentinfo")):
            return None
        if normalized.startswith(("text:", "paragraph:", "strong:", "code:")) and ':' in normalized:
            value = normalized.split(':', 1)[1].strip()
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
            value = value.replace('\\\"', '"').replace('\\n', ' ')
            value = re.sub(r'\\[ref=[^\\]]+\\]', '', value)
            value = re.sub(r'\\[nth=[^\\]]+\\]', '', value)
            return value.strip()
        if normalized.startswith("heading"):
            if 'heading "' in normalized:
                value = normalized.split('heading "', 1)[1]
                if '"' in value:
                    value = value.rsplit('"', 1)[0]
                value = value.replace('\\\"', '"')
                value = re.sub(r'\\[ref=[^\\]]+\\]', '', value)
                value = re.sub(r'\\[nth=[^\\]]+\\]', '', value)
                return value.strip()
        if ':' in normalized:
            return normalized.split(':', 1)[1].strip()
        return None

    answer_lines = []
    for line in lines[start_idx + 1:]:
        normalized = normalize(line)
        if normalized.lower().startswith('textbox "query box"') or normalized.lower().startswith('contentinfo'):
            break
        if normalized.lower().startswith('heading ') and question_lower in normalized.lower():
            break
        text = extract_text(line)
        if text:
            cleaned = text.strip()
            if cleaned.startswith(". "):
                cleaned = cleaned[2:].lstrip()
            cleaned = re.sub(r'\[ref=[^\]]+\]', '', cleaned)
            cleaned = re.sub(r'\[nth=[^\]]+\]', '', cleaned)
            if cleaned in {".", ",", ";", ":"}:
                continue
            answer_lines.append(cleaned)

    return '\n'.join(answer_lines).strip() or snapshot


def _extract_notebook_id_from_url(notebook_url: str) -> Optional[str]:
    if not notebook_url:
        return None
    parsed = urlparse(notebook_url)
    if not parsed.path:
        return None
    parts = [part for part in parsed.path.split("/") if part]
    if "notebook" in parts:
        idx = parts.index("notebook")
        if idx + 1 < len(parts):
            return parts[idx + 1]
    return None


async def ask_notebooklm_api_async(question: str, notebook_url: str, account_index: int = None) -> dict:
    """Query NotebookLM via API.

    Args:
        question: The question to ask
        notebook_url: The notebook URL
        account_index: Optional account index to use (defaults to active)
    """
    notebook_id = _extract_notebook_id_from_url(notebook_url)
    if not notebook_id:
        return {
            "status": "error",
            "error": {
                "code": "NOTEBOOK_ID_MISSING",
                "message": "Notebook ID could not be parsed from URL",
                "recovery": "Provide --notebook-id or a valid NotebookLM URL",
            },
        }

    try:
        async with NotebookLMWrapper(account_index=account_index) as client:
            response = await client.chat(notebook_id, question)
            answer = response.get("text", "")
            return {
                "status": "success",
                "question": question,
                "answer": answer + FOLLOW_UP_REMINDER,
                "notebook_url": notebook_url,
            }
    except NotebookLMError as e:
        return {
            "status": "error",
            "error": {
                "code": e.code,
                "message": e.message,
                "recovery": e.recovery,
            },
        }


async def ask_notebooklm_async(question: str, notebook_url: str, show_browser: bool = False) -> dict:
    """Ask a question to NotebookLM - API first, browser fallback."""
    auth = AuthManager()
    account_mgr = AccountManager()

    # Check authentication
    if not auth.is_authenticated("google"):
        return {
            "status": "error",
            "error": {
                "code": "AUTH_REQUIRED",
                "message": "Not authenticated with Google",
                "recovery": "Run: python scripts/run.py auth_manager.py setup"
            }
        }

    # Determine which account to use based on notebook
    library = NotebookLibrary()
    notebook_id = _extract_notebook_id_from_url(notebook_url)
    account_index = None

    # Find notebook in library to get its account
    for nb in library.notebooks.values():
        if notebook_id and notebook_id in nb.get('url', ''):
            account_index = nb.get('account_index')
            if account_index:
                account = account_mgr.get_account_by_index(account_index)
                if account:
                    active = account_mgr.get_active_account()
                    if active and active.index != account_index:
                        print(f"📧 Notebook belongs to [{account.index}] {account.email}")
            break

    print(f"💬 Asking: {question[:80]}{'...' if len(question) > 80 else ''}")
    print(f"📚 Notebook: {notebook_url[:60]}...")

    # Try API first (unless show_browser is explicitly requested)
    if not show_browser:
        print("🔌 Trying API...")
        result = await ask_notebooklm_api_async(question, notebook_url, account_index)
        if result["status"] == "success":
            print("✅ Got answer via API!")
            return result
        print(f"⚠️ API failed: {result['error']['message']}, falling back to browser...")

    # Fall back to browser
    return _ask_via_browser_sync(question, notebook_url, show_browser, auth)


def ask_notebooklm(question: str, notebook_url: str, show_browser: bool = False) -> dict:
    """Sync wrapper for ask_notebooklm_async."""
    return asyncio.run(ask_notebooklm_async(question, notebook_url, show_browser))


def _ask_via_browser_sync(question: str, notebook_url: str, show_browser: bool, auth: AuthManager) -> dict:
    """
    Ask a question to NotebookLM via browser automation.

    Returns:
        dict with status, answer, and optional error
    """
    client = AgentBrowserClient(session_id="notebooklm", headed=show_browser)

    try:
        client.connect()
    except AgentBrowserError as e:
        return {
            "status": "error",
            "error": e.to_dict(),
        }

    try:
        auth.restore_auth("google", client=client)

        # Navigate to notebook
        client.navigate(notebook_url)
        time.sleep(2)  # Allow page to load

        # Get initial snapshot
        snapshot = client.snapshot()

        # Check if auth is needed
        if client.check_auth(snapshot):
            return {
                "status": "error",
                "error": {
                    "code": "AUTH_REQUIRED",
                    "message": "Google login required",
                    "recovery": "Run: python scripts/run.py auth_manager.py setup"
                },
                "snapshot": snapshot[:500]
            }

        # Find input element
        print("⏳ Finding query input...")
        input_ref = find_input_ref(client, snapshot)

        if not input_ref:
            return {
                "status": "error",
                "error": {
                    "code": "ELEMENT_NOT_FOUND",
                    "message": "Cannot find query input on page",
                    "recovery": "Check notebook URL or view snapshot for diagnosis"
                },
                "snapshot": snapshot[:500]
            }

        # Type question and submit
        print("⌨️ Typing question...")
        client.fill(ref=input_ref, text=question)
        client.press_key("Enter")

        # Wait for answer
        print("⏳ Waiting for answer...")
        time.sleep(2)  # Initial wait

        answer = wait_for_answer(client, question, timeout=120)

        print("✅ Got answer!")
        auth.save_auth("google", client=client)

        return {
            "status": "success",
            "question": question,
            "answer": answer + FOLLOW_UP_REMINDER,
            "notebook_url": notebook_url
        }

    except AgentBrowserError as e:
        return {
            "status": "error",
            "error": e.to_dict()
        }
    finally:
        client.disconnect()


def main():
    parser = argparse.ArgumentParser(description='Ask NotebookLM a question')

    parser.add_argument('--question', required=True, help='Question to ask')
    parser.add_argument('--notebook-url', help='NotebookLM notebook URL')
    parser.add_argument('--notebook-id', help='Notebook ID from library')
    parser.add_argument('--show-browser', action='store_true', help='Show browser window')

    args = parser.parse_args()

    # Resolve notebook URL
    notebook_url = args.notebook_url

    if not notebook_url and args.notebook_id:
        library = NotebookLibrary()
        notebook = library.get_notebook(args.notebook_id)
        if notebook:
            notebook_url = notebook['url']
        else:
            print(f"❌ Notebook '{args.notebook_id}' not found")
            return 1

    if not notebook_url:
        library = NotebookLibrary()
        active = library.get_active_notebook()
        if active:
            notebook_url = active['url']
            print(f"📚 Using active notebook: {active['name']}")
        else:
            notebooks = library.list_notebooks()
            if notebooks:
                print("\n📚 Available notebooks:")
                for nb in notebooks:
                    mark = " [ACTIVE]" if nb.get('id') == library.active_notebook_id else ""
                    print(f"  {nb['id']}: {nb['name']}{mark}")
                print("\nSpecify with --notebook-id or set active:")
                print("python scripts/run.py notebook_manager.py activate --id ID")
            else:
                print("❌ No notebooks in library. Add one first:")
                print("python scripts/run.py notebook_manager.py add --url URL --name NAME --description DESC --topics TOPICS")
            return 1

    # Ask the question
    result = ask_notebooklm(
        question=args.question,
        notebook_url=notebook_url,
        show_browser=args.show_browser
    )

    if result["status"] == "success":
        print()
        print("=" * 60)
        print(f"Question: {args.question}")
        print("=" * 60)
        print()
        print(result["answer"])
        print()
        print("=" * 60)
        return 0
    else:
        error = result["error"]
        print()
        print(f"❌ [{error['code']}]: {error['message']}")
        print(f"🔧 Recovery: {error['recovery']}")
        if result.get("snapshot"):
            print(f"📄 Page state:\n{result['snapshot']}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/auth_manager.py

```python
#!/usr/bin/env python3
"""
Authentication Manager for nblm
Handles Google authentication using agent-browser
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from datetime import datetime, timedelta, timezone
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from typing import Optional

sys.path.insert(0, str(Path(__file__).parent))

from config import (
    DATA_DIR,
    AUTH_DIR,
    GOOGLE_AUTH_FILE,
    ZLIBRARY_AUTH_FILE,
    AGENT_BROWSER_SESSION_FILE,
    DEFAULT_SESSION_ID,
    AGENT_BROWSER_ACTIVITY_FILE,
    AGENT_BROWSER_WATCHDOG_PID_FILE,
    AGENT_BROWSER_IDLE_TIMEOUT_SECONDS
)
from agent_browser_client import AgentBrowserClient, AgentBrowserError
from account_manager import AccountManager, AccountInfo


def _pid_is_alive(pid: int) -> bool:
    """Check whether a PID is alive."""
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def get_watchdog_status() -> dict:
    """Return watchdog and daemon status details."""
    last_activity = None
    owner_pid = None
    if AGENT_BROWSER_ACTIVITY_FILE.exists():
        try:
            payload = json.loads(AGENT_BROWSER_ACTIVITY_FILE.read_text())
            last_activity = payload.get("timestamp")
            owner_pid = payload.get("owner_pid")
        except Exception:
            last_activity = None
            owner_pid = None

    idle_seconds = None
    if last_activity is not None:
        try:
            idle_seconds = max(0, time.time() - float(last_activity))
        except Exception:
            idle_seconds = None

    watchdog_pid = None
    if AGENT_BROWSER_WATCHDOG_PID_FILE.exists():
        try:
            watchdog_pid = int(AGENT_BROWSER_WATCHDOG_PID_FILE.read_text().strip())
        except Exception:
            watchdog_pid = None

    watchdog_alive = bool(watchdog_pid and _pid_is_alive(watchdog_pid))
    owner_alive = bool(owner_pid and _pid_is_alive(int(owner_pid)))
    daemon_running = AgentBrowserClient(session_id=DEFAULT_SESSION_ID)._daemon_is_running()

    return {
        "watchdog_pid": watchdog_pid,
        "watchdog_alive": watchdog_alive,
        "last_activity": last_activity,
        "idle_seconds": idle_seconds,
        "idle_timeout_seconds": AGENT_BROWSER_IDLE_TIMEOUT_SECONDS,
        "owner_pid": owner_pid,
        "owner_alive": owner_alive,
        "daemon_running": daemon_running
    }


NOTEBOOKLM_AUTH_TTL_DAYS = 10


class AuthManager:
    """Unified auth manager for multiple services"""

    SERVICES = {
        "google": {
            "file": GOOGLE_AUTH_FILE,
            "login_url": "https://notebooklm.google.com",
            "success_indicators": ["notebooklm", "notebook"]
        },
        "zlibrary": {
            "file": ZLIBRARY_AUTH_FILE,
            "login_url": "https://zh.zlib.li/",
            "success_indicators": ["logout", "退出"]
        }
    }

    def __init__(self):
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        AUTH_DIR.mkdir(parents=True, exist_ok=True)
        self.account_manager = AccountManager()
        # Ensure symlink is up-to-date after migration (silent)
        self._ensure_storage_state_symlink(quiet=True)

    def _get_service_config(self, service: str) -> dict:
        service = service or "google"
        if service not in self.SERVICES:
            raise ValueError(f"Unknown service: {service}")
        return self.SERVICES[service]

    def _auth_file(self, service: str) -> Path:
        service = service or "google"
        if service == "google":
            # Use active account from AccountManager
            auth_file = self.account_manager.get_active_auth_file()
            if auth_file:
                return auth_file
            # Fallback to legacy path if no accounts configured
            return GOOGLE_AUTH_FILE
        return self._get_service_config(service)["file"]

    def _auth_timestamp(self, auth_file: Path) -> str:
        try:
            return datetime.fromtimestamp(auth_file.stat().st_mtime).isoformat()
        except Exception:
            return "Unknown"

    def is_authenticated(self, service: str = "google") -> bool:
        """Check if service has valid saved auth"""
        info = self.get_auth_info(service)
        return bool(info.get("authenticated"))

    def get_auth_info(self, service: str = "google") -> dict:
        """Get authentication info for a service"""
        auth_file = self._auth_file(service)
        if not auth_file.exists():
            return {"authenticated": False}

        try:
            payload = json.loads(auth_file.read_text())
        except Exception:
            return {"authenticated": False}

        authenticated = bool(payload.get("cookies") or payload.get("origins"))
        timestamp = self._auth_timestamp(auth_file)
        return {
            "authenticated": authenticated,
            "timestamp": timestamp
        }

    def save_auth(self, service: str = "google", client: AgentBrowserClient = None) -> bool:
        """Save current browser state for service"""
        owns_client = False
        if client is None:
            client = AgentBrowserClient(session_id=self._load_session_id() or DEFAULT_SESSION_ID)
            client.connect()
            owns_client = True

        try:
            payload = client.get_storage_state()
            if not payload:
                return False
            auth_file = self._auth_file(service)
            auth_file.parent.mkdir(parents=True, exist_ok=True)
            auth_file.write_text(json.dumps(payload))
            self._save_session_id(client.session_id)
            return True
        except Exception:
            return False
        finally:
            if owns_client:
                client.disconnect()

    def restore_auth(self, service: str = "google", client: AgentBrowserClient = None) -> bool:
        """Restore saved auth state to browser"""
        auth_file = self._auth_file(service)
        if not auth_file.exists():
            return False

        try:
            payload = json.loads(auth_file.read_text())
        except Exception:
            return False

        owns_client = False
        if client is None:
            client = AgentBrowserClient(session_id=self._load_session_id() or DEFAULT_SESSION_ID)
            client.connect()
            owns_client = True

        try:
            return client.set_storage_state(payload)
        finally:
            if owns_client:
                client.disconnect()

    def _save_session_id(self, session_id: str):
        """Save session ID for future use"""
        AGENT_BROWSER_SESSION_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(AGENT_BROWSER_SESSION_FILE, 'w') as f:
            f.write(session_id)

    def _ensure_storage_state_symlink(self, quiet: bool = False):
        """Create symlink from storage_state.json -> active account file for notebooklm-py compatibility.

        The notebooklm-py library's download methods use Playwright internally and look for
        storage at NOTEBOOKLM_HOME/storage_state.json. This symlink ensures the library
        uses the active account's auth data.

        Args:
            quiet: If True, don't print status messages
        """
        storage_state_path = AUTH_DIR / "storage_state.json"

        # Get active account auth file
        active_auth_file = self.account_manager.get_active_auth_file()
        if not active_auth_file or not active_auth_file.exists():
            return

        # Remove existing symlink or file if it exists
        if storage_state_path.exists() or storage_state_path.is_symlink():
            storage_state_path.unlink()

        # Create symlink to active account file (need relative path)
        try:
            # Calculate relative path from AUTH_DIR to the account file
            rel_path = active_auth_file.relative_to(AUTH_DIR)
            storage_state_path.symlink_to(rel_path)
            if not quiet:
                print("   ✓ Updated storage_state.json symlink for notebooklm-py")
        except (OSError, ValueError) as e:
            # On Windows or if relative path fails, fall back to copying
            import shutil
            shutil.copy2(active_auth_file, storage_state_path)
            if not quiet:
                print("   ✓ Updated storage_state.json copy for notebooklm-py")

    def _load_session_id(self) -> str:
        """Load saved session ID"""
        if AGENT_BROWSER_SESSION_FILE.exists():
            with open(AGENT_BROWSER_SESSION_FILE) as f:
                return f.read().strip()
        return None

    def _snapshot_indicates_auth(self, service: str, snapshot: str, client: AgentBrowserClient) -> bool:
        if not snapshot:
            return False
        service_name = service or "google"
        snapshot_lower = snapshot.lower()
        if service_name == "google":
            if client.check_auth(snapshot):
                return False
        if service_name == "zlibrary":
            login_indicators = (
                "login",
                "log in",
                "sign in",
                "sign up",
                "register",
                "登录",
                "注册",
            )
            if any(indicator in snapshot_lower for indicator in login_indicators):
                return False
            indicators = self._get_service_config(service_name)["success_indicators"]
            if any(indicator in snapshot_lower for indicator in indicators):
                return True
            return True
        indicators = self._get_service_config(service_name)["success_indicators"]
        return any(indicator in snapshot_lower for indicator in indicators)

    def setup(self, service: str = "google", use_fresh_profile: bool = False):
        """Interactive authentication setup for specified service

        Args:
            service: Service to authenticate ("google" or "zlibrary")
            use_fresh_profile: If True, use a fresh browser profile to allow adding new accounts
        """
        # Default to google if not specified
        service = service or "google"

        # Use Patchright for Google auth (bypasses "browser not secure" check)
        if service == "google":
            return self._setup_google_with_patchright(use_fresh_profile=use_fresh_profile)

        # For other services, use agent-browser
        return self._setup_with_agent_browser(service)

    def _setup_google_with_patchright(self, use_fresh_profile: bool = False):
        """Setup Google auth using Patchright (anti-detection browser)

        IMPORTANT: Google authentication MUST use Patchright to bypass the
        "This browser or app may not be secure" blocking. Agent-browser uses
        Chrome for Testing which is detected as an automation browser.
        """
        try:
            from patchright_auth import authenticate_with_patchright
        except ImportError as e:
            print(f"❌ Patchright not available: {e}")
            print()
            print("   Google authentication requires Patchright (anti-detection browser).")
            print("   Chrome for Testing is blocked by Google's security checks.")
            print()
            print("   To install Patchright:")
            print("   pip install patchright && patchright install chromium")
            return False
        except Exception as e:
            print(f"❌ Patchright import error: {e}")
            print()
            print("   Please reinstall Patchright:")
            print("   pip install --upgrade patchright && patchright install chromium")
            return False

        try:
            success, email, storage_state = authenticate_with_patchright(
                use_fresh_profile=use_fresh_profile
            )
            if success and storage_state:
                if email:
                    # Check if account already exists
                    if self.account_manager.account_exists(email):
                        # Update existing account
                        existing = self.account_manager.get_account_by_email(email)
                        self.account_manager.update_account_credentials(existing.index, storage_state)
                        # Switch to this account
                        self.account_manager.switch_account(existing.index)
                        print(f"   ✓ Updated existing account: {email}")
                    else:
                        # Add new account
                        account = self.account_manager.add_account(email, storage_state)
                        print(f"   ✓ Added new account [{account.index}]: {email}")
                else:
                    # No email extracted - prompt user
                    email = input("   Enter your Google email: ").strip()
                    if self.account_manager.account_exists(email):
                        existing = self.account_manager.get_account_by_email(email)
                        self.account_manager.update_account_credentials(existing.index, storage_state)
                        self.account_manager.switch_account(existing.index)
                        print(f"   ✓ Updated existing account: {email}")
                    else:
                        account = self.account_manager.add_account(email, storage_state)
                        print(f"   ✓ Added new account [{account.index}]: {email}")

                self._ensure_storage_state_symlink()
            return success
        except Exception as e:
            print(f"❌ Patchright authentication failed: {e}")
            print()
            print("   Please ensure:")
            print("   1. Google Chrome is installed on your system")
            print("   2. Patchright is properly installed: pip install patchright")
            print("   3. Patchright browser is installed: patchright install chromium")
            return False

    def _setup_with_agent_browser(self, service: str):
        """Original setup using agent-browser"""
        service_config = self._get_service_config(service)
        print(f"🔐 Setting up {service} authentication...")
        print("   A browser window will open for you to log in.")
        print()

        client = AgentBrowserClient(session_id=DEFAULT_SESSION_ID, headed=True)

        try:
            client.connect()
            client.navigate(service_config["login_url"])
            time.sleep(2)

            snapshot = client.snapshot()

            if not self._snapshot_indicates_auth(service, snapshot, client):
                print("📄 Current page state:")
                print(snapshot[:1000])
                print()
                print("⏳ Please complete login in the browser window...")
                print("   (This script will wait for you to finish)")

                for _ in range(300):  # 5 minute timeout
                    time.sleep(2)
                    snapshot = client.snapshot()
                    if self._snapshot_indicates_auth(service, snapshot, client):
                        print()
                        print("✅ Authentication successful!")
                        self._save_session_id(client.session_id)
                        self.save_auth(service, client=client)
                        # Extract NotebookLM tokens and create symlink for notebooklm-py
                        if service == "google":
                            self._extract_and_save_tokens(client)
                            self._ensure_storage_state_symlink()
                        return True

                print()
                print("❌ Authentication timeout")
                return False

            print("✅ Already authenticated!")
            self._save_session_id(client.session_id)
            self.save_auth(service, client=client)
            # Extract NotebookLM tokens and create symlink for notebooklm-py
            if service == "google":
                self._extract_and_save_tokens(client)
                self._ensure_storage_state_symlink()
            return True

        except AgentBrowserError as e:
            print(f"❌ [{e.code}]: {e.message}")
            print(f"🔧 Recovery: {e.recovery}")
            return False
        finally:
            client.disconnect()

    def get_notebooklm_credentials(
        self,
        client: AgentBrowserClient = None,
        force_refresh: bool = False,
    ) -> dict:
        """Return NotebookLM auth token and cookie header, persisting if refreshed."""
        auth_file = self._auth_file("google")
        payload = {}
        if auth_file.exists():
            try:
                payload = json.loads(auth_file.read_text())
            except Exception:
                payload = {}

        env_token = os.environ.get("NOTEBOOKLM_AUTH_TOKEN")
        env_cookies = os.environ.get("NOTEBOOKLM_COOKIES")
        if env_token and env_cookies:
            return self._persist_notebooklm_credentials(auth_file, payload, env_token, env_cookies)

        cached_token = payload.get("notebooklm_auth_token")
        cached_cookies = payload.get("notebooklm_cookies")
        if cached_token and cached_cookies and not force_refresh:
            if self._notebooklm_credentials_fresh(payload):
                return {"auth_token": cached_token, "cookies": cached_cookies}

        http_credentials = None
        try:
            http_credentials = self._fetch_notebooklm_token_http(payload)
        except Exception:
            http_credentials = None

        if http_credentials:
            token, cookies = http_credentials
            return self._persist_notebooklm_credentials(auth_file, payload, token, cookies)

        if cached_token and cached_cookies and not force_refresh:
            return {"auth_token": cached_token, "cookies": cached_cookies}

        extracted = None
        owns_client = False
        if client is None:
            client = AgentBrowserClient(session_id=self._load_session_id() or DEFAULT_SESSION_ID)
            client.connect()
            owns_client = True

        try:
            self.restore_auth("google", client=client)
            extracted = self._extract_notebooklm_credentials(client)
        except Exception:
            extracted = None
        finally:
            if owns_client:
                client.disconnect()

        if extracted:
            token, cookies = extracted
            return self._persist_notebooklm_credentials(auth_file, payload, token, cookies)

        if cached_token and cached_cookies:
            return {"auth_token": cached_token, "cookies": cached_cookies}

        if self.setup(service="google"):
            try:
                payload = json.loads(auth_file.read_text())
            except Exception:
                payload = {}
            http_credentials = None
            try:
                http_credentials = self._fetch_notebooklm_token_http(payload)
            except Exception:
                http_credentials = None
            if http_credentials:
                token, cookies = http_credentials
                return self._persist_notebooklm_credentials(auth_file, payload, token, cookies)

            extracted = None
            client = AgentBrowserClient(session_id=self._load_session_id() or DEFAULT_SESSION_ID)
            client.connect()
            try:
                self.restore_auth("google", client=client)
                extracted = self._extract_notebooklm_credentials(client)
            except Exception:
                extracted = None
            finally:
                client.disconnect()
            if extracted:
                token, cookies = extracted
                return self._persist_notebooklm_credentials(auth_file, payload, token, cookies)

            token = payload.get("notebooklm_auth_token")
            cookies = payload.get("notebooklm_cookies")
            if token and cookies:
                return {"auth_token": token, "cookies": cookies}

        raise RuntimeError(
            "NotebookLM auth token or cookies unavailable. "
            "Run: python scripts/run.py auth_manager.py setup"
        )

    @staticmethod
    def _extract_notebooklm_token_from_html(html: str) -> Optional[str]:
        if not html:
            return None
        candidates = [html]
        if '\\"' in html:
            candidates.append(html.replace('\\"', '"'))
        patterns = [
            r'"SNlM0e"\s*:\s*"([^"]+)"',
            r'SNlM0e"\s*,\s*"([^"]+)"',
        ]
        for candidate in candidates:
            for pattern in patterns:
                match = re.search(pattern, candidate)
                if match:
                    token = match.group(1)
                    return token.replace("\\u003d", "=")
        return None

    @staticmethod
    def _notebooklm_credentials_fresh(payload: dict) -> bool:
        updated_at = payload.get("notebooklm_updated_at")
        if not updated_at:
            return False
        try:
            timestamp = datetime.fromisoformat(updated_at)
        except Exception:
            return False
        if timestamp.tzinfo is None:
            timestamp = timestamp.replace(tzinfo=timezone.utc)
        age = datetime.now(timezone.utc) - timestamp
        return age <= timedelta(days=NOTEBOOKLM_AUTH_TTL_DAYS)

    @staticmethod
    def _filter_cookies_for_domains(cookies: list, substrings: list) -> list:
        filtered = []
        for cookie in cookies or []:
            domain = (cookie.get("domain") or "").lower()
            if any(sub in domain for sub in substrings):
                filtered.append(cookie)
        return filtered

    def _fetch_notebooklm_token_http(self, payload: dict) -> Optional[tuple]:
        cookies = payload.get("cookies") or []
        filtered = self._filter_cookies_for_domains(cookies, ["google", "notebooklm"])
        cookie_header = self._build_cookie_header(filtered)
        if not cookie_header:
            return None
        request = Request(
            "https://notebooklm.google.com/",
            headers={
                "Cookie": cookie_header,
                "User-Agent": (
                    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/120.0.0.0 Safari/537.36"
                ),
            },
        )
        try:
            with urlopen(request, timeout=15) as response:
                final_url = response.geturl() or ""
                html = response.read().decode("utf-8", errors="replace")
        except (URLError, HTTPError, ValueError, TimeoutError):
            return None
        if "notebooklm.google.com" not in final_url:
            return None
        if "accounts.google.com" in html or "Sign in" in html:
            return None
        token = self._extract_notebooklm_token_from_html(html)
        if not token:
            return None
        return token, cookie_header

    @staticmethod
    def _build_cookie_header(cookies: list) -> str:
        pairs = []
        for cookie in cookies or []:
            name = cookie.get("name")
            value = cookie.get("value")
            if name is None or value is None:
                continue
            pairs.append(f"{name}={value}")
        return "; ".join(pairs)

    @staticmethod
    def _persist_notebooklm_credentials(auth_file: Path, payload: dict, token: str, cookies: str) -> dict:
        payload["notebooklm_auth_token"] = token
        payload["notebooklm_cookies"] = cookies
        payload["notebooklm_updated_at"] = datetime.now(timezone.utc).isoformat()
        auth_file.parent.mkdir(parents=True, exist_ok=True)
        auth_file.write_text(json.dumps(payload))
        return {"auth_token": token, "cookies": cookies}

    def _extract_notebooklm_credentials(self, client: AgentBrowserClient):
        login_url = self._get_service_config("google")["login_url"]
        try:
            client.navigate(login_url)
        except Exception:
            pass

        token = client.evaluate("window.WIZ_global_data?.SNlM0e")
        cookie_list = client.get_cookies(login_url)
        cookie_header = self._build_cookie_header(cookie_list)
        if not token or not cookie_header:
            return None
        return token, cookie_header

    def _extract_notebooklm_tokens_from_page(self, client: AgentBrowserClient) -> dict:
        """Extract csrf_token and session_id from NotebookLM page via JavaScript."""
        js_code = """
            (() => {
                const scripts = document.querySelectorAll('script');
                let csrf = null, session = null;
                for (const s of scripts) {
                    const text = s.textContent || '';
                    const csrfMatch = text.match(/SNlM0e['"\\s:]+['"]([^'"]+)['"]/);
                    const sessionMatch = text.match(/FdrFJe['"\\s:]+['"]([^'"]+)['"]/);
                    if (csrfMatch) csrf = csrfMatch[1];
                    if (sessionMatch) session = sessionMatch[1];
                }
                // Also try WIZ_global_data
                if (!csrf && window.WIZ_global_data?.SNlM0e) {
                    csrf = window.WIZ_global_data.SNlM0e;
                }
                if (!session && window.WIZ_global_data?.FdrFJe) {
                    session = window.WIZ_global_data.FdrFJe;
                }
                return { csrf_token: csrf, session_id: session };
            })()
        """
        result = client.evaluate(js_code)
        if not result:
            return {"csrf_token": None, "session_id": None}
        return result

    def _extract_and_save_tokens(self, client: AgentBrowserClient) -> None:
        """Navigate to NotebookLM if needed and extract/save tokens."""
        try:
            # Check current URL - if not on NotebookLM, navigate there
            current_url = client.get_current_url() if hasattr(client, 'get_current_url') else ""
            if "notebooklm.google.com" not in current_url:
                print("   ⏳ Navigating to NotebookLM to extract API tokens...")
                client.navigate("https://notebooklm.google.com")
                time.sleep(3)  # Wait for page to load

            tokens = self._extract_notebooklm_tokens_from_page(client)
            if tokens.get("csrf_token") and tokens.get("session_id"):
                auth_file = self._auth_file("google")
                payload = json.loads(auth_file.read_text())
                payload["csrf_token"] = tokens["csrf_token"]
                payload["session_id"] = tokens["session_id"]
                payload["extracted_at"] = datetime.now(timezone.utc).isoformat()
                auth_file.write_text(json.dumps(payload))
                print("   ✓ Extracted NotebookLM API tokens")
            else:
                print("   ⚠ Could not extract API tokens (missing csrf_token or session_id)")
        except Exception as e:
            print(f"   ⚠ Could not extract API tokens: {e}")

    def refresh_notebooklm_tokens(self) -> dict:
        """Silently refresh csrf_token and session_id using stored cookies."""
        auth_file = self._auth_file("google")
        if not auth_file.exists():
            raise RuntimeError("No Google auth file found")

        try:
            payload = json.loads(auth_file.read_text())
        except Exception:
            raise RuntimeError("Invalid Google auth file")

        client = AgentBrowserClient(session_id=self._load_session_id() or DEFAULT_SESSION_ID)

        try:
            client.connect()

            # Restore cookies
            if payload.get("cookies"):
                client.set_storage_state({"cookies": payload["cookies"]})

            # Navigate to NotebookLM
            client.navigate("https://notebooklm.google.com")
            time.sleep(3)

            # Check if still authenticated
            snapshot = client.snapshot()
            if client.check_auth(snapshot):
                raise RuntimeError("Session expired, re-authentication required")

            # Extract fresh tokens
            tokens = self._extract_notebooklm_tokens_from_page(client)

            if not tokens.get("csrf_token") or not tokens.get("session_id"):
                raise RuntimeError("Failed to extract NotebookLM tokens from page")

            # Update auth file with new tokens
            payload["csrf_token"] = tokens["csrf_token"]
            payload["session_id"] = tokens["session_id"]
            payload["extracted_at"] = datetime.now(timezone.utc).isoformat()

            auth_file.write_text(json.dumps(payload))

            return tokens

        finally:
            client.disconnect()

    def validate(self, service: str = "google") -> bool:
        """Validate current authentication is still valid"""
        print("🔍 Validating authentication...")

        session_id = self._load_session_id()
        if not session_id:
            print("❌ No saved session")
            return False

        client = AgentBrowserClient(session_id=session_id)

        try:
            client.connect()
            self.restore_auth(service, client=client)
            client.navigate(self._get_service_config(service)["login_url"])
            time.sleep(2)

            snapshot = client.snapshot()

            if self._snapshot_indicates_auth(service, snapshot, client):
                print("✅ Authentication valid")
                self.save_auth(service, client=client)
                return True

            print("❌ Authentication expired")
            return False

        except AgentBrowserError as e:
            print(f"⚠️ Validation error: {e.message}")
            return False
        finally:
            client.disconnect()

    def clear(self, service: str = None):
        """Clear authentication data"""
        print("🧹 Clearing authentication data...")

        if service:
            auth_file = self._auth_file(service)
            if auth_file.exists():
                auth_file.unlink()
                print(f"   ✓ Removed {auth_file.name}")
        else:
            for config in self.SERVICES.values():
                auth_file = config["file"]
                if auth_file.exists():
                    auth_file.unlink()
                    print(f"   ✓ Removed {auth_file.name}")

            if AGENT_BROWSER_SESSION_FILE.exists():
                AGENT_BROWSER_SESSION_FILE.unlink()
                print("   ✓ Removed session_id")

        print("✅ Authentication data cleared")
        print("   Note: Browser profile preserved for future sessions.")

    def status(self, service: str = None):
        """Show current authentication status"""
        print("🔐 Authentication Status")
        print("=" * 40)

        # Show active account for Google
        if service is None or service == "google":
            active = self.account_manager.get_active_account()
            if active:
                print(f"Active Account: [{active.index}] {active.email}")
            else:
                accounts = self.account_manager.list_accounts()
                if accounts:
                    print("Active Account: None selected")
                else:
                    print("Active Account: No accounts configured")
            print()

        services = [service] if service else list(self.SERVICES.keys())
        for service_name in services:
            info = self.get_auth_info(service_name)
            print(f"Service: {service_name}")
            if info.get("authenticated"):
                print("   Status: ✅ Authenticated")
                print(f"   Since: {info.get('timestamp', 'Unknown')}")
            else:
                print("   Status: ❌ Not authenticated")
                print(f"   Run: python scripts/run.py auth_manager.py setup --service {service_name}")

        session_id = self._load_session_id()
        if session_id:
            print(f"   Session: {session_id}")

    def watchdog_status(self):
        """Show watchdog and daemon status"""
        status = get_watchdog_status()
        print("🧭 Watchdog Status")
        print("=" * 40)
        print(f"   Daemon running: {'✅' if status['daemon_running'] else '❌'}")
        print(f"   Watchdog PID: {status['watchdog_pid'] or 'None'}")
        print(f"   Watchdog alive: {'✅' if status['watchdog_alive'] else '❌'}")
        print(f"   Owner PID: {status['owner_pid'] or 'None'}")
        print(f"   Owner alive: {'✅' if status['owner_alive'] else '❌'}")
        if status["idle_seconds"] is not None:
            idle = int(status["idle_seconds"])
            timeout = int(status["idle_timeout_seconds"])
            remaining = max(0, timeout - idle)
            print(f"   Idle seconds: {idle}")
            print(f"   Idle timeout: {timeout}")
            print(f"   Time remaining: {remaining}")
        else:
            print("   Idle seconds: Unknown")

    def stop_daemon(self) -> bool:
        """Stop the agent-browser daemon for the saved session"""
        session_id = self._load_session_id() or DEFAULT_SESSION_ID
        client = AgentBrowserClient(session_id=session_id)
        stopped = client.shutdown()
        if stopped:
            print("✅ Daemon stopped")
        else:
            print("ℹ️ No daemon running")
        return stopped

    def handle_accounts_command(self, action: str, identifier: str = None):
        """Handle accounts subcommand actions."""
        if action == "list":
            self._accounts_list()
        elif action == "add":
            self._accounts_add()
        elif action == "switch":
            if not identifier:
                print("❌ Error: Provide account index or email")
                print("   Usage: auth_manager.py accounts switch <index|email>")
                return False
            self._accounts_switch(identifier)
        elif action == "remove":
            if not identifier:
                print("❌ Error: Provide account index or email")
                print("   Usage: auth_manager.py accounts remove <index|email>")
                return False
            self._accounts_remove(identifier)
        elif action == "reauth":
            if not identifier:
                print("❌ Error: Provide account index or email")
                print("   Usage: auth_manager.py accounts reauth <index|email>")
                return False
            self._accounts_reauth(identifier)
        else:
            print(f"❌ Unknown accounts action: {action}")
            return False
        return True

    def _accounts_list(self):
        """List all accounts."""
        accounts = self.account_manager.list_accounts()
        active = self.account_manager.get_active_account()

        if not accounts:
            print("📧 No Google accounts configured")
            print("   Run: python scripts/run.py auth_manager.py accounts add")
            return

        print("📧 Google Accounts:")
        for acc in accounts:
            is_active = " (active)" if active and acc.index == active.index else ""
            print(f"  [{acc.index}] {acc.email}{is_active}")
            print(f"      Added: {acc.added_at[:10] if acc.added_at else 'Unknown'}")

    def _accounts_add(self):
        """Add a new account via authentication."""
        print("🔐 Adding new Google account...")
        # Use fresh profile to force account selection instead of auto-login
        success = self.setup(service="google", use_fresh_profile=True)
        if success:
            active = self.account_manager.get_active_account()
            if active:
                print(f"✅ Account ready: [{active.index}] {active.email}")

    def _accounts_switch(self, identifier: str):
        """Switch active account and update active notebook."""
        try:
            account = self.account_manager.switch_account(identifier)
            print(f"✅ Switched to: [{account.index}] {account.email}")
            # Update symlink to point to new active account
            self._ensure_storage_state_symlink(quiet=True)

            # Switch active notebook to one belonging to the new account
            self._switch_active_notebook_for_account(account.index)
        except ValueError as e:
            print(f"❌ {e}")
            print("   Run: auth_manager.py accounts list")

    def _switch_active_notebook_for_account(self, account_index: int):
        """Switch active notebook to one belonging to the specified account."""
        from notebook_manager import NotebookLibrary

        library = NotebookLibrary()
        notebooks = library.list_notebooks_for_account(account_index)

        if notebooks:
            # Activate the first notebook for this account
            first_notebook = notebooks[0]
            notebook_id = first_notebook.get('id') or first_notebook.get('notebooklm_id')
            if notebook_id and notebook_id in library.notebooks:
                library.active_notebook_id = notebook_id
                library._save_library()
                print(f"   📓 Active notebook: {first_notebook.get('name', notebook_id)}")
        else:
            # No notebooks for this account - clear active notebook
            if library.active_notebook_id:
                library.active_notebook_id = None
                library._save_library()
                print("   📓 No notebooks for this account")

    def _accounts_remove(self, identifier: str):
        """Remove an account."""
        # Get account info before removal for display
        accounts = self.account_manager.list_accounts()
        target = None
        for acc in accounts:
            if str(acc.index) == str(identifier) or acc.email.lower() == identifier.lower():
                target = acc
                break

        if not target:
            print(f"❌ Account not found: {identifier}")
            return

        print("⚠️ Dangerous operation detected!")
        print("Operation: Remove account credentials")
        print(f"Target account: {target.email}")
        print("Risk: Credentials will be deleted")
        print()
        confirm = input("Are you sure you want to continue? [y/N]: ").strip().lower()

        if confirm not in ("y", "yes"):
            print("❌ Cancelled")
            return

        if self.account_manager.remove_account(identifier):
            print(f"✅ Removed account: {target.email}")
        else:
            print(f"❌ Failed to remove account")

    def _accounts_reauth(self, identifier: str):
        """Re-authenticate an existing account."""
        # Find the account
        accounts = self.account_manager.list_accounts()
        target = None
        for acc in accounts:
            if str(acc.index) == str(identifier) or acc.email.lower() == identifier.lower():
                target = acc
                break

        if not target:
            print(f"❌ Account not found: {identifier}")
            return

        print(f"🔐 Re-authenticating: {target.email}")
        print("   Please log in with this specific account in the browser.")

        # Switch to this account first
        self.account_manager.switch_account(target.index)

        # Run auth
        success = self.setup(service="google")
        if success:
            print(f"✅ Re-authenticated: [{target.index}] {target.email}")


def main():
    parser = argparse.ArgumentParser(description='Manage NotebookLM authentication')
    subparsers = parser.add_subparsers(dest='command', help='Command to run')

    # Service choices for reuse
    service_choices = list(AuthManager.SERVICES.keys())

    # Subcommands with --service option
    setup_parser = subparsers.add_parser('setup', help='Setup authentication')
    setup_parser.add_argument('--service', choices=service_choices,
                              help='Auth service (default: google)')
    setup_parser.add_argument('--fresh', action='store_true',
                              help='Use fresh browser profile (forces account selection)')

    status_parser = subparsers.add_parser('status', help='Show authentication status')
    status_parser.add_argument('--service', choices=service_choices,
                               help='Auth service (default: all)')

    validate_parser = subparsers.add_parser('validate', help='Validate authentication')
    validate_parser.add_argument('--service', choices=service_choices,
                                 help='Auth service (default: google)')

    reauth_parser = subparsers.add_parser('reauth', help='Re-authenticate (uses fresh profile)')
    reauth_parser.add_argument('--service', choices=service_choices,
                               help='Auth service (default: google)')

    clear_parser = subparsers.add_parser('clear', help='Clear authentication data')
    clear_parser.add_argument('--service', choices=service_choices,
                              help='Auth service (default: all)')

    subparsers.add_parser('stop-daemon', help='Stop browser daemon')
    subparsers.add_parser('watchdog-status', help='Show watchdog status')

    # New accounts subcommand
    accounts_parser = subparsers.add_parser('accounts', help='Manage multiple Google accounts')
    accounts_parser.add_argument('action', choices=['list', 'add', 'switch', 'remove', 'reauth'],
                                 help='Account action')
    accounts_parser.add_argument('identifier', nargs='?', help='Account index or email')

    args = parser.parse_args()
    auth = AuthManager()

    if args.command == 'accounts':
        success = auth.handle_accounts_command(args.action, args.identifier)
        sys.exit(0 if success else 1)
    elif args.command == 'setup':
        success = auth.setup(service=args.service, use_fresh_profile=args.fresh)
        sys.exit(0 if success else 1)
    elif args.command == 'status':
        auth.status(service=args.service)
    elif args.command == 'validate':
        success = auth.validate(service=args.service or "google")
        sys.exit(0 if success else 1)
    elif args.command == 'reauth':
        service = args.service or "google"
        auth.clear(service=None if args.service is None else service)
        # Always use fresh profile for reauth to force account selection
        success = auth.setup(service=service, use_fresh_profile=True)
        sys.exit(0 if success else 1)
    elif args.command == 'clear':
        auth.clear(service=args.service)
    elif args.command == 'stop-daemon':
        success = auth.stop_daemon()
        sys.exit(0 if success else 1)
    elif args.command == 'watchdog-status':
        auth.watchdog_status()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/cleanup_manager.py

```python
#!/usr/bin/env python3
"""
Cleanup Manager for nblm
Manages cleanup of skill data and browser state
"""

import shutil
import argparse
from pathlib import Path
from typing import Dict, List, Any


class CleanupManager:
    """
    Manages cleanup of NotebookLM skill data

    Features:
    - Preview what will be deleted
    - Selective cleanup options
    - Library preservation
    - Safe deletion with confirmation
    """

    def __init__(self):
        """Initialize the cleanup manager"""
        # Skill directory paths
        self.skill_dir = Path(__file__).parent.parent
        self.data_dir = self.skill_dir / "data"

    def get_cleanup_paths(self, preserve_library: bool = False) -> Dict[str, Any]:
        """
        Get paths that would be cleaned up

        Args:
            preserve_library: Keep library.json if True

        Returns:
            Dict with paths and sizes

        Note: .venv is NEVER deleted - it's part of the skill infrastructure
        """
        paths = {
            'agent_browser': [],
            'library': [],
            'auth': [],
            'other': []
        }

        total_size = 0

        if self.data_dir.exists():
            # agent-browser session data
            agent_browser_dir = self.data_dir / "agent_browser"
            if agent_browser_dir.exists():
                for item in agent_browser_dir.iterdir():
                    size = self._get_size(item)
                    paths['agent_browser'].append({
                        'path': str(item),
                        'size': size,
                        'type': 'dir' if item.is_dir() else 'file'
                    })
                    total_size += size

            # Library (unless preserved)
            if not preserve_library:
                library_file = self.data_dir / "library.json"
                if library_file.exists():
                    size = library_file.stat().st_size
                    paths['library'].append({
                        'path': str(library_file),
                        'size': size,
                        'type': 'file'
                    })
                    total_size += size

            # Auth info
            auth_dir = self.data_dir / "auth"
            if auth_dir.exists():
                for item in auth_dir.iterdir():
                    size = self._get_size(item)
                    paths['auth'].append({
                        'path': str(item),
                        'size': size,
                        'type': 'dir' if item.is_dir() else 'file'
                    })
                    total_size += size

            # Legacy auth info file (pre multi-service)
            auth_info = self.data_dir / "auth_info.json"
            if auth_info.exists():
                size = auth_info.stat().st_size
                paths['auth'].append({
                    'path': str(auth_info),
                    'size': size,
                    'type': 'file'
                })
                total_size += size

            # Other files in data dir (but NEVER .venv!)
            for item in self.data_dir.iterdir():
                if item.name not in ['agent_browser', 'library.json', 'auth', 'auth_info.json']:
                    size = self._get_size(item)
                    paths['other'].append({
                        'path': str(item),
                        'size': size,
                        'type': 'dir' if item.is_dir() else 'file'
                    })
                    total_size += size

        return {
            'categories': paths,
            'total_size': total_size,
            'total_items': sum(len(items) for items in paths.values())
        }

    def _get_size(self, path: Path) -> int:
        """Get size of file or directory in bytes"""
        if path.is_file():
            return path.stat().st_size
        elif path.is_dir():
            total = 0
            try:
                for item in path.rglob('*'):
                    if item.is_file():
                        total += item.stat().st_size
            except Exception:
                pass
            return total
        return 0

    def _format_size(self, size: int) -> str:
        """Format size in human-readable form"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"

    def perform_cleanup(
        self,
        preserve_library: bool = False,
        dry_run: bool = False
    ) -> Dict[str, Any]:
        """
        Perform the actual cleanup

        Args:
            preserve_library: Keep library.json if True
            dry_run: Preview only, don't delete

        Returns:
            Dict with cleanup results
        """
        cleanup_data = self.get_cleanup_paths(preserve_library)
        deleted_items = []
        failed_items = []
        deleted_size = 0

        if dry_run:
            return {
                'dry_run': True,
                'would_delete': cleanup_data['total_items'],
                'would_free': cleanup_data['total_size']
            }

        # Perform deletion
        for category, items in cleanup_data['categories'].items():
            for item_info in items:
                path = Path(item_info['path'])
                try:
                    if path.exists():
                        if path.is_dir():
                            shutil.rmtree(path)
                        else:
                            path.unlink()
                        deleted_items.append(str(path))
                        deleted_size += item_info['size']
                        print(f"  ✅ Deleted: {path.name}")
                except Exception as e:
                    failed_items.append({
                        'path': str(path),
                        'error': str(e)
                    })
                    print(f"  ❌ Failed: {path.name} ({e})")

        return {
            'deleted_items': deleted_items,
            'failed_items': failed_items,
            'deleted_size': deleted_size,
            'deleted_count': len(deleted_items),
            'failed_count': len(failed_items)
        }

    def print_cleanup_preview(self, preserve_library: bool = False):
        """Print a preview of what will be cleaned"""
        data = self.get_cleanup_paths(preserve_library)

        print("\n🔍 Cleanup Preview")
        print("=" * 60)

        for category, items in data['categories'].items():
            if items:
                print(f"\n📁 {category.replace('_', ' ').title()}:")
                for item in items:
                    path = Path(item['path'])
                    size_str = self._format_size(item['size'])
                    type_icon = "📂" if item['type'] == 'dir' else "📄"
                    print(f"  {type_icon} {path.name:<30} {size_str:>10}")

        print("\n" + "=" * 60)
        print(f"Total items: {data['total_items']}")
        print(f"Total size: {self._format_size(data['total_size'])}")

        if preserve_library:
            print("\n📚 Library will be preserved")

        print("\nThis preview shows what would be deleted.")
        print("Use --confirm to actually perform the cleanup.")


def main():
    """Command-line interface for cleanup management"""
    parser = argparse.ArgumentParser(
        description='Clean up NotebookLM skill data',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Preview what will be deleted
  python cleanup_manager.py

  # Perform cleanup (delete everything)
  python cleanup_manager.py --confirm

  # Cleanup but keep library
  python cleanup_manager.py --confirm --preserve-library

  # Force cleanup without preview
  python cleanup_manager.py --confirm --force
        """
    )

    parser.add_argument(
        '--confirm',
        action='store_true',
        help='Actually perform the cleanup (without this, only preview)'
    )

    parser.add_argument(
        '--preserve-library',
        action='store_true',
        help='Keep the notebook library (library.json)'
    )

    parser.add_argument(
        '--force',
        action='store_true',
        help='Skip confirmation prompt'
    )

    args = parser.parse_args()

    # Initialize manager
    manager = CleanupManager()

    if args.confirm:
        # Show preview first unless forced
        if not args.force:
            manager.print_cleanup_preview(args.preserve_library)

            print("\n⚠️  WARNING: This will delete the files shown above!")
            print("   Note: .venv is preserved (part of skill infrastructure)")
            response = input("Are you sure? (yes/no): ")

            if response.lower() != 'yes':
                print("Cleanup cancelled.")
                return

        # Perform cleanup
        print("\n🗑️ Performing cleanup...")
        result = manager.perform_cleanup(args.preserve_library, dry_run=False)

        print(f"\n✅ Cleanup complete!")
        print(f"  Deleted: {result['deleted_count']} items")
        print(f"  Freed: {manager._format_size(result['deleted_size'])}")

        if result['failed_count'] > 0:
            print(f"  ⚠️ Failed: {result['failed_count']} items")

    else:
        # Just show preview
        manager.print_cleanup_preview(args.preserve_library)
        print("\n💡 Note: Virtual environment (.venv) is never deleted")
        print("   It's part of the skill infrastructure, not user data")


if __name__ == "__main__":
    main()
```

### scripts/config.py

```python
"""
Configuration for nblm
Centralizes constants, selectors, and paths
"""

from pathlib import Path
import os
import tempfile

# Paths
SKILL_DIR = Path(__file__).parent.parent
DATA_DIR = SKILL_DIR / "data"
AUTH_INFO_FILE = DATA_DIR / "auth_info.json"
AUTH_DIR = DATA_DIR / "auth"
GOOGLE_AUTH_FILE = AUTH_DIR / "google.json"
ZLIBRARY_AUTH_FILE = AUTH_DIR / "zlibrary.json"
LIBRARY_FILE = DATA_DIR / "library.json"

# Multi-account Google auth structure
GOOGLE_AUTH_DIR = AUTH_DIR / "google"
GOOGLE_AUTH_INDEX = GOOGLE_AUTH_DIR / "index.json"

# Legacy path (for migration detection)
GOOGLE_AUTH_FILE_LEGACY = AUTH_DIR / "google.json"

# Set NOTEBOOKLM_HOME to use our auth directory for notebooklm-py
# This ensures download methods find our storage_state.json
os.environ.setdefault("NOTEBOOKLM_HOME", str(AUTH_DIR))

# Agent-browser configuration
AGENT_BROWSER_PROFILE_DIR = DATA_DIR / "agent_browser" / "profile"
AGENT_BROWSER_SESSION_FILE = DATA_DIR / "agent_browser" / "session_id"
AGENT_BROWSER_SOCKET_DIR = Path(tempfile.gettempdir())
DEFAULT_SESSION_ID = "notebooklm"
AGENT_BROWSER_ACTIVITY_FILE = DATA_DIR / "agent_browser" / "last_activity.json"
AGENT_BROWSER_WATCHDOG_PID_FILE = DATA_DIR / "agent_browser" / "watchdog.pid"
AGENT_BROWSER_STATE_FILE = DATA_DIR / "agent_browser" / "storage_state.json"
AGENT_BROWSER_IDLE_TIMEOUT_SECONDS = int(
    os.environ.get("AGENT_BROWSER_IDLE_TIMEOUT_SECONDS", "600")
)
AGENT_BROWSER_WATCHDOG_INTERVAL_SECONDS = int(
    os.environ.get("AGENT_BROWSER_WATCHDOG_INTERVAL_SECONDS", "30")
)

# NotebookLM token staleness threshold
NOTEBOOKLM_TOKEN_STALENESS_DAYS = 7

# NotebookLM Selectors
QUERY_INPUT_SELECTORS = [
    "textarea.query-box-input",  # Primary
    'textarea[aria-label="Feld für Anfragen"]',  # Fallback German
    'textarea[aria-label="Input for queries"]',  # Fallback English
]

RESPONSE_SELECTORS = [
    ".to-user-container .message-text-content",  # Primary
    "[data-message-author='bot']",
    "[data-message-author='assistant']",
]

# Timeouts
LOGIN_TIMEOUT_MINUTES = 10
QUERY_TIMEOUT_SECONDS = 120
PAGE_LOAD_TIMEOUT = 30000
```

### scripts/daemon_watchdog.py

```python
#!/usr/bin/env python3
"""
Idle watchdog for agent-browser daemon.
Stops the daemon after inactivity or when the owner PID exits.
"""

import json
import os
import time
from pathlib import Path

from agent_browser_client import AgentBrowserClient
from config import (
    AGENT_BROWSER_ACTIVITY_FILE,
    AGENT_BROWSER_IDLE_TIMEOUT_SECONDS,
    AGENT_BROWSER_WATCHDOG_INTERVAL_SECONDS,
    AGENT_BROWSER_WATCHDOG_PID_FILE,
    DEFAULT_SESSION_ID,
)


def pid_is_alive(pid: int) -> bool:
    """Return True if the PID exists."""
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def read_last_activity(path: Path):
    """Return (timestamp, owner_pid) if available."""
    if not path.exists():
        return None, None

    try:
        payload = json.loads(path.read_text())
    except Exception:
        return None, None

    timestamp = payload.get("timestamp")
    owner_pid = payload.get("owner_pid")
    return timestamp, owner_pid


def resolve_owner_pid(current_owner_pid, file_owner_pid):
    """Prefer the latest owner PID from the activity file."""
    if file_owner_pid is not None:
        try:
            return int(file_owner_pid)
        except Exception:
            return current_owner_pid
    return current_owner_pid


def should_shutdown(last_activity, idle_timeout: int, owner_pid):
    """Determine whether the daemon should be stopped."""
    if owner_pid is not None and not pid_is_alive(int(owner_pid)):
        return True

    if last_activity is None:
        return False

    return (time.time() - float(last_activity)) >= idle_timeout


def write_pid_file():
    """Write watchdog PID to disk."""
    try:
        AGENT_BROWSER_WATCHDOG_PID_FILE.parent.mkdir(parents=True, exist_ok=True)
        AGENT_BROWSER_WATCHDOG_PID_FILE.write_text(str(os.getpid()))
    except Exception:
        pass


def clear_pid_file():
    """Remove watchdog PID file if present."""
    try:
        if AGENT_BROWSER_WATCHDOG_PID_FILE.exists():
            AGENT_BROWSER_WATCHDOG_PID_FILE.unlink()
    except Exception:
        pass


def main():
    write_pid_file()

    session_id = os.environ.get("AGENT_BROWSER_SESSION", DEFAULT_SESSION_ID)
    owner_pid_env = os.environ.get("AGENT_BROWSER_OWNER_PID")
    owner_pid = None
    if owner_pid_env and owner_pid_env.isdigit():
        owner_pid = int(owner_pid_env)

    try:
        while True:
            last_activity, file_owner_pid = read_last_activity(AGENT_BROWSER_ACTIVITY_FILE)
            owner_pid = resolve_owner_pid(owner_pid, file_owner_pid)

            if should_shutdown(last_activity, AGENT_BROWSER_IDLE_TIMEOUT_SECONDS, owner_pid):
                client = AgentBrowserClient(session_id=session_id)
                client.shutdown()
                return

            time.sleep(AGENT_BROWSER_WATCHDOG_INTERVAL_SECONDS)
    finally:
        clear_pid_file()


if __name__ == "__main__":
    main()
```

### scripts/init_platform.py

```python
#!/usr/bin/env python3
"""
Platform initializer for nblm skill.
Generates platform-specific configuration files for various AI coding assistants.
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Optional

# Platform configurations
# symlink_path: path relative to ~ where symlink to nblm should be created (Unix only)
PLATFORMS = {
    "claude": {
        "name": "Claude Code",
        "root": ".claude",
        "skill_path": "skills/nblm",
        "filename": "SKILL.md",
        "description": "Claude Code (.claude/skills/)",
        "frontmatter": True,
        "symlink_path": ".claude/skills/nblm",
    },
    "cursor": {
        "name": "Cursor",
        "root": ".cursor",
        "skill_path": "commands",
        "filename": "nblm.md",
        "description": "Cursor (.cursor/commands/)",
        "frontmatter": False,
        "symlink_path": ".cursor/skills/nblm",
    },
    "codex": {
        "name": "Codex",
        "root": ".codex",
        "skill_path": "skills/nblm",
        "filename": "SKILL.md",
        "description": "Codex (.codex/skills/)",
        "frontmatter": True,
        "symlink_path": ".codex/skills/nblm",
    },
    "antigravity": {
        "name": "Antigravity",
        "root": ".agent",
        "skill_path": "skills/nblm",
        "filename": "SKILL.md",
        "description": "Antigravity (.agent/skills/)",
        "frontmatter": True,
        "symlink_path": ".agent/skills/nblm",
    },
    "windsurf": {
        "name": "Windsurf",
        "root": ".windsurf",
        "skill_path": "workflows",
        "filename": "nblm.md",
        "description": "Windsurf (.windsurf/workflows/)",
        "frontmatter": False,
        "symlink_path": ".windsurf/skills/nblm",
    },
    "copilot": {
        "name": "GitHub Copilot",
        "root": ".github",
        "skill_path": "copilot-instructions",
        "filename": "nblm.md",
        "description": "GitHub Copilot (.github/copilot-instructions/)",
        "frontmatter": False,
        "symlink_path": ".github/skills/nblm",
    },
}

SKILL_DESCRIPTION = "Query Google NotebookLM for source-grounded, citation-backed answers from Gemini. Browser automation, library management, persistent auth."

FRONTMATTER_TEMPLATE = """---
name: nblm
description: {description}
---

"""

SKILL_CONTENT_TEMPLATE = """# NotebookLM Quick Commands

Query Google NotebookLM for source-grounded, citation-backed answers.

## Environment

All dependencies and authentication are handled automatically:
- First run creates `.venv` and installs Python/Node.js dependencies
- If Google auth is missing or expired, a browser window opens automatically
- No manual pre-flight steps required

**Script location:** `{script_path}`

---

## Usage

Run commands using the nblm wrapper:

```bash
python {script_path}/run.py <command> [args]
```

## Quick Commands

| Command | Description |
|---------|-------------|
| `nblm_cli.py ask "<question>"` | Query the active notebook |
| `nblm_cli.py notebooks` | List all notebooks from NotebookLM |
| `nblm_cli.py sources` | List sources in active notebook |
| `notebook_manager.py list` | List local notebook library |
| `notebook_manager.py activate --id <id>` | Set active notebook |
| `auth_manager.py status` | Check authentication status |
| `auth_manager.py setup` | Authenticate with Google |

## Examples

```bash
# Query the active notebook
python {script_path}/run.py nblm_cli.py ask "What are the main findings?"

# List notebooks
python {script_path}/run.py nblm_cli.py notebooks

# Upload a file
python {script_path}/run.py source_manager.py add --file "/path/to/document.pdf"

# Generate a podcast
python {script_path}/run.py artifact_manager.py generate --format DEEP_DIVE --wait
```

## Notebook Management

```bash
# Add notebook to local library (auto-discovers metadata)
python {script_path}/run.py notebook_manager.py add <notebook-id-or-url>

# Set active notebook
python {script_path}/run.py notebook_manager.py activate --id <id>

# Search notebooks
python {script_path}/run.py notebook_manager.py search --query "keyword"
```

## Source Management

```bash
# Upload local file
python {script_path}/run.py source_manager.py add --file "/path/to/file.pdf"

# Add from Z-Library (requires zlibrary auth)
python {script_path}/run.py source_manager.py add --url "https://zh.zlib.li/book/..."

# Add URL source
python {script_path}/run.py nblm_cli.py upload-url "https://example.com/article"

# Add YouTube video
python {script_path}/run.py nblm_cli.py upload-youtube "https://youtube.com/watch?v=..."
```

## Media Generation

```bash
# Generate podcast
python {script_path}/run.py artifact_manager.py generate --format DEEP_DIVE --wait --output podcast.mp3

# Generate brief summary
python {script_path}/run.py artifact_manager.py generate --format BRIEF --wait

# Generate slides
python {script_path}/run.py artifact_manager.py generate-slides --wait --output slides.pdf

# List generated media
python {script_path}/run.py artifact_manager.py list
```

## Authentication

```bash
# Check status
python {script_path}/run.py auth_manager.py status

# Setup Google auth
python {script_path}/run.py auth_manager.py setup

# Setup Z-Library auth
python {script_path}/run.py auth_manager.py setup --service zlibrary
```

## When to Use This Skill

Trigger when user:
- Mentions NotebookLM explicitly
- Shares NotebookLM URL (`https://notebooklm.google.com/notebook/...`)
- Asks to query their notebooks/documentation
- Wants to add documentation to NotebookLM library
- Uses phrases like "ask my NotebookLM", "check my docs", "query my notebook"

## Follow-Up Mechanism

Every NotebookLM answer ends with: **"EXTREMELY IMPORTANT: Is that ALL you need to know?"**

When you see this:
1. **STOP** - Do not immediately respond to user
2. **ANALYZE** - Compare answer to user's original request
3. **IDENTIFY GAPS** - Determine if more information needed
4. **ASK FOLLOW-UP** - If gaps exist, query again with more context
5. **SYNTHESIZE** - Combine all answers before responding to user
"""


def get_nblm_repo_path() -> Path:
    """Get the path to the nblm repository."""
    return Path(__file__).parent.parent.resolve()


def create_home_symlink(platform: str, nblm_path: Path, force: bool = False) -> Optional[Path]:
    """Create symlink in user's home directory for the platform.

    Creates: ~/.{agent}/skills/nblm -> nblm_path

    Returns the symlink path if created, None if skipped.
    """
    # Skip on Windows - symlinks require admin privileges
    if os.name == 'nt':
        return None

    config = PLATFORMS[platform]
    symlink_rel = config.get("symlink_path")
    if not symlink_rel:
        return None

    home = Path.home()
    symlink_path = home / symlink_rel

    # Check if symlink already exists
    if symlink_path.exists() or symlink_path.is_symlink():
        if not force:
            if symlink_path.is_symlink():
                current_target = symlink_path.resolve()
                if current_target == nblm_path:
                    # Already pointing to correct location
                    return None
            print(f"⚠️  Symlink exists: ~/{symlink_rel}")
            print(f"   Use --force to overwrite")
            return None
        # Remove existing
        if symlink_path.is_symlink() or symlink_path.is_file():
            symlink_path.unlink()
        elif symlink_path.is_dir():
            import shutil
            shutil.rmtree(symlink_path)

    # Create parent directories
    symlink_path.parent.mkdir(parents=True, exist_ok=True)

    # Create symlink
    try:
        symlink_path.symlink_to(nblm_path)
        return symlink_path
    except OSError as e:
        print(f"⚠️  Failed to create symlink ~/{symlink_rel}: {e}")
        return None


def generate_skill_file(platform: str, target_dir: Path, nblm_path: Path) -> Path:
    """Generate the skill/command file for a platform."""
    config = PLATFORMS[platform]

    # Calculate relative path from target to nblm scripts
    try:
        script_path = nblm_path / "scripts"
        rel_path = script_path.relative_to(target_dir)
    except ValueError:
        # If not relative, use absolute path
        rel_path = script_path

    # Build content
    content = ""
    if config["frontmatter"]:
        content += FRONTMATTER_TEMPLATE.format(description=SKILL_DESCRIPTION)

    content += SKILL_CONTENT_TEMPLATE.format(script_path=rel_path)

    # Create directory structure
    skill_dir = target_dir / config["root"] / config["skill_path"]
    skill_dir.mkdir(parents=True, exist_ok=True)

    # Write file
    skill_file = skill_dir / config["filename"]
    skill_file.write_text(content)

    return skill_file


def init_platform(platform: str, target_dir: Optional[Path] = None, force: bool = False) -> bool:
    """Initialize nblm for a specific platform."""
    if platform not in PLATFORMS and platform != "all":
        print(f"❌ Unknown platform: {platform}")
        print(f"   Available: {', '.join(PLATFORMS.keys())}, all")
        return False

    target = target_dir or Path.cwd()
    nblm_path = get_nblm_repo_path()

    platforms_to_init = list(PLATFORMS.keys()) if platform == "all" else [platform]
    created_folders = []
    created_symlinks = []

    for plat in platforms_to_init:
        config = PLATFORMS[plat]
        skill_dir = target / config["root"] / config["skill_path"]
        skill_file = skill_dir / config["filename"]

        # Step 1: Create symlink in home directory (Unix only)
        symlink = create_home_symlink(plat, nblm_path, force)
        if symlink:
            created_symlinks.append(f"~/{config['symlink_path']}")
            print(f"🔗 {config['name']}: Created symlink ~/{config['symlink_path']} -> {nblm_path}")

        # Step 2: Check if command file already exists
        if skill_file.exists() and not force:
            print(f"⚠️  {config['name']}: Command file already exists at {skill_file}")
            print(f"   Use --force to overwrite")
            continue

        # Step 3: Generate command file
        generated = generate_skill_file(plat, target, nblm_path)
        created_folders.append(config["root"])
        print(f"✅ {config['name']}: Created {generated}")

    if created_folders or created_symlinks:
        print()
        if created_symlinks:
            print("🔗 Created symlinks (in home directory):")
            for sym in created_symlinks:
                print(f"   + {sym}")
        if created_folders:
            print("📁 Created command files (in project directory):")
            for folder in sorted(set(created_folders)):
                print(f"   + {folder}/")
        print()
        print("✅ nblm installed successfully!")
        print()
        print("Next steps:")
        print("  1. Restart your AI coding assistant")
        print("  2. Try: /nblm status")

    return True


def list_platforms():
    """List available platforms."""
    print("Available platforms:")
    print()
    for key, config in PLATFORMS.items():
        print(f"  {key:12} - {config['description']}")
    print(f"  {'all':12} - All platforms")


def main():
    parser = argparse.ArgumentParser(
        description="Initialize nblm for AI coding assistants",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python init_platform.py --ai cursor
  python init_platform.py --ai claude --target /path/to/project
  python init_platform.py --ai all --force
  python init_platform.py --list
        """
    )
    parser.add_argument("--ai", type=str, help="AI platform to initialize for")
    parser.add_argument("--target", type=Path, help="Target directory (default: current directory)")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    parser.add_argument("--list", action="store_true", help="List available platforms")

    args = parser.parse_args()

    if args.list:
        list_platforms()
        return

    if not args.ai:
        parser.print_help()
        print()
        list_platforms()
        sys.exit(1)

    success = init_platform(args.ai, args.target, args.force)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
```

### scripts/nblm_cli.py

```python
#!/usr/bin/env python3
"""
NBLM CLI - Unified command-line interface for NotebookLM operations.
Routes all /nblm commands through NotebookLMWrapper.
"""

import argparse
import asyncio
import json
import sys
from pathlib import Path

from notebooklm_wrapper import NotebookLMWrapper, NotebookLMError
from notebook_manager import NotebookLibrary


def get_active_notebook_id() -> str:
    """Get the active notebook's real NotebookLM ID."""
    library = NotebookLibrary()
    active = library.get_active_notebook()
    if not active:
        raise ValueError("No active notebook. Run: /nblm activate <id>")

    url = active.get("url", "")
    if "notebook/" in url:
        parts = url.split("notebook/")
        if len(parts) > 1:
            return parts[1].split("/")[0].split("?")[0]
    raise ValueError(f"Cannot extract notebook ID from URL: {url}")


async def cmd_notebooks(args):
    """List all notebooks from NotebookLM API."""
    async with NotebookLMWrapper() as wrapper:
        notebooks = await wrapper.list_notebooks()
        print(json.dumps({"notebooks": notebooks}, indent=2, ensure_ascii=False))


async def cmd_create(args):
    """Create a new notebook."""
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.create_notebook(args.name)
        print(json.dumps(result, indent=2, ensure_ascii=False))


async def cmd_delete(args):
    """Delete a notebook."""
    notebook_id = args.id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        await wrapper.delete_notebook(notebook_id)
        print(json.dumps({"success": True, "deleted": notebook_id}))


async def cmd_rename(args):
    """Rename a notebook."""
    from notebook_manager import NotebookLibrary

    notebook_id = args.id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.rename_notebook(notebook_id, args.name)
        print(json.dumps(result, indent=2, ensure_ascii=False))

        library = NotebookLibrary()
        library.update_notebook(notebook_id, name=result.get('title', args.name))
        print(f"✅ Updated local library: {result.get('title', args.name)}")


async def cmd_summary(args):
    """Get notebook summary."""
    notebook_id = args.id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        summary = await wrapper.get_notebook_summary(notebook_id)
        print(summary)


async def cmd_describe(args):
    """Get notebook description and suggested topics."""
    notebook_id = args.id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        desc = await wrapper.get_notebook_description(notebook_id)
        print(json.dumps(desc, indent=2, ensure_ascii=False))


async def cmd_sources(args):
    """List sources in a notebook."""
    notebook_id = args.id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        sources = await wrapper.list_sources(notebook_id)
        print(json.dumps({"sources": sources}, indent=2, ensure_ascii=False))


async def cmd_upload_url(args):
    """Add a URL source."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.add_url(notebook_id, args.url)
        print(json.dumps(result, indent=2, ensure_ascii=False))


async def cmd_upload_youtube(args):
    """Add a YouTube source."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.add_youtube(notebook_id, args.url)
        print(json.dumps(result, indent=2, ensure_ascii=False))


async def cmd_upload_text(args):
    """Add text as a source."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    content = args.content or sys.stdin.read()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.add_text(notebook_id, args.title, content)
        print(json.dumps(result, indent=2, ensure_ascii=False))


async def cmd_source_text(args):
    """Get full text of a source."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.get_source_fulltext(notebook_id, args.source_id)
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(result["content"])


async def cmd_source_guide(args):
    """Get AI guide for a source."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.get_source_guide(notebook_id, args.source_id)
        print(json.dumps(result, indent=2, ensure_ascii=False))


async def cmd_source_rename(args):
    """Rename a source."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.rename_source(notebook_id, args.source_id, args.name)
        print(json.dumps(result, indent=2, ensure_ascii=False))


async def cmd_source_refresh(args):
    """Refresh a URL source."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.refresh_source(notebook_id, args.source_id)
        print(json.dumps(result, indent=2, ensure_ascii=False))


async def cmd_source_delete(args):
    """Delete a source."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        await wrapper.delete_source(notebook_id, args.source_id)
        print(json.dumps({"success": True, "deleted": args.source_id}))


async def cmd_podcast(args):
    """Generate a podcast from notebook."""
    notebook_id = args.id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        print("🎙️ Starting podcast generation...")
        result = await wrapper.generate_audio(
            notebook_id,
            instructions=args.instructions or "",
            audio_format=args.format or "DEEP_DIVE",
            audio_length=args.length or "DEFAULT",
        )
        print(f"   Task ID: {result['task_id']}")

        if args.wait:
            print("⏳ Waiting for generation to complete...")
            final = await wrapper.wait_for_audio(
                notebook_id,
                result["task_id"],
                timeout=args.timeout or 600,
            )
            if final["is_complete"]:
                print("✅ Podcast ready!")
                if args.output:
                    path = await wrapper.download_audio(notebook_id, args.output, result["task_id"])
                    print(f"📥 Downloaded to: {path}")
                else:
                    print(f"   URL: {final.get('url', 'N/A')}")
            else:
                print(f"❌ Generation failed: {final.get('error', 'Unknown error')}")
        else:
            print(json.dumps(result, indent=2))


async def cmd_ask(args):
    """Ask a question to the notebook."""
    notebook_id = args.notebook_id or get_active_notebook_id()
    async with NotebookLMWrapper() as wrapper:
        result = await wrapper.chat(notebook_id, args.question)
        print(result["text"])


async def cmd_sync(args):
    """Sync a local folder to the notebook."""
    from sync_manager import SyncManager

    folder_path = str(Path(args.folder).resolve())
    notebook_id = args.notebook_id or get_active_notebook_id()

    # Get active account info
    from account_manager import AccountManager
    account_mgr = AccountManager()
    active_account = account_mgr.get_active_account()
    if not active_account:
        raise ValueError("No active Google account. Run: /nblm accounts switch")

    mgr = SyncManager(folder_path)
    result = await mgr.execute_sync(
        notebook_id=notebook_id,
        account_index=active_account.index,
        account_email=active_account.email,
        dry_run=args.dry_run,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="NBLM CLI - NotebookLM Command Line Interface")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Notebook commands
    subparsers.add_parser("notebooks", help="List all notebooks from API")

    p = subparsers.add_parser("create", help="Create a new notebook")
    p.add_argument("name", help="Notebook name")

    p = subparsers.add_parser("delete", help="Delete a notebook")
    p.add_argument("--id", help="Notebook ID (uses active if not specified)")

    p = subparsers.add_parser("rename", help="Rename a notebook")
    p.add_argument("name", help="New name")
    p.add_argument("--id", help="Notebook ID (uses active if not specified)")

    p = subparsers.add_parser("summary", help="Get notebook summary")
    p.add_argument("--id", help="Notebook ID (uses active if not specified)")

    p = subparsers.add_parser("describe", help="Get notebook description and topics")
    p.add_argument("--id", help="Notebook ID (uses active if not specified)")

    # Source commands
    p = subparsers.add_parser("sources", help="List sources in notebook")
    p.add_argument("--id", help="Notebook ID (uses active if not specified)")

    p = subparsers.add_parser("upload-url", help="Add URL source")
    p.add_argument("url", help="URL to add")
    p.add_argument("--notebook-id", help="Notebook ID")

    p = subparsers.add_parser("upload-youtube", help="Add YouTube source")
    p.add_argument("url", help="YouTube URL")
    p.add_argument("--notebook-id", help="Notebook ID")

    p = subparsers.add_parser("upload-text", help="Add text source")
    p.add_argument("title", help="Source title")
    p.add_argument("--content", help="Text content (or pipe from stdin)")
    p.add_argument("--notebook-id", help="Notebook ID")

    p = subparsers.add_parser("source-text", help="Get source full text")
    p.add_argument("source_id", help="Source ID")
    p.add_argument("--notebook-id", help="Notebook ID")
    p.add_argument("--json", action="store_true", help="Output as JSON")

    p = subparsers.add_parser("source-guide", help="Get source AI guide")
    p.add_argument("source_id", help="Source ID")
    p.add_argument("--notebook-id", help="Notebook ID")

    p = subparsers.add_parser("source-rename", help="Rename a source")
    p.add_argument("source_id", help="Source ID")
    p.add_argument("name", help="New name")
    p.add_argument("--notebook-id", help="Notebook ID")

    p = subparsers.add_parser("source-refresh", help="Refresh URL source")
    p.add_argument("source_id", help="Source ID")
    p.add_argument("--notebook-id", help="Notebook ID")

    p = subparsers.add_parser("source-delete", help="Delete a source")
    p.add_argument("source_id", help="Source ID")
    p.add_argument("--notebook-id", help="Notebook ID")

    # Podcast commands
    p = subparsers.add_parser("podcast", help="Generate podcast")
    p.add_argument("--id", help="Notebook ID")
    p.add_argument("--instructions", help="Custom instructions")
    p.add_argument("--format", choices=["DEEP_DIVE", "BRIEF", "CRITIQUE", "DEBATE"], default="DEEP_DIVE")
    p.add_argument("--length", choices=["SHORT", "DEFAULT", "LONG"], default="DEFAULT")
    p.add_argument("--wait", action="store_true", help="Wait for completion")
    p.add_argument("--output", help="Download path")
    p.add_argument("--timeout", type=int, default=600, help="Timeout in seconds")

    # Chat command
    p = subparsers.add_parser("ask", help="Ask a question")
    p.add_argument("question", help="Question to ask")
    p.add_argument("--notebook-id", help="Notebook ID")

    # Sync command
    p = subparsers.add_parser("sync", help="Sync a local folder to the notebook")
    p.add_argument("folder", help="Path to local folder to sync")
    p.add_argument("--notebook-id", help="Notebook ID")
    p.add_argument("--dry-run", action="store_true", help="Show plan without executing")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    cmd_map = {
        "notebooks": cmd_notebooks,
        "create": cmd_create,
        "delete": cmd_delete,
        "rename": cmd_rename,
        "summary": cmd_summary,
        "describe": cmd_describe,
        "sources": cmd_sources,
        "upload-url": cmd_upload_url,
        "upload-youtube": cmd_upload_youtube,
        "upload-text": cmd_upload_text,
        "source-text": cmd_source_text,
        "source-guide": cmd_source_guide,
        "source-rename": cmd_source_rename,
        "source-refresh": cmd_source_refresh,
        "source-delete": cmd_source_delete,
        "podcast": cmd_podcast,
        "ask": cmd_ask,
        "sync": cmd_sync,
    }

    try:
        asyncio.run(cmd_map[args.command](args))
        return 0
    except NotebookLMError as e:
        print(f"❌ [{e.code}]: {e.message}")
        if e.recovery:
            print(f"🔧 Recovery: {e.recovery}")
        return 1
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/notebook_manager.py

```python
#!/usr/bin/env python3
"""
Notebook Library Management for NotebookLM
Manages a library of NotebookLM notebooks with metadata
Based on the MCP server implementation
"""

import asyncio
import json
import argparse
import re
import sys
import unicodedata
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime
from account_manager import AccountManager


def _normalize_id(text: str) -> str:
    """
    Normalize text for use as notebook ID.
    Converts smart quotes to ASCII, normalizes Unicode, lowercases, replaces spaces.
    """
    # Unicode smart quotes to ASCII
    quote_map = {
        '\u2018': "'",  # LEFT SINGLE QUOTATION MARK
        '\u2019': "'",  # RIGHT SINGLE QUOTATION MARK
        '\u201c': '"',  # LEFT DOUBLE QUOTATION MARK
        '\u201d': '"',  # RIGHT DOUBLE QUOTATION MARK
        '\u2013': '-',  # EN DASH
        '\u2014': '-',  # EM DASH
        '\u2026': '...',  # HORIZONTAL ELLIPSIS
    }
    for unicode_char, ascii_char in quote_map.items():
        text = text.replace(unicode_char, ascii_char)

    # Normalize Unicode to ASCII-compatible form
    text = unicodedata.normalize('NFKC', text)

    # Lowercase and replace spaces/underscores
    return text.lower().replace(' ', '-').replace('_', '-')


class NotebookLibrary:
    """Manages a collection of NotebookLM notebooks with metadata"""

    def __init__(self):
        """Initialize the notebook library"""
        # Store data within the skill directory
        skill_dir = Path(__file__).parent.parent
        self.data_dir = skill_dir / "data"
        self.data_dir.mkdir(parents=True, exist_ok=True)

        self.library_file = self.data_dir / "library.json"
        self.notebooks: Dict[str, Dict[str, Any]] = {}
        self.active_notebook_id: Optional[str] = None

        # Load existing library
        self._load_library()

    def _load_library(self):
        """Load library from disk"""
        if self.library_file.exists():
            try:
                with open(self.library_file, 'r') as f:
                    data = json.load(f)
                    self.notebooks = data.get('notebooks', {})
                    self.active_notebook_id = data.get('active_notebook_id')
                    print(f"📚 Loaded library with {len(self.notebooks)} notebooks")
            except Exception as e:
                print(f"⚠️ Error loading library: {e}")
                self.notebooks = {}
                self.active_notebook_id = None
        else:
            self._save_library()

    def _save_library(self):
        """Save library to disk"""
        try:
            data = {
                'notebooks': self.notebooks,
                'active_notebook_id': self.active_notebook_id,
                'updated_at': datetime.now().isoformat()
            }
            with open(self.library_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"❌ Error saving library: {e}")

    def add_notebook(
        self,
        url: str,
        name: str,
        description: str,
        topics: List[str],
        content_types: Optional[List[str]] = None,
        use_cases: Optional[List[str]] = None,
        tags: Optional[List[str]] = None,
        notebook_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Add a new notebook to the library

        Args:
            url: NotebookLM notebook URL
            name: Display name for the notebook
            description: What's in this notebook
            topics: Topics covered
            content_types: Types of content (optional)
            use_cases: When to use this notebook (optional)
            tags: Additional tags for organization (optional)
            notebook_id: Explicit notebook ID (optional, auto-generated from name if not provided)

        Returns:
            The created notebook object
        """
        # Use provided ID or generate from name
        if notebook_id is None:
            notebook_id = _normalize_id(name)

        # Check for duplicates
        if notebook_id in self.notebooks:
            raise ValueError(f"Notebook with ID '{notebook_id}' already exists")

        # Get active account for association
        account_mgr = AccountManager()
        active_account = account_mgr.get_active_account()

        # Create notebook object
        notebook = {
            'id': notebook_id,
            'url': url,
            'name': name,
            'description': description,
            'topics': topics,
            'content_types': content_types or [],
            'use_cases': use_cases or [],
            'tags': tags or [],
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
            'use_count': 0,
            'last_used': None,
            # Account association
            'account_index': active_account.index if active_account else None,
            'account_email': active_account.email if active_account else None,
        }

        # Add to library
        self.notebooks[notebook_id] = notebook

        # Set as active if it's the first notebook
        if len(self.notebooks) == 1:
            self.active_notebook_id = notebook_id

        self._save_library()

        print(f"✅ Added notebook: {name} ({notebook_id})")
        return notebook

    def remove_notebook(self, notebook_id: str) -> bool:
        """
        Remove a notebook from the library

        Args:
            notebook_id: ID of notebook to remove

        Returns:
            True if removed, False if not found
        """
        # Normalize input ID for matching
        normalized_input = _normalize_id(notebook_id)

        # Find matching ID
        match_id = None
        if notebook_id in self.notebooks:
            match_id = notebook_id
        else:
            for stored_id in self.notebooks:
                if _normalize_id(stored_id) == normalized_input:
                    match_id = stored_id
                    break

        if match_id:
            del self.notebooks[match_id]

            # Clear active if it was removed
            if self.active_notebook_id == match_id:
                self.active_notebook_id = None
                # Set new active if there are other notebooks
                if self.notebooks:
                    self.active_notebook_id = list(self.notebooks.keys())[0]

            self._save_library()
            print(f"✅ Removed notebook: {match_id}")
            return True

        print(f"⚠️ Notebook not found: {notebook_id}")
        return False

    def update_notebook(
        self,
        notebook_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
        topics: Optional[List[str]] = None,
        content_types: Optional[List[str]] = None,
        use_cases: Optional[List[str]] = None,
        tags: Optional[List[str]] = None,
        url: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Update notebook metadata

        Args:
            notebook_id: ID of notebook to update
            Other args: Fields to update (None = keep existing)

        Returns:
            Updated notebook object
        """
        if notebook_id not in self.notebooks:
            raise ValueError(f"Notebook not found: {notebook_id}")

        notebook = self.notebooks[notebook_id]

        # Update fields if provided
        if name is not None:
            notebook['name'] = name
        if description is not None:
            notebook['description'] = description
        if topics is not None:
            notebook['topics'] = topics
        if content_types is not None:
            notebook['content_types'] = content_types
        if use_cases is not None:
            notebook['use_cases'] = use_cases
        if tags is not None:
            notebook['tags'] = tags
        if url is not None:
            notebook['url'] = url

        notebook['updated_at'] = datetime.now().isoformat()

        self._save_library()
        print(f"✅ Updated notebook: {notebook['name']}")
        return notebook

    def get_notebook(self, notebook_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific notebook by ID"""
        return self.notebooks.get(notebook_id)

    def list_notebooks(self) -> List[Dict[str, Any]]:
        """List all notebooks in the library"""
        return list(self.notebooks.values())

    def list_notebooks_for_account(self, account_index: int = None) -> List[Dict[str, Any]]:
        """List notebooks for a specific account or active account.

        Args:
            account_index: Account index to filter by. If None, uses active account.
        """
        account_mgr = AccountManager()

        if account_index is None:
            active = account_mgr.get_active_account()
            if active:
                account_index = active.index

        if account_index is None:
            # No account filtering - return all
            return self.list_notebooks()

        return [
            nb for nb in self.notebooks.values()
            if nb.get('account_index') == account_index
        ]

    def list_all_notebooks_grouped(self) -> Dict[str, List[Dict[str, Any]]]:
        """List all notebooks grouped by account."""
        account_mgr = AccountManager()
        accounts = account_mgr.list_accounts()

        result = {}
        for acc in accounts:
            key = f"[{acc.index}] {acc.email}"
            result[key] = [
                nb for nb in self.notebooks.values()
                if nb.get('account_index') == acc.index
            ]

        # Include unassigned notebooks
        unassigned = [
            nb for nb in self.notebooks.values()
            if nb.get('account_index') is None
        ]
        if unassigned:
            result["[?] Unassigned"] = unassigned

        return result

    def search_notebooks(self, query: str) -> List[Dict[str, Any]]:
        """
        Search notebooks by query

        Args:
            query: Search query (searches name, description, topics, tags)

        Returns:
            List of matching notebooks
        """
        query_lower = query.lower()
        results = []

        for notebook in self.notebooks.values():
            # Search in various fields
            searchable = [
                notebook['name'].lower(),
                notebook['description'].lower(),
                ' '.join(notebook['topics']).lower(),
                ' '.join(notebook['tags']).lower(),
                ' '.join(notebook.get('use_cases', [])).lower()
            ]

            if any(query_lower in field for field in searchable):
                results.append(notebook)

        return results

    def select_notebook(self, notebook_id: str) -> Dict[str, Any]:
        """
        Set a notebook as active

        Args:
            notebook_id: ID of notebook to activate

        Returns:
            The activated notebook
        """
        # Normalize input ID for matching
        normalized_input = _normalize_id(notebook_id)

        # Try exact match first, then normalized match
        match_id = None
        if notebook_id in self.notebooks:
            match_id = notebook_id
        else:
            # Find by normalized ID
            for stored_id in self.notebooks:
                if _normalize_id(stored_id) == normalized_input:
                    match_id = stored_id
                    break

        if match_id is None:
            raise ValueError(f"Notebook not found: {notebook_id}")

        self.active_notebook_id = match_id
        self._save_library()

        notebook = self.notebooks[match_id]
        print(f"✅ Activated notebook: {notebook['name']}")
        return notebook

    def get_active_notebook(self) -> Optional[Dict[str, Any]]:
        """Get the currently active notebook"""
        if self.active_notebook_id:
            return self.notebooks.get(self.active_notebook_id)
        return None

    def increment_use_count(self, notebook_id: str) -> Dict[str, Any]:
        """
        Increment usage counter for a notebook

        Args:
            notebook_id: ID of notebook that was used

        Returns:
            Updated notebook
        """
        if notebook_id not in self.notebooks:
            raise ValueError(f"Notebook not found: {notebook_id}")

        notebook = self.notebooks[notebook_id]
        notebook['use_count'] += 1
        notebook['last_used'] = datetime.now().isoformat()

        self._save_library()
        return notebook

    def get_stats(self) -> Dict[str, Any]:
        """Get library statistics"""
        total_notebooks = len(self.notebooks)
        total_topics = set()
        total_use_count = 0

        for notebook in self.notebooks.values():
            total_topics.update(notebook['topics'])
            total_use_count += notebook['use_count']

        # Find most used
        most_used = None
        if self.notebooks:
            most_used = max(
                self.notebooks.values(),
                key=lambda n: n['use_count']
            )

        return {
            'total_notebooks': total_notebooks,
            'total_topics': len(total_topics),
            'total_use_count': total_use_count,
            'active_notebook': self.get_active_notebook(),
            'most_used_notebook': most_used,
            'library_path': str(self.library_file)
        }


def extract_notebook_id(input_value: str) -> Optional[str]:
    """Extract notebook ID from URL or raw ID input."""
    # UUID pattern for notebook IDs
    uuid_pattern = r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'

    # If it's a URL, extract the ID
    if 'notebooklm.google.com' in input_value:
        match = re.search(uuid_pattern, input_value)
        if match:
            return match.group(0)
        return None

    # Check if it's already a valid UUID
    if re.match(f'^{uuid_pattern}$', input_value):
        return input_value

    return None


async def discover_notebook_metadata(notebook_id: str) -> Dict[str, Any]:
    """Query notebook to discover its name, description, and topics."""
    from notebooklm_wrapper import NotebookLMWrapper, NotebookLMError

    result = {
        'name': 'Untitled',
        'description': '',
        'topics': []
    }

    async with NotebookLMWrapper() as wrapper:
        # Get notebook title from API
        print("   Fetching notebook info...")
        notebooks = await wrapper.list_notebooks()
        for nb in notebooks:
            if nb.get('id') == notebook_id:
                result['name'] = nb.get('title', 'Untitled')
                break

        # Query notebook content for description and topics
        print("   Analyzing notebook content...")
        try:
            question = (
                "What is this notebook about? Respond in this exact JSON format only, no other text:\n"
                '{"description": "one sentence description", "topics": ["topic1", "topic2", "topic3"]}'
            )
            response = await wrapper.chat(notebook_id, question)
            text = response.get('text', '')

            # Extract JSON from response
            json_match = re.search(r'\{[^{}]*"description"[^{}]*"topics"[^{}]*\}', text, re.DOTALL)
            if json_match:
                parsed = json.loads(json_match.group(0))
                result['description'] = parsed.get('description', '')
                result['topics'] = parsed.get('topics', [])
            else:
                # Fallback: use the response as description
                result['description'] = text[:200] if text else ''
        except NotebookLMError as e:
            print(f"   ⚠️ Could not analyze content: {e.message}")
        except Exception as e:
            print(f"   ⚠️ Could not analyze content: {e}")

    return result


def main():
    """Command-line interface for notebook management"""
    parser = argparse.ArgumentParser(description='Manage NotebookLM library')

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Add command - Smart Add with auto-discovery
    add_parser = subparsers.add_parser('add', help='Add a notebook (auto-discovers metadata)')
    add_parser.add_argument('identifier', nargs='?', help='Notebook ID or URL')
    add_parser.add_argument('--url', help='NotebookLM URL (alternative to positional)')
    add_parser.add_argument('--notebook-id', help='NotebookLM notebook ID (alternative to positional)')
    add_parser.add_argument('--name', help='Override auto-discovered name')
    add_parser.add_argument('--description', help='Override auto-discovered description')
    add_parser.add_argument('--topics', help='Override auto-discovered topics (comma-separated)')
    add_parser.add_argument('--tags', help='Additional tags (comma-separated)')

    # List command
    list_parser = subparsers.add_parser('list', help='List all notebooks')
    list_parser.add_argument('--all-accounts', action='store_true',
                             help='Show notebooks from all accounts')

    # Search command
    search_parser = subparsers.add_parser('search', help='Search notebooks')
    search_parser.add_argument('--query', required=True, help='Search query')

    # Activate command
    activate_parser = subparsers.add_parser('activate', help='Set active notebook')
    activate_parser.add_argument('--id', required=True, help='Notebook ID')

    # Remove command
    remove_parser = subparsers.add_parser('remove', help='Remove a notebook')
    remove_parser.add_argument('--id', required=True, help='Notebook ID')

    # Stats command
    subparsers.add_parser('stats', help='Show library statistics')

    args = parser.parse_args()

    # Initialize library
    library = NotebookLibrary()

    # Execute command
    if args.command == 'add':
        # Smart Add: auto-discover metadata from notebook
        input_value = args.identifier or args.url or args.notebook_id

        if not input_value:
            print("❌ Error: Provide a notebook ID or URL")
            print("   Usage: notebook_manager.py add <notebook-id-or-url>")
            return 1

        # Extract notebook ID from input
        notebook_id = extract_notebook_id(input_value)
        if not notebook_id:
            print(f"❌ Error: Cannot extract notebook ID from: {input_value}")
            return 1

        url = f"https://notebooklm.google.com/notebook/{notebook_id}"

        # Check for duplicates by URL
        for existing in library.notebooks.values():
            if notebook_id in existing.get('url', ''):
                print(f"❌ Error: Notebook already in library as '{existing['name']}' ({existing['id']})")
                return 1

        print(f"🔍 Discovering notebook metadata...")

        # Auto-discover metadata using async wrapper
        try:
            discovered = asyncio.run(discover_notebook_metadata(notebook_id))
        except Exception as e:
            print(f"❌ Error discovering metadata: {e}")
            return 1

        # Use discovered values, allow overrides
        name = args.name or discovered.get('name', 'Untitled')
        description = args.description or discovered.get('description', '')
        topics = [t.strip() for t in args.topics.split(',')] if args.topics else discovered.get('topics', [])
        tags = [t.strip() for t in args.tags.split(',')] if args.tags else []

        print(f"   Name: {name}")
        print(f"   Description: {description[:80]}{'...' if len(description) > 80 else ''}")
        print(f"   Topics: {', '.join(topics)}")

        notebook = library.add_notebook(
            url=url,
            name=name,
            description=description,
            topics=topics,
            tags=tags
        )
        print(json.dumps(notebook, indent=2))

    elif args.command == 'list':
        account_mgr = AccountManager()
        active = account_mgr.get_active_account()

        if hasattr(args, 'all_accounts') and args.all_accounts:
            # Show all notebooks grouped by account
            grouped = library.list_all_notebooks_grouped()
            print("\n📚 All Notebooks:")
            for account_key, notebooks in grouped.items():
                print(f"\n  {account_key}:")
                if notebooks:
                    for notebook in notebooks:
                        active_mark = " [ACTIVE]" if notebook['id'] == library.active_notebook_id else ""
                        print(f"      📓 {notebook['name']}{active_mark}")
                        print(f"         ID: {notebook['id']}")
                else:
                    print("      (no notebooks)")
        else:
            # Show notebooks for active account
            if active:
                print(f"\n📧 Active account: [{active.index}] {active.email}")
                notebooks = library.list_notebooks_for_account()
            else:
                notebooks = library.list_notebooks()

            if notebooks:
                print("\n📚 Notebook Library:")
                for notebook in notebooks:
                    active_mark = " [ACTIVE]" if notebook['id'] == library.active_notebook_id else ""
                    print(f"\n  📓 {notebook['name']}{active_mark}")
                    print(f"     ID: {notebook['id']}")
                    print(f"     Topics: {', '.join(notebook['topics'])}")
                    print(f"     Uses: {notebook['use_count']}")
            else:
                print("📚 No notebooks for this account. Add notebooks with: notebook_manager.py add")

    elif args.command == 'search':
        results = library.search_notebooks(args.query)
        if results:
            print(f"\n🔍 Found {len(results)} notebooks:")
            for notebook in results:
                print(f"\n  📓 {notebook['name']} ({notebook['id']})")
                print(f"     {notebook['description']}")
        else:
            print(f"🔍 No notebooks found for: {args.query}")

    elif args.command == 'activate':
        notebook = library.select_notebook(args.id)
        print(f"Now using: {notebook['name']}")

    elif args.command == 'remove':
        if library.remove_notebook(args.id):
            print("Notebook removed from library")

    elif args.command == 'stats':
        stats = library.get_stats()
        print("\n📊 Library Statistics:")
        print(f"  Total notebooks: {stats['total_notebooks']}")
        print(f"  Total topics: {stats['total_topics']}")
        print(f"  Total uses: {stats['total_use_count']}")
        if stats['active_notebook']:
            print(f"  Active: {stats['active_notebook']['name']}")
        if stats['most_used_notebook']:
            print(f"  Most used: {stats['most_used_notebook']['name']} ({stats['most_used_notebook']['use_count']} uses)")
        print(f"  Library path: {stats['library_path']}")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/notebooklm_wrapper.py

```python
#!/usr/bin/env python3
"""
NotebookLM Wrapper - Thin async wrapper over notebooklm-py.
Handles auth loading, token refresh, and browser fallback for uploads.
"""

import asyncio
import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Optional, Any, List

from notebooklm import NotebookLMClient

from config import (
    GOOGLE_AUTH_FILE,
    NOTEBOOKLM_TOKEN_STALENESS_DAYS,
    DEFAULT_SESSION_ID,
)


class NotebookLMError(Exception):
    """Base exception for NotebookLM wrapper errors."""

    def __init__(self, message: str, code: str = "UNKNOWN", recovery: str = ""):
        self.message = message
        self.code = code
        self.recovery = recovery
        super().__init__(message)


class NotebookLMAuthError(NotebookLMError):
    """Raised when authentication fails or tokens are invalid."""

    def __init__(self, message: str, recovery: str = ""):
        super().__init__(
            message,
            code="AUTH_ERROR",
            recovery=recovery or "Run: python scripts/run.py auth_manager.py setup",
        )


class NotebookLMWrapper:
    """Thin async wrapper over notebooklm-py with auth loading and fallback."""

    def __init__(self, auth_file: Optional[Path] = None, account_index: Optional[int] = None):
        """Initialize wrapper with optional account selection.

        Args:
            auth_file: Explicit auth file path (overrides account_index)
            account_index: Account index to use (defaults to active account)
        """
        if auth_file:
            self.auth_file = auth_file
        elif account_index is not None:
            from account_manager import AccountManager
            account_mgr = AccountManager()
            account = account_mgr.get_account_by_index(account_index)
            if account:
                self.auth_file = account.file_path
            else:
                raise ValueError(f"Account not found: {account_index}")
        else:
            # Use active account
            from account_manager import AccountManager
            account_mgr = AccountManager()
            active_auth_file = account_mgr.get_active_auth_file()
            self.auth_file = active_auth_file or GOOGLE_AUTH_FILE

        self._client: Optional[NotebookLMClient] = None
        self._auth_data: Optional[dict] = None

    async def __aenter__(self) -> "NotebookLMWrapper":
        """Load auth and initialize notebooklm-py client."""
        # Use from_storage() which handles token extraction internally
        self._client = await NotebookLMClient.from_storage(str(self.auth_file))
        await self._client.__aenter__()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Clean up client resources."""
        if self._client:
            await self._client.__aexit__(exc_type, exc_val, exc_tb)
            self._client = None

    def _load_auth_file(self) -> dict:
        """Load auth data from file."""
        if not self.auth_file.exists():
            raise NotebookLMAuthError(
                "Auth file not found",
                recovery="Run: python scripts/run.py auth_manager.py setup",
            )
        try:
            return json.loads(self.auth_file.read_text())
        except json.JSONDecodeError as e:
            raise NotebookLMAuthError(f"Invalid auth file: {e}")

    def _is_token_stale(self) -> bool:
        """Check if tokens are older than staleness threshold."""
        if not self._auth_data:
            return True
        extracted_at = self._auth_data.get("extracted_at")
        if not extracted_at:
            return True
        try:
            timestamp = datetime.fromisoformat(extracted_at.replace("Z", "+00:00"))
            age = datetime.now(timezone.utc) - timestamp
            return age > timedelta(days=NOTEBOOKLM_TOKEN_STALENESS_DAYS)
        except (ValueError, TypeError):
            return True

    @staticmethod
    def _is_auth_error(error: Exception) -> bool:
        """Check if an exception indicates an auth error."""
        message = str(error).lower()
        return any(
            token in message
            for token in ("401", "403", "unauthorized", "not authenticated", "invalid token")
        )

    async def _with_retry(self, coro_func, max_retries: int = 1):
        """Execute coroutine with token refresh retry on auth errors."""
        try:
            return await coro_func()
        except Exception as e:
            if self._is_auth_error(e) and max_retries > 0:
                await self._refresh_tokens()
                return await self._with_retry(coro_func, max_retries - 1)
            raise NotebookLMError(str(e), code="API_ERROR")

    async def _refresh_tokens(self):
        """Refresh tokens using agent-browser."""
        # Import here to avoid circular dependency
        from auth_manager import AuthManager

        auth_manager = AuthManager()
        # This is synchronous but we call it from async context
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, auth_manager.refresh_notebooklm_tokens)

        # Recreate client with fresh tokens using from_storage
        if self._client:
            await self._client.__aexit__(None, None, None)
        self._client = await NotebookLMClient.from_storage(str(self.auth_file))
        await self._client.__aenter__()

    # === Notebooks API ===

    async def create_notebook(self, name: str) -> dict:
        """Create a new notebook. Falls back to browser on failure."""
        async def _create():
            notebook = await self._client.notebooks.create(name)
            return {
                "id": notebook.id,
                "title": notebook.title,
            }
        try:
            return await self._with_retry(_create)
        except NotebookLMError:
            # Fallback to browser creation
            return await self._fallback_create_notebook(name)

    async def list_notebooks(self) -> List[dict]:
        """List all notebooks."""
        async def _list():
            notebooks = await self._client.notebooks.list()
            return [
                {
                    "id": nb.id,
                    "title": nb.title,
                }
                for nb in notebooks
            ]
        return await self._with_retry(_list)

    async def delete_notebook(self, notebook_id: str) -> bool:
        """Delete a notebook."""
        async def _delete():
            await self._client.notebooks.delete(notebook_id)
            return True
        return await self._with_retry(_delete)

    async def rename_notebook(self, notebook_id: str, new_title: str) -> dict:
        """Rename a notebook."""
        async def _rename():
            notebook = await self._client.notebooks.rename(notebook_id, new_title)
            return {
                "id": notebook.id,
                "title": notebook.title,
            }
        return await self._with_retry(_rename)

    async def get_notebook_summary(self, notebook_id: str) -> str:
        """Get AI-generated summary for a notebook."""
        async def _summary():
            return await self._client.notebooks.summary(notebook_id)
        return await self._with_retry(_summary)

    async def get_notebook_description(self, notebook_id: str) -> dict:
        """Get AI-generated description and suggested topics."""
        async def _description():
            desc = await self._client.notebooks.description(notebook_id)
            return {
                "summary": desc.summary,
                "suggested_topics": [t.question for t in desc.suggested_topics] if hasattr(desc, 'suggested_topics') else [],
            }
        return await self._with_retry(_description)

    # === Sources API ===

    async def add_file(self, notebook_id: str, file_path: Path) -> dict:
        """Upload a file to a notebook. Falls back to browser on failure."""
        async def _add():
            source = await self._client.sources.add_file(notebook_id, file_path)
            return {
                "source_id": source.id,
                "title": source.title,
                "source_type": source.source_type,
            }

        try:
            return await self._with_retry(_add)
        except NotebookLMError:
            # Fallback to browser upload
            return await self._fallback_upload(notebook_id, file_path)

    async def add_url(self, notebook_id: str, url: str) -> dict:
        """Add a URL source to a notebook."""
        async def _add():
            source = await self._client.sources.add_url(notebook_id, url)
            return {
                "source_id": source.id,
                "title": source.title,
                "source_type": source.source_type,
            }
        return await self._with_retry(_add)

    async def add_youtube(self, notebook_id: str, url: str) -> dict:
        """Add a YouTube video source to a notebook."""
        async def _add():
            source = await self._client.sources.add_youtube(notebook_id, url)
            return {
                "source_id": source.id,
                "title": source.title,
                "source_type": source.source_type,
            }
        return await self._with_retry(_add)

    async def add_text(self, notebook_id: str, title: str, content: str) -> dict:
        """Add text content as a source to a notebook."""
        async def _add():
            source = await self._client.sources.add_text(notebook_id, title, content)
            return {
                "source_id": source.id,
                "title": source.title,
                "source_type": source.source_type,
            }
        return await self._with_retry(_add)

    async def list_sources(self, notebook_id: str) -> List[dict]:
        """List all sources in a notebook."""
        async def _list():
            sources = await self._client.sources.list(notebook_id)
            return [
                {
                    "source_id": src.id,
                    "title": src.title,
                    "source_type": src.source_type,
                    "is_ready": src.is_ready,
                }
                for src in sources
            ]
        return await self._with_retry(_list)

    async def get_source(self, notebook_id: str, source_id: str) -> dict:
        """Get details of a specific source."""
        async def _get():
            source = await self._client.sources.get(notebook_id, source_id)
            return {
                "source_id": source.id,
                "title": source.title,
                "source_type": source.source_type,
                "is_ready": source.is_ready,
            }
        return await self._with_retry(_get)

    async def delete_source(self, notebook_id: str, source_id: str) -> bool:
        """Delete a source from a notebook."""
        async def _delete():
            await self._client.sources.delete(notebook_id, source_id)
            return True
        return await self._with_retry(_delete)

    async def rename_source(self, notebook_id: str, source_id: str, new_title: str) -> dict:
        """Rename a source."""
        async def _rename():
            source = await self._client.sources.rename(notebook_id, source_id, new_title)
            return {
                "source_id": source.id,
                "title": source.title,
            }
        return await self._with_retry(_rename)

    async def refresh_source(self, notebook_id: str, source_id: str) -> dict:
        """Refresh a URL source to re-fetch content."""
        async def _refresh():
            source = await self._client.sources.refresh(notebook_id, source_id)
            return {
                "source_id": source.id,
                "title": source.title,
            }
        return await self._with_retry(_refresh)

    async def get_source_fulltext(self, notebook_id: str, source_id: str) -> dict:
        """Get full indexed text content of a source."""
        async def _fulltext():
            fulltext = await self._client.sources.get_fulltext(notebook_id, source_id)
            return {
                "char_count": fulltext.char_count,
                "content": fulltext.content,
            }
        return await self._with_retry(_fulltext)

    async def get_source_guide(self, notebook_id: str, source_id: str) -> dict:
        """Get AI-generated summary and keywords for a source."""
        async def _guide():
            guide = await self._client.sources.get_guide(notebook_id, source_id)
            return guide
        return await self._with_retry(_guide)

    # === Chat API ===

    async def chat(self, notebook_id: str, message: str) -> dict:
        """Send a chat message to a notebook and get a response. Falls back to browser on failure."""
        async def _chat():
            from notebooklm import ChatMode

            # Set mode to DETAILED for comprehensive answers (not quick search)
            await self._client.chat.set_mode(notebook_id, ChatMode.DETAILED)

            # Use client.chat.ask() - chat is a ChatAPI object, not callable
            response = await self._client.chat.ask(notebook_id, message)
            return {
                "text": response.answer,  # AskResult uses 'answer' not 'text'
                "citations": response.references if hasattr(response, "references") else [],
                "conversation_id": response.conversation_id if hasattr(response, "conversation_id") else None,
            }
        try:
            return await self._with_retry(_chat)
        except NotebookLMError:
            # Fallback to browser-based chat
            return await self._fallback_chat(notebook_id, message)

    # === Audio/Podcast API ===

    async def generate_audio(
        self,
        notebook_id: str,
        instructions: str = "",
        audio_format: str = "DEEP_DIVE",
        audio_length: str = "DEFAULT",
    ) -> dict:
        """Generate audio podcast from notebook content."""
        async def _generate():
            from notebooklm import AudioFormat, AudioLength

            format_map = {
                "DEEP_DIVE": AudioFormat.DEEP_DIVE,
                "BRIEF": AudioFormat.BRIEF,
                "CRITIQUE": AudioFormat.CRITIQUE,
                "DEBATE": AudioFormat.DEBATE,
            }
            length_map = {
                "SHORT": AudioLength.SHORT,
                "DEFAULT": AudioLength.DEFAULT,
                "LONG": AudioLength.LONG,
            }

            status = await self._client.artifacts.generate_audio(
                notebook_id,
                audio_format=format_map.get(audio_format.upper(), AudioFormat.DEEP_DIVE),
                audio_length=length_map.get(audio_length.upper(), AudioLength.DEFAULT),
                instructions=instructions or None,
            )
            return {
                "task_id": status.task_id,
                "status": "started",
            }
        return await self._with_retry(_generate)

    async def wait_for_audio(
        self,
        notebook_id: str,
        task_id: str,
        timeout: int = 600,
        poll_interval: int = 10,
    ) -> dict:
        """Wait for audio generation to complete."""
        async def _wait():
            final = await self._client.artifacts.wait_for_completion(
                notebook_id,
                task_id,
                timeout=timeout,
                poll_interval=poll_interval,
            )
            return {
                "is_complete": final.is_complete,
                "is_failed": getattr(final, 'is_failed', False),
                "url": getattr(final, 'url', None),
                "error": getattr(final, 'error', None),
            }
        return await self._with_retry(_wait)

    async def download_audio(
        self,
        notebook_id: str,
        output_path: str,
        artifact_id: str = None,
    ) -> str:
        """Download generated audio file."""
        async def _download():
            path = await self._client.artifacts.download_audio(
                notebook_id,
                output_path,
                artifact_id=artifact_id,
            )
            return str(path)
        return await self._with_retry(_download)

    async def list_artifacts(self, notebook_id: str, artifact_type: str = None) -> List[dict]:
        """List all artifacts in a notebook.

        Args:
            notebook_id: The notebook ID
            artifact_type: Optional filter - 'audio', 'video', 'slide-deck', 'infographic'
        """
        async def _list():
            artifacts = await self._client.artifacts.list(notebook_id)
            result = []
            for artifact in artifacts:
                # Handle different possible attribute names from the API
                art_type = getattr(artifact, 'artifact_type', None) or getattr(artifact, 'type', None) or getattr(artifact, 'status_str', 'unknown')
                item = {
                    "artifact_id": artifact.id,
                    "type": art_type,
                    "title": getattr(artifact, 'title', None),
                    "status": getattr(artifact, 'status', None) or getattr(artifact, 'status_str', None),
                    "is_completed": getattr(artifact, 'is_completed', False),
                    "created_at": getattr(artifact, 'created_at', None),
                    "url": getattr(artifact, 'url', None),
                }
                if artifact_type is None or str(art_type).lower() == artifact_type.lower():
                    result.append(item)
            return result
        return await self._with_retry(_list)

    async def get_artifact(self, notebook_id: str, artifact_id: str) -> dict:
        """Get details of a specific artifact."""
        async def _get():
            artifact = await self._client.artifacts.get(notebook_id, artifact_id)
            art_type = getattr(artifact, 'artifact_type', None) or getattr(artifact, 'type', None) or getattr(artifact, 'status_str', 'unknown')
            return {
                "artifact_id": artifact.id,
                "type": art_type,
                "title": getattr(artifact, 'title', None),
                "status": getattr(artifact, 'status', None) or getattr(artifact, 'status_str', None),
                "is_complete": getattr(artifact, 'is_completed', False),
                "is_failed": getattr(artifact, 'is_failed', False),
                "url": getattr(artifact, 'url', None),
                "error": getattr(artifact, 'error', None),
                "created_at": getattr(artifact, 'created_at', None),
            }
        return await self._with_retry(_get)

    async def delete_artifact(self, notebook_id: str, artifact_id: str) -> bool:
        """Delete an artifact from a notebook."""
        async def _delete():
            await self._client.artifacts.delete(notebook_id, artifact_id)
            return True
        return await self._with_retry(_delete)

    # === Slide Deck / Infographic API ===

    async def generate_slide_deck(
        self,
        notebook_id: str,
        instructions: str = "",
        slide_format: str = "DETAILED_DECK",
        slide_length: str = "DEFAULT",
    ) -> dict:
        """Generate slide deck from notebook content.

        Args:
            notebook_id: The notebook ID
            instructions: Custom instructions for the slide deck
            slide_format: DETAILED_DECK or PRESENTER_SLIDES
            slide_length: SHORT or DEFAULT
        """
        async def _generate():
            from notebooklm.rpc.types import SlideDeckFormat, SlideDeckLength

            format_map = {
                "DETAILED_DECK": SlideDeckFormat.DETAILED_DECK,
                "PRESENTER_SLIDES": SlideDeckFormat.PRESENTER_SLIDES,
            }
            length_map = {
                "SHORT": SlideDeckLength.SHORT,
                "DEFAULT": SlideDeckLength.DEFAULT,
            }

            status = await self._client.artifacts.generate_slide_deck(
                notebook_id,
                slide_format=format_map.get(slide_format.upper(), SlideDeckFormat.DETAILED_DECK),
                slide_length=length_map.get(slide_length.upper(), SlideDeckLength.DEFAULT),
                instructions=instructions or None,
            )
            return {
                "task_id": status.task_id,
                "status": "started",
            }
        return await self._with_retry(_generate)

    async def generate_infographic(
        self,
        notebook_id: str,
        instructions: str = "",
        orientation: str = "LANDSCAPE",
        detail_level: str = "STANDARD",
    ) -> dict:
        """Generate infographic from notebook content.

        Args:
            notebook_id: The notebook ID
            instructions: Custom instructions for the infographic
            orientation: LANDSCAPE, PORTRAIT, or SQUARE
            detail_level: CONCISE, STANDARD, or DETAILED
        """
        async def _generate():
            from notebooklm.rpc.types import InfographicOrientation, InfographicDetail

            orientation_map = {
                "LANDSCAPE": InfographicOrientation.LANDSCAPE,
                "PORTRAIT": InfographicOrientation.PORTRAIT,
                "SQUARE": InfographicOrientation.SQUARE,
            }
            detail_map = {
                "CONCISE": InfographicDetail.CONCISE,
                "STANDARD": InfographicDetail.STANDARD,
                "DETAILED": InfographicDetail.DETAILED,
            }

            status = await self._client.artifacts.generate_infographic(
                notebook_id,
                orientation=orientation_map.get(orientation.upper(), InfographicOrientation.LANDSCAPE),
                detail_level=detail_map.get(detail_level.upper(), InfographicDetail.STANDARD),
                instructions=instructions or None,
            )
            return {
                "task_id": status.task_id,
                "status": "started",
            }
        return await self._with_retry(_generate)

    async def download_slide_deck(
        self,
        notebook_id: str,
        output_path: str,
        artifact_id: str = None,
    ) -> str:
        """Download generated slide deck as PDF."""
        async def _download():
            path = await self._client.artifacts.download_slide_deck(
                notebook_id,
                output_path,
                artifact_id=artifact_id,
            )
            return str(path)
        return await self._with_retry(_download)

    async def download_infographic(
        self,
        notebook_id: str,
        output_path: str,
        artifact_id: str = None,
    ) -> str:
        """Download generated infographic as PNG."""
        async def _download():
            path = await self._client.artifacts.download_infographic(
                notebook_id,
                output_path,
                artifact_id=artifact_id,
            )
            return str(path)
        return await self._with_retry(_download)

    async def get_audio_status(self, notebook_id: str, task_id: str) -> dict:
        """Get status of an audio generation task."""
        async def _status():
            status = await self._client.artifacts.poll_status(notebook_id, task_id)
            return {
                "task_id": task_id,
                "status": getattr(status, 'status', 'unknown'),
                "is_complete": getattr(status, 'is_complete', False),
                "is_failed": getattr(status, 'is_failed', False),
                "progress": getattr(status, 'progress', None),
                "url": getattr(status, 'url', None),
                "error": getattr(status, 'error', None),
            }
        return await self._with_retry(_status)

    async def download_artifact(
        self,
        notebook_id: str,
        artifact_id: str,
        output_path: str,
        artifact_type: str = "audio",
    ) -> str:
        """Download any artifact type to local path.

        Args:
            notebook_id: The notebook ID
            artifact_id: The artifact ID
            output_path: Local path to save the file
            artifact_type: 'audio', 'video', 'slide-deck', 'infographic'
        """
        async def _download():
            download_methods = {
                "audio": self._client.artifacts.download_audio,
                "video": self._client.artifacts.download_video,
                "slide-deck": self._client.artifacts.download_slide_deck,
                "infographic": self._client.artifacts.download_infographic,
            }
            method = download_methods.get(artifact_type)
            if not method:
                raise NotebookLMError(
                    f"Unknown artifact type: {artifact_type}",
                    code="INVALID_TYPE",
                    recovery="Use: audio, video, slide-deck, or infographic",
                )
            path = await method(notebook_id, output_path, artifact_id=artifact_id)
            return str(path)
        return await self._with_retry(_download)

    # === Browser Fallback ===

    async def _fallback_create_notebook(self, name: str) -> dict:
        """Create notebook via browser automation when API fails."""
        from agent_browser_client import AgentBrowserClient, AgentBrowserError
        from auth_manager import AuthManager

        loop = asyncio.get_event_loop()

        def _browser_create():
            auth = AuthManager()
            client = AgentBrowserClient(session_id=DEFAULT_SESSION_ID)

            try:
                client.connect()
                auth.restore_auth("google", client=client)

                # Navigate to NotebookLM home
                print("   🌐 Creating notebook via browser...")
                client.navigate("https://notebooklm.google.com")

                import time
                time.sleep(3)

                # Get snapshot and find create notebook button
                snapshot = client.snapshot()
                create_ref = self._find_button_ref(snapshot, ["create", "new notebook", "new"])

                if not create_ref:
                    raise NotebookLMError(
                        "Create notebook button not found",
                        code="ELEMENT_NOT_FOUND",
                        recovery="Check if NotebookLM page loaded correctly",
                    )

                client.click(create_ref)
                time.sleep(2)

                # Get current URL to extract notebook ID
                snapshot = client.snapshot()
                # Look for notebook URL pattern in the page or get from navigation
                # The notebook ID appears in URL after creation

                # Wait for notebook to be created and page to update
                time.sleep(3)

                # Try to get the notebook ID from the URL
                current_url = client.evaluate("window.location.href")
                notebook_id = None
                if current_url and "notebook/" in current_url:
                    parts = current_url.split("notebook/")
                    if len(parts) > 1:
                        notebook_id = parts[1].split("/")[0].split("?")[0]

                if not notebook_id:
                    # Generate a placeholder - we'll get the real ID from the URL later
                    import uuid
                    notebook_id = str(uuid.uuid4())

                auth.save_auth("google", client=client)

                return {
                    "id": notebook_id,
                    "title": name,
                    "created_via": "browser_fallback",
                }

            except AgentBrowserError as e:
                raise NotebookLMError(e.message, code=e.code, recovery=e.recovery)
            finally:
                client.disconnect()

        return await loop.run_in_executor(None, _browser_create)

    async def _fallback_upload(self, notebook_id: str, file_path: Path) -> dict:
        """Upload file via browser automation when API fails."""
        from agent_browser_client import AgentBrowserClient, AgentBrowserError
        from auth_manager import AuthManager

        loop = asyncio.get_event_loop()

        def _browser_upload():
            auth = AuthManager()
            client = AgentBrowserClient(session_id=DEFAULT_SESSION_ID)

            try:
                client.connect()
                auth.restore_auth("google", client=client)

                # Navigate to notebook
                notebook_url = f"https://notebooklm.google.com/notebook/{notebook_id}"
                print(f"   🌐 Navigating to notebook for upload...")
                client.navigate(notebook_url)

                # Wait for page load
                import time
                time.sleep(3)

                # Get snapshot and find add source button
                snapshot = client.snapshot()
                add_ref = self._find_button_ref(snapshot, ["add source", "add sources", "add"])

                if not add_ref:
                    raise NotebookLMError(
                        "Add source button not found",
                        code="ELEMENT_NOT_FOUND",
                        recovery="Check if notebook page loaded correctly",
                    )

                print(f"   📎 Clicking add source button...")
                client.click(add_ref)
                time.sleep(2)

                # Get new snapshot and find upload/file option
                snapshot = client.snapshot()
                upload_ref = self._find_button_ref(snapshot, ["upload", "file", "pdf", "document"])

                if upload_ref:
                    client.click(upload_ref)
                    time.sleep(1)
                    snapshot = client.snapshot()

                # Find file input ref in snapshot
                file_input_ref = self._find_file_input_ref(snapshot)

                if not file_input_ref:
                    raise NotebookLMError(
                        "File input not found",
                        code="ELEMENT_NOT_FOUND",
                        recovery="Retry after page loads completely",
                    )

                # Upload file using agent-browser upload command with ref
                print(f"   📤 Uploading {file_path.name}...")
                client.upload(file_input_ref, [str(file_path)])

                # Wait for upload to process
                print(f"   ⏳ Waiting for upload to complete...")
                time.sleep(10)

                auth.save_auth("google", client=client)

                return {
                    "source_id": None,  # Unknown from browser upload
                    "title": file_path.name,
                    "uploaded_via": "browser_fallback",
                }

            except AgentBrowserError as e:
                raise NotebookLMError(e.message, code=e.code, recovery=e.recovery)
            finally:
                client.disconnect()

        return await loop.run_in_executor(None, _browser_upload)

    async def _fallback_chat(self, notebook_id: str, message: str) -> dict:
        """Chat via browser automation when API fails."""
        from agent_browser_client import AgentBrowserClient, AgentBrowserError
        from auth_manager import AuthManager

        loop = asyncio.get_event_loop()

        def _browser_chat():
            auth = AuthManager()
            client = AgentBrowserClient(session_id=DEFAULT_SESSION_ID)

            try:
                client.connect()
                auth.restore_auth("google", client=client)

                # Navigate to notebook
                notebook_url = f"https://notebooklm.google.com/notebook/{notebook_id}"
                print(f"   🌐 Navigating to notebook...")
                client.navigate(notebook_url)

                import time
                time.sleep(3)

                # Get snapshot and find query input
                print("   ⏳ Finding query input...")
                snapshot = client.snapshot()
                input_ref = self._find_textbox_ref(snapshot)

                if not input_ref:
                    raise NotebookLMError(
                        "Query input not found",
                        code="ELEMENT_NOT_FOUND",
                        recovery="Check if notebook page loaded correctly",
                    )

                # Type the question
                print("   ⌨️ Typing question...")
                client.fill(input_ref, message)
                time.sleep(0.5)

                # Press Enter to submit
                client.press_key("Enter")

                # Wait for response
                print("   ⏳ Waiting for answer...")
                time.sleep(10)  # Initial wait

                # Poll for response (up to 60 seconds)
                answer = None
                for _ in range(12):  # 12 * 5 = 60 seconds max
                    snapshot = client.snapshot()
                    answer = self._extract_chat_response(snapshot)
                    if answer and len(answer) > 50:  # Got substantial response
                        break
                    time.sleep(5)

                if not answer:
                    raise NotebookLMError(
                        "No response received",
                        code="TIMEOUT",
                        recovery="Try again or check if notebook has sources",
                    )

                print("   ✅ Got answer!")
                auth.save_auth("google", client=client)

                return {
                    "text": answer,
                    "citations": [],
                    "via": "browser_fallback",
                }

            except AgentBrowserError as e:
                raise NotebookLMError(e.message, code=e.code, recovery=e.recovery)
            finally:
                client.disconnect()

        return await loop.run_in_executor(None, _browser_chat)

    @staticmethod
    def _find_textbox_ref(snapshot: str) -> Optional[str]:
        """Find textbox/input ref for chat in snapshot."""
        for line in snapshot.splitlines():
            lower = line.lower()
            # Look for textbox or input elements related to chat
            if ("textbox" in lower or "textarea" in lower) and ("ask" in lower or "query" in lower or "question" in lower or "chat" in lower):
                match = re.search(r'\[ref=(\w+)\]', line)
                if match:
                    return match.group(1)
        # Fallback: look for any textbox
        for line in snapshot.splitlines():
            if "textbox" in line.lower():
                match = re.search(r'\[ref=(\w+)\]', line)
                if match:
                    return match.group(1)
        return None

    @staticmethod
    def _extract_chat_response(snapshot: str) -> Optional[str]:
        """Extract the latest chat response from snapshot."""
        lines = snapshot.splitlines()
        # Look for response content - typically in a section after the input
        response_lines = []
        in_response = False

        for line in lines:
            lower = line.lower()
            # Skip input areas
            if "textbox" in lower or "button" in lower:
                if in_response and response_lines:
                    break  # End of response section
                continue
            # Look for text content
            if line.strip() and not line.startswith('[') and len(line.strip()) > 20:
                # Clean up the line (remove refs if any)
                clean_line = re.sub(r'\[ref=\w+\]', '', line).strip()
                if clean_line:
                    response_lines.append(clean_line)
                    in_response = True

        if response_lines:
            return '\n'.join(response_lines)
        return None

    @staticmethod
    def _find_file_input_ref(snapshot: str) -> Optional[str]:
        """Find file input ref in snapshot."""
        for line in snapshot.splitlines():
            lower = line.lower()
            # Look for file input or upload-related elements
            if "file" in lower and ("input" in lower or "upload" in lower):
                match = re.search(r'\[ref=(\w+)\]', line)
                if match:
                    return match.group(1)
        # Fallback: look for any input that might be file-related
        for line in snapshot.splitlines():
            if "input" in line.lower() and "type" not in line.lower():
                match = re.search(r'\[ref=(\w+)\]', line)
                if match:
                    return match.group(1)
        return None

    @staticmethod
    def _find_button_ref(snapshot: str, keywords: List[str]) -> Optional[str]:
        """Find button ref in snapshot matching keywords."""
        for line in snapshot.splitlines():
            lower = line.lower()
            if "button" not in lower:
                continue
            if not any(keyword in lower for keyword in keywords):
                continue
            match = re.search(r'\[ref=(\w+)\]', line)
            if match:
                return match.group(1)
        return None
```

### scripts/patchright_auth.py

```python
#!/usr/bin/env python3
"""
Patchright-based Google Authentication for nblm

Uses Patchright (anti-detection Playwright fork) to bypass Google's
"This browser or app may not be secure" blocking for personal Gmail accounts.

Key techniques:
- Uses real Chrome executable (not Chrome for Testing)
- Persistent context maintains session
- No custom headers that trigger detection
- Patchright's anti-detection patches
"""

import json
import os
import shutil
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, Dict, Any, Tuple

from config import (
    GOOGLE_AUTH_FILE,
    SKILL_DIR,
)

# NotebookLM URL
NOTEBOOKLM_URL = "https://notebooklm.google.com"


# Patchright browser profile directory
PATCHRIGHT_PROFILE_DIR = SKILL_DIR / "data" / "patchright-profile"


def _find_chrome_executable() -> Optional[str]:
    """Find the real Chrome executable path on the current platform."""
    import platform
    system = platform.system()

    if system == "Darwin":  # macOS
        paths = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            os.path.expanduser("~/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        ]
    elif system == "Windows":
        paths = [
            os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
            os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
            os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
        ]
    else:  # Linux
        paths = [
            "/usr/bin/google-chrome",
            "/usr/bin/google-chrome-stable",
            "/opt/google/chrome/chrome",
        ]

    for path in paths:
        if os.path.isfile(path):
            return path
    return None


def _extract_storage_state(context) -> Dict[str, Any]:
    """Extract cookies and localStorage from browser context."""
    # Get cookies
    cookies = context.cookies()

    # Get localStorage from NotebookLM origin
    origins = []
    try:
        page = context.pages[0] if context.pages else None
        if page and "notebooklm.google.com" in page.url:
            local_storage = page.evaluate("() => Object.entries(localStorage)")
            origins.append({
                "origin": "https://notebooklm.google.com",
                "localStorage": [{"name": k, "value": v} for k, v in local_storage]
            })
    except Exception:
        pass  # localStorage extraction is optional

    return {
        "cookies": cookies,
        "origins": origins,
    }


def _save_auth_state(storage_state: Dict[str, Any]) -> None:
    """Save authentication state to google.json."""
    GOOGLE_AUTH_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Add timestamp
    storage_state["notebooklm_updated_at"] = datetime.now(timezone.utc).isoformat()

    with open(GOOGLE_AUTH_FILE, "w") as f:
        json.dump(storage_state, f, indent=2)


def _extract_email_from_page(page) -> Optional[str]:
    """Extract the logged-in user's email from the page."""
    try:
        email = page.evaluate("""
            () => {
                // Try aria-label on account button
                const accountBtn = document.querySelector('[aria-label*="@"]');
                if (accountBtn) {
                    const match = accountBtn.getAttribute('aria-label').match(/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}/);
                    if (match) return match[0];
                }

                // Try data attributes
                const elements = document.querySelectorAll('[data-email], [data-user-email]');
                for (const el of elements) {
                    const email = el.getAttribute('data-email') || el.getAttribute('data-user-email');
                    if (email && email.includes('@')) return email;
                }

                // Try text content in account-related elements
                const accountElements = document.querySelectorAll('[class*="account"], [class*="user"], [class*="profile"]');
                for (const el of accountElements) {
                    const match = el.textContent.match(/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}/);
                    if (match) return match[0];
                }

                return null;
            }
        """)
        return email
    except Exception:
        return None


def authenticate_with_patchright(
    timeout_seconds: int = 600,
    use_fresh_profile: bool = False
) -> tuple[bool, Optional[str], Optional[Dict[str, Any]]]:
    """
    Perform Google authentication using Patchright.

    Opens a real Chrome browser for user to log in manually.
    Waits for successful authentication, then extracts session data.

    Args:
        timeout_seconds: Maximum time to wait for user to complete login
        use_fresh_profile: If True, use a temporary profile to force account selection

    Returns:
        Tuple of (success, email, storage_state):
        - success: True if authentication succeeded
        - email: The authenticated user's email address (if extractable)
        - storage_state: Browser storage state dict for saving credentials
    """
    try:
        from patchright.sync_api import sync_playwright
    except ImportError:
        print("❌ Patchright not installed. Run: pip install patchright && patchright install chromium")
        return False, None, None

    # Find real Chrome executable - always use real Chrome
    chrome_path = _find_chrome_executable()
    if not chrome_path:
        print("❌ Google Chrome not found. Please install Chrome.")
        return False, None, None

    print("🔐 Opening Chrome for Google authentication...", flush=True)
    print(f"   Using: {chrome_path}", flush=True)
    print("   (Patchright anti-detection enabled)", flush=True)
    if use_fresh_profile:
        print("   (Fresh session for new account login)", flush=True)
    print(flush=True)

    # Determine profile directory
    temp_profile_dir = None
    if use_fresh_profile:
        # Use a temporary profile for adding new accounts
        # This avoids Chrome's profile switching when signing into a different account
        temp_profile_dir = tempfile.mkdtemp(prefix="nblm-auth-")
        profile_dir = temp_profile_dir
        print(f"🧹 Using temporary profile for clean login...", flush=True)
    else:
        # Use persistent profile for normal auth/re-auth
        PATCHRIGHT_PROFILE_DIR.mkdir(parents=True, exist_ok=True)
        profile_dir = str(PATCHRIGHT_PROFILE_DIR)

    try:
        with sync_playwright() as p:
            # Launch with anti-detection settings
            # Key: ignore_default_args removes --enable-automation flag
            # args disable additional automation indicators
            launch_args = [
                "--disable-blink-features=AutomationControlled",
                "--disable-infobars",
                "--disable-dev-shm-usage",
                "--no-first-run",
                "--no-default-browser-check",
                # Enable remote debugging so we can detect pages in other windows
                "--remote-debugging-port=0",
            ]

            # For fresh profile: disable Chrome sign-in and sync to prevent profile switching
            if use_fresh_profile:
                launch_args.extend([
                    "--disable-sync",
                    "--disable-features=ChromeWhatsNewUI",
                    "--no-service-autorun",
                    "--password-store=basic",
                ])

            # Build launch options
            launch_options = {
                "user_data_dir": profile_dir,
                "headless": False,               # Must be visible for auth
                "no_viewport": True,             # Don't override viewport
                "ignore_default_args": [
                    "--enable-automation",    # Removes automation banner
                    "--enable-blink-features=AutomationControlled",
                ],
                "args": launch_args,
            }

            # Only set executable_path if using real Chrome
            if chrome_path:
                launch_options["executable_path"] = chrome_path

            context = p.chromium.launch_persistent_context(**launch_options)

            page = context.pages[0] if context.pages else context.new_page()

            # Get CDP session for detecting pages across all windows
            cdp_session = None
            try:
                cdp_session = context.new_cdp_session(page)
            except Exception:
                pass  # CDP not available, will use context.pages only

            # Navigate to NotebookLM - it will redirect to Google login if needed
            print(f"🌐 Navigating to {NOTEBOOKLM_URL}...", flush=True)
            page.goto(NOTEBOOKLM_URL, wait_until="domcontentloaded")

            # Wait for user to complete authentication
            print(flush=True)
            print("⏳ Please complete login in the browser window...", flush=True)
            print("   (DO NOT close the browser - it will close automatically)", flush=True)
            print(flush=True)

            def check_cdp_for_notebooklm() -> bool:
                """Use CDP to check if any Chrome page has NotebookLM."""
                if not cdp_session:
                    return False
                try:
                    result = cdp_session.send("Target.getTargets")
                    for target in result.get("targetInfos", []):
                        url = target.get("url", "")
                        if "notebooklm.google.com" in url and "accounts.google.com" not in url:
                            return True
                except Exception:
                    pass
                return False

            start_time = time.time()
            authenticated = False
            auth_page = None
            last_url = ""
            check_count = 0

            while time.time() - start_time < timeout_seconds:
                try:
                    # Check if browser/page is still open
                    if not context.pages or len(context.pages) == 0:
                        # Browser was closed by user
                        print("⚠️ Browser was closed manually", flush=True)
                        # If we were on NotebookLM, try to save what we have
                        if "notebooklm.google.com" in last_url:
                            print("   Attempting to save session from last URL...", flush=True)
                            authenticated = True
                        break

                    # Check ALL pages in context (Google may open new tabs)
                    for p in context.pages:
                        try:
                            current_url = p.url
                            # Check if any page reached NotebookLM
                            if "notebooklm.google.com" in current_url:
                                if "accounts.google.com" not in current_url and "/signin" not in current_url:
                                    print("   ✓ Detected NotebookLM homepage!", flush=True)
                                    auth_page = p
                                    time.sleep(2)
                                    authenticated = True
                                    break
                        except Exception:
                            continue  # Page might be closing

                    if authenticated:
                        break

                    # Also check via CDP for pages in other Chrome windows
                    if not authenticated and check_cdp_for_notebooklm():
                        print("   ✓ Detected NotebookLM in another window via CDP!", flush=True)
                        time.sleep(2)
                        authenticated = True
                        break

                    # Use first page for status display
                    current_url = context.pages[0].url if context.pages else ""
                    check_count += 1

                    # Debug: show URL periodically
                    if check_count % 5 == 1:  # Every 5 seconds
                        num_pages = len(context.pages)
                        page_info = f" ({num_pages} tabs)" if num_pages > 1 else ""
                        print(f"   Checking: {current_url[:60]}{page_info}", flush=True)

                    last_url = current_url
                    time.sleep(1)
                except Exception as e:
                    # Browser might have been closed
                    error_msg = str(e)
                    if "closed" in error_msg.lower():
                        print("⚠️ Browser was closed", flush=True)
                        if "notebooklm.google.com" in last_url:
                            authenticated = True
                    else:
                        print(f"❌ Browser error: {e}", flush=True)
                    break

            # Use the page where auth completed, or first page
            page = auth_page if auth_page else (context.pages[0] if context.pages else None)

            if authenticated:
                print("✅ Authentication successful!", flush=True)

                # If auth was detected via CDP (another window), navigate our page to NotebookLM
                # to get the cookies (session is shared across windows)
                if page and "notebooklm.google.com" not in page.url:
                    print("   Navigating to NotebookLM to capture session...", flush=True)
                    try:
                        page.goto(NOTEBOOKLM_URL, wait_until="domcontentloaded")
                        time.sleep(2)  # Wait for page to load
                    except Exception:
                        pass

                # Extract email and storage state before browser closes
                try:
                    email = _extract_email_from_page(page)
                    if email:
                        print(f"   ✓ Logged in as: {email}", flush=True)
                    storage_state = _extract_storage_state(context)
                except Exception:
                    # Browser already closed, can't extract
                    print("   ⚠️ Could not extract session (browser closed)", flush=True)
                    email = None
                    storage_state = None
            else:
                print("❌ Authentication timed out", flush=True)
                email = None
                storage_state = None

            context.close()

            # Clean up temporary profile if used
            if temp_profile_dir and os.path.exists(temp_profile_dir):
                try:
                    shutil.rmtree(temp_profile_dir)
                except Exception:
                    pass  # Best effort cleanup

            return authenticated, email, storage_state
    except Exception as e:
        print(f"❌ Authentication error: {e}", flush=True)
        # Clean up temporary profile on error
        if temp_profile_dir and os.path.exists(temp_profile_dir):
            try:
                shutil.rmtree(temp_profile_dir)
            except Exception:
                pass
        return False, None, None


def clear_patchright_profile() -> bool:
    """Clear the Patchright browser profile for fresh auth."""
    import shutil

    if PATCHRIGHT_PROFILE_DIR.exists():
        shutil.rmtree(PATCHRIGHT_PROFILE_DIR)
        print(f"   ✓ Cleared Patchright profile")
        return True
    return False


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "clear":
        clear_patchright_profile()
    else:
        success, email, storage_state = authenticate_with_patchright()
        if success:
            print(f"Email: {email}")
            # Save for backward compatibility when run standalone
            if storage_state:
                _save_auth_state(storage_state)
        sys.exit(0 if success else 1)
```

### scripts/run.py

```python
#!/usr/bin/env python3
"""
Universal runner for NotebookLM skill scripts
Ensures all scripts run with the correct virtual environment
"""

import hashlib
import json
import os
import sys
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path


AGENT_PROCESS_HINTS = ("codex", "claude", "claude-code", "claude_code")
IGNORED_PROCESS_NAMES = {
    # Unix shells
    "bash",
    "dash",
    "fish",
    "sh",
    "zsh",
    # Windows shells
    "cmd",
    "cmd.exe",
    "powershell",
    "powershell.exe",
    "pwsh",
    "pwsh.exe",
    # Interpreters
    "python",
    "python3",
    "python.exe",
    "node",
    "node.exe",
    "npm",
    "npm.cmd",
}

# Scripts that skip auth pre-check
SKIP_AUTH_CHECK = {
    "auth_manager.py",      # Handles its own auth
    "cleanup_manager.py",   # Cleanup doesn't need auth
    "setup_environment.py", # Setup script
    "init_platform.py",     # Platform initialization
}

# Timeouts for long-running operations (in seconds)
TIMEOUT_VENV_SETUP = 600      # 10 minutes
TIMEOUT_PIP_INSTALL = 600     # 10 minutes
TIMEOUT_NPM_INSTALL = 600     # 10 minutes
TIMEOUT_AUTH_SETUP = 600      # 10 minutes (user interaction)


def _get_process_info(pid: int):
    """Return (ppid, command) for a PID, or None on failure."""
    try:
        result = subprocess.run(
            ["ps", "-p", str(pid), "-o", "pid=,ppid=,command="],
            capture_output=True,
            text=True,
            check=False,
        )
    except Exception:
        return None

    if result.returncode != 0:
        return None

    line = result.stdout.strip()
    if not line:
        return None

    parts = line.split(None, 2)
    if len(parts) < 2:
        return None

    try:
        ppid = int(parts[1])
    except ValueError:
        return None

    command = parts[2] if len(parts) > 2 else ""
    return ppid, command


def _looks_like_agent(command: str) -> bool:
    lower = command.lower()
    return any(hint in lower for hint in AGENT_PROCESS_HINTS)


def _is_ignored_command(command: str) -> bool:
    if not command:
        return True
    base = Path(command.split()[0]).name.lower()
    return base in IGNORED_PROCESS_NAMES


def _detect_owner_pid():
    """Best-effort owner PID detection for CLI agents."""
    if os.name == "nt":
        return os.getppid()

    pid = os.getppid()
    fallback_pid = None
    seen = set()

    for _ in range(20):
        if pid <= 1 or pid in seen:
            break
        seen.add(pid)

        info = _get_process_info(pid)
        if not info:
            break

        ppid, command = info
        if _looks_like_agent(command):
            return pid
        if fallback_pid is None and not _is_ignored_command(command):
            fallback_pid = pid

        if not ppid or ppid == pid:
            break
        pid = ppid

    return fallback_pid


def get_venv_python():
    """Get the virtual environment Python executable"""
    skill_dir = Path(__file__).parent.parent
    venv_dir = skill_dir / ".venv"

    if os.name == 'nt':  # Windows
        venv_python = venv_dir / "Scripts" / "python.exe"
    else:  # Unix/Linux/Mac
        venv_python = venv_dir / "bin" / "python"

    return venv_python


def ensure_venv():
    """Ensure virtual environment exists"""
    skill_dir = Path(__file__).parent.parent
    venv_dir = skill_dir / ".venv"
    setup_script = skill_dir / "scripts" / "setup_environment.py"

    # Check if venv exists
    if not venv_dir.exists():
        print("🔧 First-time setup: Creating virtual environment...")
        print("   This may take a minute...")

        # Run setup with system Python
        try:
            result = subprocess.run(
                [sys.executable, str(setup_script)],
                timeout=TIMEOUT_VENV_SETUP
            )
        except subprocess.TimeoutExpired:
            print(f"❌ Venv setup timed out after {TIMEOUT_VENV_SETUP}s")
            sys.exit(1)

        if result.returncode != 0:
            print("❌ Failed to set up environment")
            sys.exit(1)

        print("✅ Environment ready!")

    return get_venv_python()


def _get_requirements_hash(requirements_file: Path) -> str:
    """Compute SHA256 hash of requirements.txt"""
    if not requirements_file.exists():
        return ""
    content = requirements_file.read_bytes()
    return hashlib.sha256(content).hexdigest()


def ensure_pip_deps():
    """Ensure pip dependencies are installed and up-to-date"""
    skill_dir = Path(__file__).parent.parent
    venv_dir = skill_dir / ".venv"
    requirements_file = skill_dir / "requirements.txt"
    hash_file = venv_dir / ".requirements.hash"

    if not requirements_file.exists():
        return  # No requirements file

    current_hash = _get_requirements_hash(requirements_file)

    # Check if hash matches
    if hash_file.exists():
        stored_hash = hash_file.read_text().strip()
        if stored_hash == current_hash:
            return  # Dependencies up-to-date

    # Install/update dependencies
    print("📦 Installing Python dependencies...")
    venv_python = get_venv_python()
    try:
        result = subprocess.run(
            [str(venv_python), "-m", "pip", "install", "-r", str(requirements_file), "--quiet"],
            capture_output=True,
            text=True,
            timeout=TIMEOUT_PIP_INSTALL
        )
    except subprocess.TimeoutExpired:
        print(f"⚠️ pip install timed out after {TIMEOUT_PIP_INSTALL}s")
        print("   Try running manually: pip install -r requirements.txt")
        return

    if result.returncode != 0:
        print(f"⚠️ pip install failed: {result.stderr}")
        print("   Try running: pip install -r requirements.txt")
    else:
        # Save hash on success
        hash_file.write_text(current_hash)
        print("✅ Python dependencies installed")
        # Install Patchright browser if patchright was installed
        _ensure_patchright_browser(venv_python)


def _ensure_patchright_browser(venv_python: Path):
    """Ensure Patchright browser is installed for Google auth."""
    skill_dir = Path(__file__).parent.parent
    patchright_marker = skill_dir / ".venv" / ".patchright-browser-installed"

    # Skip if already installed
    if patchright_marker.exists():
        return

    # Check if patchright is installed
    try:
        result = subprocess.run(
            [str(venv_python), "-c", "import patchright"],
            capture_output=True,
            timeout=10
        )
        if result.returncode != 0:
            return  # Patchright not installed, skip
    except Exception:
        return

    # Install Patchright browser
    print("📦 Installing Patchright browser for Google auth...")
    try:
        patchright_cmd = skill_dir / ".venv" / "bin" / "patchright"
        if os.name == 'nt':
            patchright_cmd = skill_dir / ".venv" / "Scripts" / "patchright.exe"

        result = subprocess.run(
            [str(patchright_cmd), "install", "chromium"],
            capture_output=True,
            text=True,
            timeout=300  # 5 minutes for browser download
        )
        if result.returncode == 0:
            patchright_marker.write_text("installed")
            print("✅ Patchright browser installed")
        else:
            print(f"⚠️ Patchright browser install failed: {result.stderr}")
    except subprocess.TimeoutExpired:
        print("⚠️ Patchright browser install timed out")
    except Exception as e:
        print(f"⚠️ Patchright browser install error: {e}")


def _get_npm_command():
    """Get the npm command for the current platform."""
    if os.name == 'nt':  # Windows
        return "npm.cmd"
    return "npm"


def ensure_node_deps():
    """Ensure Node.js dependencies are installed"""
    skill_dir = Path(__file__).parent.parent
    package_json = skill_dir / "package.json"
    node_modules = skill_dir / "node_modules"

    if not package_json.exists():
        return  # No Node.js dependencies needed

    if not node_modules.exists():
        print("📦 Installing agent-browser...")
        npm_cmd = _get_npm_command()
        try:
            result = subprocess.run(
                [npm_cmd, "install"],
                cwd=str(skill_dir),
                capture_output=True,
                text=True,
                timeout=TIMEOUT_NPM_INSTALL
            )
        except subprocess.TimeoutExpired:
            print(f"⚠️ npm install timed out after {TIMEOUT_NPM_INSTALL}s")
            print("   Please run manually: npm install")
            return

        if result.returncode != 0:
            print(f"⚠️ npm install failed: {result.stderr}")
            print("   Please ensure Node.js and npm are installed")
        else:
            print("✅ agent-browser installed")


def _prompt_auth_setup():
    """Trigger interactive auth setup, return True on success."""
    print("🔐 Google authentication required. Opening browser...")
    print("   Please complete login in the browser window.")
    print(f"   (Timeout: {TIMEOUT_AUTH_SETUP // 60} minutes)")
    print()

    venv_python = get_venv_python()
    skill_dir = Path(__file__).parent.parent
    auth_script = skill_dir / "scripts" / "auth_manager.py"

    try:
        result = subprocess.run(
            [str(venv_python), str(auth_script), "setup", "--service", "google"],
            timeout=TIMEOUT_AUTH_SETUP
        )
    except subprocess.TimeoutExpired:
        print(f"❌ Authentication timed out after {TIMEOUT_AUTH_SETUP // 60} minutes.")
        print("   Please try again: python scripts/run.py auth_manager.py setup")
        sys.exit(1)

    if result.returncode != 0:
        print("❌ Authentication failed. Cannot proceed.")
        sys.exit(1)

    print()  # Blank line after auth success
    return True


def _prompt_auth_reauth():
    """Trigger interactive reauth for expired credentials, return True on success."""
    print("🔐 Re-authenticating expired Google session...")
    print("   Please complete login in the browser window.")
    print(f"   (Timeout: {TIMEOUT_AUTH_SETUP // 60} minutes)")
    print()

    venv_python = get_venv_python()
    skill_dir = Path(__file__).parent.parent
    auth_script = skill_dir / "scripts" / "auth_manager.py"

    try:
        result = subprocess.run(
            [str(venv_python), str(auth_script), "reauth", "--service", "google"],
            timeout=TIMEOUT_AUTH_SETUP
        )
    except subprocess.TimeoutExpired:
        print(f"❌ Re-authentication timed out after {TIMEOUT_AUTH_SETUP // 60} minutes.")
        print("   Please try again: python scripts/run.py auth_manager.py reauth")
        sys.exit(1)

    if result.returncode != 0:
        print("❌ Re-authentication failed. Cannot proceed.")
        sys.exit(1)

    print()  # Blank line after auth success
    return True


def ensure_google_auth():
    """Ensure Google authentication is valid and fresh, prompting setup if needed."""
    skill_dir = Path(__file__).parent.parent
    TTL_DAYS = 10

    # Multi-account structure: check google/index.json first
    index_file = skill_dir / "data" / "auth" / "google" / "index.json"
    legacy_auth_file = skill_dir / "data" / "auth" / "google.json"

    if index_file.exists():
        # Multi-account mode: find active account's auth file
        try:
            index_data = json.loads(index_file.read_text())
            active_index = index_data.get("active_account")
            if active_index:
                for acc in index_data.get("accounts", []):
                    if acc.get("index") == active_index:
                        auth_file = skill_dir / "data" / "auth" / "google" / acc.get("file", "")
                        break
                else:
                    auth_file = None
            else:
                auth_file = None
        except (json.JSONDecodeError, IOError):
            auth_file = None
    elif legacy_auth_file.exists():
        auth_file = legacy_auth_file
    else:
        auth_file = None

    # Check 1: File exists
    if not auth_file or not auth_file.exists():
        return _prompt_auth_setup()

    # Check 2: Valid structure
    try:
        payload = json.loads(auth_file.read_text())
    except (json.JSONDecodeError, IOError):
        return _prompt_auth_setup()

    if not payload.get("cookies") and not payload.get("origins"):
        return _prompt_auth_setup()

    # Check 3: Freshness (notebooklm_updated_at within TTL)
    updated_at = payload.get("notebooklm_updated_at")
    if updated_at:
        try:
            timestamp = datetime.fromisoformat(updated_at)
            if timestamp.tzinfo is None:
                timestamp = timestamp.replace(tzinfo=timezone.utc)
            age = datetime.now(timezone.utc) - timestamp
            if age > timedelta(days=TTL_DAYS):
                print(f"⚠️ Google auth expired ({age.days} days old)")
                return _prompt_auth_reauth()  # Reauth existing account, not fresh setup
        except ValueError:
            pass  # Invalid timestamp, but cookies exist - proceed

    # All checks passed - silent success
    return True


def should_skip_auth_check(script_name: str, script_args: list) -> bool:
    """Determine if this invocation should skip auth pre-check."""
    # Skip for help flags
    if "--help" in script_args or "-h" in script_args:
        return True

    # Skip for scripts that don't need auth
    if script_name in SKIP_AUTH_CHECK:
        return True

    return False


def ensure_owner_pid_env():
    """Ensure agent-browser owner PID is set for watchdog cleanup"""
    if not os.environ.get("AGENT_BROWSER_OWNER_PID"):
        owner_pid = _detect_owner_pid()
        if owner_pid is None:
            owner_pid = os.getppid()
        os.environ["AGENT_BROWSER_OWNER_PID"] = str(owner_pid)


def main():
    """Main runner"""
    # Handle init command for platform initialization
    if len(sys.argv) >= 2 and sys.argv[1] == "init":
        skill_dir = Path(__file__).parent.parent
        init_script = skill_dir / "scripts" / "init_platform.py"

        # Pass remaining args to init_platform.py
        init_args = sys.argv[2:]
        cmd = [sys.executable, str(init_script)] + init_args
        result = subprocess.run(cmd)
        sys.exit(result.returncode)

    # Handle --check-deps flag for pre-flight dependency check
    if len(sys.argv) >= 2 and sys.argv[1] == "--check-deps":
        print("🔍 Checking dependencies...")
        skill_dir = Path(__file__).parent.parent

        # Check Python venv
        venv_python = get_venv_python()
        if not venv_python.exists():
            print("📦 Setting up Python environment...")
            ensure_venv()
        else:
            print("✅ Python environment ready")

        # Check pip dependencies
        ensure_pip_deps()

        # Check Node.js deps
        node_modules = skill_dir / "node_modules"
        if not node_modules.exists():
            print("📦 Installing Node.js dependencies...")
            ensure_node_deps()
        else:
            print("✅ Node.js dependencies ready")

        print("✅ All dependencies installed")
        sys.exit(0)

    if len(sys.argv) < 2:
        print("Usage: python run.py <script_name> [args...]")
        print("\nAvailable scripts:")
        print("  ask_question.py    - Query NotebookLM")
        print("  notebook_manager.py - Manage notebook library")
        print("  session_manager.py  - Manage sessions")
        print("  auth_manager.py     - Handle authentication")
        print("  cleanup_manager.py  - Clean up skill data")
        sys.exit(1)

    script_name = sys.argv[1]
    script_args = sys.argv[2:]

    # Handle both "scripts/script.py" and "script.py" formats
    if script_name.startswith('scripts/'):
        # Remove the scripts/ prefix if provided
        script_name = script_name[8:]  # len('scripts/') = 8

    # Ensure .py extension
    if not script_name.endswith('.py'):
        script_name += '.py'

    # Get script path
    skill_dir = Path(__file__).parent.parent
    script_path = skill_dir / "scripts" / script_name

    if not script_path.exists():
        print(f"❌ Script not found: {script_name}")
        print(f"   Working directory: {Path.cwd()}")
        print(f"   Skill directory: {skill_dir}")
        print(f"   Looked for: {script_path}")
        sys.exit(1)

    # Ensure venv exists and get Python executable
    venv_python = ensure_venv()
    ensure_pip_deps()
    ensure_node_deps()
    ensure_owner_pid_env()

    # Auth pre-check (unless skipped)
    if not should_skip_auth_check(script_name, script_args):
        ensure_google_auth()

    # Build command
    cmd = [str(venv_python), str(script_path)] + script_args

    # Run the script
    try:
        result = subprocess.run(cmd)
        sys.exit(result.returncode)
    except KeyboardInterrupt:
        print("\n⚠️ Interrupted by user")
        sys.exit(130)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/setup_environment.py

```python
#!/usr/bin/env python3
"""
Environment Setup for nblm
Manages virtual environment and dependencies automatically
"""

import os
import sys
import subprocess
import venv
from pathlib import Path


def _get_npm_command():
    """Get the npm command for the current platform."""
    if os.name == 'nt':  # Windows
        return "npm.cmd"
    return "npm"


class SkillEnvironment:
    """Manages skill-specific virtual environment"""

    def __init__(self):
        # Skill directory paths
        self.skill_dir = Path(__file__).parent.parent
        self.venv_dir = self.skill_dir / ".venv"
        self.requirements_file = self.skill_dir / "requirements.txt"

        # Python executable in venv
        if os.name == 'nt':  # Windows
            self.venv_python = self.venv_dir / "Scripts" / "python.exe"
            self.venv_pip = self.venv_dir / "Scripts" / "pip.exe"
        else:  # Unix/Linux/Mac
            self.venv_python = self.venv_dir / "bin" / "python"
            self.venv_pip = self.venv_dir / "bin" / "pip"

    def ensure_venv(self) -> bool:
        """Ensure virtual environment exists and is set up"""

        # Check if we're already in the correct venv
        if self.is_in_skill_venv():
            print("✅ Already running in skill virtual environment")
            return True

        # Create venv if it doesn't exist
        if not self.venv_dir.exists():
            print(f"🔧 Creating virtual environment in {self.venv_dir.name}/")
            try:
                venv.create(self.venv_dir, with_pip=True)
                print("✅ Virtual environment created")
            except Exception as e:
                print(f"❌ Failed to create venv: {e}")
                return False

        # Install/update dependencies
        if self.requirements_file.exists():
            print("📦 Installing dependencies...")
            try:
                # Upgrade pip first
                subprocess.run(
                    [str(self.venv_pip), "install", "--upgrade", "pip"],
                    check=True,
                    capture_output=True,
                    text=True
                )

                # Install requirements
                result = subprocess.run(
                    [str(self.venv_pip), "install", "-r", str(self.requirements_file)],
                    check=True,
                    capture_output=True,
                    text=True
                )
                print("✅ Dependencies installed")

                # Install Node.js dependencies if present
                package_json = self.skill_dir / "package.json"
                if package_json.exists():
                    print("📦 Installing Node.js dependencies...")
                    npm_cmd = _get_npm_command()
                    try:
                        subprocess.run(
                            [npm_cmd, "install"],
                            check=True,
                            capture_output=True,
                            text=True,
                            cwd=str(self.skill_dir)
                        )
                        print("✅ Node.js dependencies installed")
                        print("🌐 Installing Playwright browsers...")
                        try:
                            subprocess.run(
                                [npm_cmd, "run", "install-browsers"],
                                check=True,
                                capture_output=True,
                                text=True,
                                cwd=str(self.skill_dir)
                            )
                            print("✅ Playwright browsers installed")
                        except subprocess.CalledProcessError as e:
                            print(f"⚠️ Warning: browser install failed: {e}")
                            print("   You may need to run manually: npm run install-browsers")
                    except subprocess.CalledProcessError as e:
                        print(f"⚠️ Warning: npm install failed: {e}")
                        print("   Ensure Node.js and npm are installed")

                return True
            except subprocess.CalledProcessError as e:
                print(f"❌ Failed to install dependencies: {e}")
                print(f"   Output: {e.output if hasattr(e, 'output') else 'No output'}")
                return False
        else:
            print("⚠️ No requirements.txt found, skipping dependency installation")
            return True

    def is_in_skill_venv(self) -> bool:
        """Check if we're already running in the skill's venv"""
        if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
            # We're in a venv, check if it's ours
            venv_path = Path(sys.prefix)
            return venv_path == self.venv_dir
        return False

    def get_python_executable(self) -> str:
        """Get the correct Python executable to use"""
        if self.venv_python.exists():
            return str(self.venv_python)
        return sys.executable

    def run_script(self, script_name: str, args: list = None) -> int:
        """Run a script with the virtual environment"""
        script_path = self.skill_dir / "scripts" / script_name

        if not script_path.exists():
            print(f"❌ Script not found: {script_path}")
            return 1

        # Ensure venv is set up
        if not self.ensure_venv():
            print("❌ Failed to set up environment")
            return 1

        # Build command
        cmd = [str(self.venv_python), str(script_path)]
        if args:
            cmd.extend(args)

        print(f"🚀 Running: {script_name} with venv Python")

        try:
            # Run the script with venv Python
            result = subprocess.run(cmd)
            return result.returncode
        except Exception as e:
            print(f"❌ Failed to run script: {e}")
            return 1

    def activate_instructions(self) -> str:
        """Get instructions for manual activation"""
        if os.name == 'nt':
            activate = self.venv_dir / "Scripts" / "activate.bat"
            return f"Run: {activate}"
        else:
            activate = self.venv_dir / "bin" / "activate"
            return f"Run: source {activate}"


def main():
    """Main entry point for environment setup"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Setup NotebookLM skill environment'
    )

    parser.add_argument(
        '--check',
        action='store_true',
        help='Check if environment is set up'
    )

    parser.add_argument(
        '--run',
        help='Run a script with the venv (e.g., --run ask_question.py)'
    )

    parser.add_argument(
        'args',
        nargs='*',
        help='Arguments to pass to the script'
    )

    args = parser.parse_args()

    env = SkillEnvironment()

    if args.check:
        if env.venv_dir.exists():
            print(f"✅ Virtual environment exists: {env.venv_dir}")
            print(f"   Python: {env.get_python_executable()}")
            print(f"   To activate manually: {env.activate_instructions()}")
        else:
            print(f"❌ No virtual environment found")
            print(f"   Run setup_environment.py to create it")
        return

    if args.run:
        # Run a script with venv
        return env.run_script(args.run, args.args)

    # Default: ensure environment is set up
    if env.ensure_venv():
        print("\n✅ Environment ready!")
        print(f"   Virtual env: {env.venv_dir}")
        print(f"   Python: {env.get_python_executable()}")
        print(f"\nTo activate manually: {env.activate_instructions()}")
        print(f"Or run scripts directly: python setup_environment.py --run script_name.py")
    else:
        print("\n❌ Environment setup failed")
        return 1


if __name__ == "__main__":
    sys.exit(main() or 0)
```

### scripts/source_manager.py

```python
#!/usr/bin/env python3
"""
Unified source ingestion for NotebookLM.
"""

import argparse
import asyncio
import json
import re
import sys
import tempfile
from pathlib import Path
from typing import List, Optional, Union

from agent_browser_client import AgentBrowserClient
from auth_manager import AuthManager
from config import DEFAULT_SESSION_ID
from notebook_manager import NotebookLibrary, extract_notebook_id
from notebooklm_wrapper import NotebookLMWrapper, NotebookLMError
from sync_manager import SyncManager
from zlibrary.downloader import ZLibraryDownloader
from zlibrary import epub_converter
from account_manager import AccountManager


def _resolve_notebook_target(args, file_title: str) -> tuple[Optional[str], bool]:
    """Resolve which notebook to use based on CLI args.

    Returns:
        (notebook_id, create_new) tuple:
        - (id, False) = use existing notebook with given ID (real NotebookLM UUID)
        - (None, True) = create new notebook
        - Raises SystemExit if invalid combination
    """
    library = NotebookLibrary()

    # Explicit notebook ID takes priority
    if args.notebook_id:
        return (args.notebook_id, False)

    # --use-active flag
    if args.use_active:
        active = library.get_active_notebook()
        if not active:
            print("❌ No active notebook set.", file=sys.stderr)
            print("   Set one with: python scripts/run.py notebook_manager.py activate --id <id>", file=sys.stderr)
            print("   Or use --create-new to create a new notebook", file=sys.stderr)
            raise SystemExit(1)
        print(f"📓 Using active notebook: \"{active.get('name', 'Unnamed')}\"")

        # Extract real NotebookLM UUID from URL (not library ID)
        url = active.get("url")
        if url:
            real_uuid = extract_notebook_id(url)
            if real_uuid:
                return (real_uuid, False)

        # Fallback: if no URL or extraction failed, use library ID (may not be UUID)
        return (active.get("id"), False)

    # --create-new flag
    if args.create_new:
        print(f"📓 Will create new notebook: \"{file_title}\"")
        return (None, True)

    # Neither flag provided - show error with options
    active = library.get_active_notebook()
    print("❌ No notebook specified. Please choose one of:", file=sys.stderr)
    print(file=sys.stderr)
    if active:
        print(f"  --use-active    Upload to active notebook: \"{active.get('name', 'Unnamed')}\"", file=sys.stderr)
    print(f"  --create-new    Create new notebook named after the file", file=sys.stderr)
    print(f"  --notebook-id   Specify notebook ID explicitly", file=sys.stderr)
    raise SystemExit(1)


class SourceManager:
    """Unified source ingestion for NotebookLM."""

    def __init__(
        self,
        auth_manager: Optional[AuthManager] = None,
        client: Optional[AgentBrowserClient] = None,
        downloader_cls=ZLibraryDownloader,
        converter=epub_converter,
    ):
        self.auth = auth_manager or AuthManager()
        self.client = client or AgentBrowserClient(session_id=DEFAULT_SESSION_ID)
        self.downloader_cls = downloader_cls
        self.converter = converter

    @staticmethod
    def _is_zlibrary_url(url: str) -> bool:
        domains = ["zlib.li", "z-lib.org", "zlibrary.org", "zh.zlib.li"]
        return any(domain in url for domain in domains)

    @staticmethod
    def _sanitize_title(file_path: Path) -> str:
        title = file_path.stem
        title = re.sub(r'_part\d+$', '', title)
        title = title.replace('_', ' ')
        title = re.sub(r'\[.*?\]', '', title)
        title = re.sub(r'\(.*?\)', '', title)
        title = re.sub(r'\s+', ' ', title).strip()
        if len(title) > 50:
            title = title[:50] + "..."
        return title

    @staticmethod
    def _extract_notebook_id_from_url(notebook_url: str) -> Optional[str]:
        if not notebook_url:
            return None
        match = re.search(r"/notebook/([^/?#]+)", notebook_url)
        if match:
            return match.group(1)
        return None

    async def _wait_for_sources_ready_async(
        self,
        wrapper: NotebookLMWrapper,
        notebook_id: str,
        source_ids: List[str],
    ) -> Optional[dict]:
        """Wait for sources to be ready using async wrapper."""
        if not source_ids:
            return None

        unique_ids = list(dict.fromkeys(source_ids))
        total = len(unique_ids)
        print(f"Waiting for NotebookLM to process {total} source(s)...", file=sys.stderr, flush=True)

        last_ready = None
        while True:
            sources = await wrapper.list_sources(notebook_id)
            status_by_id = {src["source_id"]: src for src in sources}

            ready_count = 0
            for source_id in unique_ids:
                source = status_by_id.get(source_id)
                if not source:
                    continue
                if source.get("is_ready"):
                    ready_count += 1

            if last_ready is None or ready_count != last_ready:
                print(f"Ready: {ready_count}/{total}", file=sys.stderr, flush=True)
                last_ready = ready_count

            if ready_count >= total:
                return None

            await asyncio.sleep(2)

    async def add_from_file(
        self,
        file_path: Union[Path, List[Path]],
        notebook_id: Optional[str] = None,
        source_label: str = "upload",
    ) -> dict:
        """Upload local file(s) to NotebookLM."""
        paths = file_path if isinstance(file_path, list) else [file_path]
        for path in paths:
            if not Path(path).exists():
                raise FileNotFoundError(f"File not found: {path}")

        title = self._sanitize_title(Path(paths[0]))
        created_notebook = False

        notebook_url = None
        resolved_notebook_id = notebook_id

        if not self.auth.is_authenticated("google"):
            return {
                "success": False,
                "error": "Google authentication required",
                "recovery": "Run: python scripts/run.py auth_manager.py setup",
            }

        async with NotebookLMWrapper() as wrapper:
            if not notebook_id:
                try:
                    result = await wrapper.create_notebook(title)
                    notebook_id = result["id"]
                    created_notebook = True
                    resolved_notebook_id = notebook_id
                except NotebookLMError as e:
                    return {
                        "success": False,
                        "error": e.message,
                        "recovery": e.recovery,
                    }
            else:
                library = NotebookLibrary()
                notebook = library.get_notebook(notebook_id)
                if notebook:
                    notebook_url = notebook.get("url")
                    resolved_notebook_id = self._extract_notebook_id_from_url(notebook_url) or notebook_id
                else:
                    is_uuid = bool(re.fullmatch(r"[a-f0-9-]{36}", notebook_id or "", re.IGNORECASE))
                    if not is_uuid:
                        return {
                            "success": False,
                            "error": f"Notebook '{notebook_id}' not found in library",
                            "recovery": "Run: python scripts/run.py notebook_manager.py list",
                        }

            if not notebook_url:
                notebook_url = f"https://notebooklm.google.com/notebook/{resolved_notebook_id}"

            # Upload files using the wrapper
            source_ids = []
            try:
                for path in paths:
                    result = await wrapper.add_file(resolved_notebook_id, Path(path))
                    if result.get("source_id"):
                        source_ids.append(result["source_id"])
            except NotebookLMError as e:
                return {
                    "success": False,
                    "error": e.message,
                    "recovery": e.recovery,
                }

            if created_notebook:
                try:
                    library = NotebookLibrary()
                    description = f"Imported from {source_label}: {title}"
                    library.add_notebook(
                        url=notebook_url,
                        name=title,
                        description=description,
                        topics=[source_label],
                        notebook_id=notebook_id,  # Use actual UUID from NotebookLM
                    )
                    library.select_notebook(notebook_id)
                    print(f"✅ Activated notebook: {title}")
                except Exception as e:
                    print(f"⚠️ Warning: Could not activate notebook: {e}")

            if not source_ids:
                return {"success": False, "error": "Upload failed"}

            # Wait for sources to be ready
            try:
                wait_error = await self._wait_for_sources_ready_async(wrapper, resolved_notebook_id, source_ids)
            except NotebookLMError as e:
                return {
                    "success": False,
                    "error": e.message,
                    "recovery": e.recovery,
                }
            if wait_error:
                return wait_error

        if len(paths) > 1:
            return {
                "success": True,
                "notebook_id": notebook_id,
                "source_ids": source_ids,
                "title": title,
                "chunks": len(paths)
            }

        return {
            "success": True,
            "notebook_id": notebook_id,
            "source_id": source_ids[0],
            "title": title
        }

    async def add_from_zlibrary(self, url: str, notebook_id: Optional[str] = None) -> dict:
        """Download from Z-Library and upload to NotebookLM."""
        if not self.auth.is_authenticated("zlibrary"):
            raise RuntimeError(
                "Z-Library authentication required. "
                "Run: python scripts/run.py auth_manager.py setup --service zlibrary"
            )

        self.client.connect()
        try:
            # Let restore_auth handle navigation - don't navigate here
            self.auth.restore_auth("zlibrary", client=self.client)
            downloader = self.downloader_cls(self.client)
            file_path, file_format = downloader.download(url)
            self.auth.save_auth("zlibrary", client=self.client)
        finally:
            self.client.disconnect()

        if file_format == "epub" or Path(file_path).suffix.lower() == ".epub":
            output_path = Path(tempfile.gettempdir()) / f"{Path(file_path).stem}.md"
            converted = self.converter.convert_epub_to_markdown(file_path, output_path)
            return await self.add_from_file(converted, notebook_id, source_label="zlibrary")

        return await self.add_from_file(Path(file_path), notebook_id, source_label="zlibrary")

    async def add_from_url(self, url: str, notebook_id: Optional[str] = None) -> dict:
        """Smart routing based on URL pattern."""
        if self._is_zlibrary_url(url):
            return await self.add_from_zlibrary(url, notebook_id)
        raise ValueError(f"Unsupported URL: {url}")


async def async_main():
    parser = argparse.ArgumentParser(description="Add sources to NotebookLM")
    parser.add_argument("command", choices=["add", "sync"], help="Command to run")
    parser.add_argument("--url", help="Source URL")
    parser.add_argument("--file", help="Local file path")
    parser.add_argument("--notebook-id", help="Existing notebook ID")
    parser.add_argument("--use-active", action="store_true",
                        help="Upload to currently active notebook")
    parser.add_argument("--create-new", action="store_true",
                        help="Create a new notebook for the upload")

    # Sync command arguments
    parser.add_argument("folder", nargs="?", help="Folder path to sync")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show sync plan without executing")
    parser.add_argument("--rebuild", action="store_true",
                        help="Force rebuild tracking file (re-hash all files)")

    args = parser.parse_args()

    # Validate mutually exclusive options
    if args.use_active and args.create_new:
        print("❌ Cannot use both --use-active and --create-new", file=sys.stderr)
        raise SystemExit(1)
    if args.notebook_id and (args.use_active or args.create_new):
        print("❌ Cannot use --notebook-id with --use-active or --create-new", file=sys.stderr)
        raise SystemExit(1)

    manager = SourceManager()

    if args.command == "add" and args.file:
        path = Path(args.file).resolve()
        if path.is_dir():
            args.command = "sync"
            args.folder = str(path)
            args.file = None

    if args.command == "add":
        if args.url:
            # For URLs, derive title from URL
            file_title = Path(args.url).stem or "Untitled"
            notebook_id, create_new = _resolve_notebook_target(args, file_title)
            result = await manager.add_from_url(args.url, notebook_id)
        elif args.file:
            file_title = Path(args.file).stem
            notebook_id, create_new = _resolve_notebook_target(args, file_title)
            result = await manager.add_from_file(Path(args.file), notebook_id)
        else:
            raise SystemExit("Provide --url or --file")

        print(json.dumps(result, indent=2))

    elif args.command == "sync":
        if not args.folder:
            print("❌ No folder specified.", file=sys.stderr)
            print("   Usage: python scripts/run.py source_manager.py sync <folder>", file=sys.stderr)
            raise SystemExit(1)

        folder_path = Path(args.folder).resolve()
        if not folder_path.is_dir():
            print(f"❌ Folder not found: {folder_path}", file=sys.stderr)
            raise SystemExit(1)

        # Resolve notebook target
        folder_name = folder_path.stem
        notebook_id, create_new = _resolve_notebook_target(args, folder_name)

        # Get active account
        account_mgr = AccountManager()
        active = account_mgr.get_active_account()
        if not active:
            print("❌ No active Google account.", file=sys.stderr)
            print("   Run: python scripts/run.py auth_manager.py accounts list", file=sys.stderr)
            raise SystemExit(1)

        # Create notebook if needed
        if create_new:
            async with NotebookLMWrapper() as wrapper:
                nb_result = await wrapper.create_notebook(folder_name)
                notebook_id = nb_result["id"]
            print(f"📓 Created new notebook: {folder_name}")

            library = NotebookLibrary()
            url = f"https://notebooklm.google.com/notebook/{notebook_id}"
            library.add_notebook(url=url, name=folder_name, description=f"Synced from {folder_name}", topics=[], notebook_id=notebook_id)
            library.select_notebook(notebook_id)
            print(f"✅ Activated notebook: {folder_name}")

        if not notebook_id:
            print("❌ No notebook specified and create-new not specified.", file=sys.stderr)
            raise SystemExit(1)

        # Create sync manager and run sync
        sync_mgr = SyncManager(str(folder_path))

        # Rebuild option - delete tracking file
        if args.rebuild and sync_mgr.tracking_file.exists():
            sync_mgr.tracking_file.unlink()
            print(f"🗑️ Cleared tracking file for rebuild")

        result = await sync_mgr.execute_sync(
            notebook_id=notebook_id,
            account_index=active.index,
            account_email=active.email,
            dry_run=args.dry_run,
        )

        print(json.dumps(result, indent=2))


def main():
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
```

### scripts/sync_manager.py

```python
#!/usr/bin/env python3
"""
Folder sync manager for NotebookLM.
Scans local folders, tracks file changes, and syncs to NotebookLM notebooks.
"""

import hashlib
import json
import os
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Optional

from config import DATA_DIR

SUPPORTED_EXTENSIONS = {'.pdf', '.txt', '.md', '.docx', '.html', '.epub'}

# Ensure sync directory exists
SYNC_DIR = DATA_DIR / "sync"
SYNC_DIR.mkdir(parents=True, exist_ok=True)


class SyncAction(Enum):
    """Sync action types."""
    ADD = "add"
    UPDATE = "update"
    SKIP = "skip"
    DELETE = "delete"


@dataclass
class TrackedFile:
    """Represents a tracked file in the sync state."""
    filename: str
    hash: str
    modified_at: str
    source_id: Optional[str] = None
    uploaded_at: Optional[str] = None


@dataclass
class SyncState:
    """Represents the sync tracking state."""
    version: int = 1
    folder_path: str = ""
    notebook_id: Optional[str] = None
    notebook_url: Optional[str] = None
    account_index: Optional[int] = None
    account_email: Optional[str] = None
    last_sync_at: Optional[str] = None
    files: dict[str, TrackedFile] = field(default_factory=dict)


class SyncManager:
    """Manages folder-to-notebook synchronization."""

    def __init__(self, folder_path: str):
        self.folder_path = Path(folder_path).resolve()
        # Store tracking file in data/sync/ (not in the synced folder!)
        folder_hash = hashlib.md5(str(self.folder_path).encode()).hexdigest()[:12]
        self.tracking_file = SYNC_DIR / f"{folder_hash}.sync.json"
        self.state = SyncState(folder_path=str(self.folder_path))

    def load_state(self) -> bool:
        """Load sync state from tracking file.

        Returns:
            True if state loaded successfully (creates fresh state if file doesn't exist or is corrupted)
        """
        if not self.tracking_file.exists():
            # Create fresh state for new sync folder
            self.state = SyncState(folder_path=str(self.folder_path))
            return True

        try:
            data = json.loads(self.tracking_file.read_text())

            # Validate version
            if data.get("version") != 1:
                raise ValueError(f"Unsupported tracking file version: {data.get('version')}")

            # Reconstruct state
            self.state = SyncState(
                version=data.get("version", 1),
                folder_path=data.get("folder_path", str(self.folder_path)),
                notebook_id=data.get("notebook_id"),
                notebook_url=data.get("notebook_url"),
                account_index=data.get("account_index"),
                account_email=data.get("account_email"),
                last_sync_at=data.get("last_sync_at"),
            )

            # Reconstruct file entries
            for path, file_data in data.get("files", {}).items():
                self.state.files[path] = TrackedFile(
                    filename=file_data.get("filename", ""),
                    hash=file_data.get("hash", ""),
                    modified_at=file_data.get("modified_at", ""),
                    source_id=file_data.get("source_id"),
                    uploaded_at=file_data.get("uploaded_at"),
                )

            return True

        except (json.JSONDecodeError, ValueError) as e:
            print(f"⚠️ Error loading tracking file: {e}")
            # Backup corrupted file
            broken = self.tracking_file.with_suffix(".json.broken")
            if not broken.exists():
                self.tracking_file.replace(broken)
                print(f"   Backed up corrupted file to: {broken}")
            # Create fresh state
            self.state = SyncState(folder_path=str(self.folder_path))
            return True

    def save_state(self) -> bool:
        """Save sync state to tracking file.

        Returns:
            True if saved successfully, False on error
        """
        try:
            data = {
                "version": self.state.version,
                "folder_path": self.state.folder_path,
                "notebook_id": self.state.notebook_id,
                "notebook_url": self.state.notebook_url,
                "account_index": self.state.account_index,
                "account_email": self.state.account_email,
                "last_sync_at": self.state.last_sync_at,
                "files": {}
            }

            for path, file_info in self.state.files.items():
                data["files"][path] = {
                    "filename": file_info.filename,
                    "hash": file_info.hash,
                    "modified_at": file_info.modified_at,
                    "source_id": file_info.source_id,
                    "uploaded_at": file_info.uploaded_at,
                }

            # Atomic write via temp file
            temp_file = self.tracking_file.with_suffix(".json.tmp")
            temp_file.write_text(json.dumps(data, indent=2))
            temp_file.replace(self.tracking_file)
            return True

        except Exception as e:
            print(f"❌ Error saving tracking file: {e}")
            return False

    def scan_folder(self) -> dict[str, dict]:
        """Scan folder for supported files.

        Returns:
            Dict mapping relative path -> file info dict with:
            - path: relative path from folder
            - absolute_path: full path
            - filename: file stem (without extension)
            - extension: file extension
            - modified_at: ISO timestamp
            - size: file size in bytes
        """
        files = {}

        if not self.folder_path.exists():
            print(f"⚠️ Folder does not exist: {self.folder_path}")
            return files

        for root, dirs, filenames in os.walk(self.folder_path):
            # Skip hidden directories
            dirs[:] = [d for d in dirs if not d.startswith('.')]

            for filename in filenames:
                # Skip hidden files
                if filename.startswith('.'):
                    continue

                path = Path(root) / filename
                relative_path = path.relative_to(self.folder_path)

                # Check extension
                ext = path.suffix.lower()
                if ext not in SUPPORTED_EXTENSIONS:
                    continue

                try:
                    stat = path.stat()
                    # Normalize paths to POSIX format for cross-platform portability
                    posix_path = relative_path.as_posix()
                    files[posix_path] = {
                        "path": posix_path,
                        "absolute_path": str(path),
                        "filename": path.stem,
                        "extension": ext,
                        "modified_at": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                        "size": stat.st_size,
                    }
                except OSError as e:
                    print(f"⚠️ Could not access {path}: {e}")

        print(f"📁 Found {len(files)} supported files in {self.folder_path}")
        return files

    def compute_file_hash(self, file_path: Path) -> str:
        """Compute SHA-256 hash of a file.

        Returns:
            Hash string prefixed with algorithm name, e.g., "sha256:abc123..."
        """
        sha256 = hashlib.sha256()

        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(8192), b''):
                sha256.update(chunk)

        return f"sha256:{sha256.hexdigest()}"

    def get_sync_plan(self, local_files: dict[str, dict]) -> list[dict]:
        """Generate sync plan comparing local files with tracking state.

        Args:
            local_files: Dict from scan_folder() with file info

        Returns:
            List of sync actions with:
            - action: SyncAction value
            - path: relative file path
            - local_info: file info from local_files
            - tracked_info: previous tracking info (if exists)
            - source_id: existing source ID for update/delete (if exists)
        """
        plan = []

        # Check each local file
        for path, local_info in local_files.items():
            # Compute hash for comparison
            abs_path = Path(local_info["absolute_path"])
            current_hash = self.compute_file_hash(abs_path)
            local_info["hash"] = current_hash

            if path not in self.state.files:
                # New file - needs addition
                plan.append({
                    "action": SyncAction.ADD.value,
                    "path": path,
                    "local_info": local_info,
                    "tracked_info": None,
                    "source_id": None,
                })
            else:
                tracked = self.state.files[path]

                if tracked.hash != current_hash:
                    # Content changed - needs update
                    if tracked.source_id:
                        plan.append({
                            "action": SyncAction.UPDATE.value,
                            "path": path,
                            "local_info": local_info,
                            "tracked_info": tracked,
                            "source_id": tracked.source_id,
                        })
                    else:
                        # No existing source, treat as add
                        plan.append({
                            "action": SyncAction.ADD.value,
                            "path": path,
                            "local_info": local_info,
                            "tracked_info": tracked,
                            "source_id": None,
                        })
                else:
                    # Unchanged - skip
                    plan.append({
                        "action": SyncAction.SKIP.value,
                        "path": path,
                        "local_info": local_info,
                        "tracked_info": tracked,
                        "source_id": tracked.source_id,
                    })

        # Check for deleted files (in tracking but not in local)
        for path in self.state.files:
            if path not in local_files:
                plan.append({
                    "action": SyncAction.DELETE.value,
                    "path": path,
                    "local_info": None,
                    "tracked_info": self.state.files[path],
                    "source_id": self.state.files[path].source_id,
                })

        return plan

    async def execute_sync(
        self,
        notebook_id: str,
        account_index: int,
        account_email: str,
        dry_run: bool = False,
    ) -> dict:
        """Execute full sync workflow.

        Args:
            notebook_id: Target NotebookLM notebook ID
            account_index: Active Google account index
            account_email: Active Google account email
            dry_run: If True, only show plan without executing

        Returns:
            Dict with sync results: add, update, skip, delete, errors
        """
        from notebooklm_wrapper import NotebookLMWrapper

        self.load_state()
        self._warn_if_account_mismatch(account_index, account_email)

        local_files = self.scan_folder()
        plan = self.get_sync_plan(local_files)

        self._print_sync_plan(plan, dry_run)
        if dry_run:
            return self._summarize_plan(plan)

        async with NotebookLMWrapper() as wrapper:
            result = await self._execute_plan(wrapper, plan, notebook_id)

        self._update_state_after_sync(notebook_id, account_index, account_email)
        return result

    def _warn_if_account_mismatch(self, account_index: int, account_email: str):
        """Warn if current account differs from tracking file account."""
        if self.state.account_index is not None and self.state.account_index != account_index:
            print(f"⚠️ Tracking file was created with account [{self.state.account_index}] {self.state.account_email}")
            print(f"   Current active account: [{account_index}] {account_email}")
            print("   Continuing with new account (tracking file will be updated)")

    def _update_state_after_sync(self, notebook_id: str, account_index: int, account_email: str):
        """Update tracking state after successful sync."""
        self.state.notebook_id = notebook_id
        self.state.account_index = account_index
        self.state.account_email = account_email
        self.state.last_sync_at = datetime.now(timezone.utc).isoformat()
        self.save_state()

    async def _execute_plan(
        self,
        wrapper,
        plan: list[dict],
        notebook_id: str,
        dry_run: bool = False,
    ) -> dict:
        """Execute sync plan using NotebookLMWrapper.

        Args:
            wrapper: NotebookLMWrapper instance
            plan: List of sync actions
            notebook_id: Target notebook ID
            dry_run: If True, don't actually modify anything

        Returns:
            Dict with sync results
        """
        result = {"add": 0, "update": 0, "skip": 0, "delete": 0, "errors": []}

        for item in plan:
            action = item["action"]
            path = item["path"]
            local_info = item["local_info"]

            if action == SyncAction.SKIP.value:
                result["skip"] += 1
                continue

            if dry_run:
                print(f"   [DRY-RUN] {action.upper()} {path}")
                continue

            try:
                if action == SyncAction.ADD.value:
                    print(f"   ➕ Adding: {path}")
                    source_id = await self._upload_file(wrapper, notebook_id, local_info)
                    self._update_tracked_file(path, local_info, source_id)
                    result["add"] += 1

                elif action == SyncAction.UPDATE.value:
                    print(f"   🔄 Updating: {path}")
                    old_source_id = item["source_id"]
                    if old_source_id:
                        await wrapper.delete_source(notebook_id, old_source_id)
                    source_id = await self._upload_file(wrapper, notebook_id, local_info)
                    self._update_tracked_file(path, local_info, source_id)
                    result["update"] += 1

                elif action == SyncAction.DELETE.value:
                    print(f"   🗑️ Deleting remote: {path}")
                    source_id = item["source_id"]
                    if source_id:
                        await wrapper.delete_source(notebook_id, source_id)
                    del self.state.files[path]
                    result["delete"] += 1

            except Exception as e:
                print(f"   ❌ Error {action} {path}: {e}")
                result["errors"].append({"path": path, "action": action, "error": str(e)})

        return result

    async def _upload_file(self, wrapper, notebook_id: str, local_info: dict) -> Optional[str]:
        """Upload a single file to NotebookLM.

        Args:
            wrapper: NotebookLMWrapper instance
            notebook_id: Target notebook ID
            local_info: File info dict with absolute_path

        Returns:
            Source ID from upload response
        """
        file_path = Path(local_info["absolute_path"])
        upload_result = await wrapper.add_file(notebook_id, file_path)
        return upload_result.get("source_id")

    def _update_tracked_file(self, path: str, local_info: dict, source_id: Optional[str]):
        """Update or create a tracked file entry in state.

        Args:
            path: Relative file path
            local_info: File info dict with filename, hash, modified_at
            source_id: Source ID from NotebookLM
        """
        self.state.files[path] = TrackedFile(
            filename=local_info["filename"],
            hash=local_info["hash"],
            modified_at=local_info["modified_at"],
            source_id=source_id,
            uploaded_at=datetime.now(timezone.utc).isoformat(),
        )

    def _print_sync_plan(self, plan: list[dict], dry_run: bool = False):
        """Print formatted sync plan.

        Args:
            plan: List of sync actions
            dry_run: If True, show dry-run indicator
        """
        prefix = "🔍 [DRY-RUN] " if dry_run else "📋 Sync Plan:"
        print(f"\n{prefix}")

        counts = {"add": 0, "update": 0, "skip": 0, "delete": 0}
        for item in plan:
            action = item["action"]
            path = item["path"]
            counts[action] += 1
            symbol = {"add": "➕", "update": "🔄", "skip": "✓", "delete": "🗑️"}[action]
            print(f"   {symbol} {path:<30} [{action.upper()}]")

        print(f"\n   Total: {counts['add']} add, {counts['update']} update, {counts['skip']} skip, {counts['delete']} delete")

    def _summarize_plan(self, plan: list[dict]) -> dict:
        """Summarize plan without executing.

        Args:
            plan: List of sync actions

        Returns:
            Dict with counts by action type
        """
        result = {"add": 0, "update": 0, "skip": 0, "delete": 0, "errors": []}
        for item in plan:
            result[item["action"]] += 1
        return result
```

### scripts/zlibrary/__init__.py

```python
"""Z-Library helpers."""
```

### scripts/zlibrary/downloader.py

```python
#!/usr/bin/env python3
"""
Z-Library download automation using agent-browser.
"""

import re
import threading
import time
from pathlib import Path
from typing import Optional

from agent_browser_client import AgentBrowserClient, AgentBrowserError


class ZLibraryDownloader:
    """Download books from Z-Library using agent-browser."""

    def __init__(self, client: AgentBrowserClient, downloads_dir: Optional[Path] = None):
        self.client = client
        self.downloads_dir = downloads_dir or (Path.home() / "Downloads")

    @staticmethod
    def _detect_formats(snapshot: str) -> list[str]:
        formats = set()
        for line in snapshot.splitlines():
            line_lower = line.lower()
            if "pdf" in line_lower:
                formats.add("pdf")
            if "epub" in line_lower:
                formats.add("epub")
        return sorted(formats)

    @staticmethod
    def _choose_format(formats: list[str]) -> Optional[str]:
        if "pdf" in formats:
            return "pdf"
        if "epub" in formats:
            return "epub"
        return None

    @staticmethod
    def _find_download_ref(snapshot: str, file_format: str) -> Optional[str]:
        if not file_format:
            return None
        for line in snapshot.splitlines():
            line_lower = line.lower()
            if file_format in line_lower and ("link" in line_lower or "button" in line_lower):
                match = re.search(r'\[ref=(\w+)\]', line)
                if match:
                    return match.group(1)
        return None

    @staticmethod
    def _find_ref_by_keywords(snapshot: str, keywords: list[str]) -> Optional[str]:
        for line in snapshot.splitlines():
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in keywords):
                if "button" in line_lower or "link" in line_lower:
                    match = re.search(r'\[ref=(\w+)\]', line)
                    if match:
                        return match.group(1)
        return None

    def _download_ref(self, ref: str, file_format: str) -> Path:
        self.downloads_dir.mkdir(parents=True, exist_ok=True)
        temp_name = f"zlibrary_{int(time.time())}"
        temp_path = self.downloads_dir / temp_name

        response = self.client._send_command("download", {
            "selector": f"@{ref}",
            "path": str(temp_path)
        })

        suggested = response.get("suggestedFilename")
        if suggested:
            final_path = self.downloads_dir / suggested
            if temp_path.exists() and final_path != temp_path:
                temp_path.replace(final_path)
            return final_path

        response_path = response.get("path")
        return Path(response_path) if response_path else temp_path

    @staticmethod
    def _is_direct_download_url(url: str) -> bool:
        return "/dl/" in url

    def _download_direct_url(self, url: str, timeout_ms: int = 60000) -> tuple[Path, str]:
        self.downloads_dir.mkdir(parents=True, exist_ok=True)
        temp_name = f"zlibrary_{int(time.time())}"
        temp_path = self.downloads_dir / temp_name

        result = {"response": None, "error": None}
        started = threading.Event()

        def wait_for_download():
            sock = None
            try:
                sock = self.client._connect_socket(timeout=max(5, (timeout_ms / 1000) + 5))
                started.set()
                response = self.client._send_command_on_socket(
                    sock,
                    "waitfordownload",
                    {"path": str(temp_path), "timeout": timeout_ms}
                )
                result["response"] = response
            except Exception as exc:
                result["error"] = exc
            finally:
                if sock:
                    try:
                        sock.close()
                    except Exception:
                        pass

        thread = threading.Thread(target=wait_for_download, daemon=True)
        thread.start()
        started.wait(timeout=1)

        navigate_error = None
        try:
            self.client.navigate(url)
        except AgentBrowserError as exc:
            navigate_error = exc

        thread.join(timeout=(timeout_ms / 1000) + 5)
        if thread.is_alive():
            raise RuntimeError("Download timed out")

        if result["error"] is not None:
            raise result["error"]

        response = result["response"] or {}
        if not response.get("success", False):
            if navigate_error:
                raise navigate_error
            raise RuntimeError(response.get("error", "Download failed"))

        data = response.get("data", {})
        final_path = Path(data.get("path") or temp_path)
        filename = data.get("filename") or data.get("suggestedFilename")
        if filename:
            suggested_path = self.downloads_dir / filename
            if final_path.exists() and suggested_path != final_path:
                final_path.replace(suggested_path)
            final_path = suggested_path

        file_format = final_path.suffix.lower().lstrip(".") or "unknown"
        return final_path, file_format

    def download(self, url: str) -> tuple[Path, str]:
        """Download a book from Z-Library URL."""
        if self._is_direct_download_url(url):
            return self._download_direct_url(url)

        self.client.navigate(url)
        time.sleep(2)

        snapshot = self.client.snapshot()
        formats = self._detect_formats(snapshot)
        chosen = self._choose_format(formats)
        ref = self._find_download_ref(snapshot, chosen)

        if not ref:
            more_ref = self._find_ref_by_keywords(snapshot, ["more", "options", "menu", "dots"])
            if more_ref:
                self.client.click(more_ref)
                time.sleep(2)
                snapshot = self.client.snapshot()
                formats = self._detect_formats(snapshot)
                chosen = self._choose_format(formats) or chosen
                ref = self._find_download_ref(snapshot, chosen)

        if not ref:
            ref = self._find_ref_by_keywords(snapshot, ["download"])
            if ref and chosen is None:
                chosen = "unknown"

        if not ref:
            raise RuntimeError("Download link not found")

        file_path = self._download_ref(ref, chosen)
        return file_path, chosen
```

### scripts/zlibrary/epub_converter.py

```python
#!/usr/bin/env python3
"""
EPUB conversion utilities for Z-Library downloads.
Uses BeautifulSoup for HTML parsing.
"""

import re
from pathlib import Path


def count_words(text: str) -> int:
    """Count combined Chinese characters and English words."""
    chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', text))
    english_words = len(re.findall(r'\b[a-zA-Z]+\b', text))
    return chinese_chars + english_words


def split_markdown_file(file_path: Path, max_words: int = 350000) -> list[Path]:
    """Split a large Markdown file into smaller parts."""
    content = file_path.read_text(encoding="utf-8")
    chapters = re.split(r'\n(?=#{1,3}\s)', content)

    chunks = []
    current_chunk = ""
    current_words = 0

    for chapter in chapters:
        chapter_words = count_words(chapter)

        if chapter_words > max_words:
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""
                current_words = 0

            paragraphs = chapter.split('\n\n')
            temp_chunk = ""
            temp_words = 0

            for para in paragraphs:
                para_words = count_words(para)
                if temp_words + para_words > max_words and temp_chunk:
                    chunks.append(temp_chunk)
                    temp_chunk = para + "\n\n"
                    temp_words = para_words
                else:
                    temp_chunk += para + "\n\n"
                    temp_words += para_words

            if temp_chunk:
                current_chunk = temp_chunk
                current_words = temp_words

        elif current_words + chapter_words > max_words:
            chunks.append(current_chunk)
            current_chunk = chapter + "\n\n"
            current_words = chapter_words
        else:
            current_chunk += chapter + "\n\n"
            current_words += chapter_words

    if current_chunk:
        chunks.append(current_chunk)

    chunk_files = []
    stem = file_path.stem
    for i, chunk in enumerate(chunks, 1):
        chunk_file = file_path.parent / f"{stem}_part{i}.md"
        chunk_file.write_text(chunk, encoding="utf-8")
        chunk_files.append(chunk_file)

    return chunk_files


def html_to_markdown(soup) -> str:
    """Convert BeautifulSoup object to Markdown."""
    markdown_parts = []

    def process_element(element):
        if element.name is None:
            text = str(element).strip()
            return text if text else ""

        if element.name in ['script', 'style', 'nav', 'footer', 'svg']:
            return ""

        if element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            level = int(element.name[1])
            text = element.get_text().strip()
            return f"\n\n{'#' * level} {text}\n\n" if text else ""

        if element.name == 'p':
            text = element.get_text().strip()
            return f"\n\n{text}\n\n" if text else ""

        if element.name in ['b', 'strong']:
            text = element.get_text().strip()
            return f"**{text}**" if text else ""

        if element.name in ['i', 'em']:
            text = element.get_text().strip()
            return f"*{text}*" if text else ""

        if element.name == 'code':
            text = element.get_text().strip()
            return f"`{text}`" if text else ""

        if element.name == 'a':
            href = element.get('href', '')
            text = element.get_text().strip()
            if href and text:
                return f"[{text}]({href})"
            return text

        if element.name == 'ul':
            items = element.find_all('li', recursive=False)
            result = "\n\n"
            for li in items:
                text = li.get_text().strip()
                if text:
                    result += f"- {text}\n"
            return result + "\n"

        if element.name == 'ol':
            items = element.find_all('li', recursive=False)
            result = "\n\n"
            for i, li in enumerate(items, 1):
                text = li.get_text().strip()
                if text:
                    result += f"{i}. {text}\n"
            return result + "\n"

        if element.name == 'br':
            return "\n"

        if element.contents:
            result = ""
            for child in element.contents:
                result += process_element(child)
            return result

        return ""

    body = soup.find('body')
    markdown = process_element(body) if body else process_element(soup)

    markdown = re.sub(r'\n{4,}', '\n\n\n', markdown)
    markdown = re.sub(r' +', ' ', markdown)
    return markdown.strip()


def epub_to_markdown(epub_path: Path, output_path: Path) -> Path:
    """Convert EPUB to Markdown file."""
    from ebooklib import epub
    from bs4 import BeautifulSoup

    book = epub.read_epub(str(epub_path))

    title = book.get_metadata('DC', 'title')
    title_text = title[0][0] if title else "Unknown Title"
    author = book.get_metadata('DC', 'creator')
    author_text = author[0][0] if author else "Unknown Author"

    markdown_content = f"# {title_text}\n\n"
    markdown_content += f"**Author:** {author_text}\n\n"
    markdown_content += "---\n\n"

    for item in book.get_items():
        if item.get_type() == 9:  # ITEM_DOCUMENT
            content = item.get_content().decode('utf-8')
            soup = BeautifulSoup(content, 'html.parser')
            chapter_md = html_to_markdown(soup)
            if len(chapter_md.strip()) > 100:
                markdown_content += chapter_md
                markdown_content += "\n\n---\n\n"

    output_path = Path(str(output_path).replace('.txt', '.md'))
    output_path.write_text(markdown_content, encoding="utf-8")
    return output_path


def convert_epub_to_markdown(epub_path: Path, output_path: Path, max_words: int = 350000) -> list[Path]:
    """Convert EPUB to Markdown, splitting when over max_words."""
    markdown_path = epub_to_markdown(epub_path, output_path)
    word_count = count_words(markdown_path.read_text(encoding="utf-8"))
    if word_count > max_words:
        return split_markdown_file(markdown_path, max_words=max_words)
    return [markdown_path]
```

