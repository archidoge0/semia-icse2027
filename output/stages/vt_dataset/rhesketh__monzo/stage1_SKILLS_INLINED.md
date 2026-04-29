---
name: monzo
description: Access Monzo bank account - check balance, view transactions, manage pots, send feed notifications. For personal finance queries and banking automation.
metadata: {"openclaw":{"emoji":"🏦","requires":{"env":["MONZO_KEYRING_PASSWORD"],"bins":["curl","jq","openssl","bc"]},"primaryEnv":"MONZO_KEYRING_PASSWORD"}}
---

# Monzo Banking Skill

Access your Monzo bank account to check balances, view transactions, manage savings pots, and send notifications to your Monzo app.

## Prerequisites

Before setting up this skill, you need:

- **A Monzo account** (UK personal, joint, or business account)
- **The Monzo app** installed on your phone (for SCA approval)
- **OpenClaw** running with workspace access
- **Standard tools**: `curl`, `jq`, `openssl`, `bc` (pre-installed on most Linux systems)

## Quick Start (TL;DR)

```bash
# 1. Set the MONZO_KEYRING_PASSWORD env var (see "Setting the Password" below)

# 2. Create OAuth client at https://developers.monzo.com/
#    - Set Confidentiality: Confidential
#    - Set Redirect URL: http://localhost

# 3. Run setup
scripts/setup.sh

# 4. Approve in Monzo app when prompted, then:
scripts/setup.sh --continue

# 5. Test it
scripts/balance.sh
```

---

## Detailed Setup Guide

### Step 1: Set the Encryption Password

The `MONZO_KEYRING_PASSWORD` environment variable is used to encrypt your Monzo credentials at rest. Choose a strong, unique password and don't lose it — you'll need it if you ever move or restore the skill.

There are several ways to provide this variable. Choose whichever fits your setup:

**Option A: OpenClaw skill config** (simplest)

Add to your OpenClaw config (e.g. `openclaw.json`):

```json5
{
  skills: {
    entries: {
      "monzo": {
        enabled: true,
        env: {
          "MONZO_KEYRING_PASSWORD": "choose-a-secure-password-here"
        }
      }
    }
  }
}
```

Then restart: `openclaw gateway restart`

> **Note:** This stores the password in plaintext in the config file. Ensure the file has restrictive permissions (`chmod 600`) and is not checked into version control.

**Option B: Shell environment** (keeps password out of config files)

Add to your shell profile (`~/.bashrc`, `~/.zshrc`, etc.):

```bash
export MONZO_KEYRING_PASSWORD="choose-a-secure-password-here"
```

Then restart your shell and OpenClaw.

**Option C: systemd EnvironmentFile** (for server deployments)

Create a secrets file (e.g. `/etc/openclaw/monzo.env`):

```
MONZO_KEYRING_PASSWORD=choose-a-secure-password-here
```

Set permissions: `chmod 600 /etc/openclaw/monzo.env`

Reference it from your systemd unit with `EnvironmentFile=/etc/openclaw/monzo.env`.

**Option D: Password manager / secrets manager**

Use your preferred secrets tool to inject the env var at runtime. Any method that sets `MONZO_KEYRING_PASSWORD` in the process environment will work.

### Step 2: Create Monzo OAuth Client

1. Go to **https://developers.monzo.com/** and sign in with your Monzo account
2. Click **"Clients"** → **"New OAuth Client"**
3. Fill in:
   - **Name**: `OpenClaw` (or your preferred name)
   - **Logo URL**: *(leave blank)*
   - **Redirect URLs**: `http://localhost` ← exactly this, no trailing slash
   - **Description**: *(leave blank)*
   - **Confidentiality**: **Confidential** ← ⚠️ Important! Enables refresh tokens
4. Click **Submit**
5. Note your **Client ID** (`oauth2client_...`) and **Client Secret** (`mnzconf....`)

### Step 3: Run the Setup Wizard

```bash
scripts/setup.sh
```

The wizard will:
1. Ask for your Client ID and Client Secret
2. Give you an authorization URL to open in your browser
3. Ask you to paste the redirect URL back
4. Exchange the code for access tokens
5. Save encrypted credentials

**Alternative: Non-interactive mode** (useful for automation or agents):
```bash
scripts/setup.sh --non-interactive \
  --client-id oauth2client_xxx \
  --client-secret mnzconf.xxx \
  --auth-code eyJ...
```

### Step 4: Approve in Monzo App (SCA)

⚠️ **This step is required!** Monzo requires Strong Customer Authentication.

1. Open the **Monzo app** on your phone
2. Look for a notification about "API access" or a new connection
3. **Tap to approve**

If you don't see a notification:
- Go to **Account → Settings → Privacy & Security → Manage connected apps**
- Find and approve your client

After approving, complete setup:
```bash
scripts/setup.sh --continue
```

### Step 5: Verify It Works

```bash
# Check authentication
scripts/whoami.sh

# Check your balance
scripts/balance.sh
```

You should see your account info and current balance. You're done! 🎉

---

## For the Agent

This section tells the agent how to use this skill effectively.

### When to Use This Skill

Use this skill when the user asks about:
- **Balance**: "How much money do I have?", "What's my balance?"
- **Transactions**: "What did I spend on X?", "Show recent transactions"
- **Spending analysis**: "How much did I spend on coffee this month?"
- **Savings**: "How much is in my savings?", "Move £X to my holiday pot"
- **Notifications**: "Send a reminder to my Monzo app"

### Common Patterns

```bash
# "How much money do I have?"
scripts/balance.sh

# "Show me recent transactions" / "What did I spend?"
scripts/transactions.sh              # All available, newest first

# "Show me my last 5 transactions"
scripts/transactions.sh --limit 5    # 5 most recent

# "What did I spend this week?"
scripts/transactions.sh --since 7d

# "How much did I spend on coffee this month?"
scripts/transactions.sh --search coffee --since 30d

# "What are my savings pots?"
scripts/pots.sh

# "Put £50 in my holiday fund"
scripts/pots.sh deposit pot_XXXXX 5000  # Amount in pence!

# "Send a reminder to my phone"
scripts/feed.sh --title "Don't forget!" --body "Check the gas meter"
```

### Important Notes for Agents

1. **Money is in pence**: £50 = 5000, £1.50 = 150
2. **Dates can be relative**: `--since 7d` means last 7 days
3. **Use human-readable output** by default (no `--json` flag)
4. **Pot IDs**: Use `scripts/pots.sh` first to get pot IDs before depositing/withdrawing
5. **Multiple accounts**: User may have personal, joint, and business accounts. Default is personal. Use `scripts/whoami.sh` to see all accounts.

### Error Handling

If you see `forbidden.insufficient_permissions`:
- Tell the user to check their Monzo app and approve API access
- Then run `scripts/setup.sh --continue`

If you see `MONZO_KEYRING_PASSWORD not set`:
- The env var isn't available in the process environment
- Guide user to set it using one of the methods in Step 1 of the setup guide

---

## Script Reference

### balance - Check Account Balance

```bash
scripts/balance.sh                 # Default account
scripts/balance.sh acc_...         # Specific account
scripts/balance.sh --json          # JSON output
```

**Output:**
```
Current Balance: £1,234.56
Total (with pots): £2,500.00
Spent today: £12.34
```

### transactions - Transaction History

Fetches **all available transactions** (paginated), displayed **newest first**.

```bash
scripts/transactions.sh                         # All transactions, newest first
scripts/transactions.sh --limit 10              # 10 most recent
scripts/transactions.sh --since 7d              # Last 7 days only
scripts/transactions.sh --since 2026-01-01      # Since specific date
scripts/transactions.sh --search coffee         # Search by merchant/description/notes
scripts/transactions.sh --search "Pret" --since 30d  # Combined filters
scripts/transactions.sh --id tx_...             # Get specific transaction
scripts/transactions.sh --json                  # JSON output
```

**Output:**
```
DATE         AMOUNT     DESCRIPTION                          CATEGORY
============ ========== =================================== ===============
2026-01-29  -£3.50     Pret A Manger                       eating_out
2026-01-29  -£12.00    TfL                                 transport
2026-01-28  -£45.23    Tesco                               groceries

Total: 3 transaction(s)
```

### pots - Savings Management

```bash
scripts/pots.sh                              # List all pots
scripts/pots.sh list --json                  # JSON output
scripts/pots.sh deposit pot_... 5000         # Deposit £50 (5000 pence)
scripts/pots.sh withdraw pot_... 2000        # Withdraw £20 (2000 pence)
```

**Output (list):**
```
NAME                      BALANCE      GOAL         ID
========================= ============ ============ ====================
Holiday Fund              £450.00      £1,000.00    pot_0000...
Emergency                 £2,000.00    £3,000.00    pot_0001...
```

### feed - Send App Notifications

```bash
scripts/feed.sh --title "Reminder"                        # Simple notification
scripts/feed.sh --title "Alert" --body "Details here"    # With body
scripts/feed.sh --title "Link" --url "https://..."       # With tap action
```

### whoami - Check Authentication

```bash
scripts/whoami.sh                  # Show auth status and accounts
scripts/whoami.sh --account-id     # Just the default account ID
scripts/whoami.sh --json           # JSON output
```

### receipt - Attach Receipts to Transactions

```bash
scripts/receipt.sh create tx_... --merchant "Shop" --total 1234 --item "Thing:1234"
scripts/receipt.sh get ext_...
scripts/receipt.sh delete ext_...
```

### webhooks - Manage Webhooks (Advanced)

```bash
scripts/webhooks.sh list
scripts/webhooks.sh create https://your-server.com/webhook
scripts/webhooks.sh delete webhook_...
```

---

## Troubleshooting

### "forbidden.insufficient_permissions"

**Most common issue!** Monzo requires app approval (SCA).

**Fix:**
1. Open Monzo app → check for notification → approve
2. Or: Account → Settings → Privacy & Security → Manage connected apps → approve
3. Run: `scripts/setup.sh --continue`

### "MONZO_KEYRING_PASSWORD not set"

The env var isn't available in the process environment.

**Fix:** Set `MONZO_KEYRING_PASSWORD` using any of the methods described in Step 1 of the setup guide, then restart OpenClaw.

### "Authorization code has been used"

Each auth code is single-use. Start fresh:
```bash
scripts/setup.sh --reset
```

### "No refresh token received"

Your OAuth client isn't set to "Confidential". Create a new client with Confidentiality = Confidential, then:
```bash
scripts/setup.sh --reset
```

### "Credentials file not found"

Run setup first:
```bash
scripts/setup.sh
```

### "Failed to decrypt credentials"

Wrong `MONZO_KEYRING_PASSWORD`. Check your config matches what you used during setup.

---

## Security Notes

- Credentials are **encrypted at rest** (AES-256-CBC)
- Encryption key is your `MONZO_KEYRING_PASSWORD`
- Access tokens auto-refresh (no manual intervention needed)
- File permissions are set to 600 (owner only)
- All API calls use HTTPS
- No sensitive data is logged

---

## Files

```
skills/monzo/
├── SKILL.md              # This documentation
└── scripts/
    ├── lib/monzo.sh      # Shared library
    ├── setup             # OAuth setup wizard
    ├── whoami            # Validate authentication
    ├── balance           # Check balance
    ├── transactions      # Transaction history
    ├── pots              # Savings pots
    ├── feed              # App notifications
    ├── receipt           # Receipt management
    └── webhooks          # Webhook management
```

**Credentials:** `~/.openclaw/credentials/monzo.json` (encrypted, or `~/.clawdbot/credentials/monzo.json` on older installs)

---

## API Coverage

