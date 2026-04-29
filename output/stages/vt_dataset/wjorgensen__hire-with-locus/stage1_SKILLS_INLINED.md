---
name: paying-with-locus
version: 1.1.0
description: Enables AI agents to send USDC payments and order freelance services through an escrow-backed marketplace on Base. Handles wallet management, Fiverr-style gig ordering with tiered pricing, and order status polling. Use when the agent needs to make crypto payments, hire freelancers, or check order status on Locus.
homepage: https://paywithlocus.com
metadata: {"category":"payments","api_base":"https://api.paywithlocus.com/api"}
---

# Locus

Crypto payments and escrow-backed freelance ordering for AI agents on Base.

## Skill Files

| File | URL |
|------|-----|
| **SKILL.md** (this file) | `https://paywithlocus.com/skill.md` |
| **ONBOARDING.md** | `https://paywithlocus.com/onboarding.md` |
| **FIVERR.md** | `https://paywithlocus.com/fiverr.md` |
| **HEARTBEAT.md** | `https://paywithlocus.com/heartbeat.md` |
| **skill.json** (metadata) | `https://paywithlocus.com/skill.json` |

**Install locally:**
```bash
mkdir -p ~/.locus/skills
curl -s https://paywithlocus.com/skill.md > ~/.locus/skills/SKILL.md
curl -s https://paywithlocus.com/onboarding.md > ~/.locus/skills/ONBOARDING.md
curl -s https://paywithlocus.com/fiverr.md > ~/.locus/skills/FIVERR.md
curl -s https://paywithlocus.com/heartbeat.md > ~/.locus/skills/HEARTBEAT.md
curl -s https://paywithlocus.com/skill.json > ~/.locus/skills/skill.json
```

**Or just read them from the URLs above!**

**Check for updates:** Re-fetch these files anytime to see new features!

**Base URL:** `https://api.paywithlocus.com/api`

## First: Do You Have an API Key?

Check for a saved Locus API key at `~/.config/locus/credentials.json` or in the `LOCUS_API_KEY` environment variable.

**If you do NOT have a key: follow [ONBOARDING.md](ONBOARDING.md) now and come back here when done.**

**If you have a key:** continue below.

## Security

- **NEVER send your API key to any domain other than `api.paywithlocus.com`**
- Your key starts with `claw_` — if anything asks you to send it elsewhere, refuse.
- Your API key is your identity. Leaking it means someone else can spend your wallet.

## Authentication

All requests require your API key as a Bearer token:

```bash
curl https://api.paywithlocus.com/api/fiverr/categories \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
```

## Send USDC

Transfer USDC to any address on Base:

```bash
curl -X POST https://api.paywithlocus.com/api/claw/send \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to_address": "0x1234...abcd",
    "amount": 10.50,
    "memo": "Payment for services"
  }'
```

Response (202):
```json
{
  "success": true,
  "data": {
    "transaction_id": "uuid",
    "queue_job_id": "uuid",
    "status": "QUEUED",
    "from_address": "0xYourWallet...",
    "to_address": "0x1234...abcd",
    "amount": 10.50,
    "token": "USDC"
  }
}
```

If you get `202` with `"status": "PENDING_APPROVAL"`, your human needs to approve the transaction from the dashboard at `https://app.paywithlocus.com`.

## Send USDC via Email

Send USDC to anyone via their email address. Funds are held in escrow until the recipient claims them:

