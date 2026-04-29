---
name: cron-backup
description: Set up scheduled automated backups with version tracking and cleanup. Use when users need to (1) Schedule periodic backups of directories or files, (2) Monitor version changes and backup on updates, (3) Automatically clean up old backups to save space, (4) Create backup strategies for configuration files, code repositories, or user data.
---

# Cron Backup

Automated backup scheduling with version detection and intelligent cleanup.

## Quick Start

### One-Time Backup
```bash
# Backup a directory with timestamp
./scripts/backup.sh /path/to/source /path/to/backup/dir

# Backup with custom name
./scripts/backup.sh /path/to/source /path/to/backup/dir my-backup
```

### Schedule Daily Backup
```bash
# Set up daily backup at 2 AM
./scripts/setup-cron.sh daily /path/to/source /path/to/backup/dir "0 2 * * *"
```

### Version-Aware Backup
```bash
# Backup only when version changes
./scripts/backup-versioned.sh /path/to/source /path/to/version/file /path/to/backup/dir
```

### Cleanup Old Backups
```bash
# Keep only last 7 days of backups
./scripts/cleanup.sh /path/to/backup/dir 7
```

## Core Capabilities

### 1. Directory Backup
- Creates timestamped tar.gz archives
- Preserves file permissions and structure
- Excludes common temp files (node_modules, .git, etc.)

### 2. Version-Triggered Backup
- Monitors version file or command output
- Backs up only when version changes
- Useful for software updates

### 3. Scheduled Execution
- Integrates with system cron
- Supports custom schedules
- Logs execution results

### 4. Automatic Cleanup
- Deletes backups older than N days
- Keeps minimum number of backups
- Prevents disk space exhaustion

## Scripts

All scripts are in `scripts/` directory:

- `backup.sh` - Single backup execution
- `backup-versioned.sh` - Version-triggered backup
- `setup-cron.sh` - Cron job setup
- `cleanup.sh` - Old backup cleanup
- `list-backups.sh` - List available backups

## Backup Naming Convention

Backups follow the pattern: `{name}_YYYYMMDD_HHMMSS.tar.gz`

Examples:
- `openclabak_20260204_101500.tar.gz`
- `myapp_20260204_000000.tar.gz`

## Workflow

### Setting Up Automated Backups

1. **Decide backup strategy**
   - What to backup (source directory)
   - Where to store (backup directory)
   - How often (schedule)
   - Retention policy (cleanup days)

2. **Run initial backup**
   ```bash
   ./scripts/backup.sh /source /backup
   ```

3. **Set up schedule**
   ```bash
   ./scripts/setup-cron.sh daily /source /backup "0 2 * * *"
   ```

4. **Configure cleanup**
   ```bash
   ./scripts/setup-cron.sh cleanup /backup "" "0 3 * * *" 7
   ```

### Version-Aware Backup Workflow

For software that changes version (like OpenClaw):

1. **Identify version source**
   - Command: `openclaw --version`
   - File: `/path/to/version.txt`

2. **Set up versioned backup**
   ```bash
   ./scripts/backup-versioned.sh /app /app/version.txt /backups/app
   ```

3. **Schedule version check**
   ```bash
   ./scripts/setup-cron.sh versioned /app /backups/app "0 */6 * * *"
   ```

## Common Patterns

### Pattern 1: Daily User Data Backup
```bash
# Backup workspace daily, keep 30 days
./scripts/setup-cron.sh daily /home/user/workspace /backups/workspace "0 2 * * *"
./scripts/setup-cron.sh cleanup /backups/workspace "" "0 3 * * *" 30
```

### Pattern 2: Version-Aware Application Backup
```bash
# Backup when application updates
./scripts/setup-cron.sh versioned /opt/myapp /backups/myapp "0 */6 * * *"
./scripts/setup-cron.sh cleanup /backups/myapp "" "0 4 * * 0" 10
```

### Pattern 3: Multi-Directory Backup
```bash
# Backup multiple directories
./scripts/backup.sh /home/user/.config /backups/config
./scripts/backup.sh /home/user/projects /backups/projects
```

## Cron Schedule Format

Standard cron format: `minute hour day month weekday`

Common schedules:
- Daily at 2 AM: `0 2 * * *`
- Every 6 hours: `0 */6 * * *`
- Weekly on Sunday: `0 0 * * 0`
- Every 30 minutes: `*/30 * * * *`

## Cleanup Policies