| Feature | Scripts |
|---------|---------|
| Authentication | setup, whoami |
| Balance | balance |
| Transactions | transactions |
| Pots (Savings) | pots |
| Feed (Notifications) | feed |
| Receipts | receipt |
| Webhooks | webhooks |

## [Additional Markdown]

### README.md

# Monzo Banking Skill for OpenClaw

> ⚠️ **Disclaimer:** This software was built for personal use and is provided as-is, without warranty of any kind, express or implied. Use at your own risk. This is not affiliated with or endorsed by Monzo Bank. You are solely responsible for securing your credentials and for any actions taken through the Monzo API using this skill.

A skill for [OpenClaw](https://github.com/openclaw/openclaw) that provides access to [Monzo](https://monzo.com) bank accounts via the Monzo API. Check balances, view transactions, manage savings pots, send in-app notifications.

## Features

- **Balance** — Check current balance, total balance (including pots), and daily spending
- **Transactions** — View, search, and filter transaction history with pagination
- **Savings Pots** — List pots, deposit, and withdraw funds
- **Feed Notifications** — Send custom notifications to the Monzo app
- **Receipts** — Attach itemised receipts to transactions
- **Webhooks** — Register and manage real-time transaction webhooks
- **Auto-refresh** — OAuth tokens refresh automatically, no manual intervention needed

## Requirements

- A [Monzo](https://monzo.com) account (UK personal, joint, or business)
- The Monzo app on your phone (required for Strong Customer Authentication)
- [OpenClaw](https://github.com/openclaw/openclaw) installed and running
- Standard CLI tools: `curl`, `jq`, `openssl`, `bc`

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `MONZO_KEYRING_PASSWORD` | **Yes** | Password used to encrypt/decrypt Monzo credentials at rest. Choose a strong, unique password. |

### Files Created

| Path | Description |
|------|-------------|
| `~/.openclaw/credentials/monzo.json` | Encrypted credentials file (AES-256-CBC). Contains OAuth tokens and client secrets. Permissions set to `600`. |

## Setup

### 1. Set the Encryption Password

`MONZO_KEYRING_PASSWORD` must be available as an environment variable. Choose whichever method fits your setup:

- **OpenClaw skill config** (`openclaw.json`): Set under `skills.entries.monzo.env.MONZO_KEYRING_PASSWORD`. Simplest, but stores the password in plaintext in the config file — ensure `chmod 600` and don't commit to version control.
- **Shell environment**: `export MONZO_KEYRING_PASSWORD="..."` in your shell profile.
- **systemd EnvironmentFile**: Store in a restricted file (e.g. `/etc/openclaw/monzo.env`) and reference from your unit.
- **Secrets manager**: Any method that injects the env var at runtime will work.

See SKILL.md Step 1 for detailed examples of each approach.

After setting the variable, restart OpenClaw:
```bash
openclaw gateway restart
```

### 2. Create a Monzo OAuth Client

1. Go to [developers.monzo.com](https://developers.monzo.com/) and sign in
2. Click **Clients** → **New OAuth Client**
3. Set:
   - **Name**: `OpenClaw` (or your preferred name)
   - **Redirect URLs**: `http://localhost`
   - **Confidentiality**: **Confidential** ← Important! Enables refresh tokens
4. Note your **Client ID** and **Client Secret**

### 3. Run the Setup Wizard

```bash
scripts/setup.sh
```

The wizard walks you through the OAuth flow. You'll need to:
1. Enter your Client ID and Client Secret
2. Open an authorization URL in your browser
3. Paste the redirect URL back
4. Approve API access in the Monzo app (Strong Customer Authentication)
5. Run `scripts/setup.sh --continue` after approving

**Non-interactive mode** (for automation):
```bash
scripts/setup.sh --non-interactive \
  --client-id oauth2client_xxx \
  --client-secret mnzconf.xxx \
  --auth-code eyJ...
```

### 4. Verify

```bash
scripts/whoami.sh
scripts/balance.sh
```

## Usage

### Balance
```bash
scripts/balance.sh                 # Default account
scripts/balance.sh acc_...         # Specific account
scripts/balance.sh --json          # JSON output
```

### Transactions
```bash
scripts/transactions.sh                         # All transactions, newest first
scripts/transactions.sh --limit 10              # 10 most recent
scripts/transactions.sh --since 7d              # Last 7 days
scripts/transactions.sh --since 2025-01-01      # Since specific date
scripts/transactions.sh --search coffee         # Search by merchant/description
scripts/transactions.sh --search "Pret" --since 30d
scripts/transactions.sh --id tx_... --json      # Specific transaction
```

### Savings Pots
```bash
scripts/pots.sh                              # List all pots
scripts/pots.sh deposit pot_XXXXX 5000       # Deposit £50 (amount in pence)
scripts/pots.sh withdraw pot_XXXXX 2000      # Withdraw £20 (amount in pence)
```

> **Note:** Amounts are in **pence**. £50 = 5000, £1.50 = 150.

### Feed Notifications
```bash
scripts/feed.sh --title "Reminder" --body "Check the gas meter"
scripts/feed.sh --title "Link" --url "https://example.com"
```

### Receipts
```bash
scripts/receipt.sh create tx_... --merchant "Shop" --total 1234 --item "Thing:1234"
scripts/receipt.sh get ext_...
scripts/receipt.sh delete ext_...
```

### Webhooks
```bash
scripts/webhooks.sh list
scripts/webhooks.sh create https://your-server.com/webhook
scripts/webhooks.sh delete webhook_...
```

> **Webhook safety:** Only point webhooks at endpoints you control. An attacker-controlled webhook would receive your transaction notifications.

### Authentication
```bash
scripts/whoami.sh                  # Show auth status and accounts
scripts/whoami.sh --account-id     # Just the default account ID
```

## Security

This skill handles sensitive banking credentials. Please read this section carefully.

### Encryption at Rest

- Credentials are encrypted using **AES-256-CBC** with **PBKDF2** key derivation (100,000 iterations)
- The encryption key is derived from your `MONZO_KEYRING_PASSWORD`
- The credentials file is set to owner-only permissions (`chmod 600`)

### Credential Storage

The following are stored in the encrypted credentials file:
- OAuth Client ID and Client Secret
- Access Token and Refresh Token
- Default Account ID

### What This Skill Does NOT Protect Against

- Root/admin access to your system
- Keyloggers or malware on your machine
- Physical access to an unlocked machine
- Compromise of the `MONZO_KEYRING_PASSWORD`

**If your system is compromised at the OS level, assume your Monzo credentials are compromised too.** Revoke API access immediately via the Monzo app (Account → Settings → Privacy & Security → Manage connected apps).

### Recommendations

- Use this on a machine you fully control (personal laptop, dedicated server)
- Use a strong, unique password for `MONZO_KEYRING_PASSWORD`
- Don't check your OpenClaw config or credentials into version control
- Ensure your config file permissions are restrictive (`chmod 600`)
- Periodically review connected apps in the Monzo app
- Consider requiring explicit user confirmation for operations that move money (pot deposits/withdrawals)

### Secure Deletion

To remove all traces:
```bash
shred -u ~/.openclaw/credentials/monzo.json   # Securely delete credentials
# Remove MONZO_KEYRING_PASSWORD from your OpenClaw config
# Revoke the OAuth client at developers.monzo.com
```

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `forbidden.insufficient_permissions` | Monzo SCA not approved | Approve in Monzo app, then `scripts/setup.sh --continue` |
| `MONZO_KEYRING_PASSWORD not set` | Env var missing | Set via config, shell, or secrets manager (see Setup step 1), then restart |
| `Authorization code has been used` | Code is single-use | Run `scripts/setup.sh --reset` |
| `No refresh token received` | OAuth client not Confidential | Create new client with Confidentiality = Confidential |
| `Failed to decrypt credentials` | Wrong password | Check `MONZO_KEYRING_PASSWORD` matches what was used during setup |

## Files

```
skills/monzo/
├── README.md                 # This file
├── SKILL.md                  # Agent instructions and script reference
├── SECURITY.md               # Detailed security documentation
└── scripts/
    ├── lib/monzo.sh          # Shared library (auth, API calls, formatting)
    ├── setup.sh              # OAuth setup wizard
    ├── whoami.sh             # Validate authentication
    ├── balance.sh            # Check balance
    ├── transactions.sh       # Transaction history and search
    ├── pots.sh               # Savings pot management
    ├── feed.sh               # In-app notifications
    ├── receipt.sh            # Receipt management
    └── webhooks.sh           # Webhook management
```

## License

MIT

### SECURITY.md

# Security Best Practices

## Choosing a Strong Password

Your `MONZO_KEYRING_PASSWORD` protects your banking credentials. Choose wisely:

- **Minimum 20 characters** recommended
- Use a **unique password** - don't reuse from other services
- Consider using a **password manager** to generate and store it
- Treat it like your banking password (because it is!)

## Multi-User Systems

⚠️ **Important Security Consideration**

This skill stores credentials in your home directory and uses environment variables. On multi-user systems, be aware:

- **Root users** can access your credentials and encryption password
- The password may be visible in **process listings** (`ps`, `/proc`)
- Credentials are loaded into **shell memory** during execution
- **Recommendation**: Only use on systems you fully control and trust

For maximum security, use this skill on:
- Your personal laptop/desktop
- A dedicated server where you're the only user
- A system with full-disk encryption

## Secure Deletion

If you need to remove this skill or change systems:

```bash
# Securely delete credentials (overwrites multiple times)
shred -u ~/.openclaw/credentials/monzo.json

# Or if shred is not available:
rm -P ~/.openclaw/credentials/monzo.json  # macOS
srm ~/.openclaw/credentials/monzo.json    # If srm is installed

# Remove from OpenClaw config
# Edit openclaw.json and remove the monzo entry
```

## Webhook Security

If you use the webhooks feature, protect your webhook endpoint:

- **Validate Monzo's signature** on incoming webhooks (see Monzo API docs)
- Use **HTTPS only** (enforced by this skill)
- Implement **rate limiting** on your webhook endpoint
- **Log and monitor** webhook calls for suspicious activity
- Consider using a **webhook secret** if Monzo supports it

## Debug Mode

For troubleshooting, you can enable debug output:

```bash
DEBUG=1 scripts/balance
```

This shows sanitized API responses. Even in debug mode, sensitive IDs are redacted.

## Regular Security Practices

- **Monitor your Monzo app** for API access notifications
- **Review connected apps** periodically in Monzo settings (Account → Settings → Privacy & Security)
- **Revoke access** immediately if you notice suspicious activity
- **Keep this skill updated** for security patches

## What's Protected

- ✅ Credentials encrypted at rest (AES-256-CBC, PBKDF2 100k iterations)
- ✅ OAuth 2.0 with automatic token refresh
- ✅ State parameter validation (CSRF protection)
- ✅ HTTPS-only API communication
- ✅ File permissions locked to owner-only (600)
- ✅ Cryptographically secure random IDs
- ✅ Error messages sanitize sensitive IDs

## Threat Model

This skill protects against:
- ✅ Credentials stolen from disk (encrypted)
- ✅ OAuth CSRF attacks (state validation)
- ✅ Accidental credential exposure (file permissions)
- ✅ Information leakage in logs (sanitized errors)

This skill does NOT protect against:
- ❌ Root/admin access to your system
- ❌ Keyloggers capturing your password
- ❌ Physical access to unlocked machine
- ❌ Malicious code running as your user

If your system is compromised at the OS level, assume your Monzo credentials are compromised too.

## Reporting Security Issues

If you find a security vulnerability in this skill, please report it responsibly:

1. **Do not** open a public GitHub issue
2. Contact the maintainer privately
3. Provide details: affected file, vulnerability type, potential impact
4. Allow reasonable time for a fix before public disclosure

## Encryption Details

For the security-minded:

- **Algorithm**: AES-256-CBC
- **Key Derivation**: PBKDF2 with 100,000 iterations
- **Salt**: Unique per encryption (via OpenSSL)
- **Random Generation**: `openssl rand` (cryptographically secure)

The credentials file at `~/.openclaw/credentials/monzo.json` is binary-encrypted and unreadable without your password.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rhesketh",
  "slug": "monzo",
  "displayName": "Monzo",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770894368348,
    "commit": "https://github.com/openclaw/skills/commit/3e07ad68c26ee4a63250412db3cdf8d1f4b33ecc"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1769715129330,
      "commit": "https://github.com/clawdbot/skills/commit/9006ddb21204220b6a818f6e78f10c395f98e2a8"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769708512408,
      "commit": "https://github.com/clawdbot/skills/commit/be64c1289f8e2b7c16604f04948cc8e740a24e70"
    }
  ]
}
```

### scripts/balance.sh

```shell
#!/bin/bash
# Check Monzo account balance
# Usage: balance [account-id] [--json]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib/monzo.sh"

# Parse arguments
OUTPUT_MODE="human"
ARG_ACCOUNT_ID=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --json)
      OUTPUT_MODE="json"
      shift
      ;;
    -h|--help)
      echo "Usage: balance [account-id] [--json]"
      echo ""
      echo "Check account balance"
      echo ""
      echo "Arguments:"
      echo "  account-id      Account ID (uses default if not specified)"
      echo ""
      echo "Options:"
      echo "  --json          Output raw JSON response"
      echo "  -h, --help      Show this help message"
      exit 0
      ;;
    acc_*)
      ARG_ACCOUNT_ID="$1"
      shift
      ;;
    *)
      echo "Error: Unknown option: $1" >&2
      echo "Use --help for usage information" >&2
      exit 1
      ;;
  esac
