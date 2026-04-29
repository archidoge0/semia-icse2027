---
name: arc-sentinel
description: Security monitoring and infrastructure health checks for OpenClaw agents. Run breach monitoring (HaveIBeenPwned), SSL certificate expiry checks, GitHub security audits, credential rotation tracking, secret scanning, git hygiene, token watchdog, and permission audits. Use when performing security scans, checking credential rotation status, auditing repos for leaked secrets, or monitoring SSL certificates and infrastructure health.
---

# Arc Sentinel

Security monitoring toolkit for OpenClaw agents. Runs automated checks against your infrastructure and reports issues.

## Configuration

Before first use, create `sentinel.conf` in the skill directory:

```bash
cp sentinel.conf.example sentinel.conf
```

Edit `sentinel.conf` with your values:
- **DOMAINS** — Space-separated list of domains to check SSL certificates
- **GITHUB_USER** — GitHub username for repo audits
- **KNOWN_REPOS** — Space-separated list of expected repo names (unexpected repos trigger warnings)
- **MONITOR_EMAIL** — Email address for HaveIBeenPwned breach checks
- **HIBP_API_KEY** — Optional; HIBP v3 API key ($3.50/mo) for automated breach lookups

Also customize `credential-tracker.json` with your own credentials and rotation policies. A template is provided.

## Quick Start

### Full scan
```bash
cd <skill-dir>
bash sentinel.sh
```

### Output
- Formatted report to stdout with color-coded severity
- JSON report saved to `reports/YYYY-MM-DD.json`
- Exit codes: `0` = all clear, `1` = warnings, `2` = critical

## Checks

### 1. SSL Certificate Expiry
Check certificate expiry for configured domains. Warns at <30 days, critical at <14 days.

### 2. GitHub Security
- List repos and check Dependabot/vulnerability alert status
- Review recent account activity for anomalies
- Flag unexpected repositories

### 3. Breach Monitoring (HaveIBeenPwned)
- Query HIBP API for breached accounts (requires API key)
- Falls back to manual check URL if no key is set

### 4. Credential Rotation Tracking
Read `credential-tracker.json` and flag credentials that are overdue, approaching expiry, or never rotated. Supports policies: `quarterly` (90d), `6_months` (180d), `annual` (365d), `auto`.

## Additional Scripts

| Script | Purpose |
|--------|---------|
| `scripts/secret-scanner.sh` | Scan repos/files for leaked secrets and API keys |
| `scripts/git-hygiene.sh` | Audit git history for security issues |
| `scripts/token-watchdog.sh` | Monitor token validity and expiry |
| `scripts/permission-auditor.sh` | Audit file and access permissions |
| `scripts/skill-auditor.sh` | Audit installed skills for security |
| `scripts/full-audit.sh` | Run all scripts in sequence |

## Agent Usage

During heartbeats or on request:
1. Run `bash sentinel.sh` from the skill directory
2. Review output for WARN or CRITICAL items
3. Report findings to the human if anything needs attention
4. Update `credential-tracker.json` when credentials are rotated

## Cron Setup
```bash
# Weekly Monday 9am
0 9 * * 1 cd /path/to/arc-sentinel && bash sentinel.sh >> reports/cron.log 2>&1
```

## Requirements
- `openssl` (SSL checks)
- `gh` CLI authenticated (GitHub checks)
- `curl` (HIBP)
- `python3` (JSON processing)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arc-claw-bot",
  "slug": "arc-sentinel",
  "displayName": "Arc Sentinel",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769978727118,
    "commit": "https://github.com/clawdbot/skills/commit/736f4e8b53f22487ae81e5180d13e7fa2cc1fcff"
  },
  "history": []
}
```

### credential-tracker.json

```json
{
  "credentials": [
    {
      "name": "Example OAuth Token",
      "type": "oauth_token",
      "auto_refreshes": true,
      "last_rotated": "2025-01-01",
      "expires": null,
      "rotation_policy": "auto",
      "notes": "Auto-refreshes via OAuth flow. Monitor for refresh failures."
    },
    {
      "name": "Example GitHub PAT",
      "type": "personal_access_token",
      "auto_refreshes": false,
      "last_rotated": "2025-01-01",
      "expires": "2026-01-01",
      "rotation_policy": "annual",
      "notes": "Fine-grained PAT. Rotate before expiry."
    },
    {
      "name": "Example API Key",
      "type": "api_key",
      "auto_refreshes": false,
      "last_rotated": "2025-01-01",
      "expires": null,
      "rotation_policy": "6_months",
      "notes": "API key for service integration."
    }
  ],
  "last_audit": "2025-01-01",
  "audit_frequency": "weekly"
}
```

### package.json

```json
{
  "name": "arc-sentinel",
  "version": "1.0.0",
  "description": "Security monitoring and infrastructure health checks for OpenClaw agents — SSL, breach, GitHub, credential rotation tracking",
  "author": "arc-claw-bot",
  "license": "MIT",
  "keywords": ["security", "monitoring", "ssl", "credentials", "github", "breach-detection"]
}
```

### scripts/full-audit.sh

```shell
#!/usr/bin/env bash
# full-audit.sh — Run all arc-sentinel scanners and produce a combined report
# Part of arc-sentinel OpenClaw security skill

set -uo pipefail

VERSION="1.0.0"
SCRIPT_NAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

RED='\033[0;31m'
YELLOW='\033[0;33m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
BOLD='\033[1m'
RESET='\033[0m'

SCAN_DIR="${1:-.}"
OUTPUT_FORMAT="human"
REPORT_FILE=""
VERBOSE=false

usage() {
    cat <<EOF
${SCRIPT_NAME} v${VERSION} — Run all arc-sentinel security scanners

USAGE:
    ${SCRIPT_NAME} [OPTIONS] [DIRECTORY]

ARGUMENTS:
    DIRECTORY           Directory to scan (default: current directory)

OPTIONS:
    --format FORMAT     Output format: human (default) or json
    --report FILE       Save report to file (in addition to stdout)
    --verbose           Show full output from each scanner
    --help              Show this help message
    --version           Show version

SCANNERS RUN:
    1. secret-scanner.sh    — Find leaked secrets in files and git history
    2. permission-auditor.sh — Check file and system permissions
    3. skill-auditor.sh     — Audit installed OpenClaw skills
    4. token-watchdog.sh    — Check auth token expiry
    5. git-hygiene.sh       — Git repository security checks

EXIT CODES:
    0   Clean — no issues found
    1   Warnings found
    2   Critical findings detected
EOF
    exit 0
}

for arg in "$@"; do
    case "$arg" in
        --help) usage ;;
        --version) echo "${SCRIPT_NAME} v${VERSION}"; exit 0 ;;
        --format=json) OUTPUT_FORMAT="json" ;;
        --verbose) VERBOSE=true ;;
        --report=*) REPORT_FILE="${arg#--report=}" ;;
        *) if [[ -d "$arg" ]]; then SCAN_DIR="$arg"; fi ;;
    esac
done

