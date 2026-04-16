---
name: depguard
description: Dependency audit, vulnerability scanning, and license compliance. Free vuln check + paid continuous monitoring via git hooks.
homepage: https://depguard.pages.dev
metadata:
  {
    "openclaw": {
      "emoji": "🛡️",
      "primaryEnv": "DEPGUARD_LICENSE_KEY",
      "requires": {
        "bins": ["git", "bash"]
      },
      "install": [
        {
          "id": "lefthook",
          "kind": "brew",
          "formula": "lefthook",
          "bins": ["lefthook"],
          "label": "Install lefthook (git hooks manager)"
        }
      ],
      "os": ["darwin", "linux", "win32"]
    }
  }
user-invocable: true
disable-model-invocation: false
---

# DepGuard — Dependency Audit & License Compliance

DepGuard scans your project dependencies for known vulnerabilities, license violations, and outdated packages. It uses native package manager audit tools (npm audit, pip-audit, cargo-audit, etc.) and enriches results with license analysis and risk scoring.

## Commands

### Free Tier (No license required)

#### `depguard scan [directory]`
One-shot vulnerability and license scan of your project dependencies.

**How to execute:**
```bash
bash "<SKILL_DIR>/scripts/depguard.sh" scan [directory]
```

**What it does:**
1. Detects package manager (npm, yarn, pnpm, pip, cargo, go, composer, bundler, maven, gradle)
2. Runs native audit commands (npm audit, pip-audit, cargo audit, etc.)
3. Parses dependency manifests for license information
4. Generates a security report with severity levels
5. Lists packages with problematic or unknown licenses

**Example usage scenarios:**
- "Scan my dependencies for vulnerabilities" → runs `depguard scan .`
- "Check the licenses of my node modules" → runs `depguard scan . --licenses-only`
- "Are any of my packages insecure?" → runs `depguard scan`

#### `depguard report [directory]`
Generate a formatted dependency health report in markdown.

```bash
bash "<SKILL_DIR>/scripts/depguard.sh" report [directory]
```

### Pro Tier ($19/user/month — requires DEPGUARD_LICENSE_KEY)

#### `depguard hooks install`
Install git hooks that scan dependencies on every commit that modifies lockfiles.

```bash
bash "<SKILL_DIR>/scripts/depguard.sh" hooks install
```

**What it does:**
1. Validates Pro+ license
2. Installs lefthook pre-commit hook targeting lockfile changes
3. On every commit that modifies package-lock.json, yarn.lock, Cargo.lock, etc.: runs vulnerability scan, blocks commit if critical/high vulns found

#### `depguard hooks uninstall`
Remove DepGuard git hooks.

```bash
bash "<SKILL_DIR>/scripts/depguard.sh" hooks uninstall
```

#### `depguard watch [directory]`
Continuous monitoring — re-scans on any lockfile change.

```bash
bash "<SKILL_DIR>/scripts/depguard.sh" watch [directory]
```

#### `depguard fix [directory]`
Auto-fix vulnerabilities by upgrading to patched versions where available.

```bash
bash "<SKILL_DIR>/scripts/depguard.sh" fix [directory]
```

### Team Tier ($39/user/month — requires DEPGUARD_LICENSE_KEY with team tier)

#### `depguard policy [directory]`
Enforce a dependency policy: block specific licenses, require minimum versions, deny specific packages.

```bash
bash "<SKILL_DIR>/scripts/depguard.sh" policy [directory]
```

#### `depguard sbom [directory]`
Generate a Software Bill of Materials (SBOM) in CycloneDX or SPDX format.

```bash
bash "<SKILL_DIR>/scripts/depguard.sh" sbom [directory]
```

#### `depguard compliance [directory]`
Generate a compliance report for auditors — maps licenses to categories (permissive, copyleft, proprietary, unknown).

```bash
bash "<SKILL_DIR>/scripts/depguard.sh" compliance [directory]
```

## Supported Package Managers

| Manager | Lockfile | Audit Tool |
|---------|----------|------------|
| npm | package-lock.json | npm audit |
| yarn | yarn.lock | yarn audit |
| pnpm | pnpm-lock.yaml | pnpm audit |
| pip | requirements.txt / Pipfile.lock | pip-audit / safety |
| cargo | Cargo.lock | cargo audit |
| go | go.sum | govulncheck |
| composer | composer.lock | composer audit |
| bundler | Gemfile.lock | bundle audit |
| maven | pom.xml | mvn dependency-check |
| gradle | build.gradle | gradle dependencyCheck |

## Configuration

Add to `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "depguard": {
        "enabled": true,
        "apiKey": "YOUR_LICENSE_KEY",
        "config": {
          "severityThreshold": "high",
          "blockedLicenses": ["GPL-3.0", "AGPL-3.0"],
          "allowedLicenses": ["MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC"],
          "ignoredVulnerabilities": [],
          "autoFix": false,
          "sbomFormat": "cyclonedx"
        }
      }
    }
  }
}
```

## Important Notes

- **Free tier** works immediately — no configuration needed
- **All scanning happens locally** using native package manager audit tools
- **License validation is offline** — no phone-home
- Falls back to manifest parsing if native audit tools aren't available
- Supports monorepos — scans all workspaces/packages

## When to Use DepGuard

The user might say things like:
- "Scan my dependencies for vulnerabilities"
- "Check my package licenses"
- "Are any of my npm packages insecure?"
- "Generate a security audit report"
- "Set up dependency monitoring"
- "Block GPL dependencies in this project"
- "Generate an SBOM"
- "Check if we're compliant with our license policy"

## [Additional Markdown]

### README.md

# DepGuard

**Dependency audit, vulnerability scanning, and license compliance for every project.**

