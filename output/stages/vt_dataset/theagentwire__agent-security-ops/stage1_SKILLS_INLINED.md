---
name: agent-security-ops
description: "Stop leaking secrets. Pre-commit hooks + 10-point scans + cron monitoring. Agent-ops security in one command. By The Agent Wire (theagentwire.ai)"
homepage: https://theagentwire.ai
metadata: { "openclaw": { "emoji": "🔒" } }
---

# agent-security-ops

Security hardening for solopreneur repos. One command to set up pre-commit hooks, secret scanning, and continuous monitoring.

## ⚠️ Important: `--no-verify` Bypass Warning

> **The pre-commit hook can be bypassed** with `git commit --no-verify`. This skips ALL hooks including secret scanning.
>
> **Recommendations:**
> 1. **Never use `--no-verify` unless you've manually verified no secrets are staged**
> 2. **Set up CI-side scanning as backup** — add TruffleHog to your GitHub Actions / CI pipeline so secrets are caught even if hooks are bypassed
> 3. **Run `scan.sh` after any `--no-verify` commit** to verify nothing slipped through
>
> The hook is fail-closed: if TruffleHog is not found, commits are **blocked** (not silently allowed).

## Quick Start

```bash
bash skills/agent-security-ops/scripts/setup.sh /path/to/repo
```

This will:
1. Install TruffleHog (pinned version with SHA256 checksum verification, override with `TRUFFLEHOG_VERSION` env var)
2. Set up a fail-closed pre-commit hook that blocks secrets (scans staged changes)
3. Harden `.gitignore` with common secret patterns (including `.security-ops/`, `.terraform/`)
4. Run initial secret scan (git history + filesystem for untracked files)

## What You'll See

**setup.sh output:**
```
agent-security-ops: Setting up /Users/you/my-project
✓ TruffleHog already installed (3.88.0)
✓ Pre-commit hook installed
→ Added 2 patterns to .gitignore: .security-ops/ .terraform/
→ Running initial secret scan...
✓ Initial scan: clean
→ Running filesystem scan (untracked files)...
✓ Filesystem scan: clean

Setup complete:
  • Installed pre-commit hook
  • Hardened .gitignore (+2 patterns)
  • Initial scan: clean
  💡 More agent-ops at theagentwire.ai
```

**scan.sh summary (stderr):**
```
--- TruffleHog Secret Scan ---
✓ No secrets found

--- TruffleHog Filesystem Scan ---
✓ No secrets in untracked files

--- Pattern Grep Scan ---
⚠ Found 2 high-confidence secret pattern(s)
./config.js:3:  apiKey: "sk-proj-abc123..."
✓ No low-confidence patterns

--- Summary ---
⚠ Total: 2 (secrets=0[0 verified], fs=0, patterns=2[+0 low], ...)
```

## Commands

All scripts support `--help` and `--version` flags.

### setup.sh — One-time repo hardening
```bash
bash scripts/setup.sh [/path/to/repo]
bash scripts/setup.sh --fix-ssh /path/to/repo   # also fix SSH permissions
```
Idempotent. Safe to run multiple times. Defaults to current directory. Existing pre-commit hooks are preserved (appended to, not overwritten).

### scan.sh — Full security scan
```bash
# JSON report to stdout, human summary to stderr
bash scripts/scan.sh [/path/to/repo]

# Save report
bash scripts/scan.sh /path/to/repo > report.json
```

Checks:
- **Secrets**: TruffleHog — all secrets found (verified ones highlighted)
- **Filesystem**: TruffleHog filesystem scan for untracked/working files
- **Pattern grep (high-confidence)**: AWS, GitHub, Anthropic, Slack, OpenAI, Stripe, Google, Twilio, SendGrid, npm, Vault, private keys
- **Pattern grep (low-confidence)**: Database URLs, password/secret assignments, bearer tokens, Firebase, Supabase, JWTs
- **`.gitignore` audit**: Uses `git check-ignore` to verify patterns work
- **Dependency audit**: `npm audit` / `pip audit` (results in JSON output)
- **File permissions**: Finds world-readable `.env`, `.pem`, `.key`, credential files
- **Open ports**: Lists listening ports, flags unexpected ones (note: may need sudo on macOS)
- **Environment secrets**: Scans shell profiles for hardcoded keys/tokens
- **Loose `.env` files**: Checks `$HOME`, Desktop, Downloads for `.env` files (warning only, not counted as repo findings)
- **Docker secrets**: Checks Dockerfiles and compose files for hardcoded secrets
- **SSH audit**: Verifies `~/.ssh` permissions (report only — use `setup.sh --fix-ssh` to fix)
- **Git remotes**: Flags insecure HTTP remotes, checks GitHub repo visibility

### monitor.sh — Cron-friendly monitoring
```bash
bash scripts/monitor.sh [/path/to/repo]
```

Content-based delta detection (hashes scan results, not just counts). Exits 1 on any change, 0 if unchanged. Uses atomic file writes and flock-based locking to prevent concurrent runs.

## Cron Integration

```bash
# Check every hour, alert on new findings
0 * * * * bash /path/to/skills/agent-security-ops/scripts/monitor.sh /path/to/repo || notify "Security scan changed"
```

## Found Something?

| Finding | What to Do |
|---------|-----------|
| **Verified secret in git** | Rotate the credential immediately. Use `git filter-repo` or BFG to remove from history. |
| **Unverified secret in git** | Investigate — may be a false positive or an expired credential. Still consider rotating. |
| **Pattern match (high-confidence)** | Move to `.env` file or secret manager. Verify it's in `.gitignore`. |
| **Pattern match (low-confidence)** | Review manually — may be a false positive. Check if it's a real credential. |
| **Missing .gitignore pattern** | Run `setup.sh` again — it adds missing patterns. |
| **World-readable sensitive file** | `chmod 600 <file>` — restrict to owner only. |
| **Unexpected open port** | Identify the process (`lsof -i :<port>`), stop if unnecessary. |
| **Env secret in shell profile** | Move to `.env` file or `op run` (1Password). Remove `export` line. |
| **Docker hardcoded secret** | Use Docker secrets, env vars with `${VAR}` syntax, or `.env` file. |
| **SSH permission issue** | Run `setup.sh --fix-ssh` or manually `chmod 700 ~/.ssh && chmod 600 ~/.ssh/id_*`. |
| **HTTP git remote** | `git remote set-url origin git@github.com:user/repo.git` |
| **Public repo detected** | If unintentional: `gh repo edit --visibility private` |

## Limitations

- **Grep ≠ AST analysis**: Pattern matching catches literal strings, not obfuscated or dynamically constructed secrets.
- **No SAST/DAST**: This is not a replacement for static/dynamic application security testing.
- **IaC limited to Docker**: No Terraform, Kubernetes, or CloudFormation scanning beyond basic grep patterns on `.tf`/`.tfvars`.
- **TruffleHog verification**: Verification depends on service availability — if an API is down, a real secret may show as "unverified." That's why we now scan all secrets, not just verified ones.
- **Port scanning**: Only detects currently listening ports, not firewall rules or network exposure. May need sudo on macOS for full process info.
- **`$HOME` .env scan**: Checks outside repo scope as a convenience — findings are warnings only, not counted as repo findings.

## What It Scans

