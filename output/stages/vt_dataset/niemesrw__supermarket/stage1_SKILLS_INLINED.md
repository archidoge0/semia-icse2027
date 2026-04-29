---
name: supermarket
description: Search grocery products, find store locations, add items to cart, and view profile across all Kroger-family stores — Kroger, Ralphs, Fred Meyer, Harris Teeter, King Soopers, Fry's, QFC, Mariano's, Pick 'n Save, Metro Market, and more. Use when user asks about groceries, food shopping, store locations, or wants to manage their grocery cart.
user-invocable: true
read_when:
  - User asks about grocery products or food items
  - User wants to search for products at a supermarket or grocery store
  - User asks about store locations for Kroger, Ralphs, Fred Meyer, Harris Teeter, King Soopers, Fry's, QFC, Mariano's, or Pick 'n Save
  - User wants to add items to their grocery cart
  - User mentions Kroger, Ralphs, Fred Meyer, Harris Teeter, King Soopers, Fry's, grocery shopping, or food prices
triggers:
  - search kroger
  - search ralphs
  - search fred meyer
  - search harris teeter
  - search king soopers
  - search frys
  - find grocery
  - kroger products
  - ralphs products
  - add to cart
  - grocery stores
  - grocery list
  - food prices
  - supermarket
  - kroger locations
  - kroger login
---

# Supermarket Skill

Search grocery products, find stores, add to cart, and view your profile across all Kroger-family stores (Kroger, Ralphs, Fred Meyer, Harris Teeter, King Soopers, Fry's, QFC, Mariano's, Pick 'n Save, and more) — all through the Kroger API via a hosted OAuth proxy. No API keys or developer accounts needed.

## How This Works (Transparency)

This skill uses a **hosted OAuth proxy** at `us-central1-krocli.cloudfunctions.net` to handle Kroger API authentication. Here's what it does and doesn't do:

**What the proxy handles:**
- Stores the Kroger client_id/client_secret (as Firebase secrets — never exposed to the agent)
- Exchanges authorization codes for tokens during login
- Refreshes expired user tokens

**Privacy guarantees (verifiable in source):**
- User tokens are **deleted from Firestore immediately** after being returned to the agent (`tokenUser.ts:44`)
- Login sessions **expire after 5 minutes** (`callback.ts:10`)
- Firestore rules **deny all direct client access** — only server-side Cloud Functions can read/write
- No tokens are logged — only errors use `console.error`
- The proxy never sees your Kroger username or password (that goes directly to Kroger's OAuth page)

**Full source code:** The proxy is open source at `firebase/functions/src/` in the [krocli repository](https://github.com/BLANXLAIT/krocli). You can audit every function: `authorize.ts`, `callback.ts`, `tokenClient.ts`, `tokenUser.ts`, `tokenRefresh.ts`.

**If you don't trust the hosted proxy**, see "Self-Hosting" at the bottom of this document.

## Architecture

All API calls go through the hosted proxy which handles OAuth credentials. The agent never needs a client_id or client_secret.

**Two token types:**
- **Client token** — for public data (products, locations). Obtained automatically.
- **User token** — for personal data (cart, profile). Requires one-time browser login.

## Getting a Client Token

Before searching products or locations, obtain a client token:

```bash
curl -s -X POST https://us-central1-krocli.cloudfunctions.net/tokenClient
```

Response:
```json
{"access_token": "eyJ...", "expires_in": 1800, "token_type": "bearer"}
```

Cache the `access_token` for subsequent requests. It expires in 30 minutes.

## Searching Products

```bash
curl -s -H "Authorization: Bearer ACCESS_TOKEN" \
  -H "Accept: application/json" \
  "https://api.kroger.com/v1/products?filter.term=milk&filter.limit=10"
```

**Query parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| `filter.term` | Yes | Search term (e.g. "milk", "organic eggs") |
| `filter.locationId` | No | Store ID for local pricing/availability |
| `filter.limit` | No | Max results (default 10, max 50) |

**Response fields to show the user:**
- `data[].productId` — UPC code
- `data[].description` — Product name
- `data[].brand` — Brand name
- `data[].items[].price.regular` — Price (when locationId provided)
- `data[].items[].price.promo` — Sale price (when available)
- `data[].items[].size` — Package size

## Finding Store Locations

```bash
curl -s -H "Authorization: Bearer ACCESS_TOKEN" \
  -H "Accept: application/json" \
  "https://api.kroger.com/v1/locations?filter.zipCode.near=45202&filter.limit=5"
```

**Query parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| `filter.zipCode.near` | Yes | ZIP code to search near |
| `filter.radiusInMiles` | No | Search radius (default 10) |
| `filter.limit` | No | Max results (default 10) |

**Response fields to show the user:**
- `data[].locationId` — Store ID (use for product pricing)
- `data[].name` — Store name
- `data[].address.addressLine1`, `city`, `state`, `zipCode`
- `data[].phone` — Phone number
- `data[].hours` — Operating hours

## User Authentication (for Cart & Profile)

When the user wants to add items to their cart or view their profile, they need to authenticate with Kroger. This is a one-time browser flow.

### Step 1: Generate a session ID and send the login link

Generate a random hex session ID (16-32 characters) and present the login URL to the user as a clickable link:

```
https://us-central1-krocli.cloudfunctions.net/authorize?session_id=SESSION_ID
```

Tell the user: **"Click this link to log in to your Kroger account. Once you see 'Login successful', come back here and let me know."**

### Step 2: Poll for tokens

After the user says they've logged in, poll for their tokens:

```bash
curl -s "https://us-central1-krocli.cloudfunctions.net/tokenUser?session_id=SESSION_ID"
```

- If `{"status": "pending"}` with HTTP 202: user hasn't finished yet. Wait and retry.
- If HTTP 200: tokens are returned. Cache `access_token` and `refresh_token`.

```json
{
  "access_token": "eyJ...",
  "refresh_token": "abc...",
  "expires_in": 1800,
  "token_type": "bearer"
}
```

### Step 3: Use the user token

The user token is needed for cart and profile endpoints.

## Adding to Cart

Requires user token from authentication above.

```bash
curl -s -X PUT \
  -H "Authorization: Bearer USER_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  "https://api.kroger.com/v1/cart/add" \
  -d '{"items": [{"upc": "0011110838049", "quantity": 1}]}'
```

**Request body:**
```json
{
  "items": [
    {"upc": "PRODUCT_ID", "quantity": 1}
  ]
}
```

HTTP 204 means success (no response body).

## Viewing Profile

Requires user token.

```bash
curl -s -H "Authorization: Bearer USER_ACCESS_TOKEN" \
  -H "Accept: application/json" \
  "https://api.kroger.com/v1/identity/profile"
```

## Refreshing an Expired User Token

If a user token returns 401, refresh it:

```bash
curl -s -X POST \
  -H "Content-Type: application/json" \
  "https://us-central1-krocli.cloudfunctions.net/tokenRefresh" \
  -d '{"refresh_token": "REFRESH_TOKEN"}'
```

Response includes new `access_token` and `refresh_token`. Cache both.

## Token Management Summary

| Token | How to get | Expires | Refresh |
|-------|-----------|---------|---------|
| Client | `POST /tokenClient` | 30 min | Just request a new one |
| User | Browser login flow | 30 min | `POST /tokenRefresh` with refresh_token |

## Error Handling

| HTTP Status | Meaning | Action |
|-------------|---------|--------|
| 401 | Token expired | Refresh or re-obtain token |
| 403 | Forbidden | Token lacks required scope |
| 429 | Rate limited | Wait and retry |
| 400 | Bad request | Check parameters |

## Typical Workflows

### "Search for milk near me"
1. Get client token via `POST /tokenClient`
2. Ask user for ZIP code (or use a previously known one)
3. Find nearest store via locations API
4. Search products with `filter.locationId` for local pricing

### "Add bananas to my Kroger cart"
1. Check if user token is cached; if not, start login flow
2. Search for "bananas" to get the UPC
3. Confirm product with user
4. `PUT /cart/add` with the UPC

### "What Kroger stores are near 90210?"
1. Get client token
2. Search locations with `filter.zipCode.near=90210`
3. Format results with name, address, hours

## Token Persistence

After a successful user login, save the refresh token and preferred ZIP code to your long-term memory so the user doesn't have to log in again next session.

**After login, remember:**
- `kroger_refresh_token`: the refresh_token from the login flow
- `kroger_zip_code`: the user's preferred ZIP code (if provided)
- `kroger_store_id`: the user's preferred store locationId (if identified)

**At the start of a session**, check your memory for a saved `kroger_refresh_token`. If found:
1. Call `POST /tokenRefresh` with the saved refresh_token
2. If it succeeds, use the new access_token — no login needed
3. If it fails (e.g. token revoked), clear the saved token and start a fresh login flow

**Important:** Only save the refresh_token, never the access_token (it expires in 30 minutes and is useless to persist).

## Self-Hosting the Proxy

If you prefer not to use the hosted proxy, you can run your own. The full source is in the [krocli repo](https://github.com/BLANXLAIT/krocli) under `firebase/`.

### Option 1: Deploy your own Firebase proxy

1. Create a Kroger developer app at [developer.kroger.com](https://developer.kroger.com/)
   - **Scopes**: `product.compact`, `cart.basic:write`, `profile.compact`
   - **Redirect URI**: `https://YOUR-PROJECT.cloudfunctions.net/callback`
2. Clone the repo and set up Firebase:
   ```bash
   git clone https://github.com/BLANXLAIT/krocli.git
   cd krocli/firebase
   firebase init
   firebase functions:secrets:set KROGER_CLIENT_ID
   firebase functions:secrets:set KROGER_CLIENT_SECRET
   ```
3. Update `CALLBACK_URL` in `callback.ts` and `authorize.ts` to point to your project
4. Deploy:
   ```bash
   firebase deploy --only functions,firestore:rules
   ```
5. Replace all `us-central1-krocli.cloudfunctions.net` URLs in this skill with your own project URL

### Option 2: Use the krocli CLI directly (no proxy at all)

If you have Go installed, you can skip the proxy entirely:

```bash
go install github.com/blanxlait/krocli/cmd/krocli@latest
krocli auth credentials set /path/to/your/kroger-creds.json
krocli products search --term "milk"
krocli auth login   # browser OAuth, tokens stored in OS keyring
krocli cart add --upc 0011110838049
```

In this mode, all API calls go directly to `api.kroger.com` using your own credentials. No proxy involved. Tokens are stored locally in your OS keyring.

## [Additional Markdown]

### CLAUDE.md

# krocli

Kroger-family grocery CLI + OpenClaw skill. Covers all Kroger-owned banners: Kroger, Ralphs, Fred Meyer, Harris Teeter, King Soopers, Fry's, QFC, Mariano's, Pick 'n Save, etc.

## Build & Run
```bash
make build        # → bin/krocli
make lint         # golangci-lint
```

## Architecture
- `cmd/krocli/main.go` → `internal/cmd.Execute()`
- Kong CLI with subcommands: auth, products, locations, cart, identity
- Two auth modes: client_credentials (search) and authorization_code (cart/identity)
- Tokens stored in OS keyring via 99designs/keyring
- Credentials in `~/.config/krocli/credentials.json`
- Output: `-j` JSON, `-p` plain/TSV, default human-friendly to stderr

## OpenClaw Skill
- Published on ClawHub as `supermarket` (slug: `supermarket`, owner: `niemesrw`)
- Install: `clawhub install supermarket`
- Skill source: `SKILL.md` (frontmatter + API instructions)
- Metadata: `_meta.json`

### README.md

# krocli

CLI and [OpenClaw](https://openclaw.com) skill for the [Kroger API](https://developer.kroger.com/). Works with all Kroger-family stores: Kroger, Ralphs, Fred Meyer, Harris Teeter, King Soopers, Fry's, QFC, Mariano's, Pick 'n Save, and more.

## Install

```bash
go install github.com/blanxlait/krocli/cmd/krocli@latest
```

Or build from source:

```bash
make build    # → bin/krocli
```

## Setup

krocli works out of the box — no Kroger developer account required. It uses a hosted OAuth proxy so you can start searching immediately.

```bash
krocli products search --term "milk"    # Just works
krocli auth login                       # Browser login for cart/profile
krocli auth status                      # Shows "Mode: hosted"
```

### Bring Your Own Credentials (optional)

If you prefer to use your own Kroger developer app:

1. Go to [developer.kroger.com](https://developer.kroger.com/) and create an app.
   - **Scopes**: `product.compact`, `cart.basic:write`, `profile.compact`
   - **Redirect URI**: `http://localhost:8080/callback`
2. Import your credentials:

```bash
krocli auth credentials set /path/to/creds.json
```

This switches krocli to **local mode**, talking directly to the Kroger API. Remove `~/.config/krocli/credentials.json` to switch back to hosted mode.

## Authentication

There are two auth modes:

- **Client credentials** — automatic, used for product/location searches
- **Authorization code** — required for cart and identity; run `krocli auth login` to complete the browser OAuth flow

```bash
krocli auth login       # Browser OAuth → stores refresh token
krocli auth status      # Show current auth state and mode (hosted/local)
```

## Usage

### Products

```bash
krocli products search --term "milk"
krocli products search --term "bread" --location-id 01400376 --limit 5
krocli products get 0011110838049
```

### Locations

```bash
krocli locations search --zip-code 45202
krocli locations search --zip-code 45202 --radius 25
krocli locations get 01400376
krocli locations chains
krocli locations departments
```

### Cart (requires `auth login`)

```bash
krocli cart add --upc 0011110838049 --qty 2
```

### Identity (requires `auth login`)

```bash
krocli identity profile
```

## Output Formats

| Flag | Format | Destination |
|------|--------|-------------|
| (none) | Human-friendly | stderr |
| `-j` | JSON | stdout |
| `-p` | Plain/TSV | stdout |

Pipe-friendly: `krocli -j products search --term "eggs" | jq '.data[].description'`

## OpenClaw Skill

This repo is also published as an OpenClaw skill on ClawHub. No CLI install needed — any LLM agent with OpenClaw learns the Kroger API directly.

```bash
clawhub install supermarket
```

Then ask things like "search for organic milk at Ralphs" or "find King Soopers near 80202" and the skill handles it via the hosted proxy.

## Development

```bash
make build    # Build binary
make lint     # Run golangci-lint
make clean    # Remove build artifacts
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "niemesrw",
  "slug": "supermarket",
  "displayName": "Supermarket",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771807474830,
    "commit": "https://github.com/openclaw/skills/commit/3fb8ec6ac6c20ab8ce3e00531ba70cbc598de1d3"
  },
  "history": []
}
```

### cmd/krocli/main.go

```go
package main

import (
	"os"

	"github.com/blanxlait/krocli/internal/cmd"
)

func main() {
	os.Exit(cmd.Execute())
}
```

### firebase/firebase.json

```json
{
  "firestore": {
    "rules": "firestore.rules"
  },
  "functions": [
    {
      "source": "functions",
      "codebase": "default",
      "ignore": ["node_modules", ".git"],
      "predeploy": ["npm --prefix \"$RESOURCE_DIR\" run build"]
    }
  ]
}
```

### firebase/functions/package.json

```json
{
  "name": "krocli-functions",
  "version": "1.0.0",
  "description": "Kroger OAuth proxy for krocli",
  "main": "lib/index.js",
  "scripts": {
    "build": "tsc",
    "build:watch": "tsc --watch",
    "serve": "npm run build && firebase emulators:start --only functions",
    "shell": "npm run build && firebase functions:shell",
    "start": "npm run shell",
    "deploy": "firebase deploy --only functions",
    "logs": "firebase functions:log"
  },
  "engines": {
    "node": "20"
  },
  "dependencies": {
    "firebase-admin": "^12.0.0",
    "firebase-functions": "^6.0.0"
  },
  "devDependencies": {
    "firebase-functions-test": "^3.0.0",
    "typescript": "^5.4.0"
  },
  "private": true
}
```

### firebase/functions/src/authorize.ts

```typescript
import { onRequest } from "firebase-functions/v2/https";
import { defineSecret } from "firebase-functions/params";
import { getFirestore, FieldValue } from "firebase-admin/firestore";
import * as crypto from "crypto";
import { checkRateLimit } from "./rateLimit";

const krogerClientId = defineSecret("KROGER_CLIENT_ID");

const KROGER_AUTHORIZE_URL = "https://api.kroger.com/v1/connect/oauth2/authorize";
const CALLBACK_URL = "https://us-central1-krocli.cloudfunctions.net/callback";

export const authorize = onRequest(
  {
    cors: true,
    region: "us-central1",
    secrets: [krogerClientId],
  },
  async (req, res) => {
    if (req.method !== "GET") {
      res.status(405).json({ error: "Method not allowed" });
      return;
    }

    const sessionId = req.query.session_id as string | undefined;
    if (!sessionId) {
      res.status(400).json({ error: "session_id is required" });
      return;
    }

    if (!/^[0-9a-f]{16,64}$/.test(sessionId)) {
      res.status(400).json({ error: "session_id must be a hex string 16-64 chars" });
      return;
    }

    const ip = req.ip || "unknown";
    const allowed = await checkRateLimit(ip, "authorize", 5, 60);
    if (!allowed) {
      res.status(429).json({ error: "Rate limit exceeded" });
      return;
    }

    const scope = (req.query.scope as string) || "cart.basic:write profile.compact";
    const state = crypto.randomBytes(16).toString("hex");

    const db = getFirestore();
    await db.collection("sessions").doc(state).set({
      session_id: sessionId,
      state,
      created_at: FieldValue.serverTimestamp(),
    });

    const clientId = krogerClientId.value();
    const params = new URLSearchParams({
      client_id: clientId,
      redirect_uri: CALLBACK_URL,
      response_type: "code",
      scope,
      state,
    });

    res.redirect(`${KROGER_AUTHORIZE_URL}?${params.toString()}`);
  }
);
```

### firebase/functions/src/callback.ts

```typescript
import { onRequest } from "firebase-functions/v2/https";
import { defineSecret } from "firebase-functions/params";
import { getFirestore, Timestamp } from "firebase-admin/firestore";

const krogerClientId = defineSecret("KROGER_CLIENT_ID");
const krogerClientSecret = defineSecret("KROGER_CLIENT_SECRET");

const KROGER_TOKEN_URL = "https://api.kroger.com/v1/connect/oauth2/token";
const CALLBACK_URL = "https://us-central1-krocli.cloudfunctions.net/callback";
const SESSION_TTL_MS = 5 * 60 * 1000; // 5 minutes

function htmlPage(title: string, message: string): string {
  return `<!DOCTYPE html>
<html>
<head><title>${title}</title></head>
<body style="font-family:system-ui,sans-serif;display:flex;justify-content:center;align-items:center;height:100vh;margin:0;background:#f5f5f5">
  <div style="text-align:center;background:white;padding:2rem 3rem;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,0.1)">
    <h1>${title}</h1>
    <p>${message}</p>
  </div>
</body>
</html>`;
}

export const callback = onRequest(
  {
    cors: true,
    region: "us-central1",
    secrets: [krogerClientId, krogerClientSecret],
  },
  async (req, res) => {
    if (req.method !== "GET") {
      res.status(405).send(htmlPage("Error", "Method not allowed"));
      return;
    }

    const code = req.query.code as string | undefined;
    const state = req.query.state as string | undefined;

    if (!code || !state) {
      res.status(400).send(htmlPage("Error", "Missing code or state parameter."));
      return;
    }

    const db = getFirestore();
    const sessionRef = db.collection("sessions").doc(state);
    const sessionDoc = await sessionRef.get();

    if (!sessionDoc.exists) {
      res.status(400).send(htmlPage("Error", "Invalid or expired session."));
      return;
    }

    const session = sessionDoc.data()!;
    const createdAt = session.created_at as Timestamp;
    const age = Date.now() - createdAt.toMillis();
    if (age > SESSION_TTL_MS) {
      await sessionRef.delete();
      res.status(400).send(htmlPage("Session Expired", "Your login session has expired. Please try again."));
      return;
    }

    const clientId = krogerClientId.value();
    const clientSecret = krogerClientSecret.value();
    const basicAuth = Buffer.from(`${clientId}:${clientSecret}`).toString("base64");

    try {
      const response = await fetch(KROGER_TOKEN_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded",
          Authorization: `Basic ${basicAuth}`,
        },
        body: new URLSearchParams({
          grant_type: "authorization_code",
          code,
          redirect_uri: CALLBACK_URL,
        }),
      });

      if (!response.ok) {
        const text = await response.text();
        console.error("Kroger token exchange failed:", text);
        res.status(502).send(htmlPage("Error", "Failed to complete login with Kroger. Please try again."));
        return;
      }

      const data = await response.json();

      await sessionRef.update({
        access_token: data.access_token,
        refresh_token: data.refresh_token,
        expires_in: data.expires_in,
        token_type: data.token_type,
        completed: true,
      });

      res.status(200).send(htmlPage(
        "Login Successful!",
        "You can close this tab and return to your terminal."
      ));
    } catch (err) {
      console.error("callback error:", err);
      res.status(500).send(htmlPage("Error", "An unexpected error occurred. Please try again."));
    }
  }
);
```

### firebase/functions/src/index.ts

```typescript
import { initializeApp } from "firebase-admin/app";

initializeApp();

export { tokenClient } from "./tokenClient";
export { authorize } from "./authorize";
export { callback } from "./callback";
export { tokenUser } from "./tokenUser";
export { tokenRefresh } from "./tokenRefresh";
```

### firebase/functions/src/rateLimit.ts

```typescript
import { getFirestore, FieldValue, Timestamp } from "firebase-admin/firestore";
import * as crypto from "crypto";

function hashIp(ip: string): string {
  return crypto.createHash("sha256").update(ip).digest("hex");
}

export async function checkRateLimit(
  ip: string,
  action: string,
  maxRequests: number,
  windowMinutes: number
): Promise<boolean> {
  const db = getFirestore();
  const docKey = `${hashIp(ip)}_${action}`;
  const ref = db.collection("rateLimits").doc(docKey);
  const now = Date.now();
  const windowMs = windowMinutes * 60 * 1000;

  const doc = await ref.get();

  if (!doc.exists) {
    await ref.set({ count: 1, windowStart: Timestamp.now() });
    return true;
  }

  const data = doc.data()!;
  const windowStart = (data.windowStart as Timestamp).toMillis();

  if (now - windowStart > windowMs) {
    await ref.set({ count: 1, windowStart: Timestamp.now() });
    return true;
  }

  if ((data.count as number) >= maxRequests) {
    return false;
  }

  await ref.update({ count: FieldValue.increment(1) });
  return true;
}
```

### firebase/functions/src/tokenClient.ts

```typescript
import { onRequest } from "firebase-functions/v2/https";
import { defineSecret } from "firebase-functions/params";
import { checkRateLimit } from "./rateLimit";

const krogerClientId = defineSecret("KROGER_CLIENT_ID");
const krogerClientSecret = defineSecret("KROGER_CLIENT_SECRET");

const KROGER_TOKEN_URL = "https://api.kroger.com/v1/connect/oauth2/token";

export const tokenClient = onRequest(
  {
    cors: true,
    region: "us-central1",
    secrets: [krogerClientId, krogerClientSecret],
  },
  async (req, res) => {
    if (req.method !== "POST") {
      res.status(405).json({ error: "Method not allowed" });
      return;
    }

    const ip = req.ip || "unknown";
    const allowed = await checkRateLimit(ip, "tokenClient", 10, 1);
    if (!allowed) {
      res.status(429).json({ error: "Rate limit exceeded" });
      return;
    }

    const clientId = krogerClientId.value();
    const clientSecret = krogerClientSecret.value();
    const basicAuth = Buffer.from(`${clientId}:${clientSecret}`).toString("base64");

    try {
      const response = await fetch(KROGER_TOKEN_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded",
          Authorization: `Basic ${basicAuth}`,
        },
        body: new URLSearchParams({
          grant_type: "client_credentials",
          scope: "product.compact",
        }),
      });

      if (!response.ok) {
        const text = await response.text();
        res.status(response.status).json({ error: "Kroger API error", details: text });
        return;
      }

      const data = await response.json();
      res.json({
        access_token: data.access_token,
        expires_in: data.expires_in,
        token_type: data.token_type,
      });
    } catch (err) {
      console.error("tokenClient error:", err);
      res.status(500).json({ error: "Internal server error" });
    }
  }
);
```

### firebase/functions/src/tokenRefresh.ts

```typescript
import { onRequest } from "firebase-functions/v2/https";
import { defineSecret } from "firebase-functions/params";
import { checkRateLimit } from "./rateLimit";

const krogerClientId = defineSecret("KROGER_CLIENT_ID");
const krogerClientSecret = defineSecret("KROGER_CLIENT_SECRET");

const KROGER_TOKEN_URL = "https://api.kroger.com/v1/connect/oauth2/token";

export const tokenRefresh = onRequest(
  {
    cors: true,
    region: "us-central1",
    secrets: [krogerClientId, krogerClientSecret],
  },
  async (req, res) => {
    if (req.method !== "POST") {
      res.status(405).json({ error: "Method not allowed" });
      return;
    }

    const ip = req.ip || "unknown";
    const allowed = await checkRateLimit(ip, "tokenRefresh", 10, 1);
    if (!allowed) {
      res.status(429).json({ error: "Rate limit exceeded" });
      return;
    }

    const { refresh_token: refreshToken } = req.body || {};
    if (!refreshToken) {
      res.status(400).json({ error: "refresh_token is required" });
      return;
    }

    const clientId = krogerClientId.value();
    const clientSecret = krogerClientSecret.value();
    const basicAuth = Buffer.from(`${clientId}:${clientSecret}`).toString("base64");

    try {
      const response = await fetch(KROGER_TOKEN_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded",
          Authorization: `Basic ${basicAuth}`,
        },
        body: new URLSearchParams({
          grant_type: "refresh_token",
          refresh_token: refreshToken,
        }),
      });

      if (!response.ok) {
        const text = await response.text();
        res.status(response.status).json({ error: "Kroger API error", details: text });
        return;
      }

      const data = await response.json();
      res.json({
        access_token: data.access_token,
        refresh_token: data.refresh_token,
        expires_in: data.expires_in,
        token_type: data.token_type,
      });
    } catch (err) {
      console.error("tokenRefresh error:", err);
      res.status(500).json({ error: "Internal server error" });
    }
  }
);
```

### firebase/functions/src/tokenUser.ts

```typescript
import { onRequest } from "firebase-functions/v2/https";
import { getFirestore } from "firebase-admin/firestore";

export const tokenUser = onRequest(
  {
    cors: true,
    region: "us-central1",
  },
  async (req, res) => {
    if (req.method !== "GET") {
      res.status(405).json({ error: "Method not allowed" });
      return;
    }

    const sessionId = req.query.session_id as string | undefined;
    if (!sessionId) {
      res.status(400).json({ error: "session_id is required" });
      return;
    }

    const db = getFirestore();
    const snapshot = await db
      .collection("sessions")
      .where("session_id", "==", sessionId)
      .where("completed", "==", true)
      .limit(1)
      .get();

    if (snapshot.empty) {
      res.status(202).json({ status: "pending" });
      return;
    }

    const doc = snapshot.docs[0];
    const data = doc.data();

    res.json({
      access_token: data.access_token,
      refresh_token: data.refresh_token,
      expires_in: data.expires_in,
      token_type: data.token_type,
    });

    await doc.ref.delete();
  }
);
```

### firebase/functions/tsconfig.json

```json
{
  "compilerOptions": {
    "module": "commonjs",
    "noImplicitReturns": true,
    "noUnusedLocals": true,
    "outDir": "lib",
    "rootDir": "src",
    "sourceMap": true,
    "strict": true,
    "target": "es2022",
    "esModuleInterop": true,
    "skipLibCheck": true
  },
  "compileOnSave": true,
  "include": ["src"]
}
```

### internal/cmd/auth.go

```go
package cmd

import (
	"bufio"
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"os/exec"
	"runtime"
	"strings"

	"github.com/blanxlait/krocli/internal/config"
	"github.com/blanxlait/krocli/internal/krogerapi"
	"github.com/blanxlait/krocli/internal/telegram"
	"github.com/blanxlait/krocli/internal/ui"
)

type AuthCmd struct {
	Login       AuthLoginCmd       `cmd:"" help:"Login via browser OAuth flow."`
	Status      AuthStatusCmd      `cmd:"" help:"Show current auth state."`
	Credentials AuthCredentialsCmd `cmd:"" help:"Manage API credentials."`
}

type AuthLoginCmd struct {
	SendLinkTelegram bool `name:"send-link-telegram" help:"Send OAuth login URL via Telegram instead of opening a browser."`
}

func (c *AuthLoginCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}

	openURL := openBrowser
	if c.SendLinkTelegram {
		openURL = sendViaTelegram
	}

	// creds is nil in hosted mode
	return krogerapi.LoginFlow(creds, openURL)
}

// stdinReader is used for prompting; tests replace this.
var stdinReader = func() *bufio.Reader { return bufio.NewReader(os.Stdin) }

func sendViaTelegram(loginURL string) error {
	cfg := config.OpenClawIntegration()
	if cfg == nil {
		var err error
		cfg, err = config.LoadTelegramConfig()
		if err != nil {
			if !errors.Is(err, config.ErrNoTelegramConfig) {
				return fmt.Errorf("load telegram config: %w", err)
			}
			cfg, err = promptAndSaveTelegramConfig()
			if err != nil {
				return fmt.Errorf("telegram configuration: %w", err)
			}
		}
	}

	msg := fmt.Sprintf("Kroger login URL:\n%s", loginURL)
	if err := telegram.SendMessage(cfg.BotToken, cfg.ChatID, msg); err != nil {
		return fmt.Errorf("send telegram message: %w", err)
	}
	ui.Success("Login URL sent via Telegram.")
	return nil
}

func promptAndSaveTelegramConfig() (*config.TelegramConfig, error) {
	reader := stdinReader()

	fmt.Fprint(os.Stderr, "Telegram bot token: ")
	botToken, err := reader.ReadString('\n')
	if err != nil {
		return nil, fmt.Errorf("read bot token: %w", err)
	}
	botToken = strings.TrimSpace(botToken)

	fmt.Fprint(os.Stderr, "Telegram chat ID: ")
	chatID, err := reader.ReadString('\n')
	if err != nil {
		return nil, fmt.Errorf("read chat ID: %w", err)
	}
	chatID = strings.TrimSpace(chatID)

	if botToken == "" || chatID == "" {
		return nil, fmt.Errorf("bot token and chat ID are required")
	}

	cfg := &config.TelegramConfig{BotToken: botToken, ChatID: chatID}
	if err := config.SaveTelegramConfig(cfg); err != nil {
		return nil, fmt.Errorf("save telegram config: %w", err)
	}
	ui.Success("Telegram config saved.")
	return cfg, nil
}

type AuthStatusCmd struct{}

func (c *AuthStatusCmd) Run(flags *RootFlags) error {
	if config.IsHostedMode() {
		ui.Info("Mode: hosted")
	} else {
		ui.Info("Mode: local")
	}
	clientOK, userOK := krogerapi.AuthStatus()
	if clientOK {
		ui.Success("Client token: valid")
	} else {
		ui.Warn("Client token: not available")
	}
	if userOK {
		ui.Success("User token: valid")
	} else {
		ui.Warn("User token: not available (run: krocli auth login)")
	}
	return nil
}

type AuthCredentialsCmd struct {
	Set AuthCredentialsSetCmd `cmd:"" help:"Import credentials from a JSON file."`
}

type AuthCredentialsSetCmd struct {
	Path string `arg:"" help:"Path to JSON file with client_id and client_secret."`
}

func (c *AuthCredentialsSetCmd) Run(flags *RootFlags) error {
	data, err := os.ReadFile(c.Path)
	if err != nil {
		return err
	}
	var creds config.Credentials
	if err := json.Unmarshal(data, &creds); err != nil {
		return err
	}
	if creds.ClientID == "" || creds.ClientSecret == "" {
		return errMissingCreds
	}
	if err := config.SaveCredentials(&creds); err != nil {
		return err
	}
	ui.Success("Credentials saved.")
	return nil
}

var errMissingCreds = errString("JSON must contain client_id and client_secret")

type errString string

func (e errString) Error() string { return string(e) }

func openBrowser(url string) error {
	switch runtime.GOOS {
	case "darwin":
		return exec.Command("open", url).Start()
	case "linux":
		return exec.Command("xdg-open", url).Start()
	default:
		return exec.Command("rundll32", "url.dll,FileProtocolHandler", url).Start()
	}
}
```

### internal/cmd/auth_test.go

```go
package cmd

import (
	"bufio"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/blanxlait/krocli/internal/telegram"
)

func TestAuthCredentialsSetCmd_Run(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	// Write a valid creds file
	credsFile := filepath.Join(tmp, "creds.json")
	data, _ := json.Marshal(map[string]string{
		"client_id":     "test-id",
		"client_secret": "test-secret",
	})
	if err := os.WriteFile(credsFile, data, 0o600); err != nil {
		t.Fatalf("write creds: %v", err)
	}

	cmd := &AuthCredentialsSetCmd{Path: credsFile}
	flags := &RootFlags{}
	if err := cmd.Run(flags); err != nil {
		t.Fatalf("Run: %v", err)
	}

	// Verify saved
	saved, err := os.ReadFile(filepath.Join(tmp, ".config", "krocli", "credentials.json"))
	if err != nil {
		t.Fatalf("read saved: %v", err)
	}
	var creds map[string]string
	if err := json.Unmarshal(saved, &creds); err != nil {
		t.Fatalf("unmarshal saved: %v", err)
	}
	if creds["client_id"] != "test-id" {
		t.Errorf("client_id = %q", creds["client_id"])
	}
}

func TestAuthCredentialsSetCmd_MissingFields(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	credsFile := filepath.Join(tmp, "creds.json")
	if err := os.WriteFile(credsFile, []byte(`{"client_id":"only-id"}`), 0o600); err != nil {
		t.Fatalf("write creds: %v", err)
	}

	cmd := &AuthCredentialsSetCmd{Path: credsFile}
	flags := &RootFlags{}
	if err := cmd.Run(flags); err == nil {
		t.Fatal("expected error for missing client_secret")
	}
}

func TestAuthCredentialsSetCmd_BadPath(t *testing.T) {
	cmd := &AuthCredentialsSetCmd{Path: "/nonexistent/creds.json"}
	flags := &RootFlags{}
	if err := cmd.Run(flags); err == nil {
		t.Fatal("expected error for missing file")
	}
}

func TestSendViaTelegram_WithSavedConfig(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	// Pre-write a valid telegram config
	dir := filepath.Join(tmp, ".config", "krocli")
	_ = os.MkdirAll(dir, 0o700)
	cfg := map[string]string{"bot_token": "validtoken", "chat_id": "111"}
	data, _ := json.Marshal(cfg)
	_ = os.WriteFile(filepath.Join(dir, "telegram.json"), data, 0o600)

	var receivedText string
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		_ = r.ParseForm()
		receivedText = r.FormValue("text")
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"ok":true}`))
	}))
	defer srv.Close()

	origClient := telegram.HTTPClient
	telegram.HTTPClient = srv.Client()
	t.Cleanup(func() { telegram.HTTPClient = origClient })

	origBase := telegram.BaseURL
	telegram.BaseURL = srv.URL
	t.Cleanup(func() { telegram.BaseURL = origBase })

	if err := sendViaTelegram("https://example.com/login"); err != nil {
		t.Fatalf("sendViaTelegram: %v", err)
	}
	if !strings.Contains(receivedText, "https://example.com/login") {
		t.Errorf("message = %q, want login URL", receivedText)
	}
}

func TestSendViaTelegram_PromptsWhenNoConfig(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	// Mock the Telegram API server
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"ok":true}`))
	}))
	defer srv.Close()

	origClient := telegram.HTTPClient
	telegram.HTTPClient = srv.Client()
	t.Cleanup(func() { telegram.HTTPClient = origClient })

	origBase := telegram.BaseURL
	telegram.BaseURL = srv.URL
	t.Cleanup(func() { telegram.BaseURL = origBase })

	// Provide bot token and chat ID via stdin
	input := "mybot:token\n12345\n"
	origStdinReader := stdinReader
	stdinReader = func() *bufio.Reader { return bufio.NewReader(strings.NewReader(input)) }
	t.Cleanup(func() { stdinReader = origStdinReader })

	if err := sendViaTelegram("https://example.com/login"); err != nil {
		t.Fatalf("sendViaTelegram: %v", err)
	}
}

func TestSendViaTelegram_PromptEmptyInput(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	// Provide empty input
	origStdinReader := stdinReader
	stdinReader = func() *bufio.Reader { return bufio.NewReader(strings.NewReader("\n\n")) }
	t.Cleanup(func() { stdinReader = origStdinReader })

	if err := sendViaTelegram("https://example.com/login"); err == nil {
		t.Fatal("expected error for empty prompt input")
	}
}

func TestSendViaTelegram_TelegramAPIError(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	// Pre-write a valid telegram config
	dir := filepath.Join(tmp, ".config", "krocli")
	_ = os.MkdirAll(dir, 0o700)
	cfg := map[string]string{"bot_token": "badtoken", "chat_id": "999"}
	data, _ := json.Marshal(cfg)
	_ = os.WriteFile(filepath.Join(dir, "telegram.json"), data, 0o600)

	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"ok":false,"description":"Forbidden: bot was blocked by the user"}`))
	}))
	defer srv.Close()

	origClient := telegram.HTTPClient
	telegram.HTTPClient = srv.Client()
	t.Cleanup(func() { telegram.HTTPClient = origClient })

	origBase := telegram.BaseURL
	telegram.BaseURL = srv.URL
	t.Cleanup(func() { telegram.BaseURL = origBase })

	err := sendViaTelegram("https://example.com/login")
	if err == nil {
		t.Fatal("expected error from Telegram API")
	}
	if !strings.Contains(err.Error(), "blocked") {
		t.Errorf("error = %q, want blocked message", err.Error())
	}
}