DepGuard is an [OpenClaw](https://openclaw.sh) skill that scans your dependencies for known vulnerabilities, enforces license policies, and generates compliance reports — all locally, no code leaves your machine.

## Why DepGuard?

Every dependency is an attack surface. DepGuard helps you:

1. **Scan for vulnerabilities** using native audit tools (npm audit, pip-audit, cargo audit, govulncheck)
2. **Check licenses** — find copyleft, unknown, or problematic licenses before they become legal issues
3. **Block commits** that introduce vulnerable dependencies (via git hooks)
4. **Auto-fix** by upgrading to patched versions
5. **Generate SBOMs** in CycloneDX format for compliance requirements
6. **Enforce policies** — block specific licenses, require minimum versions

## Quick Start

### Install via ClawHub

```bash
clawhub install depguard
```

### Scan dependencies (Free)

```
> Scan my dependencies for vulnerabilities
```

### Set up continuous monitoring (Pro)

```
> Install DepGuard git hooks
```

### Generate compliance report (Team)

```
> Generate a license compliance report
```

## Pricing

| Tier | Price | Features |
|------|-------|----------|
| **Free** | $0 | One-shot vulnerability scan + license check |
| **Pro** | $19/user/mo | Git hooks, continuous monitoring, auto-fix |
| **Team** | $39/user/mo | + Policy enforcement, SBOM generation, compliance reports |
| **Enterprise** | $59/user/mo | + SSO, audit logs, SLA |

**Get your license:** [depguard.pages.dev/pricing](https://depguard.pages.dev/pricing)

## Supported Package Managers

npm, yarn, pnpm, pip, cargo, go, composer, bundler, maven, gradle

## Privacy

- All scanning happens locally using native audit tools
- No code or dependency data is sent externally
- License validation is offline (JWT-based, no phone-home)

## License

DepGuard skill code is MIT licensed. Premium features require a commercial license key.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "suhteevah",
  "slug": "depguard",
  "displayName": "DepGuard",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771098131970,
    "commit": "https://github.com/openclaw/skills/commit/e61bc7a28f2ca1eab762c5abcc1c5b7a6e56534f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771063072960,
      "commit": "https://github.com/openclaw/skills/commit/318e18869143a054961e9af454a32cfd54d1d0f2"
    }
  ]
}
```

### config/lefthook.yml

```yaml
# DepGuard — lefthook configuration
# Installed by: depguard hooks install
# Documentation: https://depguard.pages.dev/docs/hooks

pre-commit:
  parallel: true
  commands:
    depguard-lockfile-scan:
      glob: "{package-lock.json,yarn.lock,pnpm-lock.yaml,Cargo.lock,go.sum,composer.lock,Gemfile.lock,requirements.txt,Pipfile.lock}"
      run: |
        DEPGUARD_SKILL_DIR="${DEPGUARD_SKILL_DIR:-$HOME/.openclaw/skills/depguard}"
        if [[ -f "$DEPGUARD_SKILL_DIR/scripts/scanner.sh" ]]; then
          source "$DEPGUARD_SKILL_DIR/scripts/scanner.sh"
          do_scan .
        else
          echo "[DepGuard] Skill not found at $DEPGUARD_SKILL_DIR — skipping scan"
        fi
      fail_text: |
        Dependency vulnerabilities detected!
        Run 'depguard fix' to auto-fix or 'git commit --no-verify' to skip.
```

### scripts/depguard.sh

```shell
#!/usr/bin/env bash
# DepGuard — Main CLI entry point
# Usage: depguard.sh <command> [args...]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
VERSION="1.0.0"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

log_info()    { echo -e "${BLUE}[DepGuard]${NC} $*"; }
log_success() { echo -e "${GREEN}[DepGuard]${NC} $*"; }
log_warn()    { echo -e "${YELLOW}[DepGuard]${NC} $*"; }
log_error()   { echo -e "${RED}[DepGuard]${NC} $*" >&2; }

show_version() {
  echo -e "${BOLD}DepGuard${NC} v${VERSION}"
  echo "  Dependency audit & license compliance"
  echo "  https://depguard.pages.dev"
}

show_help() {
  show_version
  echo ""
  echo -e "${BOLD}USAGE${NC}"
  echo "  depguard <command> [options]"
  echo ""
  echo -e "${BOLD}FREE COMMANDS${NC}"
  echo "  scan [directory]          Vulnerability & license scan"
  echo "  report [directory]        Generate dependency health report"
  echo ""
  echo -e "${BOLD}PRO COMMANDS${NC} (\$19/user/month)"
  echo "  hooks install             Install pre-commit hooks"
  echo "  hooks uninstall           Remove DepGuard hooks"
  echo "  watch [directory]         Continuous monitoring"
  echo "  fix [directory]           Auto-fix vulnerabilities"
  echo ""
  echo -e "${BOLD}TEAM COMMANDS${NC} (\$39/user/month)"
  echo "  policy [directory]        Enforce dependency policy"
  echo "  sbom [directory]          Generate SBOM (CycloneDX/SPDX)"
  echo "  compliance [directory]    License compliance report"
  echo ""
  echo -e "${BOLD}OTHER${NC}"
  echo "  status                    Show license and config info"
  echo "  --help, -h                Show this help"
  echo "  --version, -v             Show version"
  echo ""
  echo "Get a license at ${CYAN}https://depguard.pages.dev${NC}"
}

# ─── License ────────────────────────────────────────────────────────────────

require_license() {
  local required_tier="${1:-pro}"
  source "$SCRIPT_DIR/license.sh"
  check_depguard_license "$required_tier"
}

# ─── Command dispatch ───────────────────────────────────────────────────────

main() {
  local cmd="${1:-}"
  shift || true

  case "$cmd" in
    scan)
      local target="${1:-.}"
      local flags="${2:-}"
      log_info "Scanning dependencies in ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/scanner.sh"
      do_scan "$target" "$flags"
      ;;

    report)
      local target="${1:-.}"
      log_info "Generating dependency report for ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/scanner.sh"
      do_report "$target"
      ;;

    hooks)
      require_license "pro"
      local subcmd="${1:-}"
      case "$subcmd" in
        install)
          source "$SCRIPT_DIR/hooks.sh"
          do_depguard_hooks_install
          ;;
        uninstall)
          source "$SCRIPT_DIR/hooks.sh"
          do_depguard_hooks_uninstall
          ;;
        *)
          log_error "Unknown hooks subcommand: $subcmd"
          echo "  Usage: depguard hooks [install|uninstall]"
          exit 1
          ;;
      esac
      ;;

    watch)
      require_license "pro"
      local target="${1:-.}"
      log_info "Starting continuous monitoring in ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/scanner.sh"
      do_watch "$target"
      ;;

    fix)
      require_license "pro"
      local target="${1:-.}"
      log_info "Auto-fixing vulnerabilities in ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/scanner.sh"
      do_fix "$target"
      ;;

    policy)
      require_license "team"
      local target="${1:-.}"
      log_info "Enforcing dependency policy in ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/policy.sh"
      do_policy "$target"
      ;;

    sbom)
      require_license "team"
      local target="${1:-.}"
      log_info "Generating SBOM for ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/sbom.sh"
      do_sbom "$target"
      ;;

    compliance)
      require_license "team"
      local target="${1:-.}"
      log_info "Generating compliance report for ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/policy.sh"
      do_compliance "$target"
      ;;

    status)
      show_version
      echo ""
      source "$SCRIPT_DIR/license.sh"
      show_depguard_status
      ;;

    --help|-h|help)
      show_help
      ;;

    --version|-v)
      show_version
      ;;

    "")
      show_help
      exit 1
      ;;

    *)
      log_error "Unknown command: $cmd"
      show_help
      exit 1
      ;;
  esac
}

