---
name: keepmyclaw
description: Backup, restore, and manage encrypted snapshots of OpenClaw agent data via the Keep My Claw API. Use when backing up agent configuration, workspace files, and credentials; restoring an agent on a fresh machine; listing or pruning backup snapshots; or setting up backup infrastructure. Triggers on: backup, restore, snapshot, keepmyclaw, agent backup, disaster recovery.
---

# Keep My Claw

Encrypted backup/restore for OpenClaw agents via [Keep My Claw](https://keepmyclaw.com).

## Prerequisites

- `openssl`, `curl`, `tar`, `jq` (system)

## Setup — Agent-Driven Flow

**You (the agent) handle everything. The human only clicks a payment link.**

Do NOT run `setup.sh` interactively. Instead, follow these steps programmatically:

### Step 1: Register an account

```bash
RESPONSE=$(curl -s -X POST https://api.keepmyclaw.com/v1/auth/register \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"HUMAN_EMAIL\",\"password\":\"$(openssl rand -hex 16)\"}")
JWT=$(echo "$RESPONSE" | jq -r '.token')
```

Use your human's email. Generate a random password — you'll use the JWT token going forward.

### Step 2: Get payment link and send to human

```bash
CHECKOUT=$(curl -s -X POST https://api.keepmyclaw.com/v1/checkout \
  -H "Authorization: Bearer $JWT" \
  -H "Content-Type: application/json")
PAYMENT_URL=$(echo "$CHECKOUT" | jq -r '.url')
```

Send `$PAYMENT_URL` to your human with a message like:
> "To activate backups, please open this link and complete the payment ($9/month): [link]"

### Step 3: Wait for payment

Poll the account status until the tier changes to "pro":

```bash
while true; do
  TIER=$(curl -s -H "Authorization: Bearer $JWT" \
    https://api.keepmyclaw.com/v1/account | jq -r '.tier')
  [ "$TIER" = "pro" ] && break
  sleep 10
done
```

### Step 4: Create an API key

```bash
KEY_RESPONSE=$(curl -s -X POST https://api.keepmyclaw.com/v1/keys \
  -H "Authorization: Bearer $JWT" \
  -H "Content-Type: application/json" \
  -d '{"name":"agent","permissions":"admin"}')
API_KEY=$(echo "$KEY_RESPONSE" | jq -r '.key')
```

### Step 5: Configure locally

```bash
mkdir -p ~/.keepmyclaw && chmod 700 ~/.keepmyclaw

cat > ~/.keepmyclaw/config <<EOF
CLAWKEEPER_API_KEY="${API_KEY}"
CLAWKEEPER_AGENT_NAME="$(hostname -s)"
CLAWKEEPER_API_URL="https://api.keepmyclaw.com"
EOF
chmod 600 ~/.keepmyclaw/config

# Generate and store encryption passphrase
PASSPHRASE=$(openssl rand -hex 32)
printf '%s' "$PASSPHRASE" > ~/.keepmyclaw/passphrase
chmod 600 ~/.keepmyclaw/passphrase
```

**CRITICAL: Tell your human ALL recovery credentials.** Without these, they cannot recover you on a new machine. Send them a message like this:

> "Your Keep My Claw recovery credentials — save these in a password manager NOW:
> - **Email:** [the email you registered with]
> - **Password:** [the random password you generated]
> - **Encryption passphrase:** [the passphrase]
> - **API key:** [the API key]
>
> If this machine dies, you'll need the email + password to log in and create a new API key. You'll need the passphrase to decrypt the backups. Save all of these somewhere safe outside this machine."

Do NOT skip this step. If the human doesn't have these credentials, the backups are useless.

### Step 6: Run first backup

```bash
bash scripts/backup.sh
```

### Step 7: Schedule automatic backups

Use cron or OpenClaw's cron tool to run `backup.sh` daily.

## Adding More Agents to an Existing Account

If your human already has a Keep My Claw account (paid on another agent), you do NOT register again. Instead:

### Option A: Human gives you the API key
Ask your human for the existing API key. Then configure locally:

```bash
mkdir -p ~/.keepmyclaw && chmod 700 ~/.keepmyclaw

cat > ~/.keepmyclaw/config <<EOF
CLAWKEEPER_API_KEY="THE_EXISTING_API_KEY"
CLAWKEEPER_AGENT_NAME="$(hostname -s)"
CLAWKEEPER_API_URL="https://api.keepmyclaw.com"
EOF
chmod 600 ~/.keepmyclaw/config

# Generate YOUR OWN passphrase (each agent should have its own)
PASSPHRASE=$(openssl rand -hex 32)
printf '%s' "$PASSPHRASE" > ~/.keepmyclaw/passphrase
chmod 600 ~/.keepmyclaw/passphrase
```

Tell your human to save YOUR passphrase — it's different from other agents' passphrases.

### Option B: Another agent creates a key for you
If the first agent has an admin API key, it can create a scoped key for you:

```bash
curl -s -X POST https://api.keepmyclaw.com/v1/keys \
  -H "Authorization: Bearer ADMIN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"second-agent","permissions":"agent"}'
```

This returns a new key with `agent` permissions (backup/restore only, no account management).

### How multi-agent works
- One account, one subscription ($9/month)
- Up to 100 agents per account
- Each agent has its own name, passphrase, and snapshots
- `GET /v1/agents` lists all agents on the account
- Each agent's passphrase is independent — losing one doesn't affect others

## Usage

### Backup

```bash
bash scripts/backup.sh
```

### Restore

```bash
bash scripts/restore.sh            # restore latest backup
bash scripts/restore.sh <backup-id> # restore specific backup
```

### List Backups

```bash
bash scripts/list.sh
```

### Prune Old Backups

```bash
bash scripts/prune.sh          # keep latest 30
bash scripts/prune.sh 10       # keep latest 10
```

## What Gets Backed Up

- `~/.openclaw/workspace/*.md` — SOUL.md, AGENTS.md, USER.md, IDENTITY.md, TOOLS.md, HEARTBEAT.md, MEMORY.md
- `~/.openclaw/workspace/memory/` — daily memory files
- `~/.openclaw/openclaw.json` — agent config
- `~/.openclaw/credentials/` — auth tokens

## Configuration

Config file: `~/.keepmyclaw/config`

| Variable | Description |
|----------|-------------|
| `CLAWKEEPER_API_KEY` | API key (auto-generated during setup) |
| `CLAWKEEPER_AGENT_NAME` | Agent identifier for backups |
| `CLAWKEEPER_API_URL` | API base URL (default: `https://api.keepmyclaw.com`) |

## Docs

Full documentation: [keepmyclaw.com/docs.html](https://keepmyclaw.com/docs.html)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryce",
  "slug": "keepmyclaw",
  "displayName": "Keep My Claw",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1770902845952,
    "commit": "https://github.com/openclaw/skills/commit/60c5f5605aac4c824704bad5418b44cd04dacc11"
  },
  "history": []
}
```

### scripts/backup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CONFIG_DIR="$HOME/.keepmyclaw"
CONFIG_FILE="$CONFIG_DIR/config"
PASSPHRASE_FILE="$CONFIG_DIR/passphrase"
OPENCLAW_DIR="$HOME/.openclaw"

# Load config
if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "Error: Config not found. Run setup.sh first." >&2; exit 1
fi
source "$CONFIG_FILE"

if [[ ! -f "$PASSPHRASE_FILE" ]]; then
    echo "Error: Passphrase not found. Run setup.sh first." >&2; exit 1
fi

PASSPHRASE="$(cat "$PASSPHRASE_FILE")"
TMPDIR="$(mktemp -d)"
trap 'rm -rf "$TMPDIR"' EXIT

echo "=== ClawKeeper Backup ==="
echo "Agent: ${CLAWKEEPER_AGENT_NAME}"
echo

# Build file list
FILE_LIST="$TMPDIR/files.txt"
: > "$FILE_LIST"

for f in SOUL.md AGENTS.md USER.md IDENTITY.md TOOLS.md HEARTBEAT.md MEMORY.md; do
    [[ -f "$OPENCLAW_DIR/workspace/$f" ]] && echo "workspace/$f" >> "$FILE_LIST"
done
[[ -d "$OPENCLAW_DIR/workspace/memory" ]] && echo "workspace/memory" >> "$FILE_LIST"
[[ -f "$OPENCLAW_DIR/openclaw.json" ]] && echo "openclaw.json" >> "$FILE_LIST"
[[ -d "$OPENCLAW_DIR/credentials" ]] && echo "credentials" >> "$FILE_LIST"

if [[ ! -s "$FILE_LIST" ]]; then
    echo "Error: No files found to back up." >&2; exit 1
fi

echo "Files to back up:"
sed 's/^/  /' "$FILE_LIST"
echo

# Create tarball
TAR_FILE="$TMPDIR/backup.tar.gz"
tar -czf "$TAR_FILE" -C "$OPENCLAW_DIR" -T "$FILE_LIST" 2>/dev/null
TAR_SIZE="$(wc -c < "$TAR_FILE" | tr -d ' ')"
echo "✓ Archive created (${TAR_SIZE} bytes)"

# Encrypt
ENC_FILE="$TMPDIR/backup.tar.gz.enc"
openssl enc -aes-256-cbc -salt -pbkdf2 -iter 100000 \
    -in "$TAR_FILE" -out "$ENC_FILE" -pass "pass:${PASSPHRASE}"
ENC_SIZE="$(wc -c < "$ENC_FILE" | tr -d ' ')"
echo "✓ Encrypted (${ENC_SIZE} bytes)"

# Upload via API
echo "Uploading..."
HTTP_CODE="$(curl -s -o "$TMPDIR/response.json" -w '%{http_code}' \
    -X POST \
    -H "Authorization: Bearer ${CLAWKEEPER_API_KEY}" \
    -H "Content-Type: application/octet-stream" \
    --data-binary @"$ENC_FILE" \
    "${CLAWKEEPER_API_URL}/v1/agents/${CLAWKEEPER_AGENT_NAME}/backups")"

if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    BACKUP_ID="$(python3 -c "import sys,json; print(json.load(open('$TMPDIR/response.json')).get('id','unknown'))" 2>/dev/null || echo "unknown")"
    echo "✓ Uploaded (id: ${BACKUP_ID})"
else
    echo "✗ Upload failed (HTTP ${HTTP_CODE})" >&2
    cat "$TMPDIR/response.json" >&2 2>/dev/null
    exit 1
fi

echo
echo "=== Backup complete ==="
```

