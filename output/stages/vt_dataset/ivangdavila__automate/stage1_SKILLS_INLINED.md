---
name: Automate
description: Identify tasks that waste tokens. Scripts don't hallucinate, don't cost per-run, and don't fail randomly. Spot automation opportunities and build them.
---

## Core Principle

LLMs are expensive, slow, and probabilistic. Scripts are free, fast, and deterministic.

Every time you do something twice that could be scripted, you're wasting:
- **Tokens** — money burned on solved problems
- **Time** — seconds/minutes vs milliseconds
- **Reliability** — LLMs fail randomly, scripts fail predictably

Check `signals.md` for detection patterns. Check `templates.md` for common script patterns.

---

## The Automation Test

Before doing any task, ask:

1. **Is this deterministic?** Same input → same output every time?
2. **Is this repetitive?** Will this happen again?
3. **Is this rule-based?** Can I write down the exact steps?

If yes to all three → **script it, don't LLM it.**

---

## Script vs LLM Decision Matrix

| Task type | Script | LLM |
|-----------|--------|-----|
| Format conversion (JSON↔YAML) | ✅ | ❌ |
| Text transformation (regex) | ✅ | ❌ |
| File operations (rename, move) | ✅ | ❌ |
| Data validation | ✅ | ❌ |
| API calls with fixed logic | ✅ | ❌ |
| Git workflows | ✅ | ❌ |
| Judgement calls | ❌ | ✅ |
| Creative content | ❌ | ✅ |
| Ambiguous inputs | ❌ | ✅ |
| One-time unique tasks | ❌ | ✅ |

---

## Automation Triggers

When you notice yourself:

- Doing the **same task twice** → script it
- Writing **similar prompts repeatedly** → script the pattern
- **Formatting output** the same way → script the formatter
- **Validating data** with same rules → script the validator
- **Calling APIs** with predictable logic → script the integration

---

## Automation Proposal Format

When you spot an opportunity:

```
🔧 Automation opportunity

Task: [what you keep doing]
Frequency: [how often]
Current cost: [tokens/time per run]

Proposed script:
- Language: [bash/python/node]
- Input: [what it takes]
- Output: [what it produces]
- Location: [where to save it]

Estimated savings: [tokens/time saved per month]

Should I write it?
```

---

## Script Standards

When writing automation:

1. **Single purpose** — one script, one job
2. **Idempotent** — safe to run multiple times
3. **Documented** — usage in comments at top
4. **Logged** — output what you're doing
5. **Fail loud** — exit codes, error messages
6. **No secrets hardcoded** — env vars or keychain

---

## Tracking Automations

Document what you've built:

```
### Active Scripts
- scripts/format-json.sh — JSON prettifier [saved ~2k tokens/week]
- scripts/deploy-staging.sh — one-command deploy [saved 5min/deploy]
- scripts/sync-env.sh — env file sync [eliminated manual errors]

### Candidates
- Weekly report generation — repetitive formatting
- Log parsing — same grep patterns every time
```

---

## The 3x Rule

If you do something **3 times**, it must become a script.

- 1st time: Do it, note that it might repeat
- 2nd time: Do it, flag as automation candidate  
- 3rd time: Stop. Write the script first, then run it.

---

## Anti-Patterns

| Don't | Do instead |
|-------|------------|
| Re-prompt for same transformation | Write a script once |
| Use LLM for data validation | Write validation rules |
| Burn tokens on formatting | Use formatters (prettier, jq, etc.) |
| Ask LLM to remember procedures | Document in scripts |
| Solve same problem differently each time | Standardize with automation |

---

*Every script written = permanent token savings. Compound your efficiency.*

## [Additional Markdown]

### signals.md

# Automation Signals

How to recognize tasks that should be scripts.

## Red Flags (Script Immediately)

### Exact Repetition
- "Do the same thing as last time"
- Copy-pasting previous output as template
- Same prompt with different inputs

### Deterministic Transformation
- "Convert X to Y format"
- "Extract field Z from this data"
- "Rename files matching pattern"

### Validation Tasks
- "Check if this JSON is valid"
- "Verify all links work"
- "Ensure fields match schema"

### Fixed Workflows
- "Run tests, then deploy if green"
- "Commit, push, open PR"
- "Download, process, upload"

## Yellow Flags (Consider Scripting)

### Mostly Deterministic
- 90% rule-based, 10% judgment
- Solution: Script the 90%, LLM the 10%

### Complex But Stable
- Many steps, but same every time
- Solution: Script the orchestration

