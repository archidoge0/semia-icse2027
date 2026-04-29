---
name: apipick-china-phone
description: Validate Chinese mobile phone numbers using the apipick China Phone Checker API. Returns carrier (China Mobile/Telecom/Unicom), province, city, zip code, and area code. Use when the user wants to verify a Chinese phone number, look up carrier information for a Chinese mobile number, or get geographic information associated with a Chinese phone number. Requires an apipick API key (x-api-key). Get a free key at https://www.apipick.com.
metadata:
  openclaw:
    requires:
      env:
        - APIPICK_API_KEY
    primaryEnv: APIPICK_API_KEY
---

# apipick China Phone Checker

Validate Chinese mobile numbers and retrieve carrier and geographic data.

## Endpoint

```
POST https://www.apipick.com/api/check-china-phone
```

**Authentication:** `x-api-key: YOUR_API_KEY` header required.
Get a free API key at https://www.apipick.com/dashboard/api-keys

## Request

```json
{"phone_number": "13800138000"}
```

Supported formats: `13800138000` / `+8613800138000` / `008613800138000`

## Response

```json
{
  "success": true,
  "data": {
    "phone": "13800138000",
    "phone_type": "China Mobile",
    "province": "Beijing",
    "city": "Beijing",
    "zip_code": "100000",
    "area_code": "010"
  }
}
```

`phone_type` values: `China Mobile`, `China Telecom`, `China Unicom`

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid phone number format |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |
| 500 | Server error |

**Cost:** 1 credit per request

## Usage Pattern

1. Use `$APIPICK_API_KEY` env var as the `x-api-key` header value; if not set, ask the user for their apipick API key
2. Make the POST request with the phone number
3. Present carrier and geographic results clearly

See [references/api_reference.md](references/api_reference.md) for full response field descriptions.

## [Additional Markdown]

### README.md

# apipick-china-phone

A skill that validates Chinese mobile phone numbers using the [apipick](https://www.apipick.com) China Phone Checker API — returning carrier, province, city, zip code, and area code.

## Compatible Platforms

This skill works with any AI coding agent that supports skill packages or can execute shell commands:

<table>
  <tr>
    <td align="center" width="160">
      <a href="https://docs.anthropic.com/en/docs/claude-code">
        <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/Claude_AI_symbol.svg/1280px-Claude_AI_symbol.svg.png" width="48" height="48" alt="Claude Code" /><br />
        <b>Claude Code</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://cursor.com">
        <img src="https://cdn.simpleicons.org/cursor/F54E00" width="48" height="48" alt="Cursor" /><br />
        <b>Cursor</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://openai.com/codex/">
        <img src="https://cdn.simpleicons.org/openai/412991" width="48" height="48" alt="OpenAI Codex" /><br />
        <b>OpenAI Codex</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://manus.im">
        <img src="https://cdn.simpleicons.org/meta/0081FB" width="48" height="48" alt="Manus" /><br />
        <b>Manus</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://antigravity.google">
        <img src="https://brandlogos.net/wp-content/uploads/2025/12/google_antigravity-logo_brandlogos.net_qu4jc-512x472.png" width="48" height="48" alt="Google Antigravity" /><br />
        <b>Google Antigravity</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://openclaw.ai">
        <img src="https://pub-9d9ac8d48a724b8eb296cf20dfd3c940.r2.dev/OpenClaw/ClawBot.png" width="48" height="48" alt="OpenClaw" /><br />
        <b>OpenClaw</b>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center"><sub>Anthropic's agentic<br/>CLI for Claude</sub></td>
    <td align="center"><sub>AI-powered<br/>code editor</sub></td>
    <td align="center"><sub>OpenAI's terminal<br/>coding agent</sub></td>
    <td align="center"><sub>Autonomous AI<br/>agent by Meta</sub></td>
    <td align="center"><sub>Google's agent-first<br/>IDE with Gemini</sub></td>
    <td align="center"><sub>Open-source personal<br/>AI assistant</sub></td>
  </tr>
</table>

## What it does

Given a Chinese mobile phone number, this skill returns:

- **Carrier** — China Mobile, China Telecom, or China Unicom
- **Province** — geographic province associated with the number
- **City** — city associated with the number
- **Zip code** — postal code for the area
- **Area code** — regional telephone prefix

## Requirements

An apipick API key is required. Get 100 free credits at [apipick.com](https://www.apipick.com).

## Usage

Once installed, just ask your AI agent naturally:

- *"Validate the Chinese phone number 13800138000"*
- *"What carrier is +8613912345678 on?"*
- *"Which province is this Chinese number from: 02112345678?"*

## API Reference

| Field | Value |
|-------|-------|
| Endpoint | `POST https://www.apipick.com/api/check-china-phone` |
| Auth | `x-api-key` header |
| Cost | 1 credit per request |

See [`references/api_reference.md`](references/api_reference.md) for full documentation.

## Links

- [apipick.com](https://www.apipick.com) — API platform
- [China Phone Checker](https://www.apipick.com/check-china-phone) — product page
- [Get API Key](https://www.apipick.com/dashboard/api-keys)

### references/api_reference.md

# apipick China Phone Checker - Full API Reference

**Base URL:** `https://www.apipick.com`
**Authentication:** All requests require `x-api-key: YOUR_API_KEY` header.
**Cost:** 1 credit per successful request.

---

## POST /api/check-china-phone

Validates a Chinese mobile phone number and returns carrier and geographic information.

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `phone_number` | string | Yes | Chinese phone number in any supported format |

**Supported formats:**
- 11-digit domestic: `13800138000`
- With +86 prefix: `+8613800138000`
- With 0086 prefix: `008613800138000`

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `success` | boolean | `true` if the request succeeded |
| `code` | integer | HTTP status code |
| `message` | string | Human-readable status message |
| `data.phone` | string | The normalized phone number |
| `data.phone_type` | string | Carrier name: `China Mobile`, `China Telecom`, or `China Unicom` |
| `data.province` | string | Province associated with the number |
| `data.city` | string | City associated with the number |
| `data.zip_code` | string | Postal code for the area |
| `data.area_code` | string | Regional telephone area code prefix |

### HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Invalid phone number format |
| 401 | Missing or invalid `x-api-key` |
| 402 | Insufficient account credits |
| 500 | Internal server error |

### Example

```bash
curl -X POST https://www.apipick.com/api/check-china-phone \
  -H "Content-Type: application/json" \
  -H "x-api-key: YOUR_API_KEY" \
  -d '{"phone_number": "13800138000"}'
```

```json
{
  "success": true,
  "data": {
    "phone": "13800138000",
    "phone_type": "China Mobile",
    "province": "Beijing",
    "city": "Beijing",
    "zip_code": "100000",
    "area_code": "010"
  }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "javainthinking",
  "slug": "apipick-china-phone-checker",
  "displayName": "China Phone Checker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771755795618,
    "commit": "https://github.com/openclaw/skills/commit/a66df1f4e5a2f10be020ea91d4308709c7430637"
  },
  "history": []
}
```