done

# Load credentials
monzo_load_credentials

# Get account ID
ACCOUNT_ID=$(monzo_ensure_account_id "$ARG_ACCOUNT_ID") || exit 1

# Fetch balance
response=$(monzo_api_call GET "/balance?account_id=$ACCOUNT_ID")

# JSON mode - output raw response
if [[ "$OUTPUT_MODE" == "json" ]]; then
  echo "$response"
  exit 0
fi

# Human-readable mode
balance=$(jq -r '.balance' <<< "$response")
total_balance=$(jq -r '.total_balance // .balance' <<< "$response")
currency=$(jq -r '.currency' <<< "$response")
spend_today=$(jq -r '.spend_today // 0' <<< "$response")

# Format as positive for spend
spend_today=$((-spend_today))

echo "Current Balance: $(monzo_format_money "$balance" "$currency")"

# Only show total if different from balance (i.e., pots exist)
if [[ "$balance" != "$total_balance" ]]; then
  echo "Total (with pots): $(monzo_format_money "$total_balance" "$currency")"
fi

echo "Spent today: $(monzo_format_money "$spend_today" "$currency")"
```

### scripts/feed.sh

```shell
#!/bin/bash
# Send custom notifications to Monzo app
# Usage: feed [options]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib/monzo.sh"

# Parse arguments
ARG_ACCOUNT_ID=""
TITLE=""
BODY=""
IMAGE_URL=""
ACTION_URL=""
BG_COLOR="#FF0000"
TITLE_COLOR="#FFFFFF"
BODY_COLOR="#FFFFFF"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --title)
      TITLE="$2"
      shift 2
      ;;
    --body)
      BODY="$2"
      shift 2
      ;;
    --image-url)
      IMAGE_URL="$2"
      shift 2
      ;;
    --url)
      ACTION_URL="$2"
      shift 2
      ;;
    --bg-color)
      BG_COLOR="$2"
      shift 2
      ;;
    --title-color)
      TITLE_COLOR="$2"
      shift 2
      ;;
    --body-color)
      BODY_COLOR="$2"
      shift 2
      ;;
    --account-id)
      ARG_ACCOUNT_ID="$2"
      shift 2
      ;;
    -h|--help)
      echo "Usage: feed [options]"
      echo ""
      echo "Send custom notifications to Monzo app"
      echo ""
      echo "Options:"
      echo "  --title TEXT         Feed item title (required)"
      echo "  --body TEXT          Feed item body"
      echo "  --image-url URL      Image URL"
      echo "  --url URL            URL to open when tapped"
      echo "  --bg-color HEX       Background color (default: #FF0000)"
      echo "  --title-color HEX    Title color (default: #FFFFFF)"
      echo "  --body-color HEX     Body color (default: #FFFFFF)"
      echo "  --account-id ID      Account ID (uses default if not specified)"
      echo "  -h, --help           Show this help message"
      echo ""
      echo "Examples:"
      echo "  feed --title \"Remember to check gym schedule\""
      echo "  feed --title \"Package Delivered\" --body \"Your Amazon order arrived\""
      echo "  feed --title \"Savings Goal!\" --bg-color \"#14233C\" --title-color \"#00D4FF\""
      exit 0
      ;;
    acc_*)
      ARG_ACCOUNT_ID="$1"
      shift
      ;;
    *)
      echo "Error: Unknown option: $1" >&2
      echo "Use --help for usage information" >&2
      exit 1
      ;;
  esac
done

# Validate required parameters
if [[ -z "$TITLE" ]]; then
  echo "Error: --title is required" >&2
  exit 1
fi

