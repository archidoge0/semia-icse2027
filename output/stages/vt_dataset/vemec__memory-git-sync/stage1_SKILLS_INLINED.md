---
name: memory-git-sync
description: Automates the backup of the OpenClaw workspace to a remote Git repository. Handles large file exclusions, validates git configuration, and performs intelligent sync with conflict resolution.
metadata:
  openclaw:
    emoji: "📦"
    requires:
      bins:
        - bash
        - git
    compatibility:
      bash: "4.0 or higher"
      git: "2.0 or higher"
    system_requirements:
      - "Write access to repository directory"
      - "Access to remote Git repository (GitHub, GitLab, etc.)"
    configuration_required:
      - "Git user.name configured locally or globally"
      - "Git user.email configured locally or globally"
      - "Remote 'origin' configured in Git"
      - "Git credentials properly stored (credential helper or SSH key)"
    runtime_requirements:
      - "Network connectivity to push/pull from remote"
      - "Read/write access to .git directory and working tree"
    tags:
      - "git"
      - "backup"
      - "sync"
      - "automation"
---

# Memory Sync Skill

Automates Git synchronization and backup of workspace memory to a remote repository.

## Quick Start

```bash
bash ./scripts/sync.sh [COMMIT_MESSAGE]
```

Default message: `chore: memory backup YYYY-MM-DD HH:MM`

## What It Does

1. **Validates** Git repository, user config, and remote access
2. **Detects & excludes** large files (>95MB) to prevent push failures
3. **Stages** all changes automatically
4. **Pulls** latest remote changes to avoid conflicts
5. **Commits** changes with timestamped or custom message
6. **Pushes** to remote, setting upstream if needed

## Prerequisites

✓ Git repository initialized with `origin` remote
✓ `git config user.name` and `git config user.email` set
✓ Network access to remote repository
✓ Write permissions on repository directory

## Execution Steps

| Step | Action | Success Output | Failure Output | Exit |
|------|--------|---|---|---|
| 1 | Validate Git repo | `[SUCCESS] Git repository found` | `[ERROR] Not inside a git repository` | 1 |
| 2 | Check Git config | `[SUCCESS] Git user configuration is valid` | `[ERROR] Git user.name not configured` | 1 |
| 3 | Check remote | `[SUCCESS] Remote 'origin' configured: [URL]` | `[ERROR] No 'origin' remote` | 1 |
| 4 | Setup .gitignore | `[SUCCESS] Gitignore file is ready` | - | - |
| 5 | Scan large files | `[SUCCESS] No large files detected` | `[WARNING] Large files detected` | - |
| 6 | Detect changes | `[SUCCESS] All changes staged` | `[INFO] No uncommitted changes` | 0 |
| 7 | Fetch remote | `[SUCCESS] Successfully fetched` | `[WARNING] Fetch failed (continues)` | - |
| 8 | Check sync | `[INFO] Local and remote synchronized` | `[WARNING] Branches diverged (auto-pull)` | 1* |
| 9 | Commit | `[SUCCESS] Changes committed` | `[ERROR] Commit failed` | 1 |
| 10 | Push | `[SUCCESS] Successfully pushed` | `[WARNING] No upstream (tries to set)` | 1** |
| Done | Complete | `[SUCCESS] Sync completed` | - | 0 |

*Auto-resolves with `git pull --no-edit`
**Auto-sets upstream with `git push --set-upstream origin [branch]`

## Output Format

All messages use structured prefixes for LLM parsing:

```
[INFO]    - Informational messages
[SUCCESS] - Actions completed successfully
[WARNING] - Non-fatal issues (script recovers)
[ERROR]   - Fatal errors (requires intervention)
```

## Common Scenarios

| Issue | Output | Resolution |
|-------|--------|-----------|
| Not in a Git repo | `[ERROR] Not inside a git repository` | Navigate to repo: `cd /path/to/repo` |
| Missing user.name | `[ERROR] Git user.name not configured` | `git config user.name "Name"` |
| Missing user.email | `[ERROR] Git user.email not configured` | `git config user.email "email@example.com"` |
| No origin remote | `[ERROR] No 'origin' remote configured` | `git remote add origin <URL>` |
| Large files detected | `[WARNING] Large files detected` | Automatically added to .gitignore |
| Pull conflicts | `[ERROR] Pull encountered conflicts` | Resolve manually, then run sync again |
| Network failures | `[WARNING] Fetch/Push failed` | Check connectivity, script continues locally |

## Features

- **Auto Large-File Handling**: Prevents Git failures by ignoring files >95MB
- **Conflict Resolution**: Auto-pulls remote before pushing
- **Upstream Setup**: Auto-configures tracking on first push
- **Validation**: Pre-flight checks prevent common errors
- **LLM-Compatible Output**: Structured logs for easy parsing

## Security Notes

- Don't commit credentials to the repository
- Use SSH keys or credential helpers: `git config credential.helper osxkeychain`
- Review changes before syncing: `git status`
- Large files already pushed can't be auto-removed by this script

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vemec",
  "slug": "memory-git-sync",
  "displayName": "Smart Git Backup",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770990610998,
    "commit": "https://github.com/openclaw/skills/commit/33075be3d825e09e0128e67fd6a934f94d17e1e9"
  },
  "history": []
}
```

### scripts/sync.sh

```shell
#!/bin/bash
# sync.sh - Backup workspace memory to git
set -euo pipefail

MSG="${1:-chore: memory backup $(date +'%Y-%m-%d %H:%M')}"
MAX_SIZE_MB=95
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${REPO_ROOT:-.}"

