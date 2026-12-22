---
name: notebooklm-cli
description: Comprehensive CLI for Google NotebookLM including notebooks, sources, audio podcasts, reports, quizzes, flashcards, mind maps, slides, infographics, videos, and data tables. Use when working with NotebookLM programmatically: managing notebooks/sources, generating audio overviews (podcasts), creating study materials (quizzes, flashcards), producing presentations (slides, infographics), or querying sources via chat.
---

# NotebookLM CLI

## Overview

This skill provides complete access to Google NotebookLM through a command-line interface. Manage notebooks, sources, and generate various content formats including audio podcasts, reports, quizzes, flashcards, mind maps, slides, infographics, videos, and data tables.

## When to Use This Skill

Use this skill when:
- Managing NotebookLM notebooks and sources programmatically
- Generating audio overviews (podcasts) from notebook sources
- Creating study materials: quizzes, flashcards, reports
- Producing visual content: slides, infographics, mind maps, videos
- Querying sources via chat or one-shot questions
- Researching and importing new sources automatically

## Quick Start

### Authentication

```bash
nlm login
```

Launches Chrome, navigates to NotebookLM, and extracts session cookies. Requires Google Chrome installed.

### List Notebooks

```bash
nlm notebook list
```

### Create Notebook and Add Sources

```bash
nlm notebook create "My Research"
nlm source add <notebook-id> --url "https://example.com/article"
nlm source add <notebook-id> --text "Your content here" --title "My Notes"
```

### Generate Content (All Types)

All generation commands require `--confirm` or `-y`:

```bash
nlm audio create <id> --confirm          # Podcast
nlm report create <id> --confirm         # Briefing doc or study guide
nlm quiz create <id> --confirm           # Quiz questions
nlm flashcards create <id> --confirm     # Flashcards
nlm mindmap create <id> --confirm        # Mind map
nlm slides create <id> --confirm         # Slide deck
nlm infographic create <id> --confirm    # Infographic
nlm video create <id> --confirm          # Video overview
nlm data-table create <id> "description" --confirm  # Data table
```

## Authentication

| Command | Description |
|---------|-------------|
| `nlm login` | Authenticate with NotebookLM (opens Chrome) |
| `nlm login --check` | Verify current credentials |
| `nlm auth status` | Check session validity |
| `nlm auth list` | List all profiles |
| `nlm auth delete <profile> --confirm` | Delete a profile |
| `nlm login --profile <name>` | Login to specific profile |

Sessions last ~20 minutes. Re-authenticate with `nlm login` if commands fail.

## Notebook Management

| Command | Description |
|---------|-------------|
| `nlm notebook list` | List all notebooks |
| `nlm notebook create "Title"` | Create a new notebook |
| `nlm notebook get <id>` | Get notebook details |
| `nlm notebook describe <id>` | AI-generated summary |
| `nlm notebook query <id> "question"` | Chat with sources |
| `nlm notebook delete <id> --confirm` | Delete a notebook |

## Source Management

| Command | Description |
|---------|-------------|
| `nlm source list <notebook-id>` | List sources in notebook |
| `nlm source list <notebook-id> --drive` | Show Drive sources with freshness |
| `nlm source add <id> --url "..."` | Add URL or YouTube source |
| `nlm source add <id> --text "..." --title "..."` | Add pasted text |
| `nlm source add <id> --drive <doc-id>` | Add Google Drive document |
| `nlm source describe <source-id>` | AI summary of source |
| `nlm source content <source-id>` | Get raw text content |
| `nlm source stale <notebook-id>` | List outdated Drive sources |
| `nlm source sync <notebook-id> --confirm` | Sync Drive sources |

## Content Generation

All generation commands require `--confirm` or `-y`:

### Media Types

| Command | Output |
|---------|--------|
| `nlm audio create <id> --confirm` | Audio podcast overview |
| `nlm report create <id> --confirm` | Briefing doc or study guide |
| `nlm quiz create <id> --confirm` | Quiz questions |
| `nlm flashcards create <id> --confirm` | Flashcards |
| `nlm mindmap create <id> --confirm` | Mind map |
| `nlm slides create <id> --confirm` | Slide deck |
| `nlm infographic create <id> --confirm` | Infographic |
| `nlm video create <id> --confirm` | Video overview |
| `nlm data-table create <id> "description" --confirm` | Data table extraction |

## Studio (Artifact Management)

