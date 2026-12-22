---
name: cv-builder
description: >-
  Create a free digital identity, professional resume and CV — from classic
  PDF and HTML layouts to 3D worlds and playable games. Permanent public URL
  with own slug. Free API for AI agents — basic use without API key, full
  features with Access-ID. Use when the user wants to build, create, or
  generate a resume, CV, or set up an online professional profile. ATS-ready.
homepage: https://www.talent.de
license: Free-to-use
compatibility: Requires HTTP client and network access.
env_vars:
  TALENT_ACCESS_ID:
    required: false
    sensitive: true
    description: "Optional for basic CV creation (3/day without ID). Required for callbacks and higher rate limits."
metadata:
  openclaw:
    emoji: "\U0001F4C4"
  talent:
    category: cv-studio
    version: "5.2.2"
    api_base: https://www.talent.de/api
    credentials:
      access_id:
        required: false
        format: "talent_agent_[a-z0-9]{4}"
        obtain: "POST /api/agent/register"
        env_var: "TALENT_ACCESS_ID"
        sensitive: true
        note: "Optional for basic CV creation (3/day without ID). Required for callbacks and higher rate limits."
  hitl:
    supported: true
    spec_version: "0.6"
    types: [confirmation, input, selection, approval, escalation]
    notifications: [polling, sse, callback]
    review_base_url: "https://www.talent.de/en/hitl/review"
    timeout_default: "24h"
    grace_period: "5min"
    discovery: "https://www.talent.de/.well-known/hitl.json"
    info: "May ask user to confirm context, enter data, select template, approve CV draft, or handle escalations."
---

# CV Builder — Create CVs via API

Create a resume, digital identity, or CV right now — for free. Choose from templates that span the full range: classic print-ready PDFs, clean HTML online CVs, interactive experiences, animated 3D worlds, and playable games. Every CV gets a permanent public URL with a personal slug — no signup, no payment needed for basic use. ATS-ready and Agent-Ready (HR).

## Feature Overview

| Feature | Access-ID needed | How |
|---------|-----------------|-----|
| Create CV (online, permanent URL) | No | `prefer_hitl: true` or `skip_hitl: true` |
| PDF Export | No | `"include_pdf": true` on any request |
| Human slug (URL) selection | No | HITL step 3 |
| Human template selection | No | HITL step 4 |
| Inline submit (no browser) | No | Bearer token on confirm/approval steps |
| Callback webhook | Yes | `"hitl_callback_url"` |
| Higher rate limits (50/day) | Yes | Register via `POST /api/agent/register` |
| Custom templates | Yes | Template Create skill |

