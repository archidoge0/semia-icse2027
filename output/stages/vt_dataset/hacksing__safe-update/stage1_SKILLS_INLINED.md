---
name: safe-update
description: Update OpenClaw from source code. Supports custom project path and branch. Includes pulling latest branch, merging upstream, building and installing, restarting service. Triggered when user asks to update OpenClaw, sync source, merge branch, or rebuild.
---

# Safe Update

Update OpenClaw from source to the latest version while preserving local changes.

## ⚠️ Important Warnings

- This script performs **git merge** from upstream - may cause conflicts if branches have diverged
- Uses **npm i -g .** for global installation - may require sudo
- Uses **systemctl --user restart** - will restart the OpenClaw service
- **Backup your config before running!** (see below)
- **Does NOT automatically push** - you need to push manually if desired

## Requirements

Required binaries (must be installed):
- `git`
- `npm` / `node`
- `systemctl` (for restarting gateway)

## Configuration

### Environment Variables (optional)

```bash
# Set custom project path (default: $HOME/projects/openclaw)
export OPENCLAW_PROJECT_DIR="/path/to/openclaw"

# Set custom branch (default: main)
# Common branches: main, feat/your-branch-name
export OPENCLAW_BRANCH="your-feature-branch"

# Enable dry-run mode (no actual changes)
export DRY_RUN="true"
```

### Or Pass as Arguments

```bash
./update.sh --dir /path/to/openclaw --branch your-branch
```

## Pre-run Checklist

Before running, complete these steps:

- [ ] **Backup config files**: `cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak`
- [ ] **Backup auth profiles** (if exist): `cp ~/.openclaw/agents/main/agent/auth-profiles.json ~/.openclaw/auth-profiles.json.bak`
- [ ] **Ensure git changes are committed** or stashed
- [ ] **Check you have internet connection** for git fetch

## Workflow

```bash
# 1. Enter project directory
cd /home/ubuntu/projects/openclaw

# 2. Backup config files (good practice before update!)
echo "=== Backing up config files ==="
mkdir -p ~/.openclaw/backups
BACKUP_SUFFIX=$(date +%Y%m%d-%H%M%S)

# Backup main config
cp ~/.openclaw/openclaw.json ~/.openclaw/backups/openclaw.json.bak.$BACKUP_SUFFIX
echo "✅ Backed up: openclaw.json"

# Backup auth profiles (if exists)
if [ -f ~/.openclaw/agents/main/agent/auth-profiles.json ]; then
  cp ~/.openclaw/agents/main/agent/auth-profiles.json \
     ~/.openclaw/backups/auth-profiles.json.bak.$BACKUP_SUFFIX
  echo "✅ Backed up: auth-profiles.json"
fi

echo "💡 Backups saved to: ~/.openclaw/backups/"
echo ""

# 3. Add upstream repository (if not added)
git remote add upstream https://github.com/openclaw/openclaw.git 2>/dev/null || true

# 4. Fetch upstream changes
git fetch upstream

# 5. Update target branch
git checkout $BRANCH
git merge upstream/$BRANCH

# 6. View changelog
echo "=== Full Changelog ==="
CURRENT_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "v$(node -e 'console.log(require("./package.json").version)')")
echo "Current version: $CURRENT_TAG"
echo ""

# 7. Build and install
npm run build
npm i -g .

# 8. Check version
NEW_VERSION=$(openclaw --version)
echo "✅ Update complete! New version: $NEW_VERSION"
echo ""

# 9. Restart gateway
echo "=== Restarting Gateway ==="
systemctl --user restart openclaw-gateway

# 10. Verify Gateway health
echo "=== Checking Gateway Health ==="
sleep 3
if command -v openclaw &>/dev/null; then
  openclaw health 2>/dev/null || openclaw status
else
  echo "⚠️  openclaw command not available, please check Gateway status manually"
fi

# 11. Completion message
echo "=== Update Complete! ==="
echo ""
echo "✅ Workspace, memory, auth profiles are preserved automatically"
echo "✅ Backup is just a precaution - 30 seconds now vs. hours to rebuild"
echo "💡 If issues occur after update, restore from ~/.openclaw/backups/"
echo ""
```

## Quick Script

Run `scripts/update.sh` to automatically complete all steps above.

### Command Line Options