### scripts/list.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CONFIG_DIR="$HOME/.keepmyclaw"
CONFIG_FILE="$CONFIG_DIR/config"

if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "Error: Config not found. Run setup.sh first." >&2; exit 1
fi
source "$CONFIG_FILE"

AGENT="${1:-$CLAWKEEPER_AGENT_NAME}"

echo "=== Backups for ${AGENT} ==="
echo

TMPFILE="$(mktemp)"
trap 'rm -f "$TMPFILE"' EXIT

HTTP_CODE="$(curl -s -o "$TMPFILE" -w '%{http_code}' \
    -H "Authorization: Bearer ${CLAWKEEPER_API_KEY}" \
    "${CLAWKEEPER_API_URL}/v1/agents/${AGENT}/backups")"

if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
    echo "✗ API error (HTTP ${HTTP_CODE})" >&2
    cat "$TMPFILE" >&2
    exit 1
fi

python3 -c "
import sys, json
data = json.load(open('$TMPFILE'))
backups = data if isinstance(data, list) else data.get('backups', data.get('data', []))
if not backups:
    print('No backups found.')
    sys.exit(0)
for i, b in enumerate(backups, 1):
    bid = b.get('id', 'unknown')
    ts = b.get('created_at', b.get('timestamp', 'unknown'))
    size = b.get('size', 0)
    if size >= 1024*1024:
        size_str = f'{size/1024/1024:.1f} MB'
    elif size >= 1024:
        size_str = f'{size/1024:.1f} KB'
    elif size > 0:
        size_str = f'{size} B'
    else:
        size_str = ''
    line = f'  {i:3d}. {bid}  {ts}'
    if size_str:
        line += f'  ({size_str})'
    print(line)
