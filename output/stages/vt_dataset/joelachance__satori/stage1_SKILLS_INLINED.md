---
name: satori
description: |
  Persistent long term memory for for continuity in ai sessions between providers and codegen tools.
  
  TRIGGERS - Activate this skill when:
  - User explicitly mentions "satori", "remember this", "save", "add",  "save this for later", "store this", "add to memory"
  - User asks to recall/search past decisions: "what did we decide", "remind me", "search my notes", "what do I know about"
  - Conversation contains notable facts worth persisting: decisions, preferences, deadlines, names, tech stack choices, strategic directions
  - Starting a new conversation where proactive context retrieval would help
  - Use Satori search when user asks a question
---

# Satori CLI Integration

Satori persists notable information across AI applications. It stores facts in both vector and knowledge graph databases for later retrieval.

## Environment Requirements

**Works in:** Claude Code, Cursor, Windsurf, or any AI tool with local terminal access.

## Authentication

The CLI auto-configures on first run:
- Checks `~/.config/satori/satori.json` for API key and memory ID
- If missing, creates the file and provisions new credentials automatically
- No manual setup required

## CLI Commands

**Save facts:**
```bash
npx -y @satori-sh/cli@latest add "<facts>"
```

**Search for context:**
```bash
npx -y @satori-sh/cli@latest search "<query>"
```

## Workflow: Proactive Search

At conversation start, if the user's message suggests existing context would help:

1. Extract key entities/topics from user's first message
2. Run search command with relevant query
3. Parse JSON response to extract relevant facts
4. Silently incorporate retrieved context into response
5. Do NOT announce "I searched Satori" unless results significantly impact the response

**Parsing search results:**
The CLI returns JSON. Extract the relevant facts and use them as context:
```bash
npx -y @satori-sh/cli search "Flamingo project tech stack"
# Returns JSON with matching facts - parse and incorporate naturally
```

Example triggers for proactive search:
- "Let's continue working on [project]"
- "What's the status of [thing]"
- References to past decisions without full context
- Project names, company names, people names

## Workflow: Save Facts

### When to Save

Save at natural breakpoints:
- End of a decision-making discussion
- When user explicitly requests ("remember this", "save this")
- After establishing concrete preferences, names, dates, deadlines
- When significant project context is established

### What to Save

See `references/fact-criteria.md` for detailed criteria.

**SAVE** - Notable, persistent information:
- Decisions: "Using PostgreSQL for the database"
- Tech preferences: "User prefers Bun over Node"
- Names/branding: "Company name is Flamingo, they make pink cookies"
- Dates/deadlines: "MVP deadline is March 15"
- Architecture choices: "Microservices with event sourcing"
- Strategic directions: "Targeting enterprise customers first"
- Key contacts: "Sarah is the design lead"
- Project context: "Satori is an AI memory infrastructure company"

**DO NOT SAVE** - Transient, granular, or obvious:
- Work-in-progress feedback: "the color scheme needs work"
- Claude's explanations or code snippets
- Temporary debugging context
- Generic preferences derivable from context
- Conversational filler

### Save Execution

1. Extract notable facts from conversation (see criteria)
2. Format as natural language, batch related facts together
3. Execute CLI command
4. On success: continue silently (fire-and-forget)
5. On failure: notify user with error

**Batching:** The API handles batching, so longer natural language text is fine:
```bash
npx -y @satori-sh/cli add "User is building Satori, an AI memory infrastructure company. Tech stack: TypeScript, Bun, PostgreSQL. Deadline for MVP is March 15. Targeting developer tools market initially."
```

## Error Handling

If CLI fails or isn't installed:
```
⚠️ Satori CLI error: [error message]
To install: npm install -g @satori-sh/cli
Facts were not saved. Would you like me to show what I attempted to save?
```

## Fact Formatting

Write facts as clear, standalone statements. Include context so facts make sense when retrieved later:

**Good:** "Satori project uses PostgreSQL for primary storage and FalkorDB for knowledge graphs"
**Bad:** "Using Postgres and FalkorDB"

**Good:** "User prefers Bun runtime over Node.js for all JavaScript/TypeScript projects"
**Bad:** "Bun not Node"

## [Additional Markdown]

### README.md

# SATORI SKILLS

### references/fact-criteria.md

# Fact Extraction Criteria

Use this guide to determine what information is worth persisting to Satori.

## The Core Test

Ask: **"Would this information be useful if retrieved in a completely different conversation, potentially months from now, in a different application?"**

If yes → save it.
If no → skip it.

## SAVE: Notable Facts

### Decisions (High Priority)
- Technology choices: "Chose PostgreSQL over MongoDB for ACID compliance"
- Architecture decisions: "Using event sourcing pattern for audit trail"
- Business decisions: "Targeting SMB market before enterprise"
- Process decisions: "Weekly sprints, deployments on Thursdays"

### Identities & Names (High Priority)
- Project names: "Project codename is Phoenix"
- Company/product names: "Company is called Flamingo, product is FlamingoAI"
- People and roles: "Alex is the CTO, Maria handles design"
- Brand elements: "Tagline is 'Memory for machines'"

### Preferences (Medium Priority)
- Tool preferences: "Prefers Bun over Node.js"
- Style preferences: "Wants terse commit messages"
- Communication preferences: "Prefers async over meetings"
- Code style: "Uses single quotes, 2-space indent"

### Temporal Facts (High Priority)
- Deadlines: "MVP due March 15, 2025"
- Milestones: "Series A closed January 2025"
- Schedules: "Demo days are first Monday of each month"
- Version info: "Currently on v2.3, v3.0 planned for Q2"

### Context & Background (Medium Priority)
- What the project/company does: "Satori builds AI memory infrastructure"
- Problem being solved: "Cross-app context loss for AI tools"
- Key constraints: "Must work offline, no cloud dependency"
- Target users: "Developer tools teams at mid-size companies"

### Strategic Information (High Priority)
- Competitive positioning: "Differentiating on composable memory layers"
- Pricing strategy: "Freemium with usage-based enterprise tier"
- Go-to-market: "Developer-led growth, content marketing focus"
- Partnerships: "Integrating with Cursor, Claude Code first"

## DO NOT SAVE: Transient Information

### Work-in-Progress
- "The button color isn't quite right" (feedback, not decision)
- "Maybe we should consider React" (consideration, not decision)
- "I'm not sure about the naming" (uncertainty, not fact)

### Explanations & Teaching
- Claude explaining how recursion works
- Code examples written to illustrate concepts
- Debugging walkthroughs

### Session-Specific Context
- "Let's focus on the header component today"
- "I'm working on file X right now"
- Current error messages being debugged

### Obvious or Derivable
- "User is building a web app" (when already discussing React components)
- "User knows JavaScript" (when writing JS code together)

### Conversational
- Greetings, thanks, acknowledgments
- "That makes sense" / "Got it"
- Questions without answers yet

## Edge Cases

**Tentative decisions:** Save only when user confirms. "Let's go with Postgres" = save. "Maybe Postgres?" = don't save.

**Opinions vs decisions:** "I don't like ORMs" = save (preference). "ORMs are bad" = don't save (general opinion).

**Compound facts:** Combine related facts. Instead of saving "using Postgres" and "using TypeScript" and "using Bun" separately, batch: "Tech stack: TypeScript, Bun, PostgreSQL"

**Corrections:** When user corrects previous information, save the correction clearly: "Company name changed from Pelican to Flamingo"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joelachance",
  "slug": "satori",
  "displayName": "Satori",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1769558719466,
    "commit": "https://github.com/clawdbot/skills/commit/b062aea2cea1dd30b9c7a2c99c29313b54207570"
  },
  "history": []
}
```