- **Time-based**: Keep backups for N days
- **Count-based**: Keep last N backups
- **Combined**: Default keeps 7 days minimum, but at least 3 backups

## Troubleshooting

- **Permission denied**: Ensure scripts are executable (`chmod +x scripts/*.sh`)
- **Cron not running**: Check cron service status (`systemctl status cron`)
- **Disk full**: Run cleanup manually or reduce retention period
- **Backup fails**: Check source directory exists and is readable

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zfanmy",
  "slug": "cron-backup",
  "displayName": "Cron Backup",
  "latest": {
    "version": "0.3.2",
    "publishedAt": 1771428967657,
    "commit": "https://github.com/openclaw/skills/commit/5d588ade09567166acc60418db5eb9230a4141cb"
  },
  "history": [
    {
      "version": "0.3.1",
      "publishedAt": 1771301231312,
      "commit": "https://github.com/openclaw/skills/commit/01d0478559d6fb1ad15bbe20027416598dd8d0f3"
    },
    {
      "version": "0.3.0",
      "publishedAt": 1770486789687,
      "commit": "https://github.com/openclaw/skills/commit/02ba18c3d14a03acdf31001fa6fa0d9946d3fe65"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1770180483480,
      "commit": "https://github.com/clawdbot/skills/commit/5ee9467fd3e8336b7b20e404bd9d10a5ff42badf"
    }
  ]
}
```

### scripts/backup-versioned.sh

```shell
#!/bin/bash
# backup-versioned.sh - Backup only when version changes
# Usage: ./backup-versioned.sh <source_dir> <version_file_or_cmd> <backup_dir> [name]

set -e

SOURCE_DIR="${1:-}"
VERSION_SOURCE="${2:-}"
BACKUP_DIR="${3:-}"
BACKUP_NAME="${4:-$(basename "$SOURCE_DIR")}"

# Validate arguments
if [ -z "$SOURCE_DIR" ] || [ -z "$VERSION_SOURCE" ] || [ -z "$BACKUP_DIR" ]; then
    echo "Usage: $0 <source_dir> <version_file_or_cmd> <backup_dir> [name]"
    echo "Example: $0 /opt/app /opt/app/version.txt /backups/app"
    echo "Example: $0 /opt/app 'myapp --version' /backups/app"
    exit 1
fi

# Create backup directory and version tracking
mkdir -p "$BACKUP_DIR"
VERSION_RECORD="$BACKUP_DIR/.version_record"

# Get current version
if [ -f "$VERSION_SOURCE" ]; then
    # Version from file
    CURRENT_VERSION=$(cat "$VERSION_SOURCE" 2>/dev/null || echo "unknown")
elif command -v "$VERSION_SOURCE" &> /dev/null; then
    # Version from command
    CURRENT_VERSION=$($VERSION_SOURCE 2>/dev/null || echo "unknown")
else
    # Try as command string
    CURRENT_VERSION=$(eval "$VERSION_SOURCE" 2>/dev/null || echo "unknown")
fi

# Get last backed up version
if [ -f "$VERSION_RECORD" ]; then
    LAST_VERSION=$(cat "$VERSION_RECORD")
else
    LAST_VERSION=""
fi

# Compare versions
if [ "$CURRENT_VERSION" = "$LAST_VERSION" ]; then
    echo "Version unchanged ($CURRENT_VERSION), skipping backup"
    exit 0
fi

echo "Version changed: $LAST_VERSION -> $CURRENT_VERSION"
echo "Creating backup..."

# Run backup
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
"$SCRIPT_DIR/backup.sh" "$SOURCE_DIR" "$BACKUP_DIR" "$BACKUP_NAME"

# Update version record
echo "$CURRENT_VERSION" > "$VERSION_RECORD"
echo "✓ Version record updated"
```

### scripts/backup.sh

```shell
#!/bin/bash
# backup.sh - Create timestamped backup of a directory
# Usage: ./backup.sh <source_dir> <backup_dir> [name]

set -e

SOURCE_DIR="${1:-}"
BACKUP_DIR="${2:-}"
BACKUP_NAME="${3:-backup}"

# Validate arguments
if [ -z "$SOURCE_DIR" ] || [ -z "$BACKUP_DIR" ]; then
    echo "Usage: $0 <source_dir> <backup_dir> [name]"
    echo "Example: $0 /home/user/data /backups/data mydata"
    exit 1
fi

# Validate source exists
if [ ! -d "$SOURCE_DIR" ]; then
    echo "Error: Source directory does not exist: $SOURCE_DIR"
    exit 1
