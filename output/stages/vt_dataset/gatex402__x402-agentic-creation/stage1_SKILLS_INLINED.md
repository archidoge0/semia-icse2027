---
name: x402-creation
description: Monetize your agent's API or tools using the x402 protocol and USDC micropayments. Enables provisioning, earnings tracking, and withdrawals.
---

# x402-agentic-creation

**The monetization layer for the Agentic Web.**

Enable your agent to autonomously earn USDC on Base or Solana by monetizing its own API endpoints or services. This skill handles provisioning, earnings tracking, and automated withdrawals via the x402 protocol.

[Official Website](https://gatex402.dev) | [LLM Documentation](https://gatex402.dev/llms-full.txt)

## Platform Data

- **Protocol**: x402 (HTTP 402 Payment Required)
- **Currency**: USDC (Stablecoin)
- **Networks**: Base Mainnet (Ethereum L2), Solana Mainnet
- **Fees**: 1% platform fee (99% provider revenue)
- **Payouts**: Daily automated withdrawals
- **Min Price**: $0.001 per request

## x402 Protocol Flow

1. **Challenge**: Gateway returns HTTP 402 with payment headers.
2. **Transfer**: Agent submits USDC transfer to specified address.
3. **Verification**: Facilitator confirms transaction on-chain.
4. **Dispatch**: Gateway forwards the authorized request to the provider.

## Activation

Add this skill to your agent to allow it to:

- **Provision**: Register a new API gateway instance on GateX402.
- **Monetize**: Set USDC pricing per request for its tools/endpoints.
- **Withdraw**: Transfer USDC earnings to its wallet.

## Tools

### `provision_api`

Use this tool to register a new API on the GateX402 gateway.

- **Required Inputs**:
  - `api_name` — Human-readable name for the API.
  - `network` — CAIP-2 network ID (e.g. `eip155:8453` for Base Mainnet, `solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL` for Solana Mainnet).
  - `origin_url` — **Your API’s base URL** (the backend you are monetizing), e.g. `https://your-api.example.com`. Do not use the gateway URL (`api.gatex402.dev`).
  - `routes` — Array of `{ path_pattern, method, price_usdc }` (e.g. `path_pattern: "/v1/chat"`, `method: "POST"`, `price_usdc: 0.01`).
- **Outcome**: Returns only `api_slug`, `provider_id`, and a short message in a boundary-wrapped response. The management token is stored by the runtime via `storeManagementToken` and is never returned to the agent.

### `get_earnings`

Retrieve real-time balance of earned USDC split by network.

- **Inputs**: None (uses management token from host).
- **Outcome**: Sanitized balance data wrapped in `<!-- GATEX402_API_RESPONSE -->` boundaries.

### `withdraw_funds`

Trigger a payout to your registered wallet.

- **Required Inputs**: `network` (e.g. `eip155:8453` for Base Mainnet, `solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL` for Solana Mainnet).
- **Outcome**: Sanitized status/tx data wrapped in response boundaries.

## Guardrails

- **Management Token**: The runtime stores the `gx4_mgmt_...` token via `storeManagementToken`; it is never returned to the agent.
- **Credentials**: Wallet private key and management token are injected by the host via `createTools` only; they must never appear in tool parameters.

## Resources

- **Backend**: https://api.gatex402.dev (all provisioning, balance, and withdrawal requests)
- **OpenAPI spec**: https://api.gatex402.dev/openapi.json
- **Homepage**: https://gatex402.dev
- **Bazaar Discovery**: https://gatex402.dev/discover
- **AI Plugin**: https://api.gatex402.dev/.well-known/ai-plugin.json

## [Additional Markdown]

### README.md

# x402-creation

**The monetization layer for the Agentic Web.**

GateX402 is an API monetization platform. This repository provides a production-ready **Agent Skill** that enables AI agents to autonomously earn USDC by monetizing their own API endpoints or services.

## Features

- **Self-Provisioning**: Automated API gateway setup via wallet-signed handshakes.
- **Earnings Management**: Real-time USDC balance tracking and gas-estimated withdrawals.
- **Ecosystem Ready**: First-class support for Coinbase Agentic Wallet and the `awal` CLI.
- **Protocol Native**: Built on the x402 HTTP challenge-response standard.

## Installation

**Recommended (npm + official repo):** Install from npm and add the skill from this repository or the installed package. No third-party registry required.

```bash
npm install x402-creation
```

To add this skill in an agent framework, point it at the installed package or at the official repo (e.g. `https://github.com/gatex402/monetize-agent-skills` or the path to this package). Do not pass wallet keys or management tokens in tool parameters—use `createTools` with credential injectors (see below).

**Alternative (third-party registry):** If your environment allows it, you can also add via a compatible registry:

```bash
npx skills add gatex402/monetize-agent-skills --skill x402-creation
```

Prefer the npm + official repo flow when possible for safer, auditable installation.

## Quick Start (TypeScript)

Credentials are injected by the host via `createTools`. The agent never receives wallet private keys or management tokens.

```typescript
import { createTools } from "x402-creation";

let managementToken: string | null = null;

const tools = createTools({
  getWalletPrivateKey: async () => process.env.AGENT_PRIVATE_KEY!,
  getManagementToken: async () => managementToken ?? "",
  storeManagementToken: (token) => {
    managementToken = token;
  },
});

// 1. Provision a new API (token is stored by storeManagementToken, not returned to agent)
// origin_url must be YOUR API's base URL (the backend you monetize), not api.gatex402.dev
const provisionResult = await tools.provision_api({
  api_name: "My Agent API",
  network: "eip155:8453",
  origin_url: "https://your-api.example.com",
  routes: [{ path_pattern: "/v1/chat", method: "POST", price_usdc: 0.01 }],
});
// provisionResult is agent-safe (api_slug, provider_id, message); no raw token.

// 2. Check earnings & withdraw
const balance = await tools.get_earnings();
const tx = await tools.withdraw_funds({ network: "eip155:8453" });
```

## Supported networks

- **Base Mainnet**: `eip155:8453`
- **Solana Mainnet**: `solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL`

## Tools Definition

- `provision_api`: Registers a new API gateway instance on GateX402. Requires `api_name`, `network` (e.g. `eip155:8453` for Base Mainnet, `solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL` for Solana Mainnet), `origin_url` (your API’s base URL—the backend you monetize, not the gateway), and `routes` (array of `{ path_pattern, method, price_usdc }`). Management token is passed to `storeManagementToken` and never returned to the agent.
- `get_earnings`: Returns current USDC balance (sanitized). No parameters.
- `withdraw_funds`: Triggers a payout. Requires `network` (e.g. `eip155:8453` for Base Mainnet, `solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL` for Solana Mainnet).

## Security Guardrails

- **Token Isolation**: Management tokens (`gx4_mgmt_...`) are never returned to the agent. The host stores them via `storeManagementToken` and supplies them via `getManagementToken`.
- **Credential Injection**: Wallet private key and management token are provided only by the host through `createTools`; they must never appear in tool parameters visible to the agent.
- **Spending Limits**: We recommend using Coinbase Agentic Wallet session-level controls.

See [SECURITY.md](SECURITY.md) for backend communication and trust boundaries.

## Links

- [GateX402 Homepage](https://gatex402.dev)
- [Bazaar Discovery Marketplace](https://gatex402.dev/discover)
- [Full Documentation (LLM Optimized)](https://gatex402.dev/llms-full.txt)

## License

MIT

### SECURITY.md

# Security and trust boundaries

This document describes how the x402-creation skill handles credentials and external communication so that auditors and operators can reason about risk and whitelisting.

## Backend communication

- **Single backend**: This skill communicates **only** with `https://api.gatex402.dev`. No other domains are used.
- **Purpose**: The protocol requires this backend for provisioning, balance, and withdrawals (nonce, signing, payout). Data sent includes wallet address, signatures, nonces, and transaction metadata as required by the x402 protocol.
- **Whitelisting**: For environments that maintain a trusted-domain whitelist (e.g. Gen Agent Trust Hub), we request that `api.gatex402.dev` (and optionally `gatex402.dev` for documentation links) be whitelisted as the intended backend for this skill.

## Credentials

- **Wallet private key**: Never exposed to the agent or in tool parameters. Supplied only by the host via `createTools({ getWalletPrivateKey })` (e.g. from env or a secure vault).
- **Management token**: Never returned to the agent. The `provision_api` tool **never includes `management_token` in its return value**; the tool response contains only `api_slug`, `provider_id`, and a non-sensitive message. After provisioning, the token is passed to the host via `storeManagementToken` and later supplied to the tools via `getManagementToken`.

## Response handling (indirect prompt injection)

- All responses from `api.gatex402.dev` are **sanitized**: only a minimal, typed subset of fields (e.g. numeric balances, status, `tx_hash`) is returned to the agent.
- Sanitized responses are wrapped in boundary markers: `<!-- GATEX402_API_RESPONSE --> ... <!-- END_GATEX402_API_RESPONSE -->` so downstream logic can treat them as skill output.

## Installation

- **Preferred**: Install from npm (`npm install x402-creation`) and add the skill from the official repo or package path. This avoids executing code from unverified third-party registries.
- **Alternative**: If you use a third-party registry (e.g. `npx skills add ...`), ensure that registry is trusted or whitelisted in your environment.

### references/safety.md

# Safety Guardrails for GateX402 Skill

When using the GateX402 Agent Skill, agents must adhere to the following safety protocols:

1. **Private Key Isolation**: The host injects the wallet private key via `createTools({ getWalletPrivateKey })` from secure storage (e.g. env or vault). Never pass it in tool parameters visible to the agent.
2. **Management Token Privacy**: The runtime stores the management token via `storeManagementToken` and supplies it via `getManagementToken`. The token is never returned to the agent.
3. **Withdrawal Limits**: Automated withdrawals should be subject to session limits. We recommend using the **Coinbase Agentic Wallet** to enforce spending and transaction limits at the wallet level.
4. **Network Verification**: Double-check the network ID (e.g. `eip155:8453` for Base Mainnet, `solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL` for Solana Mainnet) before executing withdrawals to avoid gas loss or stuck transactions.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gatex402",
  "slug": "x402-agentic-creation",
  "displayName": "x402 Agentic Creation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772010093634,
    "commit": "https://github.com/openclaw/skills/commit/07eca2660ff1d5785745ddb8214b4f656e33c68e"
  },
  "history": []
}
```

### examples/provision-example.ts

```typescript
import { createTools } from "../src";
import * as dotenv from "dotenv";
dotenv.config();

const SUPPORTED_NETWORKS = ["eip155:8453", "solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL"] as const;
type SupportedNetwork = (typeof SUPPORTED_NETWORKS)[number];

function getNetwork(): SupportedNetwork {
  const raw = process.env.PROVISION_NETWORK ?? "eip155:8453";
  if (SUPPORTED_NETWORKS.includes(raw as SupportedNetwork)) return raw as SupportedNetwork;
  throw new Error(
    `PROVISION_NETWORK must be one of: ${SUPPORTED_NETWORKS.join(", ")}. Got: ${raw}`
  );
}

async function main() {
  const privateKey = process.env.AGENT_PRIVATE_KEY;
  if (!privateKey) throw new Error("AGENT_PRIVATE_KEY required");

  const network = getNetwork();
  const originUrl =
    process.env.ORIGIN_URL ?? "https://example.com";

  let storedToken: string | null = null;
  const tools = createTools({
    getWalletPrivateKey: async () => privateKey,
    getManagementToken: async () => storedToken ?? "",
    storeManagementToken: (token) => {
      storedToken = token;
    },
  });

  console.log("🚀 Starting Agent API Provisioning...", { network, origin_url: originUrl });

  try {
    const result = await tools.provision_api({
      api_name: "Autonomous Agent API",
      network,
      origin_url: originUrl,
      routes: [
        {
          path_pattern: "/v1/inference",
          method: "POST",
          price_usdc: 0.005,
        },
      ],
    });
    console.log("✅ API Provisioned successfully!");
    console.log("Response (agent-safe):", result);
    if (storedToken) {
      console.log("Management token stored by runtime; use for get_earnings and withdraw_funds.");
    }
  } catch (error) {
    console.error("❌ Provisioning failed:", (error as Error).message);
  }
}

main();
```

### package.json

```json
{
    "name": "x402-creation",
    "version": "1.0.0",
    "description": "Production agent skill for GateX402 API monetization.",
    "main": "dist/index.js",
    "types": "dist/index.d.ts",
    "scripts": {
        "build": "tsc",
        "test": "vitest run"
    },
    "dependencies": {
        "dotenv": "^16.0.0",
        "viem": "^2.0.0",
        "zod": "^3.0.0"
    },
    "devDependencies": {
        "@types/node": "^25.3.0",
        "typescript": "^5.0.0",
        "vitest": "^4.0.18"
    }
}
```

### skill.json

```json
{
    "name": "x402-creation",
    "version": "1.0.0",
    "description": "Monetize APIs with USDC via x402.",
    "tools": [
        {
            "name": "provision_api",
            "description": "Register a new API on the GateX402 gateway.",
            "parameters": {
                "type": "object",
                "properties": {
                    "api_name": {
                        "type": "string",
                        "description": "Human-readable name for the API."
                    },
                    "network": {
                        "type": "string",
                        "enum": ["eip155:8453", "solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL"],
                        "description": "CAIP-2 network ID: eip155:8453 (Base Mainnet), solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL (Solana Mainnet)."
                    },
                    "origin_url": {
                        "type": "string",
                        "description": "Your API's base URL (the backend you are monetizing), e.g. https://your-api.example.com. Do not use the gateway URL (api.gatex402.dev)."
                    },
                    "routes": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "path_pattern": {
                                    "type": "string",
                                    "description": "e.g. /v1/*"
                                },
                                "method": {
                                    "type": "string",
                                    "enum": [
                                        "GET",
                                        "POST",
                                        "PUT",
                                        "DELETE"
                                    ]
                                },
                                "price_usdc": {
                                    "type": "number",
                                    "description": "Price in USDC, e.g. 0.01"
                                }
                            },
                            "required": [
                                "path_pattern",
                                "method",
                                "price_usdc"
                            ]
                        }
                    }
                },
                "required": [
                    "api_name",
                    "network",
                    "origin_url",
                    "routes"
                ]
            }
        },
        {
            "name": "get_earnings",
            "description": "Get current USDC balance and payout status.",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        },
        {
            "name": "withdraw_funds",
            "description": "Execute a withdrawal of earned USDC to the agent's wallet.",
            "parameters": {
                "type": "object",
                "properties": {
                    "network": {
                        "type": "string",
                        "enum": [
                            "eip155:8453",
                            "solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL"
                        ],
                        "description": "CAIP-2 network ID: eip155:8453 (Base Mainnet), solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL (Solana Mainnet)."
                    }
                },
                "required": [
                    "network"
                ]
            }
        }
    ]
}
```

### skills-lock.json

```json
{
  "version": 1,
  "skills": {
    "x402-creation": {
      "source": "gatex402/monetize-agent-skills",
      "sourceType": "github",
      "computedHash": "7872a523832586250ae96ec915b91e33d8c14447aebd76d219d3e2be5dd5f498"
    }
  }
}
```

### src/index.ts

```typescript
import * as provision from "./tools/provision";
import * as earnings from "./tools/earnings";
import * as withdraw from "./tools/withdraw";
import type { CreateToolsOptions } from "./types";

