---
name: priceworld
description: SaaS pricing intelligence for email marketing tools (web hosting and domains planned). Query current prices, compare tools, and find hidden costs. Use when users ask about software pricing, plan comparisons, renewal costs, or budget recommendations.
---

# PriceWorld - SaaS Pricing Intelligence

Pricing data sourced from official vendor pages with last-checked dates. Answers questions about current prices, plan limits, hidden costs, and renewal pricing.

## Supported Categories

- ✅ Email marketing (Mailchimp, Kit, Beehiiv, Buttondown)
- 🔜 Web hosting (planned)
- 🔜 Domain registrars (planned)

## Commands

### Lookup Pricing

Query current pricing for a specific tool:

```
priceworld:lookup <tool>
```

Example: `priceworld:lookup mailchimp`

Returns: Plan tiers, monthly/annual prices, subscriber limits, last verified date.

### Compare Tools

Side-by-side comparison of two tools:

```
priceworld:compare <tool1> <tool2>
```

Example: `priceworld:compare mailchimp kit`

Returns: Feature and pricing comparison table.

### Find Cheapest

Find the most cost-effective option for a use case:

```
priceworld:cheapest <category> --subscribers=<count>
```

Example: `priceworld:cheapest email-marketing --subscribers=5000`

Returns: Ranked list by value for specified subscriber count.

## Data Freshness

All pricing data includes a "last checked" date and source URL. Data is sourced from official vendor pricing pages.

## Pricing Notes

- **Currency:** USD
- **Region:** US pricing
- **Annual pricing:** Shown as monthly equivalent (annual total ÷ 12)
- **Excludes:** Tax/VAT, promotional discounts, regional variations
- **Sources:** Official vendor pricing pages only

## Limitations

- Currently in beta with email marketing coverage only
- Pricing is informational — always verify on vendor site before purchasing
- Does not include enterprise/custom pricing tiers
- Not affiliated with Mailchimp, Kit, Beehiiv, Buttondown, or any listed vendors

## Privacy & Security

- This skill does not require personal information to function
- **Do not paste API keys, invoices, or account screenshots**
- Queries are processed by the assistant runtime; we do not store user queries

## Tool Aliases

- Kit = ConvertKit (rebranded 2024)

---

*PriceWorld — Pricing sourced from vendors, not marketing pages.*

## [Additional Markdown]

### references/email-marketing.md

# Email Marketing Tool Pricing

Last checked: 2026-02-08  
Currency: USD | Region: US | Annual = total ÷ 12  
Excludes: Tax/VAT, promos, regional pricing

---

## Mailchimp

Source: https://mailchimp.com/pricing/

| Plan | Monthly | Annual (per mo) | Subscribers | Emails/mo |
|------|---------|-----------------|-------------|-----------|
| Free | $0 | $0 | 500 | 1,000 |
| Essentials | $13 | $11.05 | 500 | 5,000 |
| Standard | $20 | $17 | 500 | 6,000 |
| Premium | $350 | $297.50 | 10,000 | 150,000 |

**Hidden costs:**
- Overage: ~$0.03 per additional subscriber
- Transactional email blocks: $20 per 25,000 emails
- Remove branding: Standard plan or higher

**Last checked:** 2026-02-08

---

## Kit (ConvertKit)

Source: https://kit.com/pricing

| Plan | Monthly | Annual (per mo) | Subscribers | Emails/mo |
|------|---------|-----------------|-------------|-----------|
| Newsletter | $0 | $0 | 10,000 | Unlimited |
| Creator | $25 | $21 | 1,000 | Unlimited |
| Creator Pro | $50 | $42 | 1,000 | Unlimited |

**Hidden costs:**
- Subscriber tiers increase price (e.g., 5,000 subs = ~$66/mo Creator)
- Advanced reporting only on Creator Pro

**Last checked:** 2026-02-08

---

## Beehiiv

Source: https://www.beehiiv.com/pricing

| Plan | Monthly | Annual (per mo) | Subscribers | Emails/mo |
|------|---------|-----------------|-------------|-----------|
| Launch | $0 | $0 | 2,500 | Unlimited |
| Scale | $39 | $33 | 10,000 | Unlimited |
| Max | $99 | $84 | 100,000 | Unlimited |

**Hidden costs:**
- Custom domain: Scale plan or higher
- API access: Scale plan or higher
- Remove branding: Scale plan or higher

**Last checked:** 2026-02-08

---

## Buttondown

Source: https://buttondown.email/pricing

| Plan | Monthly | Annual (per mo) | Subscribers | Emails/mo |
|------|---------|-----------------|-------------|-----------|
| Free | $0 | $0 | 100 | Unlimited |
| Basic | $9 | $7.65 | 1,000 | Unlimited |
| Standard | $29 | $24.65 | 5,000 | Unlimited |
| Professional | $79 | $67.15 | 10,000 | Unlimited |

**Hidden costs:**
- Custom domain: Basic plan or higher
- Remove branding: Standard plan or higher
- API access: All paid plans

**Last checked:** 2026-02-08

---

## Comparison Summary

For 1,000 subscribers sending weekly newsletter:

| Tool | Best Plan | Monthly Cost | Notes |
|------|-----------|--------------|-------|
| Mailchimp | Essentials | $13 | 5k email limit |
| Kit | Creator | $25 | Unlimited emails |
| Beehiiv | Launch | $0 | Free up to 2.5k subs |
| Buttondown | Basic | $9 | Best value for small lists |

**Recommendation by use case:**
- Just starting: Beehiiv Launch (free)
- Budget-conscious: Buttondown Basic ($9)
- Advanced automation: Kit Creator ($25)
- Legacy/established: Mailchimp Essentials ($13)

---

*Pricing is informational. Always verify on vendor site before purchasing.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "priceworldcom",
  "slug": "priceworld",
  "displayName": "PriceWorld",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771223275323,
    "commit": "https://github.com/openclaw/skills/commit/4cdf8fe3cae0be675c896717bc667ab10d4831f7"
  },
  "history": []
}
```

