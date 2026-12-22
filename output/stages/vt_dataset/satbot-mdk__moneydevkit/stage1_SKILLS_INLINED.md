---
name: moneydevkit
description: Accept payments on any website using moneydevkit. Use when building a site that sells something, adding a checkout/paywall, or integrating payments into a Next.js or Replit app. Supports fixed pricing, pay-what-you-want, products, customers, and orders. Bitcoin Lightning under the hood — works globally, no bank account needed.
metadata:
  openclaw:
    requires:
      env:
        - MDK_ACCESS_TOKEN
        - MDK_MNEMONIC
      bins:
        - npx
    optional:
      bins:
        - mcporter
    endpoints:
      - https://mcp.moneydevkit.com
      - https://docs.moneydevkit.com
---

# moneydevkit

Add payments to any web app in under 5 minutes. Two supported frameworks: Next.js and Replit (Express + Vite).

## Workflow

### 1. Get credentials

**Option A — MCP:**

There are two MCP servers:
- **Unauthenticated** (`/mcp/`) — for creating a new account and minting credentials
- **Authenticated** (`/mcp/account/`) — for managing your account after setup (requires OAuth)

To create a new account:
```
claude mcp add moneydevkit --transport http https://mcp.moneydevkit.com/mcp/
```

After you have credentials, switch to the authenticated MCP for full account control:
```
claude mcp add moneydevkit --transport http https://mcp.moneydevkit.com/mcp/account/
```

**Option B — CLI:**
```bash
npx @moneydevkit/create
```

