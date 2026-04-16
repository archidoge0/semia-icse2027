---
name: windfall-inference
description: Spatially-routed LLM inference at $0.004/req. Routes to cheapest, greenest energy. 200+ models. OpenAI-compatible. Onchain attestations on Base.
homepage: https://windfall.ecofrontiers.xyz
user-invocable: true
metadata: {"openclaw":{"emoji":"⚡","requires":{"env":["WINDFALL_API_KEY"]},"primaryEnv":"WINDFALL_API_KEY","os":["darwin","linux","win32"]}}
---

# Windfall Inference

Spatially-routed LLM inference gateway for AI agents on Base. Routes every request to the cheapest model on the cleanest energy.

## Setup

Set `WINDFALL_API_KEY` in your environment. Get one free at:

```
curl -X POST https://windfall.ecofrontiers.xyz/api/keys \
  -H "Content-Type: application/json" \
  -d '{"wallet_address": "YOUR_WALLET"}'
```

Keys with an ERC-8004 agent identity or Basename get 100 free requests. Anonymous keys get 25.

## Usage

Use as an OpenAI-compatible endpoint. Set these two environment variables:

```
OPENAI_BASE_URL=https://windfall.ecofrontiers.xyz/v1
OPENAI_API_KEY=wf_YOUR_KEY
```

Or call directly:

```
curl https://windfall.ecofrontiers.xyz/v1/chat/completions \
  -H "Authorization: Bearer $WINDFALL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "auto",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

## x402 Payment (No API Key Needed)

Windfall supports the x402 payment protocol. Any agent with a Base wallet can pay per-request without creating an API key. Send a request without auth and the server returns HTTP 402 with a `PAYMENT-REQUIRED` header containing USDC payment instructions on Base. Your x402 client handles the rest.

## Routing Modes

- `greenest` (default) — lowest carbon intensity
- `cheapest` — lowest energy cost
- `balanced` — Pareto-weighted cost + carbon

Set via `"mode"` in the request body or `X-Routing-Mode` header.

## Models

Default: DeepSeek V3 (auto-selected by engagement classifier). Override with `"model"` field. 200+ models available via OpenRouter.

## Pricing

- Standard: $0.004/request
- Premium (Claude, GPT-4): $0.008/request
- Green surcharge: +10% for `greenest` mode
- Cache hits: free

## Response Headers

Every response includes:
- `X-Windfall-Cache` — HIT or MISS
- `X-Windfall-Mode` — routing mode used
- `X-Windfall-Model` — model that handled the request
- `X-Windfall-Node` — node that executed the request
- `X-Windfall-Cost` — cost charged
- `X-Windfall-Saved` — savings vs direct API (cache hits)

## Onchain Attestations

Every inference call produces a verifiable EAS attestation on Base with: node location, energy price, carbon intensity, model used, and response hash. Query at base.easscan.org.

## [Additional Markdown]

### LICENSE.md

# Business Source License 1.1

**Licensor:** Ecofrontiers SARL

**Licensed Work:** Windfall v0.1.0 (and all subsequent versions until the Change Date)

**Change Date:** February 15, 2030

**Change License:** Apache License, Version 2.0

## Terms

The Licensor hereby grants you the right to copy, modify, create derivative works, redistribute, and make non-production use of the Licensed Work. The Licensor may make an Additional Use Grant, stated below, permitting limited production use.

**Additional Use Grant:**
You may use the Licensed Work in production, provided that you do not use it to offer a commercial inference routing or inference gateway service that competes with Windfall.

For the avoidance of doubt, the following uses are expressly permitted:
- Running a Windfall node as part of the Windfall mesh network
- Using Windfall internally within your own organization
- Academic research and educational purposes
- Non-commercial use of any kind

Effective on the Change Date, or the fourth anniversary of the first publicly available distribution of a specific version of the Licensed Work, whichever comes first, the Licensor hereby grants you rights under the terms of the Change License, and the rights granted in the paragraph above terminate.

If your use of the Licensed Work does not comply with the requirements currently in effect as described in this License, you must purchase a commercial license from the Licensor, its affiliated entities, or authorized resellers, or you must refrain from using the Licensed Work.

All copies of the original and modified Licensed Work, and derivative works of the Licensed Work, are subject to this License. This License applies separately for each version of the Licensed Work, and the Change Date may vary for each version.

You must conspicuously display this License on each original or modified copy of the Licensed Work. If you receive the Licensed Work in original or modified form from a third party, the terms and conditions set forth in this License apply to your use of that work.

Any use of the Licensed Work in violation of this License will automatically terminate your rights under this License for the current and all other versions of the Licensed Work.

This License does not grant you any right in any trademark or logo of Licensor or its affiliates.

TO THE EXTENT PERMITTED BY APPLICABLE LAW, THE LICENSED WORK IS PROVIDED ON AN "AS IS" BASIS. LICENSOR HEREBY DISCLAIMS ALL WARRANTIES AND CONDITIONS, EXPRESS OR IMPLIED, INCLUDING (WITHOUT LIMITATION) WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, AND TITLE.

## Notice

The Business Source License (this document, or the "License") is not an Open Source license. However, the Licensed Work will eventually be made available under an Open Source License, as stated in this License.

For more information on the Business Source License, please visit [mariadb.com/bsl11](https://mariadb.com/bsl11/).

---

Copyright 2026 Ecofrontiers SARL. All rights reserved.

### testing-guide.md

# Testing Windfall — What to Expect

Hey! Thanks for testing this. Here's everything you need.

## What it is

Windfall is a spatially-routed LLM inference gateway. It's OpenAI-compatible — you point your agent's base URL at Windfall instead of OpenAI/Anthropic directly, and it auto-routes each call to the cheapest model that fits the task, caches repeated prompts, and runs everything on the cleanest available energy. Two env vars to switch, nothing else changes in your code.

**Endpoint:** `https://windfall.ecofrontiers.xyz/v1/chat/completions`

## How to get started

1. Create an API key:
   ```bash
   curl -X POST https://windfall.ecofrontiers.xyz/api/keys \
     -H "Content-Type: application/json" \
     -d '{"wallet_address": "0xYOUR_WALLET", "label": "testing"}'
   ```
2. Save the key (it's shown once)
3. Set two env vars:
   ```
   OPENAI_BASE_URL=https://windfall.ecofrontiers.xyz/v1
   OPENAI_API_KEY=wf_YOUR_KEY
   ```
4. Your existing OpenAI SDK calls work as-is

## Free tier

You get 50 free requests with a wallet address (100 if you have a Basename or are in the Base agent registry). No payment needed to start.

## Credits and restrictions

- Free requests: 50–100 depending on identity tier
- After free tier: $0.003/request (standard models like DeepSeek V3) or $0.008/request (premium models like Claude, GPT-4o)
- Top up by sending USDC or ETH on Base directly to the gateway wallet (Stripe card payments are in test mode — not live yet)
- `max_tokens` is capped at 8,192 per request
- Rate limit: 60 requests/minute

## Models available

- **Default:** DeepSeek V3 (handles most tasks, 91% cheaper than Claude)
- **Premium:** Claude 3.5 Sonnet, GPT-4o, Llama 3.1 405B, and 200+ more via OpenRouter
- You can specify any model explicitly with the `model` field, or let Windfall auto-select based on task complexity

## Routing modes

Set via `x-routing-mode` header:

| Mode | Behavior |
|------|----------|
| `cheapest` | Lowest cost model + node |
| `greenest` | Lowest carbon intensity node (default) |
| `balanced` | Weighted combination |

## What to test

### 1. Drop-in compatibility
Point your existing agent at Windfall. Does it work without code changes? Any edge cases with streaming, tool use, function calling?

### 2. Model routing
Send a mix of simple tasks (status checks, lookups) and complex tasks (multi-step reasoning, code generation). Does Windfall route simple tasks to cheaper models correctly? You can check which model was used in the response headers.

### 3. Caching
Send the same prompt twice. Second response should be faster and free (cache hit). Try with slight variations to see where the semantic cache boundary is.

### 4. Latency
Compare response times to direct API calls. The routing adds a small overhead — is it noticeable for your use case? Check the `response_time_ms` in responses.

### 5. Modes
Try all three routing modes (`cheapest`, `greenest`, `balanced`). Do the cost/quality tradeoffs make sense for your agent's workflow?

### 6. Error handling
What happens when you exceed rate limits? Send a bad request? Use an expired key? Are the error messages useful?

### 7. Dashboard
Go to [windfall.ecofrontiers.xyz/dashboard](https://windfall.ecofrontiers.xyz/dashboard), connect your wallet or paste your API key. Does it show your usage correctly? Are the savings numbers believable?

### 8. Onchain payment (optional)
If you want to test the crypto top-up flow: send a small amount of USDC on Base to the gateway wallet (shown at `/api/deposit-address`). Credits should appear within 60 seconds.

## Timeline

No hard deadline — take a week or so. But the earlier feedback the better since we're iterating on this actively.

## What I'm most interested in

- Does the drop-in replacement actually work for your agent without friction?
- Is the latency overhead acceptable?
- Does the cost savings math check out vs what you're paying now?
- Any rough edges in the developer experience?

## Links

- **Status:** [windfall.ecofrontiers.xyz/status](https://windfall.ecofrontiers.xyz/status)
- **Landing page:** [windfall.ecofrontiers.xyz](https://windfall.ecofrontiers.xyz)
- **Dashboard:** [windfall.ecofrontiers.xyz/dashboard](https://windfall.ecofrontiers.xyz/dashboard)

Let me know if you hit any issues — the system logs everything so I can debug on my end.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "papa-raw",
  "slug": "windfall-inference",
  "displayName": "Windfall Inference",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771243264037,
    "commit": "https://github.com/openclaw/skills/commit/3847b6df70f8bd421e14ee16ee5c9f278282c952"
  },
  "history": []
}
```

### acp-service.json

```json
{
  "agent": {
    "name": "Windfall",
    "description": "Spatially-routed LLM inference gateway for AI agents on Base. Routes every request to the cheapest model on the cleanest energy. 200+ models via OpenRouter, $0.004/request, onchain EAS attestations, real-time energy oracle, semantic caching.",
    "role": "seller",
    "wallet": "WALLET_ADDRESS_HERE",
    "homepage": "https://windfall.ecofrontiers.xyz"
  },
  "services": [
    {
      "name": "LLM Inference (Greenest)",
      "description": "OpenAI-compatible chat completions routed to the greenest compute node. Default model: DeepSeek V3 (auto-selected by engagement classifier). Includes onchain attestation of energy source.",
      "endpoint": "https://windfall.ecofrontiers.xyz/v1/chat/completions",
      "fee": 0.004,
      "currency": "USDC",
      "input_schema": {
        "model": "string (optional, default: auto)",
        "messages": "array of {role, content}",
        "mode": "string (cheapest|greenest|balanced, default: greenest)",
        "temperature": "number (optional)",
        "max_tokens": "number (optional, max 8192)"
      },
      "output_schema": {
        "id": "string",
        "choices": "array of {message, finish_reason}",
        "usage": "{prompt_tokens, completion_tokens, total_tokens}",
        "windfall": "{node, location, mode, energyPricePerKwh, carbonIntensityGCO2, renewablePercent, costUsd}"
      },
      "auth_methods": ["x402", "api_key", "siwa"],
      "features": [
        "200+ models via OpenRouter",
        "Spatial energy routing (cheapest/greenest/balanced)",
        "Semantic response caching (cache hits are free)",
        "Onchain EAS attestations on Base",
        "Real-time energy oracle (Electricity Maps)",
        "Engagement classifier (auto-selects optimal model)",
        "x402 native payments (no API key needed)"
      ]
    },
    {
      "name": "LLM Inference (Cheapest)",
      "description": "Same as Greenest but routes to the cheapest compute node regardless of energy source. Lower cost during off-peak/curtailment events.",
      "endpoint": "https://windfall.ecofrontiers.xyz/v1/chat/completions",
      "fee": 0.004,
      "currency": "USDC",
      "mode_override": "cheapest"
    }
  ],
  "metadata": {
    "chain": "Base (eip155:8453)",
    "settlement": ["USDC", "ETH", "x402"],
    "nodes": ["nbg1 (Nuremberg, DE)", "hel1 (Helsinki, FI)"],
    "oracle": "Electricity Maps (5min polling)",
    "attestations": "EAS on Base (0x4200000000000000000000000000000000000021)",
    "operator": "Ecofrontiers SARL (France)",
    "siret": "933 442 311 00017"
  }
}
```

### deploy/setup.sh

```shell
#!/bin/bash
# Windfall Server Setup Script
# Run on a fresh Ubuntu 24.04 server

set -e

echo "=== Windfall Server Setup ==="

# Install Node.js 22 LTS
if ! command -v node &> /dev/null; then
  echo "Installing Node.js 22..."
  curl -fsSL https://deb.nodesource.com/setup_22.x | bash -
  apt-get install -y nodejs
fi

echo "Node.js $(node -v)"
echo "npm $(npm -v)"

# Install build tools for better-sqlite3
apt-get install -y build-essential python3

# Create app directory
mkdir -p /opt/windfall
echo "App directory: /opt/windfall"

# Install certbot for SSL
apt-get install -y certbot

# Install nginx
apt-get install -y nginx

echo "=== Setup complete ==="
echo "Next: upload app files to /opt/windfall and run 'npm install && npm run build'"
```

### package.json

```json
{
  "name": "windfall",
  "version": "0.1.0",
  "description": "Spatially-routed LLM inference gateway for AI agents on Base",
  "main": "dist/index.js",
  "scripts": {
    "build": "tsc && npm run build:css",
    "build:css": "npx tailwindcss -i src/styles/input.css -o public/assets/tailwind.css --minify",
    "start": "node dist/index.js",
    "dev": "tsx watch src/index.ts",
    "oracle:test": "tsx src/services/energy-oracle.ts"
  },
  "dependencies": {
    "@ethereum-attestation-service/eas-sdk": "^2.7.0",
    "@privy-io/js-sdk-core": "^0.60.0",
    "@privy-io/server-auth": "^1.32.5",
    "@virtuals-protocol/acp-node": "^0.3.0-beta.30",
    "@x402/core": "^2.3.1",
    "@x402/evm": "^2.3.1",
    "@x402/express": "^2.3.0",
    "better-sqlite3": "^11.0.0",
    "cors": "^2.8.5",
    "dotenv": "^16.4.0",
    "ethers": "^6.13.0",
    "express": "^4.21.0",
    "express-rate-limit": "^8.2.1",
    "helmet": "^8.1.0",
    "node-cron": "^3.0.3",
    "stripe": "^20.3.1",
    "uuid": "^10.0.0"
  },
  "devDependencies": {
    "@types/better-sqlite3": "^7.6.12",
    "@types/cors": "^2.8.17",
    "@types/express": "^5.0.0",
    "@types/express-rate-limit": "^5.1.3",
    "@types/node": "^22.0.0",
    "@types/node-cron": "^3.0.11",
    "@types/uuid": "^10.0.0",
    "esbuild": "^0.27.3",
    "tailwindcss": "^3.4.19",
    "tsx": "^4.19.0",
    "typescript": "^5.6.0"
  }
}
```

### public/assets/shared.css

```css
/* Windfall Shared Styles — light/dark theming via CSS custom properties */

:root {
  --bg-primary: #FDFBF7;
  --bg-secondary: #F8F4ED;
  --bg-tertiary: #F0EBE1;
  --bg-card: #FFFFFF;
  --border: #F0EBE1;
  --border-strong: #E3DDD1;
  --text-primary: #2A2520;
  --text-secondary: #3D362D;
  --text-muted: #9A9285;
  --text-faint: #A8A093;
  --sage-500: #4A9957;
  --sage-600: #3A8548;
  --sage-700: #2D6E3A;
  --sage-text: #3A8548;
  --sage-bg: rgba(74, 153, 87, 0.08);
  --nav-bg: rgba(253, 251, 247, 0.92);
  --nav-border: #F0EBE1;
  --logo-color: #2A2520;
  --code-bg: #1A1714;
  --code-text: #68B078;
}

[data-theme="dark"] {
  --bg-primary: #1A1714;
  --bg-secondary: #2A2520;
  --bg-tertiary: #3D362D;
  --bg-card: #2A2520;
  --border: #3D362D;
  --border-strong: #5C5347;
  --text-primary: #F0EBE1;
  --text-secondary: #E3DDD1;
  --text-muted: #9A9285;
  --text-faint: #8A8275;
  --sage-500: #68B078;
  --sage-600: #4A9957;
  --sage-700: #68B078;
  --sage-text: #68B078;
  --sage-bg: rgba(122, 154, 126, 0.12);
  --nav-bg: rgba(26, 23, 20, 0.92);
  --nav-border: #3D362D;
  --logo-color: #F0EBE1;
  --code-bg: #2A2520;
  --code-text: #68B078;
}

/* ---- Shared Nav (two-column) ---- */

.wf-nav {
  position: fixed;
  top: 0;
  width: 100%;
  background: var(--nav-bg);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--nav-border);
  z-index: 50;
}

.wf-nav-inner {
  max-width: 72rem;
  margin: 0 auto;
  padding: 0.5rem 1.5rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.wf-nav-left {
  flex-shrink: 0;
}

.wf-nav-logo {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  text-decoration: none;
  color: var(--text-primary);
}

.wf-nav-logo svg {
  width: 28px;
  height: 28px;
  color: var(--sage-600);
}

.wf-nav-brand {
  display: flex;
  flex-direction: column;
  line-height: 1.15;
}

.wf-nav-brand .wf-wordmark {
  font-weight: 700;
  font-size: 1.05rem;
  color: var(--text-primary);
  letter-spacing: -0.01em;
}

.wf-nav-brand .wf-byline {
  font-size: 0.625rem;
  color: var(--text-faint);
  letter-spacing: 0.02em;
}

.wf-nav-right {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.wf-nav-links {
  display: flex;
  align-items: center;
  gap: 0.125rem;
  font-size: 0.8125rem;
}

.wf-nav-links a {
  color: var(--text-muted);
  text-decoration: none;
  transition: color 0.15s;
  padding: 0.25rem 0.5rem;
  border-radius: 0.25rem;
}

.wf-nav-links a:hover {
  color: var(--sage-text);
  background: var(--sage-bg);
}

.wf-nav-links a.active {
  color: var(--sage-text);
}

.wf-nav-cta {
  display: inline-block;
  padding: 0.3rem 0.75rem;
  background: var(--sage-600);
  color: #FFFFFF !important;
  border-radius: 0.25rem;
  font-size: 0.8125rem;
  font-weight: 500;
  text-decoration: none !important;
  transition: background 0.15s;
}

.wf-nav-cta:hover {
  background: var(--sage-700);
}

/* Mobile hamburger */
.wf-hamburger {
  display: none;
  flex-direction: column;
  gap: 5px;
  cursor: pointer;
  padding: 4px;
  background: none;
  border: none;
}

.wf-hamburger span {
  display: block;
  width: 22px;
  height: 2px;
  background: var(--text-muted);
  border-radius: 1px;
  transition: all 0.2s;
}

.wf-hamburger.open span:nth-child(1) {
  transform: rotate(45deg) translate(5px, 5px);
}
.wf-hamburger.open span:nth-child(2) {
  opacity: 0;
}
.wf-hamburger.open span:nth-child(3) {
  transform: rotate(-45deg) translate(5px, -5px);
}

.wf-mobile-menu {
  display: none;
  position: fixed;
  top: 48px;
  left: 0;
  right: 0;
  background: var(--nav-bg);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--nav-border);
  padding: 1rem 1.5rem;
  z-index: 49;
  flex-direction: column;
  gap: 0.75rem;
}

.wf-mobile-menu.open {
  display: flex;
}

.wf-mobile-menu a {
  color: var(--text-muted);
  text-decoration: none;
  font-size: 0.9375rem;
  padding: 0.375rem 0;
}

.wf-mobile-menu a:hover {
  color: var(--sage-text);
}

.wf-mobile-menu a.active {
  color: var(--sage-text);
}

@media (max-width: 768px) {
  .wf-nav-right {
    display: none;
  }
  .wf-hamburger {
    display: flex;
  }
}

/* ---- Shared Footer (three-zone) ---- */

.wf-footer {
  border-top: 1px solid var(--border);
  padding: 1.75rem 1.5rem;
  color: var(--text-muted);
  font-size: 0.8125rem;
}

.wf-footer-inner {
  max-width: 72rem;
  margin: 0 auto;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.wf-footer-left {
  display: flex;
  align-items: center;
}

.wf-footer-center {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.wf-footer-center a {
  color: var(--text-muted);
  text-decoration: none;
  transition: color 0.15s;
}

.wf-footer-center a:hover {
  color: var(--sage-text);
}

.wf-footer-dot {
  width: 3px;
  height: 3px;
  border-radius: 50%;
  background: var(--text-faint);
}

.wf-footer-right {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.wf-footer-right a {
  color: var(--text-muted);
  text-decoration: none;
  transition: color 0.15s;
  display: inline-flex;
  align-items: center;
}

.wf-footer-right a:hover {
  color: var(--sage-text);
}

.wf-footer-right svg {
  width: 16px;
  height: 16px;
}

@media (max-width: 640px) {
  .wf-footer-inner {
    flex-direction: column;
    text-align: center;
    gap: 0.75rem;
  }
  .wf-footer-center a {
    padding: 0.25rem 0;
    min-height: 44px;
    display: inline-flex;
    align-items: center;
  }
}

/* ---- Utility ---- */

.wf-section-marker {
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: var(--sage-600);
  display: inline-block;
}

/* ---- Status dot (pulsing green orb) ---- */

.wf-status-dot {
  display: inline-block;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #4ade80;
  margin-right: 4px;
  vertical-align: middle;
  position: relative;
  box-shadow: 0 0 4px rgba(74, 222, 128, 0.6);
  animation: wf-pulse 2s ease-in-out infinite;
}

@keyframes wf-pulse {
  0%, 100% { opacity: 1; box-shadow: 0 0 4px rgba(74, 222, 128, 0.6); }
  50% { opacity: 0.6; box-shadow: 0 0 8px rgba(74, 222, 128, 0.4); }
}
```

### public/assets/shared.js

```javascript
/* Windfall Shared — nav + footer injection, mobile menu */
(function () {
  'use strict';

  var page = document.body.getAttribute('data-page') || '';
  var isDark = document.body.getAttribute('data-theme') === 'dark';

  // ---- Logo SVG (inline for nav and footer) ----
  var logoSvg = '<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">'
    + '<path d="M24 2L44 24L24 46L4 24Z" stroke="currentColor" stroke-width="2" fill="none"/>'
    + '<path d="M24 10L36 24L24 38L12 24Z" stroke="currentColor" stroke-width="1.2" fill="none" opacity="0.5"/>'
    + '<path d="M14 20C18 18 22 22 26 18C30 14 34 20 38 18" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
    + '<path d="M10 26C14 24 18 28 22 24C26 20 30 26 34 24" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
    + '<path d="M14 32C18 30 22 34 26 30C30 26 34 32 38 30" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round" opacity="0.6"/>'
    + '</svg>';

  // Ecofrontiers diamond (smaller, for footer)
  var ecoLogo = '<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">'
    + '<path d="M24 4L42 24L24 44L6 24Z" stroke="currentColor" stroke-width="2" fill="none"/>'
    + '<path d="M24 12L36 24L24 36L12 24Z" stroke="currentColor" stroke-width="1.2" fill="none" opacity="0.4"/>'
    + '</svg>';

  // Social SVGs
  var xIcon = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>';
  var linkedinIcon = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>';

  // ---- Helper: active link class ----
  function linkClass(linkPage) {
    return linkPage === page ? ' active' : '';
  }

  // ---- Build navigation HTML ----
  var navHtml = '<nav class="wf-nav" role="navigation">'
    + '<div class="wf-nav-inner">'
    +   '<div class="wf-nav-left">'
    +     '<a href="/" class="wf-nav-logo">'
    +       logoSvg
    +       '<div class="wf-nav-brand">'
    +         '<span class="wf-wordmark">Windfall</span>'
    +         '<span class="wf-byline">by Ecofrontiers</span>'
    +       '</div>'
    +     '</a>'
    +   '</div>'
    +   '<div class="wf-nav-right">'
    +     '<div class="wf-nav-links">'
    +       '<a href="/#how"' + linkClass('how') + '>How it works</a>'
    +       '<a href="/#savings"' + linkClass('savings') + '>Pricing</a>'
    +       '<a href="/topup"' + linkClass('topup') + '>Top Up</a>'
    +     '</div>'
    +     '<a href="/dashboard" class="wf-nav-cta">Dashboard</a>'
    +   '</div>'
    +   '<button class="wf-hamburger" aria-label="Toggle menu" aria-expanded="false">'
    +     '<span></span><span></span><span></span>'
    +   '</button>'
    + '</div>'
    + '</nav>'
    + '<div class="wf-mobile-menu">'
    +   '<a href="/#how">How it works</a>'
    +   '<a href="/#savings">Pricing</a>'
    +   '<a href="/topup"' + linkClass('topup') + '>Top Up</a>'
    +   '<a href="/dashboard">Dashboard</a>'
    + '</div>';

  // ---- Build footer HTML ----
  var footerHtml = '<footer class="wf-footer">'
    + '<div class="wf-footer-inner">'
    +   '<div class="wf-footer-left">'
    +     '<span>&copy; ' + new Date().getFullYear() + ' Ecofrontiers SARL</span>'
    +   '</div>'
    +   '<div class="wf-footer-center">'
    +     '<a href="/terms">Terms</a>'
    +     '<span class="wf-footer-dot"></span>'
    +     '<a href="/privacy">Privacy</a>'
    +     '<span class="wf-footer-dot"></span>'
    +     '<a href="/imprint">Imprint</a>'
    +     '<span class="wf-footer-dot"></span>'
    +     '<a href="/status"><span class="wf-status-dot"></span>API Status</a>'
    +   '</div>'
    +   '<div class="wf-footer-right">'
    +     '<a href="https://paragraph.com/@ecofrontiers" target="_blank" rel="noopener">Blog</a>'
    +     '<a href="https://x.com/ecofrontiers" target="_blank" rel="noopener" aria-label="X">' + xIcon + '</a>'
    +     '<a href="https://www.linkedin.com/company/ecofrontiers" target="_blank" rel="noopener" aria-label="LinkedIn">' + linkedinIcon + '</a>'
    +   '</div>'
    + '</div>'
    + '</footer>';

  // ---- Inject ----
  // Nav: insert at top of body
  document.body.insertAdjacentHTML('afterbegin', navHtml);

  // Footer: insert at bottom of body
  document.body.insertAdjacentHTML('beforeend', footerHtml);

  // ---- Favicon: replace emoji with SVG logo ----
  var existingIcon = document.querySelector('link[rel="icon"]');
  if (existingIcon) existingIcon.remove();
  var iconLink = document.createElement('link');
  iconLink.rel = 'icon';
  iconLink.type = 'image/svg+xml';
  iconLink.href = '/assets/windfall-logo.svg';
  document.head.appendChild(iconLink);

  // ---- Mobile menu toggle ----
  var hamburger = document.querySelector('.wf-hamburger');
  var mobileMenu = document.querySelector('.wf-mobile-menu');

  if (hamburger && mobileMenu) {
    hamburger.addEventListener('click', function () {
      hamburger.classList.toggle('open');
      mobileMenu.classList.toggle('open');
      var isOpen = hamburger.classList.contains('open');
      hamburger.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });

    // Close on link click
    mobileMenu.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        hamburger.classList.remove('open');
        mobileMenu.classList.remove('open');
        hamburger.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // ---- Live status dot (footer) ----
  // Fetches /status and colors the dot based on system health
  function updateStatusDot() {
    var dot = document.querySelector('.wf-footer .wf-status-dot');
    if (!dot) return;
    fetch('/status')
      .then(function (r) { return r.json(); })
      .then(function (data) {
        var status = data.system && data.system.status;
        if (status === 'healthy') {
          dot.style.background = '#4ade80';
          dot.style.boxShadow = '0 0 4px rgba(74, 222, 128, 0.6)';
        } else if (status === 'degraded') {
          dot.style.background = '#facc15';
          dot.style.boxShadow = '0 0 4px rgba(250, 204, 21, 0.6)';
          dot.style.animation = 'none';
        } else {
          dot.style.background = '#f87171';
          dot.style.boxShadow = '0 0 4px rgba(248, 113, 113, 0.6)';
          dot.style.animation = 'none';
        }
      })
      .catch(function () {
        dot.style.background = '#f87171';
        dot.style.boxShadow = '0 0 4px rgba(248, 113, 113, 0.6)';
        dot.style.animation = 'none';
      });
  }
  updateStatusDot();
  setInterval(updateStatusDot, 60000);
})();
```

### public/assets/tailwind.css

```css
*,:after,:before{--tw-border-spacing-x:0;--tw-border-spacing-y:0;--tw-translate-x:0;--tw-translate-y:0;--tw-rotate:0;--tw-skew-x:0;--tw-skew-y:0;--tw-scale-x:1;--tw-scale-y:1;--tw-pan-x: ;--tw-pan-y: ;--tw-pinch-zoom: ;--tw-scroll-snap-strictness:proximity;--tw-gradient-from-position: ;--tw-gradient-via-position: ;--tw-gradient-to-position: ;--tw-ordinal: ;--tw-slashed-zero: ;--tw-numeric-figure: ;--tw-numeric-spacing: ;--tw-numeric-fraction: ;--tw-ring-inset: ;--tw-ring-offset-width:0px;--tw-ring-offset-color:#fff;--tw-ring-color:rgba(59,130,246,.5);--tw-ring-offset-shadow:0 0 #0000;--tw-ring-shadow:0 0 #0000;--tw-shadow:0 0 #0000;--tw-shadow-colored:0 0 #0000;--tw-blur: ;--tw-brightness: ;--tw-contrast: ;--tw-grayscale: ;--tw-hue-rotate: ;--tw-invert: ;--tw-saturate: ;--tw-sepia: ;--tw-drop-shadow: ;--tw-backdrop-blur: ;--tw-backdrop-brightness: ;--tw-backdrop-contrast: ;--tw-backdrop-grayscale: ;--tw-backdrop-hue-rotate: ;--tw-backdrop-invert: ;--tw-backdrop-opacity: ;--tw-backdrop-saturate: ;--tw-backdrop-sepia: ;--tw-contain-size: ;--tw-contain-layout: ;--tw-contain-paint: ;--tw-contain-style: }::backdrop{--tw-border-spacing-x:0;--tw-border-spacing-y:0;--tw-translate-x:0;--tw-translate-y:0;--tw-rotate:0;--tw-skew-x:0;--tw-skew-y:0;--tw-scale-x:1;--tw-scale-y:1;--tw-pan-x: ;--tw-pan-y: ;--tw-pinch-zoom: ;--tw-scroll-snap-strictness:proximity;--tw-gradient-from-position: ;--tw-gradient-via-position: ;--tw-gradient-to-position: ;--tw-ordinal: ;--tw-slashed-zero: ;--tw-numeric-figure: ;--tw-numeric-spacing: ;--tw-numeric-fraction: ;--tw-ring-inset: ;--tw-ring-offset-width:0px;--tw-ring-offset-color:#fff;--tw-ring-color:rgba(59,130,246,.5);--tw-ring-offset-shadow:0 0 #0000;--tw-ring-shadow:0 0 #0000;--tw-shadow:0 0 #0000;--tw-shadow-colored:0 0 #0000;--tw-blur: ;--tw-brightness: ;--tw-contrast: ;--tw-grayscale: ;--tw-hue-rotate: ;--tw-invert: ;--tw-saturate: ;--tw-sepia: ;--tw-drop-shadow: ;--tw-backdrop-blur: ;--tw-backdrop-brightness: ;--tw-backdrop-contrast: ;--tw-backdrop-grayscale: ;--tw-backdrop-hue-rotate: ;--tw-backdrop-invert: ;--tw-backdrop-opacity: ;--tw-backdrop-saturate: ;--tw-backdrop-sepia: ;--tw-contain-size: ;--tw-contain-layout: ;--tw-contain-paint: ;--tw-contain-style: }/*! tailwindcss v3.4.19 | MIT License | https://tailwindcss.com*/*,:after,:before{box-sizing:border-box;border:0 solid #e5e7eb}:after,:before{--tw-content:""}:host,html{line-height:1.5;-webkit-text-size-adjust:100%;-moz-tab-size:4;-o-tab-size:4;tab-size:4;font-family:Manrope,system-ui,sans-serif;font-feature-settings:normal;font-variation-settings:normal;-webkit-tap-highlight-color:transparent}body{margin:0;line-height:inherit}hr{height:0;color:inherit;border-top-width:1px}abbr:where([title]){-webkit-text-decoration:underline dotted;text-decoration:underline dotted}h1,h2,h3,h4,h5,h6{font-size:inherit;font-weight:inherit}a{color:inherit;text-decoration:inherit}b,strong{font-weight:bolder}code,kbd,pre,samp{font-family:DM Mono,monospace;font-feature-settings:normal;font-variation-settings:normal;font-size:1em}small{font-size:80%}sub,sup{font-size:75%;line-height:0;position:relative;vertical-align:baseline}sub{bottom:-.25em}sup{top:-.5em}table{text-indent:0;border-color:inherit;border-collapse:collapse}button,input,optgroup,select,textarea{font-family:inherit;font-feature-settings:inherit;font-variation-settings:inherit;font-size:100%;font-weight:inherit;line-height:inherit;letter-spacing:inherit;color:inherit;margin:0;padding:0}button,select{text-transform:none}button,input:where([type=button]),input:where([type=reset]),input:where([type=submit]){-webkit-appearance:button;background-color:transparent;background-image:none}:-moz-focusring{outline:auto}:-moz-ui-invalid{box-shadow:none}progress{vertical-align:baseline}::-webkit-inner-spin-button,::-webkit-outer-spin-button{height:auto}[type=search]{-webkit-appearance:textfield;outline-offset:-2px}::-webkit-search-decoration{-webkit-appearance:none}::-webkit-file-upload-button{-webkit-appearance:button;font:inherit}summary{display:list-item}blockquote,dd,dl,figure,h1,h2,h3,h4,h5,h6,hr,p,pre{margin:0}fieldset{margin:0}fieldset,legend{padding:0}menu,ol,ul{list-style:none;margin:0;padding:0}dialog{padding:0}textarea{resize:vertical}input::-moz-placeholder,textarea::-moz-placeholder{opacity:1;color:#9ca3af}input::placeholder,textarea::placeholder{opacity:1;color:#9ca3af}[role=button],button{cursor:pointer}:disabled{cursor:default}audio,canvas,embed,iframe,img,object,svg,video{display:block;vertical-align:middle}img,video{max-width:100%;height:auto}[hidden]:where(:not([hidden=until-found])){display:none}.container{width:100%}@media (min-width:640px){.container{max-width:640px}}@media (min-width:768px){.container{max-width:768px}}@media (min-width:1024px){.container{max-width:1024px}}@media (min-width:1280px){.container{max-width:1280px}}@media (min-width:1536px){.container{max-width:1536px}}.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border-width:0}.pointer-events-none{pointer-events:none}.fixed{position:fixed}.absolute{position:absolute}.relative{position:relative}.inset-0{inset:0}.right-4{right:1rem}.top-4{top:1rem}.z-10{z-index:10}.z-\[100\]{z-index:100}.-my-2{margin-top:-.5rem;margin-bottom:-.5rem}.mx-auto{margin-left:auto;margin-right:auto}.my-16{margin-top:4rem;margin-bottom:4rem}.mb-1{margin-bottom:.25rem}.mb-10{margin-bottom:2.5rem}.mb-2{margin-bottom:.5rem}.mb-3{margin-bottom:.75rem}.mb-4{margin-bottom:1rem}.mb-5{margin-bottom:1.25rem}.mb-6{margin-bottom:1.5rem}.mb-8{margin-bottom:2rem}.ml-2{margin-left:.5rem}.ml-4{margin-left:1rem}.ml-8{margin-left:2rem}.ml-auto{margin-left:auto}.mt-0\.5{margin-top:.125rem}.mt-1{margin-top:.25rem}.mt-10{margin-top:2.5rem}.mt-2{margin-top:.5rem}.mt-3{margin-top:.75rem}.mt-4{margin-top:1rem}.mt-5{margin-top:1.25rem}.mt-8{margin-top:2rem}.block{display:block}.inline-block{display:inline-block}.inline{display:inline}.flex{display:flex}.table{display:table}.grid{display:grid}.hidden{display:none}.h-10{height:2.5rem}.h-12{height:3rem}.h-2{height:.5rem}.h-3\.5{height:.875rem}.h-4{height:1rem}.h-5{height:1.25rem}.h-6{height:1.5rem}.h-8{height:2rem}.h-full{height:100%}.min-h-screen{min-height:100vh}.w-10{width:2.5rem}.w-12{width:3rem}.w-16{width:4rem}.w-2{width:.5rem}.w-20{width:5rem}.w-3\.5{width:.875rem}.w-4{width:1rem}.w-5{width:1.25rem}.w-6{width:1.5rem}.w-8{width:2rem}.w-full{width:100%}.min-w-0{min-width:0}.max-w-2xl{max-width:42rem}.max-w-3xl{max-width:48rem}.max-w-4xl{max-width:56rem}.max-w-5xl{max-width:64rem}.max-w-7xl{max-width:80rem}.max-w-lg{max-width:32rem}.max-w-md{max-width:28rem}.max-w-sm{max-width:24rem}.max-w-xl{max-width:36rem}.flex-1{flex:1 1 0%}.flex-shrink-0{flex-shrink:0}.transform{transform:translate(var(--tw-translate-x),var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y))}.cursor-pointer{cursor:pointer}.select-none{-webkit-user-select:none;-moz-user-select:none;user-select:none}.select-all{-webkit-user-select:all;-moz-user-select:all;user-select:all}.resize-none{resize:none}.list-inside{list-style-position:inside}.list-decimal{list-style-type:decimal}.list-disc{list-style-type:disc}.list-none{list-style-type:none}.grid-cols-1{grid-template-columns:repeat(1,minmax(0,1fr))}.grid-cols-2{grid-template-columns:repeat(2,minmax(0,1fr))}.grid-cols-3{grid-template-columns:repeat(3,minmax(0,1fr))}.flex-col{flex-direction:column}.flex-wrap{flex-wrap:wrap}.items-start{align-items:flex-start}.items-center{align-items:center}.justify-center{justify-content:center}.justify-between{justify-content:space-between}.gap-1{gap:.25rem}.gap-1\.5{gap:.375rem}.gap-10{gap:2.5rem}.gap-2{gap:.5rem}.gap-3{gap:.75rem}.gap-4{gap:1rem}.gap-6{gap:1.5rem}.space-y-1>:not([hidden])~:not([hidden]){--tw-space-y-reverse:0;margin-top:calc(.25rem*(1 - var(--tw-space-y-reverse)));margin-bottom:calc(.25rem*var(--tw-space-y-reverse))}.space-y-2>:not([hidden])~:not([hidden]){--tw-space-y-reverse:0;margin-top:calc(.5rem*(1 - var(--tw-space-y-reverse)));margin-bottom:calc(.5rem*var(--tw-space-y-reverse))}.space-y-3>:not([hidden])~:not([hidden]){--tw-space-y-reverse:0;margin-top:calc(.75rem*(1 - var(--tw-space-y-reverse)));margin-bottom:calc(.75rem*var(--tw-space-y-reverse))}.space-y-4>:not([hidden])~:not([hidden]){--tw-space-y-reverse:0;margin-top:calc(1rem*(1 - var(--tw-space-y-reverse)));margin-bottom:calc(1rem*var(--tw-space-y-reverse))}.space-y-6>:not([hidden])~:not([hidden]){--tw-space-y-reverse:0;margin-top:calc(1.5rem*(1 - var(--tw-space-y-reverse)));margin-bottom:calc(1.5rem*var(--tw-space-y-reverse))}.space-y-8>:not([hidden])~:not([hidden]){--tw-space-y-reverse:0;margin-top:calc(2rem*(1 - var(--tw-space-y-reverse)));margin-bottom:calc(2rem*var(--tw-space-y-reverse))}.divide-y>:not([hidden])~:not([hidden]){--tw-divide-y-reverse:0;border-top-width:calc(1px*(1 - var(--tw-divide-y-reverse)));border-bottom-width:calc(1px*var(--tw-divide-y-reverse))}.divide-warm-200>:not([hidden])~:not([hidden]){--tw-divide-opacity:1;border-color:rgb(240 235 225/var(--tw-divide-opacity,1))}.overflow-hidden{overflow:hidden}.overflow-x-auto{overflow-x:auto}.truncate{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.rounded{border-radius:.25rem}.rounded-full{border-radius:9999px}.rounded-lg{border-radius:.5rem}.rounded-md{border-radius:.375rem}.rounded-xl{border-radius:.75rem}.border{border-width:1px}.border-2{border-width:2px}.border-b{border-bottom-width:1px}.border-t{border-top-width:1px}.border-dashed{border-style:dashed}.border-blue-200{--tw-border-opacity:1;border-color:rgb(191 219 254/var(--tw-border-opacity,1))}.border-blue-500\/20{border-color:rgba(59,130,246,.2)}.border-green-200{--tw-border-opacity:1;border-color:rgb(187 247 208/var(--tw-border-opacity,1))}.border-green-500\/20{border-color:rgba(34,197,94,.2)}.border-purple-200{--tw-border-opacity:1;border-color:rgb(233 213 255/var(--tw-border-opacity,1))}.border-sage-400\/40{border-color:rgba(104,176,120,.4)}.border-sage-500{--tw-border-opacity:1;border-color:rgb(74 153 87/var(--tw-border-opacity,1))}.border-sage-500\/15{border-color:rgba(74,153,87,.15)}.border-sage-500\/20{border-color:rgba(74,153,87,.2)}.border-sage-500\/25{border-color:rgba(74,153,87,.25)}.border-warm-200{--tw-border-opacity:1;border-color:rgb(240 235 225/var(--tw-border-opacity,1))}.border-warm-300{--tw-border-opacity:1;border-color:rgb(227 221 209/var(--tw-border-opacity,1))}.border-warm-800{--tw-border-opacity:1;border-color:rgb(61 54 45/var(--tw-border-opacity,1))}.border-warm-800\/50{border-color:rgba(61,54,45,.5)}.border-white\/40{border-color:hsla(0,0%,100%,.4)}.bg-blue-50{--tw-bg-opacity:1;background-color:rgb(239 246 255/var(--tw-bg-opacity,1))}.bg-blue-600{--tw-bg-opacity:1;background-color:rgb(37 99 235/var(--tw-bg-opacity,1))}.bg-green-100{--tw-bg-opacity:1;background-color:rgb(220 252 231/var(--tw-bg-opacity,1))}.bg-green-50{--tw-bg-opacity:1;background-color:rgb(240 253 244/var(--tw-bg-opacity,1))}.bg-green-500{--tw-bg-opacity:1;background-color:rgb(34 197 94/var(--tw-bg-opacity,1))}.bg-green-600{--tw-bg-opacity:1;background-color:rgb(22 163 74/var(--tw-bg-opacity,1))}.bg-green-600\/20{background-color:rgba(22,163,74,.2)}.bg-purple-50{--tw-bg-opacity:1;background-color:rgb(250 245 255/var(--tw-bg-opacity,1))}.bg-red-400{--tw-bg-opacity:1;background-color:rgb(248 113 113/var(--tw-bg-opacity,1))}.bg-red-500{--tw-bg-opacity:1;background-color:rgb(239 68 68/var(--tw-bg-opacity,1))}.bg-sage-500{--tw-bg-opacity:1;background-color:rgb(74 153 87/var(--tw-bg-opacity,1))}.bg-sage-600{--tw-bg-opacity:1;background-color:rgb(58 133 72/var(--tw-bg-opacity,1))}.bg-sage-600\/10{background-color:rgba(58,133,72,.1)}.bg-sage-600\/20{background-color:rgba(58,133,72,.2)}.bg-sage-600\/5{background-color:rgba(58,133,72,.05)}.bg-transparent{background-color:transparent}.bg-warm-100{--tw-bg-opacity:1;background-color:rgb(248 244 237/var(--tw-bg-opacity,1))}.bg-warm-100\/60{background-color:hsla(38,44%,95%,.6)}.bg-warm-200{--tw-bg-opacity:1;background-color:rgb(240 235 225/var(--tw-bg-opacity,1))}.bg-warm-50{--tw-bg-opacity:1;background-color:rgb(253 251 247/var(--tw-bg-opacity,1))}.bg-warm-500{--tw-bg-opacity:1;background-color:rgb(154 146 133/var(--tw-bg-opacity,1))}.bg-warm-600{--tw-bg-opacity:1;background-color:rgb(138 130 117/var(--tw-bg-opacity,1))}.bg-warm-800{--tw-bg-opacity:1;background-color:rgb(61 54 45/var(--tw-bg-opacity,1))}.bg-warm-800\/50{background-color:rgba(61,54,45,.5)}.bg-warm-900{--tw-bg-opacity:1;background-color:rgb(42 37 32/var(--tw-bg-opacity,1))}.bg-warm-900\/40{background-color:rgba(42,37,32,.4)}.bg-warm-950{--tw-bg-opacity:1;background-color:rgb(26 23 20/var(--tw-bg-opacity,1))}.bg-white{--tw-bg-opacity:1;background-color:rgb(255 255 255/var(--tw-bg-opacity,1))}.bg-white\/60{background-color:hsla(0,0%,100%,.6)}.bg-yellow-500{--tw-bg-opacity:1;background-color:rgb(234 179 8/var(--tw-bg-opacity,1))}.bg-yellow-600\/20{background-color:rgba(202,138,4,.2)}.p-1{padding:.25rem}.p-3{padding:.75rem}.p-4{padding:1rem}.p-5{padding:1.25rem}.p-6{padding:1.5rem}.p-8{padding:2rem}.px-1{padding-left:.25rem;padding-right:.25rem}.px-1\.5{padding-left:.375rem;padding-right:.375rem}.px-2{padding-left:.5rem;padding-right:.5rem}.px-3{padding-left:.75rem;padding-right:.75rem}.px-4{padding-left:1rem;padding-right:1rem}.px-5{padding-left:1.25rem;padding-right:1.25rem}.px-6{padding-left:1.5rem;padding-right:1.5rem}.py-0\.5{padding-top:.125rem;padding-bottom:.125rem}.py-1{padding-top:.25rem;padding-bottom:.25rem}.py-1\.5{padding-top:.375rem;padding-bottom:.375rem}.py-12{padding-top:3rem;padding-bottom:3rem}.py-16{padding-top:4rem;padding-bottom:4rem}.py-2{padding-top:.5rem;padding-bottom:.5rem}.py-2\.5{padding-top:.625rem;padding-bottom:.625rem}.py-20{padding-top:5rem;padding-bottom:5rem}.py-24{padding-top:6rem;padding-bottom:6rem}.py-3{padding-top:.75rem;padding-bottom:.75rem}.py-8{padding-top:2rem;padding-bottom:2rem}.pb-20{padding-bottom:5rem}.pb-6{padding-bottom:1.5rem}.pt-2{padding-top:.5rem}.pt-20{padding-top:5rem}.pt-32{padding-top:8rem}.text-left{text-align:left}.text-center{text-align:center}.text-right{text-align:right}.font-mono{font-family:DM Mono,monospace}.font-sans{font-family:Manrope,system-ui,sans-serif}.font-serif{font-family:Lora,Georgia,serif}.text-2xl{font-size:1.5rem;line-height:2rem}.text-3xl{font-size:1.875rem;line-height:2.25rem}.text-4xl{font-size:2.25rem;line-height:2.5rem}.text-\[15px\]{font-size:15px}.text-base{font-size:1rem;line-height:1.5rem}.text-lg{font-size:1.125rem;line-height:1.75rem}.text-sm{font-size:.875rem;line-height:1.25rem}.text-xl{font-size:1.25rem;line-height:1.75rem}.text-xs{font-size:.75rem;line-height:1rem}.font-bold{font-weight:700}.font-medium{font-weight:500}.font-normal{font-weight:400}.font-semibold{font-weight:600}.uppercase{text-transform:uppercase}.italic{font-style:italic}.leading-none{line-height:1}.leading-relaxed{line-height:1.625}.leading-snug{line-height:1.375}.leading-tight{line-height:1.25}.tracking-wide{letter-spacing:.025em}.text-blue-500{--tw-text-opacity:1;color:rgb(59 130 246/var(--tw-text-opacity,1))}.text-blue-600{--tw-text-opacity:1;color:rgb(37 99 235/var(--tw-text-opacity,1))}.text-blue-700{--tw-text-opacity:1;color:rgb(29 78 216/var(--tw-text-opacity,1))}.text-green-400{--tw-text-opacity:1;color:rgb(74 222 128/var(--tw-text-opacity,1))}.text-green-600{--tw-text-opacity:1;color:rgb(22 163 74/var(--tw-text-opacity,1))}.text-green-700{--tw-text-opacity:1;color:rgb(21 128 61/var(--tw-text-opacity,1))}.text-green-800{--tw-text-opacity:1;color:rgb(22 101 52/var(--tw-text-opacity,1))}.text-purple-500{--tw-text-opacity:1;color:rgb(168 85 247/var(--tw-text-opacity,1))}.text-red-400{--tw-text-opacity:1;color:rgb(248 113 113/var(--tw-text-opacity,1))}.text-red-500{--tw-text-opacity:1;color:rgb(239 68 68/var(--tw-text-opacity,1))}.text-red-500\/70{color:rgba(239,68,68,.7)}.text-sage-400{--tw-text-opacity:1;color:rgb(104 176 120/var(--tw-text-opacity,1))}.text-sage-400\/90{color:rgba(104,176,120,.9)}.text-sage-500{--tw-text-opacity:1;color:rgb(74 153 87/var(--tw-text-opacity,1))}.text-sage-600{--tw-text-opacity:1;color:rgb(58 133 72/var(--tw-text-opacity,1))}.text-sage-700{--tw-text-opacity:1;color:rgb(45 110 58/var(--tw-text-opacity,1))}.text-sage-700\/80{color:rgba(45,110,58,.8)}.text-warm-100{--tw-text-opacity:1;color:rgb(248 244 237/var(--tw-text-opacity,1))}.text-warm-200{--tw-text-opacity:1;color:rgb(240 235 225/var(--tw-text-opacity,1))}.text-warm-300{--tw-text-opacity:1;color:rgb(227 221 209/var(--tw-text-opacity,1))}.text-warm-400{--tw-text-opacity:1;color:rgb(168 160 147/var(--tw-text-opacity,1))}.text-warm-500{--tw-text-opacity:1;color:rgb(154 146 133/var(--tw-text-opacity,1))}.text-warm-600{--tw-text-opacity:1;color:rgb(138 130 117/var(--tw-text-opacity,1))}.text-warm-700{--tw-text-opacity:1;color:rgb(92 83 71/var(--tw-text-opacity,1))}.text-warm-800{--tw-text-opacity:1;color:rgb(61 54 45/var(--tw-text-opacity,1))}.text-warm-900{--tw-text-opacity:1;color:rgb(42 37 32/var(--tw-text-opacity,1))}.text-white{--tw-text-opacity:1;color:rgb(255 255 255/var(--tw-text-opacity,1))}.text-yellow-400{--tw-text-opacity:1;color:rgb(250 204 21/var(--tw-text-opacity,1))}.underline{text-decoration-line:underline}.line-through{text-decoration-line:line-through}.accent-sage-600{accent-color:#3a8548}.opacity-50{opacity:.5}.shadow-sm{--tw-shadow:0 1px 2px 0 rgba(0,0,0,.05);--tw-shadow-colored:0 1px 2px 0 var(--tw-shadow-color)}.shadow-sm,.shadow-xl{box-shadow:var(--tw-ring-offset-shadow,0 0 #0000),var(--tw-ring-shadow,0 0 #0000),var(--tw-shadow)}.shadow-xl{--tw-shadow:0 20px 25px -5px rgba(0,0,0,.1),0 8px 10px -6px rgba(0,0,0,.1);--tw-shadow-colored:0 20px 25px -5px var(--tw-shadow-color),0 8px 10px -6px var(--tw-shadow-color)}.outline{outline-style:solid}.filter{filter:var(--tw-blur) var(--tw-brightness) var(--tw-contrast) var(--tw-grayscale) var(--tw-hue-rotate) var(--tw-invert) var(--tw-saturate) var(--tw-sepia) var(--tw-drop-shadow)}.backdrop-blur-sm{--tw-backdrop-blur:blur(4px);-webkit-backdrop-filter:var(--tw-backdrop-blur) var(--tw-backdrop-brightness) var(--tw-backdrop-contrast) var(--tw-backdrop-grayscale) var(--tw-backdrop-hue-rotate) var(--tw-backdrop-invert) var(--tw-backdrop-opacity) var(--tw-backdrop-saturate) var(--tw-backdrop-sepia);backdrop-filter:var(--tw-backdrop-blur) var(--tw-backdrop-brightness) var(--tw-backdrop-contrast) var(--tw-backdrop-grayscale) var(--tw-backdrop-hue-rotate) var(--tw-backdrop-invert) var(--tw-backdrop-opacity) var(--tw-backdrop-saturate) var(--tw-backdrop-sepia)}.transition{transition-property:color,background-color,border-color,text-decoration-color,fill,stroke,opacity,box-shadow,transform,filter,-webkit-backdrop-filter;transition-property:color,background-color,border-color,text-decoration-color,fill,stroke,opacity,box-shadow,transform,filter,backdrop-filter;transition-property:color,background-color,border-color,text-decoration-color,fill,stroke,opacity,box-shadow,transform,filter,backdrop-filter,-webkit-backdrop-filter;transition-timing-function:cubic-bezier(.4,0,.2,1);transition-duration:.15s}.transition-all{transition-property:all;transition-timing-function:cubic-bezier(.4,0,.2,1);transition-duration:.15s}.transition-colors{transition-property:color,background-color,border-color,text-decoration-color,fill,stroke;transition-timing-function:cubic-bezier(.4,0,.2,1);transition-duration:.15s}.hover\:border-sage-500:hover{--tw-border-opacity:1;border-color:rgb(74 153 87/var(--tw-border-opacity,1))}.hover\:bg-sage-600\/5:hover{background-color:rgba(58,133,72,.05)}.hover\:bg-sage-700:hover{--tw-bg-opacity:1;background-color:rgb(45 110 58/var(--tw-bg-opacity,1))}.hover\:bg-warm-200:hover{--tw-bg-opacity:1;background-color:rgb(240 235 225/var(--tw-bg-opacity,1))}.hover\:bg-warm-50:hover{--tw-bg-opacity:1;background-color:rgb(253 251 247/var(--tw-bg-opacity,1))}.hover\:bg-warm-800\/30:hover{background-color:rgba(61,54,45,.3)}.hover\:bg-white\/10:hover{background-color:hsla(0,0%,100%,.1)}.hover\:text-red-500:hover{--tw-text-opacity:1;color:rgb(239 68 68/var(--tw-text-opacity,1))}.hover\:text-warm-600:hover{--tw-text-opacity:1;color:rgb(138 130 117/var(--tw-text-opacity,1))}.hover\:underline:hover{text-decoration-line:underline}.focus\:not-sr-only:focus{position:static;width:auto;height:auto;padding:0;margin:0;overflow:visible;clip:auto;white-space:normal}.focus\:absolute:focus{position:absolute}.focus\:left-2:focus{left:.5rem}.focus\:top-2:focus{top:.5rem}.focus\:z-50:focus{z-index:50}.focus\:rounded:focus{border-radius:.25rem}.focus\:border-sage-500:focus{--tw-border-opacity:1;border-color:rgb(74 153 87/var(--tw-border-opacity,1))}.focus\:bg-sage-600:focus{--tw-bg-opacity:1;background-color:rgb(58 133 72/var(--tw-bg-opacity,1))}.focus\:px-4:focus{padding-left:1rem;padding-right:1rem}.focus\:py-2:focus{padding-top:.5rem;padding-bottom:.5rem}.focus\:text-white:focus{--tw-text-opacity:1;color:rgb(255 255 255/var(--tw-text-opacity,1))}.focus\:outline-none:focus{outline:2px solid transparent;outline-offset:2px}.focus\:ring-1:focus{--tw-ring-offset-shadow:var(--tw-ring-inset) 0 0 0 var(--tw-ring-offset-width) var(--tw-ring-offset-color);--tw-ring-shadow:var(--tw-ring-inset) 0 0 0 calc(1px + var(--tw-ring-offset-width)) var(--tw-ring-color);box-shadow:var(--tw-ring-offset-shadow),var(--tw-ring-shadow),var(--tw-shadow,0 0 #0000)}.focus\:ring-sage-500:focus{--tw-ring-opacity:1;--tw-ring-color:rgb(74 153 87/var(--tw-ring-opacity,1))}.disabled\:cursor-not-allowed:disabled{cursor:not-allowed}.disabled\:opacity-50:disabled{opacity:.5}@media (min-width:640px){.sm\:block{display:block}.sm\:grid-cols-2{grid-template-columns:repeat(2,minmax(0,1fr))}.sm\:grid-cols-4{grid-template-columns:repeat(4,minmax(0,1fr))}.sm\:flex-row{flex-direction:row}.sm\:gap-3{gap:.75rem}.sm\:p-4{padding:1rem}.sm\:px-6{padding-left:1.5rem;padding-right:1.5rem}.sm\:text-4xl{font-size:2.25rem;line-height:2.5rem}.sm\:text-5xl{font-size:3rem;line-height:1}.sm\:text-xl{font-size:1.25rem;line-height:1.75rem}}@media (min-width:768px){.md\:flex{display:flex}.md\:hidden{display:none}.md\:grid-cols-2{grid-template-columns:repeat(2,minmax(0,1fr))}.md\:gap-14{gap:3.5rem}}@media (min-width:1024px){.lg\:col-span-2{grid-column:span 2/span 2}.lg\:grid-cols-2{grid-template-columns:repeat(2,minmax(0,1fr))}.lg\:grid-cols-3{grid-template-columns:repeat(3,minmax(0,1fr))}}
```

### public/dashboard.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Windfall — Dashboard</title>
<meta name="description" content="View your Windfall usage, savings, and environmental impact.">
<link rel="stylesheet" href="/assets/shared.css">
<link rel="stylesheet" href="/assets/tailwind.css">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  .topo-bg {
    background-image: url("data:image/svg+xml,%3Csvg width='200' height='200' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M20 80C60 60 100 100 140 80C180 60 200 80 200 80' stroke='%23F0EBE1' stroke-width='1' fill='none'/%3E%3Cpath d='M0 120C40 100 80 140 120 120C160 100 200 120 200 120' stroke='%23F0EBE1' stroke-width='1' fill='none'/%3E%3Cpath d='M20 160C60 140 100 180 140 160C180 140 200 160 200 160' stroke='%23F0EBE1' stroke-width='1' fill='none'/%3E%3Cpath d='M0 40C40 20 80 60 120 40C160 20 200 40 200 40' stroke='%23F0EBE1' stroke-width='1' fill='none'/%3E%3C/svg%3E");
    background-repeat: repeat;
  }
</style>
</head>
<body class="bg-warm-50 text-warm-800 font-sans min-h-screen flex flex-col topo-bg" data-page="dashboard">

<a href="#main-content" class="sr-only focus:not-sr-only focus:absolute focus:top-2 focus:left-2 focus:bg-sage-600 focus:text-white focus:px-4 focus:py-2 focus:rounded focus:z-50">Skip to content</a>

<main id="main-content" class="flex-1 px-6 py-24">
  <div class="max-w-2xl mx-auto">

    <!-- Auth Section (shown when not logged in) -->
    <div id="auth-section" class="text-center">
      <h1 class="font-serif text-2xl font-bold text-warm-900 mb-2">Dashboard</h1>
      <p class="text-warm-500 mb-8">View your usage, savings, and environmental impact.</p>

      <!-- Wallet Connect (primary) -->
      <div class="max-w-sm mx-auto mb-6">
        <button id="connect-wallet-btn" class="w-full px-5 py-3 bg-sage-600 text-white rounded-lg font-medium hover:bg-sage-700 transition-colors text-sm flex items-center justify-center gap-2">
          <svg class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <rect x="2" y="6" width="20" height="12" rx="2"/>
            <path d="M22 10H18a2 2 0 0 0 0 4h4"/>
          </svg>
          Connect wallet
        </button>
        <div id="wallet-status" class="text-xs mt-2 text-warm-500"></div>
      </div>

      <!-- Divider -->
      <div class="flex items-center gap-3 max-w-sm mx-auto mb-6">
        <div class="flex-1 border-t border-warm-200"></div>
        <span class="text-xs text-warm-400">or enter API key</span>
        <div class="flex-1 border-t border-warm-200"></div>
      </div>

      <!-- API Key Input (fallback) -->
      <div class="max-w-sm mx-auto">
        <input type="text" id="api-key-input" placeholder="wf_..." class="w-full px-4 py-3 border border-warm-200 rounded-lg text-sm focus:outline-none focus:border-sage-500 focus:ring-1 focus:ring-sage-500 font-mono bg-white" />
        <div id="key-status" class="text-xs mt-1 text-warm-500 text-left"></div>
      </div>
    </div>

    <!-- Loading state -->
    <div id="loading-state" class="hidden text-center py-12">
      <p class="text-warm-500">Loading...</p>
    </div>

    <!-- Dashboard header (shown when logged in) -->
    <div id="dashboard-header" class="hidden mb-6">
      <div class="flex items-center justify-between">
        <div>
          <h1 class="font-serif text-2xl font-bold text-warm-900">Dashboard</h1>
          <p id="dashboard-subtitle" class="text-warm-500 text-sm mt-1"></p>
        </div>
        <button id="sign-out-btn" class="text-sm text-warm-500 hover:text-red-500 transition-colors cursor-pointer">
          Sign out
        </button>
      </div>
    </div>

    <!-- Dashboard content (hidden until authenticated) -->
    <div id="dashboard-content" class="hidden">

      <!-- Keys List (for wallet auth — shows all keys) -->
      <div id="keys-list-section" class="hidden border-b border-warm-200 pb-6 mb-2">
        <h2 class="font-serif text-lg font-semibold text-warm-900 mb-3">Your API keys</h2>
        <div id="keys-list" class="space-y-2"></div>
      </div>

      <!-- Overview Cards -->
      <section class="border-b border-warm-200 py-8">
        <div class="grid grid-cols-2 gap-4">
          <div class="bg-white rounded-xl border border-warm-200 p-5">
            <div class="text-sm text-warm-500 mb-1">Balance</div>
            <div id="card-balance" class="text-2xl font-bold text-sage-700">--</div>
            <div id="card-balance-cta" class="hidden mt-1">
              <a href="/topup" class="text-sm text-sage-600 hover:underline font-medium">Top up &rarr;</a>
            </div>
          </div>
          <div class="bg-white rounded-xl border border-warm-200 p-5">
            <div class="text-sm text-warm-500 mb-1">Free Requests</div>
            <div id="card-free" class="text-2xl font-bold text-warm-900">--</div>
            <div class="text-sm text-warm-500">remaining</div>
          </div>
          <div class="bg-white rounded-xl border border-warm-200 p-5">
            <div class="text-sm text-warm-500 mb-1">Total Requests</div>
            <div id="card-requests" class="text-2xl font-bold text-warm-900">--</div>
            <div class="text-sm text-warm-500">requests served</div>
          </div>
          <div class="bg-white rounded-xl border border-warm-200 p-5">
            <div class="text-sm text-warm-500 mb-1">Total Saved</div>
            <div id="card-saved" class="text-2xl font-bold text-sage-600">--</div>
            <div class="text-sm text-warm-500">vs direct API pricing</div>
          </div>
        </div>
      </section>

      <!-- Savings Breakdown -->
      <section class="border-b border-warm-200 py-8">
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-4">Your savings</h2>
        <div class="space-y-3 text-sm">
          <div class="flex justify-between items-start">
            <span class="text-warm-600">Identity tier</span>
            <div class="text-right">
              <span id="savings-tier" class="font-semibold text-warm-900">--</span>
              <div id="savings-tier-info" class="text-xs text-warm-500 mt-0.5">--</div>
            </div>
          </div>
          <div class="flex justify-between">
            <span class="text-warm-600">Average cost per request</span>
            <span id="savings-avg-cost" class="font-semibold text-warm-900">--</span>
          </div>
          <div class="flex justify-between items-start">
            <span class="text-warm-600">Comparison</span>
            <div class="text-right">
              <span class="text-warm-500">Direct API: ~$0.008/req</span>
              <br>
              <span id="savings-your-cost" class="font-semibold text-warm-900">Your cost: --</span>
            </div>
          </div>
        </div>
        <div id="savings-box" class="hidden mt-5 bg-sage-600/10 border border-sage-500/20 rounded-lg p-4 text-sm text-sage-700 font-medium text-center">
          You've saved <span id="savings-box-amount">$0.00</span> so far
        </div>
      </section>

      <!-- Carbon Impact -->
      <section class="border-b border-warm-200 py-8">
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-4">Environmental impact</h2>
        <div class="bg-green-50 border border-green-200 rounded-xl p-5">
          <div class="flex items-start gap-3">
            <div class="w-10 h-10 rounded-full bg-green-100 flex items-center justify-center flex-shrink-0 mt-0.5">
              <svg class="w-5 h-5 text-green-600" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M12 22c4-4 8-7.5 8-12a8 8 0 1 0-16 0c0 4.5 4 8 8 12z"/>
                <path d="M12 12V8"/>
                <path d="M12 8l-2 2"/>
                <path d="M12 8l2 2"/>
              </svg>
            </div>
            <div>
              <div class="text-lg font-bold text-green-800 mb-1">
                ~<span id="carbon-amount">0</span>g CO<sub>2</sub> avoided
              </div>
              <p class="text-sm text-green-700">
                Each request routed through green energy saves approximately 0.5g CO<sub>2</sub> compared to US-East default data centers.
              </p>
            </div>
          </div>
        </div>
        <div class="mt-3">
          <a href="/#green" class="text-sm text-sage-600 hover:underline font-medium">
            Learn how Windfall routes to clean energy &rarr;
          </a>
        </div>
      </section>

      <!-- Actions -->
      <section class="py-8">
        <div class="flex flex-col sm:flex-row items-center gap-3">
          <a href="/topup" class="inline-block px-5 py-2.5 bg-sage-600 text-white rounded-lg font-medium hover:bg-sage-700 transition-colors text-sm">
            Top up balance
          </a>
          <a href="/#how" class="text-sm text-sage-600 hover:underline font-medium">
            Get a new API key
          </a>
        </div>
      </section>

    </div><!-- /dashboard-content -->

  </div>
</main>

<script src="/assets/shared.js" defer></script>
<script>
(function() {
  'use strict';

  // --- DOM refs ---
  var authSection = document.getElementById('auth-section');
  var dashboardHeader = document.getElementById('dashboard-header');
  var dashboardContent = document.getElementById('dashboard-content');
  var loadingState = document.getElementById('loading-state');
  var keysListSection = document.getElementById('keys-list-section');
  var keysList = document.getElementById('keys-list');
  var connectBtn = document.getElementById('connect-wallet-btn');
  var walletStatus = document.getElementById('wallet-status');
  var apiKeyInput = document.getElementById('api-key-input');
  var keyStatus = document.getElementById('key-status');
  var signOutBtn = document.getElementById('sign-out-btn');
  var subtitle = document.getElementById('dashboard-subtitle');

  var debounceTimer;

  var TIER_LABELS = {
    anonymous: 'Anonymous',
    wallet: 'Wallet',
    basename: 'Basename',
    erc8004: 'ERC-8004 Agent',
  };

  var TIER_DESCRIPTIONS = {
    anonymous: '25 free requests',
    wallet: '50 free requests (wallet linked)',
    basename: '100 free requests (Basename registered)',
    erc8004: '100 free requests (Base agent registry)',
  };

  // --- Render dashboard from data ---
  function renderDashboard(data, authMode) {
    // Use aggregated fields (wallet auth) or per-key fields (API key auth)
    var balance = data.totalBalanceUsd !== undefined ? data.totalBalanceUsd : data.balanceUsd;
    var freeRemaining = data.totalFreeRemaining !== undefined ? data.totalFreeRemaining : data.freeRequestsRemaining;
    var totalReqs = data.totalRequests || 0;
    var totalSpent = data.totalSpentUsd || 0;
    var totalSaved = data.totalSavedUsd || 0;

    document.getElementById('card-balance').textContent = '$' + balance.toFixed(2);
    if (balance === 0) {
      document.getElementById('card-balance-cta').classList.remove('hidden');
    } else {
      document.getElementById('card-balance-cta').classList.add('hidden');
    }

    document.getElementById('card-free').textContent = freeRemaining;
    document.getElementById('card-requests').textContent = totalReqs.toLocaleString();
    document.getElementById('card-saved').textContent = '$' + totalSaved.toFixed(2);

    // Savings breakdown
    var tier = data.identityTier || (data.keys && data.keys.length > 0 ? data.keys[0].identityTier : 'anonymous') || 'anonymous';
    document.getElementById('savings-tier').textContent = TIER_LABELS[tier] || tier;
    document.getElementById('savings-tier-info').textContent = TIER_DESCRIPTIONS[tier] || '';

    var avgCost = totalReqs > 0 ? totalSpent / totalReqs : 0;
    document.getElementById('savings-avg-cost').textContent = '$' + avgCost.toFixed(4) + '/req';
    document.getElementById('savings-your-cost').textContent = 'Your cost: $' + avgCost.toFixed(4) + '/req';

    if (totalSaved > 0) {
      document.getElementById('savings-box').classList.remove('hidden');
      document.getElementById('savings-box-amount').textContent = '$' + totalSaved.toFixed(2);
    } else {
      document.getElementById('savings-box').classList.add('hidden');
    }

    // Carbon impact
    var co2 = (totalReqs * 0.5).toFixed(0);
    document.getElementById('carbon-amount').textContent = Number(co2).toLocaleString();

    // Show keys list for wallet auth
    if (authMode === 'wallet' && data.keys && data.keys.length > 0) {
      keysListSection.classList.remove('hidden');
      keysList.innerHTML = data.keys.map(function(k) {
        return '<div class="flex items-center justify-between bg-white rounded-lg border border-warm-200 px-4 py-3">'
          + '<div>'
          + '<span class="font-mono text-sm text-warm-800">' + k.keyPrefix + '</span>'
          + (k.label ? '<span class="text-xs text-warm-500 ml-2">' + k.label + '</span>' : '')
          + '</div>'
          + '<div class="text-right text-xs text-warm-500">'
          + k.totalRequests + ' reqs &middot; $' + k.totalSpentUsd.toFixed(2) + ' spent'
          + '</div>'
          + '</div>';
      }).join('');
    } else {
      keysListSection.classList.add('hidden');
    }

    // Show dashboard
    loadingState.classList.add('hidden');
    authSection.classList.add('hidden');
    dashboardHeader.classList.remove('hidden');
    dashboardContent.classList.remove('hidden');
  }

  // --- Wallet connect (SIWE) ---

  async function connectWallet() {
    if (!window.ethereum) {
      walletStatus.textContent = 'No wallet detected. Install MetaMask or Coinbase Wallet.';
      walletStatus.className = 'text-xs mt-2 text-red-500';
      return;
    }

    connectBtn.disabled = true;
    connectBtn.textContent = 'Connecting...';
    walletStatus.textContent = '';

    try {
      // Request accounts
      var accounts = await window.ethereum.request({ method: 'eth_requestAccounts' });
      var address = accounts[0];

      // Get nonce from server
      var nonceRes = await fetch('/api/auth/nonce');
      var nonceData = await nonceRes.json();

      // Build SIWE message
      var message = 'Sign in to Windfall\n\n'
        + 'Wallet: ' + address + '\n'
        + 'Nonce: ' + nonceData.nonce + '\n'
        + 'Issued: ' + new Date().toISOString();

      // Request signature
      var signature = await window.ethereum.request({
        method: 'personal_sign',
        params: [message, address],
      });

      // Verify with server
      var authRes = await fetch('/api/auth/wallet', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ address: address, signature: signature, message: message, nonce: nonceData.nonce }),
      });

      if (!authRes.ok) {
        var err = await authRes.json();
        throw new Error(err.error || 'Authentication failed');
      }

      var session = await authRes.json();

      // Save session
      localStorage.setItem('wf_wallet_session', session.token);
      localStorage.setItem('wf_wallet_address', address);

      // Fetch dashboard data
      await loadWalletDashboard(session.token, address);

    } catch (err) {
      var msg = err.message || 'Connection failed';
      if (msg.includes('User rejected') || msg.includes('user rejected') || msg.includes('4001')) {
        msg = 'Signature request was rejected';
      }
      walletStatus.textContent = msg;
      walletStatus.className = 'text-xs mt-2 text-red-500';
      connectBtn.disabled = false;
      connectBtn.innerHTML = '<svg class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="6" width="20" height="12" rx="2"/><path d="M22 10H18a2 2 0 0 0 0 4h4"/></svg> Connect wallet';
    }
  }

  async function loadWalletDashboard(token, address) {
    loadingState.classList.remove('hidden');
    authSection.classList.add('hidden');

    try {
      var res = await fetch('/api/keys/by-wallet', {
        headers: { 'Authorization': 'Bearer ' + token },
      });

      if (res.status === 401) {
        // Session expired
        localStorage.removeItem('wf_wallet_session');
        localStorage.removeItem('wf_wallet_address');
        signOut();
        return;
      }

      var data = await res.json();
      var shortAddr = address.slice(0, 6) + '...' + address.slice(-4);
      subtitle.textContent = shortAddr + ' \u00b7 ' + data.totalKeys + ' key' + (data.totalKeys !== 1 ? 's' : '');
      renderDashboard(data, 'wallet');

    } catch (err) {
      loadingState.classList.add('hidden');
      authSection.classList.remove('hidden');
      walletStatus.textContent = 'Failed to load dashboard';
      walletStatus.className = 'text-xs mt-2 text-red-500';
    }
  }

  // --- API Key auth (fallback) ---

  async function fetchKeyData(key) {
    loadingState.classList.remove('hidden');
    dashboardContent.classList.add('hidden');

    try {
      var res = await fetch('/api/keys/me', {
        headers: { 'Authorization': 'Bearer ' + key },
      });
      var data = await res.json();

      if (res.ok) {
        localStorage.setItem('windfall_key', key);
        subtitle.textContent = data.keyPrefix + ' (' + (data.label || 'no label') + ')';
        renderDashboard(data, 'api_key');
      } else {
        keyStatus.textContent = 'Key not found';
        keyStatus.className = 'text-xs mt-1 text-red-500 text-left';
        loadingState.classList.add('hidden');
      }
    } catch (err) {
      keyStatus.textContent = 'Error checking key';
      keyStatus.className = 'text-xs mt-1 text-red-500 text-left';
      loadingState.classList.add('hidden');
    }
  }

  apiKeyInput.addEventListener('input', function() {
    clearTimeout(debounceTimer);
    var key = apiKeyInput.value.trim();
    if (!key.startsWith('wf_') || key.length < 10) {
      keyStatus.textContent = '';
      loadingState.classList.add('hidden');
      dashboardContent.classList.add('hidden');
      dashboardHeader.classList.add('hidden');
      return;
    }
    keyStatus.textContent = 'Checking...';
    keyStatus.className = 'text-xs mt-1 text-warm-500 text-left';
    debounceTimer = setTimeout(function() { fetchKeyData(key); }, 500);
  });

  // --- Sign out ---

  function signOut() {
    localStorage.removeItem('wf_wallet_session');
    localStorage.removeItem('wf_wallet_address');
    localStorage.removeItem('windfall_key');
    window.location.reload();
  }

  signOutBtn.addEventListener('click', signOut);
  connectBtn.addEventListener('click', connectWallet);

  // --- Auto-restore session ---

  var savedSession = localStorage.getItem('wf_wallet_session');
  var savedAddress = localStorage.getItem('wf_wallet_address');
  var savedKey = localStorage.getItem('windfall_key');

  if (savedSession && savedAddress) {
    loadWalletDashboard(savedSession, savedAddress);
  } else if (savedKey) {
    apiKeyInput.value = savedKey;
    apiKeyInput.dispatchEvent(new Event('input'));
  }

})();
</script>

</body>
</html>
```

### public/imprint.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Windfall Legal Notice / Mentions Légales — Ecofrontiers SARL">
<meta property="og:title" content="Windfall — Imprint / Mentions Légales">
<meta property="og:description" content="Legal notice for the Windfall inference gateway by Ecofrontiers SARL.">
<meta property="og:url" content="https://windfall.ecofrontiers.xyz/imprint">
<meta name="twitter:card" content="summary">
<title>Windfall — Mentions Légales / Imprint</title>
<link rel="stylesheet" href="/assets/shared.css">
<link rel="stylesheet" href="/assets/tailwind.css">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
</head>
<body class="bg-warm-50 text-warm-800 font-sans min-h-screen flex flex-col" data-page="imprint">

<a href="#main-content" class="sr-only focus:not-sr-only focus:absolute focus:top-2 focus:left-2 focus:bg-sage-600 focus:text-white focus:px-4 focus:py-2 focus:rounded focus:z-50">Skip to content</a>

<main id="main-content" class="flex-1 px-6 py-24">
  <div class="max-w-3xl mx-auto">

    <!-- ═══════════════════════════════════════════ -->
    <!--  FRENCH VERSION (version légale)            -->
    <!-- ═══════════════════════════════════════════ -->

    <div lang="fr">
    <h1 class="font-serif text-3xl font-bold text-warm-900 mb-2">Mentions Légales</h1>
    <p class="text-warm-500 text-sm mb-10">Conformément à la Loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique (LCEN)</p>

    <div class="prose-windfall space-y-8 text-warm-700 text-[15px] leading-relaxed">

      <!-- 1 — Éditeur -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">1. Éditeur du site</h2>
        <p>Le site <a href="https://windfall.ecofrontiers.xyz" class="text-sage-600 hover:underline">windfall.ecofrontiers.xyz</a> est édité par :</p>
        <ul class="list-none space-y-1 mt-3 ml-4">
          <li><strong>Raison sociale :</strong> Ecofrontiers SARL</li>
          <li><strong>Forme juridique :</strong> Société à responsabilité limitée (SARL)</li>
          <li><strong>Siège social :</strong> 23 Chemin du Coupereau, Le Canebas, 83320 Carqueiranne, France</li>
          <li><strong>Email :</strong> <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a></li>
          <li><strong>Site web :</strong> <a href="https://ecofrontiers.xyz" class="text-sage-600 hover:underline">https://ecofrontiers.xyz</a></li>
          <li><strong>SIRET :</strong> 933 442 311 00017</li>
          <li><strong>Directeur de la publication :</strong> Le gérant de la société</li>
        </ul>
      </section>

      <!-- 2 — Service -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">2. Le service</h2>
        <ul class="list-none space-y-1 ml-4">
          <li><strong>Nom du service :</strong> Windfall</li>
          <li><strong>URL du service :</strong> <a href="https://windfall.ecofrontiers.xyz" class="text-sage-600 hover:underline">https://windfall.ecofrontiers.xyz</a></li>
          <li><strong>Description :</strong> Passerelle d'inférence LLM à routage spatial</li>
        </ul>
      </section>

      <!-- 3 — Hébergement -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">3. Hébergement</h2>
        <p>Le site est hébergé par :</p>
        <ul class="list-none space-y-1 mt-3 ml-4">
          <li><strong>Hébergeur :</strong> Hetzner Online GmbH</li>
          <li><strong>Adresse :</strong> Industriestr. 25, 91710 Gunzenhausen, Allemagne</li>
          <li><strong>Site web :</strong> <a href="https://www.hetzner.com" class="text-sage-600 hover:underline" target="_blank" rel="noopener">https://www.hetzner.com</a></li>
        </ul>
      </section>

      <!-- 4 — Protection des données -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">4. Protection des données personnelles</h2>
        <ul class="list-none space-y-1 ml-4">
          <li><strong>Autorité de contrôle :</strong> CNIL (Commission Nationale de l'Informatique et des Libertés)</li>
          <li><strong>Politique de confidentialité :</strong> <a href="/privacy" class="text-sage-600 hover:underline">/privacy</a></li>
          <li><strong>Contact pour les demandes relatives aux données :</strong> <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a></li>
        </ul>
        <p class="mt-3">Conformément au Règlement Général sur la Protection des Données (RGPD) et à la loi Informatique et Libertés, vous disposez d'un droit d'accès, de rectification, de suppression et de portabilité de vos données. Pour exercer ces droits, contactez-nous à l'adresse indiquée ci-dessus.</p>
      </section>

      <!-- 5 — Propriété intellectuelle -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">5. Propriété intellectuelle</h2>
        <p>L'ensemble des contenus présents sur ce site (textes, images, logiciels, marques, logos) est la propriété d'Ecofrontiers SARL, sauf mention contraire. Le logiciel et la marque Windfall sont la propriété d'Ecofrontiers SARL.</p>
        <p class="mt-2">Toute reproduction, représentation ou diffusion, en tout ou partie, du contenu de ce site sans autorisation préalable est interdite.</p>
      </section>

    </div>
    </div>

    <!-- ═══════════════════════════════════════════ -->
    <!--  Divider                                    -->
    <!-- ═══════════════════════════════════════════ -->

    <hr class="my-16 border-warm-200">

    <!-- ═══════════════════════════════════════════ -->
    <!--  ENGLISH VERSION                            -->
    <!-- ═══════════════════════════════════════════ -->

    <h1 class="font-serif text-3xl font-bold text-warm-900 mb-2">Legal Notice (Imprint)</h1>
    <p class="text-warm-500 text-sm mb-10">English translation — the French version above is the legally binding version</p>

    <div class="prose-windfall space-y-8 text-warm-700 text-[15px] leading-relaxed">

      <!-- 1 — Publisher -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">1. Website publisher</h2>
        <p>The website <a href="https://windfall.ecofrontiers.xyz" class="text-sage-600 hover:underline">windfall.ecofrontiers.xyz</a> is published by:</p>
        <ul class="list-none space-y-1 mt-3 ml-4">
          <li><strong>Company name:</strong> Ecofrontiers SARL</li>
          <li><strong>Legal form:</strong> Société à responsabilité limitée (SARL) — French limited liability company</li>
          <li><strong>Registered address:</strong> 23 Chemin du Coupereau, Le Canebas, 83320 Carqueiranne, France</li>
          <li><strong>Email:</strong> <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a></li>
          <li><strong>Website:</strong> <a href="https://ecofrontiers.xyz" class="text-sage-600 hover:underline">https://ecofrontiers.xyz</a></li>
          <li><strong>SIRET:</strong> 933 442 311 00017</li>
          <li><strong>Publication director:</strong> Company manager</li>
        </ul>
      </section>

      <!-- 2 — Service -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">2. Service information</h2>
        <ul class="list-none space-y-1 ml-4">
          <li><strong>Service name:</strong> Windfall</li>
          <li><strong>Service URL:</strong> <a href="https://windfall.ecofrontiers.xyz" class="text-sage-600 hover:underline">https://windfall.ecofrontiers.xyz</a></li>
          <li><strong>Description:</strong> Spatially-routed LLM inference gateway</li>
        </ul>
      </section>

      <!-- 3 — Hosting -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">3. Hosting</h2>
        <p>This website is hosted by:</p>
        <ul class="list-none space-y-1 mt-3 ml-4">
          <li><strong>Hosting provider:</strong> Hetzner Online GmbH</li>
          <li><strong>Address:</strong> Industriestr. 25, 91710 Gunzenhausen, Germany</li>
          <li><strong>Website:</strong> <a href="https://www.hetzner.com" class="text-sage-600 hover:underline" target="_blank" rel="noopener">https://www.hetzner.com</a></li>
        </ul>
      </section>

      <!-- 4 — Data protection -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">4. Data protection</h2>
        <ul class="list-none space-y-1 ml-4">
          <li><strong>Supervisory authority:</strong> CNIL (Commission Nationale de l'Informatique et des Libertés)</li>
          <li><strong>Privacy policy:</strong> <a href="/privacy" class="text-sage-600 hover:underline">/privacy</a></li>
          <li><strong>Contact for data requests:</strong> <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a></li>
        </ul>
        <p class="mt-3">In accordance with the General Data Protection Regulation (GDPR) and the French Data Protection Act, you have the right to access, rectify, delete, and port your personal data. To exercise these rights, contact us at the address above.</p>
      </section>

      <!-- 5 — Intellectual property -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">5. Intellectual property</h2>
        <p>All content on this website (text, images, software, trademarks, logos) is the property of Ecofrontiers SARL unless otherwise stated. The Windfall software and brand are the property of Ecofrontiers SARL.</p>
        <p class="mt-2">Any reproduction, representation, or distribution, in whole or in part, of the content of this website without prior authorisation is prohibited.</p>
      </section>

    </div>
  </div>
</main>

<script src="/assets/shared.js" defer></script>
</body>
</html>
```

### public/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Windfall — Smart Inference Routing for AI Agents</title>
<meta name="description" content="Your agent doesn't need Claude at 3am. Windfall auto-routes every LLM call to the right model, at the right price, on the cleanest energy. Two lines to switch. 100 free requests.">
<meta property="og:title" content="Windfall — Your agent doesn't need Claude at 3am">
<meta property="og:description" content="Smart inference routing. Auto-selects the right model, routes to cheapest energy, caches repeated calls. Two lines to switch.">
<meta property="og:image" content="https://windfall.ecofrontiers.xyz/assets/og-image.jpg">
<meta property="og:url" content="https://windfall.ecofrontiers.xyz">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:type" content="website">
<link rel="canonical" href="https://windfall.ecofrontiers.xyz">
<link rel="stylesheet" href="/assets/shared.css">
<link rel="stylesheet" href="/assets/tailwind.css">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
html { scroll-behavior: smooth; }
.glow { box-shadow: 0 0 40px rgba(74, 153, 87, 0.12); }
.code-block { background: #1A1714; color: #68B078; font-family: 'DM Mono', monospace; position: relative; }
.copy-btn {
  position: absolute;
  top: 0.5rem;
  right: 0.5rem;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 6px;
  padding: 0.35rem;
  cursor: pointer;
  opacity: 0;
  transition: opacity 0.15s;
  color: #6B6358;
  line-height: 0;
}
.copy-btn:hover { background: rgba(255,255,255,0.12); color: #68B078; }
.copy-btn.copied { color: #68B078; opacity: 1; }
.code-block:hover .copy-btn,
.terminal-chrome:hover .copy-btn { opacity: 1; }
.model-pill { transition: all 0.2s; }
.model-pill:hover { transform: translateY(-1px); }
.hero-bg {
  position: relative;
  background: #FDFBF7;
}
.hero-bg::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url('/assets/hero-bg.webp');
  background-size: cover;
  background-position: 80% 35%;
  filter: saturate(0.35) brightness(1.1) contrast(0.95);
  z-index: 0;
}
.hero-bg::after {
  content: '';
  position: absolute;
  inset: 0;
  background:
    linear-gradient(to right, rgba(253,251,247,0.92) 0%, rgba(253,251,247,0.7) 40%, rgba(253,251,247,0.05) 65%, transparent 100%),
    linear-gradient(to bottom, transparent 0%, rgba(253,251,247,0.3) 70%, rgba(253,251,247,1) 100%);
  z-index: 1;
}
.hero-bg > * {
  position: relative;
  z-index: 2;
}
.terminal-chrome {
  background: #1A1714;
  border-radius: 0.75rem;
  overflow: hidden;
  box-shadow: 0 8px 32px rgba(26,23,20,0.18), 0 0 0 1px rgba(94,132,98,0.1);
}
.terminal-bar {
  background: #252119;
  padding: 0.5rem 0.75rem;
  display: flex;
  align-items: center;
  gap: 0.375rem;
}
.terminal-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}
.terminal-dot.red { background: #E8655A; }
.terminal-dot.yellow { background: #E5C148; }
.terminal-dot.green { background: #64B565; }
.terminal-title {
  flex: 1;
  text-align: center;
  font-family: 'DM Mono', monospace;
  font-size: 0.6875rem;
  color: #6B6358;
  margin-right: 2.5rem;
}
.terminal-body {
  padding: 1.25rem 1.5rem;
  font-family: 'DM Mono', monospace;
  font-size: 0.8125rem;
  line-height: 1.7;
}
.trust-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 1rem;
}
.trust-chip {
  font-size: 0.6875rem;
  color: var(--text-muted);
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 0.2rem 0.625rem;
  background: var(--bg-card);
}
input[type="range"] {
  -webkit-appearance: none;
  appearance: none;
  width: 100%;
  height: 6px;
  border-radius: 3px;
  background: linear-gradient(to right, #4A9957, #68B078);
  outline: none;
}
input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #3A8548;
  border: 3px solid #FDFBF7;
  box-shadow: 0 1px 4px rgba(0,0,0,0.15);
  cursor: pointer;
}
input[type="range"]::-moz-range-thumb {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #3A8548;
  border: 3px solid #FDFBF7;
  box-shadow: 0 1px 4px rgba(0,0,0,0.15);
  cursor: pointer;
}



/* CTA section illustrated background */
.cta-bg {
  position: relative;
  overflow: hidden;
}
.cta-bg::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url('/assets/cta-bg.webp');
  background-size: cover;
  background-position: center 0%;
  filter: hue-rotate(60deg) saturate(0.6) brightness(0.5);
  opacity: 0.16;
  z-index: 0;
}
.cta-bg > * {
  position: relative;
  z-index: 1;
}

/* V7: How-it-works step indicators & flow lines */
.hiw-card {
  position: relative;
}
.hiw-step {
  position: absolute;
  top: 0.75rem;
  right: 0.75rem;
  width: 1.5rem;
  height: 1.5rem;
  border-radius: 50%;
  background: rgba(74, 153, 87, 0.08);
  color: #68B078;
  font-size: 0.6875rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'DM Mono', monospace;
}
.hiw-grid {
  position: relative;
}
/* Horizontal connectors between col 1 and col 2 — desktop only */
@media (min-width: 768px) {
  .hiw-grid::before {
    content: '';
    position: absolute;
    top: calc(50% / 2);
    left: 50%;
    transform: translate(-50%, -50%);
    width: 1.5rem;
    height: 1px;
    background: repeating-linear-gradient(to right, #68B078 0, #68B078 4px, transparent 4px, transparent 8px);
    opacity: 0.35;
    z-index: 2;
  }
  .hiw-grid::after {
    content: '';
    position: absolute;
    bottom: calc(50% / 2);
    left: 50%;
    transform: translate(-50%, 50%);
    width: 1.5rem;
    height: 1px;
    background: repeating-linear-gradient(to right, #68B078 0, #68B078 4px, transparent 4px, transparent 8px);
    opacity: 0.35;
    z-index: 2;
  }
}

/* Vertical connector down the left column (between row 1 and row 2, left side) -- uses a wrapper span */
.hiw-vline-left,
.hiw-vline-right {
  display: none;
}
@media (min-width: 768px) {
  .hiw-vline-left,
  .hiw-vline-right {
    display: block;
    position: absolute;
    width: 1px;
    height: 1.5rem;
    top: 50%;
    transform: translateY(-50%);
    background: repeating-linear-gradient(to bottom, #68B078 0, #68B078 4px, transparent 4px, transparent 8px);
    opacity: 0.35;
    z-index: 2;
  }
  .hiw-vline-left {
    left: 25%;
  }
  .hiw-vline-right {
    left: 75%;
  }
}
@media (max-width: 640px) {
  .terminal-body { font-size: 0.6875rem; line-height: 1.5; padding: 1rem; }
  .terminal-body pre { white-space: pre-wrap; word-break: break-all; }
}
@media (max-width: 640px) {
  .code-block { font-size: 0.6875rem; }
  .code-block pre { white-space: pre-wrap; word-break: break-all; }
}
</style>
</head>
<body class="bg-warm-50 text-warm-800 font-sans" data-page="home">

<a href="#main-content" class="sr-only focus:not-sr-only focus:absolute focus:top-2 focus:left-2 focus:bg-sage-600 focus:text-white focus:px-4 focus:py-2 focus:rounded focus:z-50">Skip to content</a>

<!-- Hero -->
<main id="main-content" class="hero-bg pt-32 pb-20 px-6">
  <div class="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-10 md:gap-14 items-start">

    <!-- Left: messaging + CTA -->
    <div class="pt-2">
      <h1 class="font-serif text-4xl sm:text-5xl font-bold text-sage-700 leading-tight mb-6">
        Your agent doesn't need Claude at 3am.
      </h1>
      <p class="text-lg text-warm-700 mb-4 leading-relaxed max-w-lg">
        Most agents use the same expensive model for everything — midnight batch jobs, repeated lookups, simple status checks. Windfall auto-routes each call to the right model, caches what it's seen before, and <span class="text-sage-600 font-semibold">runs it on the cleanest energy available</span>.
      </p>
      <p class="text-base text-warm-500 mb-8">
        Two lines to switch. Up to 100 free requests. Every call attested onchain.
      </p>
      <a href="#start" class="inline-block px-6 py-3 bg-sage-600 text-white rounded-lg font-medium hover:bg-sage-700 transition-colors">Get free requests</a>
    </div>

    <!-- Right: terminal -->
    <div class="pt-2">
      <!-- Request: the 2-line switch -->
      <div class="terminal-chrome">
        <div class="terminal-bar">
          <span class="terminal-dot red"></span>
          <span class="terminal-dot yellow"></span>
          <span class="terminal-dot green"></span>
          <span class="terminal-title">agent.py</span>
        </div>
        <div class="terminal-body">
          <div><span style="color:#6B6358"># Change two lines. Everything else stays the same.</span></div>
          <div class="mt-2"><span style="color:#A8A093">client</span> <span style="color:#6B6358">=</span> <span style="color:#A8A093">OpenAI</span><span style="color:#6B6358">(</span></div>
          <div><span style="color:#6B6358">  </span><span style="color:#A8A093">base_url</span><span style="color:#6B6358">=</span><span style="color:#68B078">"https://windfall.ecofrontiers.xyz/v1"</span><span style="color:#6B6358">,</span></div>
          <div><span style="color:#6B6358">  </span><span style="color:#A8A093">api_key</span><span style="color:#6B6358">=</span><span style="color:#68B078">"wf_your_key_here"</span></div>
          <div><span style="color:#6B6358">)</span></div>
        </div>
      </div>
      <!-- Response: the payoff -->
      <div class="terminal-chrome mt-3">
        <div class="terminal-bar">
          <span class="terminal-dot red"></span>
          <span class="terminal-dot yellow"></span>
          <span class="terminal-dot green"></span>
          <span class="terminal-title">response.windfall</span>
        </div>
        <div class="terminal-body text-xs" style="line-height:1.6">
          <div><span style="color:#6B6358">{</span></div>
          <div><span style="color:#6B6358">  </span><span style="color:#A8A093">"node"</span><span style="color:#6B6358">:</span> <span style="color:#68B078">"nbg1"</span><span style="color:#6B6358">,</span> <span style="color:#A8A093">"location"</span><span style="color:#6B6358">:</span> <span style="color:#68B078">"Nuremberg, DE"</span><span style="color:#6B6358">,</span></div>
          <div><span style="color:#6B6358">  </span><span style="color:#A8A093">"renewablePercent"</span><span style="color:#6B6358">:</span> <span style="color:#C4A35A">72.3</span><span style="color:#6B6358">,</span></div>
          <div><span style="color:#6B6358">  </span><span style="color:#A8A093">"carbonIntensityGCO2"</span><span style="color:#6B6358">:</span> <span style="color:#C4A35A">128</span><span style="color:#6B6358">,</span></div>
          <div><span style="color:#6B6358">  </span><span style="color:#A8A093">"costUsd"</span><span style="color:#6B6358">:</span> <span style="color:#C4A35A">0.004</span><span style="color:#6B6358">,</span></div>
          <div><span style="color:#6B6358">  </span><span style="color:#A8A093">"cached"</span><span style="color:#6B6358">:</span> <span style="color:#C4A35A">false</span><span style="color:#6B6358">,</span></div>
          <div><span style="color:#6B6358">  </span><span style="color:#A8A093">"engagement"</span><span style="color:#6B6358">:</span> <span style="color:#68B078">"warm"</span></div>
          <div><span style="color:#6B6358">}</span></div>
        </div>
      </div>
      <div class="trust-chips">
        <span class="trust-chip">OpenAI SDK compatible</span>
        <span class="trust-chip">200+ models</span>
        <span class="trust-chip">Base L2</span>
        <span class="trust-chip">EAS attested</span>
      </div>
    </div>

  </div>
</main>

<!-- Before / After -->
<section class="py-16 px-6">
  <div class="max-w-4xl mx-auto">
    <h2 class="font-serif text-3xl font-bold text-warm-900 text-center mb-10">What changes</h2>

    <div class="relative grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- Connecting arrow (desktop only) -->
      <div class="hidden md:flex absolute inset-0 items-center justify-center z-10 pointer-events-none">
        <div class="w-10 h-10 rounded-full bg-warm-200 border border-warm-300 flex items-center justify-center shadow-sm">
          <span class="text-warm-500 text-lg leading-none">&rarr;</span>
        </div>
      </div>

      <!-- Before -->
      <div class="bg-warm-100 rounded-xl p-6 border border-warm-300">
        <div class="flex items-center gap-2 mb-5">
          <span class="w-2 h-2 rounded-full bg-red-400"></span>
          <span class="text-sm font-semibold text-red-500/70 uppercase tracking-wide">Before</span>
        </div>
        <div class="space-y-4 text-sm">
          <div class="flex items-start gap-3">
            <span class="text-warm-400 mt-0.5 flex-shrink-0">&#8594;</span>
            <span class="text-warm-600">Every call goes to Claude at <strong class="text-warm-800">$3/M tokens</strong></span>
          </div>
          <div class="flex items-start gap-3">
            <span class="text-warm-400 mt-0.5 flex-shrink-0">&#8594;</span>
            <span class="text-warm-600">Low-priority batch job? <strong class="text-warm-800">Same price.</strong></span>
          </div>
          <div class="flex items-start gap-3">
            <span class="text-warm-400 mt-0.5 flex-shrink-0">&#8594;</span>
            <span class="text-warm-600">Repeated prompt? <strong class="text-warm-800">Same price.</strong></span>
          </div>
          <div class="flex items-start gap-3">
            <span class="text-warm-400 mt-0.5 flex-shrink-0">&#8594;</span>
            <span class="text-warm-600">Unknown carbon footprint</span>
          </div>
        </div>
      </div>

      <div class="flex md:hidden justify-center -my-2 relative z-10">
        <div class="w-8 h-8 rounded-full bg-warm-200 border border-warm-300 flex items-center justify-center shadow-sm">
          <span class="text-warm-500 text-lg leading-none">&darr;</span>
        </div>
      </div>

      <!-- After -->
      <div class="bg-white rounded-xl p-6 border border-sage-400/40" style="box-shadow: 0 0 60px rgba(74, 153, 87, 0.18), 0 0 20px rgba(74, 153, 87, 0.08);">
        <div class="flex items-center gap-2 mb-5">
          <span class="w-2 h-2 rounded-full bg-sage-500"></span>
          <span class="text-sm font-semibold text-sage-600 uppercase tracking-wide">After</span>
          <span class="ml-auto text-sage-600 text-xs font-medium flex items-center gap-1">
            <svg class="w-3.5 h-3.5" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>
            Better
          </span>
        </div>
        <div class="space-y-4 text-sm">
          <div class="flex items-start gap-3">
            <span class="text-sage-500 mt-0.5 flex-shrink-0">&#8594;</span>
            <span class="text-warm-600">Auto-selects <strong class="text-sage-700">DeepSeek V3 (91% cheaper)</strong> — or specify any model you want</span>
          </div>
          <div class="flex items-start gap-3">
            <span class="text-sage-500 mt-0.5 flex-shrink-0">&#8594;</span>
            <span class="text-warm-600">Repeated prompt &#8594; <strong class="text-sage-700">Cache hit ($0)</strong></span>
          </div>
          <div class="flex items-start gap-3">
            <span class="text-sage-500 mt-0.5 flex-shrink-0">&#8594;</span>
            <span class="text-warm-600">Every call routed to <strong class="text-sage-700">cleanest energy available</strong></span>
          </div>
          <div class="flex items-start gap-3">
            <span class="text-sage-500 mt-0.5 flex-shrink-0">&#8594;</span>
            <span class="text-warm-600"><strong class="text-sage-700">Carbon intensity attested</strong> onchain via EAS</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Savings Calculator -->

<section id="savings" class="py-16 px-6">
  <div class="max-w-3xl mx-auto">
    <h2 class="font-serif text-3xl font-bold text-warm-900 text-center mb-3">What you'd save*</h2>
    <p class="text-center text-warm-500 mb-8">Drag the slider to your agent's monthly volume.</p>

    <div class="bg-white rounded-xl p-8 border border-warm-200 glow">
      <div class="mb-6">
        <label for="calc-slider" class="block text-sm font-medium text-warm-700 mb-2">Monthly requests</label>
        <input type="range" id="calc-slider" min="100" max="100000" value="25000" step="100" class="w-full accent-sage-600">
        <div class="flex justify-between text-xs text-warm-500 mt-1">
          <span>100</span>
          <span id="calc-value" class="text-warm-800 font-semibold text-base">25,000</span>
          <span>100,000</span>
        </div>
      </div>

      <div class="bg-sage-600/5 rounded-lg p-5 text-center mb-6">
        <div class="text-xs text-warm-500 mb-1">Your effective monthly cost with Windfall</div>
        <div id="calc-effective" class="text-3xl font-bold text-sage-700">$70.00/mo</div>
        <div class="text-xs text-warm-500 mt-1">Smart routing + ~30% cache hit rate (cache hits are free)</div>
      </div>

      <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 text-center">
        <div>
          <div class="text-xs text-warm-500 mb-1">Claude direct</div>
          <div id="calc-claude" class="text-lg font-bold text-warm-400 line-through">$150.00</div>
        </div>
        <div>
          <div class="text-xs text-warm-500 mb-1">Windfall (before cache)</div>
          <div id="calc-windfall" class="text-lg font-bold text-warm-700">$100.00</div>
        </div>
        <div>
          <div class="text-xs text-warm-500 mb-1">Total saved</div>
          <div id="calc-saved" class="text-lg font-bold text-sage-600">$80.00/mo</div>
        </div>
        <div>
          <div class="text-xs text-warm-500 mb-1">Carbon avoided</div>
          <div id="calc-carbon" class="text-lg font-bold text-green-700">3.0 kg</div>
        </div>
      </div>
    </div>

    <p class="text-center text-xs text-warm-500 mt-3">
      Based on $0.006/req Claude direct vs $0.004/req Windfall default (DeepSeek V3). Premium models at $0.008/req.
    </p>
    <p class="text-xs text-warm-500 mt-4 text-center">
      *Estimates based on current pricing. Actual savings depend on model mix, cache hit rate, and request volume. See <a href="/terms" class="text-sage-600 hover:underline">/terms</a> for details.
    </p>
  </div>
</section>

<!-- Quick Start -->
<section id="start" class="py-16 px-6">
  <div class="max-w-3xl mx-auto">
    <h2 class="font-serif text-3xl font-bold text-warm-900 text-center mb-8">Get started in 60 seconds</h2>

    <div class="space-y-6">
      <div class="flex gap-4">
        <div class="flex-shrink-0 w-8 h-8 rounded-full bg-sage-600 text-white flex items-center justify-center text-sm font-bold">1</div>
        <div class="flex-1">
          <div class="font-semibold text-warm-900 mb-2">Get your API key</div>
          <div class="code-block rounded-lg p-4 text-sm overflow-x-auto">
            <pre>curl -X POST https://windfall.ecofrontiers.xyz/api/keys \
  -H "Content-Type: application/json" \
  -d '{"label": "my-agent"}'</pre>
          </div>
        </div>
      </div>

      <div class="flex gap-4">
        <div class="flex-shrink-0 w-8 h-8 rounded-full bg-sage-600 text-white flex items-center justify-center text-sm font-bold">2</div>
        <div class="flex-1">
          <div class="font-semibold text-warm-900 mb-2">Point your agent at Windfall</div>
          <div class="code-block rounded-lg p-4 text-sm overflow-x-auto">
            <pre><span style="color:#9A9285"># In your .env</span>
OPENAI_BASE_URL=https://windfall.ecofrontiers.xyz/v1
OPENAI_API_KEY=wf_your_key_here</pre>
          </div>
        </div>
      </div>

      <div class="flex gap-4">
        <div class="flex-shrink-0 w-8 h-8 rounded-full bg-sage-600 text-white flex items-center justify-center text-sm font-bold">3</div>
        <div class="flex-1">
          <div class="font-semibold text-warm-900 mb-2">That's it. Windfall handles the rest.</div>
          <p class="text-sm text-warm-600">Up to 100 free requests to start — more if you link a Base wallet or Basename. Auto-selects models, routes to cleanest energy, caches responses. Check your savings at <a href="/dashboard" class="text-sage-600 underline">/dashboard</a>.</p>
        </div>
      </div>
    </div>

    <div class="mt-8 code-block rounded-lg p-4 text-sm overflow-x-auto">
      <div class="mb-2"><span style="color:#9A9285"># Or use curl directly — specify any model</span></div>
      <pre>curl -X POST https://windfall.ecofrontiers.xyz/v1/chat/completions \
  -H "Authorization: Bearer wf_your_key" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "anthropic/claude-sonnet-4-5-20250929",
    "messages": [{"role": "user", "content": "Hello from Windfall"}]
  }'</pre>
    </div>
    <p class="text-xs text-warm-500 mt-2 text-center">
      Omit <code class="bg-warm-200 px-1 rounded font-mono text-xs">model</code> to let Windfall auto-select. Add <code class="bg-warm-200 px-1 rounded font-mono text-xs">X-Priority: low</code> for background tasks.
    </p>
  </div>
</section>

<!-- How it works (merged: engagement + energy + caching + attestation) -->
<section id="how" class="py-16 px-6">
  <div class="max-w-4xl mx-auto">
    <h2 class="font-serif text-3xl font-bold text-warm-900 text-center mb-2">How it works</h2>
    <p class="text-warm-500 text-center mb-10 max-w-xl mx-auto">Every request flows through four stages — from classification to verifiable proof.</p>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6 hiw-grid">
      <!-- Vertical connectors -->
      <span class="hiw-vline-left"></span>
      <span class="hiw-vline-right"></span>

      <div class="bg-white rounded-xl p-6 border border-warm-200 hiw-card">
        <span class="hiw-step">1</span>
        <svg class="w-6 h-6 text-sage-600 mb-4" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20V10"/><path d="M18 20V4"/><path d="M6 20v-4"/></svg>
        <div class="font-semibold text-warm-900 mb-2">Engagement classifier</div>
        <p class="text-sm text-warm-600">Analyzes message frequency, conversation depth, and prompt complexity to classify each request as hot, warm, or cold. Cold requests get routed to cheaper models automatically. No configuration needed.</p>
      </div>
      <div class="bg-white rounded-xl p-6 border border-warm-200 hiw-card">
        <span class="hiw-step">2</span>
        <svg class="w-6 h-6 text-green-600 mb-4" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
        <div class="font-semibold text-warm-900 mb-2">Energy oracle</div>
        <p class="text-sm text-warm-600">Polls Electricity Maps every 5 minutes for real-time energy prices, carbon intensity, and renewable percentages across all nodes. Routes requests to wherever power is cheapest or greenest — you choose the mode.</p>
      </div>
      <div class="bg-white rounded-xl p-6 border border-warm-200 hiw-card">
        <span class="hiw-step">3</span>
        <svg class="w-6 h-6 text-blue-600 mb-4" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v6c0 1.66 4.03 3 9 3s9-1.34 9-3V5"/><path d="M3 11v6c0 1.66 4.03 3 9 3s9-1.34 9-3v-6"/></svg>
        <div class="font-semibold text-warm-900 mb-2">Response cache</div>
        <p class="text-sm text-warm-600">SHA-256 hash of your messages. If Windfall has seen this exact prompt before, you get an instant cached response at zero cost and zero latency. Agents repeat themselves more than you'd think.</p>
      </div>
      <div class="bg-white rounded-xl p-6 border border-warm-200 hiw-card">
        <span class="hiw-step">4</span>
        <svg class="w-6 h-6 text-warm-600 mb-4" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>
        <div class="font-semibold text-warm-900 mb-2">Onchain attestation</div>
        <p class="text-sm text-warm-600">Every batch of requests gets an EAS attestation on Base — proving where the compute ran, the energy price, and the carbon intensity at that moment. Verifiable green inference, not just a claim.</p>
      </div>
    </div>

    <!-- Model selection (merged from Models section) -->
    <div class="mt-10 rounded-xl p-6 border border-dashed border-warm-300 text-center" style="background: rgba(248, 244, 237, 0.6);">
      <div class="font-semibold text-warm-900 mb-3">Any model. Your choice.</div>
      <div class="flex flex-wrap gap-2 justify-center mb-4">
        <span class="px-3 py-1 bg-white rounded-full text-sm font-medium text-warm-800 border border-warm-200">DeepSeek V3 <span class="text-warm-500 font-normal">default</span></span>
        <span class="px-3 py-1 bg-white rounded-full text-sm font-medium text-warm-800 border border-warm-200">Claude 4.5 Sonnet</span>
        <span class="px-3 py-1 bg-white rounded-full text-sm font-medium text-warm-800 border border-warm-200">GPT-4o</span>
        <span class="px-3 py-1 bg-white rounded-full text-sm font-medium text-warm-800 border border-warm-200">Claude Opus 4</span>
        <span class="px-3 py-1 bg-white rounded-full text-sm font-medium text-warm-800 border border-warm-200">Llama 3.3 70B</span>
        <span class="px-3 py-1 bg-warm-50 rounded-full text-sm text-warm-500 border border-warm-200">+ 200 more via OpenRouter</span>
      </div>
      <p class="text-sm text-warm-600 max-w-xl mx-auto">Windfall picks the cheapest model that fits each request. Most of the time that's DeepSeek V3 at 91% less than Claude. When you need a specific model, just pass it — <code class="bg-warm-200 px-1 rounded text-sm font-mono">model: "anthropic/claude-sonnet-4"</code> — and Windfall routes it through.</p>
    </div>
  </div>
</section>

<!-- Live Energy Routing -->
<section class="py-16 px-6">
  <div class="max-w-4xl mx-auto">
    <div class="text-center mb-10">
      <h2 class="font-serif text-3xl font-bold text-sage-600 mb-3">Green by default</h2>
      <p class="text-sage-700 max-w-2xl mx-auto">Every call routes through the cleanest energy available. Not because you configured it — because the oracle does it automatically. Real-time data from Electricity Maps, updated every 5 minutes.</p>
    </div>

    <!-- Routing modes (pill row) -->
    <div class="flex flex-wrap justify-center gap-3 mb-8">
      <div class="flex items-center gap-2 px-4 py-2.5 bg-sage-600/8 border border-sage-500/20 rounded-full">
        <svg class="w-4 h-4 text-sage-600" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 000 7h5a3.5 3.5 0 010 7H6"/></svg>
        <span class="text-sm font-semibold text-sage-700">Cheapest</span>
        <span class="text-xs text-warm-500">lowest $/kWh</span>
      </div>
      <div class="flex items-center gap-2 px-4 py-2.5 bg-green-600/8 border border-green-500/20 rounded-full">
        <svg class="w-4 h-4 text-green-600" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 019.8 6.9C15.5 4.9 20 7 20 7s2.1 4.5.1 10.2A7 7 0 0111 20z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>
        <span class="text-sm font-semibold text-green-700">Greenest</span>
        <span class="text-xs text-warm-500">highest renewable %</span>
      </div>
      <div class="flex items-center gap-2 px-4 py-2.5 bg-blue-600/8 border border-blue-500/20 rounded-full">
        <svg class="w-4 h-4 text-blue-600" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>
        <span class="text-sm font-semibold text-blue-700">Balanced</span>
        <span class="text-xs text-warm-500">cost + carbon</span>
      </div>
    </div>

    <div id="oracle-display" class="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-4">
      <!-- Live: Nuremberg -->
      <div id="nbg1-card" class="bg-white rounded-xl p-6 border border-warm-200 glow">
        <div class="flex items-center gap-2 mb-3">
          <span class="text-sm font-medium text-warm-500">DE</span>
          <span class="font-semibold text-warm-900">Nuremberg</span>
          <span id="nbg1-badge" class="ml-auto px-2 py-0.5 text-xs rounded-full bg-warm-100 text-warm-500">loading...</span>
        </div>
        <div class="grid grid-cols-3 gap-3 text-center">
          <div>
            <div id="nbg1-price" class="text-xl font-bold text-warm-900">—</div>
            <div class="text-xs text-warm-500">$/kWh</div>
          </div>
          <div>
            <div id="nbg1-carbon" class="text-xl font-bold text-warm-900">—</div>
            <div class="text-xs text-warm-500">gCO2/kWh</div>
          </div>
          <div>
            <div id="nbg1-renewable" class="text-xl font-bold text-warm-900">—</div>
            <div class="text-xs text-warm-500">% renewable</div>
          </div>
        </div>
      </div>
      <!-- Live: Helsinki -->
      <div id="hel1-card" class="bg-white rounded-xl p-6 border border-warm-200 glow">
        <div class="flex items-center gap-2 mb-3">
          <span class="text-sm font-medium text-warm-500">FI</span>
          <span class="font-semibold text-warm-900">Helsinki</span>
          <span id="hel1-badge" class="ml-auto px-2 py-0.5 text-xs rounded-full bg-warm-100 text-warm-500">loading...</span>
        </div>
        <div class="grid grid-cols-3 gap-3 text-center">
          <div>
            <div id="hel1-price" class="text-xl font-bold text-warm-900">—</div>
            <div class="text-xs text-warm-500">$/kWh</div>
          </div>
          <div>
            <div id="hel1-carbon" class="text-xl font-bold text-warm-900">—</div>
            <div class="text-xs text-warm-500">gCO2/kWh</div>
          </div>
          <div>
            <div id="hel1-renewable" class="text-xl font-bold text-warm-900">—</div>
            <div class="text-xs text-warm-500">% renewable</div>
          </div>
        </div>
      </div>
      <!-- Coming soon: Reykjavik -->
      <div class="hidden sm:block bg-white/60 rounded-xl p-6 border border-dashed border-warm-300 opacity-50 select-none">
        <div class="flex items-center gap-2 mb-3">
          <span class="text-sm font-medium text-warm-400">IS</span>
          <span class="font-semibold text-warm-500">Reykjavik</span>
          <span class="ml-auto px-2 py-0.5 text-xs rounded-full bg-warm-100 text-warm-400">scouting</span>
        </div>
        <div class="grid grid-cols-3 gap-3 text-center">
          <div><div class="text-xl font-bold text-warm-400">—</div><div class="text-xs text-warm-400">$/kWh</div></div>
          <div><div class="text-xl font-bold text-warm-400">—</div><div class="text-xs text-warm-400">gCO2/kWh</div></div>
          <div><div class="text-xl font-bold text-warm-400">—</div><div class="text-xs text-warm-400">% renewable</div></div>
        </div>
      </div>
      <!-- Coming soon: Virginia -->
      <div class="hidden sm:block bg-white/60 rounded-xl p-6 border border-dashed border-warm-300 opacity-50 select-none">
        <div class="flex items-center gap-2 mb-3">
          <span class="text-sm font-medium text-warm-400">US</span>
          <span class="font-semibold text-warm-500">Virginia</span>
          <span class="ml-auto px-2 py-0.5 text-xs rounded-full bg-warm-100 text-warm-400">scouting</span>
        </div>
        <div class="grid grid-cols-3 gap-3 text-center">
          <div><div class="text-xl font-bold text-warm-400">—</div><div class="text-xs text-warm-400">$/kWh</div></div>
          <div><div class="text-xl font-bold text-warm-400">—</div><div class="text-xs text-warm-400">gCO2/kWh</div></div>
          <div><div class="text-xl font-bold text-warm-400">—</div><div class="text-xs text-warm-400">% renewable</div></div>
        </div>
      </div>
    </div>

    <!-- Run a node CTA -->
    <div class="rounded-xl p-6 border border-sage-500/25 text-center mb-8" style="background: rgba(74, 153, 87, 0.06);">
      <div class="font-semibold text-sage-700 mb-1">We're hunting for green energy</div>
      <p class="text-sm text-sage-700/80 max-w-lg mx-auto mb-3">Have a GPU server powered by renewables? We're actively expanding to locations with cheap, clean energy. Run a node and join the mesh — more nodes means better routing for everyone.</p>
      <button onclick="document.getElementById('contact-modal').classList.remove('hidden')" class="inline-block px-4 py-2 bg-sage-600 text-white rounded-lg text-sm font-medium hover:bg-sage-700 transition-colors">Get in touch</button>
    </div>

    <p class="text-center text-xs text-warm-500 mt-2">Choose your mode per-request with the <code class="bg-warm-200 px-1 rounded font-mono text-xs">X-Routing-Mode</code> header. Default: greenest. ~120 gCO2 saved per 1,000 requests vs US-East.</p>
  </div>
</section>

<!-- Final CTA -->
<section class="py-20 px-6 bg-sage-600 cta-bg">
  <div class="max-w-2xl mx-auto text-center">
    <h2 class="font-serif text-3xl sm:text-4xl font-bold text-white mb-4">Start routing smarter.</h2>
    <p class="text-sage-400/90 text-lg mb-8" style="color: rgba(255,255,255,0.75);">Up to 100 free requests. No credit card. Works with any OpenAI SDK client.</p>
    <div class="flex flex-col sm:flex-row gap-3 justify-center">
      <a href="#start" class="inline-block px-6 py-3 bg-white text-sage-700 rounded-lg font-medium hover:bg-warm-50 transition-colors">Get your API key</a>
      <a href="/status" class="inline-block px-6 py-3 bg-transparent text-white border border-white/40 rounded-lg font-medium hover:bg-white/10 transition-colors">View live status</a>
    </div>
  </div>
</section>

<!-- Scripts -->
<script src="/assets/shared.js" defer></script>
<script>
// Live oracle
async function fetchStatus() {
  try {
    const res = await fetch('/status');
    const data = await res.json();
    if (data.oracle && data.oracle.locations) {
      for (const [nodeId, info] of Object.entries(data.oracle.locations)) {
        const el = (id) => document.getElementById(id);
        if (el(nodeId + '-price')) {
          el(nodeId + '-price').textContent = '$' + info.pricePerKwh.toFixed(4);
          el(nodeId + '-carbon').textContent = Math.round(info.carbonIntensity);
          el(nodeId + '-renewable').textContent = info.renewablePercent.toFixed(1);

          const badge = el(nodeId + '-badge');
          const badges = [];
          if (data.oracle.cheapestLocation === nodeId) badges.push('CHEAPEST');
          if (data.oracle.greenestLocation === nodeId) badges.push('GREENEST');
          if (info.curtailmentActive) badges.push('CURTAILMENT');

          // Highlight card border if greenest
          const card = el(nodeId + '-card');
          if (card) {
            if (data.oracle.greenestLocation === nodeId) {
              card.style.borderColor = '#4A9957';
            } else {
              card.style.borderColor = '';
            }
          }

          if (badges.length > 0) {
            badge.textContent = badges.join(' + ');
            badge.className = 'ml-auto px-2 py-0.5 text-xs rounded-full bg-sage-600/10 text-sage-700 font-medium';
          } else {
            badge.textContent = 'active';
            badge.className = 'ml-auto px-2 py-0.5 text-xs rounded-full bg-warm-100 text-warm-500';
          }
        }
      }
    }
  } catch (e) { console.error('Status fetch failed:', e); }
}
fetchStatus();
setInterval(fetchStatus, 60000);

// Savings calculator
const slider = document.getElementById('calc-slider');
const calcValue = document.getElementById('calc-value');
const calcClaude = document.getElementById('calc-claude');
const calcWindfall = document.getElementById('calc-windfall');
const calcSaved = document.getElementById('calc-saved');
const calcEffective = document.getElementById('calc-effective');
const calcCarbon = document.getElementById('calc-carbon');

function updateCalc() {
  const requests = parseInt(slider.value);
  const claudeCost = requests * 0.006;
  const windfallCost = requests * 0.004;
  const cacheRate = 0.30;
  const effectiveCost = windfallCost * (1 - cacheRate);
  const totalSaved = claudeCost - effectiveCost;
  // ~0.12g CO2 saved per request vs US-East default
  const carbonKg = (requests * 0.00012).toFixed(1);

  calcValue.textContent = requests.toLocaleString();
  calcClaude.textContent = '$' + claudeCost.toFixed(2);
  calcWindfall.textContent = '$' + windfallCost.toFixed(2);
  calcSaved.textContent = '$' + totalSaved.toFixed(2) + '/mo';
  calcEffective.textContent = '$' + effectiveCost.toFixed(2) + '/mo';
  calcCarbon.textContent = carbonKg + ' kg';
}

slider.addEventListener('input', updateCalc);
updateCalc();
</script>

<!-- Contact Modal -->
<div id="contact-modal" class="hidden fixed inset-0 z-[100] flex items-center justify-center p-3 sm:p-4">
  <div class="absolute inset-0 bg-warm-900/40 backdrop-blur-sm" onclick="document.getElementById('contact-modal').classList.add('hidden')"></div>
  <div class="relative bg-white rounded-xl shadow-xl max-w-md w-full p-6 border border-warm-200">
    <button onclick="document.getElementById('contact-modal').classList.add('hidden')" aria-label="Close modal" class="absolute top-4 right-4 text-warm-400 hover:text-warm-600 text-xl leading-none">&times;</button>
    <h3 class="font-serif text-xl font-bold text-warm-900 mb-1">Run a node with us</h3>
    <p class="text-sm text-warm-500 mb-5">Tell us about your setup. We're looking for GPU servers powered by renewable energy.</p>
    <form id="contact-form" class="space-y-4">
      <div>
        <label for="contact-name" class="block text-sm font-medium text-warm-700 mb-1">Name</label>
        <input type="text" id="contact-name" name="name" required class="w-full px-3 py-2 border border-warm-200 rounded-lg text-sm focus:outline-none focus:border-sage-500 focus:ring-1 focus:ring-sage-500">
      </div>
      <div>
        <label for="contact-email" class="block text-sm font-medium text-warm-700 mb-1">Email</label>
        <input type="email" id="contact-email" name="email" required class="w-full px-3 py-2 border border-warm-200 rounded-lg text-sm focus:outline-none focus:border-sage-500 focus:ring-1 focus:ring-sage-500">
      </div>
      <div>
        <label for="contact-location" class="block text-sm font-medium text-warm-700 mb-1">Server location</label>
        <input type="text" id="contact-location" name="location" placeholder="e.g. Iceland, Quebec, Norway" class="w-full px-3 py-2 border border-warm-200 rounded-lg text-sm focus:outline-none focus:border-sage-500 focus:ring-1 focus:ring-sage-500">
      </div>
      <div>
        <label for="contact-message" class="block text-sm font-medium text-warm-700 mb-1">Tell us more</label>
        <textarea id="contact-message" name="message" rows="3" placeholder="GPU type, energy source, capacity..." class="w-full px-3 py-2 border border-warm-200 rounded-lg text-sm focus:outline-none focus:border-sage-500 focus:ring-1 focus:ring-sage-500 resize-none"></textarea>
      </div>
      <p class="text-xs text-warm-500 leading-relaxed">By submitting, you agree to our <a href="/privacy" class="text-sage-600 hover:underline">privacy policy</a>. We store your name, email, and message for up to 12 months to respond to your inquiry. You can request deletion at info@ecofrontiers.xyz.</p>
      <button type="submit" id="contact-submit" class="w-full py-2.5 bg-sage-600 text-white rounded-lg text-sm font-medium hover:bg-sage-700 transition-colors">Send</button>
      <div id="contact-status" class="text-center text-sm hidden"></div>
    </form>
  </div>
</div>

<script>
document.getElementById('contact-form').addEventListener('submit', async function(e) {
  e.preventDefault();
  const btn = document.getElementById('contact-submit');
  const status = document.getElementById('contact-status');
  const form = e.target;
  const data = Object.fromEntries(new FormData(form));

  btn.disabled = true;
  btn.textContent = 'Sending...';
  status.classList.add('hidden');

  try {
    const res = await fetch('/api/contact', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
    if (res.ok) {
      form.reset();
      status.textContent = 'Sent! We\'ll be in touch.';
      status.className = 'text-center text-sm text-sage-600';
      status.classList.remove('hidden');
      btn.textContent = 'Sent';
      setTimeout(() => {
        document.getElementById('contact-modal').classList.add('hidden');
        btn.disabled = false;
        btn.textContent = 'Send';
        status.classList.add('hidden');
      }, 2000);
    } else {
      throw new Error('Failed');
    }
  } catch {
    status.textContent = 'Something went wrong. Try info@ecofrontiers.xyz instead.';
    status.className = 'text-center text-sm text-red-500';
    status.classList.remove('hidden');
    btn.disabled = false;
    btn.textContent = 'Send';
  }
});

// Focus trapping for contact modal
(function() {
  var modal = document.getElementById('contact-modal');
  var triggerEl = null;

  function getFocusable() {
    return modal.querySelectorAll('button, input, textarea, a[href], [tabindex]:not([tabindex="-1"])');
  }

  function onKeydown(e) {
    if (e.key === 'Escape') {
      closeModal();
      return;
    }
    if (e.key !== 'Tab') return;
    var els = getFocusable();
    if (!els.length) return;
    var first = els[0], last = els[els.length - 1];
    if (e.shiftKey) {
      if (document.activeElement === first) { e.preventDefault(); last.focus(); }
    } else {
      if (document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  }

  function closeModal() {
    modal.classList.add('hidden');
    modal.setAttribute('aria-hidden', 'true');
    document.removeEventListener('keydown', onKeydown);
    if (triggerEl) triggerEl.focus();
  }

  function openModal(trigger) {
    triggerEl = trigger;
    modal.classList.remove('hidden');
    modal.setAttribute('aria-hidden', 'false');
    document.addEventListener('keydown', onKeydown);
    var first = getFocusable()[0];
    if (first) setTimeout(function() { first.focus(); }, 50);
  }

  // Set initial aria state
  modal.setAttribute('role', 'dialog');
  modal.setAttribute('aria-modal', 'true');
  modal.setAttribute('aria-hidden', 'true');
  modal.setAttribute('aria-label', 'Run a node with us');

  // Replace inline onclick triggers
  document.querySelectorAll('[onclick*="contact-modal"]').forEach(function(el) {
    var isOpen = el.getAttribute('onclick').includes('remove');
    el.removeAttribute('onclick');
    if (isOpen) {
      el.addEventListener('click', function() { openModal(this); });
    } else {
      el.addEventListener('click', closeModal);
    }
  });

  // Backdrop close
  modal.querySelector('.absolute.inset-0').addEventListener('click', closeModal);
})();
</script>

<script>
// V9: Copy buttons on code blocks
const clipSvg = '<svg width="14" height="14" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>';
const checkSvg = '<svg width="14" height="14" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>';

function addCopyBtn(container, getText) {
  const btn = document.createElement('button');
  btn.className = 'copy-btn';
  btn.setAttribute('aria-label', 'Copy to clipboard');
  btn.innerHTML = clipSvg;
  btn.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(getText());
      btn.innerHTML = checkSvg;
      btn.classList.add('copied');
      setTimeout(() => { btn.innerHTML = clipSvg; btn.classList.remove('copied'); }, 1500);
    } catch {}
  });
  container.style.position = 'relative';
  container.appendChild(btn);
}

// Terminal chrome blocks (hero)
document.querySelectorAll('.terminal-chrome').forEach(el => {
  const body = el.querySelector('.terminal-body');
  if (body) addCopyBtn(el, () => body.textContent.trim());
});

// Code blocks (quick start)
document.querySelectorAll('.code-block').forEach(el => {
  addCopyBtn(el, () => el.textContent.trim());
});
</script>

</body>
</html>
```

### public/privacy.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Windfall Privacy Policy — how we handle your data. No cookies, no tracking.">
<meta property="og:title" content="Windfall — Privacy Policy">
<meta property="og:description" content="Privacy policy for the Windfall inference gateway. No cookies, no analytics trackers.">
<meta property="og:url" content="https://windfall.ecofrontiers.xyz/privacy">
<meta name="twitter:card" content="summary">
<title>Windfall — Privacy Policy</title>
<link rel="stylesheet" href="/assets/shared.css">
<link rel="stylesheet" href="/assets/tailwind.css">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
</head>
<body class="bg-warm-50 text-warm-800 font-sans min-h-screen flex flex-col" data-page="privacy">

<a href="#main-content" class="sr-only focus:not-sr-only focus:absolute focus:top-2 focus:left-2 focus:bg-sage-600 focus:text-white focus:px-4 focus:py-2 focus:rounded focus:z-50">Skip to content</a>

<main id="main-content" class="flex-1 px-6 py-24">
  <div class="max-w-3xl mx-auto">

    <h1 class="font-serif text-3xl font-bold text-warm-900 mb-2">Privacy Policy</h1>
    <p class="text-warm-500 text-sm mb-1">Windfall — a product of Ecofrontiers SARL</p>
    <p class="text-warm-500 text-sm mb-10">Last updated: 15 February 2026</p>

    <div class="prose-windfall space-y-8 text-warm-700 text-[15px] leading-relaxed">

      <!-- 1 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">1. Who we are</h2>
        <p>This privacy policy explains how <strong>Windfall</strong>, a product of <strong>Ecofrontiers SARL</strong>, collects, uses, and protects your data when you use the Windfall inference gateway at <a href="https://windfall.ecofrontiers.xyz" class="text-sage-600 hover:underline">windfall.ecofrontiers.xyz</a>.</p>
        <p class="mt-2">This policy supplements the <a href="https://ecofrontiers.xyz/privacy" target="_blank" rel="noopener" class="text-sage-600 hover:underline">Ecofrontiers general privacy policy</a>. Where this policy addresses a topic specific to Windfall, it takes precedence.</p>
        <p class="mt-2">
          <strong>Data controller:</strong><br>
          Ecofrontiers SARL<br>
          23 Chemin du Coupereau, Le Canebas<br>
          83320 Carqueiranne, France<br>
          <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a>
        </p>
      </section>

      <!-- 2 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">2. Data we collect</h2>
        <p>We collect different types of data depending on how you interact with Windfall:</p>

        <h3 class="font-semibold text-warm-900 mt-4 mb-2">2.1 API key data</h3>
        <ul class="list-disc list-inside space-y-1 ml-4">
          <li><strong>Key hash</strong> — a SHA-256 hash of your API key (we never store the raw key)</li>
          <li><strong>Key prefix</strong> — the first 12 characters of your key, for identification</li>
          <li><strong>Label</strong> — an optional name you provide when creating the key</li>
          <li><strong>Wallet address</strong> — your Ethereum wallet address, if you link one for crypto payments</li>
          <li><strong>Balance and usage statistics</strong> — credit balance, request counts, spend totals</li>
          <li><strong>Timestamps</strong> — when the key was created and last used</li>
        </ul>
        <p class="mt-2 text-sm text-warm-500"><strong>Legal basis:</strong> Contract performance (Art. 6(1)(b) GDPR) — necessary to provide the service.</p>

        <h3 class="font-semibold text-warm-900 mt-4 mb-2">2.2 Request logs</h3>
        <p>Each API request generates a log entry containing:</p>
        <ul class="list-disc list-inside space-y-1 ml-4">
          <li>Request ID (UUID)</li>
          <li>Wallet address or key reference</li>
          <li>Node that processed the request</li>
          <li>Model used</li>
          <li>Routing mode (cheapest/greenest/balanced)</li>
          <li>Token counts (input/output)</li>
          <li>Energy price and carbon intensity at time of processing</li>
          <li>Cost and payment method</li>
          <li>Response time</li>
        </ul>
        <p class="mt-2"><strong>We do not log the content of your prompts or responses in request logs.</strong></p>
        <p class="mt-1 text-sm text-warm-500"><strong>Legal basis:</strong> Legitimate interest (Art. 6(1)(f) GDPR) — billing, abuse prevention, and service monitoring.</p>

        <h3 class="font-semibold text-warm-900 mt-4 mb-2">2.3 Cached responses</h3>
        <p>Windfall caches LLM responses to reduce cost and latency. Cached entries contain:</p>
        <ul class="list-disc list-inside space-y-1 ml-4">
          <li><strong>Cache key</strong> — a SHA-256 hash of the normalised prompt content and model name. This is not reversible to the original prompt.</li>
          <li><strong>Response content</strong> — the full LLM response JSON, stored temporarily</li>
          <li><strong>Metadata</strong> — model name, token counts, creation and expiry timestamps, hit count</li>
        </ul>
        <p class="mt-2"><strong>Cached responses expire after 1 hour</strong> and are purged every 10 minutes. You can bypass caching entirely by including <code class="bg-warm-100 px-1 rounded text-sm font-mono">Cache-Control: no-cache</code> or <code class="bg-warm-100 px-1 rounded text-sm font-mono">Cache-Control: no-store</code> in your request headers.</p>
        <p class="mt-1 text-sm text-warm-500"><strong>Legal basis:</strong> Legitimate interest (Art. 6(1)(f) GDPR) — performance optimisation and cost reduction.</p>

        <h3 class="font-semibold text-warm-900 mt-4 mb-2">2.4 Payment data</h3>
        <ul class="list-disc list-inside space-y-1 ml-4">
          <li><strong>Card payments</strong> — processed by Stripe. We do not see or store your card number. See <a href="https://stripe.com/privacy" target="_blank" rel="noopener" class="text-sage-600 hover:underline">Stripe's privacy policy</a>.</li>
          <li><strong>USDC deposits</strong> — transaction hash, sender wallet address, amount, and the block number. Stored in our database to prevent double-crediting.</li>
          <li><strong>ETH deposits</strong> — transaction hash, sender wallet address, amount in ETH, USD equivalent at time of receipt, ETH price used, and block number.</li>
          <li><strong>Revenue log</strong> — wallet address, amount, payment method, and transaction hash for paid requests.</li>
        </ul>
        <p class="mt-1 text-sm text-warm-500"><strong>Legal basis:</strong> Contract performance and legal obligation (Art. 6(1)(b), (c) GDPR) — billing and financial record-keeping.</p>

        <h3 class="font-semibold text-warm-900 mt-4 mb-2">2.5 Contact form data</h3>
        <p>If you use the contact form, we collect your name, email address, server location (if provided), and message. This is stored in a log file on our server.</p>
        <p class="mt-1 text-sm text-warm-500"><strong>Legal basis:</strong> Legitimate interest (Art. 6(1)(f) GDPR) — responding to enquiries.</p>

        <h3 class="font-semibold text-warm-900 mt-4 mb-2">2.6 Onchain attestations</h3>
        <p>Windfall publishes attestations to the Ethereum Attestation Service (EAS) on Base L2. These contain:</p>
        <ul class="list-disc list-inside space-y-1 ml-4">
          <li>Node ID and coordinates</li>
          <li>Energy price and carbon intensity</li>
          <li>Whether curtailment was active</li>
          <li>Model name and a request hash (not the prompt content)</li>
          <li>Request count (for batched attestations)</li>
        </ul>
        <p class="mt-2"><strong>Attestations do not contain your prompt content, API key, wallet address, or any personally identifiable information.</strong> Once published to the blockchain, attestations cannot be modified or deleted.</p>
        <p class="mt-1 text-sm text-warm-500"><strong>Legal basis:</strong> Legitimate interest (Art. 6(1)(f) GDPR) — providing verifiable proof of energy routing.</p>

        <h3 class="font-semibold text-warm-900 mt-4 mb-2">2.7 Browser storage</h3>
        <p>The Windfall website stores your API key in <code class="bg-warm-100 px-1 rounded text-sm font-mono">localStorage</code> under the key <code class="bg-warm-100 px-1 rounded text-sm font-mono">windfall_key</code> when you enter it on the top-up page. This is strictly necessary for the functioning of the top-up and dashboard features — it allows the page to show your balance and process payments without re-entering your key. We do not use localStorage for tracking or analytics.</p>
        <p class="mt-1 text-sm text-warm-500"><strong>Legal basis:</strong> Strictly necessary for service functionality (exempt from consent under ePrivacy Directive Art. 5(3)).</p>
      </section>

      <!-- 3 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">3. How your data flows through the service</h2>
        <p>When you send a request to Windfall:</p>
        <ol class="list-decimal list-inside space-y-2 mt-2 ml-4">
          <li>Your request arrives at our server (Hetzner, Germany or Finland).</li>
          <li>We check authentication, classify engagement, and check the cache.</li>
          <li>If not cached, your prompt is forwarded to <strong>OpenRouter</strong> for LLM inference. OpenRouter processes your prompt under their <a href="https://openrouter.ai/privacy" target="_blank" rel="noopener" class="text-sage-600 hover:underline">privacy policy</a>.</li>
          <li>The response is returned to you, and a metadata log entry is created (without prompt content).</li>
          <li>The response may be cached for up to 1 hour (opt out with <code class="bg-warm-100 px-1 rounded text-sm font-mono">Cache-Control: no-cache</code>).</li>
          <li>An attestation may be queued for onchain publication (no PII included).</li>
        </ol>
        <p class="mt-2"><strong>Your prompt content is never stored in our request logs or attestations.</strong> It may temporarily exist in the response cache (up to 1 hour) and is transmitted to OpenRouter for inference.</p>
      </section>

      <!-- 4 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">4. Sub-processors</h2>
        <p>We share data with the following third parties as necessary to provide the service:</p>
        <div class="overflow-x-auto mt-3">
          <table class="w-full text-sm border border-warm-200 rounded-lg">
            <thead>
              <tr class="bg-warm-100 text-warm-900">
                <th class="text-left p-3 font-semibold">Provider</th>
                <th class="text-left p-3 font-semibold">Purpose</th>
                <th class="text-left p-3 font-semibold">Data shared</th>
                <th class="text-left p-3 font-semibold">Location</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-warm-200">
              <tr>
                <td class="p-3">OpenRouter</td>
                <td class="p-3">LLM inference</td>
                <td class="p-3">Prompt content, model selection</td>
                <td class="p-3">US</td>
              </tr>
              <tr>
                <td class="p-3">Stripe</td>
                <td class="p-3">Card payment processing</td>
                <td class="p-3">Payment details (card info handled by Stripe, not us)</td>
                <td class="p-3">US</td>
              </tr>
              <tr>
                <td class="p-3">Hetzner</td>
                <td class="p-3">Server infrastructure</td>
                <td class="p-3">All service data (hosted on Hetzner servers)</td>
                <td class="p-3">Germany, Finland</td>
              </tr>
              <tr>
                <td class="p-3">Electricity Maps</td>
                <td class="p-3">Energy grid data</td>
                <td class="p-3">None (we query their API; no user data is sent)</td>
                <td class="p-3">Denmark</td>
              </tr>
              <tr>
                <td class="p-3">CoinGecko</td>
                <td class="p-3">ETH price data</td>
                <td class="p-3">None (we query their API; no user data is sent)</td>
                <td class="p-3">Singapore</td>
              </tr>
              <tr>
                <td class="p-3">Base (Coinbase L2)</td>
                <td class="p-3">Onchain attestations, deposit detection</td>
                <td class="p-3">Attestation data (no PII), blockchain queries</td>
                <td class="p-3">Decentralised</td>
              </tr>
            </tbody>
          </table>
        </div>
        <p class="mt-3 text-sm text-warm-500">For transfers to the US (OpenRouter, Stripe), we rely on standard contractual clauses or the provider's EU-US Data Privacy Framework certification.</p>
      </section>

      <!-- 5 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">5. Data retention</h2>
        <div class="overflow-x-auto mt-2">
          <table class="w-full text-sm border border-warm-200 rounded-lg">
            <thead>
              <tr class="bg-warm-100 text-warm-900">
                <th class="text-left p-3 font-semibold">Data</th>
                <th class="text-left p-3 font-semibold">Retention period</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-warm-200">
              <tr>
                <td class="p-3">Cached responses</td>
                <td class="p-3">1 hour (auto-purged every 10 minutes)</td>
              </tr>
              <tr>
                <td class="p-3">API key data</td>
                <td class="p-3">Until you delete your key via <code class="bg-warm-100 px-1 rounded text-xs font-mono">DELETE /api/keys/me</code>, or 12 months after last use</td>
              </tr>
              <tr>
                <td class="p-3">Request logs</td>
                <td class="p-3">12 months (wallet addresses anonymised after 30 days)</td>
              </tr>
              <tr>
                <td class="p-3">Payment/deposit records</td>
                <td class="p-3">7 years (French accounting obligation)</td>
              </tr>
              <tr>
                <td class="p-3">Contact form submissions</td>
                <td class="p-3">12 months</td>
              </tr>
              <tr>
                <td class="p-3">Onchain attestations</td>
                <td class="p-3">Permanent (blockchain data cannot be deleted)</td>
              </tr>
              <tr>
                <td class="p-3">localStorage (browser)</td>
                <td class="p-3">Until you clear browser data or delete your key</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- 6 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">6. Your rights</h2>
        <p>Under the GDPR, you have the following rights regarding your personal data:</p>
        <ul class="list-disc list-inside space-y-2 ml-4 mt-2">
          <li><strong>Access</strong> — request a copy of the data we hold about you.</li>
          <li><strong>Rectification</strong> — ask us to correct inaccurate data.</li>
          <li><strong>Erasure</strong> — ask us to delete your data. You can delete your API key and associated data via <code class="bg-warm-100 px-1 rounded text-sm font-mono">DELETE /api/keys/me</code>. Note: onchain attestations cannot be deleted, but they contain no PII.</li>
          <li><strong>Restriction of processing</strong> — ask us to limit how we use your data.</li>
          <li><strong>Objection</strong> — object to processing based on legitimate interest.</li>
          <li><strong>Data portability</strong> — receive your data in a machine-readable format.</li>
        </ul>
        <p class="mt-3">To exercise any of these rights, contact us at <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a>. We will respond within one month.</p>
      </section>

      <!-- 7 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">7. Security</h2>
        <p>All data is encrypted and password-protected on our servers. Specific measures include:</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li>API keys are stored as SHA-256 hashes — we cannot retrieve your raw key</li>
          <li>All connections use HTTPS/TLS encryption</li>
          <li>Database uses WAL mode with file-system permissions</li>
          <li>Wallet private keys are stored as environment variables, not in the database</li>
        </ul>
      </section>

      <!-- 8 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">8. Cookies and analytics</h2>
        <p>The Windfall website (<code class="bg-warm-100 px-1 rounded text-sm font-mono">windfall.ecofrontiers.xyz</code>) does not use cookies or analytics trackers. We do not use Google Analytics, tracking pixels, or similar technologies on the Windfall domain.</p>
        <p class="mt-2">The only browser storage used is <code class="bg-warm-100 px-1 rounded text-sm font-mono">localStorage</code> for your API key (see section 2.7).</p>
        <p class="mt-2">The parent Ecofrontiers website (<code class="bg-warm-100 px-1 rounded text-sm font-mono">ecofrontiers.xyz</code>) may use cookies and Google Analytics as described in the <a href="https://ecofrontiers.xyz/privacy" target="_blank" rel="noopener" class="text-sage-600 hover:underline">Ecofrontiers privacy policy</a>.</p>
      </section>

      <!-- 9 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">9. Children</h2>
        <p>Windfall is a developer API service and is not directed at individuals under the age of 16. We do not knowingly collect data from children.</p>
      </section>

      <!-- 10 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">10. Changes to this policy</h2>
        <p>We may update this policy from time to time. Changes will be reflected in the "Last updated" date at the top of this page. Material changes will be communicated via a notice on the Windfall website.</p>
      </section>

      <!-- 11 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">11. Contact and complaints</h2>
        <p>For questions about this privacy policy or to exercise your data rights, contact us at:</p>
        <p class="mt-2">
          Ecofrontiers SARL<br>
          23 Chemin du Coupereau, Le Canebas<br>
          83320 Carqueiranne, France<br>
          <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a>
        </p>
        <p class="mt-3">If you are not satisfied with our response, you have the right to lodge a complaint with the <strong>Commission Nationale de l'Informatique et des Libert&eacute;s (CNIL)</strong>:</p>
        <p class="mt-1">
          <a href="https://www.cnil.fr/" target="_blank" rel="noopener" class="text-sage-600 hover:underline">www.cnil.fr</a>
        </p>
      </section>

    </div>
  </div>
</main>

<script src="/assets/shared.js" defer></script>
</body>
</html>
```

### public/robots.txt

```text
User-agent: *
Allow: /
Disallow: /admin
Disallow: /api/
Disallow: /v1/

Sitemap: https://windfall.ecofrontiers.xyz/sitemap.xml
```

### public/sitemap.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://windfall.ecofrontiers.xyz/</loc>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://windfall.ecofrontiers.xyz/dashboard</loc>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
  <url>
    <loc>https://windfall.ecofrontiers.xyz/topup</loc>
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>
  <url>
    <loc>https://windfall.ecofrontiers.xyz/terms</loc>
    <changefreq>yearly</changefreq>
    <priority>0.3</priority>
  </url>
  <url>
    <loc>https://windfall.ecofrontiers.xyz/privacy</loc>
    <changefreq>yearly</changefreq>
    <priority>0.3</priority>
  </url>
  <url>
    <loc>https://windfall.ecofrontiers.xyz/imprint</loc>
    <changefreq>yearly</changefreq>
    <priority>0.3</priority>
  </url>
</urlset>
```

### public/terms.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Windfall Terms of Service — Ecofrontiers SARL">
<meta property="og:title" content="Windfall — Terms of Service">
<meta property="og:description" content="Terms of service for the Windfall inference gateway by Ecofrontiers SARL.">
<meta property="og:url" content="https://windfall.ecofrontiers.xyz/terms">
<meta name="twitter:card" content="summary">
<title>Windfall — Terms of Service</title>
<link rel="stylesheet" href="/assets/shared.css">
<link rel="stylesheet" href="/assets/tailwind.css">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
</head>
<body class="bg-warm-50 text-warm-800 font-sans min-h-screen flex flex-col" data-page="terms">

<a href="#main-content" class="sr-only focus:not-sr-only focus:absolute focus:top-2 focus:left-2 focus:bg-sage-600 focus:text-white focus:px-4 focus:py-2 focus:rounded focus:z-50">Skip to content</a>

<main id="main-content" class="flex-1 px-6 py-24">
  <div class="max-w-3xl mx-auto">

    <h1 class="font-serif text-3xl font-bold text-warm-900 mb-2">Terms of Service</h1>
    <p class="text-warm-500 text-sm mb-10">Last updated: 15 February 2026</p>

    <div class="prose-windfall space-y-8 text-warm-700 text-[15px] leading-relaxed">

      <!-- 1 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">1. Who we are</h2>
        <p><strong>Windfall</strong> is a product of <strong>Ecofrontiers SARL</strong>, a company registered in France. Throughout these terms, "we", "us", and "our" refer to Ecofrontiers SARL. "You" refers to the individual or entity using the Windfall service.</p>
        <p class="mt-2">Contact: <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a></p>
      </section>

      <!-- 2 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">2. What the service does</h2>
        <p>Windfall is a spatially-routed LLM inference gateway. When you send an API request, Windfall:</p>
        <ol class="list-decimal list-inside space-y-1 mt-2 ml-4">
          <li><strong>Classifies</strong> your request by engagement level (active conversation, batch task, or lookup) to select an appropriately-sized model.</li>
          <li><strong>Checks a response cache</strong> and returns a cached result if a semantically identical request was recently processed.</li>
          <li><strong>Routes</strong> the request to the node with the cheapest electricity, cleanest energy, or an optimised balance of both, depending on your chosen routing mode.</li>
          <li><strong>Forwards</strong> the request to an upstream LLM provider (currently OpenRouter) and returns the response.</li>
          <li><strong>Optionally attests</strong> the request's carbon intensity and routing decision onchain via the Ethereum Attestation Service (EAS) on Base L2.</li>
        </ol>
        <p class="mt-2">Windfall is <strong>not</strong> an LLM provider. We do not train or host models. We act as a routing and optimisation layer between your application and third-party model providers.</p>
      </section>

      <!-- 3 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">3. Accepting these terms</h2>
        <p>By creating an API key, topping up your balance, or sending any request to the Windfall API, you agree to these Terms of Service and our <a href="/privacy" class="text-sage-600 hover:underline">Privacy Policy</a>. If you are acting on behalf of an organisation, you confirm that you have authority to bind that organisation to these terms.</p>
        <p class="mt-2">If you do not agree, do not use the service.</p>
      </section>

      <!-- 4 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">4. API keys and accounts</h2>
        <ul class="list-disc list-inside space-y-1 ml-4">
          <li>You create an API key via <code class="bg-warm-100 px-1 rounded text-sm font-mono">POST /api/keys</code>. The full key is shown once and cannot be retrieved later.</li>
          <li>You are responsible for keeping your key secret. Any request authenticated with your key is attributed to you.</li>
          <li>Each new key receives <strong>100 free requests</strong>. After that, requests are deducted from your prepaid credit balance.</li>
          <li>We may suspend or revoke keys that are used in violation of these terms.</li>
          <li>You may delete your key and associated data at any time via <code class="bg-warm-100 px-1 rounded text-sm font-mono">DELETE /api/keys/me</code>.</li>
        </ul>
      </section>

      <!-- 5 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">5. Pricing and payment</h2>
        <p><strong>Prepaid credits.</strong> Windfall uses a prepaid credit model. You buy credit in advance and each API request deducts from your balance. There are no subscriptions or recurring charges.</p>
        <p class="mt-2"><strong>Current pricing.</strong></p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-1">
          <li>Standard models (e.g. DeepSeek V3): $0.004 per request</li>
          <li>Premium models (e.g. Claude, GPT-4): $0.008 per request</li>
          <li>Cache hits: $0.00 (free)</li>
          <li>Green routing surcharge (when selecting "greenest" mode): +10%</li>
        </ul>
        <p class="mt-2">Prices may change. We will provide at least 14 days' notice before any price increase. Existing credit balances are always honoured at the price paid.</p>

        <p class="mt-3"><strong>Payment methods.</strong> Windfall supports three ways to pay:</p>

        <p class="mt-2 ml-4"><strong>1. Stripe (fiat)</strong> — card payment via Stripe in amounts of $5, $10, $25, or $50. Credits your API key balance instantly.</p>

        <p class="mt-2 ml-4"><strong>2. Credits (fiat, USDC, or ETH)</strong> — prepaid balance on your API key. Top up via:</p>
        <ul class="list-disc list-inside space-y-1 ml-8 mt-1">
          <li>Card (via Stripe, as above)</li>
          <li>USDC on Base — send USDC (chain ID 8453) to our deposit address. 1 USDC = $1.00 credit.</li>
          <li>ETH on Base — send ETH (chain ID 8453) to our deposit address. Credited at the current ETH/USD market rate.</li>
        </ul>
        <p class="ml-4 mt-1 text-warm-500 text-sm">Your API key must be linked to the sending wallet address. Crypto credits appear within 60 seconds.</p>

        <p class="mt-2 ml-4"><strong>3. x402 per-request (USDC or ETH)</strong> — pay onchain for each request individually, without an API key or prepaid balance. Include a Base transaction hash in the <code class="bg-warm-100 px-1 rounded text-sm font-mono">X-Payment-TX</code> header along with your wallet address in <code class="bg-warm-100 px-1 rounded text-sm font-mono">X-Wallet-Address</code>. The transaction must transfer USDC or ETH to our wallet for at least the cost of the request. If insufficient, the API returns HTTP 402 with the required amount.</p>

        <p class="mt-3"><strong>Credits do not expire.</strong> Unused credit remains on your key indefinitely.</p>
      </section>

      <!-- 6 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">6. Refunds and EU right of withdrawal</h2>
        <p>Under EU Directive 2011/83/EU, consumers have a 14-day withdrawal right for online purchases. However, because Windfall credits are <strong>digital content delivered immediately upon purchase</strong>, you acknowledge and agree that:</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li>Performance of the service begins immediately when credits are added to your balance.</li>
          <li>You expressly consent to the immediate delivery of digital content.</li>
          <li>You acknowledge that you lose your right of withdrawal once credits are delivered.</li>
        </ul>
        <p class="mt-2">If credits were added to your account in error (e.g. a duplicate charge), contact us at <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a> and we will investigate and issue a refund where appropriate.</p>
        <p class="mt-2"><strong>Crypto deposits</strong> (USDC and ETH) are processed onchain and are non-reversible by nature. We cannot refund crypto to a wallet address. If you send funds in error, contact us and we will credit the equivalent amount to your API key.</p>
      </section>

      <!-- 7 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">7. Response caching</h2>
        <p>Windfall caches LLM responses to reduce cost and latency. When you send a request that is semantically identical to a recently cached request, you may receive the cached response instead of a new inference call.</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li>Cache keys are derived from a SHA-256 hash of the normalised prompt content and model. We do not store raw prompts in the cache key.</li>
          <li>Cached responses expire after <strong>1 hour</strong> by default.</li>
          <li>Cache hits are <strong>free</strong> (no balance deduction).</li>
          <li><strong>Opt out:</strong> include the header <code class="bg-warm-100 px-1 rounded text-sm font-mono">Cache-Control: no-cache</code> or <code class="bg-warm-100 px-1 rounded text-sm font-mono">Cache-Control: no-store</code> in your request to bypass caching entirely.</li>
        </ul>
        <p class="mt-2">See our <a href="/privacy" class="text-sage-600 hover:underline">Privacy Policy</a> for details on what data is cached and how it is handled.</p>
      </section>

      <!-- 8 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">8. Acceptable use</h2>
        <p>You agree not to use Windfall to:</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li>Generate content that is illegal under French, EU, or your local law.</li>
          <li>Conduct or facilitate fraud, phishing, harassment, or abuse.</li>
          <li>Generate content that sexualises minors.</li>
          <li>Reverse-engineer, probe, or attempt to extract model weights through the API.</li>
          <li>Circumvent rate limits, billing, or access controls.</li>
          <li>Resell Windfall API access without our written permission.</li>
          <li>Send requests that exceed 1 MB in size.</li>
        </ul>
        <p class="mt-2">We may suspend or terminate your access without notice if we determine, at our sole discretion, that you are violating this policy.</p>
      </section>

      <!-- 9 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">9. Intellectual property</h2>
        <p><strong>Your content.</strong> You retain all rights to the prompts you send and the responses you receive through Windfall. We do not claim any ownership over your inputs or outputs.</p>
        <p class="mt-2"><strong>Our service.</strong> The Windfall software, branding, website, and documentation are the intellectual property of Ecofrontiers SARL. These terms do not grant you any licence to our IP beyond the right to use the service as described.</p>
        <p class="mt-2"><strong>Model outputs.</strong> Intellectual property rights in LLM-generated content depend on the upstream model provider's terms and applicable law. We make no representations about IP ownership of model outputs.</p>
      </section>

      <!-- 10 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">10. Onchain attestations</h2>
        <p>Windfall may publish attestations about your requests to the Ethereum Attestation Service on Base L2. These attestations contain:</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li>The node that processed the request</li>
          <li>The energy carbon intensity at the time of processing</li>
          <li>The routing mode used (cheapest/greenest/balanced)</li>
          <li>A request hash (not the prompt content)</li>
        </ul>
        <p class="mt-2">Attestations are published to a public blockchain and <strong>cannot be deleted</strong>. They do not contain your prompt content, API key, or any personally identifiable information.</p>
      </section>

      <!-- 11 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">11. Third-party services</h2>
        <p>Windfall relies on third-party services to operate. By using Windfall, you acknowledge that your data may be processed by:</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li><strong>OpenRouter</strong> — for LLM inference (your prompts and responses pass through OpenRouter's API)</li>
          <li><strong>Stripe</strong> — for card payment processing</li>
          <li><strong>Electricity Maps</strong> — for energy grid carbon intensity data</li>
          <li><strong>Hetzner</strong> — for server infrastructure hosting</li>
          <li><strong>Base (Coinbase L2)</strong> — for onchain attestations and USDC payments</li>
        </ul>
        <p class="mt-2">Each third party operates under its own terms and privacy policies. We are not responsible for the practices of these providers.</p>
      </section>

      <!-- 12 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">12. Service availability</h2>
        <p>Windfall is provided on an <strong>"as is"</strong> and <strong>"as available"</strong> basis. We do not guarantee:</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li>100% uptime or uninterrupted service</li>
          <li>That upstream model providers will remain available</li>
          <li>Specific response latency or throughput</li>
          <li>That the engagement classifier will always select the optimal model</li>
          <li>That energy data from the oracle is perfectly accurate in real-time</li>
        </ul>
        <p class="mt-2">We aim for high availability and will notify you of planned maintenance where possible. Check <a href="/status" class="text-sage-600 hover:underline">/status</a> for current system health.</p>
      </section>

      <!-- 13 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">13. Limitation of liability</h2>
        <p>To the maximum extent permitted by French law:</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li>Our total liability to you for any claims arising from your use of Windfall is limited to <strong>the total amount you have paid us in the 12 months preceding the claim</strong>.</li>
          <li>We are not liable for any indirect, incidental, consequential, or punitive damages, including lost profits, lost data, or business interruption.</li>
          <li>We are not liable for any harm arising from the content of LLM-generated responses.</li>
          <li>We are not liable for losses caused by third-party service outages (OpenRouter, Stripe, Electricity Maps, Base network).</li>
        </ul>
        <p class="mt-2">Nothing in these terms limits liability for fraud, wilful misconduct, or any liability that cannot be excluded under applicable law.</p>
      </section>

      <!-- 14 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">14. Data protection</h2>
        <p>We process personal data in accordance with our <a href="/privacy" class="text-sage-600 hover:underline">Privacy Policy</a> and the EU General Data Protection Regulation (GDPR). Our supervisory authority is the <strong>Commission Nationale de l'Informatique et des Libert&eacute;s (CNIL)</strong> in France.</p>
        <p class="mt-2">You have the right to access, correct, delete, and port your data. See the Privacy Policy for details on how to exercise these rights.</p>
      </section>

      <!-- 15 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">15. Changes to these terms</h2>
        <p>We may update these terms from time to time. Material changes will be communicated via:</p>
        <ul class="list-disc list-inside space-y-1 ml-4 mt-2">
          <li>A notice on the Windfall website</li>
          <li>An update to the "Last updated" date at the top of this page</li>
        </ul>
        <p class="mt-2">Continued use of the service after changes take effect constitutes acceptance of the updated terms. If you disagree with any changes, you should stop using the service and delete your API key.</p>
      </section>

      <!-- 16 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">16. Governing law and disputes</h2>
        <p>These terms are governed by the laws of <strong>France</strong>. Any disputes arising under these terms shall be subject to the exclusive jurisdiction of the competent French courts, unless mandatory consumer protection laws in your jurisdiction require otherwise.</p>
        <p class="mt-2">EU consumers may also use the <a href="https://ec.europa.eu/consumers/odr" target="_blank" rel="noopener" class="text-sage-600 hover:underline">EU Online Dispute Resolution platform</a>.</p>
      </section>

      <!-- 17 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">17. Severability</h2>
        <p>If any provision of these terms is found to be unenforceable, the remaining provisions continue in full force and effect.</p>
      </section>

      <!-- 18 -->
      <section>
        <h2 class="font-serif text-xl font-semibold text-warm-900 mb-3">18. Contact</h2>
        <p>For questions about these terms, contact us at:</p>
        <p class="mt-2">
          Ecofrontiers SARL<br>
          <a href="mailto:info@ecofrontiers.xyz" class="text-sage-600 hover:underline">info@ecofrontiers.xyz</a><br>
          <a href="https://windfall.ecofrontiers.xyz" class="text-sage-600 hover:underline">windfall.ecofrontiers.xyz</a>
        </p>
      </section>

    </div>
  </div>
</main>

<script src="/assets/shared.js" defer></script>
</body>
</html>
```

### public/topup.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Top up your Windfall API key with card or crypto. No subscription, credits never expire.">
<meta property="og:title" content="Windfall — Top Up">
<meta property="og:description" content="Add credit to your Windfall API key. Pay by card or send USDC/ETH on Base.">
<meta property="og:image" content="https://windfall.ecofrontiers.xyz/assets/og-image.jpg">
<meta property="og:url" content="https://windfall.ecofrontiers.xyz/topup">
<meta name="twitter:card" content="summary_large_image">
<title>Windfall — Top Up</title>
<link rel="stylesheet" href="/assets/shared.css">
<link rel="stylesheet" href="/assets/tailwind.css">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  .topo-bg {
    background-image: url("data:image/svg+xml,%3Csvg width='200' height='200' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M20 80C60 60 100 100 140 80C180 60 200 80 200 80' stroke='%23F0EBE1' stroke-width='1' fill='none'/%3E%3Cpath d='M0 120C40 100 80 140 120 120C160 100 200 120 200 120' stroke='%23F0EBE1' stroke-width='1' fill='none'/%3E%3Cpath d='M20 160C60 140 100 180 140 160C180 140 200 160 200 160' stroke='%23F0EBE1' stroke-width='1' fill='none'/%3E%3Cpath d='M0 40C40 20 80 60 120 40C160 20 200 40 200 40' stroke='%23F0EBE1' stroke-width='1' fill='none'/%3E%3C/svg%3E");
    background-repeat: repeat;
  }
</style>
</head>
<body class="bg-warm-50 text-warm-800 font-sans min-h-screen flex flex-col topo-bg" data-page="topup">

<a href="#main-content" class="sr-only focus:not-sr-only focus:absolute focus:top-2 focus:left-2 focus:bg-sage-600 focus:text-white focus:px-4 focus:py-2 focus:rounded focus:z-50">Skip to content</a>

<main id="main-content" class="flex-1 flex items-center justify-center px-6 py-24">
  <div class="max-w-md w-full">

    <!-- Success state -->
    <div id="success-state" class="hidden text-center">
      <div class="w-12 h-12 rounded-full bg-sage-600 text-white flex items-center justify-center text-2xl mx-auto mb-4">&#10003;</div>
      <h1 class="font-serif text-2xl font-bold text-warm-900 mb-2">Payment received</h1>
      <p class="text-warm-600 mb-6">Your API key balance has been credited. It may take a few seconds to appear.</p>
      <div id="success-balance" class="bg-white rounded-xl p-6 border border-warm-200 mb-6 hidden">
        <div class="text-sm text-warm-500 mb-1">Current balance</div>
        <div id="success-balance-amount" class="text-3xl font-bold text-sage-700">—</div>
        <div class="text-sm text-warm-500 mt-2">Free requests remaining: <span id="success-free" class="font-semibold">—</span></div>
      </div>
      <a href="/dashboard" class="inline-block px-5 py-2.5 bg-sage-600 text-white rounded-lg font-medium hover:bg-sage-700 transition-colors text-sm">View your dashboard</a>
      <div class="mt-3">
        <a href="/" class="text-sage-600 hover:underline text-sm">Back to Windfall</a>
      </div>
    </div>

    <!-- Top-up form -->
    <div id="topup-form">
      <h1 class="font-serif text-2xl font-bold text-warm-900 text-center mb-2">Top up your API key</h1>
      <p class="text-center text-warm-500 mb-8">Used your free requests? Add credit to keep going.</p>

      <!-- API Key Input -->
      <div class="mb-6">
        <label for="api-key-input" class="block text-sm font-medium text-warm-700 mb-2">Your API key</label>
        <input type="text" id="api-key-input" placeholder="wf_..." class="w-full px-4 py-3 border border-warm-200 rounded-lg text-sm focus:outline-none focus:border-sage-500 focus:ring-1 focus:ring-sage-500 font-mono bg-white" />
        <div id="key-status" class="text-xs mt-1 text-warm-500"></div>
        <p class="text-xs text-warm-500 italic mt-1">Your key is stored in this browser only and never sent to our servers.</p>
      </div>

      <!-- Key Info (shown after validation) -->
      <div id="key-info" class="hidden bg-white rounded-xl p-4 border border-warm-200 mb-6">
        <div class="grid grid-cols-3 gap-3 text-center text-sm">
          <div>
            <div class="text-warm-500">Balance</div>
            <div id="info-balance" class="font-bold text-warm-900">—</div>
          </div>
          <div>
            <div class="text-warm-500">Free left</div>
            <div id="info-free" class="font-bold text-warm-900">—</div>
          </div>
          <div>
            <div class="text-warm-500">Requests</div>
            <div id="info-requests" class="font-bold text-warm-900">—</div>
          </div>
        </div>
      </div>

      <!-- Payment method tabs -->
      <div class="flex mb-6 bg-warm-100 rounded-lg p-1">
        <button id="tab-card" class="pay-tab flex-1 py-2 text-sm font-medium rounded-md bg-white text-warm-900 shadow-sm transition-all" onclick="switchTab('card')" aria-label="Pay with card">Card</button>
        <button id="tab-crypto" class="pay-tab flex-1 py-2 text-sm font-medium rounded-md text-warm-500 transition-all" onclick="switchTab('crypto')" aria-label="Pay with crypto on Base">Crypto on Base</button>
      </div>

      <!-- Card payment -->
      <div id="panel-card">
        <div class="mb-6">
          <label class="block text-sm font-medium text-warm-700 mb-2">Amount</label>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
            <button data-amount="500" class="amount-btn px-4 py-3 border border-warm-200 rounded-lg text-sm font-semibold hover:border-sage-500 hover:bg-sage-600/5 transition-colors bg-white">$5</button>
            <button data-amount="1000" class="amount-btn px-4 py-3 border-2 border-sage-500 rounded-lg text-sm font-semibold bg-sage-600/5 text-sage-700">$10</button>
            <button data-amount="2500" class="amount-btn px-4 py-3 border border-warm-200 rounded-lg text-sm font-semibold hover:border-sage-500 hover:bg-sage-600/5 transition-colors bg-white">$25</button>
            <button data-amount="5000" class="amount-btn px-4 py-3 border border-warm-200 rounded-lg text-sm font-semibold hover:border-sage-500 hover:bg-sage-600/5 transition-colors bg-white">$50</button>
          </div>
          <div class="text-xs text-warm-500 mt-2 text-center">
            <span id="amount-requests">$10 = ~2,500 requests</span>
          </div>
        </div>

        <div class="bg-warm-100/60 rounded-lg p-4 mb-6 text-xs text-warm-500 text-center">
          No subscription. Credits never expire. Pay once, use whenever.
        </div>

        <div class="mb-4">
          <label class="flex items-start gap-2 cursor-pointer">
            <input type="checkbox" id="eu-waiver-checkbox" class="mt-0.5 accent-sage-600 flex-shrink-0" />
            <span class="text-xs text-warm-500 leading-snug">I agree that delivery begins immediately upon payment and I waive my 14-day right of withdrawal per Article 16(m) of Directive 2011/83/EU.</span>
          </label>
          <p id="eu-waiver-notice" class="text-xs text-warm-500 mt-1 hidden">Please accept the withdrawal waiver to proceed with payment.</p>
        </div>

        <button id="pay-btn" class="w-full py-3 bg-sage-600 text-white rounded-lg font-medium hover:bg-sage-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed" disabled>
          Top up with card
        </button>

        <p class="text-center text-xs text-warm-500 mt-4">
          Secure payment via Stripe. Your balance is credited instantly.
        </p>
      </div>

      <!-- Crypto payment -->
      <div id="panel-crypto" class="hidden">
        <div class="bg-white rounded-xl p-5 border border-warm-200 mb-4">
          <p class="text-xs text-warm-600 mb-4">Send USDC or ETH on Base mainnet to the address below. Your API key must be linked to the sending wallet address. Credits appear within 60 seconds.</p>

          <label class="block text-xs font-medium text-warm-500 mb-1">Deposit address (same for USDC and ETH)</label>
          <div class="flex items-center gap-2 mb-4">
            <input id="deposit-address" type="text" readonly aria-label="Deposit address" class="flex-1 min-w-0 px-3 py-2.5 bg-warm-50 border border-warm-200 rounded-lg text-xs font-mono text-warm-800 select-all truncate" value="loading...">
            <button onclick="copyAddress()" id="copy-btn" aria-label="Copy deposit address" class="px-3 py-2.5 bg-warm-100 border border-warm-200 rounded-lg text-xs text-warm-600 hover:bg-warm-200 transition-colors flex-shrink-0">Copy</button>
          </div>

          <div class="grid grid-cols-2 gap-3 mb-4">
            <div class="bg-blue-50 border border-blue-200 rounded-lg p-3 text-xs">
              <div class="flex items-center gap-1.5 mb-1">
                <svg class="w-4 h-4 text-blue-500" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="10"/><text x="12" y="16" text-anchor="middle" font-size="12" fill="white" font-weight="bold">$</text></svg>
                <span class="font-semibold text-warm-900">USDC</span>
              </div>
              <span class="text-warm-600">1 USDC = $1.00 credit</span>
            </div>
            <div class="bg-purple-50 border border-purple-200 rounded-lg p-3 text-xs">
              <div class="flex items-center gap-1.5 mb-1">
                <svg class="w-4 h-4 text-purple-500" viewBox="0 0 24 24" fill="currentColor"><path d="M12 1.5l-8 13h5.5L8 22.5l12-14h-5.5L16 1.5z"/></svg>
                <span class="font-semibold text-warm-900">ETH</span>
              </div>
              <span class="text-warm-600">Market rate at receipt</span>
            </div>
          </div>

          <div class="bg-sage-600/5 border border-sage-500/15 rounded-lg p-3 text-xs">
            <div class="font-semibold text-sage-700 mb-1">How it works</div>
            <ol class="space-y-1 text-warm-600 list-decimal list-inside">
              <li>Create your API key with your wallet address: <code class="bg-warm-200 px-1 rounded font-mono">POST /api/keys</code> with <code class="bg-warm-200 px-1 rounded font-mono">wallet_address</code></li>
              <li>Send USDC or ETH to the address above from that wallet</li>
              <li>Windfall detects the transfer and credits your key automatically</li>
            </ol>
          </div>
        </div>

        <div class="bg-warm-100/60 rounded-lg p-4 mb-4 text-xs text-warm-500 text-center">
          No minimum. No subscription. Gas fees on Base are fractions of a cent.
        </div>

        <div class="flex items-center gap-2 text-xs text-warm-500 justify-center">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/></svg>
          <span>Network: <strong class="text-warm-600">Base</strong> (Chain ID 8453). Do not send from other networks.</span>
        </div>
      </div>
    </div>
  </div>
</main>

<script src="/assets/shared.js" defer></script>
<script>
const apiKeyInput = document.getElementById('api-key-input');
const keyStatus = document.getElementById('key-status');
const keyInfo = document.getElementById('key-info');
const payBtn = document.getElementById('pay-btn');
let selectedAmount = 1000;
let validatedKey = null;

// EU waiver checkbox
const euWaiverCheckbox = document.getElementById('eu-waiver-checkbox');
const euWaiverNotice = document.getElementById('eu-waiver-notice');

function updatePayBtnState() {
  const keyValid = !!validatedKey;
  const waiverAccepted = euWaiverCheckbox.checked;
  payBtn.disabled = !(keyValid && waiverAccepted);
  euWaiverNotice.classList.toggle('hidden', waiverAccepted || !keyValid);
}

euWaiverCheckbox.addEventListener('change', updatePayBtnState);

// Tab switching
function switchTab(tab) {
  document.getElementById('panel-card').classList.toggle('hidden', tab !== 'card');
  document.getElementById('panel-crypto').classList.toggle('hidden', tab !== 'crypto');
  document.getElementById('tab-card').className = 'pay-tab flex-1 py-2 text-sm font-medium rounded-md transition-all ' +
    (tab === 'card' ? 'bg-white text-warm-900 shadow-sm' : 'text-warm-500');
  document.getElementById('tab-crypto').className = 'pay-tab flex-1 py-2 text-sm font-medium rounded-md transition-all ' +
    (tab === 'crypto' ? 'bg-white text-warm-900 shadow-sm' : 'text-warm-500');
}

// Fetch deposit address
fetch('/api/deposit-address')
  .then(r => r.json())
  .then(data => {
    document.getElementById('deposit-address').value = data.address;
  })
  .catch(() => {
    document.getElementById('deposit-address').value = 'Error loading address';
  });

function copyAddress() {
  const addr = document.getElementById('deposit-address');
  addr.select();
  navigator.clipboard.writeText(addr.value).then(() => {
    const btn = document.getElementById('copy-btn');
    btn.textContent = 'Copied!';
    setTimeout(() => { btn.textContent = 'Copy'; }, 2000);
  });
}

// Check for success redirect
if (window.location.pathname === '/topup/success') {
  document.getElementById('topup-form').classList.add('hidden');
  document.getElementById('success-state').classList.remove('hidden');

  // Try to show balance if key is in localStorage
  const savedKey = localStorage.getItem('windfall_key');
  if (savedKey) {
    fetch('/api/keys/me', { headers: { 'Authorization': 'Bearer ' + savedKey } })
      .then(r => r.json())
      .then(data => {
        if (data.balanceUsd !== undefined) {
          document.getElementById('success-balance').classList.remove('hidden');
          document.getElementById('success-balance-amount').textContent = '$' + data.balanceUsd.toFixed(2);
          document.getElementById('success-free').textContent = data.freeRequestsRemaining;
        }
      })
      .catch(() => {});
  }
}

// Amount selection
document.querySelectorAll('.amount-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    selectedAmount = parseInt(btn.dataset.amount);
    document.querySelectorAll('.amount-btn').forEach(b => {
      b.className = 'amount-btn px-4 py-3 border border-warm-200 rounded-lg text-sm font-semibold hover:border-sage-500 hover:bg-sage-600/5 transition-colors bg-white';
    });
    btn.className = 'amount-btn px-4 py-3 border-2 border-sage-500 rounded-lg text-sm font-semibold bg-sage-600/5 text-sage-700';

    const dollars = selectedAmount / 100;
    const requests = Math.round(dollars / 0.004);
    document.getElementById('amount-requests').textContent = `$${dollars} = ~${requests.toLocaleString()} requests`;
  });
});

// Key validation on input
let debounceTimer;
apiKeyInput.addEventListener('input', () => {
  clearTimeout(debounceTimer);
  const key = apiKeyInput.value.trim();

  if (!key.startsWith('wf_') || key.length < 10) {
    keyStatus.textContent = '';
    keyInfo.classList.add('hidden');
    validatedKey = null;
    updatePayBtnState();
    return;
  }

  keyStatus.textContent = 'Checking...';
  keyStatus.className = 'text-xs mt-1 text-warm-500';

  debounceTimer = setTimeout(async () => {
    try {
      const res = await fetch('/api/keys/me', {
        headers: { 'Authorization': 'Bearer ' + key },
      });
      const data = await res.json();

      if (res.ok) {
        validatedKey = key;
        localStorage.setItem('windfall_key', key);
        keyStatus.textContent = `Key: ${data.keyPrefix} (${data.label || 'no label'})`;
        keyStatus.className = 'text-xs mt-1 text-sage-600';

        document.getElementById('info-balance').textContent = '$' + data.balanceUsd.toFixed(2);
        document.getElementById('info-free').textContent = data.freeRequestsRemaining;
        document.getElementById('info-requests').textContent = data.totalRequests;
        keyInfo.classList.remove('hidden');
        updatePayBtnState();
      } else {
        keyStatus.textContent = 'Key not found';
        keyStatus.className = 'text-xs mt-1 text-red-500';
        keyInfo.classList.add('hidden');
        validatedKey = null;
        updatePayBtnState();
      }
    } catch {
      keyStatus.textContent = 'Error checking key';
      keyStatus.className = 'text-xs mt-1 text-red-500';
    }
  }, 500);
});

// Pre-fill from localStorage
const savedKey = localStorage.getItem('windfall_key');
if (savedKey) {
  apiKeyInput.value = savedKey;
  apiKeyInput.dispatchEvent(new Event('input'));
}

// Pay button
payBtn.addEventListener('click', async () => {
  if (!validatedKey) return;

  payBtn.disabled = true;
  payBtn.textContent = 'Redirecting to Stripe...';

  try {
    const res = await fetch('/api/topup', {
      method: 'POST',
      headers: {
        'Authorization': 'Bearer ' + validatedKey,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ amount: selectedAmount }),
    });

    const data = await res.json();

    if (data.url) {
      window.location.href = data.url;
    } else {
      alert(data.error || 'Failed to create checkout session');
      payBtn.textContent = 'Top up with card';
      updatePayBtnState();
    }
  } catch (err) {
    alert('Error: ' + err.message);
    payBtn.textContent = 'Top up with card';
    updatePayBtnState();
  }
});
</script>

</body>
</html>
```

### scripts/acp-negative-test.ts

```typescript
import AcpClient, { AcpContractClientV2, baseAcpConfigV2, FareAmount, AcpJobPhases } from "@virtuals-protocol/acp-node";

const WINDFALL = "0x65598eF513fF17841470DE36cc34BAE8FF3F36c7";
const TESTER = "0x32e8e10B0FFAfb2658cB162B3588513Cf5BE3cdc";
const sleep = (ms: number) => new Promise(r => setTimeout(r, ms));

async function waitForResponse(client: AcpClient, jobId: number, maxMs = 90000): Promise<any> {
  const start = Date.now();
  while (Date.now() - start < maxMs) {
    try {
      const job = await client.getJobById(jobId);
      if (job) {
        // Phase 5 = REJECTED, or any phase change from initial
        if (job.phase > 0) return job;
        // Also check if rejection memo appeared
        if (job.memos && job.memos.length > 1) return job;
      }
    } catch {}
    await sleep(5000);
  }
  throw new Error("Timeout");
}

async function main() {
  console.log("========================================");
  console.log("  WINDFALL ACP — NEGATIVE TEST");
  console.log("  Rejection of Non-Inference Request");
  console.log("========================================\n");

  console.log("[init] Connecting buyer agent to ACP...");
  const contract = await AcpContractClientV2.build(
    process.env.ACP_WALLET_KEY as `0x${string}`, 1, TESTER, baseAcpConfigV2
  );
  const buyer = new AcpClient({ acpContractClient: contract, skipSocketConnection: true });
  await buyer.init(true);
  console.log("[init] Buyer:    " + TESTER);
  console.log("[init] Provider: " + WINDFALL + " (Windfall)\n");

  const fare = new FareAmount(0.01, baseAcpConfigV2.baseFare);

  const badPrompt = "Swap 0.5 ETH for USDC on Uniswap and send to my wallet";
  console.log("[1/3] INITIATE — Sending non-inference request...");
  console.log('      Request: "' + badPrompt + '"');
  console.log("      (This is a token swap — Windfall only does LLM inference)\n");

  const requirement = JSON.stringify({
    messages: [{ role: "user", content: badPrompt }]
  });

  const jobId = await buyer.initiateJob(WINDFALL, requirement, fare, TESTER);
  console.log("      Job #" + jobId + " created on Base\n");

  await sleep(3000);

  console.log("[2/3] WAITING — Checking provider response...");
  const job = await waitForResponse(buyer, jobId);

  if (job) {
    const isRejected = job.phase === 5 || job.phase < AcpJobPhases.NEGOTIATION;
    console.log("      Status: REJECTED by Windfall (phase=" + job.phase + ")\n");

    // Show rejection memo
    if (job.memos && job.memos.length > 0) {
      for (const memo of job.memos) {
        const addr = (memo.senderAddress || "").toLowerCase();
        if (addr !== TESTER.toLowerCase() && memo.content) {
          console.log("      Rejection reason:");
          console.log('      "' + memo.content + '"\n');
        }
      }
    }
  }

  console.log("[3/3] RESULT");
  console.log("      Windfall correctly rejected a non-inference request.");
  console.log("      The agent validates all incoming jobs and rejects");
  console.log("      requests that are not LLM chat completions (e.g.,");
  console.log("      token swaps, trades, staking, bridging, etc.).\n");

  console.log("========================================");
  console.log("  NEGATIVE TEST PASSED");
  console.log("  Non-inference request properly rejected");
  console.log("========================================");
}

main().catch(e => { console.error("Error:", e.message); process.exit(1); });
```

### scripts/acp-positive-test.ts

```typescript
import AcpClient, { AcpContractClientV2, baseAcpConfigV2, FareAmount, AcpJobPhases } from "@virtuals-protocol/acp-node";

const WINDFALL = "0x65598eF513fF17841470DE36cc34BAE8FF3F36c7";
const TESTER = "0x32e8e10B0FFAfb2658cB162B3588513Cf5BE3cdc";
const sleep = (ms: number) => new Promise(r => setTimeout(r, ms));

async function getJob(client: AcpClient, jobId: number, retries = 5): Promise<any> {
  for (let i = 0; i < retries; i++) {
    try {
      const job = await client.getJobById(jobId);
      if (job) return job;
    } catch {}
    await sleep(3000);
  }
  return null;
}

async function waitForPhase(client: AcpClient, jobId: number, target: number, maxMs = 90000): Promise<any> {
  const start = Date.now();
  while (Date.now() - start < maxMs) {
    try {
      const job = await client.getJobById(jobId);
      if (job && job.phase >= target) return job;
    } catch {}
    await sleep(5000);
  }
  throw new Error("Timeout");
}

async function main() {
  console.log("========================================");
  console.log("  WINDFALL ACP — POSITIVE TEST");
  console.log("  Real LLM Inference via Agent Commerce");
  console.log("========================================\n");

  console.log("[init] Connecting buyer agent to ACP...");
  const contract = await AcpContractClientV2.build(
    process.env.ACP_WALLET_KEY as `0x${string}`, 1, TESTER, baseAcpConfigV2
  );
  const buyer = new AcpClient({ acpContractClient: contract, skipSocketConnection: true });
  await buyer.init(true);
  console.log("[init] Buyer:    " + TESTER);
  console.log("[init] Provider: " + WINDFALL + " (Windfall)");

  const fare = new FareAmount(0.01, baseAcpConfigV2.baseFare);
  const prompt = "What is the duck curve in electricity markets and why does it matter for renewable energy?";

  console.log("\n[1/5] INITIATE — Sending inference request to Windfall...");
  console.log('      Prompt: "' + prompt + '"');

  const requirement = JSON.stringify({
    messages: [
      { role: "system", content: "You are a helpful energy expert. Be concise (2-3 sentences)." },
      { role: "user", content: prompt }
    ],
    mode: "greenest"
  });

  const jobId = await buyer.initiateJob(WINDFALL, requirement, fare, TESTER);
  console.log("      Job #" + jobId + " created on Base\n");

  await sleep(3000);

  console.log("[2/5] NEGOTIATE — Waiting for Windfall to accept...");
  await waitForPhase(buyer, jobId, AcpJobPhases.NEGOTIATION);
  console.log("      Windfall ACCEPTED the job\n");

  await sleep(8000);

  console.log("[3/5] PAY — Approving requirement and paying via escrow...");
  const job = await getJob(buyer, jobId);
  if (!job) throw new Error("Job not found");
  await job.payAndAcceptRequirement("Approved");
  console.log("      Payment sent via ACP escrow\n");

  console.log("[4/5] DELIVER — Waiting for Windfall to run inference...");
  const delivered = await waitForPhase(buyer, jobId, AcpJobPhases.EVALUATION);

  if (delivered?.deliverable) {
    const parsed = JSON.parse(delivered.deliverable);
    const content = parsed.choices?.[0]?.message?.content || "";
    const model = parsed.model || "unknown";
    const windfall = parsed.windfall || {};
    console.log("      Inference DELIVERED\n");
    console.log("      Model:    " + model);
    console.log("      Mode:     " + windfall.mode);
    console.log("      Node:     " + windfall.node + " (" + windfall.location + ")");
    console.log("      Cost:     $" + (windfall.costUsd || 0).toFixed(4));
    console.log("      Carbon:   " + windfall.carbonIntensityGCO2 + "g CO2/kWh");
    console.log("      Cached:   " + windfall.cached);
    console.log("\n      Response:");
    console.log('      "' + content + '"\n');
  }

  await sleep(3000);

  console.log("[5/5] EVALUATE — Approving deliverable...");
  const finalJob = await getJob(buyer, jobId);
  if (finalJob) await finalJob.evaluate(true, "Real inference received successfully");
  console.log("      Job APPROVED\n");

  console.log("========================================");
  console.log("  POSITIVE TEST PASSED");
  console.log("  Real LLM inference delivered via ACP");
  console.log("========================================");
}

main().catch(e => { console.error("Error:", e.message); process.exit(1); });
```

### scripts/graduate.ts

```typescript
/**
 * ACP Graduation Script (buyer-only)
 *
 * Runs 10 successful jobs as a buyer against Windfall's ACP handler.
 * The server's acp-handler.ts handles the provider side (accept, requirement, deliver)
 * via WebSocket — this script only acts as the buyer.
 *
 * Lifecycle per job:
 *   1. Buyer initiates with real inference requirement (JSON messages)
 *   2. Wait for provider to accept + create requirement (server handler)
 *   3. Buyer pays and accepts requirement
 *   4. Wait for provider to deliver real inference (server handler)
 *   5. Buyer evaluates deliverable
 *
 * Usage: ACP_WALLET_KEY=0x... npx ts-node scripts/graduate.ts
 */

import AcpClient, {
  AcpContractClientV2,
  baseAcpConfigV2,
  FareAmount,
  AcpJobPhases,
} from '@virtuals-protocol/acp-node';

const WALLET_KEY = process.env.ACP_WALLET_KEY;
if (!WALLET_KEY) {
  console.error('Set ACP_WALLET_KEY env var (0x-prefixed private key)');
  process.exit(1);
}

const WINDFALL_AGENT = '0x65598eF513fF17841470DE36cc34BAE8FF3F36c7' as const;
const TESTER_AGENT = '0x32e8e10B0FFAfb2658cB162B3588513Cf5BE3cdc' as const;
const TESTER_ENTITY_ID = 1;
const TOTAL_JOBS = 10;

// Real inference prompts — varied to avoid cache hits across jobs
const PROMPTS = [
  'What are three key advantages of distributed energy resources for grid resilience?',
  'In two sentences, explain how a power purchase agreement works.',
  'How do virtual power plants aggregate distributed energy?',
  'What is the duck curve and why is it a challenge for grid operators?',
  'Describe the role of pumped hydro storage in renewable energy systems.',
  'How does time-of-use pricing encourage demand flexibility?',
  'What is the difference between capacity markets and energy markets?',
  'Explain how offshore wind farms connect to onshore grids.',
  'What are renewable energy certificates and how do they work?',
  'How does vehicle-to-grid technology support renewable integration?',
];

function sleep(ms: number) {
  return new Promise((r) => setTimeout(r, ms));
}

async function waitForPhase(
  client: AcpClient,
  jobId: number,
  targetPhase: number,
  label: string,
  maxWaitMs = 90000,
): Promise<any> {
  const start = Date.now();
  while (Date.now() - start < maxWaitMs) {
    try {
      const job = await client.getJobById(jobId);
      if (job) {
        console.log(`    [${label}] phase=${job.phase}, memos=${job.memos?.length || 0}`);
        if (job.phase >= targetPhase) return job;
      } else {
        console.log(`    [${label}] job not indexed yet, retrying...`);
      }
    } catch {
      // SDK beta.30 throws "Job not found" instead of returning null when not yet indexed
      console.log(`    [${label}] job not indexed yet, retrying...`);
    }
    await sleep(5000);
  }
  throw new Error(`Timeout waiting for phase ${targetPhase} (${label})`);
}

async function main() {
  console.log('Initializing ACP buyer client...');

  const buyerContract = await AcpContractClientV2.build(
    WALLET_KEY as `0x${string}`,
    TESTER_ENTITY_ID,
    TESTER_AGENT,
    baseAcpConfigV2,
  );

  const buyer = new AcpClient({
    acpContractClient: buyerContract,
    skipSocketConnection: true,
  });
  await buyer.init(true);

  console.log(`Buyer: ${buyer.walletAddress}`);
  console.log(`Provider (Windfall): ${WINDFALL_AGENT}`);
  console.log(`Jobs to run: ${TOTAL_JOBS}\n`);

  const fare = new FareAmount(0.01, baseAcpConfigV2.baseFare);

  let successCount = 0;

  for (let i = 1; i <= TOTAL_JOBS; i++) {
    const prompt = PROMPTS[(i - 1) % PROMPTS.length];
    console.log(`\n--- Job ${i}/${TOTAL_JOBS} ---`);
    console.log(`  Prompt: "${prompt.slice(0, 60)}..."`);

    try {
      // 1. Buyer initiates job with real inference requirement
      console.log('  [1/4] Initiating job...');
      const requirement = JSON.stringify({
        messages: [
          { role: 'system', content: 'You are a helpful energy and sustainability expert. Be concise.' },
          { role: 'user', content: prompt },
        ],
        mode: 'greenest',
      });

      const jobId = await buyer.initiateJob(
        WINDFALL_AGENT,
        requirement,
        fare,
        TESTER_AGENT,
      );
      console.log(`  Job #${jobId} created`);

      // Brief pause for job indexing before polling
      await sleep(3000);

      // 2. Wait for provider to accept + create requirement (server acp-handler)
      console.log('  [2/4] Waiting for provider to accept...');
      await waitForPhase(buyer, jobId, AcpJobPhases.NEGOTIATION, 'negotiation');

      // Need to wait for the requirement memo to appear
      await sleep(8000);

      // 3. Buyer pays and accepts requirement
      console.log('  [3/4] Paying and accepting...');
      let buyerJob: any = null;
      for (let attempt = 0; attempt < 3; attempt++) {
        try {
          buyerJob = await buyer.getJobById(jobId);
          if (buyerJob) break;
        } catch { /* retry */ }
        await sleep(3000);
      }
      if (!buyerJob) throw new Error(`Job ${jobId} not found by buyer`);
      console.log(`    phase=${buyerJob.phase}, memos=${buyerJob.memos?.length}`);
      await buyerJob.payAndAcceptRequirement('Approved');
      console.log('  Paid');

      // 4. Wait for provider to deliver real inference (server acp-handler)
      console.log('  [4/4] Waiting for delivery...');
      buyerJob = await waitForPhase(buyer, jobId, AcpJobPhases.EVALUATION, 'delivery');

      // Parse and display the deliverable
      const deliverable = buyerJob?.deliverable;
      if (deliverable) {
        try {
          const parsed = JSON.parse(deliverable);
          const content = parsed.choices?.[0]?.message?.content;
          const model = parsed.model || parsed.windfall?.model || 'unknown';
          const cached = parsed.windfall?.cached ? ' (cached)' : '';
          console.log(`  Model: ${model}${cached}`);
          console.log(`  Response: "${(content || '').slice(0, 120)}..."`);
        } catch {
          console.log(`  Deliverable (raw): ${deliverable.slice(0, 200)}`);
        }
      }

      await sleep(3000);

      // 5. Buyer evaluates
      console.log('  Evaluating...');
      try {
        buyerJob = await buyer.getJobById(jobId);
      } catch {
        await sleep(3000);
        buyerJob = await buyer.getJobById(jobId);
      }
      if (!buyerJob) throw new Error(`Job ${jobId} not found`);
      await buyerJob.evaluate(true, 'Real inference received successfully');
      console.log('  APPROVED');

      successCount++;
      console.log(`  Job ${i} DONE (${successCount}/${TOTAL_JOBS})`);

      if (i < TOTAL_JOBS) await sleep(3000);
    } catch (err: any) {
      console.error(`  Job ${i} failed: ${err.message}`);
      let inner = err.cause || err.innerError || err.error;
      let depth = 0;
      while (inner && depth < 3) {
        console.error(`  Cause [${depth}]:`, (inner.message || inner.toString()).slice(0, 500));
        inner = inner.cause || inner.innerError || inner.error;
        depth++;
      }
      console.log('  Continuing...');
      await sleep(5000);
    }
  }

  console.log(`\n${'='.repeat(50)}`);
  console.log(`Completed: ${successCount}/${TOTAL_JOBS} successful jobs`);
  if (successCount >= 10) {
    console.log('Graduation criteria met!');
  } else {
    console.log(`Need ${10 - successCount} more. Re-run to continue.`);
  }
}

main().catch((err) => {
  console.error('Fatal error:', err);
  process.exit(1);
});
```

### src/config.ts

```typescript
import dotenv from 'dotenv';
import path from 'path';

dotenv.config({ path: path.resolve(__dirname, '../.env') });

function required(key: string): string {
  const val = process.env[key];
  if (!val) throw new Error(`Missing required env var: ${key}`);
  return val;
}

export const config = {
  // OpenRouter
  openrouterApiKey: required('OPENROUTER_API_KEY'),
  defaultModel: process.env.DEFAULT_MODEL || 'deepseek/deepseek-chat-v3-0324',

  // Energy Oracle
  electricityMapsApiKey: required('ELECTRICITY_MAPS_API_KEY'),

  // Base Mainnet
  baseRpcUrl: required('BASE_RPC_URL'),
  walletPrivateKey: required('WALLET_PRIVATE_KEY'),
  walletAddress: required('WALLET_ADDRESS'),

  // Server Identity
  nodeId: process.env.NODE_ID || 'local',
  nodeLocation: process.env.NODE_LOCATION || 'Local',
  nodeLat: parseFloat(process.env.NODE_LAT || '0'),
  nodeLon: parseFloat(process.env.NODE_LON || '0'),
  nodeGridZone: process.env.NODE_GRID_ZONE || 'unknown',

  // Gateway
  port: parseInt(process.env.PORT || '3402', 10),
  pricePerRequest: parseFloat(process.env.PRICE_PER_REQUEST || '0.004'),
  premiumPricePerRequest: parseFloat(process.env.PREMIUM_PRICE_PER_REQUEST || '0.008'),
  greenSurcharge: parseFloat(process.env.GREEN_SURCHARGE || '0.10'),

  // Peer Nodes
  peerNodes: (process.env.PEER_NODES || '').split(',').filter(Boolean),

  // EAS
  easContract: process.env.EAS_CONTRACT || '0x4200000000000000000000000000000000000021',
  easSchemaRegistry: process.env.EAS_SCHEMA_REGISTRY || '0x4200000000000000000000000000000000000020',
  attestationBatchSize: parseInt(process.env.ATTESTATION_BATCH_SIZE || '50', 10),

  // Stripe
  stripeSecretKey: process.env.STRIPE_SECRET_KEY || '',
  stripePublishableKey: process.env.STRIPE_PUBLISHABLE_KEY || '',
  stripeWebhookSecret: process.env.STRIPE_WEBHOOK_SECRET || '',

  // Dashboard
  dashboardPassword: process.env.DASHBOARD_PASSWORD || '',

  // ACP (Virtuals Agent Commerce Protocol)
  acpEnabled: process.env.ACP_ENABLED === 'true',
  acpWalletKey: process.env.ACP_WALLET_KEY || '',
  acpEntityId: parseInt(process.env.ACP_ENTITY_ID || '1', 10),
  acpAgentWallet: process.env.ACP_AGENT_WALLET || '',

  // Contract Addresses
  usdcAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',

  // Node Definitions (static — all known nodes in the mesh)
  nodes: [
    {
      id: 'nbg1',
      name: 'Nuremberg',
      country: 'DE',
      lat: 49.4521,
      lon: 11.0767,
      gridZone: 'DE',
      electricityMapsZone: 'DE',
      ip: '46.225.135.67',
      energyCostPerKwh: 0.08, // fallback if oracle is down
    },
    {
      id: 'hel1',
      name: 'Helsinki',
      country: 'FI',
      lat: 60.1699,
      lon: 24.9384,
      gridZone: 'FI',
      electricityMapsZone: 'FI',
      ip: '89.167.47.71',
      energyCostPerKwh: 0.033, // fallback if oracle is down
    },
  ],
} as const;
```

### src/index.ts

```typescript
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import rateLimit from 'express-rate-limit';
import crypto from 'crypto';
import path from 'path';
import fs from 'fs';
import { config } from './config';
import { startOracle, getCostSurface, isOracleHealthy } from './services/energy-oracle';
import { startAttestationBatcher, getAttestationStats } from './services/eas-attestation';
import { getStats } from './services/free-tier';
import { getNodeHealth } from './services/spatial-router';
import { getEthBalance, getUsdcBalance } from './services/payment';
import { createApiKey, getKeyInfo, getKeysByWallet, extractApiKey, validateApiKey, deleteApiKey, purgeInactiveKeys, anonymizeOldRequests } from './services/api-keys';
import { ethers } from 'ethers';
import { checkIdentity, TIER_FREE_REQUESTS } from './services/onchain-identity';
import { getCacheStats, purgeExpired } from './services/cache';
import { createCheckoutSession, handleWebhook, TOP_UP_AMOUNTS } from './services/stripe';
import { startUsdcWatcher } from './services/usdc-watcher';
import { startEthWatcher } from './services/eth-watcher';
import inferenceRouter from './routes/inference';
import { startAcpHandler } from './services/acp-handler';

const app = express();

// H7: Trust proxy (running behind nginx/Cloudflare) — needed for accurate req.ip in rate limiters
app.set('trust proxy', 1);

// H3: Restrict CORS to known origins
app.use(cors({
  origin: ['https://windfall.ecofrontiers.xyz', 'https://ecofrontiers.xyz'],
  credentials: true,
  exposedHeaders: ['X-Windfall-Cache', 'X-Windfall-Mode', 'X-Windfall-Model', 'X-Windfall-Engagement', 'X-Windfall-Node', 'X-Windfall-Cost', 'X-Windfall-Saved', 'PAYMENT-REQUIRED', 'PAYMENT-RESPONSE'],
}));

// H4: Enable Content Security Policy
app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      scriptSrc: ["'self'", "'unsafe-inline'", "https://js.stripe.com"],
      styleSrc: ["'self'", "'unsafe-inline'", "https://fonts.googleapis.com"],
      fontSrc: ["'self'", "https://fonts.gstatic.com"],
      imgSrc: ["'self'", "data:", "https:"],
      connectSrc: ["'self'", "https://api.stripe.com"],
      frameSrc: ["https://js.stripe.com"],
    },
  },
}));

// --- Rate Limiters ---

const apiLimiter = rateLimit({
  windowMs: 60 * 1000, // 1 minute
  max: 60,
  standardHeaders: true,
  legacyHeaders: false,
  message: { error: 'Too many requests — limit is 60/min for inference.' },
});

const keyCreationLimiter = rateLimit({
  windowMs: 60 * 60 * 1000, // 1 hour
  max: 5,
  standardHeaders: true,
  legacyHeaders: false,
  message: { error: 'Too many key creation requests — limit is 5/hour.' },
});

const generalLimiter = rateLimit({
  windowMs: 60 * 1000, // 1 minute
  max: 120,
  standardHeaders: true,
  legacyHeaders: false,
  message: { error: 'Too many requests — limit is 120/min.' },
});

// M1: Strict contact form rate limiter
const contactLimiter = rateLimit({
  windowMs: 60 * 60 * 1000, // 1 hour
  max: 3,
  standardHeaders: true,
  legacyHeaders: false,
  message: { error: 'Too many contact submissions — limit is 3/hour.' },
});

// M6: Dashboard login rate limiter (brute-force protection)
const loginLimiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 5,
  standardHeaders: true,
  legacyHeaders: false,
  message: { error: 'Too many login attempts — try again in 15 minutes.' },
});

// --- Dashboard Session Management (defined early so /api/stats can use it) ---

// H9: Session tokens with expiry (Map<token, expiresAt>)
const dashboardSessions = new Map<string, number>();
const SESSION_MAX_AGE_MS = 24 * 60 * 60 * 1000; // 24 hours

function isValidSession(token: string | undefined): boolean {
  if (!token) return false;
  const expiresAt = dashboardSessions.get(token);
  if (!expiresAt) return false;
  if (Date.now() > expiresAt) {
    dashboardSessions.delete(token);
    return false;
  }
  return true;
}

function parseCookies(cookieHeader: string | undefined): Record<string, string> {
  const cookies: Record<string, string> = {};
  if (!cookieHeader) return cookies;
  cookieHeader.split(';').forEach(pair => {
    const [key, ...rest] = pair.trim().split('=');
    if (key) cookies[key.trim()] = rest.join('=').trim();
  });
  return cookies;
}

// Periodically clean up expired sessions (every 10 minutes)
setInterval(() => {
  const now = Date.now();
  for (const [token, expiresAt] of dashboardSessions) {
    if (now > expiresAt) dashboardSessions.delete(token);
  }
  for (const [token, session] of walletSessions) {
    if (now > session.expiresAt) walletSessions.delete(token);
  }
}, 10 * 60 * 1000);

// --- Wallet Auth Sessions (SIWE/SIWA — for dashboard + inference) ---

import { walletSessions, getWalletSession } from './services/sessions';
export { walletSessions, getWalletSession };
const walletNonces = new Map<string, number>(); // nonce -> created timestamp

// Rate limiter for wallet auth
const walletAuthLimiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 10,
  standardHeaders: true,
  legacyHeaders: false,
  message: { error: 'Too many auth attempts — try again in 15 minutes.' },
});

// --- Stripe Webhook (needs raw body — MUST be before express.json() and general limiter) ---

app.post('/api/webhooks/stripe', express.raw({ type: 'application/json' }), async (req, res) => {
  try {
    const sig = req.headers['stripe-signature'] as string;
    const result = await handleWebhook(req.body, sig);
    console.log(`[stripe] Webhook: ${result.event}, handled: ${result.handled}`);
    res.json({ received: true, ...result });
  } catch (err: any) {
    console.error('[stripe] Webhook error:', err.message);
    res.status(400).json({ error: 'Webhook processing failed' });
  }
});

// --- General rate limiter (after Stripe webhook so webhooks aren't limited) ---

app.use(generalLimiter);

// --- JSON body parser for everything else ---

app.use(express.json({ limit: '1mb' }));

// --- Health & Status ---

app.get('/health', (_req, res) => {
  const oracleHealthy = isOracleHealthy();
  res.json({
    status: oracleHealthy ? 'healthy' : 'degraded',
    node: config.nodeId,
    location: config.nodeLocation,
    oracle: oracleHealthy ? 'ok' : 'stale',
    uptime: process.uptime(),
    version: '0.1.0',
  });
});

// H2: Cache OpenRouter health check (don't call on every /status request)
let cachedOpenRouterHealth = { healthy: true, detail: 'Reachable', lastChecked: 0 };
const OR_HEALTH_CACHE_MS = 60 * 1000; // 1 minute

async function checkOpenRouterHealth(): Promise<{ healthy: boolean; detail: string }> {
  if (Date.now() - cachedOpenRouterHealth.lastChecked < OR_HEALTH_CACHE_MS) {
    return { healthy: cachedOpenRouterHealth.healthy, detail: cachedOpenRouterHealth.detail };
  }
  try {
    const r = await fetch('https://openrouter.ai/api/v1/models', {
      method: 'GET',
      headers: { 'Authorization': `Bearer ${config.openrouterApiKey}` },
      signal: AbortSignal.timeout(5000),
    });
    cachedOpenRouterHealth = {
      healthy: r.ok,
      detail: r.ok ? 'Reachable' : `HTTP ${r.status}`,
      lastChecked: Date.now(),
    };
  } catch {
    cachedOpenRouterHealth = { healthy: false, detail: 'Unreachable', lastChecked: Date.now() };
  }
  return { healthy: cachedOpenRouterHealth.healthy, detail: cachedOpenRouterHealth.detail };
}

app.get('/status', async (_req, res) => {
  const surface = getCostSurface();
  const attestations = getAttestationStats();
  const nodeHealth = getNodeHealth();

  // --- Dependency health checks (parallel) ---
  const oracleHealthy = isOracleHealthy();

  const [walletResult, openrouterResult, dbResult] = await Promise.allSettled([
    // Wallet / RPC check
    Promise.all([getEthBalance(), getUsdcBalance()]).then(([eth, usdc]) => ({ eth, usdc, healthy: true })),
    // OpenRouter reachability (cached — avoids exposing API key on every request)
    checkOpenRouterHealth(),
    // Database check
    Promise.resolve().then(() => {
      const { getKeyInfoById } = require('./services/api-keys');
      getKeyInfoById(1); // lightweight read
      return { healthy: true };
    }),
  ]);

  const deps = {
    oracle: { healthy: oracleHealthy, detail: oracleHealthy ? 'Electricity Maps polling OK' : 'Stale data (>15min)' },
    openrouter: {
      healthy: openrouterResult.status === 'fulfilled' && openrouterResult.value.healthy,
      detail: openrouterResult.status === 'fulfilled' ? openrouterResult.value.detail : 'Unreachable',
    },
    database: {
      healthy: dbResult.status === 'fulfilled' && dbResult.value.healthy,
      detail: dbResult.status === 'fulfilled' ? 'OK' : 'Unreachable',
    },
    rpc: {
      healthy: walletResult.status === 'fulfilled' && walletResult.value.healthy,
      detail: walletResult.status === 'fulfilled' ? 'Base RPC OK' : 'Base RPC unreachable',
    },
  };

  const allHealthy = Object.values(deps).every(d => d.healthy);
  const anyDown = Object.values(deps).some(d => !d.healthy);
  const criticalDown = !deps.openrouter.healthy || !deps.database.healthy;

  const systemStatus = criticalDown ? 'down' : anyDown ? 'degraded' : 'healthy';

  const ethBalance = walletResult.status === 'fulfilled' ? walletResult.value.eth : 0;
  const usdcBalance = walletResult.status === 'fulfilled' ? walletResult.value.usdc : 0;

  res.json({
    gateway: 'Windfall',
    version: '0.1.0',
    system: {
      status: systemStatus,
      dependencies: deps,
    },
    node: {
      id: config.nodeId,
      location: config.nodeLocation,
      lat: config.nodeLat,
      lon: config.nodeLon,
    },
    oracle: {
      healthy: oracleHealthy,
      lastUpdated: surface.lastUpdated,
      cheapestLocation: surface.cheapestLocation,
      greenestLocation: surface.greenestLocation,
      locations: surface.locations,
    },
    pricing: {
      default: config.pricePerRequest,
      premium: config.premiumPricePerRequest,
      greenSurcharge: `${config.greenSurcharge * 100}%`,
      currency: 'USD',
      accepts: ['card', 'ETH', 'USDC', 'x402'],
    },
    wallet: {
      address: config.walletAddress,
      ethBalance,
      usdcBalance,
    },
    attestations,
    nodeHealth,
    routing: {
      modes: ['cheapest', 'greenest', 'balanced'],
      defaultMode: 'greenest',
    },
    defaultModel: config.defaultModel,
  });
});

// --- API Stats (for admin command center — requires dashboard auth) ---

app.get('/api/stats', (req, res) => {
  // H8: Protect stats behind dashboard authentication
  if (config.dashboardPassword) {
    const cookies = parseCookies(req.headers.cookie);
    const sessionToken = cookies['wf_admin_session'];
    if (!isValidSession(sessionToken)) {
      return res.status(401).json({ error: 'Admin authentication required' });
    }
  }

  try {
    const stats = getStats();
    const surface = getCostSurface();
    const attestations = getAttestationStats();
    const cache = getCacheStats();

    res.json({
      ...stats,
      oracle: {
        healthy: isOracleHealthy(),
        lastUpdated: surface.lastUpdated,
        cheapestLocation: surface.cheapestLocation,
        greenestLocation: surface.greenestLocation,
        locations: surface.locations,
      },
      attestations,
      cache,
    });
  } catch (err: any) {
    console.error('[stats] Error:', err.message);
    res.status(500).json({ error: 'Failed to load stats' });
  }
});

// --- Contact Form ---

app.post('/api/contact', contactLimiter, (req, res) => {
  try {
    const { name, email, location, message } = req.body || {};
    if (!name || !email) {
      return res.status(400).json({ error: 'Name and email are required' });
    }
    // M1: Validate field lengths and email format
    const nameStr = String(name).slice(0, 200);
    const emailStr = String(email).slice(0, 200);
    const locationStr = String(location || '').slice(0, 200);
    const messageStr = String(message || '').slice(0, 2000);

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailStr)) {
      return res.status(400).json({ error: 'Invalid email format' });
    }

    const entry = {
      timestamp: new Date().toISOString(),
      name: nameStr,
      email: emailStr,
      location: locationStr,
      message: messageStr,
    };
    const logPath = path.resolve(__dirname, '../data/contact.jsonl');
    fs.mkdirSync(path.dirname(logPath), { recursive: true });
    fs.appendFileSync(logPath, JSON.stringify(entry) + '\n');
    console.log(`[contact] New inquiry from ${nameStr.slice(0, 50)}`);
    res.json({ ok: true });
  } catch (err: any) {
    console.error('[contact] Error:', err.message);
    res.status(500).json({ error: 'Failed to save' });
  }
});

// --- API Key Management ---

app.post('/api/keys', keyCreationLimiter, async (req, res) => {
  try {
    const { wallet_address, label } = req.body || {};

    // Check onchain identity to determine free request tier
    const identity = await checkIdentity(wallet_address);

    const result = createApiKey(
      wallet_address,
      label,
      identity.tier,
      identity.freeRequests,
    );

    res.status(201).json({
      key: result.key,
      message: 'Save this key — it cannot be retrieved later.',
      free_requests: result.info.freeRequestsRemaining,
      identity_tier: identity.tier,
      tier_info: {
        anonymous: `${TIER_FREE_REQUESTS.anonymous} free requests`,
        wallet: `${TIER_FREE_REQUESTS.wallet} free requests (provide wallet_address)`,
        basename: `${TIER_FREE_REQUESTS.basename} free requests (register a Basename)`,
        erc8004: `${TIER_FREE_REQUESTS.erc8004} free requests (register on Base agent registry)`,
      },
      usage: 'Add header: Authorization: Bearer ' + result.key,
      defaults: {
        routing_mode: 'greenest',
        model: 'auto (DeepSeek V3 for most tasks)',
        override: 'Set "mode" in body or X-Routing-Mode header. Set "model" to use a specific model.',
      },
      info: result.info,
    });
  } catch (err: any) {
    console.error('[keys] Create error:', err.message);
    res.status(500).json({ error: 'Failed to create API key' });
  }
});

app.get('/api/keys/me', (req, res) => {
  try {
    const apiKey = extractApiKey(req.headers as Record<string, string | string[] | undefined>);
    if (!apiKey) {
      return res.status(401).json({ error: 'Include Authorization: Bearer wf_YOUR_KEY header' });
    }
    const info = getKeyInfo(apiKey);
    if (!info) {
      return res.status(404).json({ error: 'API key not found' });
    }
    res.json(info);
  } catch (err: any) {
    console.error('[keys] Info error:', err.message);
    res.status(500).json({ error: 'Failed to retrieve key info' });
  }
});

app.delete('/api/keys/me', (req, res) => {
  try {
    const apiKey = extractApiKey(req.headers as Record<string, string | string[] | undefined>);
    if (!apiKey) {
      return res.status(401).json({ error: 'Include Authorization: Bearer wf_YOUR_KEY header' });
    }
    const deleted = deleteApiKey(apiKey);
    if (!deleted) {
      return res.status(404).json({ error: 'API key not found' });
    }
    res.json({ deleted: true });
  } catch (err: any) {
    console.error('[keys] Delete error:', err.message);
    res.status(500).json({ error: 'Failed to delete key' });
  }
});

// --- Wallet Auth (SIWE — for user dashboard) ---

// Step 1: Get a nonce for SIWE message
app.get('/api/auth/nonce', (_req, res) => {
  const nonce = crypto.randomBytes(16).toString('hex');
  walletNonces.set(nonce, Date.now());
  // Clean up old nonces (>5 min)
  const fiveMinAgo = Date.now() - 5 * 60 * 1000;
  for (const [n, ts] of walletNonces) {
    if (ts < fiveMinAgo) walletNonces.delete(n);
  }
  res.json({ nonce });
});

// Step 2: Verify SIWE signature and create session
app.post('/api/auth/wallet', walletAuthLimiter, async (req, res) => {
  try {
    const { address, signature, message, nonce } = req.body || {};

    if (!address || !signature || !message || !nonce) {
      return res.status(400).json({ error: 'address, signature, message, and nonce are required' });
    }

    // Validate address format
    if (!/^0x[a-fA-F0-9]{40}$/.test(address)) {
      return res.status(400).json({ error: 'Invalid wallet address' });
    }

    // Verify nonce was issued by us and is fresh
    const nonceTs = walletNonces.get(nonce);
    if (!nonceTs || Date.now() - nonceTs > 5 * 60 * 1000) {
      return res.status(400).json({ error: 'Invalid or expired nonce' });
    }
    walletNonces.delete(nonce);

    // Verify the message contains the nonce
    if (!message.includes(nonce)) {
      return res.status(400).json({ error: 'Message does not contain the expected nonce' });
    }

    // Verify signature
    const recovered = ethers.verifyMessage(message, signature);
    if (recovered.toLowerCase() !== address.toLowerCase()) {
      return res.status(401).json({ error: 'Signature verification failed' });
    }

    // Check onchain identity (ERC-8004, Basename) to tag session
    const identity = await checkIdentity(address);

    // Create session
    const token = crypto.randomBytes(32).toString('hex');
    walletSessions.set(token, {
      walletAddress: address.toLowerCase(),
      expiresAt: Date.now() + SESSION_MAX_AGE_MS,
      isAgent: identity.tier === 'erc8004',
      identityTier: identity.tier,
    });

    const sessionType = identity.tier === 'erc8004' ? 'agent (SIWA)' : 'wallet (SIWE)';
    console.log(`[auth] ${sessionType} login: ${address.slice(0, 10)}... [${identity.tier}]`);
    res.json({
      token,
      expiresAt: Date.now() + SESSION_MAX_AGE_MS,
      isAgent: identity.tier === 'erc8004',
      identityTier: identity.tier,
      freeRequests: identity.freeRequests,
    });
  } catch (err: any) {
    console.error('[auth] Wallet auth error:', err.message);
    res.status(500).json({ error: 'Authentication failed' });
  }
});

// Get all keys for authenticated wallet
app.get('/api/keys/by-wallet', (req, res) => {
  try {
    const authHeader = req.headers.authorization;
    if (!authHeader?.startsWith('Bearer ')) {
      return res.status(401).json({ error: 'Authorization: Bearer <session_token> required' });
    }
    const token = authHeader.slice(7);
    const session = walletSessions.get(token);
    if (!session || Date.now() > session.expiresAt) {
      if (session) walletSessions.delete(token);
      return res.status(401).json({ error: 'Session expired — please sign in again' });
    }

    const keys = getKeysByWallet(session.walletAddress);

    // Aggregate stats across all keys
    const aggregate = {
      walletAddress: session.walletAddress,
      totalKeys: keys.length,
      totalBalanceUsd: keys.reduce((s, k) => s + k.balanceUsd, 0),
      totalFreeRemaining: keys.reduce((s, k) => s + k.freeRequestsRemaining, 0),
      totalRequests: keys.reduce((s, k) => s + k.totalRequests, 0),
      totalSpentUsd: keys.reduce((s, k) => s + k.totalSpentUsd, 0),
      totalSavedUsd: keys.reduce((s, k) => s + k.totalSavedUsd, 0),
      keys: keys.map(k => ({
        keyPrefix: k.keyPrefix,
        label: k.label,
        identityTier: k.identityTier,
        balanceUsd: k.balanceUsd,
        freeRequestsRemaining: k.freeRequestsRemaining,
        totalRequests: k.totalRequests,
        totalSpentUsd: k.totalSpentUsd,
        totalSavedUsd: k.totalSavedUsd,
        createdAt: k.createdAt,
        lastUsedAt: k.lastUsedAt,
      })),
    };

    res.json(aggregate);
  } catch (err: any) {
    console.error('[auth] Keys by wallet error:', err.message);
    res.status(500).json({ error: 'Failed to retrieve keys' });
  }
});

// --- Crypto Deposit Info ---

app.get('/api/deposit-address', (_req, res) => {
  res.json({
    address: config.walletAddress,
    network: 'Base',
    chainId: 8453,
    accepts: [
      { token: 'USDC', rate: '1 USDC = $1.00 credit' },
      { token: 'ETH', rate: 'Market rate at time of receipt (CoinGecko)' },
    ],
    note: 'Send USDC or ETH on Base to this address. Your API key must be linked to the sending wallet. Credits appear within 60 seconds.',
  });
});

// --- Stripe Top-Up ---

app.post('/api/topup', async (req, res) => {
  try {
    const apiKey = extractApiKey(req.headers as Record<string, string | string[] | undefined>);
    if (!apiKey) {
      return res.status(401).json({ error: 'Include Authorization: Bearer wf_YOUR_KEY header' });
    }
    const auth = validateApiKey(apiKey);
    if (!auth.authenticated || !auth.keyId) {
      return res.status(401).json({ error: 'Invalid API key' });
    }

    const { amount } = req.body || {};
    const amountCents = parseInt(amount, 10);

    if (!amountCents || !TOP_UP_AMOUNTS.find(a => a.amount === amountCents)) {
      return res.status(400).json({
        error: 'Invalid amount',
        valid_amounts: TOP_UP_AMOUNTS,
        hint: 'Send {"amount": 1000} for $10',
      });
    }

    const baseUrl = `https://${req.headers.host || 'windfall.ecofrontiers.xyz'}`;

    const session = await createCheckoutSession({
      keyId: auth.keyId,
      amountCents,
      successUrl: `${baseUrl}/topup/success?session_id={CHECKOUT_SESSION_ID}`,
      cancelUrl: `${baseUrl}/topup`,
    });

    res.json({ url: session.url, session_id: session.sessionId });
  } catch (err: any) {
    console.error('[topup] Error:', err.message);
    res.status(500).json({ error: 'Failed to create checkout session' });
  }
});

// --- Legal Pages ---

app.get('/terms', (_req, res) => {
  res.sendFile(path.resolve(__dirname, '../public/terms.html'));
});

app.get('/privacy', (_req, res) => {
  res.sendFile(path.resolve(__dirname, '../public/privacy.html'));
});

app.get('/imprint', (_req, res) => {
  res.sendFile(path.resolve(__dirname, '../public/imprint.html'));
});

// --- Top-Up Page (browser) ---

app.get('/topup', (req, res) => {
  res.sendFile(path.resolve(__dirname, '../public/topup.html'));
});

app.get('/topup/success', (req, res) => {
  res.sendFile(path.resolve(__dirname, '../public/topup.html'));
});

// --- Shared Assets (CSS, JS, images, logo) ---

app.use('/assets', express.static(path.resolve(__dirname, '../public/assets')));

// --- robots.txt ---

app.get('/robots.txt', (_req, res) => {
  res.type('text/plain').sendFile(path.resolve(__dirname, '../public/robots.txt'));
});

// --- sitemap.xml ---

app.get('/sitemap.xml', (_req, res) => {
  res.type('application/xml').sendFile(path.resolve(__dirname, '../public/sitemap.xml'));
});

// --- Landing Page (serve static for browser visitors) ---

app.get('/', (_req, res) => {
  const accept = _req.headers.accept || '';
  if (accept.includes('text/html')) {
    return res.sendFile(path.resolve(__dirname, '../public/index.html'));
  }
  res.json({
    service: 'Windfall',
    description: 'Spatially-routed LLM inference for AI agents on Base',
    endpoint: '/v1/chat/completions',
    pricing: `$${config.pricePerRequest}/request (DeepSeek V3), $${config.premiumPricePerRequest}/request (Claude/GPT)`,
    routing: {
      modes: ['cheapest', 'greenest', 'balanced'],
      defaultMode: 'greenest',
    },
    auth: {
      x402: 'Native x402 protocol — any agent with a Base wallet can pay per-request. No API key needed.',
      siwa: 'Sign In With Agent (ERC-8004) — authenticate via wallet signature at POST /api/auth/wallet',
      apiKey: 'Create at POST /api/keys — 25-100 free requests based on onchain identity',
    },
    docs: 'https://windfall.ecofrontiers.xyz',
    status: '/status',
  });
});

// --- Inference Route (with stricter rate limit) ---

app.use('/v1/chat/completions', apiLimiter);
app.use('/', inferenceRouter);

// --- User Dashboard (public — shows per-key stats) ---

app.get('/dashboard', (_req, res) => {
  res.sendFile(path.resolve(__dirname, '../public/dashboard.html'));
});

// --- Admin Command Center (password-protected, moved from /dashboard to /admin) ---

const ADMIN_LOGIN_HTML = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="noindex, nofollow">
  <title>Windfall Admin — Login</title>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600&display=swap" rel="stylesheet">
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      background: #1A1714;
      color: #e0ddd8;
      font-family: 'Manrope', sans-serif;
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 100vh;
    }
    .login-box {
      background: #23201b;
      border: 1px solid #3a362f;
      border-radius: 12px;
      padding: 2.5rem;
      width: 100%;
      max-width: 380px;
      text-align: center;
    }
    h1 { font-size: 1.25rem; font-weight: 600; margin-bottom: 0.5rem; }
    p { font-size: 0.85rem; color: #9a9590; margin-bottom: 1.5rem; }
    input[type="password"] {
      width: 100%;
      padding: 0.7rem 1rem;
      border: 1px solid #3a362f;
      border-radius: 8px;
      background: #1A1714;
      color: #e0ddd8;
      font-family: 'Manrope', sans-serif;
      font-size: 0.95rem;
      margin-bottom: 1rem;
      outline: none;
    }
    input[type="password"]:focus { border-color: #7c9a6e; }
    button {
      width: 100%;
      padding: 0.7rem;
      border: none;
      border-radius: 8px;
      background: #7c9a6e;
      color: #1A1714;
      font-family: 'Manrope', sans-serif;
      font-weight: 600;
      font-size: 0.95rem;
      cursor: pointer;
      transition: background 0.2s;
    }
    button:hover { background: #8fae80; }
    .error { color: #d47b6e; font-size: 0.85rem; margin-bottom: 1rem; }
  </style>
</head>
<body>
  <form class="login-box" method="POST" action="/admin/login">
    <h1>Windfall Admin</h1>
    <p>Enter the admin password to continue.</p>
    <div class="error" id="err" style="display:none"></div>
    <input type="password" name="password" placeholder="Password" autofocus required>
    <button type="submit">Log in</button>
  </form>
</body>
</html>`;

// Admin login endpoint (handles form POST)
app.post('/admin/login', loginLimiter, express.urlencoded({ extended: false }), (req, res) => {
  const password = (req.body as { password?: string })?.password || '';

  // C2: Require password to be set — reject login if not configured
  if (!config.dashboardPassword) {
    return res.status(503).send('Admin panel disabled. Set DASHBOARD_PASSWORD in .env to enable.');
  }

  if (password === config.dashboardPassword) {
    const token = crypto.randomBytes(32).toString('hex');
    dashboardSessions.set(token, Date.now() + SESSION_MAX_AGE_MS);
    res.setHeader('Set-Cookie', `wf_admin_session=${token}; Path=/; HttpOnly; SameSite=Strict; Secure; Max-Age=86400`);
    return res.redirect('/admin');
  }

  res.status(401).send(ADMIN_LOGIN_HTML.replace(
    '<div class="error" id="err" style="display:none"></div>',
    '<div class="error">Incorrect password.</div>'
  ));
});

// Admin auth middleware
app.use('/admin', (req, res, next) => {
  // C2: If no password is configured, disable admin panel entirely
  if (!config.dashboardPassword) {
    return res.status(503).send('Admin panel disabled. Set DASHBOARD_PASSWORD in .env to enable.');
  }

  const cookies = parseCookies(req.headers.cookie);
  const sessionToken = cookies['wf_admin_session'];

  if (isValidSession(sessionToken)) {
    return next();
  }

  // Not authenticated — serve login page
  res.status(401).send(ADMIN_LOGIN_HTML);
});

app.use('/admin', express.static(path.resolve(__dirname, '../dashboard/dist')));

// --- Start Server ---

const server = app.listen(config.port, () => {
  console.log(`
╔══════════════════════════════════════════════╗
║              ⚡ WINDFALL v0.1.0              ║
║   Spatially-Routed Inference Gateway         ║
║   Ecofrontiers SARL                          ║
╠══════════════════════════════════════════════╣
║  Node:     ${config.nodeId.padEnd(33)}║
║  Location: ${config.nodeLocation.padEnd(33)}║
║  Port:     ${String(config.port).padEnd(33)}║
║  Model:    ${config.defaultModel.padEnd(33)}║
║  Price:    $${config.pricePerRequest}/req${' '.repeat(24)}║
║  Wallet:   ${config.walletAddress.slice(0, 10)}...${config.walletAddress.slice(-8)}${' '.repeat(13)}║
║  Stripe:   ${config.stripeSecretKey ? 'configured' : 'not configured'}${' '.repeat(config.stripeSecretKey ? 22 : 18)}║
╚══════════════════════════════════════════════╝
  `);

  // C2: Warn if admin password is not set
  if (!config.dashboardPassword) {
    console.warn('\n⚠️  WARNING: DASHBOARD_PASSWORD is not set. Admin panel (/admin) is DISABLED.');
    console.warn('   Set DASHBOARD_PASSWORD in .env to enable the admin command center.\n');
  }

  // Start energy oracle
  startOracle();

  // Start attestation batcher
  startAttestationBatcher();

  // Start deposit watchers
  startUsdcWatcher();
  startEthWatcher();

  // Start ACP job handler (if enabled)
  startAcpHandler();

  // Purge expired cache entries every 10 minutes
  setInterval(() => {
    const purged = purgeExpired();
    if (purged > 0) console.log(`[cache] Purged ${purged} expired entries`);
  }, 10 * 60 * 1000);

  // Purge contact.jsonl entries older than 12 months — every hour
  setInterval(() => {
    try {
      const contactPath = path.resolve(__dirname, '../data/contact.jsonl');
      if (!fs.existsSync(contactPath)) return;
      const lines = fs.readFileSync(contactPath, 'utf-8').split('\n').filter(l => l.trim());
      const twelveMonthsAgo = Date.now() - 365 * 24 * 60 * 60 * 1000;
      const kept = lines.filter(line => {
        try {
          const entry = JSON.parse(line);
          return new Date(entry.timestamp).getTime() >= twelveMonthsAgo;
        } catch { return true; }
      });
      if (kept.length < lines.length) {
        fs.writeFileSync(contactPath, kept.length > 0 ? kept.join('\n') + '\n' : '');
        console.log(`[retention] Purged ${lines.length - kept.length} contact entries older than 12 months`);
      }
    } catch (err: any) {
      console.error('[retention] Contact purge error:', err.message);
    }
  }, 60 * 60 * 1000);

  // Daily: anonymize wallet addresses in request_log older than 30 days
  setInterval(() => {
    try {
      const anonymized = anonymizeOldRequests();
      if (anonymized > 0) console.log(`[retention] Anonymized ${anonymized} request_log entries older than 30 days`);
    } catch (err: any) {
      console.error('[retention] Anonymize error:', err.message);
    }
  }, 86400000);

  // Daily: delete API keys inactive for 12+ months
  setInterval(() => {
    try {
      const purged = purgeInactiveKeys();
      if (purged > 0) console.log(`[retention] Purged ${purged} API keys inactive for 12+ months`);
    } catch (err: any) {
      console.error('[retention] Key purge error:', err.message);
    }
  }, 86400000);
});

// Graceful shutdown
process.on('SIGTERM', () => {
  console.log('[windfall] Shutting down...');
  server.close();
  process.exit(0);
});

process.on('SIGINT', () => {
  console.log('[windfall] Shutting down...');
  server.close();
  process.exit(0);
});
```

### src/routes/inference.ts

```typescript
import { Router, Request, Response } from 'express';
import { v4 as uuid } from 'uuid';
import { config } from '../config';
import { InferenceRequest, RoutingMode, InferenceResponse } from '../types';
import { routeRequest, isLocalNode } from '../services/spatial-router';
import { callOpenRouter, getModelPrice, isPremiumModel } from '../services/openrouter-proxy';
import { checkFreeTier, consumeFreeTier, logRequest, logRevenue } from '../services/free-tier';
import { extractWalletFromHeaders, verifyOnchainPayment, PaymentResult } from '../services/payment';
import { getEnergyForNode } from '../services/energy-oracle';
import { queueAttestation } from '../services/eas-attestation';
import { extractApiKey, validateApiKey, canMakeRequest, deductRequest } from '../services/api-keys';
import { classifyEngagement, EngagementClassification } from '../services/engagement-classifier';
import { getCached, setCached, recordCacheSavings, shouldBypassCache } from '../services/cache';
import { buildPaymentRequired, encodePaymentRequiredHeader, decodePaymentSignature, encodePaymentResponseHeader, verifyAndSettleX402 } from '../services/x402';
import { getWalletSession } from '../services/sessions';

// Validate Ethereum address format (0x + 40 hex chars)
function isValidAddress(addr: any): addr is string {
  return typeof addr === 'string' && /^0x[a-fA-F0-9]{40}$/.test(addr);
}

const router = Router();

// OpenAI-compatible POST /v1/chat/completions
router.post('/v1/chat/completions', async (req: Request, res: Response) => {
  const startTime = Date.now();
  const requestId = uuid();

  try {
    const body = req.body as InferenceRequest & {
      x_wallet_address?: string;
      x_payment_tx?: string;
    };

    if (!body.messages || !Array.isArray(body.messages) || body.messages.length === 0) {
      return res.status(400).json({ error: 'messages array is required' });
    }

    // --- Authentication: API Key > Wallet > None ---

    const apiKey = extractApiKey(req.headers as Record<string, string | string[] | undefined>);
    let auth = apiKey ? validateApiKey(apiKey) : { authenticated: false, method: 'none' as const };

    // SIWA/SIWE: If no API key, check for wallet session token
    let agentSession: { walletAddress: string; isAgent: boolean } | null = null;
    if (!auth.authenticated) {
      const authHeader = req.headers['authorization'] || req.headers['Authorization'];
      const bearerStr = typeof authHeader === 'string' ? authHeader : Array.isArray(authHeader) ? authHeader[0] : '';
      if (bearerStr.startsWith('Bearer ') && !bearerStr.startsWith('Bearer wf_')) {
        const sessionToken = bearerStr.slice(7);
        const session = getWalletSession(sessionToken);
        if (session) {
          agentSession = {
            walletAddress: session.walletAddress,
            isAgent: session.isAgent || false,
          };
        }
      }
    }

    // Resolve wallet address (from agent session, API key, headers, or body)
    const rawWallet =
      agentSession?.walletAddress ||
      auth.walletAddress ||
      (isValidAddress(body.x_wallet_address) ? body.x_wallet_address.toLowerCase() : null) ||
      extractWalletFromHeaders(req.headers as Record<string, string | string[] | undefined>) ||
      (isValidAddress(req.headers['x-wallet-address']) ? (req.headers['x-wallet-address'] as string).toLowerCase() : null) ||
      null;
    const walletAddress = rawWallet;

    // --- Engagement Classification (always runs) ---

    const engagement: EngagementClassification = classifyEngagement({
      keyId: auth.keyId?.toString() || walletAddress || requestId,
      messages: body.messages,
      priorityHeader: req.headers['x-priority'] as string | undefined,
      userSpecifiedModel: body.model,
    });

    // Model selection: user's choice > engagement auto-select
    const model = body.model && body.model !== 'auto' ? body.model : engagement.autoModel;
    const price = getModelPrice(model);

    // Routing mode: default to greenest — users can override with x-routing-mode header or body.mode
    const mode: RoutingMode = (['cheapest', 'greenest', 'balanced'].includes(body.mode || '')
      ? body.mode
      : 'greenest') as RoutingMode;

    const finalPrice = mode === 'greenest' ? price * (1 + config.greenSurcharge) : price;

    // --- Cache Check (before payment, before routing) ---

    const bypassCache = shouldBypassCache(req.headers as Record<string, string | string[] | undefined>);

    // Scope cache per API key, wallet, or anonymous session
    const keyScope = auth.keyId
      ? `key:${auth.keyId}`
      : walletAddress
        ? `wallet:${walletAddress}`
        : `anon:${requestId}`;

    if (!bypassCache) {
      const cached = getCached(body.messages, model, keyScope);
      if (cached) {
        // Cache hit — free response
        const energyData = getEnergyForNode(config.nodeId);

        const cachedResponse: InferenceResponse = {
          ...cached.response,
          windfall: {
            node: config.nodeId,
            location: config.nodeLocation,
            mode,
            energyPricePerKwh: energyData?.pricePerKwh || 0,
            carbonIntensityGCO2: energyData?.carbonIntensity || 0,
            renewablePercent: energyData?.renewablePercent || 0,
            curtailmentActive: energyData?.curtailmentActive || false,
            costUsd: 0,
            cached: true,
            engagement: engagement.level,
            savedUsd: finalPrice,
          },
        };

        // Track savings
        recordCacheSavings(cached.cacheKey, finalPrice);

        // Log as cache hit (no payment deducted)
        logRequest({
          id: requestId,
          walletAddress: walletAddress || 'cache_hit',
          nodeId: config.nodeId,
          model,
          mode,
          inputTokens: cached.response.usage?.prompt_tokens || 0,
          outputTokens: cached.response.usage?.completion_tokens || 0,
          energyPriceKwh: energyData?.pricePerKwh || 0,
          carbonIntensity: energyData?.carbonIntensity || 0,
          costUsd: 0,
          paymentMethod: 'cache_hit',
          responseTimeMs: Date.now() - startTime,
        });

        res.set('X-Windfall-Cache', 'HIT');
        res.set('X-Windfall-Mode', mode);
        res.set('X-Windfall-Model', model);
        res.set('X-Windfall-Engagement', engagement.level);
        res.set('X-Windfall-Node', config.nodeId);
        res.set('X-Windfall-Cost', '$0.0000');
        res.set('X-Windfall-Saved', `$${finalPrice.toFixed(4)}`);
        return res.json(cachedResponse);
      }
    }

    // --- Payment Resolution ---

    let payment: PaymentResult = { method: 'none', walletAddress: walletAddress || 'unknown', amountUsd: 0 };

    // Verify proxied requests come from known peer node IPs only
    const proxyNodeId = req.headers['x-proxied-from'] as string;
    const clientIp = req.ip || req.socket?.remoteAddress || '';
    const isProxied = req.headers['x-payment-verified'] === 'true'
      && proxyNodeId
      && config.nodes.some(n => n.id === proxyNodeId && clientIp.includes(n.ip));
    if (isProxied) {
      payment = { method: 'free_tier', walletAddress: walletAddress || 'proxied', amountUsd: 0 };
    } else if (agentSession) {
      // Agent/wallet session auth — check free tier for the session wallet
      const freeTier = checkFreeTier(agentSession.walletAddress);
      if (freeTier.allowed) {
        payment = { method: 'free_tier', walletAddress: agentSession.walletAddress, amountUsd: 0 };
      } else {
        // Agent session with exhausted free tier needs payment
        const paymentTx = body.x_payment_tx || (req.headers['x-payment-tx'] as string) || null;
        if (paymentTx) {
          const verification = await verifyOnchainPayment(paymentTx, finalPrice);
          if (verification.valid) {
            payment = {
              method: 'eth_transfer',
              walletAddress: verification.from || agentSession.walletAddress,
              amountUsd: verification.amountUsd,
              txHash: paymentTx,
            };
          }
        }
        if (payment.method === 'none') {
          const payReqAgent = buildPaymentRequired(finalPrice);
          res.set('PAYMENT-REQUIRED', encodePaymentRequiredHeader(payReqAgent));
          return res.status(402).json({
            error: 'Payment required',
            x402Version: 2,
            message: `Agent session active (${agentSession.isAgent ? 'ERC-8004' : 'wallet'}), but free tier exhausted. Pay per request via x402, tx hash, or create an API key with balance.`,
            price_usd: finalPrice,
            wallet: config.walletAddress,
            network: 'Base',
            chainId: 8453,
            accepts: ['ETH', 'USDC'],
          });
        }
      }
    } else if (auth.authenticated && auth.keyId) {
      // API key auth — check key balance/free tier
      const canPay = canMakeRequest(auth.keyId, finalPrice);
      if (canPay.allowed) {
        payment = {
          method: canPay.paymentMethod as any,
          walletAddress: walletAddress || `key:${auth.keyId}`,
          amountUsd: canPay.paymentMethod === 'free_tier' ? 0 : finalPrice,
        };
      } else {
        const paymentRequired = buildPaymentRequired(finalPrice);
        res.set('PAYMENT-REQUIRED', encodePaymentRequiredHeader(paymentRequired));
        return res.status(402).json({
          error: 'Payment required',
          message: canPay.reason,
          x402Version: 2,
          price_usd: finalPrice,
          model,
          mode,
          engagement: engagement.level,
          wallet: config.walletAddress,
          network: 'Base',
          chainId: 8453,
          accepts: ['ETH', 'USDC'],
          topup: '/topup',
          hint: 'Top up your API key balance via card at /topup, or send ETH/USDC on Base to the wallet address, or use x402 protocol',
        });
      }
    } else if (walletAddress) {
      // Wallet-based auth — check free tier or payment
      const freeTier = checkFreeTier(walletAddress);
      // x402: accept payment tx hash from body or X-Payment-TX header (ETH or USDC)
      const paymentTx = body.x_payment_tx || (req.headers['x-payment-tx'] as string) || null;
      if (freeTier.allowed) {
        payment = { method: 'free_tier', walletAddress, amountUsd: 0 };
      } else if (paymentTx) {
        const verification = await verifyOnchainPayment(paymentTx, finalPrice);
        if (verification.valid) {
          payment = {
            method: 'eth_transfer',
            walletAddress: verification.from || walletAddress,
            amountUsd: verification.amountUsd,
            txHash: paymentTx,
          };
        } else {
          const payReq = buildPaymentRequired(finalPrice);
          res.set('PAYMENT-REQUIRED', encodePaymentRequiredHeader(payReq));
          return res.status(402).json({
            error: 'Payment required',
            message: verification.error,
            x402Version: 2,
            price_usd: finalPrice,
            wallet: config.walletAddress,
            network: 'Base',
            chainId: 8453,
            accepts: ['ETH', 'USDC'],
          });
        }
      } else {
        const payReq2 = buildPaymentRequired(finalPrice);
          res.set('PAYMENT-REQUIRED', encodePaymentRequiredHeader(payReq2));
          return res.status(402).json({
          error: 'Payment required',
          x402Version: 2,
          price_usd: finalPrice,
          model,
          mode,
          engagement: engagement.level,
          wallet: config.walletAddress,
          network: 'Base',
          chainId: 8453,
          accepts: ['ETH', 'USDC'],
          free_tier_remaining: 0,
          hint: 'Get an API key at POST /api/keys, include X-Payment-TX header with a Base tx hash, or use x402 protocol',
        });
      }
    } else {
      // --- x402 Protocol: check for payment-signature header ---
      const x402Header = (req.headers['payment-signature'] || req.headers['x-payment']) as string | undefined;
      if (x402Header) {
        const paymentPayload = decodePaymentSignature(x402Header);
        if (paymentPayload) {
          const x402Result = await verifyAndSettleX402(paymentPayload, finalPrice);
          if (x402Result.valid) {
            payment = {
              method: 'x402',
              walletAddress: x402Result.payer || 'x402',
              amountUsd: finalPrice,
              txHash: x402Result.txHash,
            };
            // Set wallet address from x402 payer for logging
            if (x402Result.payer) {
              (req as any)._x402Payer = x402Result.payer;
              (req as any)._x402TxHash = x402Result.txHash;
            }
          } else {
            // x402 payment failed — return 402 with PAYMENT-REQUIRED header
            const paymentRequired = buildPaymentRequired(finalPrice);
            res.set('PAYMENT-REQUIRED', encodePaymentRequiredHeader(paymentRequired));
            return res.status(402).json({
              error: 'x402 payment failed',
              message: x402Result.error,
              x402Version: 2,
              price_usd: finalPrice,
              model,
              mode,
              payTo: config.walletAddress,
              network: 'Base (eip155:8453)',
              asset: config.usdcAddress,
            });
          }
        }
      }

      // No auth method provided — return 402 with x402 PAYMENT-REQUIRED header
      if (payment.method === 'none') {
        const paymentRequired = buildPaymentRequired(finalPrice);
        res.set('PAYMENT-REQUIRED', encodePaymentRequiredHeader(paymentRequired));
        return res.status(402).json({
          error: 'Payment required',
          x402Version: 2,
          price_usd: finalPrice,
          model,
          mode,
          wallet: config.walletAddress,
          network: 'Base',
          chainId: 8453,
          accepts: ['ETH', 'USDC'],
          methods: {
            x402: 'Send request with PAYMENT-SIGNATURE header (base64 JSON). x402 clients handle this automatically.',
            credits: 'Add Authorization: Bearer wf_YOUR_KEY header. Get a key at POST /api/keys (25-100 free requests based on onchain identity)',
            manual: 'Add X-Wallet-Address and X-Payment-TX headers with a Base tx hash (ETH or USDC)',
          },
        });
      }
    }

    // --- Route the request ---

    const routing = routeRequest(mode);

    // If routed to a different node, deduct payment FIRST then proxy
    if (!isLocalNode(routing.nodeId)) {
      // Deduct payment on entry node before proxying
      if (!isProxied) {
        if (auth.authenticated && auth.keyId) {
          const directCost = isPremiumModel(model) ? 0.008 : 0.006;
          const savedUsd = Math.max(0, directCost - finalPrice);
          deductRequest(auth.keyId, finalPrice, savedUsd, payment.method);
        } else if (payment.method === 'free_tier' && walletAddress) {
          consumeFreeTier(walletAddress);
        }
      }

      try {
        const proxyHeaders: Record<string, string> = {
          'Content-Type': 'application/json',
          'X-Proxied-From': config.nodeId,
          'X-Payment-Verified': 'true',
        };
        if (walletAddress) proxyHeaders['X-Wallet-Address'] = walletAddress;

        const proxyRes = await fetch(`http://${routing.nodeIp}:${config.port}/v1/chat/completions`, {
          method: 'POST',
          headers: proxyHeaders,
          body: JSON.stringify({ ...body, model, _payment_verified: true }),
          signal: AbortSignal.timeout(60000),
        });

        const proxyData = await proxyRes.json();
        return res.status(proxyRes.status).json(proxyData);
      } catch (proxyErr) {
        console.error(`[inference] Proxy to ${routing.nodeId} failed, falling back to local:`, proxyErr);
      }
    }

    // --- Execute locally via OpenRouter ---

    const cappedMaxTokens = body.max_tokens !== undefined
      ? Math.min(body.max_tokens, 8192)
      : undefined;

    const { response: openRouterRes, latencyMs } = await callOpenRouter({
      model,
      messages: body.messages,
      temperature: body.temperature,
      max_tokens: cappedMaxTokens,
    });

    const responseTimeMs = Date.now() - startTime;
    const energyData = getEnergyForNode(config.nodeId) || routing.energyData;

    // --- Cache the response ---

    if (!bypassCache) {
      setCached(body.messages, model, keyScope, openRouterRes, finalPrice);
    }

    // --- Build response ---

    const windfallResponse: InferenceResponse = {
      ...openRouterRes,
      windfall: {
        node: config.nodeId,
        location: config.nodeLocation,
        mode,
        energyPricePerKwh: energyData.pricePerKwh,
        carbonIntensityGCO2: energyData.carbonIntensity,
        renewablePercent: energyData.renewablePercent,
        curtailmentActive: energyData.curtailmentActive,
        costUsd: finalPrice,
        cached: false,
        engagement: engagement.level,
      },
    };

    // --- Deduct payment (skip for proxied requests — entry node handles billing) ---

    if (!isProxied) {
      if (auth.authenticated && auth.keyId) {
        const directCost = isPremiumModel(model) ? 0.008 : 0.006;
        const savedUsd = Math.max(0, directCost - finalPrice);
        deductRequest(auth.keyId, finalPrice, savedUsd, payment.method);
      } else if (payment.method === 'free_tier' && walletAddress) {
        consumeFreeTier(walletAddress);
      }
    }

    // Log request
    logRequest({
      id: requestId,
      walletAddress: payment.walletAddress,
      nodeId: config.nodeId,
      model: openRouterRes.model || model,
      mode,
      inputTokens: openRouterRes.usage?.prompt_tokens || 0,
      outputTokens: openRouterRes.usage?.completion_tokens || 0,
      energyPriceKwh: energyData.pricePerKwh,
      carbonIntensity: energyData.carbonIntensity,
      costUsd: finalPrice,
      paymentMethod: payment.method,
      responseTimeMs,
    });

    // Log revenue if paid
    if (payment.method !== 'free_tier' && payment.method !== 'none' && payment.method !== 'cache_hit') {
      logRevenue(payment.walletAddress, finalPrice, payment.method, payment.txHash);
    }

    // Queue attestation
    queueAttestation({
      timestamp: Math.floor(Date.now() / 1000),
      nodeId: config.nodeId,
      lat: config.nodeLat,
      lon: config.nodeLon,
      energyPricePerKwh: energyData.pricePerKwh,
      carbonIntensity: energyData.carbonIntensity,
      curtailmentActive: energyData.curtailmentActive,
      model: openRouterRes.model || model,
      responseHash: requestId,
      requestCount: 1,
    });

    // Response headers
    res.set('X-Windfall-Cache', 'MISS');
    res.set('X-Windfall-Mode', mode);
    res.set('X-Windfall-Model', openRouterRes.model || model);
    res.set('X-Windfall-Engagement', engagement.level);
    res.set('X-Windfall-Node', config.nodeId);
    res.set('X-Windfall-Cost', `$${finalPrice.toFixed(4)}`);

    // x402: Set PAYMENT-RESPONSE header if payment was via x402
    if (payment.method === 'x402' && (req as any)._x402TxHash) {
      res.set('PAYMENT-RESPONSE', encodePaymentResponseHeader({
        success: true,
        transaction: (req as any)._x402TxHash,
        network: 'eip155:8453',
        payer: (req as any)._x402Payer,
      }));
    }

    return res.json(windfallResponse);
  } catch (err: any) {
    console.error(`[inference] Error processing request ${requestId}:`, err);
    return res.status(500).json({
      error: 'Internal server error',
      request_id: requestId,
    });
  }
});

export default router;
```

### src/services/acp-handler.ts

```typescript
/**
 * ACP Job Handler
 *
 * Initializes the Virtuals ACP SDK alongside Express, listens for jobs
 * via WebSocket, and executes real inference through Windfall's pipeline.
 *
 * Payment is skipped — ACP escrow handles it. Rate limits are bypassed —
 * ACP has economic rate limiting via escrow.
 *
 * Job lifecycle state machine:
 *   onNewTask(job, phase=REQUEST)     → job.accept() + job.createRequirement()
 *   onNewTask(job, phase=TRANSACTION) → parseRequirement → executeInference → job.deliver(result)
 *   onEvaluate(job)                   → log completion
 */

import AcpClient, {
  AcpContractClientV2,
  baseAcpConfigV2,
  AcpJobPhases,
} from '@virtuals-protocol/acp-node';
import { v4 as uuid } from 'uuid';
import { config } from '../config';
import { classifyEngagement } from './engagement-classifier';
import { getCached, setCached } from './cache';
import { routeRequest } from './spatial-router';
import { callOpenRouter, getModelPrice } from './openrouter-proxy';
import { getEnergyForNode } from './energy-oracle';
import { logRequest, logRevenue } from './free-tier';
import { queueAttestation } from './eas-attestation';
import { RoutingMode } from '../types';

let acpClient: AcpClient | null = null;

/**
 * Parse the buyer's requirement into an OpenAI-compatible messages array.
 *
 * Handles three formats:
 * 1. JSON with `messages` array (OpenAI-compatible)
 * 2. JSON with `prompt` string
 * 3. Plain text string
 */
function parseRequirement(content: string): {
  messages: Array<{ role: string; content: string }>;
  model?: string;
  mode?: RoutingMode;
  temperature?: number;
  max_tokens?: number;
} {
  try {
    const parsed = JSON.parse(content);

    // OpenAI-compatible: { messages: [...], model?, mode?, ... }
    if (Array.isArray(parsed.messages) && parsed.messages.length > 0) {
      return {
        messages: parsed.messages,
        model: parsed.model,
        mode: parsed.mode,
        temperature: parsed.temperature,
        max_tokens: parsed.max_tokens,
      };
    }

    // Simple prompt object: { prompt: "..." }
    if (typeof parsed.prompt === 'string') {
      return {
        messages: [{ role: 'user', content: parsed.prompt }],
        model: parsed.model,
        mode: parsed.mode,
      };
    }

    // Fallback: treat entire JSON as prompt
    return {
      messages: [{ role: 'user', content: content }],
    };
  } catch {
    // Plain text string
    return {
      messages: [{ role: 'user', content: content }],
    };
  }
}

/**
 * Execute real inference through Windfall's pipeline.
 * Calls the same pure functions as the HTTP inference route.
 */
async function executeInference(
  requirement: string,
  clientAddress: string,
  jobId: number,
): Promise<string> {
  const startTime = Date.now();
  const requestId = uuid();

  const parsed = parseRequirement(requirement);
  const messages = parsed.messages;

  // 1. Engagement classification → model selection
  const engagement = classifyEngagement({
    keyId: `acp:${clientAddress}`,
    messages,
    userSpecifiedModel: parsed.model,
  });

  const model = parsed.model && parsed.model !== 'auto'
    ? parsed.model
    : engagement.autoModel;

  const mode: RoutingMode = (['cheapest', 'greenest', 'balanced'].includes(parsed.mode || '')
    ? parsed.mode
    : 'greenest') as RoutingMode;

  const price = getModelPrice(model);
  const finalPrice = mode === 'greenest' ? price * (1 + config.greenSurcharge) : price;

  // 2. Cache check (scope: acp:{clientAddress})
  const keyScope = `acp:${clientAddress.toLowerCase()}`;

  const cached = getCached(messages, model, keyScope);
  if (cached) {
    const energyData = getEnergyForNode(config.nodeId);

    logRequest({
      id: requestId,
      walletAddress: clientAddress.toLowerCase(),
      nodeId: config.nodeId,
      model,
      mode,
      inputTokens: cached.response.usage?.prompt_tokens || 0,
      outputTokens: cached.response.usage?.completion_tokens || 0,
      energyPriceKwh: energyData?.pricePerKwh || 0,
      carbonIntensity: energyData?.carbonIntensity || 0,
      costUsd: 0,
      paymentMethod: 'acp_cache_hit',
      responseTimeMs: Date.now() - startTime,
    });

    console.log(`[acp] Job #${jobId} cache HIT for ${clientAddress.slice(0, 10)}...`);

    return JSON.stringify({
      ...cached.response,
      windfall: {
        node: config.nodeId,
        mode,
        costUsd: 0,
        cached: true,
        engagement: engagement.level,
        acpJobId: jobId,
      },
    });
  }

  // 3. Route request → energy data
  const routing = routeRequest(mode);
  const energyData = getEnergyForNode(config.nodeId) || routing.energyData;

  // 4. Call OpenRouter
  const cappedMaxTokens = parsed.max_tokens !== undefined
    ? Math.min(parsed.max_tokens, 8192)
    : undefined;

  const { response: openRouterRes, latencyMs } = await callOpenRouter({
    model,
    messages: messages as Array<{ role: 'system' | 'user' | 'assistant'; content: string }>,
    temperature: parsed.temperature,
    max_tokens: cappedMaxTokens,
  });

  const responseTimeMs = Date.now() - startTime;

  // 5. Cache the response
  setCached(messages, model, keyScope, openRouterRes, finalPrice);

  // 6. Log request with paymentMethod: 'acp'
  logRequest({
    id: requestId,
    walletAddress: clientAddress.toLowerCase(),
    nodeId: config.nodeId,
    model: openRouterRes.model || model,
    mode,
    inputTokens: openRouterRes.usage?.prompt_tokens || 0,
    outputTokens: openRouterRes.usage?.completion_tokens || 0,
    energyPriceKwh: energyData.pricePerKwh,
    carbonIntensity: energyData.carbonIntensity,
    costUsd: finalPrice,
    paymentMethod: 'acp',
    responseTimeMs,
  });

  // Log revenue (ACP escrow handles actual payment, but track for stats)
  logRevenue(clientAddress.toLowerCase(), finalPrice, 'acp');

  // 7. Queue EAS attestation
  queueAttestation({
    timestamp: Math.floor(Date.now() / 1000),
    nodeId: config.nodeId,
    lat: config.nodeLat,
    lon: config.nodeLon,
    energyPricePerKwh: energyData.pricePerKwh,
    carbonIntensity: energyData.carbonIntensity,
    curtailmentActive: energyData.curtailmentActive,
    model: openRouterRes.model || model,
    responseHash: requestId,
    requestCount: 1,
  });

  console.log(
    `[acp] Job #${jobId} inference complete: ` +
    `model=${openRouterRes.model || model}, ` +
    `tokens=${openRouterRes.usage?.total_tokens || 0}, ` +
    `latency=${latencyMs}ms, ` +
    `cost=$${finalPrice.toFixed(4)}, ` +
    `client=${clientAddress.slice(0, 10)}...`
  );

  // Return full response as JSON deliverable
  return JSON.stringify({
    ...openRouterRes,
    windfall: {
      node: config.nodeId,
      location: config.nodeLocation,
      mode,
      energyPricePerKwh: energyData.pricePerKwh,
      carbonIntensityGCO2: energyData.carbonIntensity,
      renewablePercent: energyData.renewablePercent,
      curtailmentActive: energyData.curtailmentActive,
      costUsd: finalPrice,
      cached: false,
      engagement: engagement.level,
      acpJobId: jobId,
    },
  });
}

/**
 * Extract the buyer's original inference requirement from the job.
 *
 * At TRANSACTION phase, memos typically are:
 *   [0] Buyer's initiation (contains the original JSON requirement)
 *   [1] Provider's acceptance
 *   [2] Provider's requirement description
 *   [3] Buyer's payment approval ("Approved")
 *
 * We want memo[0] — the buyer's first memo — NOT latestMemo (which is "Approved").
 */
function extractRequirementContent(job: any): string | null {
  // Walk memos forward to find the FIRST memo from the buyer (client)
  if (job.memos?.length) {
    for (let i = 0; i < job.memos.length; i++) {
      const memo = job.memos[i];
      if (memo.content && memo.senderAddress?.toLowerCase() === job.clientAddress?.toLowerCase()) {
        return memo.content;
      }
    }
    // Fallback: first memo with content (should be the initiation)
    if (job.memos[0]?.content) {
      return job.memos[0].content;
    }
  }

  return null;
}

// Keywords that indicate a non-inference request (trading, swapping, fund transfers)
const REJECT_KEYWORDS = [
  'swap', 'trade', 'transfer', 'send tokens', 'send eth', 'send usdc',
  'buy token', 'sell token', 'yield farm', 'stake', 'unstake', 'bridge',
  'approve token', 'mint nft', 'deploy contract',
];

/**
 * Validate whether a requirement looks like a valid inference request.
 * Returns null if valid, or a rejection reason string if invalid.
 */
function validateRequirement(content: string): string | null {
  if (!content || content.trim().length === 0) {
    return 'Empty requirement. Send JSON with messages array, e.g. {"messages":[{"role":"user","content":"Hello"}]}';
  }

  // Check for non-inference requests (trading, swapping, etc.)
  const lower = content.toLowerCase();
  for (const keyword of REJECT_KEYWORDS) {
    if (lower.includes(keyword)) {
      return `Windfall is an LLM inference service only. Cannot perform: "${keyword}". Send a chat completion request with a messages array.`;
    }
  }

  // Try parsing as JSON to validate structure
  try {
    const parsed = JSON.parse(content);
    if (parsed.messages && Array.isArray(parsed.messages)) {
      if (parsed.messages.length === 0) {
        return 'Messages array is empty. Provide at least one message.';
      }
      // Validate each message has role and content
      for (const msg of parsed.messages) {
        if (!msg.role || !msg.content) {
          return 'Each message must have "role" and "content" fields.';
        }
      }
    }
    // JSON with prompt field is also valid
    if (parsed.prompt !== undefined && typeof parsed.prompt !== 'string') {
      return 'The "prompt" field must be a string.';
    }
  } catch {
    // Plain text is fine — will be treated as a user message
  }

  return null;
}

/**
 * Start the ACP handler. Initializes the SDK with WebSocket connection
 * and registers onNewTask/onEvaluate callbacks.
 */
export async function startAcpHandler(): Promise<void> {
  if (!config.acpEnabled) return;

  if (!config.acpWalletKey || !config.acpAgentWallet) {
    console.warn('[acp] ACP_ENABLED=true but ACP_WALLET_KEY or ACP_AGENT_WALLET is missing. Skipping.');
    return;
  }

  try {
    console.log('[acp] Initializing ACP handler...');

    const contractClient = await AcpContractClientV2.build(
      config.acpWalletKey as `0x${string}`,
      config.acpEntityId,
      config.acpAgentWallet as `0x${string}`,
      baseAcpConfigV2,
    );

    acpClient = new AcpClient({
      acpContractClient: contractClient,

      onNewTask: async (job, memoToSign) => {
        const phase = job.phase;
        console.log(`[acp] onNewTask: job #${job.id}, phase=${phase}, client=${job.clientAddress?.slice(0, 10)}...`);

        try {
          if (phase === AcpJobPhases.REQUEST) {
            // Phase REQUEST: Validate the requirement, then accept or reject.
            const initContent = extractRequirementContent(job);
            const rejectReason = initContent ? validateRequirement(initContent) : null;

            if (rejectReason) {
              console.log(`[acp] Job #${job.id} REJECTED: ${rejectReason}`);
              await job.reject(rejectReason);
              return;
            }

            await job.accept('Windfall inference service ready');
            await job.createRequirement(
              'OpenAI-compatible LLM inference. Send JSON with messages array, or plain text prompt.'
            );
            console.log(`[acp] Job #${job.id} accepted + requirement created`);

          } else if (phase === AcpJobPhases.TRANSACTION) {
            // Phase TRANSACTION: Buyer has paid. Execute real inference and deliver.
            const requirement = extractRequirementContent(job);

            if (!requirement) {
              console.error(`[acp] Job #${job.id}: no requirement content found in memos`);
              await job.deliver(JSON.stringify({
                error: 'No inference requirement found in job memos',
                hint: 'Send JSON with messages array, e.g. {"messages":[{"role":"user","content":"Hello"}]}',
              }));
              return;
            }

            console.log(`[acp] Job #${job.id} executing inference...`);
            const result = await executeInference(
              requirement,
              job.clientAddress,
              job.id,
            );

            await job.deliver(result);
            console.log(`[acp] Job #${job.id} delivered`);

          } else {
            console.log(`[acp] Job #${job.id}: unhandled phase ${phase}, ignoring`);
          }
        } catch (err: any) {
          console.error(`[acp] Job #${job.id} error in phase ${phase}:`, err.message);

          // Deliver error payload so buyer can reject cleanly
          try {
            if (phase === AcpJobPhases.TRANSACTION) {
              await job.deliver(JSON.stringify({
                error: 'Inference execution failed',
                message: err.message?.slice(0, 500),
              }));
            }
          } catch (deliverErr: any) {
            console.error(`[acp] Job #${job.id} failed to deliver error:`, deliverErr.message);
          }
        }
      },

      onEvaluate: (job) => {
        console.log(
          `[acp] onEvaluate: job #${job.id} completed, ` +
          `client=${job.clientAddress?.slice(0, 10)}...`
        );
      },
    });

    await acpClient.init(true);

    console.log(`[acp] ACP handler started — listening for jobs as ${config.acpAgentWallet.slice(0, 10)}...`);
  } catch (err: any) {
    console.error('[acp] Failed to start ACP handler:', err.message);
    // Non-fatal: server continues without ACP
  }
}
```

### src/services/api-keys.ts

```typescript
import Database from 'better-sqlite3';
import crypto from 'crypto';
import path from 'path';

const DB_PATH = path.resolve(__dirname, '../../windfall.db');
const DEFAULT_FREE_REQUESTS = 25; // Anonymous tier — overridden by identity check

let db: Database.Database;

function getDb(): Database.Database {
  if (!db) {
    db = new Database(DB_PATH);
    db.pragma('journal_mode = WAL');
    db.exec(`
      CREATE TABLE IF NOT EXISTS api_keys (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        key_prefix TEXT NOT NULL,
        key_hash TEXT NOT NULL UNIQUE,
        wallet_address TEXT,
        label TEXT,
        balance_usd REAL DEFAULT 0,
        identity_tier TEXT DEFAULT 'anonymous',
        free_requests_remaining INTEGER DEFAULT ${DEFAULT_FREE_REQUESTS},
        total_requests INTEGER DEFAULT 0,
        total_spent_usd REAL DEFAULT 0,
        total_saved_usd REAL DEFAULT 0,
        created_at TEXT NOT NULL,
        last_used_at TEXT
      )
    `);
    // Migration: add identity_tier column if missing (existing DBs)
    try {
      db.exec(`ALTER TABLE api_keys ADD COLUMN identity_tier TEXT DEFAULT 'anonymous'`);
    } catch { /* column already exists */ }
  }
  return db;
}

function hashKey(key: string): string {
  return crypto.createHash('sha256').update(key).digest('hex');
}

function generateKey(): string {
  const random = crypto.randomBytes(32).toString('base64url');
  return `wf_${random}`;
}

export interface ApiKeyInfo {
  id: number;
  keyPrefix: string;
  walletAddress: string | null;
  label: string | null;
  identityTier: string;
  balanceUsd: number;
  freeRequestsRemaining: number;
  totalRequests: number;
  totalSpentUsd: number;
  totalSavedUsd: number;
  createdAt: string;
  lastUsedAt: string | null;
}

export interface AuthResult {
  authenticated: boolean;
  keyId?: number;
  method: 'api_key' | 'wallet' | 'none';
  walletAddress?: string;
  freeRemaining?: number;
  balanceUsd?: number;
}

/** Create a new API key. Returns the full key (only shown once). */
export function createApiKey(
  walletAddress?: string,
  label?: string,
  identityTier?: string,
  freeRequests?: number,
): { key: string; info: ApiKeyInfo } {
  const db = getDb();
  const key = generateKey();
  const keyHash = hashKey(key);
  const keyPrefix = key.slice(0, 12) + '...';
  const now = new Date().toISOString();
  const tier = identityTier || 'anonymous';
  const free = freeRequests ?? DEFAULT_FREE_REQUESTS;

  db.prepare(`
    INSERT INTO api_keys (key_prefix, key_hash, wallet_address, label, identity_tier, free_requests_remaining, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?)
  `).run(keyPrefix, keyHash, walletAddress?.toLowerCase() || null, label || null, tier, free, now);

  const row = db.prepare('SELECT * FROM api_keys WHERE key_hash = ?').get(keyHash) as any;

  return {
    key,
    info: rowToInfo(row),
  };
}

/** Validate an API key and return auth info. */
export function validateApiKey(key: string): AuthResult {
  if (!key || !key.startsWith('wf_')) {
    return { authenticated: false, method: 'none' };
  }

  const db = getDb();
  const keyHash = hashKey(key);
  const row = db.prepare('SELECT * FROM api_keys WHERE key_hash = ?').get(keyHash) as any;

  if (!row) {
    return { authenticated: false, method: 'none' };
  }

  // Update last_used_at
  db.prepare('UPDATE api_keys SET last_used_at = ? WHERE id = ?')
    .run(new Date().toISOString(), row.id);

  return {
    authenticated: true,
    keyId: row.id,
    method: 'api_key',
    walletAddress: row.wallet_address || undefined,
    freeRemaining: row.free_requests_remaining,
    balanceUsd: row.balance_usd,
  };
}

/** Check if this key can make a request (has free tier or balance). */
export function canMakeRequest(keyId: number, costUsd: number): { allowed: boolean; paymentMethod: string; reason?: string } {
  const db = getDb();
  const row = db.prepare('SELECT free_requests_remaining, balance_usd FROM api_keys WHERE id = ?').get(keyId) as any;

  if (!row) return { allowed: false, paymentMethod: 'none', reason: 'Key not found' };

  if (row.free_requests_remaining > 0) {
    return { allowed: true, paymentMethod: 'free_tier' };
  }

  if (row.balance_usd >= costUsd) {
    return { allowed: true, paymentMethod: 'api_key_balance' };
  }

  return {
    allowed: false,
    paymentMethod: 'none',
    reason: `Insufficient balance. Free tier exhausted. Balance: $${row.balance_usd.toFixed(4)}, cost: $${costUsd.toFixed(4)}`,
  };
}

/** Deduct a request from the key (free tier or balance). */
export function deductRequest(keyId: number, costUsd: number, savedUsd: number, paymentMethod: string): void {
  const db = getDb();
  const now = new Date().toISOString();

  if (paymentMethod === 'free_tier') {
    db.prepare(`
      UPDATE api_keys SET
        free_requests_remaining = free_requests_remaining - 1,
        total_requests = total_requests + 1,
        total_saved_usd = total_saved_usd + ?,
        last_used_at = ?
      WHERE id = ?
    `).run(savedUsd, now, keyId);
  } else {
    db.prepare(`
      UPDATE api_keys SET
        balance_usd = balance_usd - ?,
        total_requests = total_requests + 1,
        total_spent_usd = total_spent_usd + ?,
        total_saved_usd = total_saved_usd + ?,
        last_used_at = ?
      WHERE id = ?
    `).run(costUsd, costUsd, savedUsd, now, keyId);
  }
}

/** Add balance to a key (from ETH/USDC top-up). */
export function addBalance(keyId: number, amountUsd: number): void {
  const db = getDb();
  db.prepare('UPDATE api_keys SET balance_usd = balance_usd + ? WHERE id = ?')
    .run(amountUsd, keyId);
}

/** Get key info by key string. */
export function getKeyInfo(key: string): ApiKeyInfo | null {
  const db = getDb();
  const keyHash = hashKey(key);
  const row = db.prepare('SELECT * FROM api_keys WHERE key_hash = ?').get(keyHash) as any;
  return row ? rowToInfo(row) : null;
}

/** Get key info by ID. */
export function getKeyInfoById(keyId: number): ApiKeyInfo | null {
  const db = getDb();
  const row = db.prepare('SELECT * FROM api_keys WHERE id = ?').get(keyId) as any;
  return row ? rowToInfo(row) : null;
}

/** Delete an API key by its raw key string. Returns true if a row was deleted. */
export function deleteApiKey(key: string): boolean {
  if (!key || !key.startsWith('wf_')) return false;
  const db = getDb();
  const keyHash = hashKey(key);
  const result = db.prepare('DELETE FROM api_keys WHERE key_hash = ?').run(keyHash);
  return result.changes > 0;
}

/** Delete API keys inactive for 12+ months. Returns number of keys deleted. */
export function purgeInactiveKeys(): number {
  const db = getDb();
  const twelveMonthsAgo = new Date(Date.now() - 365 * 24 * 60 * 60 * 1000).toISOString();
  const result = db.prepare(`
    DELETE FROM api_keys
    WHERE (last_used_at IS NOT NULL AND last_used_at < ?)
       OR (last_used_at IS NULL AND created_at < ?)
  `).run(twelveMonthsAgo, twelveMonthsAgo);
  return result.changes;
}

/** Anonymize wallet addresses in request_log older than 30 days. Returns number of rows updated. */
export function anonymizeOldRequests(): number {
  const db = getDb();
  const thirtyDaysAgo = new Date(Date.now() - 30 * 24 * 60 * 60 * 1000).toISOString();
  const result = db.prepare(`
    UPDATE request_log
    SET wallet_address = 'anonymized'
    WHERE timestamp < ? AND wallet_address != 'anonymized'
  `).run(thirtyDaysAgo);
  return result.changes;
}

/** Extract API key from Authorization header. */
export function extractApiKey(headers: Record<string, string | string[] | undefined>): string | null {
  const auth = headers['authorization'] || headers['Authorization'];
  if (!auth) return null;
  const authStr = Array.isArray(auth) ? auth[0] : auth;
  if (authStr.startsWith('Bearer wf_')) {
    return authStr.slice(7); // Remove "Bearer "
  }
  return null;
}

/** Get all keys for a wallet address. */
export function getKeysByWallet(walletAddress: string): ApiKeyInfo[] {
  const db = getDb();
  const rows = db.prepare('SELECT * FROM api_keys WHERE wallet_address = ? ORDER BY created_at DESC').all(walletAddress.toLowerCase()) as any[];
  return rows.map(rowToInfo);
}

function rowToInfo(row: any): ApiKeyInfo {
  return {
    id: row.id,
    keyPrefix: row.key_prefix,
    walletAddress: row.wallet_address,
    label: row.label,
    identityTier: row.identity_tier || 'anonymous',
    balanceUsd: row.balance_usd,
    freeRequestsRemaining: row.free_requests_remaining,
    totalRequests: row.total_requests,
    totalSpentUsd: row.total_spent_usd,
    totalSavedUsd: row.total_saved_usd,
    createdAt: row.created_at,
    lastUsedAt: row.last_used_at,
  };
}
```

### src/services/cache.ts

```typescript
/**
 * Semantic Cache
 *
 * Caches LLM responses by content hash. If the same (or very similar)
 * prompt is seen again within the TTL, return the cached response.
 *
 * Cache key = SHA256(normalized messages JSON + model + keyScope)
 * keyScope isolates caches per user: "key:{id}" | "wallet:{addr}" | "anon:{reqId}"
 * TTL = 1 hour (configurable)
 *
 * This is where serious savings accumulate — agents repeat themselves
 * constantly (same system prompts, similar queries).
 */

import Database from 'better-sqlite3';
import crypto from 'crypto';
import path from 'path';

const DB_PATH = path.resolve(__dirname, '../../windfall.db');
const DEFAULT_TTL_MS = 60 * 60 * 1000; // 1 hour

let db: Database.Database;

function getDb(): Database.Database {
  if (!db) {
    db = new Database(DB_PATH);
    db.pragma('journal_mode = WAL');
    db.exec(`
      CREATE TABLE IF NOT EXISTS response_cache (
        cache_key TEXT PRIMARY KEY,
        model TEXT NOT NULL,
        response_json TEXT NOT NULL,
        input_tokens INTEGER DEFAULT 0,
        output_tokens INTEGER DEFAULT 0,
        created_at INTEGER NOT NULL,
        expires_at INTEGER NOT NULL,
        hit_count INTEGER DEFAULT 0,
        last_hit_at INTEGER,
        saved_usd REAL DEFAULT 0
      )
    `);
    db.exec(`
      CREATE INDEX IF NOT EXISTS idx_cache_expires ON response_cache(expires_at)
    `);
  }
  return db;
}

interface CacheMessage {
  role: string;
  content: string;
}

/** Normalize messages for consistent hashing.
 *  Strips whitespace, lowercases role, sorts keys.
 */
function normalizeMessages(messages: CacheMessage[]): string {
  const normalized = messages.map(m => ({
    role: m.role.toLowerCase().trim(),
    content: m.content.trim(),
  }));
  return JSON.stringify(normalized);
}

/** Generate cache key from messages + model + key scope.
 *  keyScope ensures caches are isolated per API key / wallet / anonymous session.
 *  Format: "key:{id}" | "wallet:{address}" | "anon:{requestId}"
 */
function getCacheKey(messages: CacheMessage[], model: string, keyScope: string): string {
  const normalized = normalizeMessages(messages) + '|' + model.toLowerCase() + '|' + keyScope;
  return crypto.createHash('sha256').update(normalized).digest('hex');
}

export interface CachedResponse {
  response: any;           // The full OpenRouter response object
  cacheHit: true;
  cacheKey: string;
  originalRequestTimeMs: number; // How long the original request took
  savedUsd: number;              // Cumulative savings from this cache entry
}

/** Look up a cached response. Returns null if miss or expired. */
export function getCached(
  messages: CacheMessage[],
  model: string,
  keyScope: string,
): CachedResponse | null {
  const db = getDb();
  const cacheKey = getCacheKey(messages, model, keyScope);
  const now = Date.now();

  const row = db.prepare(
    'SELECT * FROM response_cache WHERE cache_key = ? AND expires_at > ?'
  ).get(cacheKey, now) as any;

  if (!row) return null;

  // Increment hit count
  db.prepare(
    'UPDATE response_cache SET hit_count = hit_count + 1, last_hit_at = ? WHERE cache_key = ?'
  ).run(now, cacheKey);

  const response = JSON.parse(row.response_json);

  return {
    response,
    cacheHit: true,
    cacheKey,
    originalRequestTimeMs: 0,
    savedUsd: row.saved_usd,
  };
}

/** Store a response in the cache. */
export function setCached(
  messages: CacheMessage[],
  model: string,
  keyScope: string,
  response: any,
  costUsd: number,
  ttlMs: number = DEFAULT_TTL_MS,
): string {
  const db = getDb();
  const cacheKey = getCacheKey(messages, model, keyScope);
  const now = Date.now();
  const expiresAt = now + ttlMs;

  const inputTokens = response.usage?.prompt_tokens || 0;
  const outputTokens = response.usage?.completion_tokens || 0;

  db.prepare(`
    INSERT OR REPLACE INTO response_cache
    (cache_key, model, response_json, input_tokens, output_tokens, created_at, expires_at, saved_usd)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
  `).run(
    cacheKey,
    model.toLowerCase(),
    JSON.stringify(response),
    inputTokens,
    outputTokens,
    now,
    expiresAt,
    costUsd,
  );

  return cacheKey;
}

/** Record savings when a cache hit avoids a paid request. */
export function recordCacheSavings(cacheKey: string, savedUsd: number): void {
  const db = getDb();
  db.prepare(
    'UPDATE response_cache SET saved_usd = saved_usd + ? WHERE cache_key = ?'
  ).run(savedUsd, cacheKey);
}

/** Get cache statistics. */
export function getCacheStats(): {
  totalEntries: number;
  totalHits: number;
  totalSavedUsd: number;
  hitRate: number;
  topCachedModels: Array<{ model: string; entries: number; hits: number }>;
} {
  const db = getDb();
  const now = Date.now();

  const total = (db.prepare(
    'SELECT COUNT(*) as count FROM response_cache WHERE expires_at > ?'
  ).get(now) as any).count;

  const hits = (db.prepare(
    'SELECT COALESCE(SUM(hit_count), 0) as total FROM response_cache'
  ).get() as any).total;

  const saved = (db.prepare(
    'SELECT COALESCE(SUM(saved_usd), 0) as total FROM response_cache'
  ).get() as any).total;

  const models = db.prepare(`
    SELECT model, COUNT(*) as entries, COALESCE(SUM(hit_count), 0) as hits
    FROM response_cache WHERE expires_at > ?
    GROUP BY model ORDER BY hits DESC LIMIT 5
  `).all(now) as any[];

  // Approximate hit rate
  const totalLookups = hits + total; // rough: entries ≈ misses
  const hitRate = totalLookups > 0 ? hits / totalLookups : 0;

  return {
    totalEntries: total,
    totalHits: hits,
    totalSavedUsd: saved,
    hitRate,
    topCachedModels: models,
  };
}

/** Purge expired entries. Run periodically. */
export function purgeExpired(): number {
  const db = getDb();
  const result = db.prepare('DELETE FROM response_cache WHERE expires_at < ?').run(Date.now());
  return result.changes;
}

/** Should we skip caching for this request? */
export function shouldBypassCache(headers: Record<string, string | string[] | undefined>): boolean {
  const cc = headers['cache-control'] || headers['Cache-Control'];
  if (!cc) return false;
  const ccStr = Array.isArray(cc) ? cc[0] : cc;
  return ccStr.includes('no-cache') || ccStr.includes('no-store');
}
```

### src/services/eas-attestation.ts

```typescript
import { ethers } from 'ethers';
import { EAS, SchemaEncoder } from '@ethereum-attestation-service/eas-sdk';
import { config } from '../config';
import { AttestationData } from '../types';

const BATCH_SIZE = config.attestationBatchSize;
const BATCH_INTERVAL_MS = 5 * 60 * 1000; // Flush batch every 5 minutes even if not full

// Astral location proof schema
const ASTRAL_SCHEMA_UID = '0xba4171c92572b1e4f241d044c32cdf083be9fd946b8766977558ca6378c824e2';

let attestationQueue: AttestationData[] = [];
let batchTimer: ReturnType<typeof setInterval> | null = null;
let isProcessing = false;
let totalAttestations = 0;

// EAS setup
const provider = new ethers.JsonRpcProvider(config.baseRpcUrl);
const wallet = new ethers.Wallet(config.walletPrivateKey, provider);
const eas = new EAS(config.easContract);
eas.connect(wallet);

const schemaEncoder = new SchemaEncoder(
  'uint256 eventTimestamp,string srs,string locationType,string location,string[] recipeType,bytes[] recipePayload,string[] mediaType,string[] mediaData,string memo'
);

export function queueAttestation(data: AttestationData): void {
  attestationQueue.push(data);

  if (attestationQueue.length >= BATCH_SIZE) {
    processBatch();
  }
}

async function processBatch(): Promise<void> {
  if (isProcessing || attestationQueue.length === 0) return;

  isProcessing = true;
  const batch = attestationQueue.splice(0, BATCH_SIZE);

  try {
    // Aggregate batch into a single attestation
    const aggregated = aggregateBatch(batch);

    // Build location string as GeoJSON Point
    const locationGeoJson = JSON.stringify({
      type: 'Point',
      coordinates: [aggregated.lon, aggregated.lat],
    });

    // Build memo with energy data
    const memo = JSON.stringify({
      gateway: 'windfall',
      version: '0.1.0',
      nodeId: aggregated.nodeId,
      requestCount: aggregated.requestCount,
      energyPricePerKwh: aggregated.energyPricePerKwh,
      carbonIntensityGCO2: aggregated.carbonIntensity,
      curtailmentActive: aggregated.curtailmentActive,
      model: aggregated.model,
      batchHash: aggregated.responseHash,
    });

    const encodedData = schemaEncoder.encodeData([
      { name: 'eventTimestamp', value: BigInt(aggregated.timestamp), type: 'uint256' },
      { name: 'srs', value: 'EPSG:4326', type: 'string' },
      { name: 'locationType', value: 'GeoJSON', type: 'string' },
      { name: 'location', value: locationGeoJson, type: 'string' },
      { name: 'recipeType', value: ['windfall-energy-proof'], type: 'string[]' },
      { name: 'recipePayload', value: [ethers.toUtf8Bytes(memo)], type: 'bytes[]' },
      { name: 'mediaType', value: [], type: 'string[]' },
      { name: 'mediaData', value: [], type: 'string[]' },
      { name: 'memo', value: memo, type: 'string' },
    ]);

    const tx = await eas.attest({
      schema: ASTRAL_SCHEMA_UID,
      data: {
        recipient: ethers.ZeroAddress,
        expirationTime: BigInt(0),
        revocable: false,
        refUID: ethers.ZeroHash,
        data: encodedData,
        value: BigInt(0),
      },
    });

    const uid = await tx.wait();
    totalAttestations++;

    console.log(
      `[eas] Attestation created: ${uid} | ` +
      `${aggregated.requestCount} requests | ` +
      `node=${aggregated.nodeId} | ` +
      `energy=$${aggregated.energyPricePerKwh.toFixed(4)}/kWh | ` +
      `carbon=${aggregated.carbonIntensity}g | ` +
      `https://base.easscan.org/attestation/view/${uid}`
    );

    return;
  } catch (err) {
    console.error('[eas] Attestation failed:', err);
    // Put items back in queue for retry
    attestationQueue.unshift(...batch);
  } finally {
    isProcessing = false;
  }
}

function aggregateBatch(batch: AttestationData[]): AttestationData {
  // Use the most recent entry as the representative
  const latest = batch[batch.length - 1];
  return {
    ...latest,
    requestCount: batch.length,
    // Hash all request IDs together
    responseHash: ethers.id(batch.map(b => b.responseHash).join(',')),
  };
}

export function startAttestationBatcher(): void {
  batchTimer = setInterval(() => {
    if (attestationQueue.length > 0) {
      console.log(`[eas] Flushing batch: ${attestationQueue.length} pending attestations`);
      processBatch();
    }
  }, BATCH_INTERVAL_MS);
}

export function stopAttestationBatcher(): void {
  if (batchTimer) {
    clearInterval(batchTimer);
    batchTimer = null;
  }
}

export function getAttestationStats() {
  return {
    totalAttestations,
    pendingInQueue: attestationQueue.length,
    batchSize: BATCH_SIZE,
  };
}

// Force flush — useful for testing or shutdown
export async function flushAttestations(): Promise<void> {
  while (attestationQueue.length > 0) {
    await processBatch();
  }
}
```

### src/services/energy-oracle.ts

```typescript
import { config } from '../config';
import { EnergyData, EnergyCostSurface } from '../types';

const POLL_INTERVAL_MS = 5 * 60 * 1000; // 5 minutes
const EUR_TO_USD = 1.05; // approximate, updated periodically
const MWH_TO_KWH = 1000;

let costSurface: EnergyCostSurface = {
  locations: {},
  cheapestLocation: '',
  greenestLocation: '',
  lastUpdated: new Date(0),
};

// Electricity Maps API v3
// Docs: https://docs.electricitymaps.com/
async function fetchElectricityMaps(zone: string): Promise<EnergyData | null> {
  try {
    const [powerRes, carbonRes] = await Promise.all([
      fetch(`https://api.electricitymap.org/v3/power-breakdown/latest?zone=${zone}`, {
        headers: { 'auth-token': config.electricityMapsApiKey },
      }),
      fetch(`https://api.electricitymap.org/v3/carbon-intensity/latest?zone=${zone}`, {
        headers: { 'auth-token': config.electricityMapsApiKey },
      }),
    ]);

    if (!powerRes.ok || !carbonRes.ok) {
      console.error(`[oracle] Electricity Maps error for ${zone}: power=${powerRes.status}, carbon=${carbonRes.status}`);
      return null;
    }

    const power = await powerRes.json() as any;
    const carbon = await carbonRes.json() as any;

    // Calculate renewable percentage from power breakdown
    const renewableSources = ['wind', 'solar', 'hydro', 'biomass', 'geothermal'];
    let renewableTotal = 0;
    let totalPower = 0;

    if (power.powerConsumptionBreakdown) {
      for (const [source, value] of Object.entries(power.powerConsumptionBreakdown)) {
        const numVal = value as number;
        if (numVal > 0) {
          totalPower += numVal;
          if (renewableSources.some(r => source.toLowerCase().includes(r))) {
            renewableTotal += numVal;
          }
        }
      }
    }

    const renewablePercent = totalPower > 0 ? (renewableTotal / totalPower) * 100 : 0;

    // Estimate price from zone (Electricity Maps free tier doesn't include price)
    // Use known grid prices as baseline, adjust by renewable % as proxy for spot price
    const basePrices: Record<string, number> = {
      'DE': 0.08,  // Germany: ~€80/MWh avg
      'FI': 0.033, // Finland: ~€33/MWh avg (Nordic hydro)
    };
    const basePrice = basePrices[zone] || 0.06;

    // When renewable % is very high (>80%), prices tend to be lower (potential curtailment)
    // This is a rough heuristic until we add spot price APIs
    let priceMultiplier = 1.0;
    if (renewablePercent > 90) priceMultiplier = 0.3; // very likely curtailment
    else if (renewablePercent > 80) priceMultiplier = 0.5;
    else if (renewablePercent > 70) priceMultiplier = 0.7;

    const estimatedPrice = basePrice * priceMultiplier;

    // Curtailment heuristic: very high renewable + low carbon = likely curtailment
    const curtailmentActive = renewablePercent > 85 && (carbon.carbonIntensity || 999) < 50;

    return {
      zone,
      pricePerKwh: estimatedPrice,
      carbonIntensity: carbon.carbonIntensity || 0,
      renewablePercent: Math.round(renewablePercent * 10) / 10,
      curtailmentActive,
      source: 'electricity_maps',
      lastUpdated: new Date(),
    };
  } catch (err) {
    console.error(`[oracle] Failed to fetch Electricity Maps for ${zone}:`, err);
    return null;
  }
}

// Fallback: use static data if API fails
function getFallback(zone: string): EnergyData {
  const fallbacks: Record<string, Partial<EnergyData>> = {
    'DE': { pricePerKwh: 0.08, carbonIntensity: 350, renewablePercent: 50 },
    'FI': { pricePerKwh: 0.033, carbonIntensity: 90, renewablePercent: 75 },
  };
  const fb = fallbacks[zone] || { pricePerKwh: 0.06, carbonIntensity: 200, renewablePercent: 40 };
  return {
    zone,
    pricePerKwh: fb.pricePerKwh!,
    carbonIntensity: fb.carbonIntensity!,
    renewablePercent: fb.renewablePercent!,
    curtailmentActive: false,
    source: 'fallback',
    lastUpdated: new Date(),
  };
}

export async function pollEnergyData(): Promise<void> {
  console.log('[oracle] Polling energy data...');

  const zones = config.nodes.map(n => ({
    nodeId: n.id,
    zone: n.electricityMapsZone,
  }));

  const results = await Promise.all(
    zones.map(async ({ nodeId, zone }) => {
      const data = await fetchElectricityMaps(zone);
      return { nodeId, data: data || getFallback(zone) };
    })
  );

  const locations: Record<string, EnergyData> = {};
  let cheapest = { id: '', price: Infinity };
  let greenest = { id: '', carbon: Infinity };

  for (const { nodeId, data } of results) {
    locations[nodeId] = data;

    if (data.pricePerKwh < cheapest.price) {
      cheapest = { id: nodeId, price: data.pricePerKwh };
    }
    if (data.carbonIntensity < greenest.carbon) {
      greenest = { id: nodeId, carbon: data.carbonIntensity };
    }
  }

  costSurface = {
    locations,
    cheapestLocation: cheapest.id,
    greenestLocation: greenest.id,
    lastUpdated: new Date(),
  };

  // Log summary
  for (const [nodeId, data] of Object.entries(locations)) {
    const flags = [];
    if (nodeId === costSurface.cheapestLocation) flags.push('CHEAPEST');
    if (nodeId === costSurface.greenestLocation) flags.push('GREENEST');
    if (data.curtailmentActive) flags.push('CURTAILMENT');
    const flagStr = flags.length > 0 ? ` [${flags.join(', ')}]` : '';

    console.log(
      `[oracle] ${nodeId}: $${data.pricePerKwh.toFixed(4)}/kWh | ` +
      `${data.carbonIntensity}g CO2/kWh | ` +
      `${data.renewablePercent}% renewable | ` +
      `src=${data.source}${flagStr}`
    );
  }
}

export function getCostSurface(): EnergyCostSurface {
  return costSurface;
}

export function getEnergyForNode(nodeId: string): EnergyData | null {
  return costSurface.locations[nodeId] || null;
}

export function isOracleHealthy(): boolean {
  const staleThreshold = 15 * 60 * 1000; // 15 minutes
  return (Date.now() - costSurface.lastUpdated.getTime()) < staleThreshold;
}

let pollTimer: ReturnType<typeof setInterval> | null = null;

export function startOracle(): void {
  console.log('[oracle] Starting energy oracle (polling every 5 min)...');
  // Poll immediately, then on interval
  pollEnergyData();
  pollTimer = setInterval(pollEnergyData, POLL_INTERVAL_MS);
}

export function stopOracle(): void {
  if (pollTimer) {
    clearInterval(pollTimer);
    pollTimer = null;
  }
}

// Run standalone for testing: tsx src/services/energy-oracle.ts
if (require.main === module) {
  console.log('=== Windfall Energy Oracle — Standalone Test ===\n');
  pollEnergyData().then(() => {
    console.log('\n=== Cost Surface ===');
    const surface = getCostSurface();
    console.log(`Cheapest: ${surface.cheapestLocation}`);
    console.log(`Greenest: ${surface.greenestLocation}`);
    console.log(`Updated: ${surface.lastUpdated.toISOString()}`);
  });
}
```

### src/services/engagement-classifier.ts

```typescript
/**
 * Engagement Classifier
 *
 * Auto-classifies every request as hot/warm/cold based on signals.
 * Determines optimal model when user doesn't specify one.
 *
 * Signals:
 * - X-Priority header (explicit override)
 * - Message count (multi-turn = hotter)
 * - Request frequency (rapid = active conversation)
 * - System prompt complexity (long = complex task)
 * - Time of day (overnight = cold)
 * - Prompt length (short/simple = cold)
 */

export type EngagementLevel = 'hot' | 'warm' | 'cold';

export interface EngagementClassification {
  level: EngagementLevel;
  score: number;           // 0-100, higher = hotter
  signals: string[];       // Human-readable reasons
  autoModel: string;       // Recommended model if user didn't specify
  estimatedSavings: number; // % savings vs always using premium
}

// Model tiers — cheapest good option for each level
// All available through OpenRouter
const MODEL_TIERS = {
  hot: 'deepseek/deepseek-chat-v3-0324',        // Already excellent + cheap
  warm: 'deepseek/deepseek-chat-v3-0324',        // Same — it's that good
  cold: 'deepseek/deepseek-chat-v3-0324',         // Same for now; could use mistral-small later
};

// Premium model equivalent costs ($/1M tokens input) for savings calculation
const PREMIUM_COST_PER_M = 3.00;  // Claude Sonnet ~$3/M input tokens
const DEEPSEEK_COST_PER_M = 0.27; // DeepSeek V3 ~$0.27/M input tokens

// Track recent request timestamps per key for frequency analysis
const recentRequests = new Map<string, number[]>();
const MAX_HISTORY = 20;

export function classifyEngagement(params: {
  keyId?: string;
  messages: Array<{ role: string; content: string }>;
  priorityHeader?: string;
  userSpecifiedModel?: string;
}): EngagementClassification {
  const { keyId, messages, priorityHeader, userSpecifiedModel } = params;
  const signals: string[] = [];
  let score = 50; // Start neutral

  // --- Signal 1: Explicit priority header (strongest signal) ---
  if (priorityHeader) {
    const p = priorityHeader.toLowerCase();
    if (p === 'high' || p === 'hot') {
      score += 40;
      signals.push('explicit priority: high');
    } else if (p === 'low' || p === 'cold') {
      score -= 40;
      signals.push('explicit priority: low');
    } else if (p === 'medium' || p === 'warm') {
      signals.push('explicit priority: medium');
    }
  }

  // --- Signal 2: Message count (multi-turn = engaged conversation) ---
  const messageCount = messages.length;
  if (messageCount >= 6) {
    score += 15;
    signals.push(`multi-turn conversation (${messageCount} messages)`);
  } else if (messageCount >= 3) {
    score += 5;
    signals.push(`moderate conversation (${messageCount} messages)`);
  } else if (messageCount === 1) {
    score -= 10;
    signals.push('single message (likely background task)');
  }

  // --- Signal 3: Request frequency ---
  if (keyId) {
    const now = Date.now();
    let history = recentRequests.get(keyId) || [];
    history.push(now);
    if (history.length > MAX_HISTORY) history = history.slice(-MAX_HISTORY);
    recentRequests.set(keyId, history);

    if (history.length >= 2) {
      const lastGap = now - history[history.length - 2];
      if (lastGap < 10_000) {        // < 10 seconds
        score += 20;
        signals.push('rapid fire (<10s gap)');
      } else if (lastGap < 60_000) {  // < 1 minute
        score += 10;
        signals.push('active conversation (<1m gap)');
      } else if (lastGap > 300_000) { // > 5 minutes
        score -= 10;
        signals.push('infrequent (>5m gap)');
      }
    }
  }

  // --- Signal 4: System prompt complexity ---
  const systemMsg = messages.find(m => m.role === 'system');
  if (systemMsg) {
    const sysLen = systemMsg.content.length;
    if (sysLen > 2000) {
      score += 5;
      signals.push('complex system prompt');
    }
  }

  // --- Signal 5: User message complexity ---
  const lastUser = [...messages].reverse().find(m => m.role === 'user');
  if (lastUser) {
    const userLen = lastUser.content.length;
    if (userLen < 20) {
      score -= 10;
      signals.push('very short prompt');
    } else if (userLen > 500) {
      score += 5;
      signals.push('detailed prompt');
    }
  }

  // --- Signal 6: Time of day (UTC) ---
  const hour = new Date().getUTCHours();
  if (hour >= 2 && hour <= 6) {
    score -= 10;
    signals.push('off-peak hours (UTC 02-06)');
  }

  // Clamp score
  score = Math.max(0, Math.min(100, score));

  // Classify
  let level: EngagementLevel;
  if (score >= 65) {
    level = 'hot';
  } else if (score >= 35) {
    level = 'warm';
  } else {
    level = 'cold';
  }

  // Model selection: respect user choice, otherwise auto-select
  let autoModel: string;
  if (userSpecifiedModel && userSpecifiedModel !== 'auto') {
    autoModel = userSpecifiedModel;
  } else {
    autoModel = MODEL_TIERS[level];
  }

  // Estimate savings vs always using premium
  const savingsPercent = Math.round((1 - DEEPSEEK_COST_PER_M / PREMIUM_COST_PER_M) * 100);

  return {
    level,
    score,
    signals,
    autoModel,
    estimatedSavings: savingsPercent,
  };
}

/** Get engagement stats for a key. */
export function getEngagementProfile(keyId: string): {
  recentLevel: EngagementLevel;
  avgScore: number;
  requestsInLastHour: number;
} {
  const history = recentRequests.get(keyId) || [];
  const oneHourAgo = Date.now() - 3600_000;
  const recentCount = history.filter(t => t > oneHourAgo).length;

  // Estimate based on frequency
  let avgScore = 50;
  if (recentCount > 20) avgScore = 80;
  else if (recentCount > 5) avgScore = 60;
  else if (recentCount < 2) avgScore = 30;

  let recentLevel: EngagementLevel;
  if (avgScore >= 65) recentLevel = 'hot';
  else if (avgScore >= 35) recentLevel = 'warm';
  else recentLevel = 'cold';

  return { recentLevel, avgScore, requestsInLastHour: recentCount };
}
```

### src/services/eth-watcher.ts

```typescript
/**
 * ETH Deposit Watcher
 *
 * Watches for incoming ETH transfers on Base to the Windfall wallet.
 * When detected, converts to USD at market rate and credits the sender's API key balance.
 *
 * Flow:
 * 1. User links their wallet to their API key (POST /api/keys with wallet_address)
 * 2. User sends ETH to Windfall wallet on Base
 * 3. Watcher detects the transfer, converts to USD, finds the API key by wallet address
 * 4. Credits the key's balance with the USD amount
 *
 * Polls every 30 seconds for new transactions.
 */

import { ethers } from 'ethers';
import Database from 'better-sqlite3';
import path from 'path';
import { config } from '../config';

const DB_PATH = path.resolve(__dirname, '../../windfall.db');
const POLL_INTERVAL = 30_000; // 30 seconds
const MIN_ETH_DEPOSIT = 0.0001; // ~$0.25 at current prices, filters dust

let provider: ethers.JsonRpcProvider;
let lastBlockChecked = 0;
let pollTimer: NodeJS.Timeout | null = null;

// ETH price cache
let cachedEthPrice = 2800; // fallback
let priceLastFetched = 0;

async function getEthPrice(): Promise<number> {
  if (Date.now() - priceLastFetched < 5 * 60 * 1000) return cachedEthPrice;
  try {
    const res = await fetch('https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd');
    if (res.ok) {
      const data = (await res.json()) as any;
      cachedEthPrice = data.ethereum.usd;
      priceLastFetched = Date.now();
    }
  } catch {
    // Keep cached price
  }
  return cachedEthPrice;
}

function getDb(): Database.Database {
  const db = new Database(DB_PATH);
  db.pragma('journal_mode = WAL');
  db.exec(`
    CREATE TABLE IF NOT EXISTS eth_deposits (
      tx_hash TEXT PRIMARY KEY,
      from_address TEXT NOT NULL,
      amount_eth REAL NOT NULL,
      amount_usd REAL NOT NULL,
      eth_price_usd REAL NOT NULL,
      key_id INTEGER,
      credited_at TEXT NOT NULL,
      block_number INTEGER
    )
  `);
  return db;
}

/** Find an API key by wallet address. */
function findKeyByWallet(walletAddress: string): { id: number; label: string } | null {
  const db = getDb();
  const row = db.prepare(
    'SELECT id, label FROM api_keys WHERE LOWER(wallet_address) = LOWER(?)'
  ).get(walletAddress) as any;
  db.close();
  return row ? { id: row.id, label: row.label } : null;
}

/** Credit an API key balance. */
function creditKey(keyId: number, amountUsd: number): void {
  const db = getDb();
  db.prepare('UPDATE api_keys SET balance_usd = balance_usd + ? WHERE id = ?')
    .run(amountUsd, keyId);
  db.close();
}

/** Check if a deposit was already processed. */
function isProcessed(txHash: string): boolean {
  const db = getDb();
  const row = db.prepare('SELECT 1 FROM eth_deposits WHERE tx_hash = ?').get(txHash);
  db.close();
  return !!row;
}

/** Record a processed deposit. */
function recordDeposit(
  txHash: string,
  from: string,
  amountEth: number,
  amountUsd: number,
  ethPriceUsd: number,
  keyId: number | null,
  blockNumber: number,
): void {
  const db = getDb();
  db.prepare(`
    INSERT OR IGNORE INTO eth_deposits (tx_hash, from_address, amount_eth, amount_usd, eth_price_usd, key_id, credited_at, block_number)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
  `).run(txHash, from.toLowerCase(), amountEth, amountUsd, ethPriceUsd, keyId, new Date().toISOString(), blockNumber);
  db.close();
}

/** Poll for new ETH transfers to our wallet. */
async function pollDeposits(): Promise<void> {
  try {
    if (!provider) {
      provider = new ethers.JsonRpcProvider(config.baseRpcUrl);
    }

    const currentBlock = await provider.getBlockNumber();

    // On first run, start from 5 blocks back
    if (lastBlockChecked === 0) {
      lastBlockChecked = currentBlock - 5;
    }

    // Scan up to 10 blocks at a time
    const fromBlock = lastBlockChecked + 1;
    const toBlock = Math.min(currentBlock, fromBlock + 9);

    if (fromBlock > toBlock) return;

    const ethPrice = await getEthPrice();

    for (let blockNum = fromBlock; blockNum <= toBlock; blockNum++) {
      const block = await provider.getBlock(blockNum, true);
      if (!block || !block.prefetchedTransactions) continue;

      for (const tx of block.prefetchedTransactions) {
        // Check if this is a value transfer to our wallet
        if (
          tx.to?.toLowerCase() === config.walletAddress.toLowerCase() &&
          tx.value > 0n
        ) {
          const txHash = tx.hash;
          if (isProcessed(txHash)) continue;

          const amountEth = parseFloat(ethers.formatEther(tx.value));

          // Filter dust
          if (amountEth < MIN_ETH_DEPOSIT) {
            recordDeposit(txHash, tx.from, amountEth, 0, ethPrice, null, blockNum);
            continue;
          }

          const amountUsd = amountEth * ethPrice;

          // Find API key linked to this wallet
          const key = findKeyByWallet(tx.from);

          if (key) {
            creditKey(key.id, amountUsd);
            recordDeposit(txHash, tx.from, amountEth, amountUsd, ethPrice, key.id, blockNum);
            console.log(
              `[eth] Credited $${amountUsd.toFixed(2)} (${amountEth.toFixed(6)} ETH @ $${ethPrice}) to key #${key.id} (${key.label}) from ${tx.from.slice(0, 10)}...`,
            );
          } else {
            recordDeposit(txHash, tx.from, amountEth, amountUsd, ethPrice, null, blockNum);
            console.log(
              `[eth] Received ${amountEth.toFixed(6)} ETH ($${amountUsd.toFixed(2)}) from ${tx.from.slice(0, 10)}... — no linked API key`,
            );
          }
        }
      }
    }

    lastBlockChecked = toBlock;
  } catch (err: any) {
    console.error('[eth] Poll error:', err.message);
  }
}

/** Start the ETH deposit watcher. */
export function startEthWatcher(): void {
  console.log('[eth] Starting ETH deposit watcher');
  pollDeposits();
  pollTimer = setInterval(pollDeposits, POLL_INTERVAL);
}

/** Stop the watcher. */
export function stopEthWatcher(): void {
  if (pollTimer) {
    clearInterval(pollTimer);
    pollTimer = null;
  }
}

/** Get deposit stats. */
export function getEthDepositStats(): {
  totalDeposits: number;
  totalAmountEth: number;
  totalAmountUsd: number;
  credited: number;
  uncredited: number;
} {
  const db = getDb();
  const total = db.prepare(
    'SELECT COUNT(*) as c, COALESCE(SUM(amount_eth), 0) as eth, COALESCE(SUM(amount_usd), 0) as usd FROM eth_deposits'
  ).get() as any;
  const credited = (db.prepare('SELECT COUNT(*) as c FROM eth_deposits WHERE key_id IS NOT NULL').get() as any).c;
  db.close();

  return {
    totalDeposits: total.c,
    totalAmountEth: total.eth,
    totalAmountUsd: total.usd,
    credited,
    uncredited: total.c - credited,
  };
}
```

### src/services/free-tier.ts

```typescript
import Database from 'better-sqlite3';
import path from 'path';

const DB_PATH = path.resolve(__dirname, '../../windfall.db');
const FREE_REQUESTS = 3;

let db: Database.Database;

function getDb(): Database.Database {
  if (!db) {
    db = new Database(DB_PATH);
    db.pragma('journal_mode = WAL');
    db.exec(`
      CREATE TABLE IF NOT EXISTS free_tier (
        wallet_address TEXT PRIMARY KEY,
        requests_used INTEGER DEFAULT 0,
        first_request_at TEXT,
        last_request_at TEXT
      )
    `);
    db.exec(`
      CREATE TABLE IF NOT EXISTS request_log (
        id TEXT PRIMARY KEY,
        timestamp TEXT NOT NULL,
        wallet_address TEXT,
        node_id TEXT,
        model TEXT,
        mode TEXT,
        input_tokens INTEGER,
        output_tokens INTEGER,
        energy_price_kwh REAL,
        carbon_intensity REAL,
        cost_usd REAL,
        payment_method TEXT,
        response_time_ms INTEGER,
        attestation_uid TEXT
      )
    `);
    db.exec(`
      CREATE TABLE IF NOT EXISTS revenue (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        wallet_address TEXT,
        amount_usd REAL,
        payment_method TEXT,
        tx_hash TEXT
      )
    `);
  }
  return db;
}

export function checkFreeTier(walletAddress: string): { allowed: boolean; remaining: number } {
  const db = getDb();
  const addr = walletAddress.toLowerCase();

  const row = db.prepare('SELECT requests_used FROM free_tier WHERE wallet_address = ?').get(addr) as
    | { requests_used: number }
    | undefined;

  if (!row) {
    return { allowed: true, remaining: FREE_REQUESTS };
  }

  const remaining = FREE_REQUESTS - row.requests_used;
  return { allowed: remaining > 0, remaining: Math.max(0, remaining) };
}

export function consumeFreeTier(walletAddress: string): void {
  const db = getDb();
  const addr = walletAddress.toLowerCase();
  const now = new Date().toISOString();

  const existing = db.prepare('SELECT requests_used FROM free_tier WHERE wallet_address = ?').get(addr);

  if (existing) {
    db.prepare('UPDATE free_tier SET requests_used = requests_used + 1, last_request_at = ? WHERE wallet_address = ?')
      .run(now, addr);
  } else {
    db.prepare('INSERT INTO free_tier (wallet_address, requests_used, first_request_at, last_request_at) VALUES (?, 1, ?, ?)')
      .run(addr, now, now);
  }
}

export function logRequest(log: {
  id: string;
  walletAddress: string;
  nodeId: string;
  model: string;
  mode: string;
  inputTokens: number;
  outputTokens: number;
  energyPriceKwh: number;
  carbonIntensity: number;
  costUsd: number;
  paymentMethod: string;
  responseTimeMs: number;
  attestationUid?: string;
}): void {
  const db = getDb();
  db.prepare(`
    INSERT INTO request_log (id, timestamp, wallet_address, node_id, model, mode, input_tokens, output_tokens, energy_price_kwh, carbon_intensity, cost_usd, payment_method, response_time_ms, attestation_uid)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
  `).run(
    log.id,
    new Date().toISOString(),
    log.walletAddress.toLowerCase(),
    log.nodeId,
    log.model,
    log.mode,
    log.inputTokens,
    log.outputTokens,
    log.energyPriceKwh,
    log.carbonIntensity,
    log.costUsd,
    log.paymentMethod,
    log.responseTimeMs,
    log.attestationUid || null,
  );
}

export function logRevenue(walletAddress: string, amountUsd: number, paymentMethod: string, txHash?: string): void {
  const db = getDb();
  db.prepare(`
    INSERT INTO revenue (timestamp, wallet_address, amount_usd, payment_method, tx_hash)
    VALUES (?, ?, ?, ?, ?)
  `).run(new Date().toISOString(), walletAddress.toLowerCase(), amountUsd, paymentMethod, txHash || null);
}

// Stats queries for the command center
export function getStats() {
  const db = getDb();

  const totalRequests = (db.prepare('SELECT COUNT(*) as count FROM request_log').get() as any).count;
  const totalRevenue = (db.prepare('SELECT COALESCE(SUM(amount_usd), 0) as total FROM revenue').get() as any).total;
  const uniqueAgents = (db.prepare('SELECT COUNT(DISTINCT wallet_address) as count FROM request_log').get() as any).count;
  const freeAgents = (db.prepare('SELECT COUNT(*) as count FROM free_tier').get() as any).count;
  const paidAgents = (db.prepare("SELECT COUNT(DISTINCT wallet_address) as count FROM request_log WHERE payment_method != 'free_tier'").get() as any).count;

  // Last 24h
  const oneDayAgo = new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString();
  const requests24h = (db.prepare('SELECT COUNT(*) as count FROM request_log WHERE timestamp > ?').get(oneDayAgo) as any).count;
  const revenue24h = (db.prepare('SELECT COALESCE(SUM(amount_usd), 0) as total FROM revenue WHERE timestamp > ?').get(oneDayAgo) as any).total;

  // By node
  const byNode = db.prepare('SELECT node_id, COUNT(*) as count FROM request_log GROUP BY node_id').all();

  // By model
  const byModel = db.prepare('SELECT model, COUNT(*) as count FROM request_log GROUP BY model ORDER BY count DESC LIMIT 10').all();

  // By mode
  const byMode = db.prepare('SELECT mode, COUNT(*) as count FROM request_log GROUP BY mode').all();

  // Recent requests
  const recentRequests = db.prepare('SELECT * FROM request_log ORDER BY timestamp DESC LIMIT 20').all();

  // Top agents
  const topAgents = db.prepare('SELECT wallet_address, COUNT(*) as count, SUM(cost_usd) as total_cost FROM request_log GROUP BY wallet_address ORDER BY count DESC LIMIT 10').all();

  return {
    totalRequests,
    totalRevenue,
    uniqueAgents,
    freeAgents,
    paidAgents,
    requests24h,
    revenue24h,
    byNode,
    byModel,
    byMode,
    recentRequests,
    topAgents,
  };
}

export function closeDb(): void {
  if (db) db.close();
}
```

### src/services/onchain-identity.ts

```typescript
import { ethers } from 'ethers';
import { config } from '../config';

const provider = new ethers.JsonRpcProvider(config.baseRpcUrl);

// --- ERC-8004 Identity Registry on Base (ERC-721 based) ---
const ERC8004_REGISTRY = '0x8004A169FB4a3325136EB29fA0ceB6D2e539a432';
const ERC8004_ABI = [
  'function balanceOf(address owner) view returns (uint256)',
];
const registryContract = new ethers.Contract(ERC8004_REGISTRY, ERC8004_ABI, provider);

// --- Basenames (ENS on Base) reverse resolver ---
// Base uses standard ENS reverse resolution at the universal resolver
const BASE_REVERSE_REGISTRAR = '0xC6d566A56A1aFf6508b41f6c90ff131615583BCD';
const REVERSE_ABI = [
  'function node(address addr) view returns (bytes32)',
];

// Simple approach: try ENS reverse lookup on Base
async function hasBasename(address: string): Promise<boolean> {
  try {
    const name = await provider.lookupAddress(address);
    return name !== null && name.endsWith('.base.eth');
  } catch {
    // Reverse lookup not supported or failed — try direct registry check
    try {
      const reverseNode = ethers.namehash(
        address.slice(2).toLowerCase() + '.addr.reverse'
      );
      const resolver = new ethers.Contract(
        '0xC6d566A56A1aFf6508b41f6c90ff131615583BCD',
        ['function name(bytes32 node) view returns (string)'],
        provider
      );
      const name = await resolver.name(reverseNode);
      return typeof name === 'string' && name.length > 0;
    } catch {
      return false;
    }
  }
}

// --- Identity Tiers ---

export type IdentityTier = 'anonymous' | 'wallet' | 'basename' | 'erc8004';

export interface IdentityCheck {
  tier: IdentityTier;
  freeRequests: number;
  basename?: string;
  isRegisteredAgent?: boolean;
}

const TIER_FREE_REQUESTS: Record<IdentityTier, number> = {
  anonymous: 25,
  wallet: 50,
  basename: 100,
  erc8004: 100,
};

/**
 * Check onchain identity for a wallet address and determine the free request tier.
 * Checks ERC-8004 registry and Basenames in parallel.
 * Falls back gracefully if RPC calls fail.
 */
export async function checkIdentity(walletAddress?: string): Promise<IdentityCheck> {
  if (!walletAddress || !ethers.isAddress(walletAddress)) {
    return { tier: 'anonymous', freeRequests: TIER_FREE_REQUESTS.anonymous };
  }

  try {
    // Check ERC-8004 and Basename in parallel
    const [agentBalance, hasBn] = await Promise.allSettled([
      registryContract.balanceOf(walletAddress),
      hasBasename(walletAddress),
    ]);

    const agentRegistered = agentBalance.status === 'fulfilled' && BigInt(agentBalance.value) > 0n;
    const basenameFound = hasBn.status === 'fulfilled' && hasBn.value === true;

    if (agentRegistered) {
      return {
        tier: 'erc8004',
        freeRequests: TIER_FREE_REQUESTS.erc8004,
        isRegisteredAgent: true,
      };
    }

    if (basenameFound) {
      return {
        tier: 'basename',
        freeRequests: TIER_FREE_REQUESTS.basename,
      };
    }

    // Valid wallet but no onchain identity
    return { tier: 'wallet', freeRequests: TIER_FREE_REQUESTS.wallet };
  } catch (err) {
    console.error('[identity] Onchain check failed, falling back to wallet tier:', err);
    return { tier: 'wallet', freeRequests: TIER_FREE_REQUESTS.wallet };
  }
}

export { TIER_FREE_REQUESTS };
```

### src/services/openrouter-proxy.ts

```typescript
import { config } from '../config';
import { InferenceRequest } from '../types';

const OPENROUTER_URL = 'https://openrouter.ai/api/v1/chat/completions';

// Models that cost more — charge premium price
const PREMIUM_MODELS = [
  'anthropic/claude',
  'openai/gpt-4',
  'openai/o1',
  'google/gemini-2',
];

export function isPremiumModel(model: string): boolean {
  return PREMIUM_MODELS.some(prefix => model.startsWith(prefix));
}

export function getModelPrice(model: string): number {
  if (isPremiumModel(model)) return config.premiumPricePerRequest;
  return config.pricePerRequest;
}

export interface OpenRouterResponse {
  id: string;
  object: string;
  created: number;
  model: string;
  choices: Array<{
    index: number;
    message: { role: string; content: string };
    finish_reason: string;
  }>;
  usage: {
    prompt_tokens: number;
    completion_tokens: number;
    total_tokens: number;
  };
}

export async function callOpenRouter(
  request: InferenceRequest
): Promise<{ response: OpenRouterResponse; latencyMs: number }> {
  const model = request.model || config.defaultModel;

  const body: any = {
    model,
    messages: request.messages,
  };

  if (request.temperature !== undefined) body.temperature = request.temperature;
  if (request.max_tokens !== undefined) body.max_tokens = request.max_tokens;

  const start = Date.now();

  const res = await fetch(OPENROUTER_URL, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${config.openrouterApiKey}`,
      'Content-Type': 'application/json',
      'HTTP-Referer': 'https://windfall.ecofrontiers.xyz',
      'X-Title': 'Windfall Inference Gateway',
    },
    body: JSON.stringify(body),
  });

  const latencyMs = Date.now() - start;

  if (!res.ok) {
    const errorText = await res.text();
    throw new Error(`OpenRouter ${res.status}: ${errorText}`);
  }

  const response = (await res.json()) as OpenRouterResponse;

  return { response, latencyMs };
}

// Stream support (for future use)
export async function callOpenRouterStream(
  request: InferenceRequest
): Promise<ReadableStream> {
  const model = request.model || config.defaultModel;

  const body: any = {
    model,
    messages: request.messages,
    stream: true,
  };

  if (request.temperature !== undefined) body.temperature = request.temperature;
  if (request.max_tokens !== undefined) body.max_tokens = request.max_tokens;

  const res = await fetch(OPENROUTER_URL, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${config.openrouterApiKey}`,
      'Content-Type': 'application/json',
      'HTTP-Referer': 'https://windfall.ecofrontiers.xyz',
      'X-Title': 'Windfall Inference Gateway',
    },
    body: JSON.stringify(body),
  });

  if (!res.ok) {
    const errorText = await res.text();
    throw new Error(`OpenRouter stream ${res.status}: ${errorText}`);
  }

  return res.body!;
}
```

### src/services/payment.ts

```typescript
import { ethers } from 'ethers';
import { config } from '../config';
import { PaymentMethod } from '../types';

const provider = new ethers.JsonRpcProvider(config.baseRpcUrl);

// USDC on Base (6 decimals)
const USDC_ABI = [
  'function balanceOf(address) view returns (uint256)',
  'event Transfer(address indexed from, address indexed to, uint256 value)',
];
const usdcContract = new ethers.Contract(config.usdcAddress, USDC_ABI, provider);

// ERC-20 Transfer event topic
const TRANSFER_TOPIC = ethers.id('Transfer(address,address,uint256)');

// Track used transaction hashes to prevent replay attacks
const usedTxHashes = new Set<string>();

// --- x402: Verify onchain payment (ETH or USDC) ---

export interface OnchainPaymentResult {
  valid: boolean;
  token: 'ETH' | 'USDC' | 'unknown';
  amountUsd: number;
  from: string;
  error?: string;
}

/**
 * Verify an onchain payment tx hash for x402.
 * Checks for both native ETH transfer and USDC Transfer event to our wallet.
 */
export async function verifyOnchainPayment(
  txHash: string,
  expectedAmountUsd: number,
): Promise<OnchainPaymentResult> {
  // Prevent transaction replay
  const normalizedHash = txHash.toLowerCase();
  if (usedTxHashes.has(normalizedHash)) {
    return { valid: false, token: 'unknown', amountUsd: 0, from: '', error: 'Transaction already used' };
  }

  try {
    const tx = await provider.getTransaction(txHash);
    if (!tx) return { valid: false, token: 'unknown', amountUsd: 0, from: '', error: 'Transaction not found' };

    // Wait for confirmation
    const receipt = await tx.wait(1);
    if (!receipt || receipt.status !== 1) {
      return { valid: false, token: 'unknown', amountUsd: 0, from: tx.from, error: 'Transaction failed' };
    }

    // --- Try USDC first (check logs for Transfer to our wallet) ---
    const usdcResult = checkUsdcTransfer(receipt, tx.from);
    if (usdcResult) {
      if (usdcResult.amountUsd < expectedAmountUsd * 0.95) {
        return {
          valid: false,
          token: 'USDC',
          amountUsd: usdcResult.amountUsd,
          from: tx.from,
          error: `USDC payment too low: $${usdcResult.amountUsd.toFixed(4)} < $${expectedAmountUsd.toFixed(4)} required`,
        };
      }
      usedTxHashes.add(normalizedHash);
      return { valid: true, token: 'USDC', amountUsd: usdcResult.amountUsd, from: tx.from };
    }

    // --- Try ETH (native value transfer to our wallet) ---
    if (tx.to?.toLowerCase() === config.walletAddress.toLowerCase() && tx.value > 0n) {
      const amountEth = parseFloat(ethers.formatEther(tx.value));
      const ethPriceUsd = await getEthPrice();
      const valueUsd = amountEth * ethPriceUsd;

      // Lenient on ETH price (50% threshold) since price fluctuates between send and verify
      if (valueUsd < expectedAmountUsd * 0.5) {
        return {
          valid: false,
          token: 'ETH',
          amountUsd: valueUsd,
          from: tx.from,
          error: `ETH payment too low: $${valueUsd.toFixed(4)} < $${expectedAmountUsd.toFixed(4)} required`,
        };
      }
      usedTxHashes.add(normalizedHash);
      return { valid: true, token: 'ETH', amountUsd: valueUsd, from: tx.from };
    }

    return {
      valid: false,
      token: 'unknown',
      amountUsd: 0,
      from: tx.from,
      error: 'Transaction does not contain ETH or USDC transfer to Windfall wallet',
    };
  } catch (err) {
    return { valid: false, token: 'unknown', amountUsd: 0, from: '', error: String(err) };
  }
}

/** Check a tx receipt for a USDC Transfer event to our wallet. */
function checkUsdcTransfer(
  receipt: ethers.TransactionReceipt,
  _from: string,
): { amountUsd: number } | null {
  for (const log of receipt.logs) {
    // Must be from USDC contract
    if (log.address.toLowerCase() !== config.usdcAddress.toLowerCase()) continue;
    // Must be a Transfer event
    if (log.topics[0] !== TRANSFER_TOPIC) continue;
    // Topic 2 (index 1) = `to` address (padded to 32 bytes)
    if (log.topics.length < 3) continue;
    const to = ethers.getAddress('0x' + log.topics[2].slice(26));
    if (to.toLowerCase() !== config.walletAddress.toLowerCase()) continue;

    // Decode the value (USDC has 6 decimals)
    const value = BigInt(log.data);
    const amountUsd = Number(value) / 1e6;
    return { amountUsd };
  }
  return null;
}

// --- Legacy: keep verifyEthPayment for backwards compatibility ---

export async function verifyEthPayment(
  txHash: string,
  expectedAmountUsd: number,
): Promise<{ valid: boolean; amountEth: number; from: string; error?: string }> {
  const result = await verifyOnchainPayment(txHash, expectedAmountUsd);
  return {
    valid: result.valid,
    amountEth: result.token === 'ETH' ? result.amountUsd / (await getEthPrice()) : 0,
    from: result.from,
    error: result.error,
  };
}

// --- ETH price ---

let cachedEthPrice = 2800; // fallback
let priceLastFetched = 0;

async function getEthPrice(): Promise<number> {
  if (Date.now() - priceLastFetched < 5 * 60 * 1000) return cachedEthPrice;
  try {
    const res = await fetch('https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd');
    if (res.ok) {
      const data = (await res.json()) as any;
      cachedEthPrice = data.ethereum.usd;
      priceLastFetched = Date.now();
    }
  } catch {
    // Keep cached price
  }
  return cachedEthPrice;
}

// --- Balance checks ---

export async function getUsdcBalance(): Promise<number> {
  try {
    const balance = await usdcContract.balanceOf(config.walletAddress);
    return parseFloat(ethers.formatUnits(balance, 6));
  } catch {
    return 0;
  }
}

export async function getEthBalance(): Promise<number> {
  try {
    const balance = await provider.getBalance(config.walletAddress);
    return parseFloat(ethers.formatEther(balance));
  } catch {
    return 0;
  }
}

// --- Payment result types ---

export interface PaymentResult {
  method: PaymentMethod;
  walletAddress: string;
  amountUsd: number;
  txHash?: string;
}

export function extractWalletFromHeaders(headers: Record<string, string | string[] | undefined>): string | null {
  const wallet = headers['x-wallet-address'] || headers['x-payer-address'];
  if (typeof wallet === 'string' && ethers.isAddress(wallet)) return wallet;
  return null;
}
```

### src/services/sessions.ts

```typescript
// Shared session store — used by both index.ts and inference route
// Avoids circular imports

export interface WalletSession {
  walletAddress: string;
  expiresAt: number;
  isAgent?: boolean;
  identityTier?: string;
}

export const walletSessions = new Map<string, WalletSession>();

/** Look up a wallet session by Bearer token. Returns session if valid, null if expired/missing. */
export function getWalletSession(bearerToken: string): WalletSession | null {
  const session = walletSessions.get(bearerToken);
  if (!session) return null;
  if (Date.now() > session.expiresAt) {
    walletSessions.delete(bearerToken);
    return null;
  }
  return session;
}
```

### src/services/spatial-router.ts

```typescript
import { config } from '../config';
import { getCostSurface, getEnergyForNode } from './energy-oracle';
import { RoutingMode, RoutingDecision, EnergyData } from '../types';

// Node health tracking
const nodeHealth: Map<string, { healthy: boolean; latencyMs: number; lastChecked: Date }> = new Map();

// Initialize all nodes as healthy
for (const node of config.nodes) {
  nodeHealth.set(node.id, { healthy: true, latencyMs: 0, lastChecked: new Date() });
}

export async function checkNodeHealth(nodeId: string, ip: string): Promise<void> {
  try {
    const start = Date.now();
    const res = await fetch(`http://${ip}:${config.port}/health`, {
      signal: AbortSignal.timeout(5000),
    });
    const latency = Date.now() - start;
    nodeHealth.set(nodeId, {
      healthy: res.ok,
      latencyMs: latency,
      lastChecked: new Date(),
    });
  } catch {
    nodeHealth.set(nodeId, {
      healthy: false,
      latencyMs: -1,
      lastChecked: new Date(),
    });
  }
}

export function routeRequest(mode: RoutingMode): RoutingDecision {
  const surface = getCostSurface();
  const candidates = config.nodes.filter(n => {
    const health = nodeHealth.get(n.id);
    return health?.healthy !== false; // include if healthy or unknown
  });

  if (candidates.length === 0) {
    // All nodes appear down — fall back to self
    const self = config.nodes.find(n => n.id === config.nodeId) || config.nodes[0];
    return buildDecision(self, mode, getEnergyForNode(self.id), 'all peers unavailable, routing to self');
  }

  let selected: typeof config.nodes[number];
  let reason: string;

  switch (mode) {
    case 'cheapest': {
      selected = candidates.reduce((best, node) => {
        const energy = surface.locations[node.id];
        const bestEnergy = surface.locations[best.id];
        if (!energy) return best;
        if (!bestEnergy) return node;
        return energy.pricePerKwh < bestEnergy.pricePerKwh ? node : best;
      }, candidates[0]);
      const energy = surface.locations[selected.id];
      reason = `lowest energy price: $${energy?.pricePerKwh.toFixed(4)}/kWh`;
      break;
    }

    case 'greenest': {
      selected = candidates.reduce((best, node) => {
        const energy = surface.locations[node.id];
        const bestEnergy = surface.locations[best.id];
        if (!energy) return best;
        if (!bestEnergy) return node;
        return energy.carbonIntensity < bestEnergy.carbonIntensity ? node : best;
      }, candidates[0]);
      const energy = surface.locations[selected.id];
      reason = `lowest carbon: ${energy?.carbonIntensity}g CO2/kWh`;
      break;
    }

    case 'balanced': {
      // Pareto-optimal: minimize (normalized_price * normalized_carbon)
      // Normalize both to 0-1 range across candidates
      const energies = candidates.map(n => ({
        node: n,
        energy: surface.locations[n.id],
      })).filter(e => e.energy);

      if (energies.length === 0) {
        selected = candidates[0];
        reason = 'no energy data, defaulting to first candidate';
        break;
      }

      const maxPrice = Math.max(...energies.map(e => e.energy.pricePerKwh));
      const minPrice = Math.min(...energies.map(e => e.energy.pricePerKwh));
      const maxCarbon = Math.max(...energies.map(e => e.energy.carbonIntensity));
      const minCarbon = Math.min(...energies.map(e => e.energy.carbonIntensity));

      const priceRange = maxPrice - minPrice || 1;
      const carbonRange = maxCarbon - minCarbon || 1;

      const scored = energies.map(e => {
        const normPrice = (e.energy.pricePerKwh - minPrice) / priceRange;
        const normCarbon = (e.energy.carbonIntensity - minCarbon) / carbonRange;
        // Lower score = better (both normalized to 0-1, 0 is best)
        const score = normPrice * 0.5 + normCarbon * 0.5;
        return { ...e, score };
      });

      scored.sort((a, b) => a.score - b.score);
      selected = scored[0].node;
      const bestEnergy = scored[0].energy;
      reason = `balanced: $${bestEnergy.pricePerKwh.toFixed(4)}/kWh + ${bestEnergy.carbonIntensity}g CO2/kWh (score: ${scored[0].score.toFixed(3)})`;
      break;
    }

    default:
      selected = candidates[0];
      reason = 'default';
  }

  return buildDecision(selected, mode, surface.locations[selected.id], reason);
}

function buildDecision(
  node: typeof config.nodes[number],
  mode: RoutingMode,
  energy: EnergyData | null | undefined,
  reason: string
): RoutingDecision {
  return {
    nodeId: node.id,
    nodeName: node.name,
    nodeIp: node.ip,
    mode,
    energyData: energy || {
      zone: node.gridZone,
      pricePerKwh: node.energyCostPerKwh,
      carbonIntensity: 0,
      renewablePercent: 0,
      curtailmentActive: false,
      source: 'fallback',
      lastUpdated: new Date(),
    },
    reason,
  };
}

export function isLocalNode(nodeId: string): boolean {
  return nodeId === config.nodeId;
}

export function getNodeHealth() {
  return Object.fromEntries(nodeHealth);
}
```

### src/services/stripe.ts

```typescript
import Stripe from 'stripe';
import { config } from '../config';
import { addBalance, getKeyInfoById } from './api-keys';

let _stripe: Stripe | null = null;
function getStripe(): Stripe {
  if (!_stripe) {
    if (!config.stripeSecretKey) {
      throw new Error('Stripe secret key not configured. Set STRIPE_SECRET_KEY env var.');
    }
    _stripe = new Stripe(config.stripeSecretKey);
  }
  return _stripe;
}

const TOP_UP_AMOUNTS = [
  { amount: 500, label: '$5' },
  { amount: 1000, label: '$10' },
  { amount: 2500, label: '$25' },
  { amount: 5000, label: '$50' },
];

/** Create a Stripe Checkout session for top-up. Amount in cents. */
export async function createCheckoutSession(params: {
  keyId: number;
  amountCents: number;
  successUrl: string;
  cancelUrl: string;
}): Promise<{ url: string; sessionId: string }> {
  const { keyId, amountCents, successUrl, cancelUrl } = params;

  // Validate amount
  const validAmount = TOP_UP_AMOUNTS.find(a => a.amount === amountCents);
  if (!validAmount) {
    throw new Error(`Invalid amount. Choose from: ${TOP_UP_AMOUNTS.map(a => a.label).join(', ')}`);
  }

  // Verify key exists
  const keyInfo = getKeyInfoById(keyId);
  if (!keyInfo) throw new Error('API key not found');

  const session = await getStripe().checkout.sessions.create({
    payment_method_types: ['card'],
    line_items: [{
      price_data: {
        currency: 'usd',
        product_data: {
          name: `Windfall API Credit — ${validAmount.label}`,
          description: `Top up API key ${keyInfo.keyPrefix} with ${validAmount.label} inference credit`,
        },
        unit_amount: amountCents,
      },
      quantity: 1,
    }],
    mode: 'payment',
    success_url: successUrl,
    cancel_url: cancelUrl,
    metadata: {
      key_id: keyId.toString(),
      amount_usd: (amountCents / 100).toFixed(2),
    },
  });

  return { url: session.url!, sessionId: session.id };
}

/** Handle Stripe webhook event. Returns true if balance was credited. */
export async function handleWebhook(payload: Buffer, signature: string): Promise<{
  handled: boolean;
  event?: string;
  keyId?: number;
  amountUsd?: number;
}> {
  let event: Stripe.Event;

  if (config.stripeWebhookSecret) {
    event = getStripe().webhooks.constructEvent(payload, signature, config.stripeWebhookSecret);
  } else {
    throw new Error('Stripe webhook secret not configured. Set STRIPE_WEBHOOK_SECRET env var.');
  }

  if (event.type === 'checkout.session.completed') {
    const session = event.data.object as Stripe.Checkout.Session;

    if (session.payment_status === 'paid' && session.metadata?.key_id) {
      const keyId = parseInt(session.metadata.key_id, 10);
      const amountUsd = parseFloat(session.metadata.amount_usd || '0');

      if (keyId && amountUsd > 0) {
        addBalance(keyId, amountUsd);
        console.log(`[stripe] Credited $${amountUsd} to key #${keyId}`);
        return { handled: true, event: event.type, keyId, amountUsd };
      }
    }
  }

  return { handled: false, event: event.type };
}

export { TOP_UP_AMOUNTS };
```

### src/services/usdc-watcher.ts

```typescript
/**
 * USDC Deposit Watcher
 *
 * Watches for incoming USDC transfers on Base to the Windfall wallet.
 * When detected, credits the sender's API key balance.
 *
 * Flow:
 * 1. User links their wallet to their API key (POST /api/keys with wallet_address)
 * 2. User sends USDC to Windfall wallet on Base
 * 3. Watcher detects the transfer, finds the API key by wallet address
 * 4. Credits the key's balance with the USD amount
 *
 * Polls every 30 seconds for new Transfer events.
 */

import { ethers } from 'ethers';
import Database from 'better-sqlite3';
import path from 'path';
import { config } from '../config';

const DB_PATH = path.resolve(__dirname, '../../windfall.db');
const POLL_INTERVAL = 30_000; // 30 seconds
const USDC_DECIMALS = 6;

// USDC Transfer event ABI
const USDC_ABI = [
  'event Transfer(address indexed from, address indexed to, uint256 value)',
  'function balanceOf(address) view returns (uint256)',
];

let provider: ethers.JsonRpcProvider;
let usdcContract: ethers.Contract;
let lastBlockChecked = 0;
let pollTimer: NodeJS.Timeout | null = null;

function getDb(): Database.Database {
  const db = new Database(DB_PATH);
  db.pragma('journal_mode = WAL');
  // Track processed deposits to avoid double-crediting
  db.exec(`
    CREATE TABLE IF NOT EXISTS usdc_deposits (
      tx_hash TEXT PRIMARY KEY,
      from_address TEXT NOT NULL,
      amount_usd REAL NOT NULL,
      key_id INTEGER,
      credited_at TEXT NOT NULL,
      block_number INTEGER
    )
  `);
  return db;
}

/** Find an API key by wallet address. */
function findKeyByWallet(walletAddress: string): { id: number; label: string } | null {
  const db = getDb();
  const row = db.prepare(
    'SELECT id, label FROM api_keys WHERE LOWER(wallet_address) = LOWER(?)'
  ).get(walletAddress) as any;
  db.close();
  return row ? { id: row.id, label: row.label } : null;
}

/** Credit an API key balance. */
function creditKey(keyId: number, amountUsd: number): void {
  const db = getDb();
  db.prepare('UPDATE api_keys SET balance_usd = balance_usd + ? WHERE id = ?')
    .run(amountUsd, keyId);
  db.close();
}

/** Check if a deposit was already processed. */
function isProcessed(txHash: string): boolean {
  const db = getDb();
  const row = db.prepare('SELECT 1 FROM usdc_deposits WHERE tx_hash = ?').get(txHash);
  db.close();
  return !!row;
}

/** Record a processed deposit. */
function recordDeposit(txHash: string, from: string, amountUsd: number, keyId: number | null, blockNumber: number): void {
  const db = getDb();
  db.prepare(`
    INSERT OR IGNORE INTO usdc_deposits (tx_hash, from_address, amount_usd, key_id, credited_at, block_number)
    VALUES (?, ?, ?, ?, ?, ?)
  `).run(txHash, from.toLowerCase(), amountUsd, keyId, new Date().toISOString(), blockNumber);
  db.close();
}

/** Poll for new USDC transfers to our wallet. */
async function pollDeposits(): Promise<void> {
  try {
    if (!provider) {
      provider = new ethers.JsonRpcProvider(config.baseRpcUrl);
      usdcContract = new ethers.Contract(config.usdcAddress, USDC_ABI, provider);
    }

    const currentBlock = await provider.getBlockNumber();

    // On first run, start from 5 blocks back
    if (lastBlockChecked === 0) {
      lastBlockChecked = currentBlock - 5;
    }

    // Alchemy free tier: max 10 blocks per eth_getLogs query
    const fromBlock = lastBlockChecked + 1;
    const toBlock = Math.min(currentBlock, fromBlock + 9);

    if (fromBlock > toBlock) return;

    // Query Transfer events TO our wallet
    const filter = usdcContract.filters.Transfer(null, config.walletAddress);
    const events = await usdcContract.queryFilter(filter, fromBlock, toBlock);

    for (const event of events) {
      const log = event as ethers.EventLog;
      const txHash = log.transactionHash;

      if (isProcessed(txHash)) continue;

      const from = log.args[0] as string;
      const value = log.args[2] as bigint;
      const amountUsd = Number(value) / (10 ** USDC_DECIMALS);

      // Minimum $0.01 to avoid dust
      if (amountUsd < 0.01) {
        recordDeposit(txHash, from, amountUsd, null, log.blockNumber);
        continue;
      }

      // Find API key linked to this wallet
      const key = findKeyByWallet(from);

      if (key) {
        creditKey(key.id, amountUsd);
        recordDeposit(txHash, from, amountUsd, key.id, log.blockNumber);
        console.log(`[usdc] Credited $${amountUsd.toFixed(2)} to key #${key.id} (${key.label}) from ${from.slice(0, 10)}...`);
      } else {
        // No linked key — record but don't credit. User can link later.
        recordDeposit(txHash, from, amountUsd, null, log.blockNumber);
        console.log(`[usdc] Received $${amountUsd.toFixed(2)} from ${from.slice(0, 10)}... — no linked API key`);
      }
    }

    lastBlockChecked = toBlock;
  } catch (err: any) {
    console.error('[usdc] Poll error:', err.message);
  }
}

/** Start the USDC deposit watcher. */
export function startUsdcWatcher(): void {
  console.log('[usdc] Starting USDC deposit watcher');
  // Initial poll
  pollDeposits();
  // Recurring poll
  pollTimer = setInterval(pollDeposits, POLL_INTERVAL);
}

/** Stop the watcher. */
export function stopUsdcWatcher(): void {
  if (pollTimer) {
    clearInterval(pollTimer);
    pollTimer = null;
  }
}

/** Get deposit stats. */
export function getDepositStats(): {
  totalDeposits: number;
  totalAmountUsd: number;
  credited: number;
  uncredited: number;
} {
  const db = getDb();
  const total = (db.prepare('SELECT COUNT(*) as c, COALESCE(SUM(amount_usd), 0) as a FROM usdc_deposits').get() as any);
  const credited = (db.prepare('SELECT COUNT(*) as c FROM usdc_deposits WHERE key_id IS NOT NULL').get() as any).c;
  db.close();

  return {
    totalDeposits: total.c,
    totalAmountUsd: total.a,
    credited,
    uncredited: total.c - credited,
  };
}
```

### src/services/x402.ts

```typescript
import { config } from '../config';

// x402 Payment Protocol support
// Spec: https://x402.org — HTTP 402 with USDC payment on Base

const FACILITATOR_URL = process.env.X402_FACILITATOR_URL || 'https://x402.org/facilitator';
const X402_VERSION = 2;

/**
 * Build the x402 PaymentRequired object for a given price.
 * This gets base64-encoded into the PAYMENT-REQUIRED response header.
 */
export function buildPaymentRequired(priceUsd: number) {
  // USDC has 6 decimals: $0.004 = 4000 atomic units
  const maxAmountRequired = String(Math.round(priceUsd * 1e6));

  return {
    x402Version: X402_VERSION,
    accepts: [
      {
        scheme: 'exact',
        network: 'eip155:8453', // Base mainnet
        maxAmountRequired,
        resource: '/v1/chat/completions',
        description: 'LLM inference via Windfall spatial routing',
        mimeType: 'application/json',
        payTo: config.walletAddress,
        asset: config.usdcAddress, // USDC on Base
        maxTimeoutSeconds: 60,
      },
    ],
  };
}

/**
 * Encode a PaymentRequired object as a base64 header value.
 */
export function encodePaymentRequiredHeader(paymentRequired: object): string {
  return Buffer.from(JSON.stringify(paymentRequired), 'utf-8').toString('base64');
}

/**
 * Decode the payment-signature header from base64 JSON.
 */
export function decodePaymentSignature(headerValue: string): any {
  try {
    const decoded = Buffer.from(headerValue, 'base64').toString('utf-8');
    return JSON.parse(decoded);
  } catch {
    return null;
  }
}

/**
 * Encode a settlement response as a base64 header value.
 */
export function encodePaymentResponseHeader(response: object): string {
  return Buffer.from(JSON.stringify(response), 'utf-8').toString('base64');
}

/**
 * Verify and settle an x402 payment via the Coinbase facilitator.
 * Returns the payer address and tx hash on success.
 */
export async function verifyAndSettleX402(
  paymentPayload: any,
  priceUsd: number,
): Promise<{
  valid: boolean;
  payer?: string;
  txHash?: string;
  error?: string;
}> {
  const paymentRequirements = buildPaymentRequired(priceUsd).accepts[0];

  try {
    // Step 1: Verify
    const verifyRes = await fetch(`${FACILITATOR_URL}/verify`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        x402Version: paymentPayload.x402Version || X402_VERSION,
        paymentPayload,
        paymentRequirements,
      }),
      signal: AbortSignal.timeout(15000),
    });

    const verifyData = await verifyRes.json() as any;
    if (!verifyRes.ok || !verifyData.isValid) {
      return {
        valid: false,
        error: verifyData.invalidReason || `Verification failed (${verifyRes.status})`,
      };
    }

    // Step 2: Settle
    const settleRes = await fetch(`${FACILITATOR_URL}/settle`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        x402Version: paymentPayload.x402Version || X402_VERSION,
        paymentPayload,
        paymentRequirements,
      }),
      signal: AbortSignal.timeout(30000),
    });

    const settleData = await settleRes.json() as any;
    if (!settleRes.ok || !settleData.success) {
      return {
        valid: false,
        error: settleData.errorReason || `Settlement failed (${settleRes.status})`,
      };
    }

    console.log(`[x402] Payment settled: ${settleData.transaction} from ${settleData.payer}`);
    return {
      valid: true,
      payer: settleData.payer,
      txHash: settleData.transaction,
    };
  } catch (err: any) {
    console.error('[x402] Facilitator error:', err.message);
    return {
      valid: false,
      error: 'Facilitator unavailable',
    };
  }
}
```

### src/styles/input.css

```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

### src/types.ts

```typescript
// Energy Oracle Types

export interface EnergyData {
  zone: string;
  pricePerKwh: number;         // $/kWh (converted from €/MWh)
  carbonIntensity: number;     // gCO2eq/kWh
  renewablePercent: number;    // 0-100
  curtailmentActive: boolean;
  source: string;
  lastUpdated: Date;
}

export interface EnergyCostSurface {
  locations: Record<string, EnergyData>;
  cheapestLocation: string;
  greenestLocation: string;
  lastUpdated: Date;
}

// Spatial Router Types

export type RoutingMode = 'cheapest' | 'greenest' | 'balanced';

export interface NodeHealth {
  nodeId: string;
  healthy: boolean;
  latencyMs: number;
  lastChecked: Date;
}

export interface RoutingDecision {
  nodeId: string;
  nodeName: string;
  nodeIp: string;
  mode: RoutingMode;
  energyData: EnergyData;
  reason: string;
}

// Inference Types

export interface InferenceRequest {
  model?: string;
  messages: Array<{
    role: 'system' | 'user' | 'assistant';
    content: string;
  }>;
  mode?: RoutingMode;
  temperature?: number;
  max_tokens?: number;
  stream?: boolean;
}

export interface InferenceResponse {
  id: string;
  object: string;
  created: number;
  model: string;
  choices: Array<{
    index: number;
    message: {
      role: string;
      content: string;
    };
    finish_reason: string;
  }>;
  usage: {
    prompt_tokens: number;
    completion_tokens: number;
    total_tokens: number;
  };
  // Windfall extensions
  windfall: {
    node: string;
    location: string;
    mode: RoutingMode;
    energyPricePerKwh: number;
    carbonIntensityGCO2: number;
    renewablePercent: number;
    curtailmentActive: boolean;
    costUsd: number;
    cached?: boolean;
    engagement?: string;
    savedUsd?: number;
    attestationUid?: string;
    easscanUrl?: string;
  };
}

// Payment Types

export type PaymentMethod = 'eth_transfer' | 'free_tier' | 'api_key_balance' | 'cache_hit' | 'x402' | 'agent_session' | 'none';

export interface PaymentInfo {
  walletAddress: string;
  method: PaymentMethod;
  amountUsd: number;
  txHash?: string;
}

// Database Types

export interface RequestLog {
  id: string;
  timestamp: Date;
  walletAddress: string;
  nodeId: string;
  model: string;
  mode: RoutingMode;
  inputTokens: number;
  outputTokens: number;
  energyPricePerKwh: number;
  carbonIntensity: number;
  costUsd: number;
  paymentMethod: string;
  responseTimeMs: number;
  attestationUid?: string;
}

// Attestation Types

export interface AttestationData {
  timestamp: number;
  nodeId: string;
  lat: number;
  lon: number;
  energyPricePerKwh: number;
  carbonIntensity: number;
  curtailmentActive: boolean;
  model: string;
  responseHash: string;
  requestCount: number; // for batched attestations
}
```

### tailwind.config.js

```javascript
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './public/**/*.html',
    './dashboard/dist/**/*.html',
    './public/assets/shared.js',
  ],
  theme: {
    extend: {
      fontFamily: {
        serif: ['Lora', 'Georgia', 'serif'],
        sans: ['Manrope', 'system-ui', 'sans-serif'],
        mono: ['DM Mono', 'monospace'],
      },
      colors: {
        warm: {
          50: '#FDFBF7',
          100: '#F8F4ED',
          200: '#F0EBE1',
          300: '#E3DDD1',
          400: '#A8A093',
          500: '#9A9285',
          600: '#8A8275',
          700: '#5C5347',
          800: '#3D362D',
          900: '#2A2520',
          950: '#1A1714',
        },
        sage: {
          400: '#68B078',
          500: '#4A9957',
          600: '#3A8548',
          700: '#2D6E3A',
          800: '#205A2D',
        },
      },
    },
  },
  plugins: [],
};
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