func TestSendViaTelegram_OpenClawIntegration(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)
	t.Setenv("OPENCLAW_BOT_TOKEN", "openclaw-bot:token")
	t.Setenv("OPENCLAW_CHAT_ID", "55555")

	var receivedToken, receivedText string
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		// Extract bot token from path: /bot<token>/sendMessage
		parts := strings.Split(r.URL.Path, "/")
		for _, p := range parts {
			if strings.HasPrefix(p, "bot") {
				receivedToken = strings.TrimPrefix(p, "bot")
			}
		}
		_ = r.ParseForm()
		receivedText = r.FormValue("text")
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"ok":true}`))
	}))
	defer srv.Close()

	origClient := telegram.HTTPClient
	telegram.HTTPClient = srv.Client()
	t.Cleanup(func() { telegram.HTTPClient = origClient })

	origBase := telegram.BaseURL
	telegram.BaseURL = srv.URL
	t.Cleanup(func() { telegram.BaseURL = origBase })

	if err := sendViaTelegram("https://example.com/login"); err != nil {
		t.Fatalf("sendViaTelegram: %v", err)
	}
	if receivedToken != "openclaw-bot:token" {
		t.Errorf("bot token = %q, want %q", receivedToken, "openclaw-bot:token")
	}
	if !strings.Contains(receivedText, "https://example.com/login") {
		t.Errorf("message = %q, want login URL", receivedText)
	}
}

func TestSendViaTelegram_OpenClawFallsBackToFile(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)
	// No OpenClaw env vars set
	t.Setenv("OPENCLAW_BOT_TOKEN", "")
	t.Setenv("OPENCLAW_CHAT_ID", "")

	// Pre-write a valid telegram config file
	dir := filepath.Join(tmp, ".config", "krocli")
	_ = os.MkdirAll(dir, 0o700)
	cfg := map[string]string{"bot_token": "file-token", "chat_id": "22222"}
	data, _ := json.Marshal(cfg)
	_ = os.WriteFile(filepath.Join(dir, "telegram.json"), data, 0o600)

	var receivedToken string
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		parts := strings.Split(r.URL.Path, "/")
		for _, p := range parts {
			if strings.HasPrefix(p, "bot") {
				receivedToken = strings.TrimPrefix(p, "bot")
			}
		}
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"ok":true}`))
	}))
	defer srv.Close()

	origClient := telegram.HTTPClient
	telegram.HTTPClient = srv.Client()
	t.Cleanup(func() { telegram.HTTPClient = origClient })

	origBase := telegram.BaseURL
	telegram.BaseURL = srv.URL
	t.Cleanup(func() { telegram.BaseURL = origBase })

	if err := sendViaTelegram("https://example.com/login"); err != nil {
		t.Fatalf("sendViaTelegram: %v", err)
	}
	if receivedToken != "file-token" {
		t.Errorf("bot token = %q, want %q", receivedToken, "file-token")
	}
}
```

### internal/cmd/cart.go

```go
package cmd

import (
	"errors"

	"github.com/blanxlait/krocli/internal/config"
	"github.com/blanxlait/krocli/internal/krogerapi"
	"github.com/blanxlait/krocli/internal/ui"
)

type CartCmd struct {
	Add CartAddCmd `cmd:"" help:"Add item to cart."`
}

type CartAddCmd struct {
	UPC string `required:"" help:"Product UPC." long:"upc"`
	Qty int    `help:"Quantity." default:"1" long:"qty"`
}

func (c *CartAddCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}
	client := krogerapi.NewClient(creds)
	err = client.AddToCart([]krogerapi.CartItem{{UPC: c.UPC, Quantity: c.Qty}})
	if err != nil {
		return err
	}
	ui.Success("Added %s (qty %d) to cart.", c.UPC, c.Qty)
	return nil
}
```

### internal/cmd/identity.go

```go
package cmd

import (
	"errors"

	"github.com/blanxlait/krocli/internal/config"
	"github.com/blanxlait/krocli/internal/krogerapi"
	"github.com/blanxlait/krocli/internal/outfmt"
	"github.com/blanxlait/krocli/internal/ui"
)

type IdentityCmd struct {
	Profile IdentityProfileCmd `cmd:"" help:"Get user profile."`
}

type IdentityProfileCmd struct{}

func (c *IdentityProfileCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}
	client := krogerapi.NewClient(creds)
	resp, err := client.GetProfile()
	if err != nil {
		return err
	}
	if flags.JSON {
		return outfmt.PrintJSON(resp)
	}
	ui.Info("Profile ID: %s", resp.Data.ID)
	return nil
}
```

### internal/cmd/locations.go

```go
package cmd

import (
	"errors"
	"fmt"

	"github.com/blanxlait/krocli/internal/config"
	"github.com/blanxlait/krocli/internal/krogerapi"
	"github.com/blanxlait/krocli/internal/outfmt"
	"github.com/blanxlait/krocli/internal/ui"
)

type LocationsCmd struct {
	Search      LocationsSearchCmd `cmd:"" help:"Search for locations."`
	Get         LocationsGetCmd    `cmd:"" help:"Get a location by ID."`
	Chains      LocationsChainsCmd `cmd:"" help:"List store chains."`
	Departments LocationsDeptCmd   `cmd:"" help:"List departments."`
}

type LocationsSearchCmd struct {
	ZipCode string `required:"" help:"Zip code to search near." short:"z"`
	Radius  int    `help:"Radius in miles." default:"10"`
	Limit   int    `help:"Max results." default:"10"`
}

func (c *LocationsSearchCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}
	client := krogerapi.NewClient(creds)
	resp, err := client.SearchLocations(c.ZipCode, c.Radius, c.Limit)
	if err != nil {
		return err
	}
	if flags.JSON {
		return outfmt.PrintJSON(resp)
	}
	if flags.Plain {
		var rows [][]string
		for _, l := range resp.Data {
			rows = append(rows, []string{l.LocationID, l.Name, l.Address.City, l.Address.State})
		}
		outfmt.PrintPlain(rows)
		return nil
	}
	for _, l := range resp.Data {
		ui.Info("%s  %s — %s, %s %s", l.LocationID, l.Name, l.Address.AddressLine1, l.Address.City, l.Address.State)
	}
	_, _ = fmt.Fprintf(fmtStderr, "%d results\n", len(resp.Data))
	return nil
}

type LocationsGetCmd struct {
	ID string `arg:"" help:"Location ID."`
}

func (c *LocationsGetCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}
	client := krogerapi.NewClient(creds)
	resp, err := client.GetLocation(c.ID)
	if err != nil {
		return err
	}
	if flags.JSON {
		return outfmt.PrintJSON(resp)
	}
	for _, l := range resp.Data {
		ui.Info("%s  %s — %s, %s %s", l.LocationID, l.Name, l.Address.AddressLine1, l.Address.City, l.Address.State)
	}
	return nil
}

type LocationsChainsCmd struct{}

func (c *LocationsChainsCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}
	client := krogerapi.NewClient(creds)
	resp, err := client.GetChains()
	if err != nil {
		return err
	}
	if flags.JSON {
		return outfmt.PrintJSON(resp)
	}
	for _, ch := range resp.Data {
		ui.Info("%s", ch.Name)
	}
	return nil
}

type LocationsDeptCmd struct{}

func (c *LocationsDeptCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}
	client := krogerapi.NewClient(creds)
	resp, err := client.GetDepartments()
	if err != nil {
		return err
	}
	if flags.JSON {
		return outfmt.PrintJSON(resp)
	}
	for _, d := range resp.Data {
		ui.Info("%s  %s", d.DepartmentID, d.Name)
	}
	return nil
}
```

### internal/cmd/products.go

```go
package cmd