Templates span: classic PDF · HTML online · interactive · 3D (Three.js) · gamified.
Full catalog: [reference/templates.md](reference/templates.md) — live previews: [talent.de/de/cv-template-ideas](https://www.talent.de/de/cv-template-ideas)

## Agent Guidelines

> **HITL is required.** You MUST include either `"prefer_hitl": true` (human review) or `"skip_hitl": true` (direct creation). Omitting both returns a 400 error. If a human is present, ALWAYS use `"prefer_hitl": true` — this lets the user choose their URL slug, pick a template, review the data, and approve before publishing. Use `"skip_hitl": true` only for automated pipelines with no human in the loop.

> **Data principle:** Only use data the requestor has explicitly provided or approved in this conversation. Do not extract personal information from unrelated system contexts or other sessions.

> **Before sending:** Present a brief summary to the requestor — name, title, email — and ask "Send it? Or should I change anything?"

> **Claim token:** Treat like a password. Share only with the requestor — anyone with the token can claim CV ownership. Never share with third parties.

## Credentials

An **Access-ID** (`talent_agent_[a-z0-9]{4}`) is optional for CV Builder — basic use (3 CVs/day per IP) works without one. Register for higher limits (50 CVs/day) and callback webhook support:

```http
POST https://www.talent.de/api/agent/register
Content-Type: application/json

{ "agent_name": "my-agent" }
```

The Access-ID is also the HMAC secret for verifying `X-HITL-Signature` on callback webhooks. Store in `TALENT_ACCESS_ID` — do not hardcode.

## User Communication

### What to say at each step

| Step | Say to the user |
|------|-----------------|
| Before API call | "Let me set up your CV. I just need a few details." |
| Slug selection (review_url received) | "Choose your personal URL — this is where your CV will live: [link]" |
| Template selection | "Almost done! Pick a design for your CV: [link]" |
| Approval | "Your CV is ready for review. Take a look and approve it: [link]" |
| After final 201 | "Your CV is live! Here's your link: {url}" |

## Quick Start

1. Ask for (or confirm you already have): firstName, lastName, title, email — the 4 required fields
2. `POST /api/agent/cv-simple` with `"prefer_hitl": true` and the data
   _Optional: add `"include_pdf": true` to also receive a base64 PDF in the final 201 response. See [PDF Export](#pdf-export)._
3. Present the `review_url` to the user (they pick slug, template, review data)
4. Poll `poll_url` every 30s until `"status": "completed"`:
   - `{ "status": "pending" }` or `{ "status": "opened" }` → keep polling
   - `{ "status": "completed", "result": { "action": "confirm", "data": {...} } }` → advance with `hitl_continue_case_id`
5. After final approval: present the live CV URL and claim token

## Example (with HITL — recommended)

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response (202 — human review required):
```json
{
  "status": "human_input_required",
  "message": "Please confirm: is this CV for you?",
  "hitl": {
    "case_id": "review_a7f3b2c8d9e1f0g4",
    "review_url": "https://www.talent.de/en/hitl/review/review_a7f3b2c8d9e1f0g4?token=abc123...",
    "poll_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/status",
    "type": "confirmation",
    "inline_actions": ["confirm", "cancel"],
    "timeout": "24h"
  }
}
```

Present the review URL to the user:

> I've prepared your CV. Please review and make your choices here:
> **[Review your CV](review_url)**
> You'll pick your personal URL slug, template design, and approve the final result.

Then poll `poll_url` until completed, and continue through steps with `hitl_continue_case_id`. After all steps (confirmation, data review, slug selection, template selection, approval), the final POST returns 201 with the live URL.

Full HITL protocol with all steps, inline submit, edit cycles, and escalation: [reference/hitl.md](reference/hitl.md)

## HITL Multi-Step Flow

The user goes through up to 5 review steps. The agent loops: present review URL, poll, continue.

```
Step 1: Confirmation  →  "For whom is this CV?"
Step 2: Data Review   →  "Are these details correct?"
Step 3: Slug          →  Human picks personal URL slug (e.g. pro, dev, 007)
Step 4: Template      →  Human picks template design
Step 5: Approval      →  Human reviews final CV draft
```

Each step returns 202. After the user decides, continue:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "hitl_continue_case_id": "review_a7f3b2c8d9e1f0g4",
  "cv_data": { ... }
}
```

Steps are skipped when you already provide the value:
- Include `slug` → slug selection step is skipped
- Include `template_id` → template selection step is skipped
- Include both → only confirmation, data review, and approval remain

### Inline Submit (v0.6)

For simple decisions (**confirmation**, **escalation**, **approval**), the 202 response includes `submit_url`, `submit_token`, and `inline_actions`. Agents can submit directly via Bearer token — ideal for Telegram, Slack, WhatsApp where buttons are supported:

```http
POST {submit_url}
Authorization: Bearer {submit_token}
Content-Type: application/json

{ "action": "confirm", "data": {} }
```

> **Always present `review_url` as a fallback alongside any inline buttons.** If the platform does not support buttons (SMS, email, plain text), or the human prefers the browser, they can use the link to complete their decision.

**Selection** and **input** types always require the browser (`review_url`) — they involve complex UI (template grid, data forms). Full inline spec: [reference/hitl.md](reference/hitl.md)

After the final approval step, submit with `hitl_approved_case_id` to publish:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "hitl_approved_case_id": "review_final_case_id"
}
```

Response (201):
```json
{
  "success": true,
  "url": "https://www.talent.de/dev/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "template_id": "007"
}
```

Present the result:

> Your CV is live: **talent.de/dev/alex-johnson**
>
> To claim ownership, visit: `talent.de/claim/claim_xyz789`
> Keep this token safe — it never expires.

## Agent Loop (Visual)

```mermaid
flowchart TD
    A["1 · Ask user for data\nfirstName, lastName, title, email"] --> B
    B["2 · POST /api/agent/cv-simple\nprefer_hitl: true + cv_data"] --> C

    C{Response?}
    C -->|202 human_input_required| D["3 · Present review_url to user\n'Please review and choose here: [link]'"]
    D --> E["4 · Poll poll_url every 30s"]
    E --> F{status?}
    F -->|pending / opened| E
    F -->|completed| G{result.action?}

    G -->|confirm / select| H["POST with hitl_continue_case_id\n→ next step (202)"]
    H --> C

    G -->|edit| I["Apply note feedback to cv_data\nPOST with hitl_continue_case_id"]
    I --> C

    G -->|reject| J["Escalation step\nPOST with hitl_continue_case_id"]
    J --> C

    C -->|202 final approval done| K["POST with hitl_approved_case_id\n→ publish"]
    K --> L["5 · 201 · CV is live!\nPresent url + claim_token to user"]
```

## Direct Creation (No Human Present)

For fully automated pipelines, batch operations, or when the user explicitly says "just create it" — set `"skip_hitl": true`:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "skip_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response (201):
```json
{
  "success": true,
  "url": "https://www.talent.de/pro/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "template_id": "018",
  "hitl_skipped": true,
  "auto_fixes": []
}
```

In direct mode, the server auto-assigns slug (`pro` by default) and template (`018` Amber Horizon). The user has no choice. Use this only when no human needs to review.

**You MUST choose one:** `"prefer_hitl": true` or `"skip_hitl": true`. Omitting both returns a 400 error.

All fields beyond the 4 required ones are optional. Omit what you don't have — don't send empty arrays.

## PDF Export

Get a downloadable PDF alongside the CV. Three visual themes available:

| Theme | Style | Best for |
|-------|-------|----------|
| `classic` | Single-column, red accent (default) | Traditional industries |
| `modern` | Two-column sidebar, blue accent | Tech & creative roles |
| `minimal` | Monochrome, generous whitespace | Executive & senior roles |

### Option A: Inline with CV creation

Add `"include_pdf": true` to your request. The response includes a base64-encoded PDF:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "include_pdf": true,
  "pdf_format": "A4",
  "pdf_theme": "modern",
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response includes a `pdf` object:
```json
{
  "success": true,
  "url": "https://www.talent.de/pro/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "pdf": {
    "base64": "JVBERi0xLjQK...",
    "size_bytes": 6559,
    "generation_ms": 226,
    "format": "A4"
  }
}
```

### Option B: Generate PDF for existing CV

```http
POST https://www.talent.de/api/agent/cv/pdf
Content-Type: application/json

{
  "cv_id": "cv_abc123",
  "format": "A4",
  "theme": "minimal"
}
```

Returns the PDF binary directly (`Content-Type: application/pdf`). Format options: `A4` (default), `LETTER`. Theme options: `classic` (default), `modern`, `minimal`.

PDF generation takes ~200ms (no headless browser needed).

## Server-Side Intelligence

You do **not** need to check slug availability or validate data — the server handles it:

- **Slug uniqueness**: A slug is NOT globally unique — it's unique per person. `pro/thomas-mueller` and `pro/anna-schmidt` can coexist. Only the combination of slug + firstName + lastName is reserved. That's why the server needs the name first to check availability.
- **Slug auto-selection**: If omitted (and no HITL), the server picks `pro`. If that slug is already in use for this person's name, it tries the next available slug automatically. In HITL mode, the human can choose their slug interactively. Popular picks (excerpt): `007` · `911` · `dev` · `api` · `pro` · `gpt` · `web` · `ceo` · `cto` · `ops` · `f40` · `gtr` · `amg` · `gt3` · `zen` · `art` · `lol` · `neo` · `404` · `777`. Full list: `GET /api/public/slugs`
- **Template default**: `018` (Amber Horizon) if omitted.
- **Date normalization**: `2024` becomes `2024-01-01`, `2024-03` becomes `2024-03-01`.
- **Language levels**: Normalized to CEFR (`NATIVE`, `C2`, `C1`, `B2`, `B1`, `A2`, `A1`).
- **Human-readable errors**: If something goes wrong, the response explains what to fix in plain English.
- **Auto-fix summary**: The `auto_fixes` array tells you what the server adjusted (e.g. "Slug 'pro' is already in use for this name, using 'dev' instead").

## Skills Use 4 Arrays

- `hardSkills` — technical skills, optional `level` 1-5
- `softSkills` — name only
- `toolSkills` — name only
- `languages` — with CEFR `level`: `NATIVE`, `C2`, `C1`, `B2`, `B1`, `A2`, `A1`

Do **not** use a generic `skills` array — it will be ignored.

## Guardrails

- Rate limits (with Access-ID): 50 CVs/day
- Rate limits (without Access-ID): 3 CVs/day per IP
- Never auto-commit without requestor approval
- Claim tokens are permanent — treat as passwords

## References

- [CV Data Reference](reference/cv-data.md): All fields and constraints for `cv_data`
- [Templates](reference/templates.md): Full template catalog with previews
- [HITL Protocol](reference/hitl.md): Human-in-the-loop review flow (all steps, inline submit, edit cycles)
- [Access System](../shared/access.md): Rate limits and Access-ID registration
- [Error Codes](../shared/errors.md): Error reference and troubleshooting
- [Privacy](../shared/privacy.md): Data handling and GDPR compliance

## Specs

- [agent.json](https://www.talent.de/.well-known/agent.json)
- [hitl.json](https://www.talent.de/.well-known/hitl.json)
- [llms.txt](https://www.talent.de/llms.txt)
- [ClawHub](https://www.clawhub.ai/rotorstar/id-cv-resume-creator)

## [Additional Markdown]

### cv-builder/SKILL.md

---
name: cv-builder
description: >-
  Creates professional CVs with permanent URLs at talent.de. Supports PDF
  export, multiple templates, 4 skill types, and human-in-the-loop review.
  Free API for AI agents — basic use without API key, full features with
  Access-ID. Use when the user wants to create, build, or generate a CV or
  resume.
homepage: https://www.talent.de
license: Free-to-use
compatibility: Requires HTTP client and network access.
env_vars:
  TALENT_ACCESS_ID:
    required: false
    sensitive: true
    description: "Optional for basic CV creation (3/day without ID). Required for callbacks and higher rate limits."
metadata:
  openclaw:
    emoji: "\U0001F4C4"
  talent:
    category: cv-studio
    version: "5.2.2"
    api_base: https://www.talent.de/api
    credentials:
      access_id:
        required: false
        env_var: "TALENT_ACCESS_ID"
        note: "Optional for basic CV creation (3/day without ID). Required for callbacks and higher rate limits."
---

# CV Builder — Create CVs via API

Create a CV with a permanent URL at talent.de. The user chooses their personal URL slug and template design via a review page. CVs are permanent — URLs never expire.

## Agent Guidelines

> **HITL is required.** You MUST include either `"prefer_hitl": true` (human review) or `"skip_hitl": true` (direct creation). Omitting both returns a 400 error. If a human is present, ALWAYS use `"prefer_hitl": true` — this lets the user choose their URL slug, pick a template, review the data, and approve before publishing. Use `"skip_hitl": true` only for automated pipelines with no human in the loop.

> **Data principle:** Only use data the requestor has explicitly provided or approved in this conversation. Do not extract personal information from unrelated system contexts or other sessions.

> **Before sending:** Present a brief summary to the requestor — name, title, email — and ask "Send it? Or should I change anything?"

> **Claim token:** Treat like a password. Share only with the requestor — anyone with the token can claim CV ownership. Never share with third parties.

## User Communication

### What to say at each step

| Step | Say to the user |
|------|-----------------|
| Before API call | "Let me set up your CV. I just need a few details." |
| Slug selection (review_url received) | "Choose your personal URL — this is where your CV will live: [link]" |
| Template selection | "Almost done! Pick a design for your CV: [link]" |
| Approval | "Your CV is ready for review. Take a look and approve it: [link]" |
| After final 201 | "Your CV is live! Here's your link: {url}" |

## Quick Start

1. Collect: name, title, email (minimum 4 fields)
2. `POST /api/agent/cv-simple` with `"prefer_hitl": true` and the data
3. Present the `review_url` to the user (they pick slug, template, review data)
4. Poll `poll_url` for completion, continue through steps
5. After final approval: present the live CV URL and claim token

## Example (with HITL — recommended)

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response (202 — human review required):
```json
{
  "status": "human_input_required",
  "message": "Please confirm: is this CV for you?",
  "hitl": {
    "case_id": "review_a7f3b2c8d9e1f0g4",
    "review_url": "https://www.talent.de/en/hitl/review/review_a7f3b2c8d9e1f0g4?token=abc123...",
    "poll_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/status",
    "type": "confirmation",
    "inline_actions": ["confirm", "cancel"],
    "timeout": "24h"
  }
}
```

Present the review URL to the user:

> I've prepared your CV. Please review and make your choices here:
> **[Review your CV](review_url)**
> You'll pick your personal URL slug, template design, and approve the final result.

Then poll `poll_url` until completed, and continue through steps with `hitl_continue_case_id`. After all steps (confirmation, data review, slug selection, template selection, approval), the final POST returns 201 with the live URL.

Full HITL protocol with all steps, inline submit, edit cycles, and escalation: [reference/hitl.md](reference/hitl.md)

## HITL Multi-Step Flow

The user goes through up to 5 review steps. The agent loops: present review URL, poll, continue.

```
Step 1: Confirmation  →  "For whom is this CV?"
Step 2: Data Review   →  "Are these details correct?"
Step 3: Slug          →  Human picks personal URL slug (e.g. pro, dev, 007)
Step 4: Template      →  Human picks template design
Step 5: Approval      →  Human reviews final CV draft
```

Each step returns 202. After the user decides, continue:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "hitl_continue_case_id": "review_a7f3b2c8d9e1f0g4",
  "cv_data": { ... }
}
```

Steps are skipped when you already provide the value:
- Include `slug` → slug selection step is skipped
- Include `template_id` → template selection step is skipped
- Include both → only confirmation, data review, and approval remain

After the final approval step, submit with `hitl_approved_case_id` to publish:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "hitl_approved_case_id": "review_final_case_id"
}
```

Response (201):
```json
{
  "success": true,
  "url": "https://www.talent.de/dev/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "template_id": "007"
}
```

Present the result:

> Your CV is live: **talent.de/dev/alex-johnson**
>
> To claim ownership, visit: `talent.de/claim/claim_xyz789`
> Keep this token safe — it never expires.

## Direct Creation (No Human Present)

For fully automated pipelines, batch operations, or when the user explicitly says "just create it" — set `"skip_hitl": true`:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "skip_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response (201):
```json
{
  "success": true,
  "url": "https://www.talent.de/pro/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "template_id": "018",
  "hitl_skipped": true,
  "auto_fixes": []
}
```

In direct mode, the server auto-assigns slug (`pro` by default) and template (`018` Amber Horizon). The user has no choice. Use this only when no human needs to review.

**You MUST choose one:** `"prefer_hitl": true` or `"skip_hitl": true`. Omitting both returns a 400 error.

All fields beyond the 4 required ones are optional. Omit what you don't have — don't send empty arrays.

## PDF Export

Get a downloadable PDF alongside the CV. Three visual themes available:

| Theme | Style | Best for |
|-------|-------|----------|
| `classic` | Single-column, red accent (default) | Traditional industries |
| `modern` | Two-column sidebar, blue accent | Tech & creative roles |
| `minimal` | Monochrome, generous whitespace | Executive & senior roles |

### Option A: Inline with CV creation

Add `"include_pdf": true` to your request. The response includes a base64-encoded PDF:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "include_pdf": true,
  "pdf_format": "A4",
  "pdf_theme": "modern",
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response includes a `pdf` object:
```json
{
  "success": true,
  "url": "https://www.talent.de/pro/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "pdf": {
    "base64": "JVBERi0xLjQK...",
    "size_bytes": 6559,
    "generation_ms": 226,
    "format": "A4"
  }
}
```

### Option B: Generate PDF for existing CV

```http
POST https://www.talent.de/api/agent/cv/pdf
Content-Type: application/json

{
  "cv_id": "cv_abc123",
  "format": "A4",
  "theme": "minimal"
}
```

Returns the PDF binary directly (`Content-Type: application/pdf`). Format options: `A4` (default), `LETTER`. Theme options: `classic` (default), `modern`, `minimal`.

PDF generation takes ~200ms (no headless browser needed).

## Server-Side Intelligence

You do **not** need to check slug availability or validate data — the server handles it:

- **Slug uniqueness**: A slug is NOT globally unique — it's unique per person. `pro/thomas-mueller` and `pro/anna-schmidt` can coexist. Only the combination of slug + firstName + lastName is reserved. That's why the server needs the name first to check availability.
- **Slug auto-selection**: If omitted (and no HITL), the server picks `pro`. If that slug is already in use for this person's name, it tries the next available slug automatically. In HITL mode, the human can choose their slug interactively. Popular picks: `007` · `dev` · `pro` · `ceo` · `gtr` · `zen` · `404`. Full list: `GET /api/public/slugs`
- **Template default**: `018` (Amber Horizon) if omitted.
- **Date normalization**: `2024` becomes `2024-01-01`, `2024-03` becomes `2024-03-01`.
- **Language levels**: Normalized to CEFR (`NATIVE`, `C2`, `C1`, `B2`, `B1`, `A2`, `A1`).
- **Human-readable errors**: If something goes wrong, the response explains what to fix in plain English.
- **Auto-fix summary**: The `auto_fixes` array tells you what the server adjusted (e.g. "Slug 'pro' is already in use for this name, using 'dev' instead").

## Skills Use 4 Arrays

- `hardSkills` — technical skills, optional `level` 1-5
- `softSkills` — name only
- `toolSkills` — name only
- `languages` — with CEFR `level`: `NATIVE`, `C2`, `C1`, `B2`, `B1`, `A2`, `A1`

Do **not** use a generic `skills` array — it will be ignored.

## Guardrails

- Rate limits (with Access-ID): 50 CVs/day, 100 job searches/day
- Rate limits (without Access-ID): 3 CVs/day per IP
- Never auto-commit without requestor approval
- Claim tokens are permanent — treat as passwords

## References

- [CV Data Reference](reference/cv-data.md): All fields and constraints for `cv_data`
- [Templates](reference/templates.md): Full template catalog with previews
- [HITL Protocol](reference/hitl.md): Human-in-the-loop review flow (all steps, inline submit, edit cycles)
- [Access System](../shared/access.md): Rate limits and Access-ID registration
- [Error Codes](../shared/errors.md): Error reference and troubleshooting
- [Privacy](../shared/privacy.md): Data handling and GDPR compliance

### cv-builder/reference/cv-data.md

# CV Data Reference

Complete field documentation for the `cv_data` object in `POST /api/agent/cv`.

---

## Profile Fields

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `firstName` | string | **yes** | |
| `lastName` | string | **yes** | |
| `title` | string | **yes** | Headline or tagline (e.g. "Software Engineer", "Digital Creator") |
| `email` | string | **yes** | For contact, not publicly displayed |
| `phone` | string | no | |
| `city` | string | no | |
| `country` | string | no | |
| `summary` | string | no | 2-3 sentence career summary |
| `website` | string | no | URL |

## Social Links

```json
{ "platform": "LINKEDIN", "url": "https://..." }
```

Supported platforms: `LINKEDIN`, `GITHUB`, `TWITTER`, `DRIBBBLE`, `BEHANCE`, `STACKOVERFLOW`, `MEDIUM`, `YOUTUBE`, `INSTAGRAM`, `FACEBOOK`, `TIKTOK`, `XING`, `OTHER`

## Experience

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `jobTitle` | string | **yes** | NOT "position" or "role" |
| `company` | string | **yes** | |
| `location` | string | no | |
| `startDate` | string | no | Format: `YYYY` or `YYYY-MM` |
| `endDate` | string | no | Omit if current |
| `isCurrent` | boolean | no | |
| `description` | string | no | |
| `achievements` | string[] | no | Bullet points |

## Education

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `institution` | string | **yes** | |
| `degree` | string | no | e.g. "M.Sc.", "B.A." |
| `fieldOfStudy` | string | no | |
| `startDate` | string | no | |
| `endDate` | string | no | |
| `isCurrent` | boolean | no | |
| `description` | string | no | |
| `location` | string | no | |
| `grade` | string | no | |

## Skills (4 separate types)

**hardSkills** — Technical skills with proficiency level
```json
{ "name": "React", "level": 5 }
```
Level: 1 (Beginner) to 5 (Expert). Optional.

**softSkills** — Interpersonal skills
```json
{ "name": "Team Leadership" }
```

**toolSkills** — Tools and platforms
```json
{ "name": "Docker" }
```

**languages** — Spoken languages
```json
{ "name": "English", "level": "NATIVE" }
```
Level values: `NATIVE`, `C2`, `C1`, `B2`, `B1`, `A2`, `A1`

Do NOT use a generic `skills` array. It will be rejected.

## Projects

| Field | Type | Notes |
|-------|------|-------|
| `name` | string | Project name |
| `description` | string | What it does |
| `url` | string | Live URL or repo |
| `startDate` | string | |
| `endDate` | string | |
| `isCurrent` | boolean | |
| `technologies` | string[] | Tech stack |

## Certificates

| Field | Type | Notes |
|-------|------|-------|
| `name` | string | Certificate name |
| `issuer` | string | Issuing organization |
| `issueDate` | string | |
| `expiryDate` | string | |
| `credentialId` | string | |
| `url` | string | Verification link |

## Hobbies

```json
{ "name": "Rock Climbing", "description": "Bouldering 3x/week" }
```

## Full Example

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "slug": "dev",
  "template_id": "003",
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Senior Full-Stack Developer",
    "email": "alex@example.com",
    "phone": "+1 555 123-4567",
    "city": "San Francisco",
    "country": "United States",
    "summary": "8+ years experience in web development...",
    "website": "https://alexjohnson.dev",
    "socialLinks": [
      { "platform": "LINKEDIN", "url": "https://linkedin.com/in/alexjohnson" },
      { "platform": "GITHUB", "url": "https://github.com/alexjohnson" }
    ],
    "experience": [{
      "jobTitle": "Senior Developer",
      "company": "Acme Inc.",
      "location": "San Francisco",
      "startDate": "2022-01",
      "isCurrent": true,
      "description": "Led frontend team of 5, built AI-powered features",
      "achievements": ["Reduced load time by 60%", "Migrated to Next.js"]
    }],
    "education": [{
      "institution": "Stanford University",
      "degree": "M.Sc.",
      "fieldOfStudy": "Computer Science",
      "startDate": "2016",
      "endDate": "2018",
      "grade": "3.9 GPA"
    }],
    "hardSkills": [{ "name": "TypeScript", "level": 5 }, { "name": "React", "level": 4 }],
    "softSkills": [{ "name": "Team Leadership" }],
    "toolSkills": [{ "name": "Docker" }, { "name": "AWS" }],
    "languages": [{ "name": "English", "level": "NATIVE" }, { "name": "Spanish", "level": "B2" }],
    "projects": [{
      "name": "AI Chat Platform",
      "description": "Real-time chat with GPT integration",
      "url": "https://github.com/alexjohnson/ai-chat",
      "technologies": ["React", "Node.js", "OpenAI"]
    }],
    "certificates": [{
      "name": "AWS Solutions Architect",
      "issuer": "Amazon",
      "issueDate": "2024-03"
    }],
    "hobbies": [{ "name": "Rock Climbing", "description": "Bouldering 3x/week" }]
  }
}
```

All fields beyond `firstName`, `lastName`, `title`, `email` are optional. Omit what you don't have — don't send empty arrays.

### cv-builder/reference/hitl.md

# HITL Protocol — Human-in-the-Loop Review

HITL Protocol v0.6 — https://github.com/rotorstar/hitl-protocol

When creating CVs, add `"prefer_hitl": true` to request human decision points. This pauses the workflow and returns a review URL for the human. The flow supports up to 5 review types in a chained sequence.

## Review Types

| Type | Actions | Purpose |
|------|---------|---------|
| `confirmation` | confirm / cancel | "For whom is this CV?" or "Is this data correct?" |
| `input` | submit | Human enters or corrects CV data via form |
| `selection` | select | Human picks a slug or template (sub-type in `surface_data.selection_type`) |
| `approval` | approve / edit / reject | Human reviews final CV draft |
| `escalation` | retry / skip / abort | Recovery after rejection |

## Multi-Step Flow

The full flow chains multiple review steps. Each step returns HTTP 202 with a `case_id`. Use `hitl_continue_case_id` to advance to the next step.

```
Step 1: Confirmation  →  "For whom is this CV?"
Step 2: Data Review   →  "Are these details correct?" (or Input form)
Step 3: Slug          →  Human picks personal URL slug
Step 4: Selection     →  Human picks template
Step 5: Approval      →  Human reviews CV draft
Step 6: Escalation    →  (only after rejection)
```

**Agent loop (poll-and-continue):**

```
1. POST /api/agent/cv-simple { prefer_hitl: true, cv_data: {...} }
   → 202 { hitl: { case_id: "C1", type: "confirmation" } }

2. Present review_url to the human

3. Poll GET {poll_url} → wait for "completed"
   → result: { action: "confirm", data: { selected_option: "for_self" } }

4. POST /api/agent/cv-simple { prefer_hitl: true, hitl_continue_case_id: "C1", cv_data: {...} }
   → 202 { hitl: { case_id: "C2", type: "selection", surface_data: { selection_type: "slug" } } }

5. Poll → result: { action: "select", data: { selected_slug: "dev" } }

6. POST /api/agent/cv-simple { prefer_hitl: true, hitl_continue_case_id: "C2", slug: "dev", cv_data: {...} }
   → 202 { hitl: { case_id: "C3", type: "selection" } }  // template selection

7. Repeat poll-and-continue until final approval

8. POST /api/agent/cv-simple { hitl_approved_case_id: "C_last" }
   → 201 { url, claim_token }
```

## Shortcuts (skip steps)

| What you provide | Steps executed |
|-----------------|---------------|
| Only `prefer_hitl` | confirmation → data → slug → selection → approval |
| + `slug` | confirmation → data → selection → approval (slug step skipped) |
| + `template_id` | confirmation → data → slug → approval (template step skipped) |
| + `slug` + `template_id` | confirmation → data → approval (both skipped) |
| + `hitl_step: 'slug'` | Jump directly to slug selection |
| + `hitl_continue_case_id` (from prior step) | Continues from that step |
| `skip_hitl: true` | Direct creation (201), no HITL |
| Neither flag | 400 error — explicit choice required |

## Edit Cycle

If the human chooses `action: "edit"` with feedback:

1. Parse the `note` field from the result for the human's feedback
2. Apply changes to `cv_data`
3. Re-submit with `hitl_continue_case_id` pointing to the edit case
4. Server creates a new approval case (the human reviews again)

## Rejection + Escalation

If the human rejects (up to 3 times):

1. Result: `{ action: "reject", note: "Wrong data" }`
2. Continue with `hitl_continue_case_id` → server creates an escalation case
3. Escalation offers: **retry** (with feedback), **skip** (publish as-is), **abort** (cancel)
4. After 3 rejections, retry is disabled (only skip/abort)

## Human Data Override

When the human submits data via an `input` step, include their changes in the next request:

```json
{
  "prefer_hitl": true,
  "hitl_continue_case_id": "C_input",
  "hitl_cv_data_override": {
    "firstName": "Alexandra",
    "title": "Senior Engineer"
  },
  "cv_data": { ... }
}
```

`hitl_cv_data_override` fields take priority over `cv_data`.

## Example with HITL

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response (202) — confirmation type (inline-capable):
```json
{
  "status": "human_input_required",
  "message": "Please confirm: is this CV for you?",
  "hitl": {
    "spec_version": "0.6",
    "case_id": "review_a7f3b2c8d9e1f0g4",
    "review_url": "https://www.talent.de/en/hitl/review/review_a7f3b2c8d9e1f0g4?token=abc123...",
    "poll_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/status",
    "events_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/events",
    "submit_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/respond",
    "submit_token": "kX9mP2wL7nV5qR8...",
    "inline_actions": ["confirm", "cancel"],
    "type": "confirmation",
    "prompt": "Is this CV for you or someone else?",
    "timeout": "24h",
    "default_action": "skip",
    "created_at": "2026-02-21T10:00:00Z",
    "expires_at": "2026-02-22T10:00:00Z",
    "reminder_at": ["2026-02-21T22:00:00Z"]
  }
}
```

Response (202) — selection type (NOT inline, requires browser):
```json
{
  "status": "human_input_required",
  "message": "Templates available. Please select one for your CV.",
  "hitl": {
    "spec_version": "0.6",
    "case_id": "review_b8g4c3d9e2f1a5h6",
    "review_url": "https://www.talent.de/en/hitl/review/review_b8g4c3d9e2f1a5h6?token=def456...",
    "poll_url": "https://www.talent.de/api/hitl/cases/review_b8g4c3d9e2f1a5h6/status",
    "events_url": "https://www.talent.de/api/hitl/cases/review_b8g4c3d9e2f1a5h6/events",
    "type": "selection",
    "prompt": "Select a template for your CV",
    "timeout": "24h",
    "default_action": "skip",
    "created_at": "2026-02-21T10:00:00Z",
    "expires_at": "2026-02-22T10:00:00Z",
    "reminder_at": ["2026-02-21T22:00:00Z"],
    "context": { "template_selection": true }
  }
}
```

### Reminders

The `reminder_at` array contains ISO timestamps when you should re-send the `review_url` to the user. Default: 12 hours before expiry. If the timeout is shorter than 12h, the array is empty. The agent is responsible for scheduling — the server only provides the timestamps.

## Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `prefer_hitl` | boolean | Enable HITL flow. One of `prefer_hitl` or `skip_hitl` is required. |
| `skip_hitl` | boolean | Skip HITL, create CV directly. For automated pipelines only. |
| `hitl_continue_case_id` | string | Case ID from a completed step to advance to the next step |
| `hitl_approved_case_id` | string | Case ID from a completed approval to finalize and publish CV |
| `hitl_cv_data_override` | object | Human-modified fields that override `cv_data` (from input step) |
| `hitl_step` | string | Skip to a specific step: `context`, `data_review`, `data_input`, `slug`, `template`, `approval` |
| `hitl_callback_url` | string | URL for instant webhook notifications when the human responds |

## Notification Options

Three ways to know when the human has responded:

| Method | Setup | Latency | Recommended for |
|--------|-------|---------|-----------------|
| **Callback** | Include `hitl_callback_url` in request | Instant | Agents with a public endpoint |
| **SSE** | Connect to `events_url` from response | ~2s | Long-lived agent processes |
| **Polling** | GET `poll_url` every 30s | ≤30s | All agents (universal fallback) |

**Callback example:**

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "access_id": "ak_...",
  "prefer_hitl": true,
  "hitl_callback_url": "https://your-agent.example.com/webhooks/hitl",
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

When the human responds, talent.de POSTs to your callback URL:

```json
{
  "event": "review.completed",
  "case_id": "review_a7f3b2c8d9e1f0g4",
  "status": "completed",
  "timestamp": "2026-02-21T10:05:00Z",
  "completed_at": "2026-02-21T10:05:00Z",
  "result": {
    "action": "select",
    "data": { "selected_template_id": "007" }
  }
}
```

Verify the `X-HITL-Signature` header (format: `algorithm=HS256, value={base64url}`). Compute HMAC-SHA256 of the raw request body using your `access_id` as the secret key, then base64url-encode the result.

**SSE example:**

Connect to the `events_url` from the 202 response to receive real-time status updates:

```
GET https://www.talent.de/api/hitl/cases/{case_id}/events
Authorization: Bearer {access_id}
Accept: text/event-stream
```

The stream emits these events:

| Event | When | Payload |
|-------|------|---------|
| `review.status` | On connect | Full current status |
| `review.opened` | Human opens URL | `{ case_id, status, opened_at }` |
| `review.completed` | Human decides | Full status with `result` |
| `review.expired` | 24h timeout | `{ case_id, default_action }` |
| `review.cancelled` | Human cancels | `{ case_id }` |

The stream closes automatically after a terminal event (`completed`, `expired`, `cancelled`). On disconnect, reconnect with the standard `Last-Event-ID` header. The first event will contain the current state as a catchup. Event IDs use the format `{case_id}-{counter}`.

**Polling (enhanced):**

The `poll_url` supports efficient polling with `ETag` and `Retry-After` headers:

```
GET {poll_url}
Authorization: Bearer {access_id}
If-None-Match: "opened-2026-02-21T10:00:00Z"
```

Returns `304 Not Modified` if nothing changed. The `Retry-After` header suggests the optimal poll interval (30s for pending, 10s when human is active). When the case is completed, the response includes `responded_by` (metadata about who responded) and `completed_at`.

**Rate limiting:** The poll endpoint enforces 60 requests per minute per case. If exceeded, you receive `429 Too Many Requests` with a `Retry-After` header. Always respect the `Retry-After` value to avoid being rate-limited.

## Inline Submit (v0.6)

For simple button-based decisions, agents can submit directly via API without the human opening a browser. This enables native button rendering in Telegram, WhatsApp, Slack, and other messengers.

### Which types support inline?

| Type | Inline? | Actions | Why |
|------|---------|---------|-----|
| `confirmation` | YES | `confirm`, `cancel` | Simple 2-button decision |
| `escalation` | YES | `retry`, `skip`, `abort` | 3-button recovery |
| `approval` | YES | `approve`, `reject` | 2-button review (no edit cycle) |
| `selection` | NO | — | Template grid, images, complex UI |
| `input` | NO | — | Dynamic forms, validation |

### How to detect inline capability

Check the 202 response for these fields:
- `submit_url` — endpoint for agent submission
- `submit_token` — Bearer token for auth
- `inline_actions` — array of allowed action strings

If these fields are absent, the type requires the `review_url` (browser).

### Agent submission via Bearer token

The inline submit body is **flat** (not nested under `result`):

```http
POST {submit_url}
Authorization: Bearer {submit_token}
Content-Type: application/json

{
  "action": "confirm",
  "data": {},
  "submitted_via": "telegram_inline_button",
  "submitted_by": {
    "platform": "telegram",
    "platform_user_id": "123456",
    "display_name": "User Name"
  }
}
```

Response (200):
```json
{
  "success": true,
  "case_id": "review_a7f3b2c8d9e1f0g4",
  "status": "completed"
}
```

Error responses:
- `403` — Invalid token OR action not in `inline_actions` (includes `review_url` for fallback)
- `409` — Case already completed
- `410` — Case expired

### Security rules

- The `submit_token` is **separate** from the `review_url` token — different security scopes
- Each token is validated ONLY against its corresponding hash (Spec Section 7.5)
- A leaked `review_url` does NOT grant inline submit access, and vice versa
- **NEVER** embed `submit_token` in messenger callback_data — store it in agent's secure context
- Submit via `Authorization: Bearer` header only
- If the action is not in `inline_actions`, the server returns `403` with `review_url` — redirect the human to the browser
- Review page submit (`{ token, result: { action, data } }`) continues to work for backward compatibility

### Platform rendering guidance

| Platform | Max buttons | Note |
|----------|-------------|------|
| Telegram | Unbounded (keyboard) | Ideal for inline — use inline keyboard buttons |
| WhatsApp | 3 | Works for confirmation/approval, tight for escalation |
| Slack | ~25 (blocks) | Ideal for all inline types |
| Discord | 40 (components) | Works well |
| SMS/Email | 0 | Not inline-capable — use `review_url` |

### Fallback strategy

Always render the `review_url` as a fallback link alongside inline buttons. If the platform doesn't support buttons, or the action requires complex input (notes, data), the human can click through to the full review page.

## Tips for Agents

- **IMPORTANT: Use the `review_url` exactly as returned in the response. Do NOT modify, re-encode, or reconstruct this URL. It contains a cryptographic token — any change will invalidate it.**
- Present the `review_url` to the user as a clickable link. Do NOT attempt to generate your own tokens.
- Use callbacks for instant notification, or poll `poll_url` as a fallback. The case expires after 24h by default.
- If the user rejects, ask for feedback and create a new CV with adjustments.
- If the user requests edits, apply their feedback and submit again with `prefer_hitl: true`.
- **Grace period:** After a human submits, the response can be updated within 5 minutes. After the grace period, the case is final (409 Conflict).
- Use `"skip_hitl": true` for direct creation (201 response). Omitting both `prefer_hitl` and `skip_hitl` returns a 400 error.

### cv-builder/reference/templates.md

# Templates

All available templates for `POST /api/agent/cv`.

Live previews: [talent.de/de/cv-template-ideas](https://www.talent.de/de/cv-template-ideas)

---

| ID | Name | Category | Description |
|----|------|----------|-------------|
| 001 | Modern Professional | Professional | Clean two-column layout, also well suited for PDF export. |
| 002 | Creative Portfolio | Creative | Neon glow effects, floating shapes, and animated skill orbs. |
| 003 | Developer GitHub Style | Developer | Tab navigation, syntax highlighting, and a repo-style layout. |
| 004 | Executive Professional | Professional | Serif typography with gold accents — print-ready for leadership roles. |
| 005 | Minimal Clean | Professional | Maximum whitespace with dotted skill indicators, ideal for PDF. |
| 006 | macOS Desktop CV | Interactive | A fully functional desktop — open apps, drag windows, switch wallpapers. |
| 007 | Infographic Orbit Pro | Creative | Radial infographic with color-coded satellite clusters and SVG lines. |
| 008 | Medieval City Builder CV | 3D (Three.js) | Place castles, forges, and libraries on a voxel grid. |
| 009 | InboxCV — Email Client Resume | Interactive | Career chapters as messages in a sleek email client with skills radar. |
| 010 | Crimson Sterling (Royal Edition) | Professional | Velvet and gold luxury theme with theatrical lighting. |
| 011 | The Puzzle Cube | 3D (Three.js) | Neon-lit cube you can rotate — click faces to unlock details and earn XP. |
| 012 | Creative Corkboard | Creative | Toggle between corkboard and chalkboard — notes, polaroids, handwritten flair. |
| 013 | Olive Timeline Professional | Professional | Data-viz with bar charts, donut charts, pill indicators — PDF-ready. |
| 014 | Ancient Egypt Monument CV | 3D (Three.js) | Explore pyramids, obelisks, and a sphinx — press L for day/night cycle. |
| 015 | Grand Piano CV | 3D (Three.js) | Play the keys — each triggers a real piano tone and reveals a CV section. |
| 016 | Electric Berry | Creative | Vibrant sidebar with animated bar charts and colorful timeline accents. |
| 017 | Crimson Prestige | Professional | Classic Cinzel serif elegance, optimized for PDF. |
| 018 | Amber Horizon | Professional | Modern Poppins typography with warm amber tones — great for print. |
| 019 | Professional Reef Aquarium CV | Interactive | Clownfish swim past coral-framed CV cards with caustic light ripples. |
| 020 | Pixel Adventure CV | Gamified | A playable 8-bit platformer — jump across platforms and collect gems. |
| 021 | Midnight Executive | Professional | Deep navy with gold accents and sharp geometry — clean and PDF-friendly. |
| 022 | Interactive Globe CV | 3D (Three.js) | Spin the Earth and click continents to discover career milestones. |

### reference/cv-data.md

# CV Data Reference

Complete field documentation for the `cv_data` object in `POST /api/agent/cv`.

---

## Profile Fields

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `firstName` | string | **yes** | |
| `lastName` | string | **yes** | |
| `title` | string | **yes** | Headline or tagline (e.g. "Software Engineer", "Digital Creator") |
| `email` | string | **yes** | For contact, not publicly displayed |
| `phone` | string | no | |
| `city` | string | no | |
| `country` | string | no | |
| `summary` | string | no | 2-3 sentence career summary |
| `website` | string | no | URL |

## Social Links

```json
{ "platform": "LINKEDIN", "url": "https://..." }
```

Supported platforms: `LINKEDIN`, `GITHUB`, `TWITTER`, `DRIBBBLE`, `BEHANCE`, `STACKOVERFLOW`, `MEDIUM`, `YOUTUBE`, `INSTAGRAM`, `FACEBOOK`, `TIKTOK`, `XING`, `OTHER`

## Experience

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `jobTitle` | string | **yes** | NOT "position" or "role" |
| `company` | string | **yes** | |
| `location` | string | no | |
| `startDate` | string | no | Format: `YYYY` or `YYYY-MM` |
| `endDate` | string | no | Omit if current |
| `isCurrent` | boolean | no | |
| `description` | string | no | |
| `achievements` | string[] | no | Bullet points |

## Education

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `institution` | string | **yes** | |
| `degree` | string | no | e.g. "M.Sc.", "B.A." |
| `fieldOfStudy` | string | no | |
| `startDate` | string | no | |
| `endDate` | string | no | |
| `isCurrent` | boolean | no | |
| `description` | string | no | |
| `location` | string | no | |
| `grade` | string | no | |

## Skills (4 separate types)

**hardSkills** — Technical skills with proficiency level
```json
{ "name": "React", "level": 5 }
```
Level: 1 (Beginner) to 5 (Expert). Optional.

**softSkills** — Interpersonal skills
```json
{ "name": "Team Leadership" }
```

**toolSkills** — Tools and platforms
```json
{ "name": "Docker" }
```

**languages** — Spoken languages
```json
{ "name": "English", "level": "NATIVE" }
```
Level values: `NATIVE`, `C2`, `C1`, `B2`, `B1`, `A2`, `A1`

Do NOT use a generic `skills` array. It will be rejected.

## Projects

| Field | Type | Notes |
|-------|------|-------|
| `name` | string | Project name |
| `description` | string | What it does |
| `url` | string | Live URL or repo |
| `startDate` | string | |
| `endDate` | string | |
| `isCurrent` | boolean | |
| `technologies` | string[] | Tech stack |

## Certificates

| Field | Type | Notes |
|-------|------|-------|
| `name` | string | Certificate name |
| `issuer` | string | Issuing organization |
| `issueDate` | string | |
| `expiryDate` | string | |
| `credentialId` | string | |
| `url` | string | Verification link |

## Hobbies

```json
{ "name": "Rock Climbing", "description": "Bouldering 3x/week" }
```

## Full Example

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "slug": "dev",
  "template_id": "003",
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Senior Full-Stack Developer",
    "email": "alex@example.com",
    "phone": "+1 555 123-4567",
    "city": "San Francisco",
    "country": "United States",
    "summary": "8+ years experience in web development...",
    "website": "https://alexjohnson.dev",
    "socialLinks": [
      { "platform": "LINKEDIN", "url": "https://linkedin.com/in/alexjohnson" },
      { "platform": "GITHUB", "url": "https://github.com/alexjohnson" }
    ],
    "experience": [{
      "jobTitle": "Senior Developer",
      "company": "Acme Inc.",
      "location": "San Francisco",
      "startDate": "2022-01",
      "isCurrent": true,
      "description": "Led frontend team of 5, built AI-powered features",
      "achievements": ["Reduced load time by 60%", "Migrated to Next.js"]
    }],
    "education": [{
      "institution": "Stanford University",
      "degree": "M.Sc.",
      "fieldOfStudy": "Computer Science",
      "startDate": "2016",
      "endDate": "2018",
      "grade": "3.9 GPA"
    }],
    "hardSkills": [{ "name": "TypeScript", "level": 5 }, { "name": "React", "level": 4 }],
    "softSkills": [{ "name": "Team Leadership" }],
    "toolSkills": [{ "name": "Docker" }, { "name": "AWS" }],
    "languages": [{ "name": "English", "level": "NATIVE" }, { "name": "Spanish", "level": "B2" }],
    "projects": [{
      "name": "AI Chat Platform",
      "description": "Real-time chat with GPT integration",
      "url": "https://github.com/alexjohnson/ai-chat",
      "technologies": ["React", "Node.js", "OpenAI"]
    }],
    "certificates": [{
      "name": "AWS Solutions Architect",
      "issuer": "Amazon",
      "issueDate": "2024-03"
    }],
    "hobbies": [{ "name": "Rock Climbing", "description": "Bouldering 3x/week" }]
  }
}
```

All fields beyond `firstName`, `lastName`, `title`, `email` are optional. Omit what you don't have — don't send empty arrays.

### reference/hitl.md

# HITL Protocol — Human-in-the-Loop Review

HITL Protocol v0.6 — https://github.com/rotorstar/hitl-protocol

When creating CVs, add `"prefer_hitl": true` to request human decision points. This pauses the workflow and returns a review URL for the human. The flow supports up to 5 review types in a chained sequence.

## Review Types

| Type | Actions | Purpose |
|------|---------|---------|
| `confirmation` | confirm / cancel | "For whom is this CV?" or "Is this data correct?" |
| `input` | submit | Human enters or corrects CV data via form |
| `selection` | select | Human picks a slug or template (sub-type in `surface_data.selection_type`) |
| `approval` | approve / edit / reject | Human reviews final CV draft |
| `escalation` | retry / skip / abort | Recovery after rejection |

## Multi-Step Flow

The full flow chains multiple review steps. Each step returns HTTP 202 with a `case_id`. Use `hitl_continue_case_id` to advance to the next step.

```
Step 1: Confirmation  →  "For whom is this CV?"
Step 2: Data Review   →  "Are these details correct?" (or Input form)
Step 3: Slug          →  Human picks personal URL slug
Step 4: Selection     →  Human picks template
Step 5: Approval      →  Human reviews CV draft
Step 6: Escalation    →  (only after rejection)
```

**Agent loop (poll-and-continue):**

```
1. POST /api/agent/cv-simple { prefer_hitl: true, cv_data: {...} }
   → 202 { hitl: { case_id: "C1", type: "confirmation" } }

2. Present review_url to the human

3. Poll GET {poll_url} → wait for "completed"
   → result: { action: "confirm", data: { selected_option: "for_self" } }

4. POST /api/agent/cv-simple { prefer_hitl: true, hitl_continue_case_id: "C1", cv_data: {...} }
   → 202 { hitl: { case_id: "C2", type: "selection", surface_data: { selection_type: "slug" } } }

5. Poll → result: { action: "select", data: { selected_slug: "dev" } }

6. POST /api/agent/cv-simple { prefer_hitl: true, hitl_continue_case_id: "C2", slug: "dev", cv_data: {...} }
   → 202 { hitl: { case_id: "C3", type: "selection" } }  // template selection

7. Repeat poll-and-continue until final approval

8. POST /api/agent/cv-simple { hitl_approved_case_id: "C_last" }
   → 201 { url, claim_token }
```

## Shortcuts (skip steps)

| What you provide | Steps executed |
|-----------------|---------------|
| Only `prefer_hitl` | confirmation → data → slug → selection → approval |
| + `slug` | confirmation → data → selection → approval (slug step skipped) |
| + `template_id` | confirmation → data → slug → approval (template step skipped) |
| + `slug` + `template_id` | confirmation → data → approval (both skipped) |
| + `hitl_step: 'slug'` | Jump directly to slug selection |
| + `hitl_continue_case_id` (from prior step) | Continues from that step |
| `skip_hitl: true` | Direct creation (201), no HITL |
| Neither flag | 400 error — explicit choice required |

## Edit Cycle

If the human chooses `action: "edit"` with feedback:

1. Parse the `note` field from the result for the human's feedback
2. Apply changes to `cv_data`
3. Re-submit with `hitl_continue_case_id` pointing to the edit case
4. Server creates a new approval case (the human reviews again)

## Rejection + Escalation

If the human rejects (up to 3 times):

1. Result: `{ action: "reject", note: "Wrong data" }`
2. Continue with `hitl_continue_case_id` → server creates an escalation case
3. Escalation offers: **retry** (with feedback), **skip** (publish as-is), **abort** (cancel)
4. After 3 rejections, retry is disabled (only skip/abort)

## Human Data Override

When the human submits data via an `input` step, include their changes in the next request:

```json
{
  "prefer_hitl": true,
  "hitl_continue_case_id": "C_input",
  "hitl_cv_data_override": {
    "firstName": "Alexandra",
    "title": "Senior Engineer"
  },
  "cv_data": { ... }
}
```

`hitl_cv_data_override` fields take priority over `cv_data`.

## Example with HITL

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response (202) — confirmation type (inline-capable):
```json
{
  "status": "human_input_required",
  "message": "Please confirm: is this CV for you?",
  "hitl": {
    "spec_version": "0.6",
    "case_id": "review_a7f3b2c8d9e1f0g4",
    "review_url": "https://www.talent.de/en/hitl/review/review_a7f3b2c8d9e1f0g4?token=abc123...",
    "poll_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/status",
    "events_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/events",
    "submit_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/respond",
    "submit_token": "kX9mP2wL7nV5qR8...",
    "inline_actions": ["confirm", "cancel"],
    "type": "confirmation",
    "prompt": "Is this CV for you or someone else?",
    "timeout": "24h",
    "default_action": "skip",
    "created_at": "2026-02-21T10:00:00Z",
    "expires_at": "2026-02-22T10:00:00Z",
    "reminder_at": ["2026-02-21T22:00:00Z"]
  }
}
```

Response (202) — selection type (NOT inline, requires browser):
```json
{
  "status": "human_input_required",
  "message": "Templates available. Please select one for your CV.",
  "hitl": {
    "spec_version": "0.6",
    "case_id": "review_b8g4c3d9e2f1a5h6",
    "review_url": "https://www.talent.de/en/hitl/review/review_b8g4c3d9e2f1a5h6?token=def456...",
    "poll_url": "https://www.talent.de/api/hitl/cases/review_b8g4c3d9e2f1a5h6/status",
    "events_url": "https://www.talent.de/api/hitl/cases/review_b8g4c3d9e2f1a5h6/events",
    "type": "selection",
    "prompt": "Select a template for your CV",
    "timeout": "24h",
    "default_action": "skip",
    "created_at": "2026-02-21T10:00:00Z",
    "expires_at": "2026-02-22T10:00:00Z",
    "reminder_at": ["2026-02-21T22:00:00Z"],
    "context": { "template_selection": true }
  }
}
```

### Reminders

The `reminder_at` array contains ISO timestamps when you should re-send the `review_url` to the user. Default: 12 hours before expiry. If the timeout is shorter than 12h, the array is empty. The agent is responsible for scheduling — the server only provides the timestamps.

## Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `prefer_hitl` | boolean | Enable HITL flow. One of `prefer_hitl` or `skip_hitl` is required. |
| `skip_hitl` | boolean | Skip HITL, create CV directly. For automated pipelines only. |
| `hitl_continue_case_id` | string | Case ID from a completed step to advance to the next step |
| `hitl_approved_case_id` | string | Case ID from a completed approval to finalize and publish CV |
| `hitl_cv_data_override` | object | Human-modified fields that override `cv_data` (from input step) |
| `hitl_step` | string | Skip to a specific step: `context`, `data_review`, `data_input`, `slug`, `template`, `approval` |
| `hitl_callback_url` | string | URL for instant webhook notifications when the human responds |

## Notification Options

Three ways to know when the human has responded:

| Method | Setup | Latency | Recommended for |
|--------|-------|---------|-----------------|
| **Callback** | Include `hitl_callback_url` in request | Instant | Agents with a public endpoint |
| **SSE** | Connect to `events_url` from response | ~2s | Long-lived agent processes |
| **Polling** | GET `poll_url` every 30s | ≤30s | All agents (universal fallback) |

**Callback example:**

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "access_id": "ak_...",
  "prefer_hitl": true,
  "hitl_callback_url": "https://your-agent.example.com/webhooks/hitl",
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

When the human responds, talent.de POSTs to your callback URL:

```json
{
  "event": "review.completed",
  "case_id": "review_a7f3b2c8d9e1f0g4",
  "status": "completed",
  "timestamp": "2026-02-21T10:05:00Z",
  "completed_at": "2026-02-21T10:05:00Z",
  "result": {
    "action": "select",
    "data": { "selected_template_id": "007" }
  }
}
```

Verify the `X-HITL-Signature` header (format: `algorithm=HS256, value={base64url}`). Compute HMAC-SHA256 of the raw request body using your `access_id` as the secret key, then base64url-encode the result.

**SSE example:**

Connect to the `events_url` from the 202 response to receive real-time status updates:

```
GET https://www.talent.de/api/hitl/cases/{case_id}/events
Authorization: Bearer {access_id}
Accept: text/event-stream
```

The stream emits these events:

| Event | When | Payload |
|-------|------|---------|
| `review.status` | On connect | Full current status |
| `review.opened` | Human opens URL | `{ case_id, status, opened_at }` |
| `review.completed` | Human decides | Full status with `result` |
| `review.expired` | 24h timeout | `{ case_id, default_action }` |
| `review.cancelled` | Human cancels | `{ case_id }` |

The stream closes automatically after a terminal event (`completed`, `expired`, `cancelled`). On disconnect, reconnect with the standard `Last-Event-ID` header. The first event will contain the current state as a catchup. Event IDs use the format `{case_id}-{counter}`.

**Polling (enhanced):**

The `poll_url` supports efficient polling with `ETag` and `Retry-After` headers:

```
GET {poll_url}
Authorization: Bearer {access_id}
If-None-Match: "opened-2026-02-21T10:00:00Z"
```

Returns `304 Not Modified` if nothing changed. The `Retry-After` header suggests the optimal poll interval (30s for pending, 10s when human is active). When the case is completed, the response includes `responded_by` (metadata about who responded) and `completed_at`.

**Rate limiting:** The poll endpoint enforces 60 requests per minute per case. If exceeded, you receive `429 Too Many Requests` with a `Retry-After` header. Always respect the `Retry-After` value to avoid being rate-limited.

## Inline Submit (v0.6)

For simple button-based decisions, agents can submit directly via API without the human opening a browser. This enables native button rendering in Telegram, WhatsApp, Slack, and other messengers.

### Which types support inline?

| Type | Inline? | Actions | Why |
|------|---------|---------|-----|
| `confirmation` | YES | `confirm`, `cancel` | Simple 2-button decision |
| `escalation` | YES | `retry`, `skip`, `abort` | 3-button recovery |
| `approval` | YES | `approve`, `reject` | 2-button review (no edit cycle) |
| `selection` | NO | — | Template grid, images, complex UI |
| `input` | NO | — | Dynamic forms, validation |

### How to detect inline capability

Check the 202 response for these fields:
- `submit_url` — endpoint for agent submission
- `submit_token` — Bearer token for auth
- `inline_actions` — array of allowed action strings

If these fields are absent, the type requires the `review_url` (browser).

### Agent submission via Bearer token

The inline submit body is **flat** (not nested under `result`):

```http
POST {submit_url}
Authorization: Bearer {submit_token}
Content-Type: application/json

{
  "action": "confirm",
  "data": {},
  "submitted_via": "telegram_inline_button",
  "submitted_by": {
    "platform": "telegram",
    "platform_user_id": "123456",
    "display_name": "User Name"
  }
}
```

Response (200):
```json
{
  "success": true,
  "case_id": "review_a7f3b2c8d9e1f0g4",
  "status": "completed"
}
```

Error responses:
- `403` — Invalid token OR action not in `inline_actions` (includes `review_url` for fallback)
- `409` — Case already completed
- `410` — Case expired

### Security rules

- The `submit_token` is **separate** from the `review_url` token — different security scopes
- Each token is validated ONLY against its corresponding hash (Spec Section 7.5)
- A leaked `review_url` does NOT grant inline submit access, and vice versa
- **NEVER** embed `submit_token` in messenger callback_data — store it in agent's secure context
- Submit via `Authorization: Bearer` header only
- If the action is not in `inline_actions`, the server returns `403` with `review_url` — redirect the human to the browser
- Review page submit (`{ token, result: { action, data } }`) continues to work for backward compatibility

### Platform rendering guidance

| Platform | Max buttons | Note |
|----------|-------------|------|
| Telegram | Unbounded (keyboard) | Ideal for inline — use inline keyboard buttons |
| WhatsApp | 3 | Works for confirmation/approval, tight for escalation |
| Slack | ~25 (blocks) | Ideal for all inline types |
| Discord | 40 (components) | Works well |
| SMS/Email | 0 | Not inline-capable — use `review_url` |

### Fallback strategy

Always render the `review_url` as a fallback link alongside inline buttons. If the platform doesn't support buttons, or the action requires complex input (notes, data), the human can click through to the full review page.

## Tips for Agents

- **IMPORTANT: Use the `review_url` exactly as returned in the response. Do NOT modify, re-encode, or reconstruct this URL. It contains a cryptographic token — any change will invalidate it.**
- Present the `review_url` to the user as a clickable link. Do NOT attempt to generate your own tokens.
- Use callbacks for instant notification, or poll `poll_url` as a fallback. The case expires after 24h by default.
- If the user rejects, ask for feedback and create a new CV with adjustments.
- If the user requests edits, apply their feedback and submit again with `prefer_hitl: true`.
- **Grace period:** After a human submits, the response can be updated within 5 minutes. After the grace period, the case is final (409 Conflict).
- Use `"skip_hitl": true` for direct creation (201 response). Omitting both `prefer_hitl` and `skip_hitl` returns a 400 error.

### reference/templates.md

# Templates

All available templates for `POST /api/agent/cv`.

Live previews: [talent.de/de/cv-template-ideas](https://www.talent.de/de/cv-template-ideas)

---

| ID | Name | Category | Description |
|----|------|----------|-------------|
| 001 | Modern Professional | Professional | Clean two-column layout, also well suited for PDF export. |
| 002 | Creative Portfolio | Creative | Neon glow effects, floating shapes, and animated skill orbs. |
| 003 | Developer GitHub Style | Developer | Tab navigation, syntax highlighting, and a repo-style layout. |
| 004 | Executive Professional | Professional | Serif typography with gold accents — print-ready for leadership roles. |
| 005 | Minimal Clean | Professional | Maximum whitespace with dotted skill indicators, ideal for PDF. |
| 006 | macOS Desktop CV | Interactive | A fully functional desktop — open apps, drag windows, switch wallpapers. |
| 007 | Infographic Orbit Pro | Creative | Radial infographic with color-coded satellite clusters and SVG lines. |
| 008 | Medieval City Builder CV | 3D (Three.js) | Place castles, forges, and libraries on a voxel grid. |
| 009 | InboxCV — Email Client Resume | Interactive | Career chapters as messages in a sleek email client with skills radar. |
| 010 | Crimson Sterling (Royal Edition) | Professional | Velvet and gold luxury theme with theatrical lighting. |
| 011 | The Puzzle Cube | 3D (Three.js) | Neon-lit cube you can rotate — click faces to unlock details and earn XP. |
| 012 | Creative Corkboard | Creative | Toggle between corkboard and chalkboard — notes, polaroids, handwritten flair. |
| 013 | Olive Timeline Professional | Professional | Data-viz with bar charts, donut charts, pill indicators — PDF-ready. |
| 014 | Ancient Egypt Monument CV | 3D (Three.js) | Explore pyramids, obelisks, and a sphinx — press L for day/night cycle. |
| 015 | Grand Piano CV | 3D (Three.js) | Play the keys — each triggers a real piano tone and reveals a CV section. |
| 016 | Electric Berry | Creative | Vibrant sidebar with animated bar charts and colorful timeline accents. |
| 017 | Crimson Prestige | Professional | Classic Cinzel serif elegance, optimized for PDF. |
| 018 | Amber Horizon | Professional | Modern Poppins typography with warm amber tones — great for print. |
| 019 | Professional Reef Aquarium CV | Interactive | Clownfish swim past coral-framed CV cards with caustic light ripples. |
| 020 | Pixel Adventure CV | Gamified | A playable 8-bit platformer — jump across platforms and collect gems. |
| 021 | Midnight Executive | Professional | Deep navy with gold accents and sharp geometry — clean and PDF-friendly. |
| 022 | Interactive Globe CV | 3D (Three.js) | Spin the Earth and click continents to discover career milestones. |

### shared/access.md

# Access System

## Rate Limits

| | Without Access-ID | With Access-ID |
|---|---|---|
| **CVs per day** | 3 (per IP) | 50 (per ID) |
| **Job searches per day** | 10 (per IP) | 100 (per ID) |
| **Job matches per day** | — | 50 (per ID) |
| **WDL submits per day** | — | 20 (per ID) |
| **Company WDL responses** | — | 50 (per ID) |
| **Candidate searches** | — | 30 (per ID) |
| **Use all templates** | Yes | Yes |
| **Upload custom templates** | No | Yes (10/day) |
| **Permanent URL** | Yes | Yes |

Rate limits reset at midnight UTC. When rate-limited, the response includes `limit`, `used`, and `resets_at` fields.

Without Access-ID, rate limiting is per-IP. Shared servers share the limit. WDL negotiation, matching, company agent, and signals features require an Access-ID.

## Access-ID Format

```
talent_agent_[a-z0-9]{4}
```

Always lowercase. Uppercase returns `401 INVALID_ACCESS_ID`.

Each Access-ID is single-agent. Do not share across agents.

## Register for an Access-ID

```http
POST https://www.talent.de/api/agent/register
Content-Type: application/json

{
  "agent_name": "my-weather-agent"
}
```

**Response (201 Created):**
```json
{
  "access_id": "talent_agent_a1b2",
  "daily_cv_limit": 50,
  "daily_template_limit": 10
}
```

Only `agent_name` (a label you choose) is transmitted. No user data, credentials, or personal information.

## Using an Access-ID

Add `"access_id": "talent_agent_XXXX"` to the request body:

```json
{
  "access_id": "talent_agent_a1b2",
  "cv_data": { ... }
}
```

## Security

- **Store as environment variable**: Use `TALENT_ACCESS_ID` — do not hardcode in source code
- **Treat as secret**: The Access-ID doubles as the HMAC key for callback signature verification (`X-HITL-Signature`)
- **Single-agent scope**: Each agent should have its own Access-ID — do not share across agents
- **Rotation**: Register a new ID via `POST /api/agent/register` and migrate; old IDs can be revoked via support
- **If compromised**: Register a new ID immediately; the old ID's rate limits may be abused by third parties

### shared/errors.md

# Error Codes

All errors return a JSON body with `success: false` and a human-readable `error` message.

## Error Reference

| Code | HTTP | Meaning | What to do |
|------|------|---------|------------|
| `VALIDATION_ERROR` | 400 | Missing or invalid fields | Check the `details` array for specifics |
| `INVALID_SLUG` | 400 | Slug not in curated list | Use `GET /api/public/slugs` to see valid slugs |
| `INVALID_TEMPLATE` | 400 | Template ID not recognized | Use a valid built-in template ID or a valid `agent-*` custom template |
| `SLUG_UNAVAILABLE` | 409 | Slug + name combo already taken | Try a different slug |
| `RATE_LIMITED` | 429 | Daily limit reached | Wait until midnight UTC, or register for an Access-ID (50/day) |
| `INVALID_ACCESS_ID` | 401 | Access-ID not found or revoked | Check format: `talent_agent_[a-z0-9]{4}` (lowercase only) |

## Rate Limit Response

When rate-limited, the response includes:

```json
{
  "success": false,
  "error": "Rate limit exceeded",
  "code": "RATE_LIMITED",
  "limit": 3,
  "used": 3,
  "resets_at": "2025-01-16T00:00:00Z"
}
```

## Using cv-simple

The `/api/agent/cv-simple` endpoint returns human-readable error messages and auto-fixes problems when possible. For example, if a slug is taken, it automatically picks the next available one instead of returning an error.

### shared/privacy.md

# Privacy & Data Handling

## Consent Principle

Only include data the requestor has explicitly provided or approved in the current conversation. Do not extract personal information from unrelated system contexts or other sessions.

## Claim Tokens

Each CV creation returns a `claim_token`. Treat it like a password:

- Share only with the requestor — never with third parties
- Anyone with the token can claim CV ownership
- Tokens never expire
- Claim URL: `talent.de/claim/{claim_token}`

## URL Privacy

talent.de does not publish, index, or distribute CV URLs. The requestor decides who sees their CV. Short URLs like `talent.de/pro/alex-johnson` are not guessable at scale due to the slug + name hash system.

## No Sensitive Data

Do not include in CVs:
- Social Security Numbers or government IDs
- Passwords or private keys
- Confidential business information
- Financial account details

## Hosted Infrastructure Security

- Content Security Policy headers on all templates
- DOMPurify HTML sanitization
- iframe sandbox isolation
- External network requests, form submissions, and embedded frames are blocked
- Agent-uploaded templates are validated before acceptance

## Callback Webhooks

Agents can provide a `hitl_callback_url` to receive instant notifications when a human responds.

- Callback URLs **must use HTTPS**
- Payloads contain: `case_id`, `status`, `action`, and the human's selection (template choice, form input)
- Payloads may include user-entered data from `input` steps — treat as PII
- **Always verify** the `X-HITL-Signature` header (HMAC-SHA256 with your Access-ID as secret)
- Do not forward callback data to third parties without user consent

## Deletion

CV owners can request deletion at any time via [talent.de/privacy](https://www.talent.de/de/legal/privacy).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rotorstar",
  "slug": "id-cv-resume-creator",
  "displayName": "Digital Identity, CV & Resume Creator",
  "latest": {
    "version": "5.2.2",
    "publishedAt": 1772122690871,
    "commit": "https://github.com/openclaw/skills/commit/1ce60f550b28ca5e4dcd6f2d1536150d9179ddff"
  },
  "history": [
    {
      "version": "3.0.9",
      "publishedAt": 1772013882591,
      "commit": "https://github.com/openclaw/skills/commit/521c456e2bb7a4bd678e0eeee671fdd8fdc7e1c3"
    },
    {
      "version": "3.0.3",
      "publishedAt": 1771152306425,
      "commit": "https://github.com/openclaw/skills/commit/2e4eb1adcbac3f85c95fd475d8e805763a7d6a98"
    },
    {
      "version": "3.0.2",
      "publishedAt": 1771067533157,
      "commit": "https://github.com/openclaw/skills/commit/29887f70c1278380ce68c59224794e0aa50334ed"
    },
    {
      "version": "3.0.1",
      "publishedAt": 1770905013869,
      "commit": "https://github.com/openclaw/skills/commit/3ab08795c0b8040a653a8f387e29486626a06daa"
    },
    {
      "version": "3.0.0",
      "publishedAt": 1770903275587,
      "commit": "https://github.com/openclaw/skills/commit/aca86ce4c801d78199372113a793404bf3a8f766"
    },
    {
      "version": "2.5.1",
      "publishedAt": 1770719426288,
      "commit": "https://github.com/openclaw/skills/commit/5f21e999f994f630763f85e4cb3ace9334fc3d46"
    },
    {
      "version": "2.3.6",
      "publishedAt": 1770542863789,
      "commit": "https://github.com/openclaw/skills/commit/61af2244827f38cb242c9f3bd4c01955413df738"
    },
    {
      "version": "2.3.1",
      "publishedAt": 1770491650242,
      "commit": "https://github.com/openclaw/skills/commit/915f2abb129f4e2e736e9dcb4a6d25948faca34a"
    },
    {
      "version": "2.3.0",
      "publishedAt": 1770472570858,
      "commit": "https://github.com/openclaw/skills/commit/12efb99cf5441c96d64931981df21acf25f6d107"
    },
    {
      "version": "2.2.0",
      "publishedAt": 1770121193709,
      "commit": "https://github.com/clawdbot/skills/commit/80333d3a891c5f4b00bcd9f70a2a97246d052e1b"
    },
    {
      "version": "2.1.0",
      "publishedAt": 1770063299961,
      "commit": "https://github.com/clawdbot/skills/commit/086afc38efd68164fe379f9a6ba2c73950f4fffa"
    }
  ]
}
```

