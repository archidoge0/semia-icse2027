---
name: travel-price-drop-visa-reminder
description: Plan travel price monitoring and visa or document reminders with safe, read-only guidance. Use when a user wants price drop alerts, travel checklists, or visa timelines without booking or payment actions.
---

# Travel Price Drop and Visa Reminder

## Goal
Create a travel monitoring plan with price thresholds and visa or document reminders.

## Best fit
- Use when the user wants flight or hotel price tracking.
- Use when the user needs visa, passport, or document timelines.
- Use when the user wants a clear reminder schedule.

## Not fit
- Avoid when the user asks to book or pay.
- Avoid when the user wants scraped data from restricted sites.
- Avoid when legal or visa advice is requested.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Origin, destination, and date range with flexibility.
- Budget or target price thresholds.
- Traveler nationality and passport expiry date.
- Reminder preferences and timezone.

## Expected output
- Price watch plan with thresholds and alert cadence.
- Visa or document checklist with due dates.
- Draft reminder messages.
- Summary of assumptions and data sources.

## Operational notes
- Use only official or user-provided data sources.
- Flag that price data can be delayed or incomplete.
- Do not provide legal advice; cite official sources only.

## Security notes
- Do not request payment details or account credentials.
- Avoid sharing personal travel documents.

## Safe mode
- Monitor and draft reminders only.
- No booking or payment actions.

## Sensitive ops
- Booking, paying, or handling visas directly is out of scope.

## [Additional Markdown]

### references/auth.md

# Auth

- Prefer user-provided exports or official APIs.
- If API keys are needed, collect them explicitly and avoid storing them in files.
- Do not request booking credentials.

### references/endpoints.md

# Endpoints

- Optional: official travel price APIs from providers or partners.
- Do not scrape restricted sites or bypass access controls.
- Do not call booking or payment endpoints.

### references/overview.md

# Overview

## Monitoring flow

- Capture flexible date ranges and price thresholds.
- Track price changes from official or user-provided sources.
- Prepare alert triggers and summary snapshots.

## Visa timeline

- Build a checklist: passport validity, visa type, processing time, proof of funds.
- Create reminder milestones based on trip dates.

### references/safety.md

# Safety

- Avoid legal advice and only cite official government sources.
- Do not store sensitive document details.
- No booking or payment actions.

### references/troubleshooting.md

# Troubleshooting

- If routes are complex, split into legs.
- If the date range is wide, propose a narrower watch window.
- If visa rules are unclear, request the official government link.

### references/ux.md

# UX

## Intake questions

- How flexible are your dates and airports?
- What is the maximum price you are willing to pay?
- What passport and visa constraints apply?

## Output format

```
Price watch:
- Route: ORG-DEST
- Target price: ...
- Alert cadence: ...

Visa checklist:
- Item: ...
  Due: YYYY-MM-DD
```

### references/webhooks.md

# Webhooks

- Optional: price alert events for routes and dates.
- Validate payloads and deduplicate alerts.
- Include timestamps and data source identifiers.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codedao12",
  "slug": "travel-price-drop-visa-reminder",
  "displayName": "Travel Price Drop Visa Reminder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770631018264,
    "commit": "https://github.com/openclaw/skills/commit/3342ad55baf8e2e8de7172d202b9d94f6af8cd18"
  },
  "history": []
}
```