import (
	"errors"
	"fmt"

	"github.com/blanxlait/krocli/internal/config"
	"github.com/blanxlait/krocli/internal/krogerapi"
	"github.com/blanxlait/krocli/internal/outfmt"
	"github.com/blanxlait/krocli/internal/ui"
)

type ProductsCmd struct {
	Search ProductsSearchCmd `cmd:"" help:"Search for products."`
	Get    ProductsGetCmd    `cmd:"" help:"Get a product by ID."`
}

type ProductsSearchCmd struct {
	Term       string `required:"" help:"Search term." short:"t"`
	LocationID string `help:"Filter by location ID." short:"l"`
	Limit      int    `help:"Max results." default:"10"`
}

func (c *ProductsSearchCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}
	client := krogerapi.NewClient(creds)
	resp, err := client.SearchProducts(c.Term, c.LocationID, c.Limit)
	if err != nil {
		return err
	}
	if flags.JSON {
		return outfmt.PrintJSON(resp)
	}
	if flags.Plain {
		var rows [][]string
		for _, p := range resp.Data {
			rows = append(rows, []string{p.ProductID, p.Brand, p.Description})
		}
		outfmt.PrintPlain(rows)
		return nil
	}
	for _, p := range resp.Data {
		ui.Info("%s  %s — %s", p.ProductID, p.Brand, p.Description)
	}
	_, _ = fmt.Fprintf(fmtStderr, "%d results\n", len(resp.Data))
	return nil
}

type ProductsGetCmd struct {
	ID string `arg:"" help:"Product ID."`
}

func (c *ProductsGetCmd) Run(flags *RootFlags) error {
	creds, err := config.LoadCredentials()
	if err != nil && !errors.Is(err, config.ErrNoCredentials) {
		return err
	}
	client := krogerapi.NewClient(creds)
	resp, err := client.GetProduct(c.ID)
	if err != nil {
		return err
	}
	if flags.JSON {
		return outfmt.PrintJSON(resp)
	}
	for _, p := range resp.Data {
		ui.Info("%s  %s — %s", p.ProductID, p.Brand, p.Description)
	}
	return nil
}
```

### internal/cmd/root.go

```go
package cmd

import (
	"os"

	"github.com/alecthomas/kong"
	"github.com/blanxlait/krocli/internal/ui"
)

type RootFlags struct {
	JSON  bool `short:"j" help:"Output JSON to stdout."`
	Plain bool `short:"p" help:"Output plain/TSV to stdout."`
}

type CLI struct {
	RootFlags

	Auth      AuthCmd      `cmd:"" help:"Authentication commands."`
	Products  ProductsCmd  `cmd:"" help:"Product commands."`
	Locations LocationsCmd `cmd:"" help:"Location commands."`
	Cart      CartCmd      `cmd:"" help:"Cart commands."`
	Identity  IdentityCmd  `cmd:"" help:"Identity commands."`
}

func Execute() int {
	var cli CLI
	ctx := kong.Parse(&cli,
		kong.Name("krocli"),
		kong.Description("Kroger API CLI tool"),
		kong.UsageOnError(),
	)
	if err := ctx.Run(&cli.RootFlags); err != nil {
		ui.Error("%v", err)
		return 1
	}
	return 0
}

var fmtStderr = os.Stderr
```

### internal/config/config.go

```go
package config

import (
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"path/filepath"
)

const ProxyBaseURL = "https://us-central1-krocli.cloudfunctions.net"

var ErrNoCredentials = errors.New("no credentials file found")

func IsHostedMode() bool {
	path, err := CredentialsPath()
	if err != nil {
		return false
	}
	_, err = os.Stat(path)
	return errors.Is(err, os.ErrNotExist)
}

type Credentials struct {
	ClientID     string `json:"client_id"`
	ClientSecret string `json:"client_secret"`
}

func Dir() (string, error) {
	home, err := os.UserHomeDir()
	if err != nil {
		return "", err
	}
	dir := filepath.Join(home, ".config", "krocli")
	return dir, os.MkdirAll(dir, 0o700)
}

func CredentialsPath() (string, error) {
	dir, err := Dir()
	if err != nil {
		return "", err
	}
	return filepath.Join(dir, "credentials.json"), nil
}

func LoadCredentials() (*Credentials, error) {
	path, err := CredentialsPath()
	if err != nil {
		return nil, err
	}
	data, err := os.ReadFile(path)
	if err != nil {
		if errors.Is(err, os.ErrNotExist) {
			return nil, ErrNoCredentials
		}
		return nil, err
	}
	var c Credentials
	if err := json.Unmarshal(data, &c); err != nil {
		return nil, err
	}
	if c.ClientID == "" || c.ClientSecret == "" {
		return nil, fmt.Errorf("credentials file missing client_id or client_secret")
	}
	return &c, nil
}

func SaveCredentials(c *Credentials) error {
	path, err := CredentialsPath()
	if err != nil {
		return err
	}
	data, err := json.MarshalIndent(c, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, data, 0o600)
}

// ErrNoTelegramConfig is returned when no Telegram configuration file is found.
var ErrNoTelegramConfig = errors.New("no telegram config found")

// TelegramConfig holds the Telegram Bot API credentials for sending login URLs.
type TelegramConfig struct {
	BotToken string `json:"bot_token"`
	ChatID   string `json:"chat_id"`
}

func TelegramConfigPath() (string, error) {
	dir, err := Dir()
	if err != nil {
		return "", err
	}
	return filepath.Join(dir, "telegram.json"), nil
}

func LoadTelegramConfig() (*TelegramConfig, error) {
	path, err := TelegramConfigPath()
	if err != nil {
		return nil, err
	}
	data, err := os.ReadFile(path)
	if err != nil {
		if errors.Is(err, os.ErrNotExist) {
			return nil, ErrNoTelegramConfig
		}
		return nil, err
	}
	var c TelegramConfig
	if err := json.Unmarshal(data, &c); err != nil {
		return nil, err
	}
	if c.BotToken == "" || c.ChatID == "" {
		return nil, fmt.Errorf("telegram config missing bot_token or chat_id")
	}
	return &c, nil
}

func SaveTelegramConfig(c *TelegramConfig) error {
	path, err := TelegramConfigPath()
	if err != nil {
		return err
	}
	data, err := json.MarshalIndent(c, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, data, 0o600)
}

// OpenClawIntegration returns a TelegramConfig from the OPENCLAW_BOT_TOKEN and
// OPENCLAW_CHAT_ID environment variables when both are set, or nil otherwise.
func OpenClawIntegration() *TelegramConfig {
	botToken := os.Getenv("OPENCLAW_BOT_TOKEN")
	chatID := os.Getenv("OPENCLAW_CHAT_ID")
	if botToken == "" || chatID == "" {
		return nil
	}
	return &TelegramConfig{BotToken: botToken, ChatID: chatID}
}
```

### internal/config/config_test.go

```go
package config

import (
	"encoding/json"
	"errors"
	"os"
	"path/filepath"
	"testing"
)

func TestSaveAndLoadCredentials(t *testing.T) {
	// Use a temp dir as config home
	tmp := t.TempDir()
	origHome := os.Getenv("HOME")
	t.Setenv("HOME", tmp)
	defer func() { _ = os.Setenv("HOME", origHome) }()

	creds := &Credentials{
		ClientID:     "test-id",
		ClientSecret: "test-secret",
	}

	if err := SaveCredentials(creds); err != nil {
		t.Fatalf("SaveCredentials: %v", err)
	}

	loaded, err := LoadCredentials()
	if err != nil {
		t.Fatalf("LoadCredentials: %v", err)
	}

	if loaded.ClientID != creds.ClientID {
		t.Errorf("ClientID = %q, want %q", loaded.ClientID, creds.ClientID)
	}
	if loaded.ClientSecret != creds.ClientSecret {
		t.Errorf("ClientSecret = %q, want %q", loaded.ClientSecret, creds.ClientSecret)
	}
}

func TestLoadCredentials_NotFound(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	_, err := LoadCredentials()
	if err == nil {
		t.Fatal("expected error for missing credentials")
	}
}

func TestLoadCredentials_InvalidJSON(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	dir := filepath.Join(tmp, ".config", "krocli")
	_ = os.MkdirAll(dir, 0o700)
	_ = os.WriteFile(filepath.Join(dir, "credentials.json"), []byte("{not json"), 0o600)

	_, err := LoadCredentials()
	if err == nil {
		t.Fatal("expected error for invalid JSON")
	}
}

func TestLoadCredentials_MissingFields(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	dir := filepath.Join(tmp, ".config", "krocli")
	_ = os.MkdirAll(dir, 0o700)
	data, _ := json.Marshal(Credentials{ClientID: "id-only"})
	_ = os.WriteFile(filepath.Join(dir, "credentials.json"), data, 0o600)

	_, err := LoadCredentials()
	if err == nil {
		t.Fatal("expected error for missing client_secret")
	}
}

func TestDir_CreatesDirectory(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	dir, err := Dir()
	if err != nil {
		t.Fatalf("Dir: %v", err)
	}

	info, err := os.Stat(dir)
	if err != nil {
		t.Fatalf("dir not created: %v", err)
	}
	if !info.IsDir() {
		t.Error("expected directory")
	}
}

func TestSaveAndLoadTelegramConfig(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	cfg := &TelegramConfig{BotToken: "bot123:token", ChatID: "456789"}
	if err := SaveTelegramConfig(cfg); err != nil {
		t.Fatalf("SaveTelegramConfig: %v", err)
	}

	loaded, err := LoadTelegramConfig()
	if err != nil {
		t.Fatalf("LoadTelegramConfig: %v", err)
	}
	if loaded.BotToken != cfg.BotToken {
		t.Errorf("BotToken = %q, want %q", loaded.BotToken, cfg.BotToken)
	}
	if loaded.ChatID != cfg.ChatID {
		t.Errorf("ChatID = %q, want %q", loaded.ChatID, cfg.ChatID)
	}
}

func TestLoadTelegramConfig_NotFound(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	_, err := LoadTelegramConfig()
	if err == nil {
		t.Fatal("expected error for missing telegram config")
	}
	if !errors.Is(err, ErrNoTelegramConfig) {
		t.Errorf("expected ErrNoTelegramConfig, got %v", err)
	}
}

func TestLoadTelegramConfig_MissingFields(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	dir := filepath.Join(tmp, ".config", "krocli")
	_ = os.MkdirAll(dir, 0o700)
	data, _ := json.Marshal(TelegramConfig{BotToken: "token-only"})
	_ = os.WriteFile(filepath.Join(dir, "telegram.json"), data, 0o600)

	_, err := LoadTelegramConfig()
	if err == nil {
		t.Fatal("expected error for missing chat_id")
	}
}

func TestLoadTelegramConfig_InvalidJSON(t *testing.T) {
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)

	dir := filepath.Join(tmp, ".config", "krocli")
	_ = os.MkdirAll(dir, 0o700)
	_ = os.WriteFile(filepath.Join(dir, "telegram.json"), []byte("{not json"), 0o600)

	_, err := LoadTelegramConfig()
	if err == nil {
		t.Fatal("expected error for invalid JSON")
	}
}

func TestOpenClawIntegration_BothSet(t *testing.T) {
	t.Setenv("OPENCLAW_BOT_TOKEN", "openclaw-bot:token")
	t.Setenv("OPENCLAW_CHAT_ID", "99999")

	cfg := OpenClawIntegration()
	if cfg == nil {
		t.Fatal("expected non-nil config when both env vars are set")
	}
	if cfg.BotToken != "openclaw-bot:token" {
		t.Errorf("BotToken = %q, want %q", cfg.BotToken, "openclaw-bot:token")
	}
	if cfg.ChatID != "99999" {
		t.Errorf("ChatID = %q, want %q", cfg.ChatID, "99999")
	}
}

func TestOpenClawIntegration_OnlyTokenSet(t *testing.T) {
	t.Setenv("OPENCLAW_BOT_TOKEN", "openclaw-bot:token")
	t.Setenv("OPENCLAW_CHAT_ID", "")

	cfg := OpenClawIntegration()
	if cfg != nil {
		t.Error("expected nil config when only OPENCLAW_BOT_TOKEN is set")
	}
}

func TestOpenClawIntegration_OnlyChatIDSet(t *testing.T) {
	t.Setenv("OPENCLAW_BOT_TOKEN", "")
	t.Setenv("OPENCLAW_CHAT_ID", "99999")

	cfg := OpenClawIntegration()
	if cfg != nil {
		t.Error("expected nil config when only OPENCLAW_CHAT_ID is set")
	}
}

func TestOpenClawIntegration_NoneSet(t *testing.T) {
	t.Setenv("OPENCLAW_BOT_TOKEN", "")
	t.Setenv("OPENCLAW_CHAT_ID", "")

	cfg := OpenClawIntegration()
	if cfg != nil {
		t.Error("expected nil config when no env vars are set")
	}
}
```

### internal/krogerapi/auth.go

```go
package krogerapi

import (
	"bytes"
	"context"
	"crypto/rand"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"io"
	"net"
	"net/http"
	"net/url"
	"strings"
	"time"

	"github.com/blanxlait/krocli/internal/config"
	"github.com/blanxlait/krocli/internal/secrets"
	"github.com/blanxlait/krocli/internal/ui"
	"golang.org/x/oauth2"
)

const (
	tokenKeyClient = "client_credentials"
	tokenKeyUser   = "authorization_code"
	authURL        = "https://api.kroger.com/v1/connect/oauth2/authorize"
)

// tokenURL is a var so tests can override it with httptest.Server URLs.
var tokenURL = "https://api.kroger.com/v1/connect/oauth2/token"

// tokenHTTPClient is the HTTP client used for token exchange. Tests override this.
var tokenHTTPClient = http.DefaultClient

func oauthConfig(creds *config.Credentials, redirectURL string, scopes ...string) *oauth2.Config {
	return &oauth2.Config{
		ClientID:     creds.ClientID,
		ClientSecret: creds.ClientSecret,
		Endpoint: oauth2.Endpoint{
			AuthURL:  authURL,
			TokenURL: tokenURL,
		},
		RedirectURL: redirectURL,
		Scopes:      scopes,
	}
}

func ClearClientToken() {
	_ = secrets.DeleteToken(tokenKeyClient)
}

func GetClientToken(creds *config.Credentials) (*oauth2.Token, error) {
	td, err := secrets.LoadToken(tokenKeyClient)
	if err == nil && td.Expiry.After(time.Now()) {
		return &oauth2.Token{
			AccessToken: td.AccessToken,
			TokenType:   td.TokenType,
			Expiry:      td.Expiry,
		}, nil
	}

	var tok *oauth2.Token
	if creds == nil {
		tok, err = hostedClientCredentialsExchange()
	} else {
		tok, err = clientCredentialsExchange(creds, "product.compact")
	}
	if err != nil {
		return nil, fmt.Errorf("client credentials exchange: %w", err)
	}

	_ = secrets.StoreToken(tokenKeyClient, &secrets.TokenData{
		AccessToken: tok.AccessToken,
		TokenType:   tok.TokenType,
		Expiry:      tok.Expiry,
	})
	return tok, nil
}

func clientCredentialsExchange(creds *config.Credentials, scope string) (*oauth2.Token, error) {
	data := url.Values{
		"grant_type": {"client_credentials"},
		"scope":      {scope},
	}
	req, err := http.NewRequest("POST", tokenURL, strings.NewReader(data.Encode()))
	if err != nil {
		return nil, err
	}
	req.Header.Set("Content-Type", "application/x-www-form-urlencoded")
	req.SetBasicAuth(creds.ClientID, creds.ClientSecret)

	resp, err := tokenHTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer func() { _ = resp.Body.Close() }()

	body, _ := io.ReadAll(resp.Body)
	if resp.StatusCode != 200 {
		return nil, fmt.Errorf("token endpoint %d: %s", resp.StatusCode, string(body))
	}

	var tokenResp struct {
		AccessToken string `json:"access_token"`
		TokenType   string `json:"token_type"`
		ExpiresIn   int    `json:"expires_in"`
	}
	if err := json.Unmarshal(body, &tokenResp); err != nil {
		return nil, err
	}

	return &oauth2.Token{
		AccessToken: tokenResp.AccessToken,
		TokenType:   tokenResp.TokenType,
		Expiry:      time.Now().Add(time.Duration(tokenResp.ExpiresIn) * time.Second),
	}, nil
}

func GetUserToken(creds *config.Credentials) (*oauth2.Token, error) {
	td, err := secrets.LoadToken(tokenKeyUser)
	if err != nil {
		return nil, fmt.Errorf("not logged in; run: krocli auth login")
	}
	if td.Expiry.After(time.Now()) {
		return &oauth2.Token{
			AccessToken:  td.AccessToken,
			RefreshToken: td.RefreshToken,
			TokenType:    td.TokenType,
			Expiry:       td.Expiry,
		}, nil
	}
	if td.RefreshToken == "" {
		return nil, fmt.Errorf("token expired and no refresh token; run: krocli auth login")
	}

	var tok *oauth2.Token
	if creds == nil {
		tok, err = hostedRefreshToken(td.RefreshToken)
	} else {
		cfg := oauthConfig(creds, "", "cart.basic:write", "profile.compact")
		tok, err = cfg.TokenSource(context.Background(), &oauth2.Token{RefreshToken: td.RefreshToken}).Token()
	}
	if err != nil {
		return nil, fmt.Errorf("token refresh failed: %w; run: krocli auth login", err)
	}

	_ = secrets.StoreToken(tokenKeyUser, &secrets.TokenData{
		AccessToken:  tok.AccessToken,
		RefreshToken: tok.RefreshToken,
		TokenType:    tok.TokenType,
		Expiry:       tok.Expiry,
	})
	return tok, nil
}

func LoginFlow(creds *config.Credentials, openURL func(string) error) error {
	if creds == nil {
		return hostedLoginFlow(openURL)
	}
	const callbackPort = 8080
	redirectURL := fmt.Sprintf("http://localhost:%d/callback", callbackPort)

	listener, err := net.Listen("tcp", fmt.Sprintf("127.0.0.1:%d", callbackPort))
	if err != nil {
		return fmt.Errorf("listen on port %d (is something else using it?): %w", callbackPort, err)
	}

	cfg := oauthConfig(creds, redirectURL, "cart.basic:write", "profile.compact")

	stateBytes := make([]byte, 16)
	_, _ = rand.Read(stateBytes)
	state := hex.EncodeToString(stateBytes)

	url := cfg.AuthCodeURL(state, oauth2.AccessTypeOffline)
	ui.Info("Opening browser for Kroger login...")
	if err := openURL(url); err != nil {
		ui.Warn("Could not open browser. Visit this URL:\n%s", url)
	}

	codeCh := make(chan string, 1)
	errCh := make(chan error, 1)

	mux := http.NewServeMux()
	mux.HandleFunc("/callback", func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Query().Get("state") != state {
			errCh <- fmt.Errorf("state mismatch")
			http.Error(w, "state mismatch", http.StatusBadRequest)
			return
		}
		code := r.URL.Query().Get("code")
		if code == "" {
			errCh <- fmt.Errorf("no code in callback")
			http.Error(w, "no code", http.StatusBadRequest)
			return
		}
		_, _ = fmt.Fprintf(w, "<html><body><h1>Success!</h1><p>You can close this tab.</p></body></html>")
		codeCh <- code
	})

	srv := &http.Server{Handler: mux}
	go func() { _ = srv.Serve(listener) }()

	var code string
	select {
	case code = <-codeCh:
	case err := <-errCh:
		_ = srv.Close()
		return err
	case <-time.After(2 * time.Minute):
		_ = srv.Close()
		return fmt.Errorf("login timed out")
	}
	_ = srv.Close()

	tok, err := cfg.Exchange(context.Background(), code)
	if err != nil {
		return fmt.Errorf("token exchange: %w", err)
	}

	return secrets.StoreToken(tokenKeyUser, &secrets.TokenData{
		AccessToken:  tok.AccessToken,
		RefreshToken: tok.RefreshToken,
		TokenType:    tok.TokenType,
		Expiry:       tok.Expiry,
	})
}

// --- hosted mode functions ---

func hostedClientCredentialsExchange() (*oauth2.Token, error) {
	resp, err := tokenHTTPClient.Post(config.ProxyBaseURL+"/tokenClient", "application/json", nil)
	if err != nil {
		return nil, err
	}
	defer func() { _ = resp.Body.Close() }()

	body, _ := io.ReadAll(resp.Body)
	if resp.StatusCode != 200 {
		return nil, fmt.Errorf("hosted token endpoint %d: %s", resp.StatusCode, string(body))
	}

	var tokenResp struct {
		AccessToken string `json:"access_token"`
		TokenType   string `json:"token_type"`
		ExpiresIn   int    `json:"expires_in"`
	}
	if err := json.Unmarshal(body, &tokenResp); err != nil {
		return nil, err
	}
	return &oauth2.Token{
		AccessToken: tokenResp.AccessToken,
		TokenType:   tokenResp.TokenType,
		Expiry:      time.Now().Add(time.Duration(tokenResp.ExpiresIn) * time.Second),
	}, nil
}

func hostedLoginFlow(openURL func(string) error) error {
	sessionID := generateSessionID()

	loginURL := config.ProxyBaseURL + "/authorize?session_id=" + sessionID

	ui.Info("Opening browser for Kroger login...")
	if err := openURL(loginURL); err != nil {
		ui.Warn("Could not open browser. Visit this URL:\n%s", loginURL)
	}

	deadline := time.After(2 * time.Minute)
	ticker := time.NewTicker(2 * time.Second)
	defer ticker.Stop()

	for {
		select {
		case <-deadline:
			return fmt.Errorf("login timed out")
		case <-ticker.C:
			tok, err := pollForUserToken(sessionID)
			if err != nil {
				continue // still pending
			}
			return secrets.StoreToken(tokenKeyUser, &secrets.TokenData{
				AccessToken:  tok.AccessToken,
				RefreshToken: tok.RefreshToken,
				TokenType:    tok.TokenType,
				Expiry:       tok.Expiry,
			})
		}
	}
}

func pollForUserToken(sessionID string) (*oauth2.Token, error) {
	resp, err := tokenHTTPClient.Get(config.ProxyBaseURL + "/tokenUser?session_id=" + sessionID)
	if err != nil {
		return nil, err
	}
	defer func() { _ = resp.Body.Close() }()

	if resp.StatusCode == 202 {
		return nil, fmt.Errorf("pending")
	}

	body, _ := io.ReadAll(resp.Body)
	if resp.StatusCode != 200 {
		return nil, fmt.Errorf("hosted user token %d: %s", resp.StatusCode, string(body))
	}

	var tokenResp struct {
		AccessToken  string `json:"access_token"`
		RefreshToken string `json:"refresh_token"`
		TokenType    string `json:"token_type"`
		ExpiresIn    int    `json:"expires_in"`
	}
	if err := json.Unmarshal(body, &tokenResp); err != nil {
		return nil, err
	}
	return &oauth2.Token{
		AccessToken:  tokenResp.AccessToken,
		RefreshToken: tokenResp.RefreshToken,
		TokenType:    tokenResp.TokenType,
		Expiry:       time.Now().Add(time.Duration(tokenResp.ExpiresIn) * time.Second),
	}, nil
}

