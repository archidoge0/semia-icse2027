---
name: synology-backup
description: "Backup and restore OpenClaw workspace, configs, and agent data to a Synology NAS via SMB. Use when: backing up workspace files, restoring from a snapshot, checking backup status/health, or setting up automated backups. Supports Tailscale for secure remote VPS-to-NAS connectivity."
---

# Synology Backup

Backup OpenClaw data to a Synology NAS over SMB. Designed for secure, automated daily snapshots with configurable retention.

## Setup

### 1. Network Connectivity

For VPS-to-NAS backups, use [Tailscale](https://tailscale.com) for secure connectivity without exposing SMB to the internet:

1. Install Tailscale on the Synology (Package Center → search "Tailscale")
2. Install Tailscale on the VPS — see [Tailscale's official install guide](https://tailscale.com/download) for your platform
3. Join both to the same tailnet
4. Use the Synology's Tailscale IP in config

For local network setups, use the NAS local IP directly.

### 2. Synology Preparation

1. Create a dedicated user on the Synology (e.g., `openclaw-backup`) with minimal permissions
2. Create or choose a shared folder (e.g., `backups`)
3. Grant the user read/write access to **only** that folder

### 3. Credentials File

Create an SMB credentials file with restricted permissions — **never store credentials in config or scripts**:

```bash
# Create the file and set permissions (replace placeholders with your values)
touch ~/.openclaw/.smb-credentials
chmod 600 ~/.openclaw/.smb-credentials
# Edit the file and add two lines:
#   username=<your-synology-user>
#   password=<your-synology-password>
nano ~/.openclaw/.smb-credentials
```

### 4. Configuration

Create `~/.openclaw/synology-backup.json`:

```json
{
  "host": "100.x.x.x",
  "share": "backups/openclaw",
  "mountPoint": "/mnt/synology",
  "credentialsFile": "~/.openclaw/.smb-credentials",
  "smbVersion": "3.0",
  "backupPaths": [
    "~/.openclaw/workspace",
    "~/.openclaw/openclaw.json",
    "~/.openclaw/cron",
    "~/.openclaw/agents"
  ],
  "includeSubAgentWorkspaces": true,
  "retention": 7,
  "schedule": "0 3 * * *"
}
```

**Note on sensitive files:** The `.env` file (containing API keys) is **not** included in the default backup paths. If you want to back it up, add `"~/.openclaw/.env"` to `backupPaths` — but ensure your Synology share has restricted access and the dedicated user has minimal permissions.

| Field | Description | Default |
|-------|-------------|---------|
| `host` | Synology IP (Tailscale or local) | required |
| `share` | SMB share path | required |
| `mountPoint` | Local mount point | `/mnt/synology` |
| `credentialsFile` | Path to SMB credentials file | required |
| `smbVersion` | SMB protocol version | `3.0` |
| `backupPaths` | Paths to backup | workspace + config |
| `includeSubAgentWorkspaces` | Auto-include `workspace-*` dirs | `true` |
| `retention` | Days of snapshots to keep | `7` |
| `schedule` | Cron expression (host timezone) | `0 3 * * *` |

### 5. Install Dependencies

```bash
apt-get install -y cifs-utils rsync
```

### 6. Mount Setup

For persistent mounts across reboots, add to `/etc/fstab`:

```
//<host>/<share> /mnt/synology cifs credentials=<credentials-file>,vers=3.0,_netdev,nofail 0 0
```

## Usage

### Backup Now

```bash
scripts/backup.sh
```

Runs an incremental backup. First run copies everything; subsequent runs only sync changes.

### Restore a Snapshot

```bash
scripts/restore.sh [date]
```

Restores from a specific date's snapshot (e.g., `2026-02-20`). Without a date, lists available snapshots.

### Check Status

```bash
scripts/status.sh
```

Shows last backup time, snapshot count, total size, and mount health.

## What Gets Backed Up

- `~/.openclaw/workspace/` — memory, SOUL, AGENTS, skills, all workspace files
- `~/.openclaw/workspace-*/` — all sub-agent workspaces (if enabled)
- `~/.openclaw/openclaw.json` — main config
- `~/.openclaw/cron/` — cron job definitions
- `~/.openclaw/agents/` — agent configurations
- `~/.openclaw/.env` — **opt-in only** (contains API keys — add to backupPaths manually if desired)

## Snapshot Structure

```
backups/
├── 2026-02-20/
│   ├── manifest.json
│   ├── workspace/
│   ├── workspace-email/
│   ├── workspace-news/
│   ├── agents/
│   ├── cron/
│   └── openclaw.json
├── 2026-02-19/
└── ...
```

## Security Notes

- **Credentials**: Always use a dedicated credentials file with restricted permissions (`chmod 600`). Never inline secrets in config files, scripts, or fstab.
- **Network**: Use Tailscale or a VPN for remote backups. Never expose SMB (port 445) to the public internet.
- **Sensitive data**: The `.env` file contains API keys and is excluded from default backup paths. Only include it if your NAS share is properly secured with restricted user permissions.
- **NAS user**: Create a dedicated Synology user with access to only the backup share — not an admin account.
- **Retention**: Old snapshots are pruned by moving them to the Synology trash (if supported) or deleting them. Increase retention for critical environments.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pfrederiksen",
  "slug": "synology-backup",
  "displayName": "Synology Backup",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771548822989,
    "commit": "https://github.com/openclaw/skills/commit/84c45cf6e8de72b5d359c8ec533a3e2c9643c4b3"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771547851357,
      "commit": "https://github.com/openclaw/skills/commit/13dab45ba4bd680584b22d7339beaccac489fac6"
    }
  ]
}
```

### scripts/backup.sh

```shell
#!/bin/bash
# Synology Backup — Incremental daily snapshot via SMB
set -euo pipefail