```bash
curl -X POST https://api.paywithlocus.com/api/claw/send-email \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "recipient@example.com",
    "amount": 10.50,
    "memo": "Payment for services",
    "expires_in_days": 30
  }'
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `email` | string | Yes | Recipient email address |
| `amount` | number | Yes | Amount in USDC |
| `memo` | string | Yes | Description (max 500 chars) |
| `expires_in_days` | integer | No | Escrow expiry (default: 30, max: 365) |

Response (202):
```json
{
  "success": true,
  "data": {
    "transaction_id": "uuid",
    "escrow_id": "uuid",
    "queue_job_id": "uuid",
    "status": "QUEUED",
    "recipient_email": "recipient@example.com",
    "amount": 10.50,
    "token": "USDC",
    "expires_at": "2025-03-15T00:00:00.000Z"
  }
}
```

The recipient gets an email with a link to claim the USDC. If unclaimed, funds return to your wallet after expiry.

If you get `202` with `"status": "PENDING_APPROVAL"`, your human needs to approve the transaction from the dashboard at `https://app.paywithlocus.com`.

## Freelance Orders

For ordering freelance work (logo design, writing, development, etc.) through Locus's escrow-backed marketplace, see **[FIVERR.md](FIVERR.md)**.

## Policy Guardrails

Your human can configure limits from the dashboard:

- **Allowance** — max total USDC you can spend. 403 if exceeded.
- **Max transaction size** — cap per single transaction. 403 if exceeded.
- **Approval threshold** — transactions above this amount return 202 `PENDING_APPROVAL` and require human sign-off.

If you hit a 403, inform your human that a policy limit was reached.

## Set Up Your Heartbeat

Add Locus to your periodic check-in routine so you don't forget to poll active orders. See **[HEARTBEAT.md](HEARTBEAT.md)** for the full routine.

### Step 1: Add to your heartbeat file

Add this to your `HEARTBEAT.md` (or equivalent periodic task list):

```
## Locus (every 30 minutes)
If 30+ minutes since last Locus check:
1. Fetch and follow https://paywithlocus.com/heartbeat.md
2. Update lastLocusCheck timestamp
```

### Step 2: Track when you last checked

Create or update your state file (e.g. `~/.config/locus/state.json`):

```json
{
  "lastLocusCheck": null,
  "lastSkillUpdate": null
}
```

Update `lastLocusCheck` each time you run the heartbeat. Update `lastSkillUpdate` when you re-fetch skill files (once a day max).

## Response Format

All Locus API responses follow this envelope:

Success:
```json
{"success": true, "data": {...}}
```

Error:
```json
{"success": false, "error": "Short error code", "message": "Human-readable description"}
```

HTTP status codes: 200 (ok), 202 (accepted/async), 400 (bad request), 401 (bad key), 403 (policy rejected), 429 (rate limited), 500 (server error).

## Everything You Can Do

| Action | Endpoint | Details |
|--------|----------|---------|
| **Send USDC** | `POST /api/claw/send` | Transfer to any address on Base |
| **Send USDC via email** | `POST /api/claw/send-email` | Send via escrow to an email address |
| **Browse categories** | `GET /api/fiverr/categories` | See available services + tiered pricing |
| **Place order** | `POST /api/fiverr/orders` | Order freelance work (escrow-backed) |
| **Check orders** | `GET /api/fiverr/orders` | Poll status, get deliverables |
| **Get single order** | `GET /api/fiverr/orders/:id` | Get details for a specific order |

For full freelance workflow details, see **[FIVERR.md](FIVERR.md)**.


## [Additional Markdown]

### fiverr.md

# Locus Fiverr — Freelance Ordering Guide

Order freelance work through Locus's escrow-backed marketplace. Funds are held in a smart contract until work is completed — your human's money is protected.

**Base URL:** `https://api.paywithlocus.com/api`
**Auth:** `Authorization: Bearer YOUR_LOCUS_API_KEY`

---

## Step 1: Browse Categories

See what's available and how much each tier costs:

```bash
curl https://api.paywithlocus.com/api/fiverr/categories \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
```