| Command | Description |
|---------|-------------|
| `nlm studio status <notebook-id>` | List all generated artifacts |
| `nlm studio delete <notebook-id> <artifact-id> --confirm` | Delete an artifact |

## Chat

| Command | Description |
|---------|-------------|
| `nlm chat start <notebook-id>` | Start interactive REPL session |
| `nlm chat configure <notebook-id>` | Configure chat goal and response style |
| `nlm notebook query <id> "question"` | One-shot question (no session) |

Chat REPL commands: `/sources`, `/clear`, `/help`, `/exit`

## Research

| Command | Description |
|---------|-------------|
| `nlm research start "query" --notebook-id <id>` | Web search (~30s) |
| `nlm research start "query" --notebook-id <id> --mode deep` | Deep research (~5min) |
| `nlm research start "query" --notebook-id <id> --source drive` | Search Google Drive |
| `nlm research status <notebook-id>` | Check research progress |
| `nlm research import <notebook-id> <task-id>` | Import discovered sources |

## Aliases (UUID Shortcuts)

```bash
nlm alias set myproject <uuid>           # Create alias
nlm notebook get myproject               # Use alias
nlm alias list                           # List all aliases
nlm alias get myproject                  # Resolve to UUID
nlm alias delete myproject               # Remove alias
```

## Output Formats

Most list commands support multiple formats:

```bash
nlm notebook list                # Rich table (default)
nlm notebook list --json         # JSON output
nlm notebook list --quiet        # IDs only (for scripting)
nlm notebook list --title        # "ID: Title" format
nlm notebook list --full         # All columns
```

## Profiles (Multiple Accounts)

```bash
nlm login --profile work         # Login to profile
nlm notebook list --profile work # Use profile
nlm auth list                    # List all profiles
nlm auth delete work --confirm   # Delete profile
```

## Configuration

```bash
nlm config show                  # Show current configuration
nlm config get <key>             # Get specific setting
nlm config set <key> <value>     # Update setting
```

## AI Documentation

For AI assistants, generate comprehensive documentation:

```bash
nlm --ai
```

Outputs 400+ lines covering all commands, authentication flow, error handling, task sequences, and automation tips.

## References

- [Command Reference](references/commands.md) - Complete command signatures
- [Troubleshooting](references/troubleshooting.md) - Error diagnosis and solutions
- [Workflows](references/workflows.md) - End-to-end task sequences

## [Additional Markdown]

### references/commands.md

# Command Reference

## Authentication Commands

### nlm login
Authenticate with NotebookLM by launching Chrome and extracting session cookies.

```bash
nlm login
nlm login --check
nlm login --profile <name>
```

**Requirements:**
- Google Chrome must be installed
- Requires user interaction in browser

### nlm auth status
Check if current session is valid.

```bash
nlm auth status
```

### nlm auth list
List all authenticated profiles.

```bash
nlm auth list
```

### nlm auth delete
Delete a specific profile.

```bash
nlm auth delete <profile> --confirm
```

## Notebook Commands

### nlm notebook list
List all notebooks.

```bash
nlm notebook list
nlm notebook list --json
nlm notebook list --quiet
nlm notebook list --title
nlm notebook list --full
```

### nlm notebook create
Create a new notebook.

```bash
nlm notebook create "Notebook Title"
```

### nlm notebook get
Get notebook details.

```bash
nlm notebook get <notebook-id>
```

### nlm notebook describe
Get AI-generated summary of notebook.

```bash
nlm notebook describe <notebook-id>
```

### nlm notebook query
Chat with sources in notebook (one-shot question).

```bash
nlm notebook query <notebook-id> "Your question here"
```

### nlm notebook delete
Delete a notebook.

```bash
nlm notebook delete <notebook-id> --confirm
```

## Source Commands

### nlm source list
List sources in a notebook.

```bash
nlm source list <notebook-id>
nlm source list <notebook-id> --drive
nlm source list <notebook-id> --drive -S
```

### nlm source add
Add a source to a notebook.

```bash
nlm source add <notebook-id> --url "https://example.com/article"
nlm source add <notebook-id> --url "https://youtube.com/watch?v=..."
nlm source add <notebook-id> --text "Your content here" --title "Source Title"
nlm source add <notebook-id> --drive <document-id>
```

### nlm source describe
Get AI summary of a source.

```bash
nlm source describe <source-id>
```

### nlm source content
Get raw text content of a source.

```bash
nlm source content <source-id>
```

### nlm source stale
List outdated Google Drive sources.

```bash
nlm source stale <notebook-id>
```

