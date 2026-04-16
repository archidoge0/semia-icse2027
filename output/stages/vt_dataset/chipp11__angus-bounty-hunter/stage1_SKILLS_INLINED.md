---
name: bounty-hunter
description: Automated smart contract bug bounty hunting. Scans Immunefi/Code4rena targets with Slither static analysis, triages findings with local LLMs, and generates PoC templates. Zero API cost for scanning phase.
version: 1.0.0
---

# Bounty Hunter

Automated smart contract vulnerability scanner for bug bounty programs. Uses free tools (Slither + local LLMs) for the heavy lifting, saves expensive models for PoC writing.

## Requirements

- `slither-analyzer` (pip): Static analysis
- `solc-select` (pip): Solidity compiler management  
- Node.js: For script execution
- Optional: Ollama with any code model for local triage

## Quick Start

```bash
# Scan a repo
bash scripts/scan.sh <github-repo-url> [src-dir]

# Triage findings (uses local LLM if available, otherwise prints raw)
bash scripts/triage.sh <scan-output.json>

# Generate PoC template for a finding
bash scripts/poc-template.sh <finding-id> <contract-address>
```

## Workflow

1. **Target Selection** — Check Immunefi/Code4rena for active programs
2. **Clone & Scan** — `scan.sh` clones the repo, installs solc, runs Slither
3. **Triage** — `triage.sh` filters HIGH/MEDIUM findings, removes known false positives
4. **Deep Dive** — Only read code that Slither flagged (save your tokens)
5. **PoC** — Use `poc-template.sh` to generate Foundry test scaffolding
6. **Submit** — Write up finding on Immunefi/Code4rena

## Target Selection Criteria

Before scanning, check:
- Scope last updated within 30 days (fresh code = more bugs)
- Past payouts > $50K (they actually pay)
- GitHub repo in scope (not just deployed addresses)
- Solidity-based (Slither only works with Solidity)

## Anti-Patterns

- Don't read entire codebases manually — let Slither scan first
- Don't spend > 1 hour on a target without a concrete lead
- Don't submit known issues (check past reports first)
- Don't ignore test coverage — untested code is where bugs hide

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chipp11",
  "slug": "angus-bounty-hunter",
  "displayName": "Angus Bounty Hunter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771790731736,
    "commit": "https://github.com/openclaw/skills/commit/d49cf4b22d10065ed32595ac8f27bf0b45597367"
  },
  "history": []
}
```

### scripts/scan.sh

```shell
#!/bin/bash
# Bounty Hunter — Automated Slither scan
# Usage: bash scripts/scan.sh <repo-url> [src-dir]
set -e

REPO_URL="$1"
SRC_DIR="${2:-src}"

if [ -z "$REPO_URL" ]; then
  echo "Usage: bash scripts/scan.sh <repo-url> [src-dir]"
  exit 1
fi

REPO_NAME=$(basename "$REPO_URL" .git)
WORK_DIR="${BOUNTY_WORKDIR:-/tmp/bounty-scans}"
OUTPUT_DIR="${BOUNTY_OUTPUT:-./bounty-results}"

mkdir -p "$WORK_DIR" "$OUTPUT_DIR"

# Clone
cd "$WORK_DIR"
if [ -d "$REPO_NAME" ]; then
  echo "[*] Repo exists, pulling..."
  cd "$REPO_NAME" && git pull --depth 1 2>/dev/null || true
else
  echo "[*] Cloning $REPO_URL..."
  git clone --depth 1 "$REPO_URL" 2>&1
  cd "$REPO_NAME"
fi

# Detect and install solc version
SOLC_VER=$(grep -rh "pragma solidity" "$SRC_DIR" 2>/dev/null | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | sort -V | tail -1)
if [ -n "$SOLC_VER" ]; then
  echo "[*] Installing solc $SOLC_VER..."
  solc-select install "$SOLC_VER" 2>/dev/null || true
  solc-select use "$SOLC_VER" 2>/dev/null || true