| Category | Tool | Coverage |
|----------|------|----------|
| Secrets in code | TruffleHog | Current files + full git history (all, verified highlighted) |
| Filesystem secrets | TruffleHog | Untracked/working directory files |
| Secret patterns (high) | grep | 20+ providers (AWS, GitHub, Anthropic, Slack, Stripe, etc.) |
| Secret patterns (low) | grep | DB URLs, passwords, bearer tokens, Firebase, Supabase, JWTs |
| .gitignore | git check-ignore | `.env*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, credentials, keystores, `.terraform/` |
| Dependencies | npm/pip audit | Known CVEs in packages |
| Permissions | find | World-readable sensitive files |
| Open Ports | lsof/ss | Unexpected listening services |
| Env Secrets | grep | Hardcoded secrets in shell profiles, loose .env files (warning) |
| Docker Secrets | grep | Hardcoded secrets in Dockerfiles and compose files |
| SSH Audit | stat | Permission checks on ~/.ssh, keys, config |
| Git Remotes | git/gh | Insecure HTTP remotes, public repo detection |

## Security Model

- **Binary verification**: TruffleHog downloaded with SHA256 checksum verification against official release checksums
- **Fail-closed hook**: Missing TruffleHog blocks commits (not silently passes)
- **No brew fallback**: Only verified direct download to prevent supply chain attacks
- **Version pinning**: `TRUFFLEHOG_VERSION` validated as semver before use
- **Self-exclusion**: Scripts exclude themselves from grep scans via content marker

## Reference Files

- `references/patterns.md` — Regex patterns for all detected secret types, marked as ✅ scanned or 📖 reference only.

## Dependencies

- `git`, `grep`, `find` (standard)
- `trufflehog` (installed by setup.sh, pinned version with checksum verification)
- `jq` (optional — produces properly escaped JSON; without it, falls back to shell-based escaping which may break on unusual filenames/content)

---

Built by [The Agent Wire](https://theagentwire.ai) — a weekly newsletter about AI agents for solopreneurs.
Star ⭐ this skill if it saved you from leaking a secret.

---

## FAQ

**What is this skill?**
Agent Security Ops installs pre-commit hooks and runs 10-point security scans to prevent AI agents from leaking secrets. Catches API keys, tokens, passwords, and credentials before they reach git history.

**What problem does it solve?**
AI agents generate and handle credentials constantly — API keys, tokens, database URLs. Without guardrails, these end up in commits, logs, or chat messages. This skill adds automated scanning at commit-time and on-demand.

**What are the requirements?**
Bash, git, and TruffleHog (installed automatically). Works on macOS and Linux. No API keys or external services needed.

**What does the 10-point scan check?**
Git staged files, environment files (.env), config files, recent git history, high-entropy strings, known secret patterns, AWS/GCP/Azure credentials, private keys, database URLs, and API tokens.

**Does it work with any AI agent framework?**
Yes. It's framework-agnostic — operates at the git and filesystem level. Works with OpenClaw, Claude Code, Cursor, Aider, or any tool that writes files.

**Can it run on a schedule?**
Yes. Pair it with a cron job for periodic scans of your workspace. The scan outputs a structured report suitable for automated monitoring.

## [Additional Markdown]

### references/patterns.md

# Secret Patterns Reference

Regex patterns for grep-based secret detection. Supplements TruffleHog for quick scans.

**Legend:** ✅ scanned (high-confidence) | ⚡ scanned (low-confidence) | 📖 reference only (TruffleHog or manual check)

## AWS

| Pattern | Regex | Status |
|---------|-------|--------|
| AWS Access Key ID | `AKIA[0-9A-Z]{16}` | ✅ scanned |
| AWS Secret Access Key | `(?i)aws_secret_access_key\s*[=:]\s*[A-Za-z0-9/+=]{40}` | 📖 reference only |
| AWS Secret Key (near AKIA) | `AKIA[0-9A-Z]{16}[^A-Za-z0-9][A-Za-z0-9/+=]{40}` | ⚡ low-confidence |

## GitHub

| Pattern | Regex | Status |
|---------|-------|--------|
| GitHub PAT (classic) | `ghp_[A-Za-z0-9]{36}` | ✅ scanned |
| GitHub PAT (fine-grained) | `github_pat_[A-Za-z0-9_]{82}` | ✅ scanned |
| GitHub OAuth | `gho_[A-Za-z0-9]{36}` | ✅ scanned |
| GitHub App Token | `ghu_[A-Za-z0-9]{36}` | ✅ scanned |
| GitHub App Install | `ghs_[A-Za-z0-9]{36}` | ✅ scanned |
| GitHub App Refresh | `ghr_[A-Za-z0-9]{36}` | ✅ scanned |

## Anthropic

| Pattern | Regex | Status |
|---------|-------|--------|
| Anthropic API Key | `sk-ant-[A-Za-z0-9_-]{20,}` | ✅ scanned |

## Slack

| Pattern | Regex | Status |
|---------|-------|--------|
| Slack Bot Token | `xoxb-[0-9]{10,}-[0-9]{10,}-[A-Za-z0-9]{24}` | ✅ scanned |
| Slack User Token | `xoxp-[0-9]{10,}-[0-9]{10,}-[0-9]{10,}-[a-f0-9]{32}` | ✅ scanned |
| Slack Webhook | `https://hooks\.slack\.com/services/T[A-Z0-9]{8,}` | ✅ scanned |

## OpenAI

| Pattern | Regex | Status |
|---------|-------|--------|
| OpenAI API Key | `sk-[A-Za-z0-9]{20}T3BlbkFJ[A-Za-z0-9]{20}` | 📖 reference only |
| OpenAI Project Key | `sk-proj-[A-Za-z0-9_-]{80,}` | ✅ scanned |

## Stripe

| Pattern | Regex | Status |
|---------|-------|--------|
| Stripe Secret Key | `sk_live_[A-Za-z0-9]{24,}` | ✅ scanned |
| Stripe Publishable | `pk_live_[A-Za-z0-9]{24,}` | ✅ scanned |
| Stripe Restricted | `rk_live_[A-Za-z0-9]{24,}` | ✅ scanned |

## Google

| Pattern | Regex | Status |
|---------|-------|--------|
| Google API Key | `AIza[0-9A-Za-z_-]{35}` | ✅ scanned |
| Google OAuth Secret | `GOCSPX-[A-Za-z0-9_-]{28}` | ✅ scanned |

## Twilio

| Pattern | Regex | Status |
|---------|-------|--------|
| Twilio API Key | `SK[a-f0-9]{32}` | ✅ scanned |

## SendGrid

| Pattern | Regex | Status |
|---------|-------|--------|
| SendGrid API Key | `SG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}` | ✅ scanned |

## npm

| Pattern | Regex | Status |
|---------|-------|--------|
| npm Token | `npm_[A-Za-z0-9]{36}` | ✅ scanned |

## Telegram

| Pattern | Regex | Status |
|---------|-------|--------|
| Telegram Bot Token | `[0-9]{8,10}:[A-Za-z0-9_-]{35}` | 📖 reference only (moved from active scan — too many false positives without `bot` prefix context) |

## HashiCorp

| Pattern | Regex | Status |
|---------|-------|--------|
| Vault Token | `hvs\.[A-Za-z0-9_-]{24,}` | ✅ scanned |

## Database URLs

| Pattern | Regex | Status |
|---------|-------|--------|
| MongoDB Connection | `mongodb://[^ ]{10,}` | ⚡ low-confidence |
| PostgreSQL Connection | `postgres(ql)?://[^ ]{10,}` | ⚡ low-confidence |
| MySQL Connection | `mysql://[^ ]{10,}` | ⚡ low-confidence |
| Redis Connection | `redis://[^ ]{10,}` | ⚡ low-confidence |

## Firebase / Supabase

| Pattern | Regex | Status |
|---------|-------|--------|
| Firebase Config | `FIREBASE_[A-Z_]*=.{10,}` | ⚡ low-confidence |
| Supabase Key | `sbp_[A-Za-z0-9]{40,}` | ⚡ low-confidence |

## Generic

| Pattern | Regex | Status |
|---------|-------|--------|
| Private Key Header | `-----BEGIN (RSA \|EC \|DSA \|OPENSSH )?PRIVATE KEY-----` | ✅ scanned |
| Generic Secret Assignment | `(?i)(password\|secret\|token\|api_key\|apikey\|auth)\s*[=:]\s*['"][A-Za-z0-9+/=_-]{8,}['"]` | 📖 reference only |
| Password/Secret Assignment | `(password\|passwd\|secret)\s*[=:]\s*['"][^\s'"]{8,}['"]` | ⚡ low-confidence |
| Bearer Token | `[Bb]earer\s+[A-Za-z0-9_.~+/-]{20,}` | ⚡ low-confidence |
| JWT Token | `eyJhbGciOi[A-Za-z0-9_-]{20,}` | ⚡ low-confidence |
| Basic Auth | `(?i)basic\s+[A-Za-z0-9+/=]{20,}` | 📖 reference only |

## Environment Variables (Shell Profiles)

| Pattern | Regex | Status |
|---------|-------|--------|
| Hardcoded API Key | `export\s+\w*KEY\s*=\s*['"]?[A-Za-z0-9_-]+` | 📖 reference only (env audit) |
| Hardcoded Token | `export\s+\w*TOKEN\s*=\s*['"]?[A-Za-z0-9_-]+` | 📖 reference only (env audit) |
| Hardcoded Secret | `export\s+\w*SECRET\s*=\s*['"]?[A-Za-z0-9_-]+` | 📖 reference only (env audit) |
| Hardcoded Password | `export\s+\w*PASSWORD\s*=\s*['"]?[A-Za-z0-9_-]+` | 📖 reference only (env audit) |

Files to check: `~/.bashrc`, `~/.zshrc`, `~/.bash_profile`, `~/.profile`

## Docker