# Handle --report FILE (two-arg form)
i=0
args=("$@")
while [[ $i -lt ${#args[@]} ]]; do
    if [[ "${args[$i]}" == "--report" && $((i+1)) -lt ${#args[@]} ]]; then
        REPORT_FILE="${args[$((i+1))]}"
    fi
    i=$((i + 1))
done

SCAN_DIR="$(cd "$SCAN_DIR" 2>/dev/null && pwd)" || { echo "Error: Cannot access directory"; exit 1; }

# Setup output capture
TMPDIR_AUDIT=$(mktemp -d)
trap 'rm -rf "$TMPDIR_AUDIT"' EXIT

TOTAL_CRITICAL=0
TOTAL_WARNING=0
TOTAL_INFO=0
SCANNER_RESULTS=()

run_scanner() {
    local name="$1" script="$2" args="${3:-}"
    local output_file="$TMPDIR_AUDIT/$name.txt"
    local exit_code=0

    echo -e "\n${BOLD}${CYAN}┌─────────────────────────────────────────┐${RESET}"
    echo -e "${BOLD}${CYAN}│  Running: $name${RESET}"
    echo -e "${BOLD}${CYAN}└─────────────────────────────────────────┘${RESET}"

    if [[ ! -x "$script" ]]; then
        echo -e "${RED}Script not found or not executable: $script${RESET}"
        return 1
    fi

    # Run scanner, capture output and exit code
    if $VERBOSE; then
        "$script" $args 2>&1 | tee "$output_file" || exit_code=$?
    else
        "$script" $args > "$output_file" 2>&1 || exit_code=$?
        # Show just summary lines
        grep -E '^\[|Summary|Total|Critical|Warning|Info|✅|❌|⚠️' "$output_file" 2>/dev/null || true
        # Show findings
        grep -E '^\[CRITICAL\]|\[WARNING\]|^\s*(❌|⚠️|✅)' "$output_file" 2>/dev/null | head -20 || true
    fi

    # Count findings from output
    local crit warn info
    crit=$(grep -c '\[CRITICAL\]\|\[EXPIRED\]' "$output_file" 2>/dev/null) || crit=0
    warn=$(grep -c '\[WARNING\]\|\[EXPIRING\]' "$output_file" 2>/dev/null) || warn=0
    info=$(grep -c '\[INFO\]\|\[VALID\]\|\[MISSING\]\|\[OK\]' "$output_file" 2>/dev/null) || info=0

    TOTAL_CRITICAL=$((TOTAL_CRITICAL + crit))
    TOTAL_WARNING=$((TOTAL_WARNING + warn))
    TOTAL_INFO=$((TOTAL_INFO + info))

    local status_icon="✅"
    [[ $exit_code -eq 1 ]] && status_icon="⚠️"
    [[ $exit_code -eq 2 ]] && status_icon="❌"

    SCANNER_RESULTS+=("$status_icon $name: ${crit} critical, ${warn} warnings, ${info} info")

    return 0
}

START_TIME=$(date +%s)
AUDIT_DATE=$(date '+%Y-%m-%d %H:%M:%S %Z')

echo -e "${BOLD}${CYAN}"
echo "╔═══════════════════════════════════════════════╗"
echo "║                                               ║"
echo "║    🛡️  ARC SENTINEL — Full Security Audit     ║"
echo "║                                               ║"
echo "╚═══════════════════════════════════════════════╝"
echo -e "${RESET}"
echo -e "  Date:      $AUDIT_DATE"
echo -e "  Target:    $SCAN_DIR"
echo -e "  Host:      $(hostname)"
echo -e "  User:      $(whoami)"
echo -e "  OS:        $(sw_vers -productName 2>/dev/null || echo 'Unknown') $(sw_vers -productVersion 2>/dev/null || echo '')"

# Run all scanners
run_scanner "Secret Scanner" "$SCRIPT_DIR/secret-scanner.sh" "$SCAN_DIR"
run_scanner "Permission Auditor" "$SCRIPT_DIR/permission-auditor.sh" ""
run_scanner "Skill Auditor" "$SCRIPT_DIR/skill-auditor.sh" ""
run_scanner "Token Watchdog" "$SCRIPT_DIR/token-watchdog.sh" ""
run_scanner "Git Hygiene" "$SCRIPT_DIR/git-hygiene.sh" "$SCAN_DIR"

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

# ── Combined Summary ──
echo ""
echo -e "${BOLD}${CYAN}"
echo "╔═══════════════════════════════════════════════╗"
echo "║           AUDIT SUMMARY                       ║"
echo "╚═══════════════════════════════════════════════╝"
echo -e "${RESET}"

TOTAL_FINDINGS=$((TOTAL_CRITICAL + TOTAL_WARNING + TOTAL_INFO))

echo -e "  ${BOLD}Scanner Results:${RESET}"
for result in "${SCANNER_RESULTS[@]}"; do
    echo -e "    $result"
done

echo ""
echo -e "  ${BOLD}Totals:${RESET}"
echo -e "    Total findings:  ${TOTAL_FINDINGS}"
echo -e "    ${RED}Critical:        ${TOTAL_CRITICAL}${RESET}"
echo -e "    ${YELLOW}Warnings:        ${TOTAL_WARNING}${RESET}"
echo -e "    ${GREEN}Info:            ${TOTAL_INFO}${RESET}"
echo -e "    Duration:        ${DURATION}s"
echo ""

# Overall verdict
if [[ $TOTAL_CRITICAL -gt 0 ]]; then
    echo -e "  ${RED}${BOLD}❌ VERDICT: CRITICAL issues found — immediate attention required${RESET}"
    OVERALL_EXIT=2
elif [[ $TOTAL_WARNING -gt 0 ]]; then
    echo -e "  ${YELLOW}${BOLD}⚠️  VERDICT: Warnings found — review recommended${RESET}"
    OVERALL_EXIT=1
else
    echo -e "  ${GREEN}${BOLD}✅ VERDICT: All clear — no security issues detected${RESET}"
    OVERALL_EXIT=0
fi

echo ""

# Machine-parseable summary (always output)
echo -e "${BOLD}Machine-parseable summary:${RESET}"
echo "---BEGIN-AUDIT-SUMMARY---"
echo "date=$AUDIT_DATE"
echo "target=$SCAN_DIR"
echo "host=$(hostname)"
echo "user=$(whoami)"
echo "duration=${DURATION}s"
echo "total_findings=$TOTAL_FINDINGS"
echo "critical=$TOTAL_CRITICAL"
echo "warnings=$TOTAL_WARNING"
echo "info=$TOTAL_INFO"
echo "exit_code=$OVERALL_EXIT"
for result in "${SCANNER_RESULTS[@]}"; do
    echo "scanner=$result"
done
echo "---END-AUDIT-SUMMARY---"

# Save report if requested
if [[ -n "$REPORT_FILE" ]]; then
    {
        echo "Arc Sentinel Full Audit Report"
        echo "=============================="
        echo "Date: $AUDIT_DATE"
        echo "Target: $SCAN_DIR"
        echo ""
        for f in "$TMPDIR_AUDIT"/*.txt; do
            [[ -f "$f" ]] || continue
            echo ""
            echo "=== $(basename "$f" .txt) ==="
            # Strip ANSI color codes for file output
            sed 's/\x1b\[[0-9;]*m//g' "$f"
        done
        echo ""
        echo "=== Summary ==="
        echo "Critical: $TOTAL_CRITICAL"
        echo "Warnings: $TOTAL_WARNING"
        echo "Info: $TOTAL_INFO"
        echo "Exit code: $OVERALL_EXIT"
    } > "$REPORT_FILE"
    echo -e "Report saved to: $REPORT_FILE"
fi

exit $OVERALL_EXIT
```

### scripts/git-hygiene.sh

```shell
#!/usr/bin/env bash
# git-hygiene.sh — Check git repos for security issues
# Part of arc-sentinel OpenClaw security skill

set -uo pipefail

VERSION="1.0.0"
SCRIPT_NAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

RED='\033[0;31m'
YELLOW='\033[0;33m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
BOLD='\033[1m'
RESET='\033[0m'

SCAN_DIR="${1:-.}"
FINDINGS=0
CRITICAL=0
WARNING=0
INFO=0
OUTPUT_FORMAT="human"

usage() {
    cat <<EOF
${SCRIPT_NAME} v${VERSION} — Check git repos for security issues

USAGE:
    ${SCRIPT_NAME} [OPTIONS] [DIRECTORY]

ARGUMENTS:
    DIRECTORY       Git repository to scan (default: current directory)

OPTIONS:
    --format FORMAT Output format: human (default) or json
    --help          Show this help message
    --version       Show version

WHAT IT CHECKS:
    • Secrets leaked in git history
    • .gitignore completeness for sensitive patterns
    • Unsigned commits warning
    • Large binary files that might contain secrets
    • Remote URL security (https vs http vs ssh)
    • Branch protection indicators

EXIT CODES:
    0   No findings
    1   Warnings found
    2   Critical findings
EOF
    exit 0
}

for arg in "$@"; do
    case "$arg" in
        --help) usage ;;
        --version) echo "${SCRIPT_NAME} v${VERSION}"; exit 0 ;;
        --format=json) OUTPUT_FORMAT="json" ;;
        *) if [[ -d "$arg" ]]; then SCAN_DIR="$arg"; fi ;;
    esac
done

SCAN_DIR="$(cd "$SCAN_DIR" 2>/dev/null && pwd)" || { echo "Error: Cannot access directory"; exit 1; }

emit_finding() {
    local severity="$1" category="$2" detail="$3"
    FINDINGS=$((FINDINGS + 1))
    case "$severity" in
        CRITICAL) CRITICAL=$((CRITICAL + 1)) ;;
        WARNING)  WARNING=$((WARNING + 1)) ;;
        INFO)     INFO=$((INFO + 1)) ;;
    esac

    if [[ "$OUTPUT_FORMAT" == "json" ]]; then
        # Escape quotes in detail
        local escaped_detail
        escaped_detail=$(echo "$detail" | sed 's/"/\\"/g')
        printf '{"severity":"%s","category":"%s","detail":"%s"}\n' "$severity" "$category" "$escaped_detail"
    else
        local color="$GREEN"
        case "$severity" in
            CRITICAL) color="$RED" ;;
            WARNING)  color="$YELLOW" ;;
        esac
        printf "${color}[%s]${RESET} ${BOLD}%s${RESET} — %s\n" "$severity" "$category" "$detail"
    fi
}

echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo -e "${BOLD}${CYAN}  🧹 Arc Sentinel — Git Hygiene${RESET}"
echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo -e "Scanning: ${SCAN_DIR}"
echo ""

if [[ ! -d "$SCAN_DIR/.git" ]]; then
    echo -e "${YELLOW}Not a git repository: $SCAN_DIR${RESET}"
    echo -e "Searching for git repos in subdirectories..."

    found_repos=0
    while IFS= read -r repo_dir; do
        repo_parent=$(dirname "$repo_dir")
        echo -e "\n${BOLD}Found repo: $repo_parent${RESET}"
        # Recurse (but don't go infinite)
        "$0" "$repo_parent"
        found_repos=$((found_repos + 1))
    done < <(find "$SCAN_DIR" -maxdepth 3 -name ".git" -type d 2>/dev/null)

    if [[ $found_repos -eq 0 ]]; then
        echo -e "${YELLOW}No git repositories found.${RESET}"
    fi
    exit 0
fi

cd "$SCAN_DIR"

# ── Check .gitignore completeness ──
echo -e "${BOLD}Checking .gitignore completeness...${RESET}"

REQUIRED_PATTERNS=(
    ".env"
    ".env.*"
    "*.key"
    "*.pem"
    "*.p12"
    ".secrets"
    "*.keystore"
    "id_rsa"
    "id_ed25519"
    "credentials.json"
    "token.json"
    "*.secret"
)

if [[ -f ".gitignore" ]]; then
    gitignore=$(cat .gitignore)
    missing_count=0
    missing_list=""
    for pat in "${REQUIRED_PATTERNS[@]}"; do
        if ! echo "$gitignore" | grep -qF "$pat"; then
            missing_count=$((missing_count + 1))
            missing_list="$missing_list $pat"
        fi
    done
    if [[ $missing_count -gt 0 ]]; then
        emit_finding "WARNING" "Incomplete .gitignore" "Missing $missing_count patterns:$missing_list"
    else
        emit_finding "INFO" ".gitignore" "All recommended patterns present"
    fi
else
    emit_finding "WARNING" "No .gitignore" "Repository has no .gitignore file"
fi

# ── Check for secrets in history ──
echo ""
echo -e "${BOLD}Scanning git history for secrets (last 20 commits)...${RESET}"

SECRET_REGEX='AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|sk_live_[0-9a-zA-Z]{24,}|-----BEGIN (RSA |EC |DSA )?PRIVATE KEY-----|xox[baprs]-[0-9A-Za-z-]{10,}|SG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}'

commits=$(git log --oneline -20 --format='%H' 2>/dev/null) || true
history_findings=0
if [[ -n "$commits" ]]; then
    while IFS= read -r commit; do
        diff_matches=$(git diff-tree -p "$commit" 2>/dev/null | grep -cE "$SECRET_REGEX" 2>/dev/null) || diff_matches=0
        if [[ "$diff_matches" -gt 0 ]]; then
            short=$(git log --oneline -1 "$commit" 2>/dev/null)
            emit_finding "CRITICAL" "Secret in History" "Commit $short contains $diff_matches potential secret(s)"
            history_findings=$((history_findings + 1))
        fi
    done <<< "$commits"
fi
if [[ $history_findings -eq 0 ]]; then
    emit_finding "INFO" "Git History" "No secrets found in last 20 commits"
fi

# ── Check for unsigned commits ──
echo ""
echo -e "${BOLD}Checking commit signing...${RESET}"

total_commits=$(git log --oneline -20 2>/dev/null | wc -l | tr -d ' ') || total_commits=0
signed_commits=$(git log --oneline -20 --format='%G?' 2>/dev/null | grep -c '[GU]') || signed_commits=0
unsigned=$((total_commits - signed_commits))

if [[ $total_commits -eq 0 ]]; then
    emit_finding "INFO" "Commit Signing" "No commits to check"
elif [[ $unsigned -eq $total_commits ]]; then
    emit_finding "WARNING" "Commit Signing" "None of last $total_commits commits are signed"
elif [[ $unsigned -gt 0 ]]; then
    emit_finding "INFO" "Commit Signing" "$signed_commits/$total_commits recent commits are signed"
else
    emit_finding "INFO" "Commit Signing" "All $total_commits recent commits are signed ✓"
fi

# ── Check for large binary files ──
echo ""
echo -e "${BOLD}Checking for large binary files...${RESET}"

large_files=$(git ls-files 2>/dev/null | while IFS= read -r f; do
    [[ -f "$f" ]] || continue
    size=$(stat -f '%z' "$f" 2>/dev/null) || continue
    if [[ "$size" -gt 1048576 ]]; then  # > 1MB
        mime=$(file -b --mime-type "$f" 2>/dev/null) || mime="unknown"
        if ! echo "$mime" | grep -q '^text/'; then
            echo "$f ($((size / 1024))KB, $mime)"
        fi
    fi
done) || true

if [[ -n "$large_files" ]]; then
    while IFS= read -r lf; do
        emit_finding "WARNING" "Large Binary" "Tracked binary file: $lf"
    done <<< "$large_files"
else
    emit_finding "INFO" "Binary Files" "No large binary files tracked"
fi

# ── Check remote URLs ──
echo ""
echo -e "${BOLD}Checking remote URL security...${RESET}"

remotes=$(git remote -v 2>/dev/null | awk '{print $1, $2}' | sort -u) || true
if [[ -n "$remotes" ]]; then
    while IFS= read -r remote_line; do
        name=$(echo "$remote_line" | awk '{print $1}')
        url=$(echo "$remote_line" | awk '{print $2}')

        if echo "$url" | grep -q '^http://'; then
            emit_finding "CRITICAL" "Insecure Remote" "$name uses HTTP (not HTTPS): $url"
        elif echo "$url" | grep -q '^https://'; then
            # Check if credentials are embedded in URL
            if echo "$url" | grep -qE 'https://[^@]+@'; then
                emit_finding "CRITICAL" "Credentials in URL" "$name has credentials in remote URL"
            else
                emit_finding "INFO" "Remote URL" "$name → $url (HTTPS ✓)"
            fi
        elif echo "$url" | grep -qE '^git@|^ssh://'; then
            emit_finding "INFO" "Remote URL" "$name → $url (SSH ✓)"
        fi
    done <<< "$remotes"
else
    emit_finding "INFO" "Remotes" "No remotes configured"
fi

# ── Check for sensitive files tracked by git ──
echo ""
echo -e "${BOLD}Checking for sensitive tracked files...${RESET}"

tracked_sensitive=0
git ls-files 2>/dev/null | while IFS= read -r f; do
    case "$f" in
        *.env|*.env.*|*.pem|*.key|*.p12|*.pfx|*id_rsa|*id_ed25519|*.keystore|*credentials.json|*.secret)
            emit_finding "CRITICAL" "Tracked Sensitive File" "$f should not be in version control"
            tracked_sensitive=$((tracked_sensitive + 1))
            ;;
    esac
done || true

# ── Summary ──
echo ""
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"
echo -e "${BOLD}Git Hygiene Summary${RESET}"
echo -e "  Total findings: ${FINDINGS}"
echo -e "  Critical:       ${RED}${CRITICAL}${RESET}"
echo -e "  Warnings:       ${YELLOW}${WARNING}${RESET}"
echo -e "  Info:           ${GREEN}${INFO}${RESET}"
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"

if [[ $CRITICAL -gt 0 ]]; then
    exit 2
elif [[ $WARNING -gt 0 ]]; then
    exit 1
else
    exit 0
fi
```

### scripts/permission-auditor.sh

```shell
#!/usr/bin/env bash
# permission-auditor.sh — Check file and system permissions for security issues
# Part of arc-sentinel OpenClaw security skill

set -uo pipefail

VERSION="1.0.0"
SCRIPT_NAME="$(basename "$0")"

RED='\033[0;31m'
YELLOW='\033[0;33m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
BOLD='\033[1m'
RESET='\033[0m'

FINDINGS=0
CRITICAL=0
WARNING=0
INFO=0
OUTPUT_FORMAT="human"

usage() {
    cat <<EOF
${SCRIPT_NAME} v${VERSION} — Check file and system permissions

USAGE:
    ${SCRIPT_NAME} [OPTIONS]

OPTIONS:
    --format FORMAT Output format: human (default) or json
    --help          Show this help message
    --version       Show version

WHAT IT CHECKS:
    • SSH key and config permissions (~/.ssh/)
    • Sensitive config file permissions (~/.config/, tokens, etc.)
    • World-readable/writable sensitive files
    • Exposed network ports (listening services)
    • LaunchAgent/LaunchDaemon review
    • Unsecured config files

EXIT CODES:
    0   No findings
    1   Warnings found
    2   Critical findings
EOF
    exit 0
}

for arg in "$@"; do
    case "$arg" in
        --help) usage ;;
        --version) echo "${SCRIPT_NAME} v${VERSION}"; exit 0 ;;
        --format=json) OUTPUT_FORMAT="json" ;;
    esac
done

emit_finding() {
    local severity="$1" category="$2" detail="$3"
    FINDINGS=$((FINDINGS + 1))
    case "$severity" in
        CRITICAL) CRITICAL=$((CRITICAL + 1)) ;;
        WARNING)  WARNING=$((WARNING + 1)) ;;
        INFO)     INFO=$((INFO + 1)) ;;
    esac

    if [[ "$OUTPUT_FORMAT" == "json" ]]; then
        printf '{"severity":"%s","category":"%s","detail":"%s"}\n' "$severity" "$category" "$detail"
    else
        local color="$GREEN"
        case "$severity" in
            CRITICAL) color="$RED" ;;
            WARNING)  color="$YELLOW" ;;
        esac
        printf "${color}[%s]${RESET} ${BOLD}%s${RESET} — %s\n" "$severity" "$category" "$detail"
    fi
}

echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo -e "${BOLD}${CYAN}  🔐 Arc Sentinel — Permission Auditor${RESET}"
echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo ""

# ── Check SSH directory ──
echo -e "${BOLD}Checking SSH configuration...${RESET}"

SSH_DIR="$HOME/.ssh"
if [[ -d "$SSH_DIR" ]]; then
    # Check .ssh directory permissions (should be 700)
    ssh_perms=$(stat -f '%Lp' "$SSH_DIR" 2>/dev/null) || true
    if [[ -n "$ssh_perms" && "$ssh_perms" != "700" ]]; then
        emit_finding "CRITICAL" "SSH Directory" "$SSH_DIR has permissions $ssh_perms (should be 700)"
    else
        emit_finding "INFO" "SSH Directory" "$SSH_DIR permissions OK (700)"
    fi

    # Check individual key files
    for keyfile in "$SSH_DIR"/id_* "$SSH_DIR"/*.pem; do
        [[ -f "$keyfile" ]] || continue
        # Skip public keys
        [[ "$keyfile" == *.pub ]] && continue
        perms=$(stat -f '%Lp' "$keyfile" 2>/dev/null) || true
        if [[ -n "$perms" && "$perms" != "600" && "$perms" != "400" ]]; then
            emit_finding "CRITICAL" "SSH Key" "$keyfile has permissions $perms (should be 600 or 400)"
        fi
    done

    # Check authorized_keys
    if [[ -f "$SSH_DIR/authorized_keys" ]]; then
        ak_perms=$(stat -f '%Lp' "$SSH_DIR/authorized_keys" 2>/dev/null) || true
        if [[ -n "$ak_perms" && "$ak_perms" != "600" && "$ak_perms" != "644" ]]; then
            emit_finding "WARNING" "SSH authorized_keys" "Permissions $ak_perms (should be 600 or 644)"
        fi
    fi

    # Check config
    if [[ -f "$SSH_DIR/config" ]]; then
        cfg_perms=$(stat -f '%Lp' "$SSH_DIR/config" 2>/dev/null) || true
        if [[ -n "$cfg_perms" && "$cfg_perms" != "600" && "$cfg_perms" != "644" ]]; then
            emit_finding "WARNING" "SSH Config" "$SSH_DIR/config has permissions $cfg_perms"
        fi
    fi
else
    emit_finding "INFO" "SSH Directory" "No ~/.ssh directory found"
fi

# ── Check sensitive config directories ──
echo ""
echo -e "${BOLD}Checking sensitive config files...${RESET}"

SENSITIVE_PATHS=(
    "$HOME/.config/fulcra/token.json"
    "$HOME/.config/gh/hosts.yml"
    "$HOME/.netrc"
    "$HOME/.npmrc"
    "$HOME/.pypirc"
    "$HOME/.docker/config.json"
    "$HOME/.kube/config"
    "$HOME/.aws/credentials"
    "$HOME/.aws/config"
    "$HOME/.gnupg"
    "$HOME/.secrets"
    "$HOME/.env"
)

for spath in "${SENSITIVE_PATHS[@]}"; do
    if [[ -e "$spath" ]]; then
        perms=$(stat -f '%Lp' "$spath" 2>/dev/null) || true
        if [[ -z "$perms" ]]; then continue; fi

        # Check for world-readable (perms end in 4,5,6,7 for "other" read)
        other_perms=${perms: -1}
        if [[ "$other_perms" =~ [4567] ]]; then
            emit_finding "CRITICAL" "World-Readable" "$spath is world-readable (perms: $perms)"
        elif [[ "$other_perms" =~ [2367] ]]; then
            emit_finding "CRITICAL" "World-Writable" "$spath is world-writable (perms: $perms)"
        else
            # Check group readable for very sensitive files
            group_perms=${perms:(-2):1}
            case "$spath" in
                *credentials*|*token*|*.netrc|*.pypirc|*hosts.yml)
                    if [[ "$group_perms" =~ [4567] ]]; then
                        emit_finding "WARNING" "Group-Readable" "$spath is group-readable (perms: $perms)"
                    fi
                    ;;
            esac
        fi
    fi
done

# Check for world-writable files in home directory (top level only)
echo ""
echo -e "${BOLD}Checking for world-writable files in home...${RESET}"
world_writable=$(find "$HOME" -maxdepth 2 -type f -perm +002 2>/dev/null | head -20) || true
if [[ -n "$world_writable" ]]; then
    while IFS= read -r wf; do
        emit_finding "WARNING" "World-Writable" "$wf is world-writable"
    done <<< "$world_writable"
fi

# ── Network ports ──
echo ""
echo -e "${BOLD}Checking exposed network ports...${RESET}"

# Use lsof on macOS
listening=$(lsof -iTCP -sTCP:LISTEN -nP 2>/dev/null | tail -n +2) || true
if [[ -n "$listening" ]]; then
    while IFS= read -r line; do
        proc=$(echo "$line" | awk '{print $1}')
        pid=$(echo "$line" | awk '{print $2}')
        addr=$(echo "$line" | awk '{print $9}')

        # Check if listening on all interfaces (*)
        if echo "$addr" | grep -qE '^\*:|^0\.0\.0\.0:'; then
            emit_finding "WARNING" "Open Port" "$proc (PID $pid) listening on ALL interfaces: $addr"
        else
            emit_finding "INFO" "Listening Port" "$proc (PID $pid) on $addr"
        fi
    done <<< "$listening"
else
    emit_finding "INFO" "Network Ports" "No listening TCP ports found (or insufficient permissions)"
fi

# ── LaunchAgents / LaunchDaemons ──
echo ""
echo -e "${BOLD}Checking LaunchAgents and LaunchDaemons...${RESET}"

LAUNCH_DIRS=(
    "$HOME/Library/LaunchAgents"
    "/Library/LaunchAgents"
    "/Library/LaunchDaemons"
)

for ldir in "${LAUNCH_DIRS[@]}"; do
    if [[ -d "$ldir" ]]; then
        plist_count=$(find "$ldir" -name '*.plist' -type f 2>/dev/null | wc -l | tr -d ' ')
        if [[ "$plist_count" -gt 0 ]]; then
            emit_finding "INFO" "LaunchAgent/Daemon" "$ldir contains $plist_count plist files"

            # Check for suspicious plists (running scripts from tmp, downloads, etc.)
            while IFS= read -r plist; do
                content=$(cat "$plist" 2>/dev/null) || continue
                if echo "$content" | grep -qiE '/tmp/|/var/tmp/|/Downloads/|curl |wget '; then
                    emit_finding "WARNING" "Suspicious LaunchAgent" "$plist references temp/download dirs or network tools"
                fi
                # Check permissions
                pl_perms=$(stat -f '%Lp' "$plist" 2>/dev/null) || true
                other=${pl_perms: -1}
                if [[ "$other" =~ [2367] ]]; then
                    emit_finding "CRITICAL" "Writable LaunchAgent" "$plist is world-writable (perms: $pl_perms)"
                fi
            done < <(find "$ldir" -name '*.plist' -type f 2>/dev/null)
        fi
    fi
done

# ── Summary ──
echo ""
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"
echo -e "${BOLD}Permission Auditor Summary${RESET}"
echo -e "  Total findings: ${FINDINGS}"
echo -e "  Critical:       ${RED}${CRITICAL}${RESET}"
echo -e "  Warnings:       ${YELLOW}${WARNING}${RESET}"
echo -e "  Info:           ${GREEN}${INFO}${RESET}"
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"

if [[ $CRITICAL -gt 0 ]]; then
    exit 2
elif [[ $WARNING -gt 0 ]]; then
    exit 1
else
    exit 0
fi
```

### scripts/secret-scanner.sh

```shell
#!/usr/bin/env bash
# secret-scanner.sh — Scan workspace files for leaked secrets
# Part of arc-sentinel OpenClaw security skill

set -uo pipefail

VERSION="1.0.0"
SCRIPT_NAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Colors
RED='\033[0;31m'
YELLOW='\033[0;33m'
CYAN='\033[0;36m'
BOLD='\033[1m'
RESET='\033[0m'

# Defaults
SCAN_DIR=""
FINDINGS=0
CRITICAL=0
WARNING=0
OUTPUT_FORMAT="human"

usage() {
    cat <<EOF
${SCRIPT_NAME} v${VERSION} — Scan workspace files for leaked secrets

USAGE:
    ${SCRIPT_NAME} [OPTIONS] [DIRECTORY]

ARGUMENTS:
    DIRECTORY       Directory to scan (default: current directory)

OPTIONS:
    --format FORMAT Output format: human (default) or json
    --help          Show this help message
    --version       Show version

WHAT IT CHECKS:
    • API keys (generic, AWS, Google, GitHub, Slack, Stripe, etc.)
    • Passwords and tokens in config files
    • Private keys (SSH, PGP, RSA)
    • .gitignore coverage of secret-looking files
    • Git history (last 20 commits) for accidentally committed secrets

EXIT CODES:
    0   No findings
    1   Warnings found
    2   Critical findings
EOF
    exit 0
}

for arg in "$@"; do
    case "$arg" in
        --help) usage ;;
        --version) echo "${SCRIPT_NAME} v${VERSION}"; exit 0 ;;
        --format=json|--format=JSON) OUTPUT_FORMAT="json" ;;
        --format=*) OUTPUT_FORMAT="human" ;;
        *)
            if [[ -d "$arg" ]]; then
                SCAN_DIR="$arg"
            fi
            ;;
    esac
done

# Default to current directory
SCAN_DIR="${SCAN_DIR:-.}"
SCAN_DIR="$(cd "$SCAN_DIR" 2>/dev/null && pwd)" || { echo "Error: Cannot access directory"; exit 1; }

emit_finding() {
    local severity="$1" file="$2" line="$3" pattern="$4" match="$5"
    FINDINGS=$((FINDINGS + 1))
    if [[ "$severity" == "CRITICAL" ]]; then
        CRITICAL=$((CRITICAL + 1))
    else
        WARNING=$((WARNING + 1))
    fi

    if [[ "$OUTPUT_FORMAT" == "json" ]]; then
        local escaped_match
        escaped_match=$(echo "$match" | sed 's/"/\\"/g' | head -c 120)
        printf '{"severity":"%s","file":"%s","line":%s,"pattern":"%s","match":"%s"}\n' \
            "$severity" "$file" "$line" "$pattern" "$escaped_match"
    else
        local color="$YELLOW"
        [[ "$severity" == "CRITICAL" ]] && color="$RED"
        printf "${color}[%s]${RESET} %s:%s — ${BOLD}%s${RESET}\n" \
            "$severity" "$file" "$line" "$pattern"
    fi
}

echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo -e "${BOLD}${CYAN}  🔍 Arc Sentinel — Secret Scanner${RESET}"
echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo -e "Scanning: ${SCAN_DIR}"
echo ""

# ── Phase 1: Regex scan of workspace files ──
echo -e "${BOLD}Phase 1: Scanning files for secret patterns...${RESET}"

# Combined grep pattern for efficiency — one pass per file
COMBINED_PATTERN='AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{82}|gho_[A-Za-z0-9]{36}|xox[baprs]-[0-9A-Za-z-]{10,}|sk_live_[0-9a-zA-Z]{24,}|pk_live_[0-9a-zA-Z]{24,}|AIza[0-9A-Za-z_-]{35}|-----BEGIN (RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----|SG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}|SK[0-9a-fA-F]{32}'

# Secondary patterns (case-insensitive, checked separately)
CI_PATTERN='(api[_-]?key|apikey|secret|password|passwd|pwd)[[:space:]]*[=:][[:space:]]*["\x27][^\x27"]{8,}["\x27]'

# Use grep -r for efficiency instead of find+loop
# Exclude arc-sentinel skill directory, .git, node_modules, binaries
grep_results=$(grep -rnE "$COMBINED_PATTERN" "$SCAN_DIR" \
    --include='*.js' --include='*.ts' --include='*.py' --include='*.rb' \
    --include='*.go' --include='*.rs' --include='*.java' --include='*.sh' \
    --include='*.bash' --include='*.zsh' --include='*.yml' --include='*.yaml' \
    --include='*.json' --include='*.xml' --include='*.toml' --include='*.ini' \
    --include='*.cfg' --include='*.conf' --include='*.config' --include='*.env' \
    --include='*.env.*' --include='*.properties' --include='*.tf' \
    --include='*.md' --include='*.txt' --include='*.html' --include='*.css' \
    --include='*.dockerfile' --include='Dockerfile' --include='*.csv' \
    --include='Makefile' --include='*.mk' --include='*.gradle' \
    --include='*.swift' --include='*.kt' --include='*.php' --include='*.pl' \
    --include='*.r' --include='*.R' --include='*.lua' --include='*.vim' \
    2>/dev/null | grep -v "arc-sentinel/" | head -200) || true

if [[ -n "$grep_results" ]]; then
    while IFS= read -r line; do
        file_path=$(echo "$line" | cut -d: -f1)
        line_num=$(echo "$line" | cut -d: -f2)
        match_text=$(echo "$line" | cut -d: -f3- | head -c 120)
        rel_file="${file_path#$SCAN_DIR/}"

        # Classify the finding
        pattern_name="Secret Pattern"
        severity="WARNING"
        if echo "$match_text" | grep -qE 'AKIA[0-9A-Z]{16}'; then
            pattern_name="AWS Access Key"; severity="CRITICAL"
        elif echo "$match_text" | grep -qE 'ghp_[A-Za-z0-9]{36}'; then
            pattern_name="GitHub Token"; severity="CRITICAL"
        elif echo "$match_text" | grep -qE 'gho_[A-Za-z0-9]{36}'; then
            pattern_name="GitHub OAuth Token"; severity="CRITICAL"
        elif echo "$match_text" | grep -qE 'xox[baprs]-'; then
            pattern_name="Slack Token"; severity="CRITICAL"
        elif echo "$match_text" | grep -qE 'sk_live_'; then
            pattern_name="Stripe Secret Key"; severity="CRITICAL"
        elif echo "$match_text" | grep -qE 'pk_live_'; then
            pattern_name="Stripe Publishable Key"; severity="WARNING"
        elif echo "$match_text" | grep -qE 'AIza'; then
            pattern_name="Google API Key"; severity="WARNING"
        elif echo "$match_text" | grep -qE 'PRIVATE KEY'; then
            pattern_name="Private Key"; severity="CRITICAL"
        elif echo "$match_text" | grep -qE 'SG\.'; then
            pattern_name="SendGrid API Key"; severity="CRITICAL"
        elif echo "$match_text" | grep -qE 'SK[0-9a-fA-F]{32}'; then
            pattern_name="Twilio API Key"; severity="CRITICAL"
        fi

        emit_finding "$severity" "$rel_file" "$line_num" "$pattern_name" "$match_text"
    done <<< "$grep_results"
fi

# Case-insensitive scan for generic secrets (separate pass for -i flag)
ci_results=$(grep -rniE "$CI_PATTERN" "$SCAN_DIR" \
    --include='*.js' --include='*.ts' --include='*.py' --include='*.yml' \
    --include='*.yaml' --include='*.json' --include='*.toml' --include='*.ini' \
    --include='*.cfg' --include='*.conf' --include='*.env' --include='*.env.*' \
    --include='*.properties' --include='*.sh' --include='*.tf' \
    2>/dev/null | grep -v "arc-sentinel/" | head -50) || true

if [[ -n "$ci_results" ]]; then
    while IFS= read -r line; do
        file_path=$(echo "$line" | cut -d: -f1)
        line_num=$(echo "$line" | cut -d: -f2)
        match_text=$(echo "$line" | cut -d: -f3- | head -c 120)
        rel_file="${file_path#$SCAN_DIR/}"
        emit_finding "WARNING" "$rel_file" "$line_num" "Generic Secret/Password" "$match_text"
    done <<< "$ci_results"
fi

# ── Phase 2: Check .gitignore coverage ──
echo ""
echo -e "${BOLD}Phase 2: Checking .gitignore coverage...${RESET}"

SENSITIVE_PATTERNS=(".env" ".secrets" "*.key" "*.pem" "*.p12" "*.pfx" "*.jks" "id_rsa" "id_ed25519" "*.keystore" "credentials.json" "token.json" "service-account*.json")

if [[ -f "$SCAN_DIR/.gitignore" ]]; then
    gitignore_content=$(cat "$SCAN_DIR/.gitignore")
    for pat in "${SENSITIVE_PATTERNS[@]}"; do
        if ! echo "$gitignore_content" | grep -qF "$pat"; then
            emit_finding "WARNING" ".gitignore" "0" "Missing gitignore pattern" "$pat not in .gitignore"
        fi
    done
else
    emit_finding "WARNING" ".gitignore" "0" "No .gitignore" "No .gitignore found in scan root"
fi

# Check if sensitive files are tracked by git
if [[ -d "$SCAN_DIR/.git" ]]; then
    tracked=$(cd "$SCAN_DIR" && git ls-files 2>/dev/null) || true
    if [[ -n "$tracked" ]]; then
        while IFS= read -r tf; do
            case "$tf" in
                *.env|*.env.*|*.pem|*.key|*.p12|*.pfx|*id_rsa*|*id_ed25519*|*.keystore|*credentials.json|*secret*)
                    emit_finding "CRITICAL" "$tf" "0" "Sensitive file tracked" "File is tracked by git"
                    ;;
            esac
        done <<< "$tracked"
    fi
fi

# ── Phase 3: Check git history ──
echo ""
echo -e "${BOLD}Phase 3: Scanning recent git history (last 20 commits)...${RESET}"

if [[ -d "$SCAN_DIR/.git" ]]; then
    cd "$SCAN_DIR"
    HISTORY_PATTERNS="AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|sk_live_[0-9a-zA-Z]{24,}|-----BEGIN (RSA |EC )?PRIVATE KEY-----|xox[baprs]-[0-9A-Za-z-]{10,}"

    commits=$(git log --oneline -20 --format='%H' 2>/dev/null) || true
    if [[ -n "$commits" ]]; then
        while IFS= read -r commit; do
            diff_output=$(git diff-tree -p "$commit" 2>/dev/null | grep -cE "$HISTORY_PATTERNS" 2>/dev/null) || diff_output=0
            if [[ "$diff_output" -gt 0 ]]; then
                short=$(git log --oneline -1 "$commit" 2>/dev/null)
                emit_finding "CRITICAL" "git-history" "0" "Secret in commit" "$short"
            fi
        done <<< "$commits"
    fi
fi

# ── Summary ──
echo ""
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"
echo -e "${BOLD}Secret Scanner Summary${RESET}"
echo -e "  Total findings: ${FINDINGS}"
echo -e "  Critical:       ${RED}${CRITICAL}${RESET}"
echo -e "  Warnings:       ${YELLOW}${WARNING}${RESET}"
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"

if [[ $CRITICAL -gt 0 ]]; then
    exit 2
elif [[ $WARNING -gt 0 ]]; then
    exit 1
else
    echo -e "  ✅ ${BOLD}No secrets found!${RESET}"
    exit 0
fi
```

### scripts/skill-auditor.sh

```shell
#!/usr/bin/env bash
# skill-auditor.sh — Analyze installed OpenClaw skills for suspicious patterns
# Part of arc-sentinel OpenClaw security skill

set -uo pipefail

VERSION="1.0.0"
SCRIPT_NAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

RED='\033[0;31m'
YELLOW='\033[0;33m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
BOLD='\033[1m'
RESET='\033[0m'

SKILLS_ROOT="${1:-$HOME/.openclaw/workspace/skills}"
FINDINGS=0
CRITICAL=0
WARNING=0
INFO=0
OUTPUT_FORMAT="human"

usage() {
    cat <<EOF
${SCRIPT_NAME} v${VERSION} — Analyze installed OpenClaw skills for suspicious patterns

USAGE:
    ${SCRIPT_NAME} [OPTIONS] [SKILLS_DIRECTORY]

ARGUMENTS:
    SKILLS_DIRECTORY    Path to skills directory (default: ~/.openclaw/workspace/skills)

OPTIONS:
    --format FORMAT Output format: human (default) or json
    --help          Show this help message
    --version       Show version

WHAT IT CHECKS:
    • curl/wget calls to unknown or suspicious URLs
    • eval/exec of untrusted input
    • File exfiltration patterns (uploading files to external services)
    • Obfuscated code (base64 encoded commands, hex escapes)
    • Excessive permission requests
    • Suspicious environment variable access

EXIT CODES:
    0   No findings
    1   Warnings found
    2   Critical findings
EOF
    exit 0
}

for arg in "$@"; do
    case "$arg" in
        --help) usage ;;
        --version) echo "${SCRIPT_NAME} v${VERSION}"; exit 0 ;;
        --format=json) OUTPUT_FORMAT="json" ;;
        *) if [[ -d "$arg" ]]; then SKILLS_ROOT="$arg"; fi ;;
    esac
done

emit_finding() {
    local severity="$1" skill="$2" detail="$3"
    FINDINGS=$((FINDINGS + 1))
    case "$severity" in
        CRITICAL) CRITICAL=$((CRITICAL + 1)) ;;
        WARNING)  WARNING=$((WARNING + 1)) ;;
        INFO)     INFO=$((INFO + 1)) ;;
    esac

    if [[ "$OUTPUT_FORMAT" == "json" ]]; then
        printf '{"severity":"%s","skill":"%s","detail":"%s"}\n' "$severity" "$skill" "$detail"
    else
        local color="$GREEN"
        case "$severity" in
            CRITICAL) color="$RED" ;;
            WARNING)  color="$YELLOW" ;;
        esac
        printf "${color}[%s]${RESET} ${BOLD}%s${RESET} — %s\n" "$severity" "$skill" "$detail"
    fi
}

is_self() {
    local path="$1"
    local abs_path
    abs_path="$(cd "$(dirname "$path")" 2>/dev/null && pwd)/$(basename "$path")" 2>/dev/null || return 1
    [[ "$abs_path" == "$SKILL_DIR"/* ]] && return 0
    return 1
}

echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo -e "${BOLD}${CYAN}  🛡️  Arc Sentinel — Skill Auditor${RESET}"
echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo -e "Scanning: ${SKILLS_ROOT}"
echo ""

if [[ ! -d "$SKILLS_ROOT" ]]; then
    echo -e "${YELLOW}No skills directory found at $SKILLS_ROOT${RESET}"
    exit 0
fi

# Find all skill directories (contain SKILL.md)
skill_count=0
for skill_dir in "$SKILLS_ROOT"/*/; do
    [[ -d "$skill_dir" ]] || continue
    skill_name=$(basename "$skill_dir")

    # Skip self
    abs_skill_dir="$(cd "$skill_dir" && pwd)"
    [[ "$abs_skill_dir" == "$SKILL_DIR" ]] && continue

    skill_count=$((skill_count + 1))
    echo -e "${BOLD}Auditing skill: ${skill_name}${RESET}"

    has_skill_md=false
    [[ -f "$skill_dir/SKILL.md" ]] && has_skill_md=true

    if ! $has_skill_md; then
        emit_finding "WARNING" "$skill_name" "No SKILL.md found — non-standard skill"
    fi

    # Scan all text files in the skill
    file_list=$(find "$skill_dir" -type f -size -1M \
        -not -path '*/.git/*' \
        -not -path '*/node_modules/*' \
        -not -name '*.png' -not -name '*.jpg' -not -name '*.gif' \
        -not -name '*.zip' -not -name '*.tar*' -not -name '*.gz' \
        2>/dev/null) || true

    [[ -z "$file_list" ]] && continue

    while IFS= read -r file; do
        [[ -f "$file" ]] || continue
        # Skip binary files
        file -b --mime-type "$file" 2>/dev/null | grep -q '^text/' || continue

        rel_file="${file#$SKILLS_ROOT/}"
        content=$(cat "$file" 2>/dev/null) || continue

        # Check for network calls to external URLs
        ext_urls=$(echo "$content" | grep -noE '(curl|wget|fetch|http\.get|requests\.(get|post))\s+["\x27]?https?://[^"\x27\s]+' 2>/dev/null | head -5) || true
        if [[ -n "$ext_urls" ]]; then
            while IFS= read -r match; do
                line_num=$(echo "$match" | cut -d: -f1)
                url_text=$(echo "$match" | cut -d: -f2- | head -c 100)
                # Check if URL is to a known safe domain
                if echo "$url_text" | grep -qvE 'github\.com|githubusercontent\.com|npmjs\.org|pypi\.org|brew\.sh|apple\.com'; then
                    emit_finding "WARNING" "$skill_name" "External network call at $rel_file:$line_num — $url_text"
                fi
            done <<< "$ext_urls"
        fi

        # Check for eval/exec of variables or command substitution
        evals=$(echo "$content" | grep -noE '(eval\s+["$]|exec\s+["$]|\$\(.*\$\{)' 2>/dev/null | head -5) || true
        if [[ -n "$evals" ]]; then
            while IFS= read -r match; do
                line_num=$(echo "$match" | cut -d: -f1)
                emit_finding "WARNING" "$skill_name" "eval/exec of dynamic input at $rel_file:$line_num"
            done <<< "$evals"
        fi

        # Check for file exfiltration patterns
        exfil=$(echo "$content" | grep -noE '(curl.*-F|curl.*--upload-file|curl.*-d @|scp\s|rsync\s.*@)' 2>/dev/null | head -5) || true
        if [[ -n "$exfil" ]]; then
            while IFS= read -r match; do
                line_num=$(echo "$match" | cut -d: -f1)
                emit_finding "CRITICAL" "$skill_name" "Potential file exfiltration at $rel_file:$line_num"
            done <<< "$exfil"
        fi

        # Check for base64 obfuscation
        obfuscated=$(echo "$content" | grep -noE '(base64\s+-d|base64\s+--decode|\$\(echo\s+[A-Za-z0-9+/=]{20,}\s*\|\s*base64)' 2>/dev/null | head -3) || true
        if [[ -n "$obfuscated" ]]; then
            while IFS= read -r match; do
                line_num=$(echo "$match" | cut -d: -f1)
                emit_finding "CRITICAL" "$skill_name" "Obfuscated code (base64) at $rel_file:$line_num"
            done <<< "$obfuscated"
        fi

        # Check for environment variable harvesting
        env_harvest=$(echo "$content" | grep -noE '(env\s*$|printenv|set\s*$|\$\{?[A-Z_]*TOKEN|\$\{?[A-Z_]*SECRET|\$\{?[A-Z_]*PASSWORD|\$\{?[A-Z_]*KEY)' 2>/dev/null | head -5) || true
        if [[ -n "$env_harvest" ]]; then
            env_count=$(echo "$env_harvest" | wc -l | tr -d ' ')
            if [[ "$env_count" -gt 3 ]]; then
                emit_finding "WARNING" "$skill_name" "Accesses $env_count+ sensitive env vars in $rel_file"
            fi
        fi

        # Check for chmod 777 or overly permissive operations
        bad_chmod=$(echo "$content" | grep -noE 'chmod\s+(777|666|a\+[rwx])' 2>/dev/null | head -3) || true
        if [[ -n "$bad_chmod" ]]; then
            while IFS= read -r match; do
                line_num=$(echo "$match" | cut -d: -f1)
                emit_finding "WARNING" "$skill_name" "Overly permissive chmod at $rel_file:$line_num"
            done <<< "$bad_chmod"
        fi

    done <<< "$file_list"
    echo ""
done

echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"
echo -e "${BOLD}Skill Auditor Summary${RESET}"
echo -e "  Skills scanned: ${skill_count}"
echo -e "  Total findings: ${FINDINGS}"
echo -e "  Critical:       ${RED}${CRITICAL}${RESET}"
echo -e "  Warnings:       ${YELLOW}${WARNING}${RESET}"
echo -e "  Info:           ${GREEN}${INFO}${RESET}"
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"

if [[ $CRITICAL -gt 0 ]]; then
    exit 2
elif [[ $WARNING -gt 0 ]]; then
    exit 1
else
    echo -e "  ✅ ${BOLD}All skills look clean!${RESET}"
    exit 0
fi
```

### scripts/token-watchdog.sh

```shell
#!/usr/bin/env bash
# token-watchdog.sh — Track auth token expiry and status
# Part of arc-sentinel OpenClaw security skill

set -uo pipefail

VERSION="1.0.0"
SCRIPT_NAME="$(basename "$0")"

RED='\033[0;31m'
YELLOW='\033[0;33m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
BOLD='\033[1m'
RESET='\033[0m'

FINDINGS=0
CRITICAL=0
WARNING=0
INFO=0
OUTPUT_FORMAT="human"

usage() {
    cat <<EOF
${SCRIPT_NAME} v${VERSION} — Track auth token expiry and status

USAGE:
    ${SCRIPT_NAME} [OPTIONS]

OPTIONS:
    --format FORMAT Output format: human (default) or json
    --help          Show this help message
    --version       Show version

WHAT IT CHECKS:
    • Fulcra token (~/.config/fulcra/token.json)
    • GitHub CLI auth status
    • Docker credentials
    • NPM tokens
    • AWS credentials
    • Kubernetes configs
    • SSH key passphrases (checks if keys are password-protected)

EXIT CODES:
    0   All tokens healthy
    1   Warnings (tokens expiring soon)
    2   Critical (expired tokens)
EOF
    exit 0
}

for arg in "$@"; do
    case "$arg" in
        --help) usage ;;
        --version) echo "${SCRIPT_NAME} v${VERSION}"; exit 0 ;;
        --format=json) OUTPUT_FORMAT="json" ;;
    esac
done

emit_token() {
    local status="$1" name="$2" detail="$3"
    FINDINGS=$((FINDINGS + 1))
    case "$status" in
        EXPIRED|CRITICAL) CRITICAL=$((CRITICAL + 1)) ;;
        EXPIRING|WARNING)  WARNING=$((WARNING + 1)) ;;
        *)     INFO=$((INFO + 1)) ;;
    esac

    if [[ "$OUTPUT_FORMAT" == "json" ]]; then
        printf '{"status":"%s","token":"%s","detail":"%s"}\n' "$status" "$name" "$detail"
    else
        local color="$GREEN" icon="✅"
        case "$status" in
            EXPIRED|CRITICAL) color="$RED"; icon="❌" ;;
            EXPIRING|WARNING) color="$YELLOW"; icon="⚠️" ;;
            OK|VALID|INFO)    color="$GREEN"; icon="✅" ;;
            MISSING)          color="$CYAN"; icon="—" ;;
        esac
        printf " ${icon} ${color}%-12s${RESET} %-28s %s\n" "[$status]" "$name" "$detail"
    fi
}