fi

# Install deps
[ -f "package.json" ] && npm install --silent 2>/dev/null || true
[ -f "requirements.txt" ] && pip3 install -r requirements.txt --quiet 2>/dev/null || true

# Run Slither — full JSON output
echo "[*] Running Slither on $SRC_DIR..."
slither . \
  --filter-paths "test|mock|lib|node_modules" \
  --json "$OUTPUT_DIR/${REPO_NAME}-slither.json" \
  2>&1 | tee "$OUTPUT_DIR/${REPO_NAME}-slither.txt" || true

# Summary
echo ""
echo "=== RESULTS ==="
HIGHS=$(python3 -c "import json; d=json.load(open('$OUTPUT_DIR/${REPO_NAME}-slither.json')); print(len([x for x in d.get('results',{}).get('detectors',[]) if x.get('impact') in ['High','Medium']]))" 2>/dev/null || echo "?")
echo "HIGH/MEDIUM findings: $HIGHS"
echo "Full results: $OUTPUT_DIR/${REPO_NAME}-slither.json"
echo "Text output: $OUTPUT_DIR/${REPO_NAME}-slither.txt"
```

### scripts/triage.sh

```shell
#!/bin/bash
# Bounty Hunter — Triage Slither findings with local LLM
# Usage: bash scripts/triage.sh <slither-output.json>
set -e

JSON_FILE="$1"
if [ -z "$JSON_FILE" ] || [ ! -f "$JSON_FILE" ]; then
  echo "Usage: bash scripts/triage.sh <slither-output.json>"
  exit 1
fi

# Extract HIGH/MEDIUM findings
python3 << PYEOF
import json, sys

with open("$JSON_FILE") as f:
    data = json.load(f)

detectors = data.get("results", {}).get("detectors", [])
findings = [d for d in detectors if d.get("impact") in ("High", "Medium")]

if not findings:
    print("No HIGH/MEDIUM findings.")
    sys.exit(0)

print(f"Found {len(findings)} HIGH/MEDIUM findings:\n")

for i, f in enumerate(findings, 1):
    check = f.get("check", "unknown")
    impact = f.get("impact", "?")
    confidence = f.get("confidence", "?")
    desc = f.get("description", "No description")[:200]
    
    # Get affected contract/function
    elements = f.get("elements", [])
    location = "unknown"
    if elements:
        e = elements[0]
        loc_type = e.get("type", "")
        loc_name = e.get("name", "")
        source = e.get("source_mapping", {}).get("filename_relative", "")
        location = f"{source}::{loc_name} ({loc_type})"
    
    print(f"#{i} [{impact}/{confidence}] {check}")
    print(f"   Location: {location}")
    print(f"   {desc}")
    print()
PYEOF

# If Ollama is available, ask it to rate exploitability
if curl -s http://127.0.0.1:11434/api/tags >/dev/null 2>&1; then
  echo "--- Local LLM Triage ---"
  FINDINGS_TEXT=$(python3 -c "
import json
with open('$JSON_FILE') as f:
    data = json.load(f)
findings = [d for d in data.get('results',{}).get('detectors',[]) if d.get('impact') in ('High','Medium')]
for f in findings[:5]:
    print(f'{f.get(\"check\")}: {f.get(\"description\",\"\")[:150]}')
")
  
  PROMPT="You are a smart contract security expert. Rate each finding as EXPLOITABLE, MAYBE, or FALSE_POSITIVE. Be brief, one line each:\n\n$FINDINGS_TEXT"
  
  curl -s http://127.0.0.1:11434/api/generate \
    -d "{\"model\":\"deepseek-coder-v2:16b-lite-instruct-q5_K_M\",\"prompt\":\"$PROMPT\",\"stream\":false}" \
    2>/dev/null | python3 -c "import sys,json; print(json.load(sys.stdin).get('response','No response'))" 2>/dev/null || echo "(Local LLM unavailable)"
fi
```