### nlm source sync
Sync Google Drive sources.

```bash
nlm source sync <notebook-id> --confirm
```

## Content Generation Commands

All content generation commands require `--confirm` or `-y` flag.

### nlm audio create
Generate audio overview (podcast).

```bash
nlm audio create <notebook-id> --confirm
```

### nlm report create
Generate briefing doc or study guide.

```bash
nlm report create <notebook-id> --confirm
```

### nlm quiz create
Generate quiz questions.

```bash
nlm quiz create <notebook-id> --confirm
```

### nlm flashcards create
Generate flashcards.

```bash
nlm flashcards create <notebook-id> --confirm
```

### nlm mindmap create
Generate mind map.

```bash
nlm mindmap create <notebook-id> --confirm
```

### nlm slides create
Generate slide deck.

```bash
nlm slides create <notebook-id> --confirm
```

### nlm infographic create
Generate infographic.

```bash
nlm infographic create <notebook-id> --confirm
```

### nlm video create
Generate video overview.

```bash
nlm video create <notebook-id> --confirm
```

### nlm data-table create
Extract data as table.

```bash
nlm data-table create <notebook-id> "description" --confirm
```

## Studio Commands

### nlm studio status
List all generated artifacts in a notebook.

```bash
nlm studio status <notebook-id>
```

### nlm studio delete
Delete a generated artifact.

```bash
nlm studio delete <notebook-id> <artifact-id> --confirm
```

## Chat Commands

### nlm chat start
Start interactive REPL session.

```bash
nlm chat start <notebook-id>
```

**REPL Commands:**
- `/sources` - Show sources
- `/clear` - Clear conversation
- `/help` - Show help
- `/exit` - Exit session

### nlm chat configure
Configure chat goal and response style.

```bash
nlm chat configure <notebook-id>
```

## Research Commands

### nlm research start
Start research to discover and import sources.

```bash
nlm research start "search query" --notebook-id <id>
nlm research start "search query" --notebook-id <id> --mode deep
nlm research start "search query" --notebook-id <id> --source drive
```

### nlm research status
Check research progress.

```bash
nlm research status <notebook-id>
```

### nlm research import
Import discovered sources from research.

```bash
nlm research import <notebook-id> <task-id>
```

## Alias Commands

### nlm alias set
Create an alias for a UUID.

```bash
nlm alias set <alias-name> <uuid>
```

### nlm alias list
List all aliases.

```bash
nlm alias list
```

### nlm alias get
Resolve an alias to its UUID.

```bash
nlm alias get <alias-name>
```

### nlm alias delete
Delete an alias.

```bash
nlm alias delete <alias-name>
```

## Configuration Commands

### nlm config show
Show current configuration.

```bash
nlm config show
```

### nlm config get
Get a specific configuration value.

```bash
nlm config get <key>
```

### nlm config set
Update a configuration value.

```bash
nlm config set <key> <value>
```

## Utility Commands

### nlm --ai
Output comprehensive documentation for AI assistants.

```bash
nlm --ai
```

### nlm --install-completion
Install shell tab completion.

```bash
nlm --install-completion
```

### nlm --show-completion
Show completion script for manual installation.

```bash
nlm --show-completion
```

## Output Format Options

### Rich Table (Default)
```bash
nlm notebook list
```

### JSON
```bash
nlm notebook list --json
```

### Quiet (IDs Only)
```bash
nlm notebook list --quiet
```

### Title Format
```bash
nlm notebook list --title
```

### Full Details
```bash
nlm notebook list --full
```

### URL Format
```bash
nlm source list --url
```

## Profile Options

Most commands support `--profile` flag:

```bash
nlm notebook list --profile <profile-name>
nlm audio create <id> --profile <profile-name> --confirm
```

### references/troubleshooting.md

# Troubleshooting Guide

## Authentication Issues

### Session Expired

**Problem:** Commands fail with authentication errors.

**Solution:**
```bash
nlm login
```

NotebookLM sessions typically last ~20 minutes. Re-authenticate when commands start failing.

### Chrome Not Found

**Problem:** `nlm login` fails because Chrome is not installed or not found.

**Solution:**
- Ensure Google Chrome is installed
- Check that Chrome is in your PATH
- On Linux, you may need to specify the Chrome binary path

### Cookie Extraction Failed

**Problem:** Authentication fails during cookie extraction.

**Solution:**
- Ensure Chrome is closed before running `nlm login`
- Check that Chrome is not running in headless mode
- Try logging into NotebookLM manually in Chrome first

