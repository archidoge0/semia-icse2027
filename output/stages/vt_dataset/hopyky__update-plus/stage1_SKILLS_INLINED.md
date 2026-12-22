---
name: update-plus
description: Full backup, update, and restore for OpenClaw - config, workspace, and skills with auto-rollback
version: 4.0.3
metadata: {"openclaw":{"emoji":"🔄","requires":{"bins":["git","jq","rsync"]}}}
---

# 🔄 Update Plus

A comprehensive backup, update, and restore tool for your OpenClaw environment. Protect your config, workspace, and skills with automatic rollback, encrypted backups, and cloud sync.

## Quick Start

```bash
# Check for available updates
update-plus check

# Create a full backup
update-plus backup

# Update everything (creates backup first)
update-plus update

# Preview changes (no modifications)
update-plus update --dry-run

# Restore from backup
update-plus restore openclaw-backup-2026-01-25-12:00:00.tar.gz
```

## Features

| Feature | Description |
|---------|-------------|
| **Full Backup** | Backup entire environment (config, workspace, skills) |
| **Auto Backup** | Creates backup before every update |
| **Auto Rollback** | Reverts to previous commit if update fails |
| **Smart Restore** | Restore everything or specific parts (config, workspace) |
| **Multi-Directory** | Separate prod/dev skills with independent update settings |
| **Encrypted Backups** | Optional GPG encryption |
| **Cloud Sync** | Upload backups to Google Drive, S3, Dropbox via rclone |
| **Notifications** | Get notified via WhatsApp, Telegram, or Discord |
| **Connection Retry** | Auto-retry on network failure (configurable) |

## Installation

```bash
git clone https://github.com/hopyky/update-plus.git ~/.openclaw/skills/update-plus
```

### Add to PATH

```bash
mkdir -p ~/bin
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
ln -sf ~/.openclaw/skills/update-plus/bin/update-plus ~/bin/update-plus
```

## Configuration

Create `~/.openclaw/update-plus.json`:

```json
{
  "backup_dir": "~/.openclaw/backups",
  "backup_before_update": true,
  "backup_count": 5,
  "backup_paths": [
    {"path": "~/.openclaw", "label": "config", "exclude": ["backups", "logs"]},
    {"path": "~/.openclaw/workspace", "label": "workspace", "exclude": ["node_modules"]}
  ],
  "skills_dirs": [
    {"path": "~/.openclaw/skills", "label": "prod", "update": true}
  ],
  "notifications": {
    "enabled": false,
    "target": "+1234567890"
  },
  "connection_retries": 3,
  "connection_retry_delay": 60
}
```

## Commands

| Command | Description |
|---------|-------------|
| `update-plus check` | Check for available updates |
| `update-plus backup` | Create a full backup |
| `update-plus update` | Update OpenClaw and all skills |
| `update-plus update --dry-run` | Preview changes |
| `update-plus restore <file>` | Restore from backup |
| `update-plus install-cron` | Install automatic updates (daily 2 AM) |
| `update-plus uninstall-cron` | Remove cron job |

## Changelog

### v4.0.3
- Check for updates BEFORE backup (skip backup if already up to date)
- No more wasted bandwidth/storage when nothing to update

### v4.0.2
- Use curl instead of ping for connection check (more reliable)
- Works through firewalls and when Mac wakes from sleep

### v4.0.1
- Added Homebrew path detection (`/opt/homebrew/bin`) for cron jobs
- Added `~/bin` to cron PATH for local symlinks
- Updated example config with clearer workspace structure

### v4.0.0
- OpenClaw only (removed moltbot/clawdbot legacy support)
- Simplified configuration and paths
- Config: ~/.openclaw/update-plus.json

### v3.x
- Multi-bot support (openclaw, moltbot, clawdbot)
- Connection retry for cron jobs

## Author

Created by **hopyky**

## License

MIT

## [Additional Markdown]

### README.md

# Update Plus

A comprehensive backup, update, and restore tool for your OpenClaw environment. Protect your config, workspace, and skills with automatic rollback, encrypted backups, and cloud sync.

## Quick Start

```bash
# Check for available updates
update-plus check

# Create a full backup
update-plus backup

# Update everything (creates backup first)
update-plus update

# Preview changes (no modifications)
update-plus update --dry-run

# Restore from backup
update-plus restore openclaw-backup-2026-01-25-12:00:00.tar.gz
```

## Features

| Feature | Description |
|---------|-------------|
| **Full Backup** | Backup entire environment (config, workspace, skills) |
| **Auto Backup** | Creates backup before every update |
| **Auto Rollback** | Reverts to previous commit if update fails |
| **Smart Restore** | Restore everything or specific parts (config, workspace) |
| **Multi-Directory** | Separate prod/dev skills with independent update settings |
| **Encrypted Backups** | Optional GPG encryption |
| **Cloud Sync** | Upload backups to Google Drive, S3, Dropbox via rclone |
| **Notifications** | Get notified via WhatsApp, Telegram, or Discord |
| **Connection Retry** | Auto-retry on network failure (configurable) |

## Installation

```bash
git clone https://github.com/hopyky/update-plus.git ~/.openclaw/skills/update-plus
```

### Add to PATH

```bash
mkdir -p ~/bin
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.zshrc  # or ~/.bashrc
source ~/.zshrc
ln -sf ~/.openclaw/skills/update-plus/bin/update-plus ~/bin/update-plus
```

### Dependencies

| Dependency | Required | Purpose |
|------------|----------|---------|
| `git` | Yes | Update skills from repositories |
| `jq` | Yes | Parse JSON configuration |
| `rsync` | Yes | Efficient file copying |
| `rclone` | No | Cloud storage sync |
| `gpg` | No | Backup encryption |

## Configuration

Create `~/.openclaw/update-plus.json`:

```json
{
  "backup_dir": "~/.openclaw/backups",
  "backup_before_update": true,
  "backup_count": 5,
  "backup_paths": [
    {"path": "~/.openclaw", "label": "config", "exclude": ["backups", "logs", "media"]},
    {"path": "~/.openclaw/workspace", "label": "workspace", "exclude": ["node_modules", ".venv"]}
  ],
  "skills_dirs": [
    {"path": "~/.openclaw/skills", "label": "prod", "update": true}
  ],
  "remote_storage": {
    "enabled": false,
    "rclone_remote": "gdrive:",
    "path": "openclaw-backups"
  },
  "encryption": {
    "enabled": false,
    "gpg_recipient": "your-email@example.com"
  },
  "notifications": {
    "enabled": false,
    "target": "+1234567890",
    "on_success": true,
    "on_error": true
  },
  "connection_retries": 3,
  "connection_retry_delay": 60
}
```

## Connection Retry

For cron jobs running at night when the network might be unstable:

| Option | Default | Description |
|--------|---------|-------------|
| `connection_retries` | 3 | Number of retry attempts |
| `connection_retry_delay` | 60 | Seconds between retries |

## Commands

### `backup` — Create Full Backup

```bash
update-plus backup
```

### `list-backups` — List Available Backups

```bash
update-plus list-backups
```

### `update` — Update Everything

```bash
# Standard update (with automatic backup)
update-plus update

# Preview changes only
update-plus update --dry-run

# Skip backup
update-plus update --no-backup

# Force continue even if backup fails
update-plus update --force
```

### `restore` — Restore from Backup

