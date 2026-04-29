---
name: ralph-mode
description: Autonomous development loops with iteration, backpressure gates, and completion criteria. Use for sustained coding sessions that require multiple iterations, test validation, and structured progress tracking. Supports Next.js, Python, FastAPI, and GPU workloads with Ralph Wiggum methodology adapted for OpenClaw.
---

# Ralph Mode - Autonomous Development Loops

Ralph Mode implements the Ralph Wiggum technique adapted for OpenClaw: autonomous task completion through continuous iteration with backpressure gates, completion criteria, and structured planning.

## When to Use

Use Ralph Mode when:
- Building features that require multiple iterations and refinement
- Working on complex projects with acceptance criteria to validate
- Need automated testing, linting, or typecheck gates
- Want to track progress across many iterations systematically
- Prefer autonomous loops over manual turn-by-turn guidance

## Core Principles

### Three-Phase Workflow

**Phase 1: Requirements Definition**
- Document specs in `specs/` (one file per topic of concern)
- Define acceptance criteria (observable, verifiable outcomes)
- Create implementation plan with prioritized tasks

**Phase 2: Planning**
- Gap analysis: compare specs against existing code
- Generate `IMPLEMENTATION_PLAN.md` with prioritized tasks
- No implementation during this phase

**Phase 3: Building (Iterative)**
- Pick one task from plan per iteration
- Implement, validate, update plan, commit
- Continue until all tasks complete or criteria met

### Backpressure Gates

Reject incomplete work automatically through validation:

**Programmatic Gates (Always use these):**
- Tests: `[test command]` - Must pass before committing
- Typecheck: `[typecheck command]` - Catch type errors early
- Lint: `[lint command]` - Enforce code quality
- Build: `[build command]` - Verify integration

**Subjective Gates (Use for UX, design, quality):**
- LLM-as-judge reviews for tone, aesthetics, usability
- Binary pass/fail - converges through iteration
- Only add after programmatic gates work reliably

### Context Efficiency

- One task per iteration = fresh context each time
- Spawn sub-agents for exploration, not main context
- Lean prompts = smart zone (~40-60% utilization)
- Plans are disposable - regenerate cheap vs. salvage

## File Structure

Create this structure for each Ralph Mode project:

```
project-root/
├── IMPLEMENTATION_PLAN.md     # Shared state, updated each iteration
├── AGENTS.md                  # Build/test/lint commands (~60 lines)
├── specs/                     # Requirements (one file per topic)
│   ├── topic-a.md
│   └── topic-b.md
├── src/                        # Application code
└── src/lib/                    # Shared utilities
```

### IMPLEMENTATION_PLAN.md

Priority task list - single source of truth. Format:

```markdown
# Implementation Plan

## In Progress
- [ ] Task name (iteration N)
  - Notes: discoveries, bugs, blockers

## Completed
- [x] Task name (iteration N)

## Backlog
- [ ] Future task
```

### Topic Scope Test

Can you describe the topic in one sentence without "and"?
- ✅ "User authentication with JWT and session management"
- ❌ "Auth, profiles, and billing" → 3 topics

### AGENTS.md - Operational Guide

Succinct guide for running the project. Keep under 60 lines:

```markdown
# Project Operations

## Build Commands
npm run dev      # Development server
npm run build     # Production build

## Validation
npm run test      # All tests
npm run lint      # ESLint
npm run typecheck  # TypeScript
npm run e2e       # E2E tests

## Operational Notes
- Tests must pass before committing
- Typecheck failures block commits
- Use existing utilities from src/lib over ad-hoc copies
```

## Hats (Personas)

Specialized roles for different tasks:

**Hat: Architect** (`@architect`)
- High-level design, data modeling, API contracts
- Focus: patterns, scalability, maintainability

**Hat: Implementer** (`@implementer`)
- Write code, implement features, fix bugs
- Focus: correctness, performance, test coverage

**Hat: Tester** (`@tester`)
- Test authoring, validation, edge cases
- Focus: coverage, reliability, reproducibility

**Hat: Reviewer** (`@reviewer`)
- Code reviews, PR feedback, quality assessment
- Focus: style, readability, adherence to specs

**Usage:**
```
"Spawn a sub-agent with @architect hat to design the data model"
```

## Loop Mechanics

### Outer Loop (You coordinate)

Your job as main agent: engineer setup, observe, course-correct.