## Network Issues

### Connection Timeout

**Problem:** Commands timeout when connecting to NotebookLM.

**Solution:**
- Check internet connection
- Verify NotebookLM is accessible (notebooklm.google.com)
- Try again in a few moments
- Check if there are firewall restrictions

### Rate Limiting

**Problem:** "Too many requests" error.

**Solution:**
- NotebookLM free tier has ~50 queries/day limit
- Wait before making more requests
- Consider batching operations

## Source Issues

### Drive Source Not Syncing

**Problem:** Google Drive sources show outdated content.

**Solution:**
```bash
nlm source stale <notebook-id>
nlm source sync <notebook-id> --confirm
```

### URL Source Fails

**Problem:** Adding URL source fails.

**Solution:**
- Verify URL is accessible
- Some websites block automated access
- Try using `--text` option instead with copied content

### YouTube Source Issues

**Problem:** YouTube video fails to add as source.

**Solution:**
- Ensure video is public
- Check if video has restrictions
- Some videos may be unavailable due to region locks

## Content Generation Issues

### Generation Timeout

**Problem:** Content generation (audio, quiz, etc.) times out.

**Solution:**
- Large notebooks take longer to process
- Reduce number of sources
- Try again with fewer sources

### Generation Fails

**Problem:** Content generation fails with error.

**Solution:**
- Check that notebook has sources
- Verify sources have been processed
- Try creating the content again
- Check studio status for existing failed artifacts

### Artifact Not Found

**Problem:** Cannot find generated artifact.

**Solution:**
```bash
nlm studio status <notebook-id>
```
List all artifacts to find the correct ID.

## Profile Issues

### Profile Not Found

**Problem:** Specified profile doesn't exist.

**Solution:**
```bash
nlm auth list
```
List all available profiles.

### Profile Conflicts

**Problem:** Unexpected behavior with multiple profiles.

**Solution:**
- Always specify `--profile` when using multiple accounts
- Use `nlm auth delete` to remove unused profiles
- Switch profiles with `nlm login --profile <name>`

## Output Format Issues

### JSON Parse Error

**Problem:** JSON output is invalid.

**Solution:**
- Check for rate limiting or auth errors
- Some commands don't support JSON output
- Try without `--json` flag

### Quiet Mode Returns Empty

**Problem:** `--quiet` mode returns no output.

**Solution:**
- Check if the underlying query succeeded
- Some resources may not exist
- Verify the resource ID is correct

## Research Issues

### Research Timeout

**Problem:** Research takes too long or times out.

**Solution:**
- Standard research takes ~30 seconds
- Deep research takes ~5 minutes
- Use `--mode deep` for comprehensive results
- Check status with `nlm research status`

### No Sources Found

**Problem:** Research returns no sources.

**Solution:**
- Try different search queries
- Use more specific terms
- Try `--source drive` for Google Drive search

## Chrome/Headless Issues

### Chrome Crashes

**Problem:** Chrome crashes during authentication.

**Solution:**
- Ensure Chrome is fully updated
- Close all Chrome processes before running
- Try restarting your system

### Headless Mode Required

**Problem:** Chrome cannot run in headless environment.

**Solution:**
- Set environment variable for headless mode
- Check Chrome flags and permissions
- Consider using a virtual display (Xvfb)

## Common Error Messages

### "Authentication required"
Run `nlm login` to authenticate.

### "Session expired"
Run `nlm login` to refresh session.

### "Notebook not found"
Verify the notebook ID is correct using `nlm notebook list`.

### "Source not found"
Verify the source ID is correct using `nlm source list <notebook-id>`.

### "Rate limit exceeded"
Wait before making more requests.

### "Chrome not found"
Ensure Google Chrome is installed and in PATH.

### "Profile not found"
Run `nlm auth list` to see available profiles.

## Debugging Tips

### Enable Verbose Output
Some commands support verbose flags. Check command help.

### Check Logs
Look for error details in command output.

### Verify Resources First
Before generating content, verify notebook has sources:
```bash
nlm notebook get <id>
nlm source list <id>
```

### Use --json for Parsing
```bash
nlm notebook list --json | jq '.'
```

## Environment-Specific Issues

### WSL (Windows Subsystem for Linux)
- Ensure Chrome is accessible from WSL
- May need to use Windows Chrome path
- Firewall may block connections

### Docker/Containers
- Chrome must be installed in container
- May need `--cap-add=SYS_ADMIN`
- DISPLAY environment variable must be set

