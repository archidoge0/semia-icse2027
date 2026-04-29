---
name: restic-home-backup
description: Design, implement, and operate encrypted restic backups for Linux home directories with systemd automation, retention policies, and restore validation. Use when a user asks to back up ~/, set up daily/weekly/monthly backup jobs, harden backup security, or troubleshoot restore/integrity issues.
---

# Restic Home Backup

Define and deliver a production-ready restic backup setup for `~/` with encryption, deduplication, automated scheduling, and restore testing.

## Skill contract

- **Name:** `restic-home-backup`
- **Problem solved:** Provide reliable, encrypted, versioned backups of a Linux home directory with operational safety and repeatable recovery.
- **Inputs:**
  - Backup target type (`local disk`, `sftp`, `s3`, `b2`, etc.)
  - Repository endpoint/path
  - Secret handling method (env file or password file)
  - Schedule preferences (daily backup, weekly prune, monthly check)
  - Exclude patterns
- **Outputs:**
  - Installed and initialized restic repository
  - Backup/prune/check scripts
  - systemd service/timer units
  - Validation evidence (snapshots + test restore)
  - Short operator runbook
- **Safety boundaries (must never violate):**
  - Never print secrets or tokens in chat/log output.
  - Never delete snapshots/repositories without explicit user confirmation.
  - Never weaken permissions on credential files (`chmod 600` minimum).
  - Never claim backup success without checking command exit status and snapshot listing.
  - Never apply system changes implicitly: require explicit `--apply` (or explicit user confirmation) before writing to `/etc`, `/usr/local/bin`, or `/etc/systemd/system`.

## Workflow

### 1) Assess and confirm backup contract

Collect the minimum required values before changes:
- Source path (default `/home/<user>`)
- Destination repo and transport
- Retention policy (for example: `7d/4w/12m`)
- Preferred schedule in local timezone

If any critical value is missing, ask targeted questions.

### 2) Scaffold backup implementation

Use these resources:
- `scripts/bootstrap_restic_home.sh` to generate deterministic setup artifacts. It is PLAN-ONLY by default and requires explicit `--apply` for system changes. Optional flags control timer enablement, repository initialization, and initial backup run.
- `references/ops-checklist.md` for day-2 operations and troubleshooting.

Create:
- `/etc/restic-home.env` (root-readable only)
- `/usr/local/bin/restic-home-backup.sh`
- `/usr/local/bin/restic-home-prune.sh`
- `/usr/local/bin/restic-home-check.sh`
- `restic-home-backup.service/.timer`
- `restic-home-prune.service/.timer`
- `restic-home-check.service/.timer`

### 3) Harden and validate

Run and verify:
1. `restic snapshots`
2. One immediate backup run
3. One restore smoke test to temporary directory
4. `restic check` (or scheduled monthly deep check)

Validate failure behavior:
- Wrong password
- Unreachable repository
- Permission denied on env file

Report exact failing command + short corrective action.

### 4) Package and publish via ClawHub CLI (when requested)

When user requests publication:
1. Validate skill quality and structure.
2. Package skill.
3. Publish with `clawhub` CLI.
4. Verify install from registry in a clean environment.

Keep publish actions explicit and auditable.

## Response style requirements

Use descriptive language with concrete operational detail:
- Name the exact file path, service name, and command.
- State what changed and how to verify it.
- End multi-step tasks with explicit completion status.

## [Additional Markdown]

### references/ops-checklist.md

# Restic Home Backup Ops Checklist

## Daily checks
- `systemctl status restic-home-backup.timer`
- `journalctl -u restic-home-backup.service -n 80 --no-pager`
- `source /etc/restic-home.env && restic snapshots`

## Weekly checks
- `journalctl -u restic-home-prune.service -n 80 --no-pager`
- Verify snapshot count aligns with retention policy.

## Monthly checks
- `journalctl -u restic-home-check.service -n 120 --no-pager`
- Perform restore drill:
  - `mkdir -p /tmp/restic-restore-test`
  - `source /etc/restic-home.env && restic restore latest --target /tmp/restic-restore-test`
  - Validate representative files, then remove test directory.

## Common failures

### Wrong password
Symptoms: `wrong password or no key found`
- Confirm `/etc/restic-home.env` points to correct `RESTIC_PASSWORD_FILE`.
- Confirm password file permissions (`chmod 600`).

