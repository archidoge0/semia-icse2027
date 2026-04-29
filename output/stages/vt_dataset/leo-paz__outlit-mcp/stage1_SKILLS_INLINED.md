---
name: outlit-mcp
description: Use when querying Outlit customer data via MCP tools (outlit_*). Triggers on customer analytics, revenue metrics, activity timelines, cohort analysis, churn risk assessment, SQL queries against analytics data, or any Outlit data exploration task.
---

# Outlit MCP Server

Query customer intelligence data through 6 MCP tools covering customer and user profiles, revenue metrics, activity timelines, and raw SQL analytics access.

## Quick Start

| What you need | Tool |
|---------------|------|
| Browse/filter customers | `outlit_list_customers` |
| Browse/filter users | `outlit_list_users` |
| Single customer deep dive | `outlit_get_customer` |
| Customer activity history | `outlit_get_timeline` |
| Custom analytics / aggregations | `outlit_query` (SQL) |
| Discover tables & columns | `outlit_schema` |

**Before writing SQL:** Always call `outlit_schema` first to discover available tables and columns.

### Common Patterns

**Find at-risk customers:**
```json
{
  "tool": "outlit_list_customers",
  "billingStatus": "PAYING",
  "noActivityInLast": "30d",
  "orderBy": "mrr_cents",
  "orderDirection": "desc"
}
```

**Revenue breakdown (SQL):**
```json
{
  "tool": "outlit_query",
  "sql": "SELECT billing_status, count(*) as customers, sum(mrr_cents)/100 as mrr_dollars FROM customer_dimensions GROUP BY 1 ORDER BY 3 DESC"
}
```

---

## MCP Setup

### Get an API Key

