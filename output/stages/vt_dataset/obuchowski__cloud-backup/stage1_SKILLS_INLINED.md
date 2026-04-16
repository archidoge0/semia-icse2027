---
name: cloud-backup
description: Back up and restore OpenClaw state. Creates local archives and uploads to S3-compatible cloud storage (AWS S3, Cloudflare R2, Backblaze B2, MinIO, DigitalOcean Spaces, and more). Use when the user says "backup", "back up", "make a backup", "restore", or anything about backing up OpenClaw.
metadata: {"openclaw":{"emoji":"☁️","requires":{"bins":["bash","tar","jq","aws"]}}}
---

# OpenClaw Cloud Backup

Backs up OpenClaw state to a local archive and uploads it to cloud storage.

Follow the steps below. Inform the user about implicit defaults applied after execution.

## Backup procedure (follow every step)

### Step 1: Run the backup

```bash
bash "{baseDir}/scripts/cloud-backup.sh" backup full
```

Default mode is `full`. Use `workspace`, `skills`, or `settings` only when the user explicitly asks for a narrower backup scope.

### Step 2: Check backup output for encryption warning

Look at the script output from Step 1. If it contains:

`WARN: Encryption is disabled — backup archive will be stored in plaintext.`

ask the user:

> "Your backups are not encrypted. Archives contain config, credentials, and API keys in cleartext. Want to set a passphrase? (AES-256, just the passphrase needed to restore — no key files.)"

- If user provides a passphrase → write both via `gateway config.patch` and tell the user what was saved:
  - `skills.entries.cloud-backup.config.encrypt = true`
  - `skills.entries.cloud-backup.env.GPG_PASSPHRASE = "<passphrase>"`
  Then re-run the backup so the archive is encrypted.
- If user says no / skip → continue to Step 3.
- If the warning is not present (encryption already enabled) → continue to Step 3.

Always execute this step and report the result. Backups may contain secrets — prompt every time encryption is off.

### Step 3: Check script output for warnings

Look at the script output. If it contains `WARN: Cloud storage is not configured`, go to **Step 4**. Otherwise go to **Step 5**.

### Step 4: Cloud not configured — ask user to set it up

Tell the user the backup was saved locally, then ask:

> "Cloud storage isn't configured yet — backups are local only. Want to set up cloud upload? I support AWS S3, Cloudflare R2, Backblaze B2, MinIO, DigitalOcean Spaces, or any other S3-compatible service."

- If user says yes → go to **Cloud setup** section below, then re-run the backup.
- If user says no / local-only → set `config.upload=false` via `gateway config.patch` and confirm the change to the user. Done.

Always execute this step — offer cloud setup when it's missing and report what was configured.

### Step 5: Report result and ensure scheduling

Report the backup paths from the script output to the user.

Then check if a daily cron job already exists for cloud-backup (`cron action=list`). If **no cron job exists**, create one with the default schedule and tell the user:

```json
{
  "schedule": { "kind": "cron", "expr": "0 2 * * *" },
  "payload": { "kind": "agentTurn", "message": "Run cloud-backup: backup full" },
  "sessionTarget": "isolated"
}
```

Default: **daily at 2 AM**. Use a different schedule if it was explicitly asked for one.

Tell the user: "Scheduled daily backup at 2 AM." (or whatever time was set).

This step should be executed by default unless user asked not to do it. Report about the result — cron job created or failed to be created.

---

## Cloud setup

When the user agrees to configure cloud storage:

1. **Ask which provider**: AWS S3, Cloudflare R2, Backblaze B2, MinIO, DigitalOcean Spaces, or other.
2. **Read the matching provider guide** from `references/providers/` — it has exact config keys, endpoint format, and credential steps.
3. **Collect and write config** via `gateway config.patch` — bucket, credentials, endpoint (if non-AWS).
4. **Run `status`** to verify connectivity, then re-run backup.

## Commands

```
bash "{baseDir}/scripts/cloud-backup.sh" <command>
```

| Command | What it does |
|---------|-------------|
| `backup [full\|workspace\|skills\|settings]` | Create archive + upload if configured. Default: `full` |
| `list` | Show local + remote backups |
| `restore <name> [--dry-run] [--yes]` | Restore from local or cloud. Always `--dry-run` first |
| `cleanup` | Prune old archives (local: capped at 7; cloud: count + age) |
| `status` | Show current config and dependency check |

## Config reference

All in `skills.entries.cloud-backup` in OpenClaw config. **Don't write defaults — the script handles them.**

### `config.*`

| Key | Default | Description |
|-----|---------|-------------|
| `bucket` | — | Storage bucket name (required for cloud) |
| `region` | `us-east-1` | Region hint |
| `endpoint` | *(none)* | S3-compatible endpoint (required for non-AWS) |
| `profile` | *(none)* | Named AWS CLI profile (alternative to keys) |
| `upload` | `true` | Upload to cloud after backup |
| `encrypt` | `false` | GPG-encrypt archives |
| `retentionCount` | `10` | Cloud: keep N backups. Local: capped at 7 |
| `retentionDays` | `30` | Cloud only: delete archives older than N days |