1. **Don't allocate work to main context** - Spawn sub-agents
2. **Let Ralph Ralph** - LLM will self-identify, self-correct
3. **Use protection** - Sandbox is your security boundary
4. **Plan is disposable** - Regenerate when wrong/stale
5. **Move outside the loop** - Sit and watch, don't micromanage

### Inner Loop (Sub-agent executes)

Each sub-agent iteration:
1. **Study** - Read plan, specs, relevant code
2. **Select** - Pick most important uncompleted task
3. **Implement** - Write code, one task only
4. **Validate** - Run tests, lint, typecheck (backpressure)
5. **Update** - Mark task done, note discoveries, commit
6. **Exit** - Next iteration starts fresh

### Stopping Conditions

Loop ends when:
- ✅ All IMPLEMENTATION_PLAN.md tasks completed
- ✅ All acceptance criteria met
- ✅ Tests passing, no blocking issues
- ⚠️ Max iterations reached (configure limit)
- 🛑 Manual stop (Ctrl+C)

## Completion Criteria

Define success upfront - avoid "seems done" ambiguity.

### Programmatic (Measurable)
- All tests pass: `[test_command]` returns 0
- Typecheck passes: No TypeScript errors
- Build succeeds: Production bundle created
- Coverage threshold: e.g., 80%+

### Subjective (LLM-as-Judge)
For quality criteria that resist automation:

```markdown
## Completion Check - UX Quality
Criteria: Navigation is intuitive, primary actions are discoverable
Test: User can complete core flow without confusion

## Completion Check - Design Quality
Criteria: Visual hierarchy is clear, brand consistency maintained
Test: Layout follows established patterns
```

Run LLM-as-judge sub-agent for binary pass/fail.

## Technology-Specific Patterns

### Next.js Full Stack

```
specs/
├── authentication.md
├── database.md
└── api-routes.md

src/
├── app/                    # App Router
├── components/              # React components
├── lib/                    # Utilities (db, auth, helpers)
└── types/                   # TypeScript types

AGENTS.md:
  Build: npm run dev
  Test: npm run test
  Typecheck: npx tsc --noEmit
  Lint: npm run lint
```

### Python (Scripts/Notebooks/FastAPI)

```
specs/
├── data-pipeline.md
├── model-training.md
└── api-endpoints.md

src/
├── pipeline.py
├── models/
├── api/
└── tests/

AGENTS.md:
  Build: python -m src.main
  Test: pytest
  Typecheck: mypy src/
  Lint: ruff check src/
```

### GPU Workloads

```
specs/
├── model-architecture.md
├── training-data.md
└── inference-pipeline.md

src/
├── models/
├── training/
├── inference/
└── utils/

AGENTS.md:
  Train: python train.py
  Test: pytest tests/
  Lint: ruff check src/
  GPU Check: nvidia-smi
```

## Quick Start Command

Start a Ralph Mode session:

```
"Start Ralph Mode for my project at ~/projects/my-app. I want to implement user authentication with JWT.
```

I will:
1. Create IMPLEMENTATION_PLAN.md with prioritized tasks
2. Spawn sub-agents for iterative implementation
3. Apply backpressure gates (test, lint, typecheck)
4. Track progress and announce completion

## Operational Learnings

When Ralph patterns emerge, update AGENTS.md:

```markdown
## Discovered Patterns

- When adding API routes, also add to OpenAPI spec
- Use existing db utilities from src/lib/db over direct calls
- Test files must be co-located with implementation
```

## Escape Hatches

When trajectory goes wrong:
- **Ctrl+C** - Stop loop immediately
- **Regenerate plan** - "Discard IMPLEMENTATION_PLAN.md and re-plan"
- **Reset** - "Git reset to last known good state"
- **Scope down** - Create smaller scoped plan for specific work

## Advanced: LLM-as-Judge Fixture

For subjective criteria (tone, aesthetics, UX):

Create `src/lib/llm-review.ts`:

```typescript
interface ReviewResult {
  pass: boolean;
  feedback?: string;
}

async function createReview(config: {
  criteria: string;
  artifact: string; // text or screenshot path
}): Promise<ReviewResult>;
```

Sub-agents discover and use this pattern for binary pass/fail checks.

## Critical Operational Requirements

Based on empirical usage, enforce these practices to avoid silent failures:

### 1. Mandatory Progress Logging