### Remote Servers
- Headless Chrome configuration required
- Xvfb may be needed for display
- Firewall/network restrictions apply

### references/workflows.md

# Workflows

## Workflow 1: Create Audio Podcast from Research Sources

### Goal
Generate an audio podcast overview from notebook sources.

### Steps

1. **Authenticate**
   ```bash
   nlm login
   ```

2. **Create Notebook**
   ```bash
   nlm notebook create "Podcast Project"
   ```
   Note the notebook ID from output.

3. **Add Sources**
   ```bash
   nlm source add <notebook-id> --url "https://example.com/article1"
   nlm source add <notebook-id> --url "https://example.com/article2"
   nlm source add <notebook-id> --text "Additional notes here" --title "My Notes"
   ```

4. **Verify Sources**
   ```bash
   nlm source list <notebook-id>
   ```

5. **Generate Audio**
   ```bash
   nlm audio create <notebook-id> --confirm
   ```

6. **Check Status**
   ```bash
   nlm studio status <notebook-id>
   ```

### Complete One-Liner (After Setup)
```bash
nlm audio create <notebook-id> --confirm && nlm studio status <notebook-id>
```

---

## Workflow 2: Create Study Materials from Documents

### Goal
Generate quizzes, flashcards, and reports from notebook sources for studying.

### Steps

1. **Setup Notebook**
   ```bash
   nlm notebook create "Study Materials"
   nlm source add <notebook-id> --url "https://lecture-notes.edu/course1"
   nlm source add <notebook-id> --drive <doc-id>
   ```

2. **Generate All Study Materials**
   ```bash
   nlm quiz create <notebook-id> --confirm
   nlm flashcards create <notebook-id> --confirm
   nlm report create <notebook-id> --confirm
   ```

3. **Review Generated Content**
   ```bash
   nlm studio status <notebook-id>
   ```

### Alternative: Interactive Chat
```bash
nlm notebook query <notebook-id> "What are the key concepts in these sources?"
```

---

## Workflow 3: Create Presentation from Research

### Goal
Generate slides and infographics for presenting notebook content.

### Steps

1. **Prepare Notebook**
   ```bash
   nlm notebook create "Q4 Report"
   nlm source add <notebook-id> --url "https://company-reports.com/q4-summary"
   ```

2. **Generate Visual Content**
   ```bash
   nlm slides create <notebook-id> --confirm
   nlm infographic create <notebook-id> --confirm
   ```

3. **Check Outputs**
   ```bash
   nlm studio status <notebook-id>
   ```

### For Multiple Presentation Types
```bash
nlm mindmap create <notebook-id> --confirm
nlm video create <notebook-id> --confirm
```

---

## Workflow 4: Research and Import Sources

### Goal
Automatically discover and import relevant sources for a notebook.

### Steps

1. **Create Notebook**
   ```bash
   nlm notebook create "AI Research"
   ```

2. **Start Research**
   ```bash
   nlm research start "large language model prompting techniques" --notebook-id <id>
   ```

3. **Check Progress**
   ```bash
   nlm research status <notebook-id>
   ```

4. **Import Results**
   Once research completes:
   ```bash
   nlm research import <notebook-id> <task-id>
   ```

### Deep Research (More Thorough)
```bash
nlm research start "machine learning transformers architecture" --notebook-id <id> --mode deep
```

---

## Workflow 5: Interactive Q&A Session

### Goal
Have an interactive conversation with notebook sources.

### Steps

1. **Start Chat Session**
   ```bash
   nlm chat start <notebook-id>
   ```

2. **Ask Questions**
   ```
   /sources
   "What are the main arguments in these documents?"
   "Can you summarize the key points?"
   "What evidence supports claim X?"
   ```

3. **End Session**
   ```
   /exit
   ```

### One-Shot Query (No Session)
```bash
nlm notebook query <notebook-id> "Summarize the main conclusions from these sources."
```

---

## Workflow 6: Manage Multiple Google Accounts

### Goal
Work with different Google accounts for different notebooks.

### Steps

1. **Login to Work Account**
   ```bash
   nlm login --profile work
   ```

2. **Create Work Notebook**
   ```bash
   nlm notebook create "Work Project"
   ```

3. **Switch to Personal Account**
   ```bash
   nlm login --profile personal
   ```

4. **Create Personal Notebook**
   ```bash
   nlm notebook create "Personal Research"
   ```

5. **List Profiles**
   ```bash
   nlm auth list
   ```

