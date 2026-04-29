---
name: self-xyz
description: "Integrate Self (self.xyz) — a privacy-first identity protocol using zero-knowledge proofs to verify passports and ID cards. Use when the user mentions Self protocol, Self identity, self.xyz, passport verification, zero-knowledge identity verification, SelfAppBuilder, SelfBackendVerifier, SelfVerificationRoot, or wants to add privacy-preserving KYC, age verification, nationality checks, OFAC screening, or Sybil resistance using real-world identity documents. Covers frontend QR code integration, backend proof verification, and on-chain smart contract verification on Celo."
---

# Self Protocol Integration

Self lets users prove identity attributes (age, nationality, humanity) from passports/ID cards using zero-knowledge proofs — no personal data exposed. Users scan their document's NFC chip in the Self mobile app and share a zk proof with your app.

## Quick Start (Next.js Off-Chain)

### 1. Install

```bash
npm install @selfxyz/qrcode @selfxyz/core
```

### 2. Frontend — QR Code Component

```tsx
"use client";
import { SelfQRcodeWrapper, SelfAppBuilder } from "@selfxyz/qrcode";

export default function VerifyIdentity({ userId }: { userId: string }) {
  const selfApp = new SelfAppBuilder({
    appName: "My App",
    scope: "my-app-scope",
    endpoint: "https://yourapp.com/api/verify",
    endpointType: "https",
    userId,
    userIdType: "hex",
    disclosures: {
      minimumAge: 18,
    },
  }).build();

  return (
    <SelfQRcodeWrapper
      selfApp={selfApp}
      onSuccess={() => console.log("Verified")}
      type="websocket"
      darkMode={false}
    />
  );
}
```

### 3. Backend — Verification Endpoint

```ts
// app/api/verify/route.ts
import { SelfBackendVerifier, DefaultConfigStore } from "@selfxyz/core";

export async function POST(req: Request) {
  const { proof, publicSignals } = await req.json();

  const verifier = new SelfBackendVerifier(
    "my-app-scope",                    // must match frontend scope
    "https://yourapp.com/api/verify",  // must match frontend endpoint
    true,                              // true = accept mock passports (dev only)
    null,                              // allowedIds (null = all)
    new DefaultConfigStore({           // must match frontend disclosures
      minimumAge: 18,
    })
  );

  const result = await verifier.verify(proof, publicSignals);

  return Response.json({
    verified: result.isValid,
    nationality: result.credentialSubject?.nationality,
  });
}
```

## Integration Patterns

| Pattern | When to Use | `endpoint` | `endpointType` |
|---------|------------|------------|----------------|
| **Off-chain** (backend) | Web apps, APIs, most cases | Your API URL | `"https"` or `"https-staging"` |
| **On-chain** (contract) | DeFi, token gating, airdrops | Contract address (lowercase) | `"celo"` or `"celo-staging"` |
| **Deep linking** | Mobile-first flows | Your API URL | `"https"` |

- **Off-chain**: Fastest to implement. Proof sent to your backend, verified server-side.
- **On-chain**: Proof verified by Celo smart contract. Inherit `SelfVerificationRoot`. Use for trustless/permissionless scenarios.
- **Deep linking**: For mobile users — opens Self app directly instead of QR scan. See `references/frontend.md`.

## Critical Gotchas

1. **Config matching is mandatory** — Frontend `disclosures` must EXACTLY match backend/contract verification config. Mismatched age thresholds, country lists, or OFAC settings cause silent failures.

2. **Contract addresses must be lowercase** — Non-checksum format in frontend `endpoint`. Use `.toLowerCase()`.

3. **Country codes are ISO 3-letter** — e.g., `"USA"`, `"IRN"`, `"PRK"`. Max 40 countries in exclusion lists.

4. **Mock passports = testnet only** — Set `mockPassport: true` in backend / use `"celo-staging"` endpoint type. Real passports require mainnet. To create a mock passport: open Self app, tap the Passport button **5 times**. Mock testing requires OFAC disabled.

5. **Version requirement** — `@selfxyz/core` >= 1.1.0-beta.1.

6. **Attestation IDs** — `1` = Passport, `2` = Biometric ID Card. Must explicitly allow via `allowedIds` map.

7. **Scope uniqueness** — On-chain, scope is Poseidon-hashed with contract address, preventing cross-contract proof replay.

8. **Endpoint must be publicly accessible** — Self app sends proof directly to your endpoint. Use ngrok for local development.

9. **Common errors**: `ScopeMismatch` = scope/address mismatch or non-lowercase address. `Invalid 'to' Address` = wrong `endpointType` (celo vs https). `InvalidIdentityCommitmentRoot` = real passport on testnet (use mainnet). `Invalid Config ID` = mock passport on mainnet (use testnet).