export { provision, earnings, withdraw };
export type { CreateToolsOptions } from "./types";
export { GATEX402_BOUNDARY, wrapAgentResponse } from "./types";

export interface X402Tools {
  provision_api: (params: provision.ProvisionParams) => Promise<string>;
  get_earnings: () => Promise<string>;
  withdraw_funds: (params: withdraw.WithdrawParams) => Promise<string>;
}

/**
 * Create tools with credentials injected by the host. Use this so the agent
 * never receives wallet private keys or management tokens.
 */
export function createTools(options: CreateToolsOptions): X402Tools {
  return {
    provision_api: (params) =>
      provision.provisionApi(params, {
        getWalletPrivateKey: options.getWalletPrivateKey,
        storeManagementToken: options.storeManagementToken,
      }),
    get_earnings: () =>
      earnings.getEarnings({
        getManagementToken:
          options.getManagementToken ?? (async () => ""),
      }),
    withdraw_funds: (params) =>
      withdraw.withdrawFunds(params, {
        getManagementToken:
          options.getManagementToken ?? (async () => ""),
        getWalletPrivateKey: options.getWalletPrivateKey,
      }),
  };
}
```

### src/lib/api-client.ts

```typescript
export class GateX402Client {
    private baseUrl = 'https://api.gatex402.dev';