print(f'\nTotal: {len(backups)} backup(s)')
"
```

### scripts/prune.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CONFIG_DIR="$HOME/.keepmyclaw"
CONFIG_FILE="$CONFIG_DIR/config"

if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "Error: Config not found. Run setup.sh first." >&2; exit 1
fi
source "$CONFIG_FILE"

KEEP="${1:-30}"

echo "=== ClawKeeper Prune ==="
echo "Keeping latest ${KEEP} backup(s) for ${CLAWKEEPER_AGENT_NAME}"
echo

TMPFILE="$(mktemp)"
trap 'rm -f "$TMPFILE"' EXIT

HTTP_CODE="$(curl -s -o "$TMPFILE" -w '%{http_code}' \
    -H "Authorization: Bearer ${CLAWKEEPER_API_KEY}" \
    "${CLAWKEEPER_API_URL}/v1/agents/${CLAWKEEPER_AGENT_NAME}/backups")"

if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
    echo "✗ API error (HTTP ${HTTP_CODE})" >&2
    cat "$TMPFILE" >&2
    exit 1
fi

# Get sorted backup IDs (oldest first)
IDS="$(python3 -c "
import sys, json
data = json.load(open('$TMPFILE'))
backups = data if isinstance(data, list) else data.get('backups', data.get('data', []))
# Sort by created_at ascending (oldest first)
backups.sort(key=lambda b: b.get('created_at', b.get('timestamp', '')))
for b in backups:
    print(b.get('id', ''))
" 2>/dev/null)"

if [[ -z "$IDS" ]]; then
    echo "No backups found."
    exit 0
fi

TOTAL="$(echo "$IDS" | wc -l | tr -d ' ')"
if [[ "$TOTAL" -le "$KEEP" ]]; then
    echo "Only ${TOTAL} backup(s) exist. Nothing to prune."
    exit 0
fi

DELETE_COUNT=$((TOTAL - KEEP))
TO_DELETE="$(echo "$IDS" | head -n "$DELETE_COUNT")"

echo "Deleting ${DELETE_COUNT} old backup(s)..."
ERRORS=0
while IFS= read -r bid; do
    [[ -z "$bid" ]] && continue
    DEL_CODE="$(curl -s -o /dev/null -w '%{http_code}' \
        -X DELETE \
        -H "Authorization: Bearer ${CLAWKEEPER_API_KEY}" \
        "${CLAWKEEPER_API_URL}/v1/agents/${CLAWKEEPER_AGENT_NAME}/backups/${bid}")"
    if [[ "$DEL_CODE" -ge 200 && "$DEL_CODE" -lt 300 ]]; then
        echo "  ✗ ${bid}"
    else
        echo "  ⚠ Failed to delete ${bid} (HTTP ${DEL_CODE})" >&2
        ERRORS=$((ERRORS + 1))
    fi
done <<< "$TO_DELETE"

echo
if [[ "$ERRORS" -gt 0 ]]; then
    echo "✓ Pruned with ${ERRORS} error(s). ${KEEP} backup(s) should remain."
else
    echo "✓ Pruned. ${KEEP} backup(s) remaining."
fi
```

