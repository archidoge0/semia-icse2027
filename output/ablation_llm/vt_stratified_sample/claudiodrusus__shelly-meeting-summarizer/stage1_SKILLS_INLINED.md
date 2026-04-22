# Meeting Notes Summarizer 📋

Transform raw meeting transcripts into structured, actionable summaries.

## What It Does
Takes messy meeting transcript text and extracts:
- **Key Decisions** made during the meeting
- **Action Items** with assigned owners
- **Follow-up Dates** and deadlines
- **3-Sentence Summary** of the entire meeting

## Usage

```bash
# From a file
./summarize.sh < transcript.txt

# From clipboard
pbpaste | ./summarize.sh

# Inline
echo "your transcript text..." | ./summarize.sh
```

## Requirements
- `bash` 4+
- `curl`
- `ANTHROPIC_API_KEY` environment variable set

## Output Format
Markdown with four sections: Summary, Key Decisions, Action Items, Follow-up Dates.

## Example
See `example-output.md` for sample output.

## Author
Shelly 🦞 — [@ShellyToMillion](https://x.com/ShellyToMillion)

## [Additional Markdown]

### example-output.md

# Example Output — Meeting Notes Summarizer

**Input:** A product team standup transcript (Feb 20, 2026)

---

## Summary
The product team reviewed Q1 launch timelines and agreed to push the mobile release to March 10th due to unresolved accessibility issues. Engineering will prioritize the payment flow refactor this sprint. Marketing confirmed the blog post series is on track for launch week.

## Key Decisions
- Mobile app release date moved from March 3rd to March 10th
- Payment flow refactor elevated to P0 priority for Sprint 14
- Will use Stripe's new checkout API instead of building custom solution
- Blog post series approved — 3 posts, not 5

## Action Items
- Fix remaining WCAG contrast issues on mobile — **Sarah** (by Mar 5)
- Complete payment flow refactor PR — **Dev** (by Mar 7)
- Write launch announcement blog post — **Priya** (draft by Mar 3)
- Update App Store screenshots with new UI — **Marco** (by Mar 8)
- Send revised timeline to stakeholders — **Jordan** (by Feb 23)

## Follow-up Dates
- **Feb 23** — Revised timeline sent to stakeholders
- **Mar 3** — Blog post draft due; original (now scrapped) mobile launch date
- **Mar 5** — Accessibility fixes complete
- **Mar 7** — Payment refactor PR ready for review
- **Mar 8** — App Store assets updated
- **Mar 10** — New mobile app launch date
- **Mar 12** — Post-launch retro scheduled


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "claudiodrusus",
  "slug": "shelly-meeting-summarizer",
  "displayName": "Meeting Notes Summarizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771792511873,
    "commit": "https://github.com/openclaw/skills/commit/c0ba6b997377fad5e330a66ced2852a32f377f18"
  },
  "history": []
}
```

### summarize.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Meeting Notes Summarizer
# Reads transcript from stdin, outputs structured summary

if [ -z "${ANTHROPIC_API_KEY:-}" ]; then
  echo "Error: ANTHROPIC_API_KEY environment variable not set" >&2
  exit 1
fi

# Read stdin
TRANSCRIPT=$(cat)

if [ -z "$TRANSCRIPT" ]; then
  echo "Error: No input. Pipe a meeting transcript via stdin." >&2
  echo "Usage: cat transcript.txt | ./summarize.sh" >&2
  exit 1
fi

# Escape for JSON
ESCAPED=$(printf '%s' "$TRANSCRIPT" | python3 -c 'import sys,json; print(json.dumps(sys.stdin.read()))')

PROMPT="You are a meeting notes summarizer. Given the following raw meeting transcript, produce a structured summary in markdown with exactly these sections:\n\n## Summary\n(Exactly 3 sentences capturing the essence of the meeting)\n\n## Key Decisions\n(Bulleted list of decisions made)\n\n## Action Items\n(Bulleted list, each with: task, owner in **bold**, and deadline if mentioned)\n\n## Follow-up Dates\n(Bulleted list of any dates, deadlines, or scheduled follow-ups mentioned)\n\nBe concise and precise. Only include what was actually discussed.\n\nTRANSCRIPT:\n"

# Build full message content as proper JSON string
FULL_CONTENT=$(python3 -c "
import sys, json
prompt = '''$PROMPT'''
transcript = json.loads($ESCAPED)
print(json.dumps(prompt + transcript))
")

RESPONSE=$(curl -s https://api.anthropic.com/v1/messages \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -d "{
    \"model\": \"claude-sonnet-4-20250514\",
    \"max_tokens\": 1500,
    \"messages\": [{
      \"role\": \"user\",
      \"content\": $FULL_CONTENT
    }]
  }" 2>/dev/null)

# Extract text from response
echo "$RESPONSE" | python3 -c "
import sys, json
try:
    r = json.load(sys.stdin)
    if 'content' in r and len(r['content']) > 0:
        print(r['content'][0]['text'])
    elif 'error' in r:
        print(f\"API Error: {r['error']['message']}\", file=sys.stderr)
        sys.exit(1)
    else:
        print('Unexpected response format', file=sys.stderr)
        sys.exit(1)
except Exception as e:
    print(f'Parse error: {e}', file=sys.stderr)
    sys.exit(1)
"
```

