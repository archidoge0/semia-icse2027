---
name: eve-esi
description: "Query and manage EVE Online characters via the ESI (EVE Swagger Interface) REST API. Use when the user asks about EVE Online character data, wallet balance, ISK transactions, assets, skill queue, skill points, clone locations, implants, fittings, contracts, market orders, mail, industry jobs, killmails, planetary interaction, loyalty points, or any other EVE account management task."
env:
  - name: EVE_CLIENT_ID
    description: "EVE Developer Application Client ID (from https://developers.eveonline.com/applications). Optional: only needed if using $ENV: references in your dashboard config instead of passing --client-id to auth_flow.py directly."
    required: false
    sensitive: false
  - name: EVE_TOKEN_MAIN
    description: "ESI OAuth2 access token for the main character. Optional: scripts auto-manage tokens via ~/.openclaw/eve-tokens.json (written by auth_flow.py). Only set this if using $ENV: references in your dashboard config."
    required: false
    sensitive: true
  - name: EVE_REFRESH_MAIN
    description: "ESI OAuth2 refresh token for automatic access token renewal. Optional: scripts auto-manage tokens via ~/.openclaw/eve-tokens.json. Only set this if using $ENV: references in your dashboard config."
    required: false
    sensitive: true
  - name: TELEGRAM_BOT_TOKEN
    description: "Telegram Bot API token for sending alerts and reports."
    required: false
    sensitive: true
  - name: TELEGRAM_CHAT_ID
    description: "Telegram chat ID where notifications are sent."
    required: false
    sensitive: false
  - name: DISCORD_WEBHOOK_URL
    description: "Discord webhook URL for sending alerts and reports."
    required: false
    sensitive: true
---

# Data Handling

This skill communicates exclusively with the official EVE Online ESI API (`esi.evetech.net`) and EVE SSO (`login.eveonline.com`).
No character data is exfiltrated to third-party servers.
Optional integrations (Telegram, Discord) are user-configured via environment variables and only transmit alerts defined by the user.

# EVE Online ESI

The ESI (EVE Swagger Interface) is the official REST API for EVE Online third-party development.

- Base URL: `https://esi.evetech.net/latest`
- Spec: `https://esi.evetech.net/latest/swagger.json`
- API Explorer: <https://developers.eveonline.com/api-explorer>

## Skill Location

All scripts live at: `~/.openclaw/workspace/skills/eve-esi/scripts/`

Always use full paths when calling scripts:
```bash
SKILL=~/.openclaw/workspace/skills/eve-esi
```

## Authentication

Tokens are stored in `~/.openclaw/eve-tokens.json` (created by auth_flow.py, chmod 600).
All scripts (`get_token.py`, `esi_query.py`) read from this file directly — **no env vars are required for normal operation.**

**First-time setup** (once per character):
```bash
# 1. Set up SSH tunnel on your local PC:
#    ssh -L 8080:127.0.0.1:8080 user@your-server -N
# 2. Run auth flow on server (pass Client ID directly):
python3 ~/.openclaw/workspace/skills/eve-esi/scripts/auth_flow.py --client-id <YOUR_CLIENT_ID> --char-name main
# 3. Open the shown URL in browser, log in with EVE account
```

**Get a fresh access token** (tokens expire after ~20min, refresh is automatic):
```bash
TOKEN=$(python3 ~/.openclaw/workspace/skills/eve-esi/scripts/get_token.py --char main)
```

**List authenticated characters:**
```bash
python3 ~/.openclaw/workspace/skills/eve-esi/scripts/get_token.py --list
```

For full OAuth2/PKCE details: see `references/authentication.md`.

## Public endpoints (no auth)

```bash
# Character public info
curl -s "https://esi.evetech.net/latest/characters/2114794365/" | python -m json.tool

# Portrait URLs
curl -s "https://esi.evetech.net/latest/characters/2114794365/portrait/"

# Corporation history
curl -s "https://esi.evetech.net/latest/characters/2114794365/corporationhistory/"

# Bulk affiliation lookup
curl -s -X POST "https://esi.evetech.net/latest/characters/affiliation/" \
  -H "Content-Type: application/json" \
  -d '[2114794365, 95538921]'
```

## Character info (authenticated)

```bash
TOKEN="<your_access_token>"
CHAR_ID="<your_character_id>"

# Online status (scope: esi-location.read_online.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/online/"
```

## Wallet

```bash
# Balance (scope: esi-wallet.read_character_wallet.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/wallet/"

# Journal (paginated)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/wallet/journal/?page=1"

# Transactions
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/wallet/transactions/"
```

## Assets

```bash
# All assets (paginated; scope: esi-assets.read_assets.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/assets/?page=1"

# Resolve item locations
curl -s -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '[1234567890, 9876543210]' \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/assets/locations/"

# Resolve item names
curl -s -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '[1234567890]' \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/assets/names/"
```

## Skills

```bash
# All trained skills + total SP (scope: esi-skills.read_skills.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/skills/"

# Skill queue (scope: esi-skills.read_skillqueue.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/skillqueue/"

# Attributes (intelligence, memory, etc.)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/attributes/"
```

## Location and ship

```bash
# Current location (scope: esi-location.read_location.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/location/"

# Current ship (scope: esi-location.read_ship_type.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/ship/"
```

## Clones and implants

```bash
# Jump clones + home station (scope: esi-clones.read_clones.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/clones/"

# Active implants (scope: esi-clones.read_implants.v1)
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://esi.evetech.net/latest/characters/$CHAR_ID/implants/"
```

## More endpoints

For contracts, fittings, mail, industry, killmails, market orders, mining, planetary interaction, loyalty points, notifications, blueprints, standings, and all other character endpoints, see [references/endpoints.md](references/endpoints.md).

## Dashboard Config

The skill supports a modular dashboard config for alerts, reports, and market tracking. Each user defines what they need in a JSON config file.

- **Schema**: [config/schema.json](config/schema.json) — full JSON Schema with all fields, types, and defaults
- **Example**: [config/example-config.json](config/example-config.json) — ready-to-use template

### Features

| Module | Description |
|--------|-------------|
| **Alerts** | Real-time polling for war decs, structure attacks, skill completions, wallet changes, industry jobs, PI extractors, killmails, contracts, clone jumps, mail |
| **Reports** | Cron-scheduled summaries: net worth, skill queue, industry, market orders, wallet, assets |
| **Market** | Price tracking with absolute thresholds and trend detection |

### Security

Tokens should **not** be stored in plain text. Use environment variable references:

```json
{
  "token": "$ENV:EVE_TOKEN_MAIN",
  "refresh_token": "$ENV:EVE_REFRESH_MAIN"
}
```

The config file should live outside the workspace (e.g. `~/.openclaw/eve-dashboard-config.json`).

### Validate a config

```bash
python scripts/validate_config.py path/to/config.json

# Show example config
python scripts/validate_config.py --example

# Show JSON schema
python scripts/validate_config.py --schema
```

## Using the query script

```bash
SKILL=~/.openclaw/workspace/skills/eve-esi
TOKEN=$(python3 $SKILL/scripts/get_token.py --char main)
CHAR_ID=$(python3 $SKILL/scripts/get_token.py --char main --json | python3 -c "import sys,json; print(json.load(sys.stdin))" 2>/dev/null)

# Simple query
python3 $SKILL/scripts/esi_query.py --token "$TOKEN" --endpoint "/characters/$CHAR_ID/wallet/" --pretty

# Fetch all pages of assets
python3 $SKILL/scripts/esi_query.py --token "$TOKEN" --endpoint "/characters/$CHAR_ID/assets/" --pages --pretty

# POST request (e.g. asset names)
python3 $SKILL/scripts/esi_query.py --token "$TOKEN" --endpoint "/characters/$CHAR_ID/assets/names/" \
  --method POST --body '[1234567890]' --pretty
```

## Best practices

- **Caching**: respect the `Expires` header; do not poll before it expires.
- **Error limits**: monitor `X-ESI-Error-Limit-Remain`; back off when low.
- **User-Agent**: always set a descriptive User-Agent with contact info.
- **Rate limits**: some endpoints (mail, contracts) have internal rate limits returning HTTP 520.
- **Pagination**: check the `X-Pages` response header; iterate with `?page=N`.
- **Versioning**: use `/latest/` for current stable routes. `/dev/` may change without notice.