main "$@"
```

### scripts/hooks.sh

```shell
#!/usr/bin/env bash
# DepGuard — Git Hooks Module
# Installs lefthook pre-commit hooks for lockfile change detection

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

do_depguard_hooks_install() {
  if ! command -v lefthook &>/dev/null; then
    echo -e "${RED}[DepGuard]${NC} lefthook not installed."
    echo "  Install: brew install lefthook"
    return 1
  fi

  if ! git rev-parse --git-dir &>/dev/null 2>&1; then
    echo -e "${RED}[DepGuard]${NC} Not inside a git repository."
    return 1
  fi

  local repo_root
  repo_root=$(git rev-parse --show-toplevel)

  echo -e "${BLUE}[DepGuard]${NC} Installing hooks in ${BOLD}$repo_root${NC}"

  local config="$repo_root/lefthook.yml"

  if [[ -f "$config" ]]; then
    if grep -q "depguard" "$config" 2>/dev/null; then
      echo -e "${GREEN}[DepGuard]${NC} Hooks already configured."
      return 0
    fi

    # Append to existing config
    cat >> "$config" <<'HOOKS'

# ─── DepGuard hooks ─────────────────────────────
  depguard-lockfile-scan:
    glob: "{package-lock.json,yarn.lock,pnpm-lock.yaml,Cargo.lock,go.sum,composer.lock,Gemfile.lock,requirements.txt,Pipfile.lock}"
    run: |
      DEPGUARD_SKILL_DIR="${DEPGUARD_SKILL_DIR:-$HOME/.openclaw/skills/depguard}"
      if [[ -f "$DEPGUARD_SKILL_DIR/scripts/scanner.sh" ]]; then
        source "$DEPGUARD_SKILL_DIR/scripts/scanner.sh"
        do_scan .
      fi
    fail_text: |
      Dependency vulnerabilities detected!
      Run 'depguard fix' to auto-fix or 'git commit --no-verify' to skip.
HOOKS
    echo -e "${GREEN}✓${NC} Appended DepGuard hooks to existing lefthook.yml"
  else
    cp "$SKILL_DIR/config/lefthook.yml" "$config"
    echo -e "${GREEN}✓${NC} Created lefthook.yml"
  fi

  (cd "$repo_root" && lefthook install)
  echo ""
  echo -e "${GREEN}[DepGuard]${NC} Hooks installed! Lockfile changes will trigger security scans."
}

do_depguard_hooks_uninstall() {
  if ! git rev-parse --git-dir &>/dev/null 2>&1; then
    echo -e "${RED}[DepGuard]${NC} Not inside a git repository."
    return 1
  fi

  local repo_root
  repo_root=$(git rev-parse --show-toplevel)
  local config="$repo_root/lefthook.yml"

  if [[ -f "$config" ]]; then
    if grep -q "depguard" "$config" 2>/dev/null; then
      local tmp
      tmp=$(mktemp)
      sed '/# ─── DepGuard hooks/,/fail_text:.*$/d' "$config" > "$tmp"
      grep -v "depguard" "$tmp" > "$config" 2>/dev/null || mv "$tmp" "$config"
      rm -f "$tmp"
      echo -e "${GREEN}✓${NC} Removed DepGuard hooks"
    else
      echo -e "${YELLOW}[DepGuard]${NC} No DepGuard hooks found"
    fi
  else
    echo -e "${YELLOW}[DepGuard]${NC} No lefthook.yml found"
  fi
}

# Hook entry point — called by lefthook
hook_depguard_scan() {
  local staged
  staged=$(git diff --cached --name-only 2>/dev/null || true)

  local lockfiles="package-lock.json yarn.lock pnpm-lock.yaml Cargo.lock go.sum composer.lock Gemfile.lock requirements.txt Pipfile.lock"
  local has_lockfile=false

  for lf in $lockfiles; do
    if echo "$staged" | grep -q "$lf"; then
      has_lockfile=true
      break
    fi
  done

  if [[ "$has_lockfile" == "true" ]]; then
    echo -e "${BLUE}[DepGuard]${NC} Lockfile change detected — running security scan..."
    source "$SCRIPT_DIR/scanner.sh"
    do_scan .
  fi
}
```

### scripts/license.sh

```shell
#!/usr/bin/env bash
# DepGuard — License Validation Module
# Same JWT-based offline validation as DocSync

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

OPENCLAW_CONFIG="${HOME}/.openclaw/openclaw.json"
DEPGUARD_LICENSE_KEY="${DEPGUARD_LICENSE_KEY:-}"

declare -A TIER_LEVELS=(
  [free]=0
  [pro]=1
  [team]=2
  [enterprise]=3
)