# Validate color formats
validate_color() {
  local color="$1"
  if [[ ! "$color" =~ ^#[0-9A-Fa-f]{6}$ ]]; then
    echo "Error: Invalid color format: $color (use #RRGGBB)" >&2
    exit 1
  fi
}

validate_color "$BG_COLOR"
validate_color "$TITLE_COLOR"
validate_color "$BODY_COLOR"

# Load credentials
monzo_load_credentials

# Get account ID
ACCOUNT_ID=$(monzo_ensure_account_id "$ARG_ACCOUNT_ID") || exit 1

# Build params JSON
params=$(jq -n \
  --arg title "$TITLE" \
  --arg body "$BODY" \
  --arg image_url "$IMAGE_URL" \
  --arg bg_color "$BG_COLOR" \
  --arg title_color "$TITLE_COLOR" \
  --arg body_color "$BODY_COLOR" \
  '{
    title: $title,
    body: $body,
    background_color: $bg_color,
    title_color: $title_color,
    body_color: $body_color
  } + (if $image_url != "" then {image_url: $image_url} else {} end)')

# Build POST data
POST_DATA="account_id=$ACCOUNT_ID&type=basic&params=$(jq -r '@uri' <<< "$params")"

# Add URL if provided
if [[ -n "$ACTION_URL" ]]; then
  POST_DATA="$POST_DATA&url=$(jq -rn --arg url "$ACTION_URL" '$url | @uri')"
fi

# Create feed item
response=$(monzo_api_call POST "/feed" -d "$POST_DATA")

# Check for errors
error=$(jq -r '.error // empty' <<< "$response")
if [[ -n "$error" ]]; then
  echo "Error: $error" >&2
  exit 1
fi

echo "✓ Feed item created"
```

### scripts/lib/monzo.sh

```shell
#!/bin/bash
# Monzo API helper library
# Shared functions for authentication, API calls, and formatting

set -euo pipefail

# Constants
MONZO_API_BASE="${MONZO_API_BASE:-https://api.monzo.com}"
CREDENTIALS_DIR="${OPENCLAW_CREDENTIALS_DIR:-${CLAWDBOT_CREDENTIALS_DIR:-${HOME}/.openclaw/credentials}}"
CREDENTIALS_FILE="${CREDENTIALS_DIR}/monzo.json"

# Global variables (loaded from credentials)
CREDENTIALS=""
CLIENT_ID=""
CLIENT_SECRET=""
ACCESS_TOKEN=""
REFRESH_TOKEN=""
TOKEN_EXPIRY=0
ACCOUNT_ID=""

# ============================================================================
# Credential Management
# ============================================================================

# Encrypt JSON credentials to file
monzo_encrypt_credentials() {
  local json="$1"

  if [[ -z "${MONZO_KEYRING_PASSWORD:-}" ]]; then
    echo "Error: MONZO_KEYRING_PASSWORD not set" >&2
    return 1
  fi

  echo "$json" | openssl enc -aes-256-cbc \
    -salt -pbkdf2 -iter 100000 \
    -pass env:MONZO_KEYRING_PASSWORD \
    -out "$CREDENTIALS_FILE" 2>/dev/null
}

# Decrypt credentials from file
monzo_decrypt_credentials() {
  if [[ ! -f "$CREDENTIALS_FILE" ]]; then
    echo "Error: Credentials file not found at $CREDENTIALS_FILE" >&2
    echo "Run 'scripts/setup' to configure Monzo authentication" >&2
    return 1
  fi

  if [[ -z "${MONZO_KEYRING_PASSWORD:-}" ]]; then
    echo "Error: MONZO_KEYRING_PASSWORD not set" >&2
    return 1
  fi

  openssl enc -aes-256-cbc -d \
    -salt -pbkdf2 -iter 100000 \
    -pass env:MONZO_KEYRING_PASSWORD \
    -in "$CREDENTIALS_FILE" 2>/dev/null || {
      echo "Error: Failed to decrypt credentials (wrong password?)" >&2
      return 1
    }
}

# Load credentials into memory
monzo_load_credentials() {
  CREDENTIALS=$(monzo_decrypt_credentials) || return 1

  CLIENT_ID=$(jq -r '.client_id // empty' <<< "$CREDENTIALS")
  CLIENT_SECRET=$(jq -r '.client_secret // empty' <<< "$CREDENTIALS")
  ACCESS_TOKEN=$(jq -r '.access_token // empty' <<< "$CREDENTIALS")
  REFRESH_TOKEN=$(jq -r '.refresh_token // empty' <<< "$CREDENTIALS")
  TOKEN_EXPIRY=$(jq -r '.token_expiry // 0' <<< "$CREDENTIALS")
  ACCOUNT_ID=$(jq -r '.account_id // empty' <<< "$CREDENTIALS")

  if [[ -z "$ACCESS_TOKEN" ]]; then
    echo "Error: No access token in credentials" >&2
    return 1
  fi
}

# Save updated credentials to disk
monzo_save_credentials() {
  local json
  json=$(jq -n \
    --arg client_id "$CLIENT_ID" \
    --arg client_secret "$CLIENT_SECRET" \
    --arg access_token "$ACCESS_TOKEN" \
    --arg refresh_token "$REFRESH_TOKEN" \
    --arg token_expiry "$TOKEN_EXPIRY" \
    --arg account_id "$ACCOUNT_ID" \
    '{
      client_id: $client_id,
      client_secret: $client_secret,
      access_token: $access_token,
      refresh_token: $refresh_token,
      token_expiry: ($token_expiry | tonumber),
      account_id: $account_id
    }')

  monzo_encrypt_credentials "$json"
}

# ============================================================================
# Token Management
# ============================================================================

# Check if token needs refresh (< 10 minutes remaining)
monzo_check_expiry() {
  local now
  now=$(date +%s)

  if (( TOKEN_EXPIRY - now < 600 )); then
    monzo_refresh_token
  fi
}

# Refresh access token using refresh token
monzo_refresh_token() {
  if [[ -z "$REFRESH_TOKEN" ]]; then
    echo "Error: No refresh token available" >&2
    return 1
  fi

  local response
  response=$(curl -s -X POST "$MONZO_API_BASE/oauth2/token" \
    --data-urlencode "grant_type=refresh_token" \
    --data-urlencode "client_id=$CLIENT_ID" \
    --data-urlencode "client_secret=$CLIENT_SECRET" \
    --data-urlencode "refresh_token=$REFRESH_TOKEN")

  local error
  error=$(jq -r '.error // empty' <<< "$response")

  if [[ -n "$error" ]]; then
    echo "Error refreshing token: $error" >&2
    echo "Response: $response" >&2
    return 1
  fi

  ACCESS_TOKEN=$(jq -r '.access_token' <<< "$response")
  REFRESH_TOKEN=$(jq -r '.refresh_token // empty' <<< "$response")

  # If no new refresh token provided, keep the old one
  if [[ -z "$REFRESH_TOKEN" || "$REFRESH_TOKEN" == "null" ]]; then
    REFRESH_TOKEN=$(jq -r '.refresh_token' <<< "$CREDENTIALS")
  fi

  # Token expires in 6 hours, calculate expiry timestamp
  local expires_in
  expires_in=$(jq -r '.expires_in // 21600' <<< "$response")
  TOKEN_EXPIRY=$(($(date +%s) + expires_in))

  # Save updated credentials
  monzo_save_credentials

  # Update in-memory credentials
  CREDENTIALS=$(jq \
    --arg access_token "$ACCESS_TOKEN" \
    --arg refresh_token "$REFRESH_TOKEN" \
    --arg token_expiry "$TOKEN_EXPIRY" \
    '.access_token = $access_token | .refresh_token = $refresh_token | .token_expiry = ($token_expiry | tonumber)' \
    <<< "$CREDENTIALS")
}

# ============================================================================
# API Calls
# ============================================================================

# Make authenticated API call
# Usage: monzo_api_call GET /path [--data "key=value"]
monzo_api_call() {
  local method="$1"
  local path="$2"
  shift 2

  # Check token expiry before making call
  monzo_check_expiry

  local url="$MONZO_API_BASE$path"
  local response
  local http_code

  # Make the API call
  if [[ "$method" == "GET" ]]; then
    response=$(curl -s -w "\n%{http_code}" \
      -H "Authorization: Bearer $ACCESS_TOKEN" \
      "$url" "$@")
  else
    response=$(curl -s -w "\n%{http_code}" -X "$method" \
      -H "Authorization: Bearer $ACCESS_TOKEN" \
      "$url" "$@")
  fi

  # Split response and HTTP code
  http_code=$(tail -n1 <<< "$response")
  response=$(sed '$ d' <<< "$response")

  # Handle 401 Unauthorized - token expired
  if [[ "$http_code" == "401" ]]; then
    echo "Token expired, refreshing..." >&2
    monzo_refresh_token || return 1

    # Retry the request with new token
    if [[ "$method" == "GET" ]]; then
      response=$(curl -s -w "\n%{http_code}" \
        -H "Authorization: Bearer $ACCESS_TOKEN" \
        "$url" "$@")
    else
      response=$(curl -s -w "\n%{http_code}" -X "$method" \
        -H "Authorization: Bearer $ACCESS_TOKEN" \
        "$url" "$@")
    fi

    http_code=$(tail -n1 <<< "$response")
    response=$(sed '$ d' <<< "$response")
  fi

  # Check for errors
  if [[ "$http_code" != "200" && "$http_code" != "201" ]]; then
    local error_msg
    error_msg=$(jq -r '.message // .error // "Unknown error"' <<< "$response" 2>/dev/null || echo "HTTP $http_code")
    echo "Error: $error_msg (HTTP $http_code)" >&2

    # Only show full response if DEBUG mode is enabled
    if [[ "${DEBUG:-0}" == "1" ]]; then
      echo "Debug response: $(monzo_sanitize_error "$response")" >&2
    fi
    return 1
  fi

  echo "$response"
}

# ============================================================================
# Helper Functions
# ============================================================================

# Sanitize error response to prevent information disclosure
monzo_sanitize_error() {
  local response="$1"
  # Redact sensitive IDs from error output
  echo "$response" | sed 's/acc_[a-zA-Z0-9_]*/acc_REDACTED/g' \
    | sed 's/user_[a-zA-Z0-9_]*/user_REDACTED/g' \
    | sed 's/tx_[a-zA-Z0-9_]*/tx_REDACTED/g' \
    | sed 's/pot_[a-zA-Z0-9_]*/pot_REDACTED/g'
}

# URL encode a string for safe use in URLs and form data
monzo_urlencode() {
  local string="$1"
  jq -nr --arg str "$string" '$str | @uri'
}

# Validate Monzo ID formats
monzo_validate_account_id() {
  local id="$1"
  if [[ ! "$id" =~ ^acc_[a-zA-Z0-9_]+$ ]]; then
    echo "Error: Invalid account ID format: $id (expected acc_...)" >&2
    return 1
  fi
}

monzo_validate_pot_id() {
  local id="$1"
  if [[ ! "$id" =~ ^pot_[a-zA-Z0-9_]+$ ]]; then
    echo "Error: Invalid pot ID format: $id (expected pot_...)" >&2
    return 1
  fi
}

monzo_validate_transaction_id() {
  local id="$1"
  if [[ ! "$id" =~ ^tx_[a-zA-Z0-9_]+$ ]]; then
    echo "Error: Invalid transaction ID format: $id (expected tx_...)" >&2
    return 1
  fi
}

# Format pence to pounds with currency symbol
monzo_format_money() {
  local pence="$1"
  local currency="${2:-GBP}"

  if [[ "$pence" == "null" || -z "$pence" ]]; then
    echo "-"
    return
  fi

  if [[ "$currency" == "GBP" ]]; then
    printf "£%.2f" "$(echo "scale=2; $pence / 100" | bc)"
  else
    printf "%.2f %s" "$(echo "scale=2; $pence / 100" | bc)" "$currency"
  fi
}

# Parse date to ISO 8601 format
# Supports: "7d" (7 days ago), "YYYY-MM-DD", ISO 8601
monzo_parse_date() {
  local input="$1"

  if [[ -z "$input" ]]; then
    echo ""
    return
  fi

  if [[ "$input" =~ ^[0-9]+d$ ]]; then
    # Relative days (e.g., "7d" = 7 days ago)
    local days="${input%d}"
    date -u -d "$days days ago" +%Y-%m-%dT%H:%M:%SZ
  elif [[ "$input" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]; then
    # YYYY-MM-DD to RFC3339
    date -u -d "$input" +%Y-%m-%dT%H:%M:%SZ
  else
    # Assume already RFC3339 or valid date format
    echo "$input"
  fi
}

# Get account ID from argument or use default
monzo_ensure_account_id() {
  local arg_account_id="$1"

  if [[ -n "$arg_account_id" ]]; then
    echo "$arg_account_id"
  elif [[ -n "$ACCOUNT_ID" ]]; then
    echo "$ACCOUNT_ID"
  else
    echo "Error: No account ID specified. Set default in credentials or pass as argument" >&2
    return 1
  fi
}

# Generate unique dedupe ID for idempotent operations
monzo_generate_dedupe_id() {
  echo "dedupe_$(openssl rand -hex 16)"
}

# Format date for display (YYYY-MM-DD)
monzo_format_date() {
  local iso_date="$1"
  date -d "$iso_date" +%Y-%m-%d 2>/dev/null || echo "$iso_date"
}

# ============================================================================
# Initialization
# ============================================================================

# Validate environment
if [[ -z "${MONZO_KEYRING_PASSWORD:-}" ]]; then
  echo "Error: MONZO_KEYRING_PASSWORD environment variable not set" >&2
  echo "This password is required to decrypt stored credentials" >&2
  exit 1
fi
```

### scripts/pots.sh

```shell
#!/bin/bash
# Manage Monzo savings pots
# Usage: pots [command] [options]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib/monzo.sh"

# Parse arguments
COMMAND="list"
OUTPUT_MODE="human"
ARG_ACCOUNT_ID=""
POT_ID=""
AMOUNT=""
DEDUPE_ID=""

# Parse command if provided
if [[ $# -gt 0 && ! "$1" =~ ^- && ! "$1" =~ ^acc_ ]]; then
  COMMAND="$1"
  shift
fi

while [[ $# -gt 0 ]]; do
  case "$1" in
    --account-id)
      ARG_ACCOUNT_ID="$2"
      shift 2
      ;;
    --dedupe-id)
      DEDUPE_ID="$2"
      shift 2
      ;;
    --json)
      OUTPUT_MODE="json"
      shift
      ;;
    -h|--help)
      echo "Usage: pots [command] [options]"
      echo ""
      echo "Manage savings pots"
      echo ""
      echo "Commands:"
      echo "  list                     List all pots (default)"
      echo "  deposit POT_ID AMOUNT    Deposit to pot (amount in pence)"
      echo "  withdraw POT_ID AMOUNT   Withdraw from pot (amount in pence)"
      echo ""
      echo "Options:"
      echo "  --account-id ID          Account ID (uses default if not specified)"
      echo "  --dedupe-id ID           Idempotency key (auto-generated if not provided)"
      echo "  --json                   Output raw JSON response"
      echo "  -h, --help               Show this help message"
      echo ""
      echo "Examples:"
      echo "  pots"
      echo "  pots list --json"
      echo "  pots deposit pot_... 5000   # Deposit £50"
      echo "  pots withdraw pot_... 2000  # Withdraw £20"
      exit 0
      ;;
    acc_*)
      ARG_ACCOUNT_ID="$1"
      shift
      ;;
    pot_*)
      POT_ID="$1"
      shift
      ;;
    *)
      # Check if it's a numeric amount
      if [[ "$1" =~ ^[0-9]+$ ]]; then
        AMOUNT="$1"
        shift
      else
        echo "Error: Unknown option: $1" >&2
        echo "Use --help for usage information" >&2
        exit 1
      fi
      ;;
  esac
done

# Load credentials
monzo_load_credentials

# Get account ID
ACCOUNT_ID=$(monzo_ensure_account_id "$ARG_ACCOUNT_ID") || exit 1

# Handle deposit command
if [[ "$COMMAND" == "deposit" ]]; then
  if [[ -z "$POT_ID" ]]; then
    echo "Error: POT_ID required for deposit" >&2
    echo "Usage: pots deposit POT_ID AMOUNT" >&2
    exit 1
  fi

  if [[ -z "$AMOUNT" ]]; then
    echo "Error: AMOUNT required for deposit (in pence)" >&2
    echo "Usage: pots deposit POT_ID AMOUNT" >&2
    exit 1
  fi

  # Generate dedupe ID if not provided
  if [[ -z "$DEDUPE_ID" ]]; then
    DEDUPE_ID=$(monzo_generate_dedupe_id)
  fi

  response=$(monzo_api_call PUT "/pots/$POT_ID/deposit" \
    -d "source_account_id=$ACCOUNT_ID" \
    -d "amount=$AMOUNT" \
    -d "dedupe_id=$DEDUPE_ID")

  if [[ "$OUTPUT_MODE" == "json" ]]; then
    echo "$response"
    exit 0
  fi

  # Human-readable output
  pot_name=$(jq -r '.name' <<< "$response")
  new_balance=$(jq -r '.balance' <<< "$response")
  currency=$(jq -r '.currency' <<< "$response")

  echo "✓ Deposited $(monzo_format_money "$AMOUNT" "$currency") to $pot_name"
  echo "New balance: $(monzo_format_money "$new_balance" "$currency")"
  exit 0
fi