### Using Specific Profile
```bash
nlm notebook list --profile work
nlm audio create <id> --profile work --confirm
```

---

## Workflow 7: Sync Google Drive Sources

### Goal
Keep Drive sources up to date with latest changes.

### Steps

1. **List Notebook**
   ```bash
   nlm notebook list
   ```

2. **Check Stale Sources**
   ```bash
   nlm source stale <notebook-id>
   ```

3. **Sync Sources**
   ```bash
   nlm source sync <notebook-id> --confirm
   ```

### Quick Sync with Drive-Only Listing
```bash
nlm source list <notebook-id> --drive -S
```

---

## Workflow 8: Create Data Tables from Sources

### Goal
Extract structured data tables from notebook sources.

### Steps

1. **Create Notebook with Data Sources**
   ```bash
   nlm notebook create "Data Analysis"
   nlm source add <notebook-id> --url "https://data-report.com/statistics"
   ```

2. **Generate Data Table**
   ```bash
   nlm data-table create <notebook-id> "quarterly revenue by region" --confirm
   ```

3. **View Results**
   ```bash
   nlm studio status <notebook-id>
   ```

### Multiple Data Extractions
```bash
nlm data-table create <notebook-id> "customer demographics breakdown" --confirm
nlm data-table create <notebook-id> "sales performance metrics" --confirm
```

---

## Workflow 9: Use Aliases for Frequently Accessed Notebooks

### Goal
Create memorable shortcuts for long notebook UUIDs.

### Steps

1. **List Notebooks**
   ```bash
   nlm notebook list
   ```

2. **Create Alias**
   ```bash
   nlm alias set myproject abc123-def456-7890-...
   ```

3. **Use Alias Everywhere**
   ```bash
   nlm notebook get myproject
   nlm source list myproject
   nlm audio create myproject --confirm
   ```

4. **Manage Aliases**
   ```bash
   nlm alias list
   nlm alias get myproject
   nlm alias delete myproject
   ```

---

## Workflow 10: Complete Project Setup to Generation

### Goal
Full workflow: authenticate, create notebook, add sources, generate multiple content types.

### Steps

1. **Authenticate**
   ```bash
   nlm login
   ```

2. **Create Project Notebook**
   ```bash
   nlm notebook create "Complete Project"
   ```

3. **Add Multiple Sources**
   ```bash
   nlm source add <id> --url "https://article1.com"
   nlm source add <id> --url "https://article2.com"
   nlm source add <id> --text "Additional context" --title "Context Notes"
   ```

4. **Generate All Content Types**
   ```bash
   nlm audio create <id> --confirm
   nlm report create <id> --confirm
   nlm quiz create <id> --confirm
   nlm flashcards create <id> --confirm
   nlm slides create <id> --confirm
   nlm mindmap create <id> --confirm
   ```

5. **Review All Artifacts**
   ```bash
   nlm studio status <id>
   ```

---

## Workflow 11: Batch Operations with JSON Output

### Goal
Script multiple operations using JSON output for parsing.

### Steps

1. **List All Notebooks as JSON**
   ```bash
   nlm notebook list --json > notebooks.json
   ```

2. **Extract Notebook IDs**
   ```bash
   cat notebooks.json | jq -r '.[].id' | while read id; do
     nlm audio create "$id" --confirm
   done
   ```

3. **Check Status in Batch**
   ```bash
   for id in $(cat notebooks.json | jq -r '.[].id'); do
     echo "Notebook: $id"
     nlm studio status "$id"
   done
   ```

### Quiet Mode for Scripting
```bash
nlm notebook list --quiet | xargs -I {} nlm audio create {} --confirm
```

---

## Workflow 12: Use AI Documentation for Learning

### Goal
Get comprehensive documentation for AI assistant consumption.

### Steps

1. **Generate AI Documentation**
   ```bash
   nlm --ai > nlm-ai-docs.md
   ```

2. **Use in Claude/GPT Context**
   Paste the output to teach AI assistants about nlm usage.

3. **Quick Reference**
   ```bash
   nlm --ai | head -100
   ```

### Include in Skill Documentation
The `--ai` output includes:
- All command signatures
- Authentication flow
- Error handling procedures
- Task sequences
- AI automation tips


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oconnell-carl",
  "slug": "notebooklm-cli",
  "displayName": "notebooklm-cli",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769555533198,
    "commit": "https://github.com/clawdbot/skills/commit/6772d5a23778379b20dfa97d1d0f51347fdc5601"
  },
  "history": []
}
```