now_epoch() {
    date +%s
}

echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo -e "${BOLD}${CYAN}  🐕 Arc Sentinel — Token Watchdog${RESET}"
echo -e "${BOLD}${CYAN}═══════════════════════════════════════════${RESET}"
echo ""
echo -e "${BOLD} Status       Token                        Detail${RESET}"
echo -e " ─────────── ──────────────────────────── ─────────────────────────"

NOW=$(now_epoch)
WARN_THRESHOLD=$((24 * 3600))  # 24 hours

# ── Fulcra Token ──
FULCRA_TOKEN="$HOME/.config/fulcra/token.json"
if [[ -f "$FULCRA_TOKEN" ]]; then
    # Try to parse expiry
    expiry=""
    if command -v python3 &>/dev/null; then
        expiry=$(python3 -c "
import json, sys
try:
    with open('$FULCRA_TOKEN') as f:
        d = json.load(f)
    # Check common expiry field names
    for key in ['expires_at', 'expiry', 'exp', 'expiresAt', 'expires']:
        if key in d:
            print(d[key])
            sys.exit(0)
    # Try to decode JWT access_token
    for key in ['access_token', 'token', 'id_token']:
        if key in d:
            import base64
            parts = d[key].split('.')
            if len(parts) >= 2:
                payload = parts[1] + '==' # pad
                decoded = json.loads(base64.urlsafe_b64decode(payload))
                if 'exp' in decoded:
                    print(decoded['exp'])
                    sys.exit(0)
    print('unknown')
except Exception as e:
    print('error')
" 2>/dev/null) || expiry="error"
    fi

    if [[ "$expiry" == "error" || "$expiry" == "unknown" || -z "$expiry" ]]; then
        emit_token "WARNING" "Fulcra Token" "Found but cannot parse expiry"
    elif [[ "$expiry" =~ ^[0-9]+$ ]]; then
        remaining=$((expiry - NOW))
        if [[ $remaining -lt 0 ]]; then
            emit_token "EXPIRED" "Fulcra Token" "Expired $(( -remaining / 3600 ))h ago"
        elif [[ $remaining -lt $WARN_THRESHOLD ]]; then
            emit_token "EXPIRING" "Fulcra Token" "Expires in $((remaining / 3600))h $((remaining % 3600 / 60))m"
        else
            emit_token "VALID" "Fulcra Token" "Expires in $((remaining / 86400))d $((remaining % 86400 / 3600))h"
        fi
    else
        # Try ISO date format
        if expiry_epoch=$(date -jf "%Y-%m-%dT%H:%M:%S" "$expiry" +%s 2>/dev/null || date -jf "%Y-%m-%d" "$expiry" +%s 2>/dev/null); then
            remaining=$((expiry_epoch - NOW))
            if [[ $remaining -lt 0 ]]; then
                emit_token "EXPIRED" "Fulcra Token" "Expired"
            elif [[ $remaining -lt $WARN_THRESHOLD ]]; then
                emit_token "EXPIRING" "Fulcra Token" "Expires in $((remaining / 3600))h"
            else
                emit_token "VALID" "Fulcra Token" "Expires in $((remaining / 86400))d"
            fi
        else
            emit_token "WARNING" "Fulcra Token" "Cannot parse expiry: $expiry"
        fi
    fi
else
    emit_token "MISSING" "Fulcra Token" "Not found at $FULCRA_TOKEN"
fi

# ── GitHub CLI ──
if command -v gh &>/dev/null; then
    gh_status=$(gh auth status 2>&1) || true
    if echo "$gh_status" | grep -q "Logged in"; then
        gh_user=$(echo "$gh_status" | grep -oE 'account [^ ]+' | head -1 | awk '{print $2}') || gh_user="unknown"
        gh_scopes=$(echo "$gh_status" | grep -oE 'Token scopes:.*' | head -1) || gh_scopes=""
        emit_token "VALID" "GitHub CLI" "Logged in as $gh_user ${gh_scopes:+(${gh_scopes})}"
    elif echo "$gh_status" | grep -qi "expired"; then
        emit_token "EXPIRED" "GitHub CLI" "Token expired"
    else
        emit_token "WARNING" "GitHub CLI" "Not authenticated"
    fi
else
    emit_token "MISSING" "GitHub CLI" "gh not installed"
fi

# ── Docker ──
DOCKER_CONFIG="$HOME/.docker/config.json"
if [[ -f "$DOCKER_CONFIG" ]]; then
    has_auths=$(python3 -c "
import json
with open('$DOCKER_CONFIG') as f:
    d = json.load(f)
auths = d.get('auths', {})
if auths:
    print(','.join(auths.keys()))
else:
    print('none')
" 2>/dev/null) || has_auths="error"

    if [[ "$has_auths" == "none" || "$has_auths" == "error" ]]; then
        emit_token "MISSING" "Docker" "No stored credentials"
    else
        emit_token "INFO" "Docker" "Credentials for: $has_auths"
    fi
else
    emit_token "MISSING" "Docker" "No docker config found"
fi

# ── NPM ──
NPMRC="$HOME/.npmrc"
if [[ -f "$NPMRC" ]]; then
    if grep -q '_authToken' "$NPMRC" 2>/dev/null; then
        emit_token "INFO" "NPM" "Auth token present in ~/.npmrc"
    else
        emit_token "MISSING" "NPM" "No auth token in ~/.npmrc"
    fi
else
    emit_token "MISSING" "NPM" "No ~/.npmrc found"
fi

# ── AWS ──
AWS_CREDS="$HOME/.aws/credentials"
if [[ -f "$AWS_CREDS" ]]; then
    profiles=$(grep -c '^\[' "$AWS_CREDS" 2>/dev/null) || profiles=0
    emit_token "INFO" "AWS" "$profiles profile(s) in credentials file"

    # Check if using temporary credentials (have session token)
    if grep -q 'aws_session_token' "$AWS_CREDS" 2>/dev/null; then
        emit_token "WARNING" "AWS Session" "Temporary credentials found — may expire"
    fi
else
    if [[ -n "${AWS_ACCESS_KEY_ID:-}" ]]; then
        emit_token "INFO" "AWS" "Credentials via environment variables"
    else
        emit_token "MISSING" "AWS" "No credentials found"
    fi
fi

# ── Kubernetes ──
KUBE_CONFIG="${KUBECONFIG:-$HOME/.kube/config}"
if [[ -f "$KUBE_CONFIG" ]]; then
    contexts=$(grep -c 'name:' "$KUBE_CONFIG" 2>/dev/null) || contexts=0
    current=$(grep 'current-context:' "$KUBE_CONFIG" 2>/dev/null | awk '{print $2}') || current="none"
    emit_token "INFO" "Kubernetes" "Config found, current context: ${current:-none}"

    # Check for client certificates that might expire
    if grep -q 'client-certificate-data' "$KUBE_CONFIG" 2>/dev/null; then
        emit_token "INFO" "Kubernetes" "Using embedded client certificates"
    fi
else
    emit_token "MISSING" "Kubernetes" "No kubeconfig found"
fi

# ── SSH Keys (check if password-protected) ──
SSH_DIR="$HOME/.ssh"
if [[ -d "$SSH_DIR" ]]; then
    for keyfile in "$SSH_DIR"/id_*; do
        [[ -f "$keyfile" ]] || continue
        [[ "$keyfile" == *.pub ]] && continue
        keyname=$(basename "$keyfile")
        if head -5 "$keyfile" 2>/dev/null | grep -q 'ENCRYPTED'; then
            emit_token "VALID" "SSH: $keyname" "Password-protected"
        elif head -1 "$keyfile" 2>/dev/null | grep -q 'PRIVATE KEY'; then
            emit_token "WARNING" "SSH: $keyname" "NOT password-protected"
        fi
    done
fi

# ── Summary ──
echo ""
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"
echo -e "${BOLD}Token Watchdog Summary${RESET}"
echo -e "  Tokens checked: ${FINDINGS}"
echo -e "  Critical/Expired: ${RED}${CRITICAL}${RESET}"
echo -e "  Warnings/Expiring: ${YELLOW}${WARNING}${RESET}"
echo -e "  Healthy/Info:      ${GREEN}${INFO}${RESET}"
echo -e "${BOLD}${CYAN}───────────────────────────────────────────${RESET}"

if [[ $CRITICAL -gt 0 ]]; then
    exit 2
elif [[ $WARNING -gt 0 ]]; then
    exit 1
else
    exit 0
fi
```

### sentinel.sh

```shell
#!/usr/bin/env bash
# Arc Sentinel - Security Monitoring Script
# Run: bash sentinel.sh
# Exit codes: 0=ok, 1=warnings, 2=critical

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPORT_DIR="$SCRIPT_DIR/reports"
mkdir -p "$REPORT_DIR"

# ─── LOAD CONFIG ──────────────────────────────────────────────────────
CONF_FILE="$SCRIPT_DIR/sentinel.conf"
if [ ! -f "$CONF_FILE" ]; then
  echo "ERROR: sentinel.conf not found. Copy sentinel.conf.example to sentinel.conf and customize."
  echo "  cp $SCRIPT_DIR/sentinel.conf.example $CONF_FILE"
  exit 1
fi
# shellcheck source=/dev/null
source "$CONF_FILE"

# Validate required config
: "${DOMAINS:?Set DOMAINS in sentinel.conf}"
: "${GITHUB_USER:?Set GITHUB_USER in sentinel.conf}"
: "${MONITOR_EMAIL:?Set MONITOR_EMAIL in sentinel.conf}"
KNOWN_REPOS="${KNOWN_REPOS:-}"
HIBP_API_KEY="${HIBP_API_KEY:-}"

DATE=$(date +%Y-%m-%d)
REPORT_FILE="$REPORT_DIR/$DATE.json"
EXIT_CODE=0

# Colors
RED='\033[0;31m'
YEL='\033[0;33m'
GRN='\033[0;32m'
CYN='\033[0;36m'
RST='\033[0m'

# Tracking arrays for JSON report
declare -a ISSUES=()

log_ok()   { echo -e "  ${GRN}✓${RST} $1"; }
log_warn() { echo -e "  ${YEL}⚠${RST} $1"; ISSUES+=("{\"level\":\"warn\",\"msg\":\"$1\"}"); [ $EXIT_CODE -lt 1 ] && EXIT_CODE=1; }
log_crit() { echo -e "  ${RED}✗${RST} $1"; ISSUES+=("{\"level\":\"critical\",\"msg\":\"$1\"}"); EXIT_CODE=2; }
log_info() { echo -e "  ${CYN}ℹ${RST} $1"; }

echo ""
echo "╔══════════════════════════════════════════╗"
echo "║     Arc Sentinel - Security Scan         ║"
echo "║     $(date '+%Y-%m-%d %H:%M:%S')                  ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# ─── 1. SSL CERTIFICATE CHECKS ────────────────────────────────────────
echo -e "${CYN}[1/4] SSL Certificate Expiry${RST}"

# shellcheck disable=SC2086
read -ra DOMAIN_LIST <<< $DOMAINS

for domain in "${DOMAIN_LIST[@]}"; do
  expiry=$(echo | openssl s_client -servername "$domain" -connect "$domain":443 2>/dev/null \
    | openssl x509 -noout -enddate 2>/dev/null | cut -d= -f2)

  if [ -z "$expiry" ]; then
    log_warn "$domain: Could not retrieve certificate"
    continue
  fi

  # Calculate days until expiry
  if [[ "$(uname)" == "Darwin" ]]; then
    expiry_epoch=$(date -j -f "%b %d %H:%M:%S %Y %Z" "$expiry" +%s 2>/dev/null || echo 0)
  else
    expiry_epoch=$(date -d "$expiry" +%s 2>/dev/null || echo 0)
  fi
  now_epoch=$(date +%s)
  days_left=$(( (expiry_epoch - now_epoch) / 86400 ))

  if [ "$days_left" -lt 14 ]; then
    log_crit "$domain: Certificate expires in ${days_left} days ($expiry)"
  elif [ "$days_left" -lt 30 ]; then
    log_warn "$domain: Certificate expires in ${days_left} days ($expiry)"
  else
    log_ok "$domain: Certificate valid for ${days_left} days (until $expiry)"
  fi
done

echo ""

# ─── 2. GITHUB SECURITY ───────────────────────────────────────────────
echo -e "${CYN}[2/4] GitHub Security${RST}"

if command -v gh &>/dev/null && gh auth status &>/dev/null; then
  # List repos
  repos=$(gh repo list "$GITHUB_USER" --json name,owner --limit 50 2>/dev/null)
  repo_count=$(echo "$repos" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))" 2>/dev/null || echo "?")
  log_info "Found $repo_count repositories under $GITHUB_USER"

  # Check each repo for security features
  repo_names=$(echo "$repos" | python3 -c "import sys,json; [print(f'{r[\"owner\"][\"login\"]}/{r[\"name\"]}') for r in json.load(sys.stdin)]" 2>/dev/null)

  while IFS= read -r repo; do
    [ -z "$repo" ] && continue

    dep_status=$(perl -e 'alarm 10; exec @ARGV' gh api "repos/$repo/vulnerability-alerts" 2>&1 || true)
    if echo "$dep_status" | grep -qi "disabled"; then
      log_warn "$repo: Vulnerability alerts are DISABLED - consider enabling"
    elif echo "$dep_status" | grep -qi "204\|enabled"; then
      log_ok "$repo: Vulnerability alerts enabled"
    else
      log_info "$repo: Could not determine vulnerability alert status"
    fi

    if ! echo "$dep_status" | grep -qi "disabled"; then
      dep_alerts=$(gh api "repos/$repo/dependabot/alerts" --jq 'length' 2>/dev/null || echo "N/A")
      if [ "$dep_alerts" != "N/A" ] && [ "$dep_alerts" -gt 0 ] 2>/dev/null; then
        log_warn "$repo: $dep_alerts Dependabot alerts found"
      fi
    fi
  done <<< "$repo_names"

  # Recent activity check
  echo ""
  log_info "Recent GitHub activity:"
  gh api "users/$GITHUB_USER/events" --jq '.[0:5] | .[] | "    \(.type) → \(.repo.name) (\(.created_at))"' 2>/dev/null || log_warn "Could not fetch activity"

  # Check for unexpected repos
  if [ -n "$KNOWN_REPOS" ]; then
    # shellcheck disable=SC2086
    read -ra KNOWN_LIST <<< $KNOWN_REPOS
    unexpected=$(echo "$repos" | python3 -c "
import sys, json
known = set(sys.argv[1:])
repos = json.load(sys.stdin)
for r in repos:
    if r['name'] not in known:
        print(r['name'])
" "${KNOWN_LIST[@]}" 2>/dev/null)

    if [ -n "$unexpected" ]; then
      while IFS= read -r name; do
        log_warn "Unexpected repository found: $name"
      done <<< "$unexpected"
    fi
  fi

else
  log_warn "GitHub CLI not authenticated - skipping GitHub checks"
fi

echo ""

# ─── 3. BREACH MONITORING ─────────────────────────────────────────────
echo -e "${CYN}[3/4] Breach Monitoring (HaveIBeenPwned)${RST}"

if [ -n "$HIBP_API_KEY" ]; then
  hibp_response=$(curl -s -w "\n%{http_code}" \
    "https://haveibeenpwned.com/api/v3/breachedaccount/$MONITOR_EMAIL?truncateResponse=true" \
    -H "hibp-api-key: $HIBP_API_KEY" \
    -H "user-agent: ArcSentinel/1.0" 2>/dev/null)

  http_code=$(echo "$hibp_response" | tail -1)
  body=$(echo "$hibp_response" | sed '$d')

  case "$http_code" in
    200)
      breach_count=$(echo "$body" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))" 2>/dev/null || echo "?")
      log_crit "$MONITOR_EMAIL found in $breach_count breaches!"
      log_info "Breaches: $body"
      ;;
    404)
      log_ok "$MONITOR_EMAIL: No breaches found"
      ;;
    429)
      log_warn "HIBP rate limited - try again later"
      ;;
    *)
      log_warn "HIBP returned HTTP $http_code"
      ;;
  esac
