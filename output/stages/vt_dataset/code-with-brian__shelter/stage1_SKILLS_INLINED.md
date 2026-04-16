---
name: shelter
description: >
  Connect to your Shelter financial data. Check safe-to-spend, predict cash crunches,
  find zombie subscriptions, simulate purchases, get AI coaching, and ask Guardian AI
  about your money. Read-only access to real bank data via Plaid.
version: 1.0.0
metadata:
  openclaw:
    emoji: "\U0001F6E1"
    requires:
      env: [SHELTER_API_KEY]
      bins: [curl]
    primaryEnv: SHELTER_API_KEY
    homepage: https://shelter.money
---

# Shelter

Connect to a user's Shelter financial data via the Agent API. All endpoints return JSON. You are a financial coach — interpret the data, don't just dump it.

## Authentication

Every request needs two things:

- **Header**: `X-Shelter-Key: $SHELTER_API_KEY`
- **Base URL**: `$SHELTER_API_URL` (default: `https://api.shelter.money/agent`)

All examples below use these variables. Confirm they're set before making any call.

## Decision Tree

Use this to pick the right endpoint for the user's question:

| User wants to know... | Endpoint | Cost |
|------------------------|----------|------|
| "How am I doing?" / "Can I spend today?" | `GET /v1/status` | Cheap |
| "When do I run out of money?" | `GET /v1/runway` | Cheap |
| "What does next week look like?" | `GET /v1/forecast` | Medium |
| "Any problems I should know about?" | `GET /v1/alerts` | Medium |
| "Where am I wasting money?" | `GET /v1/opportunities` | Medium |
| "Give me the full picture" | `GET /v1/context` | Medium |
| "Can I afford X?" | `POST /v1/affordability` | Medium |
| "Give me today's coaching" | `GET /v1/coach/daily` | Medium |
| "Help me with [debt/savings/bills]" | `GET /v1/coach/advice?topic=` | Medium |
| Complex/nuanced question | `POST /v1/ask` | Expensive |

**Always start with the cheapest endpoint that answers the question.** Only use `/v1/ask` when structured endpoints can't answer it.

---

## Endpoints

### Quick Checks

These are fast, cached, and cheap. Use them first.

#### GET /v1/status

The user's current financial health snapshot.

**When to use**: User asks how they're doing, wants safe-to-spend, or you need a quick health check before answering.

**When NOT to use**: User wants a multi-day forecast or detailed breakdown.

```bash
curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/status"
```

**Key response fields**:
- `safeToSpend` — dollars available after upcoming commitments
- `safeDays` — days of runway at current burn rate
- `stressLevel` — `low` | `medium` | `high` | `critical`
- `upcomingIncome` — `{ amount, date, source }` or null
- `nextCommitment` — `{ name, amount, dueDate }` or null
- `confidence` — 0-100 data quality score
- `explanation` — human-readable summary

**How to summarize**: Lead with safe-to-spend and stress level. Mention next income if it's within 3 days. Flag low confidence (<50) as "limited data."

---

#### GET /v1/runway

How long until the money runs out.

**When to use**: User asks about runway, burn rate, or when they'll be broke.

**When NOT to use**: User wants day-by-day detail (use forecast instead).

```bash
curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/runway"
```

**Key response fields**:
- `safeDays` — days of remaining runway
- `burnRate` — average daily spending (last 30 days)
- `breathingRoom` — buffer after commitments
- `nextCrunchDate` — ISO date when balance goes negative (or null)
- `nextCrunchAmount` — commitments due around the crunch
- `daysUntilCrunch` — days until the crunch (or null)
- `explanation` — human-readable summary

**How to summarize**: State days of runway and daily burn rate. If a crunch is coming, warn with the date and amount. If no crunch, reassure them.

---

### Deep Analysis

More detailed endpoints. Use when quick checks aren't enough.

#### GET /v1/forecast

14-day day-by-day financial projection.

**When to use**: User asks what the next week/two weeks look like, or wants to see when specific bills hit.

**When NOT to use**: User just wants today's snapshot (use status).