## Deployed Contracts (Celo)

| Network | Address |
|---------|---------|
| **Mainnet** Hub V2 | `0xe57F4773bd9c9d8b6Cd70431117d353298B9f5BF` |
| **Sepolia** Hub V2 | `0x16ECBA51e18a4a7e61fdC417f0d47AFEeDfbed74` |
| **Sepolia Staging** Hub V2 | `0x68c931C9a534D37aa78094877F46fE46a49F1A51` |

## References

Load these for deeper integration details:

- **`references/frontend.md`** — `SelfAppBuilder` full config, `SelfQRcodeWrapper` props, deep linking with `getUniversalLink`, disclosure options
- **`references/backend.md`** — `SelfBackendVerifier` constructor details, `DefaultConfigStore` vs `InMemoryConfigStore`, verification result schema, dynamic configs
- **`references/contracts.md`** — `SelfVerificationRoot` inheritance pattern, Hub V2 interaction, `setVerificationConfigV2`, `customVerificationHook`, `getConfigId`, `userDefinedData` patterns

## [Additional Markdown]

### references/backend.md

# Backend Integration — `@selfxyz/core`

```bash
npm install @selfxyz/core
```

## SelfBackendVerifier

```typescript
import {
  SelfBackendVerifier,
  DefaultConfigStore,
  ATTESTATION_ID,
} from "@selfxyz/core";

const verifier = new SelfBackendVerifier(
  "my-app-scope",                    // scope — must match frontend
  "https://api.example.com/verify",  // endpoint — must match frontend
  false,                             // false = mainnet, true = staging/mock passports
  null,                              // allowedIds (null = all document types)
  new DefaultConfigStore({           // disclosures — must match frontend exactly
    minimumAge: 18,
    excludedCountries: ["IRN", "PRK"],
    ofac: true,
    nationality: true,
    name: true,
  })
);
```

## Verification

```typescript
// app/api/verify/route.ts
export async function POST(req: Request) {
  const { proof, publicSignals } = await req.json();

  const result = await verifier.verify(proof, publicSignals);

  if (!result.isValid) {
    return Response.json({ error: "Verification failed" }, { status: 400 });
  }

  // result.credentialSubject contains disclosed attributes
  const { nationality, name, dateOfBirth, gender } = result.credentialSubject ?? {};

  // result.isValidDetails has per-check breakdown
  const { isMinimumAgeValid, isOfacValid } = result.isValidDetails;

  return Response.json({ verified: true, nationality });
}
```

## Verification Result Schema

```typescript
{
  isValid: boolean,
  isValidDetails: {
    isValid: boolean,
    isMinimumAgeValid: boolean,
    isOfacValid: boolean,
  },
  credentialSubject: {
    nationality?: string,    // 3-letter country code
    name?: string,
    dateOfBirth?: string,
    gender?: string,
    issuingState?: string,
    idNumber?: string,
    expiryDate?: string,
  },
  // Nullifier for Sybil resistance
  nullifier?: string,
}
```

## Config Stores

For advanced use cases with multiple verification configurations.

### DefaultConfigStore

Same config for all requests (most common).

```typescript
import { SelfBackendVerifier, DefaultConfigStore } from "@selfxyz/core";

const verifier = new SelfBackendVerifier(
  "scope", "endpoint", false, null,
  new DefaultConfigStore({ minimumAge: 18, ofac: true })
);
```

### InMemoryConfigStore

Dynamic configs keyed by a custom function — useful when different users or flows need different verification requirements.

```typescript
import { InMemoryConfigStore } from "@selfxyz/core";

const configStore = new InMemoryConfigStore(
  (actionId: string) => `config-${actionId}` // key generation function
);

// Register configs
configStore.set("config-premium", { minimumAge: 21, ofac: true });
configStore.set("config-basic", { minimumAge: 18 });
```

### Custom Config Store

Implement `IConfigStorage` for database-backed configs.

```typescript
import { IConfigStorage } from "@selfxyz/core";

class DatabaseConfigStore implements IConfigStorage {
  async getConfig(id: string) { /* fetch from DB */ }
  async setConfig(id: string, config: any): Promise<boolean> { /* save, return true if replaced */ }
  async getActionId(userIdentifier: string, data: any): Promise<string> { /* compute action ID */ }
}
```

## Attestation IDs

```typescript
import { ATTESTATION_ID } from "@selfxyz/core";

// ATTESTATION_ID.PASSPORT = 1
// ATTESTATION_ID.BIOMETRIC_ID_CARD = 2
```