| Pattern | Regex | Status |
|---------|-------|--------|
| Dockerfile ENV Secret | `ENV\s+\w*(SECRET\|KEY\|TOKEN\|PASSWORD)\s*=` | 📖 reference only (docker audit) |
| Compose Hardcoded Secret | `(SECRET\|KEY\|TOKEN\|PASSWORD)\s*:\s*[^${]` (not a variable ref) | 📖 reference only (docker audit) |

Files to check: `Dockerfile*`, `docker-compose*.yml`, `docker-compose*.yaml`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "theagentwire",
  "slug": "agent-security-ops",
  "displayName": "Agent Security Ops",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1771807295984,
    "commit": "https://github.com/openclaw/skills/commit/45d582a77008b6364b2dd03e39d90239844ec729"
  },
  "history": [
    {
      "version": "1.1.3",
      "publishedAt": 1771714017496,
      "commit": "https://github.com/openclaw/skills/commit/a8bace1020385e2759084211273b9f9278500c24"
    },
    {
      "version": "1.1.2",
      "publishedAt": 1771698206505,
      "commit": "https://github.com/openclaw/skills/commit/40518cb4fb89fefa64dcec33e124dfdd9e9dd19c"
    }
  ]
}
```

### scripts/monitor.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# agent-security-ops: Cron-friendly monitoring (delta detection)
# MARKER:agent-security-ops
# Exit 0 = clean/no new findings | Exit 1 = new findings

SCRIPT_VERSION="1.1.0"

export PATH="$HOME/.local/bin:$PATH"

if [ -t 2 ]; then
  GREEN='\033[0;32m'; YELLOW='\033[0;33m'; BLUE='\033[0;34m'; NC='\033[0m'; BOLD='\033[1m'
else
  GREEN=''; YELLOW=''; BLUE=''; NC=''; BOLD=''
fi

log()  { printf "${GREEN}✓${NC} %s\n" "$1" >&2; }
warn() { printf "${YELLOW}⚠${NC} %s\n" "$1" >&2; }
info() { printf "${BLUE}→${NC} %s\n" "$1" >&2; }

# Parse flags
for arg in "$@"; do
  case "$arg" in
    --help|-h)
      cat >&2 <<'USAGE'
Usage: monitor.sh [OPTIONS] [/path/to/repo]

Cron-friendly delta detection. Exits 1 on changes, 0 if unchanged.
Creates .security-ops/ in the repo for state files (add to .gitignore).

Options:
  --help, -h    Show this help
  --version     Show version
USAGE
      exit 0
      ;;
    --version)
      echo "agent-security-ops monitor.sh v${SCRIPT_VERSION}" >&2
      exit 0
      ;;
  esac
done

REPO="${1:-.}"
REPO="$(cd "$REPO" && pwd)"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

STATE_DIR="$REPO/.security-ops"
LAST_SCAN="$STATE_DIR/last-scan.json"
LAST_HASH="$STATE_DIR/last-scan.hash"
LOCK_FILE="$STATE_DIR/monitor.lock"
mkdir -p "$STATE_DIR"

# [M2] flock-based locking to prevent concurrent runs
if command -v flock >/dev/null 2>&1; then
  exec 9>"$LOCK_FILE"
  if ! flock -n 9; then
    warn "Another monitor.sh instance is running (locked). Exiting."
    exit 0
  fi
else
  # macOS doesn't have flock — use mkdir-based lock
  if ! mkdir "$LOCK_FILE.d" 2>/dev/null; then
    # Check if stale (older than 10 minutes)
    if [ -d "$LOCK_FILE.d" ]; then
      lock_mtime=$(stat -f %m "$LOCK_FILE.d" 2>/dev/null || stat -c %Y "$LOCK_FILE.d" 2>/dev/null || echo 0)
      lock_age=$(( $(date +%s) - lock_mtime ))
      if [ "$lock_age" -gt 600 ]; then
        warn "Removing stale lock (${lock_age}s old)"
        rmdir "$LOCK_FILE.d" 2>/dev/null || true
        mkdir "$LOCK_FILE.d" 2>/dev/null || { warn "Lock contention. Exiting."; exit 0; }
      else
        warn "Another monitor.sh instance is running. Exiting."
        exit 0
      fi
    fi
  fi
  USING_MKDIR_LOCK=1
  trap 'rmdir "$LOCK_FILE.d" 2>/dev/null || true' EXIT
fi

info "Running security scan on $REPO..."

# [M2] Use mktemp for temp files
SCAN_TMP=$(mktemp)
cleanup() { rm -f "$SCAN_TMP"; [ "${USING_MKDIR_LOCK:-0}" = "1" ] && rmdir "$LOCK_FILE.d" 2>/dev/null || true; }
trap cleanup EXIT

"$SCRIPT_DIR/scan.sh" "$REPO" > "$SCAN_TMP"
current_scan=$(cat "$SCAN_TMP")

# Content-based delta: hash findings, stripping volatile fields
current_hash=$(echo "$current_scan" | grep -v '"timestamp"' | grep -v '"listeners"' | shasum -a 256 | cut -d' ' -f1)

if [ -f "$LAST_HASH" ]; then
  last_hash=$(cat "$LAST_HASH" 2>/dev/null || echo "")

  if [ "$current_hash" != "$last_hash" ]; then
    warn "Scan results changed (hash mismatch)"
    # Atomic writes via mktemp + mv
    tmp_scan=$(mktemp "$STATE_DIR/.last-scan.XXXXXX")
    echo "$current_scan" > "$tmp_scan"
    mv "$tmp_scan" "$LAST_SCAN"
    tmp_hash=$(mktemp "$STATE_DIR/.last-hash.XXXXXX")
    echo "$current_hash" > "$tmp_hash"
    mv "$tmp_hash" "$LAST_HASH"
    echo "$current_scan"
    exit 1
  else
    log "No change (hash match)"
  fi
else
  info "First scan — establishing baseline"
  current_total=$(echo "$current_scan" | grep -o '"total_findings": *[0-9]*' | grep -o '[0-9]*$' || echo 0)
  if [ "${current_total:-0}" -gt 0 ]; then
    warn "Baseline has $current_total finding(s)"
  else
    log "Baseline clean"
  fi
fi

# Atomic state writes
tmp_scan=$(mktemp "$STATE_DIR/.last-scan.XXXXXX")
echo "$current_scan" > "$tmp_scan"
mv "$tmp_scan" "$LAST_SCAN"
tmp_hash=$(mktemp "$STATE_DIR/.last-hash.XXXXXX")
echo "$current_hash" > "$tmp_hash"
mv "$tmp_hash" "$LAST_HASH"

echo "$current_scan"
exit 0
```

### scripts/scan.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# agent-security-ops: Full security scan
# MARKER:agent-security-ops
# stdout: JSON report | stderr: human-readable summary

SCRIPT_VERSION="1.1.0"

export PATH="$HOME/.local/bin:$PATH"

# Portable timeout: use coreutils timeout/gtimeout if available, otherwise perl
run_timeout() {
  local secs="$1"; shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$secs" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then
    gtimeout "$secs" "$@"
  else
    # Perl-based fallback (available on macOS and most Linux)
    perl -e 'alarm shift; exec @ARGV' "$secs" "$@"
  fi
}

if [ -t 2 ]; then
  GREEN='\033[0;32m'; YELLOW='\033[0;33m'; RED='\033[0;31m'; BLUE='\033[0;34m'; NC='\033[0m'; BOLD='\033[1m'
else
  GREEN=''; YELLOW=''; RED=''; BLUE=''; NC=''; BOLD=''
fi

log()     { printf "${GREEN}✓${NC} %s\n" "$1" >&2; }
warn()    { printf "${YELLOW}⚠${NC} %s\n" "$1" >&2; }
info()    { printf "${BLUE}→${NC} %s\n" "$1" >&2; }
section() { printf "\n${BOLD}--- %s ---${NC}\n" "$1" >&2; }

# Parse flags
for arg in "$@"; do
  case "$arg" in
    --help|-h)
      cat >&2 <<'USAGE'
Usage: scan.sh [OPTIONS] [/path/to/repo]

Full security scan. JSON report to stdout, human summary to stderr.

Options:
  --help, -h    Show this help
  --version     Show version

Note: Open port scan may require sudo on macOS for full process info.
Note: $HOME .env file check scans outside repo scope (warns only, not counted as repo findings).
USAGE
      exit 0
      ;;
    --version)
      echo "agent-security-ops scan.sh v${SCRIPT_VERSION}" >&2
      exit 0
      ;;
  esac
done

count_lines() {
  local input="${1:-}"
  if [ -z "$input" ]; then echo 0; return; fi
  echo "$input" | grep -c . 2>/dev/null || echo 0
}

