---
name: meeting-to-action
description: Convert meeting notes or transcripts into clear summaries, decisions, and action items with owners and due dates. Use when a user asks to turn a meeting recording, transcript, or notes into a follow-up plan.
---

# Meeting to Action

## Goal
Transform meeting content into an actionable follow-up package with clear ownership and deadlines.

## Best fit
- Use when the user provides a transcript or detailed notes.
- Use when the user needs action items, decisions, and next steps.
- Use when a concise recap email or message is required.

## Not fit
- Avoid when the user wants tasks or calendar invites created automatically.
- Avoid when the transcript is missing and cannot be summarized reliably.
- Avoid when sensitive content should not be shared.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Transcript or notes.
- Participant list and roles (if available).
- Preferred due date format and timezone.
- Audience for the recap (internal or external).

## Expected output
- Short summary and key decisions.
- Action items with owners, due dates, and status.
- Open questions or risks.
- Draft follow-up message or email.

## Operational notes
- Mark any inferred owners or due dates as tentative.
- Use clear, consistent action verbs.
- Deliver drafts only; do not send or update systems.

## Security notes
- Treat meeting content as confidential.
- Avoid sharing outputs outside the user context.

## Safe mode
- Summarize and draft action items only.
- Do not create tasks, invites, or messages automatically.

## Sensitive ops
- Creating tasks, calendar events, or sending messages is out of scope.

## [Additional Markdown]

### references/auth.md

# Auth

- No auth is needed for offline transcripts.
- If calendar or task system access is requested, require explicit approval and use draft modes only.

### references/endpoints.md

# Endpoints

- Optional: transcription services or meeting platforms for read-only retrieval.
- Optional: task or calendar APIs for draft creation if explicitly allowed.
- Do not publish changes without explicit user confirmation.

### references/overview.md

# Overview

## Workflow

- Clean the transcript and split by speaker if possible.
- Extract decisions and commitments.
- Convert commitments into action items with owners and due dates.
- Draft a concise recap for the target audience.

## Action item format

- Verb first.
- One owner.
- One due date.
- Clear acceptance criteria.

### references/safety.md

# Safety

- Treat all content as confidential.
- Avoid external sharing or publishing.
- Do not send messages automatically.

### references/troubleshooting.md

# Troubleshooting

- If speakers are unknown, label as Speaker 1, Speaker 2.
- If action items are unclear, mark as needs confirmation.
- If the transcript is too long, chunk and summarize per segment.

### references/ux.md

# UX

## Intake questions

- Who is the recap audience?
- Should action items include tentative due dates if missing?
- Do you want a short or detailed recap?

## Output format

```
Summary:
- ...

Decisions:
- ...

Action items:
- Owner | Action | Due | Status

Open questions:
- ...
```

### references/webhooks.md

# Webhooks

- Optional: trigger when a recording is ready.
- Accept payloads with meeting id, transcript url, and participant list.
- Validate payloads before use.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codedao12",
  "slug": "meeting-to-action",
  "displayName": "Meeting To Action",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770630788669,
    "commit": "https://github.com/openclaw/skills/commit/ee759ba1cdbdb9f724e8c6c8633f967c98874454"
  },
  "history": []
}
```