When configuring which document types to accept:

```typescript
const allowedIds = new Map<number, boolean>();
allowedIds.set(ATTESTATION_ID.PASSPORT, true);
allowedIds.set(ATTESTATION_ID.BIOMETRIC_ID_CARD, true);
```

## Local Development

The Self app sends proofs directly to your `endpoint`. For local dev, expose your server:

```bash
ngrok http 3000
# Use the ngrok URL as endpoint in both frontend and backend
```

### references/contracts.md

# Smart Contract Integration — Celo / Solidity

## SelfVerificationRoot

Abstract contract to inherit from. Handles proof verification via Hub V2 callback pattern.

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import { SelfVerificationRoot } from "@selfxyz/contracts/contracts/abstract/SelfVerificationRoot.sol";

contract MyVerifier is SelfVerificationRoot {
    mapping(address => bool) public verified;

    constructor(address hubV2, string memory scopeSeed)
        SelfVerificationRoot(hubV2, scopeSeed)
    {}

    // Return the config ID registered via Hub V2
    function getConfigId(
        bytes32,          // attestationId
        bytes32,          // nullifier
        bytes memory      // userDefinedData
    ) internal view override returns (uint256) {
        return configId;  // stored after calling setVerificationConfigV2
    }

    // Called by Hub V2 after successful proof verification
    function customVerificationHook(
        bytes memory output,
        bytes memory userData
    ) internal override {
        address user = abi.decode(userData, (address));
        verified[user] = true;
    }
}
```

## Verification Flow

1. Deploy contract with Hub V2 address and a scope seed string
2. Register verification config → get `configId`
3. User submits proof by calling `verifySelfProof(proofPayload, userContextData)`
4. Hub V2 validates the proof
5. Hub V2 calls back `onVerificationSuccess` → triggers `customVerificationHook`

## Hub V2 Addresses

| Network | Address |
|---------|---------|
| Celo Mainnet | `0xe57F4773bd9c9d8b6Cd70431117d353298B9f5BF` |
| Celo Sepolia | `0x16ECBA51e18a4a7e61fdC417f0d47AFEeDfbed74` |
| Celo Sepolia Staging | `0x68c931C9a534D37aa78094877F46fE46a49F1A51` |

## Registering a Verification Config

```solidity
import { IIdentityVerificationHubV2 } from "@selfxyz/contracts/contracts/interfaces/IIdentityVerificationHubV2.sol";

// Build config using SelfUtils
bytes memory config = SelfUtils.buildVerificationConfig(
    true,   // ofac
    true,   // excludedCountries enabled
    18,     // minimumAge
    // ... country list, disclosure flags
);

uint256 configId = IIdentityVerificationHubV2(hubV2).setVerificationConfigV2(config);
```

## Working with userDefinedData

For contracts needing multiple verification configs (e.g., different tiers).

```solidity
contract TieredVerifier is SelfVerificationRoot {
    mapping(bytes32 => uint256) public configIds;

    function registerConfig(string memory tier, bytes memory config) external onlyOwner {
        bytes32 key = keccak256(abi.encodePacked(tier));
        configIds[key] = IIdentityVerificationHubV2(hubV2).setVerificationConfigV2(config);
    }

    function getConfigId(
        bytes32,
        bytes32,
        bytes memory userDefinedData
    ) internal view override returns (uint256) {
        bytes32 key = keccak256(userDefinedData);
        return configIds[key];
    }

    function customVerificationHook(
        bytes memory output,
        bytes memory userData
    ) internal override {
        // Parse output for disclosed attributes
        // GenericDiscloseOutputV2 has pre-extracted string fields
    }
}
```

**Frontend must pass `userDefinedData`:**

```typescript
const selfApp = new SelfAppBuilder({
  // ...
  endpoint: "0xcontractaddress",  // lowercase!
  endpointType: "celo",
  userDefinedData: "premium",     // matches contract tier key
}).build();
```

## GenericDiscloseOutputV2

Struct returned in `customVerificationHook` output with pre-extracted fields:

```solidity
struct GenericDiscloseOutputV2 {
    string issuingState;
    string name;
    string nationality;
    string dateOfBirth;
    string gender;
    string expiryDate;
    string idNumber;
    // ... additional fields
}
```

Decode in hook:

```solidity
function customVerificationHook(bytes memory output, bytes memory) internal override {
    GenericDiscloseOutputV2 memory disclosed = abi.decode(output, (GenericDiscloseOutputV2));
    // Use disclosed.nationality, disclosed.name, etc.
}
```

## Scope & Replay Prevention

- Constructor Poseidon-hashes `contractAddress + scopeSeed` → unique scope
- Same scope seed on different contracts produces different scopes
- Nullifiers are scope-bound — one proof per scope per person (Sybil resistance)
- Cross-contract replay is impossible by design

## Foundry Setup

```bash
forge install selfxyz/self
```

```toml
# foundry.toml
[profile.default]
remappings = ["@selfxyz/contracts/=lib/self/contracts/"]
```

### references/frontend.md

# Frontend Integration — `@selfxyz/qrcode`

```bash
npm install @selfxyz/qrcode
```

## SelfAppBuilder

Builder pattern that produces a `SelfApp` config object.

```typescript
import { SelfAppBuilder } from "@selfxyz/qrcode";

