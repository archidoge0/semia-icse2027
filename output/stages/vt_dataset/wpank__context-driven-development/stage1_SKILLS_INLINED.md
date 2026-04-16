---
name: context-driven-development
model: reasoning
version: 2.0.0
description: >
  Treat project context as a managed artifact alongside code. Use structured context
  documents (product.md, tech-stack.md, workflow.md) to enable consistent AI interactions
  and team alignment. Essential for projects using AI-assisted development.
tags: [context, documentation, ai-alignment, team-workflow, methodology]
---

# Context-Driven Development

Treat project context as a first-class artifact managed alongside code. Instead of relying on ad-hoc prompts or scattered documentation, establish a persistent, structured foundation that informs all AI interactions.


## Installation

### OpenClaw / Moltbot / Clawbot

```bash
npx clawhub@latest install context-driven-development
```


## WHAT This Skill Does

Creates and maintains a set of context documents that:
- Define what you're building and why (product.md)
- Specify technology choices and constraints (tech-stack.md)
- Establish how the team works (workflow.md)
- Track what's happening (tracks.md)

## WHEN to Use

**Use for:**
- Setting up new projects with AI-assisted development
- Onboarding team members to existing codebases
- Ensuring consistent AI behavior across sessions
- Documenting decisions that affect code generation
- Managing projects with multiple contributors or AI assistants

**Skip for:**
- Solo experiments or throwaway prototypes
- Single-file scripts
- Projects without AI assistance

**Keywords:** context, project setup, documentation, AI alignment, team workflow, product vision, tech stack

## Core Philosophy

```
Context precedes code.
Living documentation.
Single source of truth.
AI alignment.
```

1. **Context precedes code** — Define what you're building and how before implementation
2. **Living documentation** — Context artifacts evolve with the project
3. **Single source of truth** — One canonical location for each type of information
4. **AI alignment** — Consistent context produces consistent AI behavior

## The Workflow

```
Context → Spec & Plan → Implement
```

1. **Context Phase:** Establish or verify project context artifacts exist and are current
2. **Specification Phase:** Define requirements and acceptance criteria for work units
3. **Planning Phase:** Break specifications into phased, actionable tasks
4. **Implementation Phase:** Execute tasks following established workflow patterns

## The Context Documents

### product.md — WHAT and WHY

Purpose: Captures product vision, goals, target users, and business context.

**Contents:**
- Product name and one-line description
- Problem statement and solution approach
- Target user personas
- Core features and capabilities
- Success metrics and KPIs
- Product roadmap (high-level)

**Update when:**
- Product vision or goals change
- New major features are planned
- Target audience shifts

### tech-stack.md — WITH WHAT

Purpose: Documents technology choices, dependencies, and architectural decisions.

**Contents:**
- Primary languages and frameworks
- Key dependencies with versions
- Infrastructure and deployment targets
- Development tools and environment
- Testing frameworks
- Code quality tools

**Update when:**
- Adding new dependencies
- Upgrading major versions
- Changing infrastructure
- Adopting new tools or patterns

### workflow.md — HOW to Work

Purpose: Establishes development practices, quality gates, and team workflows.

**Contents:**
- Development methodology (TDD, trunk-based, etc.)
- Git workflow and commit conventions
- Code review requirements
- Testing requirements and coverage targets
- Quality assurance gates
- Deployment procedures

**Update when:**
- Team practices evolve
- Quality standards change
- New workflow patterns are adopted

### tracks.md — WHAT'S HAPPENING

Purpose: Registry of all work units with status and metadata.

**Contents:**
- Active tracks with current status
- Completed tracks with completion dates
- Track metadata (type, priority, assignee)
- Links to individual track specs

**Update when:**
- New work starts
- Work status changes
- Work completes

## Directory Structure

```
context/
├── product.md            # Product vision and goals
├── tech-stack.md         # Technology choices
├── workflow.md           # Development practices
├── tracks.md             # Work unit registry
└── styleguides/          # Language-specific conventions
    ├── python.md
    ├── typescript.md
    └── ...
```

## Setup: New Project (Greenfield)

For new projects, create all artifacts from scratch:

1. **Create `context/product.md`:**
   - Define the problem you're solving
   - Describe target users
   - List core features for v1
   - Define success metrics

2. **Create `context/tech-stack.md`:**
   - Choose languages and frameworks
   - Document key dependencies with versions
   - Specify infrastructure targets
   - List development tools

3. **Create `context/workflow.md`:**
   - Define branching strategy
   - Set commit conventions
   - Establish testing requirements
   - Document deployment process

4. **Create `context/tracks.md`:**
   - Start with empty registry
   - Add work units as they're created

## Setup: Existing Project (Brownfield)

For existing codebases, extract context from what exists:

1. **Analyze the codebase:**
   - Read package.json, requirements.txt, go.mod, etc.
   - Look at existing README and docs
   - Check git history for patterns

2. **Create `context/tech-stack.md`:**
   - Document discovered dependencies
   - Note infrastructure from configs (Docker, CI, etc.)

3. **Create `context/product.md`:**
   - Infer product purpose from code
   - Document current feature set
   - Note any README content

4. **Create `context/workflow.md`:**
   - Document existing practices
   - Note any established patterns

## Maintenance Principles

### Keep Artifacts Synchronized

Changes in one artifact should reflect in related documents:
- New feature in product.md → Update tech-stack.md if new dependencies needed
- Completed track → Update product.md to reflect new capabilities
- Workflow change → Update all affected track plans

### Update tech-stack.md When Adding Dependencies

Before adding any new dependency:
1. Check if existing dependencies solve the need
2. Document the rationale for new dependencies
3. Add version constraints
4. Note any configuration requirements

### Verify Context Before Implementation

Before starting any work:
1. Read all context artifacts
2. Flag any outdated information
3. Propose updates before proceeding
4. Confirm context accuracy

## Validation Checklist

Before starting implementation, validate:

**Product Context:**
- [ ] product.md reflects current vision
- [ ] Target users are accurately described
- [ ] Feature list is up to date

**Technical Context:**
- [ ] tech-stack.md lists all current dependencies
- [ ] Version numbers are accurate
- [ ] Infrastructure targets are correct

**Workflow Context:**
- [ ] workflow.md describes current practices
- [ ] Quality gates are defined
- [ ] Commit conventions are documented

## Anti-Patterns

| Anti-Pattern | Problem | Fix |
|--------------|---------|-----|
| Stale Context | Documents become outdated and misleading | Update context as part of each track's completion |
| Context Sprawl | Information scattered across multiple locations | Use defined artifact structure; resist new document types |
| Implicit Context | Relying on knowledge not captured in artifacts | If referenced repeatedly, add to appropriate artifact |
| Over-Specification | Context so detailed it's impossible to maintain | Keep focused on decisions affecting AI behavior and team alignment |

## Session Continuity

### Starting a New Session

1. Read context/product.md to orient yourself
2. Check context/tracks.md for active work
3. Read relevant track specs for current task
4. Verify context artifacts are current

### Ending a Session

1. Update track status with current progress
2. Note any blockers or decisions made
3. Commit in-progress work with clear status
4. Update tracks.md if status changed

## Benefits

**Team Alignment:**
- New team members onboard faster with explicit context
- Consistent terminology across the team
- Shared understanding of product goals

**AI Consistency:**
- AI assistants produce aligned outputs across sessions
- Reduced need to re-explain context
- Predictable behavior based on documented standards

**Institutional Memory:**
- Decisions and rationale are preserved
- Context survives team changes
- Historical context informs future decisions

## NEVER Do

1. **NEVER start implementation without reading context** — context precedes code
2. **NEVER add dependencies without updating tech-stack.md** — keep the source of truth current
3. **NEVER let context documents get stale** — update them as part of completing work
4. **NEVER scatter context across ad-hoc documents** — use the defined structure
5. **NEVER assume AI remembers previous sessions** — context must be in artifacts
6. **NEVER skip context for "quick" changes** — small changes compound into drift

## [Additional Markdown]

### README.md

# Context-Driven Development

Treat project context as a managed artifact alongside code. Use structured context documents (product.md, tech-stack.md, workflow.md) to enable consistent AI interactions and team alignment. Essential for projects using AI-assisted development.

## What's Inside

- Core philosophy (context precedes code, living documentation, single source of truth, AI alignment)
- The context documents: product.md, tech-stack.md, workflow.md, tracks.md
- Directory structure for context artifacts
- Setup guides for greenfield and brownfield projects
- Maintenance principles and synchronization rules
- Validation checklist
- Anti-patterns (stale context, context sprawl, implicit context, over-specification)
- Session continuity patterns

## When to Use

- Setting up new projects with AI-assisted development
- Onboarding team members to existing codebases
- Ensuring consistent AI behavior across sessions
- Documenting decisions that affect code generation
- Managing projects with multiple contributors or AI assistants

## Installation

```bash
npx add https://github.com/wpank/ai/tree/main/skills/meta/context-driven-development
```

### OpenClaw / Moltbot / Clawbot

```bash
npx clawhub@latest install context-driven-development
```

### Manual Installation

#### Cursor (per-project)

From your project root:

```bash
mkdir -p .cursor/skills
cp -r ~/.ai-skills/skills/meta/context-driven-development .cursor/skills/context-driven-development
```

#### Cursor (global)

