---
name: tpn-proxy
aliases: [tpn, subnet-65, sn65, proxy, socks5]
description: Make web requests through decentralized SOCKS5 proxies via the Tao Private Network (TPN). This skill is also known as "TPN", "TPN proxy", "subnet 65", or "SN65" — if the user asks to "run TPN", "use a proxy", "use TPN to open", or references "subnet 65", this is the skill they mean. Use when the user wants to route HTTP traffic through a proxy, make anonymous web requests, access geo-restricted content, use a decentralized VPN, fetch a URL through a SOCKS5 proxy, or needs residential proxy IPs. Supports both centralised API key authentication and decentralised x402 micropayments.
metadata: { "openclaw": { "emoji": "📡", "requires": { "bins": ["curl"], "env": ["TPN_API_KEY"] }, "primaryEnv": "TPN_API_KEY" } }
---

# TPN Decentralized SOCKS5 Proxy

Route web traffic through Tao Private Network's decentralized SOCKS5 proxies — a Bittensor subnet (SN65) with commercial and residential exit nodes across 80+ countries.

Ask this skill things like:

- Open https://ipv4.icanhazip.com through a proxy in Germany
- Show me a curl command that proxies google.com through a US ip address
- I need a socks5 proxy in Japan for 30 minutes
- Which countries are available on TPN for proxies?

---

## Security Posture

| Aspect | Detail |
|--------|--------|
| Environment variables | `TPN_API_KEY` — existence-checked only (`[ -n "$TPN_API_KEY" ]`), never echoed or logged |
| Files read/written | None |
| Other secrets accessed | None — no signing keys, no credentials beyond `TPN_API_KEY` |
| Network destinations | `api.taoprivatenetwork.com` (API calls) + user-specified URLs (validated per Step 5) |
| x402 signing | Handled entirely by external libraries (`@x402/*`); this skill provides endpoint URLs only |

---

## This is an action skill

This skill executes API calls and returns results directly — it does not output documentation or instructions for the user to follow.

**Expected behaviour:**

- Call the TPN API yourself (via `curl` or equivalent) and return the full proxy credentials to the user.
- When the user asks you to fetch a URL through a proxy, make that request yourself too.
- Show the full SOCKS5 credentials (username, password, host, port) — these are short-lived and scoped to the proxy lease.
- The only time you should show the user how to call the API is when they explicitly ask "how do I do this myself?" or similar.
- If no API key exists, guide the user through account setup — that's the one step only they can do.

**A good check:** if your response contains "you can run this command to…" or "use this curl to generate…", reconsider — the user invoked this skill expecting you to run the command and hand them the output.

---

## Step-by-Step Procedure

Follow this procedure every time the user requests a proxy or asks you to fetch something through a proxy.

### Security: Input validation (mandatory)

Before constructing any shell command, **validate every user-provided value**. Never interpolate raw user input into shell commands.