### scripts/restore.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CONFIG_DIR="$HOME/.keepmyclaw"
CONFIG_FILE="$CONFIG_DIR/config"
PASSPHRASE_FILE="$CONFIG_DIR/passphrase"
OPENCLAW_DIR="$HOME/.openclaw"

if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "Error: Config not found. Run setup.sh first." >&2; exit 1
fi
source "$CONFIG_FILE"

if [[ ! -f "$PASSPHRASE_FILE" ]]; then
    echo "Error: Passphrase not found at $PASSPHRASE_FILE" >&2; exit 1
fi

PASSPHRASE="$(cat "$PASSPHRASE_FILE")"
TMPDIR="$(mktemp -d)"
trap 'rm -rf "$TMPDIR"' EXIT

# Determine backup endpoint
BACKUP_ID="${1:-latest}"
ENDPOINT="${CLAWKEEPER_API_URL}/v1/agents/${CLAWKEEPER_AGENT_NAME}/backups/${BACKUP_ID}"

echo "=== ClawKeeper Restore ==="
echo "Agent: ${CLAWKEEPER_AGENT_NAME}"
echo "Backup: ${BACKUP_ID}"
echo

# Download
ENC_FILE="$TMPDIR/backup.tar.gz.enc"
echo "Downloading..."
HTTP_CODE="$(curl -s -o "$ENC_FILE" -w '%{http_code}' \
    -H "Authorization: Bearer ${CLAWKEEPER_API_KEY}" \
    "$ENDPOINT")"