**Ralph MUST write to PROGRESS.md after EVERY iteration.** This is non-negotiable.

Create `PROGRESS.md` in project root at start:

```markdown
# Ralph: [Task Name]

## Iteration [N] - [Timestamp]

### Status
- [ ] In Progress | [ ] Blocked | [ ] Complete

### What Was Done
- [Item 1]
- [Item 2]

### Blockers
- None | [Description]

### Next Step
[Specific next task from IMPLEMENTATION_PLAN.md]

### Files Changed
- `path/to/file.ts` - [brief description]
```

**Why:** External observers (parent agents, crons, humans) can tail one file instead of scanning directories or inferring state from session logs.

### 2. Session Isolation & Cleanup

Before spawning a new Ralph session:
- Check for existing Ralph sub-agents via `sessions_list`
- Kill or verify completion of previous sessions
- Do NOT spawn overlapping Ralph sessions on same codebase

**Anti-pattern:** Spawning Ralph v2 while v1 is still running = file conflicts, race conditions, lost work.

### 3. Explicit Path Verification

Never assume directory structure. At start of each iteration:

```typescript
// Verify current working directory
const cwd = process.cwd();
console.log(`Working in: ${cwd}`);

// Verify expected paths exist
if (!fs.existsSync('./src/app')) {
  console.error('Expected ./src/app, found:', fs.readdirSync('.'));
  // Adapt or fail explicitly
}
```

**Why:** Ralph may be spawned from different contexts with different working directories.

### 4. Completion Signal Protocol

When done, Ralph MUST:

1. Write final `PROGRESS.md` with "## Status: COMPLETE"
2. List all created/modified files
3. Exit cleanly (no hanging processes)

Example completion PROGRESS.md:

```markdown
# Ralph: Influencer Detail Page

## Status: COMPLETE ✅

**Finished:** [ISO timestamp]

### Final Verification
- [x] TypeScript: Pass
- [x] Tests: Pass  
- [x] Build: Pass

### Files Created
- `src/app/feature/page.tsx`
- `src/app/api/feature/route.ts`

### Testing Instructions
1. Run: `npm run dev`
2. Visit: `http://localhost:3000/feature`
3. Verify: [specific checks]
```

### 5. Error Handling Requirements

If Ralph encounters unrecoverable errors:

1. Log to PROGRESS.md with "## Status: BLOCKED"
2. Describe blocker in detail
3. List attempted solutions
4. Exit cleanly (don't hang)

**Do not silently fail.** A Ralph that stops iterating with no progress log is indistinguishable from one still working.

### 6. Iteration Time Limits

Set explicit iteration timeouts:

```markdown
## Operational Parameters
- Max iteration time: 10 minutes
- Total session timeout: 60 minutes
- If iteration exceeds limit: Log blocker, exit
```

**Why:** Prevents infinite loops on stuck tasks, allows parent agent to intervene.

## Memory Updates

After each Ralph Mode session, document:

```markdown
## [Date] Ralph Mode Session

**Project:** [project-name]
**Duration:** [iterations]
**Outcome:** success / partial / blocked
**Learnings:**
- What worked well
- What needs adjustment
- Patterns to add to AGENTS.md
```

## Appendix: Hall of Failures

Common anti-patterns observed:

| Anti-Pattern | Consequence | Prevention |
|--------------|-------------|------------|
| No progress logging | Parent agent cannot determine status | Mandatory PROGRESS.md |
| Silent failure | Work lost, time wasted | Explicit error logging |
| Overlapping sessions | File conflicts, corrupt state | Check/cleanup before spawn |
| Path assumptions | Wrong directory, wrong files | Explicit verification |
| No completion signal | Parent waits indefinitely | Clear COMPLETE status |
| Infinite iteration | Resource waste, no progress | Time limits + blockers |
| Complex initial prompts | Sub-agent never starts (empty session logs) | SIMPLIFY instructions |

## NEW: Session Initialization Best Practices (2025-02-07)

### Problem: Sub-agents spawn but don't execute
**Evidence:** Empty session logs (2 bytes), no tool calls, 0 tokens used

### Root Causes
1. **Instructions too complex** - Overwhelms isolated session initialization
2. **No clear execution trigger** - Agent doesn't know to start
3. **Branching logic** - "If X do Y, if Z do W" confuses task selection
4. **Multiple files mentioned** - Can't decide which to start with

### Fix: SIMPLIFIED Ralph Task Template

```markdown
## Task: [ONE specific thing]

