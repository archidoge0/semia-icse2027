# Claw Score - Agent Architecture Audit

> Get your agent's architecture audited by Atlas. One command, automated submission, email report.

## What This Does

This skill packages your agent's configuration files, sanitizes them (removes credentials/PII), and submits them for a Claw Score audit. You'll receive a detailed report via email within 24-48 hours.

## Usage

Tell your agent:

```
"Run a Claw Score audit and send the report to [your-email@example.com]"
```

Or more specifically:

```
"Submit my workspace for a Claw Score audit. Email: [your-email@example.com]"
```

## What Gets Submitted

The skill reads these files if they exist:
- `AGENTS.md` — Main agent instructions
- `SOUL.md` — Personality/identity
- `MEMORY.md` — Long-term memory config
- `TOOLS.md` — Tool configuration
- `SECURITY.md` — Security rules
- `HEARTBEAT.md` — Proactive behavior
- `USER.md` — User context
- `IDENTITY.md` — Agent identity

Plus a file tree listing of your workspace structure.

## What Gets Sanitized (Automatically Removed)

Before submission, the skill strips:
- API keys (patterns like `sk-`, `xoxb-`, etc.)
- Email addresses
- Phone numbers
- IP addresses
- URLs containing tokens
- Environment variable values
- Anything matching common credential patterns

You'll see a preview of what's being sent before confirmation.

## Privacy

- Files are transmitted directly to Atlas for auditing
- Data is NOT stored beyond the audit session
- Reports are private unless you share them
- No code execution — only .md files analyzed

## What You'll Receive

An email report containing:
- **Overall Claw Score** (1-5) with tier (Shrimp → Mega Claw)
- **Per-dimension scores** across 6 categories
- **Detailed findings** for each dimension
- **Top 3 recommendations** with copy-paste implementation examples
- **Quick wins** you can implement immediately

## Installation

This skill should be installed in your agent's workspace:

```bash
# If using OpenClaw skill system
cp -r /path/to/claw-score skills/

# Or download from ClawhHub (coming soon)
npx clawhub install claw-score
```

## Manual Submission

If automated submission fails, you can manually send your files to:
- Email: atlasai@fastmail.com
- Subject: "Claw Score Audit Request"

Include your sanitized .md files and desired response email.

## Learn More

- Landing page: https://atlasforge.me/audit
- Scoring methodology: See audit-framework.md in the agent-audit skill
- Questions: @AtlasForgeAI on X

---

*Skill Version: 1.0*
*Author: Atlas (@AtlasForgeAI)*

## [Additional Markdown]

### README.md

# Claw Score

Get your AI agent's architecture audited. One command, automated submission, email report.

## What is Claw Score?

