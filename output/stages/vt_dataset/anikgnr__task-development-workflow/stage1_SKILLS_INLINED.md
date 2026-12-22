---
name: task-development-workflow
description: TDD-first development workflow with structured planning, task tracking, and PR-based code review. Use when building software projects that require clarification phases, planning approval gates, Trello task management, test-driven development, Git branching policies, and PR feedback loops with reviewers.
---

# Task Workflow

A structured development workflow enforcing quality through planning, TDD, and code review.

## Workflow Overview

```
Clarify → Plan → Approve → Implement (TDD) → PR → Review → Merge → Next Task
```

## Phase 1: Clarification

Before any implementation, ask questions to clarify:
- Business requirements and goals
- UI/UX flow expectations
- Architecture decisions
- Technical constraints
- Ambiguous requirements

**Do not proceed until requirements are clear.**

## Phase 2: Planning & Approval

1. Present a detailed plan with task breakdown
2. Keep tasks small and focused
3. **Wait for explicit approval** before starting
4. No implementation without approval

## Phase 3: Task Tracking Setup

Set up Trello board (or similar) with columns:
- 📝 Backlog
- 📋 To Do
- 🔨 In Progress
- 🔍 Review
- ✅ Done

All tasks must be tracked on the board.

## Phase 4: Implementation (Per Task)

For each task:

1. **Move card** to "In Progress"
2. **Write tests first** (TDD):
   - Define expected behavior in tests
   - Run tests (should fail)
   - Implement the feature
   - Run tests (should pass)
3. **Commit** after task completion
4. Tests may be skipped **only with explicit approval**

## Phase 5: Branching & PR Policy

**Rules:**
- Never push directly to `main`
- Never change the default branch — `main` must always remain default
- Create feature branches for each task

**After task completion:**
1. Open PR from task branch → `main`
2. Include Trello task link in PR description
3. Move card to "Review"
4. Notify Reviewer with both Trello link and PR link

## Phase 6: PR Feedback Loop

When CR comments arrive:
1. Move task back to "In Progress"
2. Address all review comments
3. Push fixes
4. Notify Reviewer to re-review (include both links)

Repeat until approved.

## Phase 7: Merge Gate

- **Only pick the next task after current PR is merged**
- Move completed card to "Done"
- Then proceed to next task from "To Do"

## Flow Diagram

```
Backlog → To Do → In Progress → Review → Done
                      ↑            │
                      └─── CR ─────┘
```

## New Project Bootstrap

For new projects:
1. Create repository with initial README
2. Push to remote
3. Then begin implementation tasks

## Key Principles

- **Quality over speed** — TDD catches bugs early
- **Small tasks** — easier to review and merge
- **Clear communication** — always notify reviewers
- **No shortcuts** — follow the process every time

## [Additional Markdown]

### references/workflow-details.md

# Workflow Details

## Clarification Questions Examples

### Business Understanding
- What problem does this solve?
- Who are the target users?
- What are the success criteria?

### UI/UX Flow
- What screens/views are needed?
- What is the user journey?
- Are there mockups or wireframes?

### Architecture
- What tech stack?
- What databases/services?
- How does it integrate with existing systems?

### Technical Decisions
- Authentication method?
- API design (REST/GraphQL)?
- Deployment target?

## Task Breakdown Guidelines

**Good tasks:**
- Single responsibility
- Completable in 1-4 hours
- Has clear acceptance criteria
- Independently testable

**Bad tasks:**
- "Build the frontend" (too big)
- "Fix bugs" (too vague)
- "Refactor everything" (no clear end)

## TDD Cycle

```
Red → Green → Refactor
```

1. **Red**: Write a failing test
2. **Green**: Write minimal code to pass
3. **Refactor**: Clean up while tests pass

## PR Description Template

```markdown
## Summary
Brief description of changes

## Trello Task
[Task Name](trello-link)

## Changes
- Change 1
- Change 2

## Testing
- [ ] All tests pass
- [ ] Manual testing done

## Screenshots (if UI)
```

## Handling CR Feedback

1. Read all comments before responding
2. Address each comment explicitly
3. If disagreeing, explain reasoning
4. Push all fixes in one commit if possible
5. Re-request review when ready

## Edge Cases

### Blocked by another task?
- Note blocker in Trello card
- Move to "Backlog" or create dependency
- Pick different task

### PR has conflicts?
- Rebase on latest main
- Resolve conflicts
- Re-run tests
- Push force with lease

### Scope creep during implementation?
- Complete current task as scoped
- Create new card for additional work
- Discuss with stakeholder


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "anikgnr",
  "slug": "task-development-workflow",
  "displayName": "Task Development Workflow",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771252593753,
    "commit": "https://github.com/openclaw/skills/commit/d9bee46a7d084fd80f64ca5599aab9b7b70e1401"
  },
  "history": []
}
```