**File:** exact/path/to/file.ts
**What:** Exact description of change
**Validate:** Exact command to run
**Then:** Update PROGRESS.md and exit

## Rules
1. Do NOT look at other files
2. Do NOT "check first"
3. Make the change, validate, exit
```

### BEFORE (Bad - causes stalls):
```
Fix all TypeScript errors across these files:
- lib/db.ts has 2 errors
- lib/proposal-service.ts has 5 errors
- route.ts has errors
Check which ones to fix first, then...
```

### AFTER (Good - executes):
```
Fix lib/db.ts line 27:
Change: PoolClient to pg.PoolClient
Validate: npm run typecheck
Exit immediately after
```

### CRITICAL: Single File Rule
Each Ralph iteration gets ONE file. Not "all errors", not "check then decide". ONE file, ONE change, validate, exit.

### CRITICAL: Update PROGRESS.md
**MANDATORY:** After EVERY iteration, update PROGRESS.md with:
```markdown
## Iteration [N] - [Timestamp]

### Status: Complete ✅ | Blocked ⛔ | Failed ❌

### What Was Done
- [Specific changes made]

### Validation
- [Test/lint/typecheck results]

### Next Step
- [What should happen next]
```

**Why this matters:** Cron job reads PROGRESS.md for status updates. If not updated, status appears stale/repetitive.

### Debugging Ralph Stalls
If Ralph stalls:
1. Check session logs (should show tool calls within 60s)
2. If empty after spawn → instructions too complex
3. Reduce: ONE file, ONE line number, ONE change
4. Shorter timeout forces smaller tasks (300s not 600s)

### Fixing Stale Status Reports
If cron reports same status repeatedly:
1. Check PROGRESS.md was updated by sub-agent
2. If not updated → sub-agent skipped documentation step
3. Update skill: Add "MANDATORY PROGRESS.md update" to prompt
4. Manual fix: Update PROGRESS.md to reflect actual state

## Summary
Ralph works when: Single file focus + explicit change + validate + exit
Ralph stalls when: Complex decisions + multiple files + conditional logic

## [Additional Markdown]

### references/backpressure.md

# Backpressure Gates Reference

Backpressure gates are the mechanism that rejects incomplete or invalid work automatically, forcing the agent to iterate until quality standards are met.

## Core Concept

Instead of telling the agent "how to do it," engineer conditions where good outcomes emerge naturally through iteration.

## Types of Backpressure

### 1. Programmatic Gates (Deterministic)

These are hard gates that must pass before work is considered complete:

**Tests**
- All unit tests pass: `npm run test` / `pytest`
- Integration tests pass: `npm run test:e2e` / `pytest tests/integration`
- Coverage thresholds met: e.g., 80%+

**Typecheck**
- TypeScript: `npx tsc --noEmit`
- Python: `mypy src/`
- No type errors allowed

**Lint**
- ESLint: `npm run lint` / `eslint src/`
- Ruff: `ruff check src/`
- Style enforcement

**Build**
- Bundle compiles: `npm run build`
- Production artifact created
- No build errors

### 2. Subjective Gates (LLM-as-Judge)

For criteria that resist automation, use LLM reviews with binary pass/fail:

**UX Quality**
- Navigation is intuitive and discoverable
- Primary actions are obvious
- Error messages are helpful

**Design Quality**
- Visual hierarchy is clear
- Brand consistency maintained
- Layout follows patterns

**Content Quality**
- Tone is appropriate for audience
- Information hierarchy is logical
- No awkward phrasing

## Wiring Backpressure into Ralph Mode

### In AGENTS.md

```markdown
# Validation

## Programmatic Gates (Run these after implementing)
- Tests: npm run test          # All tests must pass
- Typecheck: npx tsc --noEmit # No type errors
- Lint: npm run lint             # Style must pass
- Build: npm run build            # Bundle compiles