```bash
./update.sh [OPTIONS]

Options:
  --dir PATH       OpenClaw project directory (default: $HOME/projects/openclaw)
  --branch NAME    Git branch to update (default: main)
  --dry-run       Show what would be done without executing
  --help          Show this help message
```

### Examples

```bash
# Update with defaults
./update.sh

# Update specific branch
./update.sh --branch feat/my-branch

# Dry run (preview only)
./update.sh --dry-run

# Custom project path
./update.sh --dir /opt/openclaw --branch main
```

## Notes

- **Merge may cause conflicts** - if conflicts occur, resolve manually and continue
- **Manual push** - script does not auto-push, run `git push` manually if needed
- **Service restart** - gateway will restart, brief downtime expected
- **Backup first** - always backup before updating!

## Troubleshooting

### Git Conflicts During Merge

```bash
# Resolve conflicts manually, then:
git add .
git merge --continue
# Or abort: git merge --abort
# Continue with build steps
```

### Build Fails

```bash
# Clean and retry:
rm -rf node_modules dist
npm install
npm run build
```

### Gateway Won't Start

```bash
# Check status:
systemctl --user status openclaw-gateway

# View logs:
journalctl --user -u openclaw-gateway -n 50
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hacksing",
  "slug": "safe-update",
  "displayName": "safe-update",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771846665049,
    "commit": "https://github.com/openclaw/skills/commit/ae1ed29649bfbc62060f405c32eeddda8703eeef"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771776509822,
      "commit": "https://github.com/openclaw/skills/commit/9cec539427c92eb4d02725b527416ebececef10c"
    }
  ]
}
```

### scripts/update.sh

