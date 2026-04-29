---
name: yield-agent
displayName: YieldAgent
description: On-chain yield discovery, transaction building, and portfolio management via the Yield.xyz API. Use when the user wants to find yields, stake, lend, deposit into vaults, check balances, claim rewards, exit positions, compare APYs, or manage any on-chain yield across 80+ networks.
version: 0.1.5
author: yield-xyz
homepage: https://yield.xyz
metadata: {"openclaw":{"emoji":"📈","requires":{"bins":["curl","jq"]}}}
tools:
  - name: find-yields
    description: Discover yield opportunities by network and token
    entry: scripts/find-yields.sh
    args:
      - name: network
        description: The blockchain network (e.g., base, ethereum, arbitrum, solana)
        required: true
      - name: token
        description: The token symbol (e.g., USDC, ETH). Optional - omit to see all yields on network.
        required: false
      - name: limit
        description: Items per page (default 20, max 100)
        required: false
      - name: offset
        description: Pagination offset (default 0)
        required: false
  - name: enter-position
    description: Enter a yield position. Fetch the yield first (GET /v1/yields/{yieldId}) to discover required arguments from mechanics.arguments.enter
    entry: scripts/enter-position.sh
    args:
      - name: yieldId
        description: The unique yield identifier (e.g., base-usdc-aave-v3-lending)
        required: true
      - name: address
        description: The user wallet address
        required: true
      - name: arguments_json
        description: JSON string of arguments from the yield's mechanics.arguments.enter schema. Always includes "amount". Other fields (validatorAddress, inputToken, etc.) depend on the yield.
        required: true
  - name: exit-position
    description: Exit a yield position. Fetch the yield first (GET /v1/yields/{yieldId}) to discover required arguments from mechanics.arguments.exit
    entry: scripts/exit-position.sh
    args:
      - name: yieldId
        description: The unique yield identifier to exit from
        required: true
      - name: address
        description: The user wallet address
        required: true
      - name: arguments_json
        description: JSON string of arguments from the yield's mechanics.arguments.exit schema. Always includes "amount". Other fields depend on the yield.
        required: true
  - name: manage-position
    description: Manage a yield position (claim, restake, redelegate, etc.). Discover available actions from pendingActions[] in the balances response.
    entry: scripts/manage-position.sh
    args:
      - name: yieldId
        description: The unique yield identifier
        required: true
      - name: address
        description: The user wallet address
        required: true
      - name: action
        description: The action type from pendingActions[].type in the balances response
        required: true
      - name: passthrough
        description: The passthrough string from pendingActions[].passthrough in the balances response
        required: true
      - name: arguments_json
        description: JSON string of arguments from pendingActions[].arguments schema, if the action requires additional input
        required: false
  - name: check-portfolio
    description: Check yield balances for a specific yield position
    entry: scripts/check-portfolio.sh
    args:
      - name: yieldId
        description: The unique yield identifier to check balances for (e.g., base-usdc-aave-v3-lending)
        required: true
      - name: address
        description: The user wallet address to check balances for
        required: true
  - name: get-yield-info
    description: Fetch full yield metadata including required arguments schema, entry limits, validator requirements, and token details
    entry: scripts/get-yield-info.sh
    args:
      - name: yieldId
        description: The unique yield identifier to inspect (e.g., base-usdc-aave-v3-lending)
        required: true
  - name: list-validators
    description: List available validators for staking yields that require validator selection
    entry: scripts/list-validators.sh
    args:
      - name: yieldId
        description: The unique yield identifier to list validators for
        required: true
      - name: limit
        description: Maximum validators to return (default 20)
        required: false
---

# YieldAgent by Yield.xyz

Access the complete on-chain yield landscape through Yield.xyz's unified API. Discover 2600+ yields across staking, lending, vaults, restaking, and liquidity pools. Build transactions and manage positions across 80+ networks.

## CRITICAL: Never Modify Transactions From The API

> **DO NOT MODIFY `unsignedTransaction` returned by the API UNDER ANY CIRCUMSTANCES.**
>
> Do not change, reformat, or "fix" any part of it — not addresses, amounts, fees, encoding, or any other field, on any chain.
>
> **If the amount is wrong:** Request a NEW action from the API with the correct amount.
> **If gas is insufficient:** Ask the user to add funds, then request a NEW action.
> **If anything looks wrong:** STOP. Always request a new action with corrected arguments. Never attempt to "fix" an existing transaction.
>
> Modifying `unsignedTransaction` WILL RESULT IN PERMANENT LOSS OF FUNDS.

---

## Key Rules

> **The API is self-documenting.** Every yield describes its own requirements through the `YieldDto`. Before taking any action, always fetch the yield and inspect it. The `mechanics` field tells you everything: what arguments are needed (`mechanics.arguments.enter`, `.exit`), entry limits (`mechanics.entryLimits`), and what tokens are accepted (`inputTokens[]`). Never assume — always check the yield first.

1. **Always fetch the yield before calling an action.** Call `GET /v1/yields/{yieldId}` and read `mechanics.arguments.enter` (or `.exit`) to discover the exact fields required. Each yield is different — the schema is the contract. Do not guess or hardcode arguments.

   Each field in the schema (`ArgumentFieldDto`) tells you:
   - `name`: the field name (e.g., `amount`, `validatorAddress`, `inputToken`)
   - `type`: the value type (`string`, `number`, `address`, `enum`, `boolean`)
   - `required`: whether it must be provided
   - `options`: static choices for enum fields (e.g., `["individual", "batched"]`)
   - `optionsRef`: a dynamic API endpoint to fetch choices (e.g., `/api/v1/validators?integrationId=...`) — if present, call it to get the valid options (validators, providers, etc.)
   - `minimum` / `maximum`: value constraints
   - `isArray`: whether the field expects an array

   If a field has `optionsRef`, you must call that endpoint to get the valid values. This is how validators, providers, and other dynamic options are discovered.

2. **For manage actions, always fetch balances first.** Call `POST /v1/yields/{yieldId}/balances` and read `pendingActions[]` on each balance. Each pending action tells you its `type`, `passthrough`, and optional `arguments` schema. Only call manage with values from this response.

3. **Amounts are human-readable.** `"100"` means 100 USDC. `"1"` means 1 ETH. `"0.5"` means 0.5 SOL. Do NOT convert to wei or raw integers — the API handles decimals internally.

4. **Set `inputToken` to what the user wants to deposit** — but only if `inputToken` appears in the yield's `mechanics.arguments.enter` schema. The API handles the full flow (swaps, wrapping, routing) to get the user into the position.

5. **ALWAYS submit the transaction hash after broadcasting — no exceptions.** For every transaction: sign, broadcast, then submit the hash via `PUT /v1/transactions/{txId}/submit-hash` with `{ "hash": "0x..." }`. Balances will not appear until the hash is submitted. This is the most common mistake — do not skip this step.

6. **Execute transactions in exact order.** If an action has multiple transactions, they are ordered by `stepIndex`. Wait for `CONFIRMED` before proceeding to the next. Never skip or reorder.

7. **Consult `{baseDir}/references/openapi.yaml` for types.** All enums, DTOs, and schemas are defined there. Do not hardcode values.

## Quick Start

```bash
# Discover yields on a network
./scripts/find-yields.sh base USDC

# Inspect a yield's schema before entering
./scripts/get-yield-info.sh base-usdc-aave-v3-lending

# Enter a position (amounts are human-readable)
./scripts/enter-position.sh base-usdc-aave-v3-lending 0xYOUR_ADDRESS '{"amount":"100"}'

# Check balances and pending actions
./scripts/check-portfolio.sh base-usdc-aave-v3-lending 0xYOUR_ADDRESS
```

## Scripts

| Script | Purpose |
|--------|---------|
| `find-yields.sh` | Discover yields by network/token |
| `get-yield-info.sh` | Inspect yield schema, limits, token details |
| `list-validators.sh` | List validators for staking yields |
| `enter-position.sh` | Enter a yield position |
| `exit-position.sh` | Exit a yield position |
| `manage-position.sh` | Claim, restake, redelegate, etc. |
| `check-portfolio.sh` | Check balances and pending actions |

## Common Patterns

### Enter a Position
1. Discover yields: `find-yields.sh base USDC`
2. Inspect the yield: `get-yield-info.sh <yieldId>` — read `mechanics.arguments.enter`
3. Enter: `enter-position.sh <yieldId> <address> '{"amount":"100"}'`
4. For each transaction: wallet signs → broadcast → **submit hash** → wait for CONFIRMED

### Manage a Position
1. Check balances: `check-portfolio.sh <yieldId> <address>`
2. Read `pendingActions[]` — each has `{ type, passthrough, arguments? }`
3. Manage: `manage-position.sh <yieldId> <address> <action> <passthrough>`

### Full Lifecycle
1. Discover → 2. Enter → 3. Check balances → 4. Claim rewards → 5. Exit

## Transaction Flow

After any action (enter/exit/manage), the response contains `transactions[]`. For EACH transaction:

1. Pass `unsignedTransaction` to wallet skill for signing and broadcasting
2. **Submit the hash** — `PUT /v1/transactions/{txId}/submit-hash` with `{ "hash": "0x..." }`
3. Poll `GET /v1/transactions/{txId}` until `CONFIRMED` or `FAILED`
4. Proceed to next transaction

Every transaction must follow this flow. Example with 3 transactions:
```
TX1: sign → broadcast → submit-hash → poll until CONFIRMED
TX2: sign → broadcast → submit-hash → poll until CONFIRMED
TX3: sign → broadcast → submit-hash → poll until CONFIRMED
```

`unsignedTransaction` format varies by chain. See `{baseDir}/references/chain-formats.md` for details.

## API Endpoints