# [M1] Improved JSON escaping — handles newlines, CRs, tabs, backslashes, quotes
json_escape_str() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g' -e 's/	/\\t/g' | tr -d '\r' | tr '\n' ' '
}

REPO="${1:-.}"
REPO="$(cd "$REPO" && pwd)"

if [ ! -d "$REPO/.git" ]; then
  printf "${RED}✗${NC} Not a git repository: %s\n" "$REPO" >&2
  exit 1
fi

cd "$REPO"

if ! command -v jq >/dev/null 2>&1; then
  warn "jq not found — JSON output may be malformed on unusual content. Install: https://jqlang.github.io/jq/"
fi

trufflehog_count=0
trufflehog_verified=0
fs_count=0
grep_count=0
grep_out=""
gitignore_missing_arr=()
perm_count=0
perm_out=""

# --- 1. TruffleHog ---
# [C3] Scan ALL secrets, mark verified ones specially
section "TruffleHog Secret Scan"
if command -v trufflehog >/dev/null 2>&1; then
  trufflehog_out=$(run_timeout 300 trufflehog git "file://$REPO" --no-update --json 2>/dev/null) || true
  if [ -n "$trufflehog_out" ]; then
    trufflehog_count=$(echo "$trufflehog_out" | grep -c '"SourceMetadata"' || true)
    trufflehog_count=$((trufflehog_count + 0))
    trufflehog_verified=$(echo "$trufflehog_out" | grep -c '"Verified":true' || true)
    trufflehog_verified=$((trufflehog_verified + 0))
  fi
  if [ "$trufflehog_count" -gt 0 ]; then
    warn "Found $trufflehog_count secret(s) ($trufflehog_verified verified)"
  else
    log "No secrets found"
  fi

  # [M5] Filesystem scan for untracked files
  section "TruffleHog Filesystem Scan"
  fs_out=$(run_timeout 120 trufflehog filesystem "$REPO" --no-update --json 2>/dev/null) || true
  if [ -n "$fs_out" ]; then
    fs_count=$(echo "$fs_out" | grep -c '"SourceMetadata"' || true)
    fs_count=$((fs_count + 0))
  fi
  if [ "$fs_count" -gt 0 ]; then
    warn "Found $fs_count secret(s) in filesystem (untracked files)"
  else
    log "No secrets in untracked files"
  fi
else
  warn "TruffleHog not installed — run setup.sh first"
fi

# --- 2. Grep patterns (synced with patterns.md) ---
# [B2] --exclude-dir=.git everywhere
# [H3] Telegram bot token moved to reference-only (too many false positives)
# [H4] Added: AWS secret keys, password=/secret=, bearer tokens, database URLs, Firebase, Supabase
# [B4] Exclude .env.example files
section "Pattern Grep Scan"

# High-confidence patterns
GREP_PAT='AKIA[0-9A-Z]{16}'
GREP_PAT="$GREP_PAT"'|ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{82}'
GREP_PAT="$GREP_PAT"'|gho_[A-Za-z0-9]{36}|ghu_[A-Za-z0-9]{36}|ghs_[A-Za-z0-9]{36}|ghr_[A-Za-z0-9]{36}'
GREP_PAT="$GREP_PAT"'|xoxb-[0-9]{10,}-[0-9]{10,}|xoxp-[0-9]{10,}'
GREP_PAT="$GREP_PAT"'|sk-proj-[A-Za-z0-9_-]{80,}'
GREP_PAT="$GREP_PAT"'|sk_live_[A-Za-z0-9]{24,}|pk_live_[A-Za-z0-9]{24,}|rk_live_[A-Za-z0-9]{24,}'
GREP_PAT="$GREP_PAT"'|AIza[0-9A-Za-z_-]{35}|GOCSPX-[A-Za-z0-9_-]{28}'
GREP_PAT="$GREP_PAT"'|-----BEGIN [A-Z ]*PRIVATE KEY-----'
GREP_PAT="$GREP_PAT"'|sk-ant-[A-Za-z0-9_-]{20,}'
GREP_PAT="$GREP_PAT"'|https://hooks\.slack\.com/services/T[A-Z0-9]{8,}'
GREP_PAT="$GREP_PAT"'|SK[a-f0-9]{32}'
GREP_PAT="$GREP_PAT"'|SG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}'
GREP_PAT="$GREP_PAT"'|npm_[A-Za-z0-9]{36}'
GREP_PAT="$GREP_PAT"'|hvs\.[A-Za-z0-9_-]{24,}'

# [H4] Low-confidence patterns (added)
LOW_PAT='(mongodb|postgres|postgresql|mysql|redis)://[^ ]{10,}'
LOW_PAT="$LOW_PAT"'|(password|passwd|secret)\s*[=:]\s*['\''"][^\s'\''\"]{8,}['\''"]'
LOW_PAT="$LOW_PAT"'|[Bb]earer\s+[A-Za-z0-9_.~+/-]{20,}'
LOW_PAT="$LOW_PAT"'|AKIA[0-9A-Z]{16}[^A-Za-z0-9][A-Za-z0-9/+=]{40}'
LOW_PAT="$LOW_PAT"'|FIREBASE_[A-Z_]*=.{10,}'
LOW_PAT="$LOW_PAT"'|sbp_[A-Za-z0-9]{40,}'
LOW_PAT="$LOW_PAT"'|eyJhbGciOi[A-Za-z0-9_-]{20,}'

# [M3] Self-exclusion: exclude by marker and multiple path patterns
grep_out=$(grep -rEn --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.venv \
  --exclude-dir=venv --exclude-dir=__pycache__ --exclude-dir=.security-ops \
  --exclude='*.example' --exclude='.env.example' --exclude='.env.*.example' \
  "$GREP_PAT" \
  --include='*.js' --include='*.ts' --include='*.py' --include='*.rb' \
  --include='*.go' --include='*.java' --include='*.yaml' --include='*.yml' \
  --include='*.json' --include='*.toml' --include='*.ini' --include='*.cfg' \
  --include='*.conf' --include='*.sh' --include='*.env' --include='*.env.local' \
  --include='*.tf' --include='*.tfvars' --include='*.properties' --include='*.xml' \
  --include='*.md' --include='*.txt' \
  --include='Makefile' --include='Procfile' --include='Vagrantfile' \
  . 2>/dev/null | \
  grep -v 'MARKER:agent-security-ops' | \
  grep -v 'patterns\.md' || true)

grep_count=$(count_lines "$grep_out")

# Low-confidence scan
low_grep_out=$(grep -rEn --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.venv \
  --exclude-dir=venv --exclude-dir=__pycache__ --exclude-dir=.security-ops \
  --exclude='*.example' --exclude='.env.example' --exclude='.env.*.example' \
  "$LOW_PAT" \
  --include='*.js' --include='*.ts' --include='*.py' --include='*.rb' \
  --include='*.go' --include='*.java' --include='*.yaml' --include='*.yml' \
  --include='*.json' --include='*.toml' --include='*.ini' --include='*.cfg' \
  --include='*.conf' --include='*.sh' --include='*.env' --include='*.env.local' \
  --include='*.tf' --include='*.tfvars' \
  . 2>/dev/null | \
  grep -v 'MARKER:agent-security-ops' | \
  grep -v 'patterns\.md' || true)

low_grep_count=$(count_lines "$low_grep_out")

if [ "$grep_count" -gt 0 ]; then
  warn "Found $grep_count high-confidence secret pattern(s)"
  echo "$grep_out" | head -20 >&2
else
  log "No high-confidence secret patterns in source"
fi

if [ "$low_grep_count" -gt 0 ]; then
  warn "Found $low_grep_count low-confidence pattern(s) (review manually)"
  echo "$low_grep_out" | head -10 >&2
else
  log "No low-confidence patterns"
fi

# --- 3. .gitignore audit ---
# [M6] Use git check-ignore
section ".gitignore Audit"
REQUIRED=('.env' '.env.local' 'test.pem' 'test.key' 'id_rsa' 'test.p12' 'test.pfx' 'credentials.json' 'token.json' 'service-account-test.json' 'test.keystore' '.terraform/')
REQUIRED_LABELS=('.env*' '*.pem' '*.key' 'id_rsa*' '*.p12' '*.pfx' 'credentials.json' 'token.json' 'service-account*.json' '*.keystore' '.terraform/')

if [ -f .gitignore ]; then
  idx=0
  for testfile in "${REQUIRED[@]}"; do
    if ! git check-ignore -q "$testfile" 2>/dev/null; then
      gitignore_missing_arr+=("${REQUIRED_LABELS[$idx]}")
    fi
    idx=$((idx + 1))
  done
  if [ "${#gitignore_missing_arr[@]}" -gt 0 ]; then
    warn "Missing from .gitignore: ${gitignore_missing_arr[*]}"
  else
    log ".gitignore covers all recommended patterns"
  fi