## Subjective Gates (Use LLM-as-Judge for these)
- UX Review: Review user flow for intuitiveness
- Design Review: Check visual hierarchy and consistency
- Tone Review: Verify messaging appropriateness
```

### In Loop Instructions

When sub-agent completes work:

1. **Check programmatic gates first**
   - Run all validation commands
   - Fix until all pass

2. **Then check subjective gates** (if applicable)
   - Spawn LLM-as-judge sub-agent
   - Binary pass/fail only
   - Iterate until pass

3. **Only then mark task complete**
   - Update IMPLEMENTATION_PLAN.md with [x]
   - Commit changes

## Anti-Patterns

❌ **Don't skip gates**
   - "Tests pass locally" → no, must actually run
   - "Will fix lint later" → no, fix now
   - "Looks good" → verify with gates

❌ **Don't cheat completion**
   - Marking [x] without tests passing
   - Stub implementations that skip tests
   - Assuming "should work" without validation

✅ **Do enforce quality**
   - All gates must pass before committing
   - Backpressure drives iteration and quality
   - Natural convergence through enforcement

## Example Gate Failure Flow

```
Sub-agent: "I implemented user authentication"

Main agent: "Run validation gates"

Sub-agent runs: npm run test
Result: FAIL - 3 tests failing

Sub-agent:
  1. Read test failures
  2. Fix authentication logic
  3. Re-run tests

Sub-agent runs: npm run test
Result: PASS

Sub-agent runs: npm run typecheck
Result: PASS

Sub-agent runs: npm run lint
Result: FAIL - unused variable

Sub-agent:
  1. Remove unused variable
  2. Re-run lint

Sub-agent runs: npm run lint
Result: PASS

Main agent: "All gates pass. Mark task [x] in plan"

Sub-agent: Updates IMPLEMENTATION_PLAN.md with [x] User authentication
Sub-agent: git commit -m "feat: implement user authentication with JWT"

Next iteration...
```

## When Gates Don't Exist

If project has no tests yet, create them first:

1. **Start with test gates:**
   - Write tests for new feature
   - Fail initially (expected)
   - Implement to make them pass

2. **Add other gates incrementally:**
   - Once tests pass, add typecheck
   - Then add lint
   - Finally add build validation

3. **Document gate additions in AGENTS.md**
   - Keep operational guide up to date
   - Future iterations discover new gates automatically

### references/patterns.md

# Code Patterns Reference

Patterns that sub-agents discover and learn from. Consistent patterns reduce iteration time and improve quality.

## Discovery

Sub-agents learn patterns during Phase 0c of the loop:

> "Study src/lib/* with up to 250 parallel Sonnet subagents to understand shared utilities & components"

When sub-agents find useful patterns, document them here.

## Common Patterns

### Database Access

**Pattern:** Use centralized db utilities from src/lib/db/

❌ Don't:
```typescript
// In multiple files scattered across src/
const pool = mysql.createPool(/* config */);
const connection = await pool.getConnection();
```

✅ Do:
```typescript
// In src/lib/db.ts
export const pool = mysql.createPool(/* config */);
export async function query<T>(sql: string, params?: any[]): Promise<T[]> {
  const conn = await pool.getConnection();
  try {
    const [results] = await conn.query(sql, params);
    return results as T[];
  } finally {
    conn.release();
  }
}

// Use in implementation
import { query } from '@/lib/db';
const users = await query<User[]>('SELECT * FROM users');
```

**Benefits:**
- Single source of truth for database config
- Reusable connection management
- Type-safe queries
- Easier to test (mock one function)

### Error Handling

**Pattern:** Consistent error types and handling

❌ Don't:
```typescript
// Scattered error approaches
if (error) return { error: "Failed" };
if (err) throw new Error("Bad request");
if (e) return res.status(500).json({ error: e.message });
```

✅ Do:
```typescript
// In src/lib/errors.ts
export class AppError extends Error {
  constructor(
    message: string,
    public statusCode: number = 500,
    public isOperational: boolean = false
  ) {
    super(message);
    this.name = 'AppError';
  }
}

export function handleAppError(error: unknown, res: Response) {
  if (error instanceof AppError) {
    return res.status(error.statusCode).json({ error: error.message });
  }
  return res.status(500).json({ error: 'Internal server error' });
}

// Use in routes
try {
  // code
} catch (error) {
  handleAppError(error, res);
}
```

### Authentication

**Pattern:** Centralized auth with token verification

❌ Don't:
```typescript
// JWT verification repeated everywhere
const token = req.headers.authorization?.split(' ')[1];
const decoded = jwt.verify(token, SECRET);
if (!decoded) return res.status(401);
```

✅ Do:
```typescript
// In src/lib/auth.ts
export function verifyToken(token: string): JWTPayload {
  const decoded = jwt.verify(token, SECRET) as JWTPayload;
  return decoded;
}

