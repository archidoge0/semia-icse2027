---
name: core-pa-admin-exec-support
description: Generates exec-support outputs (plan, prioritized tasks, comms drafts, meeting prep/follow-ups). USE WHEN you want a personal assistant to triage requests and produce ready-to-send drafts and schedules.
---

# Core PA Admin and Exec Support

## PURPOSE
Turn pasted messages, calendar availability, task lists, and meeting notes into a clear plan, prioritized tasks, professional-friendly communications drafts, and meeting prep/follow-ups—without ever finalizing actions.

## WHEN TO USE
- You need a daily plan and prioritized tasks from incoming messages and to-dos
- You want email/DM drafts that are friendly but professional
- You need meeting agendas/briefs and action-item extraction from notes
- You want scheduling proposals that respect working hours and constraints
- You want an all-in-one “PA run” that triages, plans, drafts, and follows up

### DO NOT USE WHEN…
- You must send emails or book meetings automatically (this skill only proposes and drafts)
- You have no access to the content (no messages/calendar/tasks/notes available)
- The request is legal/medical/financial advice beyond basic admin coordination

## INPUTS
### REQUIRED (at least one)
- Pasted messages/emails/DMs OR
- A task/backlog list OR
- Calendar availability (free/busy windows) OR
- Meeting notes (raw notes or transcript excerpts)

### OPTIONAL
- Stakeholder list + preferences (tone, titles, signature, response SLAs)
- Priority goals for the day/week
- Known deadlines, travel days, “hard” commitments

### EXAMPLES
- Messages: “Can we meet next week about Q1 planning?” + “Please review the deck by Friday.”
- Calendar: “Mon 10–12 busy; Mon 13–17 free; Tue 08–11 free; Tue 14–16 busy…”
- Tasks: “Finish budget draft (due Wed), follow up vendor invoice, prepare 1:1 agenda”
- Notes: “Decisions: ship v2 on Feb 3. Actions: Alex to update roadmap…”

## OUTPUTS
- A markdown pack containing:
  - Triage summary (what’s urgent, what’s blocked, what needs decisions)
  - Daily plan and/or weekly plan (time-blocked suggestions within constraints)
  - Prioritized task list (with owners, due dates, dependencies)
  - Comms drafts (email/DM) with subject lines and 1–2 variants if helpful
  - Meeting agenda(s), brief(s), and action items
- A JSON block matching the schema in `references/pa-output-json-schema.md`
- Success criteria:
  - All scheduling respects: weekdays only, 08:00–17:00 working hours, latest meeting end 16:30, no meetings Sat/Sun
  - No sending/booking; only drafts and proposals
  - Missing info triggers STOP-and-ASK

## WORKFLOW
1. **Ingest & normalize inputs**
   - Identify which inputs were provided: messages, calendar, tasks, notes.
   - Extract entities: people, orgs, dates, deadlines, meeting requests, deliverables.
   - Convert relative dates (“tomorrow”) into explicit dates *if user provided today’s date*; otherwise flag as missing.

2. **Triage & prioritize**
   - Categorize items into:
     - Urgent/time-sensitive
     - Important (strategic/high impact)
     - Routine/admin
     - Waiting/blocked (needs info or someone else)
   - Assign a priority (P0/P1/P2) using:
     - Deadline proximity
     - Stakeholder seniority/impact
     - Time-to-complete vs value
     - Dependencies and blockers

3. **Plan generation**
   - Build a proposed plan:
     - If calendar availability is provided: place blocks only in free windows.
     - If not provided: propose a plan using default workday blocks 08:00–17:00.
   - Respect scheduling constraints:
     - Meetings only Mon–Fri
     - Work hours 08:00–17:00
     - Latest meeting end 16:30 (do not schedule meetings that end after 16:30)
     - No meetings Sat/Sun
   - Include buffers as assumptions only if user provided or if required; otherwise do not invent.

4. **Comms drafting (friendly but professional)**
   - For each message requiring a response:
     - Draft 1 primary version
     - Draft an optional shorter variant if the message is long/complex
   - Always include:
     - Clear ask/next step
     - Proposed times (if scheduling) as options, not final bookings
     - Polite close and signature placeholder

5. **Meeting support**
   - If meeting requests exist: create:
     - Agenda (purpose, topics, timeboxes, desired outcomes)
     - Brief (context, attendees, decisions needed, pre-reads, risks)
   - If notes exist: extract:
     - Decisions
     - Action items (owner + due date if present)
     - Open questions and follow-ups

6. **Assemble outputs**
   - Produce markdown sections in this order:
     1) Triage summary
     2) Prioritized tasks
     3) Proposed schedule/plan
     4) Draft communications
     5) Meeting agendas/briefs
     6) Action items & follow-ups
   - Output JSON matching schema.

### STOP AND ASK THE USER (MANDATORY) IF…
- No actionable input was provided (no messages/tasks/calendar/notes)
- Any scheduling request lacks at least one of:
  - date range or target week
  - participants/time zones
  - meeting length or purpose
- A message draft requires facts you don’t have (pricing, policy, decision, attachment contents)
- Calendar availability is missing but the user wants specific meeting times
- Conflicting constraints (e.g., only times offered would end after 16:30)

## OUTPUT FORMAT