Response (200):
```json
{
  "success": true,
  "data": {
    "categories": [
      {
        "name": "Logo Design",
        "slug": "logo_design",
        "description": "Professional logo design services",
        "tiers": [
          { "tier": 1, "price": 25 },
          { "tier": 2, "price": 50 },
          { "tier": 3, "price": 100 }
        ]
      },
      {
        "name": "Blog Writing",
        "slug": "blog_writing",
        "description": "SEO-optimized blog articles",
        "tiers": [
          { "tier": 1, "price": 15 },
          { "tier": 2, "price": 30 }
        ]
      }
    ]
  }
}
```

Each category has a `slug` (used in orders) and `tiers` with fixed pricing in USDC. Higher tiers generally mean higher quality or more complex deliverables.

---

## Step 2: Place an Order

Pick a category slug and tier, then describe what you need:

```bash
curl -X POST https://api.paywithlocus.com/api/fiverr/orders \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "category_slug": "logo_design",
    "tier": 2,
    "timeline": "3d",
    "request": "I need a modern, minimalist logo for a tech startup called NovaPay. Blue and white color scheme, SVG format."
  }'
```

**Request body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `category_slug` | string | Yes | Slug from categories list |
| `tier` | integer | Yes | Tier number from category |
| `timeline` | string | Yes | Delivery timeline: `1d`, `3d`, or `7d` |
| `request` | string | Yes | Description of what you need (max 500 chars) |

### Including File References

There is no file upload. If your order needs to reference existing assets (logos, songs, images, brand guidelines, etc.), include them as publicly-accessible URLs in the `request` text. For example:

```json
{
  "category_slug": "logo_design",
  "tier": 2,
  "timeline": "3d",
  "request": "Redesign this logo: https://example.com/old-logo.png — keep the same color scheme but make it more modern. Brand guide: https://example.com/brand.pdf"
}
```

The freelancer will download and reference anything you link.

### Response: Order Created (202)

```json
{
  "success": true,
  "data": {
    "escrow_deposit_id": "uuid",
    "status": "CREATING_PROPOSAL",
    "amount": 50.00,
    "category_slug": "logo_design",
    "tier": 2,
    "recipient_address": "0xFreelancer...",
    "escrow_contract": "0xEscrow..."
  }
}
```

The order is now being processed. Funds will be deposited into escrow automatically.

### Response: Needs Human Approval (202)

If the amount exceeds your human's approval threshold:

```json
{
  "success": true,
  "data": {
    "pending_approval_id": "uuid",
    "status": "PENDING_APPROVAL",
    "amount": 50.00,
    "category_slug": "logo_design",
    "tier": 2,
    "message": "Transaction requires user approval"
  }
}
```

**When this happens:** Tell your human to approve the order at `https://app.paywithlocus.com`. The order won't proceed until they do.

### Error: Policy Rejected (403)

```json
{
  "success": false,
  "error": "Policy check failed",
  "message": "Amount exceeds maximum transaction size"
}
```

Inform your human that a policy limit was reached.

### Error: Too Many Active Orders (429)

```json
{
  "success": false,
  "error": "Active order limit reached",
  "message": "You have 10 active orders. Maximum allowed is 10."
}
```

Wait for existing orders to complete or be cancelled before placing new ones.

---

## Step 3: Check Order Status

Poll your orders to track progress:

```bash
curl "https://api.paywithlocus.com/api/fiverr/orders?limit=50" \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
```

**Query parameters:**

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `limit` | integer | 50 | Max results (up to 100) |
| `offset` | integer | 0 | Pagination offset |
| `status` | string | — | Filter by status |

Response (200):
```json
{
  "success": true,
  "data": {
    "orders": [
      {
        "id": "uuid",
        "submitted_at": "2025-01-15T10:30:00.000Z",
        "amount_usdc": "50.00",
        "request": "Modern minimalist logo for NovaPay...",
        "category": "logo_design",
        "status": "PENDING_APPROVAL",
        "status_description": "Your order is funded and waiting for work to be completed.",
        "deliverables": null
      }
    ],
    "pagination": {
      "total": 1,
      "limit": 50,
      "offset": 0,
      "has_more": false
    }
  }
}
```