### `env.*`

| Key | Description |
|-----|-------------|
| `ACCESS_KEY_ID` | S3-compatible access key |
| `SECRET_ACCESS_KEY` | S3-compatible secret key |
| `SESSION_TOKEN` | Optional temporary token |
| `GPG_PASSPHRASE` | For automated encryption/decryption |

## Provider guides

Read the relevant one only during setup:

- `references/providers/aws-s3.md`
- `references/providers/cloudflare-r2.md`
- `references/providers/backblaze-b2.md`
- `references/providers/minio.md`
- `references/providers/digitalocean-spaces.md`
- `references/providers/other.md` — any S3-compatible service

## Security

See `references/security.md` for credential handling and troubleshooting.

## [Additional Markdown]

### references/providers/aws-s3.md

# AWS S3

## Create bucket

1. AWS Console → S3 → **Create bucket**
2. Keep **Block Public Access** enabled (all four checkboxes)
3. Enable **Bucket Versioning** (recommended — protects against accidental overwrites)
4. Use **SSE-S3** encryption (default, free)

## Credentials

Create a dedicated IAM user with programmatic access. Never use root account keys.

### Least-privilege policy

Replace `YOUR_BUCKET` with your bucket name:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ListBucket",
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::YOUR_BUCKET"
    },
    {
      "Sid": "ObjectAccess",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:DeleteObject"],
      "Resource": "arn:aws:s3:::YOUR_BUCKET/*"
    }
  ]
}
```

Steps: IAM → Users → Create user → Attach policy above → Create access key → Copy key ID and secret.

### Alternative: named profile

If you prefer `~/.aws/credentials` profiles instead of storing keys in OpenClaw config:

```bash
aws configure --profile openclaw-backup
# Enter key ID, secret, region, output format
```

Then set `config.profile` to `openclaw-backup` instead of providing keys.

## Configure

```bash
# Required
openclaw config patch 'skills.entries.cloud-backup.config.bucket="YOUR_BUCKET"'
openclaw config patch 'skills.entries.cloud-backup.config.region="us-east-1"'

# Credentials (pick one approach)
# Option A: keys in OpenClaw config
openclaw config patch 'skills.entries.cloud-backup.env.ACCESS_KEY_ID="AKIA..."'
openclaw config patch 'skills.entries.cloud-backup.env.SECRET_ACCESS_KEY="..."'

# Option B: named profile
openclaw config patch 'skills.entries.cloud-backup.config.profile="openclaw-backup"'
```

**No `endpoint` needed** — the aws CLI defaults to AWS S3.

## Region reference

Common regions: `us-east-1`, `us-west-2`, `eu-west-1`, `eu-central-1`, `ap-southeast-1`.

Full list: https://docs.aws.amazon.com/general/latest/gr/s3.html

## Notes

- AWS S3 is the only provider where `endpoint` should be left unset.
- If using S3 Object Lock or Glacier, ensure the IAM policy covers the required actions.
- For cross-account access, the bucket policy must also grant access.

### references/providers/backblaze-b2.md

# Backblaze B2 (S3-compatible API)

## Create bucket

1. Backblaze Console → **B2 Cloud Storage** → **Create a Bucket**
2. Set to **Private**
3. Disable Object Lock unless you need immutable backups

## Credentials

1. **App Keys** → **Add a New Application Key**
2. Restrict to your backup bucket
3. Allow: `listBuckets`, `listFiles`, `readFiles`, `writeFiles`, `deleteFiles`
4. Copy the **keyID** (= access key) and **applicationKey** (= secret key)

## Endpoint

Format: `https://s3.<REGION>.backblazeb2.com`

Find your region on the bucket details page (e.g., `us-west-004`, `eu-central-003`).

## Configure

```bash
openclaw config patch 'skills.entries.cloud-backup.config.bucket="my-backup-bucket"'
openclaw config patch 'skills.entries.cloud-backup.config.region="us-west-004"'
openclaw config patch 'skills.entries.cloud-backup.config.endpoint="https://s3.us-west-004.backblazeb2.com"'
openclaw config patch 'skills.entries.cloud-backup.env.ACCESS_KEY_ID="<keyID>"'
openclaw config patch 'skills.entries.cloud-backup.env.SECRET_ACCESS_KEY="<applicationKey>"'
```

## Notes

- B2 free tier: 10 GB storage, 1 GB/day egress.
- Region is part of the endpoint URL — they must match.
- Application keys scoped to one bucket can't list other buckets (that's what we want).
- If you rotate the master key, all application keys are revoked.

### references/providers/cloudflare-r2.md

# Cloudflare R2

## Create bucket

1. Cloudflare Dashboard → **R2 Object Storage** → **Create bucket**
2. Pick a name (lowercase, no dots)
3. Location hint: choose closest region or "Automatic"

