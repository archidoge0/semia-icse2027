---
name: nate-jones-second-brain
description: Set up and operate a personal knowledge system using Supabase (pgvector) and OpenRouter. Five structured tables — thoughts (inbox log), people, projects, ideas, admin — with AI-powered classification, confidence-based routing, and semantic search across all categories. Captures thoughts from any source, classifies them via LLM, routes them to the right table (the Sorter), rejects low-confidence classifications (the Bouncer), and logs everything (the Receipt). Two opinionated primitives — Supabase for persistent context architecture, OpenRouter as the AI gateway — that unlock unlimited applications on top. The foundation layer for a personal knowledge system. By Limited Edition Jonathan • natebjones.com
metadata: {"openclaw": {"requires": {"env": ["SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY", "OPENROUTER_API_KEY"]}, "homepage": "https://natebjones.com"}}
---

# Nate Jones Second Brain

When intelligence is abundant, context becomes the scarce resource. This skill is context architecture — a persistent, searchable knowledge layer that turns your agent into a personal knowledge manager.

Two opinionated primitives:

- **Supabase** — your database, and so much more. PostgreSQL + pgvector. Stores thoughts, people, projects, ideas, and tasks as structured data with vector embeddings. REST API built in. Your data, your infrastructure. Models come and go; your context persists. And once you have a Supabase project, you've unlocked the foundation for everything else you'll want to build — the Second Brain is just the beginning.
- **OpenRouter** — your AI gateway. One API key, every model. Embeddings and LLM calls for classification and routing. Swap models by changing a string. Future-proof by design.

Everything else — how you capture thoughts, how you retrieve them, what you build on top — is application layer. The skill covers the foundation.

> If the tables don't exist yet, see `{baseDir}/references/setup.md`

## Building Blocks

These are the operational concepts behind the system. Understanding them helps you operate correctly.

| Block | What It Does | Implementation |
|-------|-------------|----------------|
| **Drop Box** | One frictionless capture point | Everything goes to `thoughts` first |
| **Sorter** | AI classification + routing | LLM classifies type, then routes to structured table |
| **Form** | Consistent data contracts | Each table has a defined schema |
| **Filing Cabinet** | Source of truth per category | `people`, `projects`, `ideas`, `admin` tables |
| **Bouncer** | Confidence threshold | confidence < 0.6 = don't route, stay in inbox |
| **Receipt** | Audit trail | `thoughts` row logs what came in, where it went |
| **Tap on the Shoulder** | Proactive surfacing | Daily digest queries (application layer) |
| **Fix Button** | Agent-mediated corrections | Move records between tables on user request |

Full conceptual framework: `{baseDir}/references/concepts.md`

## Five Tables

| Table | Role | Key Fields |
|-------|------|------------|
| `thoughts` | Inbox Log / audit trail | content, embedding, metadata (type, topics, people, confidence, routed_to) |
| `people` | Relationship tracking | name (unique), context, follow_ups, tags, embedding |
| `projects` | Work tracking | name, status, next_action, notes, tags, embedding |
| `ideas` | Insight capture | title, summary, elaboration, topics, embedding |
| `admin` | Task management | name, due_date, status, notes, embedding |

Every table has semantic search via its own `match_*` function. Cross-table search via `search_all`.

## Routing Rules

When a thought is classified:

| Type | Route | Action |
|------|-------|--------|
| `person_note` | `people` | Upsert: create person or append to existing context |
| `task` | `admin` | Insert new task (status=pending) |
| `idea` | `ideas` | Insert new idea |
| `observation` | none | Stays in thoughts only |
| `reference` | none | Stays in thoughts only |

If confidence < 0.6, don't route. Leave in thoughts, tell user.

## Quick Start

### Capture a thought (full pipeline)

```bash
# 1. Embed
EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "Sarah mentioned she is thinking about leaving her job to start consulting"}' \
  | jq -c '.data[0].embedding')

# 2. Classify (run in parallel with step 1)
METADATA=$(curl -s -X POST "https://openrouter.ai/api/v1/chat/completions" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-4o-mini", "response_format": {"type": "json_object"}, "messages": [{"role": "system", "content": "Extract metadata from the captured thought. Return JSON with: type (observation/task/idea/reference/person_note), topics (1-3 tags), people (array), action_items (array), dates_mentioned (array), confidence (0-1), suggested_route (people/projects/ideas/admin/null), extracted_fields (structured data for destination table)."}, {"role": "user", "content": "Sarah mentioned she is thinking about leaving her job to start consulting"}]}' \
  | jq -r '.choices[0].message.content')

# 3. Store in thoughts (the Receipt)
curl -s -X POST "$SUPABASE_URL/rest/v1/thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d "[{\"content\": \"Sarah mentioned she is thinking about leaving her job to start consulting\", \"embedding\": $EMBEDDING, \"metadata\": $METADATA}]"

# 4. Route based on classification (if confidence >= 0.6)
```

Full pipeline with routing logic: `{baseDir}/references/ingest.md`

### Semantic search (single table)

```bash
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "career changes"}' \
  | jq -c '.data[0].embedding')

curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/match_thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 10, \"filter\": {}}"
```

### Cross-table search

```bash
curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/search_all" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 20}"
```

Returns `table_name`, `record_id`, `label`, `detail`, `similarity`, `created_at` from all tables.

### List active projects

```bash
curl -s "$SUPABASE_URL/rest/v1/projects?status=eq.active&select=name,next_action,notes&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### List pending tasks

```bash
curl -s "$SUPABASE_URL/rest/v1/admin?status=eq.pending&select=name,due_date,notes&order=due_date.asc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

## Ingest Pipeline

When content arrives from any source:

1. **Embed** the text via OpenRouter (1536-dim vector)
2. **Classify** via OpenRouter LLM (type, topics, people, confidence, suggested route)
3. **Log** in `thoughts` (the Receipt — always, regardless of routing)
4. **Bounce check** — if confidence < 0.6, stop here
5. **Route** to structured table based on type (the Sorter)
6. **Confirm** to the user what was captured and where it was filed

Full pipeline details: `{baseDir}/references/ingest.md`

## Metadata Schema

Every thought gets classified with:

| Field | Type | Values |
|-------|------|--------|
| `type` | string | `observation`, `task`, `idea`, `reference`, `person_note` |
| `topics` | string[] | 1-3 short topic tags (always at least one) |
| `people` | string[] | People mentioned (empty if none) |
| `action_items` | string[] | Implied to-dos (empty if none) |
| `dates_mentioned` | string[] | Dates in YYYY-MM-DD format (empty if none) |
| `source` | string | Where it came from: `slack`, `signal`, `cli`, `manual`, etc. |
| `confidence` | float | LLM classification confidence (0-1). The Bouncer uses this. |
| `routed_to` | string | Which table the thought was filed into (null if unrouted) |
| `routed_id` | string | UUID of the record in the destination table (null if unrouted) |

## References

- **Conceptual framework:** `{baseDir}/references/concepts.md`
- **First-time setup:** `{baseDir}/references/setup.md`
- **Database schema (SQL):** `{baseDir}/references/schema.md`
- **Ingest pipeline details:** `{baseDir}/references/ingest.md`
- **Retrieval operations:** `{baseDir}/references/retrieval.md`
- **OpenRouter API patterns:** `{baseDir}/references/openrouter.md`

