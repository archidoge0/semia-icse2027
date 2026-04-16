---
name: revolut
description: "Revolut Business API CLI — accounts, balances, transactions, counterparties, payments, FX exchange, CSV export. Auto-refreshes OAuth tokens. Business accounts only (not personal)."
version: 1.0.0
metadata: {"clawdbot":{"emoji":"💶","requires":{"bins":["python3"]}}}
---

# Revolut Business API

Full CLI for **Revolut Business** — accounts, transactions, payments, FX, exports.

**Entry point:** `python3 {baseDir}/scripts/revolut.py`

## Setup

### Interactive Setup Wizard (recommended)
```bash
python3 {baseDir}/scripts/setup.py
```
Walks you through everything: key generation, Revolut certificate upload, OAuth callback, authorization.

### Manual Setup
- Python 3.10+, `pip install PyJWT cryptography`
- Revolut Business account with API certificate
- See [README](https://github.com/christianhaberl/revolut-openclaw-skill) for detailed step-by-step guide

### Credentials
Stored in `~/.clawdbot/revolut/`:
- `private.pem` — RSA private key (for JWT signing)
- `certificate.pem` — X509 cert (uploaded to Revolut)
- `tokens.json` — OAuth tokens (auto-managed)
- `config.json` — client ID, domain, redirect URI

Environment variables (in `.env`):
- `REVOLUT_CLIENT_ID` — from Revolut API settings
- `REVOLUT_ISS_DOMAIN` — your redirect URI domain (without https://)

## Commands

### Accounts & Balances
```bash
python3 {baseDir}/scripts/revolut.py accounts          # List all accounts with balances
python3 {baseDir}/scripts/revolut.py balance            # Total EUR balance
python3 {baseDir}/scripts/revolut.py accounts --json    # JSON output
```

### Transactions
```bash
python3 {baseDir}/scripts/revolut.py transactions                    # Last 20
python3 {baseDir}/scripts/revolut.py tx -n 50                       # Last 50
python3 {baseDir}/scripts/revolut.py tx --since 2026-01-01           # Since date
python3 {baseDir}/scripts/revolut.py tx --since 2026-01-01 --to 2026-01-31
python3 {baseDir}/scripts/revolut.py tx -a Main                     # Filter by account
python3 {baseDir}/scripts/revolut.py tx --type card_payment          # Filter by type
python3 {baseDir}/scripts/revolut.py tx --json                      # JSON output
```

Transaction types: `card_payment`, `transfer`, `exchange`, `topup`, `atm`, `fee`, `refund`

### Counterparties
```bash
python3 {baseDir}/scripts/revolut.py counterparties     # List all
python3 {baseDir}/scripts/revolut.py cp --name "Lisa"   # Search by name
python3 {baseDir}/scripts/revolut.py cp --json
```

### Payments
```bash
# Send payment (with confirmation prompt)
python3 {baseDir}/scripts/revolut.py pay -c "Lisa Dreischer" --amount 50.00 --currency EUR -r "Lunch"

# Create draft (no immediate send)
python3 {baseDir}/scripts/revolut.py pay -c "Lisa Dreischer" --amount 50.00 --draft -r "Lunch"

# Skip confirmation
python3 {baseDir}/scripts/revolut.py pay -c "Lisa Dreischer" --amount 50.00 -y
```

### Currency Exchange
```bash
python3 {baseDir}/scripts/revolut.py exchange --amount 100 --sell EUR --buy USD
python3 {baseDir}/scripts/revolut.py fx --amount 500 --sell EUR --buy GBP
```

### Internal Transfers
```bash
python3 {baseDir}/scripts/revolut.py transfer --from-account <ID> --to-account <ID> --amount 100
```

### Export (CSV)
```bash
python3 {baseDir}/scripts/revolut.py export                           # Print CSV to stdout
python3 {baseDir}/scripts/revolut.py export -n 200 -o transactions.csv  # Save to file
python3 {baseDir}/scripts/revolut.py export --since 2026-01-01 -o jan.csv
```

### Token Status
```bash
python3 {baseDir}/scripts/revolut.py token-info
```

## Token Auto-Refresh
- Access tokens expire after ~40 minutes
- Automatically refreshed using the refresh token before API calls
- No manual intervention needed after initial auth

## Security Notes
- Private key and tokens are stored in `~/.clawdbot/revolut/` — treat as sensitive
- Payments require explicit confirmation (use `--yes` to skip)
- `--draft` creates payment drafts that need approval in Revolut app
- Never share your private key, tokens, or client assertion JWT

## [Additional Markdown]

### README.md

# Revolut Business API — OpenClaw Skill

Full CLI for **Revolut Business** — accounts, balances, transactions, counterparties, payments, FX exchange, CSV export.

> ⚠️ **Business only** — Revolut Personal API requires PSD2 Open Banking (AISP) registration and is not supported.

## Features

- 💰 **Accounts & Balances** — list all accounts, total EUR balance
- 📋 **Transactions** — filter by date, type, account; JSON output
- 👥 **Counterparties** — list, search by name
- 💸 **Payments** — send payments (with confirmation) or create drafts
- 💱 **FX Exchange** — exchange currencies between accounts
- 🔄 **Internal Transfers** — move funds between own accounts
- 📊 **CSV Export** — export transactions for bookkeeping
- 🔑 **Auto Token Refresh** — OAuth tokens refresh automatically via JWT

## Setup (Step by Step)

### Prerequisites
- Python 3.10+
- `pip install PyJWT cryptography`
- A **Revolut Business** account (not personal!)
- A domain you control (for OAuth redirect URI)

---

### Step 1: Generate RSA Key Pair & X509 Certificate

```bash
mkdir -p ~/.clawdbot/revolut
cd ~/.clawdbot/revolut

# Generate private key
openssl genrsa -out private.pem 2048

# Generate X509 certificate (Revolut requires this format, NOT just a public key!)
openssl req -new -x509 -key private.pem -out certificate.pem -days 730 -subj "/CN=openclaw/O=YourCompany/C=AT"
```

> ⚠️ Revolut **rejects** a plain public key — you must upload an **X509 certificate**.

---

### Step 2: Set Up OAuth Callback URL

Revolut needs a real HTTPS URL to redirect to after authorization. You have two options:

#### Option A: Cloudflare Worker (recommended, free)

If you have a domain on Cloudflare, create a simple worker that displays the auth code:

```javascript
addEventListener("fetch", event => {
  event.respondWith(handleRequest(event.request))
})

async function handleRequest(request) {
  const url = new URL(request.url)
  const code = url.searchParams.get("code")
  if (code) {
    return new Response(`<html><body style="font-family:sans-serif;padding:40px">
      <h1>✅ Revolut Authorization Code</h1>
      <pre style="background:#f0f0f0;padding:20px;font-size:18px">${code}</pre>
      <p>Copy this code and paste it into the CLI.</p>
    </body></html>`, { headers: { "content-type": "text/html" } })
  }
  return new Response("Waiting for redirect...", { headers: { "content-type": "text/html" } })
}
```

Deploy it to e.g. `https://revolut.yourdomain.com/callback`

You'll also need a DNS record pointing to the worker:
- Type: `AAAA`, Name: `revolut`, Content: `100::`, Proxy: ON (orange cloud)

#### Option B: n8n Webhook

If you run n8n, create a webhook workflow that returns the `code` query parameter.

#### Option C: Any HTTPS endpoint

Any URL that captures the `?code=` parameter and shows it to you works.

> ❌ `localhost` will **not** work as a redirect URI.
> ❌ `revolut.com` will **not** work (Revolut blocks their own domain).

---

### Step 3: Register API Certificate in Revolut

1. Go to **business.revolut.com** → **Settings** → **API**
2. Click **Add Certificate**
3. Fill in:
   - **Certificate title:** `openclaw` (or any name)
   - **OAuth redirect URI:** Your callback URL from Step 2 (e.g. `https://revolut.yourdomain.com/callback`)
   - **X509 public key:** Paste the **entire** content of `certificate.pem` (including `-----BEGIN CERTIFICATE-----` and `-----END CERTIFICATE-----`)
4. **Production IP whitelist:** Add your server's public IP (`curl ifconfig.me`)
5. Click **Add** → Copy the **Client ID** that Revolut shows you

---

### Step 4: Configure Environment Variables

Add to your `.env`:

```bash
REVOLUT_CLIENT_ID=your_client_id_here
REVOLUT_ISS_DOMAIN=revolut.yourdomain.com   # your redirect URI domain WITHOUT https://
```

> ⚠️ **Important:** `REVOLUT_ISS_DOMAIN` must be the domain part of your redirect URI (without `https://`). This is used as the `iss` (issuer) claim in the JWT. Revolut will reject any other value with: *"The 'iss' (issuer) claim must be your domain"*

---

### Step 5: Authorize (OAuth Flow)

```bash
# Shows the consent URL
python3 scripts/revolut.py auth
```

This prints a URL like:
```
https://business.revolut.com/app-confirm?client_id=YOUR_ID&redirect_uri=https://revolut.yourdomain.com/callback&response_type=code
```

1. Open this URL in your browser
2. Log in to Revolut Business and approve the access
3. You'll be redirected to your callback URL with a `?code=` parameter
4. Copy the code and exchange it immediately (codes expire in minutes!):

```bash
python3 scripts/revolut.py auth --code oa_prod_xxxxx
```

If successful, you'll see: `✅ Authenticated successfully!`

Tokens are saved to `~/.clawdbot/revolut/tokens.json` and auto-refresh from now on.

---

### Step 6: Verify It Works

```bash
python3 scripts/revolut.py accounts      # Should show your accounts + balances
python3 scripts/revolut.py tx -n 5       # Last 5 transactions
python3 scripts/revolut.py token-info    # Token status
```

## Usage

```bash
# Accounts & Balances
revolut accounts                 # All accounts with balances
revolut balance                  # Total EUR balance

# Transactions
revolut tx                       # Last 20 transactions
revolut tx -n 50                 # Last 50
revolut tx --since 2026-01-01    # Since date
revolut tx --since 2026-01-01 --to 2026-01-31
revolut tx -a Main               # Filter by account name
revolut tx --type card_payment   # Filter by type
revolut tx --json                # JSON output

# Counterparties
revolut cp                       # List all
revolut cp --name "Lisa"         # Search

# Payments
revolut pay -c "Lisa Dreischer" --amount 50.00 -r "Lunch"
revolut pay -c "Lisa Dreischer" --amount 50.00 --draft    # Draft (approve in app)
revolut pay -c "Lisa Dreischer" --amount 50.00 --yes      # Skip confirmation

# Currency Exchange
revolut fx --amount 100 --sell EUR --buy USD

# Internal Transfers
revolut transfer --from-account <ID> --to-account <ID> --amount 100

# Export
revolut export -o transactions.csv
revolut export --since 2026-01-01 -n 200 -o jan.csv

# Token Status
revolut token-info
```

Transaction types: `card_payment`, `transfer`, `exchange`, `topup`, `atm`, `fee`, `refund`

## Troubleshooting

| Error | Cause | Fix |
|---|---|---|
| `Invalid public key` | Uploaded plain RSA public key | Use X509 certificate (`openssl req -new -x509 ...`) |
| `Bad Request: redirect URL` | Redirect URI mismatch | Must match exactly what's in Revolut API settings |
| `unauthorized_client: Failed to authorise client` | Wrong Client ID or expired auth code | Check Client ID in Revolut settings; get a fresh code |
| `The 'iss' claim must be your domain` | JWT issuer doesn't match | Set `REVOLUT_ISS_DOMAIN` to your redirect URI domain (without https://) |
| Auth code doesn't work | Codes expire in minutes | Get a new code and exchange immediately |

## Security

- Private key and tokens stored in `~/.clawdbot/revolut/` — treat as sensitive
- Payments require explicit confirmation (use `--yes` to skip, `--draft` for approval in app)
- Never share your private key, tokens, or client assertion JWT
- Access tokens expire after ~40 minutes and auto-refresh

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "christianhaberl",
  "slug": "revolut-business",
  "displayName": "Revolut Business",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769882844961,
    "commit": "https://github.com/clawdbot/skills/commit/60306eeeb15c3192e1383197db74309133937f53"
  },
  "history": []
}
```

### scripts/revolut.py

```python
#!/usr/bin/env python3
"""Revolut Business API CLI — accounts, balances, transactions, counterparties, payments."""