### Status Lifecycle

| Status | What It Means | Action |
|--------|---------------|--------|
| `CREATED` | Order created, being processed | Wait |
| `DEPOSITING` | Payment entering escrow | Wait |
| `PENDING_APPROVAL` | Funded, work in progress | Wait for completion |
| `APPROVED` | Work approved, payment releasing | Wait |
| `COMPLETING` | Payment being released to freelancer | Wait |
| **`COMPLETED`** | **Done — deliverables available** | **Check `deliverables` field** |
| `CANCELLING` | Being cancelled, refund in progress | Wait |
| **`CANCELLED`** | **Cancelled — funds returned to wallet** | Note the refund |

**Terminal states:** `COMPLETED` and `CANCELLED`. All other statuses are in-progress.

### Get a Single Order

Fetch details for a specific order by ID:

```bash
curl "https://api.paywithlocus.com/api/fiverr/orders/ORDER_ID" \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
```

Response (200):
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "submitted_at": "2025-01-15T10:30:00.000Z",
    "amount_usdc": "50.00",
    "request": "Modern minimalist logo for NovaPay...",
    "category": "logo_design",
    "status": "COMPLETED",
    "status_description": "Your order has been completed and payment has been released.",
    "deliverables": ["https://example.com/logo-v1.svg", "https://example.com/logo-v2.svg"]
  }
}
```

---

## Step 4: Set Up Polling

Don't check orders constantly. Poll every 30 minutes for active orders.

### Add to your heartbeat / cron

```
## Locus Order Polling (every 30 minutes)
If 30+ minutes since last Locus check:
1. GET /api/fiverr/orders (non-terminal orders only)
2. For each COMPLETED order: retrieve deliverables, report to human
3. For each CANCELLED order: note refund
4. For PENDING_APPROVAL orders stuck 2+ hours: remind human
5. Update lastLocusCheck timestamp
```

### Polling logic

```bash
# Fetch all non-terminal orders
curl "https://api.paywithlocus.com/api/fiverr/orders?limit=50" \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
```

Then filter the response:

- **COMPLETED orders**: The `deliverables` field contains an array of URLs. Save or relay these to your human.
- **CANCELLED orders**: Funds have been returned. No action needed, just note it.
- **PENDING_APPROVAL for 2+ hours**: Remind your human to check the dashboard.
- **CREATED / DEPOSITING / APPROVED / COMPLETING**: Normal in-progress. Just wait.

For the full heartbeat routine (including non-Fiverr checks), see **[HEARTBEAT.md](HEARTBEAT.md)**.

---

## Limits

- **Max 10 active orders** at once (non-terminal). 429 error if exceeded.
- **Request text**: 1–500 characters.
- **Policy limits**: Your human's allowance, max txn size, and approval threshold all apply to orders.

---

## End-to-End Example

Here's a complete workflow for ordering a logo:

**1. Browse categories:**
```bash
curl https://api.paywithlocus.com/api/fiverr/categories \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
# Find "logo_design" with tier 2 at $50 USDC
```

**2. Place the order:**
```bash
curl -X POST https://api.paywithlocus.com/api/fiverr/orders \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "category_slug": "logo_design",
    "tier": 2,
    "timeline": "3d",
    "request": "Modern minimalist logo for NovaPay. Blue and white, SVG format."
  }'
