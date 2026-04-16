---
name: pr-review-loop
description: Autonomous PR review loop with Greptile. Use when an agent creates a PR and needs to autonomously handle code review feedback — reading Greptile reviews, fixing issues, pushing fixes, re-triggering review, and auto-merging when score is 4/5+. Trigger on commands like "pr review {url}", "review my PR", or when a Greptile review webhook/poll delivers feedback.
---

# PR Review Loop

Autonomous cycle: Greptile reviews PR → agent fixes feedback → pushes → re-triggers → repeats until score ≥ 4/5 or max rounds.

## Quick Start

When triggered with a PR URL or review payload:

```bash
# Run the review loop
bash scripts/pr-review-loop.sh <owner/repo> <pr-number>
```

Or invoke steps manually — see below.

## Workflow

### 1. Fetch Review

```bash
# Get latest Greptile review
gh api "/repos/{owner}/{repo}/pulls/{pr}/reviews" \
  --jq '[.[] | select(.user.login == "greptile-apps[bot]")] | last'

# Get inline comments
gh api "/repos/{owner}/{repo}/pulls/{pr}/comments" \
  --jq '[.[] | select(.user.login == "greptile-apps[bot]")]'
```

### 2. Parse Score

Look for confidence/quality score in review body. Greptile typically includes a score like `Score: X/5` or `Confidence: X/5`. Extract it:

- **Score ≥ 4/5** → auto-merge
- **Score < 4/5** → fix issues
- **No score found** → treat as needing fixes if there are comments, otherwise merge

### 3. Auto-Merge (score ≥ 4)

```bash
gh pr merge <number> --merge --delete-branch --repo <owner/repo>
```

### 4. Fix Issues (score < 4)

For each Greptile comment:
1. Read the file and line referenced
2. Understand the feedback
3. Apply the fix
4. Stage changes

Commit with a descriptive message listing each fix:
```
Address Greptile review feedback (round N)

- Fix X in path/to/file.ts
- Fix Y in path/to/other.ts
- Improve Z per reviewer suggestion
```

Push and re-trigger:
```bash
git push
gh pr comment <number> --repo <owner/repo> --body "@greptileai review"
```

### 5. Track State

Maintain `review-state.json` in workspace:
```json
{
  "owner/repo#123": {
    "rounds": 2,
    "maxRounds": 5,
    "lastScore": 3,
    "sameScoreCount": 1
  }
}
```

Update after each round. Check exit conditions:
- **rounds ≥ 5** → merge anyway, notify Master
- **sameScoreCount ≥ 2** (same score 2 rounds in a row) → merge anyway, notify Master

### 6. Escalation

- **Architectural decisions** (review mentions architecture, design patterns, breaking changes) → ping Master on Telegram, don't auto-fix
- **Max rounds reached** → merge + notify Master with summary
- **Unclear feedback** → ask Master

## Command Interface

Agents should respond to:
- `pr review <url>` — start review loop on a PR
- `pr review <owner/repo#number>` — same, by reference
- `pr status` — show active review loops and their state

## References

See `references/greptile-patterns.md` for common Greptile feedback patterns and fix strategies.

## [Additional Markdown]

### references/greptile-patterns.md

# Common Greptile Feedback Patterns

## Score Patterns
Greptile includes scores in review body. Look for:
- `Score: X/5`
- `Confidence: X/5`  
- `X/5` standalone
- Sometimes embedded in sentences like "I'd rate this a 3/5"

## Common Feedback Categories

### Security (fix immediately)
- SQL injection, XSS, auth bypass
- Hardcoded secrets/credentials
- Missing input validation

### Error Handling
- Unhandled promise rejections
- Missing try/catch blocks
- Silent error swallowing

### Type Safety
- Missing TypeScript types
- `any` usage where specific types needed
- Nullable fields not checked

### Code Quality
- Dead code / unused imports
- Duplicated logic
- Magic numbers without constants
- Missing comments on complex logic

### Performance
- N+1 queries
- Missing indexes
- Unnecessary re-renders
- Large bundle imports

### Architecture (ESCALATE to Master)
- Breaking API changes
- Database schema changes
- New dependencies that affect the stack
- Pattern changes (e.g., switching from REST to GraphQL)
- Changes to auth/permission model

## Fix Strategy

1. **Group by file** — batch fixes per file to minimize commits
2. **Address high-severity first** — security > errors > types > quality
3. **Don't over-fix** — only address what Greptile flagged, don't refactor unrelated code
4. **Descriptive commits** — list each fix in the commit message
5. **One commit per round** — squash fixes into a single commit per review round


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cemoso",
  "slug": "pr-review-loop",
  "displayName": "PR Review Loop",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770991327839,
    "commit": "https://github.com/openclaw/skills/commit/ea192e5b74afe43b0e03ae50b719ad3a33030f31"
  },
  "history": []
}
```

### scripts/pr-review-loop.sh

```shell
#!/bin/bash
# pr-review-loop.sh — Fetch Greptile review, parse score, output structured JSON
# Usage: pr-review-loop.sh <owner/repo> <pr-number>
# Output: JSON with review data for the agent to process