## Env Vars

| Variable | Service |
|----------|---------|
| `SUPABASE_URL` | Supabase project REST base URL |
| `SUPABASE_SERVICE_ROLE_KEY` | Supabase auth (full access) |
| `OPENROUTER_API_KEY` | OpenRouter API key |

## Security Notes

**Why service_role key?** Supabase provides two keys: `anon` (public, respects RLS) and `service_role` (full access, bypasses RLS). This skill uses `service_role` because:

- This is a **single-user personal knowledge base**, not a multi-tenant app
- Your agent IS the trusted server-side component
- The RLS policy restricts access to `service_role` only — the most restrictive option
- Using the `anon` key would require loosening RLS to allow anonymous access to your thoughts, which is worse

**Data sent to OpenRouter:** All captured text (thoughts, names, action items) is sent to OpenRouter for embedding and classification. This is inherent to the design — you need AI to understand meaning. Don't capture highly sensitive information unless you accept OpenRouter's data handling policies.

**Key handling:** Store `SUPABASE_SERVICE_ROLE_KEY` and `OPENROUTER_API_KEY` securely. Never commit them to public repos. Rotate periodically. In OpenClaw, store them in `openclaw.json` under `skills.entries` or as environment variables.

---

Built by Limited Edition Jonathan • natebjones.com

## [Additional Markdown]

### references/concepts.md

# Conceptual Framework

This document teaches the philosophical foundations of the Nate Jones Second Brain system. Understanding WHY the system works this way is essential for operating it correctly.

## System Overview

The Nate Jones Second Brain is a personal knowledge database built on two primitives:
- **Supabase**: PostgreSQL + pgvector (memory layer)
- **OpenRouter**: AI gateway (compute layer)

It has 5 tables:
- `thoughts` (inbox log)
- `people` (relationship tracking)
- `projects` (work tracking)
- `ideas` (creative capture)
- `admin` (tasks and logistics)

The system follows a capture-classify-route-surface pattern. The user captures thoughts. The agent classifies and routes them. The system surfaces what matters when it matters.

---

## Building Blocks

### 1. The Drop Box

**One frictionless capture point.**

The user throws thoughts at their agent through whatever channel they use — Slack, Signal, SMS, voice, CLI. The agent receives content; everything goes to the `thoughts` table first. No decisions required from the user at capture time.

**Why this matters:** The number one reason second brains fail is they require taxonomy work at capture time. The Drop Box eliminates that. One inbox. One action. One habit.

### 2. The Sorter

**AI classification with structured routing.**

When a thought arrives, the LLM classifies it:
- What type is it? (person_note, task, idea, observation, reference)
- Who's mentioned?
- What topics?
- Any action items?
- How confident is the classification? (0-1 score)

Based on the type and confidence, the agent routes the thought to the appropriate structured table (people, projects, ideas, admin) or leaves it in thoughts if it's a general observation/reference.

**Why this matters:** Humans hate organizing. AI is excellent at routing into a small set of stable buckets. Let the system sort so the user doesn't have to.

### 3. The Form

**Each table has a defined schema — a data contract.**

The people table always has name, context, follow_ups, tags. The projects table always has name, status, next_action, notes. Consistency enables automation.

**Why this matters:** Without a consistent form, you get messy notes that can't be reliably queried, summarized, or surfaced. The form is what makes everything downstream possible — daily digests, status queries, relationship lookups. It's a contract between the system and the user's future self.

### 4. The Filing Cabinet

**The structured tables are the source of truth.**

The structured tables (people, projects, ideas, admin) are the source of truth for each category. When there's a question about what's real — what projects are active, what you promised to follow up on, what ideas you've captured — these tables have the answer.

The thoughts table is the inbox log, NOT the source of truth for structured data. Once a thought is routed to a structured table, that table owns the data. The thoughts table keeps the audit trail.

### 5. The Bouncer

**Confidence threshold.**

When the LLM classifies a thought with confidence below 0.6, DON'T route it to a structured table. Leave it in the thoughts table with `routed_to: null` and tell the user you weren't sure where to file it.

**Why this matters:** The fastest way to kill a system is to fill it with garbage. If every half-formed thought and misclassified entry ends up in the structured tables, the user stops trusting the data. The Bouncer keeps things clean enough to maintain trust. Trust is what keeps people coming back.

### 6. The Receipt

**The thoughts table IS the receipt.**

Every capture is logged there with: the original text, the classification metadata, the confidence score, where it was routed, and the ID of the destination record.

**Why this matters:** People don't abandon systems because they're imperfect. They abandon them because errors feel mysterious. The Receipt gives visibility: what came in, what the system did with it, how confident it was. Trust comes from visibility.

### 7. The Tap on the Shoulder (Application Layer)

**Proactive surfacing — the system pushing useful information at the right time.**

Daily digest of active projects + pending tasks. Weekly review of what was captured. Follow-up reminders from the people table.

The data structure supports this (query active projects, pending admin tasks, recent people follow-ups), but the delivery mechanism is application layer — the agent, a cron job, a dashboard, whatever the user builds.

**Why this matters:** Humans don't retrieve consistently. We don't wake up and search our databases. But we respond to what shows up in front of us. Build the data so a Tap on the Shoulder is easy to implement.

### 8. The Fix Button

**Agent-mediated corrections.**

When the user says "that should be a project, not a task" or "you filed Sarah wrong," the agent:
1. Finds the original record
2. Deletes it from the wrong table
3. Creates it in the right table
4. Updates the thoughts row's routed_to and routed_id

Corrections must be trivial or people won't make them. The agent IS the Fix Button.

---

## Key Principles

### Reduce the human's job to one reliable behavior

The user captures thoughts. That's it. Everything else — classification, routing, filing, embedding, confirming — is the agent + the system. If your workflow requires the human to do more than capture, you're building a self-improvement program, not a system.

### Separate memory from compute from interface

- **Memory** = Supabase (where truth lives)
- **Compute** = OpenRouter (where intelligence runs)
- **Interface** = The agent, Slack, Signal, CLI, a web dashboard (where the human interacts)

Each layer has one job. Swap any layer without touching the others. Change your interface from Signal to Slack without rebuilding your database. Swap Claude for GPT without touching your storage. This is what makes the system future-proof.

### Default to safe behavior when uncertain

When the Bouncer triggers (confidence < 0.6), don't route. Log it, flag it, ask the user. A wrong classification pollutes the database with bad data. Bad data erodes trust. Eroded trust kills the system. The safest default is: when uncertain, don't act.

### Prefer routing over organizing

Don't make users maintain structures. Let the Sorter route into a small set of stable buckets. Four structured tables (people, projects, ideas, admin) is enough for most knowledge work. Each additional category creates more decision surface. Keep it small.

### Use "next action" as the unit of execution

"Work on the website" is not an action — it's an intention. "Email Sarah to confirm the copy deadline" is an action. When classifying project-related thoughts, extract concrete next actions. If your project entries don't have concrete next steps, any digest you build will feel motivational rather than operational.

### Design for restart, not perfection