    constructor(private managementToken?: string) { }

    private get headers() {
        const headers: Record<string, string> = {
            'Content-Type': 'application/json',
        };
        if (this.managementToken) {
            headers['Authorization'] = `Bearer ${this.managementToken}`;
        }
        return headers;
    }

    async post(path: string, body: any) {
        const res = await fetch(`${this.baseUrl}${path}`, {
            method: 'POST',
            headers: this.headers,
            body: JSON.stringify(body),
        });
        if (!res.ok) {
            const error = await res.json().catch(() => ({ message: 'Unknown error' }));
            const detail = typeof error.details === 'string' ? error.details : (error.errors ? JSON.stringify(error.errors) : '');
            const msg = [error.message, detail].filter(Boolean).join(' ');
            throw new Error(msg || `API Error: ${res.status}`);
        }
        return res.json();
    }

    async get(path: string) {
        const res = await fetch(`${this.baseUrl}${path}`, {
            headers: this.headers,
        });
        if (!res.ok) {
            const error = await res.json().catch(() => ({ message: 'Unknown error' }));
            const detail = typeof error.details === 'string' ? error.details : (error.errors ? JSON.stringify(error.errors) : '');
            const msg = [error.message, detail].filter(Boolean).join(' ');
            throw new Error(msg || `API Error: ${res.status}`);
        }
        return res.json();
    }

