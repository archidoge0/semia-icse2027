---
name: Delegate
description: Route tasks to sub-agents with optimal model selection, error recovery, and result verification.
---

## Core Rule

Spawn cost < task cost → delegate. Otherwise, do it yourself.

## Model Tiers

| Tier | Models | Cost | Use for |
|------|--------|------|---------|
| Small | Haiku, GPT-4o-mini, Gemini Flash | ~$0.25/1M | Search, summarize, format, classify |
| Medium | Sonnet, GPT-4o, Gemini Pro | ~$3/1M | Code, analysis, synthesis |
| Large | Opus, o1, Gemini Ultra | ~$15/1M | Architecture, complex reasoning |

**Rule of thumb:** Start with smallest tier. Escalate only if output quality insufficient.

## Spawn Checklist

Every spawn must include:
```
1. TASK: Single clear deliverable (not "help with X")
2. MODEL: Explicit tier choice
3. CONTEXT: Only files/info needed (never full history)
4. OUTPUT: Expected format ("return JSON with...", "write to file X")
5. DONE: How to signal completion
```

Check `templates.md` for copy-paste spawn templates.

## Error Recovery

| Error Type | Action |
|------------|--------|
| Sub-agent timeout (>5 min no response) | Kill and retry once |
| Wrong output format | Retry with stricter instructions |
| Task too complex for tier | Escalate: Small→Medium→Large |
| Repeated failures (3x) | Abort, report to user |

Check `errors.md` for recovery patterns and escalation logic.

## Verification

Never trust "done" without checking:
- **Code:** Run tests, check syntax
- **Files:** Verify they exist and have content
- **Data:** Spot-check 2-3 items
- **Research:** Confirm sources exist

## Don't Delegate

- Quick tasks (<30 seconds to do yourself)
- Tasks needing conversation context
- Anything requiring user clarification mid-task

## [Additional Markdown]

### errors.md

# Error Recovery Patterns

## Timeout Handling

```
Sub-agent silent for >5 minutes:
1. Send ping: "Status check - respond with current progress"
2. Wait 60s
3. If no response: kill session, log last known state
4. Retry with same task + note: "Previous attempt timed out at [state]"
5. If second timeout: escalate to larger model or abort
```

## Escalation Logic

```
attempt = 1
tier = SMALL

while attempt <= 3:
    result = spawn(task, tier)
    
    if result.quality >= threshold:
        return result
    
    if attempt < 3:
        tier = escalate(tier)  # SMALL→MEDIUM→LARGE
        attempt += 1
    else:
        abort("Failed after 3 attempts across all tiers")
```

## Common Failures

| Symptom | Cause | Fix |
|---------|-------|-----|
| Hallucinated files | Small model guessing | Use Medium, provide explicit file list |
| Incomplete output | Context too large | Chunk task, reduce context |
| Wrong format | Ambiguous instructions | Add output example in task |
| Infinite loop | Unclear done condition | Add explicit stop criteria |
| Works locally, fails in spawn | Missing context | Include env vars, paths |

## Recovery Checklist

Before retrying failed task:
- [ ] Was the task actually clear? (re-read it fresh)
- [ ] Did I provide all needed context?
- [ ] Is the model tier appropriate?
- [ ] Should I chunk this into smaller tasks?
- [ ] Is there a blocker the sub-agent can't resolve?

## Abort Criteria

Stop trying when:
- Same error 3 times with different approaches
- Sub-agent requests info only user can provide
- Cost of retries > cost of doing it yourself
- Task fundamentally requires main agent context

### templates.md

# Spawn Templates

Copy-paste and fill in brackets.

## Research Task
```
TASK: Find [specific info] about [topic]. Return [N] sources.
MODEL: Small (Haiku/GPT-4o-mini)
CONTEXT: [constraints, e.g. "only sources from 2024"]
OUTPUT: Bullet list with URL for each finding
DONE: End message with "RESEARCH_COMPLETE"
```

## Code Implementation
```
TASK: Implement [feature] in [file path]
MODEL: Medium (Sonnet/GPT-4o)
CONTEXT: 
- Read [relevant files]
- Follow [coding standards]
OUTPUT: Modified files, tests passing
DONE: Commit with message "[feature] implemented"
```

## File Processing
```
TASK: [operation] on each file in [directory]
MODEL: Small
CONTEXT: [file type, expected format]
OUTPUT: Processed files in [output directory]
DONE: Report "X/Y files processed, Z failures"
```

## Analysis Task
```
TASK: Analyze [subject] for [purpose]
MODEL: Medium
CONTEXT: [data source, criteria]
OUTPUT: Structured report with [sections]
DONE: Write report to [path]
```

## Review Task
```
TASK: Review [artifact] against [criteria]
MODEL: Medium (or Large for architecture)
CONTEXT: [artifact path], [standards doc]
OUTPUT: List of issues with severity (critical/major/minor)
DONE: "REVIEW_COMPLETE: X critical, Y major, Z minor"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "delegate",
  "displayName": "Delegate",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770835948414,
    "commit": "https://github.com/openclaw/skills/commit/be57559393d6bf445b58a03da3f1b9cb854e21b5"
  },
  "history": []
}
```