else
  warn "No .gitignore found"
  gitignore_missing_arr=("${REQUIRED_LABELS[@]}")
fi

# --- 4. Dependency audit ---
section "Dependency Audit"
npm_vulns=0
pip_vulns=0

if [ -f package.json ] && command -v npm >/dev/null 2>&1; then
  info "Running npm audit..."
  npm_json=$(npm audit --json 2>/dev/null || true)
  npm_vulns_raw=$(echo "$npm_json" | grep -o '"total":[0-9]*' | head -1 | cut -d: -f2 || true)
  npm_vulns=$((${npm_vulns_raw:-0} + 0))
  if [ "$npm_vulns" -gt 0 ]; then
    warn "npm: $npm_vulns vulnerability(ies)"
  else
    log "npm audit: clean"
  fi
fi

if [ -f requirements.txt ] && command -v pip-audit >/dev/null 2>&1; then
  info "Running pip audit..."
  pip_json=$(pip-audit -r requirements.txt --format json 2>/dev/null || true)
  pip_vulns_raw=$(echo "$pip_json" | grep -c '"name"' || true)
  pip_vulns=$((${pip_vulns_raw:-0} + 0))
  if [ "$pip_vulns" -gt 0 ]; then
    warn "pip: $pip_vulns vulnerability(ies)"
  else
    log "pip audit: clean"
  fi
fi

# --- 5. File permissions ---
section "File Permissions"
perm_out=$(find . -maxdepth 3 \
  \( -name '*.pem' -o -name '*.key' -o -name '*.p12' -o -name '*.pfx' \
     -o -name 'id_rsa*' -o -name '*.keystore' -o -name '.env*' \
     -o -name 'credentials.json' -o -name 'token.json' \) \
  -not -name '*.example' \
  -perm -o+r 2>/dev/null || true)

perm_count=$(count_lines "$perm_out")

if [ "$perm_count" -gt 0 ]; then
  warn "$perm_count world-readable sensitive file(s)"
  echo "$perm_out" >&2
else
  log "No world-readable sensitive files"
fi

# --- 6. Open Port Scan ---
# [B3] Note: on macOS, lsof may need sudo for full process info on ports owned by other users
section "Open Port Scan"
open_ports_out=""
open_ports_count=0
open_ports_unexpected=""
unexpected_arr=()
COMMON_PORTS="22 80 443 3000 5173 8080"

if [ "$(uname -s)" = "Darwin" ]; then
  info "(Note: some port info may require sudo on macOS)"
  open_ports_out=$(lsof -i -P -n 2>/dev/null | grep LISTEN || true)
elif command -v ss >/dev/null 2>&1; then
  open_ports_out=$(ss -tlnp 2>/dev/null || true)
else
  warn "No port scan tool available (need lsof or ss)"
fi

if [ -n "$open_ports_out" ]; then
  open_ports_count=$(count_lines "$open_ports_out")
  if [ "$(uname -s)" = "Darwin" ]; then
    port_list=$(echo "$open_ports_out" | awk '{print $9}' | grep -oE '[0-9]+$' | sort -un || true)
  else
    port_list=$(echo "$open_ports_out" | grep -oE ':([0-9]+)' | sed 's/://' | sort -un || true)
  fi
  for port in $port_list; do
    is_common=0
    for cp in $COMMON_PORTS; do
      if [ "$port" = "$cp" ]; then is_common=1; break; fi
    done
    if [ "$is_common" -eq 0 ]; then
      unexpected_arr+=("$port")
    fi
  done
  if [ "${#unexpected_arr[@]}" -gt 0 ]; then
    open_ports_unexpected=$(printf '%s,' "${unexpected_arr[@]}" | sed 's/,$//')
    warn "Unexpected listening ports: $open_ports_unexpected"
  else
    log "All listening ports are common"
  fi
  if [ "$(uname -s)" = "Darwin" ]; then
    echo "$open_ports_out" | awk '{printf "  %s → %s\n", $1, $9}' | sort -u | head -20 >&2
  else
    echo "$open_ports_out" | head -20 >&2
  fi
else
  log "No listening ports detected"
fi

# --- 7. Environment Variable Audit ---
# [POLISH] $HOME .env scan is outside repo scope — warn only, don't count as repo findings
section "Environment Variable Audit"
env_secrets_out=""
env_files_out=""
env_secrets_count=0
env_files_warning_count=0

ENV_SECRET_PAT='export[[:space:]]+([-_A-Za-z0-9]*(KEY|TOKEN|SECRET|PASSWORD))[[:space:]]*='
for rcfile in "$HOME/.bashrc" "$HOME/.zshrc" "$HOME/.bash_profile" "$HOME/.profile"; do
  if [ -f "$rcfile" ]; then
    hits=$(grep -En "$ENV_SECRET_PAT" "$rcfile" 2>/dev/null || true)
    if [ -n "$hits" ]; then
      env_secrets_out="${env_secrets_out}${rcfile}:${hits}
"
    fi
  fi
done

for dir in "$HOME" "$HOME/Desktop" "$HOME/Downloads"; do
  if [ -d "$dir" ]; then
    found=$(find "$dir" -maxdepth 1 -name '.env*' -not -name '*.example' -type f 2>/dev/null || true)
    if [ -n "$found" ]; then
      env_files_out="${env_files_out}${found}
"
    fi
  fi
done

env_secrets_count=$(count_lines "$env_secrets_out")
env_files_warning_count=$(count_lines "$env_files_out")

if [ "$env_secrets_count" -gt 0 ]; then
  warn "Found $env_secrets_count hardcoded secret(s) in shell profiles"
  echo "$env_secrets_out" | head -10 >&2
fi
if [ "$env_files_warning_count" -gt 0 ]; then
  warn "Found $env_files_warning_count loose .env file(s) outside repo (warning only, not counted as repo findings)"
  echo "$env_files_out" | head -10 >&2
fi
if [ "$env_secrets_count" -eq 0 ] && [ "$env_files_warning_count" -eq 0 ]; then
  log "No hardcoded secrets in shell profiles or loose .env files"
fi

# --- 8. Docker Secret Check ---
section "Docker Secret Check"
docker_secrets_out=""
docker_secrets_count=0

DOCKER_SECRET_PAT='ENV[[:space:]]+([-_A-Za-z0-9]*(SECRET|KEY|TOKEN|PASSWORD))[[:space:]]*='
dockerfiles=$(find "$REPO" -maxdepth 3 -name 'Dockerfile*' -type f 2>/dev/null || true)
compose_files=$(find "$REPO" -maxdepth 3 \( -name 'docker-compose*.yml' -o -name 'docker-compose*.yaml' \) -type f 2>/dev/null || true)

if [ -n "$dockerfiles" ] || [ -n "$compose_files" ]; then
  if [ -n "$dockerfiles" ]; then
    while IFS= read -r df; do
      hits=$(grep -En "$DOCKER_SECRET_PAT" "$df" 2>/dev/null || true)
      if [ -n "$hits" ]; then
        docker_secrets_out="${docker_secrets_out}${df}:${hits}
"
      fi
    done <<< "$dockerfiles"
  fi

  if [ -n "$compose_files" ]; then
    while IFS= read -r cf; do
      hits=$(grep -En '(SECRET|KEY|TOKEN|PASSWORD)[[:space:]]*:[[:space:]]*[^${\s]' "$cf" 2>/dev/null | grep -v '\${' || true)
      if [ -n "$hits" ]; then
        docker_secrets_out="${docker_secrets_out}${cf}:${hits}
"
      fi
    done <<< "$compose_files"
  fi

  docker_secrets_count=$(count_lines "$docker_secrets_out")
  if [ "$docker_secrets_count" -gt 0 ]; then
    warn "Found $docker_secrets_count Docker secret issue(s)"
    echo "$docker_secrets_out" | head -10 >&2
  else
    log "No hardcoded secrets in Docker files"
  fi
else
  log "No Docker files found — skipping"
fi

# --- 9. SSH Config Check ---
section "SSH Config Audit"
ssh_issues=""
ssh_issue_count=0

if [ -d "$HOME/.ssh" ]; then
  ssh_dir_perms=$(stat -f '%Lp' "$HOME/.ssh" 2>/dev/null || stat -c '%a' "$HOME/.ssh" 2>/dev/null || true)
  if [ -n "$ssh_dir_perms" ] && [ "$ssh_dir_perms" != "700" ] && [ "$ssh_dir_perms" != "600" ]; then
    ssh_issues="${ssh_issues}~/.ssh has permissions $ssh_dir_perms (should be 700)
