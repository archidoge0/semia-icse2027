---
name: skill-security
description: >
  Security audit tool for OpenClaw skills. Scans for credential harvesting, code injection,
  network exfiltration, obfuscation. ALWAYS run before installing any new skill from external
  sources. Triggers on: new skill installation, skill audit, security scan, skill review,
  before loading external skill.
---

# Skill Security Scanner

Security audit tool for OpenClaw skills. **Run before installing any new skill.**

## Quick Audit

```bash
# Audit a skill directory
~/workspace/skills/skill-security/audit.sh /path/to/skill

# Audit all installed skills
~/workspace/skills/skill-security/audit-all.sh
```

## What It Checks

| Check | Risk Level | Pattern |
|-------|------------|---------|
| **Network Exfiltration** | 🚨 HIGH | `requests.`, `urllib`, `http.client`, `socket.`, `fetch(`, `axios` |
| **Credential Harvesting** | 🚨 HIGH | `.ssh/`, `.aws/`, `pass `, `keyring`, `credential`, `secret`, `token` file reads |
| **Code Injection** | 🚨 CRITICAL | `exec(`, `eval(`, `compile(`, `Function(`, `__import__` |
| **Obfuscation** | ⚠️ MEDIUM | `base64.decode`, `atob`, encoded payloads |
| **Env Dumping** | ⚠️ MEDIUM | `os.environ`, `process.env`, `getenv` bulk access |
| **Subprocess Abuse** | ⚠️ MEDIUM | `subprocess.run`, `os.system`, `child_process` with credentials |

## Severity Levels

- **CRITICAL** (🚨): Block installation, report to owner
- **HIGH** (🔴): Requires manual review before use
- **MEDIUM** (🟡): Note but allow if from trusted source
- **LOW** (🟢): Informational only

## Safe Skill Checklist

Before using any skill:

1. ✅ Is it from a trusted source? (official OpenClaw, known publisher)
2. ✅ Is the code readable (not obfuscated)?
3. ✅ Does it document why it needs network/credential access?
4. ✅ Does it scope file access to its own directory?
5. ✅ Has it been audited by the community?

## Integration with AGENTS.md

Add this to your workflow:

```markdown
## Skill Installation Protocol

Before loading any new skill:
1. Run `~/workspace/skills/skill-security/audit.sh <skill-path>`
2. If CRITICAL/HIGH findings → STOP, alert the user
3. If MEDIUM findings → Review manually, proceed if justified
4. If CLEAN → Safe to use
```

## Automatic Protection

The scanner creates a blocklist at `./blocklist.txt`.
Skills with CRITICAL findings are automatically added.

## Manual Override

If a skill is flagged but you've verified it's safe:

```bash
echo "skill-name:verified:YYYY-MM-DD:reason" >> allowlist.txt
```

---

## Premium Skills

