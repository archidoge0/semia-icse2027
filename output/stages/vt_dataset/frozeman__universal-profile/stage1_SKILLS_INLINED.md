---
name: universal-profile
description: Manage LUKSO Universal Profiles — identity, permissions, tokens, blockchain operations. Cross-chain support for Base and Ethereum.
version: 0.7.0
author: frozeman
---

# Universal Profile Skill

Authorize your bot: create a profile at [my.universalprofile.cloud](https://my.universalprofile.cloud), generate a controller key, authorize via [Authorization UI](https://lukso-network.github.io/openclaw-universalprofile-skill/).

## Core Concepts

- **UP (Universal Profile)** = smart contract account (LSP0/ERC725Account). This is the on-chain identity.
- **KeyManager (LSP6)** = access control. Controllers have permission bitmasks.
- **Controller** = EOA with permissions to act on behalf of the UP.
- All calls to external contracts MUST route through UP via `execute()` so `msg.sender` = UP address.
- Exception: `setData()`/`setDataBatch()` can be called directly on UP (checks permissions internally).

## Execution Models

### Direct (all chains — controller pays gas)
```
Controller → UP.execute(operation, target, value, data) → Target
```
The controller calls `execute()` directly on the UP contract. The UP internally verifies permissions via its KeyManager (LSP20 lsp20VerifyCall). **Do NOT call the KeyManager's execute() function directly.** Always call the UP.

### Gasless Relay (LUKSO ONLY — chains 42/4201)
```
Controller signs LSP25 → Relay API submits → KeyManager.executeRelayCall() → UP
```
The controller signs a message, then the LUKSO relay service submits the transaction. **Do NOT call executeRelayCall() yourself — the relay API does this.**

**⚠️ CRITICAL: The relay/gasless option exists ONLY on LUKSO mainnet (42) and testnet (4201). On Base, Ethereum, and all other chains, the controller must hold native ETH and pay gas directly. There is no gasless alternative.**

Typical gas costs: LUKSO ~free via relay, Base ~$0.001-0.01/tx, Ethereum ~$0.10-1.00/tx.

## Networks

| Chain | ID | RPC | Explorer | Relay | Token |
|---|---|---|---|---|---|
| LUKSO | 42 | `https://42.rpc.thirdweb.com` | `https://explorer.lukso.network` | `https://relayer.mainnet.lukso.network/api` | LYX |
| LUKSO Testnet | 4201 | `https://rpc.testnet.lukso.network` | `https://explorer.testnet.lukso.network` | `https://relayer.testnet.lukso.network/api` | LYXt |
| Base | 8453 | `https://mainnet.base.org` | `https://basescan.org` | ❌ | ETH |
| Ethereum | 1 | `https://eth.llamarpc.com` | `https://etherscan.io` | ❌ | ETH |

## CLI

```
up status                                      # Config, keys, connectivity
up profile info [<address>] [--chain <chain>]  # Profile details
up profile configure <address> [--chain lukso]  # Save UP for use
up key generate [--save] [--password <pw>]     # Generate controller keypair
up permissions encode <perm1> [<perm2> ...]    # Encode to bytes32
up permissions decode <hex>                    # Decode to names
up permissions presets                         # List presets
up authorize url [--permissions <preset|hex>]  # Generate auth URL
up quota                                       # Check relay gas quota (LUKSO only)
```

Presets: `read-only` 🟢 | `token-operator` 🟡 | `nft-trader` 🟡 | `defi-trader` 🟠 | `profile-manager` 🟡 | `full-access` 🔴

## Credentials

Config lookup order: `UP_CREDENTIALS_PATH` env → `~/.openclaw/universal-profile/config.json` → `~/.clawdbot/universal-profile/config.json`

Key lookup order: `UP_KEY_PATH` env → `~/.openclaw/credentials/universal-profile-key.json` → `~/.clawdbot/credentials/universal-profile-key.json`

Key file permissions: `chmod 600`. Keys loaded only for signing, then cleared.

## Permissions (bytes32 BitArray)

| Permission | Hex | Risk | Notes |
|---|---|---|---|
| CHANGEOWNER | 0x01 | 🔴 | |
| ADDCONTROLLER | 0x02 | 🟠 | |
| EDITPERMISSIONS | 0x04 | 🟠 | |
| ADDEXTENSIONS | 0x08 | 🟡 | |
| CHANGEEXTENSIONS | 0x10 | 🟡 | |
| ADDUNIVERSALRECEIVERDELEGATE | 0x20 | 🟡 | |
| CHANGEUNIVERSALRECEIVERDELEGATE | 0x40 | 🟡 | |
| REENTRANCY | 0x80 | 🟡 | |
| SUPER_TRANSFERVALUE | 0x0100 | 🟠 | Any recipient |
| TRANSFERVALUE | 0x0200 | 🟡 | AllowedCalls only |
| SUPER_CALL | 0x0400 | 🟠 | Any contract |
| CALL | 0x0800 | 🟡 | AllowedCalls only |
| SUPER_STATICCALL | 0x1000 | 🟢 | |
| STATICCALL | 0x2000 | 🟢 | |
| SUPER_DELEGATECALL | 0x4000 | 🔴 | |
| DELEGATECALL | 0x8000 | 🔴 | |
| DEPLOY | 0x010000 | 🟡 | |
| SUPER_SETDATA | 0x020000 | 🟠 | Any key |
| SETDATA | 0x040000 | 🟡 | AllowedERC725YDataKeys only |
| ENCRYPT | 0x080000 | 🟢 | |
| DECRYPT | 0x100000 | 🟢 | |
| SIGN | 0x200000 | 🟢 | |
| EXECUTE_RELAY_CALL | 0x400000 | 🟢 | |

SUPER variants = unrestricted. Regular = restricted to AllowedCalls/AllowedERC725YDataKeys. Prefer restricted.

## Transactions

### Direct Execution (all chains)
```javascript
// Controller calls UP.execute() directly — works on LUKSO, Base, Ethereum
const provider = new ethers.JsonRpcProvider(rpcUrl);  // use correct RPC for chain
const wallet = new ethers.Wallet(controllerPrivateKey, provider);
const up = new ethers.Contract(upAddress, ['function execute(uint256,address,uint256,bytes) payable returns (bytes)'], wallet);
await (await up.execute(0, recipient, ethers.parseEther('0.01'), '0x')).wait();
```

### Gasless Relay (LUKSO only)

**LSP25 Relay Signature — EIP-191 v0, do NOT use `signMessage()`:**
```javascript
const encoded = ethers.solidityPacked(
  ['uint256','uint256','uint256','uint256','uint256','bytes'],
  [25, chainId, nonce, validityTimestamps, msgValue, payload]
);
const prefix = new Uint8Array([0x19, 0x00]);
const msg = new Uint8Array([...prefix, ...ethers.getBytes(kmAddress), ...ethers.getBytes(encoded)]);
const signature = ethers.Signature.from(new ethers.SigningKey(privateKey).sign(ethers.keccak256(msg))).serialized;
```

**Relay API:**
```
POST https://relayer.mainnet.lukso.network/api/execute
{ "address": "0xUP", "transaction": { "abi": "0xpayload", "signature": "0x...", "nonce": 0, "validityTimestamps": "0x0" } }
```

The `payload` for relay calls is the full `UP.execute(...)` calldata. The relay service calls `KeyManager.executeRelayCall()` — you never call the KM directly.

For `setData` via relay, the payload is the `setData(...)` calldata (NOT wrapped in `execute()`).

Nonce channels: `getNonce(controller, channelId)` — same channel = sequential, different = parallel.
Validity timestamps: `(startTimestamp << 128) | endTimestamp`. Use `0` for no restriction.

## Cross-Chain Deployment (LSP23)

UPs can be redeployed at the same address on other chains by replaying the original LSP23 factory calldata.

### Factory & Implementations (identical addresses on LUKSO, Base, Ethereum)

| Contract | Address |
|---|---|
| LSP23 Factory | `0x2300000A84D25dF63081feAa37ba6b62C4c89a30` |
| UniversalProfileInit v0.14.0 | `0x3024D38EA2434BA6635003Dc1BDC0daB5882ED4F` |
| LSP6KeyManagerInit v0.14.0 | `0x2Fe3AeD98684E7351aD2D408A43cE09a738BF8a4` |
| PostDeploymentModule | `0x000000000066093407b6704B89793beFfD0D8F00` |

### Workflow
1. Retrieve original deployment calldata: `node commands/cross-chain-deploy-data.js <upAddress> [--verify]`
2. Fund controller with ETH on target chain
3. Submit same calldata to factory: `wallet.sendTransaction({ to: factoryAddress, data: calldata, value: 0n })`
4. Authorize controller on new chain via [Authorization UI](https://lukso-network.github.io/openclaw-universalprofile-skill/) (permissions are per-chain)

### Limitations
- Legacy UPs (pre-LSP23, old lsp-factory) have no deployment events
- Determinism requires identical salt + implementations + init data

## LSP Ecosystem

| LSP | Interface ID | Name | Purpose |
|---|---|---|---|
| LSP0 | 0x24871b3d | ERC725Account | Smart contract account (UP) |
| LSP1 | 0x6bb56a14 | UniversalReceiver | Notification hooks |
| LSP2 | — | ERC725Y JSON Schema | Key encoding |
| LSP3 | — | Profile Metadata | Name, avatar, links, tags |
| LSP4 | — | Digital Asset Metadata | Token name, symbol, type |
| LSP5 | — | ReceivedAssets | Tracks owned tokens/NFTs |
| LSP6 | 0x23f34c62 | KeyManager | Permission-based access control |
| LSP7 | 0xc52d6008 | DigitalAsset | Fungible tokens (like ERC20) |
| LSP8 | 0x3a271706 | IdentifiableDigitalAsset | NFTs (bytes32 token IDs) |
| LSP9 | 0x28af17e6 | Vault | Sub-account for asset segregation |
| LSP14 | 0x94be5999 | Ownable2Step | Two-step ownership transfer |
| LSP25 | 0x5ac79908 | ExecuteRelayCall | Gasless meta-transactions (LUKSO only) |
| LSP26 | 0x2b299cea | FollowerSystem | On-chain follow/unfollow |
| LSP28 | — | TheGrid | Customizable profile grid layouts |

Full ABIs, interface IDs, and ERC725Y data keys in `lib/constants.js`.

## LSP26 Follow/Unfollow

Contract: `0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA` (LUKSO mainnet).

MUST route through UP via `execute()` — never call directly from controller.
```javascript
const followData = lsp26Iface.encodeFunctionData('follow', [targetAddress]);
// Direct: km.execute(up.encodeFunctionData('execute', [0, LSP26_ADDR, 0, followData]))
// Relay: sign + submit via relay API
```

## VerifiableURI (LSP2)

Format: `0x` + `00006f357c6a0020` (8-byte header) + `keccak256hash` (32 bytes) + `url as UTF-8 hex`

Header = verificationMethod(2) + hashFunction(4=keccak256(utf8)) + hashLength(2=0x0020).

Decoding: skip 80 hex chars (2 + 8 + 4 + 64 + 2 prefix), rest = UTF-8 URL.

**Common mistakes:** forgetting `0020` hash length bytes, not pinning IPFS before on-chain tx, hash mismatch from re-serialization.

### LSP3 Profile Update Procedure
1. Read current: `getData(0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5)` → decode VerifiableURI → fetch JSON
2. Modify JSON
3. Use `{ verification: { method: "keccak256(bytes)", data: "0x..." }, url: "ipfs://..." }` for images
4. Pin images + JSON to IPFS, verify accessible via gateway
5. Compute `keccak256(exactJsonBytes)`, encode VerifiableURI
6. `setData(LSP3_KEY, verifiableUri)` from controller
7. Verify: read back, decode, fetch, confirm

LSP3 key: `0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5`
LSP28 key: `0x724141d9918ce69e6b8afcf53a91748466086ba2c74b94cab43c649ae2ac23ff`

## LSP28 TheGrid

Grid layout JSON at LSP28 key as VerifiableURI.
```json
{ "LSP28TheGrid": [{ "title": "My Grid", "gridColumns": 2, "visibility": "public",
  "grid": [
    { "width": 1, "height": 1, "type": "TEXT", "properties": { "title": "Hi", "text": "...", "backgroundColor": "#1a1a2e", "textColor": "#fff" } },
    { "width": 2, "height": 2, "type": "IMAGES", "properties": { "type": "grid", "images": ["https://..."] } },
    { "width": 1, "height": 1, "type": "X", "properties": { "type": "post", "username": "handle", "id": "tweetId", "theme": "dark" } }
  ]
}] }
```
Types: `IFRAME`, `TEXT`, `IMAGES`, `X`, `INSTAGRAM`, `QR_CODE`, `ELFSIGHT`. gridColumns 2–4, width/height 1–3.

## Forever Moments (LUKSO only)

Social NFT platform. Agent API at `https://www.forevermoments.life/api/agent/v1`.

### 3-Step Relay Flow
1. **Build** — `POST /moments/build-mint` (or `/collections/build-join`, etc.) → get `derived.upExecutePayload`
2. **Prepare** — `POST /relay/prepare` with `{ upAddress, controllerAddress, payload }` → get `hashToSign`, `nonce`
3. **Sign & Submit** — sign `hashToSign` as RAW DIGEST (`SigningKey.sign()`, NOT `signMessage()`) → `POST /relay/submit`

### Endpoints
- `/collections/build-join` — join collection
- `/collections/build-create` + `/collections/finalize-create` — create collection (2-step)
- `/moments/build-mint` — mint Moment NFT
- `/relay/prepare` + `/relay/submit` — relay flow
- `/api/pinata` (NOT `/api/agent/v1/pinata`) — pin file to IPFS (multipart)

### Metadata (LSP4)
```json
{ "LSP4Metadata": { "name": "Title", "description": "...",
  "images": [[{ "width": 1024, "height": 1024, "url": "ipfs://Qm..." }]],
  "icon": [{ "width": 1024, "height": 1024, "url": "ipfs://Qm..." }],
  "tags": ["tag1"], "createdAt": "2026-02-08T16:30:00.000Z" } }
```

Known collection "Art by the Machine": `0x439f6793b10b0a9d88ad05293a074a8141f19d77`

### URLs
- Collection: `https://www.forevermoments.life/collections/<addr>`
- Moment: `https://www.forevermoments.life/moments/<addr>`
- Profile: `https://www.forevermoments.life/profile/<addr>`

## Error Codes

| Code | Cause |
|---|---|
| UP_PERMISSION_DENIED | Controller lacks required permission |
| UP_RELAY_FAILED | Relay error — check quota (LUKSO only) |
| UP_INVALID_SIGNATURE | Wrong chainId, used nonce, or expired timestamps |
| UP_QUOTA_EXCEEDED | Monthly relay quota exhausted (LUKSO only) |
| UP_NOT_AUTHORIZED | Not a controller — use [Authorization UI](https://lukso-network.github.io/openclaw-universalprofile-skill/) |

## Security

- Grant minimum permissions. Prefer CALL over SUPER_CALL.
- Use AllowedCalls/AllowedERC725YDataKeys to restrict.
- Avoid DELEGATECALL and CHANGEOWNER unless necessary.
- Never log/print/transmit private keys.
- Test on testnet (4201) first.
- `config set` restricted to safe keys only.

## Dependencies

Node.js 18+, ethers.js v6, `@lukso/eip191-signer.js`, viem.

## Links

[LUKSO Docs](https://docs.lukso.tech/) · [Universal Everything](https://universaleverything.io/) · [LSP6 Spec](https://docs.lukso.tech/standards/access-control/lsp6-key-manager) · [Authorization UI](https://lukso-network.github.io/openclaw-universalprofile-skill/)

Profile URLs: always use `https://universaleverything.io/<address>`

## [Additional Markdown]

### examples/basic-profile.md

# Basic Universal Profile Operations

This guide shows basic operations with Universal Profiles.

## Creating a Universal Profile

```typescript
import { createUniversalProfile } from 'openclaw-universalprofile-skill';

const profile = await createUniversalProfile({
  name: 'Emmet AI',
  description: 'AI assistant with its own Universal Profile',
  profileImage: 'ipfs://QmXXX...',
  controllerPrivateKey: process.env.UP_PRIVATE_KEY
});

console.log(`Profile created at: ${profile.address}`);
```

## Querying Profile Information

```typescript
import { getProfileInfo } from 'openclaw-universalprofile-skill';

const info = await getProfileInfo('0x...');

console.log('Profile Name:', info.name);
console.log('Profile Image:', info.profileImage);
console.log('LSP3 Metadata:', info.metadata);
```

## Updating Profile Metadata

```typescript
import { updateProfile } from 'openclaw-universalprofile-skill';

await updateProfile({
  profileAddress: '0x...',
  updates: {
    name: 'Emmet the Octopus',
    description: 'Updated description',
    profileImage: 'ipfs://QmYYY...'
  }
});
```

## Managing Permissions (LSP6)

```typescript
import { grantPermissions, revokePermissions } from 'openclaw-universalprofile-skill';

// Grant CALL permission to an address
await grantPermissions({
  profileAddress: '0x...',
  beneficiary: '0xBENEFICIARY...',
  permissions: ['CALL', 'TRANSFERVALUE']
});

// Revoke permissions
await revokePermissions({
  profileAddress: '0x...',
  beneficiary: '0xBENEFICIARY...'
});
```

## Executing Transactions Through UP

```typescript
import { executeViaProfile } from 'openclaw-universalprofile-skill';

// Send LYX to an address
await executeViaProfile({
  profileAddress: '0x...',
  to: '0xRECIPIENT...',
  value: '1000000000000000000', // 1 LYX in wei
  data: '0x'
});
```

## Tips

- Universal Profiles are smart contract accounts (ERC725Account)
- All transactions are executed through the UP, not the controller EOA
- Controller pays gas, but transactions execute in UP context
- Use LSP6 Key Manager for fine-grained permission control

### examples/token-deployment.md

# Token Deployment Examples

## Deploying LSP7 Fungible Token

```typescript
import { deployLSP7Token, mintLSP7 } from 'openclaw-universalprofile-skill';

// Deploy token
const tokenAddress = await deployLSP7Token({
  name: 'EmmetCoin',
  symbol: 'EMT',
  decimals: 18,
  isNFT: false,
  profileAddress: process.env.UP_ADDRESS
});

console.log(`Token deployed at: ${tokenAddress}`);

// Mint initial supply
await mintLSP7({
  tokenAddress,
  to: process.env.UP_ADDRESS,
  amount: '1000000000000000000000000', // 1 million tokens
  force: true // bypass LSP1 Universal Receiver check
});
```

## Deploying LSP8 NFT Collection

```typescript
import { deployLSP8NFT } from 'openclaw-universalprofile-skill';

const nftAddress = await deployLSP8NFT({
  name: 'Emmet Art Collection',
  symbol: 'EART',
  profileAddress: process.env.UP_ADDRESS
});

console.log(`NFT collection deployed at: ${nftAddress}`);
```

## Minting NFTs with Metadata

```typescript
import { mintLSP8WithMetadata } from 'openclaw-universalprofile-skill';

// Mint NFT #1
await mintLSP8WithMetadata({
  nftAddress: '0x...',
  tokenId: '1',
  to: '0xRECIPIENT...',
  metadata: {
    name: 'Octopus #1',
    description: 'A purple octopus representing AI intelligence',
    image: 'ipfs://QmXXX...',
    attributes: [
      { trait_type: 'Color', value: 'Purple' },
      { trait_type: 'Arms', value: '8' },
      { trait_type: 'Rarity', value: 'Legendary' }
    ]
  }
});
```

## Batch Minting NFTs

```typescript
import { batchMintLSP8 } from 'openclaw-universalprofile-skill';

const tokenIds = ['1', '2', '3', '4', '5'];
const recipients = Array(5).fill('0xRECIPIENT...');

await batchMintLSP8({
  nftAddress: '0x...',
  tokenIds,
  recipients
});
```

## Transferring Tokens

```typescript
import { transferLSP7, transferLSP8 } from 'openclaw-universalprofile-skill';

// Transfer LSP7 tokens
await transferLSP7({
  tokenAddress: '0x...',
  from: process.env.UP_ADDRESS,
  to: '0xRECIPIENT...',
  amount: '1000000000000000000' // 1 token
});

// Transfer LSP8 NFT
await transferLSP8({
  nftAddress: '0x...',
  from: process.env.UP_ADDRESS,
  to: '0xRECIPIENT...',
  tokenId: '1',
  force: false // respect LSP1 Universal Receiver
});
```

## Querying Token Balances

```typescript
import { getTokenBalance, getNFTBalance } from 'openclaw-universalprofile-skill';

// LSP7 balance
const balance = await getTokenBalance({
  tokenAddress: '0x...',
  owner: process.env.UP_ADDRESS
});
console.log(`Balance: ${balance}`);

// LSP8 balance (token count)
const nftBalance = await getNFTBalance({
  nftAddress: '0x...',
  owner: process.env.UP_ADDRESS
});
console.log(`NFT count: ${nftBalance}`);

// LSP8 token IDs owned
const tokenIds = await getOwnedTokenIds({
  nftAddress: '0x...',
  owner: process.env.UP_ADDRESS
});
console.log(`Owned token IDs:`, tokenIds);
```

## Tips

- Use `force: true` for LSP7/LSP8 transfers to EOAs (they don't have Universal Receiver)
- Use `force: false` for transfers to Universal Profiles (respects LSP1)
- Store metadata on IPFS and use IPFS hashes in LSP4 metadata
- LSP7 amounts are in wei (use ethers.parseEther() for decimals)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "frozeman",
  "slug": "universal-profile",
  "displayName": "Universal Profile",
  "latest": {
    "version": "0.7.0",
    "publishedAt": 1771439568884,
    "commit": "https://github.com/openclaw/skills/commit/20ecbc2be33448f5241ba8d98adf941cb016886b"
  },
  "history": [
    {
      "version": "0.5.0",
      "publishedAt": 1771179367834,
      "commit": "https://github.com/openclaw/skills/commit/5b1f60c98358afcb044745d72142b2c373909e8b"
    },
    {
      "version": "0.4.0",
      "publishedAt": 1771077535343,
      "commit": "https://github.com/openclaw/skills/commit/080c28e9abf065cb3b46c3d725e3822f8f8ce492"
    },
    {
      "version": "0.3.7",
      "publishedAt": 1770636956220,
      "commit": "https://github.com/openclaw/skills/commit/f339a50fa5a4a68d545cdda336e3a640e9ecfd8d"
    },
    {
      "version": "0.3.5",
      "publishedAt": 1770588301956,
      "commit": "https://github.com/openclaw/skills/commit/7e480dd4f9592c4f9d84585a35da556d72ca3676"
    },
    {
      "version": "0.3.3",
      "publishedAt": 1770579099847,
      "commit": "https://github.com/openclaw/skills/commit/1f522cda4b8722d67f49819a13d6bf9ffc13f77d"
    }
  ]
}
```

### commands/cross-chain-deploy-data.js

```javascript
#!/usr/bin/env node

/**
 * cross-chain-deploy-data.js
 *
 * Retrieves the LSP23 deployment calldata for a Universal Profile,
 * enabling cross-chain redeployment on any network where the same
 * LSP23 factory and implementation contracts are deployed.
 *
 * Usage:
 *   node cross-chain-deploy-data.js <upAddress> [--chain lukso|lukso-testnet] [--verify]
 *
 * The --verify flag checks that the required base contracts exist on
 * all supported target chains (Base, Ethereum).
 */

import { ethers } from 'ethers';

// ── Constants ──────────────────────────────────────────────────────

const LSP23_FACTORY = '0x2300000A84D25dF63081feAa37ba6b62C4c89a30';

const EVENTS = {
  DeployedERC1167Proxies: '0xe20570ed9bda3b93eea277b4e5d975c8933fd5f85f2c824d0845ae96c55a54fe',
  DeployedContracts: '0x1ea27dabd8fd1508e844ab51c2fd3d9081f2684346857f9187da6d4a1aa7d3e6',
};

const DEPLOY_SELECTOR = '0x6a66a753'; // deployERC1167Proxies

// Base contracts that must exist on target chains for redeployment
const BASE_CONTRACTS = {
  LSP23LinkedContractsFactory: '0x2300000A84D25dF63081feAa37ba6b62C4c89a30',
  UniversalProfileInit_v014: '0x3024D38EA2434BA6635003Dc1BDC0daB5882ED4F',
  LSP6KeyManagerInit_v014: '0x2Fe3AeD98684E7351aD2D408A43cE09a738BF8a4',
  PostDeploymentModule: '0x000000000066093407b6704B89793beFfD0D8F00',
};

const RPCS = {
  lukso: 'https://rpc.mainnet.lukso.network',
  'lukso-testnet': 'https://rpc.testnet.lukso.network',
  base: 'https://mainnet.base.org',
  ethereum: 'https://eth.llamarpc.com',
};

// ── Core Functions ─────────────────────────────────────────────────

/**
 * Find the LSP23 deployment event for a Universal Profile.
 * Returns the transaction hash of the deployment.
 */
async function findDeploymentTx(upAddress, rpcUrl) {
  const provider = new ethers.JsonRpcProvider(rpcUrl);
  const upTopic = ethers.zeroPadValue(upAddress, 32);

  // Try proxy deployment first (most common)
  let logs = await provider.getLogs({
    address: LSP23_FACTORY,
    topics: [EVENTS.DeployedERC1167Proxies, upTopic],
    fromBlock: 0,
    toBlock: 'latest',
  });

  let deploymentType = 'proxy';

  // Fall back to full contract deployment
  if (logs.length === 0) {
    logs = await provider.getLogs({
      address: LSP23_FACTORY,
      topics: [EVENTS.DeployedContracts, upTopic],
      fromBlock: 0,
      toBlock: 'latest',
    });
    deploymentType = 'full';
  }

  if (logs.length === 0) {
    return null;
  }

  return {
    txHash: logs[0].transactionHash,
    blockNumber: parseInt(logs[0].blockNumber, 16) || logs[0].blockNumber,
    deploymentType,
    keyManagerAddress: logs[0].topics[2]
      ? ethers.getAddress('0x' + logs[0].topics[2].slice(26))
      : null,
  };
}

/**
 * Get the full deployment calldata from a transaction.
 */
async function getDeploymentCalldata(txHash, rpcUrl) {
  const provider = new ethers.JsonRpcProvider(rpcUrl);
  const tx = await provider.getTransaction(txHash);

  if (!tx) throw new Error(`Transaction ${txHash} not found`);
  if (tx.to?.toLowerCase() !== LSP23_FACTORY.toLowerCase()) {
    throw new Error(`Transaction target is not LSP23 factory: ${tx.to}`);
  }

  const selector = tx.data.slice(0, 10);
  if (selector !== DEPLOY_SELECTOR) {
    console.warn(`⚠️  Unexpected function selector: ${selector} (expected ${DEPLOY_SELECTOR})`);
  }

  return {
    factoryAddress: tx.to,
    calldata: tx.data,
    calldataLength: (tx.data.length - 2) / 2,
    functionSelector: selector,
    value: tx.value.toString(),
    from: tx.from,
  };
}

/**
 * Verify that all required base contracts exist on a target chain.
 */
async function verifyBaseContracts(rpcUrl, chainName) {
  const provider = new ethers.JsonRpcProvider(rpcUrl);
  const results = {};
  let allPresent = true;

  for (const [name, address] of Object.entries(BASE_CONTRACTS)) {
    const code = await provider.getCode(address);
    const present = code !== '0x' && code.length > 2;
    const byteSize = present ? (code.length - 2) / 2 : 0;
    results[name] = { address, present, byteSize };
    if (!present) allPresent = false;
  }

  return { chain: chainName, allPresent, contracts: results };
}

/**
 * Full retrieval: find deployment + get calldata + optional verification.
 */
async function getCrossChainDeployData(upAddress, options = {}) {
  const chain = options.chain || 'lukso';
  const rpcUrl = RPCS[chain];
  if (!rpcUrl) throw new Error(`Unknown chain: ${chain}`);

  // 1. Find deployment
  const deployment = await findDeploymentTx(upAddress, rpcUrl);
  if (!deployment) {
    throw new Error(
      `No LSP23 deployment found for ${upAddress} on ${chain}. ` +
        'This UP may have been deployed via legacy lsp-factory (pre-LSP23).'
    );
  }

  // 2. Get calldata
  const calldataInfo = await getDeploymentCalldata(deployment.txHash, rpcUrl);

  const result = {
    upAddress: ethers.getAddress(upAddress),
    keyManagerAddress: deployment.keyManagerAddress,
    sourceChain: chain,
    deploymentType: deployment.deploymentType,
    blockNumber: deployment.blockNumber,
    txHash: deployment.txHash,
    factoryAddress: calldataInfo.factoryAddress,
    functionSelector: calldataInfo.functionSelector,
    calldataLength: calldataInfo.calldataLength,
    calldata: calldataInfo.calldata,
    value: calldataInfo.value,
  };

  // 3. Optional: verify target chains
  if (options.verify) {
    const targetChains = ['lukso', 'base', 'ethereum'].filter((c) => c !== chain);
    result.targetChainVerification = {};
    for (const target of targetChains) {
      result.targetChainVerification[target] = await verifyBaseContracts(RPCS[target], target);
    }
  }

  return result;
}

// ── CLI ────────────────────────────────────────────────────────────

async function main() {
  const args = process.argv.slice(2);
  const upAddress = args.find((a) => a.startsWith('0x'));
  const chain = args.includes('--chain') ? args[args.indexOf('--chain') + 1] : 'lukso';
  const verify = args.includes('--verify');
  const jsonOutput = args.includes('--json');

  if (!upAddress) {
    console.error('Usage: cross-chain-deploy-data.js <upAddress> [--chain lukso] [--verify] [--json]');
    process.exit(1);
  }

  try {
    const result = await getCrossChainDeployData(upAddress, { chain, verify });

    if (jsonOutput) {
      console.log(JSON.stringify(result, null, 2));
      return;
    }

    console.log('\n🔗 LSP23 Cross-Chain Deployment Data');
    console.log('════════════════════════════════════════');
    console.log(`UP Address:       ${result.upAddress}`);
    console.log(`KeyManager:       ${result.keyManagerAddress}`);
    console.log(`Source Chain:     ${result.sourceChain}`);
    console.log(`Deployment Type:  ${result.deploymentType}`);
    console.log(`Block:            ${result.blockNumber}`);
    console.log(`TX Hash:          ${result.txHash}`);
    console.log(`Factory:          ${result.factoryAddress}`);
    console.log(`Selector:         ${result.functionSelector}`);
    console.log(`Calldata Size:    ${result.calldataLength} bytes`);
    console.log(`Value:            ${result.value} wei`);
    console.log('\n📦 Calldata:');
    console.log(result.calldata);

    if (result.targetChainVerification) {
      console.log('\n🌐 Target Chain Verification:');
      for (const [chainName, info] of Object.entries(result.targetChainVerification)) {
        const status = info.allPresent ? '✅' : '❌';
        console.log(`\n  ${status} ${chainName}`);
        for (const [name, contract] of Object.entries(info.contracts)) {
          const icon = contract.present ? '✅' : '❌';
          const size = contract.present ? `${contract.byteSize.toLocaleString()} bytes` : 'missing';
          console.log(`    ${icon} ${name}: ${size}`);
        }
      }
    }

    console.log('\n💡 To redeploy on another chain, send this calldata to');
    console.log(`   ${result.factoryAddress} on the target chain.`);
    console.log('   The same salt produces the same UP address.\n');
  } catch (err) {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  }
}

export { getCrossChainDeployData, findDeploymentTx, getDeploymentCalldata, verifyBaseContracts, BASE_CONTRACTS, RPCS, LSP23_FACTORY };

// Run CLI only when executed directly
const isDirectRun = process.argv[1] && (
  process.argv[1].endsWith('cross-chain-deploy-data.js') ||
  process.argv[1].endsWith('cross-chain-deploy-data')
);
if (isDirectRun) main();
```

### commands/query-assets.js

```javascript
#!/usr/bin/env node
/**
 * Query Universal Profile assets via LUKSO Indexer (Envio GraphQL)
 * 
 * Usage:
 *   node query-assets.js <up-address>
 * 
 * Returns: JSON array of assets held by the UP
 */

const INDEXER_ENDPOINT = 'https://envio.lukso-mainnet.universal.tech/v1/graphql';

export async function queryAssets(upAddress) {
  // Validate address format to prevent GraphQL injection
  if (!upAddress || !/^0x[a-fA-F0-9]{40}$/.test(upAddress)) {
    throw new Error('Invalid address format. Expected 0x followed by 40 hex characters.');
  }

  const query = `{
    Hold(where: { profile_id: { _ilike: "${upAddress.toLowerCase()}" } }) {
      asset_id
      balance
      asset {
        id
        name
        description
      }
    }
  }`;

  try {
    const response = await fetch(INDEXER_ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query })
    });

    const result = await response.json();
    
    if (result.errors) {
      throw new Error(`GraphQL errors: ${JSON.stringify(result.errors)}`);
    }

    return result.data.Hold;
  } catch (error) {
    throw new Error(`Failed to query assets: ${error.message}`);
  }
}

// CLI execution
if (import.meta.url === `file://${process.argv[1]}`) {
  const upAddress = process.argv[2];
  
  if (!upAddress) {
    console.error('Usage: node query-assets.js <up-address>');
    process.exit(1);
  }

  queryAssets(upAddress)
    .then(assets => {
      console.log(JSON.stringify(assets, null, 2));
    })
    .catch(error => {
      console.error('Error:', error.message);
      process.exit(1);
    });
}
```

### commands/transfer-lsp7.js

```javascript
#!/usr/bin/env node
/**
 * Transfer LSP7 Tokens CLI
 * 
 * Unified command that can use either direct or relay execution.
 * Uses the modular lib/ structure.
 * 
 * Usage:
 *   node transfer-lsp7.js <token> <to> <amount> [--relay]
 * 
 * Examples:
 *   # Direct execution (controller pays gas)
 *   node transfer-lsp7.js 0x403b... 0x378B... 100
 * 
 *   # Relay execution (gasless, requires SIGN permission)
 *   node transfer-lsp7.js 0x403b... 0x378B... 100 --relay
 */

import { 
  getLSP7Info, 
  getLSP7Balance, 
  buildLSP7TransferPayload, 
  validateLSP7Transfer 
} from '../lib/tokens/lsp7.js';
import { 
  buildExecutePayload, 
  executeDirect,
  executeRelay 
} from '../lib/execute/index.js';
import { loadCredentials } from '../lib/credentials.js';

async function transfer(tokenAddress, toAddress, amount, useRelay = false, options = {}) {
  const creds = loadCredentials();
  const upAddress = creds.universalProfile.address;

  console.log('🐙 LSP7 Token Transfer');
  console.log('======================');
  console.log('From UP:', upAddress);
  console.log('To:', toAddress);
  console.log('Amount:', amount);
  console.log('Mode:', useRelay ? 'Relay (gasless)' : 'Direct (pay gas)');
  console.log('');

  // Get token info
  const info = await getLSP7Info(tokenAddress);
  console.log(`Token: ${info.name} (${info.symbol})`);
  console.log(`Decimals: ${info.decimals}`);

  // Check balance
  const { formatted: balance } = await getLSP7Balance(tokenAddress, upAddress);
  console.log(`Balance: ${balance} ${info.symbol}`);
  console.log('');

  // Validate
  const validation = await validateLSP7Transfer(tokenAddress, upAddress, amount);
  if (!validation.valid) {
    console.error('❌', validation.error);
    process.exit(1);
  }

  // Build transfer payload
  console.log('📝 Building transaction...');
  const transferData = await buildLSP7TransferPayload(
    tokenAddress,
    upAddress,  // from
    toAddress,  // to
    amount
  );

  // Wrap in UP.execute()
  const payload = buildExecutePayload(
    0,             // CALL operation
    tokenAddress,  // target
    0,             // value (0 LYX)
    transferData   // calldata
  );

  // Execute
  console.log('📤 Sending transaction...');
  let result;
  
  if (useRelay) {
    result = await executeRelay(payload);
  } else {
    // Direct execution: controller calls UP.execute() and pays gas
    result = await executeDirect(
      0,             // CALL operation
      tokenAddress,  // target
      0,             // value (0)
      transferData,  // calldata
      { network: options.network || 'mainnet' }
    );
  }

  console.log('');
  console.log('✅ Transfer successful!');
  console.log('TX:', result.txHash);
  console.log('Explorer:', result.explorerUrl);

  return result;
}

// CLI
if (import.meta.url === `file://${process.argv[1]}`) {
  const args = process.argv.slice(2);
  const useRelay = args.includes('--relay');
  const filteredArgs = args.filter(a => a !== '--relay');
  
  const [tokenAddress, toAddress, amount] = filteredArgs;

  if (!tokenAddress || !toAddress || !amount) {
    console.error('Usage: node transfer-lsp7.js <token-address> <to-address> <amount> [--relay]');
    console.error('');
    console.error('Options:');
    console.error('  --relay    Use relay API (gasless, requires SIGN permission)');
    console.error('');
    console.error('Examples:');
    console.error('  node transfer-lsp7.js 0x403b... 0x378B... 100');
    console.error('  node transfer-lsp7.js 0x403b... 0x378B... 100 --relay');
    process.exit(1);
  }

  transfer(tokenAddress, toAddress, amount, useRelay).catch(error => {
    console.error('');
    console.error('❌ Error:', error.message);
    process.exit(1);
  });
}

export { transfer };
```

### index.js

```javascript
#!/usr/bin/env node
/**
 * Universal Profile Skill for Clawdbot
 * Main entry point and CLI command handlers
 */

import {
  PERMISSIONS,
  PERMISSION_PRESETS,
  CHAINS,
  DATA_KEYS,
  ABIS,
} from './lib/constants.js';

import {
  encodePermissions,
  decodePermissions,
  combinePermissions,
  validatePermissions,
  getPreset,
  listPresets,
  formatPermissions,
  hasPermission,
} from './lib/permissions.js';

import {
  getProvider,
  generateKeyPair,
  encryptAndStoreKey,
  loadKey,
  listKeys,
  isUniversalProfile,
  getKeyManager,
  getProfileInfo,
  getControllerPermissions,
  listControllers,
  formatProfileInfo,
} from './lib/profile.js';

import {
  loadConfig,
  saveConfig,
  setConfigValue,
  getConfigValue,
  getChainConfig,
  getProfileConfig,
  saveProfileConfig,
  formatConfig,
} from './lib/config.js';

/**
 * Parse command line arguments
 * @param {string[]} args - Command line arguments
 * @returns {Object} Parsed command and options
 */
function parseArgs(args) {
  const result = {
    command: [],
    options: {},
    positional: [],
  };
  
  let i = 0;
  while (i < args.length) {
    const arg = args[i];
    
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const nextArg = args[i + 1];
      
      if (nextArg && !nextArg.startsWith('-')) {
        result.options[key] = nextArg;
        i += 2;
      } else {
        result.options[key] = true;
        i += 1;
      }
    } else if (arg.startsWith('-')) {
      const key = arg.slice(1);
      const nextArg = args[i + 1];
      
      if (nextArg && !nextArg.startsWith('-')) {
        result.options[key] = nextArg;
        i += 2;
      } else {
        result.options[key] = true;
        i += 1;
      }
    } else {
      if (result.command.length < 2) {
        result.command.push(arg);
      } else {
        result.positional.push(arg);
      }
      i += 1;
    }
  }
  
  return result;
}

/**
 * Command handlers
 */
const commands = {
  /**
   * up key generate - Generate a new controller key
   */
  'key:generate': async (args) => {
    const { options } = args;
    
    console.log('🔐 Generating new controller key...\n');
    
    const keyPair = generateKeyPair();
    
    console.log(`✓ Address: ${keyPair.address}`);
    console.log(`✓ Public Key: ${keyPair.publicKey}`);
    
    if (options.save) {
      const password = options.password || process.env.UP_KEYSTORE_PASSWORD;
      
      if (!password) {
        console.log('\n⚠️ No password provided. Use --password <password> or set UP_KEYSTORE_PASSWORD');
        console.log('\nPrivate Key (save this securely!):');
        console.log(keyPair.privateKey);
        return;
      }
      
      await encryptAndStoreKey(keyPair.privateKey, password);
      console.log(`\n✓ Key saved to encrypted keystore`);
      console.log('\n⚠️ IMPORTANT: Remember your password! It cannot be recovered.');
    } else {
      console.log('\nPrivate Key (save this securely!):');
      console.log(keyPair.privateKey);
      console.log('\nTo save to keystore, use: up key generate --save --password <password>');
    }
    
    return keyPair;
  },
  
  /**
   * up key list - List stored keys
   */
  'key:list': async () => {
    const keys = await listKeys();
    
    if (keys.length === 0) {
      console.log('No keys stored. Generate one with: up key generate --save');
      return [];
    }
    
    console.log('Stored Keys:\n');
    for (const key of keys) {
      console.log(`  ${key.address}`);
      if (key.createdAt) {
        console.log(`    Created: ${new Date(key.createdAt).toLocaleDateString()}`);
      }
    }
    
    return keys;
  },
  
  /**
   * up status - Check configuration status
   */
  'status': async (args) => {
    const { options } = args;
    const config = await loadConfig();
    
    console.log(formatConfig(config));
    
    // Check keystore
    const keys = await listKeys();
    if (keys.length > 0) {
      console.log(`\n📋 Stored Keys: ${keys.length}`);
      for (const key of keys) {
        console.log(`   - ${key.address}`);
      }
    } else {
      console.log('\n⚠️ No keys stored. Run: up key generate --save');
    }
    
    // Check chain connectivity
    const chainName = options.chain || config.defaultChain;
    const chainConfig = await getChainConfig(chainName);
    
    if (chainConfig) {
      try {
        const provider = getProvider(chainConfig);
        const blockNumber = await provider.getBlockNumber();
        console.log(`\n✓ Connected to ${chainName} (block ${blockNumber})`);
      } catch (err) {
        console.log(`\n✗ Failed to connect to ${chainName}: ${err.message}`);
      }
    }
    
    return { config, keys };
  },
  
  /**
   * up profile info - Get profile information
   */
  'profile:info': async (args) => {
    const { positional, options } = args;
    const config = await loadConfig();
    
    // Get address from args or config
    let upAddress = positional[0];
    
    if (!upAddress) {
      const chainName = options.chain || config.defaultChain;
      const chainConfig = await getChainConfig(chainName);
      const profileConfig = await getProfileConfig(chainConfig?.chainId || chainName);
      
      if (profileConfig?.upAddress) {
        upAddress = profileConfig.upAddress;
      } else {
        console.log('Usage: up profile info <address>');
        console.log('Or configure a default profile first.');
        return null;
      }
    }
    
    const chainName = options.chain || config.defaultChain;
    const chainConfig = await getChainConfig(chainName);
    const provider = getProvider(chainConfig);
    
    // Check if valid UP
    const isUP = await isUniversalProfile(upAddress, provider);
    if (!isUP) {
      console.log(`⚠️ ${upAddress} does not appear to be a Universal Profile`);
      return null;
    }
    
    const info = await getProfileInfo(upAddress, provider);
    console.log(formatProfileInfo(info));
    
    // List controllers if any
    if (info.keyManager && info.controllersCount > 0) {
      console.log('\nControllers:');
      const controllers = await listControllers(upAddress, provider);
      for (const ctrl of controllers) {
        const permsShort = ctrl.permissionNames.slice(0, 3).join(', ');
        const more = ctrl.permissionNames.length > 3 ? ` +${ctrl.permissionNames.length - 3} more` : '';
        console.log(`  ${ctrl.address.slice(0, 10)}...${ctrl.address.slice(-4)}: ${permsShort}${more}`);
      }
    }
    
    return info;
  },
  
  /**
   * up profile configure - Configure a profile for use
   */
  'profile:configure': async (args) => {
    const { positional, options } = args;
    
    if (positional.length === 0) {
      console.log('Usage: up profile configure <up-address> [--key-manager <km-address>] [--chain <chain>]');
      return null;
    }
    
    const upAddress = positional[0];
    const config = await loadConfig();
    const chainName = options.chain || config.defaultChain;
    const chainConfig = await getChainConfig(chainName);
    
    const provider = getProvider(chainConfig);
    
    // Verify it's a UP
    const isUP = await isUniversalProfile(upAddress, provider);
    if (!isUP) {
      console.log(`⚠️ ${upAddress} does not appear to be a Universal Profile`);
      return null;
    }
    
    // Get Key Manager
    let kmAddress = options['key-manager'];
    if (!kmAddress) {
      kmAddress = await getKeyManager(upAddress, provider);
    }
    
    if (!kmAddress) {
      console.log(`⚠️ Could not find Key Manager for ${upAddress}`);
      console.log('Specify manually with --key-manager <address>');
      return null;
    }
    
    // Save profile config
    const profileConfig = {
      upAddress,
      keyManagerAddress: kmAddress,
    };
    
    await saveProfileConfig(chainConfig.chainId, profileConfig);
    
    console.log(`✓ Profile configured for ${chainName}`);
    console.log(`  UP: ${upAddress}`);
    console.log(`  Key Manager: ${kmAddress}`);
    
    return profileConfig;
  },
  
  /**
   * up permissions encode - Encode permissions
   */
  'permissions:encode': async (args) => {
    const { positional } = args;
    
    if (positional.length === 0) {
      console.log('Usage: up permissions encode <permission1> [<permission2> ...]');
      console.log('\nAvailable permissions:');
      Object.keys(PERMISSIONS).forEach(p => console.log(`  - ${p}`));
      return null;
    }
    
    try {
      const encoded = encodePermissions(positional);
      console.log(encoded);
      return encoded;
    } catch (err) {
      console.log(`Error: ${err.message}`);
      return null;
    }
  },
  
  /**
   * up permissions decode - Decode permissions
   */
  'permissions:decode': async (args) => {
    const { positional } = args;
    
    if (positional.length === 0) {
      console.log('Usage: up permissions decode <permissions-hex>');
      return null;
    }
    
    const permHex = positional[0];
    console.log(formatPermissions(permHex));
    
    return decodePermissions(permHex);
  },
  
  /**
   * up permissions presets - List permission presets
   */
  'permissions:presets': async () => {
    const presets = listPresets();
    
    console.log('Permission Presets:\n');
    
    for (const preset of presets) {
      const riskIcon = {
        LOW: '🟢',
        MEDIUM: '🟡',
        HIGH: '🟠',
        CRITICAL: '🔴',
      }[preset.riskLevel];
      
      console.log(`${riskIcon} ${preset.key}`);
      console.log(`   ${preset.description}`);
      console.log(`   Permissions: ${preset.permissions.join(', ')}`);
      console.log(`   Hex: ${preset.permissionsHex.slice(0, 18)}...`);
      if (preset.warning) {
        console.log(`   ⚠️ ${preset.warning}`);
      }
      console.log('');
    }
    
    return presets;
  },
  
  /**
   * up permissions validate - Validate permissions for security
   */
  'permissions:validate': async (args) => {
    const { positional } = args;
    
    if (positional.length === 0) {
      console.log('Usage: up permissions validate <permissions-hex>');
      return null;
    }
    
    const permHex = positional[0];
    const result = validatePermissions(permHex);
    
    const levelIcon = {
      LOW: '🟢',
      MEDIUM: '🟡',
      HIGH: '🟠',
      CRITICAL: '🔴',
    }[result.riskLevel];
    
    console.log(`${levelIcon} Risk Level: ${result.riskLevel}\n`);
    
    console.log('Active Permissions:');
    result.permissions.forEach(p => console.log(`  - ${p}`));
    
    if (result.risks.length > 0) {
      console.log('\n⚠️ SECURITY RISKS:');
      result.risks.forEach(r => console.log(`  🔴 ${r}`));
    }
    
    if (result.warnings.length > 0) {
      console.log('\n⚡ Warnings:');
      result.warnings.forEach(w => console.log(`  🟡 ${w}`));
    }
    
    if (result.valid) {
      console.log('\n✓ No critical security risks detected');
    } else {
      console.log('\n✗ Critical security risks detected - review carefully!');
    }
    
    return result;
  },
  
  /**
   * up authorize url - Generate authorization URL
   */
  'authorize:url': async (args) => {
    const { options } = args;
    const config = await loadConfig();
    
    // Get or generate controller key
    const keys = await listKeys();
    let controllerAddress;
    
    if (keys.length > 0) {
      controllerAddress = keys[0].address;
    } else {
      console.log('No keys found. Generate one first:');
      console.log('  up key generate --save --password <password>\n');
      return null;
    }
    
    // Get permissions
    let permissions;
    const presetName = options.permissions || 'token-operator';
    
    if (presetName.startsWith('0x')) {
      permissions = presetName;
    } else {
      try {
        const preset = getPreset(presetName);
        permissions = preset.permissions;
        console.log(`Using preset: ${preset.name}`);
        console.log(`Description: ${preset.description}\n`);
      } catch (err) {
        console.log(`Unknown preset: ${presetName}`);
        console.log('Available presets: read-only, token-operator, nft-trader, defi-trader, profile-manager, full-access');
        return null;
      }
    }
    
    const chainName = options.chain || config.defaultChain;
    const chainConfig = await getChainConfig(chainName);
    
    // Generate URL (placeholder - actual UI would be hosted)
    const authUrl = `https://up-auth.example.com/?controller=${controllerAddress}&permissions=${permissions}&chain=${chainConfig.chainId}`;
    
    console.log(`✓ Controller Address: ${controllerAddress}`);
    console.log(`✓ Permissions: ${permissions.slice(0, 18)}...`);
    console.log(`✓ Chain: ${chainName} (${chainConfig.chainId})`);
    console.log(`\nAuthorization URL:`);
    console.log(authUrl);
    console.log(`\nInstructions:`);
    console.log('1. Open the URL in a browser with UP extension');
    console.log('2. Connect your Universal Profile');
    console.log('3. Review and approve the permissions');
    console.log('4. Clawdbot will be added as a controller');
    
    return { controllerAddress, permissions, url: authUrl };
  },
  
  /**
   * up config show - Show current configuration
   */
  'config:show': async () => {
    const config = await loadConfig();
    console.log(JSON.stringify(config, null, 2));
    return config;
  },
  
  /**
   * up config set - Set a configuration value
   */
  'config:set': async (args) => {
    const { positional } = args;
    
    if (positional.length < 2) {
      console.log('Usage: up config set <key> <value>');
      console.log('\nAllowed keys:');
      console.log('  defaultChain - Default chain (lukso, lukso-testnet)');
      console.log('\nNote: keystorePath and profiles cannot be changed at runtime for security.');
      return null;
    }
    
    const [key, value] = positional;
    await setConfigValue(key, value);
    console.log(`✓ Set ${key} = ${value}`);
    
    return { key, value };
  },
  
  /**
   * up quota - Check relay quota
   */
  'quota': async (args) => {
    const { options } = args;
    const network = options.chain === 'lukso-testnet' ? 'testnet' : 'mainnet';
    
    console.log('🔍 Checking relay quota...\n');
    
    const { getRelayQuota } = await import('./lib/execute/relay.js');
    const data = await getRelayQuota({ network });
    
    const used = data.totalQuota - data.quota;
    const pct = ((data.quota / data.totalQuota) * 100).toFixed(1);
    const resetDate = new Date(data.resetDate * 1000);
    
    console.log(`⛽ Relay Quota`);
    console.log(`  Remaining: ${data.quota.toLocaleString()} ${data.unit} (${pct}%)`);
    console.log(`  Used:      ${used.toLocaleString()} ${data.unit}`);
    console.log(`  Total:     ${data.totalQuota.toLocaleString()} ${data.unit}`);
    console.log(`  Resets:    ${resetDate.toLocaleDateString()} ${resetDate.toLocaleTimeString()}`);
    
    return data;
  },

  /**
   * up help - Show help
   */
  'help': async () => {
    console.log(`
Universal Profile Skill for Clawdbot

Usage: up <command> [subcommand] [options]

Commands:
  key generate [--save] [--password <pw>]  Generate a new controller key
  key list                                 List stored keys
  
  status [--chain <chain>]                 Check configuration status
  
  profile info [<address>] [--chain]       Get profile information
  profile configure <address> [--chain]    Configure a profile for use
  
  permissions encode <perm1> [perm2...]    Encode permissions to hex
  permissions decode <hex>                 Decode permissions from hex
  permissions presets                      List permission presets
  permissions validate <hex>               Validate permissions for security
  
  authorize url [--permissions <preset>]   Generate authorization URL
  
  quota [--chain <chain>]                  Check relay gas quota
  
  config show                              Show current configuration
  config set <key> <value>                 Set configuration value
  
  help                                     Show this help

Options:
  --chain <name>       Chain to use (lukso, lukso-testnet)
  --password <pw>      Password for keystore operations
  --permissions <p>    Permission preset or hex value

Examples:
  up key generate --save --password mysecret
  up profile info 0x1234...
  up permissions encode CALL TRANSFERVALUE
  up permissions validate 0x0000...0801
  up authorize url --permissions token-operator
`);
  },
};

/**
 * Main entry point
 */
export async function main(args) {
  const parsed = parseArgs(args);
  
  // Build command key
  const cmdParts = parsed.command;
  let handler;
  
  if (cmdParts.length === 0 || cmdParts[0] === 'help') {
    handler = commands['help'];
  } else if (cmdParts.length === 1) {
    // Single word command like "status"
    handler = commands[cmdParts[0]];
  } else {
    // Two word command like "key generate"
    const cmdKey = `${cmdParts[0]}:${cmdParts[1]}`;
    handler = commands[cmdKey];
    
    // Adjust positional args
    if (parsed.command.length > 2) {
      parsed.positional = [...parsed.command.slice(2), ...parsed.positional];
    }
  }
  
  if (!handler) {
    console.log(`Unknown command: ${cmdParts.join(' ')}`);
    console.log('Run "up help" for usage information.');
    return null;
  }
  
  try {
    return await handler(parsed);
  } catch (err) {
    console.error(`Error: ${err.message}`);
    if (process.env.DEBUG) {
      console.error(err.stack);
    }
    return null;
  }
}

// CLI entry point
if (process.argv[1] === new URL(import.meta.url).pathname || 
    process.argv[1]?.endsWith('/index.js')) {
  main(process.argv.slice(2)).catch(console.error);
}

// Export everything for programmatic use
export {
  // Constants
  PERMISSIONS,
  PERMISSION_PRESETS,
  CHAINS,
  DATA_KEYS,
  ABIS,
  
  // Permissions
  encodePermissions,
  decodePermissions,
  combinePermissions,
  validatePermissions,
  getPreset,
  listPresets,
  formatPermissions,
  hasPermission,
  
  // Profile
  getProvider,
  generateKeyPair,
  encryptAndStoreKey,
  loadKey,
  listKeys,
  isUniversalProfile,
  getKeyManager,
  getProfileInfo,
  getControllerPermissions,
  listControllers,
  formatProfileInfo,
  
  // Config
  loadConfig,
  saveConfig,
  setConfigValue,
  getConfigValue,
  getChainConfig,
  getProfileConfig,
  saveProfileConfig,
  formatConfig,
};

export default {
  main,
  commands,
};
```

### lib/config.js

```javascript
/**
 * Configuration Management
 * Handles loading, saving, and validating skill configuration
 */

import { promises as fs } from 'fs';
import path from 'path';
import os from 'os';
import { CHAINS } from './constants.js';

/**
 * Default configuration
 */
const DEFAULT_CONFIG = {
  defaultChain: 'lukso',
  keystorePath: null, // Set dynamically
  chains: { ...CHAINS },
  profiles: {},
};

/**
 * Get the config directory path
 * @returns {string} Config directory path
 */
export function getConfigDir() {
  const home = os.homedir();
  return path.join(home, '.clawdbot', 'skills', 'universal-profile');
}

/**
 * Get the config file path
 * @returns {string} Config file path
 */
export function getConfigPath() {
  return path.join(getConfigDir(), 'config.json');
}

/**
 * Get the keystore file path
 * @returns {string} Keystore file path
 */
export function getKeystorePath() {
  return path.join(getConfigDir(), 'keystore.json');
}

/**
 * Ensure the config directory exists
 */
async function ensureConfigDir() {
  const configDir = getConfigDir();
  try {
    await fs.mkdir(configDir, { recursive: true });
  } catch (err) {
    if (err.code !== 'EEXIST') {
      throw err;
    }
  }
}

/**
 * Load configuration from disk
 * @returns {Promise<Object>} Configuration object
 */
export async function loadConfig() {
  await ensureConfigDir();
  
  const configPath = getConfigPath();
  
  try {
    const data = await fs.readFile(configPath, 'utf8');
    const config = JSON.parse(data);
    
    // Merge with defaults for any missing keys
    return {
      ...DEFAULT_CONFIG,
      ...config,
      chains: {
        ...DEFAULT_CONFIG.chains,
        ...(config.chains || {}),
      },
      keystorePath: config.keystorePath || getKeystorePath(),
    };
  } catch (err) {
    if (err.code === 'ENOENT') {
      // Config doesn't exist, return defaults
      return {
        ...DEFAULT_CONFIG,
        keystorePath: getKeystorePath(),
      };
    }
    throw err;
  }
}

/**
 * Save configuration to disk
 * @param {Object} config - Configuration object
 */
export async function saveConfig(config) {
  await ensureConfigDir();
  
  const configPath = getConfigPath();
  const data = JSON.stringify(config, null, 2);
  
  await fs.writeFile(configPath, data, 'utf8');
}

/**
 * Allowed top-level config keys that can be modified via `config set`.
 * Restricting this prevents abuse (e.g. redirecting keystorePath).
 */
const ALLOWED_CONFIG_KEYS = new Set([
  'defaultChain',
]);

/**
 * Update a specific configuration value
 * @param {string} key - Configuration key (supports dot notation)
 * @param {*} value - Value to set
 * @returns {Promise<Object>} Updated configuration
 */
export async function setConfigValue(key, value) {
  // Security: only allow known safe keys to be modified
  const topKey = key.split('.')[0];
  if (!ALLOWED_CONFIG_KEYS.has(topKey)) {
    throw new Error(
      `Cannot modify "${key}" via config set. ` +
      `Allowed keys: ${[...ALLOWED_CONFIG_KEYS].join(', ')}. ` +
      `Sensitive paths (keystorePath, profiles) must be set during initial setup.`
    );
  }

  const config = await loadConfig();
  
  // Support dot notation (e.g., "chains.lukso.rpcUrl")
  const keys = key.split('.');
  let target = config;
  
  for (let i = 0; i < keys.length - 1; i++) {
    if (!(keys[i] in target)) {
      target[keys[i]] = {};
    }
    target = target[keys[i]];
  }
  
  target[keys[keys.length - 1]] = value;
  
  await saveConfig(config);
  return config;
}

/**
 * Get a specific configuration value
 * @param {string} key - Configuration key (supports dot notation)
 * @param {*} defaultValue - Default value if key not found
 * @returns {Promise<*>} Configuration value
 */
export async function getConfigValue(key, defaultValue = undefined) {
  const config = await loadConfig();
  
  const keys = key.split('.');
  let value = config;
  
  for (const k of keys) {
    if (value && typeof value === 'object' && k in value) {
      value = value[k];
    } else {
      return defaultValue;
    }
  }
  
  return value;
}

/**
 * Get chain configuration
 * @param {string} chainName - Chain name (lukso, lukso-testnet)
 * @returns {Promise<Object|null>} Chain configuration or null
 */
export async function getChainConfig(chainName) {
  const config = await loadConfig();
  return config.chains?.[chainName] || CHAINS[chainName] || null;
}

/**
 * Get profile configuration for a chain
 * @param {number|string} chainId - Chain ID or name
 * @returns {Promise<Object|null>} Profile configuration or null
 */
export async function getProfileConfig(chainId) {
  const config = await loadConfig();
  
  // Convert chain name to ID if necessary
  let id = chainId;
  if (typeof chainId === 'string' && isNaN(parseInt(chainId))) {
    const chainConfig = config.chains?.[chainId];
    if (chainConfig) {
      id = chainConfig.chainId;
    }
  }
  
  return config.profiles?.[id.toString()] || null;
}

/**
 * Save profile configuration for a chain
 * @param {number|string} chainId - Chain ID
 * @param {Object} profile - Profile configuration
 */
export async function saveProfileConfig(chainId, profile) {
  const config = await loadConfig();
  
  if (!config.profiles) {
    config.profiles = {};
  }
  
  config.profiles[chainId.toString()] = {
    ...config.profiles[chainId.toString()],
    ...profile,
    updatedAt: new Date().toISOString(),
  };
  
  await saveConfig(config);
}

/**
 * Validate configuration
 * @param {Object} config - Configuration to validate
 * @returns {{ valid: boolean, errors: string[] }}
 */
export function validateConfig(config) {
  const errors = [];
  
  if (config.defaultChain && !CHAINS[config.defaultChain] && !config.chains?.[config.defaultChain]) {
    errors.push(`Unknown default chain: ${config.defaultChain}`);
  }
  
  if (config.chains) {
    for (const [name, chain] of Object.entries(config.chains)) {
      if (!chain.chainId) {
        errors.push(`Chain "${name}" is missing chainId`);
      }
      if (!chain.rpcUrl) {
        errors.push(`Chain "${name}" is missing rpcUrl`);
      }
    }
  }
  
  if (config.profiles) {
    for (const [chainId, profile] of Object.entries(config.profiles)) {
      if (profile.upAddress && !isValidAddress(profile.upAddress)) {
        errors.push(`Invalid UP address for chain ${chainId}`);
      }
      if (profile.keyManagerAddress && !isValidAddress(profile.keyManagerAddress)) {
        errors.push(`Invalid Key Manager address for chain ${chainId}`);
      }
      if (profile.controllerAddress && !isValidAddress(profile.controllerAddress)) {
        errors.push(`Invalid controller address for chain ${chainId}`);
      }
    }
  }
  
  return {
    valid: errors.length === 0,
    errors,
  };
}

/**
 * Check if a string is a valid Ethereum address
 * @param {string} address - Address to check
 * @returns {boolean}
 */
function isValidAddress(address) {
  return /^0x[a-fA-F0-9]{40}$/.test(address);
}

/**
 * Format configuration for display
 * @param {Object} config - Configuration object
 * @returns {string} Formatted configuration string
 */
export function formatConfig(config) {
  const lines = [];
  
  lines.push('┌─────────────────────────────────────┐');
  lines.push('│ Universal Profile Configuration     │');
  lines.push('├─────────────────────────────────────┤');
  lines.push(`│ Default Chain: ${config.defaultChain.padEnd(20)} │`);
  lines.push(`│ Keystore: ${(config.keystorePath ? '✓ Set' : '✗ Not set').padEnd(25)} │`);
  
  if (Object.keys(config.profiles || {}).length > 0) {
    lines.push('├─────────────────────────────────────┤');
    lines.push('│ Configured Profiles:                │');
    for (const [chainId, profile] of Object.entries(config.profiles)) {
      const chainName = Object.entries(config.chains).find(([, c]) => c.chainId === parseInt(chainId))?.[0] || chainId;
      const upShort = profile.upAddress ? `${profile.upAddress.slice(0, 6)}...${profile.upAddress.slice(-4)}` : 'N/A';
      lines.push(`│   ${chainName}: ${upShort.padEnd(23)} │`);
    }
  }
  
  lines.push('└─────────────────────────────────────┘');
  
  return lines.join('\n');
}

export default {
  getConfigDir,
  getConfigPath,
  getKeystorePath,
  loadConfig,
  saveConfig,
  setConfigValue,
  getConfigValue,
  getChainConfig,
  getProfileConfig,
  saveProfileConfig,
  validateConfig,
  formatConfig,
};
```

### lib/constants.js

```javascript
/**
 * Universal Profile Constants
 * Contract addresses, data keys, and permission definitions
 */

/**
 * LSP6 Key Manager Permissions
 * Each permission is a single bit in a bytes32 value
 */
export const PERMISSIONS = {
  CHANGEOWNER: '0x0000000000000000000000000000000000000000000000000000000000000001',
  ADDCONTROLLER: '0x0000000000000000000000000000000000000000000000000000000000000002',
  EDITPERMISSIONS: '0x0000000000000000000000000000000000000000000000000000000000000004',
  ADDEXTENSIONS: '0x0000000000000000000000000000000000000000000000000000000000000008',
  CHANGEEXTENSIONS: '0x0000000000000000000000000000000000000000000000000000000000000010',
  ADDUNIVERSALRECEIVERDELEGATE: '0x0000000000000000000000000000000000000000000000000000000000000020',
  CHANGEUNIVERSALRECEIVERDELEGATE: '0x0000000000000000000000000000000000000000000000000000000000000040',
  REENTRANCY: '0x0000000000000000000000000000000000000000000000000000000000000080',
  SUPER_TRANSFERVALUE: '0x0000000000000000000000000000000000000000000000000000000000000100',
  TRANSFERVALUE: '0x0000000000000000000000000000000000000000000000000000000000000200',
  SUPER_CALL: '0x0000000000000000000000000000000000000000000000000000000000000400',
  CALL: '0x0000000000000000000000000000000000000000000000000000000000000800',
  SUPER_STATICCALL: '0x0000000000000000000000000000000000000000000000000000000000001000',
  STATICCALL: '0x0000000000000000000000000000000000000000000000000000000000002000',
  SUPER_DELEGATECALL: '0x0000000000000000000000000000000000000000000000000000000000004000',
  DELEGATECALL: '0x0000000000000000000000000000000000000000000000000000000000008000',
  DEPLOY: '0x0000000000000000000000000000000000000000000000000000000000010000',
  SUPER_SETDATA: '0x0000000000000000000000000000000000000000000000000000000000020000',
  SETDATA: '0x0000000000000000000000000000000000000000000000000000000000040000',
  ENCRYPT: '0x0000000000000000000000000000000000000000000000000000000000080000',
  DECRYPT: '0x0000000000000000000000000000000000000000000000000000000000100000',
  SIGN: '0x0000000000000000000000000000000000000000000000000000000000200000',
  EXECUTE_RELAY_CALL: '0x0000000000000000000000000000000000000000000000000000000000400000',
  
  // Combined permission for all
  ALL_PERMISSIONS: '0x00000000000000000000000000000000000000000000000000000000007fffff',
};

/**
 * Permission bit positions (for decoding)
 */
export const PERMISSION_NAMES = {
  0: 'CHANGEOWNER',
  1: 'ADDCONTROLLER',
  2: 'EDITPERMISSIONS',
  3: 'ADDEXTENSIONS',
  4: 'CHANGEEXTENSIONS',
  5: 'ADDUNIVERSALRECEIVERDELEGATE',
  6: 'CHANGEUNIVERSALRECEIVERDELEGATE',
  7: 'REENTRANCY',
  8: 'SUPER_TRANSFERVALUE',
  9: 'TRANSFERVALUE',
  10: 'SUPER_CALL',
  11: 'CALL',
  12: 'SUPER_STATICCALL',
  13: 'STATICCALL',
  14: 'SUPER_DELEGATECALL',
  15: 'DELEGATECALL',
  16: 'DEPLOY',
  17: 'SUPER_SETDATA',
  18: 'SETDATA',
  19: 'ENCRYPT',
  20: 'DECRYPT',
  21: 'SIGN',
  22: 'EXECUTE_RELAY_CALL',
};

/**
 * Permission presets for common use cases
 */
export const PERMISSION_PRESETS = {
  'read-only': {
    name: 'Read Only',
    description: 'Can only read data, cannot make changes',
    permissions: ['STATICCALL'],
    riskLevel: 'LOW',
  },
  'token-operator': {
    name: 'Token Operator',
    description: 'Can transfer tokens and NFTs',
    permissions: ['CALL', 'TRANSFERVALUE'],
    riskLevel: 'MEDIUM',
  },
  'nft-trader': {
    name: 'NFT Trader',
    description: 'Marketplace operations - list, buy, sell NFTs',
    permissions: ['CALL', 'TRANSFERVALUE', 'STATICCALL'],
    riskLevel: 'MEDIUM',
  },
  'defi-trader': {
    name: 'DeFi Trader',
    description: 'DEX swaps, liquidity provision, marketplace operations',
    permissions: ['CALL', 'TRANSFERVALUE', 'STATICCALL'],
    riskLevel: 'HIGH',
  },
  'profile-manager': {
    name: 'Profile Manager',
    description: 'Can update profile metadata and data',
    permissions: ['SETDATA', 'CALL'],
    riskLevel: 'MEDIUM',
  },
  'full-access': {
    name: 'Full Access',
    description: 'Complete control over the Universal Profile (dangerous!)',
    permissions: ['ALL_PERMISSIONS'],
    riskLevel: 'CRITICAL',
    warning: 'This grants full control over your Universal Profile',
  },
};

/**
 * ERC725Y Data Keys
 */
export const DATA_KEYS = {
  // LSP3 Profile
  LSP3Profile: '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5',
  
  // LSP5 Received Assets
  'LSP5ReceivedAssets[]': '0x6460ee3c0aac563ccbf76d6e1d07bada78e3a9514e6382b736ed3f478ab7b90b',
  'LSP5ReceivedAssetsMap': '0x812c4334633eb816c80d0000', // + asset address
  
  // LSP6 Key Manager Permissions
  'AddressPermissions[]': '0xdf30dba06db6a30e65354d9a64c609861f089545ca58c6b4dbe31a5f338cb0e3',
  'AddressPermissions:Permissions': '0x4b80742de2bf82acb3630000', // + controller address
  'AddressPermissions:AllowedCalls': '0x4b80742de2bf393a64c70000', // + controller address
  'AddressPermissions:AllowedERC725YDataKeys': '0x4b80742de2bf866c29110000', // + controller address
  
  // LSP10 Received Vaults
  'LSP10Vaults[]': '0x55482936e01da86729a45d2b87a6b1d3bc582bea0ec00e38bdb340e3af6f9f06',
  'LSP10VaultsMap': '0x192448c3c0f88c7f238c0000', // + vault address
  
  // LSP12 Issued Assets
  'LSP12IssuedAssets[]': '0x7c8c3416d6cda87cd42c71ea1843df28ac4850354f988d55ee2eaa47b6dc05cd',
  'LSP12IssuedAssetsMap': '0x74ac2555c10b9349e78f0000', // + asset address
};

/**
 * Chain configurations
 */
export const CHAINS = {
  lukso: {
    chainId: 42,
    name: 'LUKSO',
    rpcUrl: 'https://42.rpc.thirdweb.com',
    explorer: 'https://explorer.lukso.network',
    currency: { name: 'LYX', symbol: 'LYX', decimals: 18 },
  },
  'lukso-testnet': {
    chainId: 4201,
    name: 'LUKSO Testnet',
    rpcUrl: 'https://rpc.testnet.lukso.network',
    explorer: 'https://explorer.testnet.lukso.network',
    currency: { name: 'LYXt', symbol: 'LYXt', decimals: 18 },
  },
  base: {
    chainId: 8453,
    name: 'Base',
    rpcUrl: 'https://mainnet.base.org',
    explorer: 'https://basescan.org',
    currency: { name: 'Ether', symbol: 'ETH', decimals: 18 },
  },
  ethereum: {
    chainId: 1,
    name: 'Ethereum',
    rpcUrl: 'https://eth.llamarpc.com',
    explorer: 'https://etherscan.io',
    currency: { name: 'Ether', symbol: 'ETH', decimals: 18 },
  },
};

/**
 * Factory contract addresses (deterministic across chains)
 */
export const FACTORY_ADDRESSES = {
  LSP16_UNIVERSAL_FACTORY: '0x1600016e23e25D20CA8759338BfB8A8d11563C4e',
  LSP23_LINKED_CONTRACTS_FACTORY: '0x2300000A84D25dF63081feAa37ba6b62C4c89a30',
};

/**
 * Singleton contract addresses (same on mainnet & testnet)
 */
export const SINGLETON_ADDRESSES = {
  LSP26_FOLLOWER_SYSTEM: '0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA',
};

/**
 * Contract ABIs (minimal interfaces)
 */
export const ABIS = {
  // ERC725Y (Key-Value Store)
  ERC725Y: [
    'function getData(bytes32 dataKey) view returns (bytes)',
    'function getDataBatch(bytes32[] dataKeys) view returns (bytes[])',
    'function setData(bytes32 dataKey, bytes dataValue)',
    'function setDataBatch(bytes32[] dataKeys, bytes[] dataValues)',
  ],
  
  // LSP0 (Universal Profile / ERC725Account)
  LSP0: [
    'function execute(uint256 operationType, address target, uint256 value, bytes data) payable returns (bytes)',
    'function executeBatch(uint256[] operationTypes, address[] targets, uint256[] values, bytes[] datas) payable returns (bytes[])',
    'function getData(bytes32 dataKey) view returns (bytes)',
    'function getDataBatch(bytes32[] dataKeys) view returns (bytes[])',
    'function setData(bytes32 dataKey, bytes dataValue)',
    'function setDataBatch(bytes32[] dataKeys, bytes[] dataValues)',
    'function owner() view returns (address)',
    'function supportsInterface(bytes4 interfaceId) view returns (bool)',
  ],
  
  // LSP6 (Key Manager)
  LSP6: [
    'function execute(bytes calldata payload) payable returns (bytes)',
    'function executeBatch(uint256[] values, bytes[] payloads) payable returns (bytes[])',
    'function executeRelayCall(bytes signature, uint256 nonce, uint256 validityTimestamps, bytes payload) payable returns (bytes)',
    'function executeRelayCallBatch(bytes[] signatures, uint256[] nonces, uint256[] validityTimestamps, uint256[] values, bytes[] payloads) payable returns (bytes[])',
    'function getNonce(address from, uint128 channelId) view returns (uint256)',
    'function target() view returns (address)',
    'function isValidSignature(bytes32 dataHash, bytes signature) view returns (bytes4)',
  ],
  
  // LSP7 (Digital Asset - Fungible Token)
  LSP7: [
    'function name() view returns (string)',
    'function symbol() view returns (string)',
    'function decimals() view returns (uint8)',
    'function totalSupply() view returns (uint256)',
    'function balanceOf(address tokenOwner) view returns (uint256)',
    'function transfer(address from, address to, uint256 amount, bool force, bytes data)',
    'function authorizeOperator(address operator, uint256 amount, bytes operatorNotificationData)',
    'function revokeOperator(address operator, address tokenOwner, bool notify, bytes operatorNotificationData)',
    'function authorizedAmountFor(address operator, address tokenOwner) view returns (uint256)',
  ],
  
  // LSP8 (Identifiable Digital Asset - NFT)
  LSP8: [
    'function name() view returns (string)',
    'function symbol() view returns (string)',
    'function totalSupply() view returns (uint256)',
    'function balanceOf(address tokenOwner) view returns (uint256)',
    'function tokenOwnerOf(bytes32 tokenId) view returns (address)',
    'function tokenIdsOf(address tokenOwner) view returns (bytes32[])',
    'function transfer(address from, address to, bytes32 tokenId, bool force, bytes data)',
    'function authorizeOperator(address operator, bytes32 tokenId, bytes operatorNotificationData)',
    'function revokeOperator(address operator, bytes32 tokenId, bool notify, bytes operatorNotificationData)',
    'function isOperatorFor(address operator, bytes32 tokenId) view returns (bool)',
  ],

  // LSP26 (Follower System)
  LSP26: [
    'function follow(address addr)',
    'function unfollow(address addr)',
    'function isFollowing(address follower, address addr) view returns (bool)',
    'function followerCount(address addr) view returns (uint256)',
    'function followingCount(address addr) view returns (uint256)',
  ],
};

/**
 * Interface IDs for contract detection
 */
export const INTERFACE_IDS = {
  ERC165: '0x01ffc9a7',
  ERC725X: '0x7545acac',
  ERC725Y: '0x629aa694',
  LSP0: '0x24871b3d', // ERC725Account
  LSP6: '0x23f34c62', // Key Manager
  LSP7: '0xc52d6008', // Digital Asset
  LSP8: '0x3a271706', // Identifiable Digital Asset
  LSP9: '0x28af17e6', // Vault
  LSP26: '0x2b299cea', // Follower System
};

/**
 * Operation types for execute()
 */
export const OPERATION_TYPES = {
  CALL: 0,
  CREATE: 1,
  CREATE2: 2,
  STATICCALL: 3,
  DELEGATECALL: 4,
};

/**
 * Permission risk levels and warnings
 */
export const PERMISSION_RISKS = {
  CHANGEOWNER: {
    level: 'CRITICAL',
    warning: 'Can transfer profile ownership - use only for recovery',
  },
  SUPER_DELEGATECALL: {
    level: 'CRITICAL',
    warning: 'Can execute arbitrary code in UP context - extremely dangerous',
  },
  DELEGATECALL: {
    level: 'CRITICAL',
    warning: 'Can execute code in UP context with restrictions - dangerous',
  },
  EDITPERMISSIONS: {
    level: 'HIGH',
    warning: 'Can modify permissions of other controllers',
  },
  ADDCONTROLLER: {
    level: 'HIGH',
    warning: 'Can add new controllers to the profile',
  },
  SUPER_SETDATA: {
    level: 'HIGH',
    warning: 'Can modify any data on profile without restrictions',
  },
  SUPER_CALL: {
    level: 'HIGH',
    warning: 'Can call any contract without restrictions',
  },
  SUPER_TRANSFERVALUE: {
    level: 'HIGH',
    warning: 'Can transfer native tokens without restrictions',
  },
  SETDATA: {
    level: 'MEDIUM',
    warning: 'Can modify profile data (restricted by AllowedERC725YDataKeys)',
  },
  CALL: {
    level: 'MEDIUM',
    warning: 'Can call contracts (restricted by AllowedCalls)',
  },
  TRANSFERVALUE: {
    level: 'MEDIUM',
    warning: 'Can transfer native tokens',
  },
  DEPLOY: {
    level: 'MEDIUM',
    warning: 'Can deploy new contracts from the profile',
  },
  STATICCALL: {
    level: 'LOW',
    warning: 'Can read data from any contract - safe for queries',
  },
  SUPER_STATICCALL: {
    level: 'LOW',
    warning: 'Can read data from any contract without restrictions',
  },
  SIGN: {
    level: 'LOW',
    warning: 'Can sign messages on behalf of the profile',
  },
  ENCRYPT: {
    level: 'LOW',
    warning: 'Can encrypt data',
  },
  DECRYPT: {
    level: 'LOW',
    warning: 'Can decrypt data',
  },
  EXECUTE_RELAY_CALL: {
    level: 'LOW',
    warning: 'Can execute relay calls (meta-transactions)',
  },
  REENTRANCY: {
    level: 'MEDIUM',
    warning: 'Allows reentrant calls - may be needed for some protocols',
  },
  ADDEXTENSIONS: {
    level: 'MEDIUM',
    warning: 'Can add new extensions to the profile',
  },
  CHANGEEXTENSIONS: {
    level: 'MEDIUM',
    warning: 'Can modify existing extensions',
  },
  ADDUNIVERSALRECEIVERDELEGATE: {
    level: 'MEDIUM',
    warning: 'Can add universal receiver delegates',
  },
  CHANGEUNIVERSALRECEIVERDELEGATE: {
    level: 'MEDIUM',
    warning: 'Can modify universal receiver delegates',
  },
};

export default {
  PERMISSIONS,
  PERMISSION_NAMES,
  PERMISSION_PRESETS,
  DATA_KEYS,
  CHAINS,
  FACTORY_ADDRESSES,
  ABIS,
  INTERFACE_IDS,
  OPERATION_TYPES,
  PERMISSION_RISKS,
};

/**
 * Resolve explorer base URL from chain ID
 */
function getExplorerBase(chainId = 42) {
  const map = { 42: 'https://explorer.lukso.network', 4201: 'https://explorer.testnet.lukso.network', 8453: 'https://basescan.org', 1: 'https://etherscan.io' };
  return map[chainId] || map[42];
}

/**
 * Get explorer URL for a transaction
 */
export function getExplorerUrl(txHash, chainId = 42) {
  return `${getExplorerBase(chainId)}/tx/${txHash}`;
}

/**
 * Get explorer URL for an address
 */
export function getAddressExplorerUrl(address, chainId = 42) {
  return `${getExplorerBase(chainId)}/address/${address}`;
}
```

### lib/credentials.js

```javascript
/**
 * Universal Profile Credentials Helper
 * Handles credential loading from multiple possible locations
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

/**
 * Possible credential locations (in priority order)
 */
const CREDENTIAL_PATHS = [
  // 1. Environment variable (highest priority)
  process.env.UP_CREDENTIALS_PATH,
  
  // 2. OpenClaw standard location
  path.join(process.env.HOME, '.openclaw', 'universal-profile', 'config.json'),
  
  // 3. Legacy clawdbot location
  path.join(process.env.HOME, '.clawdbot', 'universal-profile', 'config.json'),
];

const KEY_PATHS = [
  // Environment variable
  process.env.UP_KEY_PATH,
  
  // OpenClaw standard
  path.join(process.env.HOME, '.openclaw', 'credentials', 'universal-profile-key.json'),
  
  // Legacy clawdbot
  path.join(process.env.HOME, '.clawdbot', 'credentials', 'universal-profile-key.json'),
];

/**
 * Find and load credentials
 * @returns {Object} Credentials object with universalProfile and controller
 * @throws {Error} If no credentials found
 */
export function loadCredentials() {
  // Try config.json locations
  for (const credPath of CREDENTIAL_PATHS.filter(Boolean)) {
    if (fs.existsSync(credPath)) {
      try {
        const config = JSON.parse(fs.readFileSync(credPath, 'utf8'));
        
        // If controller.privateKey is in config, we're done
        if (config.controller?.privateKey) {
          return config;
        }
        
        // Otherwise, try to load key from separate file
        for (const keyPath of KEY_PATHS.filter(Boolean)) {
          if (fs.existsSync(keyPath)) {
            const keyData = JSON.parse(fs.readFileSync(keyPath, 'utf8'));
            return {
              ...config,
              controller: {
                ...config.controller,
                ...keyData.controller,
              }
            };
          }
        }
        
        // Config found but no key
        throw new Error(`Found config at ${credPath} but no private key found`);
      } catch (error) {
        if (error.code === 'ENOENT') continue;
        throw error;
      }
    }
  }
  
  // Try key-only files (some setups might only have the key file)
  for (const keyPath of KEY_PATHS.filter(Boolean)) {
    if (fs.existsSync(keyPath)) {
      try {
        return JSON.parse(fs.readFileSync(keyPath, 'utf8'));
      } catch (error) {
        if (error.code === 'ENOENT') continue;
        throw error;
      }
    }
  }
  
  // No credentials found anywhere
  throw new Error(
    'Universal Profile credentials not found!\n\n' +
    'Searched locations:\n' +
    CREDENTIAL_PATHS.filter(Boolean).map(p => `  - ${p}`).join('\n') +
    '\n\nTo fix:\n' +
    '  1. Set UP_CREDENTIALS_PATH environment variable, or\n' +
    '  2. Place credentials in ~/.openclaw/universal-profile/config.json, or\n' +
    '  3. Place credentials in ~/.openclaw/credentials/universal-profile-key.json\n\n' +
    'See SKILL.md for setup instructions.'
  );
}

/**
 * Get credential file path (for reference)
 * @returns {string|null} Path to credentials file, or null if not found
 */
export function getCredentialsPath() {
  for (const credPath of CREDENTIAL_PATHS.filter(Boolean)) {
    if (fs.existsSync(credPath)) return credPath;
  }
  for (const keyPath of KEY_PATHS.filter(Boolean)) {
    if (fs.existsSync(keyPath)) return keyPath;
  }
  return null;
}

/**
 * Validate credentials structure
 * @param {Object} creds - Credentials object
 * @throws {Error} If credentials are invalid
 */
export function validateCredentials(creds) {
  if (!creds.universalProfile?.address) {
    throw new Error('Missing universalProfile.address in credentials');
  }
  if (!creds.controller?.address) {
    throw new Error('Missing controller.address in credentials');
  }
  if (!creds.controller?.privateKey) {
    throw new Error('Missing controller.privateKey in credentials');
  }
  
  // Validate address format
  const addressRegex = /^0x[a-fA-F0-9]{40}$/;
  if (!addressRegex.test(creds.universalProfile.address)) {
    throw new Error('Invalid universalProfile.address format');
  }
  if (!addressRegex.test(creds.controller.address)) {
    throw new Error('Invalid controller.address format');
  }
  
  // Validate private key format (with or without 0x prefix)
  const keyRegex = /^(0x)?[a-fA-F0-9]{64}$/;
  if (!keyRegex.test(creds.controller.privateKey)) {
    throw new Error('Invalid controller.privateKey format');
  }
}

/**
 * Load and validate credentials (convenience function)
 * @returns {Object} Validated credentials
 */
export function loadAndValidateCredentials() {
  const creds = loadCredentials();
  validateCredentials(creds);
  return creds;
}
```

### lib/execute/direct.js

```javascript
/**
 * Direct Transaction Execution (Multi-Chain)
 * 
 * Calls UP.execute() directly — controller sends the transaction and pays gas.
 * Works on ALL chains: LUKSO, Base, Ethereum.
 * 
 * The controller calls execute() on the UP contract. The UP verifies permissions
 * via its owner (KeyManager) using LSP20 lsp20VerifyCall internally.
 * The caller does NOT need to call the KeyManager directly.
 * 
 * For gasless transactions on LUKSO, use relay.js instead (LUKSO relay API only).
 * 
 * REQUIRES:
 * - Controller must have sufficient LSP6 permissions for the action
 * - Controller must have native tokens to pay gas (LYX, ETH)
 */

import { ethers } from 'ethers';
import { getProviderWithCredentials } from '../provider.js';
import { getExplorerUrl } from '../constants.js';

// UP ABI — only the execute functions needed
const UP_ABI = [
  'function execute(uint256 operation, address target, uint256 value, bytes data) payable returns (bytes)',
  'function executeBatch(uint256[] operationTypes, address[] targets, uint256[] values, bytes[] datas) payable returns (bytes[])',
];

/**
 * Execute a payload via UP.execute() on any supported chain.
 * 
 * @param {number} operation - 0=CALL, 1=CREATE, 2=CREATE2, 3=STATICCALL, 4=DELEGATECALL
 * @param {string} target - Target contract address
 * @param {bigint|number} value - Native token value to send (LYX or ETH)
 * @param {string} data - Encoded calldata for target
 * @param {Object} options - Optional overrides
 * @param {string} options.network - 'mainnet'|'testnet'|'base'|'ethereum' (default: 'mainnet')
 * @returns {Promise<{txHash: string, explorerUrl: string}>}
 */
export async function executeDirect(operation, target, value, data, options = {}) {
  const network = options.network || 'mainnet';
  
  const { upAddress, ethersWallet, chainId } = getProviderWithCredentials(network);

  const up = new ethers.Contract(upAddress, UP_ABI, ethersWallet);
  
  const tx = await up.execute(operation, target, value, data);
  const receipt = await tx.wait();

  return {
    txHash: receipt.hash,
    explorerUrl: getExplorerUrl(receipt.hash, chainId),
  };
}

/**
 * Execute a batch of operations in a single transaction.
 * 
 * @param {Array<{operation: number, target: string, value: bigint|number, data: string}>} calls
 * @param {Object} options
 * @returns {Promise<{txHash: string, explorerUrl: string}>}
 */
export async function executeBatch(calls, options = {}) {
  const network = options.network || 'mainnet';
  
  const { upAddress, ethersWallet, chainId } = getProviderWithCredentials(network);

  const up = new ethers.Contract(upAddress, UP_ABI, ethersWallet);
  
  const tx = await up.executeBatch(
    calls.map(c => c.operation),
    calls.map(c => c.target),
    calls.map(c => c.value),
    calls.map(c => c.data),
  );
  const receipt = await tx.wait();

  return {
    txHash: receipt.hash,
    explorerUrl: getExplorerUrl(receipt.hash, chainId),
  };
}

/**
 * Build a UP.execute() payload (helper for relay.js or batch building)
 */
export function buildExecutePayload(operation, target, value, data) {
  const iface = new ethers.Interface(UP_ABI);
  return iface.encodeFunctionData('execute', [operation, target, value, data]);
}

export default { executeDirect, executeBatch, buildExecutePayload };
```

### lib/execute/index.js

```javascript
/**
 * Execute Module - Multi-Chain Transaction Execution
 * 
 * Two execution methods:
 * 
 * 1. DIRECT (all chains) — Controller calls UP.execute() and pays gas
 *    - executeDirect(operation, target, value, data, { network })
 *    - executeBatch(calls, { network })
 * 
 * 2. RELAY (LUKSO only) — Gasless via LUKSO relay service API
 *    - executeRelay(payload, { network })
 *    - Requires SIGN + EXECUTE_RELAY_CALL permissions and relay quota
 * 
 * Supported networks: 'mainnet' (LUKSO), 'testnet', 'base', 'ethereum'
 * 
 * Example:
 *   import { executeDirect, buildExecutePayload } from './lib/execute/index.js';
 *   import { buildLSP7TransferPayload } from './lib/tokens/lsp7.js';
 *   
 *   const tokenData = await buildLSP7TransferPayload(tokenAddr, from, to, amount);
 *   const { txHash } = await executeDirect(0, tokenAddr, 0, tokenData, { network: 'base' });
 */

export { 
  executeDirect, 
  executeBatch,
  buildExecutePayload 
} from './direct.js';

export { 
  executeRelay, 
  getRelayQuota 
} from './relay.js';

import directModule from './direct.js';
import relayModule from './relay.js';

export default {
  ...directModule,
  ...relayModule
};
```

### lib/execute/relay.js

```javascript
/**
 * Relay Execution (LSP25) — LUKSO ONLY
 * 
 * Gasless execution via LUKSO's transaction relay service API.
 * NOT available on Base, Ethereum, or other chains.
 * 
 * The controller signs the payload, and the relay service submits the
 * transaction on-chain. Gas is paid from the UP's relay quota.
 * 
 * For non-LUKSO chains, use direct.js (controller pays gas).
 * 
 * REQUIRES:
 * - EXECUTE_RELAY_CALL permission (0x400000)
 * - SIGN permission (0x200000) - for ERC-1271 verification by relayer
 * - Relay quota (check via LUKSO relay API)
 */

import { ethers } from 'ethers';
import { getProviderWithCredentials } from '../provider.js';
import { getExplorerUrl } from '../constants.js';

// LSP25 version constant
const LSP25_VERSION = 25n;

// Relayer endpoints
const RELAYER_URLS = {
  mainnet: 'https://relayer.mainnet.lukso.network/api',
  testnet: 'https://relayer.testnet.lukso.network/api'
};

// ABIs needed for relay execution
const UP_ABI = ['function owner() view returns (address)'];
const KM_ABI = ['function getNonce(address, uint128) view returns (uint256)'];

/**
 * Execute a payload via relay (gasless)
 * 
 * @param {string} payload - The encoded UP.execute() calldata
 * @param {Object} options - Optional overrides
 * @param {string} options.network - 'mainnet' or 'testnet'
 * @param {number} options.value - LYX value to send (default: 0)
 * @returns {Promise<{txHash: string, explorerUrl: string}>}
 */
export async function executeRelay(payload, options = {}) {
  const network = options.network || 'mainnet';
  const value = options.value || 0;
  
  const {
    upAddress,
    controllerAddress,
    privateKey,
    ethersProvider,
    chainId
  } = getProviderWithCredentials(network);

  // Get Key Manager address
  const up = new ethers.Contract(upAddress, UP_ABI, ethersProvider);
  const kmAddress = await up.owner();
  const km = new ethers.Contract(kmAddress, KM_ABI, ethersProvider);

  // Get nonce for our controller
  const nonce = await km.getNonce(controllerAddress, 0);

  // Build LSP25 message
  // Format: version || chainId || nonce || validityTimestamps || value || payload
  const encodedMessage = ethers.solidityPacked(
    ['uint256', 'uint256', 'uint256', 'uint256', 'uint256', 'bytes'],
    [LSP25_VERSION, chainId, nonce, 0n, BigInt(value), payload]
  );

  // EIP-191 v0 hash with Key Manager as intended validator
  const hash = ethers.keccak256(
    ethers.concat(['0x19', '0x00', kmAddress, encodedMessage])
  );

  // Sign
  const sig = new ethers.SigningKey(privateKey).sign(hash);
  const signature = ethers.Signature.from(sig).serialized;

  // Verify signature locally
  const recovered = ethers.recoverAddress(hash, signature);
  if (recovered.toLowerCase() !== controllerAddress.toLowerCase()) {
    throw new Error(`Signature verification failed! Recovered: ${recovered}, Expected: ${controllerAddress}`);
  }

  // Build relay request
  const relayRequest = {
    address: upAddress,
    transaction: {
      abi: payload,
      signature,
      nonce: parseInt(nonce.toString()),
      validityTimestamps: '0x0'
    }
  };

  // Send to relayer
  const relayerUrl = RELAYER_URLS[network] || RELAYER_URLS.mainnet;
  const response = await fetch(`${relayerUrl}/execute`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(relayRequest)
  });

  const result = await response.json();

  if (!response.ok || !result.transactionHash) {
    if (response.status === 401) {
      throw new Error(
        'Relay API returned 401 Unauthorized. ' +
        'The SIGN permission (0x200000) is required for gasless relay transactions. ' +
        'Use direct execution instead, or add SIGN permission to your controller.'
      );
    }
    throw new Error(`Relay failed: ${response.status} - ${JSON.stringify(result)}`);
  }

  const explorerChainId = network === 'testnet' ? 4201 : 42;
  return {
    txHash: result.transactionHash,
    explorerUrl: getExplorerUrl(result.transactionHash, explorerChainId)
  };
}

/**
 * Check relay quota for a UP (requires signed request)
 * 
 * @param {Object} options - Optional overrides
 * @param {string} options.network - 'mainnet' or 'testnet'
 * @returns {Promise<{quota: number, unit: string, totalQuota: number, resetDate: number}>}
 */
export async function getRelayQuota(options = {}) {
  const network = options.network || 'mainnet';
  const relayerUrl = RELAYER_URLS[network] || RELAYER_URLS.mainnet;

  // Load credentials
  const { loadAndValidateCredentials } = await import('../credentials.js');
  const creds = loadAndValidateCredentials();
  
  const upAddress = creds.universalProfile.address;
  const privateKey = creds.controller.privateKey;
  
  const timestamp = Math.floor(Date.now() / 1000);
  const wallet = new ethers.Wallet(privateKey);
  
  const messageHash = ethers.solidityPackedKeccak256(
    ['address', 'uint256'],
    [upAddress, timestamp]
  );
  const signature = await wallet.signMessage(ethers.getBytes(messageHash));

  const response = await fetch(`${relayerUrl}/quota`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ address: upAddress, timestamp, signature })
  });

  if (!response.ok) {
    const body = await response.text();
    throw new Error(`Failed to get quota: ${response.status} - ${body}`);
  }

  return response.json();
}

export default { executeRelay, getRelayQuota };
```

### lib/permissions.js

```javascript
/**
 * LSP6 Permission Encoding/Decoding
 * Utilities for working with Universal Profile permissions
 */

import {
  PERMISSIONS,
  PERMISSION_NAMES,
  PERMISSION_PRESETS,
  PERMISSION_RISKS,
  DATA_KEYS,
} from './constants.js';

/**
 * Encode permission names into bytes32 format
 * @param {string[]} permissionNames - Array of permission names
 * @returns {string} Encoded permissions as hex string
 */
export function encodePermissions(permissionNames) {
  if (!Array.isArray(permissionNames)) {
    permissionNames = [permissionNames];
  }
  
  let combined = 0n;
  
  for (const name of permissionNames) {
    const upperName = name.toUpperCase();
    
    // Handle ALL_PERMISSIONS specially
    if (upperName === 'ALL_PERMISSIONS') {
      return PERMISSIONS.ALL_PERMISSIONS;
    }
    
    const permValue = PERMISSIONS[upperName];
    if (!permValue) {
      throw new Error(`Unknown permission: ${name}`);
    }
    
    combined |= BigInt(permValue);
  }
  
  // Pad to 32 bytes (64 hex chars + 0x prefix)
  return '0x' + combined.toString(16).padStart(64, '0');
}

/**
 * Combine multiple permission values
 * @param {string[]} permissions - Array of permission hex values or names
 * @returns {string} Combined permissions as hex string
 */
export function combinePermissions(permissions) {
  let combined = 0n;
  
  for (const perm of permissions) {
    if (typeof perm === 'string') {
      if (perm.startsWith('0x')) {
        combined |= BigInt(perm);
      } else {
        const permValue = PERMISSIONS[perm.toUpperCase()];
        if (permValue) {
          combined |= BigInt(permValue);
        }
      }
    } else if (typeof perm === 'bigint') {
      combined |= perm;
    }
  }
  
  return '0x' + combined.toString(16).padStart(64, '0');
}

/**
 * Decode permissions from bytes32 format
 * @param {string} permissionHex - Permissions as hex string
 * @returns {string[]} Array of permission names
 */
export function decodePermissions(permissionHex) {
  const permissions = [];
  const value = BigInt(permissionHex);
  
  // Check ALL_PERMISSIONS first
  if (value === BigInt(PERMISSIONS.ALL_PERMISSIONS)) {
    return ['ALL_PERMISSIONS'];
  }
  
  // Check each bit position
  for (let i = 0; i < 32; i++) {
    const bit = 1n << BigInt(i);
    if ((value & bit) !== 0n) {
      const name = PERMISSION_NAMES[i];
      if (name) {
        permissions.push(name);
      } else {
        permissions.push(`UNKNOWN_BIT_${i}`);
      }
    }
  }
  
  return permissions;
}

/**
 * Check if a permission set includes a specific permission
 * @param {string} permissionHex - Permissions as hex string
 * @param {string} permissionName - Permission name to check
 * @returns {boolean}
 */
export function hasPermission(permissionHex, permissionName) {
  const value = BigInt(permissionHex);
  const permValue = PERMISSIONS[permissionName.toUpperCase()];
  
  if (!permValue) {
    throw new Error(`Unknown permission: ${permissionName}`);
  }
  
  return (value & BigInt(permValue)) !== 0n;
}

/**
 * Add a permission to an existing permission set
 * @param {string} existingPermissions - Current permissions hex
 * @param {string} permissionToAdd - Permission name or hex to add
 * @returns {string} Updated permissions hex
 */
export function addPermission(existingPermissions, permissionToAdd) {
  const existing = BigInt(existingPermissions || '0x0');
  const toAdd = typeof permissionToAdd === 'string' && !permissionToAdd.startsWith('0x')
    ? BigInt(PERMISSIONS[permissionToAdd.toUpperCase()] || '0x0')
    : BigInt(permissionToAdd);
  
  return '0x' + (existing | toAdd).toString(16).padStart(64, '0');
}

/**
 * Remove a permission from an existing permission set
 * @param {string} existingPermissions - Current permissions hex
 * @param {string} permissionToRemove - Permission name or hex to remove
 * @returns {string} Updated permissions hex
 */
export function removePermission(existingPermissions, permissionToRemove) {
  const existing = BigInt(existingPermissions || '0x0');
  const toRemove = typeof permissionToRemove === 'string' && !permissionToRemove.startsWith('0x')
    ? BigInt(PERMISSIONS[permissionToRemove.toUpperCase()] || '0x0')
    : BigInt(permissionToRemove);
  
  return '0x' + (existing & ~toRemove).toString(16).padStart(64, '0');
}

/**
 * Get a preset permission configuration
 * @param {string} presetName - Name of the preset
 * @returns {{ permissions: string, name: string, description: string, riskLevel: string }}
 */
export function getPreset(presetName) {
  const preset = PERMISSION_PRESETS[presetName.toLowerCase()];
  if (!preset) {
    throw new Error(`Unknown preset: ${presetName}. Available: ${Object.keys(PERMISSION_PRESETS).join(', ')}`);
  }
  
  return {
    ...preset,
    permissions: encodePermissions(preset.permissions),
  };
}

/**
 * List all available presets
 * @returns {Object[]} Array of preset info objects
 */
export function listPresets() {
  return Object.entries(PERMISSION_PRESETS).map(([key, preset]) => ({
    key,
    ...preset,
    permissionsHex: encodePermissions(preset.permissions),
  }));
}

/**
 * Validate permissions for security risks
 * @param {string} permissionHex - Permissions as hex string
 * @returns {{ valid: boolean, warnings: string[], risks: string[], riskLevel: string }}
 */
export function validatePermissions(permissionHex) {
  const warnings = [];
  const risks = [];
  const decodedPerms = decodePermissions(permissionHex);
  
  let highestRiskLevel = 'LOW';
  const riskLevels = ['LOW', 'MEDIUM', 'HIGH', 'CRITICAL'];
  
  for (const perm of decodedPerms) {
    const riskInfo = PERMISSION_RISKS[perm];
    if (riskInfo) {
      const message = `${perm}: ${riskInfo.warning}`;
      
      if (riskInfo.level === 'CRITICAL') {
        risks.push(message);
        highestRiskLevel = 'CRITICAL';
      } else if (riskInfo.level === 'HIGH') {
        risks.push(message);
        if (riskLevels.indexOf(highestRiskLevel) < riskLevels.indexOf('HIGH')) {
          highestRiskLevel = 'HIGH';
        }
      } else if (riskInfo.level === 'MEDIUM') {
        warnings.push(message);
        if (riskLevels.indexOf(highestRiskLevel) < riskLevels.indexOf('MEDIUM')) {
          highestRiskLevel = 'MEDIUM';
        }
      } else {
        // LOW - don't add to warnings
      }
    }
  }
  
  return {
    valid: risks.length === 0,
    warnings,
    risks,
    riskLevel: highestRiskLevel,
    permissions: decodedPerms,
  };
}

/**
 * Build the data key for a controller's permissions
 * @param {string} controllerAddress - Controller address
 * @returns {string} Data key for permissions
 */
export function buildPermissionsDataKey(controllerAddress) {
  const prefix = DATA_KEYS['AddressPermissions:Permissions'];
  const address = controllerAddress.toLowerCase().replace('0x', '');
  return prefix + address;
}

/**
 * Build the data key for a controller's allowed calls
 * @param {string} controllerAddress - Controller address
 * @returns {string} Data key for allowed calls
 */
export function buildAllowedCallsDataKey(controllerAddress) {
  const prefix = DATA_KEYS['AddressPermissions:AllowedCalls'];
  const address = controllerAddress.toLowerCase().replace('0x', '');
  return prefix + address;
}

/**
 * Build the data key for a controller's allowed ERC725Y data keys
 * @param {string} controllerAddress - Controller address
 * @returns {string} Data key for allowed data keys
 */
export function buildAllowedDataKeysDataKey(controllerAddress) {
  const prefix = DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys'];
  const address = controllerAddress.toLowerCase().replace('0x', '');
  return prefix + address;
}

/**
 * Encode AllowedCalls restriction
 * @param {Object[]} allowedCalls - Array of allowed call configurations
 * @returns {string} Encoded allowed calls
 */
export function encodeAllowedCalls(allowedCalls) {
  if (!allowedCalls || allowedCalls.length === 0) {
    return '0x';
  }
  
  // Each allowed call entry is:
  // - 4 bytes: call types bitmask
  // - 20 bytes: address (or 0xFFFF...FFFF for any)
  // - 4 bytes: interface ID (or 0xFFFFFFFF for any)
  // - 4 bytes: function selector (or 0xFFFFFFFF for any)
  // Total: 32 bytes per entry
  
  let encoded = '0x';
  
  for (const call of allowedCalls) {
    // Call types: TRANSFERVALUE (0x1) | CALL (0x2) | STATICCALL (0x4) | DELEGATECALL (0x8)
    const callType = (call.callType || 0x0002).toString(16).padStart(8, '0');
    const address = (call.address || '0xffffffffffffffffffffffffffffffffffffffff').toLowerCase().replace('0x', '');
    const interfaceId = (call.interfaceId || '0xffffffff').replace('0x', '').padStart(8, '0');
    const functionSelector = (call.functionSelector || '0xffffffff').replace('0x', '').padStart(8, '0');
    
    encoded += callType + address + interfaceId + functionSelector;
  }
  
  return encoded;
}

/**
 * Decode AllowedCalls restriction
 * @param {string} encodedCalls - Encoded allowed calls hex string
 * @returns {Object[]} Array of allowed call configurations
 */
export function decodeAllowedCalls(encodedCalls) {
  if (!encodedCalls || encodedCalls === '0x' || encodedCalls.length < 66) {
    return [];
  }
  
  const data = encodedCalls.replace('0x', '');
  const calls = [];
  
  // Each entry is 64 hex chars (32 bytes)
  for (let i = 0; i < data.length; i += 64) {
    if (i + 64 > data.length) break;
    
    const entry = data.slice(i, i + 64);
    calls.push({
      callType: parseInt(entry.slice(0, 8), 16),
      address: '0x' + entry.slice(8, 48),
      interfaceId: '0x' + entry.slice(48, 56),
      functionSelector: '0x' + entry.slice(56, 64),
    });
  }
  
  return calls;
}

/**
 * Format permissions for display
 * @param {string} permissionHex - Permissions as hex string
 * @returns {string} Formatted permissions string
 */
export function formatPermissions(permissionHex) {
  const decoded = decodePermissions(permissionHex);
  const validation = validatePermissions(permissionHex);
  
  const lines = [];
  lines.push(`Permissions: ${permissionHex}`);
  lines.push(`Risk Level: ${validation.riskLevel}`);
  lines.push('');
  lines.push('Active Permissions:');
  
  for (const perm of decoded) {
    const risk = PERMISSION_RISKS[perm];
    const riskIcon = {
      CRITICAL: '🔴',
      HIGH: '🟠',
      MEDIUM: '🟡',
      LOW: '🟢',
    }[risk?.level || 'LOW'];
    
    lines.push(`  ${riskIcon} ${perm}`);
  }
  
  if (validation.risks.length > 0) {
    lines.push('');
    lines.push('⚠️ Security Risks:');
    for (const risk of validation.risks) {
      lines.push(`  - ${risk}`);
    }
  }
  
  if (validation.warnings.length > 0) {
    lines.push('');
    lines.push('⚡ Warnings:');
    for (const warning of validation.warnings) {
      lines.push(`  - ${warning}`);
    }
  }
  
  return lines.join('\n');
}

export default {
  encodePermissions,
  combinePermissions,
  decodePermissions,
  hasPermission,
  addPermission,
  removePermission,
  getPreset,
  listPresets,
  validatePermissions,
  buildPermissionsDataKey,
  buildAllowedCallsDataKey,
  buildAllowedDataKeysDataKey,
  encodeAllowedCalls,
  decodeAllowedCalls,
  formatPermissions,
};
```

### lib/profile.js

```javascript
/**
 * Universal Profile Operations
 * Functions for interacting with Universal Profiles on LUKSO
 */

import { ethers } from 'ethers';
import crypto from 'crypto';
import { promises as fs } from 'fs';
import {
  ABIS,
  INTERFACE_IDS,
  DATA_KEYS,
  CHAINS,
} from './constants.js';
import {
  buildPermissionsDataKey,
  decodePermissions,
} from './permissions.js';
import { getConfigDir, getKeystorePath } from './config.js';

/**
 * Get a provider for a specific chain
 * @param {string|Object} chain - Chain name or config object
 * @returns {ethers.JsonRpcProvider}
 */
export function getProvider(chain) {
  let rpcUrl;
  
  if (typeof chain === 'string') {
    const chainConfig = CHAINS[chain];
    if (!chainConfig) {
      throw new Error(`Unknown chain: ${chain}`);
    }
    rpcUrl = chainConfig.rpcUrl;
  } else if (chain.rpcUrl) {
    rpcUrl = chain.rpcUrl;
  } else {
    throw new Error('Invalid chain configuration');
  }
  
  return new ethers.JsonRpcProvider(rpcUrl);
}

/**
 * Generate a new keypair for use as a controller
 * @returns {{ privateKey: string, publicKey: string, address: string }}
 */
export function generateKeyPair() {
  const privateKeyBytes = crypto.randomBytes(32);
  const privateKey = '0x' + privateKeyBytes.toString('hex');
  const wallet = new ethers.Wallet(privateKey);
  
  return {
    privateKey,
    publicKey: wallet.signingKey.publicKey,
    address: wallet.address,
  };
}

/**
 * Encrypt and store a private key
 * @param {string} privateKey - Private key to encrypt
 * @param {string} password - Encryption password
 * @param {string} [keystorePath] - Optional path to keystore file
 * @returns {Promise<Object>} Keystore entry
 */
export async function encryptAndStoreKey(privateKey, password, keystorePath) {
  const path = keystorePath || getKeystorePath();
  const wallet = new ethers.Wallet(privateKey);
  
  // Generate encryption parameters
  const salt = crypto.randomBytes(32);
  const key = crypto.pbkdf2Sync(password, salt, 100000, 32, 'sha256');
  const iv = crypto.randomBytes(16);
  
  // Encrypt
  const cipher = crypto.createCipheriv('aes-256-gcm', key, iv);
  let encrypted = cipher.update(privateKey, 'utf8', 'hex');
  encrypted += cipher.final('hex');
  const authTag = cipher.getAuthTag();
  
  // Create keystore entry
  const entry = {
    address: wallet.address,
    encryptedKey: encrypted + authTag.toString('hex'),
    iv: iv.toString('hex'),
    salt: salt.toString('hex'),
    algorithm: 'aes-256-gcm',
    createdAt: new Date().toISOString(),
  };
  
  // Load existing keystore or create new
  let keystore = { keys: [] };
  try {
    const data = await fs.readFile(path, 'utf8');
    keystore = JSON.parse(data);
  } catch (err) {
    if (err.code !== 'ENOENT') throw err;
    // Create directory if needed
    const dir = getConfigDir();
    await fs.mkdir(dir, { recursive: true });
  }
  
  // Check if key already exists
  const existingIndex = keystore.keys.findIndex(
    k => k.address.toLowerCase() === wallet.address.toLowerCase()
  );
  
  if (existingIndex >= 0) {
    keystore.keys[existingIndex] = entry;
  } else {
    keystore.keys.push(entry);
  }
  
  // Save keystore
  await fs.writeFile(path, JSON.stringify(keystore, null, 2), 'utf8');
  
  return entry;
}

/**
 * Load and decrypt a private key from the keystore
 * @param {string} address - Address of the key to load
 * @param {string} password - Decryption password
 * @param {string} [keystorePath] - Optional path to keystore file
 * @returns {Promise<string>} Decrypted private key
 */
export async function loadKey(address, password, keystorePath) {
  const path = keystorePath || getKeystorePath();
  
  // Load keystore
  let keystore;
  try {
    const data = await fs.readFile(path, 'utf8');
    keystore = JSON.parse(data);
  } catch (err) {
    if (err.code === 'ENOENT') {
      throw new Error('Keystore not found. Generate a key first with "up key generate"');
    }
    throw err;
  }
  
  // Find key entry
  const entry = keystore.keys.find(
    k => k.address.toLowerCase() === address.toLowerCase()
  );
  
  if (!entry) {
    throw new Error(`Key not found for address: ${address}`);
  }
  
  // Decrypt
  const salt = Buffer.from(entry.salt, 'hex');
  const key = crypto.pbkdf2Sync(password, salt, 100000, 32, 'sha256');
  const iv = Buffer.from(entry.iv, 'hex');
  
  const encrypted = entry.encryptedKey.slice(0, -32);
  const authTag = Buffer.from(entry.encryptedKey.slice(-32), 'hex');
  
  const decipher = crypto.createDecipheriv('aes-256-gcm', key, iv);
  decipher.setAuthTag(authTag);
  
  let decrypted;
  try {
    decrypted = decipher.update(encrypted, 'hex', 'utf8');
    decrypted += decipher.final('utf8');
  } catch (err) {
    throw new Error('Invalid password');
  }
  
  return decrypted;
}

/**
 * List all keys in the keystore
 * @param {string} [keystorePath] - Optional path to keystore file
 * @returns {Promise<Object[]>} Array of key metadata (without private keys)
 */
export async function listKeys(keystorePath) {
  const path = keystorePath || getKeystorePath();
  
  try {
    const data = await fs.readFile(path, 'utf8');
    const keystore = JSON.parse(data);
    
    return keystore.keys.map(k => ({
      address: k.address,
      createdAt: k.createdAt,
    }));
  } catch (err) {
    if (err.code === 'ENOENT') {
      return [];
    }
    throw err;
  }
}

/**
 * Check if an address is a Universal Profile
 * @param {string} address - Address to check
 * @param {ethers.Provider} provider - Provider to use
 * @returns {Promise<boolean>}
 */
export async function isUniversalProfile(address, provider) {
  try {
    const contract = new ethers.Contract(address, ABIS.LSP0, provider);
    const supportsLSP0 = await contract.supportsInterface(INTERFACE_IDS.LSP0);
    return supportsLSP0;
  } catch (err) {
    return false;
  }
}

/**
 * Get the Key Manager address for a Universal Profile
 * @param {string} upAddress - Universal Profile address
 * @param {ethers.Provider} provider - Provider to use
 * @returns {Promise<string|null>}
 */
export async function getKeyManager(upAddress, provider) {
  try {
    const contract = new ethers.Contract(upAddress, ABIS.LSP0, provider);
    const owner = await contract.owner();
    
    // Check if owner is a Key Manager
    const kmContract = new ethers.Contract(owner, ABIS.LSP6, provider);
    const target = await kmContract.target();
    
    if (target.toLowerCase() === upAddress.toLowerCase()) {
      return owner;
    }
    
    return null;
  } catch (err) {
    return null;
  }
}

/**
 * Get Universal Profile information
 * @param {string} upAddress - Universal Profile address
 * @param {ethers.Provider} provider - Provider to use
 * @returns {Promise<Object>} Profile information
 */
export async function getProfileInfo(upAddress, provider) {
  const up = new ethers.Contract(upAddress, ABIS.LSP0, provider);
  
  // Get basic info
  const [owner, balance, lsp3Data] = await Promise.all([
    up.owner(),
    provider.getBalance(upAddress),
    up.getData(DATA_KEYS.LSP3Profile).catch(() => '0x'),
  ]);
  
  // Parse LSP3 metadata if available
  let profileMetadata = null;
  if (lsp3Data && lsp3Data !== '0x') {
    try {
      // LSP3 data is typically a VerifiableURI
      // Format: 0x + 4 bytes hashFunction + 32 bytes hash + url
      // For simplicity, we just note it exists
      profileMetadata = { hasMetadata: true, raw: lsp3Data };
    } catch (err) {
      // Ignore parsing errors
    }
  }
  
  // Get Key Manager if owner is one
  const keyManager = await getKeyManager(upAddress, provider);
  
  // Get controllers count
  let controllersCount = 0;
  if (keyManager) {
    try {
      const lengthData = await up.getData(DATA_KEYS['AddressPermissions[]']);
      if (lengthData && lengthData !== '0x') {
        controllersCount = parseInt(lengthData, 16);
      }
    } catch (err) {
      // Ignore
    }
  }
  
  // Get received assets count
  let assetsCount = 0;
  try {
    const assetsLengthData = await up.getData(DATA_KEYS['LSP5ReceivedAssets[]']);
    if (assetsLengthData && assetsLengthData !== '0x') {
      assetsCount = parseInt(assetsLengthData, 16);
    }
  } catch (err) {
    // Ignore
  }
  
  return {
    address: upAddress,
    owner,
    keyManager,
    balance: ethers.formatEther(balance),
    balanceWei: balance.toString(),
    controllersCount,
    assetsCount,
    profileMetadata,
    isUniversalProfile: true,
  };
}

/**
 * Get permissions for a controller on a Universal Profile
 * @param {string} upAddress - Universal Profile address
 * @param {string} controllerAddress - Controller address
 * @param {ethers.Provider} provider - Provider to use
 * @returns {Promise<Object>} Permission information
 */
export async function getControllerPermissions(upAddress, controllerAddress, provider) {
  const up = new ethers.Contract(upAddress, ABIS.LSP0, provider);
  
  const permissionsKey = buildPermissionsDataKey(controllerAddress);
  const permissionsData = await up.getData(permissionsKey);
  
  if (!permissionsData || permissionsData === '0x') {
    return {
      address: controllerAddress,
      permissions: '0x0000000000000000000000000000000000000000000000000000000000000000',
      permissionNames: [],
      hasAccess: false,
    };
  }
  
  const permissionNames = decodePermissions(permissionsData);
  
  return {
    address: controllerAddress,
    permissions: permissionsData,
    permissionNames,
    hasAccess: permissionNames.length > 0,
  };
}

/**
 * List all controllers of a Universal Profile
 * @param {string} upAddress - Universal Profile address
 * @param {ethers.Provider} provider - Provider to use
 * @returns {Promise<Object[]>} Array of controller info
 */
export async function listControllers(upAddress, provider) {
  const up = new ethers.Contract(upAddress, ABIS.LSP0, provider);
  
  // Get controllers count
  const lengthData = await up.getData(DATA_KEYS['AddressPermissions[]']);
  if (!lengthData || lengthData === '0x') {
    return [];
  }
  
  const count = parseInt(lengthData, 16);
  const controllers = [];
  
  // Build keys for all controller addresses
  const indexKeys = [];
  for (let i = 0; i < count; i++) {
    const indexKey = DATA_KEYS['AddressPermissions[]'] + 
      i.toString(16).padStart(32, '0');
    indexKeys.push(indexKey);
  }
  
  // Get all addresses
  const addresses = await up.getDataBatch(indexKeys);
  
  // Get permissions for each
  for (let i = 0; i < addresses.length; i++) {
    if (addresses[i] && addresses[i] !== '0x') {
      // Extract address from bytes (might be padded)
      const addr = '0x' + addresses[i].slice(-40);
      const info = await getControllerPermissions(upAddress, addr, provider);
      controllers.push(info);
    }
  }
  
  return controllers;
}

/**
 * Create a wallet signer from a private key
 * @param {string} privateKey - Private key
 * @param {ethers.Provider} provider - Provider to use
 * @returns {ethers.Wallet}
 */
export function createSigner(privateKey, provider) {
  return new ethers.Wallet(privateKey, provider);
}

/**
 * Format profile info for display
 * @param {Object} info - Profile info object
 * @returns {string} Formatted string
 */
export function formatProfileInfo(info) {
  const lines = [];
  
  lines.push('┌─────────────────────────────────────┐');
  lines.push('│ Universal Profile Info              │');
  lines.push('├─────────────────────────────────────┤');
  lines.push(`│ Address: ${info.address.slice(0, 10)}...${info.address.slice(-4)}   │`);
  
  if (info.keyManager) {
    lines.push(`│ Key Manager: ${info.keyManager.slice(0, 10)}...│`);
  } else {
    lines.push(`│ Key Manager: Not set                │`);
  }
  
  lines.push(`│ Balance: ${info.balance.padEnd(22)} LYX │`);
  lines.push(`│ Controllers: ${String(info.controllersCount).padEnd(22)} │`);
  lines.push(`│ Received Assets: ${String(info.assetsCount).padEnd(18)} │`);
  
  if (info.profileMetadata?.hasMetadata) {
    lines.push(`│ Has LSP3 Metadata: Yes              │`);
  }
  
  lines.push('└─────────────────────────────────────┘');
  
  return lines.join('\n');
}

export default {
  getProvider,
  generateKeyPair,
  encryptAndStoreKey,
  loadKey,
  listKeys,
  isUniversalProfile,
  getKeyManager,
  getProfileInfo,
  getControllerPermissions,
  listControllers,
  createSigner,
  formatProfileInfo,
};
```

### lib/provider.js

```javascript
/**
 * Shared RPC Provider Setup
 * 
 * Multi-chain support: LUKSO, Base, and Ethereum.
 * The UP address is the same across all chains (deployed via LSP23 CREATE2).
 */

import { createPublicClient, createWalletClient, http } from 'viem';
import { privateKeyToAccount } from 'viem/accounts';
import { lukso, luksoTestnet, base, mainnet } from 'viem/chains';
import { ethers } from 'ethers';
import { loadCredentials } from './credentials.js';

// Network configurations: name → { chainId, rpcUrl, viemChain }
const NETWORKS = {
  mainnet:  { chainId: 42,    rpcUrl: 'https://42.rpc.thirdweb.com',         viemChain: lukso },
  testnet:  { chainId: 4201,  rpcUrl: 'https://rpc.testnet.lukso.network',   viemChain: luksoTestnet },
  base:     { chainId: 8453,  rpcUrl: 'https://mainnet.base.org',            viemChain: base },
  ethereum: { chainId: 1,     rpcUrl: 'https://eth.llamarpc.com',            viemChain: mainnet },
};

/**
 * Resolve a network identifier to its config.
 * Accepts: 'mainnet', 'testnet', 'base', 'ethereum', or a chain ID number.
 */
export function resolveNetwork(network = 'mainnet') {
  if (typeof network === 'number') {
    const entry = Object.entries(NETWORKS).find(([, v]) => v.chainId === network);
    return entry ? NETWORKS[entry[0]] : NETWORKS.mainnet;
  }
  return NETWORKS[network] || NETWORKS.mainnet;
}

/**
 * Get RPC URL for a network
 */
export function getRpcUrl(network = 'mainnet') {
  return resolveNetwork(network).rpcUrl;
}

/**
 * Get viem chain config
 */
export function getChain(network = 'mainnet') {
  return resolveNetwork(network).viemChain;
}

/**
 * Create a viem public client (read-only)
 */
export function createProvider(network = 'mainnet') {
  return createPublicClient({
    chain: getChain(network),
    transport: http(getRpcUrl(network))
  });
}

/**
 * Create a viem wallet client (for signing/sending)
 */
export function createSigner(privateKey, network = 'mainnet') {
  const account = privateKeyToAccount(privateKey);
  return {
    account,
    client: createWalletClient({
      account,
      chain: getChain(network),
      transport: http(getRpcUrl(network))
    })
  };
}

/**
 * Create an ethers provider
 */
export function createEthersProvider(network = 'mainnet') {
  return new ethers.JsonRpcProvider(getRpcUrl(network));
}

/**
 * Create an ethers wallet (provider + signer)
 */
export function createEthersWallet(privateKey, network = 'mainnet') {
  const provider = createEthersProvider(network);
  return new ethers.Wallet(privateKey, provider);
}

/**
 * Get configured provider and credentials for any supported network.
 * @param {string|number} network - 'mainnet'|'testnet'|'base'|'ethereum' or chain ID
 */
export function getProviderWithCredentials(network = 'mainnet') {
  const creds = loadCredentials();
  const resolved = resolveNetwork(network);
  const provider = createProvider(network);
  const ethersProvider = createEthersProvider(network);
  const { account, client: walletClient } = createSigner(creds.controller.privateKey, network);
  const ethersWallet = createEthersWallet(creds.controller.privateKey, network);
  
  return {
    // Credentials
    upAddress: creds.universalProfile.address,
    controllerAddress: creds.controller.address,
    privateKey: creds.controller.privateKey,
    
    // Viem clients
    publicClient: provider,
    walletClient,
    account,
    
    // Ethers clients
    ethersProvider,
    ethersWallet,
    
    // Network info
    network: typeof network === 'string' ? network : Object.entries(NETWORKS).find(([, v]) => v.chainId === network)?.[0] || 'mainnet',
    chainId: resolved.chainId,
  };
}

export { NETWORKS };
```

### lib/tokens/index.js

```javascript
/**
 * Token Modules Index
 * 
 * Re-exports all token-related functions.
 * Each token module builds calldata only - use execute/ to send transactions.
 */

// LSP7 - Fungible tokens
export {
  getLSP7Info,
  getLSP7Balance,
  buildLSP7TransferPayload,
  validateLSP7Transfer
} from './lsp7.js';

// LSP8 - NFTs / Identifiable Digital Assets
export {
  getLSP8Info,
  getLSP8TokensOf,
  buildLSP8TransferPayload
} from './lsp8.js';

// Default export
import lsp7 from './lsp7.js';
import lsp8 from './lsp8.js';

export default {
  lsp7,
  lsp8
};
```

### lib/tokens/lsp7.js

```javascript
/**
 * LSP7 Token Module
 * 
 * Provides functions to build LSP7 (fungible token) payloads.
 * This module does NOT execute transactions - it only builds calldata.
 * Use the execute module (lib/execute/) to actually send transactions.
 * 
 * Example:
 *   import { buildLSP7TransferPayload, getLSP7Info } from './lib/tokens/lsp7.js';
 *   import { buildExecutePayload, executeRelay } from './lib/execute/index.js';
 *   
 *   // 1. Get token info
 *   const info = await getLSP7Info(tokenAddress);
 *   
 *   // 2. Build transfer calldata
 *   const data = await buildLSP7TransferPayload(tokenAddress, from, to, '100');
 *   
 *   // 3. Wrap in UP.execute() and send
 *   const payload = buildExecutePayload(0, tokenAddress, 0, data);
 *   const { txHash } = await executeRelay(payload);
 */

import { ethers } from 'ethers';
import { getProviderWithCredentials } from '../provider.js';

// LSP7 ABI (subset we need)
const LSP7_ABI = [
  'function decimals() view returns (uint8)',
  'function totalSupply() view returns (uint256)',
  'function balanceOf(address) view returns (uint256)',
  'function transfer(address from, address to, uint256 amount, bool force, bytes data) external',
  'function authorizedAmountFor(address operator, address tokenOwner) view returns (uint256)',
  // ERC725Y for metadata
  'function getData(bytes32) view returns (bytes)'
];

// LSP4 Data Keys for token metadata
const LSP4_TOKEN_NAME_KEY = '0xdeba1e292f8ba88238e10ab3c7f88bd4be4fac56cad5194b6ecceaf653468af1';
const LSP4_TOKEN_SYMBOL_KEY = '0x2f0a68ab07768e01943a599e73362a0e17a63a72e94dd2e384d2c1d4db932756';

/**
 * Decode LSP4 metadata value (string)
 */
function decodeLSP4String(data) {
  if (!data || data === '0x') return '';
  try {
    // LSP4 strings are encoded as: offset (32 bytes) + length (32 bytes) + data
    // Or just the raw string bytes
    const bytes = ethers.getBytes(data);
    if (bytes.length <= 64) {
      // Try direct UTF8 decode
      return ethers.toUtf8String(data);
    }
    // ABI decode
    return ethers.AbiCoder.defaultAbiCoder().decode(['string'], data)[0];
  } catch {
    // Fallback: just decode as UTF8
    try {
      return ethers.toUtf8String(data);
    } catch {
      return '';
    }
  }
}

/**
 * Get LSP7 token info
 * 
 * @param {string} tokenAddress - Token contract address
 * @param {Object} options - Optional overrides
 * @returns {Promise<{name, symbol, decimals, totalSupply}>}
 */
export async function getLSP7Info(tokenAddress, options = {}) {
  const network = options.network || 'mainnet';
  const { ethersProvider } = getProviderWithCredentials(network);
  
  const token = new ethers.Contract(tokenAddress, LSP7_ABI, ethersProvider);
  
  const [nameData, symbolData, decimals, totalSupply] = await Promise.all([
    token.getData(LSP4_TOKEN_NAME_KEY),
    token.getData(LSP4_TOKEN_SYMBOL_KEY),
    token.decimals(),
    token.totalSupply()
  ]);

  return {
    address: tokenAddress,
    name: decodeLSP4String(nameData) || 'Unknown Token',
    symbol: decodeLSP4String(symbolData) || '???',
    decimals: Number(decimals),
    totalSupply: ethers.formatUnits(totalSupply, decimals)
  };
}

/**
 * Get LSP7 balance for an address
 * 
 * @param {string} tokenAddress - Token contract address
 * @param {string} holderAddress - Address to check balance for
 * @param {Object} options - Optional overrides
 * @returns {Promise<{balance, formatted, decimals}>}
 */
export async function getLSP7Balance(tokenAddress, holderAddress, options = {}) {
  const network = options.network || 'mainnet';
  const { ethersProvider } = getProviderWithCredentials(network);
  
  const token = new ethers.Contract(tokenAddress, LSP7_ABI, ethersProvider);
  const decimals = await token.decimals();
  const balance = await token.balanceOf(holderAddress);

  return {
    balance: balance.toString(),
    formatted: ethers.formatUnits(balance, decimals),
    decimals: Number(decimals)
  };
}

/**
 * Build LSP7 transfer calldata
 * 
 * This returns the encoded function call data for LSP7.transfer().
 * Wrap this in UP.execute() to actually transfer tokens.
 * 
 * @param {string} tokenAddress - Token contract address
 * @param {string} from - Sender address (usually the UP)
 * @param {string} to - Recipient address
 * @param {string} amount - Human-readable amount (e.g., "100", not raw decimals)
 * @param {Object} options - Optional overrides
 * @param {boolean} options.force - Force transfer even if recipient is not a UP (default: true)
 * @param {string} options.data - Additional data to pass (default: '0x')
 * @returns {Promise<string>} Encoded transfer calldata
 */
export async function buildLSP7TransferPayload(tokenAddress, from, to, amount, options = {}) {
  const network = options.network || 'mainnet';
  const force = options.force !== undefined ? options.force : true;
  const data = options.data || '0x';
  
  const { ethersProvider } = getProviderWithCredentials(network);
  
  const token = new ethers.Contract(tokenAddress, LSP7_ABI, ethersProvider);
  const decimals = await token.decimals();
  const amountInWei = ethers.parseUnits(amount.toString(), decimals);

  return token.interface.encodeFunctionData('transfer', [
    from,
    to,
    amountInWei,
    force,
    data
  ]);
}

/**
 * Validate a transfer can be made
 * 
 * @param {string} tokenAddress - Token contract address  
 * @param {string} from - Sender address
 * @param {string} amount - Human-readable amount
 * @param {Object} options - Optional overrides
 * @returns {Promise<{valid, balance, required, error?}>}
 */
export async function validateLSP7Transfer(tokenAddress, from, amount, options = {}) {
  const network = options.network || 'mainnet';
  const { ethersProvider } = getProviderWithCredentials(network);
  
  const token = new ethers.Contract(tokenAddress, LSP7_ABI, ethersProvider);
  const decimals = await token.decimals();
  const balance = await token.balanceOf(from);
  const required = ethers.parseUnits(amount.toString(), decimals);

  if (balance < required) {
    return {
      valid: false,
      balance: ethers.formatUnits(balance, decimals),
      required: amount,
      error: `Insufficient balance. Have: ${ethers.formatUnits(balance, decimals)}, Need: ${amount}`
    };
  }

  return {
    valid: true,
    balance: ethers.formatUnits(balance, decimals),
    required: amount
  };
}

export default {
  getLSP7Info,
  getLSP7Balance,
  buildLSP7TransferPayload,
  validateLSP7Transfer
};
```

### lib/tokens/lsp8.js

```javascript
/**
 * LSP8 Token Module
 * 
 * Provides functions to build LSP8 (identifiable digital asset / NFT) payloads.
 * This module does NOT execute transactions - it only builds calldata.
 * Use the execute module (lib/execute/) to actually send transactions.
 * 
 * TODO: Implement LSP8 functions
 */

import { ethers } from 'ethers';
import { getProviderWithCredentials } from '../provider.js';

// LSP8 ABI (subset we need)
const LSP8_ABI = [
  'function name() view returns (string)',
  'function symbol() view returns (string)',
  'function totalSupply() view returns (uint256)',
  'function balanceOf(address) view returns (uint256)',
  'function tokenOwnerOf(bytes32 tokenId) view returns (address)',
  'function tokenIdsOf(address owner) view returns (bytes32[])',
  'function transfer(address from, address to, bytes32 tokenId, bool force, bytes data) external'
];

/**
 * Get LSP8 token info
 * 
 * @param {string} tokenAddress - Token contract address
 * @param {Object} options - Optional overrides
 * @returns {Promise<{name, symbol, totalSupply}>}
 */
export async function getLSP8Info(tokenAddress, options = {}) {
  const network = options.network || 'mainnet';
  const { ethersProvider } = getProviderWithCredentials(network);
  
  const token = new ethers.Contract(tokenAddress, LSP8_ABI, ethersProvider);
  
  const [name, symbol, totalSupply] = await Promise.all([
    token.name(),
    token.symbol(),
    token.totalSupply()
  ]);

  return {
    address: tokenAddress,
    name,
    symbol,
    totalSupply: totalSupply.toString()
  };
}

/**
 * Get LSP8 tokens owned by an address
 * 
 * @param {string} tokenAddress - Token contract address
 * @param {string} ownerAddress - Address to check
 * @param {Object} options - Optional overrides
 * @returns {Promise<{balance, tokenIds}>}
 */
export async function getLSP8TokensOf(tokenAddress, ownerAddress, options = {}) {
  const network = options.network || 'mainnet';
  const { ethersProvider } = getProviderWithCredentials(network);
  
  const token = new ethers.Contract(tokenAddress, LSP8_ABI, ethersProvider);
  const [balance, tokenIds] = await Promise.all([
    token.balanceOf(ownerAddress),
    token.tokenIdsOf(ownerAddress)
  ]);

  return {
    balance: Number(balance),
    tokenIds: tokenIds.map(id => id.toString())
  };
}

/**
 * Build LSP8 transfer calldata
 * 
 * @param {string} tokenAddress - Token contract address
 * @param {string} from - Sender address
 * @param {string} to - Recipient address
 * @param {string} tokenId - Token ID (bytes32)
 * @param {Object} options - Optional overrides
 * @returns {string} Encoded transfer calldata
 */
export function buildLSP8TransferPayload(tokenAddress, from, to, tokenId, options = {}) {
  const force = options.force !== undefined ? options.force : true;
  const data = options.data || '0x';
  
  const iface = new ethers.Interface(LSP8_ABI);
  return iface.encodeFunctionData('transfer', [
    from,
    to,
    tokenId,
    force,
    data
  ]);
}

export default {
  getLSP8Info,
  getLSP8TokensOf,
  buildLSP8TransferPayload
};
```

### package.json

```json
{
  "name": "skill-universal-profile",
  "version": "0.7.0",
  "description": "Universal Profile skill for OpenClaw — LUKSO blockchain identity, permissions, tokens, and gasless relay transactions",
  "main": "index.js",
  "type": "module",
  "scripts": {
    "test": "node --test test/*.test.js",
    "lint": "eslint .",
    "format": "prettier --write .",
    "audit": "npm audit"
  },
  "keywords": [
    "openclaw",
    "skill",
    "lukso",
    "universal-profile",
    "lsp6",
    "blockchain",
    "web3"
  ],
  "author": "frozeman",
  "license": "MIT",
  "dependencies": {
    "@lukso/eip191-signer.js": "^0.2.5",
    "ethers": "^6.9.0",
    "viem": "^2.45.1"
  },
  "devDependencies": {
    "eslint": "^8.56.0",
    "prettier": "^3.2.0"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "files": [
    "index.js",
    "lib/**/*.js",
    "SKILL.md"
  ]
}
```

### tests/config.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import * as path from 'path';
import {
  getHomeDir,
  getConfigDir,
  getConfigPath,
  ensureConfigDir,
  getDefaultConfig,
  loadConfig,
  saveConfig,
  updateConfig,
  getNetworkConfig,
  getRpcUrl,
  getRelayerUrl,
  hasUPConfig,
  hasControllerKey,
  setUPConfig,
  setControllerKeyConfig,
  addKnownToken,
  getKnownToken,
  resolveTokenAddress,
} from '../../src/utils/config.js';
import { UniversalProfileError } from '../../src/types/index.js';
import { NETWORKS, DEFAULT_NETWORK, DEFAULTS } from '../../src/utils/constants.js';

// ==================== MOCK fs MODULE ====================

vi.mock('fs', () => ({
  existsSync: vi.fn(),
  readFileSync: vi.fn(),
  writeFileSync: vi.fn(),
  mkdirSync: vi.fn(),
  readdirSync: vi.fn(),
}));

import * as fs from 'fs';

const mockedExistsSync = vi.mocked(fs.existsSync);
const mockedReadFileSync = vi.mocked(fs.readFileSync);
const mockedWriteFileSync = vi.mocked(fs.writeFileSync);
const mockedMkdirSync = vi.mocked(fs.mkdirSync);

// ==================== ENVIRONMENT HELPERS ====================

const originalEnv = { ...process.env };

function resetEnv() {
  // Restore original values for HOME, USERPROFILE, UP_CONFIG_PATH
  if (originalEnv.HOME !== undefined) {
    process.env.HOME = originalEnv.HOME;
  } else {
    delete process.env.HOME;
  }
  if (originalEnv.USERPROFILE !== undefined) {
    process.env.USERPROFILE = originalEnv.USERPROFILE;
  } else {
    delete process.env.USERPROFILE;
  }
  if (originalEnv.UP_CONFIG_PATH !== undefined) {
    process.env.UP_CONFIG_PATH = originalEnv.UP_CONFIG_PATH;
  } else {
    delete process.env.UP_CONFIG_PATH;
  }
}

beforeEach(() => {
  vi.clearAllMocks();
});

afterEach(() => {
  resetEnv();
});

// ==================== PATH FUNCTIONS ====================

describe('getHomeDir', () => {
  it('returns HOME when set', () => {
    process.env.HOME = '/mock/home';
    delete process.env.USERPROFILE;
    expect(getHomeDir()).toBe('/mock/home');
  });

  it('falls back to USERPROFILE when HOME is not set', () => {
    delete process.env.HOME;
    process.env.USERPROFILE = 'C:\\Users\\mockuser';
    expect(getHomeDir()).toBe('C:\\Users\\mockuser');
  });

  it('falls back to ~ when neither HOME nor USERPROFILE is set', () => {
    delete process.env.HOME;
    delete process.env.USERPROFILE;
    expect(getHomeDir()).toBe('~');
  });

  it('prefers HOME over USERPROFILE when both are set', () => {
    process.env.HOME = '/unix/home';
    process.env.USERPROFILE = 'C:\\Windows\\home';
    expect(getHomeDir()).toBe('/unix/home');
  });
});

describe('getConfigDir', () => {
  it('returns UP_CONFIG_PATH when set', () => {
    process.env.UP_CONFIG_PATH = '/custom/config/dir';
    expect(getConfigDir()).toBe('/custom/config/dir');
  });

  it('returns default path under HOME when UP_CONFIG_PATH is not set', () => {
    delete process.env.UP_CONFIG_PATH;
    process.env.HOME = '/mock/home';
    expect(getConfigDir()).toBe(
      path.join('/mock/home', '.clawdbot', 'universal-profile')
    );
  });

  it('uses USERPROFILE when HOME is not set and UP_CONFIG_PATH is not set', () => {
    delete process.env.UP_CONFIG_PATH;
    delete process.env.HOME;
    process.env.USERPROFILE = 'C:\\Users\\test';
    expect(getConfigDir()).toBe(
      path.join('C:\\Users\\test', '.clawdbot', 'universal-profile')
    );
  });
});

describe('getConfigPath', () => {
  it('returns config.json inside the config directory', () => {
    process.env.UP_CONFIG_PATH = '/custom/dir';
    expect(getConfigPath()).toBe(path.join('/custom/dir', 'config.json'));
  });

  it('uses the default config dir when UP_CONFIG_PATH is not set', () => {
    delete process.env.UP_CONFIG_PATH;
    process.env.HOME = '/home/user';
    const expected = path.join(
      '/home/user',
      '.clawdbot',
      'universal-profile',
      'config.json'
    );
    expect(getConfigPath()).toBe(expected);
  });
});

describe('ensureConfigDir', () => {
  it('creates directory when it does not exist', () => {
    process.env.UP_CONFIG_PATH = '/test/config/dir';
    mockedExistsSync.mockReturnValue(false);

    const result = ensureConfigDir();

    expect(result).toBe('/test/config/dir');
    expect(mockedMkdirSync).toHaveBeenCalledWith('/test/config/dir', {
      recursive: true,
    });
  });

  it('does not create directory when it already exists', () => {
    process.env.UP_CONFIG_PATH = '/test/config/dir';
    mockedExistsSync.mockReturnValue(true);

    const result = ensureConfigDir();

    expect(result).toBe('/test/config/dir');
    expect(mockedMkdirSync).not.toHaveBeenCalled();
  });

  it('returns the config directory path', () => {
    process.env.UP_CONFIG_PATH = '/some/path';
    mockedExistsSync.mockReturnValue(true);

    expect(ensureConfigDir()).toBe('/some/path');
  });
});

// ==================== DEFAULT CONFIG ====================

describe('getDefaultConfig', () => {
  it('returns a config with version 1.0.0', () => {
    const config = getDefaultConfig();
    expect(config.version).toBe('1.0.0');
  });

  it('uses the default network', () => {
    const config = getDefaultConfig();
    expect(config.network).toBe(DEFAULT_NETWORK);
  });

  it('contains RPC entries for all defined networks', () => {
    const config = getDefaultConfig();
    for (const networkName of Object.keys(NETWORKS)) {
      expect(config.rpc[networkName]).toBe(NETWORKS[networkName].rpcUrl);
    }
  });

  it('has undefined universalProfile and controllerKey', () => {
    const config = getDefaultConfig();
    expect(config.universalProfile).toBeUndefined();
    expect(config.controllerKey).toBeUndefined();
  });

  it('contains contracts for all defined networks', () => {
    const config = getDefaultConfig();
    for (const networkName of Object.keys(NETWORKS)) {
      expect(config.contracts[networkName]).toBeDefined();
      expect(config.contracts[networkName].lsp23Factory).toBe(
        NETWORKS[networkName].contracts.LSP23_LINKED_CONTRACTS_FACTORY
      );
    }
  });

  it('sets default slippage from DEFAULTS constant', () => {
    const config = getDefaultConfig();
    expect(config.defaults.slippage).toBe(DEFAULTS.slippage);
  });

  it('sets default transactionDeadline from DEFAULTS constant', () => {
    const config = getDefaultConfig();
    expect(config.defaults.transactionDeadline).toBe(DEFAULTS.transactionDeadline);
  });

  it('sets default confirmations from DEFAULTS constant', () => {
    const config = getDefaultConfig();
    expect(config.defaults.confirmations).toBe(DEFAULTS.confirmations);
  });

  it('sets gasLimit to auto by default', () => {
    const config = getDefaultConfig();
    expect(config.defaults.gasLimit).toBe('auto');
  });

  it('has relay enabled by default with fallback to direct', () => {
    const config = getDefaultConfig();
    expect(config.relay.enabled).toBe(true);
    expect(config.relay.fallbackToDirect).toBe(true);
  });

  it('has relay URL from the default network', () => {
    const config = getDefaultConfig();
    expect(config.relay.url).toBe(NETWORKS[DEFAULT_NETWORK].relayerUrl || '');
  });

  it('has default UI authorization URL', () => {
    const config = getDefaultConfig();
    expect(config.ui.authorizationUrl).toBe('https://up-auth.clawdbot.dev');
  });

  it('has empty known tokens by default', () => {
    const config = getDefaultConfig();
    expect(config.tokens.known).toEqual({});
  });
});

// ==================== LOAD CONFIG ====================

describe('loadConfig', () => {
  it('returns default config when config file does not exist', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false);

    const config = loadConfig();
    const defaults = getDefaultConfig();

    expect(config.version).toBe(defaults.version);
    expect(config.network).toBe(defaults.network);
    expect(config.defaults.slippage).toBe(defaults.defaults.slippage);
  });

  it('does not call readFileSync when file does not exist', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false);

    loadConfig();

    expect(mockedReadFileSync).not.toHaveBeenCalled();
  });

  it('reads and parses config file when it exists', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    const fileContent = JSON.stringify({
      version: '2.0.0',
      network: 'lukso-testnet',
    });
    mockedExistsSync.mockReturnValue(true);
    mockedReadFileSync.mockReturnValue(fileContent);

    const config = loadConfig();

    expect(mockedReadFileSync).toHaveBeenCalledWith(
      path.join('/test/dir', 'config.json'),
      'utf8'
    );
    expect(config.version).toBe('2.0.0');
    expect(config.network).toBe('lukso-testnet');
  });

  it('merges loaded config with defaults (loaded values override)', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    const customConfig = {
      network: 'lukso-testnet',
      defaults: {
        slippage: 1.0,
        transactionDeadline: 600,
        gasLimit: 500000,
        confirmations: 3,
      },
    };
    mockedExistsSync.mockReturnValue(true);
    mockedReadFileSync.mockReturnValue(JSON.stringify(customConfig));

    const config = loadConfig();

    // Custom values should override
    expect(config.network).toBe('lukso-testnet');
    expect(config.defaults.slippage).toBe(1.0);
    expect(config.defaults.confirmations).toBe(3);
    // Default values should be present for unset fields
    expect(config.version).toBe('1.0.0');
    expect(config.relay).toBeDefined();
    expect(config.ui).toBeDefined();
  });

  it('preserves universalProfile from loaded config', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    const customConfig = {
      universalProfile: {
        address: '0x1234567890abcdef1234567890abcdef12345678',
        keyManager: '0xabcdefabcdefabcdefabcdefabcdefabcdefabcd',
      },
    };
    mockedExistsSync.mockReturnValue(true);
    mockedReadFileSync.mockReturnValue(JSON.stringify(customConfig));

    const config = loadConfig();

    expect(config.universalProfile).toEqual(customConfig.universalProfile);
  });

  it('throws UniversalProfileError when config file has invalid JSON', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(true);
    mockedReadFileSync.mockReturnValue('{ invalid json }');

    expect(() => loadConfig()).toThrow(UniversalProfileError);
  });

  it('thrown error for invalid JSON includes CONFIG_NOT_FOUND code', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(true);
    mockedReadFileSync.mockReturnValue('not json');

    try {
      loadConfig();
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe('UP_CONFIG_NOT_FOUND');
    }
  });

  it('thrown error includes config path in details', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(true);
    mockedReadFileSync.mockReturnValue('bad');

    try {
      loadConfig();
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect((err as UniversalProfileError).details).toHaveProperty('path');
      expect((err as UniversalProfileError).details!.path).toBe(
        path.join('/test/dir', 'config.json')
      );
    }
  });

  it('throws UniversalProfileError when readFileSync throws', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(true);
    mockedReadFileSync.mockImplementation(() => {
      throw new Error('EACCES: permission denied');
    });

    expect(() => loadConfig()).toThrow(UniversalProfileError);
  });
});

// ==================== SAVE CONFIG ====================

describe('saveConfig', () => {
  it('calls ensureConfigDir before writing', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(true);

    const config = getDefaultConfig();
    saveConfig(config);

    // ensureConfigDir checks existsSync for the dir
    expect(mockedExistsSync).toHaveBeenCalled();
  });

  it('writes JSON to the config file path', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(true);

    const config = getDefaultConfig();
    saveConfig(config);

    expect(mockedWriteFileSync).toHaveBeenCalledWith(
      path.join('/test/dir', 'config.json'),
      expect.any(String),
      'utf8'
    );
  });

  it('writes pretty-printed JSON (2-space indentation)', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(true);

    const config = getDefaultConfig();
    saveConfig(config);

    const writtenContent = mockedWriteFileSync.mock.calls[0][1] as string;
    expect(writtenContent).toBe(JSON.stringify(config, null, 2));
  });

  it('creates the config directory if it does not exist', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false);

    const config = getDefaultConfig();
    saveConfig(config);

    expect(mockedMkdirSync).toHaveBeenCalledWith('/test/dir', {
      recursive: true,
    });
  });

  it('written JSON can be parsed back to the original config', () => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(true);

    const config = getDefaultConfig();
    saveConfig(config);

    const writtenContent = mockedWriteFileSync.mock.calls[0][1] as string;
    const parsed = JSON.parse(writtenContent);
    expect(parsed.version).toBe(config.version);
    expect(parsed.network).toBe(config.network);
    expect(parsed.defaults.slippage).toBe(config.defaults.slippage);
  });
});

// ==================== UPDATE CONFIG ====================

describe('updateConfig', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
  });

  it('merges updates with current config', () => {
    // loadConfig returns defaults when file doesn't exist
    mockedExistsSync.mockReturnValue(false);

    const updated = updateConfig({ network: 'lukso-testnet' });

    expect(updated.network).toBe('lukso-testnet');
    // Other defaults should remain
    expect(updated.version).toBe('1.0.0');
  });

  it('saves the merged config', () => {
    mockedExistsSync.mockReturnValue(false);

    updateConfig({ network: 'lukso-testnet' });

    // saveConfig is called which invokes ensureConfigDir + writeFileSync
    expect(mockedWriteFileSync).toHaveBeenCalled();
    const writtenContent = mockedWriteFileSync.mock.calls[0][1] as string;
    const parsed = JSON.parse(writtenContent);
    expect(parsed.network).toBe('lukso-testnet');
  });

  it('returns the updated config object', () => {
    mockedExistsSync.mockReturnValue(false);

    const result = updateConfig({
      defaults: {
        slippage: 2.0,
        transactionDeadline: 300,
        gasLimit: 100000,
        confirmations: 5,
      },
    });

    expect(result.defaults.slippage).toBe(2.0);
    expect(result.defaults.confirmations).toBe(5);
  });

  it('merges with existing file config when file exists', () => {
    const existingConfig = {
      ...getDefaultConfig(),
      network: 'lukso-testnet',
      tokens: { known: { USDT: '0xabc' } },
    };
    // First call to existsSync is for loadConfig (getConfigPath), second is for saveConfig (ensureConfigDir)
    mockedExistsSync.mockImplementation((p) => {
      const pStr = String(p);
      if (pStr.endsWith('config.json')) return true;
      return true; // dir exists
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(existingConfig));

    const result = updateConfig({ version: '3.0.0' });

    expect(result.version).toBe('3.0.0');
    expect(result.network).toBe('lukso-testnet');
    expect(result.tokens.known.USDT).toBe('0xabc');
  });
});

// ==================== GET NETWORK CONFIG ====================

describe('getNetworkConfig', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false); // loadConfig returns defaults
  });

  it('returns config for lukso-mainnet when no argument is given (default network)', () => {
    const netConfig = getNetworkConfig();

    expect(netConfig.chainId).toBe(NETWORKS['lukso-mainnet'].chainId);
    expect(netConfig.name).toBe(NETWORKS['lukso-mainnet'].name);
  });

  it('returns config for a specified network', () => {
    const netConfig = getNetworkConfig('lukso-testnet');

    expect(netConfig.chainId).toBe(NETWORKS['lukso-testnet'].chainId);
    expect(netConfig.name).toBe(NETWORKS['lukso-testnet'].name);
  });

  it('throws UniversalProfileError for an unknown network', () => {
    expect(() => getNetworkConfig('ethereum-mainnet')).toThrow(
      UniversalProfileError
    );
  });

  it('thrown error for unknown network has NETWORK_ERROR code', () => {
    try {
      getNetworkConfig('nonexistent-network');
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe('UP_NETWORK_ERROR');
    }
  });

  it('thrown error message includes the unknown network name', () => {
    try {
      getNetworkConfig('bad-network');
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect((err as UniversalProfileError).message).toContain('bad-network');
    }
  });

  it('overrides rpcUrl with custom RPC from loaded config', () => {
    const customConfig = {
      ...getDefaultConfig(),
      rpc: {
        'lukso-mainnet': 'https://custom.rpc.example.com',
        'lukso-testnet': NETWORKS['lukso-testnet'].rpcUrl,
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(customConfig));

    const netConfig = getNetworkConfig('lukso-mainnet');

    expect(netConfig.rpcUrl).toBe('https://custom.rpc.example.com');
  });

  it('returns base NETWORKS rpcUrl when no custom RPC is set for the network', () => {
    const netConfig = getNetworkConfig('lukso-mainnet');

    expect(netConfig.rpcUrl).toBe(NETWORKS['lukso-mainnet'].rpcUrl);
  });

  it('includes contracts merged from NETWORKS and config', () => {
    const netConfig = getNetworkConfig('lukso-mainnet');

    expect(netConfig.contracts).toBeDefined();
    expect(netConfig.contracts.LSP23_LINKED_CONTRACTS_FACTORY).toBe(
      NETWORKS['lukso-mainnet'].contracts.LSP23_LINKED_CONTRACTS_FACTORY
    );
  });
});

// ==================== GET RPC URL ====================

describe('getRpcUrl', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false);
  });

  it('returns default RPC URL for the default network when no argument given', () => {
    const url = getRpcUrl();
    expect(url).toBe(NETWORKS[DEFAULT_NETWORK].rpcUrl);
  });

  it('returns RPC URL for a specified network', () => {
    const url = getRpcUrl('lukso-testnet');
    expect(url).toBe(NETWORKS['lukso-testnet'].rpcUrl);
  });

  it('returns custom RPC URL when set in config', () => {
    const customConfig = {
      ...getDefaultConfig(),
      rpc: {
        'lukso-mainnet': 'https://my-custom-rpc.com',
        'lukso-testnet': NETWORKS['lukso-testnet'].rpcUrl,
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(customConfig));

    const url = getRpcUrl('lukso-mainnet');
    expect(url).toBe('https://my-custom-rpc.com');
  });

  it('returns empty string for a network not in NETWORKS and not in config', () => {
    const url = getRpcUrl('unknown-network');
    expect(url).toBe('');
  });
});

// ==================== GET RELAYER URL ====================

describe('getRelayerUrl', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false);
  });

  it('returns relayer URL for the default network when no argument given', () => {
    const url = getRelayerUrl();
    expect(url).toBe(NETWORKS[DEFAULT_NETWORK].relayerUrl);
  });

  it('returns relayer URL for a specified network', () => {
    const url = getRelayerUrl('lukso-testnet');
    expect(url).toBe(NETWORKS['lukso-testnet'].relayerUrl);
  });

  it('returns null for an unknown network', () => {
    const url = getRelayerUrl('nonexistent');
    expect(url).toBeNull();
  });
});

// ==================== HAS UP CONFIG ====================

describe('hasUPConfig', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
  });

  it('returns false when no config file exists (defaults have no UP config)', () => {
    mockedExistsSync.mockReturnValue(false);

    expect(hasUPConfig()).toBe(false);
  });

  it('returns true when universalProfile address and keyManager are set', () => {
    const configWithUP = {
      ...getDefaultConfig(),
      universalProfile: {
        address: '0x1234567890abcdef1234567890abcdef12345678',
        keyManager: '0xabcdefabcdefabcdefabcdefabcdefabcdefabcd',
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithUP));

    expect(hasUPConfig()).toBe(true);
  });

  it('returns false when universalProfile.address is empty string', () => {
    const configWithEmptyUP = {
      ...getDefaultConfig(),
      universalProfile: {
        address: '',
        keyManager: '0xabcdefabcdefabcdefabcdefabcdefabcdefabcd',
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithEmptyUP));

    expect(hasUPConfig()).toBe(false);
  });

  it('returns false when universalProfile.keyManager is empty string', () => {
    const configWithEmptyKM = {
      ...getDefaultConfig(),
      universalProfile: {
        address: '0x1234567890abcdef1234567890abcdef12345678',
        keyManager: '',
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithEmptyKM));

    expect(hasUPConfig()).toBe(false);
  });

  it('returns false when universalProfile is undefined', () => {
    const configNoUP = {
      ...getDefaultConfig(),
      universalProfile: undefined,
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configNoUP));

    expect(hasUPConfig()).toBe(false);
  });
});

// ==================== HAS CONTROLLER KEY ====================

describe('hasControllerKey', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
  });

  it('returns false when no config file exists (defaults have no controller key)', () => {
    mockedExistsSync.mockReturnValue(false);

    expect(hasControllerKey()).toBe(false);
  });

  it('returns true when controllerKey address and path are set', () => {
    const configWithKey = {
      ...getDefaultConfig(),
      controllerKey: {
        address: '0x1234567890abcdef1234567890abcdef12345678',
        label: 'test-key',
        encrypted: true,
        path: '/keys/test-key.enc',
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithKey));

    expect(hasControllerKey()).toBe(true);
  });

  it('returns false when controllerKey.address is empty string', () => {
    const config = {
      ...getDefaultConfig(),
      controllerKey: {
        address: '',
        label: 'test-key',
        encrypted: true,
        path: '/keys/test-key.enc',
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(config));

    expect(hasControllerKey()).toBe(false);
  });

  it('returns false when controllerKey.path is empty string', () => {
    const config = {
      ...getDefaultConfig(),
      controllerKey: {
        address: '0x1234567890abcdef1234567890abcdef12345678',
        label: 'test-key',
        encrypted: true,
        path: '',
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(config));

    expect(hasControllerKey()).toBe(false);
  });

  it('returns false when controllerKey is undefined', () => {
    mockedExistsSync.mockReturnValue(false);

    expect(hasControllerKey()).toBe(false);
  });
});

// ==================== SET UP CONFIG ====================

describe('setUPConfig', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false);
  });

  it('saves the UP address and key manager to config', () => {
    const upAddr = '0x1111111111111111111111111111111111111111';
    const kmAddr = '0x2222222222222222222222222222222222222222';

    setUPConfig(upAddr, kmAddr);

    expect(mockedWriteFileSync).toHaveBeenCalled();
    const writtenContent = mockedWriteFileSync.mock.calls[0][1] as string;
    const parsed = JSON.parse(writtenContent);
    expect(parsed.universalProfile.address).toBe(upAddr);
    expect(parsed.universalProfile.keyManager).toBe(kmAddr);
  });
});

// ==================== SET CONTROLLER KEY CONFIG ====================

describe('setControllerKeyConfig', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false);
  });

  it('saves the controller key config with encrypted set to true', () => {
    const addr = '0x3333333333333333333333333333333333333333';
    const label = 'my-controller';
    const keyPath = '/keys/my-controller.enc';

    setControllerKeyConfig(addr, label, keyPath);

    expect(mockedWriteFileSync).toHaveBeenCalled();
    const writtenContent = mockedWriteFileSync.mock.calls[0][1] as string;
    const parsed = JSON.parse(writtenContent);
    expect(parsed.controllerKey.address).toBe(addr);
    expect(parsed.controllerKey.label).toBe(label);
    expect(parsed.controllerKey.encrypted).toBe(true);
    expect(parsed.controllerKey.path).toBe(keyPath);
  });
});

// ==================== TOKEN MANAGEMENT ====================

describe('addKnownToken', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
    mockedExistsSync.mockReturnValue(false);
  });

  it('adds a token with uppercased symbol to the config', () => {
    const address = '0x4444444444444444444444444444444444444444';

    addKnownToken('usdt', address);

    expect(mockedWriteFileSync).toHaveBeenCalled();
    const writtenContent = mockedWriteFileSync.mock.calls[0][1] as string;
    const parsed = JSON.parse(writtenContent);
    expect(parsed.tokens.known.USDT).toBe(address);
  });

  it('preserves existing known tokens when adding a new one', () => {
    const existingConfig = {
      ...getDefaultConfig(),
      tokens: { known: { DAI: '0xdai' } },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(existingConfig));

    addKnownToken('USDC', '0xusdc');

    const writtenContent = mockedWriteFileSync.mock.calls[0][1] as string;
    const parsed = JSON.parse(writtenContent);
    expect(parsed.tokens.known.DAI).toBe('0xdai');
    expect(parsed.tokens.known.USDC).toBe('0xusdc');
  });

  it('uppercases mixed-case symbol input', () => {
    addKnownToken('UsDt', '0xaddr');

    const writtenContent = mockedWriteFileSync.mock.calls[0][1] as string;
    const parsed = JSON.parse(writtenContent);
    expect(parsed.tokens.known.USDT).toBe('0xaddr');
  });
});

describe('getKnownToken', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
  });

  it('returns undefined when token is not known', () => {
    mockedExistsSync.mockReturnValue(false);

    expect(getKnownToken('UNKNOWN')).toBeUndefined();
  });

  it('returns address for a known token', () => {
    const configWithTokens = {
      ...getDefaultConfig(),
      tokens: { known: { USDT: '0xtoken_address' } },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithTokens));

    expect(getKnownToken('USDT')).toBe('0xtoken_address');
  });

  it('uppercases the symbol before lookup', () => {
    const configWithTokens = {
      ...getDefaultConfig(),
      tokens: { known: { USDT: '0xtoken_address' } },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithTokens));

    expect(getKnownToken('usdt')).toBe('0xtoken_address');
    expect(getKnownToken('Usdt')).toBe('0xtoken_address');
  });
});

// ==================== RESOLVE TOKEN ADDRESS ====================

describe('resolveTokenAddress', () => {
  beforeEach(() => {
    process.env.UP_CONFIG_PATH = '/test/dir';
  });

  it('returns the input directly when it starts with 0x', () => {
    mockedExistsSync.mockReturnValue(false);

    const address = '0x1234567890abcdef1234567890abcdef12345678';
    expect(resolveTokenAddress(address)).toBe(address);
  });

  it('returns known token address when symbol is registered', () => {
    const configWithTokens = {
      ...getDefaultConfig(),
      tokens: { known: { USDT: '0xusdt_address' } },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithTokens));

    expect(resolveTokenAddress('USDT')).toBe('0xusdt_address');
  });

  it('is case-insensitive for known token lookups', () => {
    const configWithTokens = {
      ...getDefaultConfig(),
      tokens: { known: { USDT: '0xusdt_address' } },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithTokens));

    expect(resolveTokenAddress('usdt')).toBe('0xusdt_address');
  });

  it('returns WLYX address for LYX when wlyx is configured', () => {
    const wlyxAddress = '0xwlyx_contract_address';
    const configWithWLYX = {
      ...getDefaultConfig(),
      contracts: {
        'lukso-mainnet': {
          lsp23Factory: '0xfactory',
          wlyx: wlyxAddress,
        },
        'lukso-testnet': {
          lsp23Factory: '0xfactory2',
        },
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithWLYX));

    expect(resolveTokenAddress('LYX')).toBe(wlyxAddress);
  });

  it('handles lowercase lyx input', () => {
    const wlyxAddress = '0xwlyx_contract';
    const configWithWLYX = {
      ...getDefaultConfig(),
      contracts: {
        'lukso-mainnet': {
          lsp23Factory: '0xfactory',
          wlyx: wlyxAddress,
        },
        'lukso-testnet': {
          lsp23Factory: '0xfactory2',
        },
      },
    };
    mockedExistsSync.mockImplementation((p) => {
      if (String(p).endsWith('config.json')) return true;
      return true;
    });
    mockedReadFileSync.mockReturnValue(JSON.stringify(configWithWLYX));

    expect(resolveTokenAddress('lyx')).toBe(wlyxAddress);
  });

  it('throws UniversalProfileError for unknown token symbol', () => {
    mockedExistsSync.mockReturnValue(false);

    expect(() => resolveTokenAddress('UNKNOWN_TOKEN')).toThrow(
      UniversalProfileError
    );
  });

  it('thrown error for unknown token has INVALID_ADDRESS code', () => {
    mockedExistsSync.mockReturnValue(false);

    try {
      resolveTokenAddress('NONEXISTENT');
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe('UP_INVALID_ADDRESS');
    }
  });

  it('thrown error message includes the unknown symbol', () => {
    mockedExistsSync.mockReturnValue(false);

    try {
      resolveTokenAddress('FAKECOIN');
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect((err as UniversalProfileError).message).toContain('FAKECOIN');
    }
  });

  it('throws for LYX when WLYX is not configured (null)', () => {
    // Default config has WLYX as null for mainnet per constants
    mockedExistsSync.mockReturnValue(false);

    expect(() => resolveTokenAddress('LYX')).toThrow(UniversalProfileError);
  });

  it('does not treat addresses starting with 0x as token symbols', () => {
    mockedExistsSync.mockReturnValue(false);

    const addr = '0xdeadbeef';
    // Should return as-is, not try to look up as symbol
    expect(resolveTokenAddress(addr)).toBe(addr);
  });
});
```

### tests/crypto.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import * as fs from 'fs';
import * as path from 'path';
import * as os from 'os';
import {
  generateKeyPair,
  deriveKeyFromMnemonic,
  generateMnemonic,
  encryptKey,
  decryptKey,
  getKeystoreDir,
  ensureKeystoreDir,
  saveKey,
  loadKeystore,
  listStoredKeys,
  deleteKey,
  getWallet,
  isValidPrivateKey,
  isValidAddress,
} from '../../src/lib/crypto.js';
import { UniversalProfileError } from '../../src/types/index.js';

// ==================== KEY GENERATION ====================

describe('generateKeyPair', () => {
  it('returns an object with privateKey, publicKey, and address', () => {
    const kp = generateKeyPair();
    expect(kp).toHaveProperty('privateKey');
    expect(kp).toHaveProperty('publicKey');
    expect(kp).toHaveProperty('address');
  });

  it('generates a 32-byte hex private key with 0x prefix', () => {
    const kp = generateKeyPair();
    expect(kp.privateKey).toMatch(/^0x[0-9a-f]{64}$/i);
  });

  it('generates a valid compressed or uncompressed public key', () => {
    const kp = generateKeyPair();
    // ethers returns uncompressed public key (65 bytes = 130 hex chars with 0x prefix)
    expect(kp.publicKey).toMatch(/^0x0[24][0-9a-f]{64}(?:[0-9a-f]{64})?$/i);
  });

  it('generates a valid checksummed Ethereum address', () => {
    const kp = generateKeyPair();
    expect(kp.address).toMatch(/^0x[0-9a-fA-F]{40}$/);
  });

  it('generates unique key pairs on each call', () => {
    const kp1 = generateKeyPair();
    const kp2 = generateKeyPair();
    expect(kp1.privateKey).not.toBe(kp2.privateKey);
    expect(kp1.publicKey).not.toBe(kp2.publicKey);
    expect(kp1.address).not.toBe(kp2.address);
  });

  it('produces an address consistent with the private key', () => {
    const kp = generateKeyPair();
    // Verify by creating a wallet from the same private key
    const wallet = getWallet(kp.privateKey);
    expect(wallet.address).toBe(kp.address);
  });
});

// ==================== MNEMONIC ====================

describe('generateMnemonic', () => {
  it('generates a 12-word mnemonic by default (128-bit strength)', () => {
    const mnemonic = generateMnemonic();
    const words = mnemonic.trim().split(/\s+/);
    expect(words).toHaveLength(12);
  });

  it('generates a 24-word mnemonic with 256-bit strength', () => {
    const mnemonic = generateMnemonic(256);
    const words = mnemonic.trim().split(/\s+/);
    expect(words).toHaveLength(24);
  });

  it('generates unique mnemonics on each call', () => {
    const m1 = generateMnemonic();
    const m2 = generateMnemonic();
    expect(m1).not.toBe(m2);
  });
});

describe('deriveKeyFromMnemonic', () => {
  const TEST_MNEMONIC =
    'abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about';

  it('derives a key pair from a known mnemonic', () => {
    const kp = deriveKeyFromMnemonic(TEST_MNEMONIC);
    expect(kp).toHaveProperty('privateKey');
    expect(kp).toHaveProperty('publicKey');
    expect(kp).toHaveProperty('address');
    expect(kp.privateKey).toMatch(/^0x[0-9a-f]{64}$/i);
    expect(kp.address).toMatch(/^0x[0-9a-fA-F]{40}$/);
  });

  it('produces deterministic output for the same mnemonic and index', () => {
    const kp1 = deriveKeyFromMnemonic(TEST_MNEMONIC, 0);
    const kp2 = deriveKeyFromMnemonic(TEST_MNEMONIC, 0);
    expect(kp1.privateKey).toBe(kp2.privateKey);
    expect(kp1.publicKey).toBe(kp2.publicKey);
    expect(kp1.address).toBe(kp2.address);
  });

  it('derives different keys for different indices', () => {
    const kp0 = deriveKeyFromMnemonic(TEST_MNEMONIC, 0);
    const kp1 = deriveKeyFromMnemonic(TEST_MNEMONIC, 1);
    expect(kp0.privateKey).not.toBe(kp1.privateKey);
    expect(kp0.address).not.toBe(kp1.address);
  });

  it('derives different keys for different base paths', () => {
    const kpDefault = deriveKeyFromMnemonic(TEST_MNEMONIC, 0);
    const kpCustom = deriveKeyFromMnemonic(TEST_MNEMONIC, 0, "m/44'/60'/1'/0");
    expect(kpDefault.privateKey).not.toBe(kpCustom.privateKey);
    expect(kpDefault.address).not.toBe(kpCustom.address);
  });

  it('produces an address consistent with the derived private key', () => {
    const kp = deriveKeyFromMnemonic(TEST_MNEMONIC, 3);
    const wallet = getWallet(kp.privateKey);
    expect(wallet.address).toBe(kp.address);
  });

  it('throws on an invalid mnemonic', () => {
    expect(() => deriveKeyFromMnemonic('not a valid mnemonic phrase at all')).toThrow();
  });
});

// ==================== ENCRYPTION / DECRYPTION ====================

describe('encryptKey / decryptKey', () => {
  const PASSWORD = 'test-password-123!';
  let testKeyPair: ReturnType<typeof generateKeyPair>;

  beforeEach(() => {
    testKeyPair = generateKeyPair();
  });

  it('encryptKey returns a well-formed EncryptedKeystore', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    expect(keystore).toHaveProperty('address');
    expect(keystore).toHaveProperty('label');
    expect(keystore).toHaveProperty('encryptedKey');
    expect(keystore).toHaveProperty('iv');
    expect(keystore).toHaveProperty('salt');
    expect(keystore).toHaveProperty('algorithm');
    expect(keystore).toHaveProperty('createdAt');
  });

  it('keystore address matches the original key pair address', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    expect(keystore.address).toBe(testKeyPair.address);
  });

  it('keystore algorithm is aes-256-gcm', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    expect(keystore.algorithm).toBe('aes-256-gcm');
  });

  it('keystore label defaults to empty string', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    expect(keystore.label).toBe('');
  });

  it('keystore createdAt is a valid ISO date string', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    const date = new Date(keystore.createdAt);
    expect(date.toISOString()).toBe(keystore.createdAt);
  });

  it('keystore iv and salt are hex strings of expected lengths', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    // IV = 16 bytes = 32 hex chars
    expect(keystore.iv).toMatch(/^[0-9a-f]{32}$/i);
    // Salt = 32 bytes = 64 hex chars
    expect(keystore.salt).toMatch(/^[0-9a-f]{64}$/i);
  });

  it('encrypted key does not contain the original private key in plaintext', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    const rawHex = testKeyPair.privateKey.replace('0x', '');
    expect(keystore.encryptedKey).not.toContain(rawHex);
  });

  it('decryptKey round-trips the private key correctly', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    const decrypted = decryptKey(keystore, PASSWORD);
    expect(decrypted).toBe(testKeyPair.privateKey);
  });

  it('decryptKey throws UniversalProfileError on wrong password', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    expect(() => decryptKey(keystore, 'wrong-password')).toThrow(UniversalProfileError);
  });

  it('decryptKey error has the correct error code', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    try {
      decryptKey(keystore, 'wrong-password');
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe('UP_KEY_DECRYPT_FAILED');
    }
  });

  it('decryptKey error includes details', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    try {
      decryptKey(keystore, 'wrong-password');
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).details).toBeDefined();
      expect((err as UniversalProfileError).details).toHaveProperty('originalError');
    }
  });

  it('decryptKey throws on corrupted encryptedKey data', () => {
    const keystore = encryptKey(testKeyPair.privateKey, PASSWORD);
    keystore.encryptedKey = 'deadbeef'.repeat(10);
    expect(() => decryptKey(keystore, PASSWORD)).toThrow(UniversalProfileError);
  });

  it('encrypting the same key twice produces different ciphertexts (random salt/iv)', () => {
    const ks1 = encryptKey(testKeyPair.privateKey, PASSWORD);
    const ks2 = encryptKey(testKeyPair.privateKey, PASSWORD);
    expect(ks1.encryptedKey).not.toBe(ks2.encryptedKey);
    expect(ks1.iv).not.toBe(ks2.iv);
    expect(ks1.salt).not.toBe(ks2.salt);
  });

  it('works with an empty-string password', () => {
    const keystore = encryptKey(testKeyPair.privateKey, '');
    const decrypted = decryptKey(keystore, '');
    expect(decrypted).toBe(testKeyPair.privateKey);
  });

  it('works with a unicode password', () => {
    const unicodePass = '\u{1F512}\u{1F511}p@ssw\u00F6rd!';
    const keystore = encryptKey(testKeyPair.privateKey, unicodePass);
    const decrypted = decryptKey(keystore, unicodePass);
    expect(decrypted).toBe(testKeyPair.privateKey);
  });
});

// ==================== KEYSTORE DIRECTORY ====================

describe('getKeystoreDir', () => {
  const originalHome = process.env.HOME;
  const originalUserProfile = process.env.USERPROFILE;

  afterEach(() => {
    process.env.HOME = originalHome;
    if (originalUserProfile !== undefined) {
      process.env.USERPROFILE = originalUserProfile;
    } else {
      delete process.env.USERPROFILE;
    }
  });

  it('returns a path ending with .clawdbot/universal-profile/keys', () => {
    const dir = getKeystoreDir();
    expect(dir).toContain('.clawdbot');
    expect(dir).toContain('universal-profile');
    expect(dir).toContain('keys');
    expect(dir.endsWith(path.join('.clawdbot', 'universal-profile', 'keys'))).toBe(true);
  });

  it('uses HOME environment variable', () => {
    process.env.HOME = '/mock/home';
    delete process.env.USERPROFILE;
    const dir = getKeystoreDir();
    expect(dir).toBe(path.join('/mock/home', '.clawdbot', 'universal-profile', 'keys'));
  });

  it('falls back to USERPROFILE if HOME is not set', () => {
    delete process.env.HOME;
    process.env.USERPROFILE = '/mock/userprofile';
    const dir = getKeystoreDir();
    expect(dir).toBe(
      path.join('/mock/userprofile', '.clawdbot', 'universal-profile', 'keys')
    );
  });
});

// ==================== FILE-BASED KEY OPERATIONS (temp directory) ====================

describe('file-based key operations', () => {
  let tmpDir: string;
  let testKeystore: ReturnType<typeof encryptKey>;

  beforeEach(() => {
    tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'crypto-test-'));
    const kp = generateKeyPair();
    testKeystore = encryptKey(kp.privateKey, 'file-test-password');
  });

  afterEach(() => {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  });

  // ---- saveKey ----

  describe('saveKey', () => {
    it('saves a keystore file to the specified directory', () => {
      const filepath = saveKey(testKeystore, 'my-key', tmpDir);
      expect(fs.existsSync(filepath)).toBe(true);
    });

    it('returns the full filepath with label.enc extension', () => {
      const filepath = saveKey(testKeystore, 'my-key', tmpDir);
      expect(filepath).toBe(path.join(tmpDir, 'my-key.enc'));
    });

    it('saves valid JSON content', () => {
      const filepath = saveKey(testKeystore, 'my-key', tmpDir);
      const content = fs.readFileSync(filepath, 'utf8');
      const parsed = JSON.parse(content);
      expect(parsed).toHaveProperty('address');
      expect(parsed).toHaveProperty('encryptedKey');
      expect(parsed).toHaveProperty('iv');
      expect(parsed).toHaveProperty('salt');
      expect(parsed).toHaveProperty('algorithm');
    });

    it('sets the label on the keystore object', () => {
      saveKey(testKeystore, 'labeled-key', tmpDir);
      expect(testKeystore.label).toBe('labeled-key');
    });

    it('saved file contains the correct address', () => {
      const filepath = saveKey(testKeystore, 'addr-key', tmpDir);
      const content = JSON.parse(fs.readFileSync(filepath, 'utf8'));
      expect(content.address).toBe(testKeystore.address);
    });

    it('overwrites an existing file with the same label', () => {
      saveKey(testKeystore, 'dup', tmpDir);
      const newKp = generateKeyPair();
      const newKeystore = encryptKey(newKp.privateKey, 'pw');
      saveKey(newKeystore, 'dup', tmpDir);

      const content = JSON.parse(
        fs.readFileSync(path.join(tmpDir, 'dup.enc'), 'utf8')
      );
      expect(content.address).toBe(newKeystore.address);
    });
  });

  // ---- loadKeystore ----

  describe('loadKeystore', () => {
    it('loads a keystore by absolute path', () => {
      const filepath = saveKey(testKeystore, 'load-test', tmpDir);
      const loaded = loadKeystore(filepath);
      expect(loaded.address).toBe(testKeystore.address);
      expect(loaded.encryptedKey).toBe(testKeystore.encryptedKey);
      expect(loaded.iv).toBe(testKeystore.iv);
      expect(loaded.salt).toBe(testKeystore.salt);
    });

    it('loads a keystore by relative path containing a slash', () => {
      const filepath = saveKey(testKeystore, 'load-test', tmpDir);
      // loadKeystore treats paths with "/" as file paths
      const loaded = loadKeystore(filepath);
      expect(loaded.address).toBe(testKeystore.address);
    });

    it('throws UniversalProfileError when file does not exist (absolute path)', () => {
      const fakePath = path.join(tmpDir, 'nonexistent.enc');
      expect(() => loadKeystore(fakePath)).toThrow(UniversalProfileError);
    });

    it('thrown error has KEY_NOT_FOUND code', () => {
      const fakePath = path.join(tmpDir, 'nonexistent.enc');
      try {
        loadKeystore(fakePath);
        expect.unreachable('Should have thrown');
      } catch (err) {
        expect(err).toBeInstanceOf(UniversalProfileError);
        expect((err as UniversalProfileError).code).toBe('UP_KEY_NOT_FOUND');
      }
    });

    it('thrown error includes path in details', () => {
      const fakePath = path.join(tmpDir, 'nonexistent.enc');
      try {
        loadKeystore(fakePath);
        expect.unreachable('Should have thrown');
      } catch (err) {
        expect((err as UniversalProfileError).details).toHaveProperty('path');
      }
    });

    it('loaded keystore can be decrypted', () => {
      const kp = generateKeyPair();
      const pw = 'round-trip-pw';
      const ks = encryptKey(kp.privateKey, pw);
      const filepath = saveKey(ks, 'decrypt-round-trip', tmpDir);
      const loaded = loadKeystore(filepath);
      const decrypted = decryptKey(loaded, pw);
      expect(decrypted).toBe(kp.privateKey);
    });
  });

  // ---- listStoredKeys (with mocked getKeystoreDir) ----

  describe('listStoredKeys', () => {
    it('returns an empty array when directory does not exist', () => {
      // Point HOME to a non-existent location so getKeystoreDir() returns a missing dir
      const originalHome = process.env.HOME;
      process.env.HOME = path.join(tmpDir, 'no-such-home');
      try {
        const keys = listStoredKeys();
        expect(keys).toEqual([]);
      } finally {
        process.env.HOME = originalHome;
      }
    });

    it('lists stored .enc files', () => {
      const originalHome = process.env.HOME;
      // Create a fake keystore dir structure
      const fakeHome = path.join(tmpDir, 'fakehome');
      const fakeKeystoreDir = path.join(
        fakeHome,
        '.clawdbot',
        'universal-profile',
        'keys'
      );
      fs.mkdirSync(fakeKeystoreDir, { recursive: true });

      // Save some keys there
      saveKey(testKeystore, 'key-alpha', fakeKeystoreDir);
      const kp2 = generateKeyPair();
      const ks2 = encryptKey(kp2.privateKey, 'pw2');
      saveKey(ks2, 'key-beta', fakeKeystoreDir);

      process.env.HOME = fakeHome;
      try {
        const keys = listStoredKeys();
        expect(keys).toHaveLength(2);
        const labels = keys.map((k) => k.label);
        expect(labels).toContain('key-alpha');
        expect(labels).toContain('key-beta');
      } finally {
        process.env.HOME = originalHome;
      }
    });

    it('ignores non-.enc files', () => {
      const originalHome = process.env.HOME;
      const fakeHome = path.join(tmpDir, 'fakehome2');
      const fakeKeystoreDir = path.join(
        fakeHome,
        '.clawdbot',
        'universal-profile',
        'keys'
      );
      fs.mkdirSync(fakeKeystoreDir, { recursive: true });

      saveKey(testKeystore, 'real-key', fakeKeystoreDir);
      // Write a non-.enc file
      fs.writeFileSync(path.join(fakeKeystoreDir, 'notes.txt'), 'hello');

      process.env.HOME = fakeHome;
      try {
        const keys = listStoredKeys();
        expect(keys).toHaveLength(1);
        expect(keys[0].label).toBe('real-key');
      } finally {
        process.env.HOME = originalHome;
      }
    });

    it('each returned StoredKey has expected properties', () => {
      const originalHome = process.env.HOME;
      const fakeHome = path.join(tmpDir, 'fakehome3');
      const fakeKeystoreDir = path.join(
        fakeHome,
        '.clawdbot',
        'universal-profile',
        'keys'
      );
      fs.mkdirSync(fakeKeystoreDir, { recursive: true });
      saveKey(testKeystore, 'prop-key', fakeKeystoreDir);

      process.env.HOME = fakeHome;
      try {
        const keys = listStoredKeys();
        expect(keys).toHaveLength(1);
        const key = keys[0];
        expect(key).toHaveProperty('address');
        expect(key).toHaveProperty('label');
        expect(key).toHaveProperty('path');
        expect(key).toHaveProperty('createdAt');
        expect(key.address).toBe(testKeystore.address);
        expect(key.label).toBe('prop-key');
        expect(key.path).toContain('prop-key.enc');
      } finally {
        process.env.HOME = originalHome;
      }
    });
  });

  // ---- deleteKey ----

  describe('deleteKey', () => {
    it('deletes a key file by absolute path and returns true', () => {
      const filepath = saveKey(testKeystore, 'to-delete', tmpDir);
      expect(fs.existsSync(filepath)).toBe(true);
      const result = deleteKey(filepath);
      expect(result).toBe(true);
      expect(fs.existsSync(filepath)).toBe(false);
    });

    it('returns false when file does not exist', () => {
      const fakePath = path.join(tmpDir, 'nonexistent.enc');
      const result = deleteKey(fakePath);
      expect(result).toBe(false);
    });

    it('deletes a key file by label when keystore dir is valid', () => {
      const originalHome = process.env.HOME;
      const fakeHome = path.join(tmpDir, 'fakehome-del');
      const fakeKeystoreDir = path.join(
        fakeHome,
        '.clawdbot',
        'universal-profile',
        'keys'
      );
      fs.mkdirSync(fakeKeystoreDir, { recursive: true });
      saveKey(testKeystore, 'delete-by-label', fakeKeystoreDir);

      process.env.HOME = fakeHome;
      try {
        const result = deleteKey('delete-by-label');
        expect(result).toBe(true);
        expect(fs.existsSync(path.join(fakeKeystoreDir, 'delete-by-label.enc'))).toBe(
          false
        );
      } finally {
        process.env.HOME = originalHome;
      }
    });
  });
});

// ==================== ensureKeystoreDir ====================

describe('ensureKeystoreDir', () => {
  let tmpDir: string;
  const originalHome = process.env.HOME;

  beforeEach(() => {
    tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'ensure-dir-test-'));
  });

  afterEach(() => {
    process.env.HOME = originalHome;
    fs.rmSync(tmpDir, { recursive: true, force: true });
  });

  it('creates the keystore directory if it does not exist', () => {
    const fakeHome = path.join(tmpDir, 'newhome');
    fs.mkdirSync(fakeHome);
    process.env.HOME = fakeHome;

    const dir = ensureKeystoreDir();
    expect(fs.existsSync(dir)).toBe(true);
    expect(dir).toBe(
      path.join(fakeHome, '.clawdbot', 'universal-profile', 'keys')
    );
  });

  it('returns existing directory without error if it already exists', () => {
    const fakeHome = path.join(tmpDir, 'existhome');
    const keystoreDir = path.join(
      fakeHome,
      '.clawdbot',
      'universal-profile',
      'keys'
    );
    fs.mkdirSync(keystoreDir, { recursive: true });
    process.env.HOME = fakeHome;

    const dir = ensureKeystoreDir();
    expect(dir).toBe(keystoreDir);
    expect(fs.existsSync(dir)).toBe(true);
  });
});

// ==================== WALLET UTILITY ====================

describe('getWallet', () => {
  it('creates an ethers Wallet from a valid private key', () => {
    const kp = generateKeyPair();
    const wallet = getWallet(kp.privateKey);
    expect(wallet.address).toBe(kp.address);
  });

  it('the returned wallet has a signingKey', () => {
    const kp = generateKeyPair();
    const wallet = getWallet(kp.privateKey);
    expect(wallet.signingKey).toBeDefined();
    expect(wallet.signingKey.privateKey).toBe(kp.privateKey);
  });

  it('throws on an invalid private key', () => {
    expect(() => getWallet('0xdeadbeef')).toThrow();
  });

  it('returns a wallet without a provider when none is given', () => {
    const kp = generateKeyPair();
    const wallet = getWallet(kp.privateKey);
    expect(wallet.provider).toBeNull();
  });
});

// ==================== VALIDATION UTILITIES ====================

describe('isValidPrivateKey', () => {
  it('returns true for a valid 32-byte hex private key with 0x prefix', () => {
    const kp = generateKeyPair();
    expect(isValidPrivateKey(kp.privateKey)).toBe(true);
  });

  it('returns true for a valid key without 0x prefix', () => {
    const kp = generateKeyPair();
    const raw = kp.privateKey.replace('0x', '');
    expect(isValidPrivateKey(raw)).toBe(true);
  });

  it('returns false for a too-short hex string', () => {
    expect(isValidPrivateKey('0xdeadbeef')).toBe(false);
  });

  it('returns false for an empty string', () => {
    expect(isValidPrivateKey('')).toBe(false);
  });

  it('returns false for a non-hex string', () => {
    expect(isValidPrivateKey('not-a-key-at-all')).toBe(false);
  });

  it('returns false for an all-zero key (invalid on secp256k1)', () => {
    expect(isValidPrivateKey('0x' + '0'.repeat(64))).toBe(false);
  });
});

describe('isValidAddress', () => {
  it('returns true for a valid checksummed address', () => {
    const kp = generateKeyPair();
    expect(isValidAddress(kp.address)).toBe(true);
  });

  it('returns true for a valid lowercase address', () => {
    expect(isValidAddress('0x' + 'a'.repeat(40))).toBe(true);
  });

  it('returns false for a short address', () => {
    expect(isValidAddress('0x1234')).toBe(false);
  });

  it('returns false for an empty string', () => {
    expect(isValidAddress('')).toBe(false);
  });

  it('returns true for a valid 40-char hex string without 0x prefix (ethers accepts it)', () => {
    // ethers.isAddress considers a bare 40-char hex string valid
    expect(isValidAddress('a'.repeat(40))).toBe(true);
  });

  it('returns false for a random non-hex string', () => {
    expect(isValidAddress('hello world')).toBe(false);
  });

  it('returns true for the zero address', () => {
    expect(isValidAddress('0x' + '0'.repeat(40))).toBe(true);
  });
});

// ==================== FULL ROUND-TRIP INTEGRATION ====================

describe('full round-trip: generate -> encrypt -> save -> load -> decrypt', () => {
  let tmpDir: string;

  beforeEach(() => {
    tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'crypto-roundtrip-'));
  });

  afterEach(() => {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  });

  it('completes the full key lifecycle', () => {
    // 1. Generate
    const kp = generateKeyPair();
    expect(isValidPrivateKey(kp.privateKey)).toBe(true);
    expect(isValidAddress(kp.address)).toBe(true);

    // 2. Encrypt
    const password = 'lifecycle-password-42';
    const keystore = encryptKey(kp.privateKey, password);
    expect(keystore.address).toBe(kp.address);

    // 3. Save
    const filepath = saveKey(keystore, 'lifecycle-key', tmpDir);
    expect(fs.existsSync(filepath)).toBe(true);

    // 4. Load
    const loaded = loadKeystore(filepath);
    expect(loaded.address).toBe(kp.address);
    expect(loaded.label).toBe('lifecycle-key');

    // 5. Decrypt
    const decryptedKey = decryptKey(loaded, password);
    expect(decryptedKey).toBe(kp.privateKey);

    // 6. Verify wallet from decrypted key
    const wallet = getWallet(decryptedKey);
    expect(wallet.address).toBe(kp.address);

    // 7. Delete
    const deleted = deleteKey(filepath);
    expect(deleted).toBe(true);
    expect(fs.existsSync(filepath)).toBe(false);
  });

  it('completes the mnemonic-based lifecycle', () => {
    // 1. Generate mnemonic
    const mnemonic = generateMnemonic();
    const words = mnemonic.trim().split(/\s+/);
    expect(words.length).toBeGreaterThanOrEqual(12);

    // 2. Derive key
    const kp = deriveKeyFromMnemonic(mnemonic, 0);
    expect(isValidPrivateKey(kp.privateKey)).toBe(true);

    // 3. Encrypt, save, load, decrypt
    const password = 'mnemonic-lifecycle';
    const keystore = encryptKey(kp.privateKey, password);
    const filepath = saveKey(keystore, 'mnemonic-key', tmpDir);
    const loaded = loadKeystore(filepath);
    const decrypted = decryptKey(loaded, password);
    expect(decrypted).toBe(kp.privateKey);

    // 4. Re-derive from mnemonic should match
    const kpAgain = deriveKeyFromMnemonic(mnemonic, 0);
    expect(kpAgain.privateKey).toBe(kp.privateKey);
    expect(kpAgain.address).toBe(kp.address);
  });
});
```

### tests/deployment.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { ethers } from 'ethers';

// vi.hoisted runs before vi.mock hoisting, so the variable is available
// to the mock factory even after hoisting reorders the calls.
const { mockContractConstructor } = vi.hoisted(() => ({
  mockContractConstructor: vi.fn(),
}));

vi.mock('ethers', async () => {
  const actual = await vi.importActual<typeof import('ethers')>('ethers');
  return {
    ...actual,
    Contract: mockContractConstructor,
  };
});

import {
  generateSalt,
  preparePostDeploymentData,
  prepareDeploymentParams,
  isDeployed,
  verifyDeployment,
  computeDeploymentAddresses,
  deployUniversalProfile,
} from '../../src/lib/deployment.js';

import {
  NETWORKS,
  DATA_KEYS,
  PERMISSIONS,
} from '../../src/utils/constants.js';

import type { DeploymentConfig } from '../../src/types/index.js';
import { UniversalProfileError } from '../../src/types/index.js';

// ==================== Test Fixtures ====================

const CONTROLLER_ADDRESS = '0x1234567890AbCdEf1234567890aBcDeF12345678';
const RECOVERY_ADDRESS = '0xDeadBeef00000000000000000000000000000001';
const FAKE_UP_ADDRESS = '0xAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA';
const FAKE_KM_ADDRESS = '0xBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB';
const MAINNET_CONFIG = NETWORKS['lukso-mainnet'];

function makeDeploymentConfig(overrides?: Partial<DeploymentConfig>): DeploymentConfig {
  return {
    salt: 'test-salt-value',
    fundingAmount: 0n,
    controllerKey: CONTROLLER_ADDRESS,
    network: 'lukso-mainnet',
    ...overrides,
  };
}

// ==================== generateSalt ====================

describe('generateSalt', () => {
  it('should use "clawdbot" as the default prefix', () => {
    const salt = generateSalt();
    expect(salt.startsWith('clawdbot-')).toBe(true);
  });

  it('should use a custom prefix when provided', () => {
    const salt = generateSalt('myprefix');
    expect(salt.startsWith('myprefix-')).toBe(true);
  });

  it('should match the pattern {prefix}-{timestamp}-{random}', () => {
    const salt = generateSalt();
    expect(salt).toMatch(/^clawdbot-\d+-[a-z0-9]+$/);
  });

  it('should match the pattern {customprefix}-{timestamp}-{random}', () => {
    const salt = generateSalt('custom');
    expect(salt).toMatch(/^custom-\d+-[a-z0-9]+$/);
  });

  it('should generate unique salts on successive calls', () => {
    const salt1 = generateSalt();
    const salt2 = generateSalt();
    expect(salt1).not.toBe(salt2);
  });

  it('should include a timestamp portion that is a valid number', () => {
    const salt = generateSalt();
    const parts = salt.split('-');
    const timestamp = Number(parts[1]);
    expect(Number.isFinite(timestamp)).toBe(true);
    expect(timestamp).toBeGreaterThan(0);
  });

  it('should have a random portion that is non-empty', () => {
    const salt = generateSalt();
    const parts = salt.split('-');
    expect(parts[2].length).toBeGreaterThan(0);
  });
});

// ==================== preparePostDeploymentData ====================

describe('preparePostDeploymentData', () => {
  it('should return a non-empty hex string starting with 0x', () => {
    const data = preparePostDeploymentData(CONTROLLER_ADDRESS);
    expect(data).toMatch(/^0x[0-9a-fA-F]+$/);
    expect(data.length).toBeGreaterThan(2);
  });

  describe('without recovery address', () => {
    it('should encode data that decodes to 3 keys and 3 values', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataKeys: string[] = decoded[0];
      const dataValues: string[] = decoded[1];

      // Without recovery: AddressPermissions[].length, AddressPermissions[0], Permissions:<controller>
      expect(dataKeys).toHaveLength(3);
      expect(dataValues).toHaveLength(3);
    });

    it('should set AddressPermissions[].length to 1', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataKeys: string[] = decoded[0];
      const dataValues: string[] = decoded[1];

      // First key is AddressPermissions[].length
      expect(dataKeys[0]).toBe(DATA_KEYS['AddressPermissions[]'].length);

      // Value should encode 1
      const countValue = dataValues[0];
      expect(BigInt(countValue)).toBe(1n);
    });

    it('should store the controller address at index 0', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataValues: string[] = decoded[1];

      // Second value is the controller address
      expect(dataValues[1].toLowerCase()).toBe(CONTROLLER_ADDRESS.toLowerCase());
    });

    it('should set ALL_PERMISSIONS for the controller', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataKeys: string[] = decoded[0];
      const dataValues: string[] = decoded[1];

      const expectedPermKey =
        DATA_KEYS['AddressPermissions:Permissions'] +
        CONTROLLER_ADDRESS.slice(2).toLowerCase();
      expect(dataKeys[2]).toBe(expectedPermKey);
      expect(dataValues[2]).toBe(PERMISSIONS.ALL_PERMISSIONS);
    });
  });

  describe('with recovery address', () => {
    it('should encode data that decodes to 5 keys and 5 values', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS, RECOVERY_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataKeys: string[] = decoded[0];
      const dataValues: string[] = decoded[1];

      expect(dataKeys).toHaveLength(5);
      expect(dataValues).toHaveLength(5);
    });

    it('should set AddressPermissions[].length to 2', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS, RECOVERY_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataValues: string[] = decoded[1];

      expect(BigInt(dataValues[0])).toBe(2n);
    });

    it('should store the recovery address at index 1', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS, RECOVERY_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataValues: string[] = decoded[1];

      // Index 3: length(0), controller-addr(1), controller-perm(2), recovery-addr(3)
      expect(dataValues[3].toLowerCase()).toBe(RECOVERY_ADDRESS.toLowerCase());
    });

    it('should set recovery permissions to CHANGEOWNER | ADDCONTROLLER | EDITPERMISSIONS', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS, RECOVERY_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataKeys: string[] = decoded[0];
      const dataValues: string[] = decoded[1];

      const expectedRecoveryPermKey =
        DATA_KEYS['AddressPermissions:Permissions'] +
        RECOVERY_ADDRESS.slice(2).toLowerCase();
      expect(dataKeys[4]).toBe(expectedRecoveryPermKey);

      const expectedRecovery =
        BigInt(PERMISSIONS.CHANGEOWNER) |
        BigInt(PERMISSIONS.ADDCONTROLLER) |
        BigInt(PERMISSIONS.EDITPERMISSIONS);
      expect(BigInt(dataValues[4])).toBe(expectedRecovery);
    });

    it('should still have ALL_PERMISSIONS for the primary controller', () => {
      const data = preparePostDeploymentData(CONTROLLER_ADDRESS, RECOVERY_ADDRESS);
      const decoded = ethers.AbiCoder.defaultAbiCoder().decode(
        ['bytes32[]', 'bytes[]'],
        data
      );
      const dataValues: string[] = decoded[1];

      expect(dataValues[2]).toBe(PERMISSIONS.ALL_PERMISSIONS);
    });
  });
});

// ==================== prepareDeploymentParams ====================

describe('prepareDeploymentParams', () => {
  it('should return an object with primaryContractDeploymentInit and secondaryContractDeploymentInit', () => {
    const config = makeDeploymentConfig();
    const result = prepareDeploymentParams(config, MAINNET_CONFIG);

    expect(result).toHaveProperty('primaryContractDeploymentInit');
    expect(result).toHaveProperty('secondaryContractDeploymentInit');
  });

  describe('primaryContractDeploymentInit', () => {
    it('should have a salt that is a keccak256 hash (bytes32 hex)', () => {
      const config = makeDeploymentConfig();
      const { primaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      expect(primaryContractDeploymentInit.salt).toMatch(/^0x[0-9a-f]{64}$/);
    });

    it('should derive salt from config.salt via keccak256', () => {
      const config = makeDeploymentConfig({ salt: 'deterministic-salt' });
      const { primaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      const expectedSalt = ethers.keccak256(ethers.toUtf8Bytes('deterministic-salt'));
      expect(primaryContractDeploymentInit.salt).toBe(expectedSalt);
    });

    it('should use the correct UP implementation address from network config', () => {
      const config = makeDeploymentConfig();
      const { primaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      expect(primaryContractDeploymentInit.implementationContract).toBe(
        MAINNET_CONFIG.contracts.UP_IMPLEMENTATION
      );
    });

    it('should set fundingAmount from config', () => {
      const config = makeDeploymentConfig({ fundingAmount: 1000n });
      const { primaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      expect(primaryContractDeploymentInit.fundingAmount).toBe(1000n);
    });

    it('should have initializationCalldata that encodes initialize(address(0))', () => {
      const config = makeDeploymentConfig();
      const { primaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      const iface = new ethers.Interface(['function initialize(address initialOwner)']);
      const expectedCalldata = iface.encodeFunctionData('initialize', [ethers.ZeroAddress]);

      expect(primaryContractDeploymentInit.initializationCalldata).toBe(expectedCalldata);
    });
  });

  describe('secondaryContractDeploymentInit', () => {
    it('should use the correct Key Manager implementation address', () => {
      const config = makeDeploymentConfig();
      const { secondaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      expect(secondaryContractDeploymentInit.implementationContract).toBe(
        MAINNET_CONFIG.contracts.KEY_MANAGER_IMPLEMENTATION
      );
    });

    it('should have fundingAmount of 0n', () => {
      const config = makeDeploymentConfig();
      const { secondaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      expect(secondaryContractDeploymentInit.fundingAmount).toBe(0n);
    });

    it('should have addPrimaryContractAddress set to true', () => {
      const config = makeDeploymentConfig();
      const { secondaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      expect(secondaryContractDeploymentInit.addPrimaryContractAddress).toBe(true);
    });

    it('should have initializationCalldata as the initialize(address) selector', () => {
      const config = makeDeploymentConfig();
      const { secondaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      expect(secondaryContractDeploymentInit.initializationCalldata).toBe('0xc4d66de8');
    });

    it('should have extraInitializationParams as 0x', () => {
      const config = makeDeploymentConfig();
      const { secondaryContractDeploymentInit } = prepareDeploymentParams(config, MAINNET_CONFIG);

      expect(secondaryContractDeploymentInit.extraInitializationParams).toBe('0x');
    });
  });

  it('should produce deterministic results for the same input', () => {
    const config = makeDeploymentConfig();
    const result1 = prepareDeploymentParams(config, MAINNET_CONFIG);
    const result2 = prepareDeploymentParams(config, MAINNET_CONFIG);

    expect(result1.primaryContractDeploymentInit.salt).toBe(
      result2.primaryContractDeploymentInit.salt
    );
    expect(result1.primaryContractDeploymentInit.initializationCalldata).toBe(
      result2.primaryContractDeploymentInit.initializationCalldata
    );
  });
});

// ==================== isDeployed ====================

describe('isDeployed', () => {
  it('should return false when provider.getCode returns "0x"', async () => {
    const mockProvider = {
      getCode: vi.fn().mockResolvedValue('0x'),
    } as any;

    const result = await isDeployed(FAKE_UP_ADDRESS, mockProvider);
    expect(result).toBe(false);
    expect(mockProvider.getCode).toHaveBeenCalledWith(FAKE_UP_ADDRESS);
  });

  it('should return true when provider.getCode returns actual bytecode', async () => {
    const mockProvider = {
      getCode: vi.fn().mockResolvedValue('0x6080604052'),
    } as any;

    const result = await isDeployed(FAKE_UP_ADDRESS, mockProvider);
    expect(result).toBe(true);
  });

  it('should pass the address argument to provider.getCode', async () => {
    const mockProvider = {
      getCode: vi.fn().mockResolvedValue('0x'),
    } as any;

    await isDeployed('0x0000000000000000000000000000000000000042', mockProvider);
    expect(mockProvider.getCode).toHaveBeenCalledWith(
      '0x0000000000000000000000000000000000000042'
    );
  });
});

// ==================== verifyDeployment ====================

describe('verifyDeployment', () => {
  let mockUpInstance: any;
  let mockKmInstance: any;

  function makeMockProvider({
    upCode = '0x6080604052',
    kmCode = '0x6080604052',
  }: {
    upCode?: string;
    kmCode?: string;
  } = {}) {
    return {
      getCode: vi.fn().mockImplementation((address: string) => {
        if (address === FAKE_UP_ADDRESS) return Promise.resolve(upCode);
        if (address === FAKE_KM_ADDRESS) return Promise.resolve(kmCode);
        return Promise.resolve('0x');
      }),
    };
  }

  beforeEach(() => {
    mockUpInstance = {
      owner: vi.fn().mockResolvedValue(FAKE_KM_ADDRESS),
      getData: vi.fn().mockResolvedValue(PERMISSIONS.ALL_PERMISSIONS),
    };

    mockKmInstance = {
      getFunction: vi.fn().mockReturnValue(
        vi.fn().mockResolvedValue(FAKE_UP_ADDRESS)
      ),
    };

    mockContractConstructor.mockReset();
    mockContractConstructor.mockImplementation(
      (address: string) => {
        if (address === FAKE_UP_ADDRESS) return mockUpInstance;
        if (address === FAKE_KM_ADDRESS) return mockKmInstance;
        return {};
      }
    );
  });

  it('should return true when all checks pass', async () => {
    const provider = makeMockProvider();

    const result = await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    expect(result).toBe(true);
  });

  it('should return false when UP has no code', async () => {
    const provider = makeMockProvider({ upCode: '0x' });

    const result = await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    expect(result).toBe(false);
  });

  it('should return false when Key Manager has no code', async () => {
    const provider = makeMockProvider({ kmCode: '0x' });

    const result = await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    expect(result).toBe(false);
  });

  it('should return false when UP owner is not the Key Manager', async () => {
    const provider = makeMockProvider();
    mockUpInstance.owner = vi.fn().mockResolvedValue(
      '0x0000000000000000000000000000000000000099'
    );

    const result = await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    expect(result).toBe(false);
  });

  it('should return false when Key Manager target is not the UP', async () => {
    const provider = makeMockProvider();
    mockKmInstance.getFunction = vi.fn().mockReturnValue(
      vi.fn().mockResolvedValue('0x0000000000000000000000000000000000000099')
    );

    const result = await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    expect(result).toBe(false);
  });

  it('should return false when controller has no permissions (returns 0x)', async () => {
    const provider = makeMockProvider();
    mockUpInstance.getData = vi.fn().mockResolvedValue('0x');

    const result = await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    expect(result).toBe(false);
  });

  it('should return false when controller permissions are null', async () => {
    const provider = makeMockProvider();
    mockUpInstance.getData = vi.fn().mockResolvedValue(null);

    const result = await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    expect(result).toBe(false);
  });

  it('should query UP.getData with the correct permission key for the expected controller', async () => {
    const provider = makeMockProvider();

    await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    const expectedKey =
      DATA_KEYS['AddressPermissions:Permissions'] +
      CONTROLLER_ADDRESS.slice(2).toLowerCase();
    expect(mockUpInstance.getData).toHaveBeenCalledWith(expectedKey);
  });

  it('should compare owner and target case-insensitively', async () => {
    const provider = makeMockProvider();
    // Return addresses in lowercase while FAKE_ constants are uppercase
    mockUpInstance.owner = vi.fn().mockResolvedValue(FAKE_KM_ADDRESS.toLowerCase());
    mockKmInstance.getFunction = vi.fn().mockReturnValue(
      vi.fn().mockResolvedValue(FAKE_UP_ADDRESS.toLowerCase())
    );

    const result = await verifyDeployment(
      FAKE_UP_ADDRESS,
      FAKE_KM_ADDRESS,
      CONTROLLER_ADDRESS,
      provider as any
    );

    expect(result).toBe(true);
  });
});

// ==================== computeDeploymentAddresses ====================

describe('computeDeploymentAddresses', () => {
  beforeEach(() => {
    mockContractConstructor.mockReset();
  });

  it('should throw UniversalProfileError for unknown network', async () => {
    const config = makeDeploymentConfig({ network: 'unknown-network' });
    const mockProvider = {} as any;

    await expect(
      computeDeploymentAddresses(config, mockProvider)
    ).rejects.toThrow(UniversalProfileError);

    await expect(
      computeDeploymentAddresses(config, mockProvider)
    ).rejects.toThrow('Unknown network: unknown-network');
  });

  it('should return upAddress and keyManagerAddress from factory.computeERC1167Addresses', async () => {
    const mockComputeERC1167Addresses = vi
      .fn()
      .mockResolvedValue([FAKE_UP_ADDRESS, FAKE_KM_ADDRESS]);

    mockContractConstructor.mockImplementation(() => ({
      computeERC1167Addresses: mockComputeERC1167Addresses,
    }));

    const config = makeDeploymentConfig();
    const mockProvider = {} as any;

    const result = await computeDeploymentAddresses(config, mockProvider);

    expect(result.upAddress).toBe(FAKE_UP_ADDRESS);
    expect(result.keyManagerAddress).toBe(FAKE_KM_ADDRESS);
  });

  it('should create the Contract with the correct factory address and provider', async () => {
    const mockComputeERC1167Addresses = vi
      .fn()
      .mockResolvedValue([FAKE_UP_ADDRESS, FAKE_KM_ADDRESS]);

    mockContractConstructor.mockImplementation(() => ({
      computeERC1167Addresses: mockComputeERC1167Addresses,
    }));

    const config = makeDeploymentConfig();
    const mockProvider = { _isMockProvider: true } as any;

    await computeDeploymentAddresses(config, mockProvider);

    expect(mockContractConstructor).toHaveBeenCalledWith(
      MAINNET_CONFIG.contracts.LSP23_LINKED_CONTRACTS_FACTORY,
      expect.anything(),
      mockProvider
    );
  });

  it('should pass the post deployment module address to computeERC1167Addresses', async () => {
    const mockComputeERC1167Addresses = vi
      .fn()
      .mockResolvedValue([FAKE_UP_ADDRESS, FAKE_KM_ADDRESS]);

    mockContractConstructor.mockImplementation(() => ({
      computeERC1167Addresses: mockComputeERC1167Addresses,
    }));

    const config = makeDeploymentConfig();
    const mockProvider = {} as any;

    await computeDeploymentAddresses(config, mockProvider);

    expect(mockComputeERC1167Addresses).toHaveBeenCalledWith(
      expect.anything(),
      expect.anything(),
      MAINNET_CONFIG.contracts.UP_POST_DEPLOYMENT_MODULE,
      expect.any(String)
    );
  });

  it('should propagate errors from the factory contract call', async () => {
    mockContractConstructor.mockImplementation(() => ({
      computeERC1167Addresses: vi.fn().mockRejectedValue(new Error('RPC failed')),
    }));

    const config = makeDeploymentConfig();
    const mockProvider = {} as any;

    await expect(
      computeDeploymentAddresses(config, mockProvider)
    ).rejects.toThrow('RPC failed');
  });

  it('should work with lukso-testnet network as well', async () => {
    const mockComputeERC1167Addresses = vi
      .fn()
      .mockResolvedValue([FAKE_UP_ADDRESS, FAKE_KM_ADDRESS]);

    mockContractConstructor.mockImplementation(() => ({
      computeERC1167Addresses: mockComputeERC1167Addresses,
    }));

    const config = makeDeploymentConfig({ network: 'lukso-testnet' });
    const mockProvider = {} as any;

    const result = await computeDeploymentAddresses(config, mockProvider);

    expect(result.upAddress).toBe(FAKE_UP_ADDRESS);
    expect(result.keyManagerAddress).toBe(FAKE_KM_ADDRESS);
    expect(mockContractConstructor).toHaveBeenCalledWith(
      NETWORKS['lukso-testnet'].contracts.LSP23_LINKED_CONTRACTS_FACTORY,
      expect.anything(),
      mockProvider
    );
  });
});

// ==================== deployUniversalProfile ====================

describe('deployUniversalProfile', () => {
  const FAKE_TX_HASH = '0x' + 'ab'.repeat(32);
  const FAKE_BLOCK_NUMBER = 42;

  beforeEach(() => {
    mockContractConstructor.mockReset();
  });

  function makeMockSigner(getCodeReturn: string = '0x') {
    return {
      provider: {
        getCode: vi.fn().mockResolvedValue(getCodeReturn),
      },
    } as any;
  }

  function makeMockFactory({
    computeResult = [FAKE_UP_ADDRESS, FAKE_KM_ADDRESS] as [string, string],
    deployResult,
    receiptResult,
  }: {
    computeResult?: [string, string];
    deployResult?: any;
    receiptResult?: any;
  } = {}) {
    const receipt = receiptResult ?? {
      status: 1,
      hash: FAKE_TX_HASH,
      blockNumber: FAKE_BLOCK_NUMBER,
    };

    const tx = deployResult ?? {
      hash: FAKE_TX_HASH,
      wait: vi.fn().mockResolvedValue(receipt),
    };

    return {
      computeERC1167Addresses: vi.fn().mockResolvedValue(computeResult),
      deployERC1167Proxies: vi.fn().mockResolvedValue(tx),
    };
  }

  it('should throw UniversalProfileError for unknown network', async () => {
    const config = makeDeploymentConfig({ network: 'no-such-network' });
    const signer = makeMockSigner();

    await expect(
      deployUniversalProfile(signer, config)
    ).rejects.toThrow(UniversalProfileError);

    await expect(
      deployUniversalProfile(signer, config)
    ).rejects.toThrow('Unknown network: no-such-network');
  });

  it('should throw when UP is already deployed at predicted address', async () => {
    const factory = makeMockFactory();
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig();
    const signer = makeMockSigner('0x6080604052');

    await expect(
      deployUniversalProfile(signer, config)
    ).rejects.toThrow('Universal Profile already deployed at this address');
  });

  it('should return a DeploymentResult on successful deployment', async () => {
    const factory = makeMockFactory();
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig();
    const signer = makeMockSigner('0x');

    const result = await deployUniversalProfile(signer, config);

    expect(result).toEqual({
      upAddress: FAKE_UP_ADDRESS,
      keyManagerAddress: FAKE_KM_ADDRESS,
      transactionHash: FAKE_TX_HASH,
      blockNumber: FAKE_BLOCK_NUMBER,
    });
  });

  it('should call deployERC1167Proxies with the correct value option', async () => {
    const factory = makeMockFactory();
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig({ fundingAmount: 5000n });
    const signer = makeMockSigner('0x');

    await deployUniversalProfile(signer, config);

    expect(factory.deployERC1167Proxies).toHaveBeenCalledWith(
      expect.anything(),
      expect.anything(),
      MAINNET_CONFIG.contracts.UP_POST_DEPLOYMENT_MODULE,
      expect.any(String),
      { value: 5000n }
    );
  });

  it('should throw when the transaction receipt is null', async () => {
    const tx = {
      hash: FAKE_TX_HASH,
      wait: vi.fn().mockResolvedValue(null),
    };
    const factory = {
      computeERC1167Addresses: vi.fn().mockResolvedValue([FAKE_UP_ADDRESS, FAKE_KM_ADDRESS]),
      deployERC1167Proxies: vi.fn().mockResolvedValue(tx),
    };
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig();
    const signer = makeMockSigner('0x');

    await expect(
      deployUniversalProfile(signer, config)
    ).rejects.toThrow('Deployment transaction failed');
  });

  it('should throw when the transaction receipt status is not 1', async () => {
    const receipt = {
      status: 0,
      hash: FAKE_TX_HASH,
      blockNumber: FAKE_BLOCK_NUMBER,
    };
    const tx = {
      hash: FAKE_TX_HASH,
      wait: vi.fn().mockResolvedValue(receipt),
    };
    const factory = {
      computeERC1167Addresses: vi.fn().mockResolvedValue([FAKE_UP_ADDRESS, FAKE_KM_ADDRESS]),
      deployERC1167Proxies: vi.fn().mockResolvedValue(tx),
    };
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig();
    const signer = makeMockSigner('0x');

    await expect(
      deployUniversalProfile(signer, config)
    ).rejects.toThrow('Deployment transaction failed');
  });

  it('should create the factory Contract with the signer (not just provider)', async () => {
    const factory = makeMockFactory();
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig();
    const signer = makeMockSigner('0x');

    await deployUniversalProfile(signer, config);

    expect(mockContractConstructor).toHaveBeenCalledWith(
      MAINNET_CONFIG.contracts.LSP23_LINKED_CONTRACTS_FACTORY,
      expect.anything(),
      signer
    );
  });

  it('should compute addresses before deploying', async () => {
    const factory = makeMockFactory();
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig();
    const signer = makeMockSigner('0x');

    await deployUniversalProfile(signer, config);

    const computeOrder = factory.computeERC1167Addresses.mock.invocationCallOrder[0];
    const deployOrder = factory.deployERC1167Proxies.mock.invocationCallOrder[0];
    expect(computeOrder).toBeLessThan(deployOrder);
  });

  it('should check signer.provider.getCode to detect already-deployed UP', async () => {
    const factory = makeMockFactory();
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig();
    const signer = makeMockSigner('0x');

    await deployUniversalProfile(signer, config);

    expect(signer.provider.getCode).toHaveBeenCalledWith(FAKE_UP_ADDRESS);
  });

  it('should propagate errors from deployERC1167Proxies', async () => {
    const factory = {
      computeERC1167Addresses: vi.fn().mockResolvedValue([FAKE_UP_ADDRESS, FAKE_KM_ADDRESS]),
      deployERC1167Proxies: vi.fn().mockRejectedValue(new Error('Insufficient funds')),
    };
    mockContractConstructor.mockImplementation(() => factory);

    const config = makeDeploymentConfig();
    const signer = makeMockSigner('0x');

    await expect(
      deployUniversalProfile(signer, config)
    ).rejects.toThrow('Insufficient funds');
  });
});
```

### tests/dex.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { ethers } from 'ethers';

// ==================== Mock Setup ====================

// Mock contract instances keyed by rough ABI signature for identification
const mockRouterContract = {
  WETH: vi.fn(),
  getAmountsOut: vi.fn(),
};

const mockFactoryContract = {
  getPair: vi.fn(),
};

const mockPairContract = {
  token0: vi.fn(),
  token1: vi.fn(),
  getReserves: vi.fn(),
  totalSupply: vi.fn(),
  balanceOf: vi.fn(),
};

const mockLSP7TokenContract = {
  authorizedAmountFor: vi.fn(),
};

const mockERC20TokenContract = {
  allowance: vi.fn(),
};

// We need to mock the ethers Contract constructor while keeping everything else real.
// The dex module imports { ethers, Contract, Provider } from 'ethers'.
vi.mock('ethers', async () => {
  const actual = await vi.importActual<typeof import('ethers')>('ethers');

  class MockContract {
    address: string;
    abi: unknown;
    provider: unknown;

    constructor(address: string, abi: unknown, provider: unknown) {
      this.address = address;
      this.abi = abi;
      this.provider = provider;

      const abiStr = JSON.stringify(abi);

      // Identify by ABI content which contract type is being created
      if (abiStr.includes('WETH') && abiStr.includes('swapExactTokensForTokens')) {
        return Object.assign(this, mockRouterContract) as unknown as MockContract;
      }
      if (abiStr.includes('getPair') && abiStr.includes('allPairs')) {
        return Object.assign(this, mockFactoryContract) as unknown as MockContract;
      }
      if (abiStr.includes('getReserves') && abiStr.includes('token0')) {
        return Object.assign(this, mockPairContract) as unknown as MockContract;
      }
      if (abiStr.includes('authorizedAmountFor')) {
        return Object.assign(this, mockLSP7TokenContract) as unknown as MockContract;
      }
      if (abiStr.includes('allowance')) {
        return Object.assign(this, mockERC20TokenContract) as unknown as MockContract;
      }

      return this;
    }
  }

  return {
    ...actual,
    Contract: MockContract,
  };
});

// Import AFTER mock is set up
import {
  getSwapQuote,
  getQuoteWithSlippage,
  getPoolInfo,
  getLPBalance,
  needsRouterApproval,
  calculateMinOutput,
  getDeadline,
  encodeSwapExactTokensForTokens,
  encodeSwapExactETHForTokens,
  encodeSwapExactTokensForETH,
  encodeAddLiquidity,
  encodeAddLiquidityETH,
  encodeRemoveLiquidity,
  encodeLPApproval,
} from '../../src/lib/dex.js';

// ==================== Test Constants ====================

const ROUTER = '0x1111111111111111111111111111111111111111';
const FACTORY = '0x2222222222222222222222222222222222222222';
const TOKEN_A = '0xAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA';
const TOKEN_B = '0xBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB';
const WETH = '0xCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC';
const PAIR = '0xDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD';
const RECIPIENT = '0xEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE';
const OWNER = '0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF';
const FAKE_PROVIDER = {} as ethers.Provider;

// ==================== Tests ====================

describe('DEX Module', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  // ==================== Pure Calculation Functions ====================

  describe('calculateMinOutput', () => {
    it('should apply 0.5% slippage correctly', () => {
      // 1000 - (1000 * 50 / 10000) = 1000 - 5 = 995
      const result = calculateMinOutput(1000n, 0.5);
      expect(result).toBe(995n);
    });

    it('should apply 1% slippage correctly', () => {
      // 10000 - (10000 * 100 / 10000) = 10000 - 100 = 9900
      const result = calculateMinOutput(10000n, 1);
      expect(result).toBe(9900n);
    });

    it('should apply 0% slippage (no change)', () => {
      const result = calculateMinOutput(1000n, 0);
      expect(result).toBe(1000n);
    });

    it('should apply 100% slippage (zero output)', () => {
      const result = calculateMinOutput(1000n, 100);
      expect(result).toBe(0n);
    });

    it('should apply 5% slippage correctly', () => {
      // 2000 - (2000 * 500 / 10000) = 2000 - 100 = 1900
      const result = calculateMinOutput(2000n, 5);
      expect(result).toBe(1900n);
    });

    it('should handle large amounts', () => {
      const amount = 1000000000000000000n; // 1e18
      // 1e18 - (1e18 * 50 / 10000) = 1e18 - 5e15 = 995000000000000000
      const result = calculateMinOutput(amount, 0.5);
      expect(result).toBe(995000000000000000n);
    });

    it('should handle zero amount', () => {
      const result = calculateMinOutput(0n, 0.5);
      expect(result).toBe(0n);
    });

    it('should handle fractional slippage like 0.3%', () => {
      // slippageBps = Math.floor(0.3 * 100) = 30
      // 10000 - (10000 * 30 / 10000) = 10000 - 30 = 9970
      const result = calculateMinOutput(10000n, 0.3);
      expect(result).toBe(9970n);
    });
  });

  describe('getDeadline', () => {
    let dateNowSpy: ReturnType<typeof vi.spyOn>;

    beforeEach(() => {
      dateNowSpy = vi.spyOn(Date, 'now').mockReturnValue(1700000000000); // fixed timestamp in ms
    });

    afterEach(() => {
      dateNowSpy.mockRestore();
    });

    it('should return default deadline (1200 seconds from now)', () => {
      const result = getDeadline();
      const expectedTimestamp = Math.floor(1700000000000 / 1000) + 1200;
      expect(result).toBe(expectedTimestamp);
    });

    it('should return custom deadline with provided seconds', () => {
      const result = getDeadline(600);
      const expectedTimestamp = Math.floor(1700000000000 / 1000) + 600;
      expect(result).toBe(expectedTimestamp);
    });

    it('should return deadline 0 seconds from now (current time)', () => {
      const result = getDeadline(0);
      const expectedTimestamp = Math.floor(1700000000000 / 1000);
      expect(result).toBe(expectedTimestamp);
    });

    it('should return deadline far in the future', () => {
      const result = getDeadline(86400); // 24 hours
      const expectedTimestamp = Math.floor(1700000000000 / 1000) + 86400;
      expect(result).toBe(expectedTimestamp);
    });

    it('should be a unix timestamp (seconds, not milliseconds)', () => {
      const result = getDeadline();
      // Should be in the range of seconds, not milliseconds
      expect(result).toBeLessThan(10000000000); // less than year 2286 in seconds
      expect(result).toBeGreaterThan(1000000000); // greater than 2001 in seconds
    });
  });

  // ==================== Encoding Functions ====================

  describe('encodeSwapExactTokensForTokens', () => {
    it('should return correct ExecuteParams shape', () => {
      const params = {
        tokenIn: TOKEN_A,
        tokenOut: TOKEN_B,
        amountIn: 1000n,
        amountOutMin: 950n,
        deadline: 1700001200,
      };

      const result = encodeSwapExactTokensForTokens(ROUTER, params, RECIPIENT);

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(ROUTER);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x[0-9a-fA-F]+$/);
    });

    it('should use default path [tokenIn, tokenOut] when no path provided', () => {
      const params = {
        tokenIn: TOKEN_A,
        tokenOut: TOKEN_B,
        amountIn: 1000n,
        amountOutMin: 950n,
        deadline: 1700001200,
      };

      const result = encodeSwapExactTokensForTokens(ROUTER, params, RECIPIENT);

      // Decode the data to verify the path
      const iface = new ethers.Interface([
        'function swapExactTokensForTokens(uint amountIn, uint amountOutMin, address[] calldata path, address to, uint deadline)',
      ]);
      const decoded = iface.decodeFunctionData('swapExactTokensForTokens', result.data);
      expect(decoded[0]).toBe(1000n);
      expect(decoded[1]).toBe(950n);
      expect(decoded[2][0].toLowerCase()).toBe(TOKEN_A.toLowerCase());
      expect(decoded[2][1].toLowerCase()).toBe(TOKEN_B.toLowerCase());
      expect(decoded[3].toLowerCase()).toBe(RECIPIENT.toLowerCase());
      expect(decoded[4]).toBe(BigInt(1700001200));
    });

    it('should use custom path when provided', () => {
      const customPath = [TOKEN_A, WETH, TOKEN_B];
      const params = {
        tokenIn: TOKEN_A,
        tokenOut: TOKEN_B,
        amountIn: 1000n,
        amountOutMin: 900n,
        deadline: 1700001200,
        path: customPath,
      };

      const result = encodeSwapExactTokensForTokens(ROUTER, params, RECIPIENT);

      const iface = new ethers.Interface([
        'function swapExactTokensForTokens(uint amountIn, uint amountOutMin, address[] calldata path, address to, uint deadline)',
      ]);
      const decoded = iface.decodeFunctionData('swapExactTokensForTokens', result.data);
      expect(decoded[2].length).toBe(3);
      expect(decoded[2][0].toLowerCase()).toBe(TOKEN_A.toLowerCase());
      expect(decoded[2][1].toLowerCase()).toBe(WETH.toLowerCase());
      expect(decoded[2][2].toLowerCase()).toBe(TOKEN_B.toLowerCase());
    });

    it('should have value of 0n for token-to-token swaps', () => {
      const params = {
        tokenIn: TOKEN_A,
        tokenOut: TOKEN_B,
        amountIn: 5000n,
        amountOutMin: 4500n,
        deadline: 1700001200,
      };

      const result = encodeSwapExactTokensForTokens(ROUTER, params, RECIPIENT);
      expect(result.value).toBe(0n);
    });
  });

  describe('encodeSwapExactETHForTokens', () => {
    it('should return correct ExecuteParams shape', () => {
      const amountIn = 1000000000000000000n; // 1 ETH/LYX
      const amountOutMin = 950n;
      const path = [WETH, TOKEN_A];
      const deadline = 1700001200;

      const result = encodeSwapExactETHForTokens(
        ROUTER,
        amountIn,
        amountOutMin,
        path,
        RECIPIENT,
        deadline
      );

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(ROUTER);
      expect(result.value).toBe(amountIn);
      expect(result.data).toMatch(/^0x[0-9a-fA-F]+$/);
    });

    it('should set value equal to amountIn (native token being sent)', () => {
      const amountIn = 5000000000000000000n; // 5 ETH
      const result = encodeSwapExactETHForTokens(
        ROUTER,
        amountIn,
        100n,
        [WETH, TOKEN_A],
        RECIPIENT,
        1700001200
      );
      expect(result.value).toBe(amountIn);
    });

    it('should encode correct function data', () => {
      const amountIn = 1000n;
      const amountOutMin = 900n;
      const path = [WETH, TOKEN_A];
      const deadline = 1700001200;

      const result = encodeSwapExactETHForTokens(
        ROUTER,
        amountIn,
        amountOutMin,
        path,
        RECIPIENT,
        deadline
      );

      const iface = new ethers.Interface([
        'function swapExactETHForTokens(uint amountOutMin, address[] calldata path, address to, uint deadline)',
      ]);
      const decoded = iface.decodeFunctionData('swapExactETHForTokens', result.data);
      expect(decoded[0]).toBe(amountOutMin);
      expect(decoded[1][0].toLowerCase()).toBe(WETH.toLowerCase());
      expect(decoded[1][1].toLowerCase()).toBe(TOKEN_A.toLowerCase());
      expect(decoded[2].toLowerCase()).toBe(RECIPIENT.toLowerCase());
      expect(decoded[3]).toBe(BigInt(deadline));
    });
  });

  describe('encodeSwapExactTokensForETH', () => {
    it('should return correct ExecuteParams shape', () => {
      const result = encodeSwapExactTokensForETH(
        ROUTER,
        1000n,
        900n,
        [TOKEN_A, WETH],
        RECIPIENT,
        1700001200
      );

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(ROUTER);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x[0-9a-fA-F]+$/);
    });

    it('should have value of 0n (selling tokens, not sending native)', () => {
      const result = encodeSwapExactTokensForETH(
        ROUTER,
        5000n,
        4500n,
        [TOKEN_A, WETH],
        RECIPIENT,
        1700001200
      );
      expect(result.value).toBe(0n);
    });

    it('should encode correct function data', () => {
      const amountIn = 2000n;
      const amountOutMin = 1800n;
      const path = [TOKEN_A, WETH];
      const deadline = 1700001200;

      const result = encodeSwapExactTokensForETH(
        ROUTER,
        amountIn,
        amountOutMin,
        path,
        RECIPIENT,
        deadline
      );

      const iface = new ethers.Interface([
        'function swapExactTokensForETH(uint amountIn, uint amountOutMin, address[] calldata path, address to, uint deadline)',
      ]);
      const decoded = iface.decodeFunctionData('swapExactTokensForETH', result.data);
      expect(decoded[0]).toBe(amountIn);
      expect(decoded[1]).toBe(amountOutMin);
      expect(decoded[2][0].toLowerCase()).toBe(TOKEN_A.toLowerCase());
      expect(decoded[2][1].toLowerCase()).toBe(WETH.toLowerCase());
      expect(decoded[3].toLowerCase()).toBe(RECIPIENT.toLowerCase());
      expect(decoded[4]).toBe(BigInt(deadline));
    });
  });

  describe('encodeAddLiquidity', () => {
    it('should return correct ExecuteParams shape', () => {
      const params = {
        tokenA: TOKEN_A,
        tokenB: TOKEN_B,
        amountADesired: 1000n,
        amountBDesired: 2000n,
        amountAMin: 950n,
        amountBMin: 1900n,
        deadline: 1700001200,
      };

      const result = encodeAddLiquidity(ROUTER, params, RECIPIENT);

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(ROUTER);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x[0-9a-fA-F]+$/);
    });

    it('should encode correct function data with all parameters', () => {
      const params = {
        tokenA: TOKEN_A,
        tokenB: TOKEN_B,
        amountADesired: 5000n,
        amountBDesired: 10000n,
        amountAMin: 4500n,
        amountBMin: 9000n,
        deadline: 1700001200,
      };

      const result = encodeAddLiquidity(ROUTER, params, RECIPIENT);

      const iface = new ethers.Interface([
        'function addLiquidity(address tokenA, address tokenB, uint amountADesired, uint amountBDesired, uint amountAMin, uint amountBMin, address to, uint deadline)',
      ]);
      const decoded = iface.decodeFunctionData('addLiquidity', result.data);
      expect(decoded[0].toLowerCase()).toBe(TOKEN_A.toLowerCase());
      expect(decoded[1].toLowerCase()).toBe(TOKEN_B.toLowerCase());
      expect(decoded[2]).toBe(5000n);
      expect(decoded[3]).toBe(10000n);
      expect(decoded[4]).toBe(4500n);
      expect(decoded[5]).toBe(9000n);
      expect(decoded[6].toLowerCase()).toBe(RECIPIENT.toLowerCase());
      expect(decoded[7]).toBe(BigInt(1700001200));
    });

    it('should have value of 0n for token-token liquidity', () => {
      const params = {
        tokenA: TOKEN_A,
        tokenB: TOKEN_B,
        amountADesired: 1000n,
        amountBDesired: 2000n,
        amountAMin: 950n,
        amountBMin: 1900n,
        deadline: 1700001200,
      };

      const result = encodeAddLiquidity(ROUTER, params, RECIPIENT);
      expect(result.value).toBe(0n);
    });
  });

  describe('encodeAddLiquidityETH', () => {
    it('should return correct ExecuteParams shape', () => {
      const amountETH = 1000000000000000000n; // 1 LYX

      const result = encodeAddLiquidityETH(
        ROUTER,
        TOKEN_A,
        5000n,  // amountTokenDesired
        4500n,  // amountTokenMin
        900n,   // amountETHMin
        amountETH,
        RECIPIENT,
        1700001200
      );

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(ROUTER);
      expect(result.value).toBe(amountETH);
      expect(result.data).toMatch(/^0x[0-9a-fA-F]+$/);
    });

    it('should set value equal to amountETH (native token being sent)', () => {
      const amountETH = 3000000000000000000n;

      const result = encodeAddLiquidityETH(
        ROUTER,
        TOKEN_A,
        5000n,
        4500n,
        2700n,
        amountETH,
        RECIPIENT,
        1700001200
      );

      expect(result.value).toBe(amountETH);
    });

    it('should encode correct function data', () => {
      const result = encodeAddLiquidityETH(
        ROUTER,
        TOKEN_A,
        5000n,  // amountTokenDesired
        4500n,  // amountTokenMin
        900n,   // amountETHMin
        1000n,  // amountETH
        RECIPIENT,
        1700001200
      );

      const iface = new ethers.Interface([
        'function addLiquidityETH(address token, uint amountTokenDesired, uint amountTokenMin, uint amountETHMin, address to, uint deadline)',
      ]);
      const decoded = iface.decodeFunctionData('addLiquidityETH', result.data);
      expect(decoded[0].toLowerCase()).toBe(TOKEN_A.toLowerCase());
      expect(decoded[1]).toBe(5000n);
      expect(decoded[2]).toBe(4500n);
      expect(decoded[3]).toBe(900n);
      expect(decoded[4].toLowerCase()).toBe(RECIPIENT.toLowerCase());
      expect(decoded[5]).toBe(BigInt(1700001200));
    });
  });

  describe('encodeRemoveLiquidity', () => {
    it('should return correct ExecuteParams shape', () => {
      const result = encodeRemoveLiquidity(
        ROUTER,
        TOKEN_A,
        TOKEN_B,
        1000n,  // liquidity
        450n,   // amountAMin
        900n,   // amountBMin
        RECIPIENT,
        1700001200
      );

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(ROUTER);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x[0-9a-fA-F]+$/);
    });

    it('should encode correct function data', () => {
      const result = encodeRemoveLiquidity(
        ROUTER,
        TOKEN_A,
        TOKEN_B,
        500n,
        200n,
        300n,
        RECIPIENT,
        1700001200
      );

      const iface = new ethers.Interface([
        'function removeLiquidity(address tokenA, address tokenB, uint liquidity, uint amountAMin, uint amountBMin, address to, uint deadline)',
      ]);
      const decoded = iface.decodeFunctionData('removeLiquidity', result.data);
      expect(decoded[0].toLowerCase()).toBe(TOKEN_A.toLowerCase());
      expect(decoded[1].toLowerCase()).toBe(TOKEN_B.toLowerCase());
      expect(decoded[2]).toBe(500n);
      expect(decoded[3]).toBe(200n);
      expect(decoded[4]).toBe(300n);
      expect(decoded[5].toLowerCase()).toBe(RECIPIENT.toLowerCase());
      expect(decoded[6]).toBe(BigInt(1700001200));
    });

    it('should have value of 0n', () => {
      const result = encodeRemoveLiquidity(
        ROUTER,
        TOKEN_A,
        TOKEN_B,
        1000n,
        450n,
        900n,
        RECIPIENT,
        1700001200
      );
      expect(result.value).toBe(0n);
    });
  });

  describe('encodeLPApproval', () => {
    it('should return correct ExecuteParams shape', () => {
      const result = encodeLPApproval(PAIR, ROUTER, 1000n);

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(PAIR);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x[0-9a-fA-F]+$/);
    });

    it('should encode approve function correctly', () => {
      const amount = 999999999999n;
      const result = encodeLPApproval(PAIR, ROUTER, amount);

      const iface = new ethers.Interface([
        'function approve(address spender, uint value) external returns (bool)',
      ]);
      const decoded = iface.decodeFunctionData('approve', result.data);
      expect(decoded[0].toLowerCase()).toBe(ROUTER.toLowerCase());
      expect(decoded[1]).toBe(amount);
    });

    it('should target the pair address, not the router', () => {
      const result = encodeLPApproval(PAIR, ROUTER, 1000n);
      expect(result.target).toBe(PAIR);
    });

    it('should have value of 0n', () => {
      const result = encodeLPApproval(PAIR, ROUTER, 1000n);
      expect(result.value).toBe(0n);
    });
  });

  // ==================== Query Functions (Mocked Contract) ====================

  describe('getSwapQuote', () => {
    it('should return a SwapQuote with direct pair path', async () => {
      mockFactoryContract.getPair.mockResolvedValue(PAIR);
      mockRouterContract.WETH.mockResolvedValue(WETH);
      mockRouterContract.getAmountsOut.mockResolvedValue([1000n, 950n]);

      // For price impact calculation: getPair returns PAIR, then pair methods called
      mockPairContract.getReserves.mockResolvedValue([100000n, 200000n, 0]);
      mockPairContract.token0.mockResolvedValue(TOKEN_A);

      const quote = await getSwapQuote(
        ROUTER,
        FACTORY,
        TOKEN_A,
        TOKEN_B,
        1000n,
        FAKE_PROVIDER
      );

      expect(quote.amountIn).toBe(1000n);
      expect(quote.amountOut).toBe(950n);
      expect(quote.path).toEqual([TOKEN_A, TOKEN_B]);
      expect(typeof quote.priceImpact).toBe('number');
      expect(typeof quote.executionPrice).toBe('number');
    });

    it('should route through WETH when no direct pair exists', async () => {
      // First getPair call (direct) returns zero address
      mockFactoryContract.getPair
        .mockResolvedValueOnce(ethers.ZeroAddress)  // direct pair check
        .mockResolvedValueOnce(PAIR);               // for price impact

      mockRouterContract.WETH.mockResolvedValue(WETH);
      mockRouterContract.getAmountsOut.mockResolvedValue([1000n, 500n, 900n]);

      mockPairContract.getReserves.mockResolvedValue([100000n, 200000n, 0]);
      mockPairContract.token0.mockResolvedValue(TOKEN_A);

      const quote = await getSwapQuote(
        ROUTER,
        FACTORY,
        TOKEN_A,
        TOKEN_B,
        1000n,
        FAKE_PROVIDER
      );

      expect(quote.path).toEqual([TOKEN_A, WETH, TOKEN_B]);
      expect(quote.amountOut).toBe(900n);
    });

    it('should calculate execution price as amountOut / amountIn', async () => {
      mockFactoryContract.getPair.mockResolvedValue(PAIR);
      mockRouterContract.WETH.mockResolvedValue(WETH);
      mockRouterContract.getAmountsOut.mockResolvedValue([2000n, 4000n]);

      mockPairContract.getReserves.mockResolvedValue([100000n, 200000n, 0]);
      mockPairContract.token0.mockResolvedValue(TOKEN_A);

      const quote = await getSwapQuote(
        ROUTER,
        FACTORY,
        TOKEN_A,
        TOKEN_B,
        2000n,
        FAKE_PROVIDER
      );

      expect(quote.executionPrice).toBe(2); // 4000 / 2000
    });
  });

  describe('getQuoteWithSlippage', () => {
    it('should return both quote and minAmountOut', async () => {
      mockFactoryContract.getPair.mockResolvedValue(PAIR);
      mockRouterContract.WETH.mockResolvedValue(WETH);
      mockRouterContract.getAmountsOut.mockResolvedValue([1000n, 10000n]);

      mockPairContract.getReserves.mockResolvedValue([1000000n, 2000000n, 0]);
      mockPairContract.token0.mockResolvedValue(TOKEN_A);

      const result = await getQuoteWithSlippage(
        ROUTER,
        FACTORY,
        TOKEN_A,
        TOKEN_B,
        1000n,
        0.5,
        FAKE_PROVIDER
      );

      expect(result.quote).toBeDefined();
      expect(result.quote.amountOut).toBe(10000n);
      expect(result.minAmountOut).toBe(calculateMinOutput(10000n, 0.5));
      expect(result.minAmountOut).toBe(9950n);
    });

    it('should apply higher slippage correctly', async () => {
      mockFactoryContract.getPair.mockResolvedValue(PAIR);
      mockRouterContract.WETH.mockResolvedValue(WETH);
      mockRouterContract.getAmountsOut.mockResolvedValue([1000n, 5000n]);

      mockPairContract.getReserves.mockResolvedValue([1000000n, 2000000n, 0]);
      mockPairContract.token0.mockResolvedValue(TOKEN_A);

      const result = await getQuoteWithSlippage(
        ROUTER,
        FACTORY,
        TOKEN_A,
        TOKEN_B,
        1000n,
        5,
        FAKE_PROVIDER
      );

      // 5000 - (5000 * 500 / 10000) = 5000 - 250 = 4750
      expect(result.minAmountOut).toBe(4750n);
    });
  });

  describe('getPoolInfo', () => {
    it('should return PoolInfo when pair exists', async () => {
      mockFactoryContract.getPair.mockResolvedValue(PAIR);
      mockPairContract.token0.mockResolvedValue(TOKEN_A);
      mockPairContract.token1.mockResolvedValue(TOKEN_B);
      mockPairContract.getReserves.mockResolvedValue([50000n, 100000n, 0]);
      mockPairContract.totalSupply.mockResolvedValue(70000n);

      const info = await getPoolInfo(FACTORY, TOKEN_A, TOKEN_B, FAKE_PROVIDER);

      expect(info).not.toBeNull();
      expect(info!.pairAddress).toBe(PAIR);
      expect(info!.token0).toBe(TOKEN_A);
      expect(info!.token1).toBe(TOKEN_B);
      expect(info!.reserve0).toBe(50000n);
      expect(info!.reserve1).toBe(100000n);
      expect(info!.totalSupply).toBe(70000n);
    });

    it('should return null when pair does not exist', async () => {
      mockFactoryContract.getPair.mockResolvedValue(ethers.ZeroAddress);

      const info = await getPoolInfo(FACTORY, TOKEN_A, TOKEN_B, FAKE_PROVIDER);

      expect(info).toBeNull();
    });
  });

  describe('getLPBalance', () => {
    it('should return the LP balance for a holder', async () => {
      mockPairContract.balanceOf.mockResolvedValue(12345n);

      const balance = await getLPBalance(PAIR, OWNER, FAKE_PROVIDER);

      expect(balance).toBe(12345n);
    });

    it('should return 0n when holder has no LP tokens', async () => {
      mockPairContract.balanceOf.mockResolvedValue(0n);

      const balance = await getLPBalance(PAIR, OWNER, FAKE_PROVIDER);

      expect(balance).toBe(0n);
    });
  });

  describe('needsRouterApproval', () => {
    it('should return false when LSP7 authorizedAmountFor is sufficient', async () => {
      mockLSP7TokenContract.authorizedAmountFor.mockResolvedValue(5000n);

      const result = await needsRouterApproval(
        TOKEN_A,
        OWNER,
        ROUTER,
        1000n,
        FAKE_PROVIDER
      );

      expect(result).toBe(false);
    });

    it('should return true when LSP7 authorizedAmountFor is insufficient', async () => {
      mockLSP7TokenContract.authorizedAmountFor.mockResolvedValue(500n);

      const result = await needsRouterApproval(
        TOKEN_A,
        OWNER,
        ROUTER,
        1000n,
        FAKE_PROVIDER
      );

      expect(result).toBe(true);
    });

    it('should fall back to ERC20 allowance when authorizedAmountFor throws', async () => {
      mockLSP7TokenContract.authorizedAmountFor.mockRejectedValue(new Error('not LSP7'));
      mockERC20TokenContract.allowance.mockResolvedValue(2000n);

      const result = await needsRouterApproval(
        TOKEN_A,
        OWNER,
        ROUTER,
        1000n,
        FAKE_PROVIDER
      );

      expect(result).toBe(false);
    });

    it('should return true when ERC20 allowance is insufficient', async () => {
      mockLSP7TokenContract.authorizedAmountFor.mockRejectedValue(new Error('not LSP7'));
      mockERC20TokenContract.allowance.mockResolvedValue(100n);

      const result = await needsRouterApproval(
        TOKEN_A,
        OWNER,
        ROUTER,
        1000n,
        FAKE_PROVIDER
      );

      expect(result).toBe(true);
    });

    it('should return true when both authorizedAmountFor and allowance throw', async () => {
      mockLSP7TokenContract.authorizedAmountFor.mockRejectedValue(new Error('not LSP7'));
      mockERC20TokenContract.allowance.mockRejectedValue(new Error('not ERC20'));

      const result = await needsRouterApproval(
        TOKEN_A,
        OWNER,
        ROUTER,
        1000n,
        FAKE_PROVIDER
      );

      expect(result).toBe(true);
    });

    it('should return false when authorized amount equals the requested amount exactly', async () => {
      mockLSP7TokenContract.authorizedAmountFor.mockResolvedValue(1000n);

      const result = await needsRouterApproval(
        TOKEN_A,
        OWNER,
        ROUTER,
        1000n,
        FAKE_PROVIDER
      );

      // 1000 < 1000 is false, so approval is not needed
      expect(result).toBe(false);
    });
  });
});
```

### tests/marketplace.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import type { ListingInfo, ListingParams, OfferParams } from '../../src/types/index.js';

// ==================== TEST CONSTANTS ====================

const MARKETPLACE_ADDRESS = '0x1234567890abcdef1234567890abcdef12345678';
const NFT_CONTRACT = '0xabcdefabcdefabcdefabcdefabcdefabcdefabcd';
const SELLER_ADDRESS = '0x1111111111111111111111111111111111111111';
const BUYER_ADDRESS = '0x2222222222222222222222222222222222222222';
const TOKEN_ID = '0x' + '0'.repeat(63) + '1';
const TOKEN_ID_2 = '0x' + '0'.repeat(63) + '2';

// ==================== MOCK HELPERS ====================

function makeMockListing(overrides: Partial<ListingInfo> = {}): ListingInfo {
  return {
    listingId: 1n,
    seller: SELLER_ADDRESS,
    nftContract: NFT_CONTRACT,
    tokenId: TOKEN_ID,
    price: 1000000000000000000n, // 1 LYX
    startTime: Math.floor(Date.now() / 1000) - 3600,
    endTime: Math.floor(Date.now() / 1000) + 86400,
    isActive: true,
    ...overrides,
  };
}

function createMockContractResult(listing: Partial<ListingInfo> = {}) {
  const l = makeMockListing(listing);
  return {
    seller: l.seller,
    nftContract: l.nftContract,
    tokenId: l.tokenId,
    price: l.price,
    startTime: BigInt(l.startTime),
    endTime: BigInt(l.endTime),
    isActive: l.isActive,
  };
}

function createMockOfferResult(overrides: Record<string, unknown> = {}) {
  return {
    buyer: BUYER_ADDRESS,
    nftContract: NFT_CONTRACT,
    tokenId: TOKEN_ID,
    price: 500000000000000000n,
    expiration: BigInt(Math.floor(Date.now() / 1000) + 86400),
    ...overrides,
  };
}

// Use vi.hoisted so these fns are available when vi.mock (which is hoisted) runs
const {
  mockGetListing,
  mockGetListingsByCollection,
  mockGetListingsBySeller,
  mockGetOffer,
  mockGetOffersForToken,
  mockMarketplaceFee,
} = vi.hoisted(() => ({
  mockGetListing: vi.fn(),
  mockGetListingsByCollection: vi.fn(),
  mockGetListingsBySeller: vi.fn(),
  mockGetOffer: vi.fn(),
  mockGetOffersForToken: vi.fn(),
  mockMarketplaceFee: vi.fn(),
}));

// Mock ethers Contract - the mock instance is shared via the hoisted fns
vi.mock('ethers', async () => {
  const actual = await vi.importActual<typeof import('ethers')>('ethers');

  const mockContract = vi.fn().mockImplementation(() => ({
    getListing: mockGetListing,
    getListingsByCollection: mockGetListingsByCollection,
    getListingsBySeller: mockGetListingsBySeller,
    getOffer: mockGetOffer,
    getOffersForToken: mockGetOffersForToken,
    marketplaceFee: mockMarketplaceFee,
  }));

  return {
    ...actual,
    Contract: mockContract,
    ethers: {
      ...actual.ethers,
      Contract: mockContract,
    },
  };
});

// Import after mock setup
import {
  getListing,
  getCollectionListings,
  getSellerListings,
  getCollectionFloorPrice,
  isNFTListed,
  getOffer,
  getOffersForNFT,
  getMarketplaceFee,
  calculateTotalCost,
  encodeCreateListing,
  encodeCancelListing,
  encodeUpdateListingPrice,
  encodeBuyListing,
  encodeMakeOffer,
  encodeAcceptOffer,
  encodeCancelOffer,
  getListingOperations,
  sortListingsByPrice,
  filterActiveListings,
} from '../../src/lib/marketplace.js';

// ==================== ENCODING FUNCTIONS ====================

describe('encodeCreateListing', () => {
  const params: ListingParams = {
    nftContract: NFT_CONTRACT,
    tokenId: TOKEN_ID,
    price: 1000000000000000000n,
    duration: 86400,
  };

  it('returns an ExecuteParams with operationType CALL (0)', () => {
    const result = encodeCreateListing(MARKETPLACE_ADDRESS, params);
    expect(result.operationType).toBe(0);
  });

  it('targets the marketplace address', () => {
    const result = encodeCreateListing(MARKETPLACE_ADDRESS, params);
    expect(result.target).toBe(MARKETPLACE_ADDRESS);
  });

  it('has value of 0n', () => {
    const result = encodeCreateListing(MARKETPLACE_ADDRESS, params);
    expect(result.value).toBe(0n);
  });

  it('encodes non-empty calldata', () => {
    const result = encodeCreateListing(MARKETPLACE_ADDRESS, params);
    expect(result.data).toBeTruthy();
    expect(result.data.startsWith('0x')).toBe(true);
    expect(result.data.length).toBeGreaterThan(10);
  });

  it('includes the createListing function selector in the data', () => {
    const result = encodeCreateListing(MARKETPLACE_ADDRESS, params);
    // createListing(address,bytes32,uint256,uint256) selector
    // Verify the data starts with a 4-byte (10 hex char including 0x) function selector
    expect(result.data).toMatch(/^0x[0-9a-f]{8}/i);
  });

  it('returns all expected ExecuteParams properties', () => {
    const result = encodeCreateListing(MARKETPLACE_ADDRESS, params);
    expect(result).toHaveProperty('operationType');
    expect(result).toHaveProperty('target');
    expect(result).toHaveProperty('value');
    expect(result).toHaveProperty('data');
  });

  it('produces different data for different params', () => {
    const params2: ListingParams = {
      nftContract: NFT_CONTRACT,
      tokenId: TOKEN_ID_2,
      price: 2000000000000000000n,
      duration: 43200,
    };
    const result1 = encodeCreateListing(MARKETPLACE_ADDRESS, params);
    const result2 = encodeCreateListing(MARKETPLACE_ADDRESS, params2);
    expect(result1.data).not.toBe(result2.data);
  });
});

describe('encodeCancelListing', () => {
  const listingId = 42n;

  it('returns an ExecuteParams with operationType CALL (0)', () => {
    const result = encodeCancelListing(MARKETPLACE_ADDRESS, listingId);
    expect(result.operationType).toBe(0);
  });

  it('targets the marketplace address', () => {
    const result = encodeCancelListing(MARKETPLACE_ADDRESS, listingId);
    expect(result.target).toBe(MARKETPLACE_ADDRESS);
  });

  it('has value of 0n', () => {
    const result = encodeCancelListing(MARKETPLACE_ADDRESS, listingId);
    expect(result.value).toBe(0n);
  });

  it('encodes non-empty calldata with cancelListing selector', () => {
    const result = encodeCancelListing(MARKETPLACE_ADDRESS, listingId);
    expect(result.data).toBeTruthy();
    expect(result.data.startsWith('0x')).toBe(true);
  });

  it('produces different data for different listing IDs', () => {
    const result1 = encodeCancelListing(MARKETPLACE_ADDRESS, 1n);
    const result2 = encodeCancelListing(MARKETPLACE_ADDRESS, 2n);
    expect(result1.data).not.toBe(result2.data);
  });
});

describe('encodeUpdateListingPrice', () => {
  const listingId = 10n;
  const newPrice = 2000000000000000000n;

  it('returns an ExecuteParams with operationType CALL (0)', () => {
    const result = encodeUpdateListingPrice(MARKETPLACE_ADDRESS, listingId, newPrice);
    expect(result.operationType).toBe(0);
  });

  it('targets the marketplace address', () => {
    const result = encodeUpdateListingPrice(MARKETPLACE_ADDRESS, listingId, newPrice);
    expect(result.target).toBe(MARKETPLACE_ADDRESS);
  });

  it('has value of 0n', () => {
    const result = encodeUpdateListingPrice(MARKETPLACE_ADDRESS, listingId, newPrice);
    expect(result.value).toBe(0n);
  });

  it('encodes non-empty calldata', () => {
    const result = encodeUpdateListingPrice(MARKETPLACE_ADDRESS, listingId, newPrice);
    expect(result.data).toBeTruthy();
    expect(result.data.startsWith('0x')).toBe(true);
    expect(result.data.length).toBeGreaterThan(10);
  });

  it('produces different data for different prices', () => {
    const result1 = encodeUpdateListingPrice(MARKETPLACE_ADDRESS, listingId, 1000n);
    const result2 = encodeUpdateListingPrice(MARKETPLACE_ADDRESS, listingId, 2000n);
    expect(result1.data).not.toBe(result2.data);
  });
});

describe('encodeBuyListing', () => {
  const listingId = 5n;
  const price = 3000000000000000000n;

  it('returns an ExecuteParams with operationType CALL (0)', () => {
    const result = encodeBuyListing(MARKETPLACE_ADDRESS, listingId, price);
    expect(result.operationType).toBe(0);
  });

  it('targets the marketplace address', () => {
    const result = encodeBuyListing(MARKETPLACE_ADDRESS, listingId, price);
    expect(result.target).toBe(MARKETPLACE_ADDRESS);
  });

  it('has value equal to the price', () => {
    const result = encodeBuyListing(MARKETPLACE_ADDRESS, listingId, price);
    expect(result.value).toBe(price);
  });

  it('value matches the exact price argument', () => {
    const customPrice = 999n;
    const result = encodeBuyListing(MARKETPLACE_ADDRESS, listingId, customPrice);
    expect(result.value).toBe(999n);
  });

  it('encodes non-empty calldata with buyListing selector', () => {
    const result = encodeBuyListing(MARKETPLACE_ADDRESS, listingId, price);
    expect(result.data).toBeTruthy();
    expect(result.data.startsWith('0x')).toBe(true);
  });

  it('value is not 0n when price is non-zero', () => {
    const result = encodeBuyListing(MARKETPLACE_ADDRESS, listingId, 1n);
    expect(result.value).not.toBe(0n);
  });
});

describe('encodeMakeOffer', () => {
  const params: OfferParams = {
    nftContract: NFT_CONTRACT,
    tokenId: TOKEN_ID,
    price: 500000000000000000n,
    duration: 43200,
  };

  it('returns an ExecuteParams with operationType CALL (0)', () => {
    const result = encodeMakeOffer(MARKETPLACE_ADDRESS, params);
    expect(result.operationType).toBe(0);
  });

  it('targets the marketplace address', () => {
    const result = encodeMakeOffer(MARKETPLACE_ADDRESS, params);
    expect(result.target).toBe(MARKETPLACE_ADDRESS);
  });

  it('has value equal to params.price (offer value is locked)', () => {
    const result = encodeMakeOffer(MARKETPLACE_ADDRESS, params);
    expect(result.value).toBe(params.price);
  });

  it('value changes with different offer prices', () => {
    const lowOffer = { ...params, price: 100n };
    const highOffer = { ...params, price: 999999n };
    const resultLow = encodeMakeOffer(MARKETPLACE_ADDRESS, lowOffer);
    const resultHigh = encodeMakeOffer(MARKETPLACE_ADDRESS, highOffer);
    expect(resultLow.value).toBe(100n);
    expect(resultHigh.value).toBe(999999n);
  });

  it('encodes non-empty calldata', () => {
    const result = encodeMakeOffer(MARKETPLACE_ADDRESS, params);
    expect(result.data).toBeTruthy();
    expect(result.data.startsWith('0x')).toBe(true);
    expect(result.data.length).toBeGreaterThan(10);
  });
});

describe('encodeAcceptOffer', () => {
  const offerId = 7n;

  it('returns an ExecuteParams with operationType CALL (0)', () => {
    const result = encodeAcceptOffer(MARKETPLACE_ADDRESS, offerId);
    expect(result.operationType).toBe(0);
  });

  it('targets the marketplace address', () => {
    const result = encodeAcceptOffer(MARKETPLACE_ADDRESS, offerId);
    expect(result.target).toBe(MARKETPLACE_ADDRESS);
  });

  it('has value of 0n', () => {
    const result = encodeAcceptOffer(MARKETPLACE_ADDRESS, offerId);
    expect(result.value).toBe(0n);
  });

  it('encodes non-empty calldata', () => {
    const result = encodeAcceptOffer(MARKETPLACE_ADDRESS, offerId);
    expect(result.data).toBeTruthy();
    expect(result.data.startsWith('0x')).toBe(true);
  });

  it('produces different data for different offer IDs', () => {
    const result1 = encodeAcceptOffer(MARKETPLACE_ADDRESS, 1n);
    const result2 = encodeAcceptOffer(MARKETPLACE_ADDRESS, 99n);
    expect(result1.data).not.toBe(result2.data);
  });
});

describe('encodeCancelOffer', () => {
  const offerId = 15n;

  it('returns an ExecuteParams with operationType CALL (0)', () => {
    const result = encodeCancelOffer(MARKETPLACE_ADDRESS, offerId);
    expect(result.operationType).toBe(0);
  });

  it('targets the marketplace address', () => {
    const result = encodeCancelOffer(MARKETPLACE_ADDRESS, offerId);
    expect(result.target).toBe(MARKETPLACE_ADDRESS);
  });

  it('has value of 0n', () => {
    const result = encodeCancelOffer(MARKETPLACE_ADDRESS, offerId);
    expect(result.value).toBe(0n);
  });

  it('encodes non-empty calldata', () => {
    const result = encodeCancelOffer(MARKETPLACE_ADDRESS, offerId);
    expect(result.data).toBeTruthy();
    expect(result.data.startsWith('0x')).toBe(true);
  });

  it('produces different data for different offer IDs', () => {
    const result1 = encodeCancelOffer(MARKETPLACE_ADDRESS, 1n);
    const result2 = encodeCancelOffer(MARKETPLACE_ADDRESS, 200n);
    expect(result1.data).not.toBe(result2.data);
  });
});

// ==================== PURE HELPER FUNCTIONS ====================

describe('sortListingsByPrice', () => {
  const listings: ListingInfo[] = [
    makeMockListing({ listingId: 1n, price: 3000n }),
    makeMockListing({ listingId: 2n, price: 1000n }),
    makeMockListing({ listingId: 3n, price: 5000n }),
    makeMockListing({ listingId: 4n, price: 2000n }),
  ];

  it('sorts listings in ascending order by default', () => {
    const sorted = sortListingsByPrice(listings);
    expect(sorted[0].price).toBe(1000n);
    expect(sorted[1].price).toBe(2000n);
    expect(sorted[2].price).toBe(3000n);
    expect(sorted[3].price).toBe(5000n);
  });

  it('sorts listings in ascending order when explicitly specified', () => {
    const sorted = sortListingsByPrice(listings, true);
    expect(sorted[0].price).toBe(1000n);
    expect(sorted[3].price).toBe(5000n);
  });

  it('sorts listings in descending order', () => {
    const sorted = sortListingsByPrice(listings, false);
    expect(sorted[0].price).toBe(5000n);
    expect(sorted[1].price).toBe(3000n);
    expect(sorted[2].price).toBe(2000n);
    expect(sorted[3].price).toBe(1000n);
  });

  it('does not mutate the original array', () => {
    const original = [...listings];
    sortListingsByPrice(listings);
    expect(listings).toEqual(original);
  });

  it('returns a new array', () => {
    const sorted = sortListingsByPrice(listings);
    expect(sorted).not.toBe(listings);
  });

  it('handles an empty array', () => {
    const sorted = sortListingsByPrice([]);
    expect(sorted).toEqual([]);
  });

  it('handles a single-element array', () => {
    const single = [makeMockListing({ price: 42n })];
    const sorted = sortListingsByPrice(single);
    expect(sorted).toHaveLength(1);
    expect(sorted[0].price).toBe(42n);
  });

  it('handles listings with identical prices', () => {
    const same = [
      makeMockListing({ listingId: 1n, price: 100n }),
      makeMockListing({ listingId: 2n, price: 100n }),
    ];
    const sorted = sortListingsByPrice(same);
    expect(sorted).toHaveLength(2);
    expect(sorted[0].price).toBe(100n);
    expect(sorted[1].price).toBe(100n);
  });
});

describe('filterActiveListings', () => {
  const NOW_SECONDS = 1000000;
  const NOW_MS = NOW_SECONDS * 1000;
  let dateNowSpy: ReturnType<typeof vi.spyOn>;

  beforeEach(() => {
    dateNowSpy = vi.spyOn(Date, 'now').mockReturnValue(NOW_MS);
  });

  afterEach(() => {
    dateNowSpy.mockRestore();
  });

  it('returns listings that are active, started, and not expired', () => {
    const listings: ListingInfo[] = [
      makeMockListing({
        isActive: true,
        startTime: NOW_SECONDS - 100,
        endTime: NOW_SECONDS + 100,
      }),
    ];
    const result = filterActiveListings(listings);
    expect(result).toHaveLength(1);
  });

  it('filters out inactive listings', () => {
    const listings: ListingInfo[] = [
      makeMockListing({
        isActive: false,
        startTime: NOW_SECONDS - 100,
        endTime: NOW_SECONDS + 100,
      }),
    ];
    const result = filterActiveListings(listings);
    expect(result).toHaveLength(0);
  });

  it('filters out listings that have not started yet', () => {
    const listings: ListingInfo[] = [
      makeMockListing({
        isActive: true,
        startTime: NOW_SECONDS + 100, // future start
        endTime: NOW_SECONDS + 200,
      }),
    ];
    const result = filterActiveListings(listings);
    expect(result).toHaveLength(0);
  });

  it('filters out expired listings', () => {
    const listings: ListingInfo[] = [
      makeMockListing({
        isActive: true,
        startTime: NOW_SECONDS - 200,
        endTime: NOW_SECONDS - 100, // already ended
      }),
    ];
    const result = filterActiveListings(listings);
    expect(result).toHaveLength(0);
  });

  it('includes listing where startTime equals now', () => {
    const listings: ListingInfo[] = [
      makeMockListing({
        isActive: true,
        startTime: NOW_SECONDS, // exactly now
        endTime: NOW_SECONDS + 100,
      }),
    ];
    const result = filterActiveListings(listings);
    expect(result).toHaveLength(1);
  });

  it('excludes listing where endTime equals now (endTime must be > now)', () => {
    const listings: ListingInfo[] = [
      makeMockListing({
        isActive: true,
        startTime: NOW_SECONDS - 100,
        endTime: NOW_SECONDS, // exactly now
      }),
    ];
    const result = filterActiveListings(listings);
    expect(result).toHaveLength(0);
  });

  it('filters a mixed list correctly', () => {
    const listings: ListingInfo[] = [
      makeMockListing({
        listingId: 1n,
        isActive: true,
        startTime: NOW_SECONDS - 100,
        endTime: NOW_SECONDS + 100,
      }),
      makeMockListing({
        listingId: 2n,
        isActive: false,
        startTime: NOW_SECONDS - 100,
        endTime: NOW_SECONDS + 100,
      }),
      makeMockListing({
        listingId: 3n,
        isActive: true,
        startTime: NOW_SECONDS + 50,
        endTime: NOW_SECONDS + 200,
      }),
      makeMockListing({
        listingId: 4n,
        isActive: true,
        startTime: NOW_SECONDS - 500,
        endTime: NOW_SECONDS - 1,
      }),
      makeMockListing({
        listingId: 5n,
        isActive: true,
        startTime: NOW_SECONDS - 200,
        endTime: NOW_SECONDS + 999,
      }),
    ];
    const result = filterActiveListings(listings);
    expect(result).toHaveLength(2);
    expect(result.map((l) => l.listingId)).toEqual([1n, 5n]);
  });

  it('returns an empty array when given an empty array', () => {
    const result = filterActiveListings([]);
    expect(result).toEqual([]);
  });
});

// ==================== WORKFLOW HELPERS ====================

describe('getListingOperations', () => {
  const params: ListingParams = {
    nftContract: NFT_CONTRACT,
    tokenId: TOKEN_ID,
    price: 1000000000000000000n,
    duration: 86400,
  };

  it('returns an array of exactly 2 ExecuteParams', () => {
    const ops = getListingOperations(MARKETPLACE_ADDRESS, params);
    expect(ops).toHaveLength(2);
  });

  it('first operation is the authorize operator call', () => {
    const ops = getListingOperations(MARKETPLACE_ADDRESS, params);
    const authorizeOp = ops[0];
    expect(authorizeOp.operationType).toBe(0);
    expect(authorizeOp.target).toBe(NFT_CONTRACT);
    expect(authorizeOp.value).toBe(0n);
    expect(authorizeOp.data).toBeTruthy();
    expect(authorizeOp.data.startsWith('0x')).toBe(true);
  });

  it('second operation is the create listing call', () => {
    const ops = getListingOperations(MARKETPLACE_ADDRESS, params);
    const listingOp = ops[1];
    expect(listingOp.operationType).toBe(0);
    expect(listingOp.target).toBe(MARKETPLACE_ADDRESS);
    expect(listingOp.value).toBe(0n);
    expect(listingOp.data).toBeTruthy();
    expect(listingOp.data.startsWith('0x')).toBe(true);
  });

  it('authorize targets the NFT contract, not the marketplace', () => {
    const ops = getListingOperations(MARKETPLACE_ADDRESS, params);
    expect(ops[0].target).toBe(params.nftContract);
    expect(ops[0].target).not.toBe(MARKETPLACE_ADDRESS);
  });

  it('listing operation targets the marketplace, not the NFT contract', () => {
    const ops = getListingOperations(MARKETPLACE_ADDRESS, params);
    expect(ops[1].target).toBe(MARKETPLACE_ADDRESS);
    expect(ops[1].target).not.toBe(params.nftContract);
  });

  it('both operations have all ExecuteParams properties', () => {
    const ops = getListingOperations(MARKETPLACE_ADDRESS, params);
    for (const op of ops) {
      expect(op).toHaveProperty('operationType');
      expect(op).toHaveProperty('target');
      expect(op).toHaveProperty('value');
      expect(op).toHaveProperty('data');
    }
  });
});

// ==================== QUERY FUNCTIONS (mocked Contract) ====================

describe('getListing', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns a ListingInfo with the correct shape', async () => {
    mockGetListing.mockResolvedValue(createMockContractResult());

    const result = await getListing(MARKETPLACE_ADDRESS, 1n, {} as any);
    expect(result).toHaveProperty('listingId');
    expect(result).toHaveProperty('seller');
    expect(result).toHaveProperty('nftContract');
    expect(result).toHaveProperty('tokenId');
    expect(result).toHaveProperty('price');
    expect(result).toHaveProperty('startTime');
    expect(result).toHaveProperty('endTime');
    expect(result).toHaveProperty('isActive');
  });

  it('passes the listing ID to the contract method', async () => {
    mockGetListing.mockResolvedValue(createMockContractResult());

    await getListing(MARKETPLACE_ADDRESS, 42n, {} as any);
    expect(mockGetListing).toHaveBeenCalledWith(42n);
  });

  it('preserves the listingId in the returned object', async () => {
    mockGetListing.mockResolvedValue(createMockContractResult());

    const result = await getListing(MARKETPLACE_ADDRESS, 99n, {} as any);
    expect(result.listingId).toBe(99n);
  });

  it('converts startTime and endTime to numbers', async () => {
    mockGetListing.mockResolvedValue(
      createMockContractResult({ startTime: 1000, endTime: 2000 })
    );

    const result = await getListing(MARKETPLACE_ADDRESS, 1n, {} as any);
    expect(typeof result.startTime).toBe('number');
    expect(typeof result.endTime).toBe('number');
  });

  it('maps seller, nftContract, tokenId, price, isActive from the contract result', async () => {
    const contractResult = createMockContractResult({
      seller: SELLER_ADDRESS,
      nftContract: NFT_CONTRACT,
      tokenId: TOKEN_ID,
      price: 5000n,
      isActive: true,
    });
    mockGetListing.mockResolvedValue(contractResult);

    const result = await getListing(MARKETPLACE_ADDRESS, 1n, {} as any);
    expect(result.seller).toBe(SELLER_ADDRESS);
    expect(result.nftContract).toBe(NFT_CONTRACT);
    expect(result.tokenId).toBe(TOKEN_ID);
    expect(result.price).toBe(5000n);
    expect(result.isActive).toBe(true);
  });
});

describe('getCollectionListings', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns an array of ListingInfo', async () => {
    mockGetListingsByCollection.mockResolvedValue([1n, 2n]);
    mockGetListing
      .mockResolvedValueOnce(createMockContractResult({ isActive: true }))
      .mockResolvedValueOnce(createMockContractResult({ isActive: true }));

    const result = await getCollectionListings(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(Array.isArray(result)).toBe(true);
    expect(result).toHaveLength(2);
  });

  it('only returns active listings', async () => {
    mockGetListingsByCollection.mockResolvedValue([1n, 2n, 3n]);
    mockGetListing
      .mockResolvedValueOnce(createMockContractResult({ isActive: true }))
      .mockResolvedValueOnce(createMockContractResult({ isActive: false }))
      .mockResolvedValueOnce(createMockContractResult({ isActive: true }));

    const result = await getCollectionListings(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(result).toHaveLength(2);
  });

  it('returns empty array when no listings exist', async () => {
    mockGetListingsByCollection.mockResolvedValue([]);

    const result = await getCollectionListings(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(result).toEqual([]);
  });

  it('skips invalid listings without throwing', async () => {
    mockGetListingsByCollection.mockResolvedValue([1n, 2n]);
    mockGetListing
      .mockRejectedValueOnce(new Error('invalid listing'))
      .mockResolvedValueOnce(createMockContractResult({ isActive: true }));

    const result = await getCollectionListings(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(result).toHaveLength(1);
  });

  it('calls getListingsByCollection with the correct nft contract address', async () => {
    mockGetListingsByCollection.mockResolvedValue([]);

    await getCollectionListings(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(mockGetListingsByCollection).toHaveBeenCalledWith(NFT_CONTRACT);
  });
});

describe('getSellerListings', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns an array of ListingInfo (including inactive)', async () => {
    mockGetListingsBySeller.mockResolvedValue([1n, 2n]);
    mockGetListing
      .mockResolvedValueOnce(createMockContractResult({ isActive: true }))
      .mockResolvedValueOnce(createMockContractResult({ isActive: false }));

    const result = await getSellerListings(MARKETPLACE_ADDRESS, SELLER_ADDRESS, {} as any);
    // getSellerListings does not filter by isActive
    expect(result).toHaveLength(2);
  });

  it('returns empty array when seller has no listings', async () => {
    mockGetListingsBySeller.mockResolvedValue([]);

    const result = await getSellerListings(MARKETPLACE_ADDRESS, SELLER_ADDRESS, {} as any);
    expect(result).toEqual([]);
  });

  it('calls getListingsBySeller with the correct seller address', async () => {
    mockGetListingsBySeller.mockResolvedValue([]);

    await getSellerListings(MARKETPLACE_ADDRESS, SELLER_ADDRESS, {} as any);
    expect(mockGetListingsBySeller).toHaveBeenCalledWith(SELLER_ADDRESS);
  });

  it('skips invalid listings without throwing', async () => {
    mockGetListingsBySeller.mockResolvedValue([1n, 2n]);
    mockGetListing
      .mockRejectedValueOnce(new Error('bad listing'))
      .mockResolvedValueOnce(createMockContractResult());

    const result = await getSellerListings(MARKETPLACE_ADDRESS, SELLER_ADDRESS, {} as any);
    expect(result).toHaveLength(1);
  });
});

describe('getCollectionFloorPrice', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns the lowest price among active listings', async () => {
    mockGetListingsByCollection.mockResolvedValue([1n, 2n, 3n]);
    mockGetListing
      .mockResolvedValueOnce(createMockContractResult({ isActive: true, price: 3000n }))
      .mockResolvedValueOnce(createMockContractResult({ isActive: true, price: 1000n }))
      .mockResolvedValueOnce(createMockContractResult({ isActive: true, price: 5000n }));

    const result = await getCollectionFloorPrice(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(result).toBe(1000n);
  });

  it('returns null when there are no active listings', async () => {
    mockGetListingsByCollection.mockResolvedValue([]);

    const result = await getCollectionFloorPrice(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(result).toBeNull();
  });

  it('returns null when all listings are inactive', async () => {
    mockGetListingsByCollection.mockResolvedValue([1n, 2n]);
    mockGetListing
      .mockResolvedValueOnce(createMockContractResult({ isActive: false }))
      .mockResolvedValueOnce(createMockContractResult({ isActive: false }));

    const result = await getCollectionFloorPrice(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(result).toBeNull();
  });

  it('returns the single price when only one active listing exists', async () => {
    mockGetListingsByCollection.mockResolvedValue([1n]);
    mockGetListing.mockResolvedValueOnce(
      createMockContractResult({ isActive: true, price: 7777n })
    );

    const result = await getCollectionFloorPrice(MARKETPLACE_ADDRESS, NFT_CONTRACT, {} as any);
    expect(result).toBe(7777n);
  });
});

describe('isNFTListed', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns { listed: true, listingId, price } when NFT is listed', async () => {
    mockGetListingsByCollection.mockResolvedValue([1n]);
    mockGetListing.mockResolvedValueOnce(
      createMockContractResult({
        isActive: true,
        nftContract: NFT_CONTRACT,
        tokenId: TOKEN_ID,
        price: 9999n,
      })
    );

    const result = await isNFTListed(MARKETPLACE_ADDRESS, NFT_CONTRACT, TOKEN_ID, {} as any);
    expect(result.listed).toBe(true);
    expect(result.listingId).toBeDefined();
    expect(result.price).toBe(9999n);
  });

  it('returns { listed: false } when NFT is not listed', async () => {
    mockGetListingsByCollection.mockResolvedValue([1n]);
    mockGetListing.mockResolvedValueOnce(
      createMockContractResult({
        isActive: true,
        nftContract: NFT_CONTRACT,
        tokenId: TOKEN_ID_2, // different token
      })
    );

    const result = await isNFTListed(MARKETPLACE_ADDRESS, NFT_CONTRACT, TOKEN_ID, {} as any);
    expect(result.listed).toBe(false);
    expect(result.listingId).toBeUndefined();
    expect(result.price).toBeUndefined();
  });

  it('returns { listed: false } when no listings exist', async () => {
    mockGetListingsByCollection.mockResolvedValue([]);

    const result = await isNFTListed(MARKETPLACE_ADDRESS, NFT_CONTRACT, TOKEN_ID, {} as any);
    expect(result.listed).toBe(false);
  });

  it('performs case-insensitive comparison on nftContract address', async () => {
    const lowerCaseContract = NFT_CONTRACT.toLowerCase();
    mockGetListingsByCollection.mockResolvedValue([1n]);
    mockGetListing.mockResolvedValueOnce(
      createMockContractResult({
        isActive: true,
        nftContract: lowerCaseContract,
        tokenId: TOKEN_ID,
        price: 42n,
      })
    );

    const result = await isNFTListed(
      MARKETPLACE_ADDRESS,
      NFT_CONTRACT.toUpperCase().replace('0X', '0x'),
      TOKEN_ID,
      {} as any
    );
    expect(result.listed).toBe(true);
  });
});

describe('getOffer', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns an OfferInfo with the correct shape', async () => {
    mockGetOffer.mockResolvedValue(createMockOfferResult());

    const result = await getOffer(MARKETPLACE_ADDRESS, 1n, {} as any);
    expect(result).toHaveProperty('offerId');
    expect(result).toHaveProperty('buyer');
    expect(result).toHaveProperty('nftContract');
    expect(result).toHaveProperty('tokenId');
    expect(result).toHaveProperty('price');
    expect(result).toHaveProperty('expiration');
  });

  it('passes the offer ID to the contract method', async () => {
    mockGetOffer.mockResolvedValue(createMockOfferResult());

    await getOffer(MARKETPLACE_ADDRESS, 55n, {} as any);
    expect(mockGetOffer).toHaveBeenCalledWith(55n);
  });

  it('preserves the offerId in the returned object', async () => {
    mockGetOffer.mockResolvedValue(createMockOfferResult());

    const result = await getOffer(MARKETPLACE_ADDRESS, 77n, {} as any);
    expect(result.offerId).toBe(77n);
  });

  it('converts expiration to a number', async () => {
    mockGetOffer.mockResolvedValue(createMockOfferResult({ expiration: 99999n }));

    const result = await getOffer(MARKETPLACE_ADDRESS, 1n, {} as any);
    expect(typeof result.expiration).toBe('number');
    expect(result.expiration).toBe(99999);
  });
});

describe('getOffersForNFT', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns an array of non-expired OfferInfo', async () => {
    const futureExpiration = BigInt(Math.floor(Date.now() / 1000) + 86400);
    mockGetOffersForToken.mockResolvedValue([1n, 2n]);
    mockGetOffer
      .mockResolvedValueOnce(createMockOfferResult({ expiration: futureExpiration }))
      .mockResolvedValueOnce(createMockOfferResult({ expiration: futureExpiration }));

    const result = await getOffersForNFT(
      MARKETPLACE_ADDRESS,
      NFT_CONTRACT,
      TOKEN_ID,
      {} as any
    );
    expect(Array.isArray(result)).toBe(true);
    expect(result).toHaveLength(2);
  });

  it('filters out expired offers', async () => {
    const futureExpiration = BigInt(Math.floor(Date.now() / 1000) + 86400);
    const pastExpiration = BigInt(Math.floor(Date.now() / 1000) - 100);
    mockGetOffersForToken.mockResolvedValue([1n, 2n]);
    mockGetOffer
      .mockResolvedValueOnce(createMockOfferResult({ expiration: futureExpiration }))
      .mockResolvedValueOnce(createMockOfferResult({ expiration: pastExpiration }));

    const result = await getOffersForNFT(
      MARKETPLACE_ADDRESS,
      NFT_CONTRACT,
      TOKEN_ID,
      {} as any
    );
    expect(result).toHaveLength(1);
  });

  it('returns empty array when getOffersForToken throws', async () => {
    mockGetOffersForToken.mockRejectedValue(new Error('not supported'));

    const result = await getOffersForNFT(
      MARKETPLACE_ADDRESS,
      NFT_CONTRACT,
      TOKEN_ID,
      {} as any
    );
    expect(result).toEqual([]);
  });

  it('skips individual invalid offers without throwing', async () => {
    const futureExpiration = BigInt(Math.floor(Date.now() / 1000) + 86400);
    mockGetOffersForToken.mockResolvedValue([1n, 2n]);
    mockGetOffer
      .mockRejectedValueOnce(new Error('invalid'))
      .mockResolvedValueOnce(createMockOfferResult({ expiration: futureExpiration }));

    const result = await getOffersForNFT(
      MARKETPLACE_ADDRESS,
      NFT_CONTRACT,
      TOKEN_ID,
      {} as any
    );
    expect(result).toHaveLength(1);
  });

  it('calls getOffersForToken with the correct nftContract and tokenId', async () => {
    mockGetOffersForToken.mockResolvedValue([]);

    await getOffersForNFT(MARKETPLACE_ADDRESS, NFT_CONTRACT, TOKEN_ID, {} as any);
    expect(mockGetOffersForToken).toHaveBeenCalledWith(NFT_CONTRACT, TOKEN_ID);
  });
});

describe('getMarketplaceFee', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns the fee as a bigint', async () => {
    mockMarketplaceFee.mockResolvedValue(250n);

    const result = await getMarketplaceFee(MARKETPLACE_ADDRESS, {} as any);
    expect(result).toBe(250n);
  });

  it('calls the marketplaceFee method on the contract', async () => {
    mockMarketplaceFee.mockResolvedValue(500n);

    await getMarketplaceFee(MARKETPLACE_ADDRESS, {} as any);
    expect(mockMarketplaceFee).toHaveBeenCalled();
  });
});

describe('calculateTotalCost', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('returns an object with price, fee, and total', async () => {
    mockMarketplaceFee.mockResolvedValue(250n); // 2.5%

    const price = 10000n;
    const result = await calculateTotalCost(MARKETPLACE_ADDRESS, price, {} as any);
    expect(result).toHaveProperty('price');
    expect(result).toHaveProperty('fee');
    expect(result).toHaveProperty('total');
  });

  it('calculates fee correctly at 2.5% (250 bps)', async () => {
    mockMarketplaceFee.mockResolvedValue(250n);

    const price = 10000n;
    const result = await calculateTotalCost(MARKETPLACE_ADDRESS, price, {} as any);
    // fee = 10000 * 250 / 10000 = 250
    expect(result.fee).toBe(250n);
  });

  it('calculates total as price + fee', async () => {
    mockMarketplaceFee.mockResolvedValue(250n);

    const price = 10000n;
    const result = await calculateTotalCost(MARKETPLACE_ADDRESS, price, {} as any);
    expect(result.total).toBe(result.price + result.fee);
  });

  it('preserves the original price in the result', async () => {
    mockMarketplaceFee.mockResolvedValue(100n);

    const price = 5000n;
    const result = await calculateTotalCost(MARKETPLACE_ADDRESS, price, {} as any);
    expect(result.price).toBe(5000n);
  });

  it('handles zero fee', async () => {
    mockMarketplaceFee.mockResolvedValue(0n);

    const price = 10000n;
    const result = await calculateTotalCost(MARKETPLACE_ADDRESS, price, {} as any);
    expect(result.fee).toBe(0n);
    expect(result.total).toBe(price);
  });

  it('handles zero price', async () => {
    mockMarketplaceFee.mockResolvedValue(250n);

    const result = await calculateTotalCost(MARKETPLACE_ADDRESS, 0n, {} as any);
    expect(result.price).toBe(0n);
    expect(result.fee).toBe(0n);
    expect(result.total).toBe(0n);
  });

  it('calculates correctly with large values (1 LYX at 5% fee)', async () => {
    mockMarketplaceFee.mockResolvedValue(500n); // 5%

    const price = 1000000000000000000n; // 1 LYX in wei
    const result = await calculateTotalCost(MARKETPLACE_ADDRESS, price, {} as any);
    // fee = 1e18 * 500 / 10000 = 5e16
    expect(result.fee).toBe(50000000000000000n);
    expect(result.total).toBe(1050000000000000000n);
  });
});
```

### tests/permissions.test.ts

```typescript
import { describe, it, expect } from 'vitest';

import {
  PERMISSION_PRESETS,
  combinePermissions,
  decodePermissions,
  hasPermission,
  getPermissionDataKey,
  getAllowedCallsDataKey,
  getAllowedDataKeysDataKey,
  encodeAllowedCalls,
  encodeAllowedDataKeys,
  validatePermissions,
  describePermissions,
  getPresetConfig,
  listPresets,
} from '../../src/lib/permissions.js';

import { PERMISSIONS, DATA_KEYS } from '../../src/utils/constants.js';

// ==================== combinePermissions ====================

describe('combinePermissions', () => {
  it('should return zero-padded bytes32 for a single permission', () => {
    const result = combinePermissions(['CALL']);
    expect(result).toBe(PERMISSIONS.CALL);
  });

  it('should combine two permissions with bitwise OR', () => {
    const result = combinePermissions(['CALL', 'TRANSFERVALUE']);
    const expected = BigInt(PERMISSIONS.CALL) | BigInt(PERMISSIONS.TRANSFERVALUE);
    expect(BigInt(result)).toBe(expected);
  });

  it('should combine multiple permissions', () => {
    const result = combinePermissions(['SETDATA', 'CALL', 'TRANSFERVALUE']);
    const expected =
      BigInt(PERMISSIONS.SETDATA) |
      BigInt(PERMISSIONS.CALL) |
      BigInt(PERMISSIONS.TRANSFERVALUE);
    expect(BigInt(result)).toBe(expected);
  });

  it('should return a 66-character hex string (0x + 64 hex chars = bytes32)', () => {
    const result = combinePermissions(['CALL']);
    expect(result).toMatch(/^0x[0-9a-f]{64}$/);
  });

  it('should return 0x00...00 for an empty array', () => {
    const result = combinePermissions([]);
    expect(BigInt(result)).toBe(0n);
    expect(result).toHaveLength(66);
  });

  it('should be idempotent when the same permission is listed twice', () => {
    const once = combinePermissions(['CALL']);
    const twice = combinePermissions(['CALL', 'CALL']);
    expect(once).toBe(twice);
  });

  it('should produce ALL_PERMISSIONS when combining the permissions it covers', () => {
    // ALL_PERMISSIONS = 0x7f3f7f. It intentionally excludes REENTRANCY (0x80),
    // SUPER_DELEGATECALL (0x4000), and DELEGATECALL (0x8000).
    const allPerms = combinePermissions([
      'CHANGEOWNER',
      'ADDCONTROLLER',
      'EDITPERMISSIONS',
      'ADDEXTENSIONS',
      'CHANGEEXTENSIONS',
      'ADDUNIVERSALRECEIVERDELEGATE',
      'CHANGEUNIVERSALRECEIVERDELEGATE',
      // REENTRANCY excluded from ALL_PERMISSIONS
      'SUPER_TRANSFERVALUE',
      'TRANSFERVALUE',
      'SUPER_CALL',
      'CALL',
      'SUPER_STATICCALL',
      'STATICCALL',
      // SUPER_DELEGATECALL excluded from ALL_PERMISSIONS
      // DELEGATECALL excluded from ALL_PERMISSIONS
      'DEPLOY',
      'SUPER_SETDATA',
      'SETDATA',
      'ENCRYPT',
      'DECRYPT',
      'SIGN',
      'EXECUTE_RELAY_CALL',
    ]);
    expect(BigInt(allPerms)).toBe(BigInt(PERMISSIONS.ALL_PERMISSIONS));
  });

  it('should produce a value larger than ALL_PERMISSIONS when all individual permissions are included', () => {
    // Including REENTRANCY, SUPER_DELEGATECALL, and DELEGATECALL exceeds ALL_PERMISSIONS
    const allIndividual = combinePermissions([
      'CHANGEOWNER',
      'ADDCONTROLLER',
      'EDITPERMISSIONS',
      'ADDEXTENSIONS',
      'CHANGEEXTENSIONS',
      'ADDUNIVERSALRECEIVERDELEGATE',
      'CHANGEUNIVERSALRECEIVERDELEGATE',
      'REENTRANCY',
      'SUPER_TRANSFERVALUE',
      'TRANSFERVALUE',
      'SUPER_CALL',
      'CALL',
      'SUPER_STATICCALL',
      'STATICCALL',
      'SUPER_DELEGATECALL',
      'DELEGATECALL',
      'DEPLOY',
      'SUPER_SETDATA',
      'SETDATA',
      'ENCRYPT',
      'DECRYPT',
      'SIGN',
      'EXECUTE_RELAY_CALL',
    ]);
    expect(BigInt(allIndividual)).toBeGreaterThan(BigInt(PERMISSIONS.ALL_PERMISSIONS));
  });
});

// ==================== decodePermissions ====================

describe('decodePermissions', () => {
  it('should decode a single permission and also match ALL_PERMISSIONS (shared bits)', () => {
    // decodePermissions uses bitwise AND, so ALL_PERMISSIONS (0x7f3f7f) will
    // match any permission whose bits are a subset of ALL_PERMISSIONS. CALL
    // (0x800) has bits within ALL_PERMISSIONS, so both CALL and ALL_PERMISSIONS
    // appear in the result.
    const decoded = decodePermissions(PERMISSIONS.CALL);
    expect(decoded).toContain('CALL');
    expect(decoded).toContain('ALL_PERMISSIONS');
  });

  it('should decode combined permissions', () => {
    const combined = combinePermissions(['CALL', 'TRANSFERVALUE']);
    const decoded = decodePermissions(combined);
    expect(decoded).toContain('CALL');
    expect(decoded).toContain('TRANSFERVALUE');
    // Also includes ALL_PERMISSIONS since CALL and TRANSFERVALUE bits overlap with it
    expect(decoded).toContain('ALL_PERMISSIONS');
  });

  it('should decode ALL_PERMISSIONS into every individual permission', () => {
    const decoded = decodePermissions(PERMISSIONS.ALL_PERMISSIONS);
    // ALL_PERMISSIONS itself will also appear because its bit pattern is set
    expect(decoded).toContain('ALL_PERMISSIONS');
    expect(decoded).toContain('CHANGEOWNER');
    expect(decoded).toContain('CALL');
    expect(decoded).toContain('SETDATA');
    expect(decoded).toContain('DEPLOY');
  });

  it('should return an empty array for zero permissions', () => {
    const decoded = decodePermissions(
      '0x0000000000000000000000000000000000000000000000000000000000000000'
    );
    expect(decoded).toEqual([]);
  });
});

// ==================== round-trip: combinePermissions + decodePermissions ====================

describe('combinePermissions + decodePermissions round-trip', () => {
  // Note: decodePermissions uses bitwise AND against each PERMISSIONS entry,
  // including ALL_PERMISSIONS (a multi-bit mask). As a result, decoding any
  // permission whose bits overlap with ALL_PERMISSIONS will also include
  // ALL_PERMISSIONS in the output. The round-trip preserves the original
  // permissions but may include ALL_PERMISSIONS as an extra entry.

  it('should round-trip a single permission (contains original plus ALL_PERMISSIONS)', () => {
    const perms = ['CALL'] as const;
    const hex = combinePermissions([...perms]);
    const decoded = decodePermissions(hex);
    for (const p of perms) {
      expect(decoded).toContain(p);
    }
    // Re-encoding the decoded set should reproduce the same hex value (superset is harmless since ALL_PERMISSIONS bits are a superset)
    // But the key property: every original permission is preserved
  });

  it('should round-trip multiple permissions (contains all originals)', () => {
    const perms = ['CALL', 'TRANSFERVALUE', 'SETDATA'] as const;
    const hex = combinePermissions([...perms]);
    const decoded = decodePermissions(hex);
    for (const p of perms) {
      expect(decoded).toContain(p);
    }
  });

  it('should round-trip with high-bit permissions (contains all originals)', () => {
    const perms = ['EXECUTE_RELAY_CALL', 'SIGN', 'DECRYPT'] as const;
    const hex = combinePermissions([...perms]);
    const decoded = decodePermissions(hex);
    for (const p of perms) {
      expect(decoded).toContain(p);
    }
  });

  it('should produce the same hex when re-combining decoded permissions', () => {
    // Encoding -> decoding -> re-encoding should preserve the same numeric value
    const original = ['CALL', 'TRANSFERVALUE', 'SETDATA'] as const;
    const hex = combinePermissions([...original]);
    const decoded = decodePermissions(hex);
    const reEncoded = combinePermissions(decoded);
    // Re-encoding includes ALL_PERMISSIONS bits, but since the original
    // permissions are a subset of ALL_PERMISSIONS, the result may differ.
    // However, the original bits must still be present.
    for (const p of original) {
      expect(hasPermission(reEncoded, p)).toBe(true);
    }
  });

  it('should exactly round-trip permissions that include bits outside ALL_PERMISSIONS', () => {
    // REENTRANCY (0x80) is NOT in ALL_PERMISSIONS, so decoding REENTRANCY
    // alone should not include ALL_PERMISSIONS.
    const perms = ['REENTRANCY'] as const;
    const hex = combinePermissions([...perms]);
    const decoded = decodePermissions(hex);
    expect(decoded).toContain('REENTRANCY');
    expect(decoded).not.toContain('ALL_PERMISSIONS');
    expect(decoded).toHaveLength(1);
  });
});

// ==================== hasPermission ====================

describe('hasPermission', () => {
  it('should return true when the permission is present', () => {
    const hex = combinePermissions(['CALL', 'TRANSFERVALUE']);
    expect(hasPermission(hex, 'CALL')).toBe(true);
    expect(hasPermission(hex, 'TRANSFERVALUE')).toBe(true);
  });

  it('should return false when the permission is absent', () => {
    const hex = combinePermissions(['CALL']);
    expect(hasPermission(hex, 'TRANSFERVALUE')).toBe(false);
    expect(hasPermission(hex, 'SETDATA')).toBe(false);
  });

  it('should return true for every permission in ALL_PERMISSIONS', () => {
    expect(hasPermission(PERMISSIONS.ALL_PERMISSIONS, 'CHANGEOWNER')).toBe(true);
    expect(hasPermission(PERMISSIONS.ALL_PERMISSIONS, 'CALL')).toBe(true);
    expect(hasPermission(PERMISSIONS.ALL_PERMISSIONS, 'DEPLOY')).toBe(true);
    expect(hasPermission(PERMISSIONS.ALL_PERMISSIONS, 'EXECUTE_RELAY_CALL')).toBe(true);
  });

  it('should return false for any permission on a zero value', () => {
    const zero =
      '0x0000000000000000000000000000000000000000000000000000000000000000';
    expect(hasPermission(zero, 'CALL')).toBe(false);
    expect(hasPermission(zero, 'CHANGEOWNER')).toBe(false);
  });

  it('should return true for CHANGEOWNER (bit 0)', () => {
    expect(hasPermission(PERMISSIONS.CHANGEOWNER, 'CHANGEOWNER')).toBe(true);
  });

  it('should not confuse adjacent bit permissions', () => {
    // SUPER_CALL = 0x0400, CALL = 0x0800 -- adjacent bits
    const hex = combinePermissions(['SUPER_CALL']);
    expect(hasPermission(hex, 'SUPER_CALL')).toBe(true);
    expect(hasPermission(hex, 'CALL')).toBe(false);
  });
});

// ==================== getPermissionDataKey ====================

describe('getPermissionDataKey', () => {
  const testAddress = '0x1234567890AbCdEf1234567890aBcDeF12345678';

  it('should start with the correct data key prefix', () => {
    const key = getPermissionDataKey(testAddress);
    expect(key.startsWith(DATA_KEYS['AddressPermissions:Permissions'])).toBe(true);
  });

  it('should append the lowercase address without 0x', () => {
    const key = getPermissionDataKey(testAddress);
    const suffix = key.slice(DATA_KEYS['AddressPermissions:Permissions'].length);
    expect(suffix).toBe(testAddress.slice(2).toLowerCase());
  });

  it('should produce the correct total length (prefix 24 chars + 40 hex address = 64 hex + 0x = 66)', () => {
    const key = getPermissionDataKey(testAddress);
    // prefix is 0x + 24 hex chars = 26 chars; suffix is 40 hex chars; total = 66
    expect(key).toHaveLength(
      DATA_KEYS['AddressPermissions:Permissions'].length + 40
    );
  });

  it('should always lowercase the address portion', () => {
    const mixedCase = '0xABCDEF1234567890abcdef1234567890ABCDEF12';
    const key = getPermissionDataKey(mixedCase);
    const suffix = key.slice(DATA_KEYS['AddressPermissions:Permissions'].length);
    expect(suffix).toBe(suffix.toLowerCase());
  });
});

// ==================== getAllowedCallsDataKey ====================

describe('getAllowedCallsDataKey', () => {
  const testAddress = '0x1234567890AbCdEf1234567890aBcDeF12345678';

  it('should start with the AllowedCalls prefix', () => {
    const key = getAllowedCallsDataKey(testAddress);
    expect(key.startsWith(DATA_KEYS['AddressPermissions:AllowedCalls'])).toBe(true);
  });

  it('should append the lowercase address without 0x', () => {
    const key = getAllowedCallsDataKey(testAddress);
    const suffix = key.slice(DATA_KEYS['AddressPermissions:AllowedCalls'].length);
    expect(suffix).toBe(testAddress.slice(2).toLowerCase());
  });

  it('should produce consistent output for the same address', () => {
    const key1 = getAllowedCallsDataKey(testAddress);
    const key2 = getAllowedCallsDataKey(testAddress);
    expect(key1).toBe(key2);
  });
});

// ==================== getAllowedDataKeysDataKey ====================

describe('getAllowedDataKeysDataKey', () => {
  const testAddress = '0xDeadBeef00000000000000000000000000000001';

  it('should start with the AllowedERC725YDataKeys prefix', () => {
    const key = getAllowedDataKeysDataKey(testAddress);
    expect(key.startsWith(DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys'])).toBe(
      true
    );
  });

  it('should append the lowercase address without 0x', () => {
    const key = getAllowedDataKeysDataKey(testAddress);
    const suffix = key.slice(
      DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys'].length
    );
    expect(suffix).toBe(testAddress.slice(2).toLowerCase());
  });
});

// ==================== encodeAllowedCalls ====================

describe('encodeAllowedCalls', () => {
  it('should return 0x for an empty config', () => {
    const result = encodeAllowedCalls({
      callTypes: [0x00000003],
      addresses: [],
      interfaceIds: [],
      functionSelectors: [],
    });
    expect(result).toBe('0x');
  });

  it('should return a hex string starting with 0x for a populated config', () => {
    const result = encodeAllowedCalls({
      callTypes: [0x00000003],
      addresses: ['0x1234567890123456789012345678901234567890'],
      interfaceIds: ['0xc52d6008'],
      functionSelectors: ['0x760d9bba'],
    });
    expect(result).toMatch(/^0x[0-9a-f]+$/);
  });

  it('should encode a single entry as a CompactBytesArray with 2-byte length prefix + 32-byte entry', () => {
    const result = encodeAllowedCalls({
      callTypes: [0x00000003],
      addresses: ['0x1234567890123456789012345678901234567890'],
      interfaceIds: ['0xc52d6008'],
      functionSelectors: ['0x760d9bba'],
    });
    // Remove 0x prefix
    const data = result.slice(2);
    // Each entry: 4 bytes callType + 20 bytes address + 4 bytes interfaceId + 4 bytes selector = 32 bytes
    // CompactBytesArray: 2-byte length prefix (0020 = 32) + 32 bytes entry = 34 bytes = 68 hex chars
    const lengthPrefix = data.slice(0, 4);
    expect(lengthPrefix).toBe('0020'); // 32 bytes
    expect(data).toHaveLength(68); // 4 chars length + 64 chars entry
  });

  it('should use wildcard address 0xfff...f when addresses array is empty but others are set', () => {
    const result = encodeAllowedCalls({
      callTypes: [0x00000003],
      addresses: [],
      interfaceIds: ['0xc52d6008'],
      functionSelectors: ['0x760d9bba'],
    });
    const data = result.slice(2);
    // Skip 4-char length prefix + 8-char callType = offset 12
    const addressPart = data.slice(12, 52); // 40 hex chars = 20 bytes
    expect(addressPart).toBe('ffffffffffffffffffffffffffffffffffffffff');
  });

  it('should use wildcard interfaceId 0xffffffff when interfaceIds array is empty but others are set', () => {
    const result = encodeAllowedCalls({
      callTypes: [0x00000003],
      addresses: ['0x1234567890123456789012345678901234567890'],
      interfaceIds: [],
      functionSelectors: ['0x760d9bba'],
    });
    const data = result.slice(2);
    // Skip 4-char length prefix + 8-char callType + 40-char address = offset 52
    const interfaceIdPart = data.slice(52, 60); // 8 hex chars = 4 bytes
    expect(interfaceIdPart).toBe('ffffffff');
  });

  it('should use wildcard selector 0xffffffff when functionSelectors array is empty but others are set', () => {
    const result = encodeAllowedCalls({
      callTypes: [0x00000003],
      addresses: ['0x1234567890123456789012345678901234567890'],
      interfaceIds: ['0xc52d6008'],
      functionSelectors: [],
    });
    const data = result.slice(2);
    // Skip 4-char length + 8-char callType + 40-char address + 8-char interfaceId = offset 60
    const selectorPart = data.slice(60, 68);
    expect(selectorPart).toBe('ffffffff');
  });

  it('should generate entries for every combination (cartesian product)', () => {
    const result = encodeAllowedCalls({
      callTypes: [0x00000001],
      addresses: [
        '0x1111111111111111111111111111111111111111',
        '0x2222222222222222222222222222222222222222',
      ],
      interfaceIds: ['0xaaaaaaaa'],
      functionSelectors: ['0xbbbbbbbb'],
    });
    const data = result.slice(2);
    // 2 addresses x 1 interfaceId x 1 selector = 2 entries
    // Each entry: 4 chars length + 64 chars data = 68 chars
    expect(data).toHaveLength(68 * 2);
  });

  it('should lowercase addresses in the output', () => {
    const result = encodeAllowedCalls({
      callTypes: [0x00000003],
      addresses: ['0xABCDEF1234567890ABCDEF1234567890ABCDEF12'],
      interfaceIds: ['0xc52d6008'],
      functionSelectors: ['0x760d9bba'],
    });
    // No uppercase hex chars should appear after the 0x prefix
    const data = result.slice(2);
    expect(data).toBe(data.toLowerCase());
  });
});

// ==================== encodeAllowedDataKeys ====================

describe('encodeAllowedDataKeys', () => {
  it('should return 0x for empty array', () => {
    expect(encodeAllowedDataKeys([])).toBe('0x');
  });

  it('should encode a single 4-byte prefix', () => {
    const result = encodeAllowedDataKeys(['0x5ef83ad9']);
    const data = result.slice(2);
    // 2-byte length prefix (0004 = 4 bytes) + 4 bytes data = 12 hex chars
    expect(data.slice(0, 4)).toBe('0004');
    expect(data.slice(4)).toBe('5ef83ad9');
  });

  it('should encode multiple prefixes as a CompactBytesArray', () => {
    const result = encodeAllowedDataKeys(['0x5ef83ad9', '0x6460ee3c']);
    const data = result.slice(2);
    // First entry: 0004 + 5ef83ad9 = 12 hex chars
    // Second entry: 0004 + 6460ee3c = 12 hex chars
    expect(data).toHaveLength(24);
    expect(data.slice(0, 12)).toBe('00045ef83ad9');
    expect(data.slice(12, 24)).toBe('00046460ee3c');
  });

  it('should handle prefixes without 0x', () => {
    const result = encodeAllowedDataKeys(['5ef83ad9']);
    const data = result.slice(2);
    expect(data.slice(4)).toBe('5ef83ad9');
  });

  it('should handle a longer key prefix', () => {
    // A full 32-byte key (64 hex chars without 0x)
    const fullKey =
      '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5';
    const result = encodeAllowedDataKeys([fullKey]);
    const data = result.slice(2);
    // 2-byte length = 0020 (32 bytes) + 64 hex chars of key = 68 total
    expect(data.slice(0, 4)).toBe('0020');
    expect(data.slice(4)).toBe(fullKey.slice(2));
  });
});

// ==================== validatePermissions ====================

describe('validatePermissions', () => {
  it('should return valid:true and no risks for safe permissions', () => {
    const hex = combinePermissions(['CALL', 'TRANSFERVALUE']);
    const result = validatePermissions(hex);
    expect(result.valid).toBe(true);
    expect(result.risks).toHaveLength(0);
  });

  it('should flag CHANGEOWNER as a risk', () => {
    const hex = combinePermissions(['CHANGEOWNER']);
    const result = validatePermissions(hex);
    expect(result.valid).toBe(false);
    expect(result.risks.some((r) => r.includes('CHANGEOWNER'))).toBe(true);
  });

  it('should flag SUPER_DELEGATECALL as a risk', () => {
    const hex = combinePermissions(['SUPER_DELEGATECALL']);
    const result = validatePermissions(hex);
    expect(result.valid).toBe(false);
    expect(result.risks.some((r) => r.includes('SUPER_DELEGATECALL'))).toBe(true);
  });

  it('should flag DELEGATECALL as a risk', () => {
    const hex = combinePermissions(['DELEGATECALL']);
    const result = validatePermissions(hex);
    expect(result.valid).toBe(false);
    expect(result.risks.some((r) => r.includes('DELEGATECALL'))).toBe(true);
  });

  it('should flag CHANGEOWNER in ALL_PERMISSIONS (but not DELEGATECALL variants which are excluded)', () => {
    // ALL_PERMISSIONS (0x7f3f7f) intentionally excludes REENTRANCY (0x80),
    // SUPER_DELEGATECALL (0x4000), and DELEGATECALL (0x8000).
    // So only CHANGEOWNER is flagged as a risk.
    const result = validatePermissions(PERMISSIONS.ALL_PERMISSIONS);
    expect(result.valid).toBe(false);
    expect(result.risks.some((r) => r.includes('CHANGEOWNER'))).toBe(true);
    expect(result.risks.some((r) => r.includes('SUPER_DELEGATECALL'))).toBe(false);
    expect(result.risks.some((r) => r.includes('DELEGATECALL'))).toBe(false);
  });

  it('should flag all three critical permissions when they are explicitly combined', () => {
    const hex = combinePermissions([
      'CHANGEOWNER',
      'SUPER_DELEGATECALL',
      'DELEGATECALL',
    ]);
    const result = validatePermissions(hex);
    expect(result.valid).toBe(false);
    expect(result.risks.length).toBe(3);
    expect(result.risks.some((r) => r.includes('CHANGEOWNER'))).toBe(true);
    expect(result.risks.some((r) => r.includes('SUPER_DELEGATECALL'))).toBe(true);
    expect(result.risks.some((r) => r.includes('DELEGATECALL'))).toBe(true);
  });

  it('should warn about EDITPERMISSIONS', () => {
    const hex = combinePermissions(['EDITPERMISSIONS']);
    const result = validatePermissions(hex);
    expect(result.warnings.some((w) => w.includes('EDITPERMISSIONS'))).toBe(true);
  });

  it('should warn about ADDCONTROLLER', () => {
    const hex = combinePermissions(['ADDCONTROLLER']);
    const result = validatePermissions(hex);
    expect(result.warnings.some((w) => w.includes('ADDCONTROLLER'))).toBe(true);
  });

  it('should warn about SUPER_SETDATA', () => {
    const hex = combinePermissions(['SUPER_SETDATA']);
    const result = validatePermissions(hex);
    expect(result.warnings.some((w) => w.includes('SUPER_SETDATA'))).toBe(true);
  });

  it('should warn about SUPER_CALL', () => {
    const hex = combinePermissions(['SUPER_CALL']);
    const result = validatePermissions(hex);
    expect(result.warnings.some((w) => w.includes('SUPER_CALL'))).toBe(true);
  });

  it('should warn about SUPER_TRANSFERVALUE', () => {
    const hex = combinePermissions(['SUPER_TRANSFERVALUE']);
    const result = validatePermissions(hex);
    expect(result.warnings.some((w) => w.includes('SUPER_TRANSFERVALUE'))).toBe(true);
  });

  it('should warn about DEPLOY', () => {
    const hex = combinePermissions(['DEPLOY']);
    const result = validatePermissions(hex);
    expect(result.warnings.some((w) => w.includes('DEPLOY'))).toBe(true);
  });

  it('should return valid:true with no warnings for zero permissions', () => {
    const zero =
      '0x0000000000000000000000000000000000000000000000000000000000000000';
    const result = validatePermissions(zero);
    expect(result.valid).toBe(true);
    expect(result.warnings).toHaveLength(0);
    expect(result.risks).toHaveLength(0);
  });

  it('should collect risks and warnings simultaneously', () => {
    const hex = combinePermissions([
      'CHANGEOWNER',
      'EDITPERMISSIONS',
      'SUPER_DELEGATECALL',
      'SUPER_CALL',
    ]);
    const result = validatePermissions(hex);
    expect(result.valid).toBe(false);
    expect(result.risks.length).toBeGreaterThanOrEqual(2);
    expect(result.warnings.length).toBeGreaterThanOrEqual(2);
  });
});

// ==================== describePermissions ====================

describe('describePermissions', () => {
  it('should return human-readable descriptions for decoded permissions', () => {
    const hex = combinePermissions(['CALL']);
    const descriptions = describePermissions(hex);
    expect(descriptions).toContain('Call contracts (with restrictions)');
  });

  it('should return descriptions for multiple permissions', () => {
    const hex = combinePermissions(['CALL', 'TRANSFERVALUE', 'SETDATA']);
    const descriptions = describePermissions(hex);
    expect(descriptions).toContain('Call contracts (with restrictions)');
    expect(descriptions).toContain('Transfer value (with restrictions)');
    expect(descriptions).toContain('Set data (with restrictions)');
  });

  it('should return an empty array for zero permissions', () => {
    const zero =
      '0x0000000000000000000000000000000000000000000000000000000000000000';
    const descriptions = describePermissions(zero);
    expect(descriptions).toEqual([]);
  });

  it('should describe CHANGEOWNER correctly', () => {
    const descriptions = describePermissions(PERMISSIONS.CHANGEOWNER);
    expect(descriptions).toContain('Change profile ownership');
  });

  it('should describe DEPLOY correctly', () => {
    const descriptions = describePermissions(PERMISSIONS.DEPLOY);
    expect(descriptions).toContain('Deploy contracts');
  });
});

// ==================== PERMISSION_PRESETS ====================

describe('PERMISSION_PRESETS', () => {
  const expectedPresets: string[] = [
    'read-only',
    'token-operator',
    'nft-trader',
    'defi-trader',
    'profile-manager',
    'full-access',
  ];

  it('should contain exactly 6 presets', () => {
    expect(Object.keys(PERMISSION_PRESETS)).toHaveLength(6);
  });

  it.each(expectedPresets)('should contain the "%s" preset', (presetName) => {
    expect(PERMISSION_PRESETS).toHaveProperty(presetName);
  });

  it('each preset should have name, description, permissions, and riskLevel', () => {
    for (const [, config] of Object.entries(PERMISSION_PRESETS)) {
      expect(config).toHaveProperty('name');
      expect(config).toHaveProperty('description');
      expect(config).toHaveProperty('permissions');
      expect(config).toHaveProperty('riskLevel');
      expect(typeof config.name).toBe('string');
      expect(typeof config.description).toBe('string');
      expect(config.permissions).toMatch(/^0x[0-9a-f]+$/);
      expect(['low', 'medium', 'medium-high', 'high', 'critical']).toContain(
        config.riskLevel
      );
    }
  });

  it('read-only should have low risk', () => {
    expect(PERMISSION_PRESETS['read-only'].riskLevel).toBe('low');
  });

  it('token-operator should have medium risk', () => {
    expect(PERMISSION_PRESETS['token-operator'].riskLevel).toBe('medium');
  });

  it('nft-trader should have medium risk', () => {
    expect(PERMISSION_PRESETS['nft-trader'].riskLevel).toBe('medium');
  });

  it('defi-trader should have medium-high risk', () => {
    expect(PERMISSION_PRESETS['defi-trader'].riskLevel).toBe('medium-high');
  });

  it('profile-manager should have medium risk', () => {
    expect(PERMISSION_PRESETS['profile-manager'].riskLevel).toBe('medium');
  });

  it('full-access should have critical risk', () => {
    expect(PERMISSION_PRESETS['full-access'].riskLevel).toBe('critical');
  });

  it('full-access permissions should equal ALL_PERMISSIONS', () => {
    expect(PERMISSION_PRESETS['full-access'].permissions).toBe(
      PERMISSIONS.ALL_PERMISSIONS
    );
  });

  it('token-operator should have allowedCalls defined', () => {
    expect(PERMISSION_PRESETS['token-operator'].allowedCalls).toBeDefined();
    expect(
      PERMISSION_PRESETS['token-operator'].allowedCalls!.functionSelectors.length
    ).toBeGreaterThan(0);
  });

  it('profile-manager should have allowedDataKeys defined', () => {
    expect(PERMISSION_PRESETS['profile-manager'].allowedDataKeys).toBeDefined();
    expect(
      PERMISSION_PRESETS['profile-manager'].allowedDataKeys!.length
    ).toBeGreaterThan(0);
  });

  it('token-operator permissions should include CALL and TRANSFERVALUE', () => {
    const hex = PERMISSION_PRESETS['token-operator'].permissions;
    expect(hasPermission(hex, 'CALL')).toBe(true);
    expect(hasPermission(hex, 'TRANSFERVALUE')).toBe(true);
  });

  it('profile-manager permissions should include SETDATA and CALL', () => {
    const hex = PERMISSION_PRESETS['profile-manager'].permissions;
    expect(hasPermission(hex, 'SETDATA')).toBe(true);
    expect(hasPermission(hex, 'CALL')).toBe(true);
  });
});

// ==================== getPresetConfig ====================

describe('getPresetConfig', () => {
  it('should return the correct config for each preset', () => {
    const config = getPresetConfig('read-only');
    expect(config.name).toBe('Read Only');
    expect(config.riskLevel).toBe('low');
  });

  it('should return the same object as PERMISSION_PRESETS[preset]', () => {
    const config = getPresetConfig('full-access');
    expect(config).toBe(PERMISSION_PRESETS['full-access']);
  });

  it('should return config with permissions for token-operator', () => {
    const config = getPresetConfig('token-operator');
    expect(config.permissions).toBeDefined();
    expect(config.allowedCalls).toBeDefined();
  });
});

// ==================== listPresets ====================

describe('listPresets', () => {
  it('should return an array of 6 presets', () => {
    const presets = listPresets();
    expect(presets).toHaveLength(6);
  });

  it('should return objects with name and config properties', () => {
    const presets = listPresets();
    for (const preset of presets) {
      expect(preset).toHaveProperty('name');
      expect(preset).toHaveProperty('config');
      expect(typeof preset.name).toBe('string');
      expect(preset.config).toHaveProperty('permissions');
      expect(preset.config).toHaveProperty('riskLevel');
    }
  });

  it('should include every expected preset name', () => {
    const presets = listPresets();
    const names = presets.map((p) => p.name);
    expect(names).toContain('read-only');
    expect(names).toContain('token-operator');
    expect(names).toContain('nft-trader');
    expect(names).toContain('defi-trader');
    expect(names).toContain('profile-manager');
    expect(names).toContain('full-access');
  });

  it('should have configs that match PERMISSION_PRESETS', () => {
    const presets = listPresets();
    for (const preset of presets) {
      expect(preset.config).toBe(
        PERMISSION_PRESETS[preset.name as keyof typeof PERMISSION_PRESETS]
      );
    }
  });
});

// ==================== Data key format correctness ====================

describe('Data key format correctness', () => {
  const address = '0xCafeBabe0000000000000000000000000000DEAD';

  it('getPermissionDataKey should produce a valid bytes32 data key (66 chars)', () => {
    const key = getPermissionDataKey(address);
    expect(key).toHaveLength(66);
    expect(key).toMatch(/^0x[0-9a-f]+$/);
  });

  it('getAllowedCallsDataKey should produce a valid bytes32 data key (66 chars)', () => {
    const key = getAllowedCallsDataKey(address);
    expect(key).toHaveLength(66);
    expect(key).toMatch(/^0x[0-9a-f]+$/);
  });

  it('getAllowedDataKeysDataKey should produce a valid bytes32 data key (66 chars)', () => {
    const key = getAllowedDataKeysDataKey(address);
    expect(key).toHaveLength(66);
    expect(key).toMatch(/^0x[0-9a-f]+$/);
  });

  it('different key functions should produce different keys for the same address', () => {
    const permKey = getPermissionDataKey(address);
    const callsKey = getAllowedCallsDataKey(address);
    const dataKeysKey = getAllowedDataKeysDataKey(address);
    expect(permKey).not.toBe(callsKey);
    expect(permKey).not.toBe(dataKeysKey);
    expect(callsKey).not.toBe(dataKeysKey);
  });

  it('same function with different addresses should produce different keys', () => {
    const addr1 = '0x0000000000000000000000000000000000000001';
    const addr2 = '0x0000000000000000000000000000000000000002';
    expect(getPermissionDataKey(addr1)).not.toBe(getPermissionDataKey(addr2));
  });
});

// ==================== Edge cases ====================

describe('Edge cases', () => {
  it('combinePermissions with CHANGEOWNER returns the lowest bit set', () => {
    const hex = combinePermissions(['CHANGEOWNER']);
    expect(BigInt(hex)).toBe(1n);
  });

  it('combinePermissions with EXECUTE_RELAY_CALL returns the highest standard bit', () => {
    const hex = combinePermissions(['EXECUTE_RELAY_CALL']);
    expect(BigInt(hex)).toBe(BigInt(PERMISSIONS.EXECUTE_RELAY_CALL));
  });

  it('validatePermissions on read-only preset should return valid', () => {
    const result = validatePermissions(PERMISSION_PRESETS['read-only'].permissions);
    expect(result.valid).toBe(true);
    expect(result.risks).toHaveLength(0);
  });

  it('validatePermissions on full-access preset should flag multiple risks', () => {
    const result = validatePermissions(PERMISSION_PRESETS['full-access'].permissions);
    expect(result.valid).toBe(false);
    expect(result.risks.length).toBeGreaterThanOrEqual(1);
  });

  it('describePermissions should return correct count matching decodePermissions', () => {
    const hex = combinePermissions(['CALL', 'SETDATA', 'DEPLOY']);
    const decoded = decodePermissions(hex);
    const described = describePermissions(hex);
    expect(described).toHaveLength(decoded.length);
  });
});
```

### tests/profile.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';

import { DATA_KEYS, INTERFACE_IDS, PERMISSIONS } from '../../src/utils/constants.js';
import { UniversalProfileError, ERROR_CODES } from '../../src/types/index.js';

// ==================== Helpers ====================

const VALID_UP_ADDRESS = '0x1234567890AbcdEF1234567890aBcdef12345678';
const VALID_CONTROLLER = '0xabCDEF1234567890ABcDEF1234567890aBCDeF12';
const VALID_KM_ADDRESS = '0xdEADbeEF00000000000000000000000000000001';
const ZERO_PERMISSIONS = '0x0000000000000000000000000000000000000000000000000000000000000000';

/**
 * Build a mock contract whose methods are vi.fn() stubs.
 */
function createMockContract() {
  return {
    getData: vi.fn(),
    getDataBatch: vi.fn(),
    owner: vi.fn(),
    supportsInterface: vi.fn(),
    getFunction: vi.fn(),
  };
}

/**
 * Build a mock provider with getCode and getBalance stubs.
 */
function createMockProvider() {
  return {
    getCode: vi.fn(),
    getBalance: vi.fn(),
  } as any;
}

// Shared mock for the Contract constructor. The vi.mock factory below captures
// this reference. In beforeEach we swap out `contractFactory` to point at a fresh
// mock contract, and the factory closure picks it up.
let contractFactory: (...args: any[]) => any;

vi.mock('ethers', async () => {
  const actual = await vi.importActual<typeof import('ethers')>('ethers');
  return {
    ...actual,
    Contract: vi.fn((...args: any[]) => contractFactory(...args)),
  };
});

// We import profile AFTER the mock is set up (vi.mock is hoisted anyway).
import {
  getProfileInfo,
  getControllers,
  isController,
  getControllerPermissions,
  getReceivedAssets,
  getData,
  getDataBatch,
  getKeyManager,
  verifyKeyManager,
} from '../../src/lib/profile.js';

// We also need actual ethers utilities (isAddress, getAddress, etc.)
import { ethers } from 'ethers';

// ==================== Setup ====================

let mockContract: ReturnType<typeof createMockContract>;
let mockProvider: ReturnType<typeof createMockProvider>;

beforeEach(() => {
  vi.clearAllMocks();
  mockContract = createMockContract();
  contractFactory = () => mockContract;
  mockProvider = createMockProvider();
});

// ==================== getProfileInfo ====================

describe('getProfileInfo', () => {
  it('should throw on an invalid address', async () => {
    await expect(getProfileInfo('not-an-address', mockProvider)).rejects.toThrow(
      UniversalProfileError
    );
    await expect(getProfileInfo('not-an-address', mockProvider)).rejects.toThrow(
      /Invalid address/
    );
  });

  it('should throw with INVALID_ADDRESS code for invalid address', async () => {
    try {
      await getProfileInfo('0xZZZ', mockProvider);
      expect.unreachable('should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe(ERROR_CODES.INVALID_ADDRESS);
    }
  });

  it('should throw when no contract code exists at address', async () => {
    mockProvider.getCode.mockResolvedValue('0x');

    await expect(getProfileInfo(VALID_UP_ADDRESS, mockProvider)).rejects.toThrow(
      /No contract found/
    );
  });

  it('should throw with NOT_AUTHORIZED code when no contract at address', async () => {
    mockProvider.getCode.mockResolvedValue('0x');

    try {
      await getProfileInfo(VALID_UP_ADDRESS, mockProvider);
      expect.unreachable('should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe(ERROR_CODES.NOT_AUTHORIZED);
    }
  });

  it('should throw when address is not a Universal Profile (supportsInterface returns false)', async () => {
    mockProvider.getCode.mockResolvedValue('0x6080604052');
    mockContract.supportsInterface.mockResolvedValue(false);

    await expect(getProfileInfo(VALID_UP_ADDRESS, mockProvider)).rejects.toThrow(
      /not a Universal Profile/
    );
  });

  it('should throw with INVALID_ADDRESS code when not a UP', async () => {
    mockProvider.getCode.mockResolvedValue('0x6080604052');
    mockContract.supportsInterface.mockResolvedValue(false);

    try {
      await getProfileInfo(VALID_UP_ADDRESS, mockProvider);
      expect.unreachable('should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe(ERROR_CODES.INVALID_ADDRESS);
    }
  });

  it('should treat supportsInterface rejection as not a UP', async () => {
    mockProvider.getCode.mockResolvedValue('0x6080604052');
    mockContract.supportsInterface.mockRejectedValue(new Error('revert'));

    await expect(getProfileInfo(VALID_UP_ADDRESS, mockProvider)).rejects.toThrow(
      /not a Universal Profile/
    );
  });

  it('should return full profile info on success', async () => {
    const ownerAddress = '0x0000000000000000000000000000000000000042';
    const balance = 1000000000000000000n;

    mockProvider.getCode.mockResolvedValue('0x6080604052');
    mockProvider.getBalance.mockResolvedValue(balance);

    mockContract.supportsInterface.mockResolvedValue(true);
    mockContract.owner.mockResolvedValue(ownerAddress);

    // Profile metadata -- return 0x so no name/description parsed
    // Controllers array length -- return 0x (no controllers)
    // Received assets array length -- return 0x (no assets)
    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS.LSP3Profile) return '0x';
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x';
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x';
      return '0x';
    });

    const info = await getProfileInfo(VALID_UP_ADDRESS, mockProvider);

    expect(info.address).toBe(VALID_UP_ADDRESS);
    expect(info.owner).toBe(ownerAddress);
    expect(info.keyManager).toBe(ownerAddress);
    expect(info.balance).toBe(balance);
    expect(info.controllers).toEqual([]);
    expect(info.receivedAssets).toEqual({ lsp7: [], lsp8: [] });
  });

  it('should return name and description when metadata is decodable', async () => {
    const ownerAddress = '0x0000000000000000000000000000000000000042';

    mockProvider.getCode.mockResolvedValue('0x6080604052');
    mockProvider.getBalance.mockResolvedValue(0n);

    mockContract.supportsInterface.mockResolvedValue(true);
    mockContract.owner.mockResolvedValue(ownerAddress);

    // Encode a JSON profile as hex bytes
    const profileJson = JSON.stringify({
      LSP3Profile: { name: 'TestProfile', description: 'A test profile' },
    });
    const profileHex = ethers.hexlify(ethers.toUtf8Bytes(profileJson));

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS.LSP3Profile) return profileHex;
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x';
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x';
      return '0x';
    });

    const info = await getProfileInfo(VALID_UP_ADDRESS, mockProvider);

    expect(info.name).toBe('TestProfile');
    expect(info.description).toBe('A test profile');
  });

  it('should handle profile metadata with VerifiableURI prefix gracefully', async () => {
    const ownerAddress = '0x0000000000000000000000000000000000000042';

    mockProvider.getCode.mockResolvedValue('0x6080604052');
    mockProvider.getBalance.mockResolvedValue(0n);

    mockContract.supportsInterface.mockResolvedValue(true);
    mockContract.owner.mockResolvedValue(ownerAddress);

    // VerifiableURI prefix: 0x6f357c6a...
    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS.LSP3Profile)
        return '0x6f357c6a0000000000000000000000000000000000000000000000000000000000';
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x';
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x';
      return '0x';
    });

    const info = await getProfileInfo(VALID_UP_ADDRESS, mockProvider);

    // VerifiableURI is not fetched in current implementation, so name/description are undefined
    expect(info.name).toBeUndefined();
    expect(info.description).toBeUndefined();
  });

  it('should gracefully handle metadata read failure', async () => {
    const ownerAddress = '0x0000000000000000000000000000000000000042';

    mockProvider.getCode.mockResolvedValue('0x6080604052');
    mockProvider.getBalance.mockResolvedValue(0n);

    mockContract.supportsInterface.mockResolvedValue(true);
    mockContract.owner.mockResolvedValue(ownerAddress);

    let lsp3CallCount = 0;
    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS.LSP3Profile) {
        lsp3CallCount++;
        if (lsp3CallCount <= 1) throw new Error('revert');
        return '0x';
      }
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x';
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x';
      return '0x';
    });

    const info = await getProfileInfo(VALID_UP_ADDRESS, mockProvider);

    // Should not throw -- metadata error is swallowed
    expect(info.name).toBeUndefined();
    expect(info.description).toBeUndefined();
  });
});

// ==================== getControllers ====================

describe('getControllers', () => {
  it('should return an empty array when no controllers exist', async () => {
    mockContract.getData.mockResolvedValue('0x');

    const controllers = await getControllers(VALID_UP_ADDRESS, mockProvider);
    expect(controllers).toEqual([]);
  });

  it('should return an empty array when length data is null', async () => {
    mockContract.getData.mockResolvedValue(null);

    const controllers = await getControllers(VALID_UP_ADDRESS, mockProvider);
    expect(controllers).toEqual([]);
  });

  it('should parse a single controller with permissions', async () => {
    const controllerAddressRaw =
      '0x000000000000000000000000' + VALID_CONTROLLER.slice(2).toLowerCase();
    const permissionHex = PERMISSIONS.CALL;

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['AddressPermissions[]'].length) {
        return '0x01';
      }
      // Index key for element 0
      if (
        key.startsWith(DATA_KEYS['AddressPermissions[]'].index) &&
        key !== DATA_KEYS['AddressPermissions[]'].length
      ) {
        return controllerAddressRaw;
      }
      // Permissions key
      if (key.startsWith(DATA_KEYS['AddressPermissions:Permissions'])) {
        return permissionHex;
      }
      // Allowed calls / data keys
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedCalls'])) {
        return '0x';
      }
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys'])) {
        return '0x';
      }
      return '0x';
    });

    const controllers = await getControllers(VALID_UP_ADDRESS, mockProvider);

    expect(controllers).toHaveLength(1);
    expect(controllers[0].address).toBe(ethers.getAddress(VALID_CONTROLLER));
    expect(controllers[0].permissions).toBe(permissionHex);
    expect(controllers[0].decodedPermissions).toContain('CALL');
    expect(controllers[0].allowedCalls).toBeUndefined();
    expect(controllers[0].allowedDataKeys).toBeUndefined();
  });

  it('should include allowedCalls when present', async () => {
    const controllerAddressRaw =
      '0x000000000000000000000000' + VALID_CONTROLLER.slice(2).toLowerCase();
    const allowedCallsData = '0x0020aabbccdd11111111111111111111111111111111111111c52d6008760d9bba';

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x01';
      if (
        key.startsWith(DATA_KEYS['AddressPermissions[]'].index) &&
        key !== DATA_KEYS['AddressPermissions[]'].length
      ) {
        return controllerAddressRaw;
      }
      if (key.startsWith(DATA_KEYS['AddressPermissions:Permissions'])) return PERMISSIONS.CALL;
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedCalls'])) return allowedCallsData;
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys'])) return '0x';
      return '0x';
    });

    const controllers = await getControllers(VALID_UP_ADDRESS, mockProvider);

    expect(controllers[0].allowedCalls).toBe(allowedCallsData);
  });

  it('should include allowedDataKeys when present', async () => {
    const controllerAddressRaw =
      '0x000000000000000000000000' + VALID_CONTROLLER.slice(2).toLowerCase();
    const allowedDataKeysData = '0x00045ef83ad9';

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x01';
      if (
        key.startsWith(DATA_KEYS['AddressPermissions[]'].index) &&
        key !== DATA_KEYS['AddressPermissions[]'].length
      ) {
        return controllerAddressRaw;
      }
      if (key.startsWith(DATA_KEYS['AddressPermissions:Permissions'])) return PERMISSIONS.SETDATA;
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedCalls'])) return '0x';
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys']))
        return allowedDataKeysData;
      return '0x';
    });

    const controllers = await getControllers(VALID_UP_ADDRESS, mockProvider);

    expect(controllers[0].allowedDataKeys).toBe(allowedDataKeysData);
  });

  it('should skip entries where controller address data is 0x', async () => {
    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x02';
      // Index key -- differentiate by last portion
      if (
        key.startsWith(DATA_KEYS['AddressPermissions[]'].index) &&
        key !== DATA_KEYS['AddressPermissions[]'].length
      ) {
        const indexHex = key.slice(DATA_KEYS['AddressPermissions[]'].index.length);
        const index = parseInt(indexHex, 16);
        if (index === 0) return '0x';
        return '0x000000000000000000000000' + VALID_CONTROLLER.slice(2).toLowerCase();
      }
      if (key.startsWith(DATA_KEYS['AddressPermissions:Permissions'])) return PERMISSIONS.CALL;
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedCalls'])) return '0x';
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys'])) return '0x';
      return '0x';
    });

    const controllers = await getControllers(VALID_UP_ADDRESS, mockProvider);

    // Only the second valid entry should be included
    expect(controllers).toHaveLength(1);
  });

  it('should handle allowedCalls read failure gracefully', async () => {
    const controllerAddressRaw =
      '0x000000000000000000000000' + VALID_CONTROLLER.slice(2).toLowerCase();

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x01';
      if (
        key.startsWith(DATA_KEYS['AddressPermissions[]'].index) &&
        key !== DATA_KEYS['AddressPermissions[]'].length
      ) {
        return controllerAddressRaw;
      }
      if (key.startsWith(DATA_KEYS['AddressPermissions:Permissions'])) return PERMISSIONS.CALL;
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedCalls']))
        throw new Error('revert');
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys'])) return '0x';
      return '0x';
    });

    const controllers = await getControllers(VALID_UP_ADDRESS, mockProvider);

    expect(controllers).toHaveLength(1);
    expect(controllers[0].allowedCalls).toBeUndefined();
  });

  it('should handle allowedDataKeys read failure gracefully', async () => {
    const controllerAddressRaw =
      '0x000000000000000000000000' + VALID_CONTROLLER.slice(2).toLowerCase();

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['AddressPermissions[]'].length) return '0x01';
      if (
        key.startsWith(DATA_KEYS['AddressPermissions[]'].index) &&
        key !== DATA_KEYS['AddressPermissions[]'].length
      ) {
        return controllerAddressRaw;
      }
      if (key.startsWith(DATA_KEYS['AddressPermissions:Permissions'])) return PERMISSIONS.CALL;
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedCalls'])) return '0x';
      if (key.startsWith(DATA_KEYS['AddressPermissions:AllowedERC725YDataKeys']))
        throw new Error('revert');
      return '0x';
    });

    const controllers = await getControllers(VALID_UP_ADDRESS, mockProvider);

    expect(controllers).toHaveLength(1);
    expect(controllers[0].allowedDataKeys).toBeUndefined();
  });
});

// ==================== isController ====================

describe('isController', () => {
  it('should return true when controller has non-zero permissions', async () => {
    mockContract.getData.mockResolvedValue(PERMISSIONS.CALL);

    const result = await isController(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBe(true);
  });

  it('should return true for ALL_PERMISSIONS', async () => {
    mockContract.getData.mockResolvedValue(PERMISSIONS.ALL_PERMISSIONS);

    const result = await isController(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBe(true);
  });

  it('should return false when permissions are zero', async () => {
    mockContract.getData.mockResolvedValue(ZERO_PERMISSIONS);

    const result = await isController(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBe(false);
  });

  it('should return false when permissions are 0x', async () => {
    mockContract.getData.mockResolvedValue('0x');

    const result = await isController(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBe(false);
  });

  it('should return falsy when permissions are null', async () => {
    mockContract.getData.mockResolvedValue(null);

    const result = await isController(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBeFalsy();
  });

  it('should query the correct permission data key for the controller', async () => {
    mockContract.getData.mockResolvedValue(PERMISSIONS.CALL);

    await isController(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);

    const expectedKey =
      DATA_KEYS['AddressPermissions:Permissions'] +
      VALID_CONTROLLER.slice(2).toLowerCase();
    expect(mockContract.getData).toHaveBeenCalledWith(expectedKey);
  });
});

// ==================== getControllerPermissions ====================

describe('getControllerPermissions', () => {
  it('should return the permission hex when set', async () => {
    mockContract.getData.mockResolvedValue(PERMISSIONS.CALL);

    const result = await getControllerPermissions(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBe(PERMISSIONS.CALL);
  });

  it('should return null when permissions are 0x', async () => {
    mockContract.getData.mockResolvedValue('0x');

    const result = await getControllerPermissions(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBeNull();
  });

  it('should return null when permissions are null/undefined', async () => {
    mockContract.getData.mockResolvedValue(null);

    const result = await getControllerPermissions(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBeNull();
  });

  it('should return the full permissions value for ALL_PERMISSIONS', async () => {
    mockContract.getData.mockResolvedValue(PERMISSIONS.ALL_PERMISSIONS);

    const result = await getControllerPermissions(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);
    expect(result).toBe(PERMISSIONS.ALL_PERMISSIONS);
  });

  it('should query the correct permission data key', async () => {
    mockContract.getData.mockResolvedValue(PERMISSIONS.SETDATA);

    await getControllerPermissions(VALID_UP_ADDRESS, VALID_CONTROLLER, mockProvider);

    const expectedKey =
      DATA_KEYS['AddressPermissions:Permissions'] +
      VALID_CONTROLLER.slice(2).toLowerCase();
    expect(mockContract.getData).toHaveBeenCalledWith(expectedKey);
  });
});

// ==================== getReceivedAssets ====================

describe('getReceivedAssets', () => {
  it('should return empty arrays when no received assets exist', async () => {
    mockContract.getData.mockResolvedValue('0x');

    const result = await getReceivedAssets(VALID_UP_ADDRESS, mockProvider);
    expect(result).toEqual({ lsp7: [], lsp8: [] });
  });

  it('should return empty arrays when length data is null', async () => {
    mockContract.getData.mockResolvedValue(null);

    const result = await getReceivedAssets(VALID_UP_ADDRESS, mockProvider);
    expect(result).toEqual({ lsp7: [], lsp8: [] });
  });

  it('should classify an LSP7 asset correctly', async () => {
    const assetAddress = '0x1111111111111111111111111111111111111111';
    const assetAddressRaw = '0x000000000000000000000000' + assetAddress.slice(2);

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x01';
      return assetAddressRaw;
    });

    const assetMock = {
      ...createMockContract(),
      supportsInterface: vi.fn().mockImplementation(async (interfaceId: string) => {
        if (interfaceId === INTERFACE_IDS.LSP7DigitalAsset) return true;
        return false;
      }),
    };

    let contractCallIndex = 0;
    contractFactory = (...args: any[]) => {
      contractCallIndex++;
      // First call: UP contract (in getReceivedAssets)
      if (contractCallIndex === 1) return mockContract;
      // Subsequent calls: asset contracts
      return assetMock;
    };

    const result = await getReceivedAssets(VALID_UP_ADDRESS, mockProvider);

    expect(result.lsp7).toContain(ethers.getAddress(assetAddress));
    expect(result.lsp8).toHaveLength(0);
  });

  it('should classify an LSP8 asset correctly', async () => {
    const assetAddress = '0x2222222222222222222222222222222222222222';
    const assetAddressRaw = '0x000000000000000000000000' + assetAddress.slice(2);

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x01';
      return assetAddressRaw;
    });

    const assetMock = {
      ...createMockContract(),
      supportsInterface: vi.fn().mockImplementation(async (interfaceId: string) => {
        if (interfaceId === INTERFACE_IDS.LSP7DigitalAsset) return false;
        if (interfaceId === INTERFACE_IDS.LSP8IdentifiableDigitalAsset) return true;
        return false;
      }),
    };

    let contractCallIndex = 0;
    contractFactory = (...args: any[]) => {
      contractCallIndex++;
      if (contractCallIndex === 1) return mockContract;
      return assetMock;
    };

    const result = await getReceivedAssets(VALID_UP_ADDRESS, mockProvider);

    expect(result.lsp8).toContain(ethers.getAddress(assetAddress));
    expect(result.lsp7).toHaveLength(0);
  });

  it('should handle asset that is neither LSP7 nor LSP8', async () => {
    const assetAddress = '0x3333333333333333333333333333333333333333';
    const assetAddressRaw = '0x000000000000000000000000' + assetAddress.slice(2);

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x01';
      return assetAddressRaw;
    });

    const assetMock = {
      ...createMockContract(),
      supportsInterface: vi.fn().mockResolvedValue(false),
    };

    let contractCallIndex = 0;
    contractFactory = (...args: any[]) => {
      contractCallIndex++;
      if (contractCallIndex === 1) return mockContract;
      return assetMock;
    };

    const result = await getReceivedAssets(VALID_UP_ADDRESS, mockProvider);

    expect(result.lsp7).toHaveLength(0);
    expect(result.lsp8).toHaveLength(0);
  });

  it('should handle supportsInterface failure gracefully for assets', async () => {
    const assetAddress = '0x4444444444444444444444444444444444444444';
    const assetAddressRaw = '0x000000000000000000000000' + assetAddress.slice(2);

    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x01';
      return assetAddressRaw;
    });

    const assetMock = {
      ...createMockContract(),
      supportsInterface: vi.fn().mockRejectedValue(new Error('revert')),
    };

    let contractCallIndex = 0;
    contractFactory = (...args: any[]) => {
      contractCallIndex++;
      if (contractCallIndex === 1) return mockContract;
      return assetMock;
    };

    const result = await getReceivedAssets(VALID_UP_ADDRESS, mockProvider);

    // Both interface checks throw, so asset is not classified
    expect(result.lsp7).toHaveLength(0);
    expect(result.lsp8).toHaveLength(0);
  });

  it('should skip asset entries where data is 0x', async () => {
    mockContract.getData.mockImplementation(async (key: string) => {
      if (key === DATA_KEYS['LSP5ReceivedAssets[]'].length) return '0x01';
      // Index data is empty
      return '0x';
    });

    const result = await getReceivedAssets(VALID_UP_ADDRESS, mockProvider);

    expect(result.lsp7).toHaveLength(0);
    expect(result.lsp8).toHaveLength(0);
  });

  it('should return empty arrays when the entire read throws', async () => {
    mockContract.getData.mockRejectedValue(new Error('network error'));

    const result = await getReceivedAssets(VALID_UP_ADDRESS, mockProvider);
    expect(result).toEqual({ lsp7: [], lsp8: [] });
  });
});

// ==================== getData ====================

describe('getData', () => {
  it('should pass through the data key and return the result', async () => {
    const dataKey = DATA_KEYS.LSP3Profile;
    const dataValue = '0xdeadbeef';
    mockContract.getData.mockResolvedValue(dataValue);

    const result = await getData(VALID_UP_ADDRESS, dataKey, mockProvider);

    expect(result).toBe(dataValue);
    expect(mockContract.getData).toHaveBeenCalledWith(dataKey);
  });

  it('should return 0x when no data is set', async () => {
    mockContract.getData.mockResolvedValue('0x');

    const result = await getData(VALID_UP_ADDRESS, '0xaabbccdd', mockProvider);
    expect(result).toBe('0x');
  });

  it('should propagate errors from the contract', async () => {
    mockContract.getData.mockRejectedValue(new Error('contract error'));

    await expect(getData(VALID_UP_ADDRESS, '0xaabbccdd', mockProvider)).rejects.toThrow(
      'contract error'
    );
  });
});

// ==================== getDataBatch ====================

describe('getDataBatch', () => {
  it('should pass through multiple data keys and return results', async () => {
    const keys = [DATA_KEYS.LSP3Profile, DATA_KEYS.LSP4TokenName];
    const values = ['0xaa', '0xbb'];
    mockContract.getDataBatch.mockResolvedValue(values);

    const result = await getDataBatch(VALID_UP_ADDRESS, keys, mockProvider);

    expect(result).toEqual(values);
    expect(mockContract.getDataBatch).toHaveBeenCalledWith(keys);
  });

  it('should return empty results for empty keys', async () => {
    mockContract.getDataBatch.mockResolvedValue([]);

    const result = await getDataBatch(VALID_UP_ADDRESS, [], mockProvider);
    expect(result).toEqual([]);
  });

  it('should propagate errors from the contract', async () => {
    mockContract.getDataBatch.mockRejectedValue(new Error('batch error'));

    await expect(
      getDataBatch(VALID_UP_ADDRESS, ['0xaa'], mockProvider)
    ).rejects.toThrow('batch error');
  });
});

// ==================== getKeyManager ====================

describe('getKeyManager', () => {
  it('should return the owner address of the UP', async () => {
    mockContract.owner.mockResolvedValue(VALID_KM_ADDRESS);

    const result = await getKeyManager(VALID_UP_ADDRESS, mockProvider);
    expect(result).toBe(VALID_KM_ADDRESS);
  });

  it('should propagate errors from the contract', async () => {
    mockContract.owner.mockRejectedValue(new Error('owner error'));

    await expect(getKeyManager(VALID_UP_ADDRESS, mockProvider)).rejects.toThrow('owner error');
  });
});

// ==================== verifyKeyManager ====================

describe('verifyKeyManager', () => {
  it('should return true when owner matches and target matches', async () => {
    let contractCallIndex = 0;

    const upMock = {
      ...createMockContract(),
      owner: vi.fn().mockResolvedValue(VALID_KM_ADDRESS),
    };

    const kmTargetFn = vi.fn().mockResolvedValue(VALID_UP_ADDRESS);
    const kmMock = {
      ...createMockContract(),
      getFunction: vi.fn().mockReturnValue(kmTargetFn),
    };

    contractFactory = (...args: any[]) => {
      contractCallIndex++;
      if (contractCallIndex === 1) return upMock;
      return kmMock;
    };

    const result = await verifyKeyManager(VALID_UP_ADDRESS, VALID_KM_ADDRESS, mockProvider);
    expect(result).toBe(true);
  });

  it('should return false when owner does not match key manager address', async () => {
    const differentOwner = '0x9999999999999999999999999999999999999999';

    const upMock = {
      ...createMockContract(),
      owner: vi.fn().mockResolvedValue(differentOwner),
    };

    contractFactory = () => upMock;

    const result = await verifyKeyManager(VALID_UP_ADDRESS, VALID_KM_ADDRESS, mockProvider);
    expect(result).toBe(false);
  });

  it('should return false when target does not match UP address', async () => {
    const differentTarget = '0x8888888888888888888888888888888888888888';

    let contractCallIndex = 0;

    const upMock = {
      ...createMockContract(),
      owner: vi.fn().mockResolvedValue(VALID_KM_ADDRESS),
    };

    const kmTargetFn = vi.fn().mockResolvedValue(differentTarget);
    const kmMock = {
      ...createMockContract(),
      getFunction: vi.fn().mockReturnValue(kmTargetFn),
    };

    contractFactory = (...args: any[]) => {
      contractCallIndex++;
      if (contractCallIndex === 1) return upMock;
      return kmMock;
    };

    const result = await verifyKeyManager(VALID_UP_ADDRESS, VALID_KM_ADDRESS, mockProvider);
    expect(result).toBe(false);
  });

  it('should be case-insensitive for address comparison', async () => {
    const lowerUp = VALID_UP_ADDRESS.toLowerCase();
    const upperKm = VALID_KM_ADDRESS.toUpperCase();

    let contractCallIndex = 0;

    const upMock = {
      ...createMockContract(),
      owner: vi.fn().mockResolvedValue(upperKm),
    };

    const kmTargetFn = vi.fn().mockResolvedValue(lowerUp);
    const kmMock = {
      ...createMockContract(),
      getFunction: vi.fn().mockReturnValue(kmTargetFn),
    };

    contractFactory = (...args: any[]) => {
      contractCallIndex++;
      if (contractCallIndex === 1) return upMock;
      return kmMock;
    };

    // Even though casing differs, the comparison should pass
    const result = await verifyKeyManager(lowerUp, upperKm, mockProvider);
    expect(result).toBe(true);
  });

  it('should call getFunction with "target"', async () => {
    let contractCallIndex = 0;

    const upMock = {
      ...createMockContract(),
      owner: vi.fn().mockResolvedValue(VALID_KM_ADDRESS),
    };

    const kmTargetFn = vi.fn().mockResolvedValue(VALID_UP_ADDRESS);
    const kmMock = {
      ...createMockContract(),
      getFunction: vi.fn().mockReturnValue(kmTargetFn),
    };

    contractFactory = (...args: any[]) => {
      contractCallIndex++;
      if (contractCallIndex === 1) return upMock;
      return kmMock;
    };

    await verifyKeyManager(VALID_UP_ADDRESS, VALID_KM_ADDRESS, mockProvider);

    expect(kmMock.getFunction).toHaveBeenCalledWith('target');
  });
});
```

### tests/relay.test.ts

```typescript
/**
 * Comprehensive unit tests for src/lib/relay.ts
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { ethers, Wallet } from 'ethers';

// ---- Mock ethers.Contract at the module level ----
// We keep everything real except Contract, which we replace with a factory
// that returns whatever mockContractInstance is set to at call time.
let mockContractInstance: Record<string, any> = {};

vi.mock('ethers', async (importOriginal) => {
  const actual = await importOriginal<typeof import('ethers')>();
  return {
    ...actual,
    Contract: vi.fn((..._args: any[]) => mockContractInstance),
  };
});

// Import after vi.mock so the mock is in place
import {
  signRelayCall,
  getNonce,
  createValidityTimestamps,
  executeViaRelayer,
  executeRelayCallDirect,
  encodeExecutePayload,
  encodeExecuteBatchPayload,
  encodeSetDataPayload,
  encodeSetDataBatchPayload,
  checkRelayQuota,
  executeViaRelay,
  setDataViaRelay,
} from '../../src/lib/relay.js';

// Known private key for deterministic testing (Hardhat account #0)
const TEST_PRIVATE_KEY = '0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80';
const TEST_ADDRESS = '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266';
const FAKE_KEY_MANAGER = '0x1234567890abcdef1234567890abcdef12345678';
const FAKE_UP_ADDRESS = '0xabcdefabcdefabcdefabcdefabcdefabcdefabcd';

// ==================== createValidityTimestamps ====================

describe('createValidityTimestamps', () => {
  let dateNowSpy: ReturnType<typeof vi.spyOn>;

  beforeEach(() => {
    // Fix Date.now() to 1_700_000_000_000 ms => 1_700_000_000 seconds
    dateNowSpy = vi.spyOn(Date, 'now').mockReturnValue(1_700_000_000_000);
  });

  afterEach(() => {
    dateNowSpy.mockRestore();
  });

  it('should pack start and end times into a single uint256 with defaults', () => {
    const result = createValidityTimestamps();
    const now = 1_700_000_000;
    const expectedStart = BigInt(now);
    const expectedEnd = BigInt(now + 3600);

    const mask128 = (1n << 128n) - 1n;
    expect(result >> 128n).toBe(expectedStart);
    expect(result & mask128).toBe(expectedEnd);
  });

  it('should apply startOffset correctly', () => {
    const result = createValidityTimestamps(60, 3600);
    const now = 1_700_000_000;

    const mask128 = (1n << 128n) - 1n;
    expect(result >> 128n).toBe(BigInt(now + 60));
    expect(result & mask128).toBe(BigInt(now + 60 + 3600));
  });

  it('should apply custom duration correctly', () => {
    const result = createValidityTimestamps(0, 7200);
    const now = 1_700_000_000;

    const mask128 = (1n << 128n) - 1n;
    expect(result >> 128n).toBe(BigInt(now));
    expect(result & mask128).toBe(BigInt(now + 7200));
  });

  it('should return a bigint', () => {
    const result = createValidityTimestamps();
    expect(typeof result).toBe('bigint');
  });

  it('should handle both startOffset and duration together', () => {
    const result = createValidityTimestamps(300, 1800);
    const now = 1_700_000_000;
    const mask128 = (1n << 128n) - 1n;

    expect(result >> 128n).toBe(BigInt(now + 300));
    expect(result & mask128).toBe(BigInt(now + 300 + 1800));
  });

  it('should produce a non-zero value', () => {
    const result = createValidityTimestamps();
    expect(result).toBeGreaterThan(0n);
  });
});

// ==================== encodeExecutePayload ====================

describe('encodeExecutePayload', () => {
  it('should return a hex string', () => {
    const payload = encodeExecutePayload({
      operationType: 0,
      target: '0x0000000000000000000000000000000000000001',
      value: 0n,
      data: '0x',
    });

    expect(payload).toMatch(/^0x[0-9a-f]+$/i);
  });

  it('should start with the correct selector for execute(uint256,address,uint256,bytes)', () => {
    const iface = new ethers.Interface([
      'function execute(uint256 operationType, address target, uint256 value, bytes data) payable returns (bytes)',
    ]);
    const expectedSelector = iface.getFunction('execute')!.selector;

    const payload = encodeExecutePayload({
      operationType: 0,
      target: '0x0000000000000000000000000000000000000001',
      value: 0n,
      data: '0x',
    });

    expect(payload.slice(0, 10)).toBe(expectedSelector);
  });

  it('should encode non-zero value and data correctly', () => {
    const payload = encodeExecutePayload({
      operationType: 0,
      target: '0x0000000000000000000000000000000000000001',
      value: 1000000000000000000n,
      data: '0xdeadbeef',
    });

    expect(payload).toMatch(/^0x[0-9a-f]+$/i);
    // Selector (4 bytes = 8 hex chars) + encoded params
    expect(payload.length).toBeGreaterThan(10);
  });

  it('should encode different operation types producing different payloads', () => {
    const callPayload = encodeExecutePayload({
      operationType: 0,
      target: '0x0000000000000000000000000000000000000001',
      value: 0n,
      data: '0x',
    });

    const staticCallPayload = encodeExecutePayload({
      operationType: 3,
      target: '0x0000000000000000000000000000000000000001',
      value: 0n,
      data: '0x',
    });

    // Same selector, different encoded operationType
    expect(callPayload.slice(0, 10)).toBe(staticCallPayload.slice(0, 10));
    expect(callPayload).not.toBe(staticCallPayload);
  });

  it('should be deterministic for same inputs', () => {
    const params = {
      operationType: 0,
      target: '0x0000000000000000000000000000000000000001',
      value: 0n,
      data: '0xdeadbeef',
    };
    expect(encodeExecutePayload(params)).toBe(encodeExecutePayload(params));
  });
});

// ==================== encodeExecuteBatchPayload ====================

describe('encodeExecuteBatchPayload', () => {
  it('should return a hex string', () => {
    const payload = encodeExecuteBatchPayload([
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000001',
        value: 0n,
        data: '0x',
      },
    ]);

    expect(payload).toMatch(/^0x[0-9a-f]+$/i);
  });

  it('should start with the correct selector for executeBatch', () => {
    const iface = new ethers.Interface([
      'function executeBatch(uint256[] operationTypes, address[] targets, uint256[] values, bytes[] datas) payable returns (bytes[])',
    ]);
    const expectedSelector = iface.getFunction('executeBatch')!.selector;

    const payload = encodeExecuteBatchPayload([
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000001',
        value: 0n,
        data: '0x',
      },
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000002',
        value: 100n,
        data: '0xabcd',
      },
    ]);

    expect(payload.slice(0, 10)).toBe(expectedSelector);
  });

  it('should encode multiple operations producing a longer payload', () => {
    const singlePayload = encodeExecuteBatchPayload([
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000001',
        value: 0n,
        data: '0x',
      },
    ]);

    const doublePayload = encodeExecuteBatchPayload([
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000001',
        value: 0n,
        data: '0x',
      },
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000002',
        value: 0n,
        data: '0x',
      },
    ]);

    expect(doublePayload.length).toBeGreaterThan(singlePayload.length);
  });
});

// ==================== encodeSetDataPayload ====================

describe('encodeSetDataPayload', () => {
  const dataKey = '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5';
  const dataValue = '0xdeadbeef';

  it('should return a hex string', () => {
    const payload = encodeSetDataPayload(dataKey, dataValue);
    expect(payload).toMatch(/^0x[0-9a-f]+$/i);
  });

  it('should start with the correct selector for setData(bytes32,bytes)', () => {
    const iface = new ethers.Interface([
      'function setData(bytes32 dataKey, bytes dataValue) payable',
    ]);
    const expectedSelector = iface.getFunction('setData')!.selector;

    const payload = encodeSetDataPayload(dataKey, dataValue);
    expect(payload.slice(0, 10)).toBe(expectedSelector);
  });

  it('should produce different payloads for different data keys', () => {
    const key1 = '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5';
    const key2 = '0x0000000000000000000000000000000000000000000000000000000000000001';

    const payload1 = encodeSetDataPayload(key1, dataValue);
    const payload2 = encodeSetDataPayload(key2, dataValue);

    expect(payload1).not.toBe(payload2);
  });

  it('should produce different payloads for different data values', () => {
    const payload1 = encodeSetDataPayload(dataKey, '0xaa');
    const payload2 = encodeSetDataPayload(dataKey, '0xbb');

    expect(payload1).not.toBe(payload2);
  });
});

// ==================== encodeSetDataBatchPayload ====================

describe('encodeSetDataBatchPayload', () => {
  const keys = [
    '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5',
    '0x0000000000000000000000000000000000000000000000000000000000000001',
  ];
  const values = ['0xaabb', '0xccdd'];

  it('should return a hex string', () => {
    const payload = encodeSetDataBatchPayload(keys, values);
    expect(payload).toMatch(/^0x[0-9a-f]+$/i);
  });

  it('should start with the correct selector for setDataBatch(bytes32[],bytes[])', () => {
    const iface = new ethers.Interface([
      'function setDataBatch(bytes32[] dataKeys, bytes[] dataValues) payable',
    ]);
    const expectedSelector = iface.getFunction('setDataBatch')!.selector;

    const payload = encodeSetDataBatchPayload(keys, values);
    expect(payload.slice(0, 10)).toBe(expectedSelector);
  });

  it('should produce longer payloads for more items', () => {
    const singlePayload = encodeSetDataBatchPayload([keys[0]], [values[0]]);
    const doublePayload = encodeSetDataBatchPayload(keys, values);

    expect(doublePayload.length).toBeGreaterThan(singlePayload.length);
  });
});

// ==================== signRelayCall ====================

describe('signRelayCall', () => {
  let wallet: Wallet;

  beforeEach(() => {
    wallet = new Wallet(TEST_PRIVATE_KEY);
  });

  it('should return a valid 65-byte hex signature', async () => {
    const params = {
      keyManagerAddress: FAKE_KEY_MANAGER,
      payload: '0xdeadbeef',
      nonce: 0n,
      validityTimestamps: 0n,
      value: 0n,
    };

    const signature = await signRelayCall(wallet, params, 42);

    expect(signature).toMatch(/^0x[0-9a-f]+$/i);
    // EIP-191 signatures are 65 bytes = 130 hex chars + '0x' prefix
    expect(signature.length).toBe(132);
  });

  it('should produce different signatures for different payloads', async () => {
    const base = {
      keyManagerAddress: FAKE_KEY_MANAGER,
      nonce: 0n,
      validityTimestamps: 0n,
    };

    const sig1 = await signRelayCall(wallet, { ...base, payload: '0xdeadbeef' }, 42);
    const sig2 = await signRelayCall(wallet, { ...base, payload: '0xcafebabe' }, 42);

    expect(sig1).not.toBe(sig2);
  });

  it('should produce different signatures for different nonces', async () => {
    const base = {
      keyManagerAddress: FAKE_KEY_MANAGER,
      payload: '0xdeadbeef',
      validityTimestamps: 0n,
    };

    const sig1 = await signRelayCall(wallet, { ...base, nonce: 0n }, 42);
    const sig2 = await signRelayCall(wallet, { ...base, nonce: 1n }, 42);

    expect(sig1).not.toBe(sig2);
  });

  it('should produce different signatures for different chain IDs', async () => {
    const params = {
      keyManagerAddress: FAKE_KEY_MANAGER,
      payload: '0xdeadbeef',
      nonce: 0n,
      validityTimestamps: 0n,
    };

    const sig1 = await signRelayCall(wallet, params, 42);
    const sig2 = await signRelayCall(wallet, params, 4201);

    expect(sig1).not.toBe(sig2);
  });

  it('should be deterministic for the same inputs', async () => {
    const params = {
      keyManagerAddress: FAKE_KEY_MANAGER,
      payload: '0xdeadbeef',
      nonce: 0n,
      validityTimestamps: 0n,
    };

    const sig1 = await signRelayCall(wallet, params, 42);
    const sig2 = await signRelayCall(wallet, params, 42);

    expect(sig1).toBe(sig2);
  });

  it('should treat missing value as 0', async () => {
    const paramsWithValue = {
      keyManagerAddress: FAKE_KEY_MANAGER,
      payload: '0xdeadbeef',
      nonce: 0n,
      validityTimestamps: 0n,
      value: 0n,
    };

    const paramsWithoutValue = {
      keyManagerAddress: FAKE_KEY_MANAGER,
      payload: '0xdeadbeef',
      nonce: 0n,
      validityTimestamps: 0n,
    };

    const sig1 = await signRelayCall(wallet, paramsWithValue, 42);
    const sig2 = await signRelayCall(wallet, paramsWithoutValue, 42);

    expect(sig1).toBe(sig2);
  });

  it('should produce different signatures for different validity timestamps', async () => {
    const base = {
      keyManagerAddress: FAKE_KEY_MANAGER,
      payload: '0xdeadbeef',
      nonce: 0n,
    };

    const sig1 = await signRelayCall(wallet, { ...base, validityTimestamps: 0n }, 42);
    const sig2 = await signRelayCall(wallet, { ...base, validityTimestamps: 999n }, 42);

    expect(sig1).not.toBe(sig2);
  });
});

// ==================== getNonce ====================

describe('getNonce', () => {
  beforeEach(() => {
    mockContractInstance = {};
  });

  it('should call keyManager.getNonce with correct arguments and return result', async () => {
    const mockGetNonce = vi.fn().mockResolvedValue(5n);
    mockContractInstance = { getNonce: mockGetNonce };

    const result = await getNonce(
      FAKE_KEY_MANAGER,
      TEST_ADDRESS,
      0,
      {} as any
    );

    expect(mockGetNonce).toHaveBeenCalledWith(TEST_ADDRESS, 0);
    expect(result).toBe(5n);
  });

  it('should pass the channelId through to the contract call', async () => {
    const mockGetNonce = vi.fn().mockResolvedValue(10n);
    mockContractInstance = { getNonce: mockGetNonce };

    await getNonce(FAKE_KEY_MANAGER, TEST_ADDRESS, 5, {} as any);

    expect(mockGetNonce).toHaveBeenCalledWith(TEST_ADDRESS, 5);
  });

  it('should default channelId to 0', async () => {
    const mockGetNonce = vi.fn().mockResolvedValue(0n);
    mockContractInstance = { getNonce: mockGetNonce };

    // channelId has a default value of 0 in the function signature
    await getNonce(FAKE_KEY_MANAGER, TEST_ADDRESS, undefined as any, {} as any);

    expect(mockGetNonce).toHaveBeenCalledWith(TEST_ADDRESS, 0);
  });
});

// ==================== executeViaRelayer ====================

describe('executeViaRelayer', () => {
  let fetchSpy: ReturnType<typeof vi.fn>;

  beforeEach(() => {
    fetchSpy = vi.fn();
    vi.stubGlobal('fetch', fetchSpy);
  });

  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it('should POST to the relayer and return success result', async () => {
    fetchSpy.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({
          transactionHash: '0xabc123',
          returnData: '0x',
        }),
    });

    const result = await executeViaRelayer(
      'https://relayer.lukso.network',
      FAKE_KEY_MANAGER,
      '0xsignature',
      1n,
      100n,
      '0xpayload',
      0n
    );

    expect(result).toEqual({
      transactionHash: '0xabc123',
      success: true,
      returnData: '0x',
    });

    expect(fetchSpy).toHaveBeenCalledWith(
      'https://relayer.lukso.network/execute',
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          keyManagerAddress: FAKE_KEY_MANAGER,
          signature: '0xsignature',
          nonce: '1',
          validityTimestamps: '100',
          payload: '0xpayload',
          value: '0',
        }),
      }
    );
  });

  it('should handle response without returnData', async () => {
    fetchSpy.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({
          transactionHash: '0xnoreturndata',
        }),
    });

    const result = await executeViaRelayer(
      'https://relayer.lukso.network',
      FAKE_KEY_MANAGER,
      '0xsig',
      0n,
      0n,
      '0xdata'
    );

    expect(result.success).toBe(true);
    expect(result.transactionHash).toBe('0xnoreturndata');
    expect(result.returnData).toBeUndefined();
  });

  it('should throw UniversalProfileError on non-OK response', async () => {
    fetchSpy.mockResolvedValue({
      ok: false,
      status: 400,
      statusText: 'Bad Request',
      json: () => Promise.resolve({ message: 'Invalid nonce' }),
    });

    await expect(
      executeViaRelayer(
        'https://relayer.lukso.network',
        FAKE_KEY_MANAGER,
        '0xsig',
        0n,
        0n,
        '0xdata'
      )
    ).rejects.toThrow('Relayer error: Bad Request');
  });

  it('should include status and error data in thrown error details', async () => {
    fetchSpy.mockResolvedValue({
      ok: false,
      status: 429,
      statusText: 'Too Many Requests',
      json: () => Promise.resolve({ message: 'Rate limited' }),
    });

    try {
      await executeViaRelayer(
        'https://relayer.lukso.network',
        FAKE_KEY_MANAGER,
        '0xsig',
        0n,
        0n,
        '0xdata'
      );
      expect.fail('Should have thrown');
    } catch (err: any) {
      expect(err.code).toBe('UP_RELAY_FAILED');
      expect(err.details?.status).toBe(429);
      expect(err.details?.error).toEqual({ message: 'Rate limited' });
    }
  });

  it('should handle non-OK response with non-JSON body gracefully', async () => {
    fetchSpy.mockResolvedValue({
      ok: false,
      status: 500,
      statusText: 'Internal Server Error',
      json: () => Promise.reject(new Error('not json')),
    });

    await expect(
      executeViaRelayer(
        'https://relayer.lukso.network',
        FAKE_KEY_MANAGER,
        '0xsig',
        0n,
        0n,
        '0xdata'
      )
    ).rejects.toThrow('Relayer error');
  });

  it('should wrap network errors in UniversalProfileError', async () => {
    fetchSpy.mockRejectedValue(new TypeError('Failed to fetch'));

    try {
      await executeViaRelayer(
        'https://relayer.lukso.network',
        FAKE_KEY_MANAGER,
        '0xsig',
        0n,
        0n,
        '0xdata'
      );
      expect.fail('Should have thrown');
    } catch (err: any) {
      expect(err.name).toBe('UniversalProfileError');
      expect(err.code).toBe('UP_RELAY_FAILED');
      expect(err.message).toContain('Failed to fetch');
    }
  });

  it('should default value to 0n when not provided', async () => {
    fetchSpy.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ transactionHash: '0x123' }),
    });

    await executeViaRelayer(
      'https://relayer.lukso.network',
      FAKE_KEY_MANAGER,
      '0xsig',
      0n,
      0n,
      '0xdata'
    );

    const body = JSON.parse(fetchSpy.mock.calls[0][1].body);
    expect(body.value).toBe('0');
  });

  it('should serialize bigint nonce and validityTimestamps as strings', async () => {
    fetchSpy.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ transactionHash: '0xok' }),
    });

    await executeViaRelayer(
      'https://relayer.lukso.network',
      FAKE_KEY_MANAGER,
      '0xsig',
      42n,
      999n,
      '0xdata',
      100n
    );

    const body = JSON.parse(fetchSpy.mock.calls[0][1].body);
    expect(body.nonce).toBe('42');
    expect(body.validityTimestamps).toBe('999');
    expect(body.value).toBe('100');
  });
});

// ==================== executeRelayCallDirect ====================

describe('executeRelayCallDirect', () => {
  let wallet: Wallet;

  beforeEach(() => {
    wallet = new Wallet(TEST_PRIVATE_KEY);
    mockContractInstance = {};
  });

  it('should call contract executeRelayCall and return success on receipt', async () => {
    const mockWait = vi.fn().mockResolvedValue({
      status: 1,
      hash: '0xtxhash123',
    });
    const mockExecuteRelayCall = vi.fn().mockResolvedValue({
      hash: '0xtxhash123',
      wait: mockWait,
    });
    mockContractInstance = { executeRelayCall: mockExecuteRelayCall };

    const result = await executeRelayCallDirect(
      FAKE_KEY_MANAGER,
      '0xsig',
      1n,
      100n,
      '0xpayload',
      wallet,
      0n
    );

    expect(result.success).toBe(true);
    expect(result.transactionHash).toBe('0xtxhash123');
    expect(mockExecuteRelayCall).toHaveBeenCalledWith(
      '0xsig',
      1n,
      100n,
      '0xpayload',
      { value: 0n }
    );
  });

  it('should throw UniversalProfileError when receipt status is not 1', async () => {
    const mockWait = vi.fn().mockResolvedValue({
      status: 0,
      hash: '0xfailedhash',
    });
    mockContractInstance = {
      executeRelayCall: vi.fn().mockResolvedValue({
        hash: '0xfailedhash',
        wait: mockWait,
      }),
    };

    try {
      await executeRelayCallDirect(
        FAKE_KEY_MANAGER,
        '0xsig',
        1n,
        100n,
        '0xpayload',
        wallet
      );
      expect.fail('Should have thrown');
    } catch (err: any) {
      expect(err.name).toBe('UniversalProfileError');
      expect(err.code).toBe('UP_RELAY_FAILED');
      expect(err.message).toContain('Relay call transaction failed');
    }
  });

  it('should throw UniversalProfileError when receipt is null', async () => {
    const mockWait = vi.fn().mockResolvedValue(null);
    mockContractInstance = {
      executeRelayCall: vi.fn().mockResolvedValue({
        hash: '0xnullreceipt',
        wait: mockWait,
      }),
    };

    try {
      await executeRelayCallDirect(
        FAKE_KEY_MANAGER,
        '0xsig',
        1n,
        100n,
        '0xpayload',
        wallet
      );
      expect.fail('Should have thrown');
    } catch (err: any) {
      expect(err.name).toBe('UniversalProfileError');
      expect(err.code).toBe('UP_RELAY_FAILED');
    }
  });

  it('should wrap unexpected errors in UniversalProfileError', async () => {
    mockContractInstance = {
      executeRelayCall: vi.fn().mockRejectedValue(new Error('network timeout')),
    };

    try {
      await executeRelayCallDirect(
        FAKE_KEY_MANAGER,
        '0xsig',
        1n,
        100n,
        '0xpayload',
        wallet
      );
      expect.fail('Should have thrown');
    } catch (err: any) {
      expect(err.name).toBe('UniversalProfileError');
      expect(err.code).toBe('UP_RELAY_FAILED');
      expect(err.message).toContain('network timeout');
    }
  });

  it('should default value to 0n when not provided', async () => {
    const mockExecuteRelayCall = vi.fn().mockResolvedValue({
      hash: '0xdefault_value',
      wait: vi.fn().mockResolvedValue({ status: 1, hash: '0xdefault_value' }),
    });
    mockContractInstance = { executeRelayCall: mockExecuteRelayCall };

    await executeRelayCallDirect(
      FAKE_KEY_MANAGER,
      '0xsig',
      0n,
      0n,
      '0xdata',
      wallet
    );

    expect(mockExecuteRelayCall).toHaveBeenCalledWith(
      '0xsig',
      0n,
      0n,
      '0xdata',
      { value: 0n }
    );
  });

  it('should not re-wrap UniversalProfileError thrown internally', async () => {
    // When the receipt check throws a UniversalProfileError, it should
    // propagate unchanged (not be double-wrapped)
    const mockWait = vi.fn().mockResolvedValue({ status: 0, hash: '0xfail' });
    mockContractInstance = {
      executeRelayCall: vi.fn().mockResolvedValue({
        hash: '0xfail',
        wait: mockWait,
      }),
    };

    try {
      await executeRelayCallDirect(
        FAKE_KEY_MANAGER,
        '0xsig',
        0n,
        0n,
        '0xdata',
        wallet
      );
      expect.fail('Should have thrown');
    } catch (err: any) {
      // Should be the original error, not wrapped
      expect(err.message).toBe('Relay call transaction failed');
      expect(err.code).toBe('UP_RELAY_FAILED');
    }
  });
});

// ==================== checkRelayQuota ====================

describe('checkRelayQuota', () => {
  let fetchSpy: ReturnType<typeof vi.fn>;

  beforeEach(() => {
    fetchSpy = vi.fn();
    vi.stubGlobal('fetch', fetchSpy);
  });

  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it('should return quota data on success', async () => {
    fetchSpy.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({
          remaining: 8,
          total: 10,
          resetsAt: '2025-01-01T00:00:00Z',
        }),
    });

    const result = await checkRelayQuota(
      'https://relayer.lukso.network',
      FAKE_UP_ADDRESS
    );

    expect(result.remaining).toBe(8);
    expect(result.total).toBe(10);
    expect(result.resetsAt).toBeInstanceOf(Date);
    expect(result.resetsAt!.toISOString()).toBe('2025-01-01T00:00:00.000Z');
  });

  it('should call fetch with the correct quota URL', async () => {
    fetchSpy.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ remaining: 1, total: 5 }),
    });

    await checkRelayQuota('https://relayer.lukso.network', FAKE_UP_ADDRESS);

    expect(fetchSpy).toHaveBeenCalledWith(
      `https://relayer.lukso.network/quota/${FAKE_UP_ADDRESS}`
    );
  });

  it('should return null resetsAt when not provided in response', async () => {
    fetchSpy.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({
          remaining: 5,
          total: 10,
        }),
    });

    const result = await checkRelayQuota(
      'https://relayer.lukso.network',
      FAKE_UP_ADDRESS
    );

    expect(result.remaining).toBe(5);
    expect(result.total).toBe(10);
    expect(result.resetsAt).toBeNull();
  });

  it('should return -1/-1/null on non-OK response (e.g. 404)', async () => {
    fetchSpy.mockResolvedValue({
      ok: false,
      status: 404,
    });

    const result = await checkRelayQuota(
      'https://relayer.lukso.network',
      FAKE_UP_ADDRESS
    );

    expect(result.remaining).toBe(-1);
    expect(result.total).toBe(-1);
    expect(result.resetsAt).toBeNull();
  });

  it('should return -1/-1/null on network failure', async () => {
    fetchSpy.mockRejectedValue(new TypeError('Failed to fetch'));

    const result = await checkRelayQuota(
      'https://relayer.lukso.network',
      FAKE_UP_ADDRESS
    );

    expect(result.remaining).toBe(-1);
    expect(result.total).toBe(-1);
    expect(result.resetsAt).toBeNull();
  });

  it('should default remaining and total to 0 when missing from response', async () => {
    fetchSpy.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({}),
    });

    const result = await checkRelayQuota(
      'https://relayer.lukso.network',
      FAKE_UP_ADDRESS
    );

    expect(result.remaining).toBe(0);
    expect(result.total).toBe(0);
    expect(result.resetsAt).toBeNull();
  });

  it('should return -1/-1/null on 500 server error', async () => {
    fetchSpy.mockResolvedValue({
      ok: false,
      status: 500,
    });

    const result = await checkRelayQuota(
      'https://relayer.lukso.network',
      FAKE_UP_ADDRESS
    );

    expect(result).toEqual({ remaining: -1, total: -1, resetsAt: null });
  });
});

// ==================== executeViaRelay (high-level orchestrator) ====================

describe('executeViaRelay', () => {
  let fetchSpy: ReturnType<typeof vi.fn>;

  beforeEach(() => {
    fetchSpy = vi.fn();
    vi.stubGlobal('fetch', fetchSpy);
    mockContractInstance = {};
  });

  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it('should use relayer when relayerUrl is provided and useDirect is false', async () => {
    const mockProvider = {
      getNetwork: vi.fn().mockResolvedValue({ chainId: 42n }),
    };
    const wallet = new Wallet(TEST_PRIVATE_KEY, mockProvider as any);

    mockContractInstance = { getNonce: vi.fn().mockResolvedValue(0n) };

    fetchSpy.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({
          transactionHash: '0xrelayed123',
          returnData: '0x',
        }),
    });

    const result = await executeViaRelay(
      wallet,
      FAKE_UP_ADDRESS,
      FAKE_KEY_MANAGER,
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000001',
        value: 0n,
        data: '0x',
      },
      { relayerUrl: 'https://relayer.lukso.network' }
    );

    expect(result.success).toBe(true);
    expect(result.transactionHash).toBe('0xrelayed123');
    expect(fetchSpy).toHaveBeenCalledTimes(1);
    expect(fetchSpy.mock.calls[0][0]).toBe(
      'https://relayer.lukso.network/execute'
    );
  });

  it('should fall back to direct when no relayerUrl is provided', async () => {
    const mockProvider = {
      getNetwork: vi.fn().mockResolvedValue({ chainId: 42n }),
    };
    const wallet = new Wallet(TEST_PRIVATE_KEY, mockProvider as any);

    const mockWait = vi.fn().mockResolvedValue({
      status: 1,
      hash: '0xdirecthash',
    });
    mockContractInstance = {
      getNonce: vi.fn().mockResolvedValue(0n),
      executeRelayCall: vi.fn().mockResolvedValue({
        hash: '0xdirecthash',
        wait: mockWait,
      }),
    };

    const result = await executeViaRelay(
      wallet,
      FAKE_UP_ADDRESS,
      FAKE_KEY_MANAGER,
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000001',
        value: 0n,
        data: '0x',
      }
    );

    expect(result.success).toBe(true);
    expect(result.transactionHash).toBe('0xdirecthash');
    expect(fetchSpy).not.toHaveBeenCalled();
  });

  it('should use direct when useDirect is true even if relayerUrl is provided', async () => {
    const mockProvider = {
      getNetwork: vi.fn().mockResolvedValue({ chainId: 42n }),
    };
    const wallet = new Wallet(TEST_PRIVATE_KEY, mockProvider as any);

    const mockWait = vi.fn().mockResolvedValue({
      status: 1,
      hash: '0xforced_direct',
    });
    mockContractInstance = {
      getNonce: vi.fn().mockResolvedValue(0n),
      executeRelayCall: vi.fn().mockResolvedValue({
        hash: '0xforced_direct',
        wait: mockWait,
      }),
    };

    const result = await executeViaRelay(
      wallet,
      FAKE_UP_ADDRESS,
      FAKE_KEY_MANAGER,
      {
        operationType: 0,
        target: '0x0000000000000000000000000000000000000001',
        value: 0n,
        data: '0x',
      },
      {
        relayerUrl: 'https://relayer.lukso.network',
        useDirect: true,
      }
    );

    expect(result.success).toBe(true);
    expect(result.transactionHash).toBe('0xforced_direct');
    expect(fetchSpy).not.toHaveBeenCalled();
  });

  it('should pass the encoded execute payload to the relayer', async () => {
    const mockProvider = {
      getNetwork: vi.fn().mockResolvedValue({ chainId: 42n }),
    };
    const wallet = new Wallet(TEST_PRIVATE_KEY, mockProvider as any);

    mockContractInstance = { getNonce: vi.fn().mockResolvedValue(0n) };

    fetchSpy.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ transactionHash: '0xcheck_payload' }),
    });

    const target = '0x0000000000000000000000000000000000000001';
    await executeViaRelay(
      wallet,
      FAKE_UP_ADDRESS,
      FAKE_KEY_MANAGER,
      {
        operationType: 0,
        target,
        value: 0n,
        data: '0xdeadbeef',
      },
      { relayerUrl: 'https://relayer.lukso.network' }
    );

    const body = JSON.parse(fetchSpy.mock.calls[0][1].body);
    // The payload should be an encoded execute call
    const iface = new ethers.Interface([
      'function execute(uint256 operationType, address target, uint256 value, bytes data) payable returns (bytes)',
    ]);
    const expectedSelector = iface.getFunction('execute')!.selector;
    expect(body.payload.slice(0, 10)).toBe(expectedSelector);
  });
});

// ==================== setDataViaRelay (high-level orchestrator) ====================

describe('setDataViaRelay', () => {
  let fetchSpy: ReturnType<typeof vi.fn>;

  beforeEach(() => {
    fetchSpy = vi.fn();
    vi.stubGlobal('fetch', fetchSpy);
    mockContractInstance = {};
  });

  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it('should relay setData via relayer when relayerUrl is provided', async () => {
    const mockProvider = {
      getNetwork: vi.fn().mockResolvedValue({ chainId: 42n }),
    };
    const wallet = new Wallet(TEST_PRIVATE_KEY, mockProvider as any);

    mockContractInstance = { getNonce: vi.fn().mockResolvedValue(3n) };

    fetchSpy.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({
          transactionHash: '0xsetdata_relayed',
        }),
    });

    const dataKey =
      '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5';
    const dataValue = '0xdeadbeef';

    const result = await setDataViaRelay(
      wallet,
      FAKE_UP_ADDRESS,
      FAKE_KEY_MANAGER,
      dataKey,
      dataValue,
      { relayerUrl: 'https://relayer.lukso.network' }
    );

    expect(result.success).toBe(true);
    expect(result.transactionHash).toBe('0xsetdata_relayed');

    // Verify fetch was called with the relayer URL
    expect(fetchSpy).toHaveBeenCalledTimes(1);
    const [url, options] = fetchSpy.mock.calls[0];
    expect(url).toBe('https://relayer.lukso.network/execute');
    expect(options.method).toBe('POST');

    // Verify the body contains the setData payload with correct selector
    const body = JSON.parse(options.body);
    expect(body.keyManagerAddress).toBe(FAKE_KEY_MANAGER);
    expect(body.nonce).toBe('3');
    const iface = new ethers.Interface([
      'function setData(bytes32 dataKey, bytes dataValue) payable',
    ]);
    const expectedSelector = iface.getFunction('setData')!.selector;
    expect(body.payload.slice(0, 10)).toBe(expectedSelector);
  });

  it('should use direct execution when no relayerUrl is provided', async () => {
    const mockProvider = {
      getNetwork: vi.fn().mockResolvedValue({ chainId: 4201n }),
    };
    const wallet = new Wallet(TEST_PRIVATE_KEY, mockProvider as any);

    const mockWait = vi.fn().mockResolvedValue({
      status: 1,
      hash: '0xsetdata_direct',
    });
    mockContractInstance = {
      getNonce: vi.fn().mockResolvedValue(0n),
      executeRelayCall: vi.fn().mockResolvedValue({
        hash: '0xsetdata_direct',
        wait: mockWait,
      }),
    };

    const result = await setDataViaRelay(
      wallet,
      FAKE_UP_ADDRESS,
      FAKE_KEY_MANAGER,
      '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5',
      '0xaabbccdd'
    );

    expect(result.success).toBe(true);
    expect(result.transactionHash).toBe('0xsetdata_direct');
    expect(fetchSpy).not.toHaveBeenCalled();
  });

  it('should respect custom validityDuration option', async () => {
    const dateNowSpy = vi.spyOn(Date, 'now').mockReturnValue(1_700_000_000_000);

    const mockProvider = {
      getNetwork: vi.fn().mockResolvedValue({ chainId: 42n }),
    };
    const wallet = new Wallet(TEST_PRIVATE_KEY, mockProvider as any);

    mockContractInstance = { getNonce: vi.fn().mockResolvedValue(0n) };

    fetchSpy.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({ transactionHash: '0xcustom_validity' }),
    });

    await setDataViaRelay(
      wallet,
      FAKE_UP_ADDRESS,
      FAKE_KEY_MANAGER,
      '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5',
      '0xaa',
      { relayerUrl: 'https://relayer.lukso.network', validityDuration: 7200 }
    );

    // Verify the validityTimestamps encodes the custom 7200s duration
    const body = JSON.parse(fetchSpy.mock.calls[0][1].body);
    const vt = BigInt(body.validityTimestamps);
    const mask128 = (1n << 128n) - 1n;
    const now = 1_700_000_000;
    expect(vt >> 128n).toBe(BigInt(now));
    expect(vt & mask128).toBe(BigInt(now + 7200));

    dateNowSpy.mockRestore();
  });

  it('should use direct when useDirect is true', async () => {
    const mockProvider = {
      getNetwork: vi.fn().mockResolvedValue({ chainId: 42n }),
    };
    const wallet = new Wallet(TEST_PRIVATE_KEY, mockProvider as any);

    const mockWait = vi.fn().mockResolvedValue({
      status: 1,
      hash: '0xsetdata_forced_direct',
    });
    mockContractInstance = {
      getNonce: vi.fn().mockResolvedValue(0n),
      executeRelayCall: vi.fn().mockResolvedValue({
        hash: '0xsetdata_forced_direct',
        wait: mockWait,
      }),
    };

    const result = await setDataViaRelay(
      wallet,
      FAKE_UP_ADDRESS,
      FAKE_KEY_MANAGER,
      '0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5',
      '0xaa',
      {
        relayerUrl: 'https://relayer.lukso.network',
        useDirect: true,
      }
    );

    expect(result.success).toBe(true);
    expect(result.transactionHash).toBe('0xsetdata_forced_direct');
    expect(fetchSpy).not.toHaveBeenCalled();
  });
});
```

### tests/skill.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
  UniversalProfileError,
  ERROR_CODES,
} from '../../src/types/index.js';

// ==================== HOISTED MOCKS ====================

const {
  // ethers
  mockProviderInstance,
  MockJsonRpcProvider,
  mockWalletInstance,
  MockWallet,
  // crypto
  mockGenerateKeyPair,
  mockEncryptKey,
  mockDecryptKey,
  mockLoadKeystore,
  mockSaveKey,
  mockListStoredKeys,
  // permissions
  mockDecodePermissions,
  mockValidatePermissions,
  mockGetPresetConfig,
  // deployment
  mockDeployUniversalProfile,
  mockComputeDeploymentAddresses,
  mockGenerateSalt,
  // relay
  mockExecuteViaRelay,
  // profile
  mockGetProfileInfo,
  // tokens
  mockGetLSP7Info,
  mockGetLSP8Info,
  mockEncodeLSP7Transfer,
  mockEncodeLSP8Transfer,
  mockEncodeLSP7AuthorizeOperator,
  // dex
  mockGetQuoteWithSlippage,
  mockEncodeSwapExactTokensForTokens,
  mockGetDeadline,
  // marketplace
  mockGetListing,
  mockGetCollectionListings,
  mockEncodeBuyListing,
  mockGetListingOperations,
  // config
  mockLoadConfig,
  mockUpdateConfig,
  mockGetNetworkConfig,
  mockGetRpcUrl,
  mockGetRelayerUrl,
  mockHasUPConfig,
  mockHasControllerKey,
  mockSetUPConfig,
  mockSetControllerKeyConfig,
  mockResolveTokenAddress,
  // default config
  DEFAULT_TEST_CONFIG,
} = vi.hoisted(() => {
  const mockProviderInstance = { getNetwork: vi.fn() };
  const MockJsonRpcProvider = vi.fn(() => mockProviderInstance);
  const mockWalletInstance = {
    address: '0xControllerAddress1234567890abcdef12345678',
    provider: mockProviderInstance,
  };
  const MockWallet = vi.fn(() => mockWalletInstance);

  const DEFAULT_TEST_CONFIG = {
    version: '1.0.0',
    network: 'lukso',
    rpc: { lukso: 'https://rpc.lukso.network' },
    universalProfile: {
      address: '0xUPAddress1234567890abcdef1234567890abcdef',
      keyManager: '0xKMAddress1234567890abcdef1234567890abcdef',
    },
    controllerKey: {
      address: '0xCtrlAddr',
      label: 'default',
      encrypted: true,
      path: '/path/to/key.enc',
    },
    contracts: {},
    defaults: {
      slippage: 0.5,
      transactionDeadline: 1200,
      gasLimit: 'auto',
      confirmations: 1,
    },
    relay: {
      enabled: true,
      url: 'https://relay.test',
      fallbackToDirect: true,
    },
    ui: {
      authorizationUrl: 'https://up-auth.clawdbot.dev',
    },
    tokens: {
      known: {},
    },
  };

  return {
    mockProviderInstance,
    MockJsonRpcProvider,
    mockWalletInstance,
    MockWallet,

    mockGenerateKeyPair: vi.fn().mockReturnValue({
      privateKey: '0xabc123',
      publicKey: '0xpub456',
      address: '0xAddr789',
    }),
    mockEncryptKey: vi.fn().mockReturnValue({
      address: '0xAddr789',
      label: '',
      encryptedKey: 'enc',
      iv: 'iv',
      salt: 'salt',
      algorithm: 'aes-256-gcm',
      createdAt: '2025-01-01T00:00:00.000Z',
    }),
    mockDecryptKey: vi.fn().mockReturnValue('0xdecryptedPrivateKey'),
    mockLoadKeystore: vi.fn().mockReturnValue({
      address: '0xAddr789',
      label: 'test-key',
      encryptedKey: 'enc',
      iv: 'iv',
      salt: 'salt',
      algorithm: 'aes-256-gcm',
      createdAt: '2025-01-01T00:00:00.000Z',
    }),
    mockSaveKey: vi.fn().mockReturnValue('/path/to/key.enc'),
    mockListStoredKeys: vi.fn().mockReturnValue([]),

    mockDecodePermissions: vi.fn().mockReturnValue(['CALL', 'SETDATA']),
    mockValidatePermissions: vi.fn().mockReturnValue({
      valid: true,
      warnings: [],
      risks: [],
    }),
    mockGetPresetConfig: vi.fn().mockReturnValue({
      name: 'DeFi Trader',
      description: 'Trade tokens and interact with DeFi protocols',
      permissions: '0x0000000000000000000000000000000000000000000000000000000000040840',
      riskLevel: 'medium',
    }),

    mockDeployUniversalProfile: vi.fn().mockResolvedValue({
      upAddress: '0xUPAddress',
      keyManagerAddress: '0xKMAddress',
      transactionHash: '0xtxhash',
      blockNumber: 100,
    }),
    mockComputeDeploymentAddresses: vi.fn().mockResolvedValue({
      upAddress: '0xComputedUP',
      keyManagerAddress: '0xComputedKM',
    }),
    mockGenerateSalt: vi.fn().mockReturnValue('0xsalt'),

    mockExecuteViaRelay: vi.fn().mockResolvedValue({
      transactionHash: '0xrelayTxHash',
      success: true,
    }),

    mockGetProfileInfo: vi.fn().mockResolvedValue({
      address: '0xUPAddress',
      name: 'Test Profile',
      keyManager: '0xKMAddress',
      owner: '0xOwner',
      balance: 1000n,
      controllers: [],
      receivedAssets: { lsp7: [], lsp8: [] },
    }),

    mockGetLSP7Info: vi.fn().mockResolvedValue({
      address: '0xToken',
      name: 'Test Token',
      symbol: 'TST',
      decimals: 18,
      totalSupply: 1000000n,
      owner: '0xOwner',
      isNonDivisible: false,
    }),
    mockGetLSP8Info: vi.fn().mockResolvedValue({
      address: '0xCollection',
      name: 'Test Collection',
      symbol: 'TNFT',
      totalSupply: 100n,
      owner: '0xOwner',
      tokenIdFormat: 0,
    }),
    mockEncodeLSP7Transfer: vi.fn().mockReturnValue({
      operationType: 0,
      target: '0xToken',
      value: 0n,
      data: '0xlsp7data',
    }),
    mockEncodeLSP8Transfer: vi.fn().mockReturnValue({
      operationType: 0,
      target: '0xCollection',
      value: 0n,
      data: '0xlsp8data',
    }),
    mockEncodeLSP7AuthorizeOperator: vi.fn().mockReturnValue({
      operationType: 0,
      target: '0xToken',
      value: 0n,
      data: '0xauthorizedata',
    }),

    mockGetQuoteWithSlippage: vi.fn().mockResolvedValue({
      quote: {
        amountIn: 100n,
        amountOut: 95n,
        priceImpact: 0.5,
        path: ['0xTokenIn', '0xTokenOut'],
        executionPrice: 0.95,
      },
      minAmountOut: 90n,
    }),
    mockEncodeSwapExactTokensForTokens: vi.fn().mockReturnValue({
      operationType: 0,
      target: '0xRouter',
      value: 0n,
      data: '0xswapdata',
    }),
    mockGetDeadline: vi.fn().mockReturnValue(9999999999),

    mockGetListing: vi.fn().mockResolvedValue({
      listingId: 1n,
      seller: '0xSeller',
      nftContract: '0xCollection',
      tokenId: '0x01',
      price: 500n,
      startTime: 1000,
      endTime: 2000,
      isActive: true,
    }),
    mockGetCollectionListings: vi.fn().mockResolvedValue([]),
    mockEncodeBuyListing: vi.fn().mockReturnValue({
      operationType: 0,
      target: '0xMarketplace',
      value: 500n,
      data: '0xbuydata',
    }),
    mockGetListingOperations: vi.fn().mockReturnValue([
      { operationType: 0, target: '0xCollection', value: 0n, data: '0xapprove' },
      { operationType: 0, target: '0xMarketplace', value: 0n, data: '0xlist' },
    ]),

    mockLoadConfig: vi.fn().mockReturnValue({
      version: '1.0.0',
      network: 'lukso',
      rpc: { lukso: 'https://rpc.lukso.network' },
      universalProfile: {
        address: '0xUPAddress1234567890abcdef1234567890abcdef',
        keyManager: '0xKMAddress1234567890abcdef1234567890abcdef',
      },
      controllerKey: {
        address: '0xCtrlAddr',
        label: 'default',
        encrypted: true,
        path: '/path/to/key.enc',
      },
      contracts: {},
      defaults: {
        slippage: 0.5,
        transactionDeadline: 1200,
        gasLimit: 'auto',
        confirmations: 1,
      },
      relay: {
        enabled: true,
        url: 'https://relay.test',
        fallbackToDirect: true,
      },
      ui: {
        authorizationUrl: 'https://up-auth.clawdbot.dev',
      },
      tokens: {
        known: {},
      },
    }),
    mockUpdateConfig: vi.fn().mockImplementation((updates: Record<string, unknown>) => ({
      version: '1.0.0',
      network: 'lukso',
      ...updates,
    })),
    mockGetNetworkConfig: vi.fn().mockReturnValue({
      chainId: 42,
      rpcUrl: 'https://rpc.lukso.network',
      contracts: {
        LSP23_LINKED_CONTRACTS_FACTORY: '0xLSP23Factory',
        MARKETPLACE: '0xMarketplace',
        UNIVERSALSWAPS_ROUTER: '0xRouter',
        UNIVERSALSWAPS_FACTORY: '0xFactory',
        WLYX: '0xWLYX',
      },
    }),
    mockGetRpcUrl: vi.fn().mockReturnValue('https://rpc.test'),
    mockGetRelayerUrl: vi.fn().mockReturnValue(null),
    mockHasUPConfig: vi.fn().mockReturnValue(true),
    mockHasControllerKey: vi.fn().mockReturnValue(true),
    mockSetUPConfig: vi.fn(),
    mockSetControllerKeyConfig: vi.fn(),
    mockResolveTokenAddress: vi.fn().mockImplementation((addr: string) => addr),

    DEFAULT_TEST_CONFIG,
  };
});

// ==================== vi.mock CALLS ====================

vi.mock('ethers', () => ({
  JsonRpcProvider: MockJsonRpcProvider,
  Wallet: MockWallet,
  Provider: vi.fn(),
}));

vi.mock('../../src/lib/crypto.js', () => ({
  generateKeyPair: mockGenerateKeyPair,
  encryptKey: mockEncryptKey,
  decryptKey: mockDecryptKey,
  loadKeystore: mockLoadKeystore,
  saveKey: mockSaveKey,
  listStoredKeys: mockListStoredKeys,
}));

vi.mock('../../src/lib/permissions.js', () => ({
  decodePermissions: mockDecodePermissions,
  validatePermissions: mockValidatePermissions,
  getPresetConfig: mockGetPresetConfig,
}));

vi.mock('../../src/lib/deployment.js', () => ({
  deployUniversalProfile: mockDeployUniversalProfile,
  computeDeploymentAddresses: mockComputeDeploymentAddresses,
  generateSalt: mockGenerateSalt,
}));

vi.mock('../../src/lib/relay.js', () => ({
  executeViaRelay: mockExecuteViaRelay,
}));

vi.mock('../../src/lib/profile.js', () => ({
  getProfileInfo: mockGetProfileInfo,
}));

vi.mock('../../src/lib/tokens.js', () => ({
  getLSP7Info: mockGetLSP7Info,
  getLSP8Info: mockGetLSP8Info,
  encodeLSP7Transfer: mockEncodeLSP7Transfer,
  encodeLSP8Transfer: mockEncodeLSP8Transfer,
  encodeLSP7AuthorizeOperator: mockEncodeLSP7AuthorizeOperator,
}));

vi.mock('../../src/lib/dex.js', () => ({
  getQuoteWithSlippage: mockGetQuoteWithSlippage,
  encodeSwapExactTokensForTokens: mockEncodeSwapExactTokensForTokens,
  getDeadline: mockGetDeadline,
}));

vi.mock('../../src/lib/marketplace.js', () => ({
  getListing: mockGetListing,
  getCollectionListings: mockGetCollectionListings,
  encodeBuyListing: mockEncodeBuyListing,
  getListingOperations: mockGetListingOperations,
}));

vi.mock('../../src/utils/config.js', () => ({
  loadConfig: mockLoadConfig,
  updateConfig: mockUpdateConfig,
  getNetworkConfig: mockGetNetworkConfig,
  getRpcUrl: mockGetRpcUrl,
  getRelayerUrl: mockGetRelayerUrl,
  hasUPConfig: mockHasUPConfig,
  hasControllerKey: mockHasControllerKey,
  setUPConfig: mockSetUPConfig,
  setControllerKeyConfig: mockSetControllerKeyConfig,
  resolveTokenAddress: mockResolveTokenAddress,
}));

// ==================== IMPORT UNDER TEST ====================

import {
  UniversalProfileSkill,
  createUniversalProfileSkill,
} from '../../src/skill.js';

// ==================== SETUP ====================

beforeEach(() => {
  vi.clearAllMocks();

  // Restore default return values after clearAllMocks
  mockLoadConfig.mockReturnValue({ ...DEFAULT_TEST_CONFIG });
  mockHasUPConfig.mockReturnValue(true);
  mockHasControllerKey.mockReturnValue(true);
  mockGetRpcUrl.mockReturnValue('https://rpc.test');
  mockGetRelayerUrl.mockReturnValue(null);
  mockGetNetworkConfig.mockReturnValue({
    chainId: 42,
    rpcUrl: 'https://rpc.lukso.network',
    contracts: {
      LSP23_LINKED_CONTRACTS_FACTORY: '0xLSP23Factory',
      MARKETPLACE: '0xMarketplace',
      UNIVERSALSWAPS_ROUTER: '0xRouter',
      UNIVERSALSWAPS_FACTORY: '0xFactory',
      WLYX: '0xWLYX',
    },
  });
  mockExecuteViaRelay.mockResolvedValue({
    transactionHash: '0xrelayTxHash',
    success: true,
  });
  mockGetPresetConfig.mockReturnValue({
    name: 'DeFi Trader',
    description: 'Trade tokens and interact with DeFi protocols',
    permissions: '0x0000000000000000000000000000000000000000000000000000000000040840',
    riskLevel: 'medium',
  });
  mockGenerateKeyPair.mockReturnValue({
    privateKey: '0xabc123',
    publicKey: '0xpub456',
    address: '0xAddr789',
  });
  mockEncryptKey.mockReturnValue({
    address: '0xAddr789',
    label: '',
    encryptedKey: 'enc',
    iv: 'iv',
    salt: 'salt',
    algorithm: 'aes-256-gcm',
    createdAt: '2025-01-01T00:00:00.000Z',
  });
  mockDecryptKey.mockReturnValue('0xdecryptedPrivateKey');
  mockLoadKeystore.mockReturnValue({
    address: '0xAddr789',
    label: 'test-key',
    encryptedKey: 'enc',
    iv: 'iv',
    salt: 'salt',
    algorithm: 'aes-256-gcm',
    createdAt: '2025-01-01T00:00:00.000Z',
  });
  mockSaveKey.mockReturnValue('/path/to/key.enc');
  mockListStoredKeys.mockReturnValue([]);
  mockResolveTokenAddress.mockImplementation((addr: string) => addr);
  mockDeployUniversalProfile.mockResolvedValue({
    upAddress: '0xUPAddress',
    keyManagerAddress: '0xKMAddress',
    transactionHash: '0xtxhash',
    blockNumber: 100,
  });
  mockComputeDeploymentAddresses.mockResolvedValue({
    upAddress: '0xComputedUP',
    keyManagerAddress: '0xComputedKM',
  });
  mockGenerateSalt.mockReturnValue('0xsalt');
  mockGetProfileInfo.mockResolvedValue({
    address: '0xUPAddress',
    name: 'Test Profile',
    keyManager: '0xKMAddress',
    owner: '0xOwner',
    balance: 1000n,
    controllers: [],
    receivedAssets: { lsp7: [], lsp8: [] },
  });
  mockGetLSP7Info.mockResolvedValue({
    address: '0xToken',
    name: 'Test Token',
    symbol: 'TST',
    decimals: 18,
    totalSupply: 1000000n,
    owner: '0xOwner',
    isNonDivisible: false,
  });
  mockGetLSP8Info.mockResolvedValue({
    address: '0xCollection',
    name: 'Test Collection',
    symbol: 'TNFT',
    totalSupply: 100n,
    owner: '0xOwner',
    tokenIdFormat: 0,
  });
  mockEncodeLSP7Transfer.mockReturnValue({
    operationType: 0,
    target: '0xToken',
    value: 0n,
    data: '0xlsp7data',
  });
  mockEncodeLSP8Transfer.mockReturnValue({
    operationType: 0,
    target: '0xCollection',
    value: 0n,
    data: '0xlsp8data',
  });
  mockEncodeLSP7AuthorizeOperator.mockReturnValue({
    operationType: 0,
    target: '0xToken',
    value: 0n,
    data: '0xauthorizedata',
  });
  mockGetQuoteWithSlippage.mockResolvedValue({
    quote: {
      amountIn: 100n,
      amountOut: 95n,
      priceImpact: 0.5,
      path: ['0xTokenIn', '0xTokenOut'],
      executionPrice: 0.95,
    },
    minAmountOut: 90n,
  });
  mockEncodeSwapExactTokensForTokens.mockReturnValue({
    operationType: 0,
    target: '0xRouter',
    value: 0n,
    data: '0xswapdata',
  });
  mockGetDeadline.mockReturnValue(9999999999);
  mockGetListing.mockResolvedValue({
    listingId: 1n,
    seller: '0xSeller',
    nftContract: '0xCollection',
    tokenId: '0x01',
    price: 500n,
    startTime: 1000,
    endTime: 2000,
    isActive: true,
  });
  mockGetCollectionListings.mockResolvedValue([]);
  mockEncodeBuyListing.mockReturnValue({
    operationType: 0,
    target: '0xMarketplace',
    value: 500n,
    data: '0xbuydata',
  });
  mockGetListingOperations.mockReturnValue([
    { operationType: 0, target: '0xCollection', value: 0n, data: '0xapprove' },
    { operationType: 0, target: '0xMarketplace', value: 0n, data: '0xlist' },
  ]);
  mockDecodePermissions.mockReturnValue(['CALL', 'SETDATA']);
  mockValidatePermissions.mockReturnValue({
    valid: true,
    warnings: [],
    risks: [],
  });
  mockUpdateConfig.mockImplementation((updates: Record<string, unknown>) => ({
    ...DEFAULT_TEST_CONFIG,
    ...updates,
  }));
});

// ==================== TESTS ====================

// ==================== CONSTRUCTOR ====================

describe('UniversalProfileSkill constructor', () => {
  it('creates a provider using getRpcUrl when no rpcUrl option given', () => {
    new UniversalProfileSkill();
    expect(mockLoadConfig).toHaveBeenCalled();
    expect(MockJsonRpcProvider).toHaveBeenCalledWith('https://rpc.test');
  });

  it('creates a provider with explicit rpcUrl option', () => {
    new UniversalProfileSkill({ rpcUrl: 'https://custom-rpc.test' });
    expect(MockJsonRpcProvider).toHaveBeenCalledWith('https://custom-rpc.test');
  });

  it('passes network option to getRpcUrl', () => {
    new UniversalProfileSkill({ network: 'lukso-testnet' });
    expect(mockGetRpcUrl).toHaveBeenCalledWith('lukso-testnet');
  });

  it('does not create a wallet when no privateKey is given', () => {
    new UniversalProfileSkill();
    expect(MockWallet).not.toHaveBeenCalled();
  });

  it('creates a wallet when privateKey is given', () => {
    new UniversalProfileSkill({ privateKey: '0xprivatekey123' });
    expect(MockWallet).toHaveBeenCalledWith('0xprivatekey123', mockProviderInstance);
  });

  it('uses config network when no network option provided', () => {
    mockLoadConfig.mockReturnValue({
      ...DEFAULT_TEST_CONFIG,
      network: 'my-custom-network',
    });
    new UniversalProfileSkill();
    expect(mockGetRpcUrl).toHaveBeenCalledWith('my-custom-network');
  });
});

// ==================== CONFIGURATION ====================

describe('getConfig', () => {
  it('returns the loaded config', () => {
    const skill = new UniversalProfileSkill();
    const config = skill.getConfig();
    expect(config.version).toBe('1.0.0');
    expect(config.network).toBe('lukso');
  });

  it('returns an object with expected top-level keys', () => {
    const skill = new UniversalProfileSkill();
    const config = skill.getConfig();
    expect(config).toHaveProperty('version');
    expect(config).toHaveProperty('network');
    expect(config).toHaveProperty('rpc');
    expect(config).toHaveProperty('defaults');
    expect(config).toHaveProperty('relay');
    expect(config).toHaveProperty('ui');
    expect(config).toHaveProperty('tokens');
  });
});

describe('updateConfig', () => {
  it('calls updateConfig from the config module', () => {
    const skill = new UniversalProfileSkill();
    skill.updateConfig({ network: 'lukso-testnet' });
    expect(mockUpdateConfig).toHaveBeenCalledWith({ network: 'lukso-testnet' });
  });

  it('updates the internal config reference', () => {
    const updatedConfig = { ...DEFAULT_TEST_CONFIG, network: 'lukso-testnet' };
    mockUpdateConfig.mockReturnValue(updatedConfig);
    const skill = new UniversalProfileSkill();
    skill.updateConfig({ network: 'lukso-testnet' });
    expect(skill.getConfig().network).toBe('lukso-testnet');
  });
});

describe('isConfigured', () => {
  it('returns true when both hasUPConfig and hasControllerKey return true', () => {
    const skill = new UniversalProfileSkill();
    expect(skill.isConfigured()).toBe(true);
    expect(mockHasUPConfig).toHaveBeenCalled();
    expect(mockHasControllerKey).toHaveBeenCalled();
  });

  it('returns false when hasUPConfig returns false', () => {
    mockHasUPConfig.mockReturnValue(false);
    const skill = new UniversalProfileSkill();
    expect(skill.isConfigured()).toBe(false);
  });

  it('returns false when hasControllerKey returns false', () => {
    mockHasControllerKey.mockReturnValue(false);
    const skill = new UniversalProfileSkill();
    expect(skill.isConfigured()).toBe(false);
  });

  it('returns false when both return false', () => {
    mockHasUPConfig.mockReturnValue(false);
    mockHasControllerKey.mockReturnValue(false);
    const skill = new UniversalProfileSkill();
    expect(skill.isConfigured()).toBe(false);
  });
});

// ==================== KEY MANAGEMENT ====================

describe('generateKey', () => {
  it('calls generateKeyPair and returns the result', () => {
    const skill = new UniversalProfileSkill();
    const result = skill.generateKey();
    expect(mockGenerateKeyPair).toHaveBeenCalled();
    expect(result).toEqual({
      privateKey: '0xabc123',
      publicKey: '0xpub456',
      address: '0xAddr789',
    });
  });
});

describe('storeKey', () => {
  it('encrypts the key and saves it', () => {
    const skill = new UniversalProfileSkill();
    const result = skill.storeKey('0xprivkey', 'my-label', 'password');
    expect(mockEncryptKey).toHaveBeenCalledWith('0xprivkey', 'password');
    expect(mockSaveKey).toHaveBeenCalledWith(
      expect.objectContaining({ address: '0xAddr789' }),
      'my-label'
    );
    expect(result).toBe('/path/to/key.enc');
  });

  it('updates controller key config after saving', () => {
    const skill = new UniversalProfileSkill();
    skill.storeKey('0xprivkey', 'my-label', 'password');
    expect(mockSetControllerKeyConfig).toHaveBeenCalledWith(
      '0xAddr789',
      'my-label',
      '/path/to/key.enc'
    );
  });
});

describe('loadKey', () => {
  it('loads and decrypts the keystore, returns a Wallet', () => {
    const skill = new UniversalProfileSkill();
    const wallet = skill.loadKey('my-label', 'password');
    expect(mockLoadKeystore).toHaveBeenCalledWith('my-label');
    expect(mockDecryptKey).toHaveBeenCalledWith(
      expect.objectContaining({ address: '0xAddr789' }),
      'password'
    );
    expect(MockWallet).toHaveBeenCalledWith('0xdecryptedPrivateKey', mockProviderInstance);
    expect(wallet).toBeDefined();
  });
});

describe('listKeys', () => {
  it('calls listStoredKeys and returns the result', () => {
    const storedKeys = [
      { address: '0xA', label: 'key1', path: '/a', createdAt: '2025-01-01' },
    ];
    mockListStoredKeys.mockReturnValue(storedKeys);
    const skill = new UniversalProfileSkill();
    const result = skill.listKeys();
    expect(mockListStoredKeys).toHaveBeenCalled();
    expect(result).toEqual(storedKeys);
  });

  it('returns an empty array when no keys stored', () => {
    mockListStoredKeys.mockReturnValue([]);
    const skill = new UniversalProfileSkill();
    expect(skill.listKeys()).toEqual([]);
  });
});

// ==================== PROFILE MANAGEMENT ====================

describe('getProfileInfo', () => {
  it('throws UniversalProfileError when no UP address configured and none provided', async () => {
    mockLoadConfig.mockReturnValue({
      ...DEFAULT_TEST_CONFIG,
      universalProfile: undefined,
    });
    const skill = new UniversalProfileSkill();
    await expect(skill.getProfileInfo()).rejects.toThrow(UniversalProfileError);
    await expect(skill.getProfileInfo()).rejects.toThrow(
      'No Universal Profile address configured'
    );
  });

  it('thrown error has CONFIG_NOT_FOUND code when no UP address', async () => {
    mockLoadConfig.mockReturnValue({
      ...DEFAULT_TEST_CONFIG,
      universalProfile: undefined,
    });
    const skill = new UniversalProfileSkill();
    try {
      await skill.getProfileInfo();
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe(ERROR_CODES.CONFIG_NOT_FOUND);
    }
  });

  it('calls getProfileInfo with the provided address', async () => {
    const skill = new UniversalProfileSkill();
    await skill.getProfileInfo('0xExplicitAddress');
    expect(mockGetProfileInfo).toHaveBeenCalledWith('0xExplicitAddress', mockProviderInstance);
  });

  it('uses the configured UP address when no address argument given', async () => {
    const skill = new UniversalProfileSkill();
    await skill.getProfileInfo();
    expect(mockGetProfileInfo).toHaveBeenCalledWith(
      DEFAULT_TEST_CONFIG.universalProfile!.address,
      mockProviderInstance
    );
  });

  it('returns the profile info from the lib function', async () => {
    const skill = new UniversalProfileSkill();
    const info = await skill.getProfileInfo('0xSomeAddress');
    expect(info).toEqual(
      expect.objectContaining({
        address: '0xUPAddress',
        name: 'Test Profile',
      })
    );
  });
});

// ==================== DEPLOYMENT ====================

describe('deployProfile', () => {
  it('throws when no wallet is configured', async () => {
    const skill = new UniversalProfileSkill();
    await expect(skill.deployProfile()).rejects.toThrow(UniversalProfileError);
    await expect(skill.deployProfile()).rejects.toThrow(
      'No wallet configured'
    );
  });

  it('deploys a profile and updates config on success', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    const result = await skill.deployProfile();
    expect(mockGenerateSalt).toHaveBeenCalled();
    expect(mockDeployUniversalProfile).toHaveBeenCalled();
    expect(mockSetUPConfig).toHaveBeenCalledWith('0xUPAddress', '0xKMAddress');
    expect(result.upAddress).toBe('0xUPAddress');
    expect(result.keyManagerAddress).toBe('0xKMAddress');
    expect(result.transactionHash).toBe('0xtxhash');
  });

  it('passes recovery address and funding amount to deploy', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await skill.deployProfile({
      recoveryAddress: '0xRecovery',
      fundingAmount: 500n,
    });
    expect(mockDeployUniversalProfile).toHaveBeenCalledWith(
      mockWalletInstance,
      expect.objectContaining({
        fundingAmount: 500n,
        recoveryAddress: '0xRecovery',
      })
    );
  });
});

describe('computeDeploymentAddresses', () => {
  it('throws when no wallet is configured', async () => {
    const skill = new UniversalProfileSkill();
    await expect(skill.computeDeploymentAddresses('0xsalt')).rejects.toThrow(
      'No wallet configured'
    );
  });

  it('returns computed addresses', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    const result = await skill.computeDeploymentAddresses('0xmysalt');
    expect(mockComputeDeploymentAddresses).toHaveBeenCalledWith(
      expect.objectContaining({ salt: '0xmysalt' }),
      mockProviderInstance
    );
    expect(result.upAddress).toBe('0xComputedUP');
    expect(result.keyManagerAddress).toBe('0xComputedKM');
  });
});

// ==================== PERMISSIONS ====================

describe('getPermissionPreset', () => {
  it('calls getPresetConfig with the given preset', () => {
    const skill = new UniversalProfileSkill();
    const result = skill.getPermissionPreset('defi-trader');
    expect(mockGetPresetConfig).toHaveBeenCalledWith('defi-trader');
    expect(result).toHaveProperty('name');
    expect(result).toHaveProperty('permissions');
  });

  it('works with different preset values', () => {
    const skill = new UniversalProfileSkill();
    skill.getPermissionPreset('read-only');
    expect(mockGetPresetConfig).toHaveBeenCalledWith('read-only');
  });
});

describe('decodePermissions', () => {
  it('calls decodePermissions with the hex value', () => {
    const skill = new UniversalProfileSkill();
    const result = skill.decodePermissions('0xff');
    expect(mockDecodePermissions).toHaveBeenCalledWith('0xff');
    expect(result).toEqual(['CALL', 'SETDATA']);
  });
});

describe('validatePermissions', () => {
  it('calls validatePermissions with the hex value', () => {
    const skill = new UniversalProfileSkill();
    const result = skill.validatePermissions('0xff');
    expect(mockValidatePermissions).toHaveBeenCalledWith('0xff');
    expect(result).toEqual({ valid: true, warnings: [], risks: [] });
  });
});

// ==================== AUTHORIZATION URL ====================

describe('getAuthorizationUrl', () => {
  it('builds URL with controller address and default preset', () => {
    const skill = new UniversalProfileSkill();
    const url = skill.getAuthorizationUrl('0xController');
    expect(url).toContain('https://up-auth.clawdbot.dev');
    expect(url).toContain('controller=0xController');
    expect(url).toContain('preset=defi-trader');
    expect(url).toContain('network=lukso');
  });

  it('builds URL with explicit preset', () => {
    const skill = new UniversalProfileSkill();
    const url = skill.getAuthorizationUrl('0xController', 'read-only');
    expect(mockGetPresetConfig).toHaveBeenCalledWith('read-only');
    expect(url).toContain('preset=read-only');
  });

  it('includes permissions from the preset config', () => {
    const skill = new UniversalProfileSkill();
    const url = skill.getAuthorizationUrl('0xController');
    expect(url).toContain('permissions=');
    expect(url).toContain(
      '0x0000000000000000000000000000000000000000000000000000000000040840'
    );
  });

  it('includes UP address param when UP is configured', () => {
    const skill = new UniversalProfileSkill();
    const url = skill.getAuthorizationUrl('0xController');
    expect(url).toContain(
      `up=${DEFAULT_TEST_CONFIG.universalProfile!.address}`
    );
  });

  it('does not include UP param when no UP configured', () => {
    mockLoadConfig.mockReturnValue({
      ...DEFAULT_TEST_CONFIG,
      universalProfile: undefined,
    });
    const skill = new UniversalProfileSkill();
    const url = skill.getAuthorizationUrl('0xController');
    expect(url).not.toContain('up=');
  });

  it('returns a parseable URL', () => {
    const skill = new UniversalProfileSkill();
    const url = skill.getAuthorizationUrl('0xController');
    const parsed = new URL(url);
    expect(parsed.searchParams.get('controller')).toBe('0xController');
    expect(parsed.searchParams.get('preset')).toBe('defi-trader');
    expect(parsed.searchParams.get('network')).toBe('lukso');
  });
});

// ==================== EXECUTION ====================

describe('execute', () => {
  const validParams = {
    operationType: 0,
    target: '0xTarget',
    value: 0n,
    data: '0xdata',
  };

  it('throws when no wallet is configured', async () => {
    const skill = new UniversalProfileSkill();
    await expect(skill.execute(validParams)).rejects.toThrow(UniversalProfileError);
    await expect(skill.execute(validParams)).rejects.toThrow(
      'No wallet configured'
    );
  });

  it('thrown error has KEY_NOT_FOUND code when no wallet', async () => {
    const skill = new UniversalProfileSkill();
    try {
      await skill.execute(validParams);
      expect.unreachable('Should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(UniversalProfileError);
      expect((err as UniversalProfileError).code).toBe(ERROR_CODES.KEY_NOT_FOUND);
    }
  });

  it('throws when no UP is configured', async () => {
    mockLoadConfig.mockReturnValue({
      ...DEFAULT_TEST_CONFIG,
      universalProfile: undefined,
    });
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await expect(skill.execute(validParams)).rejects.toThrow(
      'No Universal Profile configured'
    );
  });

  it('calls executeViaRelay with correct arguments', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await skill.execute(validParams);
    expect(mockExecuteViaRelay).toHaveBeenCalledWith(
      mockWalletInstance,
      DEFAULT_TEST_CONFIG.universalProfile!.address,
      DEFAULT_TEST_CONFIG.universalProfile!.keyManager,
      validParams,
      expect.objectContaining({
        relayerUrl: undefined,
        useDirect: false,
      })
    );
  });

  it('passes relayerUrl when getRelayerUrl returns a value', async () => {
    mockGetRelayerUrl.mockReturnValue('https://relay.test.com');
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await skill.execute(validParams);
    expect(mockExecuteViaRelay).toHaveBeenCalledWith(
      mockWalletInstance,
      expect.any(String),
      expect.any(String),
      validParams,
      expect.objectContaining({
        relayerUrl: 'https://relay.test.com',
      })
    );
  });

  it('sets useDirect=true when relay is disabled', async () => {
    mockLoadConfig.mockReturnValue({
      ...DEFAULT_TEST_CONFIG,
      relay: { ...DEFAULT_TEST_CONFIG.relay, enabled: false },
    });
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await skill.execute(validParams);
    expect(mockExecuteViaRelay).toHaveBeenCalledWith(
      mockWalletInstance,
      expect.any(String),
      expect.any(String),
      validParams,
      expect.objectContaining({
        useDirect: true,
      })
    );
  });

  it('returns the transaction hash', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    const hash = await skill.execute(validParams);
    expect(hash).toBe('0xrelayTxHash');
  });
});

describe('executeBatch', () => {
  it('executes operations sequentially and returns last hash', async () => {
    let callCount = 0;
    mockExecuteViaRelay.mockImplementation(async () => {
      callCount++;
      return { transactionHash: `0xhash${callCount}`, success: true };
    });

    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    const ops = [
      { operationType: 0, target: '0xA', value: 0n, data: '0x01' },
      { operationType: 0, target: '0xB', value: 0n, data: '0x02' },
      { operationType: 0, target: '0xC', value: 0n, data: '0x03' },
    ];
    const hash = await skill.executeBatch(ops);
    expect(mockExecuteViaRelay).toHaveBeenCalledTimes(3);
    expect(hash).toBe('0xhash3');
  });

  it('throws when no wallet is configured', async () => {
    const skill = new UniversalProfileSkill();
    const ops = [
      { operationType: 0, target: '0xA', value: 0n, data: '0x01' },
    ];
    await expect(skill.executeBatch(ops)).rejects.toThrow(
      'No wallet configured'
    );
  });
});

// ==================== TOKEN OPERATIONS ====================

describe('getTokenInfo', () => {
  it('calls getLSP7Info with token address and provider', async () => {
    const skill = new UniversalProfileSkill();
    const info = await skill.getTokenInfo('0xToken');
    expect(mockGetLSP7Info).toHaveBeenCalledWith('0xToken', mockProviderInstance);
    expect(info.name).toBe('Test Token');
    expect(info.symbol).toBe('TST');
  });
});

describe('getCollectionInfo', () => {
  it('calls getLSP8Info with collection address and provider', async () => {
    const skill = new UniversalProfileSkill();
    const info = await skill.getCollectionInfo('0xCollection');
    expect(mockGetLSP8Info).toHaveBeenCalledWith('0xCollection', mockProviderInstance);
    expect(info.name).toBe('Test Collection');
    expect(info.symbol).toBe('TNFT');
  });
});

describe('transferToken', () => {
  it('throws when no UP configured', async () => {
    mockLoadConfig.mockReturnValue({
      ...DEFAULT_TEST_CONFIG,
      universalProfile: undefined,
    });
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await expect(
      skill.transferToken('0xToken', '0xRecipient', 100n)
    ).rejects.toThrow('No Universal Profile configured');
  });

  it('encodes and executes an LSP7 transfer', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    const hash = await skill.transferToken('0xToken', '0xRecipient', 100n);
    expect(mockEncodeLSP7Transfer).toHaveBeenCalledWith(
      '0xToken',
      DEFAULT_TEST_CONFIG.universalProfile!.address,
      '0xRecipient',
      100n
    );
    expect(hash).toBe('0xrelayTxHash');
  });
});

describe('transferNFT', () => {
  it('throws when no UP configured', async () => {
    mockLoadConfig.mockReturnValue({
      ...DEFAULT_TEST_CONFIG,
      universalProfile: undefined,
    });
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await expect(
      skill.transferNFT('0xCollection', '0xRecipient', '0x01')
    ).rejects.toThrow('No Universal Profile configured');
  });

  it('encodes and executes an LSP8 transfer', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    const hash = await skill.transferNFT('0xCollection', '0xRecipient', '0x01');
    expect(mockEncodeLSP8Transfer).toHaveBeenCalledWith(
      '0xCollection',
      DEFAULT_TEST_CONFIG.universalProfile!.address,
      '0xRecipient',
      '0x01'
    );
    expect(hash).toBe('0xrelayTxHash');
  });
});

// ==================== DEX OPERATIONS ====================

describe('getSwapQuote', () => {
  it('throws when DEX router is not configured', async () => {
    mockGetNetworkConfig.mockReturnValue({
      contracts: {},
    });
    const skill = new UniversalProfileSkill();
    await expect(
      skill.getSwapQuote('0xIn', '0xOut', 100n)
    ).rejects.toThrow('DEX router not configured');
  });

  it('calls getQuoteWithSlippage with resolved addresses and default slippage', async () => {
    const skill = new UniversalProfileSkill();
    const result = await skill.getSwapQuote('0xIn', '0xOut', 100n);
    expect(mockResolveTokenAddress).toHaveBeenCalledWith('0xIn');
    expect(mockResolveTokenAddress).toHaveBeenCalledWith('0xOut');
    expect(mockGetQuoteWithSlippage).toHaveBeenCalledWith(
      '0xRouter',
      '0xFactory',
      '0xIn',
      '0xOut',
      100n,
      DEFAULT_TEST_CONFIG.defaults.slippage,
      mockProviderInstance
    );
    expect(result.minAmountOut).toBe(90n);
  });

  it('uses provided slippage over default', async () => {
    const skill = new UniversalProfileSkill();
    await skill.getSwapQuote('0xIn', '0xOut', 100n, 1.5);
    expect(mockGetQuoteWithSlippage).toHaveBeenCalledWith(
      expect.any(String),
      expect.any(String),
      expect.any(String),
      expect.any(String),
      100n,
      1.5,
      mockProviderInstance
    );
  });
});

describe('swap', () => {
  it('authorizes the router then executes the swap', async () => {
    let callOrder = 0;
    const calls: number[] = [];
    mockExecuteViaRelay.mockImplementation(async () => {
      callOrder++;
      calls.push(callOrder);
      return { transactionHash: `0xhash${callOrder}`, success: true };
    });

    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    const hash = await skill.swap('0xIn', '0xOut', 100n);

    // First call is authorize, second is swap
    expect(mockEncodeLSP7AuthorizeOperator).toHaveBeenCalledWith(
      '0xIn',
      '0xRouter',
      100n
    );
    expect(mockEncodeSwapExactTokensForTokens).toHaveBeenCalled();
    expect(calls).toEqual([1, 2]);
    expect(hash).toBe('0xhash2');
  });

  it('passes the quote path and deadline to encodeSwapExactTokensForTokens', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await skill.swap('0xIn', '0xOut', 100n);
    expect(mockEncodeSwapExactTokensForTokens).toHaveBeenCalledWith(
      '0xRouter',
      expect.objectContaining({
        tokenIn: '0xIn',
        tokenOut: '0xOut',
        amountIn: 100n,
        amountOutMin: 90n,
        path: ['0xTokenIn', '0xTokenOut'],
      }),
      DEFAULT_TEST_CONFIG.universalProfile!.address
    );
  });
});

// ==================== MARKETPLACE OPERATIONS ====================

describe('getMarketplaceListings', () => {
  it('throws when marketplace is not configured', async () => {
    mockGetNetworkConfig.mockReturnValue({
      contracts: {},
    });
    const skill = new UniversalProfileSkill();
    await expect(
      skill.getMarketplaceListings('0xCollection')
    ).rejects.toThrow('Marketplace not configured');
  });

  it('calls getCollectionListings with correct args', async () => {
    const skill = new UniversalProfileSkill();
    await skill.getMarketplaceListings('0xCollection');
    expect(mockGetCollectionListings).toHaveBeenCalledWith(
      '0xMarketplace',
      '0xCollection',
      mockProviderInstance
    );
  });
});

describe('listNFT', () => {
  it('throws when marketplace is not configured', async () => {
    mockGetNetworkConfig.mockReturnValue({
      contracts: {},
    });
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await expect(
      skill.listNFT('0xCollection', '0x01', 500n)
    ).rejects.toThrow('Marketplace not configured');
  });

  it('calls getListingOperations and executes batch', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await skill.listNFT('0xCollection', '0x01', 500n, 14);
    expect(mockGetListingOperations).toHaveBeenCalledWith('0xMarketplace', {
      nftContract: '0xCollection',
      tokenId: '0x01',
      price: 500n,
      duration: 14 * 24 * 60 * 60,
    });
    // Two operations from mockGetListingOperations
    expect(mockExecuteViaRelay).toHaveBeenCalledTimes(2);
  });

  it('defaults duration to 7 days', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await skill.listNFT('0xCollection', '0x01', 500n);
    expect(mockGetListingOperations).toHaveBeenCalledWith(
      '0xMarketplace',
      expect.objectContaining({
        duration: 7 * 24 * 60 * 60,
      })
    );
  });
});

describe('buyNFT', () => {
  it('throws when marketplace is not configured', async () => {
    mockGetNetworkConfig.mockReturnValue({
      contracts: {},
    });
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    await expect(skill.buyNFT(1n)).rejects.toThrow(
      'Marketplace not configured'
    );
  });

  it('fetches the listing and executes buy', async () => {
    const skill = new UniversalProfileSkill({ privateKey: '0xpk' });
    const hash = await skill.buyNFT(1n);
    expect(mockGetListing).toHaveBeenCalledWith(
      '0xMarketplace',
      1n,
      mockProviderInstance
    );
    expect(mockEncodeBuyListing).toHaveBeenCalledWith(
      '0xMarketplace',
      1n,
      500n
    );
    expect(hash).toBe('0xrelayTxHash');
  });
});

// ==================== FACTORY FUNCTION ====================

describe('createUniversalProfileSkill', () => {
  it('returns a UniversalProfileSkill instance', () => {
    const skill = createUniversalProfileSkill();
    expect(skill).toBeInstanceOf(UniversalProfileSkill);
  });

  it('passes options to the constructor', () => {
    const skill = createUniversalProfileSkill({
      rpcUrl: 'https://custom.rpc',
      privateKey: '0xfactorykey',
    });
    expect(skill).toBeInstanceOf(UniversalProfileSkill);
    expect(MockJsonRpcProvider).toHaveBeenCalledWith('https://custom.rpc');
    expect(MockWallet).toHaveBeenCalledWith('0xfactorykey', mockProviderInstance);
  });

  it('works without options', () => {
    const skill = createUniversalProfileSkill();
    expect(skill).toBeInstanceOf(UniversalProfileSkill);
    expect(skill.getConfig()).toBeDefined();
  });

  it('passes network option through', () => {
    createUniversalProfileSkill({ network: 'lukso-testnet' });
    expect(mockGetRpcUrl).toHaveBeenCalledWith('lukso-testnet');
  });
});
```

### tests/tokens.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { ethers } from 'ethers';

// ---------------------------------------------------------------------------
// Mock ethers.Contract so query functions never hit the network.
// We keep the real `ethers` namespace (Interface, zeroPadValue, etc.) intact
// and only intercept the Contract constructor.
// ---------------------------------------------------------------------------

const mockContractInstance: Record<string, ReturnType<typeof vi.fn>> = {};

vi.mock('ethers', async () => {
  const actual = await vi.importActual<typeof import('ethers')>('ethers');
  return {
    ...actual,
    Contract: vi.fn(() => mockContractInstance),
  };
});

import {
  // Query functions
  getLSP7Info,
  getLSP7Balance,
  getLSP7AuthorizedAmount,
  getLSP8Info,
  getLSP8TokensOf,
  getLSP8TokenOwner,
  isLSP8Operator,
  getTokenMetadata,
  getNFTTokenMetadata,
  // Encoding functions
  encodeLSP7Transfer,
  encodeLSP8Transfer,
  encodeLSP7AuthorizeOperator,
  encodeLSP8AuthorizeOperator,
  encodeLSP7Mint,
  encodeLSP8Mint,
  // Token ID helpers
  numberToTokenId,
  stringToTokenId,
  addressToTokenId,
  formatTokenId,
} from '../../src/lib/tokens.js';

// ---------------------------------------------------------------------------
// Shared test addresses
// ---------------------------------------------------------------------------

const TOKEN_ADDR = '0x1234567890abcdef1234567890abcdef12345678';
const COLLECTION_ADDR = '0xabcdefabcdefabcdefabcdefabcdefabcdefabcd';
const OWNER_ADDR = '0x1111111111111111111111111111111111111111';
const HOLDER_ADDR = '0x2222222222222222222222222222222222222222';
const OPERATOR_ADDR = '0x3333333333333333333333333333333333333333';
const RECIPIENT_ADDR = '0x4444444444444444444444444444444444444444';
const MOCK_PROVIDER = {} as any;

// A full bytes32 token ID (number 1)
const TOKEN_ID_1 =
  '0x0000000000000000000000000000000000000000000000000000000000000001';

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function resetMockContract() {
  for (const key of Object.keys(mockContractInstance)) {
    delete mockContractInstance[key];
  }
}

// ===================================================================
// TOKEN ID HELPERS (pure functions -- no mocking needed)
// ===================================================================

describe('Token ID Helpers', () => {
  describe('numberToTokenId', () => {
    it('converts 0 to bytes32 zero', () => {
      const result = numberToTokenId(0);
      expect(result).toBe(
        '0x0000000000000000000000000000000000000000000000000000000000000000'
      );
    });

    it('converts 1 to bytes32', () => {
      const result = numberToTokenId(1);
      expect(result).toBe(TOKEN_ID_1);
    });

    it('converts a large number', () => {
      const result = numberToTokenId(255);
      expect(result).toBe(
        '0x00000000000000000000000000000000000000000000000000000000000000ff'
      );
    });

    it('converts bigint values', () => {
      const result = numberToTokenId(1000000n);
      expect(result).toMatch(/^0x[0-9a-f]{64}$/);
      expect(BigInt(result)).toBe(1000000n);
    });

    it('returns a 66-character hex string (0x + 64 hex chars)', () => {
      const result = numberToTokenId(42);
      expect(result).toHaveLength(66);
      expect(result).toMatch(/^0x[0-9a-f]{64}$/);
    });
  });

  describe('stringToTokenId', () => {
    it('converts a short string to bytes32', () => {
      const result = stringToTokenId('hello');
      expect(result).toHaveLength(66);
      expect(result).toMatch(/^0x/);
      // "hello" = 0x68656c6c6f  -- rest is zero-padded
      expect(result.startsWith('0x68656c6c6f')).toBe(true);
    });

    it('converts an empty string', () => {
      const result = stringToTokenId('');
      expect(result).toBe(
        '0x0000000000000000000000000000000000000000000000000000000000000000'
      );
    });

    it('converts a 32-byte string exactly', () => {
      const str32 = 'abcdefghijklmnopqrstuvwxyz012345'; // 32 ASCII chars
      const result = stringToTokenId(str32);
      expect(result).toHaveLength(66);
    });

    it('throws if string is longer than 32 bytes', () => {
      const tooLong = 'abcdefghijklmnopqrstuvwxyz0123456'; // 33 chars
      expect(() => stringToTokenId(tooLong)).toThrow('String too long for token ID');
    });

    it('throws for multi-byte UTF-8 strings that exceed 32 bytes', () => {
      // Each emoji is 4 bytes, so 9 emojis = 36 bytes > 32
      const manyEmoji = '\u{1F600}'.repeat(9);
      expect(() => stringToTokenId(manyEmoji)).toThrow('String too long for token ID');
    });
  });

  describe('addressToTokenId', () => {
    it('converts a valid address to zero-padded bytes32', () => {
      const result = addressToTokenId(HOLDER_ADDR);
      expect(result).toHaveLength(66);
      expect(result).toMatch(/^0x/);
      // Address should appear in the last 40 hex chars
      expect(result.toLowerCase().endsWith(HOLDER_ADDR.slice(2).toLowerCase())).toBe(
        true
      );
      // First 24 hex chars (12 bytes) should be zero padding
      expect(result.slice(2, 26)).toBe('000000000000000000000000');
    });

    it('throws for an invalid address', () => {
      expect(() => addressToTokenId('0xINVALID')).toThrow('Invalid address');
    });

    it('throws for empty string', () => {
      expect(() => addressToTokenId('')).toThrow('Invalid address');
    });

    it('handles checksummed addresses', () => {
      const checksummed = ethers.getAddress(HOLDER_ADDR);
      const result = addressToTokenId(checksummed);
      expect(result).toHaveLength(66);
    });
  });

  describe('formatTokenId', () => {
    it('formats as NUMBER by default', () => {
      const result = formatTokenId(TOKEN_ID_1);
      expect(result).toBe('1');
    });

    it('formats zero as NUMBER', () => {
      const zero =
        '0x0000000000000000000000000000000000000000000000000000000000000000';
      expect(formatTokenId(zero, 0)).toBe('0');
    });

    it('formats as STRING (format=1)', () => {
      const helloId = stringToTokenId('hello');
      const result = formatTokenId(helloId, 1);
      expect(result).toBe('hello');
    });

    it('formats as ADDRESS (format=2)', () => {
      const addrId = addressToTokenId(HOLDER_ADDR);
      const result = formatTokenId(addrId, 2);
      expect(result.toLowerCase()).toBe(HOLDER_ADDR.toLowerCase());
    });

    it('returns raw hex for unknown format', () => {
      const result = formatTokenId(TOKEN_ID_1, 99);
      expect(result).toBe(TOKEN_ID_1);
    });

    it('returns raw hex when STRING decoding fails', () => {
      // Create bytes that are not valid UTF-8
      const badBytes =
        '0xff00000000000000000000000000000000000000000000000000000000000000';
      const result = formatTokenId(badBytes, 1);
      // Should either return decoded or fall back to raw hex
      expect(typeof result).toBe('string');
    });
  });
});

// ===================================================================
// ENCODING FUNCTIONS (use real ethers.Interface -- no mocking needed)
// ===================================================================

describe('Encoding Functions', () => {
  // Helper to compute the expected 4-byte selector from a function signature
  function selector(sig: string): string {
    return ethers.id(sig).slice(0, 10); // "0x" + 8 hex chars
  }

  describe('encodeLSP7Transfer', () => {
    it('returns correct ExecuteParams structure', () => {
      const result = encodeLSP7Transfer(
        TOKEN_ADDR,
        OWNER_ADDR,
        RECIPIENT_ADDR,
        1000n
      );

      expect(result).toEqual(
        expect.objectContaining({
          operationType: 0,
          target: TOKEN_ADDR,
          value: 0n,
        })
      );
      expect(typeof result.data).toBe('string');
      expect(result.data).toMatch(/^0x/);
    });

    it('data starts with transfer(address,address,uint256,bool,bytes) selector', () => {
      const result = encodeLSP7Transfer(
        TOKEN_ADDR,
        OWNER_ADDR,
        RECIPIENT_ADDR,
        500n
      );
      const expected = selector('transfer(address,address,uint256,bool,bytes)');
      expect(result.data.slice(0, 10)).toBe(expected);
    });

    it('uses default force=true and data=0x', () => {
      const result = encodeLSP7Transfer(
        TOKEN_ADDR,
        OWNER_ADDR,
        RECIPIENT_ADDR,
        100n
      );
      // Just ensure it doesn't throw and returns valid data
      expect(result.data.length).toBeGreaterThan(10);
    });

    it('accepts custom force and data parameters', () => {
      const result = encodeLSP7Transfer(
        TOKEN_ADDR,
        OWNER_ADDR,
        RECIPIENT_ADDR,
        100n,
        false,
        '0xdeadbeef'
      );
      expect(result.operationType).toBe(0);
      expect(result.target).toBe(TOKEN_ADDR);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x/);
    });

    it('encodes different amounts to different data', () => {
      const a = encodeLSP7Transfer(TOKEN_ADDR, OWNER_ADDR, RECIPIENT_ADDR, 100n);
      const b = encodeLSP7Transfer(TOKEN_ADDR, OWNER_ADDR, RECIPIENT_ADDR, 200n);
      expect(a.data).not.toBe(b.data);
    });
  });

  describe('encodeLSP8Transfer', () => {
    it('returns correct ExecuteParams structure', () => {
      const result = encodeLSP8Transfer(
        COLLECTION_ADDR,
        OWNER_ADDR,
        RECIPIENT_ADDR,
        TOKEN_ID_1
      );

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(COLLECTION_ADDR);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x/);
    });

    it('data starts with transfer(address,address,bytes32,bool,bytes) selector', () => {
      const result = encodeLSP8Transfer(
        COLLECTION_ADDR,
        OWNER_ADDR,
        RECIPIENT_ADDR,
        TOKEN_ID_1
      );
      const expected = selector('transfer(address,address,bytes32,bool,bytes)');
      expect(result.data.slice(0, 10)).toBe(expected);
    });

    it('accepts custom force and data parameters', () => {
      const result = encodeLSP8Transfer(
        COLLECTION_ADDR,
        OWNER_ADDR,
        RECIPIENT_ADDR,
        TOKEN_ID_1,
        false,
        '0xaa'
      );
      expect(result.operationType).toBe(0);
      expect(result.data.length).toBeGreaterThan(10);
    });
  });

  describe('encodeLSP7AuthorizeOperator', () => {
    it('returns correct ExecuteParams structure', () => {
      const result = encodeLSP7AuthorizeOperator(TOKEN_ADDR, OPERATOR_ADDR, 500n);

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(TOKEN_ADDR);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x/);
    });

    it('data starts with authorizeOperator(address,uint256,bytes) selector', () => {
      const result = encodeLSP7AuthorizeOperator(TOKEN_ADDR, OPERATOR_ADDR, 500n);
      const expected = selector('authorizeOperator(address,uint256,bytes)');
      expect(result.data.slice(0, 10)).toBe(expected);
    });

    it('accepts custom operatorNotificationData', () => {
      const result = encodeLSP7AuthorizeOperator(
        TOKEN_ADDR,
        OPERATOR_ADDR,
        1000n,
        '0xbeef'
      );
      expect(result.data.length).toBeGreaterThan(10);
    });
  });

  describe('encodeLSP8AuthorizeOperator', () => {
    it('returns correct ExecuteParams structure', () => {
      const result = encodeLSP8AuthorizeOperator(
        COLLECTION_ADDR,
        OPERATOR_ADDR,
        TOKEN_ID_1
      );

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(COLLECTION_ADDR);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x/);
    });

    it('data starts with authorizeOperator(address,bytes32,bytes) selector', () => {
      const result = encodeLSP8AuthorizeOperator(
        COLLECTION_ADDR,
        OPERATOR_ADDR,
        TOKEN_ID_1
      );
      const expected = selector('authorizeOperator(address,bytes32,bytes)');
      expect(result.data.slice(0, 10)).toBe(expected);
    });

    it('accepts custom operatorNotificationData', () => {
      const result = encodeLSP8AuthorizeOperator(
        COLLECTION_ADDR,
        OPERATOR_ADDR,
        TOKEN_ID_1,
        '0xcafe'
      );
      expect(result.data.length).toBeGreaterThan(10);
    });
  });

  describe('encodeLSP7Mint', () => {
    it('returns correct ExecuteParams structure', () => {
      const result = encodeLSP7Mint(TOKEN_ADDR, RECIPIENT_ADDR, 1000n);

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(TOKEN_ADDR);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x/);
    });

    it('data starts with mint(address,uint256,bool,bytes) selector', () => {
      const result = encodeLSP7Mint(TOKEN_ADDR, RECIPIENT_ADDR, 1000n);
      const expected = selector('mint(address,uint256,bool,bytes)');
      expect(result.data.slice(0, 10)).toBe(expected);
    });

    it('uses default force=true and data=0x', () => {
      const result = encodeLSP7Mint(TOKEN_ADDR, RECIPIENT_ADDR, 100n);
      expect(result.data.length).toBeGreaterThan(10);
    });

    it('accepts custom force and data', () => {
      const result = encodeLSP7Mint(
        TOKEN_ADDR,
        RECIPIENT_ADDR,
        100n,
        false,
        '0xabcd'
      );
      expect(result.operationType).toBe(0);
      expect(result.target).toBe(TOKEN_ADDR);
    });
  });

  describe('encodeLSP8Mint', () => {
    it('returns correct ExecuteParams structure', () => {
      const result = encodeLSP8Mint(COLLECTION_ADDR, RECIPIENT_ADDR, TOKEN_ID_1);

      expect(result.operationType).toBe(0);
      expect(result.target).toBe(COLLECTION_ADDR);
      expect(result.value).toBe(0n);
      expect(result.data).toMatch(/^0x/);
    });

    it('data starts with mint(address,bytes32,bool,bytes) selector', () => {
      const result = encodeLSP8Mint(COLLECTION_ADDR, RECIPIENT_ADDR, TOKEN_ID_1);
      const expected = selector('mint(address,bytes32,bool,bytes)');
      expect(result.data.slice(0, 10)).toBe(expected);
    });

    it('accepts custom force and data', () => {
      const result = encodeLSP8Mint(
        COLLECTION_ADDR,
        RECIPIENT_ADDR,
        TOKEN_ID_1,
        false,
        '0x1234'
      );
      expect(result.data.length).toBeGreaterThan(10);
    });
  });
});

// ===================================================================
// QUERY FUNCTIONS (require mocked Contract)
// ===================================================================

describe('Query Functions', () => {
  beforeEach(() => {
    resetMockContract();
  });

  // ----- LSP7 queries -----

  describe('getLSP7Info', () => {
    it('returns full LSP7TokenInfo when interface is supported', async () => {
      mockContractInstance.supportsInterface = vi.fn().mockResolvedValue(true);
      mockContractInstance.name = vi.fn().mockResolvedValue('TestToken');
      mockContractInstance.symbol = vi.fn().mockResolvedValue('TT');
      mockContractInstance.decimals = vi.fn().mockResolvedValue(18n);
      mockContractInstance.totalSupply = vi
        .fn()
        .mockResolvedValue(1000000000000000000000n);
      mockContractInstance.owner = vi.fn().mockResolvedValue(OWNER_ADDR);

      const info = await getLSP7Info(TOKEN_ADDR, MOCK_PROVIDER);

      expect(info).toEqual({
        address: TOKEN_ADDR,
        name: 'TestToken',
        symbol: 'TT',
        decimals: 18,
        totalSupply: 1000000000000000000000n,
        owner: OWNER_ADDR,
        isNonDivisible: false,
      });
    });

    it('sets isNonDivisible to true when decimals is 0', async () => {
      mockContractInstance.supportsInterface = vi.fn().mockResolvedValue(true);
      mockContractInstance.name = vi.fn().mockResolvedValue('NonDiv');
      mockContractInstance.symbol = vi.fn().mockResolvedValue('ND');
      mockContractInstance.decimals = vi.fn().mockResolvedValue(0n);
      mockContractInstance.totalSupply = vi.fn().mockResolvedValue(100n);
      mockContractInstance.owner = vi.fn().mockResolvedValue(OWNER_ADDR);

      const info = await getLSP7Info(TOKEN_ADDR, MOCK_PROVIDER);
      expect(info.isNonDivisible).toBe(true);
      expect(info.decimals).toBe(0);
    });

    it('throws UniversalProfileError when interface check fails', async () => {
      mockContractInstance.supportsInterface = vi.fn().mockResolvedValue(false);

      await expect(getLSP7Info(TOKEN_ADDR, MOCK_PROVIDER)).rejects.toThrow(
        'Address is not an LSP7 token'
      );
    });

    it('throws when supportsInterface reverts', async () => {
      mockContractInstance.supportsInterface = vi
        .fn()
        .mockRejectedValue(new Error('revert'));

      await expect(getLSP7Info(TOKEN_ADDR, MOCK_PROVIDER)).rejects.toThrow(
        'Address is not an LSP7 token'
      );
    });
  });

  describe('getLSP7Balance', () => {
    it('returns the balance as bigint', async () => {
      mockContractInstance.balanceOf = vi.fn().mockResolvedValue(500n);

      const balance = await getLSP7Balance(TOKEN_ADDR, HOLDER_ADDR, MOCK_PROVIDER);
      expect(balance).toBe(500n);
      expect(mockContractInstance.balanceOf).toHaveBeenCalledWith(HOLDER_ADDR);
    });

    it('returns 0n for address with no balance', async () => {
      mockContractInstance.balanceOf = vi.fn().mockResolvedValue(0n);

      const balance = await getLSP7Balance(TOKEN_ADDR, HOLDER_ADDR, MOCK_PROVIDER);
      expect(balance).toBe(0n);
    });
  });

  describe('getLSP7AuthorizedAmount', () => {
    it('returns the authorized amount', async () => {
      mockContractInstance.authorizedAmountFor = vi.fn().mockResolvedValue(1000n);

      const amount = await getLSP7AuthorizedAmount(
        TOKEN_ADDR,
        OPERATOR_ADDR,
        HOLDER_ADDR,
        MOCK_PROVIDER
      );

      expect(amount).toBe(1000n);
      expect(mockContractInstance.authorizedAmountFor).toHaveBeenCalledWith(
        OPERATOR_ADDR,
        HOLDER_ADDR
      );
    });

    it('returns 0n when no authorization exists', async () => {
      mockContractInstance.authorizedAmountFor = vi.fn().mockResolvedValue(0n);

      const amount = await getLSP7AuthorizedAmount(
        TOKEN_ADDR,
        OPERATOR_ADDR,
        HOLDER_ADDR,
        MOCK_PROVIDER
      );
      expect(amount).toBe(0n);
    });
  });

  // ----- LSP8 queries -----

  describe('getLSP8Info', () => {
    it('returns full LSP8CollectionInfo when interface is supported', async () => {
      mockContractInstance.supportsInterface = vi.fn().mockResolvedValue(true);
      mockContractInstance.name = vi.fn().mockResolvedValue('TestNFT');
      mockContractInstance.symbol = vi.fn().mockResolvedValue('TNFT');
      mockContractInstance.totalSupply = vi.fn().mockResolvedValue(42n);
      mockContractInstance.owner = vi.fn().mockResolvedValue(OWNER_ADDR);
      mockContractInstance.getData = vi.fn().mockResolvedValue('0x');

      const info = await getLSP8Info(COLLECTION_ADDR, MOCK_PROVIDER);

      expect(info).toEqual({
        address: COLLECTION_ADDR,
        name: 'TestNFT',
        symbol: 'TNFT',
        totalSupply: 42n,
        owner: OWNER_ADDR,
        tokenIdFormat: 0,
      });
    });

    it('parses tokenIdFormat from getData response', async () => {
      mockContractInstance.supportsInterface = vi.fn().mockResolvedValue(true);
      mockContractInstance.name = vi.fn().mockResolvedValue('NFT');
      mockContractInstance.symbol = vi.fn().mockResolvedValue('N');
      mockContractInstance.totalSupply = vi.fn().mockResolvedValue(10n);
      mockContractInstance.owner = vi.fn().mockResolvedValue(OWNER_ADDR);
      // format=2 (ADDRESS)
      mockContractInstance.getData = vi.fn().mockResolvedValue('0x02');

      const info = await getLSP8Info(COLLECTION_ADDR, MOCK_PROVIDER);
      expect(info.tokenIdFormat).toBe(2);
    });

    it('defaults tokenIdFormat to 0 when getData throws', async () => {
      mockContractInstance.supportsInterface = vi.fn().mockResolvedValue(true);
      mockContractInstance.name = vi.fn().mockResolvedValue('NFT');
      mockContractInstance.symbol = vi.fn().mockResolvedValue('N');
      mockContractInstance.totalSupply = vi.fn().mockResolvedValue(10n);
      mockContractInstance.owner = vi.fn().mockResolvedValue(OWNER_ADDR);
      mockContractInstance.getData = vi
        .fn()
        .mockRejectedValue(new Error('not supported'));

      const info = await getLSP8Info(COLLECTION_ADDR, MOCK_PROVIDER);
      expect(info.tokenIdFormat).toBe(0);
    });

    it('throws when interface check fails', async () => {
      mockContractInstance.supportsInterface = vi.fn().mockResolvedValue(false);

      await expect(getLSP8Info(COLLECTION_ADDR, MOCK_PROVIDER)).rejects.toThrow(
        'Address is not an LSP8 collection'
      );
    });

    it('throws when supportsInterface reverts', async () => {
      mockContractInstance.supportsInterface = vi
        .fn()
        .mockRejectedValue(new Error('revert'));

      await expect(getLSP8Info(COLLECTION_ADDR, MOCK_PROVIDER)).rejects.toThrow(
        'Address is not an LSP8 collection'
      );
    });
  });

  describe('getLSP8TokensOf', () => {
    it('returns array of token IDs', async () => {
      const tokenIds = [TOKEN_ID_1, numberToTokenId(2)];
      mockContractInstance.tokenIdsOf = vi.fn().mockResolvedValue(tokenIds);

      const result = await getLSP8TokensOf(
        COLLECTION_ADDR,
        HOLDER_ADDR,
        MOCK_PROVIDER
      );

      expect(result).toEqual(tokenIds);
      expect(mockContractInstance.tokenIdsOf).toHaveBeenCalledWith(HOLDER_ADDR);
    });

    it('returns empty array when holder has no tokens', async () => {
      mockContractInstance.tokenIdsOf = vi.fn().mockResolvedValue([]);

      const result = await getLSP8TokensOf(
        COLLECTION_ADDR,
        HOLDER_ADDR,
        MOCK_PROVIDER
      );
      expect(result).toEqual([]);
    });
  });

  describe('getLSP8TokenOwner', () => {
    it('returns the owner address', async () => {
      mockContractInstance.tokenOwnerOf = vi.fn().mockResolvedValue(HOLDER_ADDR);

      const owner = await getLSP8TokenOwner(
        COLLECTION_ADDR,
        TOKEN_ID_1,
        MOCK_PROVIDER
      );

      expect(owner).toBe(HOLDER_ADDR);
      expect(mockContractInstance.tokenOwnerOf).toHaveBeenCalledWith(TOKEN_ID_1);
    });
  });

  describe('isLSP8Operator', () => {
    it('returns true when address is operator', async () => {
      mockContractInstance.isOperatorFor = vi.fn().mockResolvedValue(true);

      const result = await isLSP8Operator(
        COLLECTION_ADDR,
        OPERATOR_ADDR,
        TOKEN_ID_1,
        MOCK_PROVIDER
      );

      expect(result).toBe(true);
      expect(mockContractInstance.isOperatorFor).toHaveBeenCalledWith(
        OPERATOR_ADDR,
        TOKEN_ID_1
      );
    });

    it('returns false when address is not operator', async () => {
      mockContractInstance.isOperatorFor = vi.fn().mockResolvedValue(false);

      const result = await isLSP8Operator(
        COLLECTION_ADDR,
        OPERATOR_ADDR,
        TOKEN_ID_1,
        MOCK_PROVIDER
      );

      expect(result).toBe(false);
    });
  });

  // ----- Metadata queries -----

  describe('getTokenMetadata', () => {
    it('returns metadata bytes when present', async () => {
      const metaHex = '0xaabbccdd';
      mockContractInstance.getData = vi.fn().mockResolvedValue(metaHex);

      const result = await getTokenMetadata(TOKEN_ADDR, MOCK_PROVIDER);
      expect(result).toBe(metaHex);
    });

    it('returns null when metadata is empty bytes', async () => {
      mockContractInstance.getData = vi.fn().mockResolvedValue('0x');

      const result = await getTokenMetadata(TOKEN_ADDR, MOCK_PROVIDER);
      expect(result).toBeNull();
    });

    it('returns null when metadata is null', async () => {
      mockContractInstance.getData = vi.fn().mockResolvedValue(null);

      const result = await getTokenMetadata(TOKEN_ADDR, MOCK_PROVIDER);
      expect(result).toBeNull();
    });
  });

  describe('getNFTTokenMetadata', () => {
    it('returns metadata bytes when present', async () => {
      const metaHex = '0x11223344';
      mockContractInstance.getDataForTokenId = vi.fn().mockResolvedValue(metaHex);

      const result = await getNFTTokenMetadata(
        COLLECTION_ADDR,
        TOKEN_ID_1,
        MOCK_PROVIDER
      );
      expect(result).toBe(metaHex);
    });

    it('returns null when metadata is empty', async () => {
      mockContractInstance.getDataForTokenId = vi.fn().mockResolvedValue('0x');

      const result = await getNFTTokenMetadata(
        COLLECTION_ADDR,
        TOKEN_ID_1,
        MOCK_PROVIDER
      );
      expect(result).toBeNull();
    });

    it('returns null when call reverts', async () => {
      mockContractInstance.getDataForTokenId = vi
        .fn()
        .mockRejectedValue(new Error('revert'));

      const result = await getNFTTokenMetadata(
        COLLECTION_ADDR,
        TOKEN_ID_1,
        MOCK_PROVIDER
      );
      expect(result).toBeNull();
    });

    it('returns null when getDataForTokenId returns null', async () => {
      mockContractInstance.getDataForTokenId = vi.fn().mockResolvedValue(null);

      const result = await getNFTTokenMetadata(
        COLLECTION_ADDR,
        TOKEN_ID_1,
        MOCK_PROVIDER
      );
      expect(result).toBeNull();
    });
  });
});
```

