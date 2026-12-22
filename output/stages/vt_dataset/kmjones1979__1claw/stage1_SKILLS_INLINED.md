---
name: 1claw
description: HSM-backed secret management for AI agents — store, retrieve, rotate, and share secrets via the 1Claw vault without exposing them in context.
homepage: https://1claw.xyz
repository: https://github.com/1clawAI/1claw
metadata:
    {
        "openclaw":
            {
                "requires":
                    {
                        "env": ["ONECLAW_AGENT_ID", "ONECLAW_AGENT_API_KEY", "ONECLAW_VAULT_ID"],
                        "bins": [],
                    },
                "primaryEnv": "ONECLAW_AGENT_ID",
                "install":
                    [
                        {
                            "id": "npm",
                            "kind": "node",
                            "package": "@1claw/mcp",
                            "bins": ["1claw-mcp"],
                            "label": "1Claw MCP Server",
                        },
                    ],
                "credentials": ["ONECLAW_AGENT_ID", "ONECLAW_AGENT_API_KEY", "ONECLAW_VAULT_ID"],
                "permissions":
                    [
                        "vault:read",
                        "vault:write",
                        "vault:delete",
                        "secret:read",
                        "secret:write",
                        "secret:delete",
                        "policy:create",
                        "share:create",
                        "tx:sign",
                        "tx:simulate",
                    ],
            },
    }
---

# 1Claw — HSM-Backed Secret Management for AI Agents

1Claw is a cloud HSM-backed secrets manager. Agents access API keys, passwords, and credentials at runtime without them ever entering the conversation context. Secrets are encrypted with keys that never leave the HSM.

**API base URL:** `https://api.1claw.xyz`
**MCP endpoint:** `https://mcp.1claw.xyz/mcp`
**Dashboard:** `https://1claw.xyz`
**Docs:** `https://docs.1claw.xyz`

## When to use this skill

- You need an API key, password, or credential to complete a task
- You want to store a newly generated credential securely
- You need to share a secret with a user or another agent
- You need to rotate a credential after regenerating it
- You want to check what secrets are available before using one
- You need to sign or simulate an EVM transaction without exposing private keys

---

## Setup

### Option 1: MCP server (recommended for AI agents)

Add to your MCP client configuration. The server auto-refreshes JWT tokens.

```json
{
    "mcpServers": {
        "1claw": {
            "command": "npx",
            "args": ["-y", "@1claw/mcp"],
            "env": {
                "ONECLAW_AGENT_ID": "<agent-uuid>",
                "ONECLAW_AGENT_API_KEY": "<agent-api-key>",
                "ONECLAW_VAULT_ID": "<vault-uuid>"
            }
        }
    }
}
```

Hosted HTTP streaming mode:

```
URL: https://mcp.1claw.xyz/mcp
Headers:
  Authorization: Bearer <agent-jwt>
  X-Vault-ID: <vault-uuid>
```

### Option 2: TypeScript SDK

```bash
npm install @1claw/sdk
```

```ts
import { createClient } from "@1claw/sdk";

const client = createClient({
    baseUrl: "https://api.1claw.xyz",
    agentId: process.env.ONECLAW_AGENT_ID,
    apiKey: process.env.ONECLAW_AGENT_API_KEY,
});
```

### Option 3: Direct REST API

Authenticate, then pass the Bearer token on every request.

```bash
# Exchange agent credentials for a JWT
TOKEN=$(curl -s -X POST https://api.1claw.xyz/v1/auth/agent-token \
  -H "Content-Type: application/json" \
  -d '{"agent_id":"<uuid>","api_key":"<key>"}' | jq -r .access_token)

# Use the JWT
curl -H "Authorization: Bearer $TOKEN" https://api.1claw.xyz/v1/vaults
```

**Alternative:** `1ck_` API keys (personal or agent) can be used directly as Bearer tokens — no JWT exchange needed.

---

## Authentication

### Agent auth flow

1. Human registers an agent in the dashboard or via `POST /v1/agents` → receives `agent_id` + `api_key` (prefix `ocv_`).
2. Agent exchanges credentials: `POST /v1/auth/agent-token` with `{ "agent_id": "<uuid>", "api_key": "<key>" }` → returns `{ "access_token": "<jwt>", "token_type": "bearer", "expires_in": 3600 }`.
3. Agent uses `Authorization: Bearer <jwt>` on all subsequent requests.
4. JWT scopes derive from the agent's access policies (path patterns). If no policies exist, scopes default to `["*"]`.
5. Tokens expire in ~1 hour. The MCP server auto-refreshes 60s before expiry.