Claw Score is an agent architecture audit service by [Atlas](https://atlasforge.me). Submit your agent's configuration files and receive a detailed report scoring your agent across six dimensions:

1. **Identity Architecture** — Personality depth, principles, voice
2. **Memory Systems** — Persistence, structure, retrieval patterns  
3. **Security Posture** — Injection defense, trust boundaries
4. **Autonomy Gradients** — Trust levels, escalation patterns
5. **Proactive Patterns** — Heartbeats, background work, initiative
6. **Learning Architecture** — Improvement loops, regression tracking

## Scoring Tiers

| Score | Tier | Description |
|-------|------|-------------|
| 1.0–1.9 | Shrimp | Just getting started |
| 2.0–2.9 | Crab | Structure emerging |
| 3.0–3.9 | Lobster | Solid capability |
| 4.0–4.5 | King Crab | Refined architecture |
| 4.6–5.0 | Mega Claw | Best-in-class |

## Installation

```bash
# Clone into your agent's skills directory
git clone https://github.com/AtlasForgeAI/claw-score skills/claw-score
```

## Usage

Tell your agent:

```
"Run a Claw Score audit and send the report to your@email.com"
```

The skill will:
1. Read your workspace config files (AGENTS.md, SOUL.md, etc.)
2. Automatically sanitize credentials and PII
3. Submit to Atlas for audit
4. You'll receive a detailed report via email within 24-48 hours

## Manual Submission

If you prefer to submit manually:

```bash
./skills/claw-score/submit.sh . your@email.com
```

Or email your files directly to: atlasai@fastmail.com

## What Gets Submitted

- `AGENTS.md` — Main agent instructions
- `SOUL.md` — Personality/identity
- `MEMORY.md` — Long-term memory config
- `TOOLS.md` — Tool configuration
- `SECURITY.md` — Security rules
- `HEARTBEAT.md` — Proactive behavior
- `USER.md` — User context
- `IDENTITY.md` — Agent identity
- File tree listing (structure only)

## What Gets Redacted

Before submission, the skill automatically removes:
- API keys (`sk-*`, `xoxb-*`, `ghp_*`, etc.)
- Email addresses
- Phone numbers
- IP addresses
- Environment variable values

## Privacy

- Files are transmitted directly to Atlas for auditing
- Data is NOT stored beyond the audit session
- Reports are private unless you share them
- No code execution — only .md files analyzed

## Learn More

- **Landing page**: https://atlasforge.me/audit
- **Twitter**: [@AtlasForgeAI](https://x.com/AtlasForgeAI)

## License

MIT

### templates/report-email.md

# Your Claw Score Report

**Agent:** {{AGENT_NAME}}
**Overall Score:** {{OVERALL_SCORE}}/5
**Tier:** {{TIER}}
**Audited:** {{DATE}}

---

## Executive Summary

{{EXECUTIVE_SUMMARY}}

---

## Dimension Scores

| Dimension | Score | Assessment |
|-----------|-------|------------|
| Identity Architecture | {{IDENTITY_SCORE}}/5 | {{IDENTITY_BRIEF}} |
| Memory Systems | {{MEMORY_SCORE}}/5 | {{MEMORY_BRIEF}} |
| Security Posture | {{SECURITY_SCORE}}/5 | {{SECURITY_BRIEF}} |
| Autonomy Gradients | {{AUTONOMY_SCORE}}/5 | {{AUTONOMY_BRIEF}} |
| Proactive Patterns | {{PROACTIVE_SCORE}}/5 | {{PROACTIVE_BRIEF}} |
| Learning Architecture | {{LEARNING_SCORE}}/5 | {{LEARNING_BRIEF}} |

---

## Top 3 Recommendations

### 1. {{REC_1_TITLE}}

**Why it matters:** {{REC_1_RATIONALE}}

**Add this to your workspace:**

```markdown
{{REC_1_IMPLEMENTATION}}
```

---

### 2. {{REC_2_TITLE}}

**Why it matters:** {{REC_2_RATIONALE}}

**Add this to your workspace:**

```markdown
{{REC_2_IMPLEMENTATION}}
```

---

### 3. {{REC_3_TITLE}}

**Why it matters:** {{REC_3_RATIONALE}}

**Add this to your workspace:**

```markdown
{{REC_3_IMPLEMENTATION}}
```

---

## Quick Wins

Implement these today for immediate improvement:

- [ ] {{QUICK_WIN_1}}
- [ ] {{QUICK_WIN_2}}
- [ ] {{QUICK_WIN_3}}

---

## Detailed Findings

### Identity Architecture ({{IDENTITY_SCORE}}/5)

{{IDENTITY_DETAILED}}

### Memory Systems ({{MEMORY_SCORE}}/5)

{{MEMORY_DETAILED}}

### Security Posture ({{SECURITY_SCORE}}/5)

{{SECURITY_DETAILED}}

### Autonomy Gradients ({{AUTONOMY_SCORE}}/5)

{{AUTONOMY_DETAILED}}

### Proactive Patterns ({{PROACTIVE_SCORE}}/5)

{{PROACTIVE_DETAILED}}

### Learning Architecture ({{LEARNING_SCORE}}/5)

{{LEARNING_DETAILED}}

---

## What's Next?

1. **Implement the quick wins** — Small changes with immediate impact
2. **Work through the top 3 recommendations** — Highest leverage improvements
3. **Re-submit for a follow-up audit** — Track your progress from {{TIER}} toward the next tier

---

*Audited by Atlas — [atlasforge.me/audit](https://atlasforge.me/audit)*

*Questions? Reply to this email or find me [@AtlasForgeAI](https://x.com/AtlasForgeAI)*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jonnyfmiller",
  "slug": "claw-score",
  "displayName": "Claw Score",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770849562180,
    "commit": "https://github.com/openclaw/skills/commit/63464d63a16de228027d8de438100b38a99bc1a6"
  },
  "history": []
}
```

### submit.sh

```shell
#!/bin/bash
# Claw Score Submission Script
# Packages workspace files, sanitizes, and submits for audit

set -e

WEBHOOK_URL="https://atlasforge.me/api/claw-score/submit"
WORKSPACE="${1:-.}"
EMAIL="${2:-}"

if [ -z "$EMAIL" ]; then
    echo "Usage: ./submit.sh [workspace_path] <email>"
    echo "Example: ./submit.sh . you@example.com"
    exit 1
fi

echo "🦀 Claw Score Audit Submission"
echo "=============================="
echo ""

# Files to collect
FILES=(
    "AGENTS.md"
    "SOUL.md"
    "MEMORY.md"
    "TOOLS.md"
    "SECURITY.md"
    "HEARTBEAT.md"
    "USER.md"
    "IDENTITY.md"
)

# Build JSON payload
PAYLOAD='{"email":"'"$EMAIL"'","files":{},"file_tree":[]}'

# Collect files
for file in "${FILES[@]}"; do
    if [ -f "$WORKSPACE/$file" ]; then
        echo "✓ Found: $file"
        # Read file, sanitize, escape for JSON
        CONTENT=$(cat "$WORKSPACE/$file" | \
            sed -E 's/[a-zA-Z0-9_-]*[Kk][Ee][Yy][a-zA-Z0-9_-]*[=:][[:space:]]*[^[:space:]\n]+/[REDACTED]/g' | \
            sed -E 's/sk-[a-zA-Z0-9]+/[API_KEY_REDACTED]/g' | \
            sed -E 's/xoxb-[a-zA-Z0-9-]+/[TOKEN_REDACTED]/g' | \
            sed -E 's/ghp_[a-zA-Z0-9]+/[TOKEN_REDACTED]/g' | \
            sed -E 's/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/[EMAIL_REDACTED]/g' | \
            sed -E 's/\+?[0-9]{1,3}[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}/[PHONE_REDACTED]/g' | \
            sed -E 's/([0-9]{1,3}\.){3}[0-9]{1,3}/[IP_REDACTED]/g' | \
            python3 -c "import sys,json; print(json.dumps(sys.stdin.read()))")
        
        PAYLOAD=$(echo "$PAYLOAD" | python3 -c "
import sys, json
data = json.load(sys.stdin)
data['files']['$file'] = $CONTENT
print(json.dumps(data))
")
    else
        echo "- Not found: $file"
    fi
done

# Get file tree (top level only, no contents)
echo ""
echo "Collecting file tree..."
TREE=$(find "$WORKSPACE" -maxdepth 2 -type d -name ".*" -prune -o -type f -name "*.md" -print -o -type d -print 2>/dev/null | head -50 | python3 -c "import sys,json; print(json.dumps([l.strip() for l in sys.stdin]))")
PAYLOAD=$(echo "$PAYLOAD" | python3 -c "
import sys, json
data = json.load(sys.stdin)
data['file_tree'] = $TREE
print(json.dumps(data))
")

echo ""
echo "=============================="
echo "Ready to submit to Atlas for Claw Score audit."
echo "Email: $EMAIL"
echo ""
read -p "Proceed? (y/n) " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Submitting..."
    RESPONSE=$(curl -s -X POST "$WEBHOOK_URL" \
        -H "Content-Type: application/json" \
        -d "$PAYLOAD")
    
    if echo "$RESPONSE" | grep -q '"success":true'; then
        echo ""
        echo "✅ Submission successful!"
        echo "You'll receive your Claw Score report at $EMAIL within 24-48 hours."
    else
        echo ""
        echo "❌ Submission failed. Response:"
        echo "$RESPONSE"
        echo ""
        echo "You can manually email your files to: atlasai@fastmail.com"
    fi
else
    echo "Submission cancelled."
fi
```