# Handle withdraw command
if [[ "$COMMAND" == "withdraw" ]]; then
  if [[ -z "$POT_ID" ]]; then
    echo "Error: POT_ID required for withdraw" >&2
    echo "Usage: pots withdraw POT_ID AMOUNT" >&2
    exit 1
  fi

  if [[ -z "$AMOUNT" ]]; then
    echo "Error: AMOUNT required for withdraw (in pence)" >&2
    echo "Usage: pots withdraw POT_ID AMOUNT" >&2
    exit 1
  fi

  # Generate dedupe ID if not provided
  if [[ -z "$DEDUPE_ID" ]]; then
    DEDUPE_ID=$(monzo_generate_dedupe_id)
  fi

  response=$(monzo_api_call PUT "/pots/$POT_ID/withdraw" \
    -d "destination_account_id=$ACCOUNT_ID" \
    -d "amount=$AMOUNT" \
    -d "dedupe_id=$DEDUPE_ID")

  if [[ "$OUTPUT_MODE" == "json" ]]; then
    echo "$response"
    exit 0
  fi

  # Human-readable output
  pot_name=$(jq -r '.name' <<< "$response")
  new_balance=$(jq -r '.balance' <<< "$response")
  currency=$(jq -r '.currency' <<< "$response")

  echo "✓ Withdrew $(monzo_format_money "$AMOUNT" "$currency") from $pot_name"
  echo "New balance: $(monzo_format_money "$new_balance" "$currency")"
  exit 0
fi

# Handle list command (default)
if [[ "$COMMAND" == "list" ]]; then
  response=$(monzo_api_call GET "/pots?current_account_id=$ACCOUNT_ID")

  # JSON mode
  if [[ "$OUTPUT_MODE" == "json" ]]; then
    echo "$response"
    exit 0
  fi

  # Human-readable mode
  pots=$(jq -r '.pots // []' <<< "$response")
  count=$(jq 'length' <<< "$pots")

  if [[ "$count" == "0" ]]; then
    echo "No pots found"
    exit 0
  fi

  # Display pots in table format
  printf "%-25s %-12s %-12s %s\n" "NAME" "BALANCE" "GOAL" "ID"
  printf "%-25s %-12s %-12s %s\n" "=========================" "============" "============" "===================="

  jq -r '.[] | select(.deleted == false) |
    [
      .name,
      (.balance | tostring),
      (.currency),
      (if .goal_amount then (.goal_amount | tostring) else "null" end),
      .id
    ] | @tsv' <<< "$pots" | \
  while IFS=$'\t' read -r name balance currency goal pot_id; do
    formatted_balance=$(monzo_format_money "$balance" "$currency")

    if [[ "$goal" != "null" ]]; then
      formatted_goal=$(monzo_format_money "$goal" "$currency")
    else
      formatted_goal="-"
    fi

    # Truncate name if too long
    if [[ ${#name} -gt 25 ]]; then
      name="${name:0:22}..."
    fi

    printf "%-25s %-12s %-12s %s\n" "$name" "$formatted_balance" "$formatted_goal" "$pot_id"
  done

  echo ""
  echo "Total: $count pot(s)"
  exit 0
fi

echo "Error: Unknown command: $COMMAND" >&2
echo "Use --help for usage information" >&2
exit 1
```

### scripts/receipt.sh

```shell
#!/bin/bash
# Manage transaction receipts
# Usage: receipt [command] [options]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib/monzo.sh"

# Parse arguments
COMMAND=""
TRANSACTION_ID=""
EXTERNAL_ID=""
MERCHANT=""
TOTAL=""
CURRENCY="GBP"
ITEMS=()
JSON_FILE=""

# Parse command if provided
if [[ $# -gt 0 && "$1" =~ ^(create|get|delete)$ ]]; then
  COMMAND="$1"
  shift

  # Get transaction/external ID for command
  if [[ $# -gt 0 && ! "$1" =~ ^- ]]; then
    if [[ "$COMMAND" == "create" ]]; then
      TRANSACTION_ID="$1"
    else
      EXTERNAL_ID="$1"
    fi
    shift
  fi
fi

while [[ $# -gt 0 ]]; do
  case "$1" in
    --external-id)
      EXTERNAL_ID="$2"
      shift 2
      ;;
    --merchant)
      MERCHANT="$2"
      shift 2
      ;;
    --total)
      TOTAL="$2"
      shift 2
      ;;
    --currency)
      CURRENCY="$2"
      shift 2
      ;;
    --item)
      ITEMS+=("$2")
      shift 2
      ;;
    --json)
      JSON_FILE="$2"
      shift 2
      ;;
    -h|--help)
      echo "Usage: receipt [command] [options]"
      echo ""
      echo "Manage transaction receipts"
      echo ""
      echo "Commands:"
      echo "  create TRANSACTION_ID   Create receipt for transaction"
      echo "  get EXTERNAL_ID         Retrieve receipt"
      echo "  delete EXTERNAL_ID      Delete receipt"
      echo ""
      echo "Options (for create):"
      echo "  --external-id ID        External ID (auto-generated if not set)"
      echo "  --merchant NAME         Merchant name"
      echo "  --total AMOUNT          Total in pence (required for manual creation)"
      echo "  --currency CODE         Currency code (default: GBP)"
      echo "  --item \"DESC:AMOUNT\"    Line item, can be repeated"
      echo "  --json FILE             Full receipt JSON from file"
      echo ""
      echo "Examples:"
      echo "  receipt create tx_... --merchant \"Tesco\" --total 4523 \\"
      echo "    --item \"Milk:199\" --item \"Bread:145\" --item \"Eggs:279\""
      echo "  receipt create tx_... --json receipt.json"
      echo "  receipt get ext_12345"
      echo "  receipt delete ext_12345"
      exit 0
      ;;
    tx_*)
      TRANSACTION_ID="$1"
      shift
      ;;
    ext_*)
      EXTERNAL_ID="$1"
      shift
      ;;
    *)
      echo "Error: Unknown option: $1" >&2
      echo "Use --help for usage information" >&2
      exit 1
      ;;
  esac
done

# Load credentials
monzo_load_credentials

# Handle get command
if [[ "$COMMAND" == "get" ]]; then
  if [[ -z "$EXTERNAL_ID" ]]; then
    echo "Error: EXTERNAL_ID required for get" >&2
    echo "Usage: receipt get EXTERNAL_ID" >&2
    exit 1
  fi

  response=$(monzo_api_call GET "/transaction-receipts?external_id=$EXTERNAL_ID")

  # Pretty print the receipt
  echo "$response" | jq '.'
  exit 0
fi

# Handle delete command
if [[ "$COMMAND" == "delete" ]]; then
  if [[ -z "$EXTERNAL_ID" ]]; then
    echo "Error: EXTERNAL_ID required for delete" >&2
    echo "Usage: receipt delete EXTERNAL_ID" >&2
    exit 1
  fi

  response=$(monzo_api_call DELETE "/transaction-receipts?external_id=$EXTERNAL_ID")

  echo "✓ Receipt deleted"
  exit 0
fi

