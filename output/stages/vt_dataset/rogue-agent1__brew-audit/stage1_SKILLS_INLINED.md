---
name: brew-audit
version: 1.0.0
description: Audit Homebrew installation — outdated packages, cleanup opportunities, and health checks. Use when asked about brew updates, system maintenance, or package health on macOS.
metadata: {"clawdbot":{"emoji":"🍺","homepage":"https://brew.sh","requires":{"bins":["brew"],"os":["darwin"]}}}
---

# Homebrew Audit Skill

Quickly audit your Homebrew installation for outdated packages, cleanup opportunities, and health issues.

## Usage

```bash
# Full audit (outdated + cleanup + doctor + summary)
bash scripts/brew-audit.sh

# Specific sections
bash scripts/brew-audit.sh --section outdated
bash scripts/brew-audit.sh --section cleanup
bash scripts/brew-audit.sh --section doctor

# JSON output (outdated only)
bash scripts/brew-audit.sh --json --section outdated
```

## What It Checks

### 📦 Outdated Packages
Lists all formulae and casks with newer versions available, with current → available version info.

### 🧹 Cleanup Opportunities
Shows how many old versions/downloads can be removed and estimated disk savings. Run `brew cleanup` to reclaim.

### 🩺 Health Check
Runs `brew doctor` to detect:
- Formulae with no source (orphaned kegs)
- Deprecated/disabled packages needing replacement
- Permission issues, broken symlinks, config problems

### 📊 Summary
Total formulae, casks, and Homebrew prefix.

## When to Use
- Periodic system maintenance (weekly/monthly)
- Before major upgrades
- When disk space is low
- After noticing build failures (doctor check)

## Updating Packages
After reviewing the audit:
```bash
brew upgrade              # upgrade all outdated
brew upgrade <formula>    # upgrade specific package
brew cleanup              # remove old versions
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rogue-agent1",
  "slug": "brew-audit",
  "displayName": "Brew Audit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771163158351,
    "commit": "https://github.com/openclaw/skills/commit/e4c96066661a3f6c5866233f5bc6cd5d06ad7ee4"
  },
  "history": []
}
```

### scripts/brew-audit.sh

```shell
#!/bin/bash
# brew-audit.sh — Audit Homebrew installation for outdated, cleanup, and health issues
# Usage: brew-audit.sh [--json] [--section outdated|cleanup|doctor|all]

set -euo pipefail

JSON=false
SECTION="all"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --json) JSON=true; shift ;;
    --section) SECTION="$2"; shift 2 ;;
    *) echo "Usage: brew-audit.sh [--json] [--section outdated|cleanup|doctor|all]"; exit 1 ;;
  esac
done

if ! command -v brew &>/dev/null; then
  echo "Error: Homebrew not installed" >&2
  exit 1
fi

# Outdated packages
if [[ "$SECTION" == "all" || "$SECTION" == "outdated" ]]; then
  if $JSON; then
    echo '{"section":"outdated","packages":'
    brew outdated --json 2>/dev/null || echo '[]'
    echo '}'
  else
    echo "📦 OUTDATED PACKAGES"
    echo "===================="
    OUTDATED=$(brew outdated --verbose 2>/dev/null)
    if [[ -z "$OUTDATED" ]]; then
      echo "  ✅ All packages up to date"
    else
      echo "$OUTDATED" | while read -r line; do
        echo "  ⚠️  $line"
      done
      echo ""
      COUNT=$(echo "$OUTDATED" | wc -l | tr -d ' ')
      echo "  Total: $COUNT outdated"
    fi
    echo ""
  fi
fi

# Cleanup opportunities
if [[ "$SECTION" == "all" || "$SECTION" == "cleanup" ]]; then
  if ! $JSON; then
    echo "🧹 CLEANUP OPPORTUNITIES"
    echo "========================"
    CLEANUP=$(brew cleanup --dry-run 2>/dev/null)
    if [[ -z "$CLEANUP" ]]; then
      echo "  ✅ Nothing to clean"
    else
      BYTES=$(brew cleanup --dry-run 2>/dev/null | tail -1 | grep -o '[0-9.]*[KMGT]*B' || echo "unknown")
      COUNT=$(echo "$CLEANUP" | grep -c "Would remove" || echo "0")
      echo "  🗑️  $COUNT items removable (~$BYTES)"
      echo "  Run: brew cleanup"
    fi
    echo ""
  fi
fi

# Doctor check
if [[ "$SECTION" == "all" || "$SECTION" == "doctor" ]]; then
  if ! $JSON; then
    echo "🩺 HEALTH CHECK"
    echo "==============="
    DOCTOR=$(brew doctor 2>&1 || true)
    if echo "$DOCTOR" | grep -q "ready to brew"; then
      echo "  ✅ Your system is ready to brew"
    else
      echo "$DOCTOR" | head -20 | while read -r line; do
        echo "  ⚠️  $line"
      done
    fi
    echo ""
  fi
fi

# Summary
if ! $JSON && [[ "$SECTION" == "all" ]]; then
  TOTAL=$(brew list --formula | wc -l | tr -d ' ')
  CASKS=$(brew list --cask | wc -l | tr -d ' ')
  echo "📊 SUMMARY"
  echo "=========="
  echo "  Formulae: $TOTAL"
  echo "  Casks: $CASKS"
  echo "  Prefix: $(brew --prefix)"
fi
```