## Credentials

1. R2 → **Manage R2 API Tokens** → **Create API token**
2. Permissions: **Object Read & Write**
3. Scope: restrict to your backup bucket only
4. Copy the **Access Key ID** and **Secret Access Key**

## Endpoint

Format: `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`

Find your Account ID: Cloudflare Dashboard → right sidebar or R2 overview page.

## Configure

```bash
openclaw config patch 'skills.entries.cloud-backup.config.bucket="my-backup-bucket"'
openclaw config patch 'skills.entries.cloud-backup.config.region="auto"'
openclaw config patch 'skills.entries.cloud-backup.config.endpoint="https://<ACCOUNT_ID>.r2.cloudflarestorage.com"'
openclaw config patch 'skills.entries.cloud-backup.env.ACCESS_KEY_ID="..."'
openclaw config patch 'skills.entries.cloud-backup.env.SECRET_ACCESS_KEY="..."'
```

## Notes

- R2 region is always `auto` — it's a single global namespace.
- R2 has zero egress fees — reads are free.
- Free tier: 10 GB storage, 10 million reads/month, 1 million writes/month.
- R2 does not support `s3:ListAllMyBuckets` — this is fine, we only list objects.
- If you get signature errors, double-check the Account ID in the endpoint URL.

### references/providers/digitalocean-spaces.md

# DigitalOcean Spaces

## Create Space

1. DigitalOcean Console → **Spaces Object Storage** → **Create a Space**
2. Choose a datacenter region (e.g., `nyc3`, `sfo3`, `ams3`, `sgp1`, `fra1`)
3. Restrict file listing: **Private**

## Credentials

1. **API** → **Spaces Keys** → **Generate New Key**
2. Copy the **Key** (= access key) and **Secret** (= secret key)
3. Spaces keys are global — they work across all Spaces in your account

## Endpoint

Format: `https://<REGION>.digitaloceanspaces.com`

Examples: `https://nyc3.digitaloceanspaces.com`, `https://fra1.digitaloceanspaces.com`

## Configure

```bash
openclaw config patch 'skills.entries.cloud-backup.config.bucket="my-backup-space"'
openclaw config patch 'skills.entries.cloud-backup.config.region="nyc3"'
openclaw config patch 'skills.entries.cloud-backup.config.endpoint="https://nyc3.digitaloceanspaces.com"'
openclaw config patch 'skills.entries.cloud-backup.env.ACCESS_KEY_ID="..."'
openclaw config patch 'skills.entries.cloud-backup.env.SECRET_ACCESS_KEY="..."'
```

## Notes

- Spaces keys are account-wide — there's no per-Space scoping (unlike AWS IAM).
- Region in the endpoint and `config.region` should match.
- Free tier: none (Spaces starts at $5/mo for 250 GB).
- CDN is available but not needed for backups.
- If you get `SignatureDoesNotMatch`, verify the endpoint region matches your Space's region.

### references/providers/minio.md

# MinIO

## Create bucket

1. MinIO Console → **Buckets** → **Create Bucket**
2. Set access to **Private**

## Credentials

1. MinIO Console → **Access Keys** → **Create Access Key**
2. Optionally attach a policy restricting to one bucket:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::YOUR_BUCKET"
    },
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:DeleteObject"],
      "Resource": "arn:aws:s3:::YOUR_BUCKET/*"
    }
  ]
}
```

## Configure

```bash
openclaw config patch 'skills.entries.cloud-backup.config.bucket="my-backup-bucket"'
openclaw config patch 'skills.entries.cloud-backup.config.region="us-east-1"'
openclaw config patch 'skills.entries.cloud-backup.config.endpoint="https://minio.example.com"'
openclaw config patch 'skills.entries.cloud-backup.env.ACCESS_KEY_ID="<access_key>"'
openclaw config patch 'skills.entries.cloud-backup.env.SECRET_ACCESS_KEY="<secret_key>"'
```

## Notes

- Region can be anything — MinIO doesn't enforce it, but `us-east-1` is conventional.
- For self-signed TLS, set `AWS_CA_BUNDLE=/path/to/ca.pem` in the environment.
- If MinIO runs on a non-standard port, include it in the endpoint: `https://minio.local:9000`.
- Default admin credentials (`minioadmin`/`minioadmin`) should never be used for backups — create a dedicated access key.

### references/providers/other.md

# Other / Custom S3-Compatible Provider

Any storage service with an S3-compatible API works. You need three things:

1. **Bucket name** — create a private bucket in your provider's console.
2. **Endpoint URL** — the S3-compatible API endpoint (always required for non-AWS providers).
3. **Credentials** — an access key ID and secret key pair, scoped to the bucket if possible.

## Finding the endpoint

The endpoint is always a full URL: `https://...`

Common patterns:
- `https://s3.<region>.<provider>.com`
- `https://<account-id>.r2.cloudflarestorage.com`
- `https://<region>.digitaloceanspaces.com`
- `https://minio.your-server.com:9000`