CONFIG="${SYNOLOGY_BACKUP_CONFIG:-$HOME/.openclaw/synology-backup.json}"

if [[ ! -f "$CONFIG" ]]; then
    echo "Error: Config not found at $CONFIG"
    echo "Create it from the skill docs or set SYNOLOGY_BACKUP_CONFIG"
    exit 1
fi

# Parse config — all values quoted throughout
HOST="$(jq -r '.host' "$CONFIG")"
SHARE="$(jq -r '.share' "$CONFIG")"
MOUNT="$(jq -r '.mountPoint // "/mnt/synology"' "$CONFIG")"
CREDS="$(jq -r '.credentialsFile' "$CONFIG" | sed "s|^~|$HOME|")"
SMB_VER="$(jq -r '.smbVersion // "3.0"' "$CONFIG")"
RETENTION="$(jq -r '.retention // 7' "$CONFIG")"
INCLUDE_SUBAGENT="$(jq -r '.includeSubAgentWorkspaces // true' "$CONFIG")"

# --- Input validation ---
# Host: IP addresses and hostnames only
if [[ -z "$HOST" || "$HOST" == "null" ]]; then echo "Error: host is required in config"; exit 1; fi
if ! [[ "$HOST" =~ ^[a-zA-Z0-9._-]+$ ]]; then echo "Error: host contains invalid characters"; exit 1; fi

# Share: alphanumeric, slashes, hyphens, underscores, dots (standard SMB path)
if [[ -z "$SHARE" || "$SHARE" == "null" ]]; then echo "Error: share is required in config"; exit 1; fi
if ! [[ "$SHARE" =~ ^[a-zA-Z0-9/_.-]+$ ]]; then echo "Error: share contains invalid characters (allowed: alphanumeric / _ . -)"; exit 1; fi
if [[ "$SHARE" == *".."* ]]; then echo "Error: share must not contain path traversal (..)"; exit 1; fi

# Mount point: absolute path, no traversal
if [[ -z "$MOUNT" || "$MOUNT" == "null" ]]; then echo "Error: mountPoint is required"; exit 1; fi
if ! [[ "$MOUNT" =~ ^/[a-zA-Z0-9/_.-]+$ ]]; then echo "Error: mountPoint must be an absolute path with safe characters"; exit 1; fi
if [[ "$MOUNT" == *".."* ]]; then echo "Error: mountPoint must not contain path traversal (..)"; exit 1; fi