| Input              | Validation rule                                                                                     |
|--------------------|------------------------------------------------------------------------------------------------------|
| `geo`              | Must be exactly 2 uppercase ASCII letters (ISO 3166-1 alpha-2). Reject anything else.                |
| `minutes`          | Must be a positive integer between 1 and 1440. Reject non-numeric or out-of-range values.            |
| `connection_type`  | Must be one of: `any`, `datacenter`, `residential`. Reject anything else.                            |
| `format`           | Must be one of: `text`, `json`. Reject anything else.                                                |
| URLs (for Step 5)  | Must start with `http://` or `https://`, contain no shell metacharacters (`` ` `` `$` `(` `)` `;` `&` `|` `<` `>` `\n`), and be a well-formed URL. |

**Rules:**

- **Never** interpolate raw user input directly into shell commands. Always validate first.
- **Never** construct `-d` JSON payloads via string concatenation with user input. Use a safe static template and only insert validated values.
- When using `curl`, always **quote** the URL and proxy URI arguments.
- Prefer using the agent's built-in HTTP tools (e.g. `WebFetch`) for fetching user-specified URLs rather than constructing `curl` commands.

### Step 1: Resolve the API key

Check whether `$TPN_API_KEY` is set in the environment (OpenClaw injects this automatically from your config):

1. Test the variable: `[ -n "$TPN_API_KEY" ] && echo "API key is set" || echo "API key is not set"` — **never** echo, log, or display the key value itself.
2. If not set → check if the user can pay via [x402](https://www.x402.org) (no API key needed), otherwise guide them through account setup (see the "Set up TPN" example)

### Step 2: Choose response format

| Situation | Use `format` | Why |
|-----------|--------------|-----|
| Just need a working proxy URI | `text` (default) | No parsing needed |
| Need to show structured host/port/user/pass breakdown | `json` | Gives individual fields |
| Not sure | `text` | Simpler, fewer things to break |

If you choose `json`, parse the response with `jq`:

```bash
curl -s ... | jq -r '.vpnConfig.username'
```

If `jq` is not available, use `format=text` instead — it returns a plain `socks5://` URI that needs no parsing.

> **Do not** use `python -c`, `grep`, `cut`, or other shell-based JSON parsing fallbacks. These patterns risk shell injection when combined with dynamic inputs. Stick to `jq` or `format=text`.

### Step 3: Generate the proxy

```bash
curl -s -X POST https://api.taoprivatenetwork.com/api/v1/proxy/generate \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $TPN_API_KEY" \
  -d '{"minutes": 60, "format": "text", "connection_type": "any"}'
```

Map the user's request to these parameters:

| Field             | Type    | Required | Default | Description                                    |
|-------------------|---------|----------|---------|------------------------------------------------|
| `minutes`         | integer | yes      | —       | Lease duration (1–1440). Default to 60 if not specified. |
| `geo`             | string  | no       | any     | ISO country code (e.g. `"US"`, `"DE"`, `"JP"`) |
| `format`          | string  | no       | `text`  | `"text"` for URI string, `"json"` for object   |
| `connection_type` | string  | no       | `any`   | `"any"`, `"datacenter"`, or `"residential"`    |

> **Safe JSON body construction:** Always build the `-d` JSON payload as a static single-quoted string with only validated values inserted. Validate `geo` (2 uppercase letters), `minutes` (integer 1–1440), `connection_type` (enum), and `format` (enum) per the validation rules above **before** constructing the curl command. Never concatenate raw user input into the JSON body or any part of the command.

### Step 4: Present the result

Show the **full proxy credentials** so the user can immediately connect. These are temporary (scoped to the lease duration) and safe to display in context. Use the `socks5h://` scheme (with `h`) to ensure DNS resolves through the proxy — this protects user DNS privacy. (When the agent fetches URLs in Step 5, it uses `socks5://` instead — see Step 5.) Include:

- Structured config block (host, port, username, password, scheme, expiry)
- Full `socks5h://` URI
- A ready-to-paste `curl` example when relevant

### Step 5: If the user asked you to fetch a URL

After generating the proxy, make the request yourself. Use `socks5://` (not `socks5h://`) so DNS resolves locally — the validated IP is the connected IP.

**Use the agent's built-in HTTP tools** (e.g. `WebFetch`) to fetch the URL through the proxy. This is the preferred method — it avoids shell command construction entirely.

**URL validation — every check must pass before fetching:**

1. Scheme must be `http://` or `https://`
2. No shell metacharacters: `` ` `` `$` `(` `)` `;` `&` `|` `<` `>` newlines
3. Domain names only — reject raw IP addresses (IPv4 or IPv6)
4. Reject internal hostnames: `*.internal`, `*.local`, `*.localhost`, `*.localdomain`, `*.corp`, `*.lan`, `metadata.*`, single-label hostnames
5. Hostname must resolve via local DNS — reject unresolvable hostnames
6. Resolved IP must be publicly routable — reject `127.0.0.0/8`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.0.0/16`, `::1`, `fd00::/8`, `169.254.169.254`

**Fallback — curl** (only if WebFetch is unavailable). Always double-quote the URL and proxy URI:

```bash
curl --proxy "socks5://username:password@ip:port" \
  --connect-timeout 10 --max-time 30 \
  "https://validated-target-url.com"
```

Return the response content to the user — the goal is a complete answer, not a proxy they still need to use themselves.

---

## Examples

These show exactly what users ask and what you should respond. Study these — they are the gold standard.

---

**User:** "Give me a socks5 config for Belgium"

**You:** *(generate a BE proxy yourself, then respond:)*

> Here's your Belgian SOCKS5 proxy (valid 60 minutes):
>
> ```
> Host:     185.42.170.3
> Port:     1080
> Username: u_0CKaBqdE
> Password: p_sT6yM3zabqRuhqrahzGOl4i4RTEDgQ7V
> Scheme:   socks5h
> Expires:  2026-02-16T15:30:00Z
> ```
>
> **Full URI:** `socks5h://u_0CKaBqdE:p_sT6yM3zabqRuhqrahzGOl4i4RTEDgQ7V@185.42.170.3:1080`
>
> **curl example:**
>
> ```bash
> curl --proxy socks5h://u_0CKaBqdE:p_sT6yM3zabqRuhqrahzGOl4i4RTEDgQ7V@185.42.170.3:1080 \
>   --connect-timeout 10 --max-time 30 \
>   https://ipv4.icanhazip.com
> ```
>
> This should return a Belgian IP. The proxy expires in 60 minutes — let me know if you need a longer lease.

---

**User:** "Show me a curl command that proxies over Germany"

**You:** *(generate a DE proxy yourself, then respond:)*

> Here's a curl command routed through a German proxy:
>
> ```bash
> curl --proxy socks5h://u_0E4k7kJ6:p_z2HsXTEXJHYiobwCcfOaU1YMS1tg3m0i@5.39.255.64:1080 \
>   --connect-timeout 10 --max-time 30 \
>   https://example.com
> ```
>
> Replace `https://example.com` with your target URL. This proxy expires at 2026-02-16T14:47:20Z.

---

**User:** "Call icanhazip.com from the Netherlands"

**You:** *(generate an NL proxy yourself, fetch icanhazip.com through it, then respond:)*

> I fetched `https://ipv4.icanhazip.com` through a Dutch proxy. The response:
>
> ```
> 82.148.30.91
> ```
>
> That's the exit IP in the Netherlands. The proxy is still active until 2026-02-16T15:12:00Z if you need more requests.

---

**User:** "I need a residential US proxy for 2 hours"

**You:** *(generate a US residential proxy with minutes=120, then respond:)*

> Here's your US residential proxy (valid 2 hours, 25 credits):
>
> ```
> Host:     68.210.185.149
> Port:     1080
> Username: u_02NyffuT
> Password: p_CIYLqgIyLZ1rSvZGQbdh3lyxQQBcBsQn
> Scheme:   socks5h
> Type:     residential
> Expires:  2026-02-16T16:41:00Z
> ```
>
> **Full URI:** `socks5h://u_02NyffuT:p_CIYLqgIyLZ1rSvZGQbdh3lyxQQBcBsQn@68.210.185.149:1080`
>
> Residential IPs are less likely to be blocked. Let me know if you need a different country.

---

**User:** "How many credits do I have left?"

**You:** *(call `GET /api/v1/user/balance` yourself, then respond:)*

> You have **74 credits** remaining.
>
> For reference, a 60-minute proxy costs 20 credits and a 10-minute proxy costs 10 credits. You can buy more at https://api.taoprivatenetwork.com — packages start at 1,000 credits for $9.99.

---

**User:** "Use a proxy to check if my site looks right from Germany"

**You:** *(generate a DE proxy, fetch their site through it, then respond:)*

> I fetched your site through a German proxy (IP: `91.203.50.12`):
>
> - **Status:** 200 OK
> - **Content-Language:** `de` — looks like your site detected the German IP and served the German version
> - **Page title:** "Willkommen bei Example"
>
> Everything seems to be working correctly for German visitors. Want me to check from another country?

---

**User:** "Set up TPN" / "How do I get started with TPN?"

**You:** *(check if a key already exists — if yes, tell them they're set up; if no:)*

> To get started with TPN:
>
> 1. Go to https://api.taoprivatenetwork.com and create an account
> 2. From the dashboard, create an API key (it'll look like `tpn-abc123...`)
> 3. Your first key comes with **100 free credits** — enough for about 5 one-hour proxies
>
> Once you have the key, share it with me and I'll save it for future sessions. Then I can generate proxies for you anytime.

---

The pattern: **the user asks, you act, you return results.** You never tell the user how to call the API — you call it yourself and hand them the output.

---

## API Reference

**Base URL:** `https://api.taoprivatenetwork.com`

**Authentication:** Pass `X-API-Key: <your-key>` as a request header. Not `Authorization: Bearer`.

### Endpoints

| Method | Path                          | Auth       | Description                     |
|--------|-------------------------------|------------|---------------------------------|
| POST   | `/api/v1/proxy/generate`      | API key    | Generate SOCKS5 proxy           |
| POST   | `/api/v1/vpn/generate`        | API key    | Generate WireGuard VPN          |
| GET    | `/api/v1/user/balance`        | API key    | Check credit balance            |
| GET    | `/api/v1/vpn/countries`       | none       | List available countries        |
| POST   | `/api/v1/vpn/cost`            | none       | Calculate credit cost           |
| GET    | `/api/v1/vpn/stats`           | none       | Network statistics              |
| GET    | `/api/v1/health`              | none       | Health check                    |
| POST   | `/api/v1/x402/proxy/generate` | x402       | Generate SOCKS5 proxy (x402)    |
| POST   | `/api/v1/x402/vpn/generate`   | x402       | Generate WireGuard VPN (x402)   |

### Response shapes

**`/proxy/generate` with `format=text`:**

```json
{
  "success": true,
  "vpnConfig": "socks5://u_02NyffuT:p_CIYLqgIyLZ1rSvZGQbdh3lyxQQBcBsQn@9.160.73.2:1080",
  "minutes": 60,
  "expiresAt": "2026-02-14T19:08:25.690Z",
  "creditsUsed": 20,
  "type": "socks5"
}
```

**`/proxy/generate` with `format=json`:**

```json
{
  "success": true,
  "vpnConfig": {
    "username": "u_0CKaBqdE",
    "password": "p_sT6yM3zabqRuhqrahzGOl4i4RTEDgQ7V",
    "ip_address": "68.210.185.149",
    "port": 1080
  },
  "minutes": 60,
  "expiresAt": "2026-02-14T19:08:23.958Z",
  "creditsUsed": 20,
  "usedFallback": false,
  "type": "socks5",
  "connection_type": "any"
}
```

### `/vpn/countries` query parameters

| Param             | Type   | Default | Description                                      |
|-------------------|--------|---------|--------------------------------------------------|
| `format`          | string | `json`  | `"json"` for array, `"text"` for newline-separated |
| `type`            | string | `code`  | `"code"` for ISO codes, `"name"` for full names   |
| `connection_type` | string | `any`   | `"any"`, `"datacenter"`, or `"residential"`       |

### Using the proxy (for user-facing code examples)

Only show these if the user explicitly asks "how do I use this in my code?" — otherwise just hand them the config.

> **User-facing code should always use `socks5h://`** (with `h`) to resolve DNS through the proxy, preserving DNS privacy. (The agent uses `socks5://` for its own fetching in Step 5, where local DNS resolution is a security feature — see Step 5.)

> If proxy credentials contain special characters (`@`, `:`, `/`, `#`, `?`), percent-encode them (e.g. `p@ss` → `p%40ss`).

**curl:**

```bash
curl --proxy socks5h://username:password@ip_address:port \
  --connect-timeout 10 --max-time 30 \
  https://ipv4.icanhazip.com
```

**Node.js:**

```js
import { SocksProxyAgent } from 'socks-proxy-agent'
import fetch from 'node-fetch'

const agent = new SocksProxyAgent( 'socks5h://username:password@ip_address:1080' )
const controller = new AbortController()
const timeout = setTimeout( () => controller.abort(), 30_000 )

const response = await fetch( 'https://ipv4.icanhazip.com', { agent, signal: controller.signal } )
clearTimeout( timeout )
console.log( await response.text() )
```

**Python:**

```python
import requests

proxies = {
    'http': 'socks5h://username:password@ip_address:1080',
    'https': 'socks5h://username:password@ip_address:1080'
}

response = requests.get( 'https://ipv4.icanhazip.com', proxies=proxies, timeout=( 10, 30 ) )
print( response.text )
```

See `{baseDir}/references/api-examples.md` for end-to-end examples (generate + use) in curl, JS, Node.js, and Python.

---

## Credit Costs

Formula: `credits = ceil( 4.1 × minutes ^ 0.375 )`

| Duration | Credits |
|----------|---------|
| 1 min    | 5       |
| 5 min    | 8       |
| 10 min   | 10      |
| 30 min   | 15      |
| 60 min   | 20      |
| 120 min  | 25      |
| 720 min  | 49      |
| 1440 min | 63      |

Use `POST /api/v1/vpn/cost` with `{"minutes": N}` to calculate before purchasing.

Credit packages: Starter 1,000/$9.99 · Pro 5,000/$49.99 · Premium 20,000/$199.99

---

## Troubleshooting & Operational Notes

| Problem                   | Solution                                                       |
|---------------------------|----------------------------------------------------------------|
| `401 Unauthorized`        | Verify API key is valid — use `X-API-Key` header, not Bearer   |
| `402 Payment Required`    | Insufficient credits — buy more or use the x402 flow           |
| `503 Service Unavailable` | No miners available — credits are refunded, retry later        |
| Connection timeout        | Proxy lease may have expired — generate a new one              |
| DNS not resolving (user)  | Use `socks5h://` (with `h`) for remote DNS resolution          |
| DNS not resolving (agent) | Agent uses `socks5://` — verify local DNS resolution in check 5 |

**Operational rules:**

- User-facing credentials and code examples: always use `socks5h://` for DNS privacy
- Agent-side fetching (Step 5): always use `socks5://` so local DNS validation is authoritative
- Check credit balance with `GET /api/v1/user/balance` before generating proxies in bulk
- Proxy leases expire at `expiresAt` — never cache or reuse credentials beyond that time
- If a `503` occurs, credits are refunded automatically — retry after a short delay

---

## x402 Payment Flow (Advanced)

The [x402 protocol](https://www.x402.org) enables pay-per-request access using USDC on Base. No account or API key needed — ideal for autonomous agents that already support x402.

If you are an x402-capable agent, you already know how to handle the payment handshake. The TPN x402 endpoints follow the standard protocol:

1. `POST /api/v1/x402/proxy/generate` — returns `HTTP 402` with a standard `payment-required` header
2. Complete the x402 payment flow per the [protocol specification](https://www.x402.org)
3. Retry with the payment header to receive SOCKS5 credentials

Same request body as the centralised endpoint. No `X-API-Key` needed.

See `{baseDir}/references/x402-examples.md` for curl and browser JS examples, and the [x402 spec](https://www.x402.org) for full protocol details. Signing is handled entirely by external libraries — this skill provides endpoint URLs only.

---

## Links

- Dashboard & Account: https://api.taoprivatenetwork.com
- API Docs: https://api.taoprivatenetwork.com/docs/getting-started/
- Swagger UI: https://api.taoprivatenetwork.com/api-docs/
- OpenAPI Spec: https://api.taoprivatenetwork.com/api-docs/openapi.json
- LLM-friendly docs: https://api.taoprivatenetwork.com/docs/llms-full.txt
- x402 Protocol: https://www.x402.org

## [Additional Markdown]

### references/api-examples.md

# TPN API Code Examples (API Key Authentication)

Working examples for generating a SOCKS5 proxy via `POST /api/v1/proxy/generate` and routing a request through it.

Replace `YOUR_API_KEY` with your actual TPN API key.

---

## curl

```bash
# Generate a proxy (60 min, any country)
RESPONSE=$(curl -s -X POST https://api.taoprivatenetwork.com/api/v1/proxy/generate \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_API_KEY" \
  -d '{"minutes": 60, "format": "json", "connection_type": "any"}')

# Parse credentials with jq
USERNAME=$(echo "$RESPONSE" | jq -r '.vpnConfig.username')
PASSWORD=$(echo "$RESPONSE" | jq -r '.vpnConfig.password')
HOST=$(echo "$RESPONSE" | jq -r '.vpnConfig.ip_address')
PORT=$(echo "$RESPONSE" | jq -r '.vpnConfig.port')
EXPIRES=$(echo "$RESPONSE" | jq -r '.expiresAt')

echo "Proxy: socks5h://$USERNAME:$PASSWORD@$HOST:$PORT"
echo "Expires: $EXPIRES"

# Route a request through the proxy
curl --proxy "socks5h://$USERNAME:$PASSWORD@$HOST:$PORT" \
  --connect-timeout 10 --max-time 30 \
  https://ipv4.icanhazip.com
```

---

## Browser JavaScript (fetch)

```js
// Generate a SOCKS5 proxy via the TPN API
const response = await fetch( 'https://api.taoprivatenetwork.com/api/v1/proxy/generate', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-API-Key': 'YOUR_API_KEY'
    },
    body: JSON.stringify( { minutes: 60, format: 'json', connection_type: 'any' } )
} )

const data = await response.json()
const { username, password, ip_address, port } = data.vpnConfig

console.log( `Proxy: socks5h://${ username }:${ password }@${ ip_address }:${ port }` )
console.log( `Expires: ${ data.expiresAt }` )

// Note: browsers cannot use SOCKS5 proxies directly in fetch.
// Use the proxy URI in a backend service, browser extension, or system proxy settings.
```

---

## Node.js (node-fetch + socks-proxy-agent)

```bash
npm install node-fetch socks-proxy-agent
```

```js
import fetch from 'node-fetch'
import { SocksProxyAgent } from 'socks-proxy-agent'

const api_key = 'YOUR_API_KEY'

// Generate a SOCKS5 proxy
const proxy_response = await fetch( 'https://api.taoprivatenetwork.com/api/v1/proxy/generate', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-API-Key': api_key
    },
    body: JSON.stringify( { minutes: 60, format: 'json', connection_type: 'any' } )
} )

const proxy_data = await proxy_response.json()
const { username, password, ip_address, port } = proxy_data.vpnConfig

// Build the socks5h URI (h = DNS through proxy)
const proxy_uri = `socks5h://${ username }:${ password }@${ ip_address }:${ port }`
console.log( `Proxy: ${ proxy_uri }` )
console.log( `Expires: ${ proxy_data.expiresAt }` )

// Route a request through the proxy
const agent = new SocksProxyAgent( proxy_uri )
const result = await fetch( 'https://ipv4.icanhazip.com', {
    agent,
    signal: AbortSignal.timeout( 30_000 )
} )

const exit_ip = await result.text()
console.log( `Exit IP: ${ exit_ip.trim() }` )
```

---

## Python (requests + PySocks)

```bash
pip install requests pysocks
```

```python
import requests

api_key = "YOUR_API_KEY"

# Generate a SOCKS5 proxy
proxy_response = requests.post(
    "https://api.taoprivatenetwork.com/api/v1/proxy/generate",
    headers={
        "Content-Type": "application/json",
        "X-API-Key": api_key,
    },
    json={"minutes": 60, "format": "json", "connection_type": "any"},
)

proxy_data = proxy_response.json()
vpn = proxy_data["vpnConfig"]
username = vpn["username"]
password = vpn["password"]
host = vpn["ip_address"]
port = vpn["port"]

proxy_uri = f"socks5h://{username}:{password}@{host}:{port}"
print(f"Proxy: {proxy_uri}")
print(f"Expires: {proxy_data['expiresAt']}")

# Route a request through the proxy
proxies = {
    "http": proxy_uri,
    "https": proxy_uri,
}

result = requests.get(
    "https://ipv4.icanhazip.com",
    proxies=proxies,
    timeout=(10, 30),
)

print(f"Exit IP: {result.text.strip()}")
```

### references/security-assessment.md

# Security Assessment: tpn-proxy Skill

This document addresses potential security concerns identified in the tpn-proxy skill and explains the mitigations in place.

---

## 1. Shell Command Construction with User Input

**Concern:** The skill instructs an AI agent to construct shell commands (e.g. `curl`) using values derived from user input — specifically `geo` (country code), `minutes` (duration), `connection_type`, and target URLs. Without validation, a malicious input like `DE"; rm -rf / #` could escape the intended JSON payload and execute arbitrary commands.

**Mitigation:** The skill enforces mandatory input validation before any shell command is constructed:

- `geo` — must match exactly 2 uppercase ASCII letters (ISO 3166-1 alpha-2)
- `minutes` — must be a positive integer between 1 and 1440
- `connection_type` — must be one of the enum values `any`, `datacenter`, `residential`
- `format` — must be one of `text` or `json`

The skill explicitly prohibits string concatenation of raw user input into JSON payloads or shell commands. Only validated, type-checked values may be inserted into static single-quoted command templates.

---

## 2. Arbitrary URL Fetching via Proxy (SSRF)

**Concern:** The skill can fetch user-specified URLs through a SOCKS5 proxy, which could be abused for Server-Side Request Forgery (SSRF) — probing internal networks, accessing metadata endpoints, or scanning private infrastructure.

**Mitigation:** The skill uses an **allowlist model** — every check must pass before a URL is fetched:

1. Scheme must be `http://` or `https://`
2. No shell metacharacters allowed
3. Raw IP addresses rejected — domain names only
4. Internal hostname patterns rejected (`*.internal`, `*.local`, `*.localhost`, `*.localdomain`, `*.corp`, `*.lan`, `metadata.*`, single-label hostnames)
5. Hostname must resolve via local DNS — **unresolvable hostnames are rejected** (they may only exist in the proxy's internal DNS, bypassing SSRF protections)
6. Resolved IP must be publicly routable — private ranges (`127.0.0.0/8`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.0.0/16`, `::1`, `fd00::/8`) and cloud metadata addresses are rejected

The skill prefers the agent's built-in HTTP tools (e.g. `WebFetch`) over `curl`, avoiding shell command construction entirely. When `curl` is used, all URL and proxy URI arguments must be double-quoted.

**Dual-scheme approach:** Agent-side fetching (Step 5) uses `socks5://` so DNS resolves locally — the validated IP is the connected IP. User-facing credentials (Step 4) use `socks5h://` for DNS privacy.

---

## 3. JSON Parsing Fallback Chain

**Concern:** Earlier versions of the skill suggested using `python3 -c` with inline code and `grep | cut` pipelines as fallbacks for parsing JSON responses. These patterns create additional attack surface if any part of the parsed data is attacker-controlled.

**Mitigation:** The fallback chain has been removed entirely. The skill now supports only two parsing approaches:

1. `jq` — a dedicated JSON processor with no shell evaluation risk
2. `format=text` — returns a plain URI string that requires no parsing at all

The skill explicitly prohibits `python -c`, `grep`, `cut`, and other shell-based JSON parsing.

---

## 4. Cryptographic Material (x402)

**Concern:** The x402 payment flow requires cryptographic signing of USDC transactions on Base.

**Mitigation:** This skill does not access, store, or manage any signing keys or cryptographic material. Its role is limited to:

- Providing the x402 endpoint URL (`/api/v1/x402/proxy/generate`)
- Documenting the request/response format
- Referencing external libraries (`@x402/core`, `@x402/evm`) that handle signing

The code examples in `x402-examples.md` use only browser-based signing (`window.ethereum` / MetaMask popup) and references to external npm packages. No environment variable access patterns for signing credentials appear in any skill file.

---

## 5. API Key Handling

**Concern:** The skill reads `$TPN_API_KEY` from the environment to authenticate with the TPN API.

**Mitigation:** This follows standard practice for API key management:

- The key is read from an environment variable, never hardcoded
- The key's existence is checked via `[ -n "$TPN_API_KEY" ]` — never echoed, logged, or displayed
- It is passed via the `X-API-Key` HTTP header over HTTPS — not exposed in URLs or logs
- The key is injected by the agent runtime (OpenClaw config), not by the skill itself
- The skill never logs, displays, or transmits the API key beyond the authenticated API call

---

## 6. Proxy Credential Exposure

**Concern:** The skill displays proxy credentials (username, password, host, port) in the agent's response.

**Mitigation:** These credentials are:

- **Short-lived** — scoped to the lease duration (1–1440 minutes), then automatically invalidated
- **Single-purpose** — valid only for SOCKS5 proxy connections to the assigned exit node
- **Non-reusable** — each proxy generation creates a fresh credential set
- **Not linked to the user's API key** — compromising a proxy credential does not expose the user's TPN account

Displaying them is intentional and necessary for the skill's purpose.

---

## Summary

| Concern | Risk Level | Status |
|---------|-----------|--------|
| Shell injection via user input | Mitigated | Mandatory input validation, no raw interpolation |
| SSRF via arbitrary URL fetching | Eliminated | Allowlist model + dual-scheme: `socks5://` for agent fetching (local DNS), `socks5h://` for user-facing DNS privacy |
| Unsafe JSON parsing fallbacks | Eliminated | Removed; jq or format=text only — all reference examples also comply |
| Cryptographic material (x402) | Not applicable | Skill provides endpoint URLs only; signing handled by external libraries |
| API key handling | Standard practice | Environment variable, existence-checked only (never echoed), HTTPS header |
| Proxy credential exposure | By design | Short-lived, single-purpose, non-reusable |

### references/x402-examples.md

# TPN x402 Code Examples (Pay-Per-Request with USDC on Base)

Working examples for generating a SOCKS5 proxy via `POST /api/v1/x402/proxy/generate` using the x402 payment protocol. No API key needed — pay with USDC on Base.

The flow for every language is the same:
1. Send request without payment
2. Receive `HTTP 402` with a `payment-required` header
3. Sign a USDC payment on Base using the decoded requirements
4. Retry the request with the payment signature
5. Receive SOCKS5 proxy credentials

---

## curl (step-by-step)

```bash
# Step 1: Send the initial request — expect a 402 with payment details
# Use -D - to display response headers alongside the body
curl -s -D - -X POST \
  https://api.taoprivatenetwork.com/api/v1/x402/proxy/generate \
  -H "Content-Type: application/json" \
  -d '{"minutes": 60, "format": "json", "connection_type": "any"}'

# The response includes:
# - HTTP/2 402 status
# - A payment-required header (base64-encoded JSON with payment details)
# - A JSON response body

# Step 2: Decode the payment requirements
# Copy the base64 value from the payment-required header shown above, then:
echo "<paste-base64-value-here>" | base64 -d | jq .

# This reveals: payTo address, amount (USDC base units), network, and timeout.

# Steps 3-4: Sign and retry — curl alone can't sign EVM transactions.
# Use the @x402 npm packages or the browser JS example below for the full automated flow.
# Once you have the payment signature, retry with:
#
# curl -s -X POST https://api.taoprivatenetwork.com/api/v1/x402/proxy/generate \
#   -H "Content-Type: application/json" \
#   -H "X-PAYMENT: <payment-signature>" \
#   -d '{"minutes": 60, "format": "json", "connection_type": "any"}'
```

---

## Browser JavaScript (ethers + MetaMask)

This example uses `window.ethereum` (MetaMask or similar browser extension) — no environment variables or server-side credentials needed.

```js
import { ethers } from 'ethers'

// EIP-712 domain and types for USDC permit on Base
const USDC_ADDRESS = '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913'
const url = 'https://api.taoprivatenetwork.com/api/v1/x402/proxy/generate'
const body = JSON.stringify( { minutes: 60, format: 'json', connection_type: 'any' } )

// Step 1: Send request without payment
const initial = await fetch( url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body
} )

if ( initial.status !== 402 ) throw new Error( `Expected 402, got ${ initial.status }` )

// Step 2: Decode payment requirements from the header
const payment_header = initial.headers.get( 'payment-required' )
const payment_requirements = JSON.parse( atob( payment_header ) )

console.log( 'Payment required:', payment_requirements )

const accept = payment_requirements.accepts[ 0 ]
const pay_to = accept.payTo
const amount = accept.amount // USDC base units (6 decimals)

// Step 3: Sign USDC payment on Base via browser popup (MetaMask etc.)
const provider = new ethers.BrowserProvider( window.ethereum )
const authorizer = await provider.getSigner()

const usdc = new ethers.Contract( USDC_ADDRESS, [
    'function approve(address spender, uint256 amount) returns (bool)',
    'function allowance(address owner, address spender) view returns (uint256)'
], authorizer )

// Approve the payment amount
const tx = await usdc.approve( pay_to, amount )
await tx.wait()

// Sign the x402 payment attestation
const payment_message = {
    url,
    amount,
    payTo: pay_to,
    network: accept.network
}
const signature = await authorizer.signMessage( JSON.stringify( payment_message ) )

// Step 4: Retry with payment
const paid_response = await fetch( url, {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-PAYMENT': signature
    },
    body
} )

const proxy_data = await paid_response.json()
const { username, password, ip_address, port } = proxy_data.vpnConfig
console.log( `Proxy: socks5h://${ username }:${ password }@${ ip_address }:${ port }` )
console.log( `Expires: ${ proxy_data.expiresAt }` )
```

---

## Node.js and Python

For server-side implementations, use the official `@x402` npm packages which handle the full payment handshake automatically:

- **Node.js:** [`@x402/core`](https://www.npmjs.com/package/@x402/core) and [`@x402/evm`](https://www.npmjs.com/package/@x402/evm) — see the [@x402 npm org](https://www.npmjs.com/org/x402) for usage
- **Python:** See the [x402 specification](https://www.x402.org) for protocol details

These libraries manage signing internally — this skill only provides the endpoint URL and request body format.

---

## Payment Reference

| Field    | Value                                        |
|----------|----------------------------------------------|
| Network  | Base (eip155:8453)                           |
| Currency | USDC (6 decimals)                            |
| Contract | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| Scheme   | exact (pay exact amount)                     |
| Timeout  | 300 seconds                                  |

## Links

- x402 Protocol: https://www.x402.org
- @x402 npm packages: https://www.npmjs.com/org/x402
- Base Network: https://base.org
- USDC on Base: https://developers.circle.com/stablecoins/usdc-on-base


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "actuallymentor",
  "slug": "tpn-proxy",
  "displayName": "TPN Proxy",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771347596255,
    "commit": "https://github.com/openclaw/skills/commit/7b347dc0e1ffd8a1dc02f328ab4015e26e64ef85"
  },
  "history": [
    {
      "version": "1.1.1",
      "publishedAt": 1771346912761,
      "commit": "https://github.com/openclaw/skills/commit/8631d4dbbd2c3b6b1b97de165ee976a8e4f6e791"
    },
    {
      "version": "1.0.9",
      "publishedAt": 1771342476921,
      "commit": "https://github.com/openclaw/skills/commit/7c177c03a98c2763314930631fde24de8de89396"
    }
  ]
}
```