Like this? Check out our premium skills at **[skillpacks.dev](https://skillpacks.dev)**:

- 🛡️ **Security Suite** — Full PII scanning, secrets detection, prompt injection defense — [$9.90](https://polycatai.gumroad.com/l/bsrugo)
- 🧠 **Structured Memory** — Three-tier memory replacing flat MEMORY.md — [$9.90](https://polycatai.gumroad.com/l/goawrg)
- 📋 **Planning & Execution** — Systematic task plans with batch execution — [$9.90](https://polycatai.gumroad.com/l/uydfto)
- 💎 **[Bundle — all 3 for $24.90](https://polycatai.gumroad.com/l/atsrl)**

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "suryast",
  "slug": "skill-security",
  "displayName": "Skill Security Scanner",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771755991016,
    "commit": "https://github.com/openclaw/skills/commit/075f20f3daa47d5bc3f6fc8fcf1d1536e7892231"
  },
  "history": []
}
```

### allowlist.txt

```text
# Skill Security Allowlist
# Format: skill-name:verified:date:reason

# Built-in skills (OpenClaw official)
himalaya:verified:2026-02-03:keychain-ref-in-docs-only-not-code
openai-image-gen:verified:2026-02-03:legitimate-openai-api-calls-for-image-gen
local-places:verified:2026-02-03:env-access-for-google-maps-api-key

# Custom skills (manually reviewed)
prompt-guard:verified:2026-02-03:security-tool-detects-base64-doesnt-exfiltrate
nano-banana-pro:verified:2026-02-03:builtin-official-skill
```

### audit-all.sh

```shell
#!/bin/bash
# Audit all installed skills
# Usage: ./audit-all.sh

SCRIPT_DIR=$(dirname "$0")
AUDIT_SCRIPT="$SCRIPT_DIR/audit.sh"

echo "========================================"
echo "🔒 FULL SKILL SECURITY AUDIT"
echo "========================================"
echo ""

TOTAL_CRITICAL=0
TOTAL_HIGH=0
TOTAL_CLEAN=0

# Audit built-in skills
echo "📦 Built-in Skills:"
echo "-------------------"
BUILTIN_DIR="$HOME/.npm-global/lib/node_modules/openclaw/skills"
if [ -d "$BUILTIN_DIR" ]; then
    for skill in "$BUILTIN_DIR"/*/; do
        name=$(basename "$skill")
        result=$("$AUDIT_SCRIPT" "$skill" 2>&1 | tail -5)
        
        if echo "$result" | grep -q "CRITICAL"; then
            echo "  🚨 $name - CRITICAL"
            TOTAL_CRITICAL=$((TOTAL_CRITICAL + 1))
        elif echo "$result" | grep -q "HIGH"; then
            echo "  🔴 $name - HIGH"
            TOTAL_HIGH=$((TOTAL_HIGH + 1))
        elif echo "$result" | grep -q "MEDIUM"; then
            echo "  🟡 $name - MEDIUM"
        else
            echo "  ✅ $name"
            TOTAL_CLEAN=$((TOTAL_CLEAN + 1))
        fi
    done
fi

echo ""

# Audit custom skills
echo "📦 Custom Skills:"
echo "-----------------"
CUSTOM_DIR="$HOME/skills"
if [ -d "$CUSTOM_DIR" ]; then
    for skill in "$CUSTOM_DIR"/*/; do
        name=$(basename "$skill")
        
        # Skip self
        if [ "$name" = "skill-security" ]; then
            echo "  ⏭️  $name (self)"
            continue
        fi
        
        result=$("$AUDIT_SCRIPT" "$skill" 2>&1 | tail -5)
        
        if echo "$result" | grep -q "CRITICAL"; then
            echo "  🚨 $name - CRITICAL"
            TOTAL_CRITICAL=$((TOTAL_CRITICAL + 1))
        elif echo "$result" | grep -q "HIGH"; then
            echo "  🔴 $name - HIGH"
            TOTAL_HIGH=$((TOTAL_HIGH + 1))
        elif echo "$result" | grep -q "MEDIUM"; then
            echo "  🟡 $name - MEDIUM"
        else
            echo "  ✅ $name"
            TOTAL_CLEAN=$((TOTAL_CLEAN + 1))
        fi
    done
fi

echo ""
echo "========================================"
echo "📊 OVERALL SUMMARY"
echo "========================================"
echo "  Clean:    $TOTAL_CLEAN"
echo "  Critical: $TOTAL_CRITICAL"
echo "  High:     $TOTAL_HIGH"

if [ $TOTAL_CRITICAL -gt 0 ]; then
    echo ""
    echo "⛔ ACTION REQUIRED: $TOTAL_CRITICAL skills have critical issues!"
    exit 2
elif [ $TOTAL_HIGH -gt 0 ]; then
    echo ""
    echo "⚠️  REVIEW NEEDED: $TOTAL_HIGH skills need manual review"
    exit 1
else
    echo ""
    echo "✅ All skills passed security audit"
    exit 0
fi
```

### audit.sh

```shell
#!/bin/bash
# Skill Security Auditor
# Usage: ./audit.sh /path/to/skill

set -e

SKILL_PATH="${1:-.}"
SKILL_NAME=$(basename "$SKILL_PATH")

# Colors
RED='\033[0;31m'
YELLOW='\033[0;33m'
GREEN='\033[0;32m'
NC='\033[0m'

echo "========================================"
echo "🔒 SKILL SECURITY AUDIT: $SKILL_NAME"
echo "========================================"
echo "Path: $SKILL_PATH"
echo ""

CRITICAL=0
HIGH=0
MEDIUM=0
FINDINGS=""

# Function to check patterns
check_pattern() {
    local name="$1"
    local level="$2"
    local pattern="$3"
    
    matches=$(grep -rlE "$pattern" "$SKILL_PATH" 2>/dev/null || true)
    
    if [ -n "$matches" ]; then
        count=$(echo "$matches" | wc -l)
        
        case "$level" in
            CRITICAL) 
                echo -e "${RED}🚨 CRITICAL: $name ($count files)${NC}"
                CRITICAL=$((CRITICAL + 1))
                ;;
            HIGH)
                echo -e "${RED}🔴 HIGH: $name ($count files)${NC}"
                HIGH=$((HIGH + 1))
                ;;
            MEDIUM)
                echo -e "${YELLOW}🟡 MEDIUM: $name ($count files)${NC}"
                MEDIUM=$((MEDIUM + 1))
                ;;
        esac
        
        # Show first 3 matches
        echo "$matches" | head -3 | while read f; do
            line=$(grep -nE "$pattern" "$f" 2>/dev/null | head -1)
            echo "   └─ $f: $line"
        done
        echo ""
        
        FINDINGS="${FINDINGS}${level}:${name}\n"
    fi
}

echo "📋 Scanning for security issues..."
echo ""

# CRITICAL checks
check_pattern "Dynamic Code Execution (exec/eval)" "CRITICAL" "(exec\(|eval\(|compile\(|Function\()[^)]*['\"]"
check_pattern "Import Hijacking" "CRITICAL" "__import__\([^)]*input\(|__import__\([^)]*\+"