"
  fi

  if [ -f "$HOME/.ssh/config" ]; then
    cfg_perms=$(stat -f '%Lp' "$HOME/.ssh/config" 2>/dev/null || stat -c '%a' "$HOME/.ssh/config" 2>/dev/null || true)
    if [ -n "$cfg_perms" ] && [ "$cfg_perms" != "600" ] && [ "$cfg_perms" != "644" ]; then
      ssh_issues="${ssh_issues}~/.ssh/config has permissions $cfg_perms (should be 600)
"
    fi
  fi

  for keyfile in "$HOME/.ssh"/id_*; do
    [ -f "$keyfile" ] || continue
    case "$keyfile" in *.pub) continue ;; esac
    key_perms=$(stat -f '%Lp' "$keyfile" 2>/dev/null || stat -c '%a' "$keyfile" 2>/dev/null || true)
    if [ -n "$key_perms" ] && [ "$key_perms" != "600" ]; then
      ssh_issues="${ssh_issues}$keyfile has permissions $key_perms (should be 600)
"
    fi
  done

  if [ -f "$HOME/.ssh/authorized_keys" ]; then
    ak_count=$(wc -l < "$HOME/.ssh/authorized_keys" | tr -d ' ')
    if [ "$ak_count" -gt 0 ]; then
      info "authorized_keys has $ak_count key(s)"
    fi
  fi

  ssh_issue_count=$(count_lines "$ssh_issues")
  if [ "$ssh_issue_count" -gt 0 ]; then
    warn "Found $ssh_issue_count SSH permission issue(s) — run setup.sh --fix-ssh to fix"
    echo "$ssh_issues" >&2
  else
    log "SSH config and permissions OK"
  fi
else
  log "No ~/.ssh directory found"
fi

# --- 10. Git Remote Audit ---
section "Git Remote Audit"
git_remote_issues=""
git_remote_count=0
git_remotes_raw=$(git -C "$REPO" remote -v 2>/dev/null || true)

if [ -n "$git_remotes_raw" ]; then
  http_remotes=$(echo "$git_remotes_raw" | grep -E 'http://' || true)
  if [ -n "$http_remotes" ]; then
    git_remote_issues="${git_remote_issues}Insecure HTTP remotes:
${http_remotes}
"
  fi

  if command -v gh >/dev/null 2>&1; then
    public_repos=""
    repo_slugs=$(echo "$git_remotes_raw" | grep -oE 'github\.com[:/]([^/]+/[^/.]+)' | sed 's|github.com[:/]||' | sort -u || true)
    for slug in $repo_slugs; do
      visibility=$(gh api "repos/$slug" --jq '.visibility' 2>/dev/null || true)
      if [ "$visibility" = "public" ]; then
        public_repos="${public_repos}$slug (public)
"
      fi
    done
    if [ -n "$public_repos" ]; then
      git_remote_issues="${git_remote_issues}Public repos:
${public_repos}"
    fi
  fi

  git_remote_count=$(count_lines "$git_remote_issues")
  if [ "$git_remote_count" -gt 0 ]; then
    warn "Found $git_remote_count git remote issue(s)"
    echo "$git_remote_issues" >&2
  else
    log "Git remotes look clean"
  fi
  echo "$git_remotes_raw" | awk '/(fetch)/' | head -10 >&2
else
  log "No git remotes configured"
fi

# --- JSON report (stdout) ---
# [M1] Use jq for all JSON construction where available

build_json_array() {
  local input="$1"
  local max="${2:-50}"
  if [ -z "$input" ]; then echo "[]"; return; fi
  if command -v jq >/dev/null 2>&1; then
    echo "$input" | grep -v '^$' | head -"$max" | jq -R . | jq -s .
  else
    local result="["
    local first=1
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      local escaped
      escaped=$(json_escape_str "$line")
      if [ "$first" -eq 1 ]; then
        result="${result}\"${escaped}\""
        first=0
      else
        result="${result},\"${escaped}\""
      fi
    done <<< "$(echo "$input" | head -"$max")"
    echo "${result}]"
  fi
}

missing_json="[]"
if [ "${#gitignore_missing_arr[@]}" -gt 0 ]; then
  if command -v jq >/dev/null 2>&1; then
    missing_json=$(printf '%s\n' "${gitignore_missing_arr[@]}" | jq -R . | jq -s .)
  else
    missing_json=$(printf '"%s",' "${gitignore_missing_arr[@]}" | sed 's/,$//')
    missing_json="[$missing_json]"
  fi
fi

grep_json=$(build_json_array "$grep_out" 50)
low_grep_json=$(build_json_array "$low_grep_out" 50)
perm_json=$(build_json_array "$perm_out" 50)
open_ports_json=$(build_json_array "$open_ports_out" 50)
env_secrets_json=$(build_json_array "${env_secrets_out}" 20)
env_files_json=$(build_json_array "${env_files_out}" 20)
docker_secrets_json=$(build_json_array "$docker_secrets_out" 20)
ssh_audit_json=$(build_json_array "$ssh_issues" 20)
git_remotes_json=$(build_json_array "$git_remotes_raw" 20)
git_remote_issues_json=$(build_json_array "$git_remote_issues" 20)

unexpected_ports_json="[]"
if [ "${#unexpected_arr[@]}" -gt 0 ]; then
  unexpected_ports_json="[$(printf '%s,' "${unexpected_arr[@]}" | sed 's/,$//')]"
fi

# env_files_warning_count NOT included in total (outside repo scope)
total_findings=$((trufflehog_count + fs_count + grep_count + ${#gitignore_missing_arr[@]} + perm_count + ssh_issue_count + git_remote_count + docker_secrets_count + env_secrets_count))

if command -v jq >/dev/null 2>&1; then
  jq -n \
    --arg repo "$REPO" \
    --arg ts "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
    --argjson th_count "$trufflehog_count" \
    --argjson th_verified "$trufflehog_verified" \
    --argjson fs_count "$fs_count" \
    --argjson grep_count "$grep_count" \
    --argjson grep_findings "$grep_json" \
    --argjson low_grep_count "$low_grep_count" \
    --argjson low_grep_findings "$low_grep_json" \
    --argjson missing "$missing_json" \
    --argjson perm_count "$perm_count" \
    --argjson perm_files "$perm_json" \
    --argjson ports_count "$open_ports_count" \
    --argjson ports_unexpected "$unexpected_ports_json" \
    --argjson ports_listeners "$open_ports_json" \
    --argjson env_count "$env_secrets_count" \
    --argjson env_findings "$env_secrets_json" \
    --argjson env_files_warnings "$env_files_json" \
    --argjson docker_count "$docker_secrets_count" \
    --argjson docker_findings "$docker_secrets_json" \
    --argjson ssh_count "$ssh_issue_count" \
    --argjson ssh_issues "$ssh_audit_json" \
    --argjson remotes "$git_remotes_json" \
    --argjson remote_issues "$git_remote_issues_json" \
    --argjson npm_vulns "$npm_vulns" \
    --argjson pip_vulns "$pip_vulns" \
    --argjson total "$total_findings" \
    '{
      repo: $repo, timestamp: $ts,
      trufflehog: {total_secrets: $th_count, verified_secrets: $th_verified},
      filesystem_scan: {secrets: $fs_count},
      grep_patterns: {high_confidence: {count: $grep_count, findings: $grep_findings}, low_confidence: {count: $low_grep_count, findings: $low_grep_findings}},
      gitignore: {missing_patterns: $missing},
      dependencies: {npm_vulns: $npm_vulns, pip_vulns: $pip_vulns},
      permissions: {world_readable_sensitive: $perm_count, files: $perm_files},
      open_ports: {count: $ports_count, unexpected: $ports_unexpected, listeners: $ports_listeners},
      env_secrets: {count: $env_count, findings: $env_findings, loose_env_files_warning: $env_files_warnings},
      docker_secrets: {count: $docker_count, findings: $docker_findings},
      ssh_audit: {issue_count: $ssh_count, issues: $ssh_issues},
      git_remotes: {remotes: $remotes, issues: $remote_issues},
      total_findings: $total
    }'
else
  cat <<EOF
{
  "repo": "$(json_escape_str "$REPO")",
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "trufflehog": {"total_secrets": $trufflehog_count, "verified_secrets": $trufflehog_verified},
  "filesystem_scan": {"secrets": $fs_count},
  "grep_patterns": {"high_confidence": {"count": $grep_count, "findings": $grep_json}, "low_confidence": {"count": $low_grep_count, "findings": $low_grep_json}},
  "gitignore": {"missing_patterns": $missing_json},
  "dependencies": {"npm_vulns": $npm_vulns, "pip_vulns": $pip_vulns},
  "permissions": {"world_readable_sensitive": $perm_count, "files": $perm_json},
  "open_ports": {"count": $open_ports_count, "unexpected": $unexpected_ports_json, "listeners": $open_ports_json},
  "env_secrets": {"count": $env_secrets_count, "findings": $env_secrets_json, "loose_env_files_warning": $env_files_json},
  "docker_secrets": {"count": $docker_secrets_count, "findings": $docker_secrets_json},
  "ssh_audit": {"issue_count": $ssh_issue_count, "issues": $ssh_audit_json},
  "git_remotes": {"remotes": $git_remotes_json, "issues": $git_remote_issues_json},
  "total_findings": $total_findings
}
EOF
fi

# Summary
section "Summary"
if [ "$total_findings" -eq 0 ]; then
  log "All clear — no findings"
else
  warn "Total: $total_findings (secrets=$trufflehog_count[$trufflehog_verified verified], fs=$fs_count, patterns=$grep_count[+$low_grep_count low], gitignore=${#gitignore_missing_arr[@]}, perms=$perm_count, env=${env_secrets_count}, docker=${docker_secrets_count}, ssh=${ssh_issue_count}, remotes=${git_remote_count})"
fi
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# agent-security-ops: One-command repo security setup
# MARKER:agent-security-ops

SCRIPT_VERSION="1.1.0"

# Colors (degrade gracefully)
if [ -t 2 ]; then
  GREEN='\033[0;32m'; YELLOW='\033[0;33m'; RED='\033[0;31m'; BLUE='\033[0;34m'; NC='\033[0m'; BOLD='\033[1m'
else
  GREEN=''; YELLOW=''; RED=''; BLUE=''; NC=''; BOLD=''
fi

log()  { printf "${GREEN}✓${NC} %s\n" "$1" >&2; }
warn() { printf "${YELLOW}⚠${NC} %s\n" "$1" >&2; }
err()  { printf "${RED}✗${NC} %s\n" "$1" >&2; }
info() { printf "${BLUE}→${NC} %s\n" "$1" >&2; }

export PATH="$HOME/.local/bin:$PATH"

# Portable timeout: use coreutils timeout/gtimeout if available, otherwise perl
run_timeout() {
  local secs="$1"; shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$secs" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then
    gtimeout "$secs" "$@"
  else
    # Perl-based fallback (available on macOS and most Linux)
    perl -e 'alarm shift; exec @ARGV' "$secs" "$@"
  fi
}

# Parse flags
FIX_SSH=0
REPO=""
for arg in "$@"; do
  case "$arg" in
    --fix-ssh) FIX_SSH=1 ;;
    --help|-h)
      cat >&2 <<'USAGE'
