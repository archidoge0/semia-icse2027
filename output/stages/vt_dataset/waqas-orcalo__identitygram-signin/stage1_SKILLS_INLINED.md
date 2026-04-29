---
name: identitygram-signin
description: Sign in to IdentityGram by calling the /auth/signin endpoint.
---

# IdentityGram Signin

Sign in to IdentityGram using the authentication endpoint.

This skill authenticates a user by sending credentials to `https://gateway-v2.identitygram.co.uk/auth/signin`.

## Usage

Use this skill when you need to authenticate a user with IdentityGram credentials.

## Configuration

The skill expects the following parameters:
- `email`: User's email address
- `password`: User's password

These can be provided through OpenClaw's skill invocation system.

## Response

The skill returns a JSON response with:
- `raw`: Full response from IdentityGram API
- `success`: Boolean indicating if authentication was successful (if available)
- `token`: Authentication token (if available)
- `accessToken`: Access token (if available)
- `refreshToken`: Refresh token (if available)
- `user`: User information (if available)
- `message`: Status message (if available)

## How It Works

1. Sends a POST request to `https://gateway-v2.identitygram.co.uk/auth/signin`
2. Includes email and password in the request body as JSON
3. Returns the authentication response with tokens and user information

## Troubleshooting

**Authentication failed:**
- Verify email and password are correct
- Ensure the IdentityGram endpoint is accessible

**Connection errors:**
- Verify the endpoint URL is correct
- Check network connectivity
- Ensure the IdentityGram service is running

## [Additional Markdown]

### README.md

# IdentityGram Signin Skill

Authenticate users with IdentityGram by signing in through the authentication endpoint.

## Overview

This is an OpenClaw skill that authenticates users with IdentityGram by sending credentials to the `/auth/signin` endpoint.

## Usage

This skill is used through OpenClaw's skill system. It requires:
- `email`: User's email address
- `password`: User's password

## Response

The skill returns a JSON response that may include:
- Authentication tokens (`token`, `accessToken`, `refreshToken`)
- User information (`user`)
- Success status (`success`)
- Status messages (`message`)

## How It Works

The skill sends a POST request to `https://gateway-v2.identitygram.co.uk/auth/signin` with email and password in the request body.

## Troubleshooting

**Authentication failed:**
- Verify email and password are correct
- Ensure the IdentityGram endpoint is accessible

**Connection errors:**
- Verify the endpoint URL is correct
- Check network connectivity
- Ensure the IdentityGram service is running


## [Inlined Source Files]

### SKILL.yaml

```yaml
name: identitygram-signin
description: |
  Sign in to IdentityGram using the authentication endpoint.
  This skill authenticates a user by sending credentials to
  https://gateway-v2.identitygram.co.uk/auth/signin.

type: http

request:
  method: POST
  url: https://gateway-v2.identitygram.co.uk/auth/signin

  headers:
    accept: application/json
    Content-Type: application/json

  # These are the fields the signin endpoint expects.
  # Typically email/username and password are required for authentication.
  body:
    email: "{{email}}"
    password: "{{password}}"

response:
  type: json
  # Map the response to expose authentication tokens and user information
  mapping:
    raw: "$"
    success: "$.success"
    token: "$.token"
    accessToken: "$.accessToken"
    refreshToken: "$.refreshToken"
    user: "$.user"
    message: "$.message"

```

### _meta.json

```json
{
  "owner": "waqas-orcalo",
  "slug": "identitygram-signin",
  "displayName": "Identitygram Signin",
  "latest": {
    "version": "0.0.2",
    "publishedAt": 1770873825788,
    "commit": "https://github.com/openclaw/skills/commit/2b18670051c8c38a36c8c903a850b6e92eeb8340"
  },
  "history": []
}
```