# Credentials file
if [[ -z "$CREDS" || "$CREDS" == "null" || ! -f "$CREDS" ]]; then echo "Error: credentialsFile not found: $CREDS"; exit 1; fi

# SMB version: digits and dots only
if ! [[ "$SMB_VER" =~ ^[0-9.]+$ ]]; then echo "Error: smbVersion contains invalid characters"; exit 1; fi

# Retention: positive integer only
if ! [[ "$RETENTION" =~ ^[0-9]+$ ]]; then echo "Error: retention must be a number"; exit 1; fi

# Include subagent: boolean only
if [[ "$INCLUDE_SUBAGENT" != "true" && "$INCLUDE_SUBAGENT" != "false" ]]; then
    echo "Error: includeSubAgentWorkspaces must be true or false"; exit 1
fi

# --- Validate all backup paths before starting ---
validate_path() {
    local p="$1"
    # Must not contain command substitution, semicolons, pipes, backticks, or traversal
    if [[ "$p" == *'$('* || "$p" == *'`'* || "$p" == *';'* || "$p" == *'|'* || "$p" == *'&'* || "$p" == *".."* ]]; then
        echo "Error: backupPath contains unsafe characters: $p"
        exit 1
    fi
    # Must start with ~ or / (absolute or home-relative)
    if ! [[ "$p" =~ ^[~/] ]]; then
        echo "Error: backupPath must be absolute or home-relative (~): $p"
        exit 1
    fi
}

while IFS= read -r path_raw; do
    validate_path "$path_raw"
done < <(jq -r '.backupPaths[]' "$CONFIG")

# --- Begin backup ---
TIMESTAMP="$(date +%Y-%m-%d)"
BACKUP_DIR="$MOUNT/backups"
SNAP_DIR="$BACKUP_DIR/$TIMESTAMP"

# Ensure mount
if ! mountpoint -q "$MOUNT"; then
    mkdir -p "$MOUNT"
    mount -t cifs "//${HOST}/${SHARE}" "$MOUNT" \
        -o "credentials=${CREDS},vers=${SMB_VER}"
    echo "Mounted //${HOST}/${SHARE} → $MOUNT"
fi

mkdir -p "$SNAP_DIR"

# Backup configured paths
while IFS= read -r path_raw; do
    path="$(echo "$path_raw" | sed "s|^~|$HOME|")"

    if [[ ! -e "$path" ]]; then
        echo "⚠️  Skipping (not found): $path"
        continue
    fi

    name="$(basename "$path")"

    if [[ -d "$path" ]]; then
        rsync -a --delete "${path}/" "${SNAP_DIR}/${name}/"
    else
        cp -- "$path" "${SNAP_DIR}/${name}"
    fi
    echo "✓ $name"
done < <(jq -r '.backupPaths[]' "$CONFIG")

# Backup sub-agent workspaces
if [[ "$INCLUDE_SUBAGENT" == "true" ]]; then
    for ws in "$HOME"/.openclaw/workspace-*/; do
        [[ -d "$ws" ]] || continue
        name="$(basename "$ws")"
        if [[ "$name" == *".."* || "$name" == *"/"* ]]; then continue; fi
        rsync -a --delete "${ws}" "${SNAP_DIR}/${name}/"
        echo "✓ $name"
    done
fi