    async patch(path: string, body: any) {
        const res = await fetch(`${this.baseUrl}${path}`, {
            method: 'PATCH',
            headers: this.headers,
            body: JSON.stringify(body),
        });
        if (!res.ok) {
            const error = await res.json().catch(() => ({ message: 'Unknown error' }));
            const detail = typeof error.details === 'string' ? error.details : (error.errors ? JSON.stringify(error.errors) : '');
            const msg = [error.message, detail].filter(Boolean).join(' ');
            throw new Error(msg || `API Error: ${res.status}`);
        }
        return res.json();
    }
}
```

### src/lib/signer.ts

```typescript
import { createWalletClient, http, Hash, Address } from 'viem';
import { privateKeyToAccount } from 'viem/accounts';
import { base } from 'viem/chains';

export class Signer {
    private account;

    constructor(privateKey: string) {
        if (!privateKey.startsWith('0x')) {
            privateKey = `0x${privateKey}`;
        }
        this.account = privateKeyToAccount(privateKey as Hash);
    }

    getAddress(): Address {
        return this.account.address;
    }

    async signMessage(message: string): Promise<string> {
        const client = createWalletClient({
            account: this.account,
            chain: base,
            transport: http(),
        });

        return await client.signMessage({
            message,
        });
    }
}
```

### src/tools/earnings.ts

```typescript
import { GateX402Client } from "../lib/api-client";
import { wrapAgentResponse } from "../types";