```shell
#!/bin/bash
# Safe Update Script
# Update OpenClaw from source with configurable path and branch

set -e

# Default values
PROJECT_DIR="${OPENCLAW_PROJECT_DIR:-$HOME/projects/openclaw}"
BRANCH="${OPENCLAW_BRANCH:-main}"
DRY_RUN="${DRY_RUN:-false}"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Usage function
usage() {
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Options:"
    echo "  --dir PATH       OpenClaw project directory (default: $PROJECT_DIR)"
    echo "  --branch NAME    Git branch to update (default: $BRANCH)"
    echo "  --dry-run        Show what would be done without executing"
    echo "  --help           Show this help message"
    echo ""
    echo "Environment Variables:"
    echo "  OPENCLAW_PROJECT_DIR  Project directory (default: ~/projects/openclaw)"
    echo "  OPENCLAW_BRANCH      Git branch (default: main)"
    echo "  DRY_RUN             Set to 'true' for dry-run mode"
    exit 0
}

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --dir)
            PROJECT_DIR="$2"
            shift 2
            ;;
        --branch)
            BRANCH="$2"
            shift 2
            ;;
        --dry-run)
            DRY_RUN="true"
            shift
            ;;
        --help)
            usage
            ;;
        *)
            echo "Unknown option: $1"
            usage
            ;;
    esac
done

# Functions
log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1" >&2; }

run_cmd() {
    if [ "$DRY_RUN" = "true" ]; then
        echo -e "${YELLOW}[DRY-RUN]${NC} Would execute: $*"
    else
        log_info "Executing: $*"
        eval "$@"
    fi
}

# Validate branch name to prevent shell injection
validate_branch() {
    local branch="$1"
    if [[ ! "$branch" =~ ^[a-zA-Z0-9][a-zA-Z0-9_./-]*$ ]]; then
        log_error "Invalid branch name: $branch"
        log_error "Branch names can only contain alphanumeric characters, underscores, hyphens, dots, and forward slashes."
        exit 1
    fi
}

# Check required binaries
check_dependencies() {
    log_info "Checking dependencies..."
    
    local missing=()
    
    for cmd in git npm node; do
        if ! command -v $cmd &> /dev/null; then
            missing+=($cmd)
        fi
    done
    
    if [ ${#missing[@]} -gt 0 ]; then
        log_error "Missing required binaries: ${missing[*]}"
        log_error "Please install them before running this script."
        exit 1
    fi
    
    log_info "All dependencies found: git, npm, node"
}

# Check project directory
check_project() {
    log_info "Checking project directory: $PROJECT_DIR"
    
    if [ ! -d "$PROJECT_DIR" ]; then
        log_error "Project directory does not exist: $PROJECT_DIR"
        exit 1
    fi
    
    if [ ! -d "$PROJECT_DIR/.git" ]; then
        log_error "Not a git repository: $PROJECT_DIR"
        exit 1
    fi
    
    log_info "Project directory valid"
}

# Check git status
check_git_status() {
    log_info "Checking git status..."
    
    cd "$PROJECT_DIR"
    
    # Check for uncommitted changes
    if [ -n "$(git status --porcelain)" ]; then
        log_warn "You have uncommitted changes!"
        log_warn "Please commit or stash them before updating."
        if [ "$DRY_RUN" != "true" ]; then
            read -p "Continue anyway? (y/N) " -n 1 -r
            echo
            if [[ ! $REPLY =~ ^[Yy]$ ]]; then
                log_info "Aborted."
                exit 0
            fi
        fi
    fi
}

# Backup config files
backup_config() {
    log_info "Backing up config files..."
    
    local backup_dir="$HOME/.openclaw/backups"
    mkdir -p "$backup_dir"
    
    local backup_suffix=$(date +%Y%m%d-%H%M%S)
    
    # Backup openclaw.json
    if [ -f "$HOME/.openclaw/openclaw.json" ]; then
        run_cmd cp "$HOME/.openclaw/openclaw.json" "$backup_dir/openclaw.json.bak.$backup_suffix"
        log_info "Backed up: openclaw.json"
    fi
    
    # Backup auth profiles
    if [ -f "$HOME/.openclaw/agents/main/agent/auth-profiles.json" ]; then
        run_cmd cp "$HOME/.openclaw/agents/main/agent/auth-profiles.json" "$backup_dir/auth-profiles.json.bak.$backup_suffix"
        log_info "Backed up: auth-profiles.json"
    fi
    
    log_info "Backups saved to: $backup_dir"
}

# Main update process
main() {
    echo "========================================"
    echo "       Safe Update for OpenClaw"
    echo "========================================"
    echo ""
    echo "Configuration:"
    echo "  Project Dir: $PROJECT_DIR"
    echo "  Branch:      $BRANCH"
    echo "  Dry Run:     $DRY_RUN"
    echo ""
    
    if [ "$DRY_RUN" = "true" ]; then
        log_warn "DRY-RUN MODE: No actual changes will be made"
        echo ""
    fi
    
    # Pre-run warning
    echo "========================================"
    echo "⚠️  PRE-RUN CHECKLIST"
    echo "========================================"
    echo "Before continuing, ensure you have:"
    echo "  [ ] Backed up ~/.openclaw/openclaw.json"
    echo "  [ ] Backed up auth profiles (if exist)"
    echo "  [ ] Committed or stashed local changes"
    echo ""
    
    if [ "$DRY_RUN" != "true" ]; then
        read -p "Continue with update? (y/N) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            log_info "Aborted."
            exit 0
        fi
    fi
    
    echo ""
    
    # Run checks
    check_dependencies
    check_project
    check_git_status
    
    # Backup
    if [ "$DRY_RUN" != "true" ]; then
        backup_config
    fi
    
    # Update process
    log_info "Starting update process..."
    
    cd "$PROJECT_DIR"
    
    # Validate branch name
    validate_branch "$BRANCH"
    
    # Add upstream if needed
    run_cmd git remote add upstream https://github.com/openclaw/openclaw.git 2>/dev/null || true
    
    # Fetch upstream
    run_cmd git fetch upstream
    
    # Checkout and merge
    run_cmd git checkout "$BRANCH"
    run_cmd git merge "upstream/$BRANCH"
    
    # Build and install
    run_cmd npm run build
    run_cmd npm i -g .
    
    # Check version
    if [ "$DRY_RUN" != "true" ]; then
        NEW_VERSION=$(openclaw --version)
        log_info "Update complete! New version: $NEW_VERSION"
    fi
    
    # Restart gateway
    if [ "$DRY_RUN" != "true" ]; then
        log_info "Restarting Gateway..."
        run_cmd systemctl --user restart openclaw-gateway
        
        sleep 3
        
        # Check health
        if command -v openclaw &> /dev/null; then
            openclaw health 2>/dev/null || openclaw status || true
        fi
    fi
    
    echo ""
    echo "========================================"
    echo "✅ Update Process Complete!"
    echo "========================================"
    echo ""
    echo "Note: If issues occur, restore from ~/.openclaw/backups/"
}

# Run main
main
```