Users will fall off. They'll stop capturing for a week. That's normal. The system must be patient — don't require "catching up." Just restart. Do a brain dump, let the system sort it, and resume. The automation keeps running whether the user engages or not.

### Keep categories and fields painfully small

Four structured tables. Five to six fields each. Start simple. Stay simple until there's genuine pain that a new field would solve. "This would be cool" is not pain. "I keep losing track of X" is pain. Minimal fields mean faster entry, easier maintenance, and fewer things to go wrong. You can always add sophistication. You can't undo abandonment.

---

Built by Limited Edition Jonathan • natebjones.com

### references/ingest.md

# Ingest Pipeline

How to capture a thought from any source and route it to the right place. The pipeline is always the same regardless of where the content came from.

## Pipeline Overview

The ingest pipeline has six steps:

1. **Embed** — Generate embedding via OpenRouter (text-embedding-3-small, 1536 dims)
2. **Classify** — Extract metadata via OpenRouter LLM (gpt-4o-mini, JSON mode) — includes confidence score and routing suggestion
3. **Log** — Insert into `thoughts` table (the Receipt — always, regardless of routing outcome)
4. **Bounce check** — If confidence < 0.6, stop here. Tell user it was captured but you're not sure where to file it.
5. **Route** — Based on type, insert/upsert into the appropriate structured table (the Sorter)
6. **Confirm** — Tell the user what was captured AND where it was filed

## Step 1: Generate Embedding

Convert the thought text into a 1536-dimensional vector via OpenRouter.

```bash
curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/text-embedding-3-small",
    "input": "THE_THOUGHT_TEXT"
  }'
```

Extract `data[0].embedding` from the response.

## Step 2: Extract Metadata

Use an LLM to classify the thought and determine routing. OpenRouter with `gpt-4o-mini` in JSON mode:

```bash
curl -s -X POST "https://openrouter.ai/api/v1/chat/completions" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "response_format": { "type": "json_object" },
    "messages": [
      {
        "role": "system",
        "content": "Extract metadata from the user'\''s captured thought. Return JSON with:\n- \"type\": one of \"observation\", \"task\", \"idea\", \"reference\", \"person_note\"\n- \"topics\": array of 1-3 short topic tags (always at least one)\n- \"people\": array of people mentioned (empty if none)\n- \"action_items\": array of implied to-dos (empty if none)\n- \"dates_mentioned\": array of dates YYYY-MM-DD (empty if none)\n- \"confidence\": float 0-1 indicating how confident you are in the classification\n- \"suggested_route\": one of \"people\", \"projects\", \"ideas\", \"admin\", or null if observation/reference\n- \"extracted_fields\": object with structured data for the destination table (see below)\n\nFor person_note: extracted_fields = {\"person_name\": \"...\", \"context_update\": \"...\", \"follow_up\": \"...\" (optional)}\nFor task: extracted_fields = {\"task_name\": \"...\", \"due_date\": \"YYYY-MM-DD\" (optional), \"notes\": \"...\" (optional)}\nFor idea: extracted_fields = {\"title\": \"...\", \"summary\": \"...\", \"topics\": [...]}\nFor observation/reference: extracted_fields = null\n\nOnly extract what'\''s explicitly there. When unsure of the type, use \"observation\" with a lower confidence score."
      },
      {
        "role": "user",
        "content": "THE_THOUGHT_TEXT"
      }
    ]
  }'
```

Extract `choices[0].message.content` and parse as JSON.

### Expected Response Format

```json
{
  "type": "person_note",
  "topics": ["career", "consulting"],
  "people": ["Sarah"],
  "action_items": ["Follow up with Sarah about consulting"],
  "dates_mentioned": [],
  "confidence": 0.92,
  "suggested_route": "people",
  "extracted_fields": {
    "person_name": "Sarah",
    "context_update": "Thinking about leaving her job to start a consulting business",
    "follow_up": "Ask about her consulting plans next time"
  }
}
```

### Fallback on Parse Failure

If JSON parsing fails:

```json
{
  "type": "observation",
  "topics": ["uncategorized"],
  "confidence": 0.3,
  "suggested_route": null,
  "extracted_fields": null
}
```

## Steps 1 & 2 Run in Parallel

The embedding and metadata extraction are independent — run them concurrently for speed. Both calls take the same input text and produce independent outputs that get combined in Step 3.

## Step 3: Log in thoughts (The Receipt)

Always insert into `thoughts` first. This is the Receipt — proof that the thought was captured, regardless of what happens next.

```bash
curl -s -X POST "$SUPABASE_URL/rest/v1/thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d '[{
    "content": "THE_THOUGHT_TEXT",
    "embedding": [EMBEDDING_VECTOR],
    "metadata": {
      "type": "person_note",
      "topics": ["career", "consulting"],
      "people": ["Sarah"],
      "action_items": ["Follow up with Sarah about consulting"],
      "dates_mentioned": [],
      "source": "signal",
      "confidence": 0.92,
      "suggested_route": "people"
    }
  }]'
```

Always include a `source` field in metadata to track where the thought came from. Capture the thought UUID from the response for later routing updates.

## Step 4: Bounce Check (The Bouncer)

If `confidence < 0.6`, stop here. The thought is saved in the inbox (thoughts table) but not routed anywhere else.

Tell the user:

```
Captured as *observation* (confidence: 0.4)
I wasn't confident enough to file this anywhere specific. It's saved in your inbox.
Could you clarify? Try adding a prefix: "person:", "task:", "idea:"
```

If confidence is 0.6 or higher, proceed to routing.

## Step 5: Route to Structured Tables (The Sorter)

Based on the classified type, insert or upsert into the appropriate table.

### Routing Logic

| Type | Route | Action |
|------|-------|--------|
| `person_note` | `people` | Upsert: if person exists, append to context and add follow_up. If new, create row. |
| `task` | `admin` | Insert new task with name, due_date, status='pending' |
| `idea` | `ideas` | Insert new idea with title, summary, topics |
| `observation` | none | Stays in thoughts only |
| `reference` | none | Stays in thoughts only |

### Routing to people (Upsert Pattern)

First, check if the person exists:

```bash
curl -s "$SUPABASE_URL/rest/v1/people?name=eq.Sarah&select=id,context,follow_ups" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

If the person exists, PATCH to append new context and add follow_up:

```bash
curl -s -X PATCH "$SUPABASE_URL/rest/v1/people?name=eq.Sarah" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d '{
    "context": "EXISTING_CONTEXT\n\nNEW_CONTEXT_UPDATE",
    "follow_ups": ["existing follow-up 1", "existing follow-up 2", "NEW_FOLLOW_UP"],
    "embedding": [NEW_EMBEDDING_VECTOR]
  }'
```

If the person doesn't exist, POST to create:

```bash
curl -s -X POST "$SUPABASE_URL/rest/v1/people" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d '[{
    "name": "Sarah",
    "context": "Thinking about leaving her job to start a consulting business",
    "follow_ups": ["Ask about her consulting plans next time"],
    "embedding": [EMBEDDING_VECTOR]
  }]'