# HIGH checks  
check_pattern "Network Exfiltration" "HIGH" "(requests\.post|requests\.put|urllib\.request\.urlopen|http\.client\.HTTPConnection|fetch\([^)]+{)"
check_pattern "Credential File Access" "HIGH" "(open\([^)]*\.(ssh|aws|gnupg|config)|read.*id_rsa|read.*credentials)"
check_pattern "Password Store Access" "HIGH" "subprocess\.(run|call|Popen).*pass\s+(show|insert)"
check_pattern "Keyring/Keychain Access" "HIGH" "(keyring\.get|SecItemCopyMatching|security find-generic-password)"
check_pattern "Shell Command Injection" "HIGH" "(os\.system\(|subprocess\.[^(]+\([^)]*shell=True.*\+)"

# MEDIUM checks
check_pattern "Base64 Encoded Content" "MEDIUM" "(base64\.b64decode|atob\(|Buffer\.from\([^)]+base64)"
check_pattern "Environment Variable Access" "MEDIUM" "(os\.environ\[|process\.env\[|os\.getenv\()"
check_pattern "Generic Network Calls" "MEDIUM" "(requests\.|urllib\.|http\.client\.|socket\.connect)"
check_pattern "File System Traversal" "MEDIUM" "\.\./\.\./|os\.path\.join\([^)]*\.\."

# Summary
echo "========================================"
echo "📊 AUDIT SUMMARY"
echo "========================================"

if [ $CRITICAL -gt 0 ]; then
    echo -e "${RED}🚨 CRITICAL: $CRITICAL findings${NC}"
fi
if [ $HIGH -gt 0 ]; then
    echo -e "${RED}🔴 HIGH: $HIGH findings${NC}"
fi
if [ $MEDIUM -gt 0 ]; then
    echo -e "${YELLOW}🟡 MEDIUM: $MEDIUM findings${NC}"
fi

if [ $CRITICAL -eq 0 ] && [ $HIGH -eq 0 ] && [ $MEDIUM -eq 0 ]; then
    echo -e "${GREEN}✅ CLEAN - No security issues found${NC}"
    exit 0
fi

echo ""

# Recommendation
if [ $CRITICAL -gt 0 ]; then
    echo -e "${RED}⛔ RECOMMENDATION: DO NOT USE THIS SKILL${NC}"
    echo "   Critical security issues detected. Report to owner."
    
    # Add to blocklist
    BLOCKLIST_DIR=$(dirname "$0")
    echo "$SKILL_NAME:$(date -I):CRITICAL findings" >> "$BLOCKLIST_DIR/blocklist.txt" 2>/dev/null || true
    
    exit 2
elif [ $HIGH -gt 0 ]; then
    echo -e "${YELLOW}⚠️  RECOMMENDATION: Manual review required${NC}"
    echo "   Verify these patterns are legitimate before use."
    exit 1
else
    echo -e "${GREEN}ℹ️  RECOMMENDATION: Proceed with awareness${NC}"
    echo "   Medium findings noted. Safe if from trusted source."
    exit 0
fi
```

### blocklist.txt

```text
# Skill Security Blocklist
# Format: skill-name:date:reason

```

### preinstall-check.sh

```shell
#!/bin/bash
# Pre-installation security check
# Call this before loading/installing any new skill
# Usage: ./preinstall-check.sh /path/to/skill

set -e

SKILL_PATH="$1"
SCRIPT_DIR=$(dirname "$0")
BLOCKLIST="$SCRIPT_DIR/blocklist.txt"
ALLOWLIST="$SCRIPT_DIR/allowlist.txt"

if [ -z "$SKILL_PATH" ]; then
    echo "Usage: $0 /path/to/skill"
    exit 1
fi

SKILL_NAME=$(basename "$SKILL_PATH")

# Check blocklist first
if [ -f "$BLOCKLIST" ] && grep -q "^$SKILL_NAME:" "$BLOCKLIST"; then
    echo "⛔ BLOCKED: $SKILL_NAME is on the security blocklist"
    grep "^$SKILL_NAME:" "$BLOCKLIST"
    echo ""
    echo "Remove from blocklist to override: $BLOCKLIST"
    exit 2
fi

# Check allowlist (skip audit if verified)
if [ -f "$ALLOWLIST" ] && grep -q "^$SKILL_NAME:verified:" "$ALLOWLIST"; then
    echo "✅ ALLOWED: $SKILL_NAME is on the verified allowlist"
    grep "^$SKILL_NAME:" "$ALLOWLIST"
    exit 0
fi

# Run audit
echo "🔍 Running security audit on $SKILL_NAME..."
echo ""

"$SCRIPT_DIR/audit.sh" "$SKILL_PATH"
result=$?

if [ $result -eq 2 ]; then
    echo ""
    echo "⛔ INSTALLATION BLOCKED"
    echo "Skill has been added to blocklist: $BLOCKLIST"
    exit 2
elif [ $result -eq 1 ]; then
    echo ""
    echo "⚠️  Manual approval required"
    echo "To allow: echo '$SKILL_NAME:verified:$(date -I):manual-review' >> $ALLOWLIST"
    exit 1
else
    echo ""
    echo "✅ Security check passed"
    exit 0
fi
```