fi

# Create backup directory if needed
mkdir -p "$BACKUP_DIR"

# Generate timestamp
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_FILE="${BACKUP_DIR}/${BACKUP_NAME}_${TIMESTAMP}.tar.gz"

echo "Creating backup..."
echo "  Source: $SOURCE_DIR"
echo "  Destination: $BACKUP_FILE"

# Create backup with exclusions
tar -czf "$BACKUP_FILE" \
    --exclude='node_modules' \
    --exclude='.git' \
    --exclude='*.log' \
    --exclude='.tmp' \
    --exclude='temp' \
    --exclude='*.tmp' \
    -C "$(dirname "$SOURCE_DIR")" \
    "$(basename "$SOURCE_DIR")"

# Verify backup
if [ -f "$BACKUP_FILE" ]; then
    SIZE=$(du -h "$BACKUP_FILE" | cut -f1)
    echo "✓ Backup completed successfully"
    echo "  File: $BACKUP_FILE"
    echo "  Size: $SIZE"
else
    echo "✗ Backup failed"
    exit 1
fi
```

### scripts/cleanup.sh

```shell
#!/bin/bash
# cleanup.sh - Remove old backups
# Usage: ./cleanup.sh <backup_dir> [retention_days] [min_backups]

set -e

BACKUP_DIR="${1:-}"
RETENTION_DAYS="${2:-7}"
MIN_BACKUPS="${3:-3}"

# Validate arguments
if [ -z "$BACKUP_DIR" ]; then
    echo "Usage: $0 <backup_dir> [retention_days] [min_backups]"
    echo "Example: $0 /backups/data 7 3"
    echo "  (keeps backups for 7 days, minimum 3 backups)"
    exit 1
fi

if [ ! -d "$BACKUP_DIR" ]; then
    echo "Error: Backup directory does not exist: $BACKUP_DIR"
    exit 1
fi

echo "Cleaning up old backups..."
echo "  Directory: $BACKUP_DIR"
echo "  Retention: $RETENTION_DAYS days"
echo "  Minimum backups to keep: $MIN_BACKUPS"

# Count current backups
CURRENT_COUNT=$(find "$BACKUP_DIR" -name "*.tar.gz" -type f | wc -l)
echo "  Current backups: $CURRENT_COUNT"

if [ "$CURRENT_COUNT" -le "$MIN_BACKUPS" ]; then
    echo "✓ Backup count ($CURRENT_COUNT) at or below minimum ($MIN_BACKUPS), skipping cleanup"
    exit 0
fi

# Find and remove old backups
DELETED_COUNT=0
while IFS= read -r file; do
    if [ -n "$file" ]; then
        echo "  Deleting: $(basename "$file")"
        rm -f "$file"
        DELETED_COUNT=$((DELETED_COUNT + 1))
        
        # Check minimum count
        REMAINING=$((CURRENT_COUNT - DELETED_COUNT))
        if [ "$REMAINING" -le "$MIN_BACKUPS" ]; then
            echo "  Reached minimum backup count, stopping cleanup"
            break
        fi
    fi
done < <(find "$BACKUP_DIR" -name "*.tar.gz" -type f -mtime +$RETENTION_DAYS 2>/dev/null | sort)

if [ "$DELETED_COUNT" -eq 0 ]; then
    echo "✓ No old backups to delete"
else
    echo "✓ Deleted $DELETED_COUNT old backup(s)"
fi

# Show remaining backups
REMAINING=$(find "$BACKUP_DIR" -name "*.tar.gz" -type f | wc -l)
echo "  Remaining backups: $REMAINING"
```

### scripts/list-backups.sh

```shell
#!/bin/bash
# list-backups.sh - List available backups
# Usage: ./list-backups.sh <backup_dir>

BACKUP_DIR="${1:-}"

if [ -z "$BACKUP_DIR" ]; then
    echo "Usage: $0 <backup_dir>"
    exit 1
fi

if [ ! -d "$BACKUP_DIR" ]; then
    echo "Error: Directory does not exist: $BACKUP_DIR"
    exit 1
fi

echo "Available backups in: $BACKUP_DIR"
echo ""