import argparse
import json
import os
import sys
import time
import uuid
from datetime import datetime, timedelta
from pathlib import Path

try:
    import jwt
except ImportError:
    print("ERROR: PyJWT required. Install: pip install PyJWT cryptography", file=sys.stderr)
    sys.exit(1)

import urllib.request
import urllib.parse
import urllib.error

# --- Config ---
STATE_DIR = Path(os.environ.get("REVOLUT_DIR", os.path.expanduser("~/.clawdbot/revolut")))
TOKENS_FILE = STATE_DIR / "tokens.json"
PRIVATE_KEY_FILE = STATE_DIR / "private.pem"
API_BASE = "https://b2b.revolut.com/api/1.0"

CLIENT_ID = os.environ.get("REVOLUT_CLIENT_ID", "")
ISS_DOMAIN = os.environ.get("REVOLUT_ISS_DOMAIN", "")


def load_env():
    """Load .env from clawd workspace if vars not set."""
    global CLIENT_ID, ISS_DOMAIN
    if CLIENT_ID and ISS_DOMAIN:
        return
    env_paths = [
        Path.home() / "clawd" / ".env",
        Path(__file__).resolve().parent.parent.parent.parent / ".env",
    ]
    for env_path in env_paths:
        if env_path.exists():
            for line in env_path.read_text().splitlines():
                line = line.strip()
                if line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k, v = k.strip(), v.strip().strip("'\"")
                if k == "REVOLUT_CLIENT_ID" and not CLIENT_ID:
                    CLIENT_ID = v
                elif k == "REVOLUT_ISS_DOMAIN" and not ISS_DOMAIN:
                    ISS_DOMAIN = v
            break