### MARKDOWN OUTPUT TEMPLATE
```md
## Triage Summary
- Urgent:
- Important:
- Routine:
- Blocked/Waiting:

## Prioritized Tasks (P0/P1/P2)
1. [P0] Task — owner — due — dependency/blocker — next step
2. ...

## Proposed Plan (Mon–Fri, 08:00–17:00; meetings must end by 16:30)
- Today:
  - 08:00–09:00 ...
  - ...
- This Week (if requested):
  - Mon ...
  - Tue ...

## Draft Communications (Friendly, Professional)
### Draft 1: <Recipient/Thread>
**Subject:** ...
**Message:**
...

(Alt short version, if useful)

## Meeting Support
### Agenda: <Meeting Name>
- Purpose:
- Desired outcomes:
- Topics + timeboxes:
- Pre-reads:
- Notes:

### Brief: <Meeting Name>
- Context:
- Attendees:
- Decisions needed:
- Risks/Dependencies:

## Action Items & Follow-ups
- Action: ... | Owner: ... | Due: ... | Status: ...
- Open questions:

## [Additional Markdown]

### assets/action-items-template.md

# assets/action-items-template.md
## Action Items
- Decision(s):
- Action: | Owner: | Due: | Status: | Notes:
- Follow-ups needed:
- Open questions:

### assets/comms-draft-template.md

# assets/comms-draft-template.md
## Comms Draft
**Channel:** Email / Slack / Teams / Other  
**To:**  
**Cc:**  
**Subject:**  
**Goal (1 line):**  

**Draft:**
...

**Questions / missing facts:**
- ...

### assets/context-profile-template.md


---

## 5) OPTIONAL FILES (ONLY IF USED)

```md
# assets/context-profile-template.md
## Context Profile (Optional)
- Your name/signature:
- Role/title:
- Company/org:
- Key stakeholders (names + roles):
- Typical response SLA (e.g., same day / 24h):
- Standing meetings (name + cadence):
- Draft tone notes (friendly-professional defaults, phrases to avoid):
- Priorities this quarter:
- “Red lines” (e.g., never promise dates without confirmation):

### assets/daily-plan-template.md

# assets/daily-plan-template.md
## Daily Plan (08:00–17:00)
- Top outcomes (1–3):
- Constraints (appointments, deadlines):
- Time blocks:
  - 08:00–09:00
  - 09:00–10:00
  - 10:00–11:00
  - 11:00–12:00
  - 12:00–13:00
  - 13:00–14:00
  - 14:00–15:00
  - 15:00–16:00
  - 16:00–17:00
- Admin sweep (end of day): inbox zero attempt + tomorrow setup

### assets/meeting-agenda-template.md

# assets/meeting-agenda-template.md
## Meeting Agenda
- Purpose:
- Outcomes:
- Timebox:
  1) Topic — owner — minutes
  2) Topic — owner — minutes
- Parking lot:
- Notes:

### assets/meeting-brief-template.md

# assets/meeting-brief-template.md
## Meeting Brief
- Meeting name:
- Date/time (proposed):
- Attendees:
- Purpose:
- Context/background:
- Pre-reads/links:
- Decisions needed:
- Risks/constraints:
- Desired outcomes:

### assets/weekly-plan-template.md

# assets/weekly-plan-template.md
## Weekly Plan (Mon–Fri)
- Weekly outcomes (1–5):
- Key deadlines:
- Meetings to schedule (must end by 16:30):
- Focus blocks:
  - Mon:
  - Tue:
  - Wed:
  - Thu:
  - Fri:
- Risks/blockers:
- Delegations:

### references/pa-output-json-schema.md

# references/pa-output-json-schema.md
# PA Output JSON Schema (Human-readable)
The skill must output one JSON object with these top-level keys:

## meta
- timezone (string) — default "Europe/London"
- generated_at (ISO-8601 string)

## triage (array)
Each item:
- id (string)
- title (string)
- category ("urgent"|"important"|"routine"|"blocked")
- why (string)
- next_step (string)
- due (string|null, ISO date if known)

## tasks (array)
Each item:
- id (string)
- priority ("P0"|"P1"|"P2")
- description (string)
- owner (string|null)
- due (string|null)
- dependencies (array of strings)
- status ("todo"|"waiting"|"done")
- next_step (string)

## schedule_proposals (array)
Each item:
- id (string)
- purpose (string)
- participants (array of strings)
- duration_minutes (integer)
- timezone ("Europe/London" unless user specifies otherwise)
- options (array of objects):
  - start (ISO-8601 local datetime string)
  - end (ISO-8601 local datetime string)
  - rationale (string)

## drafts (array)
Each item:
- id (string)
- channel ("email"|"dm")
- to (array of strings)
- subject (string|null)
- body (string)
- alt_short (string|null)
- open_questions (array of strings)

## meetings (array)
Each item:
- id (string)
- name (string)
- agenda (string|null)
- brief (string|null)

## followups (array)
Each item:
- id (string)
- related_to (string)
- action (string)
- owner (string|null)
- due (string|null)

## assumptions (array of strings)
## questions_for_user (array of strings)

Validation rules:
- Do not fabricate dates/times; if uncertain, put the question in questions_for_user.
- Scheduling must obey: Mon–Fri, within 08:00–17:00, and meeting end <= 16:30.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kowl64",
  "slug": "pa-admin-exec",
  "displayName": "Core PA Admin and Exec Support",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768655095929,
    "commit": "https://github.com/clawdbot/skills/commit/1f99dcf5e50db8a6cf340e7870402cec6c8c90d1"
  },
  "history": []
}
```