# Prune old snapshots (move to .trash for safety, then clean)
TRASH_DIR="$BACKUP_DIR/.trash"
mkdir -p "$TRASH_DIR"
if [[ -d "$BACKUP_DIR" ]]; then
    while IFS= read -r old_snap; do
        [[ -z "$old_snap" ]] && continue
        if [[ "$old_snap" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]; then
            mv -- "${BACKUP_DIR}/${old_snap}" "${TRASH_DIR}/${old_snap}" 2>/dev/null && echo "Pruned: $old_snap"
        fi
    done < <(ls -1 "$BACKUP_DIR" | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' | sort -r | tail -n +"$((RETENTION + 1))")
fi
# Clean trash older than 3 days
find "$TRASH_DIR" -maxdepth 1 -mindepth 1 -mtime +3 -exec rm -rf {} + 2>/dev/null

# Write manifest
cat > "${SNAP_DIR}/manifest.json" << EOF
{
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "snapshot": "$TIMESTAMP",
  "host": "$(hostname)"
}
EOF

TOTAL_SIZE="$(du -sh "$SNAP_DIR" 2>/dev/null | cut -f1)"
SNAP_COUNT="$(ls -1 "$BACKUP_DIR" | grep -cE '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' 2>/dev/null || echo 0)"
echo ""
echo "Backup complete: $SNAP_DIR ($TOTAL_SIZE)"
echo "Snapshots: $SNAP_COUNT (keeping last $RETENTION)"
```

### scripts/restore.sh

```shell
#!/bin/bash
# Synology Backup — Restore from snapshot
set -euo pipefail

CONFIG="${SYNOLOGY_BACKUP_CONFIG:-$HOME/.openclaw/synology-backup.json}"

if [[ ! -f "$CONFIG" ]]; then
    echo "Error: Config not found at $CONFIG"
    exit 1
fi

HOST="$(jq -r '.host' "$CONFIG")"
SHARE="$(jq -r '.share' "$CONFIG")"
MOUNT="$(jq -r '.mountPoint // "/mnt/synology"' "$CONFIG")"
CREDS="$(jq -r '.credentialsFile' "$CONFIG" | sed "s|^~|$HOME|")"
SMB_VER="$(jq -r '.smbVersion // "3.0"' "$CONFIG")"

# --- Input validation ---
if [[ -z "$HOST" || "$HOST" == "null" ]]; then echo "Error: host is required"; exit 1; fi
if ! [[ "$HOST" =~ ^[a-zA-Z0-9._-]+$ ]]; then echo "Error: host contains invalid characters"; exit 1; fi
if [[ -z "$SHARE" || "$SHARE" == "null" ]]; then echo "Error: share is required"; exit 1; fi
if ! [[ "$SHARE" =~ ^[a-zA-Z0-9/_.-]+$ ]]; then echo "Error: share contains invalid characters"; exit 1; fi
if [[ "$SHARE" == *".."* ]]; then echo "Error: share must not contain path traversal (..)"; exit 1; fi
if [[ -z "$MOUNT" || "$MOUNT" == "null" ]]; then echo "Error: mountPoint is required"; exit 1; fi
if ! [[ "$MOUNT" =~ ^/[a-zA-Z0-9/_.-]+$ ]]; then echo "Error: mountPoint must be an absolute path with safe characters"; exit 1; fi
if [[ "$MOUNT" == *".."* ]]; then echo "Error: mountPoint must not contain path traversal (..)"; exit 1; fi
if [[ -z "$CREDS" || "$CREDS" == "null" || ! -f "$CREDS" ]]; then echo "Error: credentialsFile not found"; exit 1; fi
if ! [[ "$SMB_VER" =~ ^[0-9.]+$ ]]; then echo "Error: smbVersion contains invalid characters"; exit 1; fi

BACKUP_DIR="$MOUNT/backups"

# Ensure mount
if ! mountpoint -q "$MOUNT"; then
    mkdir -p "$MOUNT"
    mount -t cifs "//${HOST}/${SHARE}" "$MOUNT" \
        -o "credentials=${CREDS},vers=${SMB_VER}"
fi

# No date given — list available snapshots
if [[ -z "${1:-}" ]]; then
    echo "Available snapshots:"
    echo ""
    while IFS= read -r snap_name; do
        [[ -z "$snap_name" ]] && continue
        snap="${BACKUP_DIR}/${snap_name}"
        size="$(du -sh "$snap" 2>/dev/null | cut -f1)"
        manifest="${snap}/manifest.json"
        if [[ -f "$manifest" ]]; then
            ts="$(jq -r '.timestamp' "$manifest")"
            echo "  $snap_name  ($size)  backed up $ts"
        else
            echo "  $snap_name  ($size)"
        fi
    done < <(ls -1 "$BACKUP_DIR" | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' | sort -r)
    echo ""
    echo "Usage: $0 <date>  (e.g., $0 2026-02-20)"
    exit 0
fi

DATE="$1"

# Strict date format validation
if ! [[ "$DATE" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]; then
    echo "Error: Invalid date format. Use YYYY-MM-DD (e.g., 2026-02-20)"
    exit 1
fi

SNAP_DIR="${BACKUP_DIR}/${DATE}"

if [[ ! -d "$SNAP_DIR" ]]; then
    echo "Error: No snapshot found for $DATE"
    echo "Run without arguments to list available snapshots."
    exit 1
fi

echo "⚠️  This will overwrite current files with snapshot from $DATE"
echo "   Source: $SNAP_DIR"
echo ""
read -p "Continue? [y/N] " confirm
[[ "$confirm" =~ ^[Yy]$ ]] || { echo "Aborted."; exit 0; }

# Restore workspace
if [[ -d "${SNAP_DIR}/workspace" ]]; then
    rsync -a --delete "${SNAP_DIR}/workspace/" "$HOME/.openclaw/workspace/"
    echo "✓ workspace"
fi

# Restore sub-agent workspaces
for ws in "${SNAP_DIR}"/workspace-*/; do
    [[ -d "$ws" ]] || continue
    name="$(basename "$ws")"
    # Validate: alphanumeric, hyphens, underscores only (no traversal)
    if ! [[ "$name" =~ ^workspace-[a-zA-Z0-9_-]+$ ]]; then
        echo "⚠️  Skipping suspicious workspace name: $name"
        continue
    fi
    rsync -a --delete "${ws}" "$HOME/.openclaw/${name}/"
    echo "✓ $name"
done

# Restore config files (explicit allowlist only)
for file in openclaw.json .env; do
    if [[ -f "${SNAP_DIR}/${file}" ]]; then
        cp -- "${SNAP_DIR}/${file}" "$HOME/.openclaw/${file}"
        echo "✓ $file"
    fi
done

# Restore directories (explicit allowlist only)
for dir in cron agents; do
    if [[ -d "${SNAP_DIR}/${dir}" ]]; then
        rsync -a --delete "${SNAP_DIR}/${dir}/" "$HOME/.openclaw/${dir}/"
        echo "✓ $dir"
    fi
done

echo ""
echo "Restore complete from $DATE. Restart OpenClaw to apply config changes."
```

### scripts/status.sh

```shell
#!/bin/bash
# Synology Backup — Status check
set -euo pipefail

CONFIG="${SYNOLOGY_BACKUP_CONFIG:-$HOME/.openclaw/synology-backup.json}"

if [[ ! -f "$CONFIG" ]]; then
    echo "Error: Config not found at $CONFIG"
    exit 1
fi

HOST="$(jq -r '.host' "$CONFIG")"
SHARE="$(jq -r '.share' "$CONFIG")"
MOUNT="$(jq -r '.mountPoint // "/mnt/synology"' "$CONFIG")"
CREDS="$(jq -r '.credentialsFile' "$CONFIG" | sed "s|^~|$HOME|")"
SMB_VER="$(jq -r '.smbVersion // "3.0"' "$CONFIG")"
RETENTION="$(jq -r '.retention // 7' "$CONFIG")"

# --- Input validation ---
if [[ -z "$HOST" || "$HOST" == "null" ]]; then echo "Error: host is required"; exit 1; fi
if ! [[ "$HOST" =~ ^[a-zA-Z0-9._-]+$ ]]; then echo "Error: host contains invalid characters"; exit 1; fi
if [[ -z "$SHARE" || "$SHARE" == "null" ]]; then echo "Error: share is required"; exit 1; fi
if ! [[ "$SHARE" =~ ^[a-zA-Z0-9/_.-]+$ ]]; then echo "Error: share contains invalid characters"; exit 1; fi
if [[ "$SHARE" == *".."* ]]; then echo "Error: share must not contain path traversal (..)"; exit 1; fi
if [[ -z "$MOUNT" || "$MOUNT" == "null" ]]; then echo "Error: mountPoint is required"; exit 1; fi
if ! [[ "$MOUNT" =~ ^/[a-zA-Z0-9/_.-]+$ ]]; then echo "Error: mountPoint must be an absolute path with safe characters"; exit 1; fi
if [[ "$MOUNT" == *".."* ]]; then echo "Error: mountPoint must not contain path traversal (..)"; exit 1; fi
if ! [[ "$SMB_VER" =~ ^[0-9.]+$ ]]; then echo "Error: smbVersion contains invalid characters"; exit 1; fi
if ! [[ "$RETENTION" =~ ^[0-9]+$ ]]; then echo "Error: retention must be a number"; exit 1; fi

BACKUP_DIR="$MOUNT/backups"

echo "=== Synology Backup Status ==="
echo ""

# Check mount
if mountpoint -q "$MOUNT" 2>/dev/null; then
    echo "Mount:     ✅ $MOUNT → //${HOST}/${SHARE}"
else
    echo "Mount:     ❌ Not mounted"
    echo "           Attempting mount..."
    mkdir -p "$MOUNT"
    if [[ -f "$CREDS" ]] && mount -t cifs "//${HOST}/${SHARE}" "$MOUNT" -o "credentials=${CREDS},vers=${SMB_VER}" 2>/dev/null; then
        echo "           ✅ Mounted successfully"
    else
        echo "           ❌ Mount failed — check host, share, and credentials"
        exit 1
    fi
fi

# Check disk space
DISK_INFO="$(df -h "$MOUNT" | tail -1)"
DISK_SIZE="$(echo "$DISK_INFO" | awk '{print $2}')"
DISK_AVAIL="$(echo "$DISK_INFO" | awk '{print $4}')"
DISK_PCT="$(echo "$DISK_INFO" | awk '{print $5}')"
echo "Disk:      $DISK_AVAIL available of $DISK_SIZE ($DISK_PCT used)"

# Snapshot info
if [[ -d "$BACKUP_DIR" ]]; then
    SNAP_COUNT="$(ls -1 "$BACKUP_DIR" | grep -cE '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' 2>/dev/null || echo 0)"
    TOTAL_SIZE="$(du -sh "$BACKUP_DIR" 2>/dev/null | cut -f1)"

    echo "Snapshots: $SNAP_COUNT (retention: $RETENTION days)"
    echo "Total:     $TOTAL_SIZE"
    echo ""

    # Latest snapshot
    LATEST_NAME="$(ls -1 "$BACKUP_DIR" | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' | sort -r | head -1)"
    if [[ -n "$LATEST_NAME" ]]; then
        LATEST="${BACKUP_DIR}/${LATEST_NAME}"
        LATEST_SIZE="$(du -sh "$LATEST" 2>/dev/null | cut -f1)"

        if [[ -f "${LATEST}/manifest.json" ]]; then
            LATEST_TS="$(jq -r '.timestamp' "${LATEST}/manifest.json")"
            echo "Latest:    $LATEST_NAME ($LATEST_SIZE) at $LATEST_TS"
        else
            echo "Latest:    $LATEST_NAME ($LATEST_SIZE)"
        fi

        # Age check
        LATEST_EPOCH="$(date -d "$LATEST_NAME" +%s 2>/dev/null || echo 0)"
        NOW_EPOCH="$(date +%s)"
        AGE_HOURS="$(( (NOW_EPOCH - LATEST_EPOCH) / 3600 ))"

        if [[ "$AGE_HOURS" -gt 48 ]]; then
            echo "⚠️  WARNING: Last backup is ${AGE_HOURS}h old!"
        fi
    fi

    echo ""
    echo "All snapshots:"
    while IFS= read -r snap_name; do
        [[ -z "$snap_name" ]] && continue
        size="$(du -sh "${BACKUP_DIR}/${snap_name}" 2>/dev/null | cut -f1)"
        echo "  $snap_name  $size"
    done < <(ls -1 "$BACKUP_DIR" | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' | sort -r)
else
    echo "Snapshots: None (no backups directory)"
fi
```