def generate_jwt():
    """Generate client assertion JWT for Revolut API."""
    private_key = PRIVATE_KEY_FILE.read_text()
    now = int(time.time())
    payload = {
        "iss": ISS_DOMAIN,
        "sub": CLIENT_ID,
        "aud": "https://revolut.com",
        "iat": now,
        "exp": now + 2400,
        "jti": str(uuid.uuid4()),
    }
    return jwt.encode(payload, private_key, algorithm="RS256")


def load_tokens():
    """Load tokens from file."""
    if not TOKENS_FILE.exists():
        return None
    return json.loads(TOKENS_FILE.read_text())


def save_tokens(tokens):
    """Save tokens to file."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    TOKENS_FILE.write_text(json.dumps(tokens, indent=2))


def refresh_access_token():
    """Refresh the access token using refresh_token."""
    tokens = load_tokens()
    if not tokens or "refresh_token" not in tokens:
        print("ERROR: No refresh token. Run 'revolut auth' first.", file=sys.stderr)
        sys.exit(1)

    client_assertion = generate_jwt()
    data = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "refresh_token": tokens["refresh_token"],
        "client_id": CLIENT_ID,
        "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": client_assertion,
    }).encode()

    req = urllib.request.Request(
        f"{API_BASE}/auth/token",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    try:
        resp = urllib.request.urlopen(req)
        result = json.loads(resp.read())
        result["obtained_at"] = int(time.time())
        result["client_id"] = CLIENT_ID
        # Keep refresh_token if not returned
        if "refresh_token" not in result and "refresh_token" in tokens:
            result["refresh_token"] = tokens["refresh_token"]
        save_tokens(result)
        return result["access_token"]
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"ERROR refreshing token: {body}", file=sys.stderr)
        sys.exit(1)


def get_access_token():
    """Get a valid access token, refreshing if needed."""
    tokens = load_tokens()
    if not tokens:
        print("ERROR: Not authenticated. Run 'revolut auth' first.", file=sys.stderr)
        sys.exit(1)

    obtained = tokens.get("obtained_at", 0)
    expires_in = tokens.get("expires_in", 2399)
    if time.time() > obtained + expires_in - 120:
        return refresh_access_token()
    return tokens["access_token"]


def api_call(method, endpoint, data=None, params=None):
    """Make an authenticated API call."""
    token = get_access_token()
    url = f"{API_BASE}{endpoint}"
    if params:
        url += "?" + urllib.parse.urlencode(params)

    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/json")
    if data:
        req.add_header("Content-Type", "application/json")

    try:
        resp = urllib.request.urlopen(req)
        content = resp.read()
        return json.loads(content) if content else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        # Try refresh on 401
        if e.code == 401:
            token = refresh_access_token()
            req.remove_header("Authorization")
            req.add_header("Authorization", f"Bearer {token}")
            try:
                resp = urllib.request.urlopen(req)
                content = resp.read()
                return json.loads(content) if content else {}
            except urllib.error.HTTPError as e2:
                body = e2.read().decode()
        print(f"API Error ({e.code}): {body}", file=sys.stderr)
        sys.exit(1)


# --- Commands ---

def cmd_auth(args):
    """Exchange authorization code for tokens."""
    if not args.code:
        print(f"Open this URL to authorize:")
        print(f"https://business.revolut.com/app-confirm?client_id={CLIENT_ID}&redirect_uri=https://{ISS_DOMAIN}/callback&response_type=code")
        print(f"\nThen run: revolut auth --code <CODE>")
        return

    client_assertion = generate_jwt()
    data = urllib.parse.urlencode({
        "grant_type": "authorization_code",
        "code": args.code,
        "client_id": CLIENT_ID,
        "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": client_assertion,
    }).encode()

    req = urllib.request.Request(
        f"{API_BASE}/auth/token",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    try:
        resp = urllib.request.urlopen(req)
        result = json.loads(resp.read())
        result["obtained_at"] = int(time.time())
        result["client_id"] = CLIENT_ID
        save_tokens(result)
        print("✅ Authenticated successfully!")
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"❌ Auth failed: {body}", file=sys.stderr)
        sys.exit(1)


def cmd_accounts(args):
    """List accounts with balances."""
    accounts = api_call("GET", "/accounts")
    if args.json:
        print(json.dumps(accounts, indent=2))
        return

    print(f"{'Account':<20} {'Currency':<8} {'Balance':>12}  {'State':<8}")
    print("-" * 55)
    for acc in accounts:
        name = acc.get("name", "?")
        currency = acc["currency"]
        balance = acc["balance"]
        state = acc["state"]
        symbol = {"EUR": "€", "USD": "$", "GBP": "£"}.get(currency, currency)
        print(f"{name:<20} {currency:<8} {symbol}{balance:>10,.2f}  {state:<8}")


def cmd_balance(args):
    """Show total balance in EUR."""
    accounts = api_call("GET", "/accounts")
    total_eur = 0
    for acc in accounts:
        if acc["currency"] == "EUR" and acc.get("state") == "active":
            total_eur += acc["balance"]
    if args.json:
        print(json.dumps({"total_eur": total_eur}))
    else:
        print(f"€{total_eur:,.2f}")


def cmd_transactions(args):
    """List recent transactions."""
    params = {"count": args.count or 20}
    if args.account:
        # Resolve account name to ID
        accounts = api_call("GET", "/accounts")
        for acc in accounts:
            if acc.get("name", "").lower() == args.account.lower() or acc["id"] == args.account:
                params["account_id"] = acc["id"]
                break
    if args.since:
        params["from"] = args.since
    if args.to:
        params["to"] = args.to
    if args.type:
        params["type"] = args.type

    txns = api_call("GET", "/transactions", params=params)

    if args.json:
        print(json.dumps(txns, indent=2))
        return

    print(f"{'Date':<12} {'Type':<15} {'Description':<30} {'Amount':>10} {'Cur':<5} {'State':<10}")
    print("-" * 90)
    for tx in txns:
        date = tx.get("created_at", "")[:10]
        tx_type = tx.get("type", "?")
        state = tx.get("state", "?")
        legs = tx.get("legs", [{}])
        leg = legs[0] if legs else {}
        amount = leg.get("amount", 0)
        currency = leg.get("currency", "?")
        desc = leg.get("description", tx.get("reference", ""))[:29]
        if not desc and tx.get("merchant"):
            desc = tx["merchant"].get("name", "")[:29]
        symbol = {"EUR": "€", "USD": "$", "GBP": "£"}.get(currency, "")
        print(f"{date:<12} {tx_type:<15} {desc:<30} {symbol}{amount:>9,.2f} {currency:<5} {state:<10}")


def cmd_counterparties(args):
    """List counterparties."""
    params = {}
    if args.name:
        params["name"] = args.name
    cps = api_call("GET", "/counterparties", params=params)

    if args.json:
        print(json.dumps(cps, indent=2))
        return

    print(f"{'Name':<35} {'Type':<15} {'Currency':<8} {'Account':<25}")
    print("-" * 85)
    for cp in cps:
        name = cp.get("name", "?")[:34]
        cp_type = cp.get("type", "?")
        accs = cp.get("accounts", [])
        if accs:
            for a in accs:
                currency = a.get("currency", "?")
                iban = a.get("iban", a.get("account_no", "?"))
                print(f"{name:<35} {cp_type:<15} {currency:<8} {iban:<25}")
        else:
            print(f"{name:<35} {cp_type:<15}")


def cmd_pay(args):
    """Create a payment (draft or direct)."""
    # Find counterparty account
    if args.counterparty:
        cps = api_call("GET", "/counterparties", params={"name": args.counterparty})
        if not cps:
            print(f"❌ Counterparty '{args.counterparty}' not found", file=sys.stderr)
            sys.exit(1)
        cp = cps[0]
        cp_accs = cp.get("accounts", [])
        if not cp_accs:
            print(f"❌ No accounts for counterparty '{cp['name']}'", file=sys.stderr)
            sys.exit(1)
        # Pick matching currency account
        target_acc = None
        for a in cp_accs:
            if a.get("currency") == args.currency:
                target_acc = a
                break
        if not target_acc:
            target_acc = cp_accs[0]

        account_id = target_acc["id"]
    elif args.account_id:
        account_id = args.account_id
    else:
        print("❌ Specify --counterparty or --account-id", file=sys.stderr)
        sys.exit(1)

    payload = {
        "request_id": str(uuid.uuid4()),
        "account_id": account_id,
        "receiver": {"counterparty_id": cp["id"], "account_id": account_id},
        "amount": args.amount,
        "currency": args.currency or "EUR",
        "reference": args.reference or "",
    }

    if args.draft:
        result = api_call("POST", "/payment-drafts", data={"title": args.reference or "Payment", "payments": [payload]})
        print(f"✅ Payment draft created: {result.get('id', '?')}")
    else:
        print(f"⚠️  About to send {args.currency or 'EUR'} {args.amount:.2f} to {args.counterparty or args.account_id}")
        if not args.yes:
            confirm = input("Confirm? (yes/no): ")
            if confirm.lower() != "yes":
                print("Aborted.")
                return
        result = api_call("POST", "/pay", data=payload)
        print(f"✅ Payment sent! ID: {result.get('id', '?')}, State: {result.get('state', '?')}")

    if args.json:
        print(json.dumps(result, indent=2))


def cmd_exchange(args):
    """Exchange currencies."""
    payload = {
        "request_id": str(uuid.uuid4()),
        "from": {"amount": args.amount, "currency": args.sell},
        "to": {"currency": args.buy},
        "reference": args.reference or "Currency exchange",
    }
    result = api_call("POST", "/exchange", data=payload)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"✅ Exchanged {args.sell} {args.amount:.2f} → {args.buy}")
        print(f"   State: {result.get('state', '?')}, ID: {result.get('id', '?')}")


def cmd_transfer(args):
    """Transfer between own accounts."""
    payload = {
        "request_id": str(uuid.uuid4()),
        "source_account_id": args.from_account,
        "target_account_id": args.to_account,
        "amount": args.amount,
        "currency": args.currency or "EUR",
        "reference": args.reference or "Internal transfer",
    }
    result = api_call("POST", "/transfer", data=payload)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"✅ Transferred {args.currency or 'EUR'} {args.amount:.2f}")
        print(f"   State: {result.get('state', '?')}")


def cmd_export(args):
    """Export transactions as CSV."""
    params = {"count": args.count or 100}
    if args.since:
        params["from"] = args.since
    if args.to:
        params["to"] = args.to

    txns = api_call("GET", "/transactions", params=params)

    import csv
    import io
    output = io.StringIO() if not args.output else open(args.output, "w", newline="")
    writer = csv.writer(output)
    writer.writerow(["Date", "Type", "Description", "Amount", "Currency", "Balance", "State", "Merchant", "Card"])

    for tx in txns:
        date = tx.get("created_at", "")[:19]
        tx_type = tx.get("type", "")
        state = tx.get("state", "")
        merchant = tx.get("merchant", {}).get("name", "")
        card = tx.get("card", {}).get("card_number", "")
        for leg in tx.get("legs", []):
            desc = leg.get("description", "")
            amount = leg.get("amount", 0)
            currency = leg.get("currency", "")
            balance = leg.get("balance", "")
            writer.writerow([date, tx_type, desc, amount, currency, balance, state, merchant, card])

    if args.output:
        output.close()
        print(f"✅ Exported {len(txns)} transactions to {args.output}")
    else:
        print(output.getvalue())


def cmd_token_info(args):
    """Show token status."""
    tokens = load_tokens()
    if not tokens:
        print("Not authenticated.")
        return
    obtained = tokens.get("obtained_at", 0)
    expires_in = tokens.get("expires_in", 0)
    expires_at = obtained + expires_in
    remaining = expires_at - time.time()
    print(f"Client ID:     {tokens.get('client_id', '?')}")
    print(f"Token Type:    {tokens.get('token_type', '?')}")
    print(f"Obtained:      {datetime.fromtimestamp(obtained).strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Expires in:    {max(0, int(remaining))}s ({max(0, int(remaining/60))}min)")
    print(f"Refresh Token: {'✅ present' if tokens.get('refresh_token') else '❌ missing'}")


def main():
    load_env()

    parser = argparse.ArgumentParser(description="Revolut Business API CLI")
    sub = parser.add_subparsers(dest="command", help="Command")

    # auth
    p_auth = sub.add_parser("auth", help="Authenticate with Revolut")
    p_auth.add_argument("--code", help="Authorization code from OAuth redirect")

    # accounts
    p_acc = sub.add_parser("accounts", help="List accounts with balances")
    p_acc.add_argument("--json", action="store_true")

    # balance
    p_bal = sub.add_parser("balance", help="Show total EUR balance")
    p_bal.add_argument("--json", action="store_true")

    # transactions
    p_tx = sub.add_parser("transactions", aliases=["tx"], help="List transactions")
    p_tx.add_argument("--count", "-n", type=int, default=20)
    p_tx.add_argument("--account", "-a", help="Account name or ID")
    p_tx.add_argument("--since", help="From date (ISO)")
    p_tx.add_argument("--to", help="To date (ISO)")
    p_tx.add_argument("--type", help="Transaction type filter")
    p_tx.add_argument("--json", action="store_true")

    # counterparties
    p_cp = sub.add_parser("counterparties", aliases=["cp"], help="List counterparties")
    p_cp.add_argument("--name", help="Filter by name")
    p_cp.add_argument("--json", action="store_true")

    # pay
    p_pay = sub.add_parser("pay", help="Send payment")
    p_pay.add_argument("--counterparty", "-c", help="Counterparty name")
    p_pay.add_argument("--account-id", help="Target account ID")
    p_pay.add_argument("--amount", type=float, required=True)
    p_pay.add_argument("--currency", default="EUR")
    p_pay.add_argument("--reference", "-r", help="Payment reference")
    p_pay.add_argument("--draft", action="store_true", help="Create draft instead of sending")
    p_pay.add_argument("--yes", "-y", action="store_true", help="Skip confirmation")
    p_pay.add_argument("--json", action="store_true")

    # exchange
    p_ex = sub.add_parser("exchange", aliases=["fx"], help="Exchange currencies")
    p_ex.add_argument("--amount", type=float, required=True)
    p_ex.add_argument("--sell", required=True, help="Sell currency (e.g. EUR)")
    p_ex.add_argument("--buy", required=True, help="Buy currency (e.g. USD)")
    p_ex.add_argument("--reference", "-r")
    p_ex.add_argument("--json", action="store_true")

    # transfer
    p_tr = sub.add_parser("transfer", help="Transfer between own accounts")
    p_tr.add_argument("--from-account", required=True, help="Source account ID")
    p_tr.add_argument("--to-account", required=True, help="Target account ID")
    p_tr.add_argument("--amount", type=float, required=True)
    p_tr.add_argument("--currency", default="EUR")
    p_tr.add_argument("--reference", "-r")
    p_tr.add_argument("--json", action="store_true")

    # export
    p_exp = sub.add_parser("export", help="Export transactions as CSV")
    p_exp.add_argument("--count", "-n", type=int, default=100)
    p_exp.add_argument("--since", help="From date (ISO)")
    p_exp.add_argument("--to", help="To date (ISO)")
    p_exp.add_argument("--output", "-o", help="Output file path")

    # token-info
    sub.add_parser("token-info", help="Show token status")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    cmd_map = {
        "auth": cmd_auth,
        "accounts": cmd_accounts,
        "balance": cmd_balance,
        "transactions": cmd_transactions,
        "tx": cmd_transactions,
        "counterparties": cmd_counterparties,
        "cp": cmd_counterparties,
        "pay": cmd_pay,
        "exchange": cmd_exchange,
        "fx": cmd_exchange,
        "transfer": cmd_transfer,
        "export": cmd_export,
        "token-info": cmd_token_info,
    }

    func = cmd_map.get(args.command)
    if func:
        func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""Interactive setup wizard for Revolut Business API skill."""