# Handle create command
if [[ "$COMMAND" == "create" ]]; then
  if [[ -z "$TRANSACTION_ID" ]]; then
    echo "Error: TRANSACTION_ID required for create" >&2
    echo "Usage: receipt create TRANSACTION_ID [options]" >&2
    exit 1
  fi

  # Generate external ID if not provided
  if [[ -z "$EXTERNAL_ID" ]]; then
    EXTERNAL_ID="ext_$(date +%Y%m%d)_$(monzo_generate_dedupe_id)"
  fi

  # If JSON file provided, use that
  if [[ -n "$JSON_FILE" ]]; then
    if [[ ! -f "$JSON_FILE" ]]; then
      echo "Error: JSON file not found: $JSON_FILE" >&2
      exit 1
    fi

    receipt_json=$(cat "$JSON_FILE")

    # Add external_id and transaction_id if not in JSON
    receipt_json=$(jq \
      --arg external_id "$EXTERNAL_ID" \
      --arg transaction_id "$TRANSACTION_ID" \
      '. + {external_id: $external_id, transaction_id: $transaction_id}' \
      <<< "$receipt_json")
  else
    # Build receipt JSON from parameters
    if [[ -z "$TOTAL" ]]; then
      echo "Error: --total required when creating receipt manually" >&2
      exit 1
    fi

    # Build items array
    items_json="[]"
    for item_str in "${ITEMS[@]}"; do
      if [[ "$item_str" =~ ^([^:]+):([0-9]+)$ ]]; then
        desc="${BASH_REMATCH[1]}"
        amount="${BASH_REMATCH[2]}"

        items_json=$(jq \
          --arg desc "$desc" \
          --arg amount "$amount" \
          '. += [{
            description: $desc,
            quantity: 1,
            amount: ($amount | tonumber),
            currency: "GBP",
            units: 1
          }]' \
          <<< "$items_json")
      else
        echo "Error: Invalid item format: $item_str (should be DESC:AMOUNT)" >&2
        exit 1
      fi
    done

    # Build full receipt JSON
    receipt_json=$(jq -n \
      --arg external_id "$EXTERNAL_ID" \
      --arg transaction_id "$TRANSACTION_ID" \
      --arg total "$TOTAL" \
      --arg currency "$CURRENCY" \
      --argjson items "$items_json" \
      --arg merchant "$MERCHANT" \
      '{
        external_id: $external_id,
        transaction_id: $transaction_id,
        total: ($total | tonumber),
        currency: $currency,
        items: $items
      } + (if $merchant != "" then {
        merchant: {
          name: $merchant,
          online: false
        }
      } else {} end)')
  fi

  # Check token expiry before making the request
  monzo_check_expiry

  # Create the receipt
  response=$(curl -s -X PUT "$MONZO_API_BASE/transaction-receipts" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: application/json" \
    -d "$receipt_json")

  # Check for errors
  error=$(jq -r '.error // empty' <<< "$response")
  if [[ -n "$error" ]]; then
    echo "Error: $error" >&2
    message=$(jq -r '.message // empty' <<< "$response")
    if [[ -n "$message" ]]; then
      echo "Message: $message" >&2
    fi
    echo "Response: $response" >&2
    exit 1
  fi

  echo "✓ Receipt created"
  echo "External ID: $EXTERNAL_ID"
  exit 0
fi

echo "Error: Command required (create, get, delete)" >&2
echo "Use --help for usage information" >&2
exit 1
```

### scripts/setup.sh

```shell
#!/bin/bash
# Monzo OAuth setup - one-time configuration
# Usage: setup [--reset] [--continue] [--non-interactive ...]
#
# Interactive mode (default):
#   setup
#   setup --reset
#
# Non-interactive mode:
#   setup --non-interactive --client-id ID --client-secret SECRET --auth-code CODE
#
# Continue mode (resume after SCA approval):
#   setup --continue

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CREDENTIALS_DIR="${OPENCLAW_CREDENTIALS_DIR:-${CLAWDBOT_CREDENTIALS_DIR:-${HOME}/.openclaw/credentials}}"
CREDENTIALS_FILE="${CREDENTIALS_DIR}/monzo.json"
MONZO_API_BASE="${MONZO_API_BASE:-https://api.monzo.com}"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Mode flags
RESET_MODE=false
CONTINUE_MODE=false
NON_INTERACTIVE=false
ARG_CLIENT_ID=""
ARG_CLIENT_SECRET=""
ARG_AUTH_CODE=""

# ============================================================================
# Helper Functions
# ============================================================================

print_step() {
  echo -e "${BLUE}$1${NC}"
}

print_success() {
  echo -e "${GREEN}✓${NC} $1"
}

print_info() {
  echo -e "${YELLOW}ℹ${NC} $1"
}

print_error() {
  echo -e "${RED}✗${NC} $1" >&2
}

print_sca_instructions() {
  echo ""
  echo -e "${YELLOW}════════════════════════════════════════════════════════════════${NC}"
  echo -e "${YELLOW}  IMPORTANT: Strong Customer Authentication (SCA) Required${NC}"
  echo -e "${YELLOW}════════════════════════════════════════════════════════════════${NC}"
  echo ""
  echo "Monzo requires you to approve API access in your app:"
  echo ""
  echo "  1. Open the Monzo app on your phone"
  echo "  2. Look for a notification about 'API access'"
  echo "  3. Tap to approve the connection"
  echo ""
  echo "If you don't see a notification:"
  echo "  • Go to Account → Settings → Privacy & Security"
  echo "  • Find 'Manage connected apps' and approve from there"
  echo ""
}

# Encrypt and save credentials
save_credentials() {
  local json="$1"

  if [[ -z "${MONZO_KEYRING_PASSWORD:-}" ]]; then
    print_error "MONZO_KEYRING_PASSWORD not set"
    exit 1
  fi

  mkdir -p "$CREDENTIALS_DIR"

  echo "$json" | openssl enc -aes-256-cbc \
    -salt -pbkdf2 -iter 100000 \
    -pass env:MONZO_KEYRING_PASSWORD \
    -out "$CREDENTIALS_FILE" 2>/dev/null

  chmod 600 "$CREDENTIALS_FILE"
}

# Decrypt credentials from file
load_credentials() {
  if [[ ! -f "$CREDENTIALS_FILE" ]]; then
    return 1
  fi

  if [[ -z "${MONZO_KEYRING_PASSWORD:-}" ]]; then
    return 1
  fi

  openssl enc -aes-256-cbc -d \
    -salt -pbkdf2 -iter 100000 \
    -pass env:MONZO_KEYRING_PASSWORD \
    -in "$CREDENTIALS_FILE" 2>/dev/null
}

# Sanitize sensitive data from responses
sanitize_response() {
  local response="$1"
  echo "$response" | sed 's/acc_[a-zA-Z0-9_]*/acc_REDACTED/g' \
    | sed 's/user_[a-zA-Z0-9_]*/user_REDACTED/g' \
    | sed 's/"client_secret":"[^"]*"/"client_secret":"REDACTED"/g' \
    | sed 's/"access_token":"[^"]*"/"access_token":"REDACTED"/g' \
    | sed 's/"refresh_token":"[^"]*"/"refresh_token":"REDACTED"/g'
}

# Check if error is SCA-related
is_sca_error() {
  local response="$1"
  local code
  code=$(jq -r '.code // empty' <<< "$response" 2>/dev/null)
  [[ "$code" == "forbidden.insufficient_permissions" ]]
}

# Fetch and set account ID
fetch_account_id() {
  local access_token="$1"
  
  local accounts_response
  accounts_response=$(curl -s -H "Authorization: Bearer $access_token" \
    "$MONZO_API_BASE/accounts")

  # Check for SCA error
  if is_sca_error "$accounts_response"; then
    print_sca_instructions
    echo "After approving, run: $SCRIPT_DIR/setup --continue"
    echo ""
    return 1
  fi

  # Check for other errors
  local error
  error=$(jq -r '.error // empty' <<< "$accounts_response")
  if [[ -n "$error" ]]; then
    print_error "Error fetching accounts: $error"
    if [[ "${DEBUG:-0}" == "1" ]]; then
      echo "Debug response: $(sanitize_response "$accounts_response")" >&2
    fi
    return 1
  fi

  # Get the first active retail account (prefer personal over joint/business)
  local account_id
  account_id=$(jq -r '(.accounts // [])[] | select(.closed == false and .type == "uk_retail") | .id' <<< "$accounts_response" 2>/dev/null | head -n1)
  
  # If no retail account, try any active account
  if [[ -z "$account_id" ]]; then
    account_id=$(jq -r '(.accounts // [])[] | select(.closed == false) | .id' <<< "$accounts_response" 2>/dev/null | head -n1)
  fi

  if [[ -z "$account_id" || "$account_id" == "null" ]]; then
    print_info "No active account found - you can set one later"
    echo ""
    return 0
  fi

  local account_desc
  account_desc=$(jq -r --arg id "$account_id" '(.accounts // [])[] | select(.id == $id) | .description // .type' <<< "$accounts_response" 2>/dev/null)

  echo "$account_id"
}

usage() {
  echo "Usage: setup [OPTIONS]"
  echo ""
  echo "Options:"
  echo "  --reset              Reset existing credentials and reconfigure"
  echo "  --continue           Continue setup after SCA approval (fetch account ID)"
  echo "  --non-interactive    Run without prompts (requires --client-id, --client-secret, --auth-code)"
  echo "  --client-id ID       OAuth client ID (for non-interactive mode)"
  echo "  --client-secret SEC  OAuth client secret (for non-interactive mode)"
  echo "  --auth-code CODE     Authorization code from redirect URL (for non-interactive mode)"
  echo "  --help               Show this help message"
  echo ""
  echo "Examples:"
  echo "  setup                                    # Interactive setup"
  echo "  setup --reset                            # Reset and reconfigure"
  echo "  setup --continue                         # Fetch account ID after SCA approval"
  echo "  setup --non-interactive --client-id oauth2client_xxx --client-secret mnzconf.xxx --auth-code eyJ..."
}

# ============================================================================
# Parse Arguments
# ============================================================================

while [[ $# -gt 0 ]]; do
  case $1 in
    --reset)
      RESET_MODE=true
      shift
      ;;
    --continue)
      CONTINUE_MODE=true
      shift
      ;;
    --non-interactive)
      NON_INTERACTIVE=true
      shift
      ;;
    --client-id)
      ARG_CLIENT_ID="$2"
      shift 2
      ;;
    --client-secret)
      ARG_CLIENT_SECRET="$2"
      shift 2
      ;;
    --auth-code)
      ARG_AUTH_CODE="$2"
      shift 2
      ;;
    --help|-h)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage
      exit 1
      ;;
  esac
done

# ============================================================================
# Environment Check
# ============================================================================

if [[ -z "${MONZO_KEYRING_PASSWORD:-}" ]]; then
  print_error "MONZO_KEYRING_PASSWORD environment variable not set"
  echo ""
  echo "This password is used to encrypt your Monzo credentials."
  echo "Add it to your shell environment or OpenClaw config:"
  echo ""
  echo "  export MONZO_KEYRING_PASSWORD='your-secure-password'"
  echo ""
  exit 1
fi

# ============================================================================
# Continue Mode - Just fetch account ID
# ============================================================================

if [[ "$CONTINUE_MODE" == true ]]; then
  echo ""
  print_step "Continuing setup - fetching account information..."
  echo ""

  CREDENTIALS=$(load_credentials) || {
    print_error "No existing credentials found. Run setup without --continue first."
    exit 1
  }

  ACCESS_TOKEN=$(jq -r '.access_token // empty' <<< "$CREDENTIALS")
  if [[ -z "$ACCESS_TOKEN" ]]; then
    print_error "No access token in credentials. Run setup without --continue."
    exit 1
  fi

  ACCOUNT_ID=$(fetch_account_id "$ACCESS_TOKEN") || exit 1

  if [[ -n "$ACCOUNT_ID" ]]; then
    # Update credentials with account ID
    UPDATED=$(echo "$CREDENTIALS" | jq --arg id "$ACCOUNT_ID" '.account_id = $id')
    save_credentials "$UPDATED"
    print_success "Default account set: $ACCOUNT_ID"
  fi

  echo ""
  print_success "Setup complete!"
  echo ""
  echo "Test with:"
  echo "  $SCRIPT_DIR/whoami"
  echo "  $SCRIPT_DIR/balance"
  echo ""
  exit 0
fi

# ============================================================================
# Main Setup Flow
# ============================================================================

echo ""
echo "╔════════════════════════════════════════╗"
echo "║      Monzo OAuth Setup Wizard          ║"
echo "╚════════════════════════════════════════╝"
echo ""

# Check for existing credentials
if [[ -f "$CREDENTIALS_FILE" && "$RESET_MODE" != true ]]; then
  if [[ "$NON_INTERACTIVE" == true ]]; then
    print_error "Credentials already exist. Use --reset to reconfigure."
    exit 1
  fi
  echo "Existing credentials found at: $CREDENTIALS_FILE"
  echo ""
  read -p "Reset and reconfigure? (y/N): " -n 1 -r
  echo ""
  if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Setup cancelled."
    exit 0
  fi
  rm -f "$CREDENTIALS_FILE"
fi

if [[ "$RESET_MODE" == true && -f "$CREDENTIALS_FILE" ]]; then
  rm -f "$CREDENTIALS_FILE"
  print_info "Existing credentials removed"
  echo ""
fi

# ============================================================================
# Get OAuth Client Credentials
# ============================================================================

if [[ "$NON_INTERACTIVE" == true ]]; then
  # Non-interactive mode - use arguments
  if [[ -z "$ARG_CLIENT_ID" || -z "$ARG_CLIENT_SECRET" || -z "$ARG_AUTH_CODE" ]]; then
    print_error "Non-interactive mode requires --client-id, --client-secret, and --auth-code"
    usage
    exit 1
  fi
  CLIENT_ID="$ARG_CLIENT_ID"
  CLIENT_SECRET="$ARG_CLIENT_SECRET"
  AUTH_CODE="$ARG_AUTH_CODE"
  print_success "Using provided credentials"
else
  # Interactive mode
  echo "This wizard will guide you through setting up Monzo API access."
  echo ""

  print_step "Step 1: OAuth Client Setup"
  echo ""
  echo "You need to create an OAuth client at: https://developers.monzo.com/"
  echo ""
  echo "Client settings:"
  echo "  • Name: OpenClaw (or your preferred name)"
  echo "  • Confidentiality: Confidential  ← IMPORTANT for refresh tokens"
  echo "  • Redirect URL: http://localhost"
  echo ""
  echo "After creating the client, you'll receive:"
  echo "  • Client ID (starts with 'oauth2client_')"
  echo "  • Client Secret (starts with 'mnzconf.')"
  echo ""

  read -p "Press Enter when you have your OAuth client ready..."
  echo ""

  read -p "Enter Client ID: " CLIENT_ID
  read -p "Enter Client Secret: " CLIENT_SECRET

  if [[ -z "$CLIENT_ID" || -z "$CLIENT_SECRET" ]]; then
    print_error "Client ID and Secret are required"
    exit 1
  fi

  # Validate client ID format
  if [[ ! "$CLIENT_ID" =~ ^oauth2client_ ]]; then
    print_info "Warning: Client ID should start with 'oauth2client_'"
  fi

  echo ""
  print_success "Client credentials received"

  # Step 2: Authorization URL
  print_step "Step 2: Authorization"
  echo ""

  STATE="clawd_$(date +%s)_$RANDOM"
  REDIRECT_URI="http://localhost"

  AUTH_URL="https://auth.monzo.com/?client_id=$CLIENT_ID&redirect_uri=$REDIRECT_URI&response_type=code&state=$STATE"

  echo "Visit this URL in your browser to authorize:"
  echo ""
  echo "  $AUTH_URL"
  echo ""
  echo "After authorizing, you'll be redirected to a page that won't load."
  echo "That's OK! Copy the ENTIRE URL from your browser's address bar."
  echo "(It will look like: http://localhost/?code=...&state=...)"
  echo ""

  read -p "Paste the redirect URL here: " REDIRECT_URL

  if [[ -z "$REDIRECT_URL" ]]; then
    print_error "Redirect URL is required"
    exit 1
  fi

  # Extract authorization code from URL
  AUTH_CODE=$(echo "$REDIRECT_URL" | sed -n 's/.*code=\([^&]*\).*/\1/p')

  if [[ -z "$AUTH_CODE" ]]; then
    print_error "Could not extract authorization code from URL"
    echo "Make sure you pasted the complete redirect URL"
    exit 1
  fi

  # Validate state (security check)
  URL_STATE=$(echo "$REDIRECT_URL" | sed -n 's/.*state=\([^&]*\).*/\1/p')
  if [[ "$URL_STATE" != "$STATE" ]]; then
    print_error "State parameter mismatch - possible CSRF attack"
    echo "Expected: $STATE"
    echo "Received: $URL_STATE"
    echo ""
    echo "This could indicate:"
    echo "  • You're using an authorization URL from a previous attempt"
    echo "  • Someone is trying to intercept your OAuth flow"
    echo ""
    echo "Please start fresh: $SCRIPT_DIR/setup --reset"
    exit 1
  fi

  echo ""
  print_success "Authorization code extracted"
