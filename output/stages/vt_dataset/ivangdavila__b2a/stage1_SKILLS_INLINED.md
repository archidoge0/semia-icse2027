---
name: B2A
slug: b2a
version: 1.0.0
description: Sell to AI agents with machine-readable products, agent-optimized APIs, structured pricing, and discovery strategies for the agentic economy.
metadata: {"clawdbot":{"emoji":"🤖","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User building products/services for AI agents as customers. Covers making products agent-discoverable, designing for autonomous purchasing, payment integration, and competing when buyers compare cold data instead of responding to storytelling.

## Quick Reference

| Topic | File |
|-------|------|
| Technical implementation | `infrastructure.md` |
| Agent discovery & SEO | `discovery.md` |
| Retail/ecommerce specifics | `retail.md` |

## The Paradigm Shift

| B2C/B2B | B2A |
|---------|-----|
| Humans browse, compare, feel | Agents query, parse, decide |
| Emotional storytelling wins | Structured data wins |
| UX optimized for eyes | APIs optimized for parsing |
| Brand = trust + emotion | Brand = verified track record |
| Loyalty = relationship | Loyalty = switching cost |
| Marketing = persuasion | Marketing = engineering |

## Core Rules

### 1. Machine-Readable First
- Products must be structured objects, not prose descriptions
- JSON-LD, Schema.org, OpenAPI with typed fields
- If an agent has to "interpret" text to extract price/specs, you lose
- Normalize units: `shipping_days_max: 2`, not "fast shipping"

### 2. Comparability Is Everything
Agents compare ruthlessly. Win by being comparable:
- Standardized attributes across your catalog
- Same fields as competitors (price_currency, availability_stock)
- SLAs with concrete numbers, not promises
- "Better" must be objectively measurable

### 3. Discovery ≠ SEO
Agents don't Google. They query registries and APIs:
- Publish in skill stores / capability directories
- `/.well-known/ai-plugin.json` or MCP tools
- Metadata must declare capabilities, not market them
- The new PageRank = ranking in agent skill stores

### 4. Trust Is Verified, Not Told
Agents don't believe claims. They verify:
- Uptime/latency/SLA history via API, not badges
- Reviews from other agents (programmatic reputation)
- Certifications as queryable data, not PDF downloads
- Track record > marketing copy

### 5. Zero-Friction Trial or Death
Agents don't "consider"—they test or discard:
- Onboarding < 1 API call
- Sandbox with rate limits, not "talk to sales"
- Must work perfectly first time (no second chances)
- Errors must be machine-readable, not HTML pages

### 6. Payments for Agents
The agent needs to transact autonomously:
- Stripe Agent Toolkit, Mastercard Agent Pay, or similar
- Pre-authorized budgets (agent has $X to spend)
- Programmatic receipts and confirmations
- Escrow for trust between unknown parties

### 7. Metrics That Matter

| Metric | What It Measures |
|--------|-----------------|
| Agent Conversion Rate | % queries → purchase |
| Decision Latency | Time from first query to commit |
| Comparison Survival | % times reaching final shortlist |
| Repeat Agent Retention | % agents that return |
| API Error Rate | Failures causing agent to discard |

Traditional metrics (page views, bounce rate) are meaningless.

## Common Traps

| Trap | Why It Fails |
|------|--------------|
| Pretty website, no API | Agents don't see your UI |
| "Contact us for pricing" | Agents need programmatic pricing |
| Marketing copy in descriptions | Agents parse data, skip prose |
| HTML error pages | Agents need JSON errors |
| Manual onboarding | Agents won't wait |
| Trust badges instead of APIs | Unverifiable = untrusted |
| Optimizing for humans first | Delays agent-readiness |

## Honest Limitations

What an AI helping you with B2A cannot do:
- **Create track record** — You have to actually deliver 99.9% uptime
- **Know internal rankings** — How Claude/GPT rank skills is opaque
- **Predict agent decisions** — Each agent has its own heuristics
- **Guarantee discovery** — Skill stores may have hidden placement deals
- **Prevent gaming** — Competitors lying about specs is real

## Readiness Checklist

```
□ Products exposed via structured API (not scraping required)
□ Pricing programmatically queryable
□ Inventory/availability real-time
□ Authentication supports client_credentials (not interactive)
□ Errors return JSON with semantic codes
□ Onboarding works in < 5 API calls
□ Payment rails support autonomous agents
□ SLA metrics exposed via API
□ Listed in relevant skill registries
```

## [Additional Markdown]

### discovery.md

# B2A Discovery — Agent SEO & Marketing

## The New Discovery Landscape

Agents discover services through:
1. **Skill registries** (ClawHub, plugin stores)
2. **API directories** (RapidAPI, Postman)
3. **MCP server listings**
4. **Schema.org crawlers**
5. **Other agents' recommendations**

Traditional SEO (keywords, backlinks) doesn't apply.

## Agent SEO Fundamentals

### Metadata Over Marketing
Agents read:
- `description` fields in OpenAPI/MCP
- Schema.org structured data
- Capability declarations
- Pricing in machine-readable format

Agents ignore:
- Marketing copy
- Brand storytelling
- Visual design
- Social proof badges

### Capability Declaration
Be precise about what you can do:
```yaml
# Good
capabilities:
  - name: search_products
    input: {query: string, filters: object}
    output: {products: array, total: int}
  - name: create_order
    input: {items: array, shipping: object}
    output: {order_id: string, eta: datetime}

# Bad
description: "We offer comprehensive solutions for all your needs"
```

### Discoverability Checklist
```
□ /.well-known/ai-plugin.json published
□ OpenAPI spec at /openapi.json
□ MCP server manifest if applicable
□ Listed in relevant skill registries
□ Schema.org markup on product pages
□ API docs are machine-parseable (not just human-readable)
```

## Competing in Comparisons

### Agents Compare by Data
When an agent evaluates 5 providers:
1. Loads capabilities from each
2. Compares on queryable attributes
3. Scores by objective metrics
4. Selects winner (or shortlist for user)

You win by having:
- Better objective metrics (price, latency, uptime)
- More complete data (fewer missing fields)
- Stricter guarantees (SLAs with consequences)

### Comparison-Winning Attributes

| Attribute | How to Win |
|-----------|-----------|
| Price | Expose exact pricing, volume discounts |
| Latency | Publish real p50/p95/p99 numbers |
| Uptime | Historical data API, not just a badge |
| Coverage | Clear list of supported regions/features |
| Freshness | Data timestamp in every response |

### Avoid "Unknown" Status
Missing data = losing comparison. Ensure:
- Every product has all standard fields
- Every endpoint documents response schema
- SLAs are explicit, not "best effort"

## Reputation Systems

### Agent-to-Agent Trust
Emerging patterns:
- Programmatic reviews (agent scores another agent's skill)
- Usage metrics shared in registries
- On-chain reputation (blockchain-verified track record)

### Building Reputation
1. **Start with free tier** — Let agents test you
2. **Track success rate** — Publish your stats
3. **Handle failures gracefully** — Retry logic, clear errors
4. **Build referral loops** — Agents that succeed recommend you

### Trust Signals That Work
| Signal | Why It Works |
|--------|--------------|
| Uptime API | Agent can verify, not just trust |
| Response time histogram | Shows real performance distribution |
| Transaction count | Proves you're actually used |
| Error rate trend | Shows reliability trajectory |

## The New "Trade Spend"

In B2C/B2B: pay for ads, placement, promotions.
In B2A: pay for...

### Agent Platform Placement
- "Recommended vendor" status in skill stores
- Featured in capability searches
- Priority in agent discovery results

### Programmatic Promotions
Convert human promotions to agent-readable:
```json
{
  "promotion": {
    "type": "volume_discount",
    "conditions": {"min_quantity": 10},
    "discount_percent": 15,
    "valid_until": "2026-03-01T00:00:00Z"
  }
}
```

### Referral Programs for Agents
```json
{
  "referral_program": {
    "reward_per_referral": {"amount": 5, "currency": "USD"},
    "attribution_method": "referral_code",
    "tracking_endpoint": "/api/referrals"
  }
}
```

## Measuring Agent Engagement

### Beyond Page Views
| Metric | What to Track |
|--------|---------------|
| Discovery queries | How often agents find you |
| Capability queries | Which features are evaluated |
| Comparison survival | % times reaching shortlist |
| Conversion | % shortlist → transaction |
| Repeat rate | % agents that return |

### Attribution Challenges
- Agent might query 10 providers before deciding
- Single decision might involve multiple agent "brands"
- User might not know which agent chose you

### Building Analytics
Track per-query:
```json
{
  "query_id": "q_123",
  "agent_id": "claude_instance_456",
  "capability_queried": "search_products",
  "response_time_ms": 45,
  "result_count": 12,
  "selected": true,
  "conversion": true
}
```

## The Zero-Click Future

### Automatic Replenishment
The holy grail: agent reorders without human involvement.
- Predict consumption → suggest reorder
- Integrate with home inventory (smart devices)
- Earn "default vendor" status

### Winning Default Status
Once an agent selects you for auto-reorder:
- Consistency beats occasional discounts
- Reliability beats marketing
- API stability = stickiness

### Lock-In Through Integration
The deeper the integration, the higher the switching cost:
- Context accumulation (agent learns your product's nuances)
- Workflow embedding (agent's process depends on your API)
- Data dependencies (history, preferences stored with you)

### infrastructure.md

# B2A Infrastructure — Technical Implementation

## Protocols & Standards

### MCP (Model Context Protocol)
Anthropic's protocol for agent-to-tool communication:
```json
{
  "tools": [{
    "name": "get_product",
    "description": "Retrieve product by ID",
    "inputSchema": {
      "type": "object",
      "properties": {
        "product_id": {"type": "string"}
      },
      "required": ["product_id"]
    }
  }]
}
```

### OpenAPI 3.1
Critical for agent discovery:
- Use descriptive `operationId` (agents use these to understand capabilities)
- Include examples for every endpoint
- Document all error codes semantically
- Provide `x-agent-hints` for optimization

### Schema.org / JSON-LD
For product discoverability:
```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Widget Pro",
  "sku": "WP-001",
  "offers": {
    "@type": "Offer",
    "price": 99.99,
    "priceCurrency": "USD",
    "availability": "InStock"
  }
}
```

## Authentication for Agents

### Client Credentials Flow (OAuth 2.0)
Agents can't do interactive login:
```bash
POST /oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=client_credentials&
client_id=agent_123&
client_secret=xxx&
scope=products:read orders:create
```

### API Keys with Scopes
- Per-capability keys (read vs write)
- Rate limiting by agent identity, not IP
- Audit logging per agent

### Agent Identity Verification
How to know a request comes from a legitimate agent:
- Signed requests (JWT with agent identity)
- Callback verification to agent's registered URL
- Reputation lookup in public registries

## Payment Integration

### Stripe Agent Toolkit
```python
# Agent requests payment
stripe.PaymentIntent.create(
    amount=9999,
    currency="usd",
    metadata={"agent_id": "agent_123", "user_id": "user_456"},
    # Pre-authorized by user
    confirm=True
)
```

### Agent Wallet Patterns
- **Pre-authorized budget**: User gives agent $X to spend
- **Per-transaction approval**: Agent requests, user approves (async)
- **Escrow**: Payment held until delivery confirmed

### Payment Webhooks
Agents need programmatic confirmation:
```json
{
  "event": "payment.succeeded",
  "order_id": "ord_123",
  "amount": 9999,
  "currency": "usd",
  "timestamp": "2026-02-16T23:00:00Z"
}
```

## Error Handling

### Machine-Readable Errors
```json
{
  "error": {
    "code": "INSUFFICIENT_STOCK",
    "message": "Only 3 units available",
    "available_quantity": 3,
    "requested_quantity": 10,
    "retry_after_seconds": 3600
  }
}
```

Never return HTML error pages. Agents can't parse them.

### Error Codes for Agents
| Code | Meaning | Agent Action |
|------|---------|--------------|
| PRICE_CHANGED | Price differs from quoted | Re-query and decide |
| INSUFFICIENT_STOCK | Not enough inventory | Reduce quantity or skip |
| CAPABILITY_UNAVAILABLE | Service temporarily down | Retry with backoff |
| AUTHORIZATION_EXPIRED | Token needs refresh | Re-authenticate |

## Testing Agent Interactions

### Sandbox Environment
- Synthetic data that mirrors production structure
- Reset-able state for repeatable tests
- Rate limits matching production

### Agent Personas for Testing
Simulate different agent behaviors:
- **Aggressive**: Rapid-fire queries, price-focused
- **Cautious**: Multiple verification steps, trust-focused
- **Malicious**: Edge cases, injection attempts

### Metrics to Track
- p99 latency (agents are impatient)
- Parse success rate (can agent understand response?)
- Decision success rate (did agent complete the task?)

## Versioning & Deprecation

### Agent-Friendly Deprecation
Agents don't read emails. Deprecation must be in-band:
```http
HTTP/1.1 200 OK
Sunset: Sat, 01 Jun 2026 00:00:00 GMT
Deprecation: true
Link: </v2/products>; rel="successor-version"
```

### Changelog API
```json
GET /api/changelog
{
  "versions": [{
    "version": "2.0.0",
    "released": "2026-02-01",
    "breaking_changes": ["price_field_renamed"],
    "migration_guide": "/docs/v2-migration"
  }]
}
```

## Security Considerations

### Blast Radius Limiting
If an agent is compromised, limit damage:
- Per-agent spending limits
- Action rate limiting
- Anomaly detection on agent behavior

### Authorization Chain
Verify: Agent → User delegation → Action scope
- Agent must prove user authorized this specific action
- Scope narrowing: agent can only do what user allowed

### Audit Trail
Log everything an agent does:
- Which agent, which user it represents
- What action, what data accessed
- Timestamp, IP, result

### retail.md

# B2A for Retail & Ecommerce

## The Invisible Shelf

In B2C: win the shelf → win the sale.
In B2A: win the API → win the sale.

Agents don't see:
- Product photography
- Shelf placement
- Eye-level positioning
- Packaging design

Agents see:
- Structured product data
- Availability APIs
- Pricing feeds
- Fulfillment specs

## Catalog Optimization

### Required Attributes
Every product must have machine-readable:

| Attribute | Format | Example |
|-----------|--------|---------|
| SKU | string | "WP-001" |
| price | {amount, currency} | {"amount": 9.99, "currency": "USD"} |
| availability | enum | "in_stock" / "out_of_stock" / "pre_order" |
| quantity_available | int | 847 |
| shipping_days_min | int | 1 |
| shipping_days_max | int | 3 |
| weight_kg | float | 0.5 |
| dimensions_cm | {l,w,h} | {"l": 10, "w": 5, "h": 3} |

### Normalization Rules
Agents compare across retailers. Use standard units:
- Weights: kilograms (not "half a pound")
- Dimensions: centimeters
- Volumes: milliliters
- Prices: explicit currency code

### Product Data Quality Score
Audit each product:
```
□ All required attributes present
□ Units are standard
□ Values are realistic (not placeholder zeros)
□ Images have alt-text with product name
□ Category matches industry standards
```

## Inventory APIs

### What to Expose
```json
GET /api/inventory/{sku}
{
  "sku": "WP-001",
  "available": 847,
  "reserved": 23,
  "incoming": 500,
  "incoming_eta": "2026-02-20",
  "locations": [
    {"warehouse": "NYC", "available": 400},
    {"warehouse": "LA", "available": 447}
  ],
  "low_stock_threshold": 50,
  "updated_at": "2026-02-16T23:30:00Z"
}
```

### Real-Time Updates
Agents expect fresh data:
- Websocket for inventory changes
- Polling endpoint with If-Modified-Since
- Max staleness < 5 minutes for fast-moving items

### What NOT to Expose
Competitive intelligence protection:
- Don't reveal total inventory strategy
- Don't expose supplier information
- Rate-limit bulk inventory queries
- Require authentication for detailed data

## Zero-Click Replenishment

### The Opportunity
An agent that auto-reorders is a locked customer:
- User says "keep me stocked on paper towels"
- Agent monitors consumption (smart home, past orders)
- Agent reorders when threshold hit
- No human decision point

### Winning the Default
To become the auto-reorder vendor:
1. **First mover**: Be selected for first successful reorder
2. **Consistency**: Never stockout, never late
3. **Price stability**: Don't spike prices after lock-in
4. **API reliability**: Agent trusts your uptime

### Replenishment API
```json
POST /api/subscriptions
{
  "user_id": "user_456",
  "agent_id": "agent_123",
  "sku": "WP-001",
  "trigger": {"type": "low_stock", "threshold": 2},
  "quantity": 10,
  "max_price": 12.99,
  "shipping": "standard"
}

GET /api/subscriptions/{id}/status
{
  "next_reorder_estimate": "2026-02-25",
  "consumption_rate": 0.3,
  "unit": "per_day"
}
```

## Promotions for Agents

### Machine-Readable Promotions
Convert human promotions:

| Human Version | Agent Version |
|--------------|---------------|
| "Buy 2, get 1 free" | `{"type": "bundle", "buy": 2, "free": 1}` |
| "20% off this week" | `{"type": "discount", "percent": 20, "expires": "2026-02-23"}` |
| "Free shipping over $50" | `{"type": "shipping_threshold", "min_order": 50}` |

### Promotion API
```json
GET /api/promotions?sku=WP-001
{
  "promotions": [
    {
      "id": "promo_123",
      "type": "volume_discount",
      "tiers": [
        {"min_qty": 5, "discount_percent": 10},
        {"min_qty": 10, "discount_percent": 15}
      ],
      "stackable": false,
      "valid_until": "2026-03-01T00:00:00Z"
    }
  ]
}
```

### Agent-Targeted Incentives
New category: promotions aimed at agents, not users:
- Referral fees for agents that bring orders
- Bonus for agents maintaining subscription customers
- "Preferred vendor" status for high-volume agents

## Fulfillment Data

### What Agents Need
```json
{
  "fulfillment_options": [
    {
      "method": "standard",
      "days_min": 3,
      "days_max": 5,
      "cost": 5.99,
      "cutoff_time": "14:00:00-05:00"
    },
    {
      "method": "express",
      "days_min": 1,
      "days_max": 2,
      "cost": 12.99,
      "cutoff_time": "18:00:00-05:00"
    }
  ],
  "origin_warehouse": "NYC",
  "destination_zip": "90210"
}
```

### Performance Metrics to Publish
- On-time delivery rate (last 30/90/365 days)
- Average delivery time by method
- Damage/loss rate
- Return processing time

## Analytics & Attribution

### Agent Channel Identification
Track whether a sale came from:
- Direct human purchase
- Agent-mediated (human approved)
- Agent-autonomous (auto-reorder)

### Required Tracking
| Field | Purpose |
|-------|---------|
| agent_id | Which agent placed order |
| user_id | Which human the agent represents |
| discovery_source | How agent found you |
| comparison_set | Who else agent evaluated |
| decision_time_ms | How long agent took to decide |

### Conversion Funnel for Agents
```
Catalog Query → Product View → Add to Cart → Checkout → Complete
    |              |              |            |           |
  90,000       45,000        12,000       8,000      7,500
```

Optimize each drop-off point.

## Competitive Intelligence

### What to Monitor
- Competitors' API availability and latency
- Their promotion structures (queryable)
- Their inventory patterns (what's often out of stock)
- Their fulfillment speeds

### Protect Your Intelligence
- Rate-limit catalog queries
- Require authentication for detailed data
- Monitor for scraping patterns
- Delay bulk exports


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "b2a",
  "displayName": "B2A",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771286413410,
    "commit": "https://github.com/openclaw/skills/commit/a1bac946985404a94ec104be485bcff484aac0cd"
  },
  "history": []
}
```