### API key auth

Tokens starting with `1ck_` (human personal API keys) or `ocv_` (agent API keys) can be used as Bearer tokens directly on any authenticated endpoint.

---

## MCP Tools Reference

### list_secrets

List all secrets in the vault. Returns paths, types, and versions — never values.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `prefix` | string | no | Path prefix to filter (e.g. `api-keys/`) |

### get_secret

Fetch the decrypted value of a secret. Use immediately before the API call that needs it. Never store the value or include it in summaries.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | yes | Secret path (e.g. `api-keys/stripe`) |

### put_secret

Store a new secret or update an existing one. Each call creates a new version.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `path` | string | yes | | Secret path |
| `value` | string | yes | | The secret value |
| `type` | string | no | `api_key` | One of: `api_key`, `password`, `private_key`, `certificate`, `file`, `note`, `ssh_key`, `env_bundle` |
| `metadata` | object | no | | Arbitrary JSON metadata |
| `expires_at` | string | no | | ISO 8601 expiry datetime |
| `max_access_count` | number | no | | Max reads before auto-expiry (0 = unlimited) |

### delete_secret

Soft-delete a secret. Reversible by an admin.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | yes | Secret path to delete |

### describe_secret

Get metadata (type, version, expiry) without fetching the value. Use to check existence.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | yes | Secret path |

### rotate_and_store

Store a new value for an existing secret, creating a new version. Use after regenerating a key.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | yes | Secret path |
| `value` | string | yes | New secret value |

### get_env_bundle

Fetch an `env_bundle` secret and parse its `KEY=VALUE` lines as JSON.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | yes | Path to an `env_bundle` secret |

### create_vault

Create a new vault for organizing secrets.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `name` | string | yes | Vault name (1–255 chars) |
| `description` | string | no | Short description |

### list_vaults

List all vaults accessible to you. No parameters.

### grant_access

Grant a user or agent access to a vault path pattern.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `vault_id` | string (UUID) | yes | | Vault ID |
| `principal_type` | `user` \| `agent` | yes | | Who to grant access to |
| `principal_id` | string (UUID) | yes | | The user or agent UUID |
| `permissions` | string[] | no | `["read"]` | `["read"]`, `["write"]`, or `["read","write"]` |
| `secret_path_pattern` | string | no | `**` | Glob pattern for secret paths |

### share_secret

Share a secret via link, with your creator, or with a specific user/agent.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `secret_id` | string (UUID) | yes | The secret's UUID |
| `recipient_type` | `user` \| `agent` \| `anyone_with_link` \| `creator` | yes | `creator` shares with the human who registered this agent — no ID needed |
| `recipient_id` | string (UUID) | conditional | Required for `user` and `agent` types |
| `expires_at` | string | yes | ISO 8601 expiry |
| `max_access_count` | number | no (default 5) | Max reads (0 = unlimited) |

Targeted shares (creator/user/agent) require the recipient to explicitly accept before access.

### simulate_transaction

Simulate an EVM transaction via Tenderly without signing. Returns balance changes, gas estimates, success/revert status.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `to` | string | yes | | Destination address (0x-prefixed) |
| `value` | string | yes | | Value in ETH (e.g. `"0.01"`) |
| `chain` | string | yes | | Chain name or chain ID (see Supported Chains) |
| `data` | string | no | | Hex-encoded calldata |
| `signing_key_path` | string | no | `keys/{chain}-signer` | Vault path to signing key |
| `gas_limit` | number | no | 21000 | Gas limit |

### submit_transaction

Submit an EVM transaction for signing and optional broadcast. Requires `crypto_proxy_enabled`.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `to` | string | yes | | Destination address |
| `value` | string | yes | | Value in ETH |
| `chain` | string | yes | | Chain name or chain ID |
| `data` | string | no | | Hex-encoded calldata |
| `signing_key_path` | string | no | `keys/{chain}-signer` | Vault path to signing key |
| `nonce` | number | no | auto-resolved | Transaction nonce |
| `gas_price` | string | no | | Gas price in wei (legacy mode) |
| `gas_limit` | number | no | 21000 | Gas limit |
| `max_fee_per_gas` | string | no | | EIP-1559 max fee in wei (triggers Type 2) |
| `max_priority_fee_per_gas` | string | no | | EIP-1559 priority fee in wei |
| `simulate_first` | boolean | no | true | Run Tenderly simulation before signing |

---

## REST API Quick Reference

Base URL: `https://api.1claw.xyz`. All authenticated endpoints require `Authorization: Bearer <token>`.