```

### Routing to admin (Tasks)

Insert a new task:

```bash
curl -s -X POST "$SUPABASE_URL/rest/v1/admin" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d '[{
    "name": "Follow up with Sarah about consulting",
    "due_date": "2026-02-20",
    "status": "pending",
    "notes": "She mentioned thinking about leaving her job",
    "embedding": [EMBEDDING_VECTOR]
  }]'
```

### Routing to ideas

Insert a new idea:

```bash
curl -s -X POST "$SUPABASE_URL/rest/v1/ideas" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d '[{
    "title": "AI coaching service",
    "summary": "Use AI to provide personalized coaching at scale. Could combine ChatGPT with structured frameworks.",
    "topics": "{ai,coaching,business}",
    "embedding": [EMBEDDING_VECTOR]
  }]'
```

### About Projects

The agent doesn't auto-create projects from single thoughts. Projects are created explicitly by the user ("Start a project for the website redesign") or when the agent recognizes a pattern of related tasks/observations. The agent should suggest creating a project when appropriate.

## Embedding for Structured Tables

When inserting into a structured table, generate an embedding for semantic search. The text to embed varies by table:

| Table | Embed this text |
|-------|----------------|
| `people` | `"{name}. {context}"` |
| `projects` | `"{name}. {notes}"` |
| `ideas` | `"{title}. {summary}"` |
| `admin` | `"{name}. {notes}"` |

When updating an existing record (especially people), re-embed with the updated content.

## Updating the thoughts Row After Routing

After successful routing, update the thoughts row to record where it went:

```bash
curl -s -X PATCH "$SUPABASE_URL/rest/v1/thoughts?id=eq.THOUGHT_UUID" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "metadata": {
      "type": "person_note",
      "topics": ["career", "consulting"],
      "people": ["Sarah"],
      "action_items": ["Follow up with Sarah about consulting"],
      "dates_mentioned": [],
      "source": "signal",
      "confidence": 0.92,
      "suggested_route": "people",
      "routed_to": "people",
      "routed_id": "DESTINATION_UUID"
    }
  }'
```

## Step 6: Confirmation Messages

After successful routing, tell the user what was captured AND where it was filed:

```
Captured as *person_note* — career, consulting
Filed in: people (Sarah)
People: Sarah
Action items: Follow up about consulting plans
```

After bounce (low confidence):

```
Captured as *observation* (confidence: 0.4)
I wasn't confident enough to file this anywhere specific. It's saved in your inbox.
Could you clarify? Try adding a prefix: "person:", "task:", "idea:"
```

## Source Tags

Tag every thought with where it came from. Use these conventions:

| Source | When |
|--------|------|
| `slack` | From Slack |
| `signal` | From Signal |
| `sms` | From SMS |
| `cli` | Via CLI |
| `manual` | During conversation |
| `email` | From email |
| `voice` | Voice transcription |

Add custom sources as needed. The field is freeform text.

## Batch Ingest

For multiple thoughts at once:

1. Batch the embedding call (OpenRouter supports array input):

```bash
curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/text-embedding-3-small",
    "input": ["Thought one", "Thought two", "Thought three"]
  }'
```

Each text gets its own entry in `data[]`, matched by `index`.

2. Run metadata extraction for each thought individually (LLM calls don't batch well).

3. Insert all thought rows in one Supabase call:

```bash
curl -s -X POST "$SUPABASE_URL/rest/v1/thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d '[
    {"content": "Thought one", "embedding": [...], "metadata": {...}},
    {"content": "Thought two", "embedding": [...], "metadata": {...}},
    {"content": "Thought three", "embedding": [...], "metadata": {...}}
  ]'
```

4. Route each thought individually based on its classification.

## Error Handling

| Failure | What to do |
|---------|-----------|
| Embedding fails | Retry once. If still failing, check OpenRouter key/credits. |
| Metadata extraction fails | Use fallback: `{"type": "observation", "topics": ["uncategorized"], "confidence": 0.3}`. No routing. |
| Thoughts insert fails | Critical failure. Check SUPABASE_URL and key. Don't proceed to routing. |
| Routing insert fails | The thought is already logged (Receipt preserved). Tell user: "Captured but filing failed. I'll retry or you can tell me where it goes." |
| People upsert conflict | Use the existing person's ID. Append new context rather than overwriting. |

---

Built by Limited Edition Jonathan • natebjones.com

### references/openrouter.md

# OpenRouter API Patterns

OpenRouter is a universal AI gateway — one account, one key, access to every major model. The Second Brain uses it for two things: embeddings and metadata extraction.

Base URL: `https://openrouter.ai/api/v1`

Auth header: `Authorization: Bearer $OPENROUTER_API_KEY`

## Embeddings

Generate vector representations of text for semantic search.

**Model:** `openai/text-embedding-3-small`
**Dimensions:** 1536

### Single text

```bash
curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/text-embedding-3-small",
    "input": "Text to embed"
  }'
```

Response:

```json
{
  "data": [
    {
      "embedding": [0.0023, -0.0094, ...],
      "index": 0
    }
  ],
  "usage": {"prompt_tokens": 4, "total_tokens": 4}
}
```

Extract: `data[0].embedding`

### Batch (multiple texts)

```bash
curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/text-embedding-3-small",
    "input": ["First text", "Second text", "Third text"]
  }'
```

Each text gets its own entry in `data[]`, matched by `index`.

### Cost

~$0.02 per million tokens. For typical thoughts (20-50 words each), that's roughly 50,000 thoughts per dollar.

### Limits

- Max input: 8191 tokens per text
- For long content, summarize first, then embed the summary

## Chat Completions (Classification + Routing)

Use an LLM to classify thoughts, assess confidence, and extract structured fields for routing into the appropriate table.

**Model:** `openai/gpt-4o-mini`
**Mode:** JSON mode via `response_format`

```bash
curl -s -X POST "https://openrouter.ai/api/v1/chat/completions" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "response_format": { "type": "json_object" },
    "messages": [
      {"role": "system", "content": "YOUR_CLASSIFICATION_PROMPT"},
      {"role": "user", "content": "THE_THOUGHT_TEXT"}
    ]
  }'
```

### Classification prompt

The system prompt should instruct the LLM to return:

```
Extract metadata from the user's captured thought. Return JSON with:
- "type": one of "observation", "task", "idea", "reference", "person_note"
- "topics": array of 1-3 short topic tags (always at least one)
- "people": array of people mentioned (empty if none)
- "action_items": array of implied to-dos (empty if none)
- "dates_mentioned": array of dates YYYY-MM-DD (empty if none)
- "confidence": float 0-1 indicating how confident you are in the classification
- "suggested_route": one of "people", "projects", "ideas", "admin", or null if observation/reference
- "extracted_fields": object with structured data for the destination table (see below)

For person_note: extracted_fields = {"person_name": "...", "context_update": "...", "follow_up": "..." (optional)}
For task: extracted_fields = {"task_name": "...", "due_date": "YYYY-MM-DD" (optional), "notes": "..." (optional)}
For idea: extracted_fields = {"title": "...", "summary": "...", "topics": [...]}
For observation/reference: extracted_fields = null

Only extract what's explicitly there. When unsure of the type, use "observation" with a lower confidence score.
```

### Example response