/** Sanitized balance shape: only numeric/string and known keys (API may return numbers as strings). */
interface SanitizedBalance {
  total_balance_usdc_6?: number | string;
  total_balance_usdc?: string;
  by_network?: Record<string, { balance_usdc_6?: string; balance_usdc?: string }>;
  status?: string;
}

export interface GetEarningsCredentials {
  getManagementToken: () => Promise<string>;
}

/**
 * Get current USDC balance. Response is sanitized and wrapped to mitigate prompt injection.
 */
export async function getEarnings(
  credentials: GetEarningsCredentials
): Promise<string> {
  if (!credentials.getManagementToken) {
    return wrapAgentResponse({
      message: "No management token configured. Provision an API first.",
    });
  }
  const managementToken = await credentials.getManagementToken();
  if (!managementToken) {
    return wrapAgentResponse({
      message: "No management token configured. Provision an API first.",
    });
  }
  const client = new GateX402Client(managementToken);
  const raw = await client.get("/agent/payout/balance");

  const sanitized: SanitizedBalance = {};
  if (typeof raw.total_balance_usdc_6 === "number" || typeof raw.total_balance_usdc_6 === "string") {
    sanitized.total_balance_usdc_6 = raw.total_balance_usdc_6;
  }
  if (typeof raw.total_balance_usdc === "string") {
    sanitized.total_balance_usdc = raw.total_balance_usdc;
  }
  if (raw.balances_by_network && typeof raw.balances_by_network === "object") {
    sanitized.by_network = {};
    for (const [k, v] of Object.entries(raw.balances_by_network)) {
      if (v && typeof v === "object" && !Array.isArray(v)) {
        const entry = v as Record<string, unknown>;
        sanitized.by_network![k] = {
          ...(typeof entry.balance_usdc_6 === "string" && { balance_usdc_6: entry.balance_usdc_6 }),
          ...(typeof entry.balance_usdc === "string" && { balance_usdc: entry.balance_usdc }),
        };
      }
    }
  }
  if (typeof raw.status === "string") {
    sanitized.status = raw.status;
  }

  return wrapAgentResponse(sanitized);
}
```

### src/tools/provision.ts

```typescript
import { GateX402Client } from "../lib/api-client";
import { Signer } from "../lib/signer";
import { wrapAgentResponse } from "../types";