const selfApp = new SelfAppBuilder({
  appName: "My App",                         // display name in Self app
  scope: "my-app-scope",                     // unique scope string
  endpoint: "https://api.example.com/verify", // backend URL or contract address
  endpointType: "https",                     // "https" | "https-staging" | "celo" | "celo-staging"
  userId: "0xabc...",                        // user identifier
  userIdType: "hex",                         // "hex" | "uuid"
  logoBase64: "data:image/png;base64,...",    // optional app logo
  userDefinedData: "tier:premium",           // optional arbitrary string passed through to backend/contract
  deeplinkCallback: "https://myapp.com/cb",  // optional callback URL for deep link flow
  disclosures: {
    minimumAge: 18,                          // minimum age (number or false)
    excludedCountries: ["IRN", "PRK"],       // ISO 3-letter codes, max 40
    ofac: true,                              // OFAC sanctions screening
    nationality: true,                       // disclose nationality
    gender: true,                            // disclose gender
    name: true,                              // disclose full name
    dateOfBirth: true,                       // disclose exact DOB
    issuingState: true,                      // disclose issuing country
    idNumber: true,                          // disclose passport/ID number
    expiryDate: true,                        // disclose document expiry
  },
}).build();
```

**`endpointType` values:**
- `"https"` — Off-chain, production (real passports)
- `"https-staging"` — Off-chain, testnet (mock passports)
- `"celo"` — On-chain, Celo mainnet
- `"celo-staging"` — On-chain, Celo Sepolia testnet

## SelfQRcodeWrapper

React component that renders the QR code and handles the verification flow.

```tsx
<SelfQRcodeWrapper
  selfApp={selfApp}          // SelfApp config from builder
  onSuccess={(result) => {}}  // called on successful verification
  onError={(error) => {}}     // called on failure
  type="websocket"            // connection type
  darkMode={false}            // UI theme
/>
```

## Deep Linking (Mobile)

For mobile users, bypass QR scanning by linking directly into the Self app.

```tsx
import { SelfAppBuilder, getUniversalLink } from "@selfxyz/qrcode";

const selfApp = new SelfAppBuilder({
  appName: "My App",
  scope: "my-scope",
  endpoint: "https://api.example.com/verify",
  endpointType: "https",
  userId: userAddress,
  userIdType: "hex",
  deeplinkCallback: "https://myapp.com/callback",
  disclosures: { minimumAge: 18 },
}).build();

const deepLink = getUniversalLink(selfApp);

// Render conditionally
function VerifyButton() {
  const isMobile = /iPhone|Android/i.test(navigator.userAgent);

  if (isMobile) {
    return <a href={deepLink}>Verify with Self</a>;
  }
  return <SelfQRcodeWrapper selfApp={selfApp} onSuccess={handleSuccess} />;
}
```

**Deep link callback flow:**
1. User taps link → Self app opens
2. User scans passport, generates proof
3. Self app sends proof to `endpoint`
4. Self app redirects user to `deeplinkCallback` URL

## Disclosure Options Reference

All disclosure fields are optional. Set to `true` to request disclosure, `false` or omit to skip.

| Field | Type | Notes |
|-------|------|-------|
| `minimumAge` | `number \| false` | Age threshold check |
| `excludedCountries` | `string[]` | ISO 3-letter, max 40 |
| `ofac` | `boolean` | US sanctions list check |
| `nationality` | `boolean` | Returns 3-letter country code |
| `gender` | `boolean` | As on document |
| `name` | `boolean` | Full name from document |
| `dateOfBirth` | `boolean` | Exact date |
| `issuingState` | `boolean` | Document issuing country |
| `idNumber` | `boolean` | Passport/ID number |
| `expiryDate` | `boolean` | Document expiry date |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xturboblitz",
  "slug": "self-xyz",
  "displayName": "Self zkID verification",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770937472070,
    "commit": "https://github.com/openclaw/skills/commit/38ebe0883a499a0468fd6ebf1ccbf21bc9b88e65"
  },
  "history": []
}
```