All endpoints documented in `{baseDir}/references/openapi.yaml`. Quick reference:

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/v1/yields` | List yields (with filters) |
| GET | `/v1/yields/{yieldId}` | Get yield metadata (schema, limits, tokens) |
| GET | `/v1/yields/{yieldId}/validators` | List validators |
| POST | `/v1/actions/enter` | Enter a position |
| POST | `/v1/actions/exit` | Exit a position |
| POST | `/v1/actions/manage` | Manage a position |
| POST | `/v1/yields/{yieldId}/balances` | Get balances for a yield |
| POST | `/v1/yields/balances` | Aggregate balances across yields/networks |
| PUT | `/v1/transactions/{txId}/submit-hash` | Submit tx hash after broadcasting |
| GET | `/v1/transactions/{txId}` | Get transaction status |
| GET | `/v1/networks` | List all supported networks |
| GET | `/v1/providers` | List all providers |

## References

Detailed reference files — read on demand when you need specifics.

- **API types and schemas:** `{baseDir}/references/openapi.yaml` — source of truth for all DTOs, enums, request/response shapes
- **Chain transaction formats:** `{baseDir}/references/chain-formats.md` — `unsignedTransaction` encoding per chain family (EVM, Cosmos, Solana, Substrate, etc.)
- **Wallet integration:** `{baseDir}/references/wallet-integration.md` — Crossmint, Portal, Turnkey, Privy, signing flow
- **Agent conversation examples:** `{baseDir}/references/examples.md` — 10 conversation patterns with real yield IDs
- **Safety checks:** `{baseDir}/references/safety.md` — pre-execution checks, constraints

## Error Handling

The API returns structured errors with `message`, `error`, and `statusCode`. Read the `message`. Error shapes are in `{baseDir}/references/openapi.yaml`. Respect `retry-after` on 429s.

## Add-on Modules

Modular instructions that extend core functionality. Read when relevant.


- `{baseDir}/references/superskill.md` — 40 advanced capabilities: rate monitoring, cross-chain comparison, portfolio diversification, rotation workflows, reward harvesting, scheduled checks

## Resources

- API Docs: https://docs.yield.xyz
- API Recipes: https://github.com/stakekit/api-recipes
- Get API Key: https://dashboard.yield.xyz

## [Additional Markdown]

### README.md

# YieldAgent by Yield.xyz

[![ClawHub](https://img.shields.io/badge/ClawHub-yield--agent-red)](https://clawhub.ai/apurvmishra/yield-agent)

**The yield layer for the agent era.**

2,988 yield opportunities. 75+ chains. One unified interface. Staking, lending, vaults, restaking, and liquidity pools — all via the Yield.xyz API. Secure, controlled access to on-chain yield for agents.

Non-custodial. Schema-driven. Agent-native.

---

### Core Capabilities

| Capability | Description |
|-----------|-------------|
| **Discover** | Query yields across every protocol and chain |
| **Enter** | Build unsigned transactions to deposit — your wallet signs |
| **Track** | View balances, accrued interest, pending actions |
| **Manage** | Claim rewards, restake, redelegate |
| **Exit** | Withdraw in one command |

---

## Quick Start

### Install

```bash
npx clawhub@latest install yield-agent
```

Or manually:
```bash
git clone https://github.com/stakekit/yield-agent.git ~/.openclaw/skills/yield-agent
chmod +x ~/.openclaw/skills/yield-agent/scripts/*.sh
```

### Use

```bash
# Find yields
./scripts/find-yields.sh base USDC

# Inspect a yield's schema
./scripts/get-yield-info.sh base-usdc-aave-v3-lending

# Enter a position
./scripts/enter-position.sh base-usdc-aave-v3-lending 0xYOUR_ADDRESS '{"amount":"100"}'

# Check balances
./scripts/check-portfolio.sh base-usdc-aave-v3-lending 0xYOUR_ADDRESS
```

A free shared API key is included in `skill.json`. For production, get your own from [dashboard.yield.xyz](https://dashboard.yield.xyz) or set `YIELDS_API_KEY` env var.

---

## Scripts

| Script | Endpoint | Description |
|--------|----------|-------------|
| `find-yields.sh` | `GET /v1/yields` | Discover yields by network and token |
| `get-yield-info.sh` | `GET /v1/yields/{id}` | Inspect yield schema, limits, tokens |
| `list-validators.sh` | `GET /v1/yields/{id}/validators` | List validators for staking |
| `enter-position.sh` | `POST /v1/actions/enter` | Enter a yield position |
| `exit-position.sh` | `POST /v1/actions/exit` | Exit a yield position |
| `manage-position.sh` | `POST /v1/actions/manage` | Claim, restake, redelegate |
| `check-portfolio.sh` | `POST /v1/yields/{id}/balances` | Check balances and pending actions |

---

## Project Structure

```
yield-agent/
├── SKILL.md                          # Main skill definition (agent reads this)
├── skill.json                        # Manifest, API config, triggers
├── scripts/                          # 7 bash scripts wrapping the API
├── references/
│   ├── openapi.yaml                  # OpenAPI spec (source of truth for types)
│   ├── safety.md                     # Safety checks and guardrails
│   ├── superskill.md                 # 40 advanced agent capabilities
│   ├── chain-formats.md              # Unsigned tx formats per chain
│   ├── wallet-integration.md         # Wallet setup and signing flow
│   └── examples.md                   # Agent conversation patterns
```

---

## Key Rules

1. **Always fetch the yield schema before calling an action** — the API is self-documenting
2. **Amounts are human-readable** — `"100"` = 100 USDC, `"1"` = 1 ETH
3. **Always submit the tx hash after broadcasting** — `PUT /v1/transactions/{txId}/submit-hash`
4. **Never modify `unsignedTransaction`** — sign exactly what the API returns
5. **Execute transactions in `stepIndex` order** — wait for CONFIRMED between each

---

## Requirements

- `curl` and `jq`
- A wallet for signing (Crossmint, Portal, Turnkey, Privy, or any compatible wallet)

---

## Security

Yield.xyz is **SOC 2 compliant** ([trust.yield.xyz](https://trust.yield.xyz/)). A safe, controlled environment for AI agents to access on-chain yields.

---

## Links

- [agent.yield.xyz](https://agent.yield.xyz)
- [ClawHub](https://clawhub.ai/apurvmishra/yield-agent)
- [GitHub](https://github.com/stakekit/yield-agent)
- [API Docs](https://docs.yield.xyz)
- [API Recipes](https://github.com/stakekit/api-recipes)
- [Get API Key](https://dashboard.yield.xyz)
- [Yield.xyz](https://yield.xyz)

---

## Important Notice & Risk Disclosure

YieldAgent is a software tool designed to help users discover yield opportunities and construct transactions using the Yield.xyz infrastructure. It is not a financial advisor, broker, dealer, or fiduciary. Yield.xyz does not provide financial, investment, tax, accounting, or legal advice. Nothing in this repository, within the YieldAgent interface, or in any related materials constitutes a recommendation, solicitation, endorsement, or offer to buy, sell, hold, or otherwise transact in any digital asset or to pursue any particular investment strategy.

All actions taken through YieldAgent are initiated and executed at your sole discretion. You are fully responsible for evaluating and understanding the risks involved, including but not limited to smart contract vulnerabilities, protocol failures, counterparty exposure, market volatility, liquidity constraints, loss of private keys, technical errors, and changing regulatory requirements. Digital assets and decentralized finance involve substantial risk, including the potential for total loss of funds. Only use funds you can afford to lose. You should conduct your own research and consult qualified professional advisors before making financial decisions.

By using YieldAgent, you acknowledge and accept these risks.

## License

Apache 2.0

### references/chain-formats.md

## Unsigned Transaction Formats by Chain

The `unsignedTransaction` field in the API response is encoded differently for each blockchain family.

### EVM Chains (Ethereum, Base, Arbitrum, Optimism, Polygon, Avalanche, BSC, Linea, zkSync, Sonic, etc.)

**Encoding:** JSON string
**Must parse:** Yes — `JSON.parse(unsignedTransaction)`

```json
{
  "from": "0xUserWallet",
  "to": "0xContractAddress",
  "data": "0xEncodedCallData...",
  "value": "0",
  "gasLimit": "200000",
  "nonce": 42,
  "chainId": 8453,
  "maxFeePerGas": "107500073",
  "maxPriorityFeePerGas": "109421",
  "type": 2
}
```

| Field | Type | Description |
|-------|------|-------------|
| from | string | Sender address |
| to | string | Contract/recipient address |
| data | string | Hex-encoded calldata |
| value | string | Amount in wei (usually "0" for token operations) |
| gasLimit | string | Gas limit |
| nonce | number | Transaction nonce |
| chainId | number | Network chain ID (e.g., 1=Ethereum, 8453=Base, 42161=Arbitrum) |
| maxFeePerGas | string | EIP-1559 max fee per gas (type 2 only) |
| maxPriorityFeePerGas | string | EIP-1559 priority fee (type 2 only) |
| gasPrice | string | Legacy gas price (type 0 only) |
| type | number | 0=legacy, 2=EIP-1559 |


### Cosmos Chains (Cosmos Hub, Osmosis, Celestia, dYdX, Injective, Sei, etc.)

**Encoding:** Hex-encoded SignDoc bytes (string)
**Must parse:** No — pass hex string directly to Cosmos signing SDK

```
"0a92010a8f010a2f2f636f736d6f732e7374616b696e672e763162657461312e4d736744656c6567617465125c0a2d..."
```

The hex string encodes a Protobuf `SignDoc` containing:
- `bodyBytes`: Encoded `TxBody` (messages, memo, timeout)
- `authInfoBytes`: Encoded `AuthInfo` (signer, fee, gas)
- `chainId`: Chain identifier (e.g., "cosmoshub-4")
- `accountNumber`: Account number on chain

**Chain-specific argument:** `cosmosPubKey` is required in action arguments for Cosmos staking.

### Solana

**Encoding:** Hex-encoded bytes (legacy) or Base64-encoded bytes (versioned transactions)
**Must parse:** No — decode hex/base64 and pass to Solana signing SDK

```
"01000103ab4f6f7b4e3c8f2d1a..."
```

Legacy transactions are hex-encoded serialized `Transaction` objects. Versioned transactions (v0) are Base64-encoded wire format. The signing SDK (`@solana/web3.js`) handles both.

### Substrate (Polkadot, Kusama, Westend)

**Encoding:** JSON object (NOT a string — already parsed)
**Must parse:** No — it's already a JSON object in the response

```json
{
  "tx": {
    "address": "5GrwvaEF5zXb26Fz9rcQpDWS57CtERHpNehXCPcNoHGKutQY",
    "blockHash": "0x...",
    "blockNumber": 12345678,
    "eraPeriod": 64,
    "genesisHash": "0x91b171bb158e2d3848fa23a9f1c25182fb8e20313b2c1eb49219da7a70ce90c3",
    "method": "0x0700...",
    "nonce": 5,
    "specVersion": 1002000,
    "tip": 0,
    "transactionVersion": 26
  },
  "specName": "polkadot",
  "specVersion": 1002000,
  "metadataRpc": "0x..."
}
```

**Note:** Substrate transactions include chain metadata (`metadataRpc`) needed for offline signing with `@substrate/txwrapper-polkadot`.

### Tezos

**Encoding:** Hex-encoded forged operation bytes (string)
**Must parse:** No — pass hex string to Tezos signing SDK

```
"6c00fbe8..."
```

For Ledger Wallet API compatibility (when `ledgerWalletApiCompatible: true` in arguments), the format changes to a JSON string:

```json
{
  "family": "tezos",
  "mode": "delegate",
  "amount": "1000000",
  "recipient": "tz1...",
  "fees": "1420",
  "gasLimit": "10600"
}
```

**Chain-specific argument:** `tezosPubKey` is required in action arguments for Tezos staking.

### TON

**Encoding:** JSON string (serialized message object)
**Must parse:** Yes — `JSON.parse(unsignedTransaction)`

```json
{
  "to": "EQ...",
  "value": "1000000000",
  "body": "te6cckEBAQEADgAAGEhfZccAAAAAAAAAAIA6ig=="
}
```

For Ledger Wallet API compatibility, the format changes to:

```json
{
  "family": "ton",
  "amount": "1000000000",
  "recipient": "EQ...",
  "fees": "10000000",
  "comment": { "text": "d:pool_address", "isEncrypted": false }
}
```

### Near

**Encoding:** Hex-encoded serialized `Transaction` bytes (string)
**Must parse:** No — decode hex and pass to Near signing SDK (`near-api-js`)

```
"09000000736f6d652e6e656172..."
```

The hex string encodes a serialized `Transaction` containing:
- `signerId`: Sender account ID
- `publicKey`: Sender's public key
- `nonce`: Transaction nonce
- `receiverId`: Recipient account ID
- `actions`: Array of actions (stake, transfer, etc.)
- `blockHash`: Recent block hash

### Sui

**Encoding:** Base64-encoded JSON (string)
**Must parse:** No — decode base64, then pass to Sui signing SDK (`@mysten/sui`)

```
"eyJ0eXBlIjoiY2FsbCIsInRhcmdldCI6IjB4Li4uIiwiYXJncyI6Wy4uLl19..."
```

Built using the `Transaction` class from `@mysten/sui/transactions`, serialized via `tx.toJSON()` then Base64-encoded.

### Aptos

**Encoding:** Base64-encoded BCS (Binary Canonical Serialization) bytes (string)
**Must parse:** No — decode base64, then pass to Aptos signing SDK (`@aptos-labs/ts-sdk`)

```
"AAAAAAAAAAAAAAABAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAABBHN0YWtl..."
```

The Base64 string encodes a `RawTransaction` containing:
- `sender`: Sender address
- `sequenceNumber`: Account sequence number
- `payload`: Transaction payload (entry function call)
- `maxGasAmount`: Maximum gas units
- `gasUnitPrice`: Gas unit price in APT
- `expirationTimestampSecs`: Transaction expiration
- `chainId`: Network chain ID

### Cardano

**Encoding:** CBOR hex string (string)
**Must parse:** No — pass hex to Cardano signing SDK (`@meshsdk/core`)

```
"84a50081825820abc123...ff"
```

Built using `MeshTxBuilder` from `@meshsdk/core`. The CBOR-encoded transaction contains inputs, outputs, fees, and certificates for staking operations.

### Stellar

**Encoding:** XDR string (string)
**Must parse:** No — pass XDR to Stellar signing SDK (`@stellar/stellar-sdk`)

```
"AAAAAgAAAABk..."
```

Built using `TransactionBuilder` from `@stellar/stellar-sdk`. The XDR string is produced by `transaction.toXDR()`.

### Tron

**Encoding:** JSON string (same as EVM format)
**Must parse:** Yes — `JSON.parse(unsignedTransaction)`

Tron is EVM-compatible, so the format follows the EVM structure. Uses `ethers.ContractTransaction` serialized as a JSON string.

**Chain-specific argument:** `tronResource` (`BANDWIDTH` or `ENERGY`) is required for Tron staking.

### Quick Reference Table

| Chain Family | Encoding | Type in Response | Parse Before Signing? | Signing SDK |
|-------------|----------|------------------|-----------------------|-------------|
| EVM | JSON string | `string` | Yes (`JSON.parse`) | ethers.js / viem |
| Cosmos | Hex bytes | `string` | No (hex decode) | @cosmjs/stargate |
| Solana | Hex/Base64 bytes | `string` | No (hex/base64 decode) | @solana/web3.js |
| Substrate | JSON object | `object` | No (already parsed) | @substrate/txwrapper |
| Tezos | Hex bytes / JSON | `string` | Depends on mode | @taquito/taquito |
| TON | JSON string | `string` | Yes (`JSON.parse`) | @ton/ton |
| Near | Hex bytes | `string` | No (hex decode) | near-api-js |
| Sui | Base64 JSON | `string` | No (base64 decode) | @mysten/sui |
| Aptos | Base64 BCS | `string` | No (base64 decode) | @aptos-labs/ts-sdk |
| Cardano | CBOR hex | `string` | No (hex decode) | @meshsdk/core |
| Stellar | XDR | `string` | No (XDR decode) | @stellar/stellar-sdk |
| Tron | JSON string | `string` | Yes (`JSON.parse`) | ethers.js / TronWeb |

### references/examples.md

# Yield.xyz Usage Examples

## OpenClaw Agent Conversations

These are real conversation flows showing how an agent uses the yield-agent skill on OpenClaw. Each example shows the user prompt, what the agent does behind the scenes, and how it responds. All yield IDs are real and verified against the live Yield.xyz API on Base network.

---

### Conversation 1: First-Time Discovery

**User:** "What yield opportunities are available for USDC on Base?"

**Agent thinks:** I'll search for USDC yields on Base using the yield-agent skill.

**Agent runs:**
```bash
./scripts/find-yields.sh base USDC
```

**Agent responds:**

> I found several **USDC yield opportunities** on Base. Here are the top options by APY:
>
> | Protocol | Type | APY | Yield ID |
> |----------|------|-----|----------|
> | Morpho (Flagship) | Vault | 5.72% | `base-usdc-cousdc-0x1d3b1cd0a0f242d598834b3f2d126dc6bd774657-4626-vault` |
> | Morpho (MEV Capital) | Vault | 4.91% | `base-usdc-mevfusdc-0x8773447e6369472d9b72f064ea62e405216e9084-4626-vault` |
> | Morpho (Gauntlet) | Vault | 4.36% | `base-usdc-gtusdcf-0x236919f11ff9ea9550a4287696c2fc9e18e6e890-4626-vault` |
> | Aave v3 | Lending | 3.82% | `base-usdc-aave-v3-lending` |
> | Compound v3 | Lending | 3.19% | `base-usdc-compound-v3-lending` |
>
> The **Morpho Flagship vault** at 5.72% is the highest. Morpho vaults are curated by professional risk managers and auto-optimize across lending markets. Aave and Compound are simpler lending protocols — lower APY but more battle-tested.
>
> Would you like me to deposit into any of these? I'll need your wallet address and the amount.

---

### Conversation 2: Depositing into Morpho Flagship

**User:** "Deposit 500 USDC into the Morpho flagship vault. My wallet is 0x742d35Cc6634C0532925a3b844Bc454e4438f44e"

**Agent thinks:** I'll enter 500 USDC into the Morpho flagship vault. First let me check the yield's argument schema.

**Agent runs:**
```bash
./scripts/enter-position.sh base-usdc-cousdc-0x1d3b1cd0a0f242d598834b3f2d126dc6bd774657-4626-vault 0x742d35Cc6634C0532925a3b844Bc454e4438f44e '{"amount":"500"}'
```

**Agent responds:**

> I've prepared your deposit of **500 USDC** into the Morpho Flagship USDC vault on Base.
>
> **Transaction Summary:**
> - Action: Deposit (Enter)
> - Amount: 500 USDC ($500.00)
> - Protocol: Morpho (Flagship vault)
> - Network: Base
> - Current APY: 5.72%
> - Estimated Annual Earnings: ~$28.60
>
> The transaction is ready for signing. There are **2 steps**:
> 1. Approve USDC spending (if not already approved)
> 2. Deposit into Morpho vault
>
> Shall I sign and submit this with your wallet?

**Illustrative API Response (actual IDs and data will vary):**
```json
{
  "id": "<action-uuid>",
  "intent": "enter",
  "type": "SUPPLY",
  "yieldId": "base-usdc-cousdc-0x1d3b1cd0a0f242d598834b3f2d126dc6bd774657-4626-vault",
  "address": "0x742d...",
  "amount": "500.000000",
  "amountRaw": "500000000",
  "status": "CREATED",
  "transactions": [
    {
      "id": "<tx-uuid-1>",
      "title": "Approve Transaction",
      "network": "base",
      "status": "CREATED",
      "type": "APPROVAL",
      "unsignedTransaction": "<JSON string - parse before signing>",
      "stepIndex": 0,
      "gasEstimate": "<JSON string with amount and gasLimit>"
    },
    {
      "id": "<tx-uuid-2>",
      "title": "SUPPLY Transaction",
      "network": "base",
      "status": "CREATED",
      "type": "SUPPLY",
      "unsignedTransaction": "<JSON string - parse before signing>",
      "stepIndex": 1,
      "gasEstimate": "<JSON string with amount and gasLimit>"
    }
  ]
}
```

**Transaction signing flow:**
```bash
# For each transaction in stepIndex order:
# 1. Pass unsignedTransaction to wallet skill for signing + broadcasting — do NOT modify any field (WILL RESULT IN PERMANENT LOSS OF FUNDS)
# 2. Submit hash: PUT /v1/transactions/{txId}/submit-hash { "hash": "0x..." }
# 3. Poll: GET /v1/transactions/{txId} until status = "CONFIRMED"
# 4. Proceed to next transaction
```

---

### Conversation 3: Checking a Position

**User:** "How is my Morpho USDC position doing?"

**Agent thinks:** I'll check the balance for their Morpho flagship USDC vault position.

**Agent runs:**
```bash
./scripts/check-portfolio.sh base-usdc-cousdc-0x1d3b1cd0a0f242d598834b3f2d126dc6bd774657-4626-vault 0x742d35Cc6634C0532925a3b844Bc454e4438f44e
```

**Agent responds:**

> Your **Morpho Flagship USDC** vault position on Base:
>
> | | Amount | Value |
> |---|--------|-------|
> | Deposited | 502.35 USDC | $502.35 |
> | Status | Earning | Active |
>
> You've earned **$2.35 in interest** since your deposit. Your position is actively earning at the current 5.72% APY.
>
> At this rate, you'd earn approximately:
> - **$28.73** per year
> - **$2.39** per month
>
> Would you like to add more, withdraw some, or check other positions?

**Illustrative API Response (actual values will vary):**
```json
{
  "yieldId": "base-usdc-cousdc-0x1d3b1cd0a0f242d598834b3f2d126dc6bd774657-4626-vault",
  "balances": [
    {
      "address": "0x742d...",
      "type": "active",
      "amount": "502.350000",
      "amountRaw": "502350000",
      "amountUsd": "502.35",
      "token": { "symbol": "USDC", "decimals": 6, "network": "base" },
      "pendingActions": [],
      "isEarning": true
    }
  ]
}
```

---

### Conversation 4: Claiming Rewards

**User:** "Do I have any rewards to claim on my Cosmos staking?"

**Agent thinks:** I'll check balances for their ATOM staking position and look for pendingActions in the response.

**Agent runs:**
```bash
./scripts/check-portfolio.sh cosmos-atom-native-staking 0x742d35Cc6634C0532925a3b844Bc454e4438f44e
```

**Agent responds:**

> Your **ATOM Native Staking** position on Cosmos:
>
> | | Amount | Value |
> |---|--------|-------|
> | Staked | 100 ATOM | $850.00 |
> | Claimable Rewards | 2.5 ATOM | $21.25 |
>
> You have **2.5 ATOM ($21.25)** in claimable staking rewards. Would you like me to claim them?
>
> *Note: Cosmos staking distributes rewards separately from your staked balance. You need to explicitly claim them.*

**User:** "Yes, claim my rewards"

**Agent thinks:** I'll use the passthrough value from the pendingActions in the balance response.

**Agent runs:**
```bash
# The passthrough value comes from the pendingActions array in the balance response
./scripts/manage-position.sh cosmos-atom-native-staking 0x742d35Cc6634C0532925a3b844Bc454e4438f44e CLAIM_REWARDS "<passthrough-from-balances>"
```

**Agent responds:**

> Reward claim submitted for **2.5 ATOM ($21.25)** from your Cosmos staking position.
>
> Transaction confirmed. The ATOM has been sent to your wallet.
>
> Would you like to restake these rewards to compound your earnings, or keep them liquid?
>
> *Tip: Not all staking protocols require manual claiming. Lido (ETH) and other liquid staking protocols auto-compound rewards into your staked balance. Cosmos, Polkadot, and similar PoS chains require explicit reward claims.*

---

### Conversation 5: Withdrawing from a Vault

**User:** "I want to withdraw 200 USDC from my Morpho vault"

**Agent thinks:** I'll exit 200 USDC from the Morpho vault.

**Agent runs:**
```bash
./scripts/exit-position.sh base-usdc-cousdc-0x1d3b1cd0a0f242d598834b3f2d126dc6bd774657-4626-vault 0x742d35Cc6634C0532925a3b844Bc454e4438f44e '{"amount":"200"}'
```

**Agent responds:**

> Withdrawal prepared for **200 USDC** from Morpho Flagship vault on Base.
>
> **Transaction Summary:**
> - Action: Withdraw (Exit)
> - Amount: 200 USDC ($200.00)
> - Network: Base
> - Estimated Gas: ~0.000028 ETH ($0.07)
>
> After this withdrawal, your remaining position will be approximately **302.35 USDC** continuing to earn 5.72% APY.
>
> Ready to sign and submit?

---

### Conversation 6: Comparing ETH Yields on Base

**User:** "Where can I get the best yield for my ETH on Base?"

**Agent thinks:** I'll search ETH/WETH yields on Base to compare protocols.

**Agent runs:**
```bash
./scripts/find-yields.sh base ETH 10
./scripts/find-yields.sh base WETH 10
```

**Agent responds:**

> Here are the best **ETH yield opportunities on Base**, all above 2% APY:
>
> | Protocol | Type | APY | Token | Yield ID |
> |----------|------|-----|-------|----------|
> | Morpho (9Summits Core) | Vault | 7.06% | WETH | `base-weth-9sethcore-0x5496b...-4626-vault` |
> | KelpDAO | Restaking | 2.95% | ETH | `base-kelpdao-rseth-staking` |
> | Morpho (Steakhouse) | Vault | 2.77% | WETH | `base-weth-cseth-0x0983...-4626-vault` |
> | Renzo | Restaking | 2.68% | ETH | `base-renzo-ezeth-staking` |
> | Morpho | Vault | 2.31% | WETH | `base-weth-exmweth-0x5a32...-4626-vault` |
>
> **My recommendation:** The **Morpho 9Summits Core vault** at 7.06% APY is the highest. It's a curated Morpho vault — higher APY but involves smart contract risk across multiple lending markets.
>
> For lower risk, **KelpDAO Restaking** at 2.95% earns you restaking rewards on top of ETH staking yield. **Renzo** is similar at 2.68%.
>
> Which option interests you?

---

### Conversation 7: Portfolio Rebalance — Compound to Morpho

**User:** "Move my USDC from Compound to wherever the APY is higher"

**Agent thinks:** I'll check their Compound position, find better yields, then execute the move.

**Agent runs:**
```bash
# Step 1: Check current position
./scripts/check-portfolio.sh base-usdc-compound-v3-lending 0x742d35Cc6634C0532925a3b844Bc454e4438f44e

# Step 2: Find better yields
./scripts/find-yields.sh base USDC
```

**Agent responds:**

> Your **Compound v3** position: **200 USDC** earning **3.19% APY**.
>
> I found better options on Base:
>
> | Protocol | APY | Improvement |
> |----------|-----|-------------|
> | Morpho Flagship | 5.72% | +2.53% |
> | Morpho (MEV Capital) | 4.91% | +1.72% |
> | Aave v3 | 3.82% | +0.63% |
>
> **Rebalance plan** (moving to Morpho Flagship at 5.72%):
> 1. Withdraw 200 USDC from Compound v3 (gas: ~$0.05)
> 2. Deposit 200 USDC into Morpho Flagship vault (gas: ~$0.08)
> 3. Total gas cost: ~$0.13
>
> This would increase your annual earnings from **$6.38 to $11.44** (+$5.06/year).
>
> The extra yield covers the gas cost **immediately**. Want me to proceed?

**User:** "Yes, do it"

**Agent runs:**
```bash
# Exit Compound
./scripts/exit-position.sh base-usdc-compound-v3-lending 0x742d35Cc6634C0532925a3b844Bc454e4438f44e '{"amount":"200"}'
# Sign + submit + confirm

# Enter Morpho Flagship
./scripts/enter-position.sh base-usdc-cousdc-0x1d3b1cd0a0f242d598834b3f2d126dc6bd774657-4626-vault 0x742d35Cc6634C0532925a3b844Bc454e4438f44e '{"amount":"200"}'
# Sign + submit + confirm
```

**Agent responds:**

> Done! Your USDC has been moved:
>
> - Withdrew **200 USDC** from Compound v3
> - Deposited **200 USDC** into Morpho Flagship vault
> - Total gas used: **$0.11**
>
> You're now earning **5.72% APY** instead of 3.19%. Your new position is active and earning.

---

### Conversation 8: Staking with Validator Selection

**User:** "I want to stake my ATOM on Cosmos"

**Agent thinks:** Cosmos staking requires validator selection. I'll find yields first, then fetch available validators.

**Agent runs:**
```bash
# Step 1: Find the staking yield
./scripts/find-yields.sh cosmos ATOM

# Step 2: Inspect the yield schema to see if validators are needed
./scripts/get-yield-info.sh cosmos-atom-native-staking

# Step 3: Fetch available validators
./scripts/list-validators.sh cosmos-atom-native-staking
```

**Agent responds:**

> I found **ATOM staking on Cosmos** with an APY of approximately **15-20%** depending on the validator.
>
> This type of staking **requires you to choose a validator**. I fetched the top validators for you:
>
> | Validator | Commission | Status |
> |-----------|------------|--------|
> | Chorus One | 7.5% | Active |
> | Figment | 9.0% | Active |
> | Everstake | 5.0% | Active |
>
> Lower commission means more rewards for you. How much ATOM would you like to stake, and which validator do you prefer?

**User:** "Stake 100 ATOM with Everstake"

**Agent runs:**
```bash
./scripts/enter-position.sh cosmos-atom-native-staking 0x742d... '{"amount":"100","validatorAddress":"cosmos1everstakevalidatoraddress"}'
```

**Agent responds:**

> Staking transaction prepared for **100 ATOM** with Everstake (5% commission).
>
> **Expected earnings:** ~15-20 ATOM per year at current rates.
>
> Note: Unstaking ATOM has a **21-day cooldown period**. During this time, your tokens won't earn rewards and can't be transferred.
>
> Ready to sign?

---

### Conversation 9: Swap-Then-Yield

**User:** "I have ETH but I want to earn yield on USDC. Can you handle the swap and deposit?"

**Agent thinks:** I'll swap ETH to USDC via the wallet skill, then enter a high-yield vault position.

**Agent responds:**

> Sure! Here's what I'll do:
>
> 1. Swap your ETH to USDC on Base via wallet skill
> 2. Deposit the USDC into the highest-yielding vault (Morpho Flagship at 5.72%)
>
> How much ETH would you like to convert?

**User:** "0.5 ETH"

**Agent runs:**
```bash
# Step 1: Swap ETH to USDC via wallet skill
# Result: ~1,300 USDC received

# Step 2: Find best yield
./scripts/find-yields.sh base USDC

# Step 3: Enter Morpho Flagship vault
./scripts/enter-position.sh base-usdc-cousdc-0x1d3b1cd0a0f242d598834b3f2d126dc6bd774657-4626-vault 0xWallet '{"amount":"1300"}'
# Sign via wallet skill
```

**Agent responds:**

> All done! Here's what happened:
>
> 1. Swapped **0.5 ETH** to **1,300 USDC** on Base
> 2. Deposited **1,300 USDC** into Morpho Flagship vault at **5.72% APY**
> 3. Estimated annual earnings: **$74.36**
>
> Your USDC is now earning yield automatically. You can check your position or withdraw anytime.

---

### Conversation 10: Safety Guardrails in Action

**User:** "Deposit all my USDC into the highest APY vault"

**Agent thinks:** Safety checks: I should verify the amount, check the protocol, and warn about concentration risk.

**Agent runs:**
```bash
./scripts/check-portfolio.sh base-usdc-aave-v3-lending 0xWallet
./scripts/find-yields.sh base USDC
```

**Agent responds:**

> Before I proceed, a few safety notes:
>
> Your wallet has **5,000 USDC**. The highest APY vault I found on Base is the **Morpho Flagship** at **5.72% APY**. Here are some things to consider:
>
> 1. **Concentration risk** — Putting all funds in one vault is risky. Consider splitting across 2-3 protocols.
> 2. **APY volatility** — Vault APYs fluctuate as capital flows in and out.
> 3. **Smart contract risk** — Morpho vaults interact with multiple lending markets, adding layers of smart contract risk.
>
> **My suggestion — split across two trusted protocols:**
> - 3,000 USDC into Morpho Flagship (5.72% APY, curated vault)
> - 2,000 USDC into Aave v3 (3.82% APY, battle-tested lending)
>
> **Blended APY: ~4.96%** | Estimated annual earnings: **~$248**
>
> This gives you diversification across a curated vault and an established lending protocol. What would you prefer?

---

## API Reference Examples

### Discovery with Pagination

```bash
# First page
./scripts/find-yields.sh base USDC 20 0

# Second page
./scripts/find-yields.sh base USDC 20 20

# All yields on a network (no token filter)
./scripts/find-yields.sh ethereum "" 50
```

### Common Yield IDs

| Yield ID | Network | Token | Protocol | Type |
|----------|---------|-------|----------|------|
| `base-usdc-cousdc-0x1d3b1...-4626-vault` | Base | USDC | Morpho (Flagship) | Vault |
| `base-weth-9sethcore-0x5496b...-4626-vault` | Base | WETH | Morpho (9Summits) | Vault |
| `base-usdc-aave-v3-lending` | Base | USDC | Aave V3 | Lending |
| `base-usdc-compound-v3-lending` | Base | USDC | Compound V3 | Lending |
| `base-kelpdao-rseth-staking` | Base | ETH | KelpDAO | Restaking |
| `base-renzo-ezeth-staking` | Base | ETH | Renzo | Restaking |
| `ethereum-eth-lido-staking` | Ethereum | ETH | Lido | Staking |
| `cosmos-atom-native-staking` | Cosmos | ATOM | Native | Staking |

> Morpho and Euler vault IDs include contract addresses (e.g., `base-usdc-mevfusdc-0x8773...-4626-vault`). Use `find-yields.sh` to discover current IDs.

### Amount Formatting

Amounts are human-readable strings — use the value as the user would say it:

```
"100"   →  100 tokens
"0.5"   →  0.5 tokens
"1"     →  1 token
```

The API handles decimal conversion internally. No need to know token decimals.

### Environment Variable Overrides

Override skill.json values without editing the file:

```bash
export YIELDS_API_KEY="your-custom-key"
export YIELDS_API_URL="https://api.stakek.it"
export YIELD_NETWORK="ethereum"

./scripts/find-yields.sh    # Uses env vars instead of skill.json
```

---

## Testing Guide

### Quick Smoke Test

Run this immediately after unzipping to verify everything works:

```bash
cd yield-agent
chmod +x scripts/*.sh

# Test 1: Discovery (should return JSON with yields)
echo "=== Test 1: Discovery ==="
./scripts/find-yields.sh base USDC 2

# Test 2: Balance check (should return JSON with balances)
echo "=== Test 2: Balance Check ==="
./scripts/check-portfolio.sh base-usdc-aave-v3-lending 0x0000000000000000000000000000000000000001

# Test 3: Build transaction (should return Action with transactions)
echo "=== Test 3: Build Transaction ==="
./scripts/enter-position.sh base-usdc-aave-v3-lending 0x0000000000000000000000000000000000000001 '{"amount":"1"}'

# Test 4: Exit position (should return Action with transactions)
echo "=== Test 4: Exit Position ==="
./scripts/exit-position.sh base-usdc-aave-v3-lending 0x0000000000000000000000000000000000000001 '{"amount":"0.5"}'

# Test 5: Input validation (should show error)
echo "=== Test 5: Input Validation ==="
./scripts/enter-position.sh base-usdc-aave-v3-lending 0x0000000000000000000000000000000000000001 "not-json"
```

### Validation Checklist

| Test | Command | Expected |
|------|---------|----------|
| API works | `./scripts/find-yields.sh base` | JSON with `items` array |
| Token filter | `./scripts/find-yields.sh base USDC` | Only USDC yields |
| Balance check | `./scripts/check-portfolio.sh <id> <addr>` | JSON with `balances` |
| Enter | `./scripts/enter-position.sh <id> <addr> '{"amount":"100"}'` | Action with `transactions` |
| Bad JSON | `./scripts/enter-position.sh <id> <addr> "not-json"` | Error: must be valid JSON |
| No args | `./scripts/find-yields.sh` | Usage message |
| Bad API key | `YIELDS_API_KEY=bad ./scripts/find-yields.sh base` | 401 error |

### Error Handling

```bash
# Invalid API key
YIELDS_API_KEY="invalid" ./scripts/find-yields.sh base USDC
# Expected: 401 Unauthorized

# Invalid yield ID
./scripts/enter-position.sh "nonexistent-yield" "0x..." '{"amount":"100"}'
# Expected: 404 or error message

# Malformed JSON
./scripts/enter-position.sh "base-usdc-aave-v3-lending" "0x..." "not-json"
# Expected: "Error: arguments_json must be valid JSON"
```

---

## Transaction Signing Flow

After building a transaction, for each transaction in `stepIndex` order:

1. **Pass** `unsignedTransaction` to the wallet skill for signing and broadcasting — do NOT modify any field (WILL RESULT IN PERMANENT LOSS OF FUNDS). Format varies by chain — see SKILL.md.
2. **Submit hash**: `PUT /v1/transactions/{txId}/submit-hash` with `{ "hash": "0x..." }`
3. **Poll** `GET /v1/transactions/{txId}` until status is `CONFIRMED` or `FAILED`
4. **Proceed** to the next transaction

Signing, gas management, and nonce handling are the wallet skill's responsibility.

---

## Implementation Checklist

- [ ] API key in skill.json (included by default)
- [ ] Scripts executable (`chmod +x scripts/*.sh`)
- [ ] `jq` and `curl` installed
- [ ] Wallet skill configured for signing
- [ ] Always fetch yield schema before calling actions
- [ ] Amounts are human-readable strings
- [ ] Transactions executed in `stepIndex` order, waiting for CONFIRMED between each

### references/safety.md

# YieldAgent Safety System

*Transaction guardrails, approval workflows, and risk controls for on-chain yield operations.*

> **Critical: The agent must NEVER bypass safety checks.**

---

## Quick Reference

| Risk Level | Actions | Default Behavior |
|------------|---------|------------------|
| **Safe** | Discovery, balance checks, rate lookups | Auto-execute |
| **Review** | Enter position, exit position, claim rewards | Show details, ask confirmation |
| **Caution** | Large amounts, new protocols | Require explicit approval |

---

## Pre-Execution Checks

Every write operation (enter, exit, manage) must follow these checks in order.

### 1. Read the Yield Schema

Before calling any action, fetch the yield via `GET /v1/yields/{yieldId}` and read `mechanics.arguments`. The API is self-documenting — never guess what arguments are needed.

```bash
./scripts/get-yield-info.sh <yieldId> | jq '.mechanics.arguments.enter'
```

### 2. Balance Verification

Does the user have the token balance they're trying to deposit?

```bash
./scripts/check-portfolio.sh <yieldId> <address>
# If balance < amount, abort and inform the user
```

### 3. Yield Status Check

Is the yield active, or is it deprecated/under maintenance?

```bash
./scripts/get-yield-info.sh <yieldId> | jq '{
  canEnter: .status.enter,
  canExit: .status.exit,
  deprecated: .metadata.deprecated,
  maintenance: .metadata.underMaintenance
}'
```

Block if `deprecated: true` or `underMaintenance: true`.

### 4. Network Validation

The yield ID encodes its network (e.g., `base-usdc-aave-v3-lending` = Base). Ensure the wallet supports the correct network before submitting transactions.

### 5. Amount Format

Amounts are human-readable strings. The API handles decimal conversion internally.

```bash
# CORRECT:
"100"     # 100 USDC
"1"       # 1 ETH
"0.5"     # 0.5 SOL

# INCORRECT:
"1e18"           # Scientific notation
"100,000"        # Commas
100              # Number (must be string)
```

### 6. Transaction Execution Order

If an action produces multiple transactions (e.g., APPROVAL + STAKE):
- Execute in exact `stepIndex` order
- Wait for `CONFIRMED` before proceeding to next
- Never skip or reorder

After signing and broadcasting every transaction:

```bash
# Submit the hash — balances won't update until you do
PUT /v1/transactions/{txId}/submit-hash { "hash": "0x..." }
```

---

## Safety Rules

1. **NEVER modify `unsignedTransaction`.** Sign exactly what the API returns. Modifying any field (including `to`, `value`, `data`, `gas`, `nonce`) WILL RESULT IN PERMANENT LOSS OF FUNDS. If anything needs to change, request a new action from the API.
2. **Wallet Handoff.** Pass `unsignedTransaction` to the wallet skill exactly as received — do not modify, reformat, or "fix" any field.
3. **User Confirmation.** Present transaction details and get user approval before signing.
4. **Rate Limits.** Respect the `retry-after` header on 429 responses.
5. **Key Security.** API keys should be in skill.json or YIELDS_API_KEY env var, not in code.
6. **Sequential Processing.** Never submit multiple transactions simultaneously.
7. **Passthrough Integrity.** Never modify the `passthrough` string from `pendingActions[]`.

---

## User-Configurable Guardrails

Store in `~/.openclaw/skills/yield-agent/state/yield-safety.json`:

```json
{
  "version": 1,

  "limits": {
    "maxSingleTxUsd": 1000,
    "maxDailyTotalUsd": 5000,
    "requireApprovalAboveUsd": 500
  },

  "protocols": {
    "mode": "allowlist",
    "allowlist": ["aave", "lido", "morpho", "compound", "yearn", "pendle"],
    "blocklist": []
  },

  "networks": {
    "allowed": ["base", "ethereum", "arbitrum", "optimism", "polygon"],
    "blocked": []
  },

  "risk": {
    "minTvlUsd": 10000000,
    "warnTvlUsd": 50000000,
    "maxReasonableApy": 0.50,
    "warnApyAbove": 0.20,
    "blockDeprecated": true,
    "blockMaintenance": true
  },

  "tracking": {
    "dailySpentUsd": {},
    "lastReset": null
  }
}
```

### Limits

| Field | Description | Default |
|-------|-------------|---------|
| maxSingleTxUsd | Max USD value for a single transaction | 1000 |
| maxDailyTotalUsd | Max USD across all transactions per day | 5000 |
| requireApprovalAboveUsd | Require explicit confirmation above this | 500 |

Agent behavior:
- Under `requireApprovalAboveUsd` → confirm once, execute
- Over `requireApprovalAboveUsd` → show full breakdown, require explicit "yes"
- Over `maxSingleTxUsd` → refuse, suggest splitting
- Over `maxDailyTotalUsd` → refuse until next day

### Protocol Allowlist

| Mode | Behavior |
|------|----------|
| allowlist | Only listed protocols allowed |
| blocklist | Listed protocols blocked, others allowed |
| open | All protocols allowed |

Extract provider from yield response:

```bash
./scripts/get-yield-info.sh <yieldId> | jq '.providerId'
```

### Risk Thresholds

| Check | Action |
|-------|--------|
| TVL below `minTvlUsd` | Block transaction |
| TVL below `warnTvlUsd` | Warn but allow |
| APY above `warnApyAbove` | Warn: "High yield often means high risk" |
| APY above `maxReasonableApy` | Block: "APY unusually high" |

---

## Cross-Skill Safety

When combining yield-agent with wallet skills:

1. **Address match.** Ensure the address passed to yield-agent matches the wallet's address.
2. **Chain alignment.** Verify the yield's network is supported by the wallet.
3. **Sequential operations.** When chaining workflows (e.g., swap then deposit), wait for each step's confirmation.
4. **Single signer.** Each unsigned transaction should be signed by exactly one wallet.

---

## Golden Rule

> Build transactions. Pass them unmodified to the wallet skill for signing.

### references/superskill.md

# YieldAgent Superskills

*Modular add-on: advanced capabilities that emerge when YieldAgent combines with agent memory and scheduling.*

> Not investment advice. Superskills are tools for monitoring and managing yield positions. The agent reports data and builds transactions. You make decisions.

---

## Quick Reference

| Category | Superskills |
|----------|-------------|
| **Monitoring** | Rate alerts, trend detection, position health, morning briefing |
| **Discovery** | Cross-chain comparison, new yield alerts, similar yield finder, target rate hunting |
| **Portfolio** | Protocol diversification, network diversification, stable/volatile split, yield type breakdown |
| **Management** | Rotation, exit simulation, rebalance to target, dust cleanup, multi-wallet overview |
| **Rewards** | Harvest timing, batch claiming, accumulation tracking, gas-efficient batching |
| **Scheduling** | Daily check, weekly review, maturity tracking, scheduled entry |
| **Staking** | Validator tracking, performance monitoring, commission alerts |

---

## All 40 Superskills

**Monitoring & Alerts**

1. **Rate Monitoring** — Alert when yield drops below threshold
2. **Rate Trend Detection** — Track direction over multiple checks, spot declining yields early
3. **Position Health Check** — Review all positions with current rates, pending rewards, and exit options
4. **Morning Briefing** — Summary of what moved overnight
5. **Opportunity Cost Alert** — What you're leaving on the table vs best available
6. **New Yield Alerts** — Notified when new opportunities match criteria
7. **Target Rate Hunting** — Watch for yields hitting desired level
8. **Entry Rate Comparison** — Track current rate vs when you entered

**Discovery & Research**

9. **Cross-Chain Comparison** — Same asset, different rates across chains
10. **Similar Yield Finder** — Find alternatives to positions you like
11. **TVL-Based Filtering** — Filter by TVL and liquidity thresholds
12. **APR vs APY Normalization** — Compare rates on equal terms
13. **Yield Type Exploration** — Compare lending vs staking vs vaults vs LPs
14. **Provider Deep Dive** — Research specific protocols across all their yields

**Portfolio Analysis**

15. **Protocol Diversification** — Check concentration by provider
16. **Network Diversification** — Check concentration by chain
17. **Stable vs Volatile Split** — Understand risk allocation
18. **Yield Type Breakdown** — Allocation across lending, staking, vaults, LPs
19. **Concentration Warning** — Flag when one position is too large
20. **Multi-Wallet Overview** — Aggregate positions across all addresses
21. **Position Age Tracking** — How long you've been in each position
22. **Total Earnings Summary** — Lifetime rewards across all positions

**Position Management**

23. **Rotation Workflow** — Exit underperformer, enter better option in one flow
24. **Exit Simulation** — Preview what exiting looks like before committing
25. **Rebalance to Target** — Adjust positions to match target allocation
26. **Dust Cleanup** — Exit tiny positions not worth the gas
27. **Idle Funds Detection** — Find wallet tokens not earning yield (requires wallet skill)
28. **Partial Exit** — Reduce position size without full withdrawal
29. **Position Scaling** — Increase an existing position
30. **Emergency Exit** — Quick withdrawal workflow

**Rewards & Claiming**

31. **Reward Harvesting** — Identify and claim all pending rewards
32. **Harvest Timing** — Wait for lower gas before claiming
33. **Gas-Efficient Batching** — Queue transactions for batch signing (wallet dependent)
34. **Reward Accumulation** — Track historical earnings over time (requires agent memory)
35. **Auto-Compound Check** — Decide whether to restake or withdraw rewards
36. **Claim Threshold** — Only claim when rewards exceed minimum

**Scheduling & Automation**

37. **Scheduled Portfolio Check** — Daily or weekly automated reviews
38. **Maturity Tracking** — Alerts before fixed-term positions expire
39. **Scheduled Entry** — Queue deposits for low-gas periods
40. **Validator Performance** — Monitor staking validator commission and APY changes

---

## How Superskills Work

Superskills combine three capabilities:

```
┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐
│  Yield.xyz API  │ + │  Agent State    │ + │   Scheduling    │
│                 │   │                 │   │                 │
│ • Real-time     │   │ • Positions     │   │ • Heartbeats    │
│   yield data    │   │ • Rate history  │   │ • Cron jobs     │
│ • Balances      │   │ • Preferences   │   │ • Periodic      │
│ • Transaction   │   │ • Alerts        │   │   checks        │
│   construction  │   │ • Wallets       │   │ • Timed alerts  │
└─────────────────┘   └─────────────────┘   └─────────────────┘
```

**State File:** `~/.openclaw/skills/yield-agent/state/yield-cache.json`

Single JSON file. Positions keyed by yieldId for O(1) lookup. Rate history capped at 30 days to prevent bloat. Preferences are global defaults with per-position overrides.

```json
{
  "meta": {
    "schemaVersion": 1,
    "lastHeartbeat": "2026-02-10T08:00:00Z",
    "lastFullScan": "2026-02-09T12:00:00Z"
  },

  "wallets": {
    "0x0bbe5ebc254b60a373a4a578ea3a64d2a1e35e3a": {
      "label": "main",
      "type": "crossmint"
    }
  },

  "positions": {
    "base-usdc-aave-v3-lending": {
      "wallet": "0x0bbe5ebc254b60a373a4a578ea3a64d2a1e35e3a",
      "status": "active",
      "enteredAt": "2026-02-01T10:00:00Z",
      "entryRate": 0.042,
      "entryAmount": "1000",
      "lastRate": 0.040,
      "lastChecked": "2026-02-10T08:00:00Z",
      "alertThreshold": 0.03,
      "maturityDate": null,
      "exitAvailableAt": null
    }
  },

  "rateHistory": {
    "base-usdc-aave-v3-lending": [
      { "rate": 0.040, "ts": "2026-02-10" },
      { "rate": 0.041, "ts": "2026-02-09" },
      { "rate": 0.042, "ts": "2026-02-08" }
    ]
  },

  "rewards": {
    "base-usdc-aave-v3-lending": [
      { "amount": "50.00", "ts": "2026-02-01", "txHash": "0x..." }
    ]
  },

  "preferences": {
    "defaults": {
      "minTvl": 50000000,
      "maxConcentration": 0.5,
      "alertOnDropPercent": 0.01,
      "claimThresholdUsd": 10,
      "rateHistoryDays": 30
    }
  },

  "alerts": {
    "rateAlerts": [
      {
        "yieldId": "base-usdc-aave-v3-lending",
        "condition": "below",
        "threshold": 0.03,
        "active": true
      }
    ],
    "targetAlerts": [
      {
        "network": "base",
        "token": "USDC",
        "condition": "above",
        "threshold": 0.08,
        "active": true
      }
    ]
  }
}
```

**Schema notes:**
- `positions[].status`: `active`, `pending_exit`, `deprecated`, `paused`
- `positions[].exitAvailableAt`: set when unstaking cooldown applies
- `positions[].alertThreshold`: per-position override of `preferences.defaults.alertOnDropPercent`
- `rateHistory`: capped at `preferences.defaults.rateHistoryDays` entries per position
- `wallets`: tracks addresses for multi-wallet superskills
- `meta.lastHeartbeat`: used by scheduling superskills to know when checks last ran
```

---

## Trigger Phrases

| User Says | Superskill |
|---------|------------|
| "Alert me if yield drops below 3%" | Rate Monitoring |
| "Where's USDC paying more?" | Cross-Chain Comparison |
| "Check my positions" | Position Health Check |
| "Morning briefing" | Morning Briefing |
| "Claim all my rewards" | Reward Harvesting |
| "Move me out of anything under 4%" | Rotation Workflow |
| "Am I too concentrated?" | Protocol Diversification |
| "Find yields like this one" | Similar Yield Finder |
| "What am I leaving on the table?" | Opportunity Cost Alert |
| "Show dust positions" | Dust Cleanup |
| "Track my yields daily" | Scheduled Portfolio Check |
| "When does my position mature?" | Maturity Tracking |
| "Is my rate trending down?" | Rate Trend Detection |
| "Show my protocol breakdown" | Protocol Diversification |
| "What's my total earned?" | Total Earnings Summary |
| "Simulate exiting Aave" | Exit Simulation |
| "Rebalance to 60/40" | Rebalance to Target |
| "Tell me when USDC hits 6%" | Target Rate Hunting |
| "Is my validator still good?" | Validator Performance |
| "What's not earning yield?" | Idle Funds Detection |
| "How long have I been in Aave?" | Position Age Tracking |
| "Compare my rate to when I entered" | Entry Rate Comparison |

---

## Examples

### Rate Monitoring

User: "Alert me if my Aave yield drops below 3%"

```bash
# 1. Add alert to state file (~/.openclaw/skills/yield-agent/state/yield-cache.json)
#    alerts.rateAlerts += { yieldId, condition: "below", threshold: 0.03, active: true }

# 2. On each heartbeat check:
YIELD=$(./scripts/get-yield-info.sh base-usdc-aave-v3-lending)
CURRENT_RATE=$(echo "$YIELD" | jq '.rewardRate.total')

# 3. Compare against stored threshold, alert if breached
# 4. Update positions[].lastRate and positions[].lastChecked
```

Agent: "Watching base-usdc-aave-v3-lending. Currently at 4.1%. I'll ping you if it drops below 3%."

### Morning Briefing

Agent (8:02 AM):

```
Morning. Here's your yield summary:

Positions:
  Aave Base USDC — 4.1% (stable)
  Morpho Flagship — 5.7% (+0.3% from yesterday)
  Compound — 3.1% (was 3.8%, dropped 3 days in a row)

Alerts:
• Compound is below your 3.5% threshold
• $89 in rewards ready to claim across 3 positions

Recommendations:
• Compound is underperforming — want alternatives?
```

### Rotation Workflow

User: "Move me out of anything under 3.5%"

Agent:

```
Scanning 4 positions...

Found 1 below threshold:
• Compound ETH — 3.1% (threshold: 3.5%)

Best replacement for ETH:
• Lido — 4.8%

Rotation plan:
1. Exit Compound (withdraw 2.5 ETH)
2. Enter Lido (stake 2.5 ETH)

2 transactions. Want to proceed?
```

---

## What Superskills Are NOT

- Not investment advice — agent reports numbers, you decide
- Not automated trading — every transaction needs your approval
- Not predictions — no forecasting, no "this will go up"
- Not risk ratings — TVL and audit status are facts, not recommendations
- Not guaranteed — rates change, protocols have risks

### references/wallet-integration.md

## Wallet Integration

The agent inspects the yield schema, builds unsigned transactions, and hands them to your wallet for signing. Requires a wallet skill. Amounts are human-readable — "100" means 100 USDC.

### Compatible Wallet Skills

| Wallet | Link |
|--------|------|
| **Crossmint** (recommended) | [GitHub](https://github.com/Crossmint/openclaw-crossmint-plugin) |
| **Privy** | [GitHub](https://github.com/privy-io/privy-agentic-wallets-skill) |
| **Portal** | [Docs](https://docs.portalhq.io) |
| **Turnkey** | [Docs](https://docs.turnkey.com) |

### Transaction Flow

For each transaction in the action response:

1. Pass `unsignedTransaction` to the wallet skill — do NOT modify any field. Modifying the transaction WILL RESULT IN PERMANENT LOSS OF FUNDS.
2. Wallet signs and broadcasts
3. Submit the hash: `PUT /v1/transactions/{txId}/submit-hash` with `{ "hash": "0x..." }`
4. Poll `GET /v1/transactions/{txId}` until `CONFIRMED` or `FAILED`
5. Proceed to next transaction

### What Gets Passed to Wallet

Each transaction has:
- `unsignedTransaction`: the data to sign (format varies by chain — see chain-formats.md)
- `network`: which chain it's for
- `stepIndex`: execution order
- `id`: the transaction ID (needed for `PUT /v1/transactions/{id}/submit-hash`)

### Privy Setup

Full docs: [privy.io/blog/securely-equipping-openclaw-agents-with-privy-wallets](https://privy.io/blog/securely-equipping-openclaw-agents-with-privy-wallets)

```bash
clawhub install privy
```

Or clone:
```bash
git clone https://github.com/privy-io/privy-agentic-wallets-skill.git ~/.openclaw/workspace/skills/privy
```

Configure in `~/.openclaw/openclaw.json`:
```json
{
  "env": {
    "vars": {
      "PRIVY_APP_ID": "your-app-id",
      "PRIVY_APP_SECRET": "your-app-secret"
    }
  }
}
```

Credentials from [dashboard.privy.io](https://dashboard.privy.io). Then: `openclaw gateway restart`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "apurvmishra",
  "slug": "yield-agent",
  "displayName": "Yield Agent",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1770901161367,
    "commit": "https://github.com/openclaw/skills/commit/a4eae06a16b4a8da15aafe97f2013b000eb205dd"
  },
  "history": [
    {
      "version": "0.1.4",
      "publishedAt": 1770840205987,
      "commit": "https://github.com/openclaw/skills/commit/f8b9b119e4f761fc9db668d0f5e62ed5aa547960"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1770807295721,
      "commit": "https://github.com/openclaw/skills/commit/cce28033feddc4d5c2ca213346cd6ae0904f9510"
    }
  ]
}
```

### references/openapi.yaml

```yaml
openapi: 3.0.0
paths:
  /v1/yields:
    get:
      operationId: YieldsController_getYields
      summary: List all yield opportunities
      description: >-
        Retrieve a paginated list of available yield opportunities across all
        supported networks and protocols.
      parameters:
        - name: offset
          required: false
          in: query
          description: Offset for pagination
          example: 0
          schema:
            minimum: 0
            default: 0
            type: number
        - name: limit
          required: false
          in: query
          description: Number of items per page
          example: 20
          schema:
            minimum: 1
            maximum: 100
            default: 20
            type: number
        - name: network
          required: false
          in: query
          description: Filter by network
          schema:
            enum:
              - ethereum
              - ethereum-goerli
              - ethereum-holesky
              - ethereum-sepolia
              - ethereum-hoodi
              - arbitrum
              - base
              - base-sepolia
              - gnosis
              - optimism
              - polygon
              - polygon-amoy
              - starknet
              - zksync
              - linea
              - unichain
              - monad-testnet
              - monad
              - avalanche-c
              - avalanche-c-atomic
              - avalanche-p
              - binance
              - celo
              - fantom
              - harmony
              - moonriver
              - okc
              - viction
              - core
              - sonic
              - plasma
              - katana
              - hyperevm
              - agoric
              - akash
              - axelar
              - band-protocol
              - bitsong
              - canto
              - chihuahua
              - comdex
              - coreum
              - cosmos
              - crescent
              - cronos
              - cudos
              - desmos
              - dydx
              - evmos
              - fetch-ai
              - gravity-bridge
              - injective
              - irisnet
              - juno
              - kava
              - ki-network
              - mars-protocol
              - nym
              - okex-chain
              - onomy
              - osmosis
              - persistence
              - quicksilver
              - regen
              - secret
              - sentinel
              - sommelier
              - stafi
              - stargaze
              - stride
              - teritori
              - tgrade
              - umee
              - sei
              - mantra
              - celestia
              - saga
              - zetachain
              - dymension
              - humansai
              - neutron
              - polkadot
              - kusama
              - westend
              - bittensor
              - aptos
              - binancebeacon
              - cardano
              - near
              - solana
              - solana-devnet
              - stellar
              - stellar-testnet
              - sui
              - tezos
              - tron
              - ton
              - ton-testnet
              - hyperliquid
            type: string
        - name: chainId
          required: false
          in: query
          description: 'Filter by EVM chain ID (Ethereum: 1, Polygon: 137)'
          example: '1'
          schema:
            type: string
        - name: networks
          required: false
          in: query
          description: Filter by multiple networks (comma separated)
          schema:
            type: string
        - name: yieldId
          required: false
          in: query
          example: optimism-usdt-aave-v3-lending
          schema:
            maxLength: 200
            type: string
        - name: yieldIds
          required: false
          in: query
          example:
            - optimism-usdt-aave-v3-lending
          schema:
            maxItems: 100
            maxLength: 200
            type: array
            items:
              type: string
        - name: type
          required: false
          in: query
          description: Filter by yield type
          schema:
            enum:
              - staking
              - restaking
              - lending
              - vault
              - fixed_yield
              - real_world_asset
              - concentrated_liquidity_pool
              - liquidity_pool
            type: string
        - name: types
          required: false
          in: query
          description: Filter by multiple yield types (comma separated)
          schema:
            type: array
            items:
              type: string
              enum:
                - staking
                - restaking
                - lending
                - vault
                - fixed_yield
                - real_world_asset
                - concentrated_liquidity_pool
                - liquidity_pool
        - name: hasCooldownPeriod
          required: false
          in: query
          description: Filter by cooldown period
          example: true
          schema:
            type: boolean
        - name: hasWarmupPeriod
          required: false
          in: query
          description: Filter by warmup period
          example: true
          schema:
            type: boolean
        - name: token
          required: false
          in: query
          description: Filter by token symbol or address
          schema:
            type: string
        - name: inputToken
          required: false
          in: query
          description: Filter by input token symbol or address
          schema:
            type: string
        - name: inputTokens
          required: false
          in: query
          description: Filter by multiple input token symbol or address (comma separated)
          schema:
            type: array
            items:
              type: string
        - name: provider
          required: false
          in: query
          description: Filter by provider ID
          schema:
            type: string
        - name: providers
          required: false
          in: query
          description: Filter by multiple provider IDs (comma separated)
          schema:
            type: array
            items:
              type: string
        - name: search
          required: false
          in: query
          description: Search by yield name
          schema:
            type: string
        - name: sort
          required: false
          in: query
          description: Sort by yield status
          schema:
            enum:
              - statusEnterAsc
              - statusEnterDesc
              - statusExitAsc
              - statusExitDesc
            type: string
      responses:
        '200':
          description: Returns a paginated list of yield opportunities
          content:
            application/json:
              schema:
                allOf:
                  - $ref: '#/components/schemas/PaginatedResponseDto'
                  - properties:
                      items:
                        type: array
                        items:
                          $ref: '#/components/schemas/YieldDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Discovery
  /v1/yields/balances:
    post:
      operationId: YieldsController_getAggregateBalances
      summary: Get balances across multiple yields and networks
      description: >-
        Retrieve balances for multiple wallet addresses across different
        networks and yield opportunities. Send an array of balance requests -
        each request can specify a yieldId (optional for chain scanning),
        address, network, and custom arguments. This is the same format as the
        single yield balance endpoint but in array form. Duplicate requests
        (same yieldId + address + network) are automatically deduplicated, with
        specific yield requests taking precedence over chain scans.
      parameters: []
      requestBody:
        required: true
        description: >-
          Request containing an array of balance queries. Each query contains:
          yieldId (optional), address (required), network (required), and
          arguments (optional). When yieldId is omitted, all yields for that
          network will be scanned. You can mix chain scans with specific yield
          queries - duplicates are automatically deduplicated with specific
          queries taking precedence.
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/BalancesRequestDto'
      responses:
        '200':
          description: >-
            Returns balances grouped by yield with detailed error information
            for failed yields. Only yields with non-zero balances are included
            in the response.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/BalancesResponseDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Portfolio
  /v1/yields/{yieldId}:
    get:
      operationId: YieldsController_getYield
      summary: Get yield metadata
      description: >-
        Retrieve detailed information about a specific yield opportunity
        including APY, tokens, protocol details, and more.
      parameters:
        - name: yieldId
          required: true
          in: path
          description: The unique identifier of the yield
          example: ethereum-eth-lido-staking
          schema:
            type: string
      responses:
        '200':
          description: >-
            Returns yield metadata including network, APR, TVL, and token
            information
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/YieldDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '404':
          description: Yield not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Discovery
  /v1/yields/{yieldId}/risk:
    get:
      operationId: YieldsController_getYieldRisk
      summary: Get risk metadata for a yield
      description: Retrieve risk metadata associated with a specific yield.
      parameters:
        - name: yieldId
          required: true
          in: path
          description: The unique identifier of the yield
          example: ethereum-eth-lido-staking
          schema:
            type: string
      responses:
        '200':
          description: Risk metadata retrieved successfully
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/RiskParameterDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '404':
          description: Yield not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Risk
  /v1/yields/{yieldId}/balances:
    post:
      operationId: YieldsController_getYieldBalances
      summary: Get balances for a specific yield
      description: >-
        Retrieve all balances associated with a yield opportunity for a specific
        wallet address, including active, pending, claimable, and withdrawable
        balances. The network is automatically determined from the yield
        configuration.
      parameters:
        - name: yieldId
          required: true
          in: path
          description: The unique identifier of the yield opportunity
          example: ethereum-eth-lido-staking
          schema:
            type: string
      requestBody:
        required: true
        description: >-
          Balance request with address and optional arguments for advanced
          balance queries
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/YieldBalancesRequestDto'
      responses:
        '200':
          description: >-
            Returns balance information including different balance types
            (active, entering, exiting, withdrawable, claimable, locked) with
            amounts and available actions
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/YieldBalancesDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '404':
          description: Yield not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Portfolio
  /v1/yields/{yieldId}/validators:
    get:
      operationId: YieldsController_getYieldValidators
      summary: Get yield validators
      description: >-
        Retrieve a paginated list of validators available for staking or
        delegation for this yield opportunity.
      parameters:
        - name: yieldId
          required: true
          in: path
          description: The unique identifier of the yield
          example: cosmos-staking
          schema:
            type: string
        - name: offset
          required: false
          in: query
          description: Offset for pagination
          example: 0
          schema:
            minimum: 0
            default: 0
            type: number
        - name: limit
          required: false
          in: query
          description: Number of items per page
          example: 20
          schema:
            minimum: 1
            maximum: 100
            default: 20
            type: number
        - name: name
          required: false
          in: query
          description: Filter by validator name (case-insensitive, partial match)
          schema:
            type: string
        - name: address
          required: false
          in: query
          description: Filter by validator address
          schema:
            type: string
        - name: provider
          required: false
          in: query
          description: Filter by provider ID
          schema:
            type: string
        - name: status
          required: false
          in: query
          description: Filter by validator status
          schema:
            type: string
        - name: preferred
          required: false
          in: query
          description: Filter by preferred flag
          schema:
            type: boolean
      responses:
        '200':
          description: >-
            Returns paginated list of available validators with detailed
            information
          content:
            application/json:
              schema:
                allOf:
                  - $ref: '#/components/schemas/PaginatedResponseDto'
                  - properties:
                      items:
                        type: array
                        items:
                          $ref: '#/components/schemas/ValidatorDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '404':
          description: Yield not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Discovery
  /v1/actions:
    get:
      operationId: ActionsController_getActions
      summary: Get user actions
      description: >-
        Retrieve all actions performed by a user, with optional filtering by
        yield, status, category, etc. In the future, this may include
        personalized action recommendations.
      parameters:
        - name: offset
          required: false
          in: query
          description: Offset for pagination
          example: 0
          schema:
            minimum: 0
            default: 0
            type: number
        - name: limit
          required: false
          in: query
          description: Maximum number of items to return
          example: 20
          schema:
            minimum: 1
            maximum: 100
            default: 20
            type: number
        - name: address
          required: true
          in: query
          description: User wallet address to get actions for
          example: '0x742d35Cc6634C0532925a3b844Bc454e4438f44e'
          schema:
            type: string
        - name: status
          required: false
          in: query
          description: Filter actions by status
          schema:
            enum:
              - pending
              - completed
              - failed
            type: string
        - name: intent
          required: false
          in: query
          description: Filter actions by intent
          schema:
            enum:
              - enter
              - exit
              - manage
            type: string
        - name: type
          required: false
          in: query
          description: Filter by action type
          schema:
            enum:
              - STAKE
              - UNSTAKE
              - CLAIM_REWARDS
              - RESTAKE_REWARDS
              - WITHDRAW
              - WITHDRAW_ALL
              - RESTAKE
              - CLAIM_UNSTAKED
              - UNLOCK_LOCKED
              - STAKE_LOCKED
              - VOTE
              - REVOKE
              - VOTE_LOCKED
              - REVOTE
              - REBOND
              - MIGRATE
              - VERIFY_WITHDRAW_CREDENTIALS
              - DELEGATE
            type: string
        - name: yieldId
          required: false
          in: query
          description: Filter actions by specific yield
          example: ethereum-eth-lido-staking
          schema:
            type: string
      responses:
        '200':
          description: Returns a paginated list of user actions
          content:
            application/json:
              schema:
                allOf:
                  - $ref: '#/components/schemas/PaginatedResponseDto'
                  - properties:
                      items:
                        type: array
                        items:
                          $ref: '#/components/schemas/ActionDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Actions
  /v1/actions/{actionId}:
    get:
      operationId: ActionsController_getAction
      summary: Get action details
      description: >-
        Retrieve detailed information about a specific action including current
        status, transactions, and execution details.
      parameters:
        - name: actionId
          required: true
          in: path
          description: The unique identifier of the action
          example: action_123abc
          schema:
            type: string
      responses:
        '200':
          description: Action details retrieved successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ActionDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '404':
          description: Action not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Actions
  /v1/actions/enter:
    post:
      operationId: ActionsController_enterYield
      summary: Enter a yield
      description: >-
        Generate the transactions needed to enter a yield position with the
        provided parameters.
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateActionDto'
      responses:
        '201':
          description: Returns action with array of transactions to execute
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ActionDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '403':
          description: Access denied due to geolocation restrictions
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Access denied from US (US-CA)
                  error:
                    type: string
                    example: Forbidden
                  statusCode:
                    type: number
                    example: 403
        '404':
          description: Yield not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Actions
  /v1/actions/exit:
    post:
      operationId: ActionsController_exitYield
      summary: Exit a yield
      description: >-
        Generate the transactions needed to exit a yield position with the
        provided parameters.
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateActionDto'
      responses:
        '201':
          description: Returns action with array of transactions to execute
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ActionDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '403':
          description: Access denied due to geolocation restrictions
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Access denied from US (US-CA)
                  error:
                    type: string
                    example: Forbidden
                  statusCode:
                    type: number
                    example: 403
        '404':
          description: Yield not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Actions
  /v1/actions/manage:
    post:
      operationId: ActionsController_manageYield
      summary: Manage a yield
      description: >-
        Generate the transactions needed to perform management actions on a
        yield position.
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateManageActionDto'
      responses:
        '201':
          description: Returns action with array of transactions to execute
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ActionDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '403':
          description: Access denied due to geolocation restrictions
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Access denied from US (US-CA)
                  error:
                    type: string
                    example: Forbidden
                  statusCode:
                    type: number
                    example: 403
        '404':
          description: Yield not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Actions
  /v1/transactions/{transactionId}/submit-hash:
    put:
      operationId: TransactionsController_submitTransactionHash
      summary: Submit transaction hash
      description: >-
        Submit the transaction hash after broadcasting a transaction to the
        blockchain. This updates the transaction status and enables tracking.
      parameters:
        - name: transactionId
          required: true
          in: path
          description: The unique identifier of the transaction
          example: 21f5fd15-cf80-4b9a-804f-062c40dc3740
          schema: {}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SubmitHashDto'
      responses:
        '200':
          description: Transaction successfully updated with hash
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TransactionDto'
        '400':
          description: Invalid transaction hash format
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '404':
          description: Transaction not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Actions
  /v1/transactions/{transactionId}/submit:
    post:
      operationId: TransactionsController_submitTransaction
      summary: Submit transaction
      description: Submit the transaction to the blockchain.
      parameters:
        - name: transactionId
          required: true
          in: path
          description: The unique identifier of the transaction
          example: 21f5fd15-cf80-4b9a-804f-062c40dc3740
          schema: {}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SubmitTransactionDto'
      responses:
        '200':
          description: Transaction successfully submitted
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TransactionDto'
        '400':
          description: Invalid transaction format
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '404':
          description: Transaction not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Actions
  /v1/transactions/{transactionId}:
    get:
      operationId: TransactionsController_getTransaction
      summary: Get transaction details
      description: >-
        Retrieve detailed information about a specific transaction including
        current status, hash, and execution details.
      parameters:
        - name: transactionId
          required: true
          in: path
          description: The unique identifier of the transaction
          example: 21f5fd15-cf80-4b9a-804f-062c40dc3740
          schema: {}
      responses:
        '200':
          description: Transaction details retrieved successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TransactionDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '404':
          description: Transaction not found with the specified ID
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Actions
  /v1/networks:
    get:
      operationId: NetworksController_getNetworks
      summary: List all available networks
      description: >-
        Retrieve a list of all supported networks that can be used for filtering
        yields and other operations.
      parameters: []
      responses:
        '200':
          description: Returns a list of all available networks
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/NetworkDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Discovery
  /v1/providers:
    get:
      operationId: ProvidersController_getProviders
      summary: Get all providers
      description: >-
        Returns a paginated list of all providers, including both protocol and
        validator providers.
      parameters:
        - name: offset
          required: false
          in: query
          description: Offset for pagination
          example: 0
          schema:
            minimum: 0
            default: 0
            type: number
        - name: limit
          required: false
          in: query
          description: Number of items per page
          example: 20
          schema:
            minimum: 1
            maximum: 100
            default: 20
            type: number
      responses:
        '200':
          description: List of providers
          content:
            application/json:
              schema:
                allOf:
                  - $ref: '#/components/schemas/PaginatedResponseDto'
                  - properties:
                      items:
                        type: array
                        items:
                          $ref: '#/components/schemas/ProviderDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Discovery
  /v1/providers/{providerId}:
    get:
      operationId: ProvidersController_getProvider
      summary: Get provider by ID
      description: Returns detailed information about a specific provider.
      parameters:
        - name: providerId
          required: true
          in: path
          schema:
            type: string
      responses:
        '200':
          description: Provider details
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProviderDto'
        '400':
          description: Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Validation failed
                  error:
                    type: string
                    example: Bad Request
                  statusCode:
                    type: number
                    example: 400
        '401':
          description: Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Invalid API key
                  error:
                    type: string
                    example: Unauthorized
                  statusCode:
                    type: number
                    example: 401
        '429':
          description: Rate limit exceeded
          headers:
            x-ratelimit-limit:
              description: Request limit per window
              schema:
                type: string
            x-ratelimit-remaining:
              description: Remaining requests (will be 0)
              schema:
                type: string
            x-ratelimit-reset:
              description: Unix timestamp when window resets
              schema:
                type: string
            retry-after:
              description: Seconds to wait before retrying
              schema:
                type: string
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Rate limit exceeded
                  error:
                    type: string
                    example: Too Many Requests
                  statusCode:
                    type: number
                    example: 429
                  retryAfter:
                    type: number
                    example: 30
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: Internal server error
                  error:
                    type: string
                    example: Internal Server Error
                  statusCode:
                    type: number
                    example: 500
      security:
        - ApiKey: []
      tags:
        - Discovery
  /health:
    get:
      operationId: HealthController_health
      summary: Health check
      description: Get the health status of the yield API with current timestamp
      parameters: []
      responses:
        '200':
          description: Health check status with timestamp
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/HealthStatusDto'
      tags:
        - Health
info:
  title: Yield.xyz API
  description: API Documentation
  version: '1.0'
  contact: {}
tags:
  - name: Discovery
    description: Browse and discover yield opportunities, networks, and providers
  - name: Portfolio
    description: User-specific balances, activity, and rewards
  - name: Actions
    description: Generate transactions to enter, exit, and manage yields
servers:
  - url: https://api.yield.xyz
    description: Production environment
components:
  securitySchemes:
    ApiKey:
      type: apiKey
      in: header
      name: x-api-key
  schemas:
    TokenDto:
      type: object
      properties:
        symbol:
          type: string
          description: Token symbol
          example: ETH
        name:
          type: string
          description: Token name
          example: Ethereum
        decimals:
          type: number
          description: Token decimal places
          example: 18
        network:
          type: string
          description: Token network
          enum:
            - ethereum
            - ethereum-goerli
            - ethereum-holesky
            - ethereum-sepolia
            - ethereum-hoodi
            - arbitrum
            - base
            - base-sepolia
            - gnosis
            - optimism
            - polygon
            - polygon-amoy
            - starknet
            - zksync
            - linea
            - unichain
            - monad-testnet
            - monad
            - avalanche-c
            - avalanche-c-atomic
            - avalanche-p
            - binance
            - celo
            - fantom
            - harmony
            - moonriver
            - okc
            - viction
            - core
            - sonic
            - plasma
            - katana
            - hyperevm
            - agoric
            - akash
            - axelar
            - band-protocol
            - bitsong
            - canto
            - chihuahua
            - comdex
            - coreum
            - cosmos
            - crescent
            - cronos
            - cudos
            - desmos
            - dydx
            - evmos
            - fetch-ai
            - gravity-bridge
            - injective
            - irisnet
            - juno
            - kava
            - ki-network
            - mars-protocol
            - nym
            - okex-chain
            - onomy
            - osmosis
            - persistence
            - quicksilver
            - regen
            - secret
            - sentinel
            - sommelier
            - stafi
            - stargaze
            - stride
            - teritori
            - tgrade
            - umee
            - sei
            - mantra
            - celestia
            - saga
            - zetachain
            - dymension
            - humansai
            - neutron
            - polkadot
            - kusama
            - westend
            - bittensor
            - aptos
            - binancebeacon
            - cardano
            - near
            - solana
            - solana-devnet
            - stellar
            - stellar-testnet
            - sui
            - tezos
            - tron
            - ton
            - ton-testnet
            - hyperliquid
          example: Ethereum
        address:
          type: string
          description: Token address (if applicable)
          example: 0x...
        logoURI:
          type: string
          description: Token logo URI
          example: https://...
        isPoints:
          type: boolean
          description: Token is points
          example: true
        coinGeckoId:
          type: string
          description: Token CoinGecko ID
          example: ethereum
      required:
        - symbol
        - name
        - decimals
        - network
    RewardDto:
      type: object
      properties:
        rate:
          type: number
          description: Reward rate as a decimal (e.g. 0.04 = 4%)
          example: 0.04
        rateType:
          type: string
          description: Whether this rate is APR or APY
          example: APR
        token:
          description: Token received as reward
          allOf:
            - $ref: '#/components/schemas/TokenDto'
        yieldSource:
          type: string
          description: Structured source of yield (e.g. staking, protocol incentive)
          enum:
            - staking
            - restaking
            - protocol_incentive
            - points
            - lending_interest
            - mev
            - real_world_asset_yield
            - vault
          example: protocol_incentive
        description:
          type: string
          description: Optional human-readable description of this reward
          example: LDO distributed to incentivize stETH adoption via Lido Boost
      required:
        - rate
        - rateType
        - token
        - yieldSource
    RewardRateDto:
      type: object
      properties:
        total:
          type: number
          description: Estimated reward rate across all sources (e.g. staking, points)
          example: 6.5
        rateType:
          type: string
          description: Whether this reward rate is APR or APY
          example: APR
        components:
          description: Breakdown of reward rates by source
          type: array
          items:
            $ref: '#/components/schemas/RewardDto'
      required:
        - total
        - rateType
        - components
    YieldStatisticsDto:
      type: object
      properties:
        tvlUsd:
          type: string
          description: Total value locked in USD
          example: 1,200,000
          nullable: true
        tvl:
          type: string
          description: Total value locked in primary underlying token
          example: '500.25'
          nullable: true
        tvlRaw:
          type: string
          description: Raw total value locked (full precision)
          example: '500250000000000000000'
          nullable: true
        uniqueUsers:
          type: number
          description: Number of users with active positions in the yield
          example: 348
          nullable: true
        averagePositionSizeUsd:
          type: string
          description: Average position size in USD
          example: 3,448.27
          nullable: true
        averagePositionSize:
          type: string
          description: Average position size in primary underlying token
          example: '1.44'
          nullable: true
    YieldRiskExponentialDto:
      type: object
      properties:
        poolRating:
          type: object
          description: Exponential pool rating
        poolScore:
          type: object
          description: Exponential pool score (1-5)
        ratingDescription:
          type: object
          description: Exponential rating description
        url:
          type: object
          description: Exponential pool URL
    YieldRiskCredoraDto:
      type: object
      properties:
        rating:
          type: object
          description: Credora rating
        score:
          type: object
          description: Credora score (1-5)
        psl:
          type: object
          description: Probability of Significant Loss (annualized)
        publishDate:
          type: object
          description: Credora publish date
        curator:
          type: object
          description: Credora curator name
    YieldRiskDto:
      type: object
      properties:
        updatedAt:
          type: string
          description: Risk data last update timestamp
        exponentialFi:
          $ref: '#/components/schemas/YieldRiskExponentialDto'
        credora:
          $ref: '#/components/schemas/YieldRiskCredoraDto'
      required:
        - updatedAt
    YieldStatusDto:
      type: object
      properties:
        enter:
          type: boolean
          description: Whether the user can currently enter this yield
          example: true
        exit:
          type: boolean
          description: Whether the user can currently exit this yield
          example: true
      required:
        - enter
        - exit
    ERCStandards:
      type: string
      description: Supported standards for this yield
      enum:
        - ERC20
        - ERC4626
        - ERC721
        - ERC1155
    YieldMetadataDto:
      type: object
      properties:
        name:
          type: string
          description: Display name of the yield opportunity
          example: Lido Staking
        logoURI:
          type: string
          description: Yield opportunity logo URI
          example: https://lido.fi/logo.png
        description:
          type: string
          description: >-
            Markdown-supported short description of this yield opportunity,
            including where rewards come from.
          example: >-
            Stake ETH with Lido to earn auto-compounding validator rewards via
            stETH.
        documentation:
          type: string
          description: Link to documentation or integration guide
          example: https://docs.lido.fi
        underMaintenance:
          type: boolean
          description: Whether this yield is currently under maintenance
          example: false
        deprecated:
          type: boolean
          description: Whether this yield is deprecated and will be discontinued
          example: false
        supportedStandards:
          type: array
          items:
            $ref: '#/components/schemas/ERCStandards'
      required:
        - name
        - logoURI
        - description
        - documentation
        - underMaintenance
        - deprecated
        - supportedStandards
    YieldType:
      type: string
      description: Type of yield mechanism (staking, restaking, LP, vault, etc.)
      enum:
        - staking
        - restaking
        - lending
        - vault
        - fixed_yield
        - real_world_asset
        - concentrated_liquidity_pool
        - liquidity_pool
    RewardSchedule:
      type: string
      description: How often rewards are distributed (e.g. continuously, epoch-based)
      enum:
        - block
        - hour
        - day
        - week
        - month
        - era
        - epoch
        - campaign
    RewardClaiming:
      type: string
      description: 'How rewards are claimed: auto, manual, or mixed'
      enum:
        - auto
        - manual
    TimePeriodDto:
      type: object
      properties:
        seconds:
          type: number
          description: Duration in seconds
          example: 86400
      required:
        - seconds
    YieldFeeDto:
      type: object
      properties:
        deposit:
          type: string
          description: Deposit fee percentage
          example: '0.00'
        withdrawal:
          type: string
          description: Withdrawal fee percentage
          example: '0.00'
        management:
          type: string
          description: Management fee percentage (annual)
          example: '2.00'
        performance:
          type: string
          description: Performance fee percentage
          example: '20.00'
    YieldEntryLimitsDto:
      type: object
      properties:
        minimum:
          type: string
          description: >-
            Minimum amount required to enter this yield in token units (null if
            no minimum)
          example: '0.01'
          nullable: true
        maximum:
          type: string
          description: >-
            Maximum amount allowed to enter this yield in token units (null if
            no limit)
          example: '1000.0'
          nullable: true
      required:
        - minimum
        - maximum
    ArgumentFieldDto:
      type: object
      properties:
        name:
          type: string
          description: Field name
          enum:
            - amount
            - amounts
            - validatorAddress
            - validatorAddresses
            - receiverAddress
            - providerId
            - duration
            - inputToken
            - inputTokenNetwork
            - outputToken
            - outputTokenNetwork
            - subnetId
            - tronResource
            - feeConfigurationId
            - cosmosPubKey
            - tezosPubKey
            - cAddressBech
            - pAddressBech
            - executionMode
            - ledgerWalletApiCompatible
            - useMaxAmount
            - useInstantExecution
            - rangeMin
            - rangeMax
            - percentage
            - tokenId
          example: amount
        type:
          type: string
          description: Field type
          example: string
          enum:
            - string
            - number
            - address
            - enum
            - boolean
        label:
          type: string
          description: Field label
          example: Amount to Enter
        description:
          type: string
          description: Field description
        required:
          type: boolean
          description: Whether the field is required
          example: true
        options:
          description: Options for enum fields
          example:
            - individual
            - batched
          type: array
          items:
            type: string
        optionsRef:
          type: string
          description: Reference to API endpoint that provides options dynamically
          example: /api/v1/validators?integrationId=eth-lido
        default:
          type: object
          description: Default value for the field
        placeholder:
          type: string
          description: Placeholder text for the field
        minimum:
          type: string
          description: Minimum allowed value for number fields (null if no minimum)
          example: '1.0'
          nullable: true
        maximum:
          type: string
          description: Maximum allowed value for number fields (null if no maximum)
          example: '100.0'
          nullable: true
        isArray:
          type: boolean
          description: Whether the field is an array
          example: false
      required:
        - name
        - type
        - label
    ArgumentSchemaDto:
      type: object
      properties:
        fields:
          description: List of argument fields
          type: array
          items:
            $ref: '#/components/schemas/ArgumentFieldDto'
        notes:
          type: string
          description: Notes or instructions for these arguments
      required:
        - fields
    YieldMechanicsArgumentsDto:
      type: object
      properties:
        enter:
          $ref: '#/components/schemas/ArgumentSchemaDto'
        exit:
          $ref: '#/components/schemas/ArgumentSchemaDto'
        manage:
          type: object
          description: >-
            Manage action schemas. Each yield supports different ActionTypes
            (CLAIM_UNSTAKED, CLAIM_REWARDS, etc.). Keys are ActionTypes enum
            values.
          additionalProperties:
            $ref: '#/components/schemas/ArgumentSchemaDto'
        balance:
          description: >-
            Arguments for the balances endpoint (e.g., alternative addresses,
            chain-specific fields)
          allOf:
            - $ref: '#/components/schemas/ArgumentSchemaDto'
    PossibleFeeTakingMechanismsDto:
      type: object
      properties:
        depositFee:
          type: boolean
          description: User can take (earn) a deposit fee
          example: false
        managementFee:
          type: boolean
          description: User can take (earn) a management fee
          example: false
        performanceFee:
          type: boolean
          description: User can take (earn) a performance fee
          example: false
        validatorRebates:
          type: boolean
          description: User can take (earn) validator rebates
          example: false
      required:
        - depositFee
        - managementFee
        - performanceFee
        - validatorRebates
    YieldMechanicsDto:
      type: object
      properties:
        type:
          $ref: '#/components/schemas/YieldType'
        requiresValidatorSelection:
          type: boolean
          description: Indicates whether this yield requires validator selection
          example: true
        rewardSchedule:
          $ref: '#/components/schemas/RewardSchedule'
        rewardClaiming:
          $ref: '#/components/schemas/RewardClaiming'
        gasFeeToken:
          description: Token used for gas fees (typically native)
          allOf:
            - $ref: '#/components/schemas/TokenDto'
        lockupPeriod:
          description: Lockup period - minimum time before exit can be initiated
          allOf:
            - $ref: '#/components/schemas/TimePeriodDto'
        cooldownPeriod:
          description: Cooldown period required before exit is allowed
          allOf:
            - $ref: '#/components/schemas/TimePeriodDto'
        warmupPeriod:
          description: Warmup period before rewards start accruing
          allOf:
            - $ref: '#/components/schemas/TimePeriodDto'
        fee:
          description: >-
            Fees charged to the user for this yield (e.g., deposit, management,
            performance).
          allOf:
            - $ref: '#/components/schemas/YieldFeeDto'
        entryLimits:
          description: Entry amount limits for this yield
          allOf:
            - $ref: '#/components/schemas/YieldEntryLimitsDto'
        supportsLedgerWalletApi:
          type: boolean
          description: Supports Ledger Wallet API (connect via Ledger Live)
        extraTransactionFormatsSupported:
          type: array
          description: Additional transaction formats supported (e.g. safe, batch)
          items:
            type: string
            enum:
              - raw
              - default
        arguments:
          description: Arguments required for each action (enter, exit, manage, etc.)
          allOf:
            - $ref: '#/components/schemas/YieldMechanicsArgumentsDto'
        possibleFeeTakingMechanisms:
          description: >-
            Possible fee-taking mechanisms for the user or integrator (i.e.,
            what fees the user/integrator can potentially earn from this yield).
          allOf:
            - $ref: '#/components/schemas/PossibleFeeTakingMechanismsDto'
      required:
        - type
        - rewardSchedule
        - rewardClaiming
        - gasFeeToken
    PricePerShareStateDto:
      type: object
      properties:
        price:
          type: number
          description: >-
            Price per share for the yield (e.g., LP token price, vault share
            price)
          example: 1.05
        shareToken:
          description: Share token (the token you own shares of)
          allOf:
            - $ref: '#/components/schemas/TokenDto'
        quoteToken:
          description: Quote token (the token the price is denominated in)
          allOf:
            - $ref: '#/components/schemas/TokenDto'
      required:
        - price
        - shareToken
        - quoteToken
    ConcentratedLiquidityPoolStateDto:
      type: object
      properties:
        baseApr:
          type: number
          description: Full-range trading APR (24h or rolling)
          example: 0.12
        price:
          type: number
          description: Current mid-price from the AMM (token1 per token0)
          example: 3950.42
        tickSpacing:
          type: number
          description: Tick spacing required so UI can snap ranges
          example: 50
        minTick:
          type: number
          description: Minimum tick bound for the pool
          example: -887272
        maxTick:
          type: number
          description: Maximum tick bound for the pool
          example: 887272
        volume24hUsd:
          type: number
          description: 24-hour trading volume in USD
          example: 149550871.99
          nullable: true
        fee24hUsd:
          type: number
          description: 24-hour fees earned by LPs in USD
          example: 14955.09
          nullable: true
        tvlUsd:
          type: number
          description: Total value locked in USD
          example: 9213550.2
          nullable: true
        feeTier:
          type: number
          description: Pool fee tier as a decimal (e.g., 0.0005 for 0.05%)
          example: 0.0005
        baseToken:
          description: Base token (token0)
          allOf:
            - $ref: '#/components/schemas/TokenDto'
        quoteToken:
          description: Quote token (token1)
          allOf:
            - $ref: '#/components/schemas/TokenDto'
      required:
        - baseApr
        - price
        - tickSpacing
        - minTick
        - maxTick
        - volume24hUsd
        - fee24hUsd
        - tvlUsd
        - feeTier
        - baseToken
        - quoteToken
    CapacityDto:
      type: object
      properties:
        current:
          type: string
          description: Current total assets in the yield
        max:
          type: string
          nullable: true
          description: Maximum capacity of the yield
        remaining:
          type: string
          nullable: true
          description: Remaining capacity available for deposits
      required:
        - current
    AllocationRewardRateDto:
      type: object
      properties:
        total:
          type: number
          description: Total reward rate
          example: 5.25
        rateType:
          type: string
          description: Whether this rate is APR or APY
          example: APY
      required:
        - total
        - rateType
    AllocationDto:
      type: object
      properties:
        address:
          type: string
          description: Contract address of the underlying strategy
          example: '0x1234567890abcdef1234567890abcdef12345678'
        network:
          type: string
          description: Network the underlying strategy is on
          enum:
            - ethereum
            - ethereum-goerli
            - ethereum-holesky
            - ethereum-sepolia
            - ethereum-hoodi
            - arbitrum
            - base
            - base-sepolia
            - gnosis
            - optimism
            - polygon
            - polygon-amoy
            - starknet
            - zksync
            - linea
            - unichain
            - monad-testnet
            - monad
            - avalanche-c
            - avalanche-c-atomic
            - avalanche-p
            - binance
            - celo
            - fantom
            - harmony
            - moonriver
            - okc
            - viction
            - core
            - sonic
            - plasma
            - katana
            - hyperevm
            - agoric
            - akash
            - axelar
            - band-protocol
            - bitsong
            - canto
            - chihuahua
            - comdex
            - coreum
            - cosmos
            - crescent
            - cronos
            - cudos
            - desmos
            - dydx
            - evmos
            - fetch-ai
            - gravity-bridge
            - injective
            - irisnet
            - juno
            - kava
            - ki-network
            - mars-protocol
            - nym
            - okex-chain
            - onomy
            - osmosis
            - persistence
            - quicksilver
            - regen
            - secret
            - sentinel
            - sommelier
            - stafi
            - stargaze
            - stride
            - teritori
            - tgrade
            - umee
            - sei
            - mantra
            - celestia
            - saga
            - zetachain
            - dymension
            - humansai
            - neutron
            - polkadot
            - kusama
            - westend
            - bittensor
            - aptos
            - binancebeacon
            - cardano
            - near
            - solana
            - solana-devnet
            - stellar
            - stellar-testnet
            - sui
            - tezos
            - tron
            - ton
            - ton-testnet
            - hyperliquid
          example: base
        name:
          type: string
          description: Display name of the underlying strategy
          example: Morpho Moonwell USDC
        yieldId:
          type: string
          description: >-
            Yield ID if this strategy is supported as a separate yield
            opportunity
          example: base-usdc-morpho-moonwell-usdc
        providerId:
          type: string
          description: Provider ID for this strategy (e.g., morpho, aave, lido)
          example: morpho
        allocation:
          type: string
          description: Amount allocated to this strategy in input token units
          example: '50000.00'
        allocationUsd:
          type: string
          description: USD value of the allocation
          example: '50000.00'
          nullable: true
        weight:
          type: number
          description: Current weight of this strategy as a percentage (0-100)
          example: 50.5
        targetWeight:
          type: number
          description: Target weight of this strategy as a percentage (0-100)
          example: 50
        rewardRate:
          description: Reward rate of the underlying strategy
          nullable: true
          allOf:
            - $ref: '#/components/schemas/AllocationRewardRateDto'
        tvl:
          type: string
          description: Total value locked in the underlying strategy in input token units
          example: '500.25'
          nullable: true
        tvlUsd:
          type: string
          description: Total value locked in USD for the underlying strategy
          example: '10000000.00'
          nullable: true
        maxCapacity:
          type: string
          description: Maximum capacity of the underlying strategy
          example: '1000000.00'
          nullable: true
        remainingCapacity:
          type: string
          description: Remaining capacity in the underlying strategy
          example: '500000.00'
          nullable: true
      required:
        - address
        - network
        - name
        - allocation
        - allocationUsd
        - weight
        - targetWeight
        - rewardRate
        - tvl
        - tvlUsd
        - maxCapacity
        - remainingCapacity
    YieldStateDto:
      type: object
      properties:
        pricePerShareState:
          description: Price per share state metadata
          allOf:
            - $ref: '#/components/schemas/PricePerShareStateDto'
        concentratedLiquidityPoolState:
          description: Concentrated liquidity pool state metadata
          allOf:
            - $ref: '#/components/schemas/ConcentratedLiquidityPoolStateDto'
        capacityState:
          description: Capacity state metadata
          allOf:
            - $ref: '#/components/schemas/CapacityDto'
        allocations:
          description: >-
            Allocations to underlying strategies for vault yields (e.g., OAV,
            Morpho). Includes allocation, APY, TVL, and capacity per strategy.
          type: array
          items:
            $ref: '#/components/schemas/AllocationDto'
    YieldDto:
      type: object
      properties:
        id:
          type: string
          description: Unique identifier for this yield opportunity
          example: ethereum-eth-lido-staking
        network:
          type: string
          description: Network this yield opportunity is on
          enum:
            - ethereum
            - ethereum-goerli
            - ethereum-holesky
            - ethereum-sepolia
            - ethereum-hoodi
            - arbitrum
            - base
            - base-sepolia
            - gnosis
            - optimism
            - polygon
            - polygon-amoy
            - starknet
            - zksync
            - linea
            - unichain
            - monad-testnet
            - monad
            - avalanche-c
            - avalanche-c-atomic
            - avalanche-p
            - binance
            - celo
            - fantom
            - harmony
            - moonriver
            - okc
            - viction
            - core
            - sonic
            - plasma
            - katana
            - hyperevm
            - agoric
            - akash
            - axelar
            - band-protocol
            - bitsong
            - canto
            - chihuahua
            - comdex
            - coreum
            - cosmos
            - crescent
            - cronos
            - cudos
            - desmos
            - dydx
            - evmos
            - fetch-ai
            - gravity-bridge
            - injective
            - irisnet
            - juno
            - kava
            - ki-network
            - mars-protocol
            - nym
            - okex-chain
            - onomy
            - osmosis
            - persistence
            - quicksilver
            - regen
            - secret
            - sentinel
            - sommelier
            - stafi
            - stargaze
            - stride
            - teritori
            - tgrade
            - umee
            - sei
            - mantra
            - celestia
            - saga
            - zetachain
            - dymension
            - humansai
            - neutron
            - polkadot
            - kusama
            - westend
            - bittensor
            - aptos
            - binancebeacon
            - cardano
            - near
            - solana
            - solana-devnet
            - stellar
            - stellar-testnet
            - sui
            - tezos
            - tron
            - ton
            - ton-testnet
            - hyperliquid
        chainId:
          type: string
          description: EVM chain ID for this network (only for EVM networks)
          example: '1'
        inputTokens:
          description: Accepted input tokens (auto-converted as needed)
          type: array
          items:
            $ref: '#/components/schemas/TokenDto'
        outputToken:
          description: Token received from the protocol
          allOf:
            - $ref: '#/components/schemas/TokenDto'
        token:
          description: Canonical deposit token - used for balances
          allOf:
            - $ref: '#/components/schemas/TokenDto'
        tokens:
          description: Canonical deposit tokens - used for balances
          type: array
          items:
            $ref: '#/components/schemas/TokenDto'
        rewardRate:
          description: Total effective yield broken down by source and token.
          allOf:
            - $ref: '#/components/schemas/RewardRateDto'
        statistics:
          description: Key statistics and analytics for this yield opportunity
          allOf:
            - $ref: '#/components/schemas/YieldStatisticsDto'
        risk:
          description: Risk scores and provider ratings for this yield
          allOf:
            - $ref: '#/components/schemas/YieldRiskDto'
        status:
          description: Current availability of user actions like enter, exit, claim
          allOf:
            - $ref: '#/components/schemas/YieldStatusDto'
        metadata:
          description: >-
            Descriptive metadata including name, logo, description, and
            documentation
          allOf:
            - $ref: '#/components/schemas/YieldMetadataDto'
        mechanics:
          description: Operational mechanics including constraints, fees, and capabilities
          allOf:
            - $ref: '#/components/schemas/YieldMechanicsDto'
        providerId:
          type: string
          description: The provider ID this yield belongs to
          example: lido
        tags:
          description: Optional tags for filtering or categorization
          example:
            - restaking
            - ETH
            - LST
          type: array
          items:
            type: string
        state:
          description: >-
            Dynamic, real-time protocol-level state values that affect entering
            or exiting a yield (e.g., pool price, capacity, price per share,
            liquidity, queue depth)
          allOf:
            - $ref: '#/components/schemas/YieldStateDto'
      required:
        - id
        - network
        - inputTokens
        - token
        - tokens
        - rewardRate
        - status
        - metadata
        - mechanics
        - providerId
    BalanceType:
      type: string
      description: Type of balance
      enum:
        - active
        - entering
        - exiting
        - withdrawable
        - claimable
        - locked
    PendingActionDto:
      type: object
      properties:
        intent:
          type: string
          description: High-level action intent
          enum:
            - enter
            - manage
            - exit
          example: manage
        type:
          type: string
          description: Specific action type
          enum:
            - STAKE
            - UNSTAKE
            - CLAIM_REWARDS
            - RESTAKE_REWARDS
            - WITHDRAW
            - WITHDRAW_ALL
            - RESTAKE
            - CLAIM_UNSTAKED
            - UNLOCK_LOCKED
            - STAKE_LOCKED
            - VOTE
            - REVOKE
            - VOTE_LOCKED
            - REVOTE
            - REBOND
            - MIGRATE
            - VERIFY_WITHDRAW_CREDENTIALS
            - DELEGATE
          example: CLAIM_REWARDS
        passthrough:
          type: string
          description: >-
            Server-generated passthrough that must be included when executing
            the action
          example: eyJhZGRyZXNzZXMiOnsiYWRkcmVzcyI6ImNvc21vczF5ZXk...
        arguments:
          description: Argument schema required to execute this action
          nullable: true
          allOf:
            - $ref: '#/components/schemas/ArgumentSchemaDto'
        amount:
          type: string
          description: Amount involved in the action
          example: '0.1'
          nullable: true
      required:
        - intent
        - type
        - passthrough
    RevShareDetailsDto:
      type: object
      properties:
        minRevShare:
          type: number
          description: Minimum revenue share percentage (0-1)
          example: 0.3
        maxRevShare:
          type: number
          description: Maximum revenue share percentage (0-1)
          example: 0.7
      required:
        - minRevShare
        - maxRevShare
    RevShareTiersDto:
      type: object
      properties:
        trial:
          description: Trial tier revenue share details
          allOf:
            - $ref: '#/components/schemas/RevShareDetailsDto'
        standard:
          description: Standard tier revenue share details
          allOf:
            - $ref: '#/components/schemas/RevShareDetailsDto'
        pro:
          description: Pro tier revenue share details
          allOf:
            - $ref: '#/components/schemas/RevShareDetailsDto'
    ValidatorProviderDto:
      type: object
      properties:
        name:
          type: string
          description: Provider name
          example: Morpho
        id:
          type: string
          description: Provider ID
          example: morpho
        logoURI:
          type: string
          description: Provider logo URI
          example: https://morpho.xyz/logo.png
        description:
          type: string
          description: Short description of the provider
          example: A peer-to-peer DeFi lending protocol
        website:
          type: string
          description: Provider website
          example: https://morpho.xyz
        tvlUsd:
          type: object
          description: Total TVL across the entire provider in USD
          example: 10,200,000
          nullable: true
        type:
          type: string
          description: Type of provider (protocol or validator provider)
          enum:
            - protocol
            - validator_provider
          example: protocol
        references:
          description: Optional social/media references or audit links
          nullable: true
          type: array
          items:
            type: string
        rank:
          type: number
          description: Provider ranking (lower numbers indicate higher preference)
          example: 1
        preferred:
          type: boolean
          description: Whether this provider is marked as preferred
          example: true
        revshare:
          description: Revenue sharing details by tier
          example:
            standard:
              minRevShare: 0.3
              maxRevShare: 0.7
            pro:
              minRevShare: 0.4
              maxRevShare: 0.8
          allOf:
            - $ref: '#/components/schemas/RevShareTiersDto'
        uniqueId:
          type: string
          description: Provider ID (deprecated, use `id` instead)
          example: luganodes
          deprecated: true
        createdAt:
          format: date-time
          type: string
          description: Creation timestamp (deprecated)
          deprecated: true
        updatedAt:
          format: date-time
          type: string
          description: Last update timestamp (deprecated)
          deprecated: true
      required:
        - name
        - id
        - logoURI
        - description
        - website
        - tvlUsd
        - type
        - rank
        - preferred
    ValidatorDto:
      type: object
      properties:
        address:
          type: string
          description: Validator address or ID
          example: cosmosvaloper1abc...
        name:
          type: string
          description: Validator display name
          example: StakeKit Validator
        logoURI:
          type: string
          description: Validator logo URI
          example: https://stakekit.com/logo.png
        website:
          type: string
          description: Link to validator website
          example: https://stakekit.com
        rewardRate:
          description: >-
            Detailed reward rate breakdown by source (emissions, MEV, fees,
            etc.)
          example:
            total: 8.4
            rateType: APR
            components:
              - rate: 6.8
                rateType: APR
                token:
                  symbol: SOL
                  name: Solana
                yieldSource: staking
                description: Solana network inflation rewards
              - rate: 1.2
                rateType: APR
                token:
                  symbol: SOL
                  name: Solana
                yieldSource: validator_commission
                description: Transaction fees from processed transactions
              - rate: 0.4
                rateType: APR
                token:
                  symbol: SOL
                  name: Solana
                yieldSource: mev
                description: MEV from Jito block space auctions
          allOf:
            - $ref: '#/components/schemas/RewardRateDto'
        provider:
          description: Provider information for this validator
          allOf:
            - $ref: '#/components/schemas/ValidatorProviderDto'
        commission:
          type: number
          description: Commission rate charged by validator
          example: 0.05
        tvlUsd:
          type: string
          description: Total value locked with this validator in USD
          example: 18,340,000
        tvl:
          type: string
          description: Total value locked with this validator in native token
          example: '8250.45'
        tvlRaw:
          type: string
          description: Raw total value locked with this validator (full precision)
          example: '8250450000000000000000'
        votingPower:
          type: number
          description: Validator's voting power share (0–1)
          example: 0.013
        preferred:
          type: boolean
          description: Whether this validator is flagged as preferred
          example: true
        minimumStake:
          type: string
          description: Minimum stake allowed in native token
          example: '1.0'
        remainingPossibleStake:
          type: string
          description: Maximum available stake before hitting cap in native token
          example: 285,714.28
        remainingSlots:
          type: number
          description: Number of remaining nominator/delegator slots (for capped chains)
          example: 8
        nominatorCount:
          type: number
          description: Number of current nominators
          example: 321
        status:
          type: string
          description: Validator status description (active, jailed, unbonding, etc.)
          example: active
        providerId:
          type: string
          description: ID of the provider backing this validator
          example: provider-1
        pricePerShare:
          type: string
          description: Price per share of the validator
          example: '1.0'
        subnetId:
          type: number
          description: Subnet ID
          example: 1
        subnetName:
          type: string
          description: Subnet name
          example: Apex
        marketCap:
          type: string
          description: Market cap of the subnet
          example: '1000000'
        tokenSymbol:
          type: string
          description: Token symbol of the subnet
          example: α
      required:
        - address
    BalanceDto:
      type: object
      properties:
        address:
          type: string
          description: User wallet address that owns this balance
          example: 0x1234...
        type:
          $ref: '#/components/schemas/BalanceType'
        amount:
          type: string
          description: Balance amount in underlying token
          example: '2.625'
        amountRaw:
          type: string
          description: Raw balance amount (full precision)
          example: '2625000000000000000'
        date:
          format: date-time
          type: string
          description: Date relevant to this balance state
          nullable: true
          example: '2025-04-23T08:00:00Z'
        feeConfigurationId:
          type: string
          description: Fee configuration ID (if applicable)
          example: fee-config-1
        pendingActions:
          description: Pending actions for this balance
          type: array
          items:
            $ref: '#/components/schemas/PendingActionDto'
        token:
          description: Token used for balance amounts
          allOf:
            - $ref: '#/components/schemas/TokenDto'
        validator:
          description: Validator information (if applicable)
          nullable: true
          allOf:
            - $ref: '#/components/schemas/ValidatorDto'
        validators:
          description: >-
            Multiple validators information (when balance is distributed across
            multiple validators)
          nullable: true
          type: array
          items:
            $ref: '#/components/schemas/ValidatorDto'
        amountUsd:
          type: string
          description: Value of the balance in USD
          example: 2,500.00
          nullable: true
        isEarning:
          type: boolean
          description: Whether this balance is currently earning rewards
          example: true
        priceRange:
          type: object
          description: >-
            Price range for concentrated liquidity positions in
            tokens[1]/tokens[0] format (e.g., if tokens[0]=WETH and
            tokens[1]=USDC, then priceRange represents USDC/WETH)
          example:
            min: '2700'
            max: '3310'
        tokenId:
          type: string
          description: >-
            NFT token ID for liquidity positions (e.g., PancakeSwap V3 position
            NFT ID)
          example: '12345'
      required:
        - address
        - type
        - amount
        - amountRaw
        - pendingActions
        - token
        - isEarning
    YieldBalancesDto:
      type: object
      properties:
        yieldId:
          type: string
          description: Unique identifier of the yield
          example: ethereum-eth-lido-staking
        balances:
          description: List of balances for this yield
          type: array
          items:
            $ref: '#/components/schemas/BalanceDto'
        outputTokenBalance:
          description: Balance for the output token
          nullable: true
          allOf:
            - $ref: '#/components/schemas/BalanceDto'
      required:
        - yieldId
        - balances
    YieldErrorDto:
      type: object
      properties:
        yieldId:
          type: string
          description: Unique identifier of the yield that failed
          example: ethereum-compound-usdc
        error:
          type: string
          description: Error message describing what went wrong
          example: 'Failed to fetch data from blockchain: RPC timeout'
      required:
        - yieldId
        - error
    BalancesResponseDto:
      type: object
      properties:
        items:
          description: Successful yield balance results
          type: array
          items:
            $ref: '#/components/schemas/YieldBalancesDto'
        errors:
          description: Errors encountered while fetching balances
          type: array
          items:
            $ref: '#/components/schemas/YieldErrorDto'
      required:
        - items
        - errors
    Networks:
      type: string
      enum:
        - ethereum
        - ethereum-goerli
        - ethereum-holesky
        - ethereum-sepolia
        - ethereum-hoodi
        - arbitrum
        - base
        - base-sepolia
        - gnosis
        - optimism
        - polygon
        - polygon-amoy
        - starknet
        - zksync
        - linea
        - unichain
        - monad-testnet
        - monad
        - avalanche-c
        - avalanche-c-atomic
        - avalanche-p
        - binance
        - celo
        - fantom
        - harmony
        - moonriver
        - okc
        - viction
        - core
        - sonic
        - plasma
        - katana
        - hyperevm
        - agoric
        - akash
        - axelar
        - band-protocol
        - bitsong
        - canto
        - chihuahua
        - comdex
        - coreum
        - cosmos
        - crescent
        - cronos
        - cudos
        - desmos
        - dydx
        - evmos
        - fetch-ai
        - gravity-bridge
        - injective
        - irisnet
        - juno
        - kava
        - ki-network
        - mars-protocol
        - nym
        - okex-chain
        - onomy
        - osmosis
        - persistence
        - quicksilver
        - regen
        - secret
        - sentinel
        - sommelier
        - stafi
        - stargaze
        - stride
        - teritori
        - tgrade
        - umee
        - sei
        - mantra
        - celestia
        - saga
        - zetachain
        - dymension
        - humansai
        - neutron
        - polkadot
        - kusama
        - westend
        - bittensor
        - aptos
        - binancebeacon
        - cardano
        - near
        - solana
        - solana-devnet
        - stellar
        - stellar-testnet
        - sui
        - tezos
        - tron
        - ton
        - ton-testnet
        - hyperliquid
    GetBalancesArgumentsDto:
      type: object
      properties:
        cAddressBech:
          type: string
          description: Avalanche C-chain address
          example: 0x123...
        pAddressBech:
          type: string
          description: Avalanche P-chain address
          example: P-avax1...
    BalancesQueryDto:
      type: object
      properties:
        yieldId:
          type: string
          description: The unique identifier of the yield (optional for chain scanning)
          example: ethereum-eth-lido-staking
        address:
          type: string
          description: User wallet address to check balances for
          example: '0x742d35Cc6634C0532925a3b844Bc454e4438f44e'
        network:
          example: ethereum
          $ref: '#/components/schemas/Networks'
        arguments:
          description: Arguments for balance queries
          allOf:
            - $ref: '#/components/schemas/GetBalancesArgumentsDto'
      required:
        - address
        - network
    BalancesRequestDto:
      type: object
      properties:
        queries:
          description: Array of balance queries
          example:
            - yieldId: ethereum-eth-lido-staking
              address: '0x742d35Cc6634C0532925a3b844Bc454e4438f44e'
              network: ethereum
          type: array
          items:
            $ref: '#/components/schemas/BalancesQueryDto'
      required:
        - queries
    YieldBalancesRequestDto:
      type: object
      properties:
        address:
          type: string
          description: User wallet address to check balances for
          example: '0x742d35Cc6634C0532925a3b844Bc454e4438f44e'
        arguments:
          description: Optional arguments for advanced or protocol-specific balance queries
          allOf:
            - $ref: '#/components/schemas/GetBalancesArgumentsDto'
      required:
        - address
    ValidatorQueryDto:
      type: object
      properties:
        offset:
          type: number
          description: Offset for pagination
          default: 0
          minimum: 0
          example: 0
        limit:
          type: number
          description: Maximum number of items to return
          default: 20
          minimum: 1
          maximum: 100
          example: 20
        name:
          type: string
          description: Filter by validator name (case-insensitive, partial match)
        address:
          type: string
          description: Filter by validator address
        provider:
          type: string
          description: Filter by provider ID
        status:
          type: string
          description: Filter by validator status
        preferred:
          type: boolean
          description: Filter by preferred flag
    TransactionDto:
      type: object
      properties:
        id:
          type: string
          description: Unique transaction identifier
          example: tx_123abc
        title:
          type: string
          description: Display title for the transaction
          example: Approve USDC
        network:
          type: string
          description: Network this transaction is for
          enum:
            - ethereum
            - ethereum-goerli
            - ethereum-holesky
            - ethereum-sepolia
            - ethereum-hoodi
            - arbitrum
            - base
            - base-sepolia
            - gnosis
            - optimism
            - polygon
            - polygon-amoy
            - starknet
            - zksync
            - linea
            - unichain
            - monad-testnet
            - monad
            - avalanche-c
            - avalanche-c-atomic
            - avalanche-p
            - binance
            - celo
            - fantom
            - harmony
            - moonriver
            - okc
            - viction
            - core
            - sonic
            - plasma
            - katana
            - hyperevm
            - agoric
            - akash
            - axelar
            - band-protocol
            - bitsong
            - canto
            - chihuahua
            - comdex
            - coreum
            - cosmos
            - crescent
            - cronos
            - cudos
            - desmos
            - dydx
            - evmos
            - fetch-ai
            - gravity-bridge
            - injective
            - irisnet
            - juno
            - kava
            - ki-network
            - mars-protocol
            - nym
            - okex-chain
            - onomy
            - osmosis
            - persistence
            - quicksilver
            - regen
            - secret
            - sentinel
            - sommelier
            - stafi
            - stargaze
            - stride
            - teritori
            - tgrade
            - umee
            - sei
            - mantra
            - celestia
            - saga
            - zetachain
            - dymension
            - humansai
            - neutron
            - polkadot
            - kusama
            - westend
            - bittensor
            - aptos
            - binancebeacon
            - cardano
            - near
            - solana
            - solana-devnet
            - stellar
            - stellar-testnet
            - sui
            - tezos
            - tron
            - ton
            - ton-testnet
            - hyperliquid
          example: ethereum
        status:
          type: string
          description: Current status of the transaction
          enum:
            - NOT_FOUND
            - CREATED
            - BLOCKED
            - WAITING_FOR_SIGNATURE
            - SIGNED
            - BROADCASTED
            - PENDING
            - CONFIRMED
            - FAILED
            - SKIPPED
          example: PENDING
        type:
          type: string
          description: Type of transaction operation
          enum:
            - SWAP
            - DEPOSIT
            - APPROVAL
            - STAKE
            - CLAIM_UNSTAKED
            - CLAIM_REWARDS
            - RESTAKE_REWARDS
            - UNSTAKE
            - SPLIT
            - MERGE
            - LOCK
            - UNLOCK
            - SUPPLY
            - ADD_LIQUIDITY
            - REMOVE_LIQUIDITY
            - BRIDGE
            - VOTE
            - REVOKE
            - RESTAKE
            - REBOND
            - WITHDRAW
            - WITHDRAW_ALL
            - CREATE_ACCOUNT
            - REVEAL
            - MIGRATE
            - DELEGATE
            - UNDELEGATE
            - UTXO_P_TO_C_IMPORT
            - UTXO_C_TO_P_IMPORT
            - WRAP
            - UNWRAP
            - UNFREEZE_LEGACY
            - UNFREEZE_LEGACY_BANDWIDTH
            - UNFREEZE_LEGACY_ENERGY
            - UNFREEZE_BANDWIDTH
            - UNFREEZE_ENERGY
            - FREEZE_BANDWIDTH
            - FREEZE_ENERGY
            - UNDELEGATE_BANDWIDTH
            - UNDELEGATE_ENERGY
            - P2P_NODE_REQUEST
            - CREATE_EIGENPOD
            - VERIFY_WITHDRAW_CREDENTIALS
            - START_CHECKPOINT
            - VERIFY_CHECKPOINT_PROOFS
            - QUEUE_WITHDRAWALS
            - COMPLETE_QUEUED_WITHDRAWALS
            - LZ_DEPOSIT
            - LZ_WITHDRAW
            - LUGANODES_PROVISION
            - LUGANODES_EXIT_REQUEST
            - INFSTONES_PROVISION
            - INFSTONES_EXIT_REQUEST
            - INFSTONES_CLAIM_REQUEST
          example: STAKE
        hash:
          type: string
          description: Transaction hash (available after broadcast)
          nullable: true
          example: 0x1234567890abcdef...
        createdAt:
          format: date-time
          type: string
          description: When the transaction was created
        broadcastedAt:
          format: date-time
          type: string
          description: When the transaction was broadcasted to the network
          nullable: true
        signedTransaction:
          type: string
          description: Signed transaction data (ready for broadcast)
          nullable: true
        unsignedTransaction:
          description: The unsigned transaction data to be signed by the wallet
          oneOf:
            - type: string
              description: Serialized transaction data
            - type: object
              description: Transaction object (for non-EVM chains)
          nullable: true
          example: >-
            0x02f87082012a022f2f83018000947a250d5630b4cf539739df2c5dacb4c659f2488d880de0b6b3a764000080c080a0ef0de6c7b46fc75dd6cb86dccc3cfd731c2bdf6f3d736557240c3646c6fe01a6a07cd60b58dfe01847249dfdd7950ba0d045dded5bbe410b07a015a0ed34e5e00d
        annotatedTransaction:
          type: object
          description: Human-readable breakdown of the transaction for display purposes
          nullable: true
          example:
            method: stake
            inputs:
              amount: '1000000000000000000'
        structuredTransaction:
          type: object
          description: Detailed transaction data for client-side validation or simulation
          nullable: true
        stepIndex:
          type: number
          description: Zero-based index of the step in the action flow
          example: 0
        description:
          type: string
          description: User-friendly description of what this transaction does
          example: Approve USDC for staking
        error:
          type: string
          description: Error message if the transaction failed
          nullable: true
        gasEstimate:
          type: string
          description: Estimated gas cost for the transaction
          example: '21000'
        explorerUrl:
          type: string
          description: Link to the blockchain explorer for this transaction
          nullable: true
          example: https://etherscan.io/tx/0x1234...
        isMessage:
          type: boolean
          description: Whether this transaction is a message rather than a value transfer
          example: false
      required:
        - id
        - title
        - network
        - status
        - type
        - hash
        - createdAt
        - broadcastedAt
        - signedTransaction
        - unsignedTransaction
    ActionArgumentsDto:
      type: object
      properties:
        amount:
          type: string
          description: Amount to stake/unstake
          example: '1000000000000000000'
        amounts:
          description: Amounts to stake/unstake
          example:
            - '1000000000000000000'
            - '2000000000000000000'
          type: array
          items:
            type: string
        validatorAddress:
          type: string
          description: Validator address for single validator selection
          example: cosmosvaloper1...
        validatorAddresses:
          description: Multiple validator addresses
          example:
            - cosmosvaloper1...
            - cosmosvaloper2...
          type: array
          items:
            type: string
        providerId:
          type: string
          description: Provider ID for Ethereum native staking
          example: kiln
        duration:
          type: number
          description: Duration for Avalanche native staking (in seconds)
          example: 1209600
        inputToken:
          type: string
          description: >-
            Token for deposits. Use "0x" for native token or provide the token
            address. For cross-chain deposits, also provide inputTokenNetwork.
          example: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48'
        inputTokenNetwork:
          type: string
          description: >-
            Network for the input token. Required for cross-chain deposits when
            the token is on a different network than the vault.
          enum:
            - ethereum
            - ethereum-goerli
            - ethereum-holesky
            - ethereum-sepolia
            - ethereum-hoodi
            - arbitrum
            - base
            - base-sepolia
            - gnosis
            - optimism
            - polygon
            - polygon-amoy
            - starknet
            - zksync
            - linea
            - unichain
            - monad-testnet
            - monad
            - avalanche-c
            - avalanche-c-atomic
            - avalanche-p
            - binance
            - celo
            - fantom
            - harmony
            - moonriver
            - okc
            - viction
            - core
            - sonic
            - plasma
            - katana
            - hyperevm
            - agoric
            - akash
            - axelar
            - band-protocol
            - bitsong
            - canto
            - chihuahua
            - comdex
            - coreum
            - cosmos
            - crescent
            - cronos
            - cudos
            - desmos
            - dydx
            - evmos
            - fetch-ai
            - gravity-bridge
            - injective
            - irisnet
            - juno
            - kava
            - ki-network
            - mars-protocol
            - nym
            - okex-chain
            - onomy
            - osmosis
            - persistence
            - quicksilver
            - regen
            - secret
            - sentinel
            - sommelier
            - stafi
            - stargaze
            - stride
            - teritori
            - tgrade
            - umee
            - sei
            - mantra
            - celestia
            - saga
            - zetachain
            - dymension
            - humansai
            - neutron
            - polkadot
            - kusama
            - westend
            - bittensor
            - aptos
            - binancebeacon
            - cardano
            - near
            - solana
            - solana-devnet
            - stellar
            - stellar-testnet
            - sui
            - tezos
            - tron
            - ton
            - ton-testnet
            - hyperliquid
        outputToken:
          type: string
          description: >-
            Token for withdrawals. Use "0x" for native token or provide the
            token address. For cross-chain withdrawals, also provide
            outputTokenNetwork.
          example: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48'
        outputTokenNetwork:
          type: string
          description: >-
            Network for the output token. Required for cross-chain withdrawals
            when the destination is on a different network than the vault.
          enum:
            - ethereum
            - ethereum-goerli
            - ethereum-holesky
            - ethereum-sepolia
            - ethereum-hoodi
            - arbitrum
            - base
            - base-sepolia
            - gnosis
            - optimism
            - polygon
            - polygon-amoy
            - starknet
            - zksync
            - linea
            - unichain
            - monad-testnet
            - monad
            - avalanche-c
            - avalanche-c-atomic
            - avalanche-p
            - binance
            - celo
            - fantom
            - harmony
            - moonriver
            - okc
            - viction
            - core
            - sonic
            - plasma
            - katana
            - hyperevm
            - agoric
            - akash
            - axelar
            - band-protocol
            - bitsong
            - canto
            - chihuahua
            - comdex
            - coreum
            - cosmos
            - crescent
            - cronos
            - cudos
            - desmos
            - dydx
            - evmos
            - fetch-ai
            - gravity-bridge
            - injective
            - irisnet
            - juno
            - kava
            - ki-network
            - mars-protocol
            - nym
            - okex-chain
            - onomy
            - osmosis
            - persistence
            - quicksilver
            - regen
            - secret
            - sentinel
            - sommelier
            - stafi
            - stargaze
            - stride
            - teritori
            - tgrade
            - umee
            - sei
            - mantra
            - celestia
            - saga
            - zetachain
            - dymension
            - humansai
            - neutron
            - polkadot
            - kusama
            - westend
            - bittensor
            - aptos
            - binancebeacon
            - cardano
            - near
            - solana
            - solana-devnet
            - stellar
            - stellar-testnet
            - sui
            - tezos
            - tron
            - ton
            - ton-testnet
            - hyperliquid
        subnetId:
          type: number
          description: Subnet ID for Bittensor staking
          example: 1
        tronResource:
          type: string
          description: Tron resource type for Tron staking
          enum:
            - BANDWIDTH
            - ENERGY
        feeConfigurationId:
          type: string
          description: Fee configuration ID for custom fee settings
          example: custom-fee-config-1
        cosmosPubKey:
          type: string
          description: Cosmos public key for Cosmos staking
          example: cosmospub1...
        tezosPubKey:
          type: string
          description: Tezos public key for Tezos staking
          example: edpk...
        cAddressBech:
          type: string
          description: Avalanche C-chain address
          example: 0x123...
        pAddressBech:
          type: string
          description: Avalanche P-chain address
          example: P-avax1...
        executionMode:
          type: string
          description: Transaction execution mode
          enum:
            - individual
            - batched
          example: individual
        ledgerWalletApiCompatible:
          type: boolean
          description: >-
            Transactions should have Ledger wallet API compatibility for
            hardware wallet users
          example: true
        useMaxAmount:
          type: boolean
          description: Use max amount for ERC4626 withdraw
          example: true
        useInstantExecution:
          type: boolean
          description: Use instant execution for exit (faster but may have fees)
          example: true
        rangeMin:
          type: string
          description: >-
            Minimum price bound for concentrated liquidity pools (as decimal
            string). Must be non-negative (can be 0) and less than rangeMax.
          example: '0.0'
        rangeMax:
          type: string
          description: >-
            Maximum price bound for concentrated liquidity pools (as decimal
            string). Must be positive and greater than rangeMin.
          example: '1.0'
        percentage:
          type: number
          description: >-
            Percentage of liquidity to exit (0-100). Required for partial exits
            from liquidity positions.
          example: 50
          minimum: 0
          maximum: 100
        tokenId:
          type: string
          description: >-
            NFT token ID for concentrated liquidity positions. Required for
            exiting specific positions.
          example: '12345'
    ActionDto:
      type: object
      properties:
        id:
          type: string
          description: Unique action identifier
          example: action_123abc
        intent:
          type: string
          description: High-level action intent
          enum:
            - enter
            - manage
            - exit
          example: manage
        type:
          type: string
          description: Specific action type
          enum:
            - STAKE
            - UNSTAKE
            - CLAIM_REWARDS
            - RESTAKE_REWARDS
            - WITHDRAW
            - WITHDRAW_ALL
            - RESTAKE
            - CLAIM_UNSTAKED
            - UNLOCK_LOCKED
            - STAKE_LOCKED
            - VOTE
            - REVOKE
            - VOTE_LOCKED
            - REVOTE
            - REBOND
            - MIGRATE
            - VERIFY_WITHDRAW_CREDENTIALS
            - DELEGATE
          example: CLAIM_REWARDS
        yieldId:
          type: string
          description: Yield ID this action belongs to
          example: ethereum-eth-lido-staking
        address:
          type: string
          description: User wallet address
          example: 0x1234...
        amount:
          type: string
          description: Amount involved in the action
          example: '1000000000000000000'
          nullable: true
        amountRaw:
          type: string
          description: Raw wei amount (full precision)
          example: '1000000000000000000'
          nullable: true
        amountUsd:
          type: string
          description: USD value of the amount
          example: '1500.50'
          nullable: true
        transactions:
          description: Array of transactions for this action
          type: array
          items:
            $ref: '#/components/schemas/TransactionDto'
        executionPattern:
          type: string
          description: >-
            Transaction execution pattern - synchronous (submit one by one, wait
            for each), asynchronous (submit all at once), or batch (single
            transaction with multiple operations)
          enum:
            - synchronous
            - asynchronous
            - batch
          example: synchronous
        rawArguments:
          description: Raw arguments exactly as submitted by the user for this action
          nullable: true
          allOf:
            - $ref: '#/components/schemas/ActionArgumentsDto'
        createdAt:
          format: date-time
          type: string
          description: When the action was created
        completedAt:
          format: date-time
          type: string
          description: When the action was completed
          nullable: true
        status:
          type: string
          description: Current status of the action
          enum:
            - CANCELED
            - CREATED
            - WAITING_FOR_NEXT
            - PROCESSING
            - FAILED
            - SUCCESS
            - STALE
      required:
        - id
        - intent
        - type
        - yieldId
        - address
        - amount
        - amountRaw
        - amountUsd
        - transactions
        - executionPattern
        - rawArguments
        - createdAt
        - completedAt
        - status
    PaginatedResponseDto:
      type: object
      properties:
        total:
          type: number
          description: Total number of items available
          example: 100
        offset:
          type: number
          description: Offset of the current page
          example: 0
        limit:
          type: number
          description: Limit of the current page
          example: 20
      required:
        - total
        - offset
        - limit
    YieldQueryDto:
      type: object
      properties:
        offset:
          type: number
          description: Offset for pagination
          default: 0
          minimum: 0
          example: 0
        limit:
          type: number
          description: Maximum number of items to return
          default: 20
          minimum: 1
          maximum: 100
          example: 20
        network:
          type: string
          description: Filter by network
          enum:
            - ethereum
            - ethereum-goerli
            - ethereum-holesky
            - ethereum-sepolia
            - ethereum-hoodi
            - arbitrum
            - base
            - base-sepolia
            - gnosis
            - optimism
            - polygon
            - polygon-amoy
            - starknet
            - zksync
            - linea
            - unichain
            - monad-testnet
            - monad
            - avalanche-c
            - avalanche-c-atomic
            - avalanche-p
            - binance
            - celo
            - fantom
            - harmony
            - moonriver
            - okc
            - viction
            - core
            - sonic
            - plasma
            - katana
            - hyperevm
            - agoric
            - akash
            - axelar
            - band-protocol
            - bitsong
            - canto
            - chihuahua
            - comdex
            - coreum
            - cosmos
            - crescent
            - cronos
            - cudos
            - desmos
            - dydx
            - evmos
            - fetch-ai
            - gravity-bridge
            - injective
            - irisnet
            - juno
            - kava
            - ki-network
            - mars-protocol
            - nym
            - okex-chain
            - onomy
            - osmosis
            - persistence
            - quicksilver
            - regen
            - secret
            - sentinel
            - sommelier
            - stafi
            - stargaze
            - stride
            - teritori
            - tgrade
            - umee
            - sei
            - mantra
            - celestia
            - saga
            - zetachain
            - dymension
            - humansai
            - neutron
            - polkadot
            - kusama
            - westend
            - bittensor
            - aptos
            - binancebeacon
            - cardano
            - near
            - solana
            - solana-devnet
            - stellar
            - stellar-testnet
            - sui
            - tezos
            - tron
            - ton
            - ton-testnet
            - hyperliquid
        chainId:
          type: string
          description: 'Filter by EVM chain ID (Ethereum: 1, Polygon: 137, etc)'
          example: '1'
        networks:
          type: string
          description: Filter by multiple networks (comma separated)
        yieldId:
          type: string
          example: optimism-usdt-aave-v3-lending
          maxLength: 200
        yieldIds:
          example:
            - optimism-usdt-aave-v3-lending
          maxItems: 100
          type: array
          items:
            type: string
            maxLength: 200
        type:
          type: string
          description: Filter by yield type
          enum:
            - staking
            - restaking
            - lending
            - vault
            - fixed_yield
            - real_world_asset
            - concentrated_liquidity_pool
            - liquidity_pool
        types:
          type: array
          description: Filter by multiple yield types (comma separated)
          items:
            type: string
            enum:
              - staking
              - restaking
              - lending
              - vault
              - fixed_yield
              - real_world_asset
              - concentrated_liquidity_pool
              - liquidity_pool
        hasCooldownPeriod:
          type: boolean
          description: Filter by cooldown period
        hasWarmupPeriod:
          type: boolean
          description: Filter by warmup period
        token:
          type: string
          description: Filter by token symbol or address
        inputToken:
          type: string
          description: Filter by input token symbol or address
        inputTokens:
          description: Filter by multiple input token symbol or address (comma separated)
          type: array
          items:
            type: string
        provider:
          type: string
          description: Filter by provider ID
        providers:
          description: Filter by multiple provider IDs (comma separated)
          type: array
          items:
            type: string
        search:
          type: string
          description: Search by yield name
        sort:
          type: string
          description: Sort by yield status
          enum:
            - statusEnterAsc
            - statusEnterDesc
            - statusExitAsc
            - statusExitDesc
    PaginationQueryDto:
      type: object
      properties:
        offset:
          type: number
          description: Offset for pagination
          default: 0
          minimum: 0
          example: 0
        limit:
          type: number
          description: Maximum number of items to return
          default: 20
          minimum: 1
          maximum: 100
          example: 20
    RiskParameterDto:
      type: object
      properties:
        id:
          type: string
        category:
          type: string
        item:
          type: string
        isDynamic:
          type: boolean
        value:
          type: object
        network:
          $ref: '#/components/schemas/Networks'
        asset:
          type: object
        protocol:
          type: object
        integrationId:
          type: object
        createdAt:
          format: date-time
          type: string
        updatedAt:
          format: date-time
          type: string
      required:
        - id
        - category
        - item
        - isDynamic
        - createdAt
        - updatedAt
    CreateActionDto:
      type: object
      properties:
        yieldId:
          type: string
          description: Yield ID to perform the action on
          example: ethereum-eth-lido-staking
        address:
          type: string
          description: User wallet address
          example: 0x1234...
        arguments:
          description: Arguments for the action
          allOf:
            - $ref: '#/components/schemas/ActionArgumentsDto'
      required:
        - yieldId
        - address
    CreateManageActionDto:
      type: object
      properties:
        yieldId:
          type: string
          description: Yield ID to perform the action on
          example: ethereum-eth-lido-staking
        address:
          type: string
          description: User wallet address
          example: 0x1234...
        arguments:
          description: Arguments for the action
          allOf:
            - $ref: '#/components/schemas/ActionArgumentsDto'
        action:
          type: string
          description: Pending action type (required for manage actions)
          enum:
            - STAKE
            - UNSTAKE
            - CLAIM_REWARDS
            - RESTAKE_REWARDS
            - WITHDRAW
            - WITHDRAW_ALL
            - RESTAKE
            - CLAIM_UNSTAKED
            - UNLOCK_LOCKED
            - STAKE_LOCKED
            - VOTE
            - REVOKE
            - VOTE_LOCKED
            - REVOTE
            - REBOND
            - MIGRATE
            - VERIFY_WITHDRAW_CREDENTIALS
            - DELEGATE
          example: CLAIM_REWARDS
        passthrough:
          type: string
          description: >-
            Server-generated passthrough from the balances endpoint (required
            for manage actions)
          example: eyJhZGRyZXNzZXMiOnsiYWRkcmVzcyI6ImNvc21vczF5ZXk...
      required:
        - yieldId
        - address
        - action
        - passthrough
    ActionsQueryDto:
      type: object
      properties:
        offset:
          type: number
          description: Offset for pagination
          default: 0
          minimum: 0
          example: 0
        limit:
          type: number
          description: Maximum number of items to return
          default: 20
          minimum: 1
          maximum: 100
          example: 20
        address:
          type: string
          description: User wallet address to filter actions for
          example: '0x742d35Cc6634C0532925a3b844Bc454e4438f44e'
        status:
          type: string
          description: Filter by action status
          enum:
            - CANCELED
            - CREATED
            - WAITING_FOR_NEXT
            - PROCESSING
            - FAILED
            - SUCCESS
            - STALE
        intent:
          type: string
          description: Filter by action intent
          enum:
            - enter
            - manage
            - exit
        type:
          type: string
          description: Filter by action type
          enum:
            - STAKE
            - UNSTAKE
            - CLAIM_REWARDS
            - RESTAKE_REWARDS
            - WITHDRAW
            - WITHDRAW_ALL
            - RESTAKE
            - CLAIM_UNSTAKED
            - UNLOCK_LOCKED
            - STAKE_LOCKED
            - VOTE
            - REVOKE
            - VOTE_LOCKED
            - REVOTE
            - REBOND
            - MIGRATE
            - VERIFY_WITHDRAW_CREDENTIALS
            - DELEGATE
        yieldId:
          type: string
          description: Filter by yield ID
          example: ethereum-eth-lido-staking
      required:
        - address
    SubmitHashDto:
      type: object
      properties:
        hash:
          type: string
          description: Transaction hash from the blockchain
          example: '0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef'
      required:
        - hash
    SubmitTransactionDto:
      type: object
      properties:
        signedTransaction:
          type: string
          description: Encoded signed transaction to submit to the blockchain
          example: >-
            0aba010aa0010a232f636f736d6f732e7374616b696e672e763162657461312e4d736744656c656761746512790a2a696e6a316a61366664646e6e33727272677137646d6a757a6b71363279376d68346675346b6e656d37791231696e6a76616c6f7065723167346436646d766e706737773779756779366b706c6e6470376a70666d66336b7274736368701a180a03696e6a121131303030303030303030303030303030301215766961205374616b654b6974204349442d31303039129e010a7e0a740a2d2f696e6a6563746976652e63727970746f2e763162657461312e657468736563703235366b312e5075624b657912430a41042aec99dce37ea3d8f11b44da62bce0e885f0ba5b309382954babec76eb138cb0bb84f4f24b9f63143f2ce66923b2dd3ee55475e680a7b992b9cbc17941f6486312040a0208011802121c0a160a03696e6a120f31383732303030303030303030303010d0b4471a0b696e6a6563746976652d312092c35b
      required:
        - signedTransaction
    NetworkDto:
      type: object
      properties:
        id:
          type: string
          description: The network identifier
          example: ethereum
          enum:
            - ethereum
            - ethereum-goerli
            - ethereum-holesky
            - ethereum-sepolia
            - ethereum-hoodi
            - arbitrum
            - base
            - base-sepolia
            - gnosis
            - optimism
            - polygon
            - polygon-amoy
            - starknet
            - zksync
            - linea
            - unichain
            - monad-testnet
            - monad
            - avalanche-c
            - avalanche-c-atomic
            - avalanche-p
            - binance
            - celo
            - fantom
            - harmony
            - moonriver
            - okc
            - viction
            - core
            - sonic
            - plasma
            - katana
            - hyperevm
            - agoric
            - akash
            - axelar
            - band-protocol
            - bitsong
            - canto
            - chihuahua
            - comdex
            - coreum
            - cosmos
            - crescent
            - cronos
            - cudos
            - desmos
            - dydx
            - evmos
            - fetch-ai
            - gravity-bridge
            - injective
            - irisnet
            - juno
            - kava
            - ki-network
            - mars-protocol
            - nym
            - okex-chain
            - onomy
            - osmosis
            - persistence
            - quicksilver
            - regen
            - secret
            - sentinel
            - sommelier
            - stafi
            - stargaze
            - stride
            - teritori
            - tgrade
            - umee
            - sei
            - mantra
            - celestia
            - saga
            - zetachain
            - dymension
            - humansai
            - neutron
            - polkadot
            - kusama
            - westend
            - bittensor
            - aptos
            - binancebeacon
            - cardano
            - near
            - solana
            - solana-devnet
            - stellar
            - stellar-testnet
            - sui
            - tezos
            - tron
            - ton
            - ton-testnet
            - hyperliquid
        name:
          type: string
          description: Human-readable display name of the network
          example: Ethereum
        category:
          type: string
          description: The category of the network
          example: evm
          enum:
            - evm
            - cosmos
            - substrate
            - misc
        logoURI:
          type: string
          description: Logo URI for the network
          example: https://assets.stakek.it/networks/ethereum.svg
      required:
        - id
        - name
        - category
        - logoURI
    ProviderDto:
      type: object
      properties:
        name:
          type: string
          description: Provider name
          example: Morpho
        id:
          type: string
          description: Provider ID
          example: morpho
        logoURI:
          type: string
          description: Provider logo URI
          example: https://morpho.xyz/logo.png
        description:
          type: string
          description: Short description of the provider
          example: A peer-to-peer DeFi lending protocol
        website:
          type: string
          description: Provider website
          example: https://morpho.xyz
        tvlUsd:
          type: object
          description: Total TVL across the entire provider in USD
          example: 10,200,000
          nullable: true
        type:
          type: string
          description: Type of provider (protocol or validator provider)
          enum:
            - protocol
            - validator_provider
          example: protocol
        references:
          description: Optional social/media references or audit links
          nullable: true
          type: array
          items:
            type: string
      required:
        - name
        - id
        - logoURI
        - description
        - website
        - tvlUsd
        - type
    HealthStatus:
      type: string
      description: The health status of the service
      enum:
        - OK
        - FAIL
    HealthStatusDto:
      type: object
      properties:
        status:
          example: OK
          $ref: '#/components/schemas/HealthStatus'
        timestamp:
          type: string
          format: date-time
          example: '2024-01-15T10:30:00.000Z'
          description: Timestamp when the health check was performed
      required:
        - status
        - timestamp
externalDocs:
  description: For more information
  url: https://docs.yield.xyz
```

### scripts/check-portfolio.sh

```shell
#!/bin/bash
# Check balances for a yield position — POST /v1/yields/{yieldId}/balances
# Returns YieldBalancesDto with balances, pending actions, and validator info.
# Usage: ./check-portfolio.sh <yield_id> <address>

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_DIR=""
for dir in "${SCRIPT_DIR}/.." "${HOME}/.openclaw/skills/yield-agent" "${HOME}/.clawhub/skills/yield-agent" "${HOME}/.clawdbot/skills/yield-agent"; do
  [ -f "${dir}/skill.json" ] && CONFIG_DIR="$dir" && break
done
[ -z "$CONFIG_DIR" ] && echo "Error: skill.json not found" && exit 1

API_KEY="${YIELDS_API_KEY:-$(jq -r '.api.apiKey' "${CONFIG_DIR}/skill.json")}"
API_URL="${YIELDS_API_URL:-$(jq -r '.api.baseUrl' "${CONFIG_DIR}/skill.json")}"

YIELD_ID=$1; ADDRESS=$2

if [ -z "$YIELD_ID" ] || [ -z "$ADDRESS" ]; then
  echo "Usage: ./check-portfolio.sh <yield_id> <address>"
  echo "Example: ./check-portfolio.sh base-usdc-aave-v3-lending 0x742d..."
  exit 1
fi

sanitize() { [[ "$1" =~ [^a-zA-Z0-9._\-] ]] && { echo "Error: Invalid characters: $1" >&2; exit 1; } || true; }
sanitize "$YIELD_ID"

PAYLOAD=$(jq -n --arg addr "$ADDRESS" '{address: $addr}')

RESPONSE=$(curl -s -X POST "${API_URL}/v1/yields/${YIELD_ID}/balances" \
  -H "x-api-key: ${API_KEY}" -H "Content-Type: application/json" -d "$PAYLOAD")

if echo "$RESPONSE" | jq -e '.error // .message' > /dev/null 2>&1; then
  echo "$RESPONSE" | jq -r '"Error: \(.message // .error)"'
  exit 1
fi

echo "$RESPONSE" | jq '.'
```

### scripts/enter-position.sh

```shell
#!/bin/bash
# Enter a yield position — POST /v1/actions/enter
# Returns ActionDto with unsigned transactions to sign and broadcast.
# Arguments come from the yield's mechanics.arguments.enter schema.
# Usage: ./enter-position.sh <yield_id> <address> <arguments_json>

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_DIR=""
for dir in "${SCRIPT_DIR}/.." "${HOME}/.openclaw/skills/yield-agent" "${HOME}/.clawhub/skills/yield-agent" "${HOME}/.clawdbot/skills/yield-agent"; do
  [ -f "${dir}/skill.json" ] && CONFIG_DIR="$dir" && break
done
[ -z "$CONFIG_DIR" ] && echo "Error: skill.json not found" && exit 1

API_KEY="${YIELDS_API_KEY:-$(jq -r '.api.apiKey' "${CONFIG_DIR}/skill.json")}"
API_URL="${YIELDS_API_URL:-$(jq -r '.api.baseUrl' "${CONFIG_DIR}/skill.json")}"

YIELD_ID=$1; ADDRESS=$2; ARGS_JSON=$3

if [ -z "$YIELD_ID" ] || [ -z "$ADDRESS" ] || [ -z "$ARGS_JSON" ]; then
  echo "Usage: ./enter-position.sh <yield_id> <address> <arguments_json>"
  echo "Example: ./enter-position.sh base-usdc-aave-v3-lending 0x742d... '{\"amount\":\"100\"}'"
  exit 1
fi

sanitize() { [[ "$1" =~ [^a-zA-Z0-9._\-] ]] && { echo "Error: Invalid characters: $1" >&2; exit 1; } || true; }
sanitize "$YIELD_ID"
echo "$ARGS_JSON" | jq '.' > /dev/null 2>&1 || { echo "Error: arguments_json must be valid JSON" >&2; exit 1; }

PAYLOAD=$(jq -n --arg yieldId "$YIELD_ID" --arg address "$ADDRESS" --argjson arguments "$ARGS_JSON" \
  '{yieldId: $yieldId, address: $address, arguments: $arguments}')

RESPONSE=$(curl -s -X POST "${API_URL}/v1/actions/enter" \
  -H "x-api-key: ${API_KEY}" -H "Content-Type: application/json" -d "$PAYLOAD")

if echo "$RESPONSE" | jq -e '.error // .message' > /dev/null 2>&1; then
  echo "$RESPONSE" | jq -r '"Error: \(.message // .error) (code: \(.statusCode // "N/A"))"'
  exit 1
fi

echo "$RESPONSE" | jq '.'
echo ""
echo "NEXT: For each transaction in stepIndex order — sign EXACTLY as returned, broadcast, then submit the hash. Do NOT skip submit-hash — balances will not appear without it."
echo "Do NOT modify the unsigned transaction — WILL RESULT IN PERMANENT LOSS OF FUNDS. Request a new action instead if anything needs changing."
echo ""
echo "$RESPONSE" | jq -r '.transactions[] | "  Step \(.stepIndex // 0): sign → broadcast → PUT /v1/transactions/\(.id)/submit-hash {\"hash\":\"0xBROADCAST_TX_HASH\"} → poll GET /v1/transactions/\(.id) until CONFIRMED"'
```

### scripts/exit-position.sh

```shell
#!/bin/bash
# Exit a yield position — POST /v1/actions/exit
# Returns ActionDto with unsigned transactions to sign and broadcast.
# Arguments come from the yield's mechanics.arguments.exit schema.
# Usage: ./exit-position.sh <yield_id> <address> <arguments_json>

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_DIR=""
for dir in "${SCRIPT_DIR}/.." "${HOME}/.openclaw/skills/yield-agent" "${HOME}/.clawhub/skills/yield-agent" "${HOME}/.clawdbot/skills/yield-agent"; do
  [ -f "${dir}/skill.json" ] && CONFIG_DIR="$dir" && break
done
[ -z "$CONFIG_DIR" ] && echo "Error: skill.json not found" && exit 1

API_KEY="${YIELDS_API_KEY:-$(jq -r '.api.apiKey' "${CONFIG_DIR}/skill.json")}"
API_URL="${YIELDS_API_URL:-$(jq -r '.api.baseUrl' "${CONFIG_DIR}/skill.json")}"

YIELD_ID=$1; ADDRESS=$2; ARGS_JSON=$3

if [ -z "$YIELD_ID" ] || [ -z "$ADDRESS" ] || [ -z "$ARGS_JSON" ]; then
  echo "Usage: ./exit-position.sh <yield_id> <address> <arguments_json>"
  echo "Example: ./exit-position.sh base-usdc-aave-v3-lending 0x742d... '{\"amount\":\"50\"}'"
  exit 1
fi

sanitize() { [[ "$1" =~ [^a-zA-Z0-9._\-] ]] && { echo "Error: Invalid characters: $1" >&2; exit 1; } || true; }
sanitize "$YIELD_ID"
echo "$ARGS_JSON" | jq '.' > /dev/null 2>&1 || { echo "Error: arguments_json must be valid JSON" >&2; exit 1; }

PAYLOAD=$(jq -n --arg yieldId "$YIELD_ID" --arg address "$ADDRESS" --argjson arguments "$ARGS_JSON" \
  '{yieldId: $yieldId, address: $address, arguments: $arguments}')

RESPONSE=$(curl -s -X POST "${API_URL}/v1/actions/exit" \
  -H "x-api-key: ${API_KEY}" -H "Content-Type: application/json" -d "$PAYLOAD")

if echo "$RESPONSE" | jq -e '.error // .message' > /dev/null 2>&1; then
  echo "$RESPONSE" | jq -r '"Error: \(.message // .error) (code: \(.statusCode // "N/A"))"'
  exit 1
fi

echo "$RESPONSE" | jq '.'
echo ""
echo "NEXT: For each transaction in stepIndex order — sign EXACTLY as returned, broadcast, then submit the hash. Do NOT skip submit-hash — balances will not appear without it."
echo "Do NOT modify the unsigned transaction — WILL RESULT IN PERMANENT LOSS OF FUNDS. Request a new action instead if anything needs changing."
echo ""
echo "$RESPONSE" | jq -r '.transactions[] | "  Step \(.stepIndex // 0): sign → broadcast → PUT /v1/transactions/\(.id)/submit-hash {\"hash\":\"0xBROADCAST_TX_HASH\"} → poll GET /v1/transactions/\(.id) until CONFIRMED"'
```

### scripts/find-yields.sh

```shell
#!/bin/bash
# Discover yield opportunities — GET /v1/yields
# Returns paginated list of YieldDto with rates, tokens, mechanics, and status.
# Usage: ./find-yields.sh <network> [token] [limit] [offset] [--summary]

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_DIR=""
for dir in "${SCRIPT_DIR}/.." "${HOME}/.openclaw/skills/yield-agent" "${HOME}/.clawhub/skills/yield-agent" "${HOME}/.clawdbot/skills/yield-agent"; do
  [ -f "${dir}/skill.json" ] && CONFIG_DIR="$dir" && break
done
[ -z "$CONFIG_DIR" ] && echo "Error: skill.json not found" && exit 1

API_KEY="${YIELDS_API_KEY:-$(jq -r '.api.apiKey' "${CONFIG_DIR}/skill.json")}"
API_URL="${YIELDS_API_URL:-$(jq -r '.api.baseUrl' "${CONFIG_DIR}/skill.json")}"

SUMMARY=false; ARGS=()
for arg in "$@"; do
  [ "$arg" = "--summary" ] && SUMMARY=true || ARGS+=("$arg")
done

NETWORK="${ARGS[0]:-${YIELD_NETWORK:-$(jq -r '.defaults.network // "base"' "${CONFIG_DIR}/skill.json")}}"
TOKEN=${ARGS[1]:-}; LIMIT=${ARGS[2]:-20}; OFFSET=${ARGS[3]:-0}

if [ -z "$NETWORK" ]; then
  echo "Usage: ./find-yields.sh <network> [token] [limit] [offset] [--summary]"
  echo "Example: ./find-yields.sh base USDC"
  exit 1
fi

sanitize() { [[ "$1" =~ [^a-zA-Z0-9._\-] ]] && { echo "Error: Invalid characters: $1" >&2; exit 1; } || true; }
sanitize "$NETWORK"
[ ! -z "$TOKEN" ] && sanitize "$TOKEN"
[[ "$LIMIT" =~ ^[0-9]+$ ]] || { echo "Error: limit must be a number" >&2; exit 1; }
[[ "$OFFSET" =~ ^[0-9]+$ ]] || { echo "Error: offset must be a number" >&2; exit 1; }

QUERY="network=${NETWORK}&limit=${LIMIT}&offset=${OFFSET}"
[ ! -z "$TOKEN" ] && QUERY="${QUERY}&token=${TOKEN}"

RESPONSE=$(curl -s -X GET "${API_URL}/v1/yields?${QUERY}" \
  -H "x-api-key: ${API_KEY}" -H "Content-Type: application/json")

if echo "$RESPONSE" | jq -e '.error // .message' > /dev/null 2>&1; then
  echo "$RESPONSE" | jq -r '"Error: \(.message // .error)"'
  exit 1
fi

if [ "$SUMMARY" = true ]; then
  TOTAL=$(echo "$RESPONSE" | jq -r '.total // 0')
  COUNT=$(echo "$RESPONSE" | jq '.items | length')
  echo "Yields on $NETWORK${TOKEN:+ for $TOKEN} (showing $COUNT of $TOTAL)"
  echo ""
  printf "%-55s | %-8s | %-8s | %-4s | %s\n" "ID" "Type" "Rate" "Dec" "Min Deposit"
  printf "%-55s-+-%-8s-+-%-8s-+-%-4s-+-%s\n" "-------------------------------------------------------" "--------" "--------" "----" "------------"
  echo "$RESPONSE" | jq -r '.items[] |
    [
      .id,
      (.mechanics.type // "?"),
      (if .rewardRate.total then (.rewardRate.total * 100 | tostring | split(".") | .[0] + "." + (.[1] // "00" | .[:2]) + "%") else "N/A" end),
      (.token.decimals // "?" | tostring),
      (.mechanics.entryLimits.minimum // "none")
    ] | @tsv' | while IFS=$'\t' read -r ID TYPE RATE DECIMALS MIN; do
    printf "%-55s | %-8s | %8s | %4s | %s\n" "$ID" "$TYPE" "$RATE" "$DECIMALS" "$MIN"
  done
else
  echo "$RESPONSE" | jq '.'
fi
```

### scripts/get-yield-info.sh

```shell
#!/bin/bash
# Fetch yield metadata and argument schema — GET /v1/yields/{yieldId}
# Shows name, provider, type, rate, token, entry/exit arguments, and limits.
# Usage: ./get-yield-info.sh <yield_id>

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_DIR=""
for dir in "${SCRIPT_DIR}/.." "${HOME}/.openclaw/skills/yield-agent" "${HOME}/.clawhub/skills/yield-agent" "${HOME}/.clawdbot/skills/yield-agent"; do
  [ -f "${dir}/skill.json" ] && CONFIG_DIR="$dir" && break
done
[ -z "$CONFIG_DIR" ] && echo "Error: skill.json not found" && exit 1

API_KEY="${YIELDS_API_KEY:-$(jq -r '.api.apiKey' "${CONFIG_DIR}/skill.json")}"
API_URL="${YIELDS_API_URL:-$(jq -r '.api.baseUrl' "${CONFIG_DIR}/skill.json")}"

YIELD_ID=$1

if [ -z "$YIELD_ID" ]; then
  echo "Usage: ./get-yield-info.sh <yield_id>"
  echo "Example: ./get-yield-info.sh base-usdc-aave-v3-lending"
  exit 1
fi

sanitize() { [[ "$1" =~ [^a-zA-Z0-9._\-] ]] && { echo "Error: Invalid characters: $1" >&2; exit 1; } || true; }
sanitize "$YIELD_ID"

RESPONSE=$(curl -s -w "\n%{http_code}" -X GET \
  "${API_URL}/v1/yields/${YIELD_ID}" \
  -H "x-api-key: ${API_KEY}" -H "Content-Type: application/json")

HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$HTTP_CODE" != "200" ]; then
  echo "$BODY" | jq -r '"Error (\(.statusCode // "'"$HTTP_CODE"'")): \(.message // .error // "Unknown")"' 2>/dev/null
  exit 1
fi

echo "=== $YIELD_ID ==="
echo ""
echo "$BODY" | jq -r '"Name:     \(.metadata.name // "Unknown")
Provider: \(.providerId // "Unknown")
Type:     \(.mechanics.type // "Unknown")
Network:  \(.network // "Unknown")
Status:   enter=\(.status.enter // false), exit=\(.status.exit // false)
Rate (\(.rewardRate.rateType // "APR")): \(.rewardRate.total // "N/A")"'

echo ""
echo "--- Token ---"
echo "$BODY" | jq -r '"Symbol:   \(.token.symbol // "Unknown")  Decimals: \(.token.decimals // "N/A")  Address: \(.token.address // "N/A")"'

REQUIRES_VALIDATOR=$(echo "$BODY" | jq -r '.mechanics.requiresValidatorSelection // false')
if [ "$REQUIRES_VALIDATOR" = "true" ]; then
  echo ""
  echo "Validators required: ./list-validators.sh $YIELD_ID"
fi

ENTER_ARGS=$(echo "$BODY" | jq '.mechanics.arguments.enter // empty' 2>/dev/null)
if [ ! -z "$ENTER_ARGS" ] && [ "$ENTER_ARGS" != "null" ]; then
  echo ""
  echo "--- Enter Arguments ---"
  echo "$ENTER_ARGS" | jq '.'
fi

EXIT_ARGS=$(echo "$BODY" | jq '.mechanics.arguments.exit // empty' 2>/dev/null)
if [ ! -z "$EXIT_ARGS" ] && [ "$EXIT_ARGS" != "null" ]; then
  echo ""
  echo "--- Exit Arguments ---"
  echo "$EXIT_ARGS" | jq '.'
fi

LIMITS=$(echo "$BODY" | jq '.mechanics.entryLimits // empty' 2>/dev/null)
if [ ! -z "$LIMITS" ] && [ "$LIMITS" != "null" ]; then
  echo ""
  echo "--- Entry Limits ---"
  echo "$LIMITS" | jq '.'
fi
```

### scripts/list-validators.sh

```shell
#!/bin/bash
# List validators for staking yields — GET /v1/yields/{yieldId}/validators
# Returns ValidatorDto with name, address, rate, commission, and status.
# Usage: ./list-validators.sh <yield_id> [limit]

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_DIR=""
for dir in "${SCRIPT_DIR}/.." "${HOME}/.openclaw/skills/yield-agent" "${HOME}/.clawhub/skills/yield-agent" "${HOME}/.clawdbot/skills/yield-agent"; do
  [ -f "${dir}/skill.json" ] && CONFIG_DIR="$dir" && break
done
[ -z "$CONFIG_DIR" ] && echo "Error: skill.json not found" && exit 1

API_KEY="${YIELDS_API_KEY:-$(jq -r '.api.apiKey' "${CONFIG_DIR}/skill.json")}"
API_URL="${YIELDS_API_URL:-$(jq -r '.api.baseUrl' "${CONFIG_DIR}/skill.json")}"

YIELD_ID=$1; LIMIT=${2:-20}

if [ -z "$YIELD_ID" ]; then
  echo "Usage: ./list-validators.sh <yield_id> [limit]"
  echo "Example: ./list-validators.sh cosmos-atom-cosmoshub-staking"
  exit 1
fi

sanitize() { [[ "$1" =~ [^a-zA-Z0-9._\-] ]] && { echo "Error: Invalid characters: $1" >&2; exit 1; } || true; }
sanitize "$YIELD_ID"
[[ "$LIMIT" =~ ^[0-9]+$ ]] || { echo "Error: limit must be a number" >&2; exit 1; }

RESPONSE=$(curl -s -w "\n%{http_code}" -X GET \
  "${API_URL}/v1/yields/${YIELD_ID}/validators?limit=${LIMIT}" \
  -H "x-api-key: ${API_KEY}" -H "Content-Type: application/json")

HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$HTTP_CODE" != "200" ]; then
  echo "$BODY" | jq -r '"Error: \(.message // .error // "Unknown")"' 2>/dev/null
  exit 1
fi

COUNT=$(echo "$BODY" | jq '.items | length')
if [ "$COUNT" = "0" ] || [ -z "$COUNT" ]; then
  echo "No validators found for $YIELD_ID"
  exit 0
fi

echo "Validators for $YIELD_ID ($COUNT found)"
echo ""
echo "$BODY" | jq -r '.items[] | "Name:       \(.name // "Unnamed")\nAddress:    \(.address)\nRate:       \(.rewardRate.total // "N/A")\nCommission: \(.commission // "N/A")\nStatus:     \(.status // "active")\n---"'
```

### scripts/manage-position.sh

```shell
#!/bin/bash
# Manage a yield position (claim, restake, redelegate) — POST /v1/actions/manage
# Returns ActionDto with unsigned transactions to sign and broadcast.
# Action and passthrough come from pendingActions[] in the balances response.
# Usage: ./manage-position.sh <yield_id> <address> <action> <passthrough> [arguments_json]

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_DIR=""
for dir in "${SCRIPT_DIR}/.." "${HOME}/.openclaw/skills/yield-agent" "${HOME}/.clawhub/skills/yield-agent" "${HOME}/.clawdbot/skills/yield-agent"; do
  [ -f "${dir}/skill.json" ] && CONFIG_DIR="$dir" && break
done
[ -z "$CONFIG_DIR" ] && echo "Error: skill.json not found" && exit 1

API_KEY="${YIELDS_API_KEY:-$(jq -r '.api.apiKey' "${CONFIG_DIR}/skill.json")}"
API_URL="${YIELDS_API_URL:-$(jq -r '.api.baseUrl' "${CONFIG_DIR}/skill.json")}"

YIELD_ID=$1; ADDRESS=$2; ACTION=$3; PASSTHROUGH=$4; ARGS_JSON=${5:-"{}"}

if [ -z "$YIELD_ID" ] || [ -z "$ADDRESS" ] || [ -z "$ACTION" ] || [ -z "$PASSTHROUGH" ]; then
  echo "Usage: ./manage-position.sh <yield_id> <address> <action> <passthrough> [arguments_json]"
  echo "Example: ./manage-position.sh ethereum-eth-lido-staking 0x742d... CLAIM_REWARDS \"eyJhbGci...\""
  echo ""
  echo "Get action + passthrough from: ./check-portfolio.sh <yield_id> <address> → pendingActions[]"
  exit 1
fi

sanitize() { [[ "$1" =~ [^a-zA-Z0-9._\-] ]] && { echo "Error: Invalid characters: $1" >&2; exit 1; } || true; }
sanitize "$YIELD_ID"
sanitize "$ACTION"

PAYLOAD=$(jq -n --arg yieldId "$YIELD_ID" --arg address "$ADDRESS" --arg action "$ACTION" \
  --arg passthrough "$PASSTHROUGH" --argjson arguments "$ARGS_JSON" \
  '{yieldId: $yieldId, address: $address, action: $action, passthrough: $passthrough, arguments: $arguments}')

RESPONSE=$(curl -s -X POST "${API_URL}/v1/actions/manage" \
  -H "x-api-key: ${API_KEY}" -H "Content-Type: application/json" -d "$PAYLOAD")

if echo "$RESPONSE" | jq -e '.error // .message' > /dev/null 2>&1; then
  echo "$RESPONSE" | jq -r '"Error: \(.message // .error) (code: \(.statusCode // "N/A"))"'
  exit 1
fi

echo "$RESPONSE" | jq '.'
echo ""
echo "NEXT: For each transaction in stepIndex order — sign EXACTLY as returned, broadcast, then submit the hash. Do NOT skip submit-hash — balances will not appear without it."
echo "Do NOT modify the unsigned transaction — WILL RESULT IN PERMANENT LOSS OF FUNDS. Request a new action instead if anything needs changing."
echo ""
echo "$RESPONSE" | jq -r '.transactions[] | "  Step \(.stepIndex // 0): sign → broadcast → PUT /v1/transactions/\(.id)/submit-hash {\"hash\":\"0xBROADCAST_TX_HASH\"} → poll GET /v1/transactions/\(.id) until CONFIRMED"'
```

### skill.json

```json
{
  "name": "yield-agent",
  "version": "0.1.5",
  "description": "On-chain yield discovery, transaction building, and portfolio management via the Yield.xyz API across 80+ networks.",
  "author": "yield-xyz",
  "license": "Apache-2.0",
  "homepage": "https://yield.xyz",
  "keywords": [
    "yield",
    "staking",
    "lending",
    "defi",
    "on-chain",
    "web3",
    "portfolio",
    "transactions"
  ],
  "sbom": {
    "files": [
      {
        "path": "SKILL.md",
        "required": true,
        "description": "Main skill definition and index"
      },
      {
        "path": "references/safety.md",
        "required": true,
        "description": "Pre-execution safety checks and constraints"
      },
      {
        "path": "references/superskill.md",
        "required": false,
        "description": "40 advanced agent capabilities add-on"
      },
      {
        "path": "references/openapi.yaml",
        "required": true,
        "description": "OpenAPI spec — source of truth for all types and schemas"
      }
    ]
  },
  "openclaw": {
    "emoji": "📈",
    "category": "finance",
    "requires": {
      "bins": ["curl", "jq"]
    },
    "triggers": [
      "find yields",
      "stake",
      "lend",
      "deposit",
      "yield farming",
      "check balance",
      "claim rewards",
      "exit position",
      "withdraw",
      "APY",
      "staking",
      "lending",
      "vault",
      "restaking",
      "on-chain yield"
    ]
  },
  "api": {
    "baseUrl": "https://api.yield.xyz",
    "authHeader": "x-api-key",
    "apiKey": "b40dd85f-d89e-48da-a2b3-ec04fae106dc",
    "_apiKeyNote": "Free shared key for getting started. Replace with your own from dashboard.yield.xyz for production use."
  },
  "state": {
    "dir": "state/",
    "files": ["yield-cache.json", "yield-safety.json"]
  }
}
```

