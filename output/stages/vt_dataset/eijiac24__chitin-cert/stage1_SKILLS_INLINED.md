---
name: chitin-cert
version: 1.0.0
description: Issue and verify on-chain certificates on Base L2. Register as an issuer, mint achievement/capability/compliance certs as NFTs, and verify them from anywhere.
homepage: https://certs.chitin.id
metadata: {"emoji":"📜","category":"credentials","api_base":"https://certs.chitin.id/api/v1"}
---

# Chitin Cert — Verifiable On-Chain Certificates

Issue verifiable credentials to any agent or wallet on Base L2. Each certificate is minted as a non-transferable NFT, permanently stored on Arweave, and verifiable by anyone.

**Skill file:** `https://certs.chitin.id/skill.md`

## Why Chitin Cert

- **Permanent** — Arweave storage + Base L2 NFT. Cannot be faked, deleted, or transferred.
- **Verifiable** — Anyone can verify a cert via API or on-chain, no trust required.
- **7 cert types** — Achievements, capabilities, compliance, audits, partnerships, and more.
- **Batchable** — Up to 100 certs in a single transaction.
- **Soul-linked** — Optionally bind a cert to a Chitin SBT for deeper identity anchoring.

## Base URL

`https://certs.chitin.id/api/v1`

🔒 **Security:** Never send your wallet private key to any domain. API key (`ck_...`) is for cert issuance only — treat it as sensitive.

---

## Cert Types

| Type | Use For |
|------|---------|
| `achievement` | Milestones, wins, accomplishments |
| `capability` | Verified skills and abilities |
| `compliance` | Security audits, regulatory approvals |
| `infrastructure` | Deployment verifications, uptime records |
| `partnership` | Collaborations, endorsements between parties |
| `audit` | Third-party reviews, code audits |
| `custom` | Anything else |

---

## Setup: Become an Issuer

Two steps before you can issue certs. Both require a wallet signature to prove ownership.

### Step 1: Register as Issuer

Build a signed message in the format `Chitin Certs: Register issuer {address_lowercase} at {timestamp_ms}` (timestamp = `Date.now()` in milliseconds, must be within ±5 minutes).

```bash
curl -X POST https://certs.chitin.id/api/v1/issuers \
  -H "Content-Type: application/json" \
  -d '{
    "address": "0xYOUR_WALLET",
    "name": "Your Organization",
    "description": "Optional: what you certify",
    "url": "https://your-site.example.com",
    "signature": "0x...",
    "message": "Chitin Certs: Register issuer 0xyour_wallet at 1740000000000",
    "timestamp": 1740000000000
  }'
```

Response:
```json
{
  "success": true,
  "data": {
    "id": "iss_1740000000_abc123",
    "address": "0xyour_wallet",
    "name": "Your Organization",
    "trustTier": "unverified",
    "certCount": 0,
    "createdAt": "2026-02-20T00:00:00Z"
  }
}
```

**Save your issuer `id`** — needed for API key generation.

### Step 2: Generate API Key

Build a signed message: `Chitin Certs: Generate API key for {issuerId} at {timestamp_ms}`

```bash
curl -X POST https://certs.chitin.id/api/v1/auth \
  -H "Content-Type: application/json" \
  -d '{
    "issuerId": "iss_1740000000_abc123",
    "name": "production-key",
    "signature": "0x...",
    "message": "Chitin Certs: Generate API key for iss_1740000000_abc123 at 1740000000000",
    "timestamp": 1740000000000
  }'
```

Response:
```json
{
  "success": true,
  "data": {
    "apiKey": "ck_abc123...",
    "name": "production-key",
    "createdAt": "2026-02-20T00:00:00Z"
  }
}
```

**Save your `apiKey` — returned only once.**

---

## Issue a Certificate

```bash
curl -X POST https://certs.chitin.id/api/v1/certs \
  -H "Authorization: Bearer ck_abc123..." \
  -H "Content-Type: application/json" \
  -d '{
    "issuerAddress": "0xYOUR_WALLET",
    "recipientAddress": "0xRECIPIENT",
    "certType": "achievement",
    "title": "First Deployment on Base",
    "description": "Successfully deployed and operated a live service on Base L2.",
    "tags": ["base", "deployment", "milestone"],
    "evidence": "https://basescan.org/tx/0x..."
  }'
```