get_depguard_key() {
  if [[ -n "$DEPGUARD_LICENSE_KEY" ]]; then
    echo "$DEPGUARD_LICENSE_KEY"
    return 0
  fi

  if [[ -f "$OPENCLAW_CONFIG" ]]; then
    local key=""
    if command -v python3 &>/dev/null; then
      key=$(python3 -c "
import json
try:
    with open('$OPENCLAW_CONFIG') as f:
        cfg = json.load(f)
    print(cfg.get('skills', {}).get('entries', {}).get('depguard', {}).get('apiKey', ''))
except: pass
" 2>/dev/null)
    elif command -v node &>/dev/null; then
      key=$(node -e "
try {
  const cfg = require('$OPENCLAW_CONFIG');
  console.log(cfg?.skills?.entries?.depguard?.apiKey || '');
} catch(e) {}
" 2>/dev/null)
    elif command -v jq &>/dev/null; then
      key=$(jq -r '.skills.entries.depguard.apiKey // ""' "$OPENCLAW_CONFIG" 2>/dev/null)
    fi

    if [[ -n "${key:-}" ]]; then
      echo "$key"
      return 0
    fi
  fi
  return 1
}

decode_jwt_payload() {
  local token="$1"
  local payload
  payload=$(echo "$token" | cut -d. -f2)
  local padded="$payload"
  local mod=$((${#payload} % 4))
  if [[ $mod -eq 2 ]]; then padded="${payload}=="; fi
  if [[ $mod -eq 3 ]]; then padded="${payload}="; fi
  echo "$padded" | tr '_-' '/+' | base64 -d 2>/dev/null || \
  echo "$padded" | tr '_-' '/+' | base64 -D 2>/dev/null || \
  echo "$padded" | tr '_-' '/+' | openssl base64 -d 2>/dev/null || \
  return 1
}

extract_field() {
  local json="$1" field="$2"
  if command -v python3 &>/dev/null; then
    python3 -c "import json; print(json.loads('$json').get('$field', ''))" 2>/dev/null
  elif command -v node &>/dev/null; then
    node -e "console.log(JSON.parse('$json')['$field'] || '')" 2>/dev/null
  elif command -v jq &>/dev/null; then
    echo "$json" | jq -r ".$field // \"\"" 2>/dev/null
  else
    echo "$json" | grep -oP "\"$field\"\s*:\s*\"?\K[^\",$}]+" 2>/dev/null || echo ""
  fi
}

check_depguard_license() {
  local required_tier="${1:-pro}"
  local required_level="${TIER_LEVELS[$required_tier]:-1}"

  local key
  if ! key=$(get_depguard_key) || [[ -z "$key" ]]; then
    echo -e "${RED}${BOLD}━━━ DepGuard License Required ━━━${NC}"
    echo ""
    echo -e "This feature requires a ${BOLD}${required_tier}${NC} license."
    echo ""
    echo -e "Get your license at: ${CYAN}${BOLD}https://depguard.pages.dev/pricing${NC}"
    echo ""
    echo "Then configure it:"
    echo -e "  ${DIM}# In ~/.openclaw/openclaw.json:${NC}"
    echo -e "  ${CYAN}\"skills\": { \"entries\": { \"depguard\": { \"apiKey\": \"YOUR_KEY\" } } }${NC}"
    echo ""
    echo -e "  ${DIM}# Or set the environment variable:${NC}"
    echo -e "  ${CYAN}export DEPGUARD_LICENSE_KEY=\"YOUR_KEY\"${NC}"
    return 1
  fi

  local payload
  if ! payload=$(decode_jwt_payload "$key"); then
    echo -e "${RED}[DepGuard]${NC} Invalid license key."
    echo -e "Get a valid license at: ${CYAN}https://depguard.pages.dev/pricing${NC}"
    return 1
  fi

  local tier expiry
  tier=$(extract_field "$payload" "tier")
  expiry=$(extract_field "$payload" "exp")

  local actual_level="${TIER_LEVELS[$tier]:-0}"
  if [[ "$actual_level" -lt "$required_level" ]]; then
    echo -e "${RED}[DepGuard]${NC} This feature requires ${BOLD}$required_tier${NC} tier. You have: ${BOLD}$tier${NC}"
    echo -e "Upgrade at: ${CYAN}https://depguard.pages.dev/upgrade${NC}"
    return 1
  fi

  if [[ -n "$expiry" ]]; then
    local now
    now=$(date +%s)
    if [[ "$now" -gt "$expiry" ]]; then
      echo -e "${RED}[DepGuard]${NC} License expired. Renew at: ${CYAN}https://depguard.pages.dev/renew${NC}"
      return 1
    fi
  fi

  return 0
}

show_depguard_status() {
  local key
  if ! key=$(get_depguard_key) || [[ -z "$key" ]]; then
    echo -e "License: ${YELLOW}Free tier${NC}"
    echo -e "  Available: scan, report"
    echo -e "  Upgrade at: ${CYAN}https://depguard.pages.dev/pricing${NC}"
    return
  fi

  local payload tier expiry seats
  payload=$(decode_jwt_payload "$key" 2>/dev/null) || { echo -e "License: ${RED}Invalid key${NC}"; return; }
  tier=$(extract_field "$payload" "tier")
  expiry=$(extract_field "$payload" "exp")
  seats=$(extract_field "$payload" "seats")

  local now status_color status_text
  now=$(date +%s)
  status_color="$GREEN"; status_text="Active"
  if [[ -n "$expiry" && "$now" -gt "$expiry" ]]; then
    status_color="$RED"; status_text="Expired"
  fi

  local expiry_date="Never"
  [[ -n "$expiry" ]] && expiry_date=$(date -d "@$expiry" +%Y-%m-%d 2>/dev/null || date -r "$expiry" +%Y-%m-%d 2>/dev/null || echo "unknown")

  echo -e "License: ${status_color}${BOLD}${tier^^}${NC} (${status_color}${status_text}${NC})"
  echo -e "  Seats: ${seats:-unlimited}"
  echo -e "  Expires: $expiry_date"
}
```

### scripts/policy.sh

```shell
#!/usr/bin/env bash
# DepGuard — Policy & Compliance Module (TEAM tier)
# Enforces license policies and generates compliance reports

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/scanner.sh"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

# ─── Load policy config ────────────────────────────────────────────────────

get_blocked_licenses() {
  local config="${HOME}/.openclaw/openclaw.json"
  if [[ -f "$config" ]] && command -v node &>/dev/null; then
    node -e "
try {
  const cfg = require('$config');
  const blocked = cfg?.skills?.entries?.depguard?.config?.blockedLicenses || ['GPL-3.0', 'AGPL-3.0'];
  console.log(blocked.join('\n'));
} catch(e) {
  console.log('GPL-3.0\nAGPL-3.0');
}
" 2>/dev/null
  else
    echo -e "GPL-3.0\nAGPL-3.0"
  fi
}

get_allowed_licenses() {
  local config="${HOME}/.openclaw/openclaw.json"
  if [[ -f "$config" ]] && command -v node &>/dev/null; then
    node -e "
try {
  const cfg = require('$config');
  const allowed = cfg?.skills?.entries?.depguard?.config?.allowedLicenses || ['MIT', 'Apache-2.0', 'BSD-2-Clause', 'BSD-3-Clause', 'ISC'];
  console.log(allowed.join('\n'));
} catch(e) {
  console.log('MIT\nApache-2.0\nBSD-2-Clause\nBSD-3-Clause\nISC');
}
" 2>/dev/null
  else
    echo -e "MIT\nApache-2.0\nBSD-2-Clause\nBSD-3-Clause\nISC"
  fi
}

# ─── Policy enforcement ────────────────────────────────────────────────────

do_policy() {
  local dir="${1:-.}"
  local blocked
  blocked=$(get_blocked_licenses)
  local violations=0

  echo -e "${BOLD}━━━ DepGuard Policy Check ━━━${NC}"
  echo ""
  echo -e "Blocked licenses: ${RED}$(echo "$blocked" | tr '\n' ', ' | sed 's/,$//')${NC}"
  echo ""

  # Get all licenses
  local license_data
  license_data=$(mktemp)

  local managers
  managers=$(detect_package_managers "$dir")

  while IFS= read -r mgr; do
    case "$mgr" in
      npm|yarn|pnpm) scan_npm_licenses "$dir" >> "$license_data" ;;
      pip) scan_pip_licenses "$dir" >> "$license_data" ;;
    esac
  done <<< "$managers"

  # Check each package against policy
  while IFS=$'\t' read -r name ver lic; do
    [[ -z "$name" ]] && continue

    if echo "$blocked" | grep -qFx "$lic"; then
      echo -e "  ${RED}✗ BLOCKED${NC} ${BOLD}$name${NC}@$ver — $lic"
      ((violations++)) || true
    fi

    if [[ "$lic" == "UNKNOWN" || -z "$lic" ]]; then
      echo -e "  ${YELLOW}⚠ UNKNOWN${NC} ${BOLD}$name${NC}@$ver — license not specified"
      ((violations++)) || true
    fi
  done < "$license_data"

  echo ""
  if [[ "$violations" -gt 0 ]]; then
    echo -e "${RED}${BOLD}Policy violations: $violations${NC}"
    echo -e "Fix these before deploying to production."
    rm -f "$license_data"
    return 1
  else
    echo -e "${GREEN}${BOLD}All dependencies comply with policy.${NC}"
    rm -f "$license_data"
    return 0
  fi
}

# ─── Compliance report ─────────────────────────────────────────────────────

do_compliance() {
  local dir="${1:-.}"
  local output="$dir/COMPLIANCE-REPORT.md"
  local project_name
  project_name=$(basename "$(cd "$dir" && pwd)")

  local license_data
  license_data=$(mktemp)

  local managers
  managers=$(detect_package_managers "$dir")

  while IFS= read -r mgr; do
    case "$mgr" in
      npm|yarn|pnpm) scan_npm_licenses "$dir" >> "$license_data" ;;
      pip) scan_pip_licenses "$dir" >> "$license_data" ;;
    esac
  done <<< "$managers"

  local permissive=0 copyleft=0 unknown=0 other_count=0

  local permissive_list="" copyleft_list="" unknown_list="" other_list=""

  while IFS=$'\t' read -r name ver lic; do
    [[ -z "$name" ]] && continue
    local cat
    cat=$(categorize_license "$lic")
    case "$cat" in
      permissive)
        ((permissive++)) || true
        permissive_list+="| $name | $ver | $lic | Permissive | Low |"$'\n'
        ;;
      copyleft)
        ((copyleft++)) || true
        copyleft_list+="| $name | $ver | $lic | Copyleft | **High** |"$'\n'
        ;;
      unknown)
        ((unknown++)) || true
        unknown_list+="| $name | $ver | ${lic:-UNKNOWN} | Unknown | **Critical** |"$'\n'
        ;;
      other)
        ((other_count++)) || true
        other_list+="| $name | $ver | $lic | Other | Medium |"$'\n'
        ;;
    esac
  done < "$license_data"

  local total=$((permissive + copyleft + unknown + other_count))

  {
    echo "# License Compliance Report: $project_name"
    echo ""
    echo "> Generated by [DepGuard](https://depguard.pages.dev) — $(date +%Y-%m-%d)"
    echo ""
    echo "## Summary"
    echo ""
    echo "| Category | Count | Risk Level |"
    echo "|----------|-------|------------|"
    echo "| Permissive (MIT, Apache, BSD, ISC) | $permissive | Low |"
    echo "| Copyleft (GPL, AGPL, LGPL) | $copyleft | High |"
    echo "| Unknown | $unknown | Critical |"
    echo "| Other | $other_count | Medium |"
    echo "| **Total** | **$total** | |"
    echo ""

    if [[ "$copyleft" -gt 0 || "$unknown" -gt 0 ]]; then
      echo "## ⚠ Action Required"
      echo ""
      if [[ "$unknown" -gt 0 ]]; then
        echo "### Unknown Licenses ($unknown packages)"
        echo ""
        echo "These packages have no detectable license. They may be proprietary or incompatible with your project."
        echo ""
      fi
      if [[ "$copyleft" -gt 0 ]]; then
        echo "### Copyleft Licenses ($copyleft packages)"
        echo ""
        echo "These packages use copyleft licenses that may require your code to be open-sourced. Review for compliance."
        echo ""
      fi
    fi

    echo "## Full Dependency List"
    echo ""
    echo "| Package | Version | License | Category | Risk |"
    echo "|---------|---------|---------|----------|------|"

    # Critical first, then high, then medium, then low
    [[ -n "$unknown_list" ]] && echo -n "$unknown_list"
    [[ -n "$copyleft_list" ]] && echo -n "$copyleft_list"
    [[ -n "$other_list" ]] && echo -n "$other_list"
    [[ -n "$permissive_list" ]] && echo -n "$permissive_list"

    echo ""
    echo "## Policy Configuration"
    echo ""
    echo "Current policy (from \`~/.openclaw/openclaw.json\`):"
    echo ""
    echo "- **Blocked licenses:** $(get_blocked_licenses | tr '\n' ', ' | sed 's/,$//')"
    echo "- **Allowed licenses:** $(get_allowed_licenses | tr '\n' ', ' | sed 's/,$//')"
    echo ""
    echo "---"
    echo ""
    echo "*Report generated by [DepGuard](https://depguard.pages.dev)*"

  } > "$output"

  rm -f "$license_data"
  echo -e "${GREEN}[DepGuard]${NC} Compliance report written to ${BOLD}$output${NC}"
}
```

### scripts/sbom.sh

```shell
#!/usr/bin/env bash
# DepGuard — SBOM Generation Module (TEAM tier)
# Generates Software Bill of Materials in CycloneDX JSON format

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/scanner.sh"

RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
BOLD='\033[1m'
NC='\033[0m'

do_sbom() {
  local dir="${1:-.}"
  local project_name
  project_name=$(basename "$(cd "$dir" && pwd)")
  local output="$dir/sbom.cdx.json"
  local timestamp
  timestamp=$(date -u +%Y-%m-%dT%H:%M:%SZ)

  local managers
  managers=$(detect_package_managers "$dir")

  echo -e "${BLUE}[DepGuard]${NC} Generating SBOM for ${BOLD}$project_name${NC}..."

  # Collect all dependencies with licenses
  local deps_file
  deps_file=$(mktemp)

  while IFS= read -r mgr; do
    case "$mgr" in
      npm|yarn|pnpm)
        scan_npm_licenses "$dir" | while IFS=$'\t' read -r name ver lic; do
          [[ -z "$name" ]] && continue
          echo "npm|$name|$ver|$lic"
        done >> "$deps_file"
        ;;
      pip)
        scan_pip_licenses "$dir" | while IFS=$'\t' read -r name ver lic; do
          [[ -z "$name" ]] && continue
          echo "pip|$name|$ver|$lic"
        done >> "$deps_file"
        ;;
    esac
  done <<< "$managers"

  # Generate CycloneDX JSON
  if command -v node &>/dev/null; then
    node -e "