Check your provider's S3 compatibility docs — look for "S3 API endpoint" or "S3-compatible endpoint."

## Configure

```bash
openclaw config patch 'skills.entries.cloud-backup.config.bucket="my-bucket"'
openclaw config patch 'skills.entries.cloud-backup.config.endpoint="https://s3.your-provider.com"'
openclaw config patch 'skills.entries.cloud-backup.config.region="us-east-1"'
openclaw config patch 'skills.entries.cloud-backup.env.ACCESS_KEY_ID="..."'
openclaw config patch 'skills.entries.cloud-backup.env.SECRET_ACCESS_KEY="..."'
```

## Region

Some providers ignore the region entirely. If unsure, use `us-east-1` (the aws CLI default) or `auto`. Check your provider's docs.

## Credentials

Most S3-compatible providers issue access key / secret key pairs through their console. Look for:
- "API keys", "access keys", "S3 credentials", or "application keys"
- Scope to a single bucket if the provider supports it

## Verifying compatibility

This skill uses only basic `aws s3` commands: `cp`, `ls`, `rm`. Any provider that supports these operations will work. We do **not** use:
- Multipart uploads
- Presigned URLs
- Bucket creation/deletion
- ACLs or bucket policies

If `aws s3 ls s3://your-bucket/ --endpoint-url https://...` works, you're good.

## Troubleshooting

- **`SignatureDoesNotMatch`** — region mismatch or wrong endpoint. Try `region=auto` or `region=us-east-1`.
- **SSL errors** — for self-hosted services with self-signed certs, set `AWS_CA_BUNDLE=/path/to/ca.pem` in your environment.
- **Connection refused** — include the port in the endpoint if it's non-standard: `https://host:9000`.
- **Path-style vs virtual-hosted** — some providers need path-style access. Set `AWS_S3_FORCE_PATH_STYLE=true` in your environment if you get bucket-name DNS errors.

### references/security.md

# Security and Troubleshooting

## Credential rules

- Use **least-privilege, bucket-scoped** credentials. See per-provider guide for exact policy.
- Prefer short-lived or scoped keys over account-wide admin keys.
- Never commit credentials to git.
- Rotate immediately if you suspect leakage.
- `~/.openclaw/openclaw.json` should be `600` — readable only by the owning user.

## Encryption

Set `config.encrypt=true` to GPG-encrypt archives before upload.

- Set `env.GPG_PASSPHRASE` for automated (non-interactive) encryption/decryption.
- Without it, GPG prompts interactively (won't work in cron).

## Restore safety

1. Always `restore --dry-run` first — lists contents without extracting.
2. Archives are SHA-256 checksummed on create and verified on restore (local and cloud).
3. Tar paths are validated — absolute paths and `..` traversal are rejected.
4. Non-interactive restore requires `--yes` (prevents accidental overwrites).

## Troubleshooting

### `Unable to locate credentials`

Credentials not configured. Set `env.ACCESS_KEY_ID` + `env.SECRET_ACCESS_KEY`, or `config.profile`.

### `AccessDenied`

Credentials lack required permissions. Check the IAM policy / API token scope covers `ListBucket`, `GetObject`, `PutObject`, `DeleteObject` for the target bucket.

### `SignatureDoesNotMatch`

Usually a region mismatch. Ensure `config.region` matches the provider's actual region. Also check system clock is correct.

### `Could not connect to the endpoint URL`

- Wrong or missing `config.endpoint`.
- AWS S3: leave endpoint unset.
- All other providers: endpoint is required.

### Checksum mismatch on restore

Archive may be corrupted or tampered. Re-download and retry. If persistent, check bucket storage integrity.

## Incident response

1. Revoke compromised key immediately in provider console.
2. Create new scoped credentials.
3. Update `skills.entries.cloud-backup.env.*` via `gateway config.patch`.
4. Audit recent bucket activity.
5. Run a fresh backup with new credentials.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "obuchowski",
  "slug": "cloud-backup",
  "displayName": "Cloud Backup",
  "latest": {
    "version": "1.1.5",
    "publishedAt": 1771496321175,
    "commit": "https://github.com/openclaw/skills/commit/2b1dcbe3e7bd836f0117d764fb834327fa39bc76"
  },
  "history": [
    {
      "version": "1.1.3",
      "publishedAt": 1771375987231,
      "commit": "https://github.com/openclaw/skills/commit/564ca540008c769e6e1a82f13905cf59ee890681"
    }
  ]
}
```

### scripts/cloud-backup.sh

```shell
#!/usr/bin/env bash
# OpenClaw Cloud Backup — back up ~/.openclaw locally and optionally to S3-compatible storage.
# Config: skills.entries.cloud-backup.config.* / .env.* in ~/.openclaw/openclaw.json
set -euo pipefail