# Helper functions for structured logging
log_info() { echo "[INFO] $*"; }
log_success() { echo "[SUCCESS] $*"; }
log_warning() { echo "[WARNING] $*"; }
log_error() { echo "[ERROR] $*" >&2; }

# Step 1: Validate git repository
log_info "Validating git repository..."
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    log_error "FAILED: Not inside a git repository. Sync cancelled."
    exit 1
fi

cd "$REPO_ROOT"
log_success "Git repository found and accessible."

# Step 2: Validate git configuration
log_info "Validating git configuration..."
if ! git config user.name > /dev/null 2>&1; then
    log_error "FAILED: Git user.name not configured. Run: git config user.name 'Your Name'"
    exit 1
fi

if ! git config user.email > /dev/null 2>&1; then
    log_error "FAILED: Git user.email not configured. Run: git config user.email 'your@email.com'"
    exit 1
fi
log_success "Git user configuration is valid."

# Step 3: Validate remote configuration
log_info "Validating remote repository..."
if ! git remote get-url origin > /dev/null 2>&1; then
    log_error "FAILED: No 'origin' remote configured. Cannot push without a remote."
    exit 1
fi

REMOTE_URL=$(git remote get-url origin)
log_success "Remote 'origin' configured: $REMOTE_URL"

# Step 4: Ensure .gitignore exists
log_info "Setting up .gitignore..."
touch .gitignore
log_success "Gitignore file is ready."

# Step 5: Scan and handle large files
log_info "Scanning for large files (threshold: ${MAX_SIZE_MB}MB, git limit: 100MB)..."
LARGE_FILES=$(find "$REPO_ROOT" -type f -not -path '*/.git/*' -size +${MAX_SIZE_MB}M 2>/dev/null || true)

if [ -n "$LARGE_FILES" ]; then
    log_warning "Large files detected. These will be added to .gitignore to prevent push failures."
    while IFS= read -r file; do
        clean_file="${file#./}"
        if ! grep -qF "$clean_file" .gitignore 2>/dev/null; then
            log_info "Adding to .gitignore: $clean_file"
            echo "$clean_file" >> .gitignore
            git rm --cached "$clean_file" 2>/dev/null || true
        fi
    done <<< "$LARGE_FILES"
    log_success "Large files processed and added to .gitignore."
else
    log_success "No large files detected. Repository is within size limits."
fi

# Step 6: Check for uncommitted changes
log_info "Checking for uncommitted changes..."
TRACKED_CHANGES=false
UNTRACKED_FILES=false

if ! git diff-index --quiet HEAD -- 2>/dev/null; then
    TRACKED_CHANGES=true
fi

if [ -n "$(git ls-files --others --exclude-standard 2>/dev/null)" ]; then
    UNTRACKED_FILES=true
fi

if [ "$TRACKED_CHANGES" = true ] || [ "$UNTRACKED_FILES" = true ]; then
    log_info "Changes detected. Staging all files..."
    git add .
    log_success "All changes staged successfully."
else
    log_info "No uncommitted changes found."
fi

# Step 7: Final check before commit
log_info "Verifying changes are staged..."
if git diff-index --quiet HEAD -- 2>/dev/null && [ -z "$(git ls-files --others --exclude-standard 2>/dev/null)" ]; then
    log_warning "No changes to commit. Working tree is clean. Sync not needed."
    exit 0
fi

# Step 8: Fetch from remote
log_info "Fetching latest changes from remote..."
if git fetch origin 2>/dev/null; then
    log_success "Successfully fetched from remote."
else
    log_warning "Fetch from remote failed (possible network issue). Continuing with local sync."
fi

# Step 9: Check for conflicts with remote
CURRENT_BRANCH=$(git symbolic-ref --short HEAD)
REMOTE_BRANCH="origin/$CURRENT_BRANCH"
log_info "Current branch: $CURRENT_BRANCH"

if git rev-parse "$REMOTE_BRANCH" > /dev/null 2>&1; then
    if ! git diff-index --quiet HEAD "$REMOTE_BRANCH" 2>/dev/null; then
        log_warning "Remote branch has diverged from local. Attempting to resolve..."
        if git pull --no-edit 2>/dev/null; then
            log_success "Successfully pulled remote changes. Local branch is updated."
        else
            log_error "FAILED: Pull encountered conflicts. Manual resolution required."
            exit 1
        fi
    else
        log_info "Local and remote branches are synchronized."
    fi
else
    log_warning "Remote branch does not exist yet. Will create on first push."
fi

# Step 10: Commit changes
log_info "Creating commit with message: '$MSG'"
if git commit -m "$MSG" 2>/dev/null; then
    log_success "Changes committed successfully."
else
    log_error "FAILED: Commit failed (possible nothing to commit)."
    exit 1
fi

# Step 11: Push to remote
log_info "Pushing changes to remote branch '$CURRENT_BRANCH'..."
if git push origin "$CURRENT_BRANCH" 2>/dev/null; then
    log_success "Successfully pushed to remote."
else
    log_warning "Standard push failed (no upstream set). Attempting to set upstream..."
    if git push --set-upstream origin "$CURRENT_BRANCH" 2>/dev/null; then
        log_success "Successfully pushed with new upstream branch tracking."
    else
        log_error "FAILED: Push failed even after setting upstream. Check network, credentials, and branch permissions."
        exit 1
    fi
fi

# Step 12: Completion
log_success "Sync and backup completed successfully. All changes have been pushed to the remote repository."
```