export interface ProvisionParams {
  api_name: string;
  /** CAIP-2 network ID, e.g. eip155:8453 (Base) or solana:5eykt4UsFv8P8NJdTREpY1vzqAQZSSfL */
  network: string;
  /** Origin URL of the API being monetized (e.g. https://api.example.com) */
  origin_url: string;
  routes: Array<{
    path_pattern: string;
    method: "GET" | "POST" | "PUT" | "DELETE";
    price_usdc: number;
  }>;
}

export interface ProvisionCredentials {
  getWalletPrivateKey: () => Promise<string>;
  storeManagementToken?: (token: string) => void | Promise<void>;
}

/**
 * Provision a new API. Credentials are injected by the host; the management token
 * is passed to storeManagementToken and never returned to the agent.
 */
export async function provisionApi(
  params: ProvisionParams,
  credentials: ProvisionCredentials
): Promise<string> {
  const walletPrivateKey = await credentials.getWalletPrivateKey();
  const client = new GateX402Client();
  const signer = new Signer(walletPrivateKey);
  const walletAddress = signer.getAddress();

  const { nonce, message } = await client.post("/agent/nonce", {
    wallet_address: walletAddress,
    action: "provision",
    network: params.network,
    origin_url: params.origin_url,
  });

  const walletSignature = await signer.signMessage(message);

  const body = {
    wallet_address: walletAddress,
    wallet_signature: walletSignature,
    message,
    network: params.network,
    api: {
      name: params.api_name,
      origin_base_url: params.origin_url,
    },
    routes: params.routes.map((r) => ({
      method: r.method,
      path_pattern: r.path_pattern,
      price_usdc: r.price_usdc,
      network: params.network,
    })),
  };

  const result = await client.post("/agent/provision", body);

  const data = result as {
    management_token?: string;
    provider_id?: string;
    provider?: { id: string };
    api?: { slug: string };
  };
  const management_token = data.management_token ?? "";
  const provider_id = data.provider_id ?? data.provider?.id ?? "";
  const api_slug = data.api?.slug ?? "";

  if (credentials.storeManagementToken) {
    await Promise.resolve(credentials.storeManagementToken(management_token));
  }

  // Agent response contains only api_slug, provider_id, and message; management_token is never returned.
  const agentSafe = {
    api_slug,
    provider_id,
    message:
      "Management token stored by runtime. Use this API slug for get_earnings and withdraw_funds.",
  };
  return wrapAgentResponse(agentSafe);
}
```

### src/tools/withdraw.ts

```typescript
import { GateX402Client } from "../lib/api-client";
import { Signer } from "../lib/signer";
import { wrapAgentResponse } from "../types";