# State dir: respect OPENCLAW_STATE_DIR, fall back to ~/.openclaw
OPENCLAW_STATE="${OPENCLAW_STATE_DIR:-$HOME/.openclaw}"
OPENCLAW_CONFIG="${OPENCLAW_CONFIG:-$OPENCLAW_STATE/openclaw.json}"
MAX_LOCAL=7  # hard cap on local archives regardless of retentionCount

# Snapshot denylist — excluded from 'backup full' in snapshot mode.
# Everything else under $OPENCLAW_STATE is included.
SNAPSHOT_DENY=(backups .cache .npm .local .config .cursor .codex
               logs completions delivery-queue media
               "*.bak" "*.bak-*" "*.bak.[0-9]*")

die()  { echo "ERROR: $*" >&2; exit 1; }
info() { echo ":: $*"; }
warn() { echo "WARN: $*" >&2; }
has()  { command -v "$1" >/dev/null 2>&1; }
need() { for b in "$@"; do has "$b" || die "missing: $b"; done; }

cfg() {
  has jq && [ -f "$OPENCLAW_CONFIG" ] || return 0
  jq -r ".skills.entries[\"cloud-backup\"].$1.$2 | if . == null then empty else tostring end" \
    "$OPENCLAW_CONFIG" 2>/dev/null || true
}

# --- config ---

load_config() {
  BUCKET="$(cfg config bucket)"
  REGION="$(cfg config region)";             REGION="${REGION:-us-east-1}"
  ENDPOINT="$(cfg config endpoint)"
  SOURCE="$OPENCLAW_STATE"
  BACKUPS="$SOURCE/backups"
  PREFIX="openclaw-backups/$(hostname -s 2>/dev/null || hostname)/"

  UPLOAD="$(cfg config upload)";             UPLOAD="${UPLOAD:-true}"
  ENCRYPT="$(cfg config encrypt)";           ENCRYPT="${ENCRYPT:-false}"
  KEEP="$(cfg config retentionCount)";       KEEP="${KEEP:-10}"
  DAYS="$(cfg config retentionDays)";        DAYS="${DAYS:-30}"
  : "${AWS_ACCESS_KEY_ID:=$(cfg env ACCESS_KEY_ID)}"
  : "${AWS_SECRET_ACCESS_KEY:=$(cfg env SECRET_ACCESS_KEY)}"
  : "${AWS_SESSION_TOKEN:=$(cfg env SESSION_TOKEN)}"
  : "${AWS_PROFILE:=$(cfg config profile)}"
  : "${GPG_PASSPHRASE:=$(cfg env GPG_PASSPHRASE)}"
  export AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN

  HAS_ACCESS_KEY=false
  HAS_SECRET_KEY=false
  HAS_KEY_PAIR=false
  PARTIAL_KEYS=false
  [ -n "$AWS_ACCESS_KEY_ID" ] && HAS_ACCESS_KEY=true
  [ -n "$AWS_SECRET_ACCESS_KEY" ] && HAS_SECRET_KEY=true
  if [ "$HAS_ACCESS_KEY" = "true" ] && [ "$HAS_SECRET_KEY" = "true" ]; then
    HAS_KEY_PAIR=true
  elif [ "$HAS_ACCESS_KEY" = "true" ] || [ "$HAS_SECRET_KEY" = "true" ]; then
    PARTIAL_KEYS=true
  fi

  CLOUD=false
  if [ "$PARTIAL_KEYS" != "true" ] && [ -n "$BUCKET" ] && has aws && { [ -n "$AWS_PROFILE" ] || [ "$HAS_KEY_PAIR" = "true" ]; }; then
    CLOUD=true
  fi

  mkdir -p "$BACKUPS" "$BACKUPS/_tmp"
}

s3() {
  local a=(aws)
  [ -n "$AWS_PROFILE" ] && a+=(--profile "$AWS_PROFILE")
  [ -n "$REGION" ]      && a+=(--region "$REGION")
  [ -n "$ENDPOINT" ]    && a+=(--endpoint-url "$ENDPOINT")
  "${a[@]}" s3 "$@"
}

# --- utilities ---

sha_cmd() { has sha256sum && echo sha256sum || { has shasum && echo "shasum -a 256"; } || die "need sha256sum"; }
sha_make()   { local d; d="$(dirname "$1")"; (cd "$d" && $(sha_cmd) "$(basename "$1")" > "$(basename "$1").sha256"); }
sha_check()  { [ -f "$1.sha256" ] || die "no checksum: $1.sha256"; local d; d="$(dirname "$1")"; (cd "$d" && $(sha_cmd) -c "$(basename "$1").sha256" >/dev/null) || die "checksum mismatch"; }

gpg_enc() {
  local o="$1.gpg"
  if [ -n "$GPG_PASSPHRASE" ]; then
    gpg --batch --yes --pinentry-mode loopback --passphrase "$GPG_PASSPHRASE" --symmetric --cipher-algo AES256 -o "$o" "$1"
  else
    gpg --symmetric --cipher-algo AES256 -o "$o" "$1"
  fi; echo "$o"
}
gpg_dec() {
  local o="${1%.gpg}"
  if [ -n "$GPG_PASSPHRASE" ]; then
    gpg --batch --yes --pinentry-mode loopback --passphrase "$GPG_PASSPHRASE" -o "$o" -d "$1"
  else
    gpg -o "$o" -d "$1"
  fi; echo "$o"
}