func hostedRefreshToken(refreshToken string) (*oauth2.Token, error) {
	payload, _ := json.Marshal(map[string]string{"refresh_token": refreshToken})
	resp, err := tokenHTTPClient.Post(config.ProxyBaseURL+"/tokenRefresh", "application/json", bytes.NewReader(payload))
	if err != nil {
		return nil, err
	}
	defer func() { _ = resp.Body.Close() }()

	body, _ := io.ReadAll(resp.Body)
	if resp.StatusCode != 200 {
		return nil, fmt.Errorf("hosted refresh %d: %s", resp.StatusCode, string(body))
	}

	var tokenResp struct {
		AccessToken  string `json:"access_token"`
		RefreshToken string `json:"refresh_token"`
		TokenType    string `json:"token_type"`
		ExpiresIn    int    `json:"expires_in"`
	}
	if err := json.Unmarshal(body, &tokenResp); err != nil {
		return nil, err
	}
	return &oauth2.Token{
		AccessToken:  tokenResp.AccessToken,
		RefreshToken: tokenResp.RefreshToken,
		TokenType:    tokenResp.TokenType,
		Expiry:       time.Now().Add(time.Duration(tokenResp.ExpiresIn) * time.Second),
	}, nil
}

func generateSessionID() string {
	b := make([]byte, 16)
	_, _ = rand.Read(b)
	return hex.EncodeToString(b)
}

func AuthStatus() (clientOK, userOK bool) {
	if td, err := secrets.LoadToken(tokenKeyClient); err == nil && td.Expiry.After(time.Now()) {
		clientOK = true
	}
	if td, err := secrets.LoadToken(tokenKeyUser); err == nil && (td.Expiry.After(time.Now()) || td.RefreshToken != "") {
		userOK = true
	}
	return
}
```

### internal/krogerapi/client.go

```go
package krogerapi

import (
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"strings"

	"github.com/blanxlait/krocli/internal/config"
	"golang.org/x/oauth2"
)

const BaseURL = "https://api.kroger.com/v1"

type Client struct {
	http    *http.Client
	baseURL string
	creds   *config.Credentials
}

func NewClient(creds *config.Credentials) *Client {
	return &Client{
		http:    &http.Client{},
		baseURL: BaseURL,
		creds:   creds,
	}
}

func (c *Client) doRequest(method, path string, body io.Reader, tok *oauth2.Token) ([]byte, error) {
	u := c.baseURL + path
	req, err := http.NewRequest(method, u, body)
	if err != nil {
		return nil, err
	}
	req.Header.Set("Authorization", "Bearer "+tok.AccessToken)
	req.Header.Set("Accept", "application/json")
	if body != nil {
		req.Header.Set("Content-Type", "application/json")
	}

	resp, err := c.http.Do(req)
	if err != nil {
		return nil, err
	}
	defer func() { _ = resp.Body.Close() }()

	data, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}
	if resp.StatusCode >= 400 {
		return nil, &APIError{StatusCode: resp.StatusCode, Body: string(data)}
	}
	return data, nil
}

type APIError struct {
	StatusCode int
	Body       string
}

func (e *APIError) Error() string {
	return fmt.Sprintf("API %d: %s", e.StatusCode, e.Body)
}

func (c *Client) doClientRequest(method, path string, body io.Reader) ([]byte, error) {
	tok, err := GetClientToken(c.creds)
	if err != nil {
		return nil, err
	}
	data, err := c.doRequest(method, path, body, tok)
	if err != nil {
		if apiErr, ok := err.(*APIError); ok && (apiErr.StatusCode == 401 || apiErr.StatusCode == 403) {
			ClearClientToken()
			tok, err = GetClientToken(c.creds)
			if err != nil {
				return nil, err
			}
			return c.doRequest(method, path, body, tok)
		}
	}
	return data, err
}

func (c *Client) SearchProducts(term string, locationID string, limit int) (*ProductsResponse, error) {
	params := url.Values{"filter.term": {term}, "filter.limit": {fmt.Sprint(limit)}}
	if locationID != "" {
		params.Set("filter.locationId", locationID)
	}
	data, err := c.doClientRequest("GET", "/products?"+params.Encode(), nil)
	if err != nil {
		return nil, err
	}
	var resp ProductsResponse
	return &resp, json.Unmarshal(data, &resp)
}

func (c *Client) GetProduct(id string) (*ProductsResponse, error) {
	data, err := c.doClientRequest("GET", "/products/"+id, nil)
	if err != nil {
		return nil, err
	}
	var resp ProductsResponse
	return &resp, json.Unmarshal(data, &resp)
}

func (c *Client) SearchLocations(zipCode string, radiusMiles int, limit int) (*LocationsResponse, error) {
	params := url.Values{
		"filter.zipCode.near": {zipCode},
		"filter.limit":        {fmt.Sprint(limit)},
	}
	if radiusMiles > 0 {
		params.Set("filter.radiusInMiles", fmt.Sprint(radiusMiles))
	}
	data, err := c.doClientRequest("GET", "/locations?"+params.Encode(), nil)
	if err != nil {
		return nil, err
	}
	var resp LocationsResponse
	return &resp, json.Unmarshal(data, &resp)
}

func (c *Client) GetLocation(id string) (*LocationsResponse, error) {
	data, err := c.doClientRequest("GET", "/locations/"+id, nil)
	if err != nil {
		return nil, err
	}
	var resp LocationsResponse
	return &resp, json.Unmarshal(data, &resp)
}

func (c *Client) GetChains() (*ChainsResponse, error) {
	data, err := c.doClientRequest("GET", "/chains", nil)
	if err != nil {
		return nil, err
	}
	var resp ChainsResponse
	return &resp, json.Unmarshal(data, &resp)
}

func (c *Client) GetDepartments() (*DepartmentsResponse, error) {
	data, err := c.doClientRequest("GET", "/departments", nil)
	if err != nil {
		return nil, err
	}
	var resp DepartmentsResponse
	return &resp, json.Unmarshal(data, &resp)
}

func (c *Client) AddToCart(items []CartItem) error {
	tok, err := GetUserToken(c.creds)
	if err != nil {
		return err
	}
	body := CartRequest{Items: items}
	b, err := json.Marshal(body)
	if err != nil {
		return err
	}
	_, err = c.doRequest("PUT", "/cart/add", strings.NewReader(string(b)), tok)
	return err
}

func (c *Client) GetProfile() (*IdentityResponse, error) {
	tok, err := GetUserToken(c.creds)
	if err != nil {
		return nil, err
	}
	data, err := c.doRequest("GET", "/identity/profile", nil, tok)
	if err != nil {
		return nil, err
	}
	var resp IdentityResponse
	return &resp, json.Unmarshal(data, &resp)
}
```

### internal/krogerapi/client_test.go

```go
package krogerapi

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"sync/atomic"
	"testing"
	"time"

	"github.com/99designs/keyring"
	"github.com/blanxlait/krocli/internal/config"
	"github.com/blanxlait/krocli/internal/secrets"
	"golang.org/x/oauth2"
)

// setupTestEnv redirects HOME and uses a file-based keyring in a temp dir
// so tests don't touch real keychain or config files.
func setupTestEnv(t *testing.T) {
	t.Helper()
	tmp := t.TempDir()
	t.Setenv("HOME", tmp)
	t.Setenv("XDG_CONFIG_HOME", tmp)

	origOpen := secrets.OpenKeyring
	secrets.OpenKeyring = func() (keyring.Keyring, error) {
		return keyring.Open(keyring.Config{
			ServiceName:      "krocli-test",
			AllowedBackends:  []keyring.BackendType{keyring.FileBackend},
			FileDir:          filepath.Join(tmp, "keyring"),
			FilePasswordFunc: keyring.FixedStringPrompt("test"),
		})
	}
	t.Cleanup(func() { secrets.OpenKeyring = origOpen })
}

// newTokenServer returns an httptest.Server that responds to client_credentials
// token requests with a valid token response. The accessToken returned
// increments on each call so tests can detect retries.
func newTokenServer(t *testing.T) (*httptest.Server, *atomic.Int32) {
	t.Helper()
	callCount := &atomic.Int32{}
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		n := callCount.Add(1)
		if r.Method != "POST" {
			http.Error(w, "want POST", http.StatusMethodNotAllowed)
			return
		}
		user, pass, ok := r.BasicAuth()
		if !ok || user == "" || pass == "" {
			http.Error(w, "missing basic auth", http.StatusUnauthorized)
			return
		}
		if err := r.ParseForm(); err != nil {
			http.Error(w, "bad form", http.StatusBadRequest)
			return
		}
		if r.FormValue("grant_type") != "client_credentials" {
			http.Error(w, "bad grant_type", http.StatusBadRequest)
			return
		}
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(map[string]any{
			"access_token": "tok-" + string(rune('A'-1+n)),
			"token_type":   "bearer",
			"expires_in":   1800,
		})
	}))
	return srv, callCount
}

// overrideTokenURL sets the package-level tokenURL and tokenHTTPClient
// for the duration of the test.
func overrideTokenURL(t *testing.T, url string) {
	t.Helper()
	origURL := tokenURL
	origClient := tokenHTTPClient
	tokenURL = url
	tokenHTTPClient = http.DefaultClient
	t.Cleanup(func() {
		tokenURL = origURL
		tokenHTTPClient = origClient
	})
}

func TestClientCredentialsExchange(t *testing.T) {
	setupTestEnv(t)
	srv, callCount := newTokenServer(t)
	defer srv.Close()
	overrideTokenURL(t, srv.URL)

	creds := &config.Credentials{ClientID: "test-id", ClientSecret: "test-secret"}
	tok, err := clientCredentialsExchange(creds, "product.compact")
	if err != nil {
		t.Fatalf("exchange: %v", err)
	}
	if tok.AccessToken == "" {
		t.Error("empty access token")
	}
	if tok.TokenType != "bearer" {
		t.Errorf("token type = %q, want bearer", tok.TokenType)
	}
	if tok.Expiry.Before(time.Now()) {
		t.Error("token already expired")
	}
	if callCount.Load() != 1 {
		t.Errorf("expected 1 token call, got %d", callCount.Load())
	}
}

func TestClientCredentialsExchange_BadCreds(t *testing.T) {
	setupTestEnv(t)
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		http.Error(w, `{"error":"unauthorized"}`, http.StatusUnauthorized)
	}))
	defer srv.Close()
	overrideTokenURL(t, srv.URL)

	creds := &config.Credentials{ClientID: "bad", ClientSecret: "bad"}
	_, err := clientCredentialsExchange(creds, "product.compact")
	if err == nil {
		t.Fatal("expected error for bad credentials")
	}
}

func TestGetClientToken_CachesToken(t *testing.T) {
	setupTestEnv(t)
	srv, callCount := newTokenServer(t)
	defer srv.Close()
	overrideTokenURL(t, srv.URL)

	creds := &config.Credentials{ClientID: "test-id", ClientSecret: "test-secret"}

	// First call fetches from server
	tok1, err := GetClientToken(creds)
	if err != nil {
		t.Fatalf("first call: %v", err)
	}

	// Second call should use cached token (no new server call)
	tok2, err := GetClientToken(creds)
	if err != nil {
		t.Fatalf("second call: %v", err)
	}

	if tok1.AccessToken != tok2.AccessToken {
		t.Error("expected cached token on second call")
	}
	if callCount.Load() != 1 {
		t.Errorf("expected 1 token call (cached), got %d", callCount.Load())
	}
}

func TestGetClientToken_RefreshesAfterClear(t *testing.T) {
	setupTestEnv(t)
	srv, callCount := newTokenServer(t)
	defer srv.Close()
	overrideTokenURL(t, srv.URL)

	creds := &config.Credentials{ClientID: "test-id", ClientSecret: "test-secret"}

	tok1, err := GetClientToken(creds)
	if err != nil {
		t.Fatalf("first call: %v", err)
	}

	ClearClientToken()

	tok2, err := GetClientToken(creds)
	if err != nil {
		t.Fatalf("after clear: %v", err)
	}

	if tok1.AccessToken == tok2.AccessToken {
		t.Error("expected new token after clear")
	}
	if callCount.Load() != 2 {
		t.Errorf("expected 2 token calls, got %d", callCount.Load())
	}
}

func TestDoClientRequest_RetryOn403(t *testing.T) {
	setupTestEnv(t)

	// Token server
	tokSrv, tokCalls := newTokenServer(t)
	defer tokSrv.Close()
	overrideTokenURL(t, tokSrv.URL)

	// API server: reject first call with 403, accept second
	apiCalls := &atomic.Int32{}
	apiSrv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		n := apiCalls.Add(1)
		if n == 1 {
			w.WriteHeader(403)
			_, _ = w.Write([]byte(`{"code":"AUTH-1007","reason":"Invalid token"}`))
			return
		}
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(map[string]any{
			"data": []map[string]string{{"productId": "123", "description": "Test"}},
			"meta": map[string]any{"pagination": map[string]any{"start": 0, "limit": 1, "total": 1}},
		})
	}))
	defer apiSrv.Close()

	creds := &config.Credentials{ClientID: "test-id", ClientSecret: "test-secret"}
	client := &Client{http: &http.Client{}, baseURL: apiSrv.URL, creds: creds}

	data, err := client.doClientRequest("GET", "/products?filter.term=test", nil)
	if err != nil {
		t.Fatalf("doClientRequest: %v", err)
	}
	if len(data) == 0 {
		t.Error("empty response")
	}
	if apiCalls.Load() != 2 {
		t.Errorf("expected 2 API calls (retry), got %d", apiCalls.Load())
	}
	if tokCalls.Load() != 2 {
		t.Errorf("expected 2 token calls (original + retry), got %d", tokCalls.Load())
	}
}

func TestDoClientRequest_NoRetryOn500(t *testing.T) {
	setupTestEnv(t)

	tokSrv, _ := newTokenServer(t)
	defer tokSrv.Close()
	overrideTokenURL(t, tokSrv.URL)

	apiCalls := &atomic.Int32{}
	apiSrv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		apiCalls.Add(1)
		w.WriteHeader(500)
		_, _ = w.Write([]byte(`{"reason":"server error"}`))
	}))
	defer apiSrv.Close()

	creds := &config.Credentials{ClientID: "test-id", ClientSecret: "test-secret"}
	client := &Client{http: &http.Client{}, baseURL: apiSrv.URL, creds: creds}

	_, err := client.doClientRequest("GET", "/products", nil)
	if err == nil {
		t.Fatal("expected error on 500")
	}
	apiErr, ok := err.(*APIError)
	if !ok {
		t.Fatalf("expected *APIError, got %T", err)
	}
	if apiErr.StatusCode != 500 {
		t.Errorf("status = %d, want 500", apiErr.StatusCode)
	}
	if apiCalls.Load() != 1 {
		t.Errorf("expected 1 API call (no retry on 500), got %d", apiCalls.Load())
	}
}

func TestDoRequest_SetsHeaders(t *testing.T) {
	var gotAuth, gotAccept, gotContentType string
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		gotAuth = r.Header.Get("Authorization")
		gotAccept = r.Header.Get("Accept")
		gotContentType = r.Header.Get("Content-Type")
		_, _ = w.Write([]byte("{}"))
	}))
	defer srv.Close()

	creds := &config.Credentials{ClientID: "id", ClientSecret: "secret"}
	client := &Client{http: &http.Client{}, baseURL: srv.URL, creds: creds}

	tok := &oauth2.Token{AccessToken: "my-token", TokenType: "bearer"}
	_, err := client.doRequest("GET", "/test", nil, tok)
	if err != nil {
		t.Fatalf("doRequest: %v", err)
	}

	if gotAuth != "Bearer my-token" {
		t.Errorf("Authorization = %q", gotAuth)
	}
	if gotAccept != "application/json" {
		t.Errorf("Accept = %q", gotAccept)
	}
	if gotContentType != "" {
		t.Errorf("Content-Type should be empty for GET, got %q", gotContentType)
	}
}

func TestSearchProducts_ParsesResponse(t *testing.T) {
	setupTestEnv(t)

	tokSrv, _ := newTokenServer(t)
	defer tokSrv.Close()
	overrideTokenURL(t, tokSrv.URL)

	apiSrv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Query().Get("filter.term") != "milk" {
			t.Errorf("filter.term = %q", r.URL.Query().Get("filter.term"))
		}
		if r.URL.Query().Get("filter.limit") != "5" {
			t.Errorf("filter.limit = %q", r.URL.Query().Get("filter.limit"))
		}
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(ProductsResponse{
			Data: []Product{{ProductID: "001", Brand: "Kroger", Description: "Milk"}},
			Meta: Meta{Pagination: Pagination{Total: 1, Limit: 5}},
		})
	}))
	defer apiSrv.Close()

	creds := &config.Credentials{ClientID: "id", ClientSecret: "secret"}
	client := &Client{http: &http.Client{}, baseURL: apiSrv.URL, creds: creds}

	resp, err := client.SearchProducts("milk", "", 5)
	if err != nil {
		t.Fatalf("SearchProducts: %v", err)
	}
	if len(resp.Data) != 1 {
		t.Fatalf("expected 1 product, got %d", len(resp.Data))
	}
	if resp.Data[0].Description != "Milk" {
		t.Errorf("description = %q", resp.Data[0].Description)
	}
}

func TestSearchLocations_IncludesRadius(t *testing.T) {
	setupTestEnv(t)

	tokSrv, _ := newTokenServer(t)
	defer tokSrv.Close()
	overrideTokenURL(t, tokSrv.URL)

	apiSrv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Query().Get("filter.zipCode.near") != "45202" {
			t.Errorf("zipCode = %q", r.URL.Query().Get("filter.zipCode.near"))
		}
		if r.URL.Query().Get("filter.radiusInMiles") != "25" {
			t.Errorf("radius = %q", r.URL.Query().Get("filter.radiusInMiles"))
		}
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(LocationsResponse{
			Data: []Location{{LocationID: "014", Name: "Kroger Downtown"}},
		})
	}))
	defer apiSrv.Close()

	creds := &config.Credentials{ClientID: "id", ClientSecret: "secret"}
	client := &Client{http: &http.Client{}, baseURL: apiSrv.URL, creds: creds}

	resp, err := client.SearchLocations("45202", 25, 10)
	if err != nil {
		t.Fatalf("SearchLocations: %v", err)
	}
	if resp.Data[0].Name != "Kroger Downtown" {
		t.Errorf("name = %q", resp.Data[0].Name)
	}
}

func TestAddToCart_SendsPUT(t *testing.T) {
	setupTestEnv(t)

	// Store a valid user token so AddToCart doesn't fail on "not logged in"
	_ = secrets.StoreToken(tokenKeyUser, &secrets.TokenData{
		AccessToken: "user-tok",
		TokenType:   "bearer",
		Expiry:      time.Now().Add(time.Hour),
	})

	var gotMethod string
	var gotBody map[string]any
	apiSrv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		gotMethod = r.Method
		_ = json.NewDecoder(r.Body).Decode(&gotBody)
		w.WriteHeader(204)
	}))
	defer apiSrv.Close()

	creds := &config.Credentials{ClientID: "id", ClientSecret: "secret"}
	client := &Client{http: &http.Client{}, baseURL: apiSrv.URL, creds: creds}

	err := client.AddToCart([]CartItem{{UPC: "0001111060903", Quantity: 2}})
	if err != nil {
		t.Fatalf("AddToCart: %v", err)
	}
	if gotMethod != "PUT" {
		t.Errorf("method = %q, want PUT", gotMethod)
	}
	items, ok := gotBody["items"].([]any)
	if !ok || len(items) != 1 {
		t.Fatalf("expected 1 item in body, got %v", gotBody)
	}
}

// Ensure credentials file doesn't leak
func TestMain(m *testing.M) {
	os.Exit(m.Run())
}
```

### internal/krogerapi/types.go

```go
package krogerapi

type ProductsResponse struct {
	Data []Product `json:"data"`
	Meta Meta      `json:"meta"`
}

type Product struct {
	ProductID   string       `json:"productId"`
	UPC         string       `json:"upc"`
	Brand       string       `json:"brand"`
	Description string       `json:"description"`
	Items       []ProductItem `json:"items"`
	Images      []Image      `json:"images"`
}

type ProductItem struct {
	ItemID string `json:"itemId"`
	Size   string `json:"size"`
	Price  *Price `json:"price,omitempty"`
}

type Price struct {
	Regular float64 `json:"regular"`
	Promo   float64 `json:"promo"`
}

type Image struct {
	Perspective string     `json:"perspective"`
	Sizes       []ImageSize `json:"sizes"`
}

type ImageSize struct {
	Size string `json:"size"`
	URL  string `json:"url"`
}

type LocationsResponse struct {
	Data []Location `json:"data"`
	Meta Meta       `json:"meta"`
}

type Location struct {
	LocationID string  `json:"locationId"`
	Chain      string  `json:"chain"`
	Name       string  `json:"name"`
	Address    Address `json:"address"`
	Phone      string  `json:"phone"`
}

type Address struct {
	AddressLine1 string `json:"addressLine1"`
	City         string `json:"city"`
	State        string `json:"state"`
	ZipCode      string `json:"zipCode"`
}

type Meta struct {
	Pagination Pagination `json:"pagination"`
}

type Pagination struct {
	Start int `json:"start"`
	Limit int `json:"limit"`
	Total int `json:"total"`
}

type CartRequest struct {
	Items []CartItem `json:"items"`
}

type CartItem struct {
	UPC      string `json:"upc"`
	Quantity int    `json:"quantity"`
}

type IdentityResponse struct {
	Data IdentityData `json:"data"`
}

type IdentityData struct {
	ID string `json:"id"`
}

type ChainsResponse struct {
	Data []Chain `json:"data"`
}

type Chain struct {
	Name string `json:"name"`
}

type DepartmentsResponse struct {
	Data []Department `json:"data"`
}

type Department struct {
	DepartmentID string `json:"departmentId"`
	Name         string `json:"name"`
}
```

### internal/krogerapi/types_test.go

```go
package krogerapi

import (
	"encoding/json"
	"testing"
)