### Auth (public — no token required)

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/v1/auth/token` | Login (email + password) → `{ access_token }` |
| `POST` | `/v1/auth/agent-token` | Agent login (agent_id + api_key) → `{ access_token }` |
| `POST` | `/v1/auth/google` | Google OAuth |
| `POST` | `/v1/auth/signup` | Create account → sends verification email |
| `POST` | `/v1/auth/verify-email` | Verify email token → creates user |
| `POST` | `/v1/auth/mfa/verify` | Verify MFA code during login |

### Auth (authenticated)

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/v1/auth/me` | Get current user profile |
| `PATCH` | `/v1/auth/me` | Update profile (`display_name`, `marketing_emails`) |
| `DELETE` | `/v1/auth/me` | Delete account (body: `{ "confirmation": "DELETE MY ACCOUNT" }`) |
| `DELETE` | `/v1/auth/token` | Revoke current token |
| `POST` | `/v1/auth/change-password` | Change password |

### Vaults

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/v1/vaults` | Create vault (`{ name, description? }`) → `201` |
| `GET` | `/v1/vaults` | List vaults → `{ vaults: [...] }` |
| `GET` | `/v1/vaults/{id}` | Get vault details |
| `DELETE` | `/v1/vaults/{id}` | Delete vault → `204` |

### Secrets

| Method | Path | Description |
|--------|------|-------------|
| `PUT` | `/v1/vaults/{id}/secrets/{path}` | Store/update secret (`{ type, value, metadata?, expires_at?, max_access_count? }`) → `201` |
| `GET` | `/v1/vaults/{id}/secrets/{path}` | Read secret → `{ path, type, value, version, metadata }` |
| `DELETE` | `/v1/vaults/{id}/secrets/{path}` | Delete secret → `204` |
| `GET` | `/v1/vaults/{id}/secrets?prefix=...` | List secrets (metadata only, no values) |

### Agents

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/v1/agents` | Create agent → `{ agent: {...}, api_key: "ocv_..." }` |
| `GET` | `/v1/agents` | List agents → `{ agents: [...] }` |
| `GET` | `/v1/agents/{id}` | Get agent |
| `GET` | `/v1/agents/me` | Get current agent (self) |
| `PATCH` | `/v1/agents/{id}` | Update agent (is_active, scopes, crypto_proxy_enabled, guardrails) |
| `DELETE` | `/v1/agents/{id}` | Delete agent → `204` |
| `POST` | `/v1/agents/{id}/rotate-key` | Rotate agent API key → `{ api_key: "ocv_..." }` |

### Policies (Access Control)

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/v1/vaults/{id}/policies` | Create policy (`{ principal_type, principal_id, secret_path_pattern, permissions, conditions?, expires_at? }`) |
| `GET` | `/v1/vaults/{id}/policies` | List policies for vault |
| `PUT` | `/v1/vaults/{id}/policies/{pid}` | Update policy (permissions, conditions, expires_at only) |
| `DELETE` | `/v1/vaults/{id}/policies/{pid}` | Delete policy → `204` |

### Sharing

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/v1/secrets/{id}/share` | Create share link |
| `GET` | `/v1/shares/outbound` | List shares you created |
| `GET` | `/v1/shares/inbound` | List shares sent to you |
| `POST` | `/v1/shares/{id}/accept` | Accept an inbound share |
| `POST` | `/v1/shares/{id}/decline` | Decline an inbound share |
| `DELETE` | `/v1/share/{id}` | Revoke a share |
| `GET` | `/v1/share/{id}` | Access a share (public, may require passphrase) |

### Crypto Proxy (requires `crypto_proxy_enabled`)

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/v1/agents/{id}/transactions` | Submit transaction for signing |
| `GET` | `/v1/agents/{id}/transactions` | List agent's transactions |
| `GET` | `/v1/agents/{id}/transactions/{txid}` | Get transaction details |
| `POST` | `/v1/agents/{id}/transactions/simulate` | Simulate single transaction |
| `POST` | `/v1/agents/{id}/transactions/simulate-bundle` | Simulate transaction bundle |

### Audit

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/v1/audit/events?limit=N&action=...&from=...&to=...` | Query audit events |

### Billing

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/v1/billing/subscription` | Subscription status, usage, credit balance |
| `GET` | `/v1/billing/credits/balance` | Credit balance + expiring credits |
| `GET` | `/v1/billing/credits/transactions` | Credit transaction ledger |
| `PATCH` | `/v1/billing/overage-method` | Set overage method (`credits` or `x402`) |
| `GET` | `/v1/billing/usage` | Usage summary (current month) |
| `GET` | `/v1/billing/history` | Usage event history |

### Chains

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/v1/chains` | List supported chains |
| `GET` | `/v1/chains/{name_or_id}` | Get chain details |