## Resolving type IDs

ESI returns numeric type IDs (e.g. for ships, items, skills). Resolve names via:

```bash
# Single type
curl -s "https://esi.evetech.net/latest/universe/types/587/"

# Bulk names (up to 1000 IDs)
curl -s -X POST "https://esi.evetech.net/latest/universe/names/" \
  -H "Content-Type: application/json" \
  -d '[587, 638, 11393]'
```

## [Additional Markdown]

### README.md

# EVE ESI Skill for OpenClaw

An [OpenClaw](https://openclaw.ai) skill for interacting with the [EVE Online ESI API](https://developers.eveonline.com/api-explorer) (EVE Swagger Interface).

## Features

- **Authentication** — PKCE OAuth2 flow via EVE SSO, auto-refreshing tokens
- **ESI Queries** — reusable Python helper with pagination, error limits, and caching
- **Multi-character** — store and manage tokens for multiple characters
- **Dashboard Config** — modular alert/report/market-tracking config schema
- **Reference docs** — full scope list, endpoint index, auth flow details

## Structure

```
eve-esi/
├── SKILL.md                        # OpenClaw skill instructions
├── README.md                       # This file
├── scripts/
│   ├── auth_flow.py                # One-time EVE SSO OAuth2 authentication
│   ├── get_token.py                # Token refresh helper (auto-rotates)
│   ├── esi_query.py                # ESI query helper with pagination
│   └── validate_config.py          # Dashboard config validator
├── config/
│   ├── schema.json                 # JSON Schema for dashboard config
│   └── example-config.json         # Ready-to-use template
└── references/
    ├── authentication.md           # EVE SSO OAuth2 + PKCE details
    └── endpoints.md                # All character endpoints + scopes
```

## Installation

```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/burnshall-ui/openclaw-eve-skill eve-esi
```

## Authentication Setup

**Prerequisites:**
1. Register an app at [developers.eveonline.com](https://developers.eveonline.com/applications)
2. Set callback URL to `http://127.0.0.1:8080/callback`
3. Note your **Client ID**

**One-time auth per character** (requires browser access):

```bash
# If on a remote server, set up an SSH tunnel first:
ssh -L 8080:127.0.0.1:8080 user@your-server -N

# Run the auth flow:
python3 scripts/auth_flow.py --client-id <YOUR_CLIENT_ID> --char-name main

# Open the shown URL in your browser and log in with your EVE account
```

Tokens are stored in `~/.openclaw/eve-tokens.json` (chmod 600).

**Authenticate additional characters:**
```bash
python3 scripts/auth_flow.py --client-id <CLIENT_ID> --char-name alt1
```

## Quick Start

```bash
SKILL=~/.openclaw/workspace/skills/eve-esi

# Get a fresh access token (auto-refreshes on every call)
TOKEN=$(python3 $SKILL/scripts/get_token.py --char main)

# List all authenticated characters
python3 $SKILL/scripts/get_token.py --list

# Wallet balance
python3 $SKILL/scripts/esi_query.py --token "$TOKEN" \
  --endpoint "/characters/<CHAR_ID>/wallet/" --pretty

# Skill queue
python3 $SKILL/scripts/esi_query.py --token "$TOKEN" \
  --endpoint "/characters/<CHAR_ID>/skillqueue/" --pretty

# All assets (paginated)
python3 $SKILL/scripts/esi_query.py --token "$TOKEN" \
  --endpoint "/characters/<CHAR_ID>/assets/" --pages --pretty
```

## Dashboard Config

Set up automated alerts, scheduled reports, and market price tracking:

```bash
# Copy example config
cp config/example-config.json ~/.openclaw/eve-dashboard-config.json

# Edit with your character IDs and preferences
# Use $ENV:VARIABLE_NAME for tokens — never store secrets in plain text

# Validate
python3 scripts/validate_config.py ~/.openclaw/eve-dashboard-config.json
```

See [config/schema.json](config/schema.json) for the full schema.

### Alert Types

| Alert | Description |
|-------|-------------|
| `war_declared` | New war declaration against your corp |
| `structure_under_attack` | Structure attacked |
| `structure_fuel_low` | Fuel below threshold (hours) |
| `skill_complete` | Skill training finished |
| `wallet_large_deposit` | ISK deposit above threshold |
| `industry_job_complete` | Manufacturing/research job done |
| `pi_extractor_expired` | Planetary extraction head expired |
| `killmail` | New killmail received |
| `contract_expired` | Contract expired |

### Report Templates

| Report | Description |
|--------|-------------|
| `net_worth` | Total ISK across wallet + assets |
| `skill_queue` | Current training status |
| `industry_jobs` | Active manufacturing/research jobs |
| `market_orders` | Open buy/sell orders |
| `wallet_summary` | Recent transaction summary |
| `assets_summary` | Top asset locations by value |

## Security

- Tokens stored in `~/.openclaw/eve-tokens.json` with `chmod 600`
- Refresh tokens rotate on every use (EVE SSO best practice)
- Dashboard config supports `$ENV:VARIABLE_NAME` to keep secrets out of files
- Never commit `eve-tokens.json` or configs with real tokens

## Requirements

- Python 3.8+ (stdlib only — no pip dependencies)
- OpenClaw gateway

## Links

- [EVE ESI API Explorer](https://developers.eveonline.com/api-explorer)
- [EVE Developer Portal](https://developers.eveonline.com/applications)
- [OpenClaw Docs](https://docs.openclaw.ai)
- [ClawHub Skill Page](https://clawhub.ai/burnshall-ui/eve-esi)

### references/authentication.md

# EVE SSO OAuth2 Authentication

EVE ESI uses OAuth 2.0 Authorization Code flow via EVE SSO (Single Sign-On).

Base SSO URL: `https://login.eveonline.com`

## Prerequisites

1. Register an application at <https://developers.eveonline.com/applications>
2. Note your **Client ID** and **Secret Key**
3. Set a **Callback URL** (e.g. `http://localhost:8080/callback`)
4. Select required **Scopes** for the endpoints you need

## Authorization Code Flow

### Step 1: Redirect user to SSO

```
https://login.eveonline.com/v2/oauth/authorize/?response_type=code&redirect_uri=<CALLBACK_URL>&client_id=<CLIENT_ID>&scope=<SCOPES>&state=<RANDOM_STATE>
```

- `scope`: space-separated list (e.g. `esi-wallet.read_character_wallet.v1 esi-assets.read_assets.v1`)
- `state`: random string to prevent CSRF

### Step 2: Exchange authorization code for tokens

```bash
curl -X POST https://login.eveonline.com/v2/oauth/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=authorization_code" \
  -d "code=<AUTH_CODE>" \
  -d "client_id=<CLIENT_ID>" \
  -d "code_verifier=<CODE_VERIFIER>"
```

Response:

```json
{
  "access_token": "eyJ...",
  "expires_in": 1199,
  "token_type": "Bearer",
  "refresh_token": "abc123..."
}
```

### Step 3: Refresh expired tokens

Access tokens expire after ~20 minutes. Refresh with:

```bash
curl -X POST https://login.eveonline.com/v2/oauth/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=refresh_token" \
  -d "refresh_token=<REFRESH_TOKEN>" \
  -d "client_id=<CLIENT_ID>"
```

### Step 4: Verify token and get character ID

```bash
curl -H "Authorization: Bearer <ACCESS_TOKEN>" \
  https://login.eveonline.com/oauth/verify
```

Response includes `CharacterID`, `CharacterName`, `Scopes`.

## Using tokens with ESI

Pass the access token as a Bearer header:

```bash
curl -H "Authorization: Bearer <ACCESS_TOKEN>" \
  "https://esi.evetech.net/latest/characters/<CHARACTER_ID>/wallet/"
```

## PKCE (Proof Key for Code Exchange)

EVE SSO supports PKCE for public clients (no secret key). Generate a `code_verifier` (random 43-128 char string) and derive `code_challenge` via SHA-256:

```python
import hashlib, base64, secrets
code_verifier = secrets.token_urlsafe(64)
code_challenge = base64.urlsafe_b64encode(
    hashlib.sha256(code_verifier.encode()).digest()
).rstrip(b"=").decode()
```

Add `&code_challenge=<CHALLENGE>&code_challenge_method=S256` to the authorize URL. Include `code_verifier` in the token exchange.

## Required Scopes by Category

| Category | Scope |
|----------|-------|
| Wallet | `esi-wallet.read_character_wallet.v1` |
| Assets | `esi-assets.read_assets.v1` |
| Skills | `esi-skills.read_skills.v1`, `esi-skills.read_skillqueue.v1` |
| Clones | `esi-clones.read_clones.v1`, `esi-clones.read_implants.v1` |
| Location | `esi-location.read_location.v1`, `esi-location.read_ship_type.v1`, `esi-location.read_online.v1` |
| Contacts | `esi-characters.read_contacts.v1` |
| Contracts | `esi-contracts.read_character_contracts.v1` |
| Fittings | `esi-fittings.read_fittings.v1` |
| Mail | `esi-mail.read_mail.v1` |
| Calendar | `esi-calendar.read_calendar_events.v1` |
| Industry | `esi-industry.read_character_jobs.v1` |
| Market Orders | `esi-markets.read_character_orders.v1` |
| Killmails | `esi-killmails.read_killmails.v1` |
| Blueprints | `esi-characters.read_blueprints.v1` |
| Notifications | `esi-characters.read_notifications.v1` |
| Bookmarks | `esi-bookmarks.read_character_bookmarks.v1` |
| Loyalty | `esi-characters.read_loyalty.v1` |
| Mining | `esi-industry.read_character_mining.v1` |
| Roles | `esi-characters.read_corporation_roles.v1` |
| Standings | `esi-characters.read_standings.v1` |
| Fatigue | `esi-characters.read_fatigue.v1` |
| Medals | `esi-characters.read_medals.v1` |
| Titles | `esi-characters.read_titles.v1` |
| Agent Research | `esi-characters.read_agents_research.v1` |
| FW Stats | `esi-characters.read_fw_stats.v1` |

### references/endpoints.md

# EVE ESI Character Endpoints Reference

Base URL: `https://esi.evetech.net/latest`

All authenticated endpoints require `Authorization: Bearer <TOKEN>` header. Replace `{character_id}` with the numeric character ID from SSO verify.

## Table of Contents

- [Character Info](#character-info)
- [Wallet](#wallet)
- [Assets](#assets)
- [Skills](#skills)
- [Clones and Implants](#clones-and-implants)
- [Location](#location)
- [Contacts](#contacts)
- [Contracts](#contracts)
- [Calendar](#calendar)
- [Fittings](#fittings)
- [Industry](#industry)
- [Killmails](#killmails)
- [Mail](#mail)
- [Market Orders](#market-orders)
- [Mining](#mining)
- [Notifications](#notifications)
- [Loyalty Points](#loyalty-points)
- [Planets (PI)](#planets-pi)
- [Blueprints](#blueprints)
- [Roles and Titles](#roles-and-titles)
- [Standings](#standings)
- [Bookmarks](#bookmarks)
- [Medals](#medals)
- [Agent Research](#agent-research)
- [Fatigue](#fatigue)
- [Faction Warfare](#faction-warfare)
- [Corporation History](#corporation-history)
- [Portrait](#portrait)
- [Search](#search)
- [Fleet](#fleet)

---

## Character Info

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/` | -- | Public character info (name, corp, birthday, etc.) |
| GET | `/characters/{character_id}/online/` | `esi-location.read_online.v1` | Online status, last login/logout |
| POST | `/characters/affiliation/` | -- | Bulk lookup corp/alliance/faction for character IDs |

## Wallet

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/wallet/` | `esi-wallet.read_character_wallet.v1` | ISK balance |
| GET | `/characters/{character_id}/wallet/journal/` | `esi-wallet.read_character_wallet.v1` | Wallet journal (paginated) |
| GET | `/characters/{character_id}/wallet/transactions/` | `esi-wallet.read_character_wallet.v1` | Wallet transactions |

## Assets

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/assets/` | `esi-assets.read_assets.v1` | All assets (paginated) |
| POST | `/characters/{character_id}/assets/locations/` | `esi-assets.read_assets.v1` | Locations for specific item IDs |
| POST | `/characters/{character_id}/assets/names/` | `esi-assets.read_assets.v1` | Names for specific item IDs |

## Skills

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/skills/` | `esi-skills.read_skills.v1` | All trained skills + total SP |
| GET | `/characters/{character_id}/skillqueue/` | `esi-skills.read_skillqueue.v1` | Current skill queue |
| GET | `/characters/{character_id}/attributes/` | `esi-skills.read_skills.v1` | Character attributes (int, mem, etc.) |

## Clones and Implants

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/clones/` | `esi-clones.read_clones.v1` | Jump clones and home location |
| GET | `/characters/{character_id}/implants/` | `esi-clones.read_implants.v1` | Active implant type IDs |

## Location

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/location/` | `esi-location.read_location.v1` | Current solar system, station/structure |
| GET | `/characters/{character_id}/ship/` | `esi-location.read_ship_type.v1` | Current ship type and name |

## Contacts

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/contacts/` | `esi-characters.read_contacts.v1` | Contact list |
| POST | `/characters/{character_id}/contacts/` | `esi-characters.write_contacts.v1` | Add contacts |
| PUT | `/characters/{character_id}/contacts/` | `esi-characters.write_contacts.v1` | Edit contacts |
| DELETE | `/characters/{character_id}/contacts/` | `esi-characters.write_contacts.v1` | Delete contacts |
| GET | `/characters/{character_id}/contacts/labels/` | `esi-characters.read_contacts.v1` | Contact labels |

## Contracts

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/contracts/` | `esi-contracts.read_character_contracts.v1` | All contracts (paginated) |
| GET | `/characters/{character_id}/contracts/{contract_id}/bids/` | `esi-contracts.read_character_contracts.v1` | Bids on a contract |
| GET | `/characters/{character_id}/contracts/{contract_id}/items/` | `esi-contracts.read_character_contracts.v1` | Items in a contract |

## Calendar

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/calendar/` | `esi-calendar.read_calendar_events.v1` | Upcoming events (50 max) |
| GET | `/characters/{character_id}/calendar/{event_id}/` | `esi-calendar.read_calendar_events.v1` | Event details |
| GET | `/characters/{character_id}/calendar/{event_id}/attendees/` | `esi-calendar.read_calendar_events.v1` | Event attendees |
| PUT | `/characters/{character_id}/calendar/{event_id}/` | `esi-calendar.respond_calendar_events.v1` | Respond to event |

## Fittings

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/fittings/` | `esi-fittings.read_fittings.v1` | Saved fittings |
| POST | `/characters/{character_id}/fittings/` | `esi-fittings.write_fittings.v1` | Create a fitting |
| DELETE | `/characters/{character_id}/fittings/{fitting_id}/` | `esi-fittings.write_fittings.v1` | Delete a fitting |

## Industry

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/industry/jobs/` | `esi-industry.read_character_jobs.v1` | Industry jobs (manufacturing, research, etc.) |

## Killmails

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/killmails/recent/` | `esi-killmails.read_killmails.v1` | Recent killmail IDs + hashes |
| GET | `/killmails/{killmail_id}/{killmail_hash}/` | -- | Full killmail details (public) |

## Mail

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/mail/` | `esi-mail.read_mail.v1` | Mail headers (paginated) |
| GET | `/characters/{character_id}/mail/{mail_id}/` | `esi-mail.read_mail.v1` | Single mail body |
| POST | `/characters/{character_id}/mail/` | `esi-mail.send_mail.v1` | Send a mail |
| PUT | `/characters/{character_id}/mail/{mail_id}/` | `esi-mail.organize_mail.v1` | Update labels / mark read |
| DELETE | `/characters/{character_id}/mail/{mail_id}/` | `esi-mail.organize_mail.v1` | Delete a mail |
| GET | `/characters/{character_id}/mail/labels/` | `esi-mail.read_mail.v1` | Mail labels + unread counts |
| POST | `/characters/{character_id}/mail/labels/` | `esi-mail.organize_mail.v1` | Create mail label |
| GET | `/characters/{character_id}/mail/lists/` | `esi-mail.read_mail.v1` | Mailing lists |

## Market Orders

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/orders/` | `esi-markets.read_character_orders.v1` | Active market orders |
| GET | `/characters/{character_id}/orders/history/` | `esi-markets.read_character_orders.v1` | Expired/cancelled orders (paginated) |

## Mining

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/mining/` | `esi-industry.read_character_mining.v1` | Mining ledger (last 30 days) |

## Notifications

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/notifications/` | `esi-characters.read_notifications.v1` | All notifications |
| GET | `/characters/{character_id}/notifications/contacts/` | `esi-characters.read_notifications.v1` | Contact notifications |

## Loyalty Points

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/loyalty/points/` | `esi-characters.read_loyalty.v1` | LP balances per corp |

## Planets (PI)

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/planets/` | `esi-planets.manage_planets.v1` | List of colonies |
| GET | `/characters/{character_id}/planets/{planet_id}/` | `esi-planets.manage_planets.v1` | Colony layout and extractors |

## Blueprints

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/blueprints/` | `esi-characters.read_blueprints.v1` | All blueprints (paginated) |

## Roles and Titles

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/roles/` | `esi-characters.read_corporation_roles.v1` | Corporation roles |
| GET | `/characters/{character_id}/titles/` | `esi-characters.read_titles.v1` | Corporation titles |

## Standings

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/standings/` | `esi-characters.read_standings.v1` | NPC standings |

## Bookmarks

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/bookmarks/` | `esi-bookmarks.read_character_bookmarks.v1` | All bookmarks (paginated) |
| GET | `/characters/{character_id}/bookmarks/folders/` | `esi-bookmarks.read_character_bookmarks.v1` | Bookmark folders |

## Medals

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/medals/` | `esi-characters.read_medals.v1` | Awarded medals |

## Agent Research

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/agents_research/` | `esi-characters.read_agents_research.v1` | Research agents and points |

## Fatigue

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/fatigue/` | `esi-characters.read_fatigue.v1` | Jump fatigue expiry timestamps |

## Faction Warfare

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/fw/stats/` | `esi-characters.read_fw_stats.v1` | FW kill/VP stats |

## Corporation History

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/corporationhistory/` | -- | Public employment history |

## Portrait

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/portrait/` | -- | Portrait URLs (64/128/256/512px) |

## Search

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/search/` | `esi-search.search_structures.v1` | Authenticated search (includes structures) |

## Fleet

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/characters/{character_id}/fleet/` | `esi-fleets.read_fleet.v1` | Current fleet info |

---

## Pagination

Paginated endpoints return `X-Pages` header. Append `?page=N` (1-based). Always check `X-Pages` to determine total pages.

## Caching

Every response includes `Expires` and `Last-Modified` headers. Do not request again before `Expires`. Use `If-None-Match` with the `ETag` header for conditional requests (returns 304 if unchanged).

## Error Handling

- `403`: Missing scope or wrong character
- `404`: Resource not found
- `420`: Error rate limited (back off and retry)
- `502/503/504`: Upstream server issue (retry with backoff)
- Check `X-ESI-Error-Limit-Remain` and `X-ESI-Error-Limit-Reset` headers


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "burnshall-ui",
  "slug": "eve-esi",
  "displayName": "Eve online Esi Skill",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771461710973,
    "commit": "https://github.com/openclaw/skills/commit/7c6f718304c3e8e05d9d5a8c9893c1f5b5b300ef"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770804097302,
      "commit": "https://github.com/openclaw/skills/commit/65e5676e394c70a8b61914a821d25f99c07ce1b5"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770595175203,
      "commit": "https://github.com/openclaw/skills/commit/9d5e9b716196bfd921263bcc284c93fea2179fc2"
    }
  ]
}
```

### config/example-config.json

```json
{
  "schema_version": "1.0",

  "notification_channels": {
    "telegram": {
      "bot_token": "$ENV:TELEGRAM_BOT_TOKEN",
      "chat_id": "$ENV:TELEGRAM_CHAT_ID"
    }
  },

  "characters": [
    {
      "id": 2114794365,
      "name": "Main Character",
      "token": "$ENV:EVE_TOKEN_MAIN",
      "refresh_token": "$ENV:EVE_REFRESH_MAIN",
      "client_id": "$ENV:EVE_CLIENT_ID",
      "scopes": [
        "esi-wallet.read_character_wallet.v1",
        "esi-skills.read_skills.v1",
        "esi-skills.read_skillqueue.v1",
        "esi-assets.read_assets.v1",
        "esi-clones.read_clones.v1",
        "esi-clones.read_implants.v1",
        "esi-location.read_location.v1",
        "esi-location.read_ship_type.v1",
        "esi-location.read_online.v1",
        "esi-characters.read_notifications.v1",
        "esi-industry.read_character_jobs.v1",
        "esi-markets.read_character_orders.v1",
        "esi-contracts.read_character_contracts.v1",
        "esi-killmails.read_killmails.v1",
        "esi-planets.manage_planets.v1",
        "esi-characters.read_fatigue.v1",
        "esi-mail.read_mail.v1"
      ],
      "corporation": {
        "id": 98000001,
        "name": "My Corp"
      },
      "enabled": true
    }
  ],

  "alerts": {
    "enabled": true,
    "check_interval": "5m",
    "channels": ["telegram"],
    "rules": [
      {
        "type": "war_declared",
        "severity": "critical"
      },
      {
        "type": "structure_under_attack",
        "severity": "critical"
      },
      {
        "type": "structure_fuel_low",
        "severity": "warning",
        "threshold": 24
      },
      {
        "type": "skill_complete",
        "severity": "info",
        "cooldown": "1h"
      },
      {
        "type": "wallet_large_deposit",
        "severity": "info",
        "threshold": 1000000000
      },
      {
        "type": "industry_job_complete",
        "severity": "info",
        "cooldown": "30m"
      },
      {
        "type": "pi_extractor_expired",
        "severity": "warning"
      },
      {
        "type": "killmail",
        "severity": "info"
      },
      {
        "type": "contract_expired",
        "severity": "warning",
        "cooldown": "2h"
      }
    ]
  },

  "reports": {
    "enabled": true,
    "schedule": "0 9,21 * * *",
    "timezone": "Europe/Berlin",
    "channels": ["telegram"],
    "templates": [
      {
        "name": "net_worth",
        "format": "short"
      },
      {
        "name": "skill_queue",
        "format": "detailed"
      },
      {
        "name": "wallet_summary",
        "format": "short"
      },
      {
        "name": "assets_summary",
        "format": "short"
      }
    ]
  },

  "market": {
    "enabled": true,
    "check_interval": "30m",
    "channels": ["telegram"],
    "items": [
      {
        "type_id": 44992,
        "name": "PLEX",
        "region_id": 10000002,
        "region_name": "The Forge",
        "alert_above": 4500000,
        "alert_below": 3500000,
        "trend_alert": {
          "change_percent": 10,
          "time_window": "1h"
        },
        "cooldown": "1h"
      },
      {
        "type_id": 34,
        "name": "Tritanium",
        "region_id": 10000002,
        "region_name": "The Forge",
        "trend_alert": {
          "change_percent": 15,
          "time_window": "6h"
        }
      },
      {
        "type_id": 16274,
        "name": "Skill Injector",
        "region_id": 10000002,
        "region_name": "The Forge",
        "alert_below": 800000000,
        "cooldown": "2h"
      }
    ]
  }
}
```

### config/schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "EVE Dashboard Config",
  "description": "Modular config schema for the EVE Command Center. Each user configures which alerts, reports, and market trackers they need.",
  "type": "object",
  "properties": {

    "schema_version": {
      "type": "string",
      "description": "Schema version for future migrations",
      "default": "1.0",
      "enum": ["1.0"]
    },

    "notification_channels": {
      "type": "object",
      "description": "Connection details for notification channels. Values can be literal or $ENV:VARIABLE_NAME references.",
      "properties": {
        "telegram": {
          "type": "object",
          "properties": {
            "bot_token": {
              "type": "string",
              "description": "Telegram Bot Token (e.g. '123456:ABC-DEF...' or '$ENV:TELEGRAM_BOT_TOKEN')"
            },
            "chat_id": {
              "type": "string",
              "description": "Telegram Chat ID (e.g. '-100123456789' or '$ENV:TELEGRAM_CHAT_ID')"
            }
          },
          "required": ["bot_token", "chat_id"]
        },
        "discord": {
          "type": "object",
          "properties": {
            "webhook_url": {
              "type": "string",
              "description": "Discord Webhook URL (or '$ENV:DISCORD_WEBHOOK_URL')"
            }
          },
          "required": ["webhook_url"]
        }
      },
      "additionalProperties": false
    },

    "characters": {
      "type": "array",
      "description": "EVE characters to monitor, with auth tokens and granted scopes",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "integer",
            "description": "EVE Character ID (from SSO /oauth/verify)"
          },
          "name": {
            "type": "string",
            "description": "Display name (optional, for readability)"
          },
          "token": {
            "type": "string",
            "description": "ESI Access Token (or '$ENV:EVE_TOKEN_MAIN'). Expires after ~20min."
          },
          "refresh_token": {
            "type": "string",
            "description": "ESI Refresh Token for automatic renewal (or '$ENV:EVE_REFRESH_MAIN')"
          },
          "client_id": {
            "type": "string",
            "description": "EVE Developer App Client ID (or '$ENV:EVE_CLIENT_ID')"
          },
          "scopes": {
            "type": "array",
            "description": "List of granted ESI scopes. Validated against required scopes during config check.",
            "items": {
              "type": "string"
            },
            "examples": [
              ["esi-wallet.read_character_wallet.v1", "esi-skills.read_skills.v1", "esi-skills.read_skillqueue.v1"]
            ]
          },
          "corporation": {
            "type": "object",
            "description": "Corporation association (optional, otherwise derived from ESI)",
            "properties": {
              "id": { "type": "integer" },
              "name": { "type": "string" }
            }
          },
          "enabled": {
            "type": "boolean",
            "description": "Whether to actively monitor this character",
            "default": true
          }
        },
        "required": ["id", "token", "refresh_token", "client_id", "scopes"]
      },
      "minItems": 1
    },

    "alerts": {
      "type": "object",
      "description": "Real-time alerts via ESI polling. Checks for changes at regular intervals.",
      "properties": {
        "enabled": {
          "type": "boolean",
          "default": true
        },
        "check_interval": {
          "type": "string",
          "description": "Polling interval (e.g. '5m', '15m', '1h')",
          "default": "5m",
          "pattern": "^[0-9]+(s|m|h)$"
        },
        "channels": {
          "type": "array",
          "description": "Which notification channels to use for alerts",
          "items": {
            "type": "string",
            "enum": ["telegram", "discord"]
          }
        },
        "rules": {
          "type": "array",
          "description": "Alert rules. Each rule defines a trigger type with optional thresholds.",
          "items": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "war_declared",
                  "war_surrendered",
                  "structure_fuel_low",
                  "structure_under_attack",
                  "skill_complete",
                  "wallet_large_deposit",
                  "wallet_large_withdrawal",
                  "contract_expired",
                  "industry_job_complete",
                  "pi_extractor_expired",
                  "clone_jump_available",
                  "mail_received",
                  "killmail"
                ],
                "description": "Alert type. Each type requires specific ESI scopes."
              },
              "severity": {
                "type": "string",
                "enum": ["info", "warning", "critical"],
                "default": "info",
                "description": "Severity level — affects notification formatting and priority"
              },
              "threshold": {
                "type": "number",
                "description": "Numeric threshold (e.g. ISK amount for wallet alerts, fuel hours for structure alerts)"
              },
              "cooldown": {
                "type": "string",
                "description": "Minimum time between repeated alerts of the same type",
                "default": "1h",
                "pattern": "^[0-9]+(s|m|h)$"
              },
              "character_filter": {
                "type": "array",
                "items": { "type": "integer" },
                "description": "Only trigger for specific character IDs. Empty = all characters."
              }
            },
            "required": ["type"]
          }
        }
      },
      "additionalProperties": false
    },

    "reports": {
      "type": "object",
      "description": "Scheduled reports — generated and sent on a cron schedule.",
      "properties": {
        "enabled": {
          "type": "boolean",
          "default": true
        },
        "schedule": {
          "type": "string",
          "description": "Cron expression (e.g. '0 9 * * *' = daily at 9am, '0 9,21 * * *' = 9am and 9pm)",
          "default": "0 9 * * *"
        },
        "timezone": {
          "type": "string",
          "description": "IANA timezone for the cron schedule",
          "default": "Europe/Berlin"
        },
        "channels": {
          "type": "array",
          "items": { "type": "string", "enum": ["telegram", "discord"] }
        },
        "templates": {
          "type": "array",
          "description": "Which reports to generate",
          "items": {
            "type": "object",
            "properties": {
              "name": {
                "type": "string",
                "enum": [
                  "net_worth",
                  "skill_queue",
                  "industry_jobs",
                  "market_orders",
                  "wallet_summary",
                  "assets_summary"
                ],
                "description": "Report template name"
              },
              "format": {
                "type": "string",
                "enum": ["short", "detailed"],
                "default": "short",
                "description": "'short' = compact summary, 'detailed' = full report"
              },
              "character_filter": {
                "type": "array",
                "items": { "type": "integer" },
                "description": "Only include specific character IDs. Empty = all characters."
              }
            },
            "required": ["name"]
          }
        }
      },
      "additionalProperties": false
    },

    "market": {
      "type": "object",
      "description": "Price tracking for items with threshold and trend alerts.",
      "properties": {
        "enabled": {
          "type": "boolean",
          "default": true
        },
        "check_interval": {
          "type": "string",
          "description": "Polling interval for market prices",
          "default": "30m",
          "pattern": "^[0-9]+(s|m|h)$"
        },
        "channels": {
          "type": "array",
          "items": { "type": "string", "enum": ["telegram", "discord"] },
          "description": "Where to send market alerts. If empty, falls back to alerts.channels."
        },
        "items": {
          "type": "array",
          "description": "Items to track with price thresholds",
          "items": {
            "type": "object",
            "properties": {
              "type_id": {
                "type": "integer",
                "description": "EVE Type ID (e.g. 44992 = PLEX). Resolve via /universe/types/{id}/"
              },
              "name": {
                "type": "string",
                "description": "Display name of the item"
              },
              "region_id": {
                "type": "integer",
                "description": "Region ID for market data",
                "default": 10000002
              },
              "region_name": {
                "type": "string",
                "description": "Region display name",
                "default": "The Forge"
              },
              "alert_above": {
                "type": "number",
                "description": "Alert when price exceeds this value (ISK)"
              },
              "alert_below": {
                "type": "number",
                "description": "Alert when price drops below this value (ISK)"
              },
              "trend_alert": {
                "type": "object",
                "description": "Percentage price change within a time window",
                "properties": {
                  "change_percent": {
                    "type": "number",
                    "description": "Percentage change that triggers an alert",
                    "default": 10
                  },
                  "time_window": {
                    "type": "string",
                    "description": "Time window for trend calculation",
                    "default": "1h",
                    "pattern": "^[0-9]+(m|h|d)$"
                  }
                }
              },
              "cooldown": {
                "type": "string",
                "description": "Cooldown between market alerts for this item",
                "default": "1h",
                "pattern": "^[0-9]+(s|m|h)$"
              }
            },
            "required": ["type_id", "name"]
          }
        }
      },
      "additionalProperties": false
    }

  },
  "required": ["schema_version", "characters", "notification_channels"],
  "additionalProperties": false
}
```

### scripts/auth_flow.py

```python
#!/usr/bin/env python3
"""EVE SSO OAuth2 PKCE authentication flow.

Usage:
    python auth_flow.py --client-id <CLIENT_ID> [--char-name <NAME>] [--port 8080]

Stores refresh token to ~/.openclaw/eve-tokens.json
"""
import argparse
import base64
import hashlib
import http.server
import json
import os
import secrets
import threading
import urllib.parse
import urllib.request

TOKENS_FILE = os.path.expanduser("~/.openclaw/eve-tokens.json")

SCOPES = " ".join([
    "esi-wallet.read_character_wallet.v1",
    "esi-assets.read_assets.v1",
    "esi-skills.read_skills.v1",
    "esi-skills.read_skillqueue.v1",
    "esi-clones.read_clones.v1",
    "esi-clones.read_implants.v1",
    "esi-location.read_location.v1",
    "esi-location.read_ship_type.v1",
    "esi-location.read_online.v1",
    "esi-characters.read_notifications.v1",
    "esi-industry.read_character_jobs.v1",
    "esi-markets.read_character_orders.v1",
    "esi-contracts.read_character_contracts.v1",
    "esi-killmails.read_killmails.v1",
    "esi-planets.manage_planets.v1",
    "esi-characters.read_fatigue.v1",
    "esi-mail.read_mail.v1",
])


def pkce_pair():
    verifier = secrets.token_urlsafe(64)
    digest = hashlib.sha256(verifier.encode()).digest()
    challenge = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()
    return verifier, challenge


def exchange_code(code, verifier, client_id, redirect_uri):
    data = urllib.parse.urlencode({
        "grant_type": "authorization_code",
        "code": code,
        "client_id": client_id,
        "code_verifier": verifier,
        "redirect_uri": redirect_uri,
    }).encode()
    req = urllib.request.Request(
        "https://login.eveonline.com/v2/oauth/token",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def verify_token(access_token):
    req = urllib.request.Request(
        "https://login.eveonline.com/oauth/verify",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def load_tokens():
    if os.path.exists(TOKENS_FILE):
        with open(TOKENS_FILE) as f:
            return json.load(f)
    return {"characters": {}}


def save_tokens(data):
    os.makedirs(os.path.dirname(TOKENS_FILE), exist_ok=True)
    with open(TOKENS_FILE, "w") as f:
        json.dump(data, f, indent=2)
    os.chmod(TOKENS_FILE, 0o600)


def main():
    parser = argparse.ArgumentParser(description="EVE SSO OAuth2 PKCE auth flow")
    parser.add_argument("--client-id", required=True,
                        help="EVE Developer App Client ID")
    parser.add_argument("--char-name", default="main",
                        help="Short name to save this character as (e.g. 'main', 'alt1')")
    parser.add_argument("--port", type=int, default=8080,
                        help="Local callback port (default: 8080)")
    args = parser.parse_args()

    verifier, challenge = pkce_pair()
    state = secrets.token_urlsafe(16)
    redirect_uri = f"http://127.0.0.1:{args.port}/callback"

    auth_url = (
        "https://login.eveonline.com/v2/oauth/authorize/?"
        + urllib.parse.urlencode({
            "response_type": "code",
            "redirect_uri": redirect_uri,
            "client_id": args.client_id,
            "scope": SCOPES,
            "state": state,
            "code_challenge": challenge,
            "code_challenge_method": "S256",
        })
    )

    result = {}
    server_ready = threading.Event()

    class CallbackHandler(http.server.BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            pass  # suppress default logs

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path != "/callback":
                self.send_response(404)
                self.end_headers()
                return

            params = urllib.parse.parse_qs(parsed.query)
            code = params.get("code", [None])[0]
            got_state = params.get("state", [None])[0]

            if got_state != state:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(b"State mismatch. Try again.")
                return

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h2>Authorized! You can close this tab.</h2>")
            result["code"] = code
            threading.Thread(target=self.server.shutdown).start()

    httpd = http.server.HTTPServer(("127.0.0.1", args.port), CallbackHandler)

    print(f"\n{'='*60}")
    print("EVE SSO Auth Flow")
    print(f"{'='*60}")
    print(f"\nIf running on a remote server, set up SSH tunnel first:")
    print(f"  ssh -L {args.port}:127.0.0.1:{args.port} user@your-server -N")
    print(f"\nThen open this URL in your browser:")
    print(f"\n  {auth_url}\n")
    print(f"Waiting for callback on port {args.port}...")
    print(f"{'='*60}\n")

    httpd.serve_forever()

    if not result.get("code"):
        print("ERROR: No auth code received.")
        return

    print("Auth code received. Exchanging for tokens...")
    token_data = exchange_code(result["code"], verifier, args.client_id, redirect_uri)

    print("Verifying token...")
    char_info = verify_token(token_data["access_token"])

    char_id = char_info["CharacterID"]
    char_name = char_info["CharacterName"]

    tokens = load_tokens()
    tokens["characters"][args.char_name] = {
        "character_id": char_id,
        "character_name": char_name,
        "client_id": args.client_id,
        "refresh_token": token_data["refresh_token"],
    }
    save_tokens(tokens)

    print(f"\n✓ Authenticated as: {char_name} (ID: {char_id})")
    print(f"✓ Saved as key: '{args.char_name}'")
    print(f"✓ Tokens stored in: {TOKENS_FILE}")
    print(f"\nUsage:")
    print(f"  python get_token.py --char {args.char_name}")


if __name__ == "__main__":
    main()
```

### scripts/esi_query.py

```python
#!/usr/bin/env python3
"""EVE ESI API query helper.

Usage:
    python esi_query.py --token <ACCESS_TOKEN> --endpoint /characters/12345/wallet/
    python esi_query.py --token <ACCESS_TOKEN> --endpoint /characters/12345/assets/ --pages
    python esi_query.py --token <ACCESS_TOKEN> --endpoint /characters/12345/contacts/ --method POST --body '[{"contact_id":123,"standing":10}]'

Requires: Python 3.8+ (uses only stdlib)
"""

import argparse
import json
import sys
import time
import urllib.error
import urllib.request

BASE_URL = "https://esi.evetech.net/latest"
USER_AGENT = "OpenClaw-ESI-Skill/1.0 (https://github.com/openclaw/openclaw)"


def esi_request(endpoint: str, token: str, method: str = "GET",
                body: str | None = None, page: int | None = None) -> tuple[dict | list | str, dict]:
    """Make a single ESI request. Returns (parsed_body, headers)."""
    url = f"{BASE_URL}{endpoint}"
    sep = "&" if "?" in url else "?"
    if page is not None:
        url += f"{sep}page={page}"

    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    }

    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = body.encode("utf-8")

    req = urllib.request.Request(url, data=data, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req) as resp:
            resp_headers = {k.lower(): v for k, v in resp.getheaders()}
            raw = resp.read().decode("utf-8")
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError:
                parsed = raw
            return parsed, resp_headers
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        remain = e.headers.get("X-ESI-Error-Limit-Remain", "?")
        reset = e.headers.get("X-ESI-Error-Limit-Reset", "?")
        print(f"HTTP {e.code}: {error_body}", file=sys.stderr)
        print(f"Error limit remaining: {remain}, resets in: {reset}s", file=sys.stderr)
        if e.code == 420:
            wait = int(reset) if reset.isdigit() else 60
            print(f"Rate limited. Waiting {wait}s...", file=sys.stderr)
            time.sleep(wait)
            return esi_request(endpoint, token, method, body, page)
        sys.exit(1)


def esi_request_all_pages(endpoint: str, token: str) -> list:
    """Fetch all pages of a paginated GET endpoint."""
    first_page, headers = esi_request(endpoint, token, page=1)
    total_pages = int(headers.get("x-pages", "1"))
    if not isinstance(first_page, list):
        return [first_page]

    all_results = list(first_page)
    for p in range(2, total_pages + 1):
        page_data, _ = esi_request(endpoint, token, page=p)
        if isinstance(page_data, list):
            all_results.extend(page_data)
        expires = headers.get("expires", "")
        print(f"  Page {p}/{total_pages} fetched ({len(page_data)} items)", file=sys.stderr)
    return all_results


def main():
    parser = argparse.ArgumentParser(description="Query EVE ESI API endpoints")
    parser.add_argument("--token", required=True, help="ESI access token (Bearer)")
    parser.add_argument("--endpoint", required=True,
                        help="ESI endpoint path, e.g. /characters/12345/wallet/")
    parser.add_argument("--method", default="GET", choices=["GET", "POST", "PUT", "DELETE"],
                        help="HTTP method (default: GET)")
    parser.add_argument("--body", default=None, help="JSON body for POST/PUT requests")
    parser.add_argument("--pages", action="store_true",
                        help="Automatically fetch all pages (GET only)")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")
    args = parser.parse_args()

    endpoint = args.endpoint
    if not endpoint.startswith("/"):
        endpoint = "/" + endpoint

    if args.pages and args.method == "GET":
        result = esi_request_all_pages(endpoint, args.token)
    else:
        result, headers = esi_request(endpoint, args.token, args.method, args.body)
        expires = headers.get("expires", "unknown")
        print(f"Cache expires: {expires}", file=sys.stderr)

    indent = 2 if args.pretty else None
    if isinstance(result, (dict, list)):
        print(json.dumps(result, indent=indent, ensure_ascii=False))
    else:
        print(result)


if __name__ == "__main__":
    main()
```

### scripts/get_token.py

```python
#!/usr/bin/env python3
"""EVE ESI token refresh helper.

Reads refresh_token from ~/.openclaw/eve-tokens.json and returns a fresh access_token.

Usage:
    python get_token.py --char main          # prints access token to stdout
    python get_token.py --char main --json   # prints full token response as JSON
    python get_token.py --list               # list all stored characters
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

TOKENS_FILE = os.path.expanduser("~/.openclaw/eve-tokens.json")


def load_tokens():
    if not os.path.exists(TOKENS_FILE):
        print(f"ERROR: Tokens file not found: {TOKENS_FILE}", file=sys.stderr)
        print("Run auth_flow.py first to authenticate.", file=sys.stderr)
        sys.exit(1)
    with open(TOKENS_FILE) as f:
        return json.load(f)


def refresh_access_token(refresh_token, client_id):
    data = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "refresh_token": refresh_token,
        "client_id": client_id,
    }).encode()
    req = urllib.request.Request(
        "https://login.eveonline.com/v2/oauth/token",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"ERROR: Token refresh failed ({e.code}): {body}", file=sys.stderr)
        sys.exit(1)


def save_tokens(data):
    with open(TOKENS_FILE, "w") as f:
        json.dump(data, f, indent=2)
    os.chmod(TOKENS_FILE, 0o600)


def main():
    parser = argparse.ArgumentParser(description="Get a fresh EVE ESI access token")
    parser.add_argument("--char", default="main",
                        help="Character key to use (default: main)")
    parser.add_argument("--json", action="store_true",
                        help="Output full token response as JSON")
    parser.add_argument("--list", action="store_true",
                        help="List all stored characters")
    args = parser.parse_args()

    tokens = load_tokens()
    chars = tokens.get("characters", {})

    if args.list:
        if not chars:
            print("No characters stored. Run auth_flow.py first.")
            return
        for key, c in chars.items():
            print(f"  {key}: {c.get('character_name')} (ID: {c.get('character_id')})")
        return

    if args.char not in chars:
        print(f"ERROR: Character '{args.char}' not found.", file=sys.stderr)
        print(f"Available: {', '.join(chars.keys()) or 'none'}", file=sys.stderr)
        print("Run auth_flow.py --char-name <name> to authenticate.", file=sys.stderr)
        sys.exit(1)

    char = chars[args.char]
    token_data = refresh_access_token(char["refresh_token"], char["client_id"])

    # Save updated refresh_token (EVE rotates it on each refresh)
    if "refresh_token" in token_data:
        chars[args.char]["refresh_token"] = token_data["refresh_token"]
        save_tokens(tokens)

    if args.json:
        print(json.dumps(token_data, indent=2))
    else:
        print(token_data["access_token"])


if __name__ == "__main__":
    main()
```

### scripts/validate_config.py

```python
#!/usr/bin/env python3
"""EVE Dashboard Config Validator.

Validates a config file against the schema and checks:
- JSON syntax
- Schema conformity (required fields, types, allowed values)
- Scope coverage (does the character have the scopes for its alert rules?)
- Env references ($ENV:VAR) — warns if variables are not set

Usage:
    python validate_config.py <config.json>
    python validate_config.py --example    # Show example config
    python validate_config.py --schema     # Show JSON schema

Requires: Python 3.8+ (uses only stdlib)
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SCHEMA_PATH = SCRIPT_DIR.parent / "config" / "schema.json"
EXAMPLE_PATH = SCRIPT_DIR.parent / "config" / "example-config.json"

# Which ESI scopes does each alert type require?
ALERT_SCOPE_MAP: dict[str, list[str]] = {
    "war_declared": ["esi-characters.read_notifications.v1"],
    "war_surrendered": ["esi-characters.read_notifications.v1"],
    "structure_fuel_low": ["esi-characters.read_notifications.v1"],
    "structure_under_attack": ["esi-characters.read_notifications.v1"],
    "skill_complete": ["esi-skills.read_skillqueue.v1"],
    "wallet_large_deposit": ["esi-wallet.read_character_wallet.v1"],
    "wallet_large_withdrawal": ["esi-wallet.read_character_wallet.v1"],
    "contract_expired": ["esi-contracts.read_character_contracts.v1"],
    "industry_job_complete": ["esi-industry.read_character_jobs.v1"],
    "pi_extractor_expired": ["esi-planets.manage_planets.v1"],
    "clone_jump_available": ["esi-characters.read_fatigue.v1"],
    "mail_received": ["esi-mail.read_mail.v1"],
    "killmail": ["esi-killmails.read_killmails.v1"],
}

# Which ESI scopes does each report type require?
REPORT_SCOPE_MAP: dict[str, list[str]] = {
    "net_worth": ["esi-wallet.read_character_wallet.v1", "esi-assets.read_assets.v1"],
    "skill_queue": ["esi-skills.read_skillqueue.v1"],
    "industry_jobs": ["esi-industry.read_character_jobs.v1"],
    "market_orders": ["esi-markets.read_character_orders.v1"],
    "wallet_summary": ["esi-wallet.read_character_wallet.v1"],
    "assets_summary": ["esi-assets.read_assets.v1"],
}

ENV_PATTERN = re.compile(r"^\$ENV:(.+)$")
INTERVAL_PATTERN = re.compile(r"^[0-9]+(s|m|h)$")
TREND_WINDOW_PATTERN = re.compile(r"^[0-9]+(m|h|d)$")


class ValidationResult:
    """Collects errors and warnings during validation."""

    def __init__(self):
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str):
        self.errors.append(msg)

    def warn(self, msg: str):
        self.warnings.append(msg)

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0

    def print_summary(self):
        if self.warnings:
            print(f"\n⚠ {len(self.warnings)} warning(s):", file=sys.stderr)
            for w in self.warnings:
                print(f"  - {w}", file=sys.stderr)

        if self.errors:
            print(f"\n✗ {len(self.errors)} error(s):", file=sys.stderr)
            for e in self.errors:
                print(f"  - {e}", file=sys.stderr)
        else:
            print("\n✓ Config is valid.", file=sys.stderr)


def resolve_env_value(value: str) -> tuple[str | None, bool]:
    """Resolve $ENV:VAR references. Returns (resolved_value, is_env_ref)."""
    if not isinstance(value, str):
        return value, False

    match = ENV_PATTERN.match(value)
    if not match:
        return value, False

    var_name = match.group(1)
    env_val = os.environ.get(var_name)
    return env_val, True


def check_env_refs(config: dict, result: ValidationResult, path: str = ""):
    """Recursively scan config for $ENV: references and check if they are set."""
    if isinstance(config, dict):
        for key, value in config.items():
            current_path = f"{path}.{key}" if path else key
            if isinstance(value, str):
                resolved, is_env = resolve_env_value(value)
                if is_env and resolved is None:
                    var_name = ENV_PATTERN.match(value).group(1)
                    result.warn(f"{current_path}: env variable '{var_name}' is not set")
            elif isinstance(value, (dict, list)):
                check_env_refs(value, result, current_path)
    elif isinstance(config, list):
        for i, item in enumerate(config):
            check_env_refs(item, result, f"{path}[{i}]")


def validate_required_fields(config: dict, result: ValidationResult):
    """Check that all required fields are present."""
    # Top-level
    if "schema_version" not in config:
        result.error("Required field 'schema_version' is missing")
    elif config["schema_version"] != "1.0":
        result.error(f"Unknown schema_version: '{config['schema_version']}' (expected: '1.0')")

    if "notification_channels" not in config:
        result.error("Required field 'notification_channels' is missing")
    else:
        channels = config["notification_channels"]
        if not isinstance(channels, dict) or len(channels) == 0:
            result.error("'notification_channels' must define at least one channel")

    if "characters" not in config:
        result.error("Required field 'characters' is missing")
    elif not isinstance(config["characters"], list) or len(config["characters"]) == 0:
        result.error("'characters' must contain at least one character")
    else:
        for i, char in enumerate(config["characters"]):
            prefix = f"characters[{i}]"
            for field in ["id", "token", "refresh_token", "client_id", "scopes"]:
                if field not in char:
                    result.error(f"{prefix}: required field '{field}' is missing")
            if "scopes" in char and (not isinstance(char["scopes"], list) or len(char["scopes"]) == 0):
                result.warn(f"{prefix}: 'scopes' is empty — no authenticated endpoint will work")


def validate_intervals(config: dict, result: ValidationResult):
    """Check that interval strings have the correct format."""
    # alerts.check_interval
    alerts = config.get("alerts", {})
    if "check_interval" in alerts:
        if not INTERVAL_PATTERN.match(alerts["check_interval"]):
            result.error(f"alerts.check_interval: invalid format '{alerts['check_interval']}' (expected e.g. '5m', '1h')")

    # alerts.rules[].cooldown
    for i, rule in enumerate(alerts.get("rules", [])):
        if "cooldown" in rule and not INTERVAL_PATTERN.match(rule["cooldown"]):
            result.error(f"alerts.rules[{i}].cooldown: invalid format '{rule['cooldown']}'")

    # market.check_interval
    market = config.get("market", {})
    if "check_interval" in market:
        if not INTERVAL_PATTERN.match(market["check_interval"]):
            result.error(f"market.check_interval: invalid format '{market['check_interval']}'")

    # market.items[].cooldown, trend_alert.time_window
    for i, item in enumerate(market.get("items", [])):
        if "cooldown" in item and not INTERVAL_PATTERN.match(item["cooldown"]):
            result.error(f"market.items[{i}].cooldown: invalid format '{item['cooldown']}'")
        trend = item.get("trend_alert", {})
        if "time_window" in trend and not TREND_WINDOW_PATTERN.match(trend["time_window"]):
            result.error(f"market.items[{i}].trend_alert.time_window: invalid format '{trend['time_window']}'")


def validate_alert_types(config: dict, result: ValidationResult):
    """Check that alert types are valid."""
    valid_types = set(ALERT_SCOPE_MAP.keys())
    for i, rule in enumerate(config.get("alerts", {}).get("rules", [])):
        alert_type = rule.get("type")
        if alert_type and alert_type not in valid_types:
            result.error(f"alerts.rules[{i}].type: unknown alert type '{alert_type}'")

        severity = rule.get("severity")
        if severity and severity not in ("info", "warning", "critical"):
            result.error(f"alerts.rules[{i}].severity: invalid '{severity}' (allowed: info, warning, critical)")


def validate_report_templates(config: dict, result: ValidationResult):
    """Check that report templates are valid."""
    valid_templates = set(REPORT_SCOPE_MAP.keys())
    for i, tpl in enumerate(config.get("reports", {}).get("templates", [])):
        name = tpl.get("name")
        if name and name not in valid_templates:
            result.error(f"reports.templates[{i}].name: unknown template '{name}'")

        fmt = tpl.get("format")
        if fmt and fmt not in ("short", "detailed"):
            result.error(f"reports.templates[{i}].format: invalid '{fmt}' (allowed: short, detailed)")


def validate_scope_coverage(config: dict, result: ValidationResult):
    """Check that characters have the scopes required by their alerts and reports."""
    characters = config.get("characters", [])
    if not characters:
        return

    # Collect all required scopes
    needed_scopes: dict[str, list[str]] = {}  # scope -> [reason1, reason2, ...]

    for rule in config.get("alerts", {}).get("rules", []):
        alert_type = rule.get("type", "")
        for scope in ALERT_SCOPE_MAP.get(alert_type, []):
            needed_scopes.setdefault(scope, []).append(f"alert:{alert_type}")

    for tpl in config.get("reports", {}).get("templates", []):
        tpl_name = tpl.get("name", "")
        for scope in REPORT_SCOPE_MAP.get(tpl_name, []):
            needed_scopes.setdefault(scope, []).append(f"report:{tpl_name}")

    # Check each character
    for i, char in enumerate(characters):
        if not char.get("enabled", True):
            continue

        char_scopes = set(char.get("scopes", []))
        char_name = char.get("name", f"ID {char.get('id', '?')}")

        # Respect character filter
        char_id = char.get("id")

        for scope, reasons in needed_scopes.items():
            if scope not in char_scopes:
                reasons_str = ", ".join(sorted(set(reasons)))
                result.warn(
                    f"Character '{char_name}': scope '{scope}' is missing "
                    f"(required for: {reasons_str})"
                )


def validate_channel_refs(config: dict, result: ValidationResult):
    """Check that referenced channels are defined in notification_channels."""
    defined = set(config.get("notification_channels", {}).keys())

    # alerts.channels
    for ch in config.get("alerts", {}).get("channels", []):
        if ch not in defined:
            result.error(f"alerts.channels: channel '{ch}' not defined in notification_channels")

    # reports.channels
    for ch in config.get("reports", {}).get("channels", []):
        if ch not in defined:
            result.error(f"reports.channels: channel '{ch}' not defined in notification_channels")

    # market.channels
    for ch in config.get("market", {}).get("channels", []):
        if ch not in defined:
            result.error(f"market.channels: channel '{ch}' not defined in notification_channels")


def validate_config(config: dict) -> ValidationResult:
    """Run all validations and return the result."""
    result = ValidationResult()

    validate_required_fields(config, result)
    validate_intervals(config, result)
    validate_alert_types(config, result)
    validate_report_templates(config, result)
    validate_scope_coverage(config, result)
    validate_channel_refs(config, result)
    check_env_refs(config, result)

    return result


def main():
    parser = argparse.ArgumentParser(description="EVE Dashboard Config Validator")
    parser.add_argument("config_file", nargs="?", help="Path to config JSON file")
    parser.add_argument("--example", action="store_true", help="Show example config")
    parser.add_argument("--schema", action="store_true", help="Show JSON schema")
    args = parser.parse_args()

    if args.example:
        if not EXAMPLE_PATH.exists():
            print(f"Example config not found: {EXAMPLE_PATH}", file=sys.stderr)
            sys.exit(1)
        print(EXAMPLE_PATH.read_text(encoding="utf-8"))
        return

    if args.schema:
        if not SCHEMA_PATH.exists():
            print(f"Schema not found: {SCHEMA_PATH}", file=sys.stderr)
            sys.exit(1)
        print(SCHEMA_PATH.read_text(encoding="utf-8"))
        return

    if not args.config_file:
        parser.print_help()
        sys.exit(1)

    config_path = Path(args.config_file)
    if not config_path.exists():
        print(f"Config file not found: {config_path}", file=sys.stderr)
        sys.exit(1)

    # Load JSON
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"JSON syntax error in {config_path}:", file=sys.stderr)
        print(f"  Line {e.lineno}, column {e.colno}: {e.msg}", file=sys.stderr)
        sys.exit(1)

    if not isinstance(config, dict):
        print("Config must be a JSON object (not array/string/etc.)", file=sys.stderr)
        sys.exit(1)

    # Validate
    print(f"Validating: {config_path}", file=sys.stderr)
    result = validate_config(config)
    result.print_summary()

    sys.exit(0 if result.ok else 1)


if __name__ == "__main__":
    main()
```

