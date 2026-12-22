---
name: apipick-email-validation
description: Validate email addresses using the apipick Email Validator API. Performs syntax checking, MX record verification, and disposable/throwaway email detection. Use when the user wants to verify an email address, check if an email domain exists and can receive mail, detect disposable or temporary emails, or validate email format. Requires an apipick API key (x-api-key). Get a free key at https://www.apipick.com.
metadata:
  openclaw:
    requires:
      env:
        - APIPICK_API_KEY
    primaryEnv: APIPICK_API_KEY
---

# apipick Email Validator

Validate email addresses with syntax check, MX record lookup, and disposable email detection.

## Endpoint

```
POST https://www.apipick.com/api/check-email
```

**Authentication:** `x-api-key: YOUR_API_KEY` header required.
Get a free API key at https://www.apipick.com/dashboard/api-keys

## Request

```json
{"email": "user@example.com"}
```

## Response

```json
{
  "success": true,
  "code": 200,
  "message": "Email validation complete",
  "data": {
    "email": "user@example.com",
    "valid": true,
    "syntax_valid": true,
    "mx_valid": true,
    "disposable": false,
    "domain": "example.com",
    "normalized": "user@example.com",
    "reason": null
  },
  "credits_used": 1,
  "remaining_credits": 99
}
```

**Key fields:**
- `valid`: `true` only when both `syntax_valid` AND `mx_valid` are true
- `disposable`: `true` if the domain is a known throwaway email service
- `reason`: explanation when validation fails (null on success)
- `normalized`: canonical lowercase form of the email

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid request |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |

**Cost:** 1 credit per request

## Usage Pattern

1. Use `$APIPICK_API_KEY` env var as the `x-api-key` header value; if not set, ask the user for their apipick API key
2. Make the POST request with the email address
3. Report the `valid` status and flag if `disposable` is true
4. Show `reason` when validation fails

See [references/api_reference.md](references/api_reference.md) for full response field descriptions.

## [Additional Markdown]

### README.md

# apipick-email-validation

A skill that validates email addresses using the [apipick](https://www.apipick.com) Email Validator API — performing syntax checking, MX record verification, and disposable email detection.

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

Given an email address, this skill performs:

- **Syntax check** — validates format against RFC rules
- **MX record lookup** — confirms the domain can receive email
- **Disposable detection** — flags known throwaway email services
- **Normalization** — returns the canonical lowercase form

An email is considered `valid` only when both syntax and MX checks pass.

## Requirements

An apipick API key is required. Get 100 free credits at [apipick.com](https://www.apipick.com).

## Usage

Once installed, just ask your AI agent naturally:

- *"Validate the email address user@example.com"*
- *"Is this a real email: test@tempmail.com?"*
- *"Check if john.doe@company.org can receive emails"*

## API Reference

| Field | Value |
|-------|-------|
| Endpoint | `POST https://www.apipick.com/api/check-email` |
| Auth | `x-api-key` header |
| Cost | 1 credit per request |

See [`references/api_reference.md`](references/api_reference.md) for full documentation.

## Links

- [apipick.com](https://www.apipick.com) — API platform
- [Email Validator](https://www.apipick.com/check-email) — product page
- [Get API Key](https://www.apipick.com/dashboard/api-keys)

### references/api_reference.md

# apipick Email Validator - Full API Reference

**Base URL:** `https://www.apipick.com`
**Authentication:** All requests require `x-api-key: YOUR_API_KEY` header.
**Cost:** 1 credit per successful request.

---

## POST /api/check-email

Validates an email address using syntax checking, DNS/MX record lookup, and disposable email detection.

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `email` | string | Yes | The email address to validate |

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `success` | boolean | `true` if the request completed without errors |
| `code` | integer | HTTP status code |
| `message` | string | Human-readable status message |
| `data.email` | string | The submitted email address |
| `data.valid` | boolean | `true` when both `syntax_valid` AND `mx_valid` are true |
| `data.syntax_valid` | boolean | `true` if the email format passes RFC syntax rules |
| `data.mx_valid` | boolean | `true` if the domain has at least one active MX record |
| `data.disposable` | boolean | `true` if the domain is a known disposable/throwaway email service |
| `data.domain` | string | The domain portion of the email address |
| `data.normalized` | string \| null | Canonical lowercase, normalized form of the email |
| `data.reason` | string \| null | Explanation when validation fails; null on success |
| `credits_used` | integer | Number of credits deducted for this request |
| `remaining_credits` | integer | Remaining credits in the account |

**Validation logic:**
- `valid = syntax_valid AND mx_valid`
- An email can have valid syntax but an invalid/nonexistent domain (mx_valid=false)
- `disposable=true` does NOT affect `valid` — it is an independent signal

### HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Invalid request body |
| 401 | Missing or invalid `x-api-key` |
| 402 | Insufficient account credits |

### Example

```bash
curl -X POST https://www.apipick.com/api/check-email \
  -H "Content-Type: application/json" \
  -H "x-api-key: YOUR_API_KEY" \
  -d '{"email": "user@example.com"}'
```

**Valid email:**
```json
{
  "success": true,
  "code": 200,
  "message": "Email validation complete",
  "data": {
    "email": "user@example.com",
    "valid": true,
    "syntax_valid": true,
    "mx_valid": true,
    "disposable": false,
    "domain": "example.com",
    "normalized": "user@example.com",
    "reason": null
  },
  "credits_used": 1,
  "remaining_credits": 99
}
```

**Invalid email (bad domain):**
```json
{
  "success": true,
  "code": 200,
  "message": "Email validation complete",
  "data": {
    "email": "user@notarealdomain123.xyz",
    "valid": false,
    "syntax_valid": true,
    "mx_valid": false,
    "disposable": false,
    "domain": "notarealdomain123.xyz",
    "normalized": "user@notarealdomain123.xyz",
    "reason": "Domain has no MX records"
  },
  "credits_used": 1,
  "remaining_credits": 98
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "javainthinking",
  "slug": "apipick-email-checker",
  "displayName": "Email check and vaildation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771755983268,
    "commit": "https://github.com/openclaw/skills/commit/1bfd00b97578b9c832c6f4ea94f90b70bb31d3b3"
  },
  "history": []
}
```