**Option C — Dashboard:**
Sign up at [moneydevkit.com](https://moneydevkit.com) and create an app.

All options produce two values:
- `MDK_ACCESS_TOKEN` — API key
- `MDK_MNEMONIC` — wallet seed phrase

Add both to `.env` (or Replit Secrets, Vercel env vars, etc.). Both are required.

### 2. Pick a framework and follow its guide

- **Next.js** → read [references/nextjs.md](references/nextjs.md)
- **Replit (Express + Vite)** → read [references/replit.md](references/replit.md)

### 3. Create products (optional)

For fixed catalog items, create products via the dashboard or MCP:
```
mcporter call moneydevkit.create-product name="T-Shirt" priceAmount=2500 currency=USD
```
Then use `type: 'PRODUCTS'` checkouts with the product ID.

For dynamic amounts (tips, donations, invoices), skip products and use `type: 'AMOUNT'` directly.

### 4. Deploy

Deploy to Vercel (Next.js) or Replit. Ensure `MDK_ACCESS_TOKEN` and `MDK_MNEMONIC` are set in the production environment.

⚠️ Use `printf` not `echo` when piping env vars — trailing newlines cause silent auth failures.

## Checkout types

| Type | Use case | Required fields |
|------|----------|----------------|
| `AMOUNT` | Dynamic amounts, tips, invoices | `amount`, `currency` |
| `PRODUCTS` | Sell dashboard products | `product` (product ID) |

## Pricing options

- **Fixed price** — set specific amount (USD cents or whole sats)
- **Pay what you want** — customer chooses amount (set `amountType: 'CUSTOM'` on product)

## Currency

- `USD` — amounts in cents (e.g. 500 = $5.00)
- `SAT` — amounts in whole satoshis

## Customers

Collect customer info to track purchases and enable refunds:
```ts
await createCheckout({
  // ...checkout fields
  customer: { email: 'jane@example.com', name: 'Jane', externalId: 'user-123' },
  requireCustomerData: ['email', 'name'] // show form for missing fields
})
```

## MCP tools

If the [moneydevkit MCP server](https://mcp.moneydevkit.com/mcp/account/) is connected (authenticated), these tools are available:

- `create-app` / `list-apps` / `update-app` / `rotate-api-key` — manage apps
- `create-product` / `list-products` / `get-product` / `update-product` / `delete-product`
- `create-customer` / `list-customers` / `get-customer` / `update-customer` / `delete-customer`
- `list-checkouts` / `get-checkout` — view checkout sessions
- `list-orders` / `get-order` — view completed payments
- `search-docs` — search moneydevkit documentation

## Security

⚠️ **MDK_MNEMONIC is a wallet seed phrase** — treat it like a private key.

- **Never commit** it to git or share in chat messages
- **Never log** it in application output or error handlers
- Use **environment variables** or a **secrets manager** (Vercel env vars, Replit Secrets, AWS Secrets Manager, etc.)
- For production: prefer **separate apps with limited-scope keys** rather than reusing one mnemonic across projects
- The mnemonic controls the Lightning wallet that receives payments — if compromised, funds can be stolen
- **Test with signet/testnet** credentials first before using mainnet

**MDK_ACCESS_TOKEN** is an API key scoped to your app. Rotate it via the dashboard or MCP (`rotate-api-key`) if compromised.

**External endpoints** used by this skill:
- `mcp.moneydevkit.com` — MCP server for account management (HTTPS, OAuth)
- `docs.moneydevkit.com` — documentation

**Source code:** [@moneydevkit on npm](https://www.npmjs.com/org/moneydevkit) · [docs.moneydevkit.com](https://docs.moneydevkit.com)

## Docs

Full documentation: [docs.moneydevkit.com](https://docs.moneydevkit.com)

## [Additional Markdown]

### references/nextjs.md

# Next.js Integration

## Install

```bash
npm install @moneydevkit/nextjs
```

Add to `.env`:
```
MDK_ACCESS_TOKEN=your_api_key_here
MDK_MNEMONIC=your_mnemonic_here
```

## Quick Start (App Router)

### 1. Add the checkout API route

```ts
// app/api/mdk/[...mdk]/route.ts
import { mdkHandler } from '@moneydevkit/nextjs/server'
export const { GET, POST } = mdkHandler()
```

### 2. Create a buy button

```tsx
'use client'
import { useCheckout } from '@moneydevkit/nextjs'

export default function BuyButton() {
  const { createCheckout, isLoading } = useCheckout()

  const handleBuy = async () => {
    const result = await createCheckout({
      type: 'AMOUNT',
      title: 'My Product',
      description: 'A great product',
      amount: 500,        // $5.00 (cents)
      currency: 'USD',
      successUrl: '/checkout/success',
      metadata: { orderId: 'order-123' },
    })

    if (result.error) {
      console.error(result.error.message)
      return
    }

    window.location.href = result.data.checkoutUrl
  }

  return (
    <button onClick={handleBuy} disabled={isLoading}>
      {isLoading ? 'Creating checkout…' : 'Buy Now — $5'}
    </button>
  )
}
```

### 3. Render the checkout page

```tsx
// app/checkout/[id]/page.tsx
import { Checkout } from '@moneydevkit/nextjs'

export default function CheckoutPage({ params }: { params: { id: string } }) {
  return <Checkout id={params.id} />
}
```

### 4. Add a success page

```tsx
// app/checkout/success/page.tsx
'use client'
import { useCheckoutSuccess } from '@moneydevkit/nextjs'

export default function SuccessPage() {
  const { isCheckoutPaidLoading, isCheckoutPaid, metadata } = useCheckoutSuccess()

  if (isCheckoutPaidLoading || isCheckoutPaid === null) {
    return <p>Verifying payment…</p>
  }

  if (!isCheckoutPaid) {
    return <p>Payment has not been confirmed.</p>
  }

  return <p>Payment confirmed. Enjoy your purchase!</p>
}
```

## Product checkouts

Sell products defined in the dashboard:

```tsx
import { useCheckout, useProducts } from '@moneydevkit/nextjs'

const { createCheckout } = useCheckout()
const { products } = useProducts()

const result = await createCheckout({
  type: 'PRODUCTS',
  product: products[0].id,
  successUrl: '/checkout/success',
})
```

## Collecting customer data

```tsx
const result = await createCheckout({
  type: 'AMOUNT',
  title: 'Product',
  amount: 500,
  currency: 'USD',
  successUrl: '/checkout/success',
  customer: {
    email: 'jane@example.com',
    name: 'Jane Doe',
    externalId: 'user-123',
  },
  requireCustomerData: ['email', 'name'],
})
```

## Deploy to Vercel

1. Push to GitHub
2. Import in Vercel
3. Add `MDK_ACCESS_TOKEN` and `MDK_MNEMONIC` to environment variables (all environments)
4. Deploy

⚠️ When setting env vars via CLI, use `printf` not `echo` — trailing newlines break auth silently.

### references/replit.md

# Replit Integration (Express + Vite)

## Install

```bash
npm install @moneydevkit/replit express
```

Add to `.env` or Replit Secrets:
```
MDK_ACCESS_TOKEN=your_api_key_here
MDK_MNEMONIC=your_mnemonic_here
```

## Bundler config

Allowlist moneydevkit packages in `script/build.ts` so Replit's bundler can import them:
```ts
// script/build.ts
const allowlist = [
  '@moneydevkit/core',
  '@moneydevkit/replit',
  // ... other packages
]
```

## Backend: Express route

Mount the moneydevkit endpoint:
```ts
// server/index.ts
import express from 'express'
import { createMdkExpressRouter } from '@moneydevkit/replit/server/express'

const app = express()
app.use('/api/mdk', createMdkExpressRouter())

app.listen(3000, () => {
  console.log('Server listening on http://localhost:3000')
})
```

## Frontend: Vite + React

### Buy button

```tsx
// src/App.tsx
import { useCheckout } from '@moneydevkit/replit'
import { useState } from 'react'

export default function App() {
  const { createCheckout, isLoading } = useCheckout()
  const [error, setError] = useState<string | null>(null)

  const handlePurchase = async () => {
    setError(null)

    const result = await createCheckout({
      type: 'AMOUNT',
      title: 'My Product',
      description: 'A great product',
      amount: 500,        // $5.00 (cents)
      currency: 'USD',
      successUrl: '/checkout/success',
      metadata: { name: 'John Doe' },
    })

    if (result.error) {
      setError(result.error.message)
      return
    }

    window.location.href = result.data.checkoutUrl
  }

  return (
    <div>
      {error && <p style={{ color: 'red' }}>{error}</p>}
      <button onClick={handlePurchase} disabled={isLoading}>
        {isLoading ? 'Creating checkout…' : 'Buy Now'}
      </button>
    </div>
  )
}
```

### Checkout page

```tsx
// src/routes/checkout/[id].tsx
import { Checkout } from '@moneydevkit/replit'

export default function CheckoutPage({ params }: { params: { id: string } }) {
  return <Checkout id={params.id} />
}
```

### Success page

```tsx
import { useCheckoutSuccess } from '@moneydevkit/replit'

export function SuccessPage() {
  const { isCheckoutPaidLoading, isCheckoutPaid, metadata } = useCheckoutSuccess()

  if (isCheckoutPaidLoading || isCheckoutPaid === null) return <p>Verifying payment…</p>
  if (!isCheckoutPaid) return <p>Payment has not been confirmed.</p>

  return <p>Payment confirmed for {metadata?.name ?? 'customer'}.</p>
}
```

## Product checkouts

```tsx
import { useCheckout, useProducts } from '@moneydevkit/replit'

const { createCheckout } = useCheckout()
const { products } = useProducts()

const result = await createCheckout({
  type: 'PRODUCTS',
  product: products[0].id,
  successUrl: '/checkout/success',
})
```

## Collecting customer data

```tsx
const result = await createCheckout({
  type: 'AMOUNT',
  title: 'Product',
  amount: 500,
  currency: 'USD',
  successUrl: '/checkout/success',
  customer: {
    email: 'jane@example.com',
    name: 'Jane Doe',
    externalId: 'user-123',
  },
  requireCustomerData: ['email', 'name'],
})
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "satbot-mdk",
  "slug": "moneydevkit",
  "displayName": "moneydevkit",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771449663308,
    "commit": "https://github.com/openclaw/skills/commit/347f024eb96856fcdf6eb8b6a3acebb14270b1f2"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1769900461933,
      "commit": "https://github.com/clawdbot/skills/commit/3b4a2081a9766849d2d679394dd15aa2e40911fd"
    }
  ]
}
```