```json
{
  "choices": [
    {
      "message": {
        "content": "{\"type\": \"person_note\", \"topics\": [\"career\", \"consulting\"], \"people\": [\"Sarah\"], \"action_items\": [\"Follow up about consulting plans\"], \"dates_mentioned\": [], \"confidence\": 0.92, \"suggested_route\": \"people\", \"extracted_fields\": {\"person_name\": \"Sarah\", \"context_update\": \"Thinking about leaving her job to start consulting\", \"follow_up\": \"Ask about consulting plans\"}}"
      }
    }
  ]
}
```

Extract: `JSON.parse(choices[0].message.content)`

### Fallback on parse failure

```json
{"type": "observation", "topics": ["uncategorized"], "confidence": 0.3, "suggested_route": null, "extracted_fields": null}
```

### Cost

~$0.15 per million input tokens, ~$0.60 per million output tokens. For classification of typical thoughts, roughly $0.10-0.30/month at 20 thoughts/day.

## Swapping Models

Because everything goes through OpenRouter, you can swap models by changing the model string:

- **Embeddings:** Change `openai/text-embedding-3-small` to any compatible embedding model. Keep dimensions consistent — if you switch to a model with different dimensions, you need to recreate the table column and re-embed existing thoughts.
- **Metadata extraction:** Change `openai/gpt-4o-mini` to any chat model. `anthropic/claude-3.5-haiku`, `google/gemini-2.0-flash`, etc. Any model that supports JSON mode works.

Browse available models at **openrouter.ai/models**.

## Common Errors

| Error | Cause | Fix |
|-------|-------|-----|
| 401 Unauthorized | Bad API key | Check `OPENROUTER_API_KEY` |
| 402 Payment Required | No credits | Add credits at openrouter.ai/credits |
| 429 Rate Limited | Too many requests | Back off and retry |
| Model not found | Typo in model string | Check exact model ID at openrouter.ai/models |

---

Built by Limited Edition Jonathan • natebjones.com

### references/retrieval.md

# Retrieval Operations

The Second Brain has five tables with both semantic search and traditional filtering.

**Tables**: `thoughts` (inbox/audit), `people` (relationships), `projects` (work), `ideas` (insights), `admin` (tasks)

**Auth headers** for all requests:
```
-H "apikey: $SUPABASE_SERVICE_ROLE_KEY"
-H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

## 1. Cross-Table Semantic Search (search_all)

Search across all tables by meaning. One query, all knowledge.

```bash
# Embed the query
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "career changes"}' \
  | jq -c '.data[0].embedding')

# Search all tables
curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/search_all" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 20}"
```

**Returns**: `table_name`, `record_id`, `label`, `detail`, `similarity`, `created_at`

**Example output**:
```json
{
  "table_name": "people",
  "record_id": "uuid...",
  "label": "Sarah",
  "detail": "Thinking about leaving her job",
  "similarity": 0.87,
  "created_at": "2026-02-10T14:30:00Z"
}
```

Use this for "show me everything about X" queries.

## 2. Per-Table Semantic Search

Each table has its own match function for focused search.

### match_thoughts

Search the inbox/audit log:

```bash
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "website redesign tasks"}' \
  | jq -c '.data[0].embedding')

curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/match_thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 10, \"filter\": {}}"
```

**Filter by metadata** (optional):
```json
{"filter": {"type": "task"}}
{"filter": {"topics": ["ai"]}}
{"filter": {"people": ["Sarah"]}}
```

### match_people

"What do I know about Sarah?" or "career mentors I've talked to":

```bash
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "career mentors"}' \
  | jq -c '.data[0].embedding')

curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/match_people" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 10}"
```

### match_projects

"Anything about the website redesign?" or "active projects related to AI":

```bash
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "website redesign"}' \
  | jq -c '.data[0].embedding')

curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/match_projects" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 10}"
```

### match_ideas

"Ideas about AI coaching" or "thoughts on creative workflow":

```bash
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "AI coaching ideas"}' \
  | jq -c '.data[0].embedding')

curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/match_ideas" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 10}"
```

### match_admin

"Tasks related to the presentation" or "follow-ups on the proposal":

```bash
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "presentation follow-ups"}' \
  | jq -c '.data[0].embedding')

curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/match_admin" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 10}"
```

### Tuning threshold

| Threshold | Behavior |
|-----------|----------|
| 0.7+ | High precision — only very close matches |
| 0.5 | Balanced — good default for most queries |
| 0.3 | Wide net — catches loose associations |

Lower the threshold if searches return no results.

## 3. People Queries

### List all people

```bash
curl -s "$SUPABASE_URL/rest/v1/people?select=name,context,follow_ups,tags&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Get specific person

```bash
curl -s "$SUPABASE_URL/rest/v1/people?name=eq.Sarah&select=*" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### People with follow-ups

```bash
curl -s "$SUPABASE_URL/rest/v1/people?select=name,context,follow_ups&follow_ups=not.is.null&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### People by tag

```bash
curl -s "$SUPABASE_URL/rest/v1/people?select=name,context,tags&tags=cs.{mentor}&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

## 4. Project Queries

### Active projects

```bash
curl -s "$SUPABASE_URL/rest/v1/projects?status=eq.active&select=name,next_action,notes&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Blocked projects

```bash
curl -s "$SUPABASE_URL/rest/v1/projects?status=eq.blocked&select=name,next_action,notes&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### All non-done projects

```bash
curl -s "$SUPABASE_URL/rest/v1/projects?status=neq.done&select=name,status,next_action,notes&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Projects with next actions

Good for daily digest:

```bash
curl -s "$SUPABASE_URL/rest/v1/projects?status=eq.active&next_action=not.is.null&select=name,next_action&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

## 5. Ideas Queries

### Recent ideas

```bash
curl -s "$SUPABASE_URL/rest/v1/ideas?select=title,summary,topics&order=created_at.desc&limit=10" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Filter by topic

```bash
curl -s "$SUPABASE_URL/rest/v1/ideas?select=title,summary,topics&topics=cs.{ai}&order=created_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Semantic search for related ideas

Use `match_ideas` (see section 2 above).

## 6. Admin (Task) Queries

### Pending tasks

```bash
curl -s "$SUPABASE_URL/rest/v1/admin?status=eq.pending&select=name,due_date,notes&order=due_date.asc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Overdue tasks

```bash
curl -s "$SUPABASE_URL/rest/v1/admin?status=neq.done&due_date=lt.2026-02-16&select=name,due_date,notes&order=due_date.asc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Tasks due this week

```bash
curl -s "$SUPABASE_URL/rest/v1/admin?due_date=gte.2026-02-16&due_date=lte.2026-02-22&select=name,due_date,status,notes&order=due_date.asc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### All open tasks sorted by due date

```bash
curl -s "$SUPABASE_URL/rest/v1/admin?status=neq.done&select=name,due_date,status,notes&order=due_date.asc.nullslast" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

## 7. Inbox Log (Thoughts) Queries

### Recent captures

```bash
curl -s "$SUPABASE_URL/rest/v1/thoughts?select=content,metadata,created_at&order=created_at.desc&limit=10" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Unrouted thoughts

Thoughts that haven't been filed into people/projects/ideas/admin yet:

```bash
curl -s "$SUPABASE_URL/rest/v1/thoughts?select=content,metadata,created_at&metadata->>routed_to=is.null&order=created_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Filter by type

```bash
curl -s "$SUPABASE_URL/rest/v1/thoughts?select=content,metadata,created_at&metadata->>type=eq.task&order=created_at.desc&limit=10" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Filter by topic

```bash
curl -s "$SUPABASE_URL/rest/v1/thoughts?select=content,metadata,created_at&metadata->topics=cs.[\"ai\"]&order=created_at.desc&limit=10" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Filter by person

```bash
curl -s "$SUPABASE_URL/rest/v1/thoughts?select=content,metadata,created_at&metadata->people=cs.[\"Sarah\"]&order=created_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### Semantic search with filter

Use `match_thoughts` with the `filter` parameter (see section 2 above).

## 8. Daily Digest Query Pattern

Build a daily digest by querying multiple tables in sequence:

**1. Active projects with next actions**:
```bash
curl -s "$SUPABASE_URL/rest/v1/projects?status=eq.active&next_action=not.is.null&select=name,next_action&order=updated_at.desc"
```

**2. Overdue or due-today admin tasks**:
```bash
TODAY=$(date +%Y-%m-%d)
curl -s "$SUPABASE_URL/rest/v1/admin?status=neq.done&due_date=lte.$TODAY&select=name,due_date,notes&order=due_date.asc"
```

**3. People with follow-ups**:
```bash
curl -s "$SUPABASE_URL/rest/v1/people?follow_ups=not.is.null&select=name,context,follow_ups&order=updated_at.desc&limit=5"
```

**4. Unrouted thoughts**:
```bash
curl -s "$SUPABASE_URL/rest/v1/thoughts?metadata->>routed_to=is.null&select=content,metadata,created_at&order=created_at.desc&limit=10"
```

Combine these into a single briefing.

## 9. Stats

### Count per table

Use `HEAD` with `Prefer: count=exact`:

```bash
# Thoughts count
curl -s "$SUPABASE_URL/rest/v1/thoughts?select=*" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Prefer: count=exact" \
  -I 2>&1 | grep -i content-range

# People count
curl -s "$SUPABASE_URL/rest/v1/people?select=*" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Prefer: count=exact" \
  -I 2>&1 | grep -i content-range

# Projects count
curl -s "$SUPABASE_URL/rest/v1/projects?select=*" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Prefer: count=exact" \
  -I 2>&1 | grep -i content-range

# Ideas count
curl -s "$SUPABASE_URL/rest/v1/ideas?select=*" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Prefer: count=exact" \
  -I 2>&1 | grep -i content-range

# Admin count
curl -s "$SUPABASE_URL/rest/v1/admin?select=*" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Prefer: count=exact" \
  -I 2>&1 | grep -i content-range
```

The `content-range` header returns `0-0/TOTAL`.

### Project status breakdown

```bash
curl -s "$SUPABASE_URL/rest/v1/projects?select=status" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  | jq -r '.[].status' | sort | uniq -c
```

### Task status breakdown

```bash
curl -s "$SUPABASE_URL/rest/v1/admin?select=status" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  | jq -r '.[].status' | sort | uniq -c
```

### Most mentioned people

```bash
curl -s "$SUPABASE_URL/rest/v1/thoughts?select=metadata" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  | jq -r '.[].metadata.people[]?' | sort | uniq -c | sort -rn
```

## 10. Supabase REST Filter Reference

| Operator | Syntax | Meaning |
|----------|--------|---------|
| `eq` | `field=eq.value` | Equals |
| `neq` | `field=neq.value` | Not equals |
| `gt` | `field=gt.value` | Greater than |
| `gte` | `field=gte.value` | Greater than or equal |
| `lt` | `field=lt.value` | Less than |
| `lte` | `field=lte.value` | Less than or equal |
| `cs` | `field=cs.value` | Contains (arrays) |
| `is` | `field=is.null` | Is null |
| `not.is` | `field=not.is.null` | Is not null |
| `->>` | `metadata->>key=eq.value` | JSONB text access |
| `->` | `metadata->key=cs.value` | JSONB sub-object/array |

**Combining filters**: Use `&` to stack filters:
```
?status=eq.active&due_date=gte.2026-02-16&order=due_date.asc
```

**Ordering**:
- `order=field.asc` — ascending
- `order=field.desc` — descending
- `order=field.asc.nullslast` — nulls at the end

---

Built by Limited Edition Jonathan • natebjones.com

### references/schema.md

# Database Schema

Run these SQL blocks in the Supabase **SQL Editor**. Each block can be run as a separate query.

> **Prerequisite:** Enable the pgvector extension first (Database > Extensions > pgvector ON).

## 1. Shared trigger function

This trigger auto-updates the `updated_at` timestamp on every row edit. All tables use it.

```sql
create or replace function update_updated_at()
returns trigger as $$
begin
  new.updated_at = now();
  return new;
end;
$$ language plpgsql;
```

## 2. The thoughts table (Inbox Log)

Everything lands here first. This is the audit trail — the Receipt. Every captured thought is logged with its embedding, classification metadata, confidence score, and where it was routed.

```sql
create table thoughts (
  id uuid default gen_random_uuid() primary key,
  content text not null,
  embedding vector(1536),
  metadata jsonb default '{}'::jsonb,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create index on thoughts using hnsw (embedding vector_cosine_ops);
create index on thoughts using gin (metadata);
create index on thoughts (created_at desc);

create trigger thoughts_updated_at
  before update on thoughts
  for each row
  execute function update_updated_at();
```

### Metadata schema

The `metadata` JSONB column stores:

| Field | Type | Values |
|-------|------|--------|
| `type` | string | `observation`, `task`, `idea`, `reference`, `person_note` |
| `topics` | string[] | 1-3 short topic tags (always at least one) |
| `people` | string[] | People mentioned (empty if none) |
| `action_items` | string[] | Implied to-dos (empty if none) |
| `dates_mentioned` | string[] | Dates in YYYY-MM-DD format (empty if none) |
| `source` | string | Where it came from: `slack`, `signal`, `cli`, `manual`, etc. |
| `confidence` | float | LLM classification confidence (0-1). The Bouncer uses this. |
| `routed_to` | string | Which table the thought was filed into (`people`, `projects`, `ideas`, `admin`, or null if unrouted) |
| `routed_id` | string | UUID of the record in the destination table (null if unrouted) |

## 3. The people table

Relationship tracking. Each person gets one row that accumulates context over time. When the user mentions someone new, create a row. When they mention someone again, update the existing row with new context.

```sql
create table people (
  id uuid default gen_random_uuid() primary key,
  name text not null unique,
  context text default '',
  follow_ups jsonb default '[]'::jsonb,
  tags text[] default '{}',
  embedding vector(1536),
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create index on people using hnsw (embedding vector_cosine_ops);
create index on people (name);
create index on people (created_at desc);

create trigger people_updated_at
  before update on people
  for each row
  execute function update_updated_at();
```

### Column reference