import json
import os
import subprocess
import sys
import time
from pathlib import Path

STATE_DIR = Path(os.environ.get("REVOLUT_DIR", os.path.expanduser("~/.clawdbot/revolut")))
PRIVATE_KEY = STATE_DIR / "private.pem"
CERTIFICATE = STATE_DIR / "certificate.pem"
CONFIG_FILE = STATE_DIR / "config.json"

BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"


def step(n, title):
    print(f"\n{BOLD}{BLUE}━━━ Step {n}: {title} ━━━{RESET}\n")


def ok(msg):
    print(f"  {GREEN}✅ {msg}{RESET}")


def warn(msg):
    print(f"  {YELLOW}⚠️  {msg}{RESET}")


def err(msg):
    print(f"  {RED}❌ {msg}{RESET}")


def ask(prompt, default=None):
    suffix = f" [{default}]" if default else ""
    val = input(f"  {prompt}{suffix}: ").strip()
    return val or default


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def main():
    print(f"""
{BOLD}╔══════════════════════════════════════════════════╗
║   Revolut Business API — Setup Wizard            ║
╚══════════════════════════════════════════════════╝{RESET}

This wizard will guide you through:
  1. Generate RSA key pair & X509 certificate
  2. Upload certificate to Revolut
  3. Configure OAuth redirect URI
  4. Authorize and get access token

{YELLOW}Requirements:{RESET}
  • Python 3.10+ with PyJWT & cryptography
  • A Revolut Business account
  • A domain you control (for OAuth callback)
""")

    # Check dependencies
    try:
        import jwt
        ok("PyJWT installed")
    except ImportError:
        err("PyJWT not found")
        print(f"  Run: pip install PyJWT cryptography")
        sys.exit(1)

    try:
        from cryptography import x509
        ok("cryptography installed")
    except ImportError:
        err("cryptography not found")
        print(f"  Run: pip install cryptography")
        sys.exit(1)

    input(f"\n  Press Enter to start...")

    # ─── Step 1: Generate keys ───
    step(1, "Generate RSA Key Pair & X509 Certificate")

    STATE_DIR.mkdir(parents=True, exist_ok=True)

    if PRIVATE_KEY.exists():
        warn(f"Private key already exists: {PRIVATE_KEY}")
        reuse = ask("Reuse existing key? (y/n)", "y")
        if reuse.lower() != "y":
            PRIVATE_KEY.unlink()
            CERTIFICATE.unlink(missing_ok=True)

    if not PRIVATE_KEY.exists():
        print(f"  Generating 2048-bit RSA key...")
        r = run(f'openssl genrsa -out "{PRIVATE_KEY}" 2048')
        if r.returncode != 0:
            err(f"Failed: {r.stderr}")
            sys.exit(1)
        ok(f"Private key: {PRIVATE_KEY}")

    if not CERTIFICATE.exists():
        org = ask("Organization name (for certificate)", "OpenClaw")
        country = ask("Country code (2 letters)", "US")
        cn = ask("Common name", "openclaw")

        r = run(f'openssl req -new -x509 -key "{PRIVATE_KEY}" -out "{CERTIFICATE}" '
                f'-days 730 -subj "/CN={cn}/O={org}/C={country}"')
        if r.returncode != 0:
            err(f"Failed: {r.stderr}")
            sys.exit(1)
        ok(f"Certificate: {CERTIFICATE}")
    else:
        ok(f"Certificate exists: {CERTIFICATE}")

    # ─── Step 2: Show certificate for upload ───
    step(2, "Upload Certificate to Revolut")

    cert_content = CERTIFICATE.read_text()
    print(f"""  Now go to Revolut Business:
  {BOLD}business.revolut.com → Settings → API → Add Certificate{RESET}

  Fill in:
  • Certificate title: {BOLD}openclaw{RESET} (or any name)
  • OAuth redirect URI: (see Step 3 below first!)
  • X509 public key: Paste this 👇

{YELLOW}{'─' * 60}
{cert_content.strip()}
{'─' * 60}{RESET}
""")

    # Copy to clipboard if possible
    for cmd in ["pbcopy", "xclip -selection clipboard", "xsel --clipboard"]:
        r = run(f'echo "{cert_content.strip()}" | {cmd}')
        if r.returncode == 0:
            ok("Certificate copied to clipboard!")
            break

    # ─── Step 3: Callback URL ───
    step(3, "Configure OAuth Redirect URI")

    print(f"""  Revolut needs a real HTTPS URL to redirect to after authorization.
  Options:
    a) Cloudflare Worker (free, recommended)
    b) n8n webhook
    c) Any HTTPS endpoint that shows the ?code= parameter

  {RED}❌ localhost will NOT work{RESET}
  {RED}❌ revolut.com will NOT work{RESET}
""")

    redirect_uri = ask("Your OAuth redirect URI (full URL)", "https://revolut.yourdomain.com/callback")

    # Extract domain from redirect URI
    from urllib.parse import urlparse
    parsed = urlparse(redirect_uri)
    domain = parsed.hostname
    ok(f"Redirect URI: {redirect_uri}")
    ok(f"ISS domain: {domain}")

    print(f"""
  {BOLD}Now in Revolut, set:{RESET}
  • OAuth redirect URI: {BOLD}{redirect_uri}{RESET}
  • Production IP whitelist: """, end="")

    # Get public IP
    r = run("curl -s ifconfig.me")
    public_ip = r.stdout.strip() if r.returncode == 0 else "your.server.ip"
    print(f"{BOLD}{public_ip}{RESET}")

    print(f"""
  Click {BOLD}Add{RESET} in Revolut, then copy the {BOLD}Client ID{RESET} it shows you.
""")

    client_id = ask("Paste your Client ID")
    if not client_id:
        err("Client ID is required!")
        sys.exit(1)
    ok(f"Client ID: {client_id[:20]}...")

    # Save config
    config = {
        "client_id": client_id,
        "iss_domain": domain,
        "redirect_uri": redirect_uri,
        "public_ip": public_ip,
    }
    CONFIG_FILE.write_text(json.dumps(config, indent=2))
    ok(f"Config saved: {CONFIG_FILE}")

    # ─── Step 4: Authorize ───
    step(4, "Authorize with Revolut")

    import urllib.parse
    consent_url = (
        f"https://business.revolut.com/app-confirm?"
        f"client_id={urllib.parse.quote(client_id)}&"
        f"redirect_uri={urllib.parse.quote(redirect_uri)}&"
        f"response_type=code"
    )

    print(f"  Open this URL in your browser:\n")
    print(f"  {BOLD}{consent_url}{RESET}\n")
    print(f"  1. Log in to Revolut Business")
    print(f"  2. Approve the access")
    print(f"  3. You'll be redirected — copy the {BOLD}code{RESET} from the page\n")

    # Try to open browser
    for cmd in ["open", "xdg-open", "start"]:
        r = run(f'{cmd} "{consent_url}" 2>/dev/null')
        if r.returncode == 0:
            ok("Opened browser")
            break

    auth_code = ask("Paste the authorization code")
    if not auth_code:
        err("Authorization code is required!")
        sys.exit(1)

    # Exchange code for token
    print(f"\n  Exchanging code for access token...")

    import jwt as pyjwt
    import uuid
    import urllib.request

    now = int(time.time())
    jwt_payload = {
        "iss": domain,
        "sub": client_id,
        "aud": "https://revolut.com",
        "iat": now,
        "exp": now + 2400,
        "jti": str(uuid.uuid4()),
    }

    private_key = PRIVATE_KEY.read_text()
    client_assertion = pyjwt.encode(jwt_payload, private_key, algorithm="RS256")

    data = urllib.parse.urlencode({
        "grant_type": "authorization_code",
        "code": auth_code,
        "client_id": client_id,
        "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": client_assertion,
    }).encode()

    req = urllib.request.Request(
        "https://b2b.revolut.com/api/1.0/auth/token",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )

    try:
        resp = urllib.request.urlopen(req)
        tokens = json.loads(resp.read())
        tokens["obtained_at"] = now
        tokens["client_id"] = client_id

        tokens_file = STATE_DIR / "tokens.json"
        tokens_file.write_text(json.dumps(tokens, indent=2))

        ok("Authenticated successfully!")
        ok(f"Tokens saved: {tokens_file}")
    except Exception as e:
        body = e.read().decode() if hasattr(e, "read") else str(e)
        err(f"Authentication failed: {body}")
        print(f"""
  {YELLOW}Common causes:{RESET}
  • Auth code expired — they only last a few minutes, try again
  • Client ID mismatch — check Revolut API settings
  • Certificate mismatch — make sure you uploaded the right cert
  • ISS domain wrong — must be the domain of your redirect URI without https://
""")
        sys.exit(1)

    # ─── Step 5: Verify ───
    step(5, "Verify Connection")

    print("  Fetching accounts...")
    token = tokens["access_token"]
    req = urllib.request.Request(
        "https://b2b.revolut.com/api/1.0/accounts",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/json"},
    )
    try:
        resp = urllib.request.urlopen(req)
        accounts = json.loads(resp.read())
        ok(f"Connected! Found {len(accounts)} account(s):\n")
        for acc in accounts:
            symbol = {"EUR": "€", "USD": "$", "GBP": "£"}.get(acc["currency"], acc["currency"])
            print(f"    {acc.get('name', '?'):15} {acc['currency']}  {symbol}{acc['balance']:>10,.2f}")
    except Exception as e:
        err(f"Verification failed: {e}")
        sys.exit(1)

    # ─── Done ───
    print(f"""
{BOLD}{GREEN}━━━ Setup Complete! ━━━{RESET}

  {BOLD}Environment variables{RESET} (add to your .env):
    REVOLUT_CLIENT_ID={client_id}
    REVOLUT_ISS_DOMAIN={domain}

  {BOLD}Quick start:{RESET}
    python3 scripts/revolut.py accounts     # List accounts
    python3 scripts/revolut.py tx -n 10     # Recent transactions
    python3 scripts/revolut.py balance      # EUR balance

  Tokens auto-refresh — no manual intervention needed. 🎉
""")


if __name__ == "__main__":
    main()
```