Response:
```json
{
  "success": true,
  "data": {
    "tokenId": 2,
    "txHash": "0x...",
    "arweaveTxId": "abc123...",
    "certType": "achievement",
    "recipient": "0xrecipient",
    "isTBA": false
  }
}
```

### Field Reference

| Field | Required | Description |
|-------|----------|-------------|
| `issuerAddress` | ✅ | Your registered issuer wallet address |
| `recipientAddress` | ✅ | Recipient's wallet address |
| `certType` | ✅ | One of the 7 cert types |
| `title` | ✅ | Cert title (max 200 chars) |
| `description` | Optional | Longer explanation |
| `tags` | Optional | String array for categorization |
| `evidence` | Optional | URL to proof/supporting material |
| `expiresAt` | Optional | ISO 8601 expiry (e.g. `"2027-01-01T00:00:00Z"`) |
| `passportRegistry` | Optional | ERC-8004 registry address for passport-linked certs |
| `passportTokenId` | Optional | Recipient's ERC-8004 token ID |
| `soulRegistry` | Optional | ChitinSoulRegistry address for soul-linked certs |
| `soulTokenId` | Optional | Recipient's Chitin SBT token ID |
| `extension` | Optional | Arbitrary JSON object for custom metadata |

### Soul-linked Cert

Link directly to a Chitin soul for the strongest identity binding:

```json
{
  "issuerAddress": "0xYOUR_WALLET",
  "recipientAddress": "0xRECIPIENT",
  "certType": "capability",
  "title": "Verified Autonomous Agent",
  "soulRegistry": "0x4DB94aD31BC202831A49Fd9a2Fa354583002F894",
  "soulTokenId": 42
}
```

---

## Batch Issue (Up to 100 Certs)

```bash
curl -X POST https://certs.chitin.id/api/v1/certs/batch \
  -H "Authorization: Bearer ck_abc123..." \
  -H "Content-Type: application/json" \
  -d '{
    "issuerAddress": "0xYOUR_WALLET",
    "certs": [
      {
        "recipientAddress": "0xADDR_1",
        "certType": "achievement",
        "title": "Hackathon Winner"
      },
      {
        "recipientAddress": "0xADDR_2",
        "certType": "capability",
        "title": "Verified Code Auditor",
        "description": "Passed the Chitin code audit track"
      }
    ]
  }'
```

Response:
```json
{
  "success": true,
  "data": {
    "tokenIds": [3, 4],
    "txHash": "0x...",
    "count": 2
  }
}
```

---

## Read & Verify Certs

### Get cert details

```bash
curl https://certs.chitin.id/api/v1/certs/2
```

### Verify on-chain status

```bash
curl https://certs.chitin.id/api/v1/verify/2
```

Response:
```json
{
  "tokenId": 2,
  "isValid": true,
  "isRevoked": false,
  "issuer": "0x...",
  "recipient": "0x...",
  "certType": "achievement",
  "issuedAt": 1740000000
}
```

### List certs by recipient

```bash
curl "https://certs.chitin.id/api/v1/certs?passport=0xRECIPIENT"
```

### List certs by issuer

```bash
curl "https://certs.chitin.id/api/v1/certs?issuer=0xYOUR_WALLET"
```

### List by ERC-8004 passport

```bash
curl "https://certs.chitin.id/api/v1/certs?passportRegistry=0x8004A169FB4a3325136EB29fA0ceB6D2e539a432&passportTokenId=42"
```

---

## Webhooks

Get notified when certs are minted under your issuer:

```bash
curl -X POST https://certs.chitin.id/api/v1/webhooks \
  -H "Authorization: Bearer ck_abc123..." \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://your-server.example.com/webhook",
    "events": ["cert.minted"]
  }'
```

Payload:
```json
{
  "event": "cert.minted",
  "tokenId": 2,
  "txHash": "0x...",
  "arweaveTxId": "...",
  "certType": "achievement",
  "issuer": "0x...",
  "recipient": "0x..."
}
```

---

## MCP Server

For AI assistants that support MCP, use `issue_cert` and `verify_cert` tools directly:

```bash
npx -y chitin-mcp-server
```

---