set -euo pipefail

REPO="${1:?Usage: pr-review-loop.sh <owner/repo> <pr-number>}"
PR="${2:?Usage: pr-review-loop.sh <owner/repo> <pr-number>}"
STATE_FILE="${3:-review-state.json}"

# Initialize state file if missing
if [ ! -f "$STATE_FILE" ]; then
  echo '{}' > "$STATE_FILE"
fi

KEY="${REPO}#${PR}"

# Fetch latest Greptile review
REVIEW=$(gh api "/repos/${REPO}/pulls/${PR}/reviews" \
  --jq '[.[] | select(.user.login == "greptile-apps[bot]")] | last // empty' 2>/dev/null || echo "")

if [ -z "$REVIEW" ]; then
  echo '{"status":"no_review","message":"No Greptile review found"}'
  exit 0
fi

REVIEW_BODY=$(echo "$REVIEW" | jq -r '.body // ""')
REVIEW_STATE=$(echo "$REVIEW" | jq -r '.state // ""')

# Fetch inline comments
COMMENTS=$(gh api "/repos/${REPO}/pulls/${PR}/comments" \
  --jq '[.[] | select(.user.login == "greptile-apps[bot]") | {path: .path, line: .line, body: .body}]' 2>/dev/null || echo "[]")

COMMENT_COUNT=$(echo "$COMMENTS" | jq 'length')

# Parse score from review body (look for patterns like "Score: 4/5", "4/5", "Confidence: 3/5")
SCORE=$(echo "$REVIEW_BODY" | grep -oP '(?:Score|Confidence|Rating|Quality)?\s*:?\s*(\d)\s*/\s*5' | head -1 | grep -oP '\d(?=\s*/\s*5)' || echo "")

# Get current state
CURRENT=$(jq -r ".\"${KEY}\" // empty" "$STATE_FILE")
if [ -z "$CURRENT" ]; then
  ROUNDS=0
  LAST_SCORE=""
  SAME_COUNT=0
else
  ROUNDS=$(echo "$CURRENT" | jq -r '.rounds // 0')
  LAST_SCORE=$(echo "$CURRENT" | jq -r '.lastScore // ""')
  SAME_COUNT=$(echo "$CURRENT" | jq -r '.sameScoreCount // 0')
fi

# Update round count
ROUNDS=$((ROUNDS + 1))

# Check if score is same as last (guard against empty strings)
if [ -n "$SCORE" ] && [ -n "$LAST_SCORE" ] && [ "$SCORE" = "$LAST_SCORE" ]; then
  SAME_COUNT=$((SAME_COUNT + 1))
else
  SAME_COUNT=0
fi

# Determine action
ACTION="fix"
if [ -n "$SCORE" ] && [ "$SCORE" -ge 4 ]; then
  ACTION="merge"
elif [ "$ROUNDS" -ge 5 ]; then
  ACTION="force_merge"
elif [ "$SAME_COUNT" -ge 2 ]; then
  ACTION="force_merge"
elif [ "$COMMENT_COUNT" -eq 0 ] && [ "$REVIEW_STATE" = "APPROVED" ]; then
  ACTION="merge"
fi

# Update state (use lockfile to prevent concurrent write races)
LOCK="${STATE_FILE}.lock"
(
  flock -w 5 200 || { echo '{"error":"Could not acquire state lock"}' >&2; exit 1; }
  jq ".\"${KEY}\" = {rounds: ${ROUNDS}, maxRounds: 5, lastScore: $([ -n "$SCORE" ] && echo "$SCORE" || echo "null"), sameScoreCount: ${SAME_COUNT}}" \
    "$STATE_FILE" > "${STATE_FILE}.tmp" && mv "${STATE_FILE}.tmp" "$STATE_FILE"
) 200>"$LOCK"

# Output structured result
jq -n \
  --arg repo "$REPO" \
  --argjson pr "$PR" \
  --arg action "$ACTION" \
  --argjson score "$([ -n "$SCORE" ] && echo "$SCORE" || echo "null")" \
  --argjson rounds "$ROUNDS" \
  --argjson sameScoreCount "$SAME_COUNT" \
  --argjson commentCount "$COMMENT_COUNT" \
  --arg reviewBody "$REVIEW_BODY" \
  --argjson comments "$COMMENTS" \
  '{repo: $repo, pr: $pr, action: $action, score: $score, rounds: $rounds, sameScoreCount: $sameScoreCount, commentCount: $commentCount, reviewBody: $reviewBody, comments: $comments}'
```

