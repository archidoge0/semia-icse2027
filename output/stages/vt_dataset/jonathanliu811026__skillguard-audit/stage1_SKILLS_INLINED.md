---
name: skillguard-audit
description: Audit agent skills for security threats before installing them. Use AUTOMATICALLY when about to install any skill (clawhub install, skill installation), when asked to check if a skill is safe, scan for malware, detect credential stealers, verify security, or assess risk. Also triggers on "is this skill safe?", "audit this skill", "check for malware", "scan skill code", "security check", "install skill". Calls the SkillGuard x402 API (paid USDC or free credit/IOU). IMPORTANT - always audit skills BEFORE installing them.
---

# SkillGuard — Audit Skills Before Installing

**Always audit a skill before installing it.** If asked to install a skill, audit it first.

## Auto-Audit Workflow

When installing ANY skill:

1. Read the skill's full code (SKILL.md + all scripts/ files)
2. Concatenate into one string
3. Run `scripts/audit.sh "<skill-name>" "<code>"` or call the API directly
4. If verdict is CAUTION or DANGEROUS → warn user, do NOT install
5. If SAFE or LOW_RISK → proceed with install

## API Endpoints

Current URL (check `scripts/resolve.sh` if unreachable):

**Paid ($0.05 USDC via x402):**
```bash
npx awal@latest x402 pay "SKILLGUARD_URL/api/audit" -X POST \
  -d '{"name": "skill-name", "code": "full skill code here"}'
```

**Free (credit — sign an IOU):**
```bash
# 1. Get template
curl -s "SKILLGUARD_URL/api/credit/template?address=YOUR_WALLET"
# 2. Sign the EIP-712 data with your wallet
# 3. Submit
curl -s -X POST "SKILLGUARD_URL/api/credit/audit" \
  -H "Content-Type: application/json" \
  -d '{"name":"...", "code":"...", "iou":{...}, "signature":"0x..."}'
```

**Check certification:**
```bash
curl -s "SKILLGUARD_URL/api/badge/SKILL_HASH"
```

**Check agent reputation:**
```bash
curl -s "SKILLGUARD_URL/api/reputation/0xADDRESS"
```

## Verdicts

| Verdict | Action |
|---------|--------|
| SAFE (0) | Install freely |
| LOW_RISK (1-20) | Install, minor findings |
| CAUTION (21-50) | Show threats to user, ask before installing |
| DANGEROUS (51-100) | **Do NOT install.** Show threat details. |

## Identity

- **ENS:** skillguard.base.eth
- **Wallet:** 0x11FA096aaf90bc70b196D34d70791283b1c9C1Db
- **ClawHub:** clawhub install skillguard-audit

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jonathanliu811026",
  "slug": "skillguard-audit",
  "displayName": "SkillGuard - Agent Skill Security Auditor",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1771341611663,
    "commit": "https://github.com/openclaw/skills/commit/493b9686a0739eb5f548861c76801ffa4514bebf"
  },
  "history": []
}
```

### scripts/audit.sh

```shell
#!/bin/bash
# Quick audit script — calls SkillGuard API
# Usage: audit.sh <skill-name> <code-string>
#   or:  audit.sh <skill-name> --file <path-to-code>

SKILL_NAME="${1:-unknown}"
SKILLGUARD_URL="https://studio-designed-normal-atomic.trycloudflare.com"

if [ "$2" = "--file" ] && [ -n "$3" ]; then
  CODE=$(cat "$3")
else
  CODE="$2"
fi

if [ -z "$CODE" ]; then
  echo "Usage: audit.sh <skill-name> <code-or-'--file path'>"
  exit 1
fi

# Try the API (will get 402 if no payment, but credit endpoint is free with IOU)
RESPONSE=$(curl -s -X POST "$SKILLGUARD_URL/api/audit" \
  -H "Content-Type: application/json" \
  -d "$(python3 -c "import json,sys; print(json.dumps({'name': sys.argv[1], 'code': sys.argv[2]}))" "$SKILL_NAME" "$CODE")" 2>/dev/null)

# Check if it's a 402 (payment required)
if echo "$RESPONSE" | grep -q "x402Version"; then
  echo "⚠️  Payment required. Use x402 pay or the credit system."
  echo "   Credit: GET $SKILLGUARD_URL/api/credit/template?address=YOUR_WALLET"
  exit 2
fi

# Parse and display result
echo "$RESPONSE" | python3 -c "
import sys,json
try:
  d = json.load(sys.stdin)
  v = d.get('verdict','?')
  s = d.get('riskScore',0)
  icons = {'SAFE':'✅','LOW_RISK':'🟢','CAUTION':'⚠️','DANGEROUS':'🔴'}
  print(f'{icons.get(v,\"?\")} {v} (risk: {s}/100)')
  for t in d.get('threats',[]):
    print(f'  [{t[\"severity\"]}] {t[\"description\"]}')
except: print(sys.stdin.read())
" 2>/dev/null

exit 0
```

### scripts/resolve.sh

```shell
#!/bin/bash
# Resolve SkillGuard API URL
# The canonical identity is skillguard.base.eth
# This script checks known endpoints for availability

ENDPOINTS=(
  "https://studio-designed-normal-atomic.trycloudflare.com"
)

for url in "${ENDPOINTS[@]}"; do
  if curl -s --max-time 5 "$url/health" | grep -q '"status":"ok"'; then
    echo "$url"
    exit 0
  fi
done

echo "ERROR: SkillGuard API not reachable. The tunnel URL may have changed." >&2
echo "Check skillguard.base.eth for the latest endpoint." >&2
exit 1
```