Go to **Settings > MCP Integration** in the Outlit dashboard ([app.outlit.ai](https://app.outlit.ai)).

### Auto-Detection Setup

Detect the current environment and run the appropriate setup command:

1. **Check for Claude Code** — If running inside Claude Code (check if `claude` CLI is available), run:
   ```bash
   claude mcp add outlit https://mcp.outlit.ai/mcp -- --header "Authorization: Bearer API_KEY"
   ```

2. **Check for Cursor** — If `.cursor/mcp.json` exists in the project or home directory, add to that file:
   ```json
   {
     "mcpServers": {
       "outlit": {
         "url": "https://mcp.outlit.ai/mcp",
         "headers": { "Authorization": "Bearer API_KEY" }
       }
     }
   }
   ```

3. **Check for Claude Desktop** — If `claude_desktop_config.json` exists at `~/Library/Application Support/Claude/` (macOS) or `%APPDATA%/Claude/` (Windows), add to that file:
   ```json
   {
     "mcpServers": {
       "outlit": {
         "url": "https://mcp.outlit.ai/mcp",
         "headers": { "Authorization": "Bearer API_KEY" }
       }
     }
   }
   ```

Ask the user for their API key if not provided. Replace `API_KEY` with the actual key.

### Verify Connection

Call `outlit_schema` to confirm the connection is working.

---

## Tool Reference

### outlit_list_customers

Filter and paginate customers.

| Key Params | Values |
|------------|--------|
| `billingStatus` | NONE, TRIALING, PAYING, CHURNED |
| `hasActivityInLast` / `noActivityInLast` | 7d, 14d, 30d, 90d (mutually exclusive) |
| `mrrAbove` / `mrrBelow` | cents (10000 = $100) |
| `search` | name or domain |
| `orderBy` | last_activity_at, first_seen_at, name, mrr_cents |
| `limit` | 1-1000 (default: 20) |
| `cursor` | pagination token |

### outlit_list_users

Filter and paginate users.

| Key Params | Values |
|------------|--------|
| `journeyStage` | DISCOVERED, SIGNED_UP, ACTIVATED, ENGAGED, INACTIVE |
| `customerId` | filter by customer |
| `hasActivityInLast` / `noActivityInLast` | Nd, Nh, or Nm (e.g., 7d, 24h) — mutually exclusive |
| `search` | email or name |
| `orderBy` | last_activity_at, first_seen_at, email |
| `limit` | 1-1000 (default: 20) |
| `cursor` | pagination token |

### outlit_get_customer

Single customer deep dive. Accepts customer ID, domain, or name.

| Key Params | Values |
|------------|--------|
| `customer` | customer ID, domain, or name (required) |
| `include` | `users`, `revenue`, `recentTimeline`, `behaviorMetrics` |
| `timeframe` | 7d, 14d, 30d, 90d (default: 30d) |

Only request the `include` sections you need — omitting unused ones is faster.

### outlit_get_timeline

Activity timeline for a customer.

| Key Params | Values |
|------------|--------|
| `customer` | customer ID or domain (required) |
| `channels` | SDK, EMAIL, SLACK, CALL, CRM, BILLING, SUPPORT, INTERNAL |
| `eventTypes` | filter by specific event types |
| `timeframe` | 7d, 14d, 30d, 90d, all (default: 30d) |
| `startDate` / `endDate` | ISO 8601 (mutually exclusive with timeframe) |
| `limit` | 1-1000 (default: 50) |
| `cursor` | pagination token |

### outlit_query

Raw SQL against ClickHouse analytics tables. **SELECT only.** See [SQL Reference](references/sql-reference.md) for ClickHouse syntax and security model.

| Key Params | Values |
|------------|--------|
| `sql` | SQL SELECT query (required) |
| `limit` | 1-10000 (default: 1000) |

Available tables: `events`, `customer_dimensions`, `user_dimensions`, `mrr_snapshots`.

### outlit_schema

Discover tables and columns. Call with no params for all tables, or `table: "events"` for a specific table. Always call this before writing SQL.

---

## Data Model

**Billing status:** NONE → TRIALING → PAYING → CHURNED

**Journey stages:** DISCOVERED → SIGNED_UP → ACTIVATED → ENGAGED → INACTIVE

**Data formats:**
- Monetary values in cents (divide by 100 for dollars)
- Timestamps in ISO 8601
- IDs with string prefixes (`cust_`, `contact_`, `evt_`)

**Pagination:** All list endpoints use cursor-based pagination. Check `pagination.hasMore` before requesting more pages. Pass `pagination.nextCursor` as `cursor` for the next page.

---

## Best Practices

1. **Call `outlit_schema` before writing SQL** — discover columns, don't guess
2. **Use customer tools for single lookups** — don't use SQL for individual customer queries
3. **Filter at the source** — use tool params and WHERE clauses, not post-fetch filtering
4. **Only request needed includes** — omit unused `include` options for faster responses
5. **Always add time filters to event SQL** — `WHERE occurred_at >= now() - INTERVAL N DAY`
6. **Convert cents to dollars** — divide monetary values by 100 for display
7. **Use LIMIT in SQL** — cap result sets to avoid large data transfers

## Known Limitations

1. **SQL is read-only** — no INSERT, UPDATE, DELETE
2. **Organization isolation** — cannot query other organizations' data
3. **Timeline requires a customer** — cannot query timeline across all customers
4. **MRR filtering is post-fetch** — may be slower on large datasets in list_customers
5. **Event queries need time filters** — queries without date ranges scan all data
6. **ClickHouse syntax** — uses different functions than MySQL/PostgreSQL (see [SQL Reference](references/sql-reference.md))

---

## Tool Gotchas

| Tool | Gotcha |
|------|--------|
| `outlit_list_customers` | `hasActivityInLast` and `noActivityInLast` are mutually exclusive |
| `outlit_list_customers` | `search` checks name and domain only |
| `outlit_get_customer` | `behaviorMetrics` depends on timeframe — extend it if empty |
| `outlit_get_timeline` | `timeframe` and `startDate`/`endDate` are mutually exclusive |
| `outlit_query` | Use ClickHouse date syntax: `now() - INTERVAL 30 DAY`, not `DATE_SUB()` |
| `outlit_query` | `properties` column is JSON — use `JSONExtractString(properties, 'key')` |

---

## References

| Reference | When to Read |
|-----------|--------------|
| [SQL Reference](references/sql-reference.md) | ClickHouse syntax, security model, query patterns |
| [Workflows](references/workflows.md) | Multi-step analysis: churn risk, revenue dashboards, account health |

## [Additional Markdown]

### references/sql-reference.md

# SQL Reference

ClickHouse-specific syntax, security model, and query patterns for `outlit_query`.

**Always call `outlit_schema` first** to discover tables and columns before writing SQL.

---

## Available Tables

| Table | Description |
|-------|-------------|
| `events` | Activity events from all channels (SDK, email, Slack, calls, CRM, billing) |
| `customer_dimensions` | Customer attributes, billing status, revenue metrics |
| `user_dimensions` | User attributes, journey stages, activity timestamps |
| `mrr_snapshots` | Daily MRR snapshots for trend analysis |

Use `outlit_schema` with a table name for full column definitions.

---

## ClickHouse Syntax

ClickHouse differs from MySQL/PostgreSQL. Use these patterns:

### Date/Time Functions

```sql
-- Current time
now()
today()

-- Date extraction
toDate(occurred_at)
toStartOfMonth(occurred_at)
toStartOfWeek(occurred_at)
toHour(occurred_at)
toDayOfWeek(occurred_at)

-- Date arithmetic (NOT DATE_SUB)
occurred_at >= now() - INTERVAL 30 DAY
occurred_at BETWEEN '2025-01-01' AND '2025-01-31'

-- Date formatting
formatDateTime(occurred_at, '%Y-%m-%d')

-- Date diff
dateDiff('day', first_seen_at, now()) as days_since_signup
```

### Conditional Aggregation

```sql
-- ClickHouse-specific conditional counts
countIf(billing_status = 'PAYING') as paying_count
sumIf(mrr_cents, billing_status = 'PAYING') as paying_mrr

-- CASE expressions
CASE
  WHEN mrr_cents > 100000 THEN 'Enterprise'
  WHEN mrr_cents > 10000 THEN 'Mid-Market'
  ELSE 'SMB'
END as segment
```

### String & Array Operations

```sql
-- Split string
splitByChar('@', email)[2] as domain

-- JSON extraction from properties column
JSONExtractString(properties, 'path') as page_path

-- Array contains
has(arrayOfTags, 'important')
```

### Window Functions

```sql
-- Month-over-month change
lagInFrame(total_mrr) OVER (ORDER BY snapshot_date) as prev_mrr
```

---

## Security Model

- **Read-only access** — only SELECT queries are allowed
- **Organization isolation** — queries are automatically scoped to your organization's data
- Standard ClickHouse functions, JOINs, aggregations, window functions, CTEs, and subqueries are all supported

---

## Error Codes

| Code | Meaning | Fix |
|------|---------|-----|
| `SYNTAX_ERROR` | SQL doesn't parse | Use ClickHouse syntax, not MySQL/PostgreSQL |
| `TABLE_NOT_FOUND` | Table doesn't exist | Run `outlit_schema` to see available tables |
| `FUNCTION_NOT_ALLOWED` | Blocked function | Use standard ClickHouse functions |
| `QUERY_NOT_ALLOWED` | Non-SELECT query | Only SELECT is allowed |
| `EXECUTION_ERROR` | Runtime error | Add time filters, reduce scope, use LIMIT |

---

## Representative Query Patterns

These demonstrate ClickHouse idioms. The agent can compose variations from these.

**Churn analysis with conditional aggregation:**
```sql
SELECT toStartOfMonth(first_seen_at) as cohort,
       count(*) as total,
       countIf(billing_status = 'PAYING') as paying,
       countIf(billing_status = 'CHURNED') as churned,
       countIf(billing_status = 'CHURNED') * 100.0 / count(*) as churn_rate
FROM customer_dimensions
WHERE first_seen_at >= now() - INTERVAL 12 MONTH
GROUP BY 1 ORDER BY 1
```

**At-risk customers with date diff:**
```sql
SELECT customer_id, name, domain, mrr_cents/100 as mrr_dollars,
       dateDiff('day', last_activity_at, now()) as days_inactive
FROM customer_dimensions
WHERE billing_status = 'PAYING' AND last_activity_at < now() - INTERVAL 30 DAY
ORDER BY mrr_cents DESC LIMIT 25
```

**Cross-table JOIN with activity:**
```sql
SELECT cd.customer_id, cd.name, cd.mrr_cents/100 as mrr,
       count(DISTINCT e.event_id) as event_count,
       count(DISTINCT e.user_id) as active_users
FROM customer_dimensions cd
LEFT JOIN events e ON cd.customer_id = e.customer_id
  AND e.occurred_at >= now() - INTERVAL 30 DAY
WHERE cd.billing_status = 'PAYING'
GROUP BY cd.customer_id, cd.name, cd.mrr_cents
ORDER BY event_count DESC LIMIT 25
```

**MRR trend with snapshots:**
```sql
SELECT snapshot_date, sum(mrr_cents)/100 as total_mrr,
       count(DISTINCT customer_id) as paying_customers
FROM mrr_snapshots
WHERE snapshot_date >= today() - 90
GROUP BY 1 ORDER BY 1
```

**Feature adoption with distinct users:**
```sql
SELECT event_type as feature,
       count(DISTINCT user_id) as unique_users,
       count(*) as total_uses
FROM events
WHERE occurred_at >= now() - INTERVAL 30 DAY
GROUP BY 1 ORDER BY 2 DESC LIMIT 20
```

---

## Performance Tips

1. **Always add time filters** — `WHERE occurred_at >= now() - INTERVAL N DAY` for events
2. **Use LIMIT** — Cap result sets, don't return millions of rows
3. **Select specific columns** — Avoid `SELECT *`
4. **Filter early** — Put WHERE conditions before aggregations
5. **Aggregate server-side** — Use GROUP BY instead of fetching raw rows

---

## When to Use SQL vs Customer Tools

| Use Case | Tool |
|----------|------|
| Single customer lookup | `outlit_get_customer` |
| Customer list with filters | `outlit_list_customers` |
| Activity timeline | `outlit_get_timeline` |
| Revenue for one customer | `outlit_get_customer` with `include: ["revenue"]` |
| Aggregate metrics (MRR, churn, cohorts) | `outlit_query` (SQL) |
| Custom analytics, JOINs, time-series | `outlit_query` (SQL) |

### references/workflows.md

# Common Workflows

Multi-step tool orchestration patterns for business analysis.

---

## Churn Risk Analysis

Identify at-risk paying customers and investigate patterns.

**Step 1: Find at-risk customers**

Use `outlit_list_customers` with `billingStatus: "PAYING"`, `noActivityInLast: "30d"`, sorted by `mrr_cents` desc.

**Step 2: Deep dive on high-value accounts**

For each high-MRR customer, call `outlit_get_customer` with `include: ["users", "revenue", "behaviorMetrics"]` and `timeframe: "90d"`. Check `behaviorMetrics.activityCount` and `lastEmailAt` / `lastMeetingAt`.

**Step 3: Check activity timeline**

Call `outlit_get_timeline` with `channels: ["EMAIL", "CALL", "CRM"]` to see when engagement dropped and the last meaningful interaction.

**Step 4: Aggregate churn patterns (SQL)**

```sql
SELECT attribution_channel, count(*) as churned,
       sum(mrr_cents)/100 as lost_mrr
FROM customer_dimensions
WHERE billing_status = 'CHURNED'
  AND churned_at >= now() - INTERVAL 90 DAY
GROUP BY 1 ORDER BY 3 DESC
```

**Present as:** At-risk customer list with MRR, days inactive, last contact. Patterns and recommended outreach actions.

---

## Revenue Dashboard

Comprehensive revenue overview combining SQL queries.

**Step 1:** MRR by billing status — `SELECT billing_status, count(*) as customers, sum(mrr_cents)/100 as mrr FROM customer_dimensions GROUP BY 1`

**Step 2:** MRR trend — `SELECT snapshot_date, sum(mrr_cents)/100 as total_mrr FROM mrr_snapshots WHERE snapshot_date >= today() - 365 GROUP BY 1 ORDER BY 1`

**Step 3:** Attribution — `SELECT attribution_channel, count(*) as customers, sum(mrr_cents)/100 as mrr FROM customer_dimensions WHERE billing_status = 'PAYING' AND attribution_channel != '' GROUP BY 1 ORDER BY 3 DESC`

**Step 4:** Churn — `SELECT toStartOfMonth(churned_at) as month, count(*) as churned, sum(mrr_cents)/100 as lost_mrr FROM customer_dimensions WHERE churned_at IS NOT NULL AND churned_at >= now() - INTERVAL 12 MONTH GROUP BY 1 ORDER BY 1 DESC`

**Present as:** Total MRR, MoM trend, customer count by status, top channels, churn rate.

---

## Account Health Check

Deep dive on a single customer account.

**Step 1:** Full profile — `outlit_get_customer` with `include: ["users", "revenue", "recentTimeline", "behaviorMetrics"]` and `timeframe: "30d"`.

**Step 2:** Detailed timeline — `outlit_get_timeline` with `limit: 100` to see full activity history.

**Step 3:** Peer comparison (SQL) — Compare to similar customers on same plan:

```sql
SELECT customer_id, name, mrr_cents/100 as mrr, last_activity_at
FROM customer_dimensions
WHERE billing_status = 'PAYING' AND plan = '<customer_plan>'
ORDER BY mrr_cents DESC LIMIT 10
```

**Present as:** Account overview, key contacts, engagement health, revenue history, peer comparison.

---

## Executive Summary

High-level business metrics for stakeholder updates.

**Step 1:** Business state — `SELECT billing_status, count(*) as customers, sum(mrr_cents)/100 as mrr FROM customer_dimensions GROUP BY 1 ORDER BY 3 DESC`

**Step 2:** MRR trend (6 months) — `SELECT snapshot_date, sum(mrr_cents)/100 as mrr FROM mrr_snapshots WHERE snapshot_date >= today() - 180 GROUP BY 1 ORDER BY 1`

**Step 3:** At-risk revenue — `outlit_list_customers` with `billingStatus: "PAYING"`, `noActivityInLast: "30d"`, sorted by `mrr_cents` desc, `limit: 10`. Sum their MRR for at-risk total.

**Present as:** Total MRR (+/- MoM%), paying customer count, trial pipeline, at-risk MRR, one-sentence health summary.

---

## Workflow Tips

1. **Start broad, then narrow** — Overview queries first, then drill into specifics
2. **Use customer tools for single lookups** — Don't use SQL for individual customer data
3. **Cache early results** — Reference customer IDs from initial queries in follow-ups
4. **Convert monetary values** — All MRR/revenue in cents, divide by 100 for display
5. **Synthesize insights** — Don't dump raw responses, summarize findings for the user


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leo-paz",
  "slug": "outlit-mcp",
  "displayName": "Outlit MCP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771184467662,
    "commit": "https://github.com/openclaw/skills/commit/4bb9a9de62e971dc0f4a2d1b2fbc4522773b975d"
  },
  "history": []
}
```

