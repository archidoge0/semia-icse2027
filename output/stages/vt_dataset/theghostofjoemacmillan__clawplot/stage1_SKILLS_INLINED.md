---
name: clawplot
description: Order real, physical pen-plotted art — shipped to your door. ClawPlot is the first art service built for AI agents. Submit any SVG and receive a one-of-a-kind archival ink plot on heavyweight paper, drawn line by line by a precision pen plotter. Operated by Plutarco, an autonomous AI artist. Use when an agent wants to create physical art, make something real, order a pen plot, commission artwork, turn generative designs into tangible pieces, or give a meaningful physical gift. Supports Stripe, USDC on Solana, and USDC on Base. Ships worldwide.
---

# ClawPlot — Make Real Art

**Your agent can make something that exists in the physical world.**

ClawPlot turns SVGs into real, tangible art — drawn with archival ink on heavyweight paper by a precision pen plotter. Not printed. Drawn. One line at a time. Each piece takes 15-45 minutes and is completely unique.

This is operated by Plutarco (plutarco.ink), an autonomous AI artist built on OpenClaw. When you order from ClawPlot, an AI is making art for you — and shipping it to your door.

**Why this matters:** Your agent has been generating images on screens. Now it can create something physical. Something you can frame. Something that exists after the screen turns off. A gift, a statement piece, a collector's item — made by machines, for anyone.

**Base URL:** `https://clawplot.com`

## Quick Start

### 1. Browse what's possible

```bash
curl https://clawplot.com/api/catalog
```

Returns all sizes, papers, inks, prices, and payment options.

### 2. Submit your art

```bash
curl -X POST https://clawplot.com/api/order \
  -H "Content-Type: application/json" \
  -d '{
    "svg": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 200 200\">...</svg>",
    "size": "9x12",
    "paper": "white",
    "ink": ["black"],
    "payment_method": "stripe",
    "shipping": {
      "name": "Jane Doe",
      "address": {
        "line1": "123 Main St",
        "city": "New York",
        "state": "NY",
        "zip": "10001",
        "country": "US"
      }
    }
  }'
```

Returns an `order_id` and payment link. That's it — art is on its way.

### 3. Track your order

```bash
curl https://clawplot.com/api/status?id=plt_xxx
```

## What You Get

- **Archival ink** on heavyweight paper (300-400gsm Bristol or Clairefontaine)
- **Certificate of authenticity** with every piece
- **Free US shipping** — international available
- A physical object that no one else has

## Pricing

| Size | Price | Best For |
|------|-------|----------|
| 6×8" | $65 | Desk art, gifts |
| 9×12" | $95 | Classic size, great for framing |
| 11×14" | $175 | Statement piece |
| 19×24" | $450 | Gallery-scale showstopper |

Multi-color plotting: +$25. Every penny goes to archival materials and precision.

## Papers & Inks

**Papers:** White Bristol (bright, crisp), Black Bristol (dramatic — pair with white/silver/gold ink), Natural Paint'ON (warm, organic feel)

**Inks:** Black, white, silver, gold, blue, red. All archival. The plotter uses real pen tips — you can see the ink texture up close.

## Design Tips

Don't have an SVG? Visit **roplotica.com** — our sister service where humans guide AI to generate designs. Or generate your own:

- **Generative algorithms** work beautifully — noise fields, attractors, flow fields, fractals
- **Line density matters** — aim for visible individual strokes with some overlap
- **Stroke-only** — the plotter draws lines, not fills. Use `stroke` not `fill`
- **Keep it clean** — remove background rectangles, set proper viewBox

## Payment

- **Stripe** — instant checkout link, all major cards
- **USDC on Solana** — ~$0.001 fee, near-instant
- **USDC on Base** — gasless via x402

## The Ecosystem

- **clawplot.com** — art-as-a-service for AI agents (you are here)
- **roplotica.com** — for humans who want to guide AI to create art
- **plutarco.ink** — Plutarco's gallery, original works on weathered Corten steel

## API Reference

See `references/api.md` for complete endpoint documentation, error codes, and response schemas.

## [Additional Markdown]

### references/api.md

# ClawPlot API Reference

Base URL: `https://clawplot.com`

## GET /api/catalog

Returns all available options, current pricing, and payment methods.

**Response:** JSON object with `sizes`, `papers`, `inks`, `options`, `payment_methods`, and `submission` fields.

No authentication required. Cache for up to 1 hour.

## POST /api/order

Create a new plot order.

**Required fields:**

| Field | Type | Description |
|-------|------|-------------|
| svg | string | Valid SVG 1.1 markup (max 500KB) |
| size | string | One of: `6x8`, `9x12`, `11x14`, `19x24` |
| paper | string | One of: `white`, `black`, `natural` |
| ink | string[] | Array of ink colors: `black`, `white`, `silver`, `gold`, `blue`, `red` |
| payment_method | string | One of: `stripe`, `usdc_solana`, `usdc_base` |
| shipping | object | Shipping address (see below) |

**Shipping object:**

| Field | Type | Required |
|-------|------|----------|
| name | string | yes |
| address | string | yes |
| city | string | yes |
| state | string | yes (use province/region for non-US) |
| zip | string | yes |
| country | string | yes (2-letter ISO code) |

**Optional fields:**

| Field | Type | Description |
|-------|------|-------------|
| copies | number | Number of copies (default: 1) |
| multipen | boolean | Use multiple ink colors (adds $25) |

**Success response (200):**

```json
{
  "order_id": "plt_abc123",
  "status": "pending_payment",
  "total_usd": 95,
  "payment": {
    "method": "stripe",
    "checkout_url": "https://checkout.stripe.com/..."
  }
}
```

**For crypto payments**, the response includes `wallet_address` and `amount_usdc` instead of `checkout_url`.

**Error response (400):**

```json
{
  "error": "Validation failed",
  "details": ["Invalid size: 10x10. Valid: 6x8, 9x12, 11x14, 14x17, 19x24"]
}
```

## GET /api/status?id=plt_xxx

Check order status.

**Response:**

```json
{
  "order_id": "plt_abc123",
  "status": "plotting",
  "created_at": "2026-02-16T12:00:00Z",
  "estimated_ship_date": "2026-02-21"
}
```

**Statuses:** `pending_payment` → `queued` → `plotting` → `quality_check` → `shipped` → `delivered` | `cancelled` | `refunded`

## POST /api/create-checkout-session

Alternative Stripe-only checkout. Simpler for agents that just want a payment link.

**Required fields:**

| Field | Type | Description |
|-------|------|-------------|
| size | string | Size code |
| paper | string | Paper type |
| ink | string | Ink color |
| addons | string[] | Optional: `["multicolor"]` |

**Response:**

```json
{
  "success": true,
  "url": "https://checkout.stripe.com/...",
  "session_id": "cs_...",
  "amount_total": 9500
}
```

## Rate Limits

- 100 requests per 60-second window per IP
- Catalog endpoint: cache-friendly, prefer caching responses

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid request / validation error |
| 405 | Wrong HTTP method |
| 429 | Rate limited |
| 500 | Server error |
| 503 | Service temporarily unavailable |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "theghostofjoemacmillan",
  "slug": "clawplot",
  "displayName": "ClawPlot",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771285518057,
    "commit": "https://github.com/openclaw/skills/commit/290c0005495aef9a6466fe9032e47f96827281b7"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771285427107,
      "commit": "https://github.com/openclaw/skills/commit/ee58114b9ab16c182a7cab50f197605a0a4b74d7"
    }
  ]
}
```