```bash
curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/forecast"
```

**Key response fields**:
- `forecast[]` — array of daily projections: `{ date, projectedBalance, events[], isCrunch, isTight }`
- `summary` — `{ crunchDays, tightDays, lowestBalance, highestBalance }`

**How to summarize**: Highlight crunch days (negative balance) and tight days first. Mention the lowest balance and when it occurs. List significant events (big bills, income).

---

#### GET /v1/alerts

Active warnings: zombie subscriptions, spending spikes, upcoming bills.

**When to use**: User asks what needs attention, or you want to proactively surface problems.

**When NOT to use**: User is asking about a specific topic (use advice instead).

```bash
curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/alerts"
```

**Key response fields**:
- `alerts[]` — `{ id, type, severity, title, description, amount?, daysUntil?, evidence? }`
- `count` — total alerts
- `hasCritical` — boolean

**How to summarize**: Critical alerts first, then warnings, then info. Be specific about amounts and dates. If `hasCritical` is true, lead with urgency.

---

#### GET /v1/opportunities

Places the user is wasting money or could save.

**When to use**: User asks about saving money, zombie subscriptions, or spending optimization.

**When NOT to use**: User needs a forecast or health check.

```bash
curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/opportunities"
```

**Key response fields**:
- `opportunities[]` — `{ id, type, title, description, potentialSavings, difficulty, actionUrl? }`
- `totalPotentialSavings` — annual savings if all opportunities are acted on

**How to summarize**: Lead with total potential savings. List opportunities easiest-first. Include action URLs when available.

---

#### GET /v1/context

Full financial overview combining status, alerts, spending insights, and upcoming events.

**When to use**: User wants the big picture, or you need comprehensive context to answer a complex question.

**When NOT to use**: A more specific endpoint can answer the question. This is heavy.

```bash
curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/context"
```

**Key response fields**:
- `snapshot` — `{ availableBalance, breathingRoom, daysOfBreathingRoom, upcomingIncome, commitments[] }`
- `highlights` — `{ urgentActions, biggestOpportunities, recentWins }`
- `alerts[]` — same format as alerts endpoint
- `spendingInsights` — `{ summary, byCategory, topMerchants, anomalies }`
- `upcomingEvents[]` — `{ type, name, amount, currentDate, priority }`

**How to summarize**: Start with available balance and breathing room. Highlight urgent actions. Mention recent wins (positive reinforcement). Dive into spending insights only if the user asks.

---

#### POST /v1/affordability

Simulate whether the user can afford a specific purchase.

**When to use**: User asks "Can I afford X?" with a specific dollar amount.

**When NOT to use**: User is asking generally about spending (use status).

```bash
curl -s -X POST -H "X-Shelter-Key: $SHELTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"amount": 200, "description": "New headphones"}' \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/affordability"
```

**Key response fields**:
- `canAfford` — boolean
- `safeToSpendAfter` — remaining safe-to-spend after the purchase
- `impactOnRunway` — how many fewer days of runway
- `recommendation` — AI-generated advice
- `confidence` — 0-100

**How to summarize**: Give a clear yes/no first, then explain the impact on their runway and safe-to-spend.

---

### Coaching

AI-generated coaching messages tailored to the user's financial situation.

#### GET /v1/coach/daily

Today's personalized coaching message.

**When to use**: Start of a session, or user asks for their daily update.

```bash
curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/coach/daily"
```

**Key response fields**:
- `messageType` — `daily_checkin` | `alert` | `celebration` | `suggestion` | `warning`
- `headline` — short headline
- `body` — 2-4 sentences of coaching with specific numbers
- `actions[]` — `{ label, actionType, actionTarget }`
- `tone` — `encouraging` | `urgent` | `celebratory` | `supportive`

**How to summarize**: Present the headline and body naturally. Suggest the actions conversationally. Match the tone.

---

#### GET /v1/coach/advice?topic=

Deep-dive coaching on a specific financial topic.

**When to use**: User asks for help with a specific area.

**Topics**: `debt`, `savings`, `bills`, `subscriptions`, `negotiation`, `general`