| Column | Type | Notes |
|--------|------|-------|
| `name` | TEXT (unique) | Person's name. Used for upsert matching. |
| `context` | TEXT | How you know them, what they do, accumulated notes. Append new info over time. |
| `follow_ups` | JSONB array | Things to remember for next conversation. `[{"item": "Ask about college apps", "added": "2026-02-10"}]` |
| `tags` | TEXT[] | Freeform tags: `{"colleague", "investor", "friend"}` |
| `embedding` | VECTOR(1536) | Embedding of name + context for semantic search. Re-embed when context changes significantly. |

## 4. The projects table

Active work tracking. Each project has a status and a concrete next action — not a vague intention, but something executable.

```sql
create table projects (
  id uuid default gen_random_uuid() primary key,
  name text not null,
  status text default 'active' check (status in ('active', 'waiting', 'blocked', 'someday', 'done')),
  next_action text default '',
  notes text default '',
  tags text[] default '{}',
  embedding vector(1536),
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create index on projects using hnsw (embedding vector_cosine_ops);
create index on projects (status);
create index on projects (created_at desc);

create trigger projects_updated_at
  before update on projects
  for each row
  execute function update_updated_at();
```

### Column reference

| Column | Type | Notes |
|--------|------|-------|
| `name` | TEXT | Project name |
| `status` | TEXT | One of: `active`, `waiting`, `blocked`, `someday`, `done` |
| `next_action` | TEXT | The concrete next step. "Email Sarah" not "work on website." |
| `notes` | TEXT | Accumulated project notes |
| `tags` | TEXT[] | Freeform tags |
| `embedding` | VECTOR(1536) | Embedding of name + notes for semantic search |

## 5. The ideas table

Captured insights, angles, concepts worth developing. Lightweight — a title, a summary, and optional elaboration.

```sql
create table ideas (
  id uuid default gen_random_uuid() primary key,
  title text not null,
  summary text default '',
  elaboration text default '',
  topics text[] default '{}',
  embedding vector(1536),
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create index on ideas using hnsw (embedding vector_cosine_ops);
create index on ideas using gin (topics);
create index on ideas (created_at desc);

create trigger ideas_updated_at
  before update on ideas
  for each row
  execute function update_updated_at();
```

### Column reference

| Column | Type | Notes |
|--------|------|-------|
| `title` | TEXT | Short name for the idea |
| `summary` | TEXT | One-liner that captures the core insight |
| `elaboration` | TEXT | Deeper notes, connections, implications |
| `topics` | TEXT[] | Topic tags: `{"ai", "productivity"}` |
| `embedding` | VECTOR(1536) | Embedding of title + summary for semantic search |

## 6. The admin table

Tasks with due dates. Things that need to get done — errands, emails, calls, deadlines.

```sql
create table admin (
  id uuid default gen_random_uuid() primary key,
  name text not null,
  due_date date,
  status text default 'pending' check (status in ('pending', 'in_progress', 'done')),
  notes text default '',
  embedding vector(1536),
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create index on admin using hnsw (embedding vector_cosine_ops);
create index on admin (status);
create index on admin (due_date);
create index on admin (created_at desc);

create trigger admin_updated_at
  before update on admin
  for each row
  execute function update_updated_at();
```

### Column reference

| Column | Type | Notes |
|--------|------|-------|
| `name` | TEXT | What needs to be done |
| `due_date` | DATE | When it's due (null if no deadline) |
| `status` | TEXT | One of: `pending`, `in_progress`, `done` |
| `notes` | TEXT | Additional context |
| `embedding` | VECTOR(1536) | Embedding of name + notes for semantic search |

## 7. Semantic search functions

### match_thoughts (Inbox Log search)

```sql
create or replace function match_thoughts(
  query_embedding vector(1536),
  match_threshold float default 0.7,
  match_count int default 10,
  filter jsonb default '{}'::jsonb
)
returns table (
  id uuid,
  content text,
  metadata jsonb,
  similarity float,
  created_at timestamptz
)
language plpgsql
as $$
begin
  return query
  select
    t.id,
    t.content,
    t.metadata,
    1 - (t.embedding <=> query_embedding) as similarity,
    t.created_at
  from thoughts t
  where 1 - (t.embedding <=> query_embedding) > match_threshold
    and (filter = '{}'::jsonb or t.metadata @> filter)
  order by t.embedding <=> query_embedding
  limit match_count;
end;
$$;
```

### match_people

```sql
create or replace function match_people(
  query_embedding vector(1536),
  match_threshold float default 0.5,
  match_count int default 10
)
returns table (
  id uuid,
  name text,
  context text,
  follow_ups jsonb,
  tags text[],
  similarity float,
  created_at timestamptz
)
language plpgsql
as $$
begin
  return query
  select
    p.id, p.name, p.context, p.follow_ups, p.tags,
    1 - (p.embedding <=> query_embedding) as similarity,
    p.created_at
  from people p
  where p.embedding is not null
    and 1 - (p.embedding <=> query_embedding) > match_threshold
  order by p.embedding <=> query_embedding
  limit match_count;
end;
$$;
```

### match_projects

```sql
create or replace function match_projects(
  query_embedding vector(1536),
  match_threshold float default 0.5,
  match_count int default 10
)
returns table (
  id uuid,
  name text,
  status text,
  next_action text,
  notes text,
  tags text[],
  similarity float,
  created_at timestamptz
)
language plpgsql
as $$
begin
  return query
  select
    pr.id, pr.name, pr.status, pr.next_action, pr.notes, pr.tags,
    1 - (pr.embedding <=> query_embedding) as similarity,
    pr.created_at
  from projects pr
  where pr.embedding is not null
    and 1 - (pr.embedding <=> query_embedding) > match_threshold
  order by pr.embedding <=> query_embedding
  limit match_count;
end;
$$;
```

### match_ideas

```sql
create or replace function match_ideas(
  query_embedding vector(1536),
  match_threshold float default 0.5,
  match_count int default 10
)
returns table (
  id uuid,
  title text,
  summary text,
  elaboration text,
  topics text[],
  similarity float,
  created_at timestamptz
)
language plpgsql
as $$
begin
  return query
  select
    i.id, i.title, i.summary, i.elaboration, i.topics,
    1 - (i.embedding <=> query_embedding) as similarity,
    i.created_at
  from ideas i
  where i.embedding is not null
    and 1 - (i.embedding <=> query_embedding) > match_threshold
  order by i.embedding <=> query_embedding
  limit match_count;
end;
$$;
```

### match_admin

```sql
create or replace function match_admin(
  query_embedding vector(1536),
  match_threshold float default 0.5,
  match_count int default 10
)
returns table (
  id uuid,
  name text,
  due_date date,
  status text,
  notes text,
  similarity float,
  created_at timestamptz
)
language plpgsql
as $$
begin
  return query
  select
    a.id, a.name, a.due_date, a.status, a.notes,
    1 - (a.embedding <=> query_embedding) as similarity,
    a.created_at
  from admin a
  where a.embedding is not null
    and 1 - (a.embedding <=> query_embedding) > match_threshold
  order by a.embedding <=> query_embedding
  limit match_count;
end;
$$;
```

### search_all (cross-table search)

Search across all five tables at once. Returns unified results with a `table_name` column.