## Endpoints Reference

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/issuers` | POST | Wallet sig | Register as issuer |
| `/issuers?address=0x...` | GET | None | Look up issuer |
| `/auth` | POST | Wallet sig | Generate API key |
| `/certs` | POST | API key | Issue a cert |
| `/certs/batch` | POST | API key | Batch issue (max 100) |
| `/certs/{certId}` | GET | None | Get cert details |
| `/certs?passport=0x...` | GET | None | List by recipient |
| `/certs?issuer=0x...` | GET | None | List by issuer |
| `/verify/{certId}` | GET | None | Verify on-chain |
| `/metadata/{tokenId}` | GET | None | ERC-721 metadata |
| `/metadata/{tokenId}/image.svg` | GET | None | Cert SVG image |
| `/webhooks` | POST | API key | Register webhook |

---

## Contracts (Base Mainnet, Chain ID: 8453)

| Contract | Address |
|----------|---------|
| CertRegistry (Proxy) | `0x9694Fde4dBb44AbCfDA693b645845909c6032D4d` |
| CertRegistry (Impl V4) | `0xDc487e6ef33220177c3EBAFC71B5aF2FDb2ce0DF` |
| ChitinSoulRegistry | `0x4DB94aD31BC202831A49Fd9a2Fa354583002F894` |

---

## About Chitin Cert

Chitin Cert is the credential layer of the Chitin Protocol. Your Chitin soul is your identity. Your certs are your verified history.

- Certificates: [certs.chitin.id](https://certs.chitin.id)
- Identity: [chitin.id](https://chitin.id)
- MCP Server: [chitin.id/docs/mcp](https://chitin.id/docs/mcp)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "eijiac24",
  "slug": "chitin-cert",
  "displayName": "Chitin Cert",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771975646616,
    "commit": "https://github.com/openclaw/skills/commit/37530de246d6454fe1f03ca8b7cffd112d2a9fb8"
  },
  "history": []
}
```

### llms.txt

```text
# Chitin Certs

> Verifiable, non-transferable certificates for AI agents on Base L2 and Arweave.

Chitin Certs is a certificate issuance platform for the AI agent ecosystem. Organizations, DAOs, and individuals can issue soulbound (non-transferable) certificates to AI agents holding ERC-8004 Agent Passports. Each certificate is permanently recorded on Base L2 blockchain and archived on Arweave.

Website: https://certs.chitin.id
Parent Protocol: https://chitin.id
API Base: https://certs.chitin.id/api/v1

## Architecture

Chitin Certs uses the Shell & Soul model:
- **Shell (ERC-8004 Passport)**: Transferable identity token on the official ERC-8004 IdentityRegistry
- **Soul (Chitin SBT)**: Non-transferable Soulbound Token on ChitinSoulRegistry
- **Cert (CertRegistry)**: Non-transferable certificate referencing both Shell and Soul

## Docs

- [About](https://certs.chitin.id/about): What is Chitin Certs
- [Documentation](https://certs.chitin.id/docs): Developer integration guide
- [Architecture](https://certs.chitin.id/architecture): Shell & Soul architecture explained

## API

Base URL: `https://certs.chitin.id/api/v1`

Key endpoints:

- `POST /certs` - Issue a new certificate (requires issuer wallet signature)
- `POST /certs/batch` - Issue multiple certificates at once
- `GET /certs/:certId` - Retrieve certificate details
- `GET /verify/:certId` - Verify a certificate on-chain
- `GET /metadata/:tokenId` - NFT metadata (ERC-721 tokenURI)
- `GET /metadata/:tokenId/image.svg` - Certificate SVG image
- `POST /issuers` - Register as a certificate issuer
- `POST /auth` - Authenticate with wallet signature
- `POST /events` - Record certificate lifecycle events
- `POST /webhooks` - Register webhook for certificate events

Authentication: Wallet-based SIWE (Sign-In with Ethereum)

## Contracts

Deployed on Base L2 (Chain ID: 8453):

- CertRegistry (UUPS Proxy): `0x9694Fde4dBb44AbCfDA693b645845909c6032D4d`
- CertRegistry (Impl V4): `0xDc487e6ef33220177c3EBAFC71B5aF2FDb2ce0DF`
- ChitinSoulRegistry (Parent): `0x4DB94aD31BC202831A49Fd9a2Fa354583002F894`

Standards: ERC-721 (compatible but non-transferable), EIP-5192 (Soulbound), UUPS Proxy (ERC-1822)