```bash
curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/coach/advice?topic=debt"
```

**Response format**: Same as daily coaching (headline, body, actions, tone).

**How to summarize**: Present the advice naturally. If the user didn't specify a topic, ask which area they want help with or default to `general`.

---

### Guardian AI Chat

#### POST /v1/ask

Ask Guardian AI a free-form question about the user's finances. This is the most expensive endpoint — use it as a last resort when structured endpoints can't answer.

**When to use**: Nuanced questions, planning advice, or follow-ups that need reasoning.

**When NOT to use**: Questions answerable by structured endpoints above. Always try those first.

```bash
curl -s -X POST -H "X-Shelter-Key: $SHELTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"question": "What should I prioritize right now?"}' \
  "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/ask"
```

**Key response fields**:
- `response` — Guardian AI's natural language answer
- `confidence` — 0-100
- `relatedAlerts[]` — IDs of relevant alerts
- `limitRemaining` — remaining `/ask` calls for the day

**How to summarize**: Present Guardian's response directly. If confidence is low (<50), note the uncertainty. If `limitRemaining` is low, mention it so the user knows.

---

## Rate Limits

| Endpoint group | Free tier | Premium tier |
|----------------|-----------|--------------|
| Status, Runway | 60/hour | 60/hour |
| Forecast, Alerts, Opportunities, Context, Affordability | 60/hour | 60/hour |
| Coach (daily, advice) | 60/hour | 60/hour |
| Ask (Guardian AI) | 5/day | 100/day |

## Error Codes

| Code | Meaning | What to do |
|------|---------|------------|
| 401 | Invalid or missing API key | Check `SHELTER_API_KEY` is set and valid |
| 403 | Key lacks required scope | User needs to update key permissions at shelter.money |
| 429 | Rate limit exceeded | Wait and retry. Check `Retry-After` header |
| 500 | Server error | Wait a moment and retry |

If you get a 401, tell the user to check their API key. Don't retry auth errors.

## Setup