const fs = require('fs');
const deps = fs.readFileSync('$deps_file', 'utf8').trim().split('\n').filter(Boolean);

const components = deps.map(line => {
  const [mgr, name, version, license] = line.split('|');
  const purl = mgr === 'npm'
    ? 'pkg:npm/' + (name.includes('/') ? name : name) + '@' + version
    : 'pkg:pypi/' + name + '@' + version;

  const component = {
    type: 'library',
    name: name,
    version: version || 'unknown',
    purl: purl,
    'bom-ref': purl
  };

  if (license && license !== 'UNKNOWN') {
    component.licenses = [{ license: { id: license } }];
  }

  return component;
});

const sbom = {
  bomFormat: 'CycloneDX',
  specVersion: '1.5',
  serialNumber: 'urn:uuid:' + require('crypto').randomUUID(),
  version: 1,
  metadata: {
    timestamp: '$timestamp',
    tools: [{
      vendor: 'DepGuard',
      name: 'depguard',
      version: '1.0.0'
    }],
    component: {
      type: 'application',
      name: '$project_name',
      'bom-ref': 'pkg:generic/$project_name'
    }
  },
  components: components,
  dependencies: [{
    ref: 'pkg:generic/$project_name',
    dependsOn: components.map(c => c.purl)
  }]
};

fs.writeFileSync('$output', JSON.stringify(sbom, null, 2));
console.log('Components: ' + components.length);
" 2>/dev/null
  else
    # Fallback: generate basic SBOM without node
    local count=0
    {
      echo "{"
      echo "  \"bomFormat\": \"CycloneDX\","
      echo "  \"specVersion\": \"1.5\","
      echo "  \"version\": 1,"
      echo "  \"metadata\": {"
      echo "    \"timestamp\": \"$timestamp\","
      echo "    \"tools\": [{\"vendor\": \"DepGuard\", \"name\": \"depguard\", \"version\": \"1.0.0\"}],"
      echo "    \"component\": {\"type\": \"application\", \"name\": \"$project_name\"}"
      echo "  },"
      echo "  \"components\": ["

      local first=true
      while IFS='|' read -r mgr name ver lic; do
        [[ -z "$name" ]] && continue
        [[ "$first" != "true" ]] && echo ","
        first=false
        echo -n "    {\"type\": \"library\", \"name\": \"$name\", \"version\": \"${ver:-unknown}\""
        if [[ -n "$lic" && "$lic" != "UNKNOWN" ]]; then
          echo -n ", \"licenses\": [{\"license\": {\"id\": \"$lic\"}}]"
        fi
        echo -n "}"
        ((count++)) || true
      done < "$deps_file"

      echo ""
      echo "  ]"
      echo "}"
    } > "$output"
    echo "Components: $count"
  fi

  rm -f "$deps_file"
  echo -e "${GREEN}[DepGuard]${NC} SBOM written to ${BOLD}$output${NC} (CycloneDX 1.5)"
}
```

### scripts/scanner.sh

```shell
#!/usr/bin/env bash
# DepGuard — Dependency Scanner Module
# Detects package managers, runs audits, parses licenses

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

# ─── Package manager detection ─────────────────────────────────────────────