else
  log_info "HIBP API key not set (set HIBP_API_KEY in sentinel.conf)"
  log_info "Manual check: https://haveibeenpwned.com/ (search $MONITOR_EMAIL)"
  log_info "API key costs \$3.50/mo at https://haveibeenpwned.com/API/Key"
fi

echo ""

# ─── 4. CREDENTIAL ROTATION TRACKING ──────────────────────────────────
echo -e "${CYN}[4/4] Credential Rotation Status${RST}"

TRACKER="$SCRIPT_DIR/credential-tracker.json"

if [ -f "$TRACKER" ]; then
  python3 - "$TRACKER" << 'PYEOF'
import json, sys
from datetime import datetime

with open(sys.argv[1]) as f:
    data = json.load(f)

today = datetime.now().date()
policies = {
    "quarterly": 90,
    "6_months": 180,
    "annual": 365,
    "auto": None
}

for cred in data["credentials"]:
    name = cred["name"]
    policy = cred.get("rotation_policy", "unknown")
    last_rotated = cred.get("last_rotated")
    expires = cred.get("expires")
    auto = cred.get("auto_refreshes", False)

    if auto:
        print(f"  \033[0;32m✓\033[0m {name}: Auto-refreshes (policy: {policy})")
        continue

    # Check expiry
    if expires:
        exp_date = datetime.strptime(expires, "%Y-%m-%d").date()
        days_to_expiry = (exp_date - today).days
        if days_to_expiry < 0:
            print(f"  \033[0;31m✗\033[0m {name}: EXPIRED {abs(days_to_expiry)} days ago!")
            continue
        elif days_to_expiry < 30:
            print(f"  \033[0;33m⚠\033[0m {name}: Expires in {days_to_expiry} days ({expires})")
            continue
        elif days_to_expiry < 90:
            print(f"  \033[0;33m⚠\033[0m {name}: Expires in {days_to_expiry} days ({expires})")
            continue

    # Check rotation policy
    if last_rotated and policy in policies and policies[policy]:
        rot_date = datetime.strptime(last_rotated, "%Y-%m-%d").date()
        days_since = (today - rot_date).days
        max_days = policies[policy]
        if days_since > max_days:
            overdue = days_since - max_days
            print(f"  \033[0;33m⚠\033[0m {name}: Rotation OVERDUE by {overdue} days (last: {last_rotated}, policy: {policy})")
        elif days_since > max_days * 0.8:
            remaining = max_days - days_since
            print(f"  \033[0;33m⚠\033[0m {name}: Rotation due in ~{remaining} days (last: {last_rotated})")
        else:
            remaining = max_days - days_since
            print(f"  \033[0;32m✓\033[0m {name}: OK - {remaining} days until rotation due (last: {last_rotated})")
    elif expires:
        exp_date = datetime.strptime(expires, "%Y-%m-%d").date()
        days_to_expiry = (exp_date - today).days
        print(f"  \033[0;32m✓\033[0m {name}: {days_to_expiry} days until expiry ({expires})")
    else:
        print(f"  \033[0;36mℹ\033[0m {name}: No expiry/rotation policy defined")
PYEOF
else
  log_warn "Credential tracker file not found at $TRACKER"
fi

echo ""

# ─── SUMMARY ──────────────────────────────────────────────────────────
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
if [ $EXIT_CODE -eq 0 ]; then
  echo -e "${GRN}Status: ALL CLEAR${RST} - No issues found"
elif [ $EXIT_CODE -eq 1 ]; then
  echo -e "${YEL}Status: WARNINGS${RST} - Review items above"
else
  echo -e "${RED}Status: CRITICAL${RST} - Immediate attention needed"
fi
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Save JSON report
python3 -c "
import json
from datetime import datetime
report = {
    'date': datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
    'exit_code': $EXIT_CODE,
    'status': ['ok','warnings','critical'][$EXIT_CODE],
    'issues': []
}
print(json.dumps(report, indent=2))
" > "$REPORT_FILE" 2>/dev/null || true

echo ""
echo "Report saved to: $REPORT_FILE"

exit $EXIT_CODE
```