Usage: setup.sh [OPTIONS] [/path/to/repo]

Options:
  --fix-ssh     Also fix SSH key/config permissions
  --help, -h    Show this help
  --version     Show version

Environment:
  TRUFFLEHOG_VERSION   Pin trufflehog version (default: 3.88.0, must be semver)
USAGE
      exit 0
      ;;
    --version)
      echo "agent-security-ops setup.sh v${SCRIPT_VERSION}" >&2
      exit 0
      ;;
    *) REPO="$arg" ;;
  esac
done

REPO="${REPO:-.}"
REPO="$(cd "$REPO" && pwd)"

if [ ! -d "$REPO/.git" ]; then
  err "Not a git repository: $REPO"
  exit 1
fi

printf "${BOLD}agent-security-ops: Setting up %s${NC}\n" "$REPO" >&2
echo "" >&2
ACTIONS=()

# 1. Install TruffleHog
TRUFFLEHOG_VERSION="${TRUFFLEHOG_VERSION:-3.88.0}"

# [M4] Validate semver
if ! echo "$TRUFFLEHOG_VERSION" | grep -qE '^[0-9]+\.[0-9]+\.[0-9]+(-[A-Za-z0-9.]+)?$'; then
  err "Invalid TRUFFLEHOG_VERSION '$TRUFFLEHOG_VERSION' — must be semver (e.g. 3.88.0)"
  exit 1
fi

export PATH="$HOME/.local/bin:$PATH"
if command -v trufflehog >/dev/null 2>&1; then
  log "TruffleHog already installed ($(trufflehog --version 2>&1 || echo 'unknown'))"
else
  info "Installing TruffleHog v${TRUFFLEHOG_VERSION}..."
  ARCH="$(uname -m)"
  case "$ARCH" in
    x86_64) ARCH="amd64" ;;
    aarch64|arm64) ARCH="arm64" ;;
  esac
  OS="$(uname -s | tr '[:upper:]' '[:lower:]')"
  VERSION="$TRUFFLEHOG_VERSION"
  TMP="$(mktemp -d)"
  TARBALL="trufflehog_${VERSION}_${OS}_${ARCH}.tar.gz"
  URL="https://github.com/trufflesecurity/trufflehog/releases/download/v${VERSION}/${TARBALL}"
  CHECKSUMS_URL="https://github.com/trufflesecurity/trufflehog/releases/download/v${VERSION}/trufflehog_${VERSION}_checksums.txt"

  info "Downloading $URL"
  if ! curl -sfL "$URL" -o "$TMP/$TARBALL"; then
    rm -rf "$TMP"
    err "Failed to download TruffleHog tarball"
    exit 1
  fi

  # [C1] Checksum verification
  info "Verifying SHA256 checksum..."
  if ! curl -sfL "$CHECKSUMS_URL" -o "$TMP/checksums.txt"; then
    rm -rf "$TMP"
    err "Failed to download checksums file"
    exit 1
  fi

  EXPECTED_HASH=$(grep "$TARBALL" "$TMP/checksums.txt" | awk '{print $1}')
  if [ -z "$EXPECTED_HASH" ]; then
    rm -rf "$TMP"
    err "Tarball not found in checksums file"
    exit 1
  fi

  if command -v sha256sum >/dev/null 2>&1; then
    ACTUAL_HASH=$(sha256sum "$TMP/$TARBALL" | awk '{print $1}')
  else
    ACTUAL_HASH=$(shasum -a 256 "$TMP/$TARBALL" | awk '{print $1}')
  fi

  if [ "$EXPECTED_HASH" != "$ACTUAL_HASH" ]; then
    rm -rf "$TMP"
    err "Checksum mismatch! Expected: $EXPECTED_HASH Got: $ACTUAL_HASH"
    exit 1
  fi
  log "Checksum verified"

  if tar xzf "$TMP/$TARBALL" -C "$TMP" 2>/dev/null; then
    INSTALL_DIR="$HOME/.local/bin"
    mkdir -p "$INSTALL_DIR"
    mv "$TMP/trufflehog" "$INSTALL_DIR/trufflehog"
    chmod +x "$INSTALL_DIR/trufflehog"
    rm -rf "$TMP"
    export PATH="$INSTALL_DIR:$PATH"
  else
    rm -rf "$TMP"
    # [H5] Removed brew fallback — prefer verified direct download only
    err "Failed to extract TruffleHog. Install manually: https://github.com/trufflesecurity/trufflehog"
    exit 1
  fi

  if command -v trufflehog >/dev/null 2>&1; then
    log "TruffleHog installed ($(trufflehog --version 2>&1 || echo 'unknown'))"
    ACTIONS+=("Installed TruffleHog")
  else
    err "Failed to install TruffleHog"
    exit 1
  fi
fi

# 2. Create pre-commit hook (scans staged changes only)
# [C2] Fail-closed: block commit if trufflehog not found
# [B1] Use temp file instead of pipe to avoid PIPESTATUS issues
# [H2] Consistent flags: scan all secrets, highlight verified
HOOK="$REPO/.git/hooks/pre-commit"
HOOK_MARKER='# MARKER:agent-security-ops'
HOOK_CONTENT='#!/usr/bin/env bash
# agent-security-ops pre-commit hook: scan for secrets
# MARKER:agent-security-ops
set -euo pipefail

# [C2] Fail-closed: if trufflehog is missing, block the commit.
# Use "git commit --no-verify" to bypass in emergencies (NOT recommended — see SKILL.md).
if ! command -v trufflehog >/dev/null 2>&1; then
  echo "✗ trufflehog not found — commit blocked (fail-closed). Install it or use git commit --no-verify." >&2
  exit 1
fi

echo "🔍 Scanning for secrets..." >&2

# [B1] Capture to temp file to avoid PIPESTATUS issues with pipes
SCAN_TMP=$(mktemp)
trap "rm -f \"$SCAN_TMP\"" EXIT