### Repo unreachable
Symptoms: timeout / connection refused
- Verify network path, endpoint DNS, firewall rules.
- Retry with direct `restic snapshots` for clean repro.

### Permission denied
Symptoms: cannot read env or source path
- Ensure service user has read access to backup source.
- Ensure env and password files are root-only but readable where needed.

## Safety
- Never run `restic forget --prune` with altered retention blindly.
- Never delete repository data without explicit user confirmation.
- Keep at least one independent offsite copy.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moep90",
  "slug": "restic-home-backup",
  "displayName": "Restic Home Backup",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771188538209,
    "commit": "https://github.com/openclaw/skills/commit/2735cf53e0d0f2de60ca58901d705bae52c4a343"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771188470212,
      "commit": "https://github.com/openclaw/skills/commit/aec7434cc62bd130a9ec4f04dfa1a5232bb17034"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771183872066,
      "commit": "https://github.com/openclaw/skills/commit/16ab7e72b722c03753ee64847090842b00ec6466"
    }
  ]
}
```

### scripts/bootstrap_restic_home.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Safer bootstrap for restic home backup.
# Default mode is PLAN-ONLY (no system changes). Use --apply for changes.
#
# Usage (plan only):
#   bash bootstrap_restic_home.sh --user pi --repo /mnt/backup/restic-home
#
# Apply changes:
#   sudo bash bootstrap_restic_home.sh --user pi --repo /mnt/backup/restic-home --apply
#
# Optional:
#   --password-file /etc/restic-home/password
#   --timezone Europe/Berlin
#   --enable-timers          (off by default)
#   --init-repo              (off by default)
#   --run-initial-backup     (off by default)

USER_NAME=""
REPO=""
PASS_FILE="/etc/restic-home/password"
TIMEZONE="Europe/Berlin"
APPLY="no"
ENABLE_TIMERS="no"
INIT_REPO="no"
RUN_INITIAL_BACKUP="no"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --user) USER_NAME="$2"; shift 2 ;;
    --repo) REPO="$2"; shift 2 ;;
    --password-file) PASS_FILE="$2"; shift 2 ;;
    --timezone) TIMEZONE="$2"; shift 2 ;;
    --apply) APPLY="yes"; shift 1 ;;
    --enable-timers) ENABLE_TIMERS="yes"; shift 1 ;;
    --init-repo) INIT_REPO="yes"; shift 1 ;;
    --run-initial-backup) RUN_INITIAL_BACKUP="yes"; shift 1 ;;
    *) echo "Unknown arg: $1" >&2; exit 2 ;;
  esac
done

if [[ -z "$USER_NAME" || -z "$REPO" ]]; then
  echo "Missing required args. Need --user and --repo" >&2
  exit 2
fi

HOME_DIR="/home/${USER_NAME}"
if [[ ! -d "$HOME_DIR" ]]; then
  echo "Home dir not found: $HOME_DIR" >&2
  exit 2
fi

if [[ "$APPLY" != "yes" ]]; then
  cat <<EOF
PLAN ONLY (no changes applied).
Would configure restic backup with:
- user: ${USER_NAME}
- source: ${HOME_DIR}
- repository: ${REPO}
- password file: ${PASS_FILE}
- timezone: ${TIMEZONE}
- enable timers: ${ENABLE_TIMERS}
- init repository: ${INIT_REPO}
- run initial backup: ${RUN_INITIAL_BACKUP}

To apply, rerun with: --apply
EOF
  exit 0
fi

if ! command -v restic >/dev/null 2>&1; then
  echo "restic is not installed. Install first: sudo apt install -y restic" >&2
  exit 2
fi

mkdir -p /etc/restic-home

# Generate random password on first setup (if file missing or empty).
if [[ ! -s "$PASS_FILE" ]]; then
  mkdir -p "$(dirname "$PASS_FILE")"
  if command -v openssl >/dev/null 2>&1; then
    openssl rand -base64 48 > "$PASS_FILE"
  else
    tr -dc 'A-Za-z0-9!@#$%^&*()-_=+[]{}:,.?' </dev/urandom | head -c 64 > "$PASS_FILE"
    echo >> "$PASS_FILE"
  fi
  chmod 600 "$PASS_FILE"
  echo "Generated initial random restic password at: $PASS_FILE"
else
  chmod 600 "$PASS_FILE"
fi

cat >/etc/restic-home/excludes.txt <<'EOF'
**/.cache
**/node_modules
**/.venv
**/.local/share/Trash
EOF

cat >/etc/restic-home.env <<EOF
RESTIC_REPOSITORY=${REPO}
RESTIC_PASSWORD_FILE=${PASS_FILE}
BACKUP_SOURCE=${HOME_DIR}
EXCLUDES_FILE=/etc/restic-home/excludes.txt
EOF
chmod 600 /etc/restic-home.env

cat >/usr/local/bin/restic-home-backup.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
source /etc/restic-home.env
exec /usr/bin/restic backup "$BACKUP_SOURCE" --exclude-file "$EXCLUDES_FILE"
EOF
chmod 755 /usr/local/bin/restic-home-backup.sh

cat >/usr/local/bin/restic-home-prune.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
source /etc/restic-home.env
exec /usr/bin/restic forget --keep-daily 7 --keep-weekly 4 --keep-monthly 12 --prune
EOF
chmod 755 /usr/local/bin/restic-home-prune.sh

cat >/usr/local/bin/restic-home-check.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
source /etc/restic-home.env
exec /usr/bin/restic check
EOF
chmod 755 /usr/local/bin/restic-home-check.sh

cat >/etc/systemd/system/restic-home-backup.service <<'EOF'
[Unit]
Description=Restic backup of home directory
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
EnvironmentFile=/etc/restic-home.env
ExecStart=/usr/local/bin/restic-home-backup.sh
EOF

cat >/etc/systemd/system/restic-home-backup.timer <<EOF
[Unit]
Description=Daily home backup (02:30 ${TIMEZONE})

[Timer]
OnCalendar=*-*-* 02:30:00 ${TIMEZONE}
Persistent=true
AccuracySec=1m
Unit=restic-home-backup.service

[Install]
WantedBy=timers.target
EOF

cat >/etc/systemd/system/restic-home-prune.service <<'EOF'
[Unit]
Description=Restic retention prune

[Service]
Type=oneshot
EnvironmentFile=/etc/restic-home.env
ExecStart=/usr/local/bin/restic-home-prune.sh
EOF

cat >/etc/systemd/system/restic-home-prune.timer <<EOF
[Unit]
Description=Weekly prune (Sunday 03:15 ${TIMEZONE})

[Timer]
OnCalendar=Sun *-*-* 03:15:00 ${TIMEZONE}
Persistent=true
AccuracySec=1m
Unit=restic-home-prune.service

[Install]
WantedBy=timers.target
EOF

cat >/etc/systemd/system/restic-home-check.service <<'EOF'
[Unit]
Description=Restic repository integrity check

[Service]
Type=oneshot
EnvironmentFile=/etc/restic-home.env
ExecStart=/usr/local/bin/restic-home-check.sh
EOF

cat >/etc/systemd/system/restic-home-check.timer <<EOF
[Unit]
Description=Monthly restic integrity check (day 1 at 04:00 ${TIMEZONE})

[Timer]
OnCalendar=*-*-01 04:00:00 ${TIMEZONE}
Persistent=true
AccuracySec=5m
Unit=restic-home-check.service

[Install]
WantedBy=timers.target
EOF

systemctl daemon-reload

if [[ "$ENABLE_TIMERS" == "yes" ]]; then
  systemctl enable --now restic-home-backup.timer restic-home-prune.timer restic-home-check.timer
fi

if [[ "$INIT_REPO" == "yes" ]]; then
  source /etc/restic-home.env
  if ! /usr/bin/restic snapshots >/dev/null 2>&1; then
    /usr/bin/restic init
  fi
fi

if [[ "$RUN_INITIAL_BACKUP" == "yes" ]]; then
  systemctl start restic-home-backup.service
fi

echo "Apply complete."
echo "- Config/scripts/units written"
echo "- Timers enabled: ${ENABLE_TIMERS}"
echo "- Repo initialized: ${INIT_REPO}"
echo "- Initial backup run: ${RUN_INITIAL_BACKUP}"
echo "Next validation: source /etc/restic-home.env && restic snapshots"
```

