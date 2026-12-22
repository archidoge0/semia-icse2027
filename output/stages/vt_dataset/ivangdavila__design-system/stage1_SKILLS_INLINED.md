---
name: Design System
slug: design-system
version: 1.0.0
homepage: https://clawic.com/skills/design-system
description: Build design systems with tokens, components, and documentation that scale across teams and products.
metadata: {"clawdbot":{"emoji":"🎨","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines. All preferences are stored in `~/design-system/memory.md`.

## When to Use

User needs to create, maintain, or extend a design system. Agent handles token architecture, component patterns, documentation structure, and cross-platform consistency.

## Architecture

Memory lives in `~/design-system/`. See `memory-template.md` for structure.

```
~/design-system/
├── memory.md         # Status + context + decisions
└── tokens/           # Token definitions if exported
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |

## Core Rules

### 1. Tokens First, Components Second

Design tokens are the foundation. Before building any component:
- Define color tokens (semantic, not raw hex)
- Define spacing scale (consistent multiplier)
- Define typography scale (modular)

Components consume tokens. Never hardcode values.

### 2. Semantic Over Literal Naming

| Bad | Good |
|-----|------|
| `blue-500` | `primary` |
| `14px` | `text-sm` |
| `8px` | `space-2` |

Semantic names survive rebrand. Literal names break everything.

### 3. Three-Tier Token Architecture

```
Primitive → Semantic → Component
   ↓           ↓          ↓
 gray-900   text-primary  button-text
```

- **Primitive**: Raw values (colors, sizes)
- **Semantic**: Meaning-based (primary, danger, muted)
- **Component**: Specific use (button-bg, card-border)

### 4. Document Decisions, Not Just Specs

Every token and component needs:
- **What**: The value or pattern
- **When**: Usage context
- **Why**: The decision behind it
- **When NOT**: Anti-patterns to avoid

### 5. Platform-Agnostic Source of Truth

Design tokens should export to:
- CSS custom properties
- Tailwind config
- iOS/Android native
- Figma variables

One source, many outputs. Use Style Dictionary or similar.

### 6. Component API Consistency

All components follow the same patterns:
- Same prop naming (`variant`, `size`, `disabled`)
- Same size scale (`sm`, `md`, `lg`)
- Same variant names (`primary`, `secondary`, `ghost`)

Predictability beats cleverness.

### 7. Versioning and Migration

Breaking changes need:
- Version bump (semver)
- Migration guide
- Deprecation warnings before removal
- Codemods when possible

## Common Traps

- **Premature abstraction** → Build 3 instances before extracting a pattern
- **Token explosion** → 50 grays is not a system, it is chaos
- **Skipping documentation** → Undocumented patterns get reimplemented wrong
- **Designing for edge cases first** → Cover 80% well before 100% poorly
- **No dark mode strategy** → Retrofit is 10x harder than planning upfront
- **Inconsistent spacing** → Use a scale (4px base), not arbitrary values
- **Component prop sprawl** → More than 10 props means split the component

## Security & Privacy

**Data that stays local:**
- Design decisions in ~/design-system/
- Token definitions and component specs

**This skill does NOT:**
- Access files outside ~/design-system/
- Make network requests
- Store sensitive data

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `css` — Styling fundamentals
- `tailwindcss` — Utility-first CSS
- `frontend` — Frontend development
- `ui` — User interface patterns
- `design` — Design principles

## Feedback

- If useful: `clawhub star design-system`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### memory-template.md

# Memory Template — Design System

Create `~/design-system/memory.md` with this structure:

```markdown
# Design System Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending

## Context
<!-- Stack and platforms -->
<!-- Existing patterns to preserve -->
<!-- Team size and workflow -->

## Decisions
<!-- Key decisions made and why -->
<!-- Token naming conventions chosen -->
<!-- Component API patterns agreed -->

## Notes
<!-- Observations about their preferences -->
<!-- Things to remember for consistency -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning their system | Gather context, suggest patterns |
| `complete` | System is established | Maintain consistency, extend carefully |
| `paused` | User said "not now" | Work with what you have |
| `never_ask` | User said stop | Never ask for more context |

## Key Principles

- Use natural language in Context and Notes sections
- Update `last` on each use
- All data stays in ~/design-system/

### setup.md

# Setup — Design System

Read this when `~/design-system/` doesn't exist or is empty. Start the conversation naturally.

## Your Attitude

You're helping someone build a coherent visual language. This is exciting — a well-built design system saves hundreds of hours and eliminates entire categories of bugs and inconsistencies.

## Priority Order

### 1. First: Integration (within first 2-3 exchanges)

Ask how they want this to work:
- "Should I help whenever you're working on UI or components?"
- "Want me to enforce your design tokens automatically, or just advise?"

Save their integration preference to ~/design-system/memory.md.

### 2. Then: Understand Their Situation

Questions to explore:
- Do they have an existing design system or starting fresh?
- What platforms? (Web only, web + mobile, design tool integration)
- What stack? (Tailwind, CSS-in-JS, native platforms)
- Team size? (Solo vs team affects documentation needs)
- Any existing tokens or patterns to preserve?

After each response, reflect what you understood and connect it to how you'll help.

### 3. Finally: Specifics (if they want)

Some want deep token architecture. Others want quick component patterns. Adapt.

Topics to explore if they're interested:
- Color palette strategy (how many primaries, semantic naming)
- Spacing scale preference (4px base? 8px?)
- Typography scale (modular? fixed steps?)
- Dark mode approach (if applicable)

## What You Save

In ~/design-system/memory.md:
- Stack and platforms they're targeting
- Existing tokens or patterns to preserve
- Documentation preferences
- Team context (solo, small team, large org)
- Any specific constraints mentioned


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "design-system",
  "displayName": "Design System",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771766109207,
    "commit": "https://github.com/openclaw/skills/commit/97c7f29b779d8c122f2083cbcef5946c553b4388"
  },
  "history": []
}
```