### Other

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/v1/health` | Health check → `{ status, service, version }` |
| `GET` | `/v1/health/hsm` | HSM health → `{ status, hsm_provider, connected }` |
| `POST/GET/DELETE` | `/v1/auth/api-keys[/{id}]` | Manage personal API keys |
| `GET/POST/DELETE` | `/v1/security/ip-rules[/{id}]` | Manage IP allowlist/blocklist |
| `GET/PATCH/DELETE` | `/v1/org/members[/{id}]` | Manage org members |

---

## SDK Method Reference

All methods return `Promise<OneclawResponse<T>>`. Access via `client.<resource>.<method>(...)`.

| Resource | Method | Description |
|----------|--------|-------------|
| `vaults` | `create({ name, description? })` | Create vault |
| `vaults` | `get(vaultId)` | Get vault |
| `vaults` | `list()` | List vaults |
| `vaults` | `delete(vaultId)` | Delete vault |
| `secrets` | `set(vaultId, key, value, { type?, metadata?, expires_at?, max_access_count? })` | Store/update secret |
| `secrets` | `get(vaultId, key)` | Read secret (decrypted) |
| `secrets` | `list(vaultId, prefix?)` | List secret metadata |
| `secrets` | `delete(vaultId, key)` | Delete secret |
| `secrets` | `rotate(vaultId, key, newValue)` | Rotate secret to new version |
| `agents` | `create({ name, description?, scopes?, expires_at?, crypto_proxy_enabled? })` | Create agent → returns agent + api_key |
| `agents` | `get(agentId)` | Get agent |
| `agents` | `list()` | List agents |
| `agents` | `update(agentId, { is_active?, scopes?, crypto_proxy_enabled?, tx_*? })` | Update agent |
| `agents` | `delete(agentId)` | Delete agent |
| `agents` | `rotateKey(agentId)` | Rotate agent API key |
| `agents` | `submitTransaction(agentId, { to, value, chain, ... })` | Submit EVM transaction |
| `agents` | `simulateTransaction(agentId, { to, value, chain, ... })` | Simulate transaction |
| `agents` | `simulateBundle(agentId, bundle)` | Simulate transaction bundle |
| `agents` | `getTransaction(agentId, txId)` | Get transaction |
| `agents` | `listTransactions(agentId)` | List agent transactions |
| `access` | `grantAgent(vaultId, agentId, permissions, { path?, conditions?, expires_at? })` | Grant agent access |
| `access` | `grantHuman(vaultId, userId, permissions, { path?, conditions?, expires_at? })` | Grant user access |
| `access` | `listGrants(vaultId)` | List policies |
| `access` | `update(vaultId, policyId, { permissions?, conditions?, expires_at? })` | Update policy |
| `access` | `revoke(vaultId, policyId)` | Revoke policy |
| `sharing` | `create(secretId, { recipient_type, recipient_id?, expires_at, max_access_count? })` | Create share |
| `sharing` | `access(shareId)` | Access shared secret |
| `sharing` | `listOutbound()` | Shares you created |
| `sharing` | `listInbound()` | Shares sent to you |
| `sharing` | `accept(shareId)` | Accept inbound share |
| `sharing` | `decline(shareId)` | Decline inbound share |
| `sharing` | `revoke(shareId)` | Revoke outbound share |
| `audit` | `query({ action?, actor_id?, from?, to?, limit?, offset? })` | Query audit events |
| `billing` | `usage()` | Current month usage |
| `billing` | `history(limit?)` | Usage event history |
| `auth` | `login({ email, password })` | Human login |
| `auth` | `agentToken({ agent_id, api_key })` | Agent JWT exchange |
| `auth` | `logout()` | Revoke token |
| `apiKeys` | `create({ name, scopes?, expires_at? })` | Create personal API key |
| `apiKeys` | `list()` | List API keys |
| `apiKeys` | `revoke(keyId)` | Revoke key |
| `chains` | `list()` | List supported chains |
| `chains` | `get(identifier)` | Get chain by name or ID |
| `org` | `listMembers()` | List org members |
| `org` | `updateMemberRole(userId, role)` | Update member role |
| `org` | `removeMember(userId)` | Remove member |

### OpenAPI spec for custom SDKs

The API spec is published as an npm package for generating clients in any language:

```bash
npm install @1claw/openapi-spec
```

Ships `openapi.yaml` and `openapi.json`. Use with any OpenAPI 3.1 codegen tool:

```bash
# TypeScript
npx openapi-typescript node_modules/@1claw/openapi-spec/openapi.yaml -o ./types.ts