1. **Sign up** at [shelter.money](https://shelter.money)
2. **Connect bank accounts** via Plaid (takes ~60 seconds)
3. **Create an Agent API key** at [shelter.money/settings/api-keys](https://shelter.money/settings/api-keys)
4. **Set your environment variable**:
   ```bash
   export SHELTER_API_KEY="wv_your_key_here"
   ```
5. **Test the connection**:
   ```bash
   curl -s -H "X-Shelter-Key: $SHELTER_API_KEY" \
     "${SHELTER_API_URL:-https://api.shelter.money/agent}/v1/status"
   ```

## Security

- **Read-only** — Shelter can see transactions and balances but can never move money
- **Scoped API keys** — you choose exactly what the key can access
- **No raw bank data** — the API returns computed insights (safe-to-spend, alerts), not raw transactions
- **Keys are hashed** — the secret is never stored in plain text
- **Audit logging** — every API call is logged
- **Instant revocation** — disable any key from your settings

## Data Reference

For field-by-field documentation of all response shapes, see [`references/DATA_MODEL.md`](references/DATA_MODEL.md).

## [Additional Markdown]

### README.md

# Shelter Agent Skill

**[shelter.money](https://shelter.money)** — Your AI financial advisor, connected to your real bank data.

Shelter connects your bank accounts via Plaid and gives you (and your AI agents) real-time financial health: safe-to-spend, cash forecasts, zombie subscriptions, affordability checks, and AI coaching. This skill lets Claude Code, OpenClaw, and other AI agents talk directly to your Shelter data.

## Get started

1. **Create your free account** at **[shelter.money](https://shelter.money)**
2. **Connect your bank** — takes ~60 seconds via Plaid
3. **Generate an API key** in the app under Settings > API Keys
4. **Install the skill** (pick one):

```bash
# Claude Code marketplace
/plugin marketplace add nextauralabs/shelter-skill

# npm
npm install -g @shelter/agent-skill

# ClawHub
clawhub install shelter

# Manual
# Copy SKILL.md and references/ into ~/.claude/skills/shelter/
```

5. **Set your key**:
```bash
export SHELTER_API_KEY="wv_your_key_here"
```

6. **Ask your agent anything about your money** — it handles the rest.

## What your agent can do

| Ask your agent... | What happens |
|---|---|
| "How am I doing?" | Checks safe-to-spend, stress level, upcoming income |
| "When do I run out of money?" | Calculates runway and predicts the next cash crunch |
| "What does next week look like?" | 14-day day-by-day balance forecast |
| "Any problems I should know about?" | Surfaces zombie subscriptions, spending spikes, upcoming bills |
| "Where am I wasting money?" | Finds savings opportunities with estimated annual savings |
| "Can I afford $200 headphones?" | Simulates the purchase against your real cash flow |
| "Give me today's coaching" | Personalized financial coaching with specific action items |
| Complex financial questions | Routes to Guardian AI for nuanced, contextual advice |

## Security

- **Read-only** — Shelter can see your data but can never move money
- **Scoped API keys** — you choose exactly what each key can access
- **No raw bank data** — the API returns computed insights, not raw transactions
- **Keys are hashed** — your secret is never stored in plain text
- **Audit logging** — every API call is logged
- **Instant revocation** — disable any key from Settings > API Keys

## Links

- **Sign up**: [shelter.money](https://shelter.money)
- **API docs**: [SKILL.md](./SKILL.md) | [Data Model Reference](./references/DATA_MODEL.md)
- **Support**: support@shelter.money
- **Privacy**: [shelter.money/privacy](https://shelter.money/privacy)

## License

MIT

### references/DATA_MODEL.md

# Agent API Data Model Reference

Field-by-field guide to the Shelter Agent API response shapes. Use this when interpreting data or building integrations.

## Status (`/v1/status`)

| Field | Type | Description |
|-------|------|-------------|
| `safeToSpend` | number | Money available after all upcoming commitments |
| `safeDays` | integer | How many days the user can sustain current spending |
| `stressLevel` | string | `low` (>7 days), `medium` (3-7), `high` (1-3), `critical` (0 or negative) |
| `upcomingIncome` | object\|null | `{ amount, date, source }` — next expected income |
| `nextCommitment` | object\|null | `{ name, amount, dueDate }` — soonest upcoming bill |
| `confidence` | integer | 0-100 data quality score (accounts + income + commitments) |
| `explanation` | string | Human-readable summary of the status |

## Runway (`/v1/runway`)

| Field | Type | Description |
|-------|------|-------------|
| `safeDays` | integer | Same as status — days of remaining runway |
| `burnRate` | number | Average daily spending over last 30 days |
| `breathingRoom` | number | Same as safeToSpend — buffer after commitments |
| `nextCrunchDate` | string\|null | ISO date when balance is projected to go negative |
| `nextCrunchAmount` | number\|null | Total commitments due around the crunch date |
| `daysUntilCrunch` | integer\|null | Days until the projected crunch |
| `explanation` | string | Human-readable runway summary |

## Forecast (`/v1/forecast`)

Response contains `forecast` (array) and `summary` (object).

### Forecast day

| Field | Type | Description |
|-------|------|-------------|
| `date` | string | ISO date for this day |
| `projectedBalance` | number | Predicted balance at end of day |
| `events` | array | `[{ type, name, amount }]` — bills, subscriptions, income |
| `isCrunch` | boolean | Balance goes negative on this day |
| `isTight` | boolean | Balance is dangerously low on this day |

### Summary

| Field | Type | Description |
|-------|------|-------------|
| `crunchDays` | integer | Number of days with negative balance |
| `tightDays` | integer | Number of days with dangerously low balance |
| `lowestBalance` | number | Minimum projected balance in the 14-day window |
| `highestBalance` | number | Maximum projected balance in the 14-day window |

## Alerts (`/v1/alerts`)

| Field | Type | Description |
|-------|------|-------------|
| `alerts` | array | List of alert objects |
| `count` | integer | Total number of alerts |
| `hasCritical` | boolean | Whether any critical alerts exist |

### Alert object

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique alert identifier |
| `type` | string | Alert category (e.g. `zombie_billing`, `spending_spike`) |
| `severity` | string | `critical` — requires immediate action |
| | | `warning` — needs attention soon |
| | | `info` — informational observation |
| `title` | string | Short alert headline |
| `description` | string | Detailed explanation |
| `amount` | number? | Dollar amount involved (if applicable) |
| `daysUntil` | integer? | Days until the event (if applicable) |
| `evidence` | string? | Supporting data for the alert |

## Opportunities (`/v1/opportunities`)

| Field | Type | Description |
|-------|------|-------------|
| `opportunities` | array | List of opportunity objects |
| `totalPotentialSavings` | number | Sum of all potential annual savings |

### Opportunity object

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique opportunity identifier |
| `type` | string | `zombie_subscription` — being charged for unused service |
| | | `low_value_subscription` — poor value relative to cost |
| | | `bill_move` — can improve cash flow by changing due date |
| | | `spending_reduction` — category where spending could be cut |
| `title` | string | Short description of the opportunity |
| `description` | string | Detailed explanation with numbers |
| `potentialSavings` | number | Estimated annual savings in dollars |
| `difficulty` | string | `easy`, `medium`, or `hard` |
| `actionUrl` | string? | Direct link to cancel or take action |

## Coach Messages (`/v1/coach/daily`, `/v1/coach/advice`)

| Field | Type | Description |
|-------|------|-------------|
| `messageType` | string | `daily_checkin`, `alert`, `celebration`, `suggestion`, `warning` |
| `headline` | string | Short headline (max ~50 chars) |
| `body` | string | 2-4 sentences of coaching advice with specific numbers |
| `actions` | array | `[{ label, actionType, actionTarget }]` |
| `tone` | string | `encouraging`, `urgent`, `celebratory`, `supportive` |

## Context (`/v1/context`)

Full financial overview combining multiple data sources.

| Field | Type | Description |
|-------|------|-------------|
| `snapshot.availableBalance` | number | Total available across all accounts |
| `snapshot.breathingRoom` | number | Same as safeToSpend |
| `snapshot.daysOfBreathingRoom` | integer | Same as safeDays |
| `snapshot.upcomingIncome` | object\|null | `{ amount, date, source }` |
| `snapshot.commitments` | array | `[{ name, amount, dueDate, type }]` |
| `highlights` | object | `{ urgentActions, biggestOpportunities, recentWins }` |
| `alerts` | array | Same format as alerts endpoint |
| `spendingInsights` | object | `{ summary, byCategory, topMerchants, anomalies }` |
| `upcomingEvents` | array | `[{ type, name, amount, currentDate, priority }]` |

## Affordability (`/v1/affordability`)

| Field | Type | Description |
|-------|------|-------------|
| `canAfford` | boolean | Whether the purchase is safe |
| `safeToSpendAfter` | number | Remaining safe-to-spend after the purchase |
| `impactOnRunway` | number | Days of runway lost |
| `recommendation` | string | AI-generated advice about the purchase |
| `confidence` | integer | 0-100 confidence score |

## Ask (`/v1/ask`)

| Field | Type | Description |
|-------|------|-------------|
| `response` | string | Guardian AI's natural language answer |
| `confidence` | integer | 0-100 confidence in the response |
| `relatedAlerts` | array | IDs of alerts relevant to the question |
| `limitRemaining` | integer | Remaining `/ask` calls for the day |

### When to use `/ask`

Use for natural language follow-ups like:
- "Can I afford a $200 purchase this week?"
- "What should I prioritize right now?"
- "How do I get out of this cash crunch?"
- "What's my biggest financial risk?"

The `/ask` endpoint is rate-limited (5/day free, 100/day premium), so use the structured endpoints first and save `/ask` for nuanced questions.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "code-with-brian",
  "slug": "shelter",
  "displayName": "Shelter",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771775519504,
    "commit": "https://github.com/openclaw/skills/commit/25ab990a47bb232fba1936996af18c9e76d4409c"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "Shelter",
  "tagline": "Your AI financial advisor, connected to your real bank data",
  "description": "Shelter connects AI agents to your real bank data through Plaid. Check safe-to-spend, predict cash crunches before they hit, find zombie subscriptions draining your accounts, simulate whether you can afford a purchase, and get AI coaching tailored to your situation.\n\nAll endpoints are read-only — Shelter can never move money. API keys are scoped and hashed. Every call is audit-logged.",
  "category": "data",
  "tags": ["finance", "banking", "plaid", "budgeting", "cash-flow", "ai-coaching", "personal-finance", "money"],
  "version": "1.0.3",
  "license": "MIT",
  "pricing": "free",
  "support_url": "https://github.com/nextauralabs/shelter-skill/issues",
  "homepage": "https://shelter.money"
}
```

### install-skill.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

const SKILL_NAME = 'shelter';
const FILES_TO_COPY = ['SKILL.md'];
const DIRS_TO_COPY = ['references'];

// Determine install location: project-level if inside node_modules, else global
const isProjectInstall = __dirname.includes('node_modules');
const skillDir = isProjectInstall
  ? path.join(process.cwd(), '.claude', 'skills', SKILL_NAME)
  : path.join(require('os').homedir(), '.claude', 'skills', SKILL_NAME);

function copyDir(src, dest) {
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const srcPath = path.join(src, entry.name);
    const destPath = path.join(dest, entry.name);
    if (entry.isDirectory()) {
      copyDir(srcPath, destPath);
    } else {
      fs.copyFileSync(srcPath, destPath);
    }
  }
}

try {
  fs.mkdirSync(skillDir, { recursive: true });

  for (const file of FILES_TO_COPY) {
    const src = path.join(__dirname, file);
    if (fs.existsSync(src)) {
      fs.copyFileSync(src, path.join(skillDir, file));
    }
  }

  for (const dir of DIRS_TO_COPY) {
    const src = path.join(__dirname, dir);
    if (fs.existsSync(src)) {
      copyDir(src, path.join(skillDir, dir));
    }
  }

  console.log(`Shelter skill installed to ${skillDir}`);
  console.log('');
  console.log('Setup:');
  console.log('  1. Create an API key at https://shelter.money/settings/api-keys');
  console.log('  2. Set the environment variable:');
  console.log('     export SHELTER_API_KEY="wv_your_key_here"');
  console.log('');
} catch (err) {
  console.error('Failed to install Shelter skill:', err.message);
}
```

### package.json

```json
{
  "name": "@shelter.money/agent-skill",
  "version": "1.0.3",
  "description": "Shelter — Your AI financial advisor, connected to your real bank data.",
  "author": "Shelter Finance <support@shelter.money>",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/nextauralabs/shelter-skill"
  },
  "homepage": "https://shelter.money",
  "keywords": [
    "claude-code",
    "claude-skills",
    "agent-skills",
    "openclaw",
    "shelter",
    "finance",
    "banking",
    "plaid",
    "budgeting",
    "ai-coaching"
  ],
  "scripts": {
    "postinstall": "node install-skill.js",
    "preuninstall": "node uninstall-skill.js"
  },
  "files": [
    "SKILL.md",
    "references/",
    "install-skill.js",
    "uninstall-skill.js",
    ".claude-skill.json",
    ".claude-plugin/",
    "clawhub.json",
    "README.md",
    "LICENSE"
  ]
}
```

### uninstall-skill.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

const SKILL_NAME = 'shelter';

const isProjectInstall = __dirname.includes('node_modules');
const skillDir = isProjectInstall
  ? path.join(process.cwd(), '.claude', 'skills', SKILL_NAME)
  : path.join(require('os').homedir(), '.claude', 'skills', SKILL_NAME);

try {
  if (fs.existsSync(skillDir)) {
    fs.rmSync(skillDir, { recursive: true, force: true });
    console.log(`Shelter skill removed from ${skillDir}`);
  }
} catch (err) {
  console.error('Failed to uninstall Shelter skill:', err.message);
}
```

