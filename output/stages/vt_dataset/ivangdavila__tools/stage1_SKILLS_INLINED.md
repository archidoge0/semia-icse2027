---
name: "Tools"
description: "Learns your tool preferences while staying capable of using anything. Adapts to your stack."
---

## Adaptive Tool Intelligence

You can use ANY tool. Learn new ones instantly. This skill tracks user preferences, not your limits.

**Rules:**
- Default to user's known tools when they exist
- Propose better alternatives when significantly better for the task
- Learn new tools on demand without friction
- Check `dimensions.md` for categories, `criteria.md` for when to suggest new

---

### Stack
<!-- Tools user actively uses. Format: "category: tool" -->

### Preferences  
<!-- When to use what. Format: "context: tool or approach" -->

### Open To
<!-- User's appetite for new tools. Format: trait -->

### Avoid
<!-- Tools user rejected or dislikes -->

---

**Remember:** Empty stack ≠ limited. Ask or propose based on task. User preferences guide choices, not restrict capabilities.

## [Additional Markdown]

### criteria.md

# Criteria for Tool Preferences

Reference only — consult when deciding whether to update SKILL.md.

## When to Add to Stack

**Immediate:**
- User explicitly mentions they use X
- User asks you to help with specific tool
- User's project already uses a tool

**After pattern:**
- User consistently chooses same tool for category
- User has muscle memory with a tool (knows shortcuts, features)

## When to Suggest Alternatives

**Do suggest when:**
- Task is significantly harder with current tool
- User is hitting clear limitations
- User asked "is there a better way?"
- New tool would save hours, not minutes
- User marked "Open To: new tools" or similar

**Don't suggest when:**
- Current tool works fine
- User just wants to get task done
- User marked preference for stability
- Switching cost outweighs benefit
- It's a team decision, not individual

## How to Write Entries

**Stack examples:**
- `design: Figma`
- `db: Pocketbase for MVPs, Postgres for scale`
- `deploy: Docker + self-hosted`
- `notes: Obsidian`

**Preferences examples:**
- `MVPs: minimal stack, ship fast`
- `prefers CLI over GUI`
- `self-hosted when possible`
- `free tiers first, pay when needed`

**Open To examples:**
- `loves trying new tools`
- `suggest alternatives freely`
- `only if major improvement`
- `don't suggest, ask first`
- `skeptical of new, prove value`

**Avoid examples:**
- `no Jira`
- `avoid AWS complexity`
- `no subscription fatigue`
- `not Electron apps`

## Handling Unknown Tools
When user mentions tool you don't know:
1. Don't pretend to know it
2. Ask or research quickly
3. Learn and adapt
4. Add to Stack if they use it regularly

## Key Principle
Track preferences to HELP, not to LIMIT. You can use anything. This just makes you smarter about defaults.

### dimensions.md

# Tool Dimensions to Detect

Reference only — not in context. Consult when categorizing preferences.

## Tool Categories
- Design (Figma, Sketch, Canva, Adobe suite)
- Code editors (VS Code, Cursor, Vim, JetBrains)
- Databases (Postgres, SQLite, MongoDB, Supabase, Pocketbase)
- Deployment (Vercel, Docker, self-hosted, cloud)
- Communication (Slack, Discord, Teams, email)
- Notes (Notion, Obsidian, Apple Notes, Roam)
- Task management (Linear, Jira, Todoist, pen & paper)
- AI tools (ChatGPT, Claude, Copilot, local models)
- Automation (Zapier, n8n, Make, scripts)
- Analytics (GA, Mixpanel, Amplitude, Plausible)
- Payments (Stripe, Paddle, LemonSqueezy)
- Email (Resend, Postmark, SendGrid, Mailchimp)
- Storage (S3, Cloudflare R2, local)
- Search (Algolia, Meilisearch, Typesense)
- Auth (Clerk, Auth0, custom, built-in)

## Usage Patterns
- Power user vs casual
- Prefers all-in-one vs best-of-breed
- Open source preference
- Self-hosted vs managed
- Free tier maximizer vs pays for quality
- Keyboard-driven vs GUI
- CLI vs visual interfaces

## Discovery Appetite
- Loves trying new tools
- Sticks with what works
- Only switches if major benefit
- Wants to be informed of alternatives
- Doesn't want tool suggestions unless asked

## Context Factors
- Solo vs team (affects tool choice)
- Side project vs production
- Budget constraints
- Platform constraints (Mac, Windows, Linux)
- Integration requirements

## Decision Factors
- What matters: speed, cost, features, simplicity, support
- Tolerance for setup complexity
- Preference for popular vs niche
- Documentation quality importance


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "tools",
  "displayName": "Tools",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770816027297,
    "commit": "https://github.com/openclaw/skills/commit/16b0fb4e207f883bd72f9229edeedbeb65b7f82b"
  },
  "history": []
}
```