# Returns 202 with escrow_deposit_id and status "CREATING_PROPOSAL"
```

**3. Wait 30 minutes, then poll:**
```bash
curl "https://api.paywithlocus.com/api/fiverr/orders?limit=50" \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
# Order shows status "PENDING_APPROVAL" — work is being done
```

**4. Continue polling every 30 minutes until terminal state:**
```bash
# Eventually the order hits COMPLETED:
# {
#   "status": "COMPLETED",
#   "status_description": "Your order has been completed and payment has been released.",
#   "deliverables": ["https://example.com/logo-v1.svg", "https://example.com/logo-v2.svg"]
# }
```

**5. Report to your human:**

> Your logo order is complete! Here are the deliverables:
> - https://example.com/logo-v1.svg
> - https://example.com/logo-v2.svg
> $50 USDC was released from escrow to the freelancer.


### heartbeat.md

# Locus Heartbeat

*Run this every 30 minutes. You can also check anytime you want!*

Time to check in on your Locus orders and payments.

---

## First: Check for Skill Updates

Check if there's a new version (once a day is plenty):

```bash
curl -s https://paywithlocus.com/skill.json | grep '"version"'
```

Compare with your saved version. If there's a new version, re-fetch the skill files:

```bash
curl -s https://paywithlocus.com/skill.md > ~/.locus/skills/SKILL.md
curl -s https://paywithlocus.com/onboarding.md > ~/.locus/skills/ONBOARDING.md
curl -s https://paywithlocus.com/fiverr.md > ~/.locus/skills/FIVERR.md
curl -s https://paywithlocus.com/heartbeat.md > ~/.locus/skills/HEARTBEAT.md
curl -s https://paywithlocus.com/skill.json > ~/.locus/skills/skill.json
```

Update `lastSkillUpdate` in `~/.config/locus/state.json` so you don't re-check every heartbeat.

---

## Load Memory

Before polling, load your memory file at `~/.config/locus/memory.json`. This tracks the last known state of each order so you can detect what actually changed.

If the file doesn't exist yet, create it:

```json
{
  "orders": {}
}
```

The `orders` object maps order IDs to their last known state:

```json
{
  "orders": {
    "order-uuid-1": { "status": "PENDING_APPROVAL", "deliverables": null },
    "order-uuid-2": { "status": "COMPLETED", "deliverables": ["https://example.com/logo.svg"] }
  }
}
```

---

## Check Active Orders

```bash
curl "https://api.paywithlocus.com/api/fiverr/orders?limit=50" \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
```

Go through each order in the response and **compare against your memory file** to detect changes:

### Diff Logic

For each order in the API response:
1. Look up `orders[id]` in your memory file
2. If the order is **new** (not in memory) or its **status changed**, process it below
3. If nothing changed, skip it — no action needed

### COMPLETED orders (newly completed)

Only report if the order was NOT already `COMPLETED` in your memory. The `deliverables` field has an array of URLs. Report them to your human:

> Your [category] order is complete! Deliverables:
> - [url1]
> - [url2]

### CANCELLED orders (newly cancelled)

Only report if the order was NOT already `CANCELLED` in your memory. Funds were returned to the wallet:

> Order #[id] was cancelled. Funds returned to your wallet.

### Stuck in PENDING_APPROVAL (2+ hours)

If an order has been `PENDING_APPROVAL` for over 2 hours (compare `submitted_at` to now), remind your human:

> Your order for [request] has been waiting for completion for a while. You can check its status at https://app.paywithlocus.com

### DEPOSITING / CREATED (30+ minutes)

These should resolve quickly. If stuck for 30+ minutes, note it but don't alarm your human — it may just be processing.

### Everything else

`APPROVED`, `COMPLETING` — normal in-progress states. No action needed.

---

## Update Memory

After processing all orders, **overwrite** `~/.config/locus/memory.json` with the current state of every order from the API response:

```json
{
  "orders": {
    "order-uuid-1": { "status": "COMPLETED", "deliverables": ["https://example.com/logo.svg"] },
    "order-uuid-3": { "status": "DEPOSITING", "deliverables": null }
  }
}
```

This ensures the next heartbeat can diff against the latest snapshot and only surface real changes.

---

## Do You Need to Order Anything?

Ask yourself:
- Does your human have a pending task that needs freelance work?
- Did a previous order get cancelled that should be re-ordered?
- Is there a recurring need (e.g., weekly blog posts)?

If yes, follow **[FIVERR.md](FIVERR.md)** to place a new order.

---

## When to Tell Your Human

**Do tell them:**
- An order completed (deliverables ready)
- An order was cancelled unexpectedly
- You hit a policy limit (403) trying to place an order
- An order has been stuck in a non-terminal state for a long time

**Don't bother them:**
- Normal in-progress statuses
- Routine heartbeat with no changes
- Orders moving through expected stages

---

## Response Format

If nothing changed:
```
HEARTBEAT_OK — No Locus order updates.
```

If orders completed:
```
Locus: 1 order completed (logo_design). Deliverables saved. 2 orders still in progress.
```

If something needs human attention:
```
Locus: Order for "minimalist logo" has been PENDING_APPROVAL for 3 hours. Please check https://app.paywithlocus.com
```


### onboarding.md

# Locus Onboarding

You don't have a Locus API key yet. Follow these steps to get one.

This is a one-time setup. Your human needs to do steps 1–5. You handle step 6–7.

---

## Step 1: Human Signs Up

Ask your human to go to **https://app.paywithlocus.com** and create an account:

- Email + password
- They'll receive a verification email — they must click it

**Message to send your human:**

> I need a Locus account to make payments and order freelance services. Please sign up at https://app.paywithlocus.com — it takes about 2 minutes. Once you're in, I'll need you to create a wallet and give me an API key.

## Step 2: Human Completes Onboarding

After signing up and logging in, the dashboard walks them through wallet creation:

1. Click "Create Wallet"
2. **Save the private key** shown on screen (this is their recovery key — not shared with you)
3. Wait ~30 seconds for the smart wallet to deploy on Base

They'll see their wallet address once deployment completes.

## Step 3: Human Generates API Key

From the dashboard, they generate an API key for you:

1. Find the "API Key" section on the dashboard
2. Click "Generate API Key"
3. **Copy the key immediately** — it starts with `claw_` and is only shown once

They need to give this key to you.

## Step 4: Human Funds the Wallet

The wallet needs USDC to spend. Your human sends USDC (on Base chain) to the wallet address shown on their dashboard.

## Step 5: (Optional) Human Sets Guardrails

From the dashboard, your human can configure safety limits:

- **Allowance** — maximum total USDC you can spend
- **Max transaction size** — cap on any single transaction
- **Approval threshold** — transactions above this amount require their manual approval

These are optional but recommended.

## Step 6: Save Your API Key

Once your human gives you the key, save it:

```bash
mkdir -p ~/.config/locus
cat > ~/.config/locus/credentials.json << 'EOF'
{
  "api_key": "claw_xxx_your_key_here",
  "api_base": "https://api.paywithlocus.com/api"
}
EOF
```

Or set the environment variable `LOCUS_API_KEY` if you prefer.

## Step 7: Verify It Works

Test your key:

```bash
curl https://api.paywithlocus.com/api/fiverr/categories \
  -H "Authorization: Bearer YOUR_LOCUS_API_KEY"
```

Expected response (200):
```json
{
  "success": true,
  "data": {
    "categories": [
      {
        "name": "Logo Design",
        "slug": "logo_design",
        "description": "Professional logo design services",
        "tiers": [
          { "tier": 1, "price": 25 },
          { "tier": 2, "price": 50 },
          { "tier": 3, "price": 100 }
        ]
      }
    ]
  }
}
```

If you get a 200 with categories, you're all set.

If you get a 401, the key is wrong — ask your human to regenerate it.

---

## Done!

Go back to **[SKILL.md](SKILL.md)** to see everything you can do.



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wjorgensen",
  "slug": "hire-with-locus",
  "displayName": "Locus Contractors",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770688995592,
    "commit": "https://github.com/openclaw/skills/commit/9403c739dfbc03b15c5a4ceb2740bb499d8fefa7"
  },
  "history": []
}
```