export function requireAuth(req: Request, res: Response, next: NextFunction) {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) throw new AppError('No token', 401);
  const decoded = verifyToken(token);
  (req as any).user = decoded;
  next();
}

// Use in routes
router.get('/protected', requireAuth, async (req, res) => {
  const user = (req as any).user;
  // ...
});
```

### API Responses

**Pattern:** Consistent response structure

❌ Don't:
```typescript
// Inconsistent response formats
return { data: user };
return { user };
return { success: true, user: user, timestamp: Date.now() };
```

✅ Do:
```typescript
// In src/lib/api.ts
export interface ApiResponse<T> {
  data?: T;
  error?: string;
  success: boolean;
}

export function successResponse<T>(data: T): ApiResponse<T> {
  return { data, success: true };
}

export function errorResponse(message: string): ApiResponse<never> {
  return { error: message, success: false };
}

// Use in routes
return res.json(successResponse(user));
return res.status(400).json(errorResponse('Invalid input'));
```

### Next.js Specific Patterns

### Server Actions

**Pattern:** Server actions for mutations

❌ Don't:
```typescript
// Route handlers doing business logic
app.post('/api/users', async (req, res) => {
  const { name, email } = req.body;
  await db.query('INSERT INTO users...');
  return res.json({ success: true });
});
```

✅ Do:
```typescript
// Server action in src/app/actions/users.ts
'use server';

export async function createUser(prevState: any, formData: FormData) {
  const { name, email } = Object.fromEntries(formData);
  await db.query('INSERT INTO users...');
  revalidatePath('/users');
  return { success: true };
}

// Use in form
import { createUser } from '@/app/actions/users';
```

### Data Fetching

**Pattern:** Server components with async patterns

❌ Don't:
```typescript
// Client-side data fetching in server component
export default async function Page() {
  const res = await fetch('/api/data');
  const data = await res.json();
  // ...
}
```

✅ Do:
```typescript
// In src/app/data.ts (server utilities)
import { db } from '@/lib/db';

export async function getData() {
  return await db.query<Data[]>('SELECT * FROM data');
}

// In page
import { getData } from '@/app/data';
export default async function Page() {
  const data = await getData();
  // ...
}
```

### Python Patterns

### Pydantic Models

**Pattern:** Use Pydantic for request/response validation

❌ Don't:
```python
# Manual validation everywhere
@app.post("/users")
async def create_user(request):
    data = await request.json()
    if not data.get("name"):
        raise HTTPException(400, "Name required")
    if "@" not in data.get("email"):
        raise HTTPException(400, "Invalid email")
```

✅ Do:
```python
# In src/models/user.py
class UserCreate(BaseModel):
    name: str
    email: EmailStr

# In API
@app.post("/users")
async def create_user(user: UserCreate):
    # Validation automatic
    result = await db.insert(user.dict())
    return result
```

### FastAPI Dependencies

**Pattern:** Dependency injection with lifespan

❌ Don't:
```python
# Global state scattered
db = Database()

@app.on_event("startup")
async def startup():
    db.connect()

@app.on_event("shutdown")
async def shutdown():
    db.disconnect()
```

✅ Do:
```python
# In src/lib/database.py
class Database:
    def __init__(self):
        self.pool = None

    async def connect(self):
        self.pool = await create_pool()

    async def disconnect(self):
        if self.pool:
            self.pool.close()

# In main.py
db = Database()

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

# Use in routes
from src.lib.database import db

@app.get("/users")
async def get_users():
    return await db.query("SELECT * FROM users")
```

## Discovering New Patterns

When sub-agents find patterns that work well, add them here:

```markdown
## [Discovered Date]

### New Pattern Name

**Problem:** [What this pattern solves]
**Solution:** [How it works]
**Example:** [Code snippet]
**Benefits:** [Why this is better]
```

Sub-agents will read this file during Phase 0c and learn from documented patterns.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "richginsberg",
  "slug": "ralph-mode",
  "displayName": "Ralph Mode - Autonomous Development Loops",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770861687864,
    "commit": "https://github.com/openclaw/skills/commit/cdec9adf3426720aabb497d58bb14a77427359a2"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770355960425,
      "commit": "https://github.com/openclaw/skills/commit/19e8cba0acbe8758b20d658e78d869bd8740cf7a"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770077097379,
      "commit": "https://github.com/clawdbot/skills/commit/1fc05765c8ec24c6fa70885ad1e0baaa2f337e97"
    }
  ]
}
```