```bash
# Restore everything
update-plus restore backup.tar.gz

# Restore only config
update-plus restore backup.tar.gz config

# Restore only workspace
update-plus restore backup.tar.gz workspace
```

### `check` — Check for Updates

```bash
update-plus check
```

### `install-cron` — Automatic Updates

```bash
# Install daily at 2 AM
update-plus install-cron

# Custom schedule
update-plus install-cron "0 3 * * 0"  # Sundays at 3 AM

# Remove
update-plus uninstall-cron
```

## Notifications

Get notified when updates complete or fail:

```json
"notifications": {
  "enabled": true,
  "target": "+1234567890",
  "on_success": true,
  "on_error": true
}
```

Target format determines channel:
- `+1234567890` → WhatsApp
- `@username` → Telegram
- `channel:123` → Discord

## Architecture

```
bin/
├── update-plus              # Main entry point
└── lib/
    ├── utils.sh             # Logging, helpers, connection retry
    ├── config.sh            # Configuration
    ├── backup.sh            # Backup functions
    ├── restore.sh           # Restore functions
    ├── update.sh            # Update functions
    ├── notify.sh            # Notifications
    └── cron.sh              # Cron management
```

## Changelog

### v4.0.1
- Added Homebrew path detection (`/opt/homebrew/bin`) for cron jobs
- Added `~/bin` to cron PATH for local symlinks
- Updated example config with clearer workspace structure

### v4.0.0
- OpenClaw only (removed moltbot/clawdbot legacy support)
- Simplified configuration and paths
- Config: ~/.openclaw/update-plus.json
- Backups named: openclaw-backup-YYYY-MM-DD-HH:MM:SS.tar.gz

### v3.x
- Multi-bot support (openclaw, moltbot, clawdbot)
- Connection retry for cron jobs

### v2.x
- Modular architecture
- Smart package manager detection

## Author

Created by **hopyky**

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hopyky",
  "slug": "update-plus",
  "displayName": "Update Plus",
  "latest": {
    "version": "4.0.3",
    "publishedAt": 1769841494386,
    "commit": "https://github.com/clawdbot/skills/commit/3a3373158dbbbb568e4605fcb6f048f54981bbaf"
  },
  "history": [
    {
      "version": "3.0.0",
      "publishedAt": 1769711882805,
      "commit": "https://github.com/clawdbot/skills/commit/f421ac620b9a2dd9abbe0ad7f6937cc8845e9c83"
    },
    {
      "version": "4.0.1",
      "publishedAt": 1769789353160,
      "commit": "https://github.com/clawdbot/skills/commit/0cf2693f861a9350b98478b410472f8e67c6abfe"
    }
  ]
}
```

### bin/lib/backup.sh

```shell
#!/usr/bin/env bash
# Update Plus - Backup functions
# Version: 4.0.1
# For OpenClaw

# Create timestamped backup
create_backup() {
  local backup_name="openclaw-backup-$(date +%Y-%m-%d-%H:%M:%S).tar.gz"
  local backup_path="${BACKUP_DIR}/${backup_name}"
  local tmp_backup_dir=$(mktemp -d)
  local dirs_backed_up=0

  # Get backup paths
  local backup_paths_json=$(get_backup_paths)

  # Dry run mode
  if [[ "$DRY_RUN" == true ]]; then
    if [[ "$ENCRYPTION_ENABLED" == "true" ]]; then
      backup_name+=".gpg"
    fi
    log_dry_run "Would create backup: ${BACKUP_DIR}/${backup_name}"
    echo "$backup_paths_json" | jq -r '.[] | "  → \(.label): \(.path)"' | while read -r line; do
      log_dry_run "$line"
    done
    echo "$backup_name"
    return 0
  fi

  log_info "Creating backup archive..."
  log_to_file "Creating backup..."

  # Iterate over backup paths
  while IFS= read -r dir_config; do
    local dir_path=$(echo "$dir_config" | jq -r '.path')
    dir_path=$(expand_path "$dir_path")
    local dir_label=$(echo "$dir_config" | jq -r '.label')
    local dir_excludes=$(echo "$dir_config" | jq -r '.exclude // [] | .[]' 2>/dev/null)

    if [[ ! -d "$dir_path" ]]; then
      log_warning "Directory not found: $dir_path ($dir_label), skipping"
      continue
    fi

    log_info "Backing up $dir_label: $dir_path"

    # Create subdirectory in temp for this label
    mkdir -p "$tmp_backup_dir/$dir_label"

    # Build rsync exclude arguments
    local rsync_args="-a"
    while IFS= read -r exclude; do
      if [[ -n "$exclude" ]]; then
        rsync_args+=" --exclude=$exclude"
      fi
    done <<< "$dir_excludes"

    # Default excludes if none specified
    if [[ -z "$dir_excludes" ]]; then
      rsync_args+=" --exclude=.venv --exclude=node_modules --exclude=*.pyc --exclude=__pycache__"
    fi

    # Copy to temp dir
    eval rsync $rsync_args "$dir_path/" "$tmp_backup_dir/$dir_label/" 2>/dev/null || {
      log_warning "Failed to backup $dir_label, continuing..."
      continue
    }

    dirs_backed_up=$((dirs_backed_up + 1))
  done < <(echo "$backup_paths_json" | jq -c '.[]')

  if [[ $dirs_backed_up -eq 0 ]]; then
    log_error "No directories were backed up"
    rm -rf "$tmp_backup_dir"
    return 1
  fi

  # Create tar archive
  log_info "Compressing backup..."
  if ! tar -czf "$backup_path" -C "$tmp_backup_dir" . 2>/dev/null; then
    log_error "Failed to create backup archive"
    rm -rf "$tmp_backup_dir"
    return 1
  fi

  # Cleanup temp dir
  rm -rf "$tmp_backup_dir"

  # Encrypt if enabled
  if [[ "$ENCRYPTION_ENABLED" == "true" ]]; then
    if ! encrypt_backup "$backup_path"; then
      return 1
    fi
    backup_name+=".gpg"
    backup_path+=".gpg"
  fi

  local backup_size=$(du -h "$backup_path" 2>/dev/null | cut -f1)
  log_success "Backup created: $backup_path ($backup_size)"
  log_to_file "Backup created: $backup_name ($backup_size)"

  # Upload to remote if enabled
  if [[ "$REMOTE_STORAGE_ENABLED" == "true" ]]; then
    log_to_file "Uploading to remote storage..."
  fi
  upload_to_remote "$backup_path"

  # Clean old backups
  clean_old_backups

  echo "$backup_name"
}

# Encrypt backup file
encrypt_backup() {
  local backup_path="$1"

  if ! command_exists gpg; then
    log_error "gpg command not found, cannot encrypt."
    rm -f "$backup_path"
    return 1
  fi

  if [[ -z "$GPG_RECIPIENT" ]]; then
    log_error "Encryption enabled, but no GPG recipient set."
    rm -f "$backup_path"
    return 1
  fi

  log_info "Encrypting backup..."
  if ! gpg --encrypt --recipient "$GPG_RECIPIENT" --output "${backup_path}.gpg" "$backup_path" 2>/dev/null; then
    log_error "Failed to encrypt backup."
    rm -f "$backup_path"
    return 1
  fi

  rm -f "$backup_path"
  return 0
}