fi

# ============================================================================
# Exchange Code for Tokens
# ============================================================================

print_step "Step 3: Exchanging code for tokens..."
echo ""

REDIRECT_URI="http://localhost"

TOKEN_RESPONSE=$(curl -s -X POST "$MONZO_API_BASE/oauth2/token" \
  --data-urlencode "grant_type=authorization_code" \
  --data-urlencode "client_id=$CLIENT_ID" \
  --data-urlencode "client_secret=$CLIENT_SECRET" \
  --data-urlencode "redirect_uri=$REDIRECT_URI" \
  --data-urlencode "code=$AUTH_CODE")

# Check for errors
ERROR=$(jq -r '.error // empty' <<< "$TOKEN_RESPONSE")
if [[ -n "$ERROR" ]]; then
  ERROR_DESC=$(jq -r '.error_description // empty' <<< "$TOKEN_RESPONSE")
  
  if [[ "$ERROR_DESC" == *"has been used"* ]]; then
    print_error "This authorization code has already been used"
    echo ""
    echo "Each code can only be used once. Please authorize again:"
    echo "  $SCRIPT_DIR/setup --reset"
    exit 1
  fi
  
  print_error "Token exchange failed: $ERROR"
  if [[ -n "$ERROR_DESC" ]]; then
    echo "Description: $ERROR_DESC"
  fi
  exit 1
fi

# Extract tokens
ACCESS_TOKEN=$(jq -r '.access_token' <<< "$TOKEN_RESPONSE")
REFRESH_TOKEN=$(jq -r '.refresh_token // empty' <<< "$TOKEN_RESPONSE")
EXPIRES_IN=$(jq -r '.expires_in // 21600' <<< "$TOKEN_RESPONSE")

if [[ -z "$ACCESS_TOKEN" || "$ACCESS_TOKEN" == "null" ]]; then
  print_error "Failed to obtain access token"
  echo "Response: $TOKEN_RESPONSE"
  exit 1
fi

if [[ -z "$REFRESH_TOKEN" || "$REFRESH_TOKEN" == "null" ]]; then
  print_info "Warning: No refresh token received"
  echo "Your OAuth client may not be set to 'Confidential'"
  echo "Tokens will expire and require manual re-authorization"
  REFRESH_TOKEN=""
fi

TOKEN_EXPIRY=$(($(date +%s) + EXPIRES_IN))

print_success "Tokens acquired"

# ============================================================================
# SAVE CREDENTIALS IMMEDIATELY (before fetching accounts)
# ============================================================================

print_step "Step 4: Saving credentials..."
echo ""

CREDENTIALS_JSON=$(jq -n \
  --arg client_id "$CLIENT_ID" \
  --arg client_secret "$CLIENT_SECRET" \
  --arg access_token "$ACCESS_TOKEN" \
  --arg refresh_token "$REFRESH_TOKEN" \
  --arg token_expiry "$TOKEN_EXPIRY" \
  --arg account_id "" \
  '{
    client_id: $client_id,
    client_secret: $client_secret,
    access_token: $access_token,
    refresh_token: $refresh_token,
    token_expiry: ($token_expiry | tonumber),
    account_id: $account_id
  }')

save_credentials "$CREDENTIALS_JSON"
print_success "Credentials saved to: $CREDENTIALS_FILE"

# ============================================================================
# Fetch Account Information (non-fatal if fails)
# ============================================================================

print_step "Step 5: Fetching account information..."
echo ""

ACCOUNT_ID=$(fetch_account_id "$ACCESS_TOKEN")
FETCH_STATUS=$?

if [[ $FETCH_STATUS -eq 0 && -n "$ACCOUNT_ID" ]]; then
  # Update credentials with account ID
  CREDENTIALS_JSON=$(jq --arg id "$ACCOUNT_ID" '.account_id = $id' <<< "$CREDENTIALS_JSON")
  save_credentials "$CREDENTIALS_JSON"
  print_success "Default account: $ACCOUNT_ID"
fi

# ============================================================================
# Summary
# ============================================================================

echo ""
echo "╔════════════════════════════════════════╗"
echo "║          Setup Complete!               ║"
echo "╚════════════════════════════════════════╝"
echo ""
print_success "Monzo API credentials saved"
print_success "Encrypted with MONZO_KEYRING_PASSWORD"

if [[ -n "$ACCOUNT_ID" ]]; then
  print_success "Default account configured"
  echo ""
  echo "Test with:"
  echo "  $SCRIPT_DIR/whoami"
  echo "  $SCRIPT_DIR/balance"
else
  echo ""
  print_info "Account not yet configured (SCA may be pending)"
  echo ""
  echo "After approving in the Monzo app, run:"
  echo "  $SCRIPT_DIR/setup --continue"
fi

if [[ -n "$REFRESH_TOKEN" ]]; then
  echo ""
  print_info "Tokens will automatically refresh when needed"
fi

echo ""
```

### scripts/transactions.sh

```shell
#!/bin/bash
# View, search, and annotate Monzo transactions
# Usage: transactions [options] [account-id]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib/monzo.sh"

# Parse arguments
OUTPUT_MODE="human"
ARG_ACCOUNT_ID=""
SINCE=""
BEFORE=""
LIMIT=""
SEARCH_TERM=""
TRANSACTION_ID=""
ANNOTATE_KEY=""
ANNOTATE_VALUE=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --since)
      SINCE=$(monzo_parse_date "$2")
      shift 2
      ;;
    --before)
      BEFORE=$(monzo_parse_date "$2")
      shift 2
      ;;
    --limit)
      LIMIT="$2"
      shift 2
      ;;
    --search)
      SEARCH_TERM="$2"
      shift 2
      ;;
    --id)
      TRANSACTION_ID="$2"
      shift 2
      ;;
    --annotate)
      if [[ "$2" =~ ^([^=]+)=(.*)$ ]]; then
        ANNOTATE_KEY="${BASH_REMATCH[1]}"
        ANNOTATE_VALUE="${BASH_REMATCH[2]}"
      else
        echo "Error: --annotate format should be KEY=VALUE" >&2
        exit 1
      fi
      shift 2
      ;;
    --json)
      OUTPUT_MODE="json"
      shift
      ;;
    -h|--help)
      echo "Usage: transactions [options] [account-id]"
      echo ""
      echo "View, search, and annotate transactions (newest first, paginated)"
      echo ""
      echo "Arguments:"
      echo "  account-id          Account ID (uses default if not specified)"
      echo ""
      echo "Options:"
      echo "  --since DATE        Start date (ISO 8601, YYYY-MM-DD, or '7d' for relative)"
      echo "  --before DATE       End date (ISO 8601 or YYYY-MM-DD)"
      echo "  --limit N           Max transactions to display"
      echo "  --search TERM       Filter by description/merchant/notes (client-side)"
      echo "  --id TX_ID          Get specific transaction"
      echo "  --annotate KEY=VAL  Add metadata to transaction (requires --id)"
      echo "  --json              Output raw JSON response"
      echo "  -h, --help          Show this help message"
      echo ""
      echo "Examples:"
      echo "  transactions                      # All available, newest first"
      echo "  transactions --limit 10           # 10 most recent"
      echo "  transactions --since 7d           # Last 7 days"
      echo "  transactions --since 30d --limit 20"
      echo "  transactions --search coffee"
      echo "  transactions --id tx_... --annotate category=groceries"
      exit 0
      ;;
    acc_*)
      ARG_ACCOUNT_ID="$1"
      shift
      ;;
    *)
      echo "Error: Unknown option: $1" >&2
      echo "Use --help for usage information" >&2
      exit 1
      ;;
  esac
done

# Load credentials
monzo_load_credentials

# Handle annotation
if [[ -n "$ANNOTATE_KEY" ]]; then
  if [[ -z "$TRANSACTION_ID" ]]; then
    echo "Error: --annotate requires --id to specify which transaction" >&2
    exit 1
  fi

  response=$(monzo_api_call PATCH "/transactions/$TRANSACTION_ID" \
    -d "metadata[$ANNOTATE_KEY]=$ANNOTATE_VALUE")

  if [[ "$OUTPUT_MODE" == "json" ]]; then
    echo "$response"
  else
    echo "✓ Transaction annotated: $ANNOTATE_KEY = $ANNOTATE_VALUE"
  fi
  exit 0
fi

# Handle single transaction lookup
if [[ -n "$TRANSACTION_ID" ]]; then
  response=$(monzo_api_call GET "/transactions/$TRANSACTION_ID?expand[]=merchant")

  if [[ "$OUTPUT_MODE" == "json" ]]; then
    echo "$response"
    exit 0
  fi

  tx=$(jq -r '.transaction' <<< "$response")
  created=$(jq -r '.created' <<< "$tx")
  amount=$(jq -r '.amount' <<< "$tx")
  currency=$(jq -r '.currency' <<< "$tx")
  description=$(jq -r '.description' <<< "$tx")
  merchant_name=$(jq -r '.merchant.name // "N/A"' <<< "$tx")
  category=$(jq -r '.category' <<< "$tx")
  notes=$(jq -r '.notes // ""' <<< "$tx")

  echo "Transaction: $TRANSACTION_ID"
  echo "Date: $(monzo_format_date "$created")"
  echo "Amount: $(monzo_format_money "$amount" "$currency")"
  echo "Description: $description"
  echo "Merchant: $merchant_name"
  echo "Category: $category"
  if [[ -n "$notes" ]]; then
    echo "Notes: $notes"
  fi

  metadata=$(jq -r '.metadata // {}' <<< "$tx")
  if [[ "$metadata" != "{}" ]]; then
    echo ""
    echo "Metadata:"
    jq -r 'to_entries[] | "  \(.key): \(.value)"' <<< "$metadata"
  fi

  exit 0
fi

# Get account ID
ACCOUNT_ID=$(monzo_ensure_account_id "$ARG_ACCOUNT_ID") || exit 1

# Paginated fetch of all transactions
all_transactions="[]"
cursor="${SINCE:-}"  # Start from --since if provided, otherwise API default
page=1
max_pages=50  # Safety limit (50 pages × 100 = 5000 transactions max)

