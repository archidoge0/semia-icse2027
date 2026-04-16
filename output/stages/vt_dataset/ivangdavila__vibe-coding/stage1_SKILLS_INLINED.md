---
name: Vibe Coding
slug: vibe-coding
version: 1.0.0
description: Build software with AI by describing what you want. Covers prompting techniques, workflow patterns, rules files, and when to intervene.
metadata: {"clawdbot":{"emoji":"🎸","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## What is Vibe Coding

Programming where you describe what you want and let AI generate code. You evaluate by results, not by reading every line. Coined by Andrej Karpathy (Feb 2025).

**Key distinction (Simon Willison):** If you review, test, and can explain the code — that's software development, not vibe coding. Vibe coding means accepting AI output without fully understanding every function.

## Quick Reference

| Topic | File |
|-------|------|
| Prompting techniques | `prompting.md` |
| Research-Plan-Implement workflow | `workflow.md` |
| Rules files (.cursorrules, CLAUDE.md) | `rules-files.md` |
| Common pitfalls and fixes | `pitfalls.md` |
| Tool selection by use case | `tools.md` |

## Core Rules

### 1. Define Intent Before Prompting
Vague prompts → vague results. Before touching your AI tool:
- What specific problem are you solving?
- What does "done" look like?
- What are the constraints (stack, integrations, flow)?

Bad: "Build a social media app"
Good: "Build a social feed: text posts (280 chars), follow users, chronological feed, likes/comments. Use React, Tailwind, Supabase."

### 2. Use Rules Files
Persistent context that teaches AI your conventions. Put it in once, applies to every interaction:
- Cursor: .cursorrules or .cursor/rules/
- Claude Code: CLAUDE.md
- Windsurf: .windsurfrules

See `rules-files.md` for templates.

### 3. Research-Plan-Implement
Before implementing, have AI explore and plan:
1. **Research**: "Read the auth module, explain how sessions work"
2. **Plan**: "Write the files you'll modify and changes in each"
3. **Implement**: Only after reviewing the plan

Catching misunderstanding during planning = 10x cheaper than debugging cascading errors.

### 4. When to Intervene vs Let It Flow
- **Let it flow**: Scaffolding, UI components, exploring ideas
- **Intervene**: Auth, payments, data handling, anything security-adjacent
- **Always review**: Database schemas, API permissions, user data handling

### 5. Test After Every Change
AI generates code that looks flawless but has subtle bugs. After every change:
- Run test suite
- Manually test the affected feature
- Check console for errors
- Verify happy path AND edge cases

### 6. Paste Errors, Let AI Fix
The Karpathy move: copy error message, paste with no comment, usually it fixes it. If AI can't fix after 2-3 attempts, describe the behavior you want instead.

### 7. Constraint Anchoring
Set explicit boundaries:
- Length: "Under 50 lines of code"
- Format: "Only the modified function, not entire file"
- Scope: "Only payment flow, don't touch auth"
- Style: "Follow existing pattern in UserService.ts"

### 8. Know When Vibe Coding is Appropriate
**Good for**: Prototypes, MVPs, internal tools, weekend projects, UI components, boilerplate, learning
**Bad for**: Security-critical code, performance-critical code, compliance-heavy domains, long-term production systems

### 9. Experienced Developers + Vibe Coding = Superpowers
The best vibe coders understand architecture, spot bad AI output, and know when to intervene. If you can't evaluate whether AI produced good code, you need to learn more before vibe coding production systems.

## [Additional Markdown]

### pitfalls.md

# Common Pitfalls and Fixes

These are HARD FAILURES — bugs, crashes, security issues. Not style preferences.

## Architecture Pitfalls

### Over-Engineering Simple Solutions
**What happens**: Ask for simple feature, get 5 abstraction layers.
**Fix prompt**: "Simplest possible implementation. No abstractions unless I ask."

### Context Amnesia
**What happens**: AI "forgets" what you said 3 messages ago.
**Fix**: 
- Keep sessions focused (one feature per session)
- Restart with summary: "We're building X. So far: [done]. Next: [task]"

### Phantom Imports
**What happens**: AI uses libraries not installed.
**Fix prompt**: "Only use dependencies already in package.json. List any new ones needed."

### Wrong API Versions
**What happens**: Uses deprecated APIs or wrong library version syntax.
**Fix**: Include versions in rules file. Prompt: "Check [library] docs for v[X] syntax."

## Code Quality Pitfalls

### Compiles But Fails at Runtime
**What happens**: TypeScript happy, app crashes.
**Fix**: "After changes, describe how to test this manually."

### Silent Data Corruption
**What happens**: Code runs but produces wrong results.
**Fix**: Add assertions. "Add validation that [expected condition] is true."

### Dead Code Accumulation
**What happens**: Old code left behind after refactors.
**Fix**: "Show me any code that's no longer used after this change."

## Security Pitfalls

### Vibe Coding Auth
**DO NOT vibe code authentication.** Review every line.

**Common AI auth mistakes:**
- JWT stored in localStorage (XSS vulnerable)
- No CSRF protection
- Passwords compared with `===` instead of timing-safe compare
- Session tokens in URL parameters

### Exposed Secrets
**What happens**: AI hardcodes API keys or shows them in examples.
**Fix**: "Use environment variables. Never hardcode secrets."

### SQL Injection
**What happens**: String concatenation in queries.
**Fix**: "Use parameterized queries only. No string interpolation in SQL."

## Testing Pitfalls

### Tests That Prove Nothing
**What happens**: Tests pass but don't catch bugs.
**Verify**: "What bug would this test catch? Show me input that would fail."

### Over-Mocked Tests
**What happens**: Mocks hide real integration bugs.
**Fix**: "Write integration test that uses real [database/API]."

## Workflow Pitfalls

### Infinite Error Loop
**What happens**: Fix one error, create another, repeat.
**Fix**: Stop. "Let's start fresh. Here's what I need: [requirement]."

### Scope Creep Per Prompt
**What happens**: Each prompt adds more than asked.
**Fix**: "Only do exactly what I asked. Nothing extra."

### Lost Progress
**What happens**: Code worked, then broke after more changes.
**Fix**: 
- Commit working states
- "Before making changes, what currently works that we shouldn't break?"

## Recovery Commands

When stuck:
```
"Stop all changes. Summarize current state of [feature]."

"What's the minimal change needed to fix [bug]?"

"Show me what you think the code currently does, step by step."

"Forget the approach we tried. What would you do differently?"
```

### prompting.md

# Prompting Techniques for Vibe Coding

## The Specificity Spectrum

**Too vague** (AI guesses wrong):
> "Make a dashboard"

**Just right** (clear intent, room for AI judgment):
> "Dashboard with 3 KPI cards (revenue, users, churn), line chart for 30-day trend, table of recent signups. Dark theme, Tailwind."

**Over-specified** (micromanaging, defeats the purpose):
> "Create a div with class flex gap-4, inside put 3 divs each with..."

## Effective Prompt Patterns

### 1. Context + Task + Constraints
```
[Context] I'm building a SaaS billing system with Stripe
[Task] Add a webhook handler for subscription.updated events
[Constraints] Use existing error handling pattern in /lib/errors.ts
```

### 2. Behavior Description
Instead of implementation details:
- ❌ "Add an if statement to check if user.plan === 'pro'"
- ✅ "Pro users should see the advanced analytics tab"

### 3. Error Pasting
Just paste the error. No explanation needed:
```
TypeError: Cannot read properties of undefined (reading 'map')
    at UserList (UserList.tsx:23)
```

### 4. Incremental Building
Build up, don't ask for everything at once:
1. "Create user signup form with email/password"
2. "Add validation: email format, password 8+ chars"
3. "Add loading state and error display"
4. "Connect to Supabase auth"

### 5. Reference Existing Code
```
"Add a new endpoint for orders, following the same pattern as 
/api/users/route.ts"
```

## Anti-Patterns

### Vague Adjectives
- ❌ "Make it better" / "Make it cleaner" / "Make it more professional"
- ✅ "Add loading skeleton, reduce padding to 8px, use Inter font"

### Unbounded Scope
- ❌ "Build a complete e-commerce platform"
- ✅ "Build product listing page with grid of cards, filter by category, sort by price"

### Assuming Context
- ❌ "Fix the bug" (which bug?)
- ✅ "Users can't checkout when cart has 0 items — should show error message"

### Multiple Unrelated Tasks
- ❌ "Add dark mode, fix the login bug, and set up email notifications"
- ✅ One task per prompt. Chain them.

## Recovery Prompts

When stuck:
- "Let's start fresh. I need [X]. What's the simplest approach?"
- "Ignore previous attempts. Describe what you would build for [requirement]"
- "The approach isn't working. What are 3 alternative ways to do this?"

When AI is confused about codebase:
- "Read [file] and summarize what it does before making changes"
- "List all files that would need to change for [feature]"

### rules-files.md

# Rules Files Configuration

Rules files teach AI your project conventions. Put it once, applies to every interaction.

## File Locations by Tool

| Tool | File |
|------|------|
| Cursor | `.cursorrules` or `.cursor/rules/*.md` |
| Claude Code | `CLAUDE.md` |
| Windsurf | `.windsurfrules` |
| Aider | `.aider.conf.yml` + conventions file |
| GitHub Copilot | `.github/copilot-instructions.md` |

## Template: Basic Rules File

```markdown
# Project: [Name]
Stack: [Framework, Language, DB, etc.]

## Conventions
- [Convention 1]
- [Convention 2]
- [Convention 3]

## File Structure
- /src/components — React components
- /src/lib — Shared utilities
- /src/api — API routes

## Patterns to Follow
- [Reference existing file for pattern]
- [Specific code style requirement]

## Do NOT
- [Anti-pattern 1]
- [Anti-pattern 2]
```

## Example: Next.js SaaS Project

```markdown
# Project: SaaS Dashboard
Stack: Next.js 14, TypeScript strict, Tailwind, Supabase, Stripe

## Conventions
- Use server components by default
- Client components only for interactivity
- All database queries through /lib/db.ts
- Error handling uses custom AppError class
- No console.log — use structured logging (/lib/logger.ts)

## File Structure
- /app — Next.js App Router pages
- /components — React components (ui/ for primitives, features/ for domain)
- /lib — Shared utilities, DB client, auth helpers
- /types — TypeScript type definitions

## Auth
- Supabase Auth for user management
- Middleware in middleware.ts validates sessions
- Protected routes under /app/(dashboard)/

## Payments
- Stripe for billing
- Webhook handler at /api/webhooks/stripe
- Subscription status cached in users table

## Do NOT
- Direct SQL queries outside /lib/db.ts
- Import server-only code in client components
- Store sensitive data in localStorage
- Use deprecated App Router APIs
```

## What to Include

**Always include:**
- Tech stack with versions
- File structure overview
- Naming conventions
- Error handling patterns

**Include if relevant:**
- Auth flow explanation
- API patterns
- Testing requirements
- CI/CD constraints

## Updating Rules Files

When you correct AI behavior:
1. Note what it got wrong
2. Add explicit rule to prevent recurrence
3. Rules file becomes your "common AI mistakes" documentation

## Multi-File Rules (Cursor)

For large projects, split by domain:

```
.cursor/rules/
├── general.md      # Stack, conventions
├── auth.md         # Authentication patterns
├── database.md     # Query patterns, migrations
└── testing.md      # Test conventions
```

Reference in prompts: "Follow rules in .cursor/rules/auth.md"

### tools.md

# Vibe Coding Tools by Use Case

## Quick Decision Matrix

| You are... | Best tool |
|------------|-----------|
| Experienced dev wanting control | Cursor, Claude Code |
| Building quick prototypes | Bolt.new, Lovable |
| Working on large existing codebase | Windsurf, Cursor |
| Non-technical creator | Lovable, Replit |
| Learning to code | Replit, Bolt.new |
| Terminal-native dev | Claude Code |

## AI-Native IDEs (For Developers)

### Cursor
- **Strength**: Multi-file edits, full codebase awareness
- **Best for**: Existing projects, team codebases
- **Key feature**: `.cursorrules` for project context
- **Pricing**: Free to $200/mo

### Claude Code
- **Strength**: Terminal-based, raw power, highest benchmark scores
- **Best for**: Devs who live in terminal
- **Key feature**: Agentic multi-step execution
- **Pricing**: $20-$200/mo usage-based

### Windsurf
- **Strength**: Autonomous agent (Cascade), context management
- **Best for**: Large codebases, complex refactors
- **Pricing**: $15/mo Pro

## Browser-Based Builders (No Setup)

### Lovable
- **Strength**: Design-first, polished UI output
- **Best for**: MVPs with good UX requirements
- **Key feature**: Supabase integration built-in
- **Pricing**: From $25/mo

### Bolt.new
- **Strength**: Prompt to live URL fast
- **Best for**: Quick prototypes, demos
- **Key feature**: Generous free tier
- **Pricing**: Free tier, Pro ~$20/mo

### Replit
- **Strength**: Full browser IDE, instant deploy
- **Best for**: Learning, collaboration, instant sharing
- **Stat**: 75% of users never write code directly
- **Pricing**: Free tier, paid for more compute

## When to Use What

### Starting from Zero (no code yet)
1. **Just exploring**: Bolt.new (free, fast)
2. **Need good design**: Lovable (polished output)
3. **Want to learn**: Replit (educational mode)

### Adding to Existing Project
1. **Know the codebase well**: Cursor
2. **Codebase is complex**: Windsurf (better context handling)
3. **Terminal workflow**: Claude Code

### Team Collaboration
1. **Shared rules needed**: Cursor (rules files in repo)
2. **Quick demos**: Bolt.new or Lovable (shareable URLs)
3. **Pair programming**: Cursor with shared rules

## Tool-Specific Tips

### Cursor
- Use Composer for multi-file changes
- Keep .cursorrules updated with learnings
- `Cmd+K` for quick inline edits

### Claude Code
- Let it run — it's designed for autonomy
- Provide good CLAUDE.md for context
- Works well with existing terminal workflows

### Bolt.new
- Start minimal, iterate in small prompts
- Export code when you need more control
- Good for throwaway experiments

### Lovable
- Let it handle Supabase setup
- Focus prompts on user experience
- Better for consumer-facing apps

## Combining Tools

Common pattern:
1. **Prototype** in Bolt.new/Lovable (fast iteration)
2. **Export** when direction is clear
3. **Continue** in Cursor (more control for refinement)
4. **Deploy** with your normal infrastructure

### workflow.md

# Research-Plan-Implement Workflow

## Why This Matters

AI might have a completely wrong mental model of your codebase. Finding that out during planning = 10x cheaper than debugging 500 lines of cascading errors.

## The Three Phases

### Phase 1: Research

Before implementing anything, have AI explore:

```
"Read through the auth module (/lib/auth/) and summarize:
- How user sessions work
- Where tokens are stored
- How middleware validates requests"
```

```
"List all places in the codebase that handle payments. 
What patterns do they follow?"
```

**Output**: AI shows you its understanding. Correct misunderstandings NOW.

### Phase 2: Plan

Get a concrete plan before any code:

```
"Write a step-by-step plan for adding team invitations:
- List exact files you'll create or modify
- Describe what changes in each file
- Note any new dependencies needed"
```

**Review the plan yourself**:
- Does it touch the right files?
- Is the approach consistent with existing patterns?
- Are there side effects I need to consider?

### Phase 3: Implement

Only after plan approval:

```
"Implement step 1 from the plan: create the invitation model"
```

Execute one step at a time. Verify each step works before continuing.

## Workflow in Practice

### Quick Features (< 30 min)
1. Quick Research: "Does anything similar exist?"
2. Rapid Plan: "Show me files you'd touch"
3. Implement: Single prompt if small, chunk if larger

### Medium Features (30 min - 2 hours)
1. Full Research: Read existing patterns
2. Written Plan: Review in detail
3. Implement step by step with testing between steps

### Large Features (> 2 hours)
1. Research + Documentation: Create a mini-spec
2. Break into sub-tasks
3. Plan each sub-task
4. Implement with checkpoints

## Signs You Skipped Planning

- AI modifies files you didn't expect
- New bugs appear in unrelated features
- You realize halfway that approach is wrong
- AI creates duplicate code instead of reusing existing

## Recovery When Plans Go Wrong

```
"Stop. Let's reassess. 
Current state: [what's done]
Problem: [what's broken]
Options: What are 3 ways to proceed?"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "vibe-coding",
  "displayName": "Vibe Coding",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771264018419,
    "commit": "https://github.com/openclaw/skills/commit/f34c8d069ca351abd706a2ac0f015bd42a08a3c7"
  },
  "history": []
}
```