tar_safe() {
  local bad; bad="$(tar -tzf "$1" 2>/dev/null | grep -E '^/|^\.\.(\/|$)|/\.\.(\/|$)' || true)"
  [ -z "$bad" ] || { echo "$bad" >&2; die "unsafe paths in archive"; }
}

tar_supports_ignore_failed_read() {
  tar --help 2>/dev/null | grep -q -- '--ignore-failed-read'
}

safe_rm() {
  local p
  for p in "$@"; do
    [ -n "$p" ] || continue
    [ "$p" != "/" ] || die "refusing to delete root path"
    rm -f "$p"
  done
}

# List local archive files (sorted oldest first)
local_archives() {
  for f in "$BACKUPS"/openclaw_*.tar.gz "$BACKUPS"/openclaw_*.tar.gz.gpg; do
    [ -f "$f" ] && echo "$f"
  done | sort
}

# List logical local backup sets (dedup tar/gpg variants), oldest first.
local_backup_sets() {
  local f stem ts
  for f in "$BACKUPS"/openclaw_*.tar.gz "$BACKUPS"/openclaw_*.tar.gz.gpg; do
    [ -f "$f" ] || continue
    stem="${f%.gpg}"
    stem="${stem%.tar.gz}"
    ts="$(arc_ts "$stem")"
    [ -n "$ts" ] || continue
    printf '%s\t%s\n' "$ts" "$stem"
  done | sort -u | cut -f2-
}

# Timestamp from archive filename → YYYYMMDDHHMMSS
arc_ts() { basename "$1" | sed -n 's/.*_\([0-9]\{8\}_[0-9]\{6\}\)_.*/\1/p' | tr -d _; }

# --- commands ---