# Upload backup to remote storage
upload_to_remote() {
  local file_path="$1"

  if [[ "$REMOTE_STORAGE_ENABLED" != "true" ]]; then
    return 0
  fi

  if ! command_exists rclone; then
    log_warning "rclone command not found, skipping remote upload"
    return 0
  fi

  log_info "Uploading backup to remote storage..."
  if ! rclone copy "$file_path" "${RCLONE_REMOTE}${REMOTE_STORAGE_PATH}" 2>/dev/null; then
    log_warning "Failed to upload backup to remote storage"
    return 1
  fi

  log_success "Backup uploaded to remote storage"
  return 0
}

# Clean old backups (local and remote)
clean_old_backups() {
  local keep_count="${BACKUP_COUNT:-5}"

  log_info "Cleaning old backups (keeping last $keep_count)..."

  # Clean local backups
  local backup_files=$(ls -1t "${BACKUP_DIR}"/*.tar.gz* 2>/dev/null)
  local count=0

  while IFS= read -r backup_file; do
    count=$((count + 1))
    if [[ $count -gt $keep_count ]] && [[ -n "$backup_file" ]]; then
      rm -f "$backup_file"
      log_info "Deleted old backup: $(basename "$backup_file")"
    fi
  done <<< "$backup_files"

  # Clean remote backups if enabled
  if [[ "$REMOTE_STORAGE_ENABLED" == "true" ]] && command_exists rclone; then
    local remote_files=$(rclone lsf "${RCLONE_REMOTE}${REMOTE_STORAGE_PATH}" 2>/dev/null | sort -r)
    count=0

    while IFS= read -r remote_file; do
      count=$((count + 1))
      if [[ $count -gt $keep_count ]] && [[ -n "$remote_file" ]]; then
        rclone deletefile "${RCLONE_REMOTE}${REMOTE_STORAGE_PATH}/${remote_file}" 2>/dev/null
        log_info "Deleted remote backup: $remote_file"
      fi
    done <<< "$remote_files"
  fi
}

# List available backups
list_backups() {
  log_info "Available backups:"

  if [[ ! -d "$BACKUP_DIR" ]]; then
    log_warning "Backup directory not found: $BACKUP_DIR"
    return 1
  fi

  local backup_count=$(ls -1 "${BACKUP_DIR}"/*.tar.gz* 2>/dev/null | wc -l | tr -d ' ')

  if [[ "$backup_count" -eq 0 ]]; then
    log_info "No backups found."
    return 1
  fi

  while IFS= read -r backup_path; do
    local backup_file=$(basename "$backup_path")
    local backup_size=$(du -h "$backup_path" 2>/dev/null | cut -f1)
    local encrypted_symbol=""

    if [[ "${backup_file##*.}" == "gpg" ]]; then
      encrypted_symbol=" 🔒"
    fi

    echo "  • $backup_file ($backup_size)${encrypted_symbol}"
  done < <(ls -1t "${BACKUP_DIR}"/*.tar.gz* 2>/dev/null)

  return 0
}
```

### bin/lib/config.sh

```shell
#!/usr/bin/env bash
# Update Plus - Configuration management
# Version: 4.0.1
# For OpenClaw

# Bot name
BOT_NAME="openclaw"
BOT_NAME_UPPER="OPENCLAW"

# Default paths
BOT_DIR="${HOME}/.openclaw"
WORKSPACE_DEFAULT="${HOME}/.openclaw/workspace"
BACKUP_DIR_DEFAULT="${BOT_DIR}/backups"

# Config file
if [[ -f "${BOT_DIR}/update-plus.json" ]]; then
  CONFIG_FILE="${BOT_DIR}/update-plus.json"
else
  CONFIG_FILE="${BOT_DIR}/update-plus.json"
fi

LOG_FILE="${BACKUP_DIR_DEFAULT}/update.log"

# Load configuration from JSON
load_config() {
  # Default values
  WORKSPACE="${WORKSPACE:-$WORKSPACE_DEFAULT}"
  BACKUP_DIR="${BACKUP_DIR:-$BACKUP_DIR_DEFAULT}"
  AUTO_UPDATE="false"
  BACKUP_BEFORE_UPDATE="true"
  BACKUP_COUNT="5"
  EXCLUDED_SKILLS=""

  # Backup paths (v2 format)
  BACKUP_PATHS_JSON=""

  # Skills dirs (for updates)
  SKILLS_DIRS_JSON=""

  # Remote storage
  REMOTE_STORAGE_ENABLED="false"
  RCLONE_REMOTE=""
  REMOTE_STORAGE_PATH=""

  # Encryption
  ENCRYPTION_ENABLED="false"
  GPG_RECIPIENT=""

  # Notifications
  NOTIFY_ENABLED="false"
  NOTIFY_TARGET=""
  NOTIFY_ON_SUCCESS="true"
  NOTIFY_ON_ERROR="true"

  # Connection retry settings
  CONNECTION_RETRIES="3"
  CONNECTION_RETRY_DELAY="60"

  # Load from JSON config if exists
  if [[ -f "$CONFIG_FILE" ]]; then
    WORKSPACE=$(jq -r '.workspace // "'"$WORKSPACE_DEFAULT"'"' "$CONFIG_FILE")
    BACKUP_DIR=$(jq -r '.backup_dir // "'"$BACKUP_DIR_DEFAULT"'"' "$CONFIG_FILE")
    AUTO_UPDATE=$(jq -r '.auto_update // "false"' "$CONFIG_FILE")
    BACKUP_BEFORE_UPDATE=$(jq -r '.backup_before_update // "true"' "$CONFIG_FILE")
    BACKUP_COUNT=$(jq -r '.backup_count // 5' "$CONFIG_FILE")
    EXCLUDED_SKILLS=$(jq -r '.excluded_skills | @json' "$CONFIG_FILE" 2>/dev/null || echo "[]")

    # Remote storage
    REMOTE_STORAGE_ENABLED=$(jq -r '.remote_storage.enabled // "false"' "$CONFIG_FILE")
    RCLONE_REMOTE=$(jq -r '.remote_storage.rclone_remote // ""' "$CONFIG_FILE")
    REMOTE_STORAGE_PATH=$(jq -r '.remote_storage.path // ""' "$CONFIG_FILE")

    # Encryption
    ENCRYPTION_ENABLED=$(jq -r '.encryption.enabled // "false"' "$CONFIG_FILE")
    GPG_RECIPIENT=$(jq -r '.encryption.gpg_recipient // ""' "$CONFIG_FILE")

    # Notifications
    NOTIFY_ENABLED=$(jq -r '.notifications.enabled // "false"' "$CONFIG_FILE")
    NOTIFY_TARGET=$(jq -r '.notifications.target // ""' "$CONFIG_FILE")
    NOTIFY_ON_SUCCESS=$(jq -r '.notifications.on_success // "true"' "$CONFIG_FILE")
    NOTIFY_ON_ERROR=$(jq -r '.notifications.on_error // "true"' "$CONFIG_FILE")

    # Connection retry settings
    CONNECTION_RETRIES=$(jq -r '.connection_retries // 3' "$CONFIG_FILE")
    CONNECTION_RETRY_DELAY=$(jq -r '.connection_retry_delay // 60' "$CONFIG_FILE")

    # Load backup_paths (v2 format)
    if jq -e '.backup_paths' "$CONFIG_FILE" >/dev/null 2>&1; then
      BACKUP_PATHS_JSON=$(jq -c '.backup_paths' "$CONFIG_FILE")
    fi

    # Load skills_dirs
    if jq -e '.skills_dirs' "$CONFIG_FILE" >/dev/null 2>&1; then
      SKILLS_DIRS_JSON=$(jq -c '.skills_dirs' "$CONFIG_FILE")
    else
      # Default skills dir
      SKILLS_DIRS_JSON=$(jq -n '[{path: "~/.openclaw/skills", label: "default", update: true}]')
    fi
  else
    # No config file, use defaults
    SKILLS_DIRS_JSON=$(jq -n '[{path: "~/.openclaw/skills", label: "default", update: true}]')
  fi

  # Ensure directories exist
  mkdir -p "$WORKSPACE" 2>/dev/null || true
  mkdir -p "$BACKUP_DIR" 2>/dev/null || true
}

# Validate configuration
validate_config() {
  log_info "Validating configuration..."

  if [[ -f "$CONFIG_FILE" ]]; then
    if ! jq . "$CONFIG_FILE" >/dev/null 2>&1; then
      log_error "Configuration file $CONFIG_FILE is not valid JSON."
      return 1
    fi
  fi

  if [[ ! -d "$WORKSPACE" ]]; then
    log_warning "Workspace directory $WORKSPACE does not exist, creating..."
    mkdir -p "$WORKSPACE"
  fi

  if [[ ! -d "$BACKUP_DIR" ]]; then
    log_warning "Backup directory $BACKUP_DIR does not exist, creating..."
    mkdir -p "$BACKUP_DIR"
  fi

  log_success "Configuration is valid."
  return 0
}

# Get backup paths (for backup operations)
get_backup_paths() {
  if [[ -n "$BACKUP_PATHS_JSON" ]] && [[ "$BACKUP_PATHS_JSON" != "null" ]]; then
    echo "$BACKUP_PATHS_JSON"
  else
    # Default: backup skills_dirs
    echo "$SKILLS_DIRS_JSON" | jq -c '[.[] | {path: .path, label: .label, exclude: [".venv", "node_modules", "*.pyc", "__pycache__"]}]'
  fi
}

# Get skills dirs (for update operations)
get_skills_dirs() {
  echo "$SKILLS_DIRS_JSON"
}

# Get a specific config value
get_config() {
  local key="$1"
  local default="$2"

  if [[ -f "$CONFIG_FILE" ]]; then
    local value=$(jq -r ".$key // \"$default\"" "$CONFIG_FILE" 2>/dev/null)
    echo "${value:-$default}"
  else
    echo "$default"
  fi
}
```

### bin/lib/cron.sh

```shell
#!/usr/bin/env bash
# Update Plus - Cron management functions
# Version: 4.0.3
# For OpenClaw

# Install cron job for automatic updates
install_cron() {
  local cron_schedule="${1:-0 2 * * *}"  # Default: 2 AM daily
  local script_path="${SCRIPT_DIR}/update-plus"
  local log_path="${BACKUP_DIR}/cron-update.log"
  local cron_comment="# Update Plus - OpenClaw Auto-update"

  # Build PATH for cron environment (cron has minimal PATH by default)
  local cron_path="/usr/local/bin:/usr/bin:/bin"
  [[ -d "/opt/homebrew/bin" ]] && cron_path="/opt/homebrew/bin:${cron_path}"
  [[ -d "${HOME}/.openclaw/bin" ]] && cron_path="${HOME}/.openclaw/bin:${cron_path}"
  [[ -d "${HOME}/bin" ]] && cron_path="${HOME}/bin:${cron_path}"
  [[ -d "${HOME}/Library/pnpm" ]] && cron_path="${HOME}/Library/pnpm:${cron_path}"
  [[ -d "${HOME}/.npm-global/bin" ]] && cron_path="${HOME}/.npm-global/bin:${cron_path}"
  [[ -d "${HOME}/.yarn/bin" ]] && cron_path="${HOME}/.yarn/bin:${cron_path}"
  [[ -d "${HOME}/.bun/bin" ]] && cron_path="${HOME}/.bun/bin:${cron_path}"

  local cron_cmd="${cron_schedule} PATH=${cron_path} ${script_path} update >> ${log_path} 2>&1"

  # Check if already installed
  if crontab -l 2>/dev/null | grep -q "update-plus"; then
    log_warning "Cron job already installed. Use 'uninstall-cron' first to reinstall."
    echo ""
    echo "Current cron entry:"
    crontab -l 2>/dev/null | grep -A1 "Update Plus"
    return 1
  fi

  log_info "Installing cron job..."
  echo ""
  echo "  Schedule: ${cron_schedule}"
  echo "  Command:  ${script_path} update"
  echo "  Log file: ${log_path}"
  echo ""

  # Append to crontab
  {
    crontab -l 2>/dev/null || true
    echo ""
    echo "$cron_comment"
    echo "$cron_cmd"
  } | crontab -

  log_success "Cron job installed!"
  echo ""
  log_info "To change schedule, edit with: crontab -e"
  log_info "To remove, run: update-plus uninstall-cron"

  return 0
}

# Uninstall cron job
uninstall_cron() {
  if ! crontab -l 2>/dev/null | grep -q "update-plus"; then
    log_warning "No cron job found for update-plus"
    return 1
  fi

  log_info "Removing cron job..."

  # Remove lines containing update-plus
  crontab -l 2>/dev/null | grep -v "update-plus" | grep -v "Update Plus" | crontab -

  log_success "Cron job removed!"
  return 0
}

# Clean old log files
clean_logs() {
  log_info "Cleaning old log files..."
  find "${BACKUP_DIR}" -name "*.log" -mtime +30 -delete 2>/dev/null
  log_success "Old logs cleaned."
}
```

### bin/lib/notify.sh

```shell
#!/usr/bin/env bash
# Update Plus - Notification functions
# Version: 4.0.1
# For OpenClaw

# Detect channel from target format
detect_channel() {
  local target="$1"

  if [[ "$target" == +* ]]; then
    echo "whatsapp"
  elif [[ "$target" == @* ]]; then
    echo "telegram"
  elif [[ "$target" == channel:* ]]; then
    echo "discord"
  else
    echo "whatsapp"  # Default
  fi
}

# Send notification via OpenClaw messaging
send_notification() {
  local status="$1"  # "success", "info", or "error"
  local details="${2:-}"

  # Check if notifications are enabled
  if [[ "$NOTIFY_ENABLED" != "true" ]] && [[ "$NOTIFICATION_ENABLED" != "true" ]]; then
    return 0
  fi

  # Check notification type preference
  if [[ "$status" == "success" || "$status" == "info" ]] && [[ "$NOTIFY_ON_SUCCESS" != "true" ]]; then
    return 0
  fi
  if [[ "$status" == "error" ]] && [[ "$NOTIFY_ON_ERROR" != "true" ]]; then
    return 0
  fi

  # Check if target is configured
  if [[ -z "$NOTIFY_TARGET" ]]; then
    log_warning "Notification enabled but no target configured"
    return 0
  fi

  if [[ "$DRY_RUN" == true ]]; then
    log_dry_run "Would send notification to $NOTIFY_TARGET"
    return 0
  fi

  log_info "Sending notification..."

  # Check if openclaw command is available
  if ! command_exists openclaw; then
    log_warning "openclaw command not found, skipping notification"
    return 0
  fi

  # Detect channel from target format
  local channel=$(detect_channel "$NOTIFY_TARGET")

  # Build message
  local message=""
  if [[ "$status" == "success" ]]; then
    message="✅ *OpenClaw Update Complete*"
    message+="\n\n📦 Updates applied successfully."
  elif [[ "$status" == "info" ]]; then
    message="ℹ️ *OpenClaw Update Check*"
    message+="\n\n📋 Everything is already up to date."
  else
    message="❌ *OpenClaw Update Failed*"
    message+="\n\n⚠️ An error occurred during the update."
  fi

  if [[ -n "$details" ]]; then
    message+="\n\n$details"
  fi

  message+="\n\n🕐 $(date '+%Y-%m-%d %H:%M:%S')"

  # Send via openclaw message
  if openclaw message send --channel "$channel" --target "$NOTIFY_TARGET" --message "$message" 2>/dev/null; then
    log_success "Notification sent to $NOTIFY_TARGET via $channel"
    log_to_file "Notification sent to $NOTIFY_TARGET via $channel"
  else
    log_warning "Could not send notification (check gateway status)"
    log_to_file "WARNING: Could not send notification"
  fi
}

# Force enable notifications for this run
enable_notifications() {
  NOTIFICATION_ENABLED="true"
}
```

### bin/lib/restore.sh

```shell
#!/usr/bin/env bash
# Update Plus - Restore functions
# Version: 4.0.1
# For OpenClaw

# Restore from backup
restore_backup() {
  local backup_id="$1"
  local restore_label="${2:-}"
  local force_restore="${3:-}"

  # Handle --force as second argument
  if [[ "$restore_label" == "--force" ]]; then
    force_restore="--force"
    restore_label=""
  fi

  if [[ -z "$backup_id" ]]; then
    log_error "Please specify a backup ID"
    list_backups
    return 1
  fi

  local backup_path="${BACKUP_DIR}/${backup_id}"
  local tmp_extract_dir=$(mktemp -d)
  local decrypted_path=""
  local should_cleanup_decrypted=false

  if [[ ! -f "$backup_path" ]]; then
    log_error "Backup not found: $backup_path"
    list_backups
    return 1
  fi

  # Decrypt if needed
  if [[ "${backup_path##*.}" == "gpg" ]]; then
    if ! decrypt_backup "$backup_path" decrypted_path; then
      rm -rf "$tmp_extract_dir"
      return 1
    fi
    backup_path="$decrypted_path"
    should_cleanup_decrypted=true
  fi

  # Extract to temp directory
  log_info "Extracting backup..."
  if ! tar -xzf "$backup_path" -C "$tmp_extract_dir" 2>/dev/null; then
    log_error "Failed to extract backup."
    cleanup_restore "$tmp_extract_dir" "$decrypted_path" "$should_cleanup_decrypted"
    return 1
  fi

  # Detect backup structure
  local labels_found=()
  for dir in "$tmp_extract_dir"/*/; do
    if [[ -d "$dir" ]]; then
      labels_found+=("$(basename "$dir")")
    fi
  done

  # Restore based on format
  if [[ ${#labels_found[@]} -eq 0 ]]; then
    restore_legacy_backup "$tmp_extract_dir" "$force_restore"
  else
    restore_labeled_backup "$tmp_extract_dir" "$restore_label" "$force_restore" "${labels_found[@]}"
  fi

  local result=$?

  # Cleanup
  cleanup_restore "$tmp_extract_dir" "$decrypted_path" "$should_cleanup_decrypted"

  if [[ $result -eq 0 ]]; then
    log_success "Restore completed from: $backup_id"
  fi

  return $result
}

# Decrypt backup file
decrypt_backup() {
  local backup_path="$1"
  local -n output_path=$2

  if ! command_exists gpg; then
    log_error "gpg command not found, cannot decrypt."
    return 1
  fi

  log_info "Decrypting backup..."
  output_path=$(mktemp)

  if ! gpg --decrypt --output "$output_path" "$backup_path" 2>/dev/null; then
    log_error "Failed to decrypt backup."
    rm -f "$output_path"
    return 1
  fi

  return 0
}

# Restore legacy backup (flat structure)
restore_legacy_backup() {
  local tmp_dir="$1"
  local force_restore="$2"

  log_info "Detected legacy backup format"

  # Get default skills dir
  local skills_dir=$(echo "$SKILLS_DIRS_JSON" | jq -r '.[0].path // "~/.clawdbot/skills"')
  skills_dir=$(expand_path "$skills_dir")

  if [[ "$force_restore" != "--force" ]]; then
    log_warning "This will restore to: ${skills_dir}"
    read -p "Are you sure? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
      log_info "Restore cancelled"
      return 0
    fi
  fi

  log_info "Restoring to $skills_dir"
  rsync -a "$tmp_dir/" "$skills_dir/" 2>/dev/null
  log_success "Restored legacy backup"
  return 0
}

# Restore labeled backup (new format)
restore_labeled_backup() {
  local tmp_dir="$1"
  local restore_label="$2"
  local force_restore="$3"
  shift 3
  local labels_found=("$@")

  log_info "Detected backup labels: ${labels_found[*]}"

  # Build restore mapping
  declare -A restore_map
  restore_map=()

  # From backup_paths config
  local backup_paths_json=$(get_backup_paths)
  if [[ -n "$backup_paths_json" ]] && [[ "$backup_paths_json" != "null" ]]; then
    while IFS= read -r path_config; do
      local label=$(echo "$path_config" | jq -r '.label')
      local path=$(echo "$path_config" | jq -r '.path')
      path=$(expand_path "$path")
      restore_map["$label"]="$path"
    done < <(echo "$backup_paths_json" | jq -c '.[]')
  fi

  # Default mappings for common labels
  [[ -z "${restore_map[config]}" ]] && restore_map["config"]="${HOME}/.clawdbot"
  [[ -z "${restore_map[workspace]}" ]] && restore_map["workspace"]="${HOME}/clawd"
  [[ -z "${restore_map[prod]}" ]] && restore_map["prod"]="${HOME}/.clawdbot/skills"
  [[ -z "${restore_map[dev]}" ]] && restore_map["dev"]="${HOME}/clawd/skills"
  [[ -z "${restore_map[default]}" ]] && restore_map["default"]="${HOME}/.clawdbot/skills"

  # Show restore plan
  echo ""
  log_info "Restore plan:"
  for label in "${labels_found[@]}"; do
    local target="${restore_map[$label]:-unknown}"
    if [[ -n "$restore_label" ]] && [[ "$label" != "$restore_label" ]]; then
      echo "  ○ $label → $target (skipped)"
    else
      echo "  → $label → $target"
    fi
  done
  echo ""

  # Confirm
  if [[ "$force_restore" != "--force" ]]; then
    log_warning "This will overwrite the above directories!"
    read -p "Are you sure? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
      log_info "Restore cancelled"
      return 0
    fi
  fi

  # Execute restore
  local restored_count=0
  for label in "${labels_found[@]}"; do
    # Skip if specific label requested
    if [[ -n "$restore_label" ]] && [[ "$label" != "$restore_label" ]]; then
      continue
    fi

    local target="${restore_map[$label]}"
    if [[ -z "$target" ]] || [[ "$target" == "unknown" ]]; then
      log_warning "Unknown label '$label', skipping"
      continue
    fi

    log_info "Restoring $label → $target"

    # Ensure target parent exists
    mkdir -p "$(dirname "$target")"

    # Restore with rsync
    if rsync -a --delete "$tmp_dir/$label/" "$target/" 2>/dev/null; then
      log_success "Restored $label"
      restored_count=$((restored_count + 1))
    else
      log_error "Failed to restore $label"
    fi
  done

  if [[ $restored_count -eq 0 ]]; then
    log_error "No labels were restored"
    return 1
  fi

  return 0
}

# Cleanup restore temp files
cleanup_restore() {
  local tmp_dir="$1"
  local decrypted_path="$2"
  local should_cleanup="$3"

  rm -rf "$tmp_dir"
  if [[ "$should_cleanup" == true ]] && [[ -n "$decrypted_path" ]]; then
    rm -f "$decrypted_path"
  fi
}

# Compare two backups
diff_backups() {
  local backup1="$1"
  local backup2="$2"

  if [[ -z "$backup1" ]] || [[ -z "$backup2" ]]; then
    log_error "Please provide two backup IDs to compare."
    list_backups
    return 1
  fi

  local backup1_path="${BACKUP_DIR}/${backup1}"
  local backup2_path="${BACKUP_DIR}/${backup2}"

  if [[ ! -f "$backup1_path" ]]; then
    log_error "Backup not found: $backup1_path"
    return 1
  fi
  if [[ ! -f "$backup2_path" ]]; then
    log_error "Backup not found: $backup2_path"
    return 1
  fi

  local tmp_dir1=$(mktemp -d)
  local tmp_dir2=$(mktemp -d)

  log_info "Extracting backups for comparison..."

  if ! tar -xzf "$backup1_path" -C "$tmp_dir1" 2>/dev/null; then
    log_error "Failed to extract $backup1"
    rm -rf "$tmp_dir1" "$tmp_dir2"
    return 1
  fi

  if ! tar -xzf "$backup2_path" -C "$tmp_dir2" 2>/dev/null; then
    log_error "Failed to extract $backup2"
    rm -rf "$tmp_dir1" "$tmp_dir2"
    return 1
  fi

  log_info "Comparing backups..."
  diff -r -u "$tmp_dir1" "$tmp_dir2" || true

  rm -rf "$tmp_dir1" "$tmp_dir2"
  log_info "Comparison complete."
  return 0
}
```

### bin/lib/update.sh

```shell
#!/usr/bin/env bash
# Update Plus - Update functions
# Version: 4.0.3
# For OpenClaw

# Global tracking
BOT_UPDATED=false
SKILLS_UPDATED=0
OPENCLAW_UPDATE_AVAILABLE=false
SKILLS_UPDATE_AVAILABLE=false

# Quick check if any updates are available (before backup)
has_updates_available() {
  log_info "Checking for available updates..."

  OPENCLAW_UPDATE_AVAILABLE=false
  SKILLS_UPDATE_AVAILABLE=false

  # Check OpenClaw version
  if command_exists openclaw; then
    local current_version=$(openclaw --version 2>/dev/null | grep -oE '[0-9]+\.[0-9]+\.[0-9]+(-[0-9]+)?' | head -1 || echo "unknown")
    local latest_version="unknown"

    if command_exists npm; then
      latest_version=$(npm view openclaw version 2>/dev/null || echo "unknown")
    elif command_exists pnpm; then
      latest_version=$(pnpm view openclaw version 2>/dev/null || echo "unknown")
    fi

    if [[ "$latest_version" != "unknown" ]] && [[ "$current_version" != "$latest_version" ]]; then
      log_info "OpenClaw update available: $current_version → $latest_version"
      OPENCLAW_UPDATE_AVAILABLE=true
    else
      log_info "OpenClaw is up to date ($current_version)"
    fi
  fi

  # Check skills for updates
  local skills_dirs_json=$(get_skills_dirs)

  while IFS= read -r dir_config; do
    local dir_path=$(echo "$dir_config" | jq -r '.path')
    dir_path=$(expand_path "$dir_path")
    local dir_update=$(echo "$dir_config" | jq -r '.update')

    [[ "$dir_update" != "true" ]] && continue
    [[ ! -d "$dir_path" ]] && continue

    for skill_dir in "$dir_path"/*/; do
      [[ -d "$skill_dir/.git" ]] || continue

      local skill_name=$(basename "$skill_dir")
      is_excluded "$skill_name" && continue

      cd "$skill_dir"
      git fetch --quiet 2>/dev/null || continue

      local behind=$(git rev-list --count HEAD..@{u} 2>/dev/null || echo "0")
      if [[ "$behind" -gt 0 ]]; then
        log_info "Skill update available: $skill_name ($behind commits behind)"
        SKILLS_UPDATE_AVAILABLE=true
      fi
    done
  done < <(echo "$skills_dirs_json" | jq -c '.[]')

  # Return true if any updates available
  if [[ "$OPENCLAW_UPDATE_AVAILABLE" == true ]] || [[ "$SKILLS_UPDATE_AVAILABLE" == true ]]; then
    return 0
  else
    return 1
  fi
}

# Fix pnpm launcher script bug (pnpm doesn't update the launcher after upgrade)
fix_pnpm_launcher() {
  local bot_bin=$(which openclaw 2>/dev/null)

  if [[ -z "$bot_bin" ]]; then
    return 0
  fi

  # Check if openclaw works
  if openclaw --version &>/dev/null; then
    return 0  # Works fine, no fix needed
  fi

  log_warning "Detected pnpm launcher bug, fixing..."

  # Find the pnpm global directory
  local pnpm_global_dir=$(dirname "$bot_bin")/global/5/.pnpm

  if [[ ! -d "$pnpm_global_dir" ]]; then
    log_warning "Could not find pnpm global directory"
    return 1
  fi

  # Find the latest openclaw version directory
  local latest_bot_dir=$(ls -d "$pnpm_global_dir"/openclaw@* 2>/dev/null | sort -V | tail -1)

  if [[ -z "$latest_bot_dir" ]]; then
    log_warning "Could not find openclaw installation"
    return 1
  fi

  local latest_bot_name=$(basename "$latest_bot_dir")

  # Extract the old version from the launcher script
  local old_version=$(grep -oE 'openclaw@[^/]+' "$bot_bin" | head -1)

  if [[ -z "$old_version" ]] || [[ "$old_version" == "$latest_bot_name" ]]; then
    return 0  # Already correct or can't determine
  fi

  # Fix the launcher script
  log_info "Updating launcher: $old_version → $latest_bot_name"
  sed -i '' "s|$old_version|$latest_bot_name|g" "$bot_bin" 2>/dev/null

  # Verify fix worked
  if openclaw --version &>/dev/null; then
    log_success "pnpm launcher fixed"
    log_to_file "Fixed pnpm launcher: $old_version -> $latest_bot_name"
  else
    log_warning "Could not fix pnpm launcher automatically"
  fi

  return 0
}

# Detect package manager used to install openclaw
detect_package_manager() {
  local bot_path=$(which openclaw 2>/dev/null)

  if [[ "$bot_path" == *"pnpm"* ]]; then
    echo "pnpm"
  elif [[ "$bot_path" == *"yarn"* ]]; then
    echo "yarn"
  elif [[ "$bot_path" == *"bun"* ]]; then
    echo "bun"
  elif command_exists pnpm && pnpm list -g openclaw 2>/dev/null | grep -q openclaw; then
    echo "pnpm"
  elif command_exists yarn && yarn global list 2>/dev/null | grep -q openclaw; then
    echo "yarn"
  elif command_exists bun && bun pm ls -g 2>/dev/null | grep -q openclaw; then
    echo "bun"
  elif command_exists npm; then
    echo "npm"
  else
    echo "unknown"
  fi
}

# Update OpenClaw
update_bot() {
  if [[ "$DRY_RUN" == true ]]; then
    log_dry_run "Would update openclaw"
    return 0
  fi

  log_info "Updating OpenClaw..."

  if ! command_exists openclaw; then
    log_error "openclaw command not found"
    return 1
  fi

  local current_version
  current_version=$(openclaw --version 2>&1 | grep -oE '[0-9]+\.[0-9]+\.[0-9]+(-[0-9]+)?' | head -1 || echo "unknown")
  log_info "Current version: $current_version"
  log_to_file "OpenClaw current version: $current_version"

  # Detect package manager
  local pkg_manager=$(detect_package_manager)
  log_info "Package manager: $pkg_manager"

  # Run appropriate update command
  local update_success=false
  case "$pkg_manager" in
    pnpm)
      log_info "Running: pnpm add -g openclaw@latest"
      if pnpm add -g openclaw@latest 2>&1; then
        update_success=true
      fi
      ;;
    npm)
      log_info "Running: npm install -g openclaw@latest"
      if npm install -g openclaw@latest 2>&1; then
        update_success=true
      fi
      ;;
    yarn)
      log_info "Running: yarn global add openclaw@latest"
      if yarn global add openclaw@latest 2>&1; then
        update_success=true
      fi
      ;;
    bun)
      log_info "Running: bun add -g openclaw@latest"
      if bun add -g openclaw@latest 2>&1; then
        update_success=true
      fi
      ;;
    *)
      log_warning "Unknown package manager, trying openclaw update..."
      if openclaw update 2>&1; then
        update_success=true
      fi
      ;;
  esac

  if [[ "$update_success" != true ]]; then
    log_error "OpenClaw update failed"
    log_to_file "ERROR: OpenClaw update failed"
    return 1
  fi

  # Fix pnpm launcher script if needed
  if [[ "$pkg_manager" == "pnpm" ]]; then
    fix_pnpm_launcher
  fi

  # Check new version
  local new_version
  new_version=$(openclaw --version 2>&1 | grep -oE '[0-9]+\.[0-9]+\.[0-9]+(-[0-9]+)?' | head -1 || echo "unknown")

  if [[ "$current_version" != "$new_version" ]]; then
    log_success "OpenClaw updated: $current_version → $new_version"
    log_to_file "OpenClaw updated: $current_version -> $new_version"
    BOT_UPDATED=true
  else
    log_info "OpenClaw is already up to date ($current_version)"
  fi

  return 0
}

# Update all skills
update_skills() {
  if [[ "$DRY_RUN" == true ]]; then
    log_dry_run "Would update skills"
    log_info "Checking for skill updates..."
    update_git_skills
    return 0
  fi

  log_info "Updating all skills..."
  log_to_file "Starting skills update"

  # Always run git skill update
  update_git_skills
}

# Update skills via git pull
update_git_skills() {
  local skills_dirs_json=$(get_skills_dirs)

  while IFS= read -r dir_config; do
    local dir_path=$(echo "$dir_config" | jq -r '.path')
    dir_path=$(expand_path "$dir_path")
    local dir_label=$(echo "$dir_config" | jq -r '.label')
    local dir_update=$(echo "$dir_config" | jq -r '.update')

    if [[ "$dir_update" != "true" ]]; then
      log_info "Skipping $dir_label (update disabled)"
      continue
    fi

    if [[ ! -d "$dir_path" ]]; then
      log_warning "Skills directory not found: $dir_path ($dir_label)"
      continue
    fi

    log_info "Checking skills in: $dir_path ($dir_label)"

    for skill_dir in "$dir_path"/*/; do
      [[ -d "$skill_dir/.git" ]] || continue

      update_single_skill "$skill_dir" "$dir_label"
    done
  done < <(echo "$skills_dirs_json" | jq -c '.[]')
}

# Update a single skill via git
update_single_skill() {
  local skill_dir="$1"
  local source_label="$2"
  local skill_name=$(basename "$skill_dir")

  cd "$skill_dir" || return 1

  # Check if excluded
  if is_excluded "$skill_name"; then
    log_info "Skipping excluded skill: $skill_name"
    return 0
  fi

  # Check for local changes
  if [[ -n "$(git status --porcelain 2>/dev/null)" ]]; then
    log_warning "$skill_name has local changes, skipping"
    return 0
  fi

  if [[ "$DRY_RUN" == true ]]; then
    # Check if updates available
    git fetch --quiet 2>/dev/null
    local behind=$(git rev-list --count HEAD..@{u} 2>/dev/null || echo "0")
    if [[ "$behind" -gt 0 ]]; then
      log_dry_run "Would update $skill_name ($behind commits behind)"
    fi
    return 0
  fi

  log_info "Updating: $skill_name"
  local current_commit=$(git rev-parse --short HEAD)

  if ! git pull --quiet 2>/dev/null; then
    log_error "$skill_name update failed, rolling back..."
    git reset --hard --quiet "$current_commit"
    return 1
  fi

  local new_commit=$(git rev-parse --short HEAD)
  if [[ "$current_commit" != "$new_commit" ]]; then
    log_success "$skill_name updated ($current_commit → $new_commit)"
    log_to_file "Updated $skill_name: $current_commit -> $new_commit"
    SKILLS_UPDATED=$((SKILLS_UPDATED + 1))
  else
    log_info "$skill_name already up to date"
  fi

  return 0
}

# Check for available updates (without applying)
check_updates() {
  local updates_available=0

  log_info "Checking for updates..."
  echo ""

  # Check OpenClaw version
  if command_exists openclaw; then
    local current_version=$(openclaw --version 2>/dev/null | head -1 || echo "unknown")
    local latest_version="unknown"

    # Try to get latest version
    if command_exists npm; then
      latest_version=$(npm view openclaw version 2>/dev/null || echo "unknown")
    elif command_exists pnpm; then
      latest_version=$(pnpm view openclaw version 2>/dev/null || echo "unknown")
    fi

    echo -e "  ${BLUE}OpenClaw${NC}"
    echo "    Installed: $current_version"

    if [[ "$latest_version" != "unknown" ]]; then
      echo "    Latest:    $latest_version"
      if [[ "$current_version" != "$latest_version" ]]; then
        echo -e "    ${YELLOW}→ Update available${NC}"
        updates_available=1
      else
        echo -e "    ${GREEN}✓ Up to date${NC}"
      fi
    else
      echo -e "    Latest:    ${YELLOW}Unable to check${NC}"
    fi
    echo ""
  fi

  # Check skills
  local skills_dirs_json=$(get_skills_dirs)
  local skills_with_updates=0
  local skills_checked=0

  echo -e "  ${BLUE}Skills${NC}"

  while IFS= read -r dir_config; do
    local dir_path=$(echo "$dir_config" | jq -r '.path')
    dir_path=$(expand_path "$dir_path")
    local dir_label=$(echo "$dir_config" | jq -r '.label')
    local dir_update=$(echo "$dir_config" | jq -r '.update')

    [[ "$dir_update" != "true" ]] && continue
    [[ ! -d "$dir_path" ]] && continue

    for skill_dir in "$dir_path"/*/; do
      [[ -d "$skill_dir/.git" ]] || continue

      local skill_name=$(basename "$skill_dir")

      if is_excluded "$skill_name"; then
        echo -e "    ${BLUE}○${NC} $skill_name (excluded)"
        continue
      fi

      skills_checked=$((skills_checked + 1))
      cd "$skill_dir"

      # Fetch to check for updates
      git fetch --quiet 2>/dev/null || continue

      local behind=$(git rev-list --count HEAD..@{u} 2>/dev/null || echo "0")
      if [[ "$behind" -gt 0 ]]; then
        echo -e "    ${YELLOW}↓${NC} $skill_name ($behind commits behind)"
        skills_with_updates=$((skills_with_updates + 1))
        updates_available=1
      fi
    done
  done < <(echo "$skills_dirs_json" | jq -c '.[]')

  if [[ $skills_checked -eq 0 ]]; then
    echo -e "    ${YELLOW}No Git-based skills found${NC}"
  elif [[ $skills_with_updates -eq 0 ]]; then
    echo -e "    ${GREEN}✓ All $skills_checked skills up to date${NC}"
  else
    echo -e "    ${YELLOW}$skills_with_updates of $skills_checked skills have updates${NC}"
  fi

  echo ""

  if [[ $updates_available -eq 1 ]]; then
    log_info "Run 'update-plus update' to apply updates"
  else
    log_success "Everything is up to date!"
  fi

  return 0
}
```

### bin/lib/utils.sh

```shell
#!/usr/bin/env bash
# Update Plus - Utility functions
# Version: 4.0.3
# For OpenClaw

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Global state
DRY_RUN="${DRY_RUN:-false}"
FORCE_UPDATE="${FORCE_UPDATE:-false}"

# Logging functions (all to stderr so they don't pollute function return values)
log_info() {
  echo -e "${BLUE}ℹ${NC} $1" >&2
}

log_success() {
  echo -e "${GREEN}✓${NC} $1" >&2
}

log_warning() {
  echo -e "${YELLOW}⚠${NC} $1" >&2
}

log_error() {
  echo -e "${RED}✗${NC} $1" >&2
  log_to_file "ERROR: $1"
}

log_to_file() {
  local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
  echo "[$timestamp] $1" >> "$LOG_FILE" 2>/dev/null || true
}

log_dry_run() {
  if [[ "$DRY_RUN" == true ]]; then
    echo -e "${YELLOW}[DRY-RUN]${NC} $1" >&2
  fi
}

# Path expansion helper
expand_path() {
  local path="$1"
  echo "$path" | sed "s|\${HOME}|$HOME|g" | sed "s|~|$HOME|g"
}

# Check if a command exists
command_exists() {
  command -v "$1" &>/dev/null
}

# Check available disk space (in MB)
get_available_disk_space() {
  local path="${1:-$BACKUP_DIR}"
  local os="$(uname)"

  if [[ "$os" == "Darwin" ]]; then
    df -m "$path" 2>/dev/null | awk 'NR==2 {print $4}'
  else
    df -BM --output=avail "$path" 2>/dev/null | tail -n 1 | sed 's/M//'
  fi
}

# Check disk space with minimum requirement
check_disk_space() {
  local required_mb="${1:-500}"
  local check_enabled="${CHECK_DISK:-true}"

  if [[ "$check_enabled" != true ]]; then
    return 0
  fi

  local available_mb=$(get_available_disk_space)
  available_mb=${available_mb:-0}

  if [[ $available_mb -lt $required_mb ]]; then
    log_error "Insufficient disk space: ${available_mb}MB available, ${required_mb}MB required"
    return 1
  fi

  log_info "Disk space check: ${available_mb}MB available (OK)"
  return 0
}

# Check internet connection with retry
# Uses curl instead of ping (more reliable, works through firewalls)
check_connection() {
  local max_retries="${CONNECTION_RETRIES:-3}"
  local retry_delay="${CONNECTION_RETRY_DELAY:-60}"  # seconds
  local attempt=1

  log_info "Checking internet connection..."

  while [[ $attempt -le $max_retries ]]; do
    # Try curl first (more reliable), fallback to ping
    if curl -s --connect-timeout 5 --max-time 10 https://github.com -o /dev/null 2>/dev/null || \
       curl -s --connect-timeout 5 --max-time 10 https://google.com -o /dev/null 2>/dev/null; then
      log_success "Internet connection is available."
      return 0
    fi

    if [[ $attempt -lt $max_retries ]]; then
      log_warning "No internet connection (attempt $attempt/$max_retries). Retrying in ${retry_delay}s..."
      log_to_file "Connection attempt $attempt failed, waiting ${retry_delay}s"
      sleep "$retry_delay"
    fi

    attempt=$((attempt + 1))
  done

  log_error "No internet connection after $max_retries attempts."
  return 1
}

# Check if skill is in excluded list
is_excluded() {
  local skill_name="$1"
  local excluded_json="${EXCLUDED_SKILLS:-[]}"

  if [[ -z "$excluded_json" ]] || [[ "$excluded_json" == "null" ]] || [[ "$excluded_json" == "[]" ]]; then
    return 1
  fi

  # Parse excluded list
  local excluded_list_str="${excluded_json#[\([]}"
  excluded_list_str="${excluded_list_str%[\])]}"

  IFS=',' read -ra excluded_list <<< "$excluded_list_str"

  for excluded in "${excluded_list[@]}"; do
    excluded="${excluded//\'}"
    excluded="${excluded//\"/}"
    excluded="${excluded// /}"

    if [[ -n "$excluded" ]] && [[ "$skill_name" == "$excluded" ]]; then
      return 0
    fi
  done

  return 1
}

# Detect workspace automatically
detect_workspace() {
  log_info "Detecting workspace..."

  local possible_workspaces=(
    "${HOME}/.openclaw/workspace"
    "${HOME}/clawd"
    "$(pwd)"
  )

  for ws in "${possible_workspaces[@]}"; do
    if [[ -d "$ws" ]]; then
      WORKSPACE="$ws"
      log_success "Workspace found: $WORKSPACE"
      return 0
    fi
  done

  log_warning "Could not detect workspace automatically, using: $WORKSPACE"
  return 0
}
```

### update-plus.example.json

```json
{
  "workspace": "~/clawd",
  "backup_dir": "~/.openclaw/backups",
  "backup_before_update": true,
  "backup_count": 5,
  "excluded_skills": [],
  "backup_paths": [
    {
      "path": "~/.openclaw",
      "label": "config",
      "description": "System config, credentials, logs",
      "exclude": ["backups", "logs", "media", "*.lock"]
    },
    {
      "path": "~/clawd",
      "label": "workspace",
      "description": "Working directory, projects, dev skills",
      "exclude": ["node_modules", ".venv", "__pycache__", ".git"]
    }
  ],
  "skills_dirs": [
    {"path": "~/.openclaw/skills", "label": "prod", "update": true},
    {"path": "~/clawd/skills", "label": "dev", "update": false}
  ],
  "remote_storage": {
    "enabled": false,
    "rclone_remote": "gdrive:",
    "path": "openclaw-backups"
  },
  "encryption": {
    "enabled": false,
    "gpg_recipient": "your-email@example.com"
  },
  "notifications": {
    "enabled": false,
    "target": "+1234567890",
    "on_success": true,
    "on_error": true
  },
  "connection_retries": 3,
  "connection_retry_delay": 60
}
```