# List backups with details
if command -v ls &> /dev/null; then
    ls -lh "$BACKUP_DIR"/*.tar.gz 2>/dev/null | awk '{printf "  %-20s %8s %s %s\n", $9, $5, $6, $7}' | sed 's/.*\///'
fi

# Summary
echo ""
COUNT=$(find "$BACKUP_DIR" -name "*.tar.gz" -type f 2>/dev/null | wc -l)
TOTAL_SIZE=$(du -sh "$BACKUP_DIR" 2>/dev/null | cut -f1 || echo "unknown")
echo "Total: $COUNT backup(s), $TOTAL_SIZE"

# Show version record if exists
if [ -f "$BACKUP_DIR/.version_record" ]; then
    echo ""
    echo "Last backed up version: $(cat "$BACKUP_DIR/.version_record")"
fi

# Show recent log entries if exists
if [ -f "$BACKUP_DIR/.backup.log" ]; then
    echo ""
    echo "Recent backup activity (last 5 entries):"
    tail -n 5 "$BACKUP_DIR/.backup.log" 2>/dev/null | sed 's/^/  /'
fi
```

### scripts/setup-cron.sh

```shell
#!/bin/bash
# setup-cron.sh - Setup cron jobs for automated backups
# Usage: ./setup-cron.sh <type> <source_dir> <backup_dir> <schedule> [extra_args]
# Types: daily, versioned, cleanup

set -e

JOB_TYPE="${1:-}"
SOURCE_DIR="${2:-}"
BACKUP_DIR="${3:-}"
SCHEDULE="${4:-}"
EXTRA_ARGS="${5:-}"

# Validate arguments
if [ -z "$JOB_TYPE" ] || [ -z "$SCHEDULE" ]; then
    echo "Usage: $0 <type> <source_dir> <backup_dir> <schedule> [extra_args]"
    echo ""
    echo "Types:"
    echo "  daily     - Daily directory backup"
    echo "  versioned - Version-triggered backup"
    echo "  cleanup   - Cleanup old backups"
    echo ""
    echo "Schedule format: cron expression (e.g., '0 2 * * *' for daily at 2 AM)"
    echo ""
    echo "Examples:"
    echo "  $0 daily /home/data /backups/data '0 2 * * *'"
    echo "  $0 versioned /opt/app /backups/app '0 */6 * * *'"
    echo "  $0 cleanup /backups/data '' '0 3 * * *' 7"
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CRON_TAG="# cron-backup-$JOB_TYPE"

# Build command based on type
case "$JOB_TYPE" in
    daily)
        if [ -z "$SOURCE_DIR" ] || [ -z "$BACKUP_DIR" ]; then
            echo "Error: source_dir and backup_dir required for daily backups"
            exit 1
        fi
        BACKUP_NAME=$(basename "$SOURCE_DIR")
        CMD="$SCRIPT_DIR/backup.sh $SOURCE_DIR $BACKUP_DIR $BACKUP_NAME"
        ;;
    versioned)
        if [ -z "$SOURCE_DIR" ] || [ -z "$BACKUP_DIR" ]; then
            echo "Error: source_dir and backup_dir required for versioned backups"
            exit 1
        fi
        # For versioned, SOURCE_DIR is also the version source (command or directory)
        CMD="$SCRIPT_DIR/backup-versioned.sh $SOURCE_DIR $SOURCE_DIR $BACKUP_DIR"
        ;;
    cleanup)
        if [ -z "$SOURCE_DIR" ]; then
            echo "Error: backup_dir required for cleanup"
            exit 1
        fi
        RETENTION_DAYS="${EXTRA_ARGS:-7}"
        CMD="$SCRIPT_DIR/cleanup.sh $SOURCE_DIR $RETENTION_DAYS"
        ;;
    *)
        echo "Error: Unknown job type: $JOB_TYPE"
        exit 1
        ;;
esac

# Build cron entry
CRON_ENTRY="$SCHEDULE $CMD >> $BACKUP_DIR/.backup.log 2>&1 $CRON_TAG"

echo "Setting up cron job..."
echo "  Type: $JOB_TYPE"
echo "  Schedule: $SCHEDULE"
echo "  Command: $CMD"

# Check if job already exists
if crontab -l 2>/dev/null | grep -q "$CRON_TAG"; then
    echo "Warning: A cron job with tag $CRON_TAG already exists"
    echo "Remove it first with: crontab -e"
    exit 1
fi

# Add to crontab
(crontab -l 2>/dev/null || echo "") | grep -v "$CRON_TAG" | { cat; echo "$CRON_ENTRY"; } | crontab -

echo "✓ Cron job added successfully"
echo ""
echo "View all cron jobs: crontab -l"
echo "Remove this job: crontab -e (delete the line with $CRON_TAG)"
```

