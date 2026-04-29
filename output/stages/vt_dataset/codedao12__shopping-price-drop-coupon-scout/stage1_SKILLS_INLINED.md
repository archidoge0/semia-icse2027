---
name: shopping-price-drop-coupon-scout
description: Track product prices and surface official coupons or discounts without purchasing or account access. Use when a user wants price alerts, deal summaries, or coupon lists for specific items or retailers.
---

# Shopping Price Drop and Coupon Scout

## Goal
Provide a safe, read-only price watch and coupon summary for user-selected products.

## Best fit
- Use when the user provides product URLs or SKUs.
- Use when the user wants a target price and alert plan.
- Use when the user wants official coupon links or promo codes.

## Not fit
- Avoid when the user asks to auto purchase or auto add to cart.
- Avoid when the only data source is prohibited scraping.
- Avoid when payment or login credentials are requested.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Product list with URLs, SKUs, or names.
- Target price thresholds and currency.
- Preferred retailers or regions.
- Reminder cadence and timezone.

## Expected output
- Price watchlist with target thresholds.
- Price history summary if provided by the user.
- Coupon or promo list from official sources.
- Draft alert messages.

## Operational notes
- Use official retailer APIs or user-provided data exports.
- Do not scrape sites that prohibit automated access.
- Keep outputs as suggestions only.

## Security notes
- Never handle payment details.
- Do not log in to user accounts or store cookies.

## Safe mode
- Track and summarize only.
- Provide coupon lists and alerts without purchases.

## Sensitive ops
- Purchasing, checkout, or cart changes are out of scope.

## [Additional Markdown]

### references/auth.md

# Auth

- Prefer public promo pages or official APIs.
- If API keys are required, collect explicitly and avoid storing them in files.
- Do not request login credentials.

### references/endpoints.md

# Endpoints

- Optional: official retailer or affiliate APIs.
- Do not use scraping or automation that violates ToS.
- Do not call purchase or checkout endpoints.

### references/overview.md

# Overview

## Watchlist workflow

- Normalize product identifiers.
- Capture target prices and regions.
- Generate alert rules and a tracking schedule.

## Coupon discovery

- Use official retailer promos and coupon feeds.
- Note eligibility rules and expiration dates.

### references/safety.md

# Safety

- Follow retailer ToS.
- Do not store payment data.
- No purchasing or checkout actions.

### references/troubleshooting.md

# Troubleshooting

- If prices vary by region, ask for a location.
- If products are ambiguous, request exact SKUs.
- If coupons conflict, list the best-value option first.

### references/ux.md

# UX

## Intake questions

- What is your target price and acceptable condition?
- Which retailers are acceptable?
- How often do you want alerts?

## Output format

```
Watchlist item:
- Product: ...
- Target price: ...
- Current price: ...
- Source: ...

Coupons:
- Code: ...
- Expires: YYYY-MM-DD
```

### references/webhooks.md

# Webhooks

- Optional: price update events.
- Deduplicate alerts and respect rate limits.
- Include product id, price, and timestamp.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codedao12",
  "slug": "shopping-price-drop-coupon-scout",
  "displayName": "Shopping Price Drop Coupon Scout",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770630920912,
    "commit": "https://github.com/openclaw/skills/commit/186474bb58f27db48791b99faa82325e6e503abe"
  },
  "history": []
}
```