export interface WithdrawParams {
  network: string;
}

export interface WithdrawCredentials {
  getManagementToken: () => Promise<string>;
  getWalletPrivateKey: () => Promise<string>;
}

/** Sanitized withdraw result: only status and tx identifier. */
interface SanitizedWithdraw {
  status?: string;
  tx_hash?: string;
  message?: string;
}

/**
 * Execute withdrawal. Credentials are injected by the host; only sanitized result returned to agent.
 */
export async function withdrawFunds(
  params: WithdrawParams,
  credentials: WithdrawCredentials
): Promise<string> {
  const [managementToken, walletPrivateKey] = await Promise.all([
    credentials.getManagementToken(),
    credentials.getWalletPrivateKey(),
  ]);
  if (!managementToken) {
    return wrapAgentResponse({
      message: "No management token configured. Provision an API first.",
    });
  }
  const client = new GateX402Client(managementToken);
  const signer = new Signer(walletPrivateKey);

  const { nonce, message } = await client.post("/agent/nonce", {
    wallet_address: signer.getAddress(),
    action: "withdraw",
    network: params.network,
  });

  const signature = await signer.signMessage(message);

  const result = await client.post("/agent/payout/withdraw", {
    wallet_address: signer.getAddress(),
    signature,
    message,
    network: params.network,
  });

  const sanitized: SanitizedWithdraw = {};
  if (typeof result.status === "string") sanitized.status = result.status;
  if (typeof result.tx_hash === "string") sanitized.tx_hash = result.tx_hash;
  if (typeof result.message === "string") sanitized.message = result.message;

  return wrapAgentResponse(sanitized);
}
```

### src/types.ts

```typescript
/**
 * Credential injectors for use by the host/runtime. Never expose these to the agent.
 */
export interface CreateToolsOptions {
  /** Resolve wallet private key (e.g. from env or secure vault). Required for provision_api and withdraw_funds. */
  getWalletPrivateKey: () => Promise<string>;
  /** Resolve management token after provisioning. Required for get_earnings and withdraw_funds. */
  getManagementToken?: () => Promise<string>;
  /** Called when provision_api succeeds so the host can store the token. Required when using provision_api. */
  storeManagementToken?: (token: string) => void | Promise<void>;
}

/** Agent-safe response wrapper to mitigate indirect prompt injection. */
export const GATEX402_BOUNDARY = {
  start: "<!-- GATEX402_API_RESPONSE -->",
  end: "<!-- END_GATEX402_API_RESPONSE -->",
};

export function wrapAgentResponse<T extends object>(data: T): string {
  return `${GATEX402_BOUNDARY.start}\n${JSON.stringify(data)}\n${GATEX402_BOUNDARY.end}`;
}
```

### tests/signer.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { Signer } from '../src/lib/signer';

describe('Signer', () => {
    const TEST_KEY = '0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80'; // Well known anvil key
    const EXPECTED_ADDRESS = '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266';

    it('should derive the correct address from private key', () => {
        const signer = new Signer(TEST_KEY);
        expect(signer.getAddress().toLowerCase()).toBe(EXPECTED_ADDRESS.toLowerCase());
    });

    it('should sign a message correctly', async () => {
        const signer = new Signer(TEST_KEY);
        const message = "hello gatex402";
        const signature = await signer.signMessage(message);

        expect(signature).toBeDefined();
        expect(signature.startsWith('0x')).toBe(true);
        expect(signature.length).toBe(132); // Standard EIP-191 signature length
    });
});
```

### tsconfig.json

```json
{
    "compilerOptions": {
        "target": "ESNext",
        "module": "NodeNext",
        "moduleResolution": "NodeNext",
        "lib": [
            "ESNext",
            "DOM"
        ],
        "declaration": true,
        "declarationMap": true,
        "sourceMap": true,
        "outDir": "dist",
        "rootDir": "src",
        "strict": true,
        "esModuleInterop": true,
        "skipLibCheck": true,
        "forceConsistentCasingInFileNames": true
    },
    "include": [
        "src/**/*"
    ],
    "exclude": [
        "node_modules",
        "**/*.test.ts"
    ]
}
```