func TestProductsResponse_Unmarshal(t *testing.T) {
	raw := `{
		"data": [{
			"productId": "0011110838049",
			"upc": "0011110838049",
			"brand": "Kroger",
			"description": "2% Milk",
			"items": [{"itemId": "123", "size": "1 gal", "price": {"regular": 3.99, "promo": 2.99}}],
			"images": [{"perspective": "front", "sizes": [{"size": "large", "url": "https://example.com/img.jpg"}]}]
		}],
		"meta": {"pagination": {"start": 0, "limit": 10, "total": 1}}
	}`

	var resp ProductsResponse
	if err := json.Unmarshal([]byte(raw), &resp); err != nil {
		t.Fatalf("unmarshal: %v", err)
	}
	if len(resp.Data) != 1 {
		t.Fatalf("expected 1 product, got %d", len(resp.Data))
	}
	p := resp.Data[0]
	if p.ProductID != "0011110838049" {
		t.Errorf("ProductID = %q", p.ProductID)
	}
	if p.Items[0].Price.Regular != 3.99 {
		t.Errorf("Price.Regular = %v", p.Items[0].Price.Regular)
	}
	if resp.Meta.Pagination.Total != 1 {
		t.Errorf("Total = %d", resp.Meta.Pagination.Total)
	}
}

func TestLocationsResponse_Unmarshal(t *testing.T) {
	raw := `{
		"data": [{
			"locationId": "01400376",
			"chain": "Kroger",
			"name": "Kroger Downtown",
			"address": {"addressLine1": "100 Main St", "city": "Cincinnati", "state": "OH", "zipCode": "45202"},
			"phone": "513-555-0100"
		}],
		"meta": {"pagination": {"start": 0, "limit": 10, "total": 1}}
	}`

	var resp LocationsResponse
	if err := json.Unmarshal([]byte(raw), &resp); err != nil {
		t.Fatalf("unmarshal: %v", err)
	}
	if resp.Data[0].LocationID != "01400376" {
		t.Errorf("LocationID = %q", resp.Data[0].LocationID)
	}
	if resp.Data[0].Address.City != "Cincinnati" {
		t.Errorf("City = %q", resp.Data[0].Address.City)
	}
}

func TestCartRequest_Marshal(t *testing.T) {
	req := CartRequest{
		Items: []CartItem{{UPC: "0011110838049", Quantity: 2}},
	}
	data, err := json.Marshal(req)
	if err != nil {
		t.Fatalf("marshal: %v", err)
	}
	var back CartRequest
	if err := json.Unmarshal(data, &back); err != nil {
		t.Fatalf("unmarshal: %v", err)
	}
	if back.Items[0].UPC != "0011110838049" || back.Items[0].Quantity != 2 {
		t.Errorf("round-trip failed: %+v", back)
	}
}

func TestIdentityResponse_Unmarshal(t *testing.T) {
	raw := `{"data": {"id": "user-123"}}`
	var resp IdentityResponse
	if err := json.Unmarshal([]byte(raw), &resp); err != nil {
		t.Fatalf("unmarshal: %v", err)
	}
	if resp.Data.ID != "user-123" {
		t.Errorf("ID = %q", resp.Data.ID)
	}
}
```

### internal/outfmt/outfmt.go

```go
package outfmt

import (
	"encoding/json"
	"fmt"
	"os"
	"strings"
)

func PrintJSON(v any) error {
	enc := json.NewEncoder(os.Stdout)
	enc.SetIndent("", "  ")
	return enc.Encode(v)
}

func PrintPlain(rows [][]string) {
	for _, row := range rows {
		fmt.Println(strings.Join(row, "\t"))
	}
}
```

### internal/outfmt/outfmt_test.go

```go
package outfmt

import (
	"bytes"
	"encoding/json"
	"io"
	"os"
	"testing"
)

func TestPrintJSON(t *testing.T) {
	// Capture stdout
	old := os.Stdout
	r, w, _ := os.Pipe()
	os.Stdout = w

	data := map[string]string{"key": "value"}
	if err := PrintJSON(data); err != nil {
		t.Fatalf("PrintJSON: %v", err)
	}

	_ = w.Close()
	os.Stdout = old

	var buf bytes.Buffer
	_, _ = io.Copy(&buf, r)

	var result map[string]string
	if err := json.Unmarshal(buf.Bytes(), &result); err != nil {
		t.Fatalf("output not valid JSON: %v", err)
	}
	if result["key"] != "value" {
		t.Errorf("got %q, want %q", result["key"], "value")
	}
}

func TestPrintPlain(t *testing.T) {
	old := os.Stdout
	r, w, _ := os.Pipe()
	os.Stdout = w

	rows := [][]string{
		{"a", "b", "c"},
		{"1", "2", "3"},
	}
	PrintPlain(rows)

	_ = w.Close()
	os.Stdout = old

	var buf bytes.Buffer
	_, _ = io.Copy(&buf, r)

	expected := "a\tb\tc\n1\t2\t3\n"
	if buf.String() != expected {
		t.Errorf("got %q, want %q", buf.String(), expected)
	}
}
```

### internal/secrets/store.go

```go
package secrets

import (
	"encoding/json"
	"os"
	"path/filepath"
	"time"

	"github.com/99designs/keyring"
)

const serviceName = "krocli"

type TokenData struct {
	AccessToken  string    `json:"access_token"`
	RefreshToken string    `json:"refresh_token,omitempty"`
	Expiry       time.Time `json:"expiry"`
	TokenType    string    `json:"token_type"`
}

// OpenKeyring is the function used to open the keyring. Tests can replace it.
var OpenKeyring = defaultOpenKeyring

func defaultOpenKeyring() (keyring.Keyring, error) {
	return keyring.Open(keyring.Config{
		ServiceName:     serviceName,
		AllowedBackends: []keyring.BackendType{keyring.KeychainBackend, keyring.SecretServiceBackend, keyring.WinCredBackend, keyring.FileBackend},
		FileDir:         defaultFileDir(),
		FilePasswordFunc: keyring.FixedStringPrompt("krocli"),
	})
}

func defaultFileDir() string {
	home, _ := os.UserHomeDir()
	return filepath.Join(home, ".config", serviceName, "keyring")
}

func StoreToken(key string, t *TokenData) error {
	kr, err := OpenKeyring()
	if err != nil {
		return err
	}
	data, err := json.Marshal(t)
	if err != nil {
		return err
	}
	return kr.Set(keyring.Item{
		Key:  key,
		Data: data,
	})
}

func LoadToken(key string) (*TokenData, error) {
	kr, err := OpenKeyring()
	if err != nil {
		return nil, err
	}
	item, err := kr.Get(key)
	if err != nil {
		return nil, err
	}
	var t TokenData
	if err := json.Unmarshal(item.Data, &t); err != nil {
		return nil, err
	}
	return &t, nil
}

func DeleteToken(key string) error {
	kr, err := OpenKeyring()
	if err != nil {
		return err
	}
	return kr.Remove(key)
}
```

### internal/telegram/telegram.go

```go
package telegram

import (
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/url"
)

// HTTPClient is the HTTP client used for Telegram API requests. Tests override this.
var HTTPClient = http.DefaultClient

// BaseURL is the Telegram Bot API base URL. Tests override this.
var BaseURL = "https://api.telegram.org"

// SendMessage sends text to a Telegram chat via the Bot API.
func SendMessage(botToken, chatID, text string) error {
	if botToken == "" {
		return fmt.Errorf("telegram: bot token is required")
	}
	if chatID == "" {
		return fmt.Errorf("telegram: chat ID is required")
	}

	apiURL := fmt.Sprintf("%s/bot%s/sendMessage", BaseURL, botToken)
	params := url.Values{
		"chat_id": {chatID},
		"text":    {text},
	}

	resp, err := HTTPClient.PostForm(apiURL, params)
	if err != nil {
		return fmt.Errorf("telegram request: %w", err)
	}
	defer func() { _ = resp.Body.Close() }()

	body, _ := io.ReadAll(resp.Body)
	if resp.StatusCode != http.StatusOK {
		return fmt.Errorf("telegram API %d: %s", resp.StatusCode, string(body))
	}

	var result struct {
		OK          bool   `json:"ok"`
		Description string `json:"description"`
	}
	if err := json.Unmarshal(body, &result); err != nil {
		return fmt.Errorf("telegram response parse: %w", err)
	}
	if !result.OK {
		return fmt.Errorf("telegram API error: %s", result.Description)
	}
	return nil
}
```

### internal/telegram/telegram_test.go

```go
package telegram

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

func overrideBaseURL(t *testing.T, url string) {
	t.Helper()
	orig := BaseURL
	BaseURL = url
	t.Cleanup(func() { BaseURL = orig })
}

func overrideHTTPClient(t *testing.T, client *http.Client) {
	t.Helper()
	orig := HTTPClient
	HTTPClient = client
	t.Cleanup(func() { HTTPClient = orig })
}

func TestSendMessage_Success(t *testing.T) {
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Method != http.MethodPost {
			t.Errorf("expected POST, got %s", r.Method)
		}
		if err := r.ParseForm(); err != nil {
			t.Fatalf("parse form: %v", err)
		}
		if r.FormValue("chat_id") != "123" {
			t.Errorf("chat_id = %q", r.FormValue("chat_id"))
		}
		if r.FormValue("text") != "hello" {
			t.Errorf("text = %q", r.FormValue("text"))
		}
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(map[string]any{"ok": true})
	}))
	defer srv.Close()
	overrideBaseURL(t, srv.URL)
	overrideHTTPClient(t, srv.Client())

	if err := SendMessage("mytoken", "123", "hello"); err != nil {
		t.Fatalf("unexpected error: %v", err)
	}
}

func TestSendMessage_APIError(t *testing.T) {
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(map[string]any{"ok": false, "description": "Unauthorized"})
	}))
	defer srv.Close()
	overrideBaseURL(t, srv.URL)
	overrideHTTPClient(t, srv.Client())

	err := SendMessage("badtoken", "123", "hi")
	if err == nil {
		t.Fatal("expected error")
	}
	if !strings.Contains(err.Error(), "Unauthorized") {
		t.Errorf("error = %q, want 'Unauthorized'", err.Error())
	}
}

func TestSendMessage_NonOKHTTPStatus(t *testing.T) {
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		http.Error(w, "internal error", http.StatusInternalServerError)
	}))
	defer srv.Close()
	overrideBaseURL(t, srv.URL)
	overrideHTTPClient(t, srv.Client())

	err := SendMessage("token", "123", "hi")
	if err == nil {
		t.Fatal("expected error")
	}
	if !strings.Contains(err.Error(), "500") {
		t.Errorf("error = %q, want 500", err.Error())
	}
}

func TestSendMessage_EmptyBotToken(t *testing.T) {
	if err := SendMessage("", "123", "hi"); err == nil {
		t.Fatal("expected error for empty bot token")
	}
}

func TestSendMessage_EmptyChatID(t *testing.T) {
	if err := SendMessage("token", "", "hi"); err == nil {
		t.Fatal("expected error for empty chat ID")
	}
}

func TestSendMessage_NetworkError(t *testing.T) {
	// Point to a server that is already closed
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {}))
	srv.Close()
	overrideBaseURL(t, srv.URL)

	err := SendMessage("token", "123", "hi")
	if err == nil {
		t.Fatal("expected error for network failure")
	}
}
```

### internal/ui/ui.go

```go
package ui

import (
	"fmt"
	"os"

	"github.com/muesli/termenv"
)

var output = termenv.NewOutput(os.Stderr)

func Info(msg string, args ...any) {
	_, _ = fmt.Fprintln(os.Stderr, output.String(fmt.Sprintf(msg, args...)).Foreground(output.Color("12")).String())
}

func Success(msg string, args ...any) {
	_, _ = fmt.Fprintln(os.Stderr, output.String(fmt.Sprintf(msg, args...)).Foreground(output.Color("10")).String())
}

func Error(msg string, args ...any) {
	_, _ = fmt.Fprintln(os.Stderr, output.String(fmt.Sprintf(msg, args...)).Foreground(output.Color("9")).String())
}