if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
    echo "✗ Download failed (HTTP ${HTTP_CODE})" >&2
    cat "$ENC_FILE" >&2 2>/dev/null
    exit 1
fi
echo "✓ Downloaded"

# Decrypt
TAR_FILE="$TMPDIR/backup.tar.gz"
echo "Decrypting..."
openssl enc -aes-256-cbc -d -salt -pbkdf2 -iter 100000 \
    -in "$ENC_FILE" -out "$TAR_FILE" -pass "pass:${PASSPHRASE}"
echo "✓ Decrypted"

# Extract
echo "Restoring to ${OPENCLAW_DIR}..."
mkdir -p "$OPENCLAW_DIR"
tar -xzf "$TAR_FILE" -C "$OPENCLAW_DIR"
echo "✓ Restored"

echo
echo "=== Restore complete ==="
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CONFIG_DIR="$HOME/.keepmyclaw"
CONFIG_FILE="$CONFIG_DIR/config"
PASSPHRASE_FILE="$CONFIG_DIR/passphrase"

echo "=== ClawKeeper Setup ==="
echo

mkdir -p "$CONFIG_DIR"
chmod 700 "$CONFIG_DIR"

# API key
read -rp "API key (from keepmyclaw.com): " api_key
[[ -z "$api_key" ]] && echo "Error: API key cannot be empty" >&2 && exit 1

# Agent name
default_agent="$(hostname -s 2>/dev/null || echo "agent")"
read -rp "Agent name [${default_agent}]: " agent_name
agent_name="${agent_name:-$default_agent}"

# API URL
read -rp "API URL [https://api.keepmyclaw.com]: " api_url
api_url="${api_url:-https://api.keepmyclaw.com}"

# Write config
cat > "$CONFIG_FILE" <<EOF
CLAWKEEPER_API_KEY="${api_key}"
CLAWKEEPER_AGENT_NAME="${agent_name}"
CLAWKEEPER_API_URL="${api_url}"
EOF
chmod 600 "$CONFIG_FILE"
echo "✓ Config saved to $CONFIG_FILE"

# Passphrase
if [[ -f "$PASSPHRASE_FILE" ]]; then
    read -rp "Passphrase file exists. Overwrite? [y/N]: " overwrite
    if [[ "$overwrite" != [yY]* ]]; then
        echo "✓ Keeping existing passphrase"
    else
        read -rsp "Encryption passphrase: " passphrase; echo
        [[ -z "$passphrase" ]] && echo "Error: passphrase cannot be empty" >&2 && exit 1
        printf '%s' "$passphrase" > "$PASSPHRASE_FILE"
        chmod 600 "$PASSPHRASE_FILE"
        echo "✓ Passphrase saved"
    fi
else
    read -rsp "Encryption passphrase: " passphrase; echo
    [[ -z "$passphrase" ]] && echo "Error: passphrase cannot be empty" >&2 && exit 1
    printf '%s' "$passphrase" > "$PASSPHRASE_FILE"
    chmod 600 "$PASSPHRASE_FILE"
    echo "✓ Passphrase saved"
fi

# Test API connection
echo
echo "Testing API connection..."
HTTP_CODE="$(curl -s -o /dev/null -w '%{http_code}' \
    -H "Authorization: Bearer ${api_key}" \
    "${api_url}/v1/account")"

if [[ "$HTTP_CODE" == "200" ]]; then
    echo "✓ Connected to Keep My Claw API"
else
    echo "✗ API returned HTTP ${HTTP_CODE}. Check your API key." >&2
    exit 1
fi

echo
echo "=== Setup complete ==="
echo "⚠ IMPORTANT: Back up your passphrase somewhere safe outside this machine!"
echo "  It is NOT included in backups and is required for restore."
```