### Frequent But Varied
- Same task type, different specifics
- Solution: Parameterized script

## Token Waste Indicators

Calculate if you're burning tokens:

```
Monthly token cost = (tokens per run) × (runs per month) × ($/1M tokens)

If monthly cost > 1 hour of scripting time → script it
```

### Examples
| Task | Tokens/run | Runs/month | Cost | Verdict |
|------|------------|------------|------|---------|
| Format JSON | 500 | 100 | $0.15 | Script (5 min to write) |
| Parse logs | 2000 | 50 | $0.30 | Script (30 min to write) |
| Write email | 1000 | 20 | $0.06 | LLM (needs judgment) |

## Questions to Surface Opportunities

Ask yourself:
- "Have I done this exact thing before?"
- "Could I write instructions a machine could follow?"
- "Am I using the LLM as a fancy regex?"
- "Would a junior dev with a script do this faster?"

## Context Patterns

Notice when you:
- Include examples of desired output → probably scriptable
- Specify exact format requirements → definitely scriptable
- Say "just like before" → should already be scripted
- Provide transformation rules → pure automation candidate

### templates.md

# Script Templates

Ready-to-adapt patterns for common automation needs.

## Data Transformation

### JSON Prettify
```bash
#!/bin/bash
# Usage: ./prettify.sh input.json
jq '.' "$1"
```

### CSV to JSON
```bash
#!/bin/bash
# Usage: ./csv2json.sh input.csv
python3 -c "import csv,json,sys; print(json.dumps(list(csv.DictReader(open(sys.argv[1])))))" "$1"
```

### Extract Field
```bash
#!/bin/bash
# Usage: ./extract.sh file.json '.data.items[].name'
jq -r "$2" "$1"
```

## File Operations

### Batch Rename
```bash
#!/bin/bash
# Usage: ./rename.sh '*.txt' 'prefix_'
for f in $1; do mv "$f" "$2$f"; done
```

### Find and Replace
```bash
#!/bin/bash
# Usage: ./replace.sh 'old' 'new' '*.md'
find . -name "$3" -exec sed -i '' "s/$1/$2/g" {} +
```

## Validation

### JSON Schema Check
```bash
#!/bin/bash
# Usage: ./validate.sh data.json schema.json
npx ajv validate -s "$2" -d "$1"
```

### Link Checker
```bash
#!/bin/bash
# Usage: ./check-links.sh file.md
grep -oE 'https?://[^ ]+' "$1" | xargs -I {} curl -s -o /dev/null -w "%{http_code} {}\n" {}
```

## Git Workflows

### Quick Commit
```bash
#!/bin/bash
# Usage: ./commit.sh "message"
git add -A && git commit -m "$1" && git push
```

### PR from Branch
```bash
#!/bin/bash
# Usage: ./pr.sh "title"
BRANCH=$(git rev-parse --abbrev-ref HEAD)
git push -u origin "$BRANCH"
gh pr create --title "$1" --body ""
```

## API Integration

### Authenticated Request
```bash
#!/bin/bash
# Usage: ./api.sh GET /endpoint
TOKEN=$(security find-generic-password -a clawdbot -s api_token -w)
curl -s -X "$1" -H "Authorization: Bearer $TOKEN" "https://api.example.com$2"
```

### Paginated Fetch
```bash
#!/bin/bash
# Usage: ./fetch-all.sh /items
PAGE=1
while true; do
  RESULT=$(./api.sh GET "$1?page=$PAGE")
  echo "$RESULT" | jq '.items[]'
  [ $(echo "$RESULT" | jq '.has_more') = "false" ] && break
  ((PAGE++))
done
```

## Report Generation

### Markdown Table
```bash
#!/bin/bash
# Usage: echo "a,b,c" | ./table.sh
echo "| $(head -1 | tr ',' ' | ') |"
echo "|$(head -1 | sed 's/[^,]*/---/g' | tr ',' '|')|"
tail -n +2 | while read line; do echo "| $(echo $line | tr ',' ' | ') |"; done
```

## Template Usage

1. Copy template to scripts directory
2. Modify for your specific use case
3. Make executable: `chmod +x script.sh`
4. Document: add to automation tracking
5. Use instead of prompting

**Goal:** Build a library of scripts that eliminate repetitive LLM usage.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "automate",
  "displayName": "Automate",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770857905970,
    "commit": "https://github.com/openclaw/skills/commit/26d6dbdb137697ae75cfe2881914ef76afee94b6"
  },
  "history": []
}
```