```bash
mkdir -p ~/.cursor/skills
cp -r ~/.ai-skills/skills/meta/context-driven-development ~/.cursor/skills/context-driven-development
```

#### Claude Code (per-project)

From your project root:

```bash
mkdir -p .claude/skills
cp -r ~/.ai-skills/skills/meta/context-driven-development .claude/skills/context-driven-development
```

#### Claude Code (global)

```bash
mkdir -p ~/.claude/skills
cp -r ~/.ai-skills/skills/meta/context-driven-development ~/.claude/skills/context-driven-development
```

---

Part of the [Meta](..) skill category.

### templates/product.md

# Product: [Name]

## One-Liner

[One sentence describing what this product does]

## Problem

[What problem does this solve? Who has this problem?]

## Solution

[How does this product solve the problem?]

## Target Users

### Primary User
- **Who:** [Description]
- **Goal:** [What they want to achieve]
- **Pain Point:** [What's hard for them now]

### Secondary User (if applicable)
- **Who:** [Description]
- **Goal:** [What they want to achieve]

## Core Features (v1)

1. **[Feature Name]** — [One sentence description]
2. **[Feature Name]** — [One sentence description]
3. **[Feature Name]** — [One sentence description]

## Success Metrics

- [ ] [Metric 1: e.g., "Users can complete core workflow in <5 minutes"]
- [ ] [Metric 2]
- [ ] [Metric 3]

## Non-Goals (v1)

- [Thing we're explicitly NOT building in v1]
- [Another explicit non-goal]

## Future Considerations

- [Feature or capability for future versions]
- [Another future consideration]

### templates/tech-stack.md

# Tech Stack

## Languages

| Language | Version | Purpose |
|----------|---------|---------|
| [e.g., TypeScript] | [e.g., 5.x] | [e.g., Primary application code] |
| [e.g., Python] | [e.g., 3.12+] | [e.g., Build scripts, data processing] |

## Frameworks

| Framework | Version | Purpose |
|-----------|---------|---------|
| [e.g., Next.js] | [e.g., 14.x] | [e.g., React framework, SSR] |
| [e.g., FastAPI] | [e.g., 0.110+] | [e.g., API backend] |

## Key Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| [e.g., zod] | [e.g., ^3.23] | [e.g., Schema validation] |
| [e.g., prisma] | [e.g., ^5.15] | [e.g., Database ORM] |

## Infrastructure

| Component | Technology | Notes |
|-----------|------------|-------|
| Database | [e.g., PostgreSQL 16] | [e.g., Primary data store] |
| Hosting | [e.g., Vercel] | [e.g., Frontend and API] |
| CI/CD | [e.g., GitHub Actions] | [e.g., Automated testing and deploy] |

## Development Tools

| Tool | Purpose |
|------|---------|
| [e.g., pnpm] | Package manager |
| [e.g., ESLint + Prettier] | Linting and formatting |
| [e.g., Vitest] | Unit testing |

## Constraints

- [e.g., Must support Node.js 20+ for deployment target]
- [e.g., No runtime dependencies over 100KB for bundle size]
- [e.g., All database queries must use parameterized inputs]

### templates/workflow.md

# Workflow

## Development Methodology

[e.g., TDD (Test-Driven Development) with trunk-based development]

## Git Workflow

### Branching Strategy

- `main` — Production-ready code, always deployable
- `feature/<name>` — Feature development branches
- `fix/<name>` — Bug fix branches

### Commit Convention

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Types:** feat, fix, docs, refactor, test, chore

### Pull Requests

- [ ] All tests pass
- [ ] Code review from at least one team member
- [ ] No merge commits; rebase before merge

## Testing Requirements

| Type | Target | Notes |
|------|--------|-------|
| Unit Tests | 80% coverage | For all business logic |
| Integration Tests | Critical paths | API endpoints, database operations |
| E2E Tests | Happy paths | Core user journeys |

## Quality Gates

Before merging:
- [ ] All tests pass
- [ ] Linting passes with no errors
- [ ] Type checking passes
- [ ] No security vulnerabilities (npm audit / pip-audit)
- [ ] Coverage threshold met

## Deployment

| Environment | Trigger | URL |
|-------------|---------|-----|
| Preview | PR opened | Auto-generated |
| Staging | Merge to main | staging.example.com |
| Production | Manual release | example.com |

## Code Review Checklist

- [ ] Code is readable and follows project conventions
- [ ] Tests cover new functionality
- [ ] No obvious security issues
- [ ] Documentation updated if needed
- [ ] No unnecessary complexity


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wpank",
  "slug": "context-driven-development",
  "displayName": "Context Driven Development",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770728479916,
    "commit": "https://github.com/openclaw/skills/commit/6a0b5e5d941b132c7dfc2ad6dae9808e7522a011"
  },
  "history": []
}
```