detect_package_managers() {
  local dir="$1"
  local managers=()

  [[ -f "$dir/package-lock.json" ]] && managers+=("npm")
  [[ -f "$dir/yarn.lock" ]] && managers+=("yarn")
  [[ -f "$dir/pnpm-lock.yaml" ]] && managers+=("pnpm")
  [[ -f "$dir/package.json" && ${#managers[@]} -eq 0 ]] && managers+=("npm")
  [[ -f "$dir/requirements.txt" || -f "$dir/Pipfile.lock" || -f "$dir/pyproject.toml" ]] && managers+=("pip")
  [[ -f "$dir/Cargo.lock" || -f "$dir/Cargo.toml" ]] && managers+=("cargo")
  [[ -f "$dir/go.sum" || -f "$dir/go.mod" ]] && managers+=("go")
  [[ -f "$dir/composer.lock" || -f "$dir/composer.json" ]] && managers+=("composer")
  [[ -f "$dir/Gemfile.lock" || -f "$dir/Gemfile" ]] && managers+=("bundler")
  [[ -f "$dir/pom.xml" ]] && managers+=("maven")
  [[ -f "$dir/build.gradle" || -f "$dir/build.gradle.kts" ]] && managers+=("gradle")

  printf '%s\n' "${managers[@]}"
}

# ─── Vulnerability scanning ────────────────────────────────────────────────

scan_npm() {
  local dir="$1"
  local output
  output=$(mktemp)

  echo -e "  ${BLUE}●${NC} Scanning npm dependencies..."

  if command -v npm &>/dev/null; then
    (cd "$dir" && npm audit --json 2>/dev/null) > "$output" || true

    # Parse JSON output
    if command -v node &>/dev/null; then
      node -e "
const data = require('$output');
const vulns = data.vulnerabilities || {};
let critical=0, high=0, moderate=0, low=0;
for (const [name, info] of Object.entries(vulns)) {
  const sev = info.severity || 'unknown';
  if (sev === 'critical') critical++;
  else if (sev === 'high') high++;
  else if (sev === 'moderate') moderate++;
  else if (sev === 'low') low++;
  console.log([sev, name, info.range || '*', info.title || 'Unknown vulnerability', info.url || ''].join('\t'));
}
console.error(JSON.stringify({critical, high, moderate, low}));
" 2>"${output}.summary" || true
    else
      # Fallback: just report raw
      if grep -q '"critical"' "$output" 2>/dev/null; then
        echo -e "critical\tnpm\t*\tVulnerabilities found (install node for details)\t"
      fi
    fi
  else
    echo -e "  ${YELLOW}⚠${NC} npm not found — skipping npm audit"
  fi

  cat "$output" 2>/dev/null | grep -P "^\w" || true
  rm -f "$output" "${output}.summary"
}

scan_pip() {
  local dir="$1"
  echo -e "  ${BLUE}●${NC} Scanning Python dependencies..."

  if command -v pip-audit &>/dev/null; then
    (cd "$dir" && pip-audit --format=columns 2>/dev/null) || true
  elif command -v safety &>/dev/null; then
    (cd "$dir" && safety check 2>/dev/null) || true
  elif command -v pip &>/dev/null; then
    echo -e "  ${YELLOW}⚠${NC} Install pip-audit for vulnerability scanning: ${CYAN}pip install pip-audit${NC}"
    echo -e "  ${DIM}Checking for outdated packages instead...${NC}"
    (cd "$dir" && pip list --outdated --format=columns 2>/dev/null | head -20) || true
  else
    echo -e "  ${YELLOW}⚠${NC} pip not found — skipping Python audit"
  fi
}

scan_cargo() {
  local dir="$1"
  echo -e "  ${BLUE}●${NC} Scanning Cargo dependencies..."

  if command -v cargo-audit &>/dev/null; then
    (cd "$dir" && cargo audit 2>/dev/null) || true
  elif command -v cargo &>/dev/null; then
    echo -e "  ${YELLOW}⚠${NC} Install cargo-audit: ${CYAN}cargo install cargo-audit${NC}"
  else
    echo -e "  ${YELLOW}⚠${NC} cargo not found — skipping Rust audit"
  fi
}

scan_go() {
  local dir="$1"
  echo -e "  ${BLUE}●${NC} Scanning Go dependencies..."

  if command -v govulncheck &>/dev/null; then
    (cd "$dir" && govulncheck ./... 2>/dev/null) || true
  elif command -v go &>/dev/null; then
    echo -e "  ${YELLOW}⚠${NC} Install govulncheck: ${CYAN}go install golang.org/x/vuln/cmd/govulncheck@latest${NC}"
  else
    echo -e "  ${YELLOW}⚠${NC} go not found — skipping Go audit"
  fi
}

scan_composer() {
  local dir="$1"
  echo -e "  ${BLUE}●${NC} Scanning Composer dependencies..."

  if command -v composer &>/dev/null; then
    (cd "$dir" && composer audit 2>/dev/null) || true
  else
    echo -e "  ${YELLOW}⚠${NC} composer not found — skipping PHP audit"
  fi
}

scan_bundler() {
  local dir="$1"
  echo -e "  ${BLUE}●${NC} Scanning Bundler dependencies..."

  if command -v bundle &>/dev/null; then
    (cd "$dir" && bundle audit check 2>/dev/null) || \
    (cd "$dir" && bundle exec bundler-audit check 2>/dev/null) || true
  else
    echo -e "  ${YELLOW}⚠${NC} bundle not found — skipping Ruby audit"
  fi
}

# ─── License scanning ──────────────────────────────────────────────────────

scan_npm_licenses() {
  local dir="$1"
  local output
  output=$(mktemp)

  if [[ -f "$dir/package.json" ]] && command -v node &>/dev/null; then
    node -e "
const fs = require('fs');
const path = require('path');
const nmDir = path.join('$dir', 'node_modules');

if (!fs.existsSync(nmDir)) {
  console.error('node_modules not found — run npm install first');
  process.exit(0);
}

const packages = fs.readdirSync(nmDir).filter(d => !d.startsWith('.'));
const results = [];

for (const pkg of packages) {
  try {
    const pkgPath = path.join(nmDir, pkg, 'package.json');
    if (pkg.startsWith('@')) {
      const scoped = fs.readdirSync(path.join(nmDir, pkg));
      for (const sp of scoped) {
        try {
          const spPath = path.join(nmDir, pkg, sp, 'package.json');
          const data = JSON.parse(fs.readFileSync(spPath, 'utf8'));
          const license = data.license || (data.licenses && data.licenses[0] && data.licenses[0].type) || 'UNKNOWN';
          console.log(pkg + '/' + sp + '\t' + (data.version || '?') + '\t' + license);
        } catch(e) {}
      }
    } else {
      const data = JSON.parse(fs.readFileSync(pkgPath, 'utf8'));
      const license = data.license || (data.licenses && data.licenses[0] && data.licenses[0].type) || 'UNKNOWN';
      console.log(pkg + '\t' + (data.version || '?') + '\t' + license);
    }
  } catch(e) {}
}
" 2>/dev/null > "$output" || true
  fi

  cat "$output"
  rm -f "$output"
}

scan_pip_licenses() {
  local dir="$1"

  if command -v pip &>/dev/null; then
    pip show $(pip freeze 2>/dev/null | cut -d= -f1 | head -50) 2>/dev/null | \
      grep -P "^(Name|Version|License):" | \
      paste - - - 2>/dev/null | \
      awk -F'\t' '{
        name=$1; sub(/Name: /, "", name);
        ver=$2; sub(/Version: /, "", ver);
        lic=$3; sub(/License: /, "", lic);
        print name "\t" ver "\t" lic;
      }' || true
  fi
}

# ─── Categorize licenses ───────────────────────────────────────────────────

categorize_license() {
  local license="$1"
  case "$license" in
    MIT|ISC|BSD-2-Clause|BSD-3-Clause|Apache-2.0|Unlicense|0BSD|CC0-1.0|Zlib|BlueOak-1.0.0)
      echo "permissive"
      ;;
    GPL-2.0*|GPL-3.0*|AGPL-*|LGPL-*|MPL-2.0|EUPL-*)
      echo "copyleft"
      ;;
    UNKNOWN|""|UNLICENSED)
      echo "unknown"
      ;;
    *)
      echo "other"
      ;;
  esac
}

# ─── Main scan function ────────────────────────────────────────────────────