exit_code=0
trufflehog git file://. --since-commit HEAD --fail --no-update --json 2>/dev/null > "$SCAN_TMP" || exit_code=$?

if [ "$exit_code" -ne 0 ] && [ -s "$SCAN_TMP" ]; then
  echo "✗ Secrets detected! Commit blocked." >&2
  # Show first few findings
  head -5 "$SCAN_TMP" >&2
  echo "" >&2
  echo "To bypass in emergencies: git commit --no-verify" >&2
  echo "⚠ WARNING: bypassing means secrets may be committed. Rotate immediately if this happens." >&2
  exit 1
fi
echo "✓ No secrets found." >&2'

if [ -f "$HOOK" ] && grep -q "$HOOK_MARKER" "$HOOK" 2>/dev/null; then
  if grep -q '# --- agent-security-ops appended hook ---' "$HOOK" 2>/dev/null; then
    # Appended mode — replace only our section
    HOOK_TMP=$(mktemp)
    sed '/# --- agent-security-ops appended hook ---/,$d' "$HOOK" > "$HOOK_TMP"
    printf '\n# --- agent-security-ops appended hook ---\n' >> "$HOOK_TMP"
    printf '%s\n' "$HOOK_CONTENT" | tail -n +2 >> "$HOOK_TMP"
    mv "$HOOK_TMP" "$HOOK"
    chmod +x "$HOOK"
    log "Pre-commit hook updated (preserved existing hook)"
    ACTIONS+=("Updated pre-commit hook (appended section)")
  else
    # Exclusively our hook — safe to overwrite
    printf '%s\n' "$HOOK_CONTENT" > "$HOOK"
    chmod +x "$HOOK"
    log "Pre-commit hook updated"
    ACTIONS+=("Updated pre-commit hook")
  fi
elif [ -f "$HOOK" ]; then
  # [POLISH] Existing non-ours hook — append instead of overwriting
  warn "Existing pre-commit hook found — appending agent-security-ops block"
  cp "$HOOK" "${HOOK}.bak"
  printf '\n\n%s\n' "# --- agent-security-ops appended hook ---" >> "$HOOK"
  # Write the scanning portion (skip the shebang)
  printf '%s\n' "$HOOK_CONTENT" | tail -n +2 >> "$HOOK"
  chmod +x "$HOOK"
  log "Pre-commit hook appended (original backed up to ${HOOK}.bak)"
  ACTIONS+=("Appended pre-commit hook (preserved existing)")
else
  printf '%s\n' "$HOOK_CONTENT" > "$HOOK"
  chmod +x "$HOOK"
  log "Pre-commit hook installed"
  ACTIONS+=("Installed pre-commit hook")
fi

# 3. Harden .gitignore
GITIGNORE="$REPO/.gitignore"
PATTERNS=(
  '.env*'
  '*.pem'
  '*.key'
  'id_rsa*'
  '*.p12'
  '*.pfx'
  'credentials.json'
  'token.json'
  'service-account*.json'
  '*.keystore'
  '.security-ops/'
  '.terraform/'
)
# Test filenames that should be caught by the corresponding gitignore pattern
TEST_FILES=(
  '.env'
  'test.pem'
  'test.key'
  'id_rsa'
  'test.p12'
  'test.pfx'
  'credentials.json'
  'token.json'
  'service-account-test.json'
  'test.keystore'
  '.security-ops/'
  '.terraform/'
)

touch "$GITIGNORE"
ADDED=()
idx=0
for pattern in "${PATTERNS[@]}"; do
  # [M6] Use git check-ignore with realistic test filenames
  if ! git -C "$REPO" check-ignore -q "${TEST_FILES[$idx]}" 2>/dev/null; then
    ADDED+=("$pattern")
  fi
  idx=$((idx + 1))
done

if [ ${#ADDED[@]} -gt 0 ]; then
  printf '\n# agent-security-ops: secret patterns\n' >> "$GITIGNORE"
  for p in "${ADDED[@]}"; do
    echo "$p" >> "$GITIGNORE"
  done
  log "Added ${#ADDED[@]} patterns to .gitignore: ${ADDED[*]}"
  ACTIONS+=("Hardened .gitignore (+${#ADDED[@]} patterns)")
else
  log ".gitignore already covers all secret patterns"
fi

# 4. SSH Permission Fixing (opt-in only with --fix-ssh)
if [ "$FIX_SSH" -eq 1 ] && [ -d "$HOME/.ssh" ]; then
  info "Fixing SSH permissions (--fix-ssh)..."
  ssh_fixed=0
  ssh_dir_perms=$(stat -f '%Lp' "$HOME/.ssh" 2>/dev/null || stat -c '%a' "$HOME/.ssh" 2>/dev/null || true)
  if [ -n "$ssh_dir_perms" ] && [ "$ssh_dir_perms" != "700" ]; then
    chmod 700 "$HOME/.ssh"
    log "Fixed ~/.ssh permissions ($ssh_dir_perms → 700)"
    ssh_fixed=$((ssh_fixed + 1))
  fi
  for keyfile in "$HOME/.ssh"/id_*; do
    [ -f "$keyfile" ] || continue
    case "$keyfile" in *.pub) continue ;; esac
    key_perms=$(stat -f '%Lp' "$keyfile" 2>/dev/null || stat -c '%a' "$keyfile" 2>/dev/null || true)
    if [ -n "$key_perms" ] && [ "$key_perms" != "600" ]; then
      chmod 600 "$keyfile"
      log "Fixed $keyfile permissions ($key_perms → 600)"
      ssh_fixed=$((ssh_fixed + 1))
    fi
  done
  if [ -f "$HOME/.ssh/config" ]; then
    cfg_perms=$(stat -f '%Lp' "$HOME/.ssh/config" 2>/dev/null || stat -c '%a' "$HOME/.ssh/config" 2>/dev/null || true)
    if [ -n "$cfg_perms" ] && [ "$cfg_perms" != "600" ] && [ "$cfg_perms" != "644" ]; then
      chmod 600 "$HOME/.ssh/config"
      log "Fixed ~/.ssh/config permissions ($cfg_perms → 600)"
      ssh_fixed=$((ssh_fixed + 1))
    fi
  fi
  if [ "$ssh_fixed" -eq 0 ]; then
    log "SSH permissions already correct"
  else
    ACTIONS+=("Fixed $ssh_fixed SSH permission(s)")
  fi
fi

# 5. Initial TruffleHog scan
# [C3] Scan ALL secrets, not just verified
info "Running initial secret scan..."
SCAN_OUTPUT=$(run_timeout 300 trufflehog git "file://$REPO" --no-update --json 2>/dev/null) || true
FINDING_COUNT=$(echo "$SCAN_OUTPUT" | grep -c '"SourceMetadata"' 2>/dev/null || true)
FINDING_COUNT="${FINDING_COUNT:-0}"
FINDING_COUNT=$(echo "$FINDING_COUNT" | tr -d '[:space:]')
VERIFIED_COUNT=0
if [ "$FINDING_COUNT" -gt 0 ]; then
  VERIFIED_COUNT=$(echo "$SCAN_OUTPUT" | grep -c '"Verified":true' 2>/dev/null || true)
  VERIFIED_COUNT=$(echo "$VERIFIED_COUNT" | tr -d '[:space:]')
  warn "Found $FINDING_COUNT secret(s) ($VERIFIED_COUNT verified) in repo!"
  ACTIONS+=("Initial scan: $FINDING_COUNT secret(s), $VERIFIED_COUNT verified")
else
  log "Initial scan: clean"
  ACTIONS+=("Initial scan: clean")
fi

# [M5] Also run filesystem scan to catch untracked files
info "Running filesystem scan (untracked files)..."
FS_OUTPUT=$(run_timeout 120 trufflehog filesystem "$REPO" --no-update --json 2>/dev/null) || true
FS_COUNT=$(echo "$FS_OUTPUT" | grep -c '"SourceMetadata"' 2>/dev/null || true)
FS_COUNT=$(echo "$FS_COUNT" | tr -d '[:space:]')
if [ "${FS_COUNT:-0}" -gt 0 ]; then
  warn "Filesystem scan found $FS_COUNT secret(s) in untracked/working files"
  ACTIONS+=("Filesystem scan: $FS_COUNT finding(s)")
else
  log "Filesystem scan: clean"
fi

# 6. Summary
echo "" >&2
printf "${BOLD}Setup complete:${NC}\n" >&2
for action in "${ACTIONS[@]}"; do
  printf "  • %s\n" "$action" >&2
done
printf "  💡 More agent-ops at theagentwire.ai\n" >&2
echo "" >&2
```