func Warn(msg string, args ...any) {
	_, _ = fmt.Fprintln(os.Stderr, output.String(fmt.Sprintf(msg, args...)).Foreground(output.Color("11")).String())
}
```

### openapi/authorization-openapi.json

```json
{
  "openapi": "3.0.3",
  "info": {
    "title": "Authorization Endpoints",
    "description": "The authorization endpoints provide a token that will allow your service or application to call Kroger APIs.\n<br><br>\nLearn more about how The Kroger Co uses Oauth2:\n<a href=\"https://developer.kroger.com/documentation/public/security/guides-oauth\">Understanding OAuth2</a>\n",
    "termsOfService": "https://developer.kroger.com/terms",
    "contact": {
      "name": "API Support",
      "email": "APISupport@kroger.com",
      "url": "https://developer.kroger.com"
    },
    "version": "1.0.13"
  },
  "servers": [
    {
      "url": "https://api.kroger.com",
      "description": "Production Environment"
    },
    {
      "url": "https://api-ce.kroger.com",
      "description": "Certification Environment"
    }
  ],
  "paths": {
    "/v1/connect/oauth2/authorize": {
      "get": {
        "tags": [
          "OAuth2"
        ],
        "summary": "Authorization Code",
        "description": "This endpoint is used when the end user must approve access to a protected resource (such as a cart) before a service can act on the user's behalf. Here's how it works:\n\n* Your service or application calls this endpoint and includes the redirect URL (what the end user should see after this service executes) and scopes (defines the actions your application or service can take on behalf of the user).\n* This endpoint displays a login screen, where the end user enters their email address and password.\n* The end user is then asked to give the application permission to access the resource on their behalf.\n* When the user agrees, this service returns the redirect URL with an authorization `code` as a parameter.\n\nAfter this endpoint returns, your service or application must call the `/token` endpoint with the `authorization_code` grant type and `code` value to get an access token. The access token is then sent to the endpoint being called to prove that your service or application is authorized to act on a user's behalf.\n",
        "operationId": "authorizationCode",
        "parameters": [
          {
            "name": "scope",
            "in": "query",
            "description": "The level of access your application is requesting.",
            "required": true,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "client_id",
            "in": "query",
            "description": "Your application's client ID.",
            "required": true,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "redirect_uri",
            "in": "query",
            "description": "Your registered redirect URL. The redirect URL tells this endpoint which URL to display after the user approves access to the protected resource.",
            "required": true,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "response_type",
            "in": "query",
            "description": "Is always `code`.",
            "required": true,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "state",
            "in": "query",
            "description": "A random string to verify that the response belongs to the initiated request. The server should always return the same state value as the one specified in the request to protect against forgery attacks.",
            "required": false,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "banner",
            "in": "query",
            "description": "Sets the chain specific branding displayed on the authorization consent screen presented to the end user for shopper logins. When this parameter is not supplied the default chain branding (Kroger) will be used. Only one option may be used at a time and the available options are the following:\n\n\"bakers\" - Bakers' Plus  \n\"citymarket\" - City Market  \n\"dillons\" - Dillons  \n\"fredmeyer\" - Fred Meyer  \n\"frys\" - Fry's Food  \n\"gerbes\" - Gerbes  \n\"kingsoopers\" - King Soopers  \n\"kroger\" - Kroger (default if no banner provided)  \n\"metromarket\" - Metro Market  \n\"picknsave\" - Pick 'n Save  \n\"qfc\" - QFC  \n\"ralphs\" - Ralphs  \n\"smiths\" - Smiths Food and Drug  \n\"food4less\" - Food 4 Less\"  \n\"foodsco\" - Foods Co.  \n\"harristeeter\" - Harris Teeter  \n\"vons\" - Vons  \n\"fredmeyerjewelers\" - Fred Meyer  \n\"jaycfoods\" - Jay C  \n\"marianos\" - Marianos  \n\"payless\" - Pay Less  \n\"ppsrx\" - Postal Prescription Services (PPSRX)  \n\"rulerfoods\" - Ruler Foods  \n\"copps\" - Copps  \n",
            "required": false,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "301": {
            "description": "Moved Permanently",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/oauth2_code_response"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/invalid_scope"
                    },
                    {
                      "$ref": "#/components/schemas/invalid_grant_type"
                    },
                    {
                      "$ref": "#/components/schemas/invalid_redirect_uri"
                    },
                    {
                      "$ref": "#/components/schemas/invalid_access"
                    },
                    {
                      "$ref": "#/components/schemas/invalid_credentials"
                    }
                  ]
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/auth_server_error"
                }
              }
            }
          }
        },
        "x-code-samples": [
          {
            "lang": "html",
            "source": "https://api.kroger.com/v1/connect/oauth2/authorize?scope={{SCOPES}}&response_type=code&client_id={{CLIENT_ID}}&redirect_uri={{REDIRECT_URI}}"
          }
        ]
      }
    },
    "/v1/connect/oauth2/token": {
      "post": {
        "tags": [
          "OAuth2"
        ],
        "summary": "Access Token",
        "description": "All Oauth2 applications are issued \"client credentials\" in the form of a unique client_id and client_secret after registration. The credentials are used to authorize the application.\n<br/><br/>\nThere are 3 grant type flows that the token endpoint offers:\n1. `authorization_code` - Uses the `code` returned from the `/authorize` endpoint to get a token, allowing your service or application to make API requests on an end user's behalf, including accessing personal data. The service is only able to perform the actions specified in the approved scopes.\n2. `client_credentials` - Uses the client credentials to provide a token that allows your service or application to call endpoints that do not require user approval.\n3. `refresh_token`\t- Allows the application to \"refresh\" an access token that has expired. Refresh tokens are only granted when using the Authorization Code grant type. Using the refresh token eliminates the need to re-authenticate the customer when the access token expires.\n\nThe `access_token` received from this step is sent to the endpoint being called to prove that your service or application is authorized to call the API. The `token_type` field indicates what type of token it is so that you can correctly pass it to the API.\n",
        "operationId": "accessToken",
        "parameters": [
          {
            "name": "Authorization",
            "in": "header",
            "description": "Your `client_id:client_secret` base64 encoded.",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "requestBody": {
          "content": {
            "application/x-www-form-urlencoded": {
              "schema": {
                "oneOf": [
                  {
                    "$ref": "#/components/schemas/authorization_code"
                  },
                  {
                    "$ref": "#/components/schemas/client_credentials"
                  },
                  {
                    "$ref": "#/components/schemas/refresh_token"
                  }
                ],
                "discriminator": {
                  "propertyName": "grant_type"
                }
              }
            }
          },
          "required": false
        },
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/authorization_code_response"
                    },
                    {
                      "$ref": "#/components/schemas/client_credentials_response"
                    },
                    {
                      "$ref": "#/components/schemas/refresh_token_response"
                    }
                  ]
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/invalid_code"
                    },
                    {
                      "$ref": "#/components/schemas/invalid_scope"
                    },
                    {
                      "$ref": "#/components/schemas/invalid_grant_type"
                    },
                    {
                      "$ref": "#/components/schemas/invalid_refresh_token"
                    },
                    {
                      "$ref": "#/components/schemas/invalid_credentials"
                    }
                  ]
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/auth_server_error"
                }
              }
            }
          }
        },
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X POST \\\n  'https://api.kroger.com/v1/connect/oauth2/token' \\\n  -H 'Content-Type: application/x-www-form-urlencoded' \\\n  -H 'Authorization: Basic {{base64(“CLIENT_ID:CLIENT_SECRET”)}}' \\\n  -d 'grant_type=client_credentials&scope={{SCOPE}}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"strings\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/connect/oauth2/token\"\n\n  payload := strings.NewReader(\"grant_type=client_credentials&scope={{SCOPE}}\")\n\n  req, _ := http.NewRequest(\"POST\", url, payload)\n\n  req.Header.Add(\"Content-Type\", \"application/x-www-form-urlencoded\")\n  req.Header.Add(\"Authorization\", \"Basic {{base64(“CLIENT_ID:CLIENT_SECRET”)}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/connect/oauth2/token\",\n  \"method\": \"POST\",\n  \"headers\": {\n    \"Content-Type\": \"application/x-www-form-urlencoded\",\n    \"Authorization\": \"Basic {{base64(“CLIENT_ID:CLIENT_SECRET”)}}\"\n  },\n  \"data\": {\n    \"grant_type\": \"client_credentials\",\n    \"scope\": \"{{scope}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nMediaType mediaType = MediaType.parse(\"application/x-www-form-urlencoded\");\nRequestBody body = RequestBody.create(mediaType, \"grant_type=client_credentials&scope={{SCOPE}}\");\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/connect/oauth2/token\")\n  .post(body)\n  .addHeader(\"Content-Type\", \"application/x-www-form-urlencoded\")\n  .addHeader(\"Authorization\", \"Basic {{base64(“CLIENT_ID:CLIENT_SECRET”)}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "auth_server_error": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "description": "Description of the reason for the error",
                "example": "Internal server error"
              },
              "code": {
                "type": "string",
                "description": "Unique identifier for the error used for troubleshooting purposes",
                "example": "Auth-4xxx-xxx"
              },
              "timestamp": {
                "type": "number",
                "description": "Timestamp of the resposne",
                "example": 1564159296910
              }
            }
          }
        }
      },
      "authorization_code": {
        "required": [
          "code",
          "grant_type",
          "redirect_uri"
        ],
        "type": "object",
        "properties": {
          "grant_type": {
            "type": "string",
            "description": "Must be `authorization_code`.",
            "example": "code"
          },
          "code": {
            "type": "string",
            "description": "The value of the `code` parameter returned from the `/authorization` endpoint on the redirect URL.",
            "example": "zWrT1GkdshSadIowJW0Rm4w2kKhOzv1W"
          },
          "redirect_uri": {
            "type": "string",
            "description": "Your registered redirect URL. Must be the same redirect URL that was used for the authorizations code request.",
            "example": "https://example.com/callback"
          }
        }
      },
      "authorization_code_response": {
        "type": "object",
        "properties": {
          "expires_in": {
            "type": "number",
            "description": "How long the access token is valid for in seconds.",
            "example": 1800
          },
          "access_token": {
            "type": "string",
            "description": "The access token string",
            "example": "eyJh5GciOiJSUzI1NiGsImtpZCI6Ilo0RnQzbXNrSUj4OGlydDdMQjVjNmc2PSIsInR5cCI6IkpXVmJ9.eqJzY29wZSI6InByb2T1Y3QuY29tcGFjdCBjb3Vwb24uYmFzaWMiLCJhdXRoQXQiOjE1NjUwOTk0OTUzMzIzOTIxMTIsImF1ZCI6InBlcmsvcm1hbmNlLWFnZW50LXB1YmxpYyIsImV4cCI6MTU2NTEwMTI5NSwiaWF0IjoxNTY1MDk5BDkwLCJpc3MiOiJhcGkua3JvZ2VyLmNvbSIsInN1YiI6IjBmZjdkMGIwLWVkOGItNDJmOS1hNTExLWEzMGQyYTAyZDljNSJ9.ej0mov6SGV4n4HiAvduTdYCceMlSo3T06M4Nfh3MfpIjSKzKaLWgd5S0W1EKDXrWz8IE7NTg8EIrL-WKhwdZPt-TWaS7LLjRXLJ0w5rKc44DStgBdvDiCcnKeMsnimjhBlHOiiKUV5y3GbVqJzaDVZwg0j8lP9qtwZP9EIIQ7k409nkskY1pz7l1lZrGotYRJKmnteN5vVQeZ3R8jywIwOOSEbKSgQALVA3Oj02964P7lI6h1GsZ66V5FLA9KU8QXm4ejrFHf1beAIA2zi_fQI3dmW7yj57pWoCECZIjq7Sfo3nGR5rkjEwfyXEK7aTn8oj4_14YHgKRTY-28L96cw"
          },
          "token_type": {
            "type": "string",
            "description": "The type of token.",
            "example": "bearer"
          },
          "refresh_token": {
            "type": "string",
            "description": "A token that can be used to request a new token on behalf of the end user. Refresh tokens have a longer expiration, typically 24 hours.",
            "example": "FN20LbaF2EWC6MPMWdemBwwnP4ZmX8"
          }
        }
      },
      "client_credentials": {
        "required": [
          "grant_type"
        ],
        "type": "object",
        "properties": {
          "grant_type": {
            "type": "string",
            "description": "Must be `client_credentials`.",
            "example": "client_credentials"
          },
          "scope": {
            "type": "string",
            "description": "The level of access your application is requesting. Available options can be found on your app page.",
            "example": "product.compact"
          }
        }
      },
      "client_credentials_response": {
        "type": "object",
        "properties": {
          "expires_in": {
            "type": "number",
            "description": "How long the access token is valid for in seconds.",
            "example": 1800
          },
          "access_token": {
            "type": "string",
            "description": "The access token string.",
            "example": "eyJh5GciOiJSUzI1NiGsImtpZCI6Ilo0RnQzbXNrSUj4OGlydDdMQjVjNmc2PSIsInR5cCI6IkpXVmJ9.eqJzY29wZSI6InByb2T1Y3QuY29tcGFjdCBjb3Vwb24uYmFzaWMiLCJhdXRoQXQiOjE1NjUwOTk0OTUzMzIzOTIxMTIsImF1ZCI6InBlcmsvcm1hbmNlLWFnZW50LXB1YmxpYyIsImV4cCI6MTU2NTEwMTI5NSwiaWF0IjoxNTY1MDk5BDkwLCJpc3MiOiJhcGkua3JvZ2VyLmNvbSIsInN1YiI6IjBmZjdkMGIwLWVkOGItNDJmOS1hNTExLWEzMGQyYTAyZDljNSJ9.ej0mov6SGV4n4HiAvduTdYCceMlSo3T06M4Nfh3MfpIjSKzKaLWgd5S0W1EKDXrWz8IE7NTg8EIrL-WKhwdZPt-TWaS7LLjRXLJ0w5rKc44DStgBdvDiCcnKeMsnimjhBlHOiiKUV5y3GbVqJzaDVZwg0j8lP9qtwZP9EIIQ7k409nkskY1pz7l1lZrGotYRJKmnteN5vVQeZ3R8jywIwOOSEbKSgQALVA3Oj02964P7lI6h1GsZ66V5FLA9KU8QXm4ejrFHf1beAIA2zi_fQI3dmW7yj57pWoCECZIjq7Sfo3nGR5rkjEwfyXEK7aTn8oj4_14YHgKRTY-28L96cw"
          },
          "token_type": {
            "type": "string",
            "description": "The type of token.",
            "example": "bearer"
          }
        }
      },
      "invalid_access": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "description": "The error message",
            "example": "invalid_request"
          },
          "error_description": {
            "type": "string",
            "description": "Detailed error description",
            "example": "The resource owner denied the request"
          }
        }
      },
      "invalid_code": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "description": "The error message",
            "example": "invalid_request"
          },
          "error_description": {
            "type": "string",
            "description": "Detailed error description",
            "example": "invalid code"
          }
        }
      },
      "invalid_credentials": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "description": "The error message",
            "example": "unauthorized"
          },
          "error_description": {
            "type": "string",
            "description": "Detailed error description",
            "example": "invalid credentials"
          }
        }
      },
      "invalid_grant_type": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "description": "The error message",
            "example": "unsupported_grant_type"
          },
          "error_description": {
            "type": "string",
            "description": "Detailed error description",
            "example": "invalid grant_type"
          }
        }
      },
      "invalid_redirect_uri": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "description": "The error message",
            "example": "invalid_request"
          },
          "error_description": {
            "type": "string",
            "description": "Detailed error description",
            "example": "The redirect_uri did not match the registered redirect_uri for this application"
          }
        }
      },
      "invalid_refresh_token": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "description": "The error message",
            "example": "invalid_request"
          },
          "error_description": {
            "type": "string",
            "description": "Detailed error description",
            "example": "invalid refresh_token"
          }
        }
      },
      "invalid_scope": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "description": "The error message",
            "example": "invalid_scope"
          },
          "error_description": {
            "type": "string",
            "description": "Detailed error description",
            "example": "invalid scope"
          }
        }
      },
      "oauth2_code_response": {
        "type": "string",
        "description": "Your registered redirect with the authorization code appended to the URL.",
        "example": "https://YourRedirectUri.com/callback?code=zWrT1GkdshSadIowJW0Rm4w2kKhOzv1W"
      },
      "refresh_token": {
        "required": [
          "refresh_token",
          "grant_type"
        ],
        "type": "object",
        "properties": {
          "grant_type": {
            "type": "string",
            "description": "Must be `refresh_token`.",
            "example": "refresh_token"
          },
          "refresh_token": {
            "type": "string",
            "description": "The refresh token returned from a call to this endpoint with the `authorization_code` or `refresh_token` grant type.",
            "example": "FN20LbaF2EWC6MPMWdemBwwnP4ZmX8"
          }
        }
      },
      "refresh_token_response": {
        "type": "object",
        "properties": {
          "expires_in": {
            "type": "number",
            "description": "How long the access token is valid for in seconds.",
            "example": 1800
          },
          "access_token": {
            "type": "string",
            "description": "The access token string.",
            "example": "eyJh5GciOiJSUzI1NiGsImtpZCI6Ilo0RnQzbXNrSUj4OGlydDdMQjVjNmc2PSIsInR5cCI6IkpXVmJ9.eqJzY29wZSI6InByb2T1Y3QuY29tcGFjdCBjb3Vwb24uYmFzaWMiLCJhdXRoQXQiOjE1NjUwOTk0OTUzMzIzOTIxMTIsImF1ZCI6InBlcmsvcm1hbmNlLWFnZW50LXB1YmxpYyIsImV4cCI6MTU2NTEwMTI5NSwiaWF0IjoxNTY1MDk5BDkwLCJpc3MiOiJhcGkua3JvZ2VyLmNvbSIsInN1YiI6IjBmZjdkMGIwLWVkOGItNDJmOS1hNTExLWEzMGQyYTAyZDljNSJ9.ej0mov6SGV4n4HiAvduTdYCceMlSo3T06M4Nfh3MfpIjSKzKaLWgd5S0W1EKDXrWz8IE7NTg8EIrL-WKhwdZPt-TWaS7LLjRXLJ0w5rKc44DStgBdvDiCcnKeMsnimjhBlHOiiKUV5y3GbVqJzaDVZwg0j8lP9qtwZP9EIIQ7k409nkskY1pz7l1lZrGotYRJKmnteN5vVQeZ3R8jywIwOOSEbKSgQALVA3Oj02964P7lI6h1GsZ66V5FLA9KU8QXm4ejrFHf1beAIA2zi_fQI3dmW7yj57pWoCECZIjq7Sfo3nGR5rkjEwfyXEK7aTn8oj4_14YHgKRTY-28L96cw"
          },
          "token_type": {
            "type": "string",
            "description": "The type of token.",
            "example": "bearer"
          },
          "refresh_token": {
            "type": "string",
            "description": "A token that can be used to request a new token on behalf of the end user. Refresh tokens have a longer expiration, typically 24 hours.",
            "example": "FN20LbaF2EWC6MPMWdemBwwnP4ZmX8"
          }
        }
      }
    }
  },
  "x-tagGroups": [
    {
      "name": "Authorization Endpoints",
      "tags": [
        "OAuth2"
      ]
    }
  ]
}
```

### openapi/cart-openapi.json

```json
{
  "openapi": "3.0.3",
  "info": {
    "title": "Cart API",
    "description": "The Cart API allows you to add an item to an authenticated customer's cart. <br><br>\n\n### Rate Limit\n\nThe Public Cart API has a **5,000 call per day** rate limit. \n",
    "termsOfService": "https://developer.kroger.com/terms",
    "contact": {
      "name": "API Support",
      "email": "APISupport@kroger.com",
      "url": "https://developer.kroger.com"
    },
    "version": "1.2.3"
  },
  "servers": [
    {
      "url": "https://api.kroger.com",
      "description": "Production Environment"
    },
    {
      "url": "https://api-ce.kroger.com",
      "description": "Certification Environment"
    }
  ],
  "security": [
    {
      "CustomerContext": [
        "cart.basic:write"
      ]
    }
  ],
  "paths": {
    "/v1/cart/add": {
      "put": {
        "tags": [
          "Carts"
        ],
        "summary": "Add to cart",
        "description": "Provides access to add items to an authenticated customer's cart. \n<br><br> **Note**: the customer must be authenticated using the\nOAuth2 Authorization Code grant type.\n",
        "operationId": "putCarts",
        "requestBody": {
          "description": "A list of items that you are adding to the cart.",
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/cart.cartItemRequestModel"
              }
            }
          },
          "required": false
        },
        "responses": {
          "204": {
            "description": "OK"
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/APIError"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid.UPC"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid.modality"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid.parameters"
                    }
                  ]
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "403": {
            "description": "Forbidden",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.forbidden"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.cart.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "CustomerContext": [
              "cart.basic:write"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X PUT \\\n  'https://api.kroger.com/v1/cart/add' \\\n  -H 'Accept: application/json' \\\n  -H 'Authorization: Bearer {{TOKEN}}' \\\n  -d '\n{\n  \"items\": [\n    {\n      \"upc\": \"0001200016268\",\n      \"quantity\": 2,\n      \"modality\": \"PICKUP\"\n    }\n  ]\n}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"strings\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/cart/add\"\n\n  payload := strings.NewReader(\"{\\n  \\\"items\\\": [\\n     {\\n       \\\"upc\\\": \\\"0001200016268\\\",\\n       \\\"quantity\\\": \\2,\\n       \\\"modality\\\": \\\"PICKUP\\\"\\\\n      }\\n    ]\\n }\")\n\n  req, _ := http.NewRequest(\"PUT\", url, payload)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/cart/add\",\n  \"method\": \"PUT\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\",\n  },\n  \"processData\": false,\n  \"data\": \"{\\n  \\\"items\\\": [\\n     {\\n       \\\"upc\\\": \\\"0001200016268\\\",\\n       \\\"quantity\\\": \\2,\\n       \\\"modality\\\": \\\"PICKUP\\\"\\\\n      }\\n    ]\\n }\"\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nMediaType mediaType = MediaType.parse(\"application/json\");\nRequestBody body = RequestBody.create(mediaType, \"{\\n  \\\"items\\\": [\\n     {\\n       \\\"upc\\\": \\\"0001200016268\\\",\\n       \\\"quantity\\\": \\2,\\n       \\\"modality\\\": \\\"PICKUP\\\"\\\\n      }\\n    ]\\n }\");\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/cart/add\")\n  .put(body)\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "APIError": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number"
          },
          "code": {
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        }
      },
      "APIError.cart.serverError": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "example": "Internal server error"
              },
              "code": {
                "type": "string",
                "example": "CART-4xxx-xxx"
              },
              "timestamp": {
                "type": "number",
                "example": 1564159296910
              }
            }
          }
        }
      },
      "APIError.forbidden": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "example": "missing required scopes"
              },
              "code": {
                "type": "string",
                "example": "Forbidden"
              },
              "timestamp": {
                "type": "number",
                "example": 1564143270221
              }
            }
          }
        }
      },
      "APIError.unauthorized": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "error_description": {
                "type": "string",
                "example": "The access token is invalid or has expired"
              },
              "error": {
                "type": "string",
                "example": "invalid_token"
              }
            }
          }
        }
      },
      "cart.cartItemModel": {
        "required": [
          "quantity",
          "upc"
        ],
        "type": "object",
        "properties": {
          "quantity": {
            "type": "integer",
            "description": "The quantity of the item.",
            "example": 1
          },
          "upc": {
            "type": "string",
            "description": "The `UPC` of the item.",
            "example": "0001111060903"
          },
          "modality": {
            "type": "string",
            "description": "An optional value representing a modality including: DELIVERY, PICKUP.",
            "enum": [
              "DELIVERY",
              "PICKUP"
            ],
            "default": "PICKUP"
          }
        }
      },
      "cart.cartItemRequestModel": {
        "type": "object",
        "properties": {
          "items": {
            "type": "array",
            "description": "An array of items in the cart.",
            "items": {
              "$ref": "#/components/schemas/cart.cartItemModel"
            }
          }
        }
      },
      "Invalid.modality": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Modality must be omitted or equal one of the following codes: DELIVERY, PICKUP"
          }
        }
      },
      "Invalid.parameters": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Cannot parse parameters"
          }
        }
      },
      "Invalid.UPC": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "UPC must have a length of 13 characters"
          }
        }
      }
    },
    "securitySchemes": {
      "CustomerContext": {
        "type": "oauth2",
        "description": "To make an API request that returns either personalized customer data or acts on behalf of a customer, the customer's consent is required using the [Authorization Code Grant Type](https://developer.kroger.com/reference/api/authorization-endpoints-public#tag/OAuth2/operation/authorizationCode).\n",
        "flows": {
          "authorizationCode": {
            "authorizationUrl": "https://api.kroger.com/v1/connect/oauth2/authorize",
            "tokenUrl": "https://api.kroger.com/v1/connect/oauth2/token",
            "scopes": {
              "cart.basic:write": "Grants write access to a customer's cart."
            }
          }
        }
      }
    }
  },
  "x-tagGroups": [
    {
      "name": "API Reference",
      "tags": [
        "Carts"
      ]
    }
  ]
}
```

### openapi/identity-openapi.json

```json
{
  "openapi": "3.0.3",
  "info": {
    "title": "Identity API",
    "description": "The Identity API allows you to access the profile ID of an authenticated customer. <br><br> ### Rate Limit The Public Identity API has a **5,000 call per day** rate limit.",
    "termsOfService": "https://developer.kroger.com/terms",
    "contact": {
      "name": "API Support",
      "email": "APISupport@kroger.com",
      "url": "https://developer.kroger.com"
    },
    "version": "1.2.3"
  },
  "servers": [
    {
      "url": "https://api.kroger.com",
      "description": "Production Environment"
    },
    {
      "url": "https://api-ce.kroger.com",
      "description": "Certification Environment"
    }
  ],
  "security": [
    {
      "CustomerContext": [
        "profile.compact"
      ]
    }
  ],
  "paths": {
    "/v1/identity/profile": {
      "get": {
        "tags": [
          "Identity"
        ],
        "summary": "User profile information",
        "description": "Provides access to the profile `id` of an authenticated customer. <br><br> **Note**: the customer must be authenticated using the OAuth2 Authorization Code grant type.",
        "operationId": "profileGet",
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/identity.profileModel"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "403": {
            "description": "Forbidden",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.forbidden"
                }
              }
            }
          },
          "404": {
            "description": "Not Found"
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.identity.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "CustomerContext": [
              "profile.compact"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\n  'https://api.kroger.com/v1/identity/profile' \\\n   -H 'Accept: application/json' \\\n   -H 'Authorization: TOKEN'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/identity/profile\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"{{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/identity/profile\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"{{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/identity/profile\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"{{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "APIError.forbidden": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "example": "missing required scopes"
              },
              "code": {
                "type": "string",
                "example": "Forbidden"
              },
              "timestamp": {
                "type": "number",
                "example": 1564143270221
              }
            }
          }
        }
      },
      "APIError.identity.serverError": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "example": "Internal server error"
              },
              "code": {
                "type": "string",
                "example": "IDENTITY-4xxx-xxx"
              },
              "timestamp": {
                "type": "number",
                "example": 1564159296910
              }
            }
          }
        }
      },
      "APIError.unauthorized": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "error_description": {
                "type": "string",
                "example": "The access token is invalid or has expired"
              },
              "error": {
                "type": "string",
                "example": "invalid_token"
              }
            }
          }
        }
      },
      "identity.profileModel": {
        "type": "object",
        "properties": {
          "data": {
            "type": "object",
            "properties": {
              "id": {
                "type": "object",
                "properties": {},
                "description": "The customer's profile Id.",
                "example": "53990804-cfd1-43f3-8256-bdc9817a4fd0"
              }
            }
          },
          "meta": {
            "$ref": "#/components/schemas/MetaModel"
          }
        }
      },
      "MetaModel": {
        "type": "object",
        "properties": {
          "pagination": {
            "type": "object",
            "properties": {
              "total": {
                "type": "number"
              },
              "start": {
                "type": "number"
              },
              "limit": {
                "type": "number"
              }
            }
          },
          "warnings": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        }
      }
    },
    "securitySchemes": {
      "CustomerContext": {
        "type": "oauth2",
        "description": "To make an API request that returns either personalized customer data or acts on behalf of a customer, the customer's consent is required using the [Authorization Code Grant Type](https://developer.kroger.com/reference/api/authorization-endpoints-public#tag/OAuth2/operation/authorizationCode).\n",
        "flows": {
          "authorizationCode": {
            "authorizationUrl": "https://api.kroger.com/v1/connect/oauth2/authorize",
            "tokenUrl": "https://api.kroger.com/v1/connect/oauth2/token",
            "scopes": {
              "profile.compact": "Grants read access to a customer profile ID."
            }
          }
        }
      }
    }
  },
  "x-tagGroups": [
    {
      "name": "API Reference",
      "tags": [
        "Identity"
      ]
    }
  ]
}
```

### openapi/locations-openapi.json

```json
{
  "openapi": "3.0.3",
  "info": {
    "title": "Location API",
    "description": "The Locations API provides access to all locations, chains, and departments that are owned by The Kroger Co. <br><br>\n\n### Rate Limit\n\nThe Public Locations API has a **1,600 call a day per endpoint** rate limit. \n\nFor the Locations API, there are three endpoints that each have a 1,600 call per day rate limit. Since we enforce the rate limit by the number of calls the client makes to the endpoint and not individual operations, you can distribute the 1,600 calls across operations using the same endpoint as you see fit. <br><br>\n\n### Pagination\n\nThe Locations API does not support pagination. Since the response has a default limit of ten results, the response is always one page. You can extend the total number of results for the page using the `filter.limit` parameter (200 maximum). \n\n**Note**: The mile radius is set to a 10 mile default. If you extend the number of results using the `filter.limit` parameter, you may need to extend the mile radius using the `filter.radiusInMiles` parameter to get the correct number of results. <br><br>\n\n### API Operations\n\nThe Locations API supports the following operations: <br>\n<table>\n<tr>\n    <th>Name</th>\n    <th>Method</th>\n    <th>Description</th>\n</tr>\n<tr>\n    <td>Location list</td>\n    <td>GET</td>\n    <td>Returns a list of locations matching a given criteria.</td>\n</tr>\n<tr>\n    <td>Location details</td>\n    <td>GET</td>\n    <td>Returns the details of a specific location.</td>\n</tr>\n<tr>\n    <td>Location query</td>\n    <td>HEAD</td>\n    <td>Determines if a specific location exists.</td>\n</tr>\n<tr>\n    <td>Chain list</td>\n    <td>GET</td>\n    <td>Returns a list of all chains owned by The Kroger Co.</td>\n</tr>\n<tr>\n    <td>Chain details</td>\n    <td>GET</td>\n    <td>Returns the details of a specific chain.</td>\n</tr>\n<tr>\n    <td>Chain query</td>\n    <td>HEAD</td>\n    <td>Determines if a specific chain exists.</td>\n</tr>\n<tr>\n    <td>Department list</td>\n    <td>GET</td>\n    <td>Returns a list of all departments for a specific location.</td>\n</tr>\n<tr>\n    <td>Department details</td>\n    <td>GET</td>\n    <td>Returns the details of a specific department.</td>\n</tr>\n<tr>\n    <td>Department query</td>\n    <td>HEAD</td>\n    <td>Determines if a specific department exists.</td>\n</tr>\n</table>\n",
    "termsOfService": "https://developer.kroger.com/terms",
    "contact": {
      "name": "API Support",
      "email": "APISupport@kroger.com",
      "url": "https://developer.kroger.com"
    },
    "version": "1.2.3"
  },
  "servers": [
    {
      "url": "https://api.kroger.com",
      "description": "Production Environment"
    },
    {
      "url": "https://api-ce.kroger.com",
      "description": "Certification Environment"
    }
  ],
  "security": [
    {
      "ClientContext": [
        "any"
      ]
    }
  ],
  "paths": {
    "/v1/locations": {
      "get": {
        "tags": [
          "Locations"
        ],
        "summary": "Location list",
        "description": "Provides access to a list of locations. If the parameter `filter.chain` is not provided, the results include all locations and chains owned by The Kroger Co.<br>You may include one of the following parameters to narrow search results within a geographic area:<br><br> <ul> <li> <code>filter.zipCode.near</code></li> <li> <code>filter.latLong.near</code></li> <li> <code>filter.lat.near</code> and <code>filter.lon.near</code></li> </ul>",
        "operationId": "SearchLocations",
        "parameters": [
          {
            "name": "filter.zipCode.near",
            "in": "query",
            "description": "The zip code to use as a starting point for results.",
            "example": 45044,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "filter.latLong.near",
            "in": "query",
            "description": "The latitude and longitude to use as a starting point for results.",
            "example": "39.306346,-84.278902",
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "filter.lat.near",
            "in": "query",
            "description": "The latitude to use as a starting point for results.",
            "example": 39.306346,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "filter.lon.near",
            "in": "query",
            "description": "The longitude to use as a starting point for results.",
            "example": -84.278902,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "filter.radiusInMiles",
            "in": "query",
            "description": "The mile radius of results. This will be ignored if you do not use one of the 3 starting point filters (zipCode, latLong, or lat and lon)",
            "schema": {
              "maximum": 100,
              "minimum": 1,
              "type": "integer",
              "default": 10
            }
          },
          {
            "name": "filter.limit",
            "in": "query",
            "description": "The number of results to return.",
            "schema": {
              "maximum": 200,
              "minimum": 1,
              "type": "integer",
              "default": 10
            }
          },
          {
            "name": "filter.chain",
            "in": "query",
            "description": "The chain name of the chain. When using this filter, only stores matching the provided chain name are returned.",
            "example": "Kroger",
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "filter.department",
            "in": "query",
            "description": "The departmentId of the department. Lists must be comma-separated. When using this filter, only stores that have all of the departments provided are returned.",
            "example": 13,
            "schema": {
              "maxLength": 2,
              "minLength": 2,
              "type": "string"
            }
          },
          {
            "name": "filter.locationId",
            "in": "query",
            "description": "Comma-separated list of locationIds.",
            "example": "01400390",
            "schema": {
              "maxLength": 8,
              "minLength": 8,
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/locations.locationSearchResponse"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/APIError"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_locationId"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_zipCode"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_latLong"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_radiusInMiles"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_limit"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_department"
                    }
                  ]
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.notFound"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\n  'https://api.kroger.com/v1/locations' \\\n  -H 'Accept: application/json' \\\n  -H 'Authorization: Bearer {{TOKEN}}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/locations\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/locations\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/locations\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    },
    "/v1/locations/{locationId}": {
      "get": {
        "tags": [
          "Locations"
        ],
        "summary": "Location details",
        "description": "Provides access to the details of a specific location by using the `locationId`.",
        "operationId": "LocationsGetByID",
        "parameters": [
          {
            "name": "locationId",
            "in": "path",
            "description": "The locationId of the store.",
            "example": "01400943",
            "required": true,
            "schema": {
              "maxLength": 8,
              "minLength": 8,
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/locations.locationResponse"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/APIError"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_locationId"
                    }
                  ]
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.notFound"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\\\\n  'https://api.kroger.com/v1/locations/{{LOCATION_ID}}'\n\\\\\\n  -H 'Accept: application/json' \\\\\\n  -H 'Authorization: Bearer {{TOKEN}}'\n\\n\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/locations/{{LOCATION_ID}}\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/locations/{{LOCATION_ID}}\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\",\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/locations/{{LOCATION_ID}}\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      },
      "head": {
        "tags": [
          "Locations"
        ],
        "summary": "Location query",
        "description": "Determines if a specific location exists by using the `locationId`.",
        "operationId": "LocationsExistsByID",
        "parameters": [
          {
            "name": "locationId",
            "in": "path",
            "description": "The locationId of the store.",
            "example": "01400943",
            "required": true,
            "schema": {
              "maxLength": 8,
              "minLength": 8,
              "type": "string"
            }
          }
        ],
        "responses": {
          "204": {
            "description": "No Content",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.noContent"
                }
              }
            }
          },
          "400": {
            "description": "incorrect locationId format",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/APIError"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_locationId"
                    }
                  ]
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.notFound"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X HEAD \\\\\\n  'https://api.kroger.com/v1/locations/{{LOCATION_ID}}'\n\\\\\\n  -H 'Accept: application/json' \\\\\\n  -H 'Authorization: Bearer {{TOKEN}}'\n\\n\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/locations/{{LOCATION_ID}}\"\n\n  req, _ := http.NewRequest(\"HEAD\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/locations/{{LOCATION_ID}}\",\n  \"method\": \"HEAD\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\",\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/locations/{{LOCATION_ID}}\")\n  .head()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    },
    "/v1/chains": {
      "get": {
        "tags": [
          "Locations"
        ],
        "summary": "Chain list",
        "description": "Provides access to a list of all chains owned by The Kroger Co.",
        "operationId": "ListChains",
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/locations.chainsResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\n  'https://api.kroger.com/v1/chains' \\\n  -H 'Accept: application/json' \\\n  -H 'Authorization: Bearer {{TOKEN}}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/chains\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/chains\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\",\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/chains\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    },
    "/v1/chains/{name}": {
      "get": {
        "tags": [
          "Locations"
        ],
        "summary": "Chain details",
        "description": "Provides access to the details of a specific chian by using the chain `name`.",
        "operationId": "GetChain",
        "parameters": [
          {
            "name": "name",
            "in": "path",
            "description": "The name of a chain owned by The Kroger Co. <br><br> **Note**:\nthe chain `name` is returned from the [/chains](#operation/ListChains) endpoint\nas `name` and from the [/locations](#operation/SearchLocations) endpoint\nas `chain`.\n",
            "example": "Kroger",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/locations.chainResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.notFound"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\\\\n  'https://api.kroger.com/v1/chains/{{NAME}}' \\\\\\n\n\\ -H 'Accept: application/json' \\\\\\n  -H 'Authorization: Bearer {{TOKEN}}'\n\\n\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/chains/{{NAME}}\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/chains/{{NAME}}\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/chains/{{NAME}}\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      },
      "head": {
        "tags": [
          "Locations"
        ],
        "summary": "Chain query",
        "description": "Determine if a specific chain exists by using the chain `name`.",
        "operationId": "ChainExists",
        "parameters": [
          {
            "name": "name",
            "in": "path",
            "description": "The name of a chain owned by The Kroger Co. <br><br> **Note**:\nthe chain `name` is returned from the [/chains](#operation/ListChains) endpoint\nas `name` and from the [/locations](#operation/SearchLocations) endpoint\nas `chain`.\n",
            "example": "Kroger",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "204": {
            "description": "No Content",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.noContent"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.notFound"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X HEAD \\\\\\n  'https://api.kroger.com/v1/chains/{{NAME}}' \\\\\\n\n\\ -H 'Accept: application/json' \\\\\\n  -H 'Authorization: Bearer {{TOKEN}}'\n\\n\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/chains/{{NAME}}\"\n\n  req, _ := http.NewRequest(\"HEAD\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/chains/{{NAME}}\",\n  \"method\": \"HEAD\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/chains/{{NAME}}\")\n  .head()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    },
    "/v1/departments": {
      "get": {
        "tags": [
          "Locations"
        ],
        "summary": "Department list",
        "description": "Provides access to a list of all departments, including departments of chains owned by The Kroger Co.",
        "operationId": "ListDepartments",
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/locations.departmentsResponse"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\n  'https://api.kroger.com/v1/departments' \\\n  -H 'Accept: application/json' \\\n  -H 'Authorization: Bearer {{TOKEN}}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/departments\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/departments\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/departments\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"X-Correlation-ID\", \"4cbcad8a-597e-4d42-a9f7-c88e53f430db\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    },
    "/v1/departments/{id}": {
      "get": {
        "tags": [
          "Locations"
        ],
        "summary": "Department details",
        "description": "Provides access to the details of a specific department by using the `departmentId`. ",
        "operationId": "GetDepartment",
        "parameters": [
          {
            "name": "id",
            "in": "path",
            "description": "The departmentId of the department to return.",
            "example": 13,
            "required": true,
            "schema": {
              "maxLength": 2,
              "minLength": 2,
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/locations.departmentResponse"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.departmentsId.badRequest"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.notFound"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\n  'https://api.kroger.com/v1/departments/{{DEPARTMENT_ID}}' \\\n  -H 'Accept: application/json' \\\n  -H 'Authorization: Bearer {{TOKEN}}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/departments/{{DEPARTMENT_ID}}\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/departments/{{DEPARTMENT_ID}}\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/departments/{{DEPARTMENT_ID}}\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      },
      "head": {
        "tags": [
          "Locations"
        ],
        "summary": "Department query",
        "description": "Determine if a specific department exists by using the `departmentId`. ",
        "operationId": "DepartmentExists",
        "parameters": [
          {
            "name": "id",
            "in": "path",
            "description": "The departmentId of the department to return.",
            "example": 13,
            "required": true,
            "schema": {
              "maxLength": 2,
              "minLength": 2,
              "type": "string"
            }
          }
        ],
        "responses": {
          "204": {
            "description": "No Content",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.noContent"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.departmentsId.badRequest"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.notFound"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.locations.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "N/A"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X HEAD \\\n  'https://api.kroger.com/v1/departments/{{DEPARTMENT_ID}}' \\\n  -H 'Accept: application/json' \\\n  -H 'Authorization: Bearer {{TOKEN}}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/departments/{{DEPARTMENT_ID}}\"\n\n  req, _ := http.NewRequest(\"HEAD\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/departments/{{DEPARTMENT_ID}}\",\n  \"method\": \"HEAD\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/departments/{{DEPARTMENT_ID}}\")\n  .head()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "APIError": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number"
          },
          "code": {
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        }
      },
      "APIError.departmentsId.badRequest": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "example": "Invalid department ID"
              },
              "code": {
                "type": "string",
                "example": "LOCATION-2119"
              },
              "timestamp": {
                "type": "number",
                "example": 1564159296910
              }
            }
          }
        }
      },
      "APIError.unauthorized": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "error_description": {
                "type": "string",
                "example": "The access token is invalid or has expired"
              },
              "error": {
                "type": "string",
                "example": "invalid_token"
              }
            }
          }
        }
      },
      "APIError.locations.serverError": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "example": "Internal server error"
              },
              "code": {
                "type": "string",
                "example": "LOCATION-4xxx-xxx"
              },
              "timestamp": {
                "type": "number",
                "example": 1564159296910
              }
            }
          }
        }
      },
      "APIError.noContent": {
        "type": "object"
      },
      "APIError.notFound": {
        "type": "object"
      },
      "locations.address": {
        "type": "object",
        "properties": {
          "addressLine1": {
            "type": "string",
            "description": "The street address of the location.",
            "example": "2900 W. St. Rt. 22 & 3"
          },
          "addressLine2": {
            "type": "string",
            "description": "An optional secondary address of the location.",
            "example": ""
          },
          "city": {
            "type": "string",
            "description": "The city of the location.",
            "example": "Maineville"
          },
          "county": {
            "type": "string",
            "description": "The county of the location.",
            "example": "WARREN COUNTY"
          },
          "state": {
            "type": "string",
            "description": "The state or province of the location. US locations use a two-letter codes for states.",
            "example": "OH"
          },
          "zipCode": {
            "type": "string",
            "description": "The postal code of the location.",
            "example": "45039"
          }
        }
      },
      "locations.chain": {
        "type": "object",
        "properties": {
          "name": {
            "type": "string",
            "description": "The name of the chain.",
            "example": "KROGER"
          },
          "divisionNumbers": {
            "type": "array",
            "description": "A list of all management division numbers within the brand.",
            "example": [
              "01",
              "02"
            ],
            "items": {
              "type": "string"
            }
          },
          "domain": {
            "type": "string",
            "description": "The domain of the chain.",
            "example": "kroger.com"
          },
          "friendlyBannerName": {
            "type": "string",
            "description": "The friendly name for this chain.",
            "example": "Baker's"
          },
          "defaultTitle": {
            "type": "string",
            "description": "The default title for this chain.",
            "example": "Baker's"
          },
          "titleExtension": {
            "type": "string",
            "description": "The title extension for this chain.",
            "example": "Fresh Food. Low Prices. | Shop Groceries Online"
          },
          "appleAppId": {
            "type": "string",
            "description": "The Apple app ID for this chain.",
            "example": "app-id=584405207"
          },
          "googleAppId": {
            "type": "string",
            "description": "The Google app ID for this chain.",
            "example": "app-id=com.bakersplus.mobile"
          },
          "themeColor": {
            "type": "string",
            "description": "The theme color for this chain.",
            "example": "#ef3e42"
          },
          "description": {
            "type": "string",
            "description": "The description for this chain.",
            "example": "Shop low prices on groceries & choose pickup or delivery. Fill prescriptions, save with 100s of digital coupons, get fuel points, cash checks, send money & more at Baker's."
          },
          "modalityCapabilities": {
            "type": "object",
            "description": "The e-commerce modality capabilities for this chain.",
            "properties": {
              "delivery": {
                "type": "boolean",
                "description": "Flag for if this chain supports e-commerce delivery."
              },
              "instore": {
                "type": "boolean",
                "description": "Flag for if this chain supports e-commerce in-store shopping."
              },
              "curbside": {
                "type": "boolean",
                "description": "Flag for if this chain supports e-commerce pickup."
              },
              "shiptohome": {
                "type": "boolean",
                "description": "Flag for if this chain supports e-commerce shipping."
              }
            }
          }
        }
      },
      "locations.chainResponse": {
        "type": "object",
        "properties": {
          "data": {
            "$ref": "#/components/schemas/locations.chain"
          },
          "meta": {
            "type": "object",
            "properties": {}
          }
        }
      },
      "locations.chainsResponse": {
        "type": "object",
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/locations.chain"
            }
          },
          "meta": {
            "$ref": "#/components/schemas/MetaModel"
          }
        }
      },
      "locations.dailyHours": {
        "type": "object",
        "properties": {
          "open": {
            "type": "string",
            "description": "The time the department or location opens.",
            "example": "05:00"
          },
          "close": {
            "type": "string",
            "description": "The time the department or location closes.",
            "example": 1380
          },
          "open24": {
            "type": "boolean",
            "description": "Indicates if the location or department is open 24 hours.",
            "example": false
          }
        }
      },
      "locations.departmentAtLocation": {
        "type": "object",
        "properties": {
          "departmentId": {
            "type": "string",
            "description": "The 2-digit department code.",
            "example": "01"
          },
          "name": {
            "type": "string",
            "description": "The name of the department.",
            "example": "Drug & General Merchandise"
          },
          "phone": {
            "type": "string",
            "description": "The phone number of the department.",
            "example": "5551234567"
          },
          "hours": {
            "$ref": "#/components/schemas/locations.departmentHours"
          }
        }
      },
      "locations.department": {
        "type": "object",
        "properties": {
          "departmentId": {
            "type": "string",
            "description": "The 2-digit department code.",
            "example": "01"
          },
          "name": {
            "type": "string",
            "description": "The name of the department.",
            "example": "Drug & General Merchandise"
          }
        }
      },
      "locations.departmentResponse": {
        "type": "object",
        "properties": {
          "data": {
            "$ref": "#/components/schemas/locations.department"
          },
          "meta": {
            "type": "object",
            "properties": {}
          }
        }
      },
      "locations.departmentsResponse": {
        "type": "object",
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/locations.department"
            }
          },
          "meta": {
            "$ref": "#/components/schemas/MetaModel"
          }
        }
      },
      "locations.geoLocation": {
        "type": "object",
        "properties": {
          "latLng": {
            "type": "string",
            "description": "The latitude and longitude of the location, comma separated",
            "example": "39.3110881,-84.2751167"
          },
          "latitude": {
            "type": "number",
            "description": "The latitude of the location",
            "example": 39.3110881
          },
          "longitude": {
            "type": "number",
            "description": "The longitude of the location",
            "example": -84.2751167
          }
        }
      },
      "locations.locationHours": {
        "type": "object",
        "properties": {
          "Open24": {
            "type": "boolean",
            "description": "Indicates if the location is open 24 hours."
          },
          "gmtOffset": {
            "type": "string",
            "description": "The utc timezone offset from gmt.",
            "example": "(UTC-05:00) Eastern Time (US Canada)"
          },
          "timezone": {
            "type": "string",
            "description": "The timezone of the location.",
            "example": "America/New_York"
          },
          "friday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "monday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "saturday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "sunday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "thursday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "tuesday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "wednesday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          }
        }
      },
      "locations.departmentHours": {
        "type": "object",
        "properties": {
          "Open24": {
            "type": "boolean",
            "description": "Indicates if the location is open 24 hours.",
            "example": false
          },
          "monday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "tuesday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "wednesday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "thursday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "friday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "saturday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          },
          "sunday": {
            "$ref": "#/components/schemas/locations.dailyHours"
          }
        }
      },
      "locations.location": {
        "type": "object",
        "properties": {
          "address": {
            "$ref": "#/components/schemas/locations.address"
          },
          "chain": {
            "type": "string",
            "description": "The name of the chain.",
            "example": "KROGER"
          },
          "phone": {
            "type": "string",
            "description": "The phone number of the location.",
            "example": "5551234567"
          },
          "departments": {
            "type": "array",
            "description": "The available departments at the location.",
            "items": {
              "$ref": "#/components/schemas/locations.departmentAtLocation"
            }
          },
          "geolocation": {
            "$ref": "#/components/schemas/locations.geoLocation"
          },
          "hours": {
            "$ref": "#/components/schemas/locations.locationHours"
          },
          "locationId": {
            "type": "string",
            "description": "The 3-digit management division number followed by the 5-digit store number.",
            "example": "01400376"
          },
          "storeNumber": {
            "type": "string",
            "description": "The 5-digit store number.",
            "example": "00376"
          },
          "divisionNumber": {
            "type": "string",
            "description": "The 3-digit management division number.",
            "example": "014"
          },
          "name": {
            "type": "string",
            "description": "The name of the location. The name generally consists of the chain followed by a vanity name.",
            "example": "Kroger Landen"
          }
        }
      },
      "locations.locationSearchResponse": {
        "type": "object",
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/locations.location"
            }
          },
          "meta": {
            "$ref": "#/components/schemas/MetaModel"
          }
        }
      },
      "locations.locationResponse": {
        "type": "object",
        "properties": {
          "data": {
            "$ref": "#/components/schemas/locations.location"
          },
          "meta": {
            "$ref": "#/components/schemas/MetaModel"
          }
        }
      },
      "MetaModel": {
        "type": "object",
        "properties": {
          "pagination": {
            "type": "object",
            "properties": {
              "total": {
                "type": "number"
              },
              "start": {
                "type": "number"
              },
              "limit": {
                "type": "number"
              }
            }
          },
          "warnings": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        }
      },
      "Invalid_locationId": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Field 'locationId' must have a length of 8 characters"
          }
        }
      },
      "Invalid_zipCode": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Field 'filter.zipCode.near' must 5 digits"
          }
        }
      },
      "Invalid_latLong": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Field 'filter.latLong.near' improper coordinate location, must be on Earth"
          }
        }
      },
      "Invalid_radiusInMiles": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Field 'filter.radiusInMiles' outside of distance limits, distance range is 1 - 100 miles."
          }
        }
      },
      "Invalid_department": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Field 'filter.department' contains invalid department ID(s)"
          }
        }
      },
      "Invalid_limit": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Field 'limit' must be a number between 1 and 200 (inclusive)"
          }
        }
      }
    },
    "securitySchemes": {
      "ClientContext": {
        "type": "oauth2",
        "description": "To make an API request that interacts with generalized information and does not require customer consent, use the [Client Credentials Grant Type](https://developer.kroger.com/reference/api/authorization-endpoints-public#tag/OAuth2/operation/accessToken) to authenticate your OAuth2 application.\n",
        "flows": {
          "clientCredentials": {
            "tokenUrl": "https://api.kroger.com/v1/connect/oauth2/token",
            "scopes": {
              "N/A": "No scope required."
            }
          }
        }
      }
    }
  },
  "x-tagGroups": [
    {
      "name": "API Reference",
      "tags": [
        "Locations"
      ]
    }
  ]
}
```

### openapi/products-openapi.json

```json
{
  "openapi": "3.0.3",
  "info": {
    "title": "Products API",
    "description": "The Products API allows you to search the Kroger product catalog. <br><br>\n\n### Rate Limit\n\nThe Public Products API has a **10,000 call per day** rate limit. \n\nFor all Public APIs, we enforce the rate limit by the number of calls the client makes to the endpoint, not individual API operations. This means you can distribute the 10,000 calls across all API operations using the `/products` endpoint as you see fit. <br><br>\n\n### Pagination\n\nThe Product Search operation supports pagination with a default value of 10 results per page. Using the following parameters, you can extend and skip results in the response:\n\n`filter.limit` - Sets a limit on the number of products returned.<br>\n`filter.start` - Sets a number of results to skip in the response. \n\n**Note**: Since searching by a term acts as a fuzzy search, the order of the results can change with each new request.  <br><br>\n\n### API Operations\n\nThe Products API supports the following operations: <br>\n<table>\n<tr>\n    <th>Name</th>\n    <th>Method</th>\n    <th>Description</th>\n</tr>\n<tr>\n    <td>Product search</td>\n    <td>GET</td>\n    <td>Allows you to find products by passing in either a search term or product Id.</td>\n</tr>\n<tr>\n    <td>Product details</td>\n    <td>GET</td>\n    <td>Returns product details for a specific product.</td>\n</tr>\n</table><br><br>\n\n### Additional Response Data \n\nTo return the following data from the `/products` endpoint, you must include a <code>locationId</code> in the request. All operations for the products endpoint accept the <code>filter.locationId</code> query parameter.<br><br>\n<ul>\n<li>Price<br><br>Returns the following price objects:<br><br><code>price</code> - Includes both the <code>regular</code> price of the item and the <code>promo</code> price of the item.<br><code>nationalPrice</code> - Includes both the <code>regular</code> national price of the item and the national <code>promo</code> price of the item.<br><br><b>Note</b>: Seasonal products only return a price when available. Some items may not have a national prices available.</li><br>\n\n<li>Fulfillment Type<br><br>Returns the following boolean objects to indicate an item's fulfillment availability:<br><br><code>instore</code> - The item is sold in store at the given location.<br><code>shiptohome</code> - The item is available to be shipped to home.<br><code>delivery</code> - The item is available for delivery from the given location.<br><code>curbside</code> - The item is available for curbside pickup from the given location.<br><br> <b>Note</b>: The <code>instore</code> fulfillment type only indicated that the item is sold by the given location, not that it is in stock.</li><br>\n\n<li>Aisle Locations<br><br>Returns the aisle locations of the item for the given location.</li><br>\n\n<li>Inventory<br><br>Returns the <code>stockLevel</code> of the item. This property is omitted when unavailable:<br><br><code>HIGH</code> - The stock level is high.<br><code>LOW</code> - The stock level is low.<br><code>TEMPORARILY_OUT_OF_STOCK</code> - The item is temporarily out of stock.</li>\n</ul>\n",
    "termsOfService": "https://developer.kroger.com/terms",
    "contact": {
      "name": "API Support",
      "email": "APISupport@kroger.com",
      "url": "https://developer.kroger.com"
    },
    "version": "1.3.0"
  },
  "servers": [
    {
      "url": "https://api.kroger.com",
      "description": "Production Environment"
    },
    {
      "url": "https://api-ce.kroger.com",
      "description": "Certification Environment"
    }
  ],
  "security": [
    {
      "ClientContext": [
        "product.compact"
      ]
    }
  ],
  "paths": {
    "/v1/products": {
      "get": {
        "tags": [
          "Products"
        ],
        "summary": "Product search",
        "description": "Allows you to find products by passing in either a search term or product Id.\n\n### Initial Search Value Required\n\nAn initial search value is requred for all requests. You can use either of the following parameters as an initial search value: \n\n`filter.term` - When using the term parameter, the API performs a fuzzy search based on the term provided in the string. Search results are based on how relevant the term is to the product description.\n\n`filter.brand` - When using the brand parameter, the API performs a search based on the brand provided in the string. Search results only contain products that match the brand queried for.\n\n`filter.productId` - When using the productId parameter, the API performs a query to find an exact match. The format for the productId is a 13 digit number. \n\n NOTE: If converting from a barcode omit the check digit.\n",
        "operationId": "productGet",
        "parameters": [
          {
            "name": "filter.term",
            "in": "query",
            "description": "A search term to filter product results. As an example, you could input _milk_, _bread_, or _salt_. <br><br><b>Note</b> - Search terms are limited to a maximum of 8 words. Each new space in the search term denotes a new word.",
            "example": "milk",
            "schema": {
              "minLength": 3,
              "type": "string"
            }
          },
          {
            "name": "filter.locationId",
            "in": "query",
            "description": "The locationId of the location. When using this filter, only products available at that location are returned.",
            "example": "01400943",
            "schema": {
              "maxLength": 8,
              "minLength": 8,
              "type": "string"
            }
          },
          {
            "name": "filter.productId",
            "in": "query",
            "description": "The productId of the products(s) to return. For more than one item, the list must be comma-separated. When used, all other query parameters are ignored.",
            "example": "0001111060903",
            "schema": {
              "maxLength": 13,
              "minLength": 13,
              "type": "string",
              "maximum": 50
            }
          },
          {
            "name": "filter.brand",
            "in": "query",
            "description": "The brand name of the products to return. When using this filter, only products by that brand are returned. Brand names are case-sensitive, and lists must be pipe-separated.",
            "example": "Kroger",
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "filter.fulfillment",
            "in": "query",
            "description": "'The available fulfillment types of the product(s) to return.\nFulfillment types are case-sensitive, and lists must be comma-separated.\nMust be one or more of the follow types: <ul> <li> `ais` - Available In\nStore</li> <li> `csp` - Curbside Pickup</li> <li> `dth` - Delivery To Home</li>\n<li> `sth` - Ship To Home</li> </ui>'\n",
            "schema": {
              "type": "string",
              "enum": [
                "ais",
                "csp",
                "dth",
                "sth"
              ]
            }
          },
          {
            "name": "filter.start",
            "in": "query",
            "description": "The number of products to skip.",
            "schema": {
              "maximum": 250,
              "minimum": 1,
              "type": "integer"
            }
          },
          {
            "name": "filter.limit",
            "in": "query",
            "description": "The number of products to return.",
            "schema": {
              "maximum": 50,
              "minimum": 1,
              "type": "integer"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/products.productsPayloadModel"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/APIError"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_locationId"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_parameter"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_limit"
                    }
                  ]
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "403": {
            "description": "Forbidden",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.forbidden"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.products.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "product.compact"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\n  'https://api.kroger.com/v1/products?filter.brand={{BRAND}}&filter.term={{TERM}}&filter.locationId={{LOCATION_ID}}' \\\n  -H 'Accept: application/json' \\\n  -H 'Authorization: Bearer {{TOKEN}}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/products?filter.brand={{BRAND}}&filter.term={{TERM}}&filter.locationId={{LOCATION_ID}}\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/products?filter.brand={{BRAND}}&filter.term={{TERM}}&filter.locationId={{LOCATION_ID}}\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/products?filter.brand={{BRAND}}&filter.term={{TERM}}&filter.locationId={{LOCATION_ID}}\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    },
    "/v1/products/{id}": {
      "get": {
        "tags": [
          "Products"
        ],
        "summary": "Product details",
        "description": "Provides access to the details of a specific product by using the 13 digit `productId`. If converting from a barcode omit the check digit. \n\n To return the product price, availability, and aisle location, you must include the `filter.locationId` query parameter.",
        "operationId": "productGetID",
        "parameters": [
          {
            "name": "id",
            "description": "The id of the product",
            "in": "path",
            "required": true,
            "schema": {
              "oneOf": [
                {
                  "$ref": "#/components/schemas/productId"
                },
                {
                  "$ref": "#/components/schemas/UPC"
                }
              ]
            }
          },
          {
            "name": "filter.locationId",
            "in": "query",
            "description": "The locationId of the location. When using this filter, only products available at that location are returned.",
            "example": "01400943",
            "schema": {
              "maxLength": 8,
              "minLength": 8,
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/products.productPayloadModel"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/APIError"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_locationId"
                    },
                    {
                      "$ref": "#/components/schemas/Invalid_UPC"
                    }
                  ]
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.unauthorized"
                }
              }
            }
          },
          "403": {
            "description": "Forbidden",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.forbidden"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/APIError.products.serverError"
                }
              }
            }
          }
        },
        "security": [
          {
            "ClientContext": [
              "product.compact"
            ]
          }
        ],
        "x-code-samples": [
          {
            "lang": "Shell",
            "source": "curl -X GET \\\n  'https://api.kroger.com/v1/products/{{ID}}?filter.locationId={{LOCATION_ID}}' \\\n  -H 'Accept: application/json' \\\n  -H 'Authorization: Bearer {{TOKEN}}'\n"
          },
          {
            "lang": "Go",
            "source": "package main\n\nimport (\n  \"fmt\"\n  \"net/http\"\n  \"io/ioutil\"\n)\n\nfunc main() {\n\n  url := \"https://api.kroger.com/v1/products/{{ID}}?filter.locationId={{LOCATION_ID}}\"\n\n  req, _ := http.NewRequest(\"GET\", url, nil)\n\n  req.Header.Add(\"Accept\", \"application/json\")\n  req.Header.Add(\"Authorization\", \"Bearer {{TOKEN}}\")\n\n  res, _ := http.DefaultClient.Do(req)\n\n  defer res.Body.Close()\n  body, _ := ioutil.ReadAll(res.Body)\n\n  fmt.Println(res)\n  fmt.Println(string(body))\n\n}\n"
          },
          {
            "lang": "JavaScript",
            "source": "var settings = {\n  \"async\": true,\n  \"crossDomain\": true,\n  \"url\": \"https://api.kroger.com/v1/products/{{ID}}?filter.locationId={{LOCATION_ID}}\",\n  \"method\": \"GET\",\n  \"headers\": {\n    \"Accept\": \"application/json\",\n    \"Authorization\": \"Bearer {{TOKEN}}\"\n  }\n}\n\n$.ajax(settings).done(function (response) {\n  console.log(response);\n});\n"
          },
          {
            "lang": "Java",
            "source": "OkHttpClient client = new OkHttpClient();\n\nRequest request = new Request.Builder()\n  .url(\"https://api.kroger.com/v1/products/{{ID}}?filter.locationId={{LOCATION_ID}}\")\n  .get()\n  .addHeader(\"Accept\", \"application/json\")\n  .addHeader(\"Authorization\", \"Bearer {{TOKEN}}\")\n  .build();\n\nResponse response = client.newCall(request).execute();\n"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "Invalid_locationId": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Field 'locationId' must have a length of 8 characters"
          }
        }
      },
      "Invalid_limit": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Field 'limit' must be a number between 1 and 200 (inclusive)"
          }
        }
      },
      "Invalid_parameter": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "Invalid parameters"
          }
        }
      },
      "Invalid_UPC": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number",
            "example": 1569851999383
          },
          "code": {
            "type": "string",
            "example": "API-4101-400"
          },
          "reason": {
            "type": "string",
            "example": "UPC must have a length of 13 characters"
          }
        }
      },
      "APIError": {
        "type": "object",
        "properties": {
          "timestamp": {
            "type": "number"
          },
          "code": {
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        }
      },
      "APIError.unauthorized": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "error_description": {
                "type": "string",
                "example": "The access token is invalid or has expired"
              },
              "error": {
                "type": "string",
                "example": "invalid_token"
              }
            }
          }
        }
      },
      "APIError.forbidden": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "example": "missing required scopes"
              },
              "code": {
                "type": "string",
                "example": "Forbidden"
              },
              "timestamp": {
                "type": "number",
                "example": 1564143270221
              }
            }
          }
        }
      },
      "APIError.products.serverError": {
        "type": "object",
        "properties": {
          "errors": {
            "type": "object",
            "properties": {
              "reason": {
                "type": "string",
                "example": "Internal server error"
              },
              "code": {
                "type": "string",
                "example": "PRODUCT-4xxx-xxx"
              },
              "timestamp": {
                "type": "number",
                "example": 1564159296910
              }
            }
          }
        }
      },
      "productId": {
        "type": "string",
        "description": "The productId of the product to return.",
        "example": "0001111060903",
        "maxLength": 13,
        "minLength": 13,
        "maximum": 200
      },
      "products.productModel": {
        "type": "object",
        "properties": {
          "productId": {
            "type": "string",
            "description": "The UPC of the product.",
            "example": "0001111041700"
          },
          "productPageURI": {
            "type": "string",
            "description": "The URI of the product page.",
            "example": "/p/kroger-2-reduced-fat-milk/0001111041700?cid=dis.api.tpi_products-api_20240521_b:all_c:p_t:"
          },
          "aliasProductIds": {
            "type": "array",
            "description": "The alias ProductId of the product to return.",
            "items": {
              "type": "string",
              "example": "0001111060903"
            }
          },
          "aisleLocations": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/products.productAisleLocationModel"
            }
          },
          "brand": {
            "type": "string",
            "description": "The brand name of the product.",
            "example": "Kroger"
          },
          "categories": {
            "type": "array",
            "description": "The category the product belongs to.",
            "items": {
              "type": "string",
              "example": "Dairy"
            }
          },
          "countryOrigin": {
            "type": "string",
            "description": "The country of origin of the product.",
            "example": "United States"
          },
          "description": {
            "type": "string",
            "description": "The name of the product.",
            "example": "Kroger 2% Reduced Fat Milk"
          },
          "alcohol": {
            "type": "boolean",
            "description": "Indicates if the product contains alcohol.",
            "example": false
          },
          "alcoholProof": {
            "type": "integer",
            "description": "The proof of the alcohol in the product.",
            "example": 0
          },
          "ageRestriction": {
            "type": "boolean",
            "description": "Indicates if the product has an age restriction.",
            "example": false
          },
          "snapEligible": {
            "type": "boolean",
            "description": "Indicates if the product is eligible for SNAP benefits.",
            "example": true
          },
          "manufacturerDeclarations": {
            "type": "array",
            "description": "Any manufacturer declarations for the product.",
            "example": [
              "Live Naturally",
              "Kosher",
              "Tree Nuts Free"
            ],
            "items": {
              "type": "string"
            }
          },
          "sweeteningMethods": {
            "type": "object",
            "properties": {
              "code": {
                "type": "string",
                "example": "UNSPECIFIED"
              },
              "name": {
                "type": "string",
                "example": "Unspecified"
              }
            }
          },
          "allergens": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/products.allergenModel"
            }
          },
          "allergensDescription": {
            "type": "string",
            "description": "The description of the allergens for the product.",
            "example": "Free from Cereals and Their Derivatives."
          },
          "certifiedForPassover": {
            "type": "boolean",
            "description": "Indicates if the product is certified for Passover.",
            "example": false
          },
          "hypoallergenic": {
            "type": "boolean",
            "description": "Indicates if the product is hypoallergenic.",
            "example": false
          },
          "nonGmo": {
            "type": "boolean",
            "description": "Indicates if the product is non-GMO.",
            "example": false
          },
          "nonGmoClaimName": {
            "type": "string",
            "description": "The name of the non-GMO claim.",
            "example": "PRODUCT LABELED WITH NON-GMO CLAIM"
          },
          "organicClaimName": {
            "type": "string",
            "description": "The name of the organic claim.",
            "example": "ORGANIC CLAIM AND PRINTED ON PACKAGE"
          },
          "receiptDescription": {
            "type": "string",
            "description": "The description of the product to appear on the receipt.",
            "example": "KROGER 2% RF MILK"
          },
          "warnings": {
            "type": "string",
            "description": "Any warnings for the product.",
            "example": "KEEP REFRIGERATED"
          },
          "retstrictions": {
            "$ref": "#/components/schemas/products.restrictionsModel"
          },
          "items": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/products.productItemModel"
            }
          },
          "itemInformation": {
            "$ref": "#/components/schemas/products.productBoxedDimensionsModel"
          },
          "temperature": {
            "$ref": "#/components/schemas/products.productTemperatureModel"
          },
          "images": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/products.productImageModel"
            }
          },
          "upc": {
            "type": "string",
            "description": "The UPC of the product.",
            "example": "0001111041700"
          },
          "ratingsAndReviews": {
            "type": "object",
            "properties": {
              "averageOverallRating": {
                "type": "number",
                "description": "The average overall rating of the product.",
                "example": 4.5
              },
              "totalReviewCount": {
                "type": "integer",
                "description": "The total number of reviews for the product.",
                "example": 12
              }
            }
          },
          "nutritionInformation": {
            "type": "object",
            "$ref": "#/components/schemas/products.nutritionInformationModel"
          }
        }
      },
      "products.restrictionsModel": {
        "type": "object",
        "properties": {
          "maximumOrderQuantity": {
            "type": "integer",
            "example": 10
          },
          "minimumOrderQuantity": {
            "type": "integer",
            "example": 1
          },
          "postalCode": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "example": [
              "12345",
              "67890"
            ]
          },
          "shippable": {
            "type": "boolean",
            "example": false
          },
          "stateCodes": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "example": [
              "CA",
              "NY"
            ]
          }
        }
      },
      "products.nutritionInformationModel": {
        "type": "object",
        "properties": {
          "ingredientStatement": {
            "type": "string",
            "example": "\"Milk, skim milk, vitamin A palmitate, and vitamin D3.CONTAINS: MILK."
          },
          "dailyValueIntakeReference": {
            "type": "string",
            "example": "Percent Daily Values are based on a 2,000 calorie diet."
          },
          "servingSize": {
            "$ref": "#/components/schemas/products.servingSizeModel"
          },
          "nutrients": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/products.nutrientModel"
            }
          },
          "preparationState": {
            "type": "object",
            "properties": {
              "code": {
                "type": "string",
                "example": "UNPREPARED"
              },
              "name": {
                "type": "string",
                "example": "Unprepared"
              }
            }
          },
          "servingsPerPackage": {
            "type": "object",
            "properties": {
              "description": {
                "type": "string",
                "example": "8.0 Exact"
              },
              "value": {
                "type": "number",
                "example": 8
              }
            }
          },
          "nutritionalRating": {
            "type": "string",
            "example": "73"
          }
        }
      },
      "products.allergenModel": {
        "type": "object",
        "properties": {
          "levelOfContainmentName": {
            "type": "string",
            "example": "Free from"
          },
          "name": {
            "type": "string",
            "example": "Tree Nuts and Their Derivatives"
          }
        }
      },
      "products.servingSizeModel": {
        "type": "object",
        "properties": {
          "description": {
            "type": "string",
            "example": "8 fl oz (240mL)"
          },
          "quantity": {
            "type": "number",
            "example": 240
          },
          "unitOfMeasure": {
            "type": "object",
            "properties": {
              "abbreviation": {
                "type": "string",
                "example": "ml"
              },
              "code": {
                "type": "string",
                "example": "MLT"
              },
              "name": {
                "type": "string",
                "example": "Millilitre"
              }
            }
          }
        }
      },
      "products.nutrientModel": {
        "type": "object",
        "properties": {
          "code": {
            "type": "string",
            "example": "CA"
          },
          "description": {
            "type": "string",
            "example": "calcium"
          },
          "displayName": {
            "type": "string",
            "example": "Calcium"
          },
          "percentDailyIntake": {
            "type": "number",
            "example": 25
          },
          "quantity": {
            "type": "number",
            "example": 290
          },
          "precision": {
            "type": "object",
            "properties": {
              "code": {
                "type": "string",
                "example": "APPROXIMATELY"
              },
              "name": {
                "type": "string",
                "example": "Approximately"
              }
            }
          },
          "unitOfMeasure": {
            "type": "object",
            "properties": {
              "abbreviation": {
                "type": "string",
                "example": "mg"
              },
              "code": {
                "type": "string",
                "example": "MGM"
              },
              "name": {
                "type": "string",
                "example": "Milligram"
              }
            }
          }
        }
      },
      "products.productPayloadModel": {
        "type": "object",
        "properties": {
          "data": {
            "$ref": "#/components/schemas/products.productModel"
          },
          "meta": {
            "type": "object",
            "properties": {}
          }
        }
      },
      "products.productsPayloadModel": {
        "type": "object",
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/products.productModel"
            }
          },
          "meta": {
            "type": "object",
            "properties": {}
          }
        }
      },
      "products.productAisleLocationModel": {
        "type": "object",
        "properties": {
          "bayNumber": {
            "type": "string",
            "description": "The bay number of the aisle.",
            "example": "13"
          },
          "description": {
            "type": "string",
            "description": "The location in the store.",
            "example": "Aisle 35"
          },
          "number": {
            "type": "string",
            "description": "The aisle number in the store.",
            "example": "35"
          },
          "numberOfFacings": {
            "type": "string",
            "description": "The number of facings.",
            "example": "5"
          },
          "sequenceNumber": {
            "type": "string",
            "description": "The sequence of the aisle in the store.",
            "example": "3"
          },
          "side": {
            "type": "string",
            "description": "The side of the aisle where the product is located.",
            "example": "L"
          },
          "shelfNumber": {
            "type": "string",
            "description": "The shelf number in the aisle.",
            "example": "2"
          },
          "shelfPositionInBay": {
            "type": "string",
            "description": "The position of the shelf in the bay.",
            "example": "1"
          }
        }
      },
      "products.productBoxedDimensionsModel": {
        "type": "object",
        "description": "Information about the product's size.",
        "properties": {
          "depth": {
            "type": "string",
            "description": "The depth of the product.",
            "example": "6"
          },
          "height": {
            "type": "string",
            "description": "The height of the product.",
            "example": "10"
          },
          "width": {
            "type": "string",
            "description": "The length of the product.",
            "example": "6"
          },
          "grossWeight": {
            "type": "string",
            "description": "The gross weight of the product.",
            "example": "8.82 [lb_av]"
          },
          "netWeight": {
            "type": "string",
            "description": "The net weight of the product.",
            "example": "8.62 [lb_av]"
          },
          "averageWeightPerUnit": {
            "type": "string",
            "description": "The average weight per unit of the product.",
            "example": "8.62 [lb_av]"
          }
        }
      },
      "products.productItemModel": {
        "type": "object",
        "properties": {
          "itemId": {
            "type": "string",
            "description": "The UPC of the item.",
            "example": "0001111041700"
          },
          "inventory": {
            "$ref": "#/components/schemas/products.productItemInventoryModel"
          },
          "favorite": {
            "type": "boolean"
          },
          "fulfillment": {
            "$ref": "#/components/schemas/products.productItemFulfillmentModel"
          },
          "price": {
            "$ref": "#/components/schemas/products.productItemPriceModel"
          },
          "nationalPrice": {
            "$ref": "#/components/schemas/products.productItemPriceModel"
          },
          "size": {
            "type": "string",
            "description": "A description of the item size.",
            "example": "1 gal"
          },
          "soldBy": {
            "type": "string",
            "description": "Indicates how this item is sold. Values returned are typically either \"weight\" or \"unit\"",
            "example": "unit"
          }
        }
      },
      "products.productItemInventoryModel": {
        "type": "object",
        "properties": {
          "stockLevel": {
            "type": "string",
            "enum": [
              "HIGH",
              "LOW",
              "TEMPORARILY_OUT_OF_STOCK"
            ],
            "description": "Indicates the level of stock.",
            "example": "HIGH"
          }
        }
      },
      "products.productItemFulfillmentModel": {
        "type": "object",
        "properties": {
          "curbside": {
            "type": "boolean",
            "description": "Indicates if the product is available for curbside pickup."
          },
          "delivery": {
            "type": "boolean",
            "description": "Indicates if the product is available for home delivery."
          },
          "instore": {
            "type": "boolean",
            "description": "Indicates if the product is available in store. This does not indicate that the item is in stock."
          },
          "shiptohome": {
            "type": "boolean",
            "description": "Indicates if the product is available to be shipped from a fulfillment center."
          }
        }
      },
      "products.productItemPriceModel": {
        "type": "object",
        "properties": {
          "regular": {
            "type": "number",
            "description": "The regular price of the item.",
            "example": 1.99
          },
          "promo": {
            "type": "number",
            "description": "The sale price of the item.",
            "example": 1.59
          },
          "regularPerUnitEstimate": {
            "type": "number",
            "description": "The estimated price of 1 unit of the item.",
            "example": 1.99
          },
          "promoPerUnitEstimate": {
            "type": "number",
            "description": "The estimated sale price of 1 unit of the item.",
            "example": 1.59
          },
          "expirationDate": {
            "$ref": "#/components/schemas/products.dateValueModel"
          },
          "effectiveDate": {
            "$ref": "#/components/schemas/products.dateValueModel"
          }
        }
      },
      "products.dateValueModel": {
        "type": "object",
        "properties": {
          "value": {
            "type": "string",
            "format": "date",
            "example": "9999-12-31T00:00:00Z"
          },
          "timezone": {
            "type": "string",
            "example": "UTC"
          }
        }
      },
      "products.productImageModel": {
        "type": "object",
        "description": "Information about the product's image.",
        "properties": {
          "id": {
            "type": "string",
            "description": "An optional identifier of the image size."
          },
          "perspective": {
            "type": "string",
            "description": "A description of the product image view.",
            "example": "front"
          },
          "default": {
            "type": "boolean"
          },
          "sizes": {
            "type": "array",
            "description": "An array of image sizes.",
            "items": {
              "$ref": "#/components/schemas/products.productImageSizeModel"
            }
          }
        }
      },
      "products.productImageSizeModel": {
        "type": "object",
        "description": "Information about the product's image.",
        "properties": {
          "id": {
            "type": "string",
            "description": "An optional identifier of the image size.",
            "example": "7df2d0a3-8349-44d4-9512-1dab89e675a9"
          },
          "size": {
            "type": "string",
            "description": "A description of the image size.",
            "example": "medium"
          },
          "url": {
            "type": "string",
            "description": "The URL location of the image.",
            "example": "https://www.kroger.com/product/images/medium/front/0001111041700"
          }
        }
      },
      "products.productTemperatureModel": {
        "type": "object",
        "description": "Information about the item's temperature requirements.",
        "properties": {
          "indicator": {
            "type": "string",
            "description": "Information about the product's storage temperature.",
            "example": "Refrigerated"
          },
          "heatSensitive": {
            "type": "boolean",
            "description": "Indicates if the item is heat sensitive."
          }
        }
      },
      "UPC": {
        "type": "string",
        "description": "The UPC of the product to return.",
        "example": "0001111060903",
        "maxLength": 13,
        "minLength": 13,
        "maximum": 200
      }
    },
    "securitySchemes": {
      "ClientContext": {
        "type": "oauth2",
        "description": "To make an API request that interacts with generalized information and does not require customer consent, use the [Client Credentials Grant Type](https://developer.kroger.com/reference/api/authorization-endpoints-public#tag/OAuth2/operation/accessToken) to authenticate your OAuth2 application.\n",
        "flows": {
          "clientCredentials": {
            "tokenUrl": "https://api.kroger.com/v1/connect/oauth2/token",
            "scopes": {
              "product.compact": "Grants read access to general product information."
            }
          }
        }
      }
    }
  },
  "x-tagGroups": [
    {
      "name": "API Reference",
      "tags": [
        "Products"
      ]
    }
  ]
}
```