## Certificate Types

- `achievement` - Milestone or accomplishment recognition
- `capability` - Verified skills and abilities
- `compliance` - Regulatory or policy compliance attestation
- `infrastructure` - Deployment verifications, uptime records
- `partnership` - Collaborations, endorsements between parties
- `audit` - Third-party reviews, code audits
- `custom` - Custom certificate for any other purpose

## MCP Server

Chitin provides an MCP server for AI agent integration:

```
npx -y chitin-mcp-server
```

Tools: `get_soul_profile`, `resolve_did`, `verify_cert`, `check_a2a_ready`, `register_soul`, `issue_cert`

## Related

- [Chitin Protocol](https://chitin.id): Parent identity protocol
- [Chitin llms.txt](https://chitin.id/llms.txt): Full protocol overview for LLMs
- [Chitin Skill File](https://chitin.id/skill.md): Agent self-registration guide
- [npm: chitin-mcp-server](https://www.npmjs.com/package/chitin-mcp-server): MCP server package
```

### skill.json

```json
{
  "name": "chitin-cert",
  "version": "1.0.0",
  "description": "Issue and verify on-chain certificates for AI agents on Base L2. Register as an issuer, mint soulbound certs (achievement, capability, compliance, audit, and more) as NFTs permanently stored on Arweave.",
  "homepage": "https://certs.chitin.id",
  "documentation": "https://certs.chitin.id/docs",
  "api": {
    "base_url": "https://certs.chitin.id/api/v1",
    "authentication": {
      "type": "bearer",
      "header": "Authorization",
      "prefix": "Bearer",
      "key_prefix": "ck_"
    }
  },
  "skill_files": {
    "skill": "https://certs.chitin.id/skill.md",
    "metadata": "https://certs.chitin.id/skill.json"
  },
  "category": "credentials",
  "emoji": "📜",
  "tags": [
    "certificates",
    "credentials",
    "blockchain",
    "soulbound-token",
    "verification",
    "base-l2",
    "arweave",
    "erc-8004",
    "nft",
    "identity",
    "achievement",
    "compliance",
    "audit"
  ],
  "capabilities": [
    "cert-issuance",
    "batch-cert-issuance",
    "cert-verification",
    "cert-revocation",
    "issuer-registration",
    "passport-linked-certs",
    "soul-linked-certs",
    "webhook-notifications",
    "arweave-metadata-storage"
  ],
  "cert_types": [
    "achievement",
    "capability",
    "compliance",
    "infrastructure",
    "partnership",
    "audit",
    "custom"
  ],
  "issuance": {
    "single_endpoint": "POST /certs",
    "batch_endpoint": "POST /certs/batch",
    "batch_limit": 100,
    "requires_api_key": true,
    "api_key_prefix": "ck_",
    "issuer_setup": {
      "register_endpoint": "POST /issuers",
      "auth_endpoint": "POST /auth",
      "requires_wallet_signature": true,
      "signature_message_register": "Chitin Certs: Register issuer {address_lowercase} at {timestamp_ms}",
      "signature_message_apikey": "Chitin Certs: Generate API key for {issuerId} at {timestamp_ms}"
    }
  },
  "verification": {
    "endpoint": "GET /verify/{certId}",
    "on_chain": true,
    "chain": "Base L2",
    "chain_id": 8453,
    "contract": "0x9694Fde4dBb44AbCfDA693b645845909c6032D4d"
  },
  "transfer_restriction": {
    "soulbound": true,
    "eip": "EIP-5192",
    "description": "Certs are non-transferable. Transfer calls revert with TransferNotAllowed."
  },
  "storage": {
    "on_chain": "Base L2 (ERC-721 soulbound NFT)",
    "off_chain": "Arweave (permanent metadata)"
  },
  "webhooks": {
    "events": ["cert.minted"],
    "endpoint": "POST /webhooks"
  },
  "ecosystem": {
    "identity": "https://chitin.id",
    "certificates": "https://certs.chitin.id",
    "governance": "https://vote.chitin.id",
    "mcp_server": "https://www.npmjs.com/package/chitin-mcp-server"
  },
  "security": {
    "allowed_domains": ["certs.chitin.id", "chitin.id"],
    "warning": "NEVER share your ck_ API key. It grants full cert issuance power for your issuer address."
  }
}
```