while true; do
  # Build query
  QUERY="account_id=$ACCOUNT_ID&limit=100"
  
  if [[ -n "$cursor" ]]; then
    QUERY="$QUERY&since=$cursor"
  fi
  
  if [[ -n "$BEFORE" ]]; then
    QUERY="$QUERY&before=$BEFORE"
  fi
  
  # Fetch page
  response=$(monzo_api_call GET "/transactions?$QUERY&expand[]=merchant")
  batch=$(jq -r '.transactions' <<< "$response")
  batch_count=$(jq 'length' <<< "$batch")
  
  # No more transactions
  if [[ "$batch_count" == "0" ]]; then
    break
  fi
  
  # Merge into results
  all_transactions=$(jq -s '.[0] + .[1]' <<< "$all_transactions"$'\n'"$batch")
  
  # Progress indicator for large fetches (stderr)
  total=$(jq 'length' <<< "$all_transactions")
  if [[ $page -gt 1 || "$batch_count" == "100" ]]; then
    echo "Fetching... $total transactions" >&2
  fi
  
  # If we got fewer than 100, we've reached the end
  if [[ "$batch_count" -lt 100 ]]; then
    break
  fi
  
  # Use last transaction ID as cursor for next page
  cursor=$(jq -r '.[-1].id' <<< "$batch")
  ((page++))
  
  # Safety limit
  if [[ $page -gt $max_pages ]]; then
    echo "Warning: Hit pagination limit ($max_pages pages)" >&2
    break
  fi
done

transactions="$all_transactions"

# Sort newest first
transactions=$(jq 'sort_by(.created) | reverse' <<< "$transactions")

# Apply client-side search filter if specified
if [[ -n "$SEARCH_TERM" ]]; then
  transactions=$(jq --arg term "$SEARCH_TERM" \
    '[.[] | select(
      ((.description // "") | ascii_downcase | contains($term | ascii_downcase)) or
      ((.merchant.name // "") | ascii_downcase | contains($term | ascii_downcase)) or
      ((.notes // "") | ascii_downcase | contains($term | ascii_downcase))
    )]' \
    <<< "$transactions")
fi

# Apply limit after sorting (so we get the N most recent)
if [[ -n "$LIMIT" ]]; then
  transactions=$(jq --argjson n "$LIMIT" '.[:$n]' <<< "$transactions")
fi

# JSON mode
if [[ "$OUTPUT_MODE" == "json" ]]; then
  jq -n --argjson txs "$transactions" '{"transactions": $txs}'
  exit 0
fi

# Count transactions
count=$(jq 'length' <<< "$transactions")

if [[ "$count" == "0" ]]; then
  echo "No transactions found"
  exit 0
fi

# Display transactions in table format
printf "%-12s %-10s %-35s %-15s\n" "DATE" "AMOUNT" "DESCRIPTION" "CATEGORY"
printf "%-12s %-10s %-35s %-15s\n" "============" "==========" "===================================" "==============="

jq -r '.[] |
  [
    (.created | split("T")[0]),
    (.amount | tostring),
    (.currency),
    (.description[0:35]),
    (.category // "uncategorized")
  ] | @tsv' <<< "$transactions" | \
while IFS=$'\t' read -r date amount currency description category; do
  formatted_amount=$(monzo_format_money "$amount" "$currency")
  printf "%-12s %-10s %-35s %-15s\n" "$date" "$formatted_amount" "$description" "$category"
done

echo ""
echo "Total: $count transaction(s)"
```

### scripts/webhooks.sh

```shell
#!/bin/bash
# Manage Monzo webhooks for real-time notifications
# Usage: webhooks [command] [options]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib/monzo.sh"

# Parse arguments
COMMAND=""
OUTPUT_MODE="human"
ARG_ACCOUNT_ID=""
WEBHOOK_URL=""
WEBHOOK_ID=""

# Parse command if provided
if [[ $# -gt 0 && "$1" =~ ^(list|create|delete)$ ]]; then
  COMMAND="$1"
  shift

  # Get URL or webhook ID for command
  if [[ $# -gt 0 && ! "$1" =~ ^- ]]; then
    if [[ "$COMMAND" == "create" ]]; then
      WEBHOOK_URL="$1"
    elif [[ "$COMMAND" == "delete" ]]; then
      WEBHOOK_ID="$1"
    elif [[ "$COMMAND" == "list" && "$1" =~ ^acc_ ]]; then
      ARG_ACCOUNT_ID="$1"
    fi
    shift
  fi
fi

while [[ $# -gt 0 ]]; do
  case "$1" in
    --json)
      OUTPUT_MODE="json"
      shift
      ;;
    -h|--help)
      echo "Usage: webhooks [command] [options]"
      echo ""
      echo "Manage real-time transaction webhooks"
      echo ""
      echo "Commands:"
      echo "  list [account-id]        List webhooks"
      echo "  create URL [account-id]  Register webhook"
      echo "  delete WEBHOOK_ID        Delete webhook"
      echo ""
      echo "Options:"
      echo "  --json                   Output raw JSON response"
      echo "  -h, --help               Show this help message"
      echo ""
      echo "Examples:"
      echo "  webhooks list"
      echo "  webhooks create https://mybot.example.com/monzo-webhook"
      echo "  webhooks delete webhook_..."
      exit 0
      ;;
    acc_*)
      ARG_ACCOUNT_ID="$1"
      shift
      ;;
    webhook_*)
      WEBHOOK_ID="$1"
      shift
      ;;
    https://*)
      WEBHOOK_URL="$1"
      shift
      ;;
    *)
      echo "Error: Unknown option: $1" >&2
      echo "Use --help for usage information" >&2
      exit 1
      ;;
  esac
done

# Load credentials
monzo_load_credentials

# Default command
if [[ -z "$COMMAND" ]]; then
  COMMAND="list"
fi

# Handle delete command
if [[ "$COMMAND" == "delete" ]]; then
  if [[ -z "$WEBHOOK_ID" ]]; then
    echo "Error: WEBHOOK_ID required for delete" >&2
    echo "Usage: webhooks delete WEBHOOK_ID" >&2
    exit 1
  fi

  response=$(monzo_api_call DELETE "/webhooks/$WEBHOOK_ID")

  if [[ "$OUTPUT_MODE" == "json" ]]; then
    echo "$response"
  else
    echo "✓ Webhook deleted"
  fi
  exit 0
fi

# Handle create command
if [[ "$COMMAND" == "create" ]]; then
  if [[ -z "$WEBHOOK_URL" ]]; then
    echo "Error: URL required for create" >&2
    echo "Usage: webhooks create URL [account-id]" >&2
    exit 1
  fi

  # Validate HTTPS
  if [[ ! "$WEBHOOK_URL" =~ ^https:// ]]; then
    echo "Error: Webhook URL must use HTTPS" >&2
    exit 1
  fi

  # Get account ID
  ACCOUNT_ID=$(monzo_ensure_account_id "$ARG_ACCOUNT_ID") || exit 1

  response=$(monzo_api_call POST "/webhooks" \
    -d "account_id=$ACCOUNT_ID" \
    -d "url=$WEBHOOK_URL")

  if [[ "$OUTPUT_MODE" == "json" ]]; then
    echo "$response"
    exit 0
  fi

  # Human-readable output
  webhook_id=$(jq -r '.webhook.id' <<< "$response")
  url=$(jq -r '.webhook.url' <<< "$response")

  echo "✓ Webhook registered"
  echo "ID: $webhook_id"
  echo "URL: $url"
  exit 0
fi

# Handle list command (default)
if [[ "$COMMAND" == "list" ]]; then
  # Get account ID
  ACCOUNT_ID=$(monzo_ensure_account_id "$ARG_ACCOUNT_ID") || exit 1

  response=$(monzo_api_call GET "/webhooks?account_id=$ACCOUNT_ID")

  # JSON mode
  if [[ "$OUTPUT_MODE" == "json" ]]; then
    echo "$response"
    exit 0
  fi

  # Human-readable mode
  webhooks=$(jq -r '.webhooks // []' <<< "$response")
  count=$(jq 'length' <<< "$webhooks")

  if [[ "$count" == "0" ]]; then
    echo "No webhooks registered"
    exit 0
  fi

  # Display webhooks in table format
  printf "%-25s %-50s %s\n" "ID" "URL" "ACCOUNT"
  printf "%-25s %-50s %s\n" "=========================" "==================================================" "===================="

  jq -r '.[] |
    [
      .id,
      .url,
      .account_id
    ] | @tsv' <<< "$webhooks" | \
  while IFS=$'\t' read -r webhook_id url account_id; do
    # Truncate URL if too long
    if [[ ${#url} -gt 50 ]]; then
      url="${url:0:47}..."
    fi

    printf "%-25s %-50s %s\n" "$webhook_id" "$url" "$account_id"
  done

  echo ""
  echo "Total: $count webhook(s)"
  exit 0
fi

echo "Error: Unknown command: $COMMAND" >&2
echo "Use --help for usage information" >&2
exit 1
```

### scripts/whoami.sh

```shell
#!/bin/bash
# Validate Monzo authentication and show account information
# Usage: whoami [--account-id] [--json]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib/monzo.sh"

# Parse arguments
OUTPUT_MODE="human"
ACCOUNT_ID_ONLY=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --json)
      OUTPUT_MODE="json"
      shift
      ;;
    --account-id)
      ACCOUNT_ID_ONLY=true
      shift
      ;;
    -h|--help)
      echo "Usage: whoami [--account-id] [--json]"
      echo ""
      echo "Validate authentication and show account information"
      echo ""
      echo "Options:"
      echo "  --account-id    Print only the default account ID"
      echo "  --json          Output raw JSON response"
      echo "  -h, --help      Show this help message"
      exit 0
      ;;
    *)
      echo "Error: Unknown option: $1" >&2
      echo "Use --help for usage information" >&2
      exit 1
      ;;
  esac
done

# Load credentials
monzo_load_credentials

# If only account ID requested
if [[ "$ACCOUNT_ID_ONLY" == true ]]; then
  if [[ -z "$ACCOUNT_ID" ]]; then
    echo "Error: No default account ID configured" >&2
    exit 1
  fi
  echo "$ACCOUNT_ID"
  exit 0
fi

# Call whoami endpoint
response=$(monzo_api_call GET "/ping/whoami")

# JSON mode - output raw response
if [[ "$OUTPUT_MODE" == "json" ]]; then
  echo "$response"
  exit 0
fi

# Human-readable mode
authenticated=$(jq -r '.authenticated' <<< "$response")
client_id=$(jq -r '.client_id // "N/A"' <<< "$response")
user_id=$(jq -r '.user_id // "N/A"' <<< "$response")

echo "Authenticated: $(if [[ "$authenticated" == "true" ]]; then echo "✓"; else echo "✗"; fi)"
echo "Client ID: $client_id"
echo "User ID: $user_id"

# Fetch and display accounts
accounts_response=$(monzo_api_call GET "/accounts")

echo ""
echo "Accounts:"

# Check if we have any accounts
account_count=$(jq '.accounts | length' <<< "$accounts_response")

if [[ "$account_count" == "0" ]]; then
  echo "  No accounts found"
else
  jq -r '.accounts[] | select(.closed == false) | "  • \(.id) - \(.description) (\(.type))" + (if .id == "'$ACCOUNT_ID'" then " [default]" else "" end)' <<< "$accounts_response"

  # Show closed accounts if any
  closed_count=$(jq '[.accounts[] | select(.closed == true)] | length' <<< "$accounts_response")
  if [[ "$closed_count" -gt "0" ]]; then
    echo ""
    echo "Closed accounts:"
    jq -r '.accounts[] | select(.closed == true) | "  • \(.id) - \(.description) (\(.type))"' <<< "$accounts_response"
  fi
fi

# Show default account if set
if [[ -n "$ACCOUNT_ID" ]]; then
  echo ""
  echo "Default account ID: $ACCOUNT_ID"
fi
```