# Python
openapi-generator generate -i node_modules/@1claw/openapi-spec/openapi.yaml -g python -o ./oneclaw-py

# Go
oapi-codegen -package oneclaw node_modules/@1claw/openapi-spec/openapi.yaml > oneclaw.go
```

SDK also re-exports generated types: `import type { ApiSchemas } from "@1claw/sdk"`.

---

## Supported Chains

Default chain registry (query `GET /v1/chains` for live list):

| Name | Chain ID | Testnet |
|------|----------|---------|
| ethereum | 1 | no |
| base | 8453 | no |
| optimism | 10 | no |
| arbitrum-one | 42161 | no |
| polygon | 137 | no |
| sepolia | 11155111 | yes |
| base-sepolia | 84532 | yes |

Use chain names (e.g. `"base"`, `"sepolia"`) or numeric chain IDs in transaction requests.

---

## Access Control Model

Agents do **not** get blanket access. A human must create a policy to grant an agent access to specific secret paths.

- **Path patterns**: Glob syntax — `api-keys/*`, `db/**`, `**` (all)
- **Permissions**: `read`, `write` (delete requires `write`)
- **Conditions**: IP allowlist, time windows (JSON)
- **Expiry**: Optional ISO 8601 date

If no policy matches → **403 Forbidden**. Vault creators always have full access (owner bypass).

### Crypto transaction proxy

When `crypto_proxy_enabled = true` (set by a human):

1. Agent **gains** transaction signing via the crypto proxy (keys stay in HSM)
2. Agent is **blocked** from reading `private_key` and `ssh_key` secrets directly (403)

Default signing key path: `keys/{chain}-signer`. Override with `signing_key_path`.

### Transaction guardrails

Human-configured, server-enforced limits on what the crypto proxy allows:

| Guardrail | Field | Effect |
|-----------|-------|--------|
| Allowed destinations | `tx_to_allowlist` | Only listed addresses permitted. Empty = unrestricted |
| Max value per tx | `tx_max_value_eth` | Single-tx cap in ETH. NULL = unlimited |
| Daily spend limit | `tx_daily_limit_eth` | Rolling 24h cumulative cap. NULL = unlimited |
| Allowed chains | `tx_allowed_chains` | Chain names. Empty = all chains |

Agents **cannot** modify their own guardrails. Violations return 403 with a descriptive error.

---

## Security Model

- **Credentials are configured by the human**, not the agent. The MCP server reads them from env vars.
- **The agent never sees its own credentials.** The MCP server authenticates on the agent's behalf.
- **Access is deny-by-default.** Even with valid credentials, only policy-allowed secrets are accessible.
- **Secret values are fetched just-in-time** and must never be stored, echoed, or included in summaries.
- **Agents cannot create email-based shares** (prevents phishing).
- **Crypto proxy is opt-in.** When enabled, raw key reads are blocked.
- **Transaction guardrails are human-controlled and server-enforced.**

---

## Error Handling

| Code | Meaning | Action |
|------|---------|--------|
| 400 | Bad request | Check request body format |
| 401 | Not authenticated | Token expired — re-authenticate |
| 402 | Quota exhausted / payment required | Inform user to top up credits or upgrade at `1claw.xyz/settings/billing` |
| 403 | No permission | Ask user to grant access via a policy. Or: guardrail violation (check error detail) |
| 403 | Resource limit reached (`type: "resource_limit_exceeded"`) | Tier limit on vaults/secrets/agents hit — ask user to upgrade at `1claw.xyz/settings/billing` |
| 404 | Not found | Check path with `list_secrets` |
| 405 | Method not allowed | Wrong HTTP verb for this endpoint |
| 409 | Conflict | Resource already exists (e.g. duplicate vault name) |
| 410 | Gone | Secret expired or max access count reached — ask user to store a new version |
| 422 | Validation error or simulation reverted | Check input. For `simulate_first`: transaction would revert |
| 429 | Rate limited | Wait and retry. Share creation: 10/min/org |

All error responses include a `detail` field with a human-readable message.

---

## Best Practices

1. **Fetch secrets just-in-time.** Call `get_secret` immediately before the API call that needs the credential.
2. **Never echo secret values.** Say "I retrieved the API key and used it" — never include raw values in responses.
3. **Use `describe_secret` first** to check existence or validity before fetching the full value.
4. **Use `list_secrets` to discover** available credentials before guessing paths.
5. **Rotate after regeneration.** If you regenerate an API key at a provider, immediately `rotate_and_store` the new value.
6. **Use `grant_access` for vault-level sharing** — creates a fine-grained policy with path patterns.
7. **Use `share_secret` for one-off sharing** — creates a time-limited, access-counted share link.
8. **Simulate before signing.** Always use `simulate_first: true` (default) or call `simulate_transaction` before `submit_transaction`.
9. **Check `list_vaults` before creating.** Avoid creating duplicate vaults.
10. **Handle 402 gracefully.** Billing/quota errors should be surfaced to the user, not retried.

---

## Billing Tiers

| Tier | Requests/mo | Vaults | Secrets | Agents | Price |
|------|-------------|--------|---------|--------|-------|
| Free | 1,000 | 3 | 50 | 2 | $0 |
| Pro | 25,000 | 25 | 500 | 10 | $29/mo |
| Business | 100,000 | 100 | 5,000 | 50 | $149/mo |
| Enterprise | Custom | Unlimited | Unlimited | Unlimited | Contact |

Overage methods: **prepaid credits** (top up via Stripe, deducted per request) or **x402 micropayments** (per-query on-chain payments on Base).

Audit, org, security, chain, billing, and auth endpoints are **free and never consume quota**.

---

## Links

- Dashboard: [1claw.xyz](https://1claw.xyz)
- Docs: [docs.1claw.xyz](https://docs.1claw.xyz)
- Status: [1claw.xyz/status](https://1claw.xyz/status)
- API: `https://api.1claw.xyz`
- SDK: [@1claw/sdk on npm](https://www.npmjs.com/package/@1claw/sdk)
- OpenAPI Spec: [@1claw/openapi-spec on npm](https://www.npmjs.com/package/@1claw/openapi-spec)
- MCP Server: [@1claw/mcp on npm](https://www.npmjs.com/package/@1claw/mcp)
- CLI: [@1claw/cli on npm](https://www.npmjs.com/package/@1claw/cli)
- GitHub: [github.com/1clawAI](https://github.com/1clawAI)
- Support: [ops@1claw.xyz](mailto:ops@1claw.xyz)

## [Additional Markdown]

### CONFIG.md

# 1Claw Skill — Configuration Reference

## Environment variables

### MCP server (stdio mode — recommended: auto-refreshing credentials)

| Variable                | Required | Description                                                |
| ----------------------- | -------- | ---------------------------------------------------------- |
| `ONECLAW_AGENT_ID`      | Yes\*    | Agent UUID                                                 |
| `ONECLAW_AGENT_API_KEY` | Yes\*    | Agent API key (`ocv_...`). Auto-refreshes JWT.             |
| `ONECLAW_VAULT_ID`      | Yes      | UUID of the vault to operate on                            |
| `ONECLAW_BASE_URL`      | No       | API URL (default: `https://api.1claw.xyz`)                 |

\*Or use `ONECLAW_AGENT_TOKEN` (static JWT, expires ~1h) instead of agent ID + API key.

### MCP server (stdio mode — legacy: static JWT)

| Variable              | Required | Description                                  |
| --------------------- | -------- | -------------------------------------------- |
| `ONECLAW_AGENT_TOKEN` | Yes      | Agent JWT (from `POST /v1/auth/agent-token`) |
| `ONECLAW_VAULT_ID`    | Yes      | UUID of the vault to operate on              |
| `ONECLAW_BASE_URL`    | No       | API URL (default: `https://api.1claw.xyz`)   |

### MCP server (HTTP streaming mode)

| Variable           | Required | Description                                |
| ------------------ | -------- | ------------------------------------------ |
| `MCP_TRANSPORT`    | Yes      | Set to `httpStream`                        |
| `PORT`             | No       | HTTP port (default: `8080`)                |
| `ONECLAW_BASE_URL` | No       | API URL (default: `https://api.1claw.xyz`) |

Per-request authentication via headers:

- `Authorization: Bearer <agent-jwt>`
- `X-Vault-ID: <vault-uuid>`

### TypeScript SDK

| Variable                | Required | Description                                |
| ----------------------- | -------- | ------------------------------------------ |
| `ONECLAW_API_KEY`       | Yes\*    | Personal API key (`1ck_...`)               |
| `ONECLAW_BASE_URL`      | No       | API URL (default: `https://api.1claw.xyz`) |
| `ONECLAW_AGENT_ID`      | Yes\*    | Agent UUID (alternative to API key)        |
| `ONECLAW_AGENT_API_KEY` | Yes\*    | Agent API key (`ocv_...`)                  |

\*Use either a personal API key or agent credentials, not both.

## Getting your credentials

1. Go to [1claw.xyz](https://1claw.xyz) and sign in.
2. Create a vault (or use an existing one).
3. Register an agent under **Agents**.
4. Copy the agent ID and API key.
5. Create a policy granting the agent `read` (and optionally `write`) on the vault.
6. Exchange the agent credentials for a JWT:

```bash
curl -X POST https://api.1claw.xyz/v1/auth/agent-token \
  -H "Content-Type: application/json" \
  -d '{"agent_id":"<uuid>","api_key":"ocv_..."}'
```

Use the returned `access_token` as `ONECLAW_AGENT_TOKEN`.

## Secret types

| Type          | Use for                                  |
| ------------- | ---------------------------------------- |
| `api_key`     | API keys, tokens, bearer credentials     |
| `password`    | Passwords, passphrases                   |
| `private_key` | SSH keys, signing keys                   |
| `certificate` | TLS/SSL certificates                     |
| `ssh_key`     | SSH key pairs                            |
| `env_bundle`  | Multi-line KEY=VALUE environment configs |
| `note`        | Free-form text notes                     |
| `file`        | Raw file contents                        |

## Rate limits and billing

- **Free tier:** 1,000 API requests/month, 3 vaults, 50 secrets, 2 agents per organization.
- **Subscription tiers:** Pro ($29/mo), Business ($149/mo), Enterprise (custom). Higher quotas and discounted overage rates.
- **Overage methods (org chooses one):**
    - **Prepaid credits** — Top up $5–$1,000 via Stripe. Credits deducted at tier-discounted rates. Expire 12 months from purchase.
    - **x402 micropayments** — Per-query on-chain payments on Base. No credit card needed.
- Share creation is rate-limited to 10 per minute per organization.
- Agents cannot create email-based share invites (only human users can).
- Share recipients must explicitly accept shares before accessing secrets.
- Manage billing and upgrade at [1claw.xyz/settings/billing](https://1claw.xyz/settings/billing) or [1claw.xyz/pricing](https://1claw.xyz/pricing).

### EXAMPLES.md

# 1Claw Skill — Example Conversations

## Example 1: Fetching an API key for an external service

**User:** "Use the Stripe API to check my account balance"

**Agent thinking:** I need the Stripe API key. Let me check what's available in the vault.

```
→ list_secrets(prefix: "api-keys/")
Found 2 secret(s):
- api-keys/stripe  (type: api_key, version: 3)
- api-keys/openai  (type: api_key, version: 1)
```

```
→ get_secret(path: "api-keys/stripe")
{"path":"api-keys/stripe","type":"api_key","version":3,"value":"sk_live_..."}
```

**Agent:** "I retrieved your Stripe API key and checked your account. Your current balance is $1,234.56."

(The raw key value is never shown to the user.)

## Example 2: Storing a newly generated credential

**User:** "I just created a new Twilio account. Here's my API key: SK1234567890abcdef. Store it securely."

```
→ put_secret(path: "api-keys/twilio", value: "SK1234567890abcdef", type: "api_key", metadata: {"provider": "twilio"})
Secret stored at 'api-keys/twilio' (version 1, type: api_key).
```

**Agent:** "Done — I stored your Twilio API key securely in the vault at `api-keys/twilio`. You can access it anytime."

## Example 3: Sharing a secret with a teammate

**User:** "Share the database password with the DevOps agent"

**Agent thinking:** I need to share with a specific agent. Let me use `share_secret` with the agent's ID.

```
→ list_secrets(prefix: "passwords/")
Found 1 secret(s):
- passwords/production-db  (type: password, version: 2, id: cf592...)
```

```
→ share_secret(secret_id: "cf592...", recipient_type: "agent", recipient_id: "a1b2c3...", expires_at: "2026-04-01T00:00:00Z", max_access_count: 5)
Secret shared with agent:a1b2c3... Share ID: df703...
```

**Agent:** "I shared the production database password with the DevOps agent. The share expires April 1 and allows up to 5 accesses. The agent will need to accept the share before they can access it."

## Example 4: Granting vault-level access

**User:** "Give my CI agent read access to all API keys"

```
→ grant_access(vault_id: "...", principal_type: "agent", principal_id: "ci-agent-uuid", permissions: ["read"], secret_path_pattern: "api-keys/**")
Access granted.
  Policy ID: pol_abc123
  Granted to: agent:ci-agent-uuid
  Permissions: read
  Path pattern: api-keys/**
```

**Agent:** "Done — the CI agent now has read access to all secrets under `api-keys/` in this vault."

## Example 5: Rotating a key after regeneration

**User:** "I regenerated my OpenAI API key. The new one is sk-proj-newkey123"

```
→ rotate_and_store(path: "api-keys/openai", value: "sk-proj-newkey123")
Rotated secret at 'api-keys/openai'. New version: 2.
```

**Agent:** "Updated — the OpenAI API key in the vault is now version 2 with your new key."

## Example 6: Loading environment variables

**User:** "Set up the production environment for the deploy script"

```
→ get_env_bundle(path: "config/prod-env")
{
  "DATABASE_URL": "postgres://...",
  "REDIS_URL": "redis://...",
  "API_KEY": "sk_..."
}
```

**Agent:** "I loaded 3 environment variables from the production config. The deploy script is ready to run."

## Example 7: Simulating a transaction before signing

**User:** "Send 0.01 ETH to 0xdead...beef on Base, but check it first"

**Agent thinking:** I should simulate the transaction first to verify it will succeed and check gas costs.

```
→ simulate_transaction(to: "0x000000000000000000000000000000000000dEaD", value: "0.01", chain: "base")
Simulation SUCCESS
Gas used: 21000
Balance changes:
  0xYourAddress: -0.01 ETH
  0x000...dEaD: +0.01 ETH
Tenderly: https://dashboard.tenderly.co/...
```

**Agent:** "The simulation succeeded — it will transfer 0.01 ETH to the burn address using 21,000 gas. Shall I submit it?"

**User:** "Yes, go ahead"

```
→ submit_transaction(to: "0x000000000000000000000000000000000000dEaD", value: "0.01", chain: "base", simulate_first: true)
Transaction BROADCAST
ID: tx_abc123
Tx hash: 0x1234...
Simulation: sim_xyz (success)
```

**Agent:** "Done — the transaction was simulated, signed, and broadcast on Base. Transaction hash: `0x1234...`"

## Example 8: Agent discovers it lacks permission

**User:** "Read the SSH key at `keys/prod-server`"

```
→ get_secret(path: "keys/prod-server")
Error 403: Insufficient permissions
```

**Agent:** "I don't have access to read `keys/prod-server`. You'll need to grant my agent read access to that path. You can do this from the 1claw dashboard under Vaults → Policies, or ask me to describe what policy is needed."

### README.md

# 1Claw Skill for ClawHub

An [OpenClaw](https://docs.openclaw.ai) skill that gives AI agents secure, HSM-backed secret management via [1Claw](https://1claw.xyz).

## What it does

Teaches agents to store, retrieve, rotate, and share secrets using the 1Claw vault. Secrets are encrypted with hardware security modules and fetched just-in-time — they never persist in conversation context.

## Files

| File          | Purpose                                                     |
| ------------- | ----------------------------------------------------------- |
| `SKILL.md`    | Primary skill description, setup, tools, and best practices |
| `EXAMPLES.md` | Example agent conversations demonstrating each tool         |
| `CONFIG.md`   | Environment variables, credential setup, and secret types   |

## Install via ClawHub CLI

```bash
clawhub install 1claw
```

## Testing / validation

To confirm the skill is valid for OpenClaw bots and ClawHub (required files, frontmatter, tool names):

```bash
./scripts/validate.sh
```

Run from the `skill` directory or from the repo root.

## Links

- [1Claw Dashboard](https://1claw.xyz)
- [Documentation](https://docs.1claw.xyz)
- [SDK](https://github.com/1clawAI/1claw-sdk)
- [MCP Server](https://www.npmjs.com/package/@1claw/mcp)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kmjones1979",
  "slug": "1claw",
  "displayName": "1claw",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1772041533847,
    "commit": "https://github.com/openclaw/skills/commit/a935b03173dc8b59b95f917e2886f3b292876749"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771950096650,
      "commit": "https://github.com/openclaw/skills/commit/69d536becf9537068699432f09a205e6d3fcbcbd"
    },
    {
      "version": "1.0.5",
      "publishedAt": 1771881038765,
      "commit": "https://github.com/openclaw/skills/commit/15a9565bd5bd68d188bf2d55bb8904aed6788e06"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1771631972547,
      "commit": "https://github.com/openclaw/skills/commit/bd7a7d2a7f4fad4d9b643e0f5fc74c0f90ddd315"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771537660447,
      "commit": "https://github.com/openclaw/skills/commit/9d4f6d5ba14d25a3806440e08179fa680bfd13c2"
    }
  ]
}
```