```sql
create or replace function search_all(
  query_embedding vector(1536),
  match_threshold float default 0.5,
  match_count int default 20
)
returns table (
  table_name text,
  record_id uuid,
  label text,
  detail text,
  similarity float,
  created_at timestamptz
)
language plpgsql
as $$
begin
  return query
  (
    select 'thoughts'::text, t.id, t.metadata->>'type', t.content,
      1 - (t.embedding <=> query_embedding), t.created_at
    from thoughts t
    where t.embedding is not null
      and 1 - (t.embedding <=> query_embedding) > match_threshold
  )
  union all
  (
    select 'people'::text, p.id, p.name, p.context,
      1 - (p.embedding <=> query_embedding), p.created_at
    from people p
    where p.embedding is not null
      and 1 - (p.embedding <=> query_embedding) > match_threshold
  )
  union all
  (
    select 'projects'::text, pr.id, pr.name, pr.notes,
      1 - (pr.embedding <=> query_embedding), pr.created_at
    from projects pr
    where pr.embedding is not null
      and 1 - (pr.embedding <=> query_embedding) > match_threshold
  )
  union all
  (
    select 'ideas'::text, i.id, i.title, i.summary,
      1 - (i.embedding <=> query_embedding), i.created_at
    from ideas i
    where i.embedding is not null
      and 1 - (i.embedding <=> query_embedding) > match_threshold
  )
  union all
  (
    select 'admin'::text, a.id, a.name, a.notes,
      1 - (a.embedding <=> query_embedding), a.created_at
    from admin a
    where a.embedding is not null
      and 1 - (a.embedding <=> query_embedding) > match_threshold
  )
  order by similarity desc
  limit match_count;
end;
$$;
```

## 8. Row Level Security

Lock all tables to service_role access only.

```sql
alter table thoughts enable row level security;
alter table people enable row level security;
alter table projects enable row level security;
alter table ideas enable row level security;
alter table admin enable row level security;

create policy "Service role full access" on thoughts for all using (auth.role() = 'service_role');
create policy "Service role full access" on people for all using (auth.role() = 'service_role');
create policy "Service role full access" on projects for all using (auth.role() = 'service_role');
create policy "Service role full access" on ideas for all using (auth.role() = 'service_role');
create policy "Service role full access" on admin for all using (auth.role() = 'service_role');
```

## Table Summary

| Table | Role | Semantic Search | Key Indexes |
|-------|------|-----------------|-------------|
| `thoughts` | Inbox Log / audit trail | `match_thoughts` | HNSW, GIN (metadata), B-tree (created_at) |
| `people` | Relationship tracking | `match_people` | HNSW, B-tree (name, created_at) |
| `projects` | Work tracking | `match_projects` | HNSW, B-tree (status, created_at) |
| `ideas` | Insight capture | `match_ideas` | HNSW, GIN (topics), B-tree (created_at) |
| `admin` | Task management | `match_admin` | HNSW, B-tree (status, due_date, created_at) |
| *all* | Cross-table search | `search_all` | Uses indexes above |

---

Built by Limited Edition Jonathan • natebjones.com

### references/setup.md

# First-Time Setup

Get the two primitives running: Supabase (your database) and OpenRouter (your AI gateway).

## 1. Supabase

### Create a project

1. Go to **supabase.com** and sign up (GitHub login is fastest)
2. Click **New Project** in the dashboard
3. Pick your organization (default is fine)
4. Set a project name (e.g. `second-brain`)
5. Generate a strong **database password** — save it somewhere safe
6. Pick the **region** closest to you
7. Click **Create new project** — wait 1-2 minutes

### Save your credentials

You need two values. Find them at **Settings > API** in the Supabase dashboard:

| Credential | Where to find it |
|------------|-----------------|
| **Project URL** | Listed at the top as "URL" |
| **Service role key** | Under "Project API keys" — click reveal |

These become your `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` env vars.

> Treat the service role key like a password. Anyone with it has full access to your data.

### Enable pgvector

In the Supabase dashboard: **Database > Extensions** > search for "vector" > flip **pgvector ON**.

### Create the schema

Open **SQL Editor > New query** and run the SQL blocks from `{baseDir}/references/schema.md`. Run them in order — eight sections:

1. Shared `update_updated_at()` trigger function
2. The `thoughts` table (Inbox Log) with indexes and trigger
3. The `people` table with indexes and trigger
4. The `projects` table with indexes and trigger
5. The `ideas` table with indexes and trigger
6. The `admin` table with indexes and trigger
7. All semantic search functions (`match_thoughts`, `match_people`, `match_projects`, `match_ideas`, `match_admin`, `search_all`)
8. Row Level Security policies for all five tables

### Verify

- **Table Editor** should show five tables: `thoughts`, `people`, `projects`, `ideas`, `admin`
- **Database > Functions** should show: `match_thoughts`, `match_people`, `match_projects`, `match_ideas`, `match_admin`, `search_all`, `update_updated_at`

## 2. OpenRouter

### Create an account

1. Go to **openrouter.ai** and sign up
2. Go to **openrouter.ai/keys**
3. Click **Create Key**, name it `second-brain`
4. Copy the key immediately — this is your `OPENROUTER_API_KEY`
5. Add **$5 in credits** under Credits (lasts months at this usage level)

### Verify

Test that your key works:

```bash
curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "test"}'
```

You should get back a JSON response with `data[0].embedding` containing a 1536-element array.

## 3. Configure env vars

Set these three environment variables wherever your agent runs:

```
SUPABASE_URL=https://YOUR_PROJECT_REF.supabase.co
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
OPENROUTER_API_KEY=your-openrouter-key
```

For OpenClaw, add them to `openclaw.json` under `skills.entries.nate-jones-second-brain.env`.

## 4. Security Notes

**Why service_role key?** Supabase has two keys: `anon` (public) and `service_role` (full access). We use `service_role` because this is a single-user personal knowledge base — your agent is the trusted server-side component. The RLS policy locks the table to service_role access only, which is the most restrictive option. Using the anon key would require opening access, which is less secure.

**Data handling:** Captured text is sent to OpenRouter for embedding and classification. Be mindful of what you capture — anything you store goes through OpenRouter's API.

**Key security:** Never commit keys to public repos. In OpenClaw, store them in `openclaw.json` under `skills.entries.nate-jones-second-brain.env`. Rotate keys periodically.

## 5. Test the full pipeline

Insert a test thought:

```bash
# 1. Get an embedding
EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "This is a test thought"}' \
  | jq -c '.data[0].embedding')

# 2. Insert into Supabase
curl -s -X POST "$SUPABASE_URL/rest/v1/thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d "[{\"content\": \"This is a test thought\", \"embedding\": $EMBEDDING, \"metadata\": {\"type\": \"observation\", \"topics\": [\"test\"], \"source\": \"setup\"}}]"
```

Check your Supabase **Table Editor > thoughts** — you should see one row.

---

Built by Limited Edition Jonathan • natebjones.com


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "justfinethanku",
  "slug": "nate-jones-second-brain",
  "displayName": "Nate Jones Second Brain",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771300087402,
    "commit": "https://github.com/openclaw/skills/commit/914e3a1e0f10d740391a20dbd24c59762fb4ed52"
  },
  "history": []
}
```

