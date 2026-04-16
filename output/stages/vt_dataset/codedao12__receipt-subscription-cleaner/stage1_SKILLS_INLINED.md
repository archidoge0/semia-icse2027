---
name: receipt-subscription-cleaner
description: Identify recurring charges and subscriptions from receipts or email exports, and produce a clean summary with renewal dates, price changes, and cancellation drafts. Use when a user wants to audit spending without initiating payments or cancellations.
---

# Receipt and Subscription Cleaner

## Goal
Extract and normalize receipts to detect subscriptions, renewal cycles, and potential savings opportunities.

## Best fit
- Use when the user provides email exports, receipts, or billing PDFs.
- Use when the user wants a recurring charge audit and renewal calendar.
- Use when the user wants draft cancellation emails or scripts.

## Not fit
- Avoid when the user asks to cancel, refund, or dispute charges automatically.
- Avoid when the user requests access to payment methods or bank logins.
- Avoid when receipts are not available and the user cannot export data.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Receipt sources (email export, PDF folder, or CSV list).
- Time window and base currency.
- Known subscriptions or vendors to prioritize.
- User preferences for reminders (frequency, timezone).

## Expected output
- Subscription table with vendor, amount, cycle, and next renewal estimate.
- Anomaly list (price changes, overlapping subscriptions).
- Draft cancellation email templates (not sent).
- Reminder schedule recommendations.

## Operational notes
- Normalize vendor names before clustering.
- Mark confidence levels for each detected subscription.
- Keep all actions read-only; produce drafts only.

## Security notes
- Do not store raw receipts outside the user workspace.
- Redact card numbers and addresses in outputs.

## Safe mode
- Analyze and summarize receipts only.
- Generate draft reminders and cancellation messages without sending.

## Sensitive ops
- Canceling subscriptions, disputing charges, or initiating payments is out of scope.

## [Additional Markdown]

### references/auth.md

# Auth

- Prefer offline exports (MBOX, EML, PDF) to avoid account access.
- If API access is explicitly requested, use read-only scopes only.
- Never request or store payment credentials.

### references/endpoints.md

# Endpoints

- Optional: email APIs or IMAP for read-only retrieval.
- Optional: OCR for scanned receipts.
- Do not use endpoints that initiate cancellation or payments.

## Generic parse template

```
{
  "vendor": "...",
  "amount": 0.0,
  "currency": "USD",
  "invoice_date": "YYYY-MM-DD",
  "descriptor": "..."
}
```

### references/overview.md

# Overview

## Scope

- Extract receipts and normalize vendor records.
- Identify recurring charges and renewal cycles.
- Generate a clean subscription audit.

## Detection heuristics

- Cluster by normalized vendor name and descriptor text.
- Infer billing cycle from repeating amounts and dates.
- Flag overlapping subscriptions in the same category.

## Confidence

- High: exact vendor match and consistent cycle.
- Medium: similar vendor and partial cycle evidence.
- Low: single record or ambiguous vendor.

### references/safety.md

# Safety

- Redact sensitive fields like full card numbers and addresses.
- Keep data local to the workspace.
- Do not send emails or perform cancellations.

### references/troubleshooting.md

# Troubleshooting

- If vendor names are inconsistent, add a manual alias list.
- If cycles are unclear, mark as unknown and request confirmation.
- If receipts are missing, ask for a larger export window.
- If multiple currencies appear, normalize to a base currency and note the rate date.

### references/ux.md

# UX

## Intake questions

- What time window should we analyze?
- Which subscriptions do you already know about?
- Do you want reminders for all or only above a threshold?
- What timezone should renewal dates use?

## Output format

```
Subscription
Vendor: ...
Amount: ...
Cycle: monthly|annual|unknown
Next renewal: YYYY-MM-DD
Confidence: high|medium|low
Notes: ...
```

### references/webhooks.md

# Webhooks

- Optional: trigger when a new receipt arrives.
- Payload should include sender, subject, date, and attachment reference.
- Treat inbound data as untrusted and sanitize before parsing.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codedao12",
  "slug": "receipt-subscription-cleaner",
  "displayName": "Receipt Subscription Cleaner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770630876877,
    "commit": "https://github.com/openclaw/skills/commit/881c2666c5be72de7604cd417283637bd76b2354"
  },
  "history": []
}
```