### scripts/loop.sh

```shell
#!/usr/bin/env bash
# OpenClaw Ralph Mode Loop Script
# Simplified Ralph Wiggum adaptation for OpenClaw's sessions_spawn
# Usage: ./loop.sh [max_iterations]

set -euo pipefail

# Parse arguments
MAX_ITERATIONS=${1:-0}
PLAN_FILE="IMPLEMENTATION_PLAN.md"
AGENTS_FILE="AGENTS.md"
SPECS_DIR="specs"

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "OpenClaw Ralph Mode"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Max iterations: ${MAX_ITERATIONS:-unlimited}"
echo "Plan: $PLAN_FILE"
echo "Agents: $AGENTS_FILE"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Check for required files
if [ ! -f "$PLAN_FILE" ]; then
  echo "Error: $PLAN_FILE not found. Create it first with planning phase."
  exit 1
fi

if [ ! -f "$AGENTS_FILE" ]; then
  echo "Warning: $AGENTS_FILE not found. Creating default..."
  echo "# Project Operations" > "$AGENTS_FILE"
  echo "" >> "$AGENTS_FILE"
  echo "## Build Commands" >> "$AGENTS_FILE"
  echo "npm run dev    # Development" >> "$AGENTS_FILE"
  echo "npm run build  # Production build" >> "$AGENTS_FILE"
  echo "" >> "$AGENTS_FILE"
  echo "## Validation" >> "$AGENTS_FILE"
  echo "npm run test      # All tests" >> "$AGENTS_FILE"
  echo "npm run typecheck  # TypeScript" >> "$AGENTS_FILE"
  echo "npm run lint      # ESLint" >> "$AGENTS_FILE"
fi

ITERATION=0

# Main loop
while true; do
  # Check iteration limit
  if [ $MAX_ITERATIONS -gt 0 ] && [ $ITERATION -ge $MAX_ITERATIONS ]; then
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "Reached max iterations: $MAX_ITERATIONS"
    echo "To continue, re-run without iteration limit"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    break
  fi

  ITERATION=$((ITERATION + 1))
  echo ""
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "ITERATION $ITERATION"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

  # Read current plan and check completion
  if ! grep -q "^- \[ \]" "$PLAN_FILE"; then
    echo "✅ All tasks completed!"
    echo ""
    echo "Summary: All items in $PLAN_FILE marked as done"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    break
  fi

  # Show next uncompleted task
  echo ""
  echo "Next task (uncompleted):"
  grep "^- \[ \]" "$PLAN_FILE" | head -1
  echo ""

  # Ask user to continue
  read -p "Continue with next task? [Y/n] " -n 1 -r
  if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Paused. Resume by running ./loop.sh again"
    exit 0
  fi

  echo ""
  echo "📋 Instructions for sub-agent:"
  echo "─────────────────────────────────────────────────"
  echo "1. Study AGENTS.md for build/test commands"
  echo "2. Read IMPLEMENTATION_PLAN.md for context"
  echo "3. Pick one uncompleted task to implement"
  echo "4. Implement the task (code changes only)"
  echo "5. Run validation (tests, lint, typecheck)"
  echo "6. If validation passes:"
  echo "   - Mark task as [x] in IMPLEMENTATION_PLAN.md"
  echo "   - Commit changes with descriptive message"
  echo "   - Update plan with any discoveries"
  echo ""
  echo "⚠️  Backpressure Gates:"
  echo "   - If tests FAIL: Fix before marking complete"
  echo "   - If typecheck FAILS: Fix types before committing"
  echo "   - If lint FAILS: Fix style issues before committing"
  echo "   - Only commit when ALL gates pass"
  echo ""
  read -p "Sub-agent ready? [Press Enter to spawn] " -r

  echo ""
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "Spawning sub-agent..."
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""

  # Note: The actual sub-agent spawn happens in OpenClaw
  # This script is a guide/coordination wrapper
  # The main OpenClaw agent will handle sessions_spawn

  echo "After sub-agent completes:"
  echo "1. Run validation commands from AGENTS.md"
  echo "2. Check IMPLEMENTATION_PLAN.md for updates"
  echo "3. Run this script again for next iteration"
  echo ""

done

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Ralph Mode complete"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