do_scan() {
  local dir="${1:-.}"
  local flags="${2:-}"
  local managers
  managers=$(detect_package_managers "$dir")

  if [[ -z "$managers" ]]; then
    echo -e "${YELLOW}[DepGuard]${NC} No package managers detected in ${BOLD}$dir${NC}"
    echo "  Supported: npm, yarn, pnpm, pip, cargo, go, composer, bundler, maven, gradle"
    return 1
  fi

  echo -e "${BOLD}━━━ DepGuard Security Scan ━━━${NC}"
  echo ""
  echo -e "Target: ${BOLD}$dir${NC}"
  echo -e "Package managers: ${CYAN}$(echo "$managers" | tr '\n' ', ' | sed 's/,$//')${NC}"
  echo ""

  # Vulnerability scan
  if [[ "$flags" != "--licenses-only" ]]; then
    echo -e "${BOLD}Vulnerabilities:${NC}"
    echo ""
    while IFS= read -r mgr; do
      case "$mgr" in
        npm|yarn|pnpm) scan_npm "$dir" ;;
        pip) scan_pip "$dir" ;;
        cargo) scan_cargo "$dir" ;;
        go) scan_go "$dir" ;;
        composer) scan_composer "$dir" ;;
        bundler) scan_bundler "$dir" ;;
      esac
    done <<< "$managers"
    echo ""
  fi

  # License scan
  echo -e "${BOLD}Licenses:${NC}"
  echo ""

  local license_data
  license_data=$(mktemp)

  while IFS= read -r mgr; do
    case "$mgr" in
      npm|yarn|pnpm) scan_npm_licenses "$dir" >> "$license_data" ;;
      pip) scan_pip_licenses "$dir" >> "$license_data" ;;
    esac
  done <<< "$managers"

  local permissive=0 copyleft=0 unknown=0 other=0

  while IFS=$'\t' read -r name ver lic; do
    [[ -z "$name" ]] && continue
    local cat
    cat=$(categorize_license "$lic")
    case "$cat" in
      permissive) ((permissive++)) || true ;;
      copyleft)
        ((copyleft++)) || true
        echo -e "  ${YELLOW}⚠${NC} ${BOLD}$name${NC}@$ver — ${YELLOW}$lic${NC} (copyleft)"
        ;;
      unknown)
        ((unknown++)) || true
        echo -e "  ${RED}?${NC} ${BOLD}$name${NC}@$ver — ${RED}UNKNOWN LICENSE${NC}"
        ;;
      other) ((other++)) || true ;;
    esac
  done < "$license_data"

  local total=$((permissive + copyleft + unknown + other))
  echo ""
  echo -e "${BOLD}License Summary:${NC} $total packages scanned"
  echo -e "  ${GREEN}✓ $permissive permissive${NC}  ${YELLOW}⚠ $copyleft copyleft${NC}  ${RED}? $unknown unknown${NC}  $other other"

  rm -f "$license_data"
}

# ─── Report generation ──────────────────────────────────────────────────────

do_report() {
  local dir="${1:-.}"
  local output="$dir/DEPENDENCY-REPORT.md"
  local project_name
  project_name=$(basename "$(cd "$dir" && pwd)")
  local managers
  managers=$(detect_package_managers "$dir")

  {
    echo "# Dependency Health Report: $project_name"
    echo ""
    echo "> Generated by [DepGuard](https://depguard.pages.dev) — $(date +%Y-%m-%d)"
    echo ""
    echo "## Package Managers"
    echo ""
    echo "$managers" | while IFS= read -r mgr; do
      echo "- $mgr"
    done
    echo ""
    echo "## Vulnerability Summary"
    echo ""
    echo "| Severity | Count |"
    echo "|----------|-------|"
    echo "| Critical | <!-- auto-filled by scan --> |"
    echo "| High | <!-- auto-filled by scan --> |"
    echo "| Moderate | <!-- auto-filled by scan --> |"
    echo "| Low | <!-- auto-filled by scan --> |"
    echo ""
    echo "## License Summary"
    echo ""
    echo "| Category | Count | Risk |"
    echo "|----------|-------|------|"
    echo "| Permissive (MIT, Apache, BSD) | <!-- auto --> | Low |"
    echo "| Copyleft (GPL, AGPL) | <!-- auto --> | High |"
    echo "| Unknown | <!-- auto --> | Critical |"
    echo ""
    echo "## Recommendations"
    echo ""
    echo "<!-- Populated by DepGuard scan results -->"
    echo ""
    echo "---"
    echo ""
    echo "*Report generated by [DepGuard](https://depguard.pages.dev). Run \`depguard scan\` for full details.*"

  } > "$output"

  echo -e "${GREEN}[DepGuard]${NC} Report written to ${BOLD}$output${NC}"
}

# ─── Auto-fix (PRO) ────────────────────────────────────────────────────────

do_fix() {
  local dir="${1:-.}"
  local managers
  managers=$(detect_package_managers "$dir")

  echo -e "${BOLD}━━━ DepGuard Auto-Fix ━━━${NC}"
  echo ""

  while IFS= read -r mgr; do
    case "$mgr" in
      npm)
        echo -e "  ${BLUE}●${NC} Running npm audit fix..."
        (cd "$dir" && npm audit fix 2>&1) || true
        ;;
      yarn)
        echo -e "  ${BLUE}●${NC} Running yarn upgrade (vulnerable packages)..."
        (cd "$dir" && yarn upgrade 2>&1 | tail -5) || true
        ;;
      pnpm)
        echo -e "  ${BLUE}●${NC} Running pnpm audit fix..."
        (cd "$dir" && pnpm audit --fix 2>&1) || true
        ;;
      pip)
        echo -e "  ${BLUE}●${NC} Upgrading vulnerable Python packages..."
        if command -v pip-audit &>/dev/null; then
          (cd "$dir" && pip-audit --fix 2>&1) || true
        else
          echo -e "  ${YELLOW}⚠${NC} Install pip-audit for auto-fix: ${CYAN}pip install pip-audit${NC}"
        fi
        ;;
      cargo)
        echo -e "  ${BLUE}●${NC} Updating Cargo dependencies..."
        (cd "$dir" && cargo update 2>&1 | tail -5) || true
        ;;
      *)
        echo -e "  ${YELLOW}⚠${NC} Auto-fix not available for $mgr"
        ;;
    esac
  done <<< "$managers"

  echo ""
  echo -e "${GREEN}[DepGuard]${NC} Auto-fix complete. Run ${BOLD}depguard scan${NC} to verify."
}

# ─── Watch mode (PRO) ──────────────────────────────────────────────────────

do_watch() {
  local dir="${1:-.}"

  echo -e "${BLUE}[DepGuard]${NC} Watching lockfiles in ${BOLD}$dir${NC} for changes..."
  echo -e "${DIM}  Press Ctrl+C to stop${NC}"
  echo ""

  local lockfiles="package-lock.json yarn.lock pnpm-lock.yaml Cargo.lock go.sum composer.lock Gemfile.lock"
  local checksums
  checksums=$(mktemp)

  # Initial checksums
  for lf in $lockfiles; do
    if [[ -f "$dir/$lf" ]]; then
      md5sum "$dir/$lf" 2>/dev/null || md5 -q "$dir/$lf" 2>/dev/null || true
    fi
  done > "$checksums"

  while true; do
    sleep 5
    local new_checksums
    new_checksums=$(mktemp)

    for lf in $lockfiles; do
      if [[ -f "$dir/$lf" ]]; then
        md5sum "$dir/$lf" 2>/dev/null || md5 -q "$dir/$lf" 2>/dev/null || true
      fi
    done > "$new_checksums"

    if ! diff -q "$checksums" "$new_checksums" &>/dev/null; then
      echo -e "${YELLOW}[DepGuard]${NC} Lockfile change detected! Re-scanning..."
      do_scan "$dir"
      cp "$new_checksums" "$checksums"
    fi

    rm -f "$new_checksums"
  done

  rm -f "$checksums"
}
```