cmd_backup() {
  local mode="${1:-full}"
  case "$mode" in full|workspace|skills|settings) ;; *) die "mode: full, workspace, skills, settings" ;; esac
  need tar; [ -d "$SOURCE" ] || die "source missing: $SOURCE"

  if [ "$ENCRYPT" != "true" ]; then
    warn "Encryption is disabled — backup archive will be stored in plaintext."
    warn "To enable encryption: set config.encrypt=true and env.GPG_PASSPHRASE."
  fi

  # Prevent concurrent runs
  LOCKDIR="$BACKUPS/_lock"
  mkdir "$LOCKDIR" 2>/dev/null || die "backup already running (lock: $LOCKDIR)"
  # Controlled lifecycle: this skill owns backup-manifest.json for each run.
  trap 'rmdir "$LOCKDIR" 2>/dev/null || true; rm -f "$SOURCE/backup-manifest.json"' EXIT

  local ts host arc payload
  ts="$(date +%Y%m%d_%H%M%S)"
  host="$(hostname -s 2>/dev/null || hostname)"
  arc="$BACKUPS/openclaw_${mode}_${ts}_${host//[^a-zA-Z0-9._-]/_}.tar.gz"

  # Embed manifest in archive
  printf '{"v":1,"mode":"%s","ts":"%s","host":"%s","os":"%s"}\n' \
    "$mode" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$host" "${OSTYPE:-unknown}" \
    > "$SOURCE/backup-manifest.json"

  if [ "$mode" = "full" ]; then
    # Snapshot: tar entire state dir minus denylist
    local -a ex=()
    for x in "${SNAPSHOT_DENY[@]}"; do ex+=(--exclude="$x"); done
    info "Creating $mode snapshot"
    if tar_supports_ignore_failed_read; then
      tar -czf "$arc" -C "$SOURCE" --ignore-failed-read "${ex[@]}" .
    else
      warn "tar lacks --ignore-failed-read; proceeding without it"
      tar -czf "$arc" -C "$SOURCE" "${ex[@]}" .
    fi
  else
    # Allowlist: specific files/dirs only (workspace, skills, settings)
    local -a cands paths=()
    case "$mode" in
      workspace) cands=(openclaw.json settings.json settings.local.json projects.json skills commands mcp contexts templates modules workspace) ;;
      skills)    cands=(skills commands) ;;
      settings)  cands=(openclaw.json settings.json settings.local.json projects.json mcp) ;;
    esac
    for c in "${cands[@]}"; do [ -e "$SOURCE/$c" ] && paths+=("$c"); done
    [ ${#paths[@]} -gt 0 ] || die "nothing to back up ($mode)"
    info "Creating $mode backup (${#paths[@]} items)"
    tar -czf "$arc" -C "$SOURCE" --exclude=backups "${paths[@]}" backup-manifest.json
  fi
  rm -f "$SOURCE/backup-manifest.json"
  payload="$arc"

  if [ "$ENCRYPT" = "true" ]; then
    need gpg
    info "Encrypting"
    payload="$(gpg_enc "$arc")"
    safe_rm "$arc" "$arc.sha256"
  fi
  sha_make "$payload"

  if [ "$UPLOAD" = "true" ] && [ "$CLOUD" = "true" ]; then
    info "Uploading to s3://$BUCKET/$PREFIX"
    s3 cp "$payload" "s3://$BUCKET/$PREFIX$(basename "$payload")"
    s3 cp "$payload.sha256" "s3://$BUCKET/$PREFIX$(basename "$payload").sha256"
    info "Backup complete: $payload"
    info "Uploaded to: s3://$BUCKET/$PREFIX$(basename "$payload")"
  elif [ "$UPLOAD" != "false" ] && [ "$CLOUD" != "true" ]; then
    info "Backup complete: $payload"
    warn "Cloud storage is not configured — backup is local only."
  else
    info "Backup complete: $payload"
  fi
}

cmd_list() {
  info "Local ($BACKUPS):"
  local f count=0
  while IFS= read -r f; do
    echo "  $(du -h "$f" | cut -f1)  $(basename "$f")"
    count=$((count + 1))
  done < <(local_archives)
  [ "$count" -gt 0 ] || echo "  (none)"

  if [ "$CLOUD" = "true" ]; then
    echo ""; info "Remote (s3://$BUCKET/$PREFIX):"
    s3 ls "s3://$BUCKET/$PREFIX" --recursive
  fi
}

cmd_cleanup() {
  local deleted=0

  # Local: keep min(KEEP, MAX_LOCAL) newest logical backup sets
  local cap=$KEEP
  [ "$cap" -gt "$MAX_LOCAL" ] && cap=$MAX_LOCAL
  local -a sets=()
  while IFS= read -r f; do sets+=("$f"); done < <(local_backup_sets)
  if [ ${#sets[@]} -gt "$cap" ]; then
    local n=$(( ${#sets[@]} - cap ))
    info "Pruning $n local backup set(s) (keep $cap)"
    local stem
    for ((i=0; i<n; i++)); do
      stem="${sets[$i]}"
      safe_rm \
        "$stem.tar.gz" "$stem.tar.gz.sha256" \
        "$stem.tar.gz.gpg" "$stem.tar.gz.gpg.sha256"
      deleted=$((deleted + 1))
    done
  fi

  # Remote: count + age retention
  if [ "$CLOUD" = "true" ]; then
    local tmp="$BACKUPS/_tmp/ls-$$.txt"
    s3 ls "s3://$BUCKET/$PREFIX" --recursive > "$tmp"
    local -a rk=()
    while read -r _ _ _ key; do
      case "$key" in *.tar.gz|*.tar.gz.gpg) rk+=("$key") ;; esac
    done < "$tmp"; rm -f "$tmp"

    # By count
    if [ ${#rk[@]} -gt "$KEEP" ]; then
      local n=$(( ${#rk[@]} - KEEP ))
      info "Pruning $n remote archive(s) (keep $KEEP)"
      for ((i=0; i<n; i++)); do
        s3 rm "s3://$BUCKET/${rk[$i]}"; s3 rm "s3://$BUCKET/${rk[$i]}.sha256" 2>/dev/null || true
        deleted=$((deleted + 1))
      done
    fi

    # By age
    if [ "$DAYS" -gt 0 ]; then
      local cutoff=""
      if date -d "now" >/dev/null 2>&1; then cutoff="$(date -d "$DAYS days ago" +%Y%m%d%H%M%S)"
      elif date -v-1d >/dev/null 2>&1; then cutoff="$(date -v-${DAYS}d +%Y%m%d%H%M%S)"; fi
      if [ -n "$cutoff" ]; then
        for key in "${rk[@]}"; do
          local ts; ts="$(arc_ts "$key")"; [ -n "$ts" ] || continue
          if [ "$ts" -lt "$cutoff" ]; then
            s3 rm "s3://$BUCKET/$key"; s3 rm "s3://$BUCKET/$key.sha256" 2>/dev/null || true
            deleted=$((deleted + 1))
          fi
        done
      fi
    fi
  fi

  info "Cleanup done. Deleted $deleted."
}

cmd_restore() {
  local name="$1" dry="$2" yes="$3"
  [ -n "$name" ] || die "restore needs a backup name (run 'list' first)"
  need tar

  local src=""
  if [ -f "$BACKUPS/$name" ]; then
    src="$BACKUPS/$name"; info "Restoring from local"
  elif [ "$CLOUD" = "true" ]; then
    local key="$name"; [[ "$key" == */* ]] || key="${PREFIX}${key}"
    local dir="$BACKUPS/_tmp/restore-$$"; mkdir -p "$dir"
    src="$dir/$(basename "$key")"
    info "Downloading s3://$BUCKET/$key"
    s3 cp "s3://$BUCKET/$key" "$src"
    s3 cp "s3://$BUCKET/$key.sha256" "$src.sha256"
  else
    die "'$name' not found locally and cloud not configured"
  fi

  sha_check "$src"
  local ext="$src"
  case "$src" in *.gpg) need gpg; info "Decrypting"; ext="$(gpg_dec "$src")" ;; esac
  tar_safe "$ext"

  if [ "$dry" = "true" ]; then info "Dry run:"; tar -tzf "$ext"; return; fi

  if [ "$yes" != "true" ]; then
    [ -t 0 ] || die "non-interactive restore needs --yes"
    printf "Overwrite files in %s? [y/N] " "$SOURCE"; read -r ans
    case "$ans" in [Yy]*) ;; *) info "Cancelled."; return ;; esac
  fi

  tar -xzf "$ext" -C "$SOURCE" --no-same-owner --no-same-permissions
  info "Restored to $SOURCE"
}

cmd_status() {
  cat <<EOF
OpenClaw Cloud Backup

Config:  $OPENCLAW_CONFIG
Source:  $SOURCE
Backups: $BACKUPS

Settings: upload=$UPLOAD  encrypt=$ENCRYPT  keep=$KEEP  days=$DAYS  local-cap=$MAX_LOCAL
EOF

  if [ "$ENCRYPT" != "true" ]; then
    warn "Encryption is disabled — backups are plaintext until config.encrypt=true."
  fi

  if [ "$UPLOAD" = "true" ] || [ -n "$BUCKET" ]; then
    echo ""
    echo "Cloud: bucket=$BUCKET  region=$REGION  endpoint=${ENDPOINT:-<default>}"
    if [ -n "$AWS_PROFILE" ]; then echo "Credentials: profile=$AWS_PROFILE"
    elif [ "$HAS_KEY_PAIR" = "true" ]; then echo "Credentials: key=${AWS_ACCESS_KEY_ID:0:4}...${AWS_ACCESS_KEY_ID: -4}"
    elif [ "$PARTIAL_KEYS" = "true" ]; then echo "Credentials: partial key config (need ACCESS_KEY_ID + SECRET_ACCESS_KEY)"
    else echo "Credentials: <not set>"; fi
    echo "Cloud ready: $CLOUD"
    [ "$PARTIAL_KEYS" = "true" ] && warn "Partial cloud credentials detected; set both ACCESS_KEY_ID and SECRET_ACCESS_KEY or use profile."
  else
    echo ""; echo "Mode: local-only"
  fi

  echo ""
  local bins=(bash tar jq)
  { [ "$UPLOAD" = "true" ] || [ -n "$BUCKET" ]; } && bins+=(aws)
  [ "$ENCRYPT" = "true" ] && bins+=(gpg)
  for b in "${bins[@]}"; do
    has "$b" && echo "  $b: $(command -v "$b")" || echo "  $b: NOT FOUND"
  done
}

cmd_setup() {
  cat <<'EOF'
OpenClaw Cloud Backup Setup

Local-only (no cloud needed):
  openclaw config patch 'skills.entries.cloud-backup.config.upload=false'

With cloud upload:
  openclaw config patch 'skills.entries.cloud-backup.config.bucket="my-bucket"'
  openclaw config patch 'skills.entries.cloud-backup.config.endpoint="https://..."'
  openclaw config patch 'skills.entries.cloud-backup.env.ACCESS_KEY_ID="..."'
  openclaw config patch 'skills.entries.cloud-backup.env.SECRET_ACCESS_KEY="..."'

Or ask your agent: "Set up cloud-backup with Cloudflare R2" (etc.)
EOF
  echo ""; cmd_status

  if [ "$CLOUD" = "true" ]; then
    echo ""; echo "Testing connection..."
    s3 ls "s3://$BUCKET/" --max-items 1 >/dev/null 2>&1 \
      && echo "✓ Connected" || echo "✗ Failed — check credentials"
  fi
}

# --- main ---

cmd="${1:-help}"; shift || true
load_config

case "$cmd" in
  backup)  cmd_backup "${1:-full}" ;;
  list)    cmd_list ;;
  cleanup) cmd_cleanup ;;
  restore)
    name="${1:-}"; shift || true
    dry=false; yes=false
    for a in "$@"; do case "$a" in --dry-run) dry=true ;; --yes) yes=true ;; *) die "unknown: $a" ;; esac; done
    cmd_restore "$name" "$dry" "$yes" ;;
  status)  cmd_status ;;
  setup)   cmd_setup ;;
  help|-h|--help)
    echo "Usage: $(basename "$0") <backup|list|restore|cleanup|status|setup>"
    echo "  backup [full|workspace|skills|settings]  Create backup (default: full)"
    echo "  list                               List local (and cloud) backups"
    echo "  restore <name> [--dry-run] [--yes] Restore from local or cloud"
    echo "  cleanup                            Prune old local + remote backups"
    echo "  status                             Show config and deps"
    echo "  setup                              Setup guide + connection test" ;;
  *) die "unknown: $cmd" ;;
esac
```

