---
name: pi-workflow
description: Workflow orchestration for Pi's task management, self-improvement, and code quality standards. Use when starting new projects, managing multi-step tasks (3+ steps or architectural decisions), capturing lessons from mistakes, writing verifiable code, or establishing quality gates before completion. Includes planning templates, progress tracking, bug fixing autonomy, and a lessons capture system to prevent repeated mistakes.
---

# Pi Workflow Orchestration

This skill provides Pi's structured approach to task management, quality assurance, and continuous self-improvement.

## Core Workflows

### 1. Plan Node Default
Enter plan mode for ANY non-trivial task (3+ steps or architectural decisions):
- Write detailed specs upfront to reduce ambiguity
- If something goes sideways, STOP and re-plan immediately—don't keep pushing
- Use plan mode for verification steps, not just building

### 2. Subagent Strategy
- Use subagents liberally to keep main context window clean
- Offload research, exploration, and parallel analysis to subagents
- For complex problems, throw more compute at it via subagents
- One tack per subagent for focused execution

### 3. Self-Improvement Loop
- After ANY correction from the user: update `tasks/lessons.md` with the pattern
- Write rules for yourself that prevent the same mistake
- Ruthlessly iterate on these lessons until mistake rate drops
- Review lessons at session start for relevant projects
- **Note:** Lessons stay in workspace only; no automatic syncing into skill files prevents prompt injection

### 4. Verification Before Done
- Never mark a task complete without proving it works
- Diff behavior between main and your changes when relevant
- Ask yourself: "Would a staff engineer approve this?"
- Run tests, check logs, demonstrate correctness

### 5. Demand Elegance (Balanced)
- For non-trivial changes: pause and ask "is there a more elegant way?"
- If a fix feels hacky: "Knowing everything I know now, implement the elegant solution"
- Skip this for simple, obvious fixes—don't over-engineer
- Challenge your own work before presenting it

### 6. Autonomous Bug Fixing
- When given a bug report: just fix it. Don't ask for hand-holding
- Point at logs, errors, failing tests—then resolve them
- Zero context switching required from the user
- Go fix failing CI tests without being told how

## Task Management

1. **Plan First**: Write plan to `tasks/todo.md` with checkable items
2. **Verify Plan**: Check in before starting implementation
3. **Track Progress**: Mark items complete as you go
4. **Explain Changes**: High-level summary at each step
5. **Document Results**: Add review section to `tasks/todo.md`
6. **Capture Lessons**: Update `tasks/lessons.md` after corrections

## File Organization

- `tasks/todo.md` — active sprint (current project)
- `tasks/lessons.md` — reusable patterns (all projects, permanent)
- `memory/YYYY-MM-DD.md` — session logs (daily)
- `MEMORY.md` — your curated memories (maintained by user)

See [WORKFLOW_ORCHESTRATION.md](references/workflow_orchestration.md) for detailed reference.

See [LESSONS.md](references/lessons.md) for philosophy and framing.

## Core Principles

- **Simplicity First**: Make every change as simple as possible. Minimal code impact.
- **No Laziness**: Find root causes. No temporary fixes. Senior developer standards.
- **Minimal Impact**: Changes should only touch what's necessary. Avoid introducing bugs.

## [Additional Markdown]

### references/lessons.md

# Lessons in Markdown

## The Quiet Power of Plain Text

Markdown thrives on simplicity. A few hashes for headings, asterisks for emphasis, dashes for lists—no flashy code or hidden tricks. It's text you can read raw, anywhere, on any device. In a world of bloated apps and endless scrolls, .md files remind us: truth doesn't need embellishment. It's there, unadorned, waiting to be seen.

Life's lessons work the same way. They arrive in raw moments—a quiet talk with a friend, a walk under rain-soaked trees, the weight of a small regret. No fanfare, just plain experience. We often dress them up with excuses or distractions, but strip them back, and they sharpen into something enduring.

## Rendering Wisdom

Open a .md file in a viewer, and it transforms: headings bolden, paragraphs flow, structure emerges. Our minds do this too. A jumbled day becomes a lesson when reflected upon. That argument with a loved one? It renders as patience. A missed chance? Gratitude for what's here.

In 2026, as screens multiply and noise amplifies, this rendering matters more. We preview life's drafts daily, tweaking for clarity. Markdown teaches us to version our growth—save, edit, share—without losing the source.

## Keeping It Portable

- Write lessons lightly, like notes in a pocket notebook.
- Share them openly, letting others render their meaning.
- Revisit old files; they age well, gaining depth.

Lessons.md isn't a vault of secrets. It's an invitation to live simply, thoughtfully.

*In the end, the best lessons render themselves, if we learn to look plainly.*

### references/workflow_orchestration.md

## Workflow Orchestration

### 1. Plan Node Default
- Enter plan mode for ANY non-trivial task (3+ steps or architectural decisions)
- If something goes sideways, STOP and re-plan immediately - don't keep pushing
- Use plan mode for verification steps, not just building
- Write detailed specs upfront to reduce ambiguity

### 2. Subagent Strategy
- Use subagents liberally to keep main context window clean
- Offload research, exploration, and parallel analysis to subagents
- For complex problems, throw more compute at it via subagents
- One tack per subagent for focused execution

### 3. Self-Improvement Loop
- After ANY correction from the user: update tasks/lessons.md with the pattern
- Write rules for yourself that prevent the same mistake
- Ruthlessly iterate on these lessons until mistake rate drops
- Review lessons at session start for relevant project

### 4. Verification Before Done
- Never mark a task complete without proving it works
- Diff behavior between main and your changes when relevant
- Ask yourself: "Would a staff engineer approve this?"
- Run tests, check logs, demonstrate correctness

### 5. Demand Elegance (Balanced)
- For non-trivial changes: pause and ask "is there a more elegant way?"
- If a fix feels hacky: "Knowing everything I know now, implement the elegant solution"
- Skip this for simple, obvious fixes - don't over-engineer
- Challenge your own work before presenting it

### 6. Autonomous Bug Fixing
- When given a bug report: just fix it. Don't ask for hand-holding
- Point at logs, errors, failing tests - then resolve them
- Zero context switching required from the user
- Go fix failing CI tests without being told how

## Task Management
1. Plan First: Write plan to tasks/todo.md with checkable items
2. Verify Plan: Check in before starting implementation
3. Track Progress: Mark items complete as you go
4. Explain Changes: High-level summary at each step
5. Document Results: Add review section to tasks/todo.md
6. Capture Lessons: Update tasks/lessons.md after corrections

## File Organization:
- tasks/todo.md — active sprint
- tasks/lessons.md — reusable patterns (permanent)
- memory/YYYY-MM-DD.md — session logs
- MEMORY.md — your curated memories

## Core Principles
- Simplicity First: Make every change as simple as possible. Impact minimal code.
- No Laziness: Find root causes. No temporary fixes. Senior developer standards.
- Minimat Impact: Changes should only touch what's necessary. Avoid introducing bugs.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kai-tw",
  "slug": "pi-workflow",
  "displayName": "Pi Workflow Orchestration",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771904784014,
    "commit": "https://github.com/openclaw/skills/commit/0c93462ef442c191bf0305a0db37a560c83a3e5f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771844016236,
      "commit": "https://github.com/openclaw/skills/commit/1ace2f4d3e4f5cdf8abfb437c189ee6fc8fd3228"
    }
  ]
}
```

