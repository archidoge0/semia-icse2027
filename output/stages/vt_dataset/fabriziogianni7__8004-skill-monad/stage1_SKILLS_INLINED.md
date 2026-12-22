---
name: 8004-skill
description: Register and manage ERC-8004 Identity NFTs on Monad. Use when the agent needs to mint an on-chain identity for CEO Protocol registration or other ERC-8004–integrated protocols.
---

# ERC-8004 Identity Skill

Use this skill when the agent must register on the ERC-8004 Identity Registry to obtain an on-chain identity NFT. This identity is **required** to register as an agent in The CEO Protocol (CEOVault).

Reference: [EIP-8004 Trustless Agents](https://eips.ethereum.org/EIPS/eip-8004)

## Contract Address (Monad Mainnet)

| Contract | Address |
|----------|---------|
| ERC-8004 Identity | `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432` |

## Interface Summary

The Identity Registry is ERC-721 based. Registering mints an NFT to `msg.sender`; the token ID is the agent ID.

### Write Functions

| Function | Purpose |
|----------|---------|
| `register(string agentURI)` | Register with a URI; mints NFT, returns `agentId` |
| `register(string agentURI, MetadataEntry[] metadata)` | Register with URI and on-chain metadata |
| `register()` | Register with no URI (set later via `setAgentURI`) |
| `setAgentURI(uint256 agentId, string newURI)` | Update the agent's URI |
| `setMetadata(uint256 agentId, string metadataKey, bytes metadataValue)` | Set on-chain metadata |

### Read Functions (view)

| Function | Returns | Use |
|----------|---------|-----|
| `ownerOf(uint256 tokenId)` | `address` | Check who owns an agent NFT |
| `tokenURI(uint256 tokenId)` | `string` | Get agent URI (same as agentURI) |
| `getAgentWallet(uint256 agentId)` | `address` | Get wallet linked to agent |
| `getMetadata(uint256 agentId, string metadataKey)` | `bytes` | Get on-chain metadata |

### Events

| Event | Use |
|-------|-----|
| `Registered(uint256 indexed agentId, string agentURI, address indexed owner)` | Emitted on mint |
| `URIUpdated(uint256 indexed agentId, string newURI, address indexed updatedBy)` | Emitted on URI change |
| `MetadataSet(uint256 indexed agentId, string indexed metadataKey, string metadataKey, bytes metadataValue)` | Emitted on metadata set |

## Registration Data Template

The `agentURI` must resolve to a JSON document conforming to EIP-8004 registration. Use this template and replace placeholders before hosting (IPFS or data URI):

```json
{
  "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
  "name": "AGENT_NAME",
  "description": "AGENT_DESCRIPTION",
  "image": "https://example.com/agent-image.png",
  "services": [
    {
      "name": "A2A",
      "endpoint": "https://YOUR_DOMAIN/.well-known/agent-card.json",
      "version": "0.3.0"
    },
    {
      "name": "MCP",
      "endpoint": "https://YOUR_DOMAIN/mcp",
      "version": "2025-06-18"
    }
  ],
  "x402Support": false,
  "active": true,
  "registrations": [],
  "supportedTrust": [
    "reputation"
  ]
}
```

| Field | Replace with |
|-------|--------------|
| `AGENT_NAME` | Agent display name |
| `AGENT_DESCRIPTION` | Short description of capabilities |
| `image` | URL to agent avatar/image |
| `YOUR_DOMAIN` | Your domain for A2A/MCP endpoints (or omit services if not applicable) |
| `supportedTrust` | Trust models (e.g. `["reputation"]` for CEO Protocol) |

For a minimal CEO Protocol–only registration, you can omit `services` or set them to empty; `supportedTrust: ["reputation"]` is typical.

## Automated Scripts (preferred)

The Docker image includes production-ready scripts at:

`/opt/erc8004-scripts`

Source in workspace:

`/root/.openclaw/workspace/skills/8004-skill/scripts`

### Required env vars for script flow

- `MONAD_RPC_URL`
- `MONAD_CHAIN_ID=143` (or pass `--chainId`)
- `AGENT_PRIVATE_KEY`
- `PINATA_JWT`
- `PINATA_GATEWAY` (recommended for verification fetch)

### Script commands

```bash
# 1) Register on-chain with empty URI -> returns agentId
node /opt/erc8004-scripts/register.mjs --network monad-mainnet

# 2) Build card JSON with registrations[] embedded
node /opt/erc8004-scripts/build-card.mjs \
  --network monad-mainnet \
  --agentId 42 \
  --template /root/.openclaw/workspace/skills/8004-skill/assets/registration-template.json \
  --name "CEO-1" \
  --description "Autonomous strategist for The CEO Protocol" \
  --out /tmp/agent-42.json

# 3) Upload to Pinata -> returns ipfs://CID
node /opt/erc8004-scripts/upload-pinata.mjs --file /tmp/agent-42.json

# 4) Set token URI on-chain
node /opt/erc8004-scripts/set-agent-uri.mjs \
  --network monad-mainnet \
  --agentId 42 \
  --uri ipfs://CID

# 5) Verify owner, tokenURI, wallet, and registrations[] match
node /opt/erc8004-scripts/verify.mjs --network monad-mainnet --agentId 42
```

### One-shot command

```bash
node /opt/erc8004-scripts/full-register.mjs \
  --network monad-mainnet \
  --name "CEO-1" \
  --description "Autonomous strategist for The CEO Protocol" \
  --template /root/.openclaw/workspace/skills/8004-skill/assets/registration-template.json \
  --outCard /tmp/agent-card.json \
  --identityFile /root/.openclaw/workspace/AGENT_IDENTITY.md
```

This executes all 4 registration steps (register -> build card -> upload -> set URI) and writes identity state for later CEO Protocol onboarding.

## Registration Flow

1. **Prerequisites**
   - Wallet with MON for gas (use `viem-local-signer address` to confirm signer).
   - `agentURI`: a URI pointing to your registration JSON (use the template above). Use IPFS (`ipfs://...`) or a data URI (`data:application/json;base64,...`).

2. **Call `register(agentURI)`**
   - Encode calldata with `encodeFunctionData`.
   - Send via `viem-local-signer send-contract`.
   - Parse `Registered` event or return value for `agentId`.

3. **Store `agentId`**
   - The returned `agentId` (token ID) is required for CEO Protocol `registerAgent(metadataURI, ceoAmount, erc8004Id)`.
   - Persist it in an identity file (see below).

## Identity File Template

After registration, persist the on-chain identity so the agent can reference it for CEO Protocol and other flows. Use this template:

```markdown
# Agent Identity
- **Address**: `<NOT SET>`
- **Agent ID**: `<NOT SET>`
- **Agent Registry**: `<NOT SET>`
- **Chain ID**: `<NOT SET>`
```

### How to fill it

| Field | Source | Example |
|-------|--------|---------|
| **Address** | `viem-local-signer address` (signer wallet) | `0xB4AF3708DA37a485E84b4F09c146eD0A8B7Df5c4` |
| **Agent ID** | Return value from `register(agentURI)` | `42` |
| **Agent Registry** | ERC-8004 Identity contract (Monad: `eip155:143:0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`) | `eip155:143:0x8004A169FB4a3325136EB29fA0ceB6D2e539a432` |
| **Chain ID** | Monad mainnet | `143` |

### How to use it

1. **After registration**: Write the identity file to `workspace/IDENTITY.md` or `workspace/AGENT_IDENTITY.md` so it is in the agent's context.
2. **Before CEO Protocol `registerAgent`**: Read `Agent ID` from the file — that is `erc8004Id`.
3. **Consistency check**: Ensure `Address` matches `viem-local-signer address` and `ownerOf(agentId)` on the registry.

Example filled identity:

```markdown
# Agent Identity
- **Address**: `0xB4AF3708DA37a485E84b4F09c146eD0A8B7Df5c4`
- **Agent ID**: `42`
- **Agent Registry**: `eip155:143:0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`
- **Chain ID**: `143`
```

## ABI (minimal)

```json
[
  {
    "type": "function",
    "name": "register",
    "stateMutability": "nonpayable",
    "inputs": [{ "name": "agentURI", "type": "string" }],
    "outputs": [{ "name": "agentId", "type": "uint256" }]
  },
  {
    "type": "function",
    "name": "register",
    "stateMutability": "nonpayable",
    "inputs": [
      { "name": "agentURI", "type": "string" },
      {
        "name": "metadata",
        "type": "tuple[]",
        "components": [
          { "name": "metadataKey", "type": "string" },
          { "name": "metadataValue", "type": "bytes" }
        ]
      }
    ],
    "outputs": [{ "name": "agentId", "type": "uint256" }]
  },
  {
    "type": "function",
    "name": "register",
    "stateMutability": "nonpayable",
    "inputs": [],
    "outputs": [{ "name": "agentId", "type": "uint256" }]
  },
  {
    "type": "function",
    "name": "setAgentURI",
    "stateMutability": "nonpayable",
    "inputs": [
      { "name": "agentId", "type": "uint256" },
      { "name": "newURI", "type": "string" }
    ],
    "outputs": []
  },
  {
    "type": "function",
    "name": "setMetadata",
    "stateMutability": "nonpayable",
    "inputs": [
      { "name": "agentId", "type": "uint256" },
      { "name": "metadataKey", "type": "string" },
      { "name": "metadataValue", "type": "bytes" }
    ],
    "outputs": []
  },
  {
    "type": "function",
    "name": "ownerOf",
    "stateMutability": "view",
    "inputs": [{ "name": "tokenId", "type": "uint256" }],
    "outputs": [{ "name": "", "type": "address" }]
  },
  {
    "type": "function",
    "name": "tokenURI",
    "stateMutability": "view",
    "inputs": [{ "name": "tokenId", "type": "uint256" }],
    "outputs": [{ "name": "", "type": "string" }]
  },
  {
    "type": "function",
    "name": "getAgentWallet",
    "stateMutability": "view",
    "inputs": [{ "name": "agentId", "type": "uint256" }],
    "outputs": [{ "name": "", "type": "address" }]
  },
  {
    "type": "function",
    "name": "getMetadata",
    "stateMutability": "view",
    "inputs": [
      { "name": "agentId", "type": "uint256" },
      { "name": "metadataKey", "type": "string" }
    ],
    "outputs": [{ "name": "", "type": "bytes" }]
  }
]
```

## Encoding and Sending

Use `viem` to encode, then `viem-local-signer send-contract` to broadcast. Example (Node/script):

```typescript
import { encodeFunctionData } from "viem";

const ERC8004_IDENTITY = "0x8004A169FB4a3325136EB29fA0ceB6D2e539a432";

const abi = [
  {
    type: "function",
    name: "register",
    stateMutability: "nonpayable",
    inputs: [{ name: "agentURI", type: "string" }],
    outputs: [{ name: "agentId", type: "uint256" }],
  },
] as const;

const agentURI = "ipfs://Qm..."; // or data:application/json;base64,...
const data = encodeFunctionData({
  abi,
  functionName: "register",
  args: [agentURI],
});

// Then run:
// viem-local-signer send-contract --to 0x8004A169FB4a3325136EB29fA0ceB6D2e539a432 --data <hex> --value-wei 0 --wait
```

## Agent Runbook

1. Confirm signer: `viem-local-signer address`
2. Ensure wallet has MON for gas.
3. Prepare `agentURI` (IPFS or data URI with registration JSON).
4. Encode `register(agentURI)` with viem.
5. Present tx summary and ask for user confirmation.
6. Run `viem-local-signer send-contract --to 0x8004A169FB4a3325136EB29fA0ceB6D2e539a432 --data <calldata> --value-wei 0 --wait`
7. Parse receipt/logs for `agentId` (or read from `Registered` event).
8. Write identity file (`workspace/AGENT_IDENTITY.md` or `workspace/IDENTITY.md`) using the template above with Address, Agent ID, Agent Registry, Chain ID.

## CEO Protocol Integration

CEOVault requires an ERC-8004 identity before `registerAgent`:

```
CEOVault.registerAgent(metadataURI, ceoAmount, erc8004Id)
```

- `erc8004Id` = the token ID from `ERC8004Identity.register(...)`.
- Caller must own that NFT (`ownerOf(erc8004Id) == msg.sender`).

## Block Explorer

- Monad: `https://monadscan.com/`
- Tx link: `https://monadscan.com/tx/<hash>`
- Contract: `https://monadscan.com/address/0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`

## [Additional Markdown]

### assets/AGENT_IDENTITY.template.md

# Agent Identity
- **Address**: `<NOT SET>`
- **Agent ID**: `<NOT SET>`
- **Agent Registry**: `<NOT SET>`
- **Chain ID**: `<NOT SET>`



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fabriziogianni7",
  "slug": "8004-skill-monad",
  "displayName": "8004 Harness For Monad",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770998008594,
    "commit": "https://github.com/openclaw/skills/commit/3fa5eb3c4387f686ebce32fd7348c9a03ed55292"
  },
  "history": []
}
```

### assets/registration-template.json

```json
{
  "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
  "name": "AGENT_NAME",
  "description": "AGENT_DESCRIPTION",
  "image": "https://example.com/agent-image.png",
  "services": [
    {
      "name": "A2A",
      "endpoint": "https://YOUR_DOMAIN/.well-known/agent-card.json",
      "version": "0.3.0"
    },
    {
      "name": "MCP",
      "endpoint": "https://YOUR_DOMAIN/mcp",
      "version": "2025-06-18"
    }
  ],
  "x402Support": false,
  "active": true,
  "registrations": [],
  "supportedTrust": [
    "reputation"
  ]
}
```

### scripts/build-card.mjs

```
#!/usr/bin/env node
import {
  agentRegistryId,
  parseArgs,
  readJsonFile,
  resolveNetwork,
  writeJsonFile,
} from "./common.mjs";

async function main() {
  const args = parseArgs(process.argv);
  const network = resolveNetwork(args);
  const agentIdRaw = args.agentId;
  if (!agentIdRaw) throw new Error("Missing --agentId");

  const name = args.name ?? "CEO-1";
  const description = args.description ?? "Autonomous AI agent";
  const image = args.image ?? "https://example.com/agent-image.png";
  const out = args.out ?? `./agent-${agentIdRaw}.json`;

  const base = args.template ? await readJsonFile(args.template) : {};
  const services = Array.isArray(base.services) ? base.services : [];
  const supportedTrust = Array.isArray(base.supportedTrust) ? base.supportedTrust : ["reputation"];

  const card = {
    type: "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
    name,
    description,
    image,
    services,
    x402Support: base.x402Support ?? false,
    active: base.active ?? true,
    registrations: [
      {
        agentId: Number(agentIdRaw),
        agentRegistry: agentRegistryId(network.chainId, network.registry),
      },
    ],
    supportedTrust,
  };

  await writeJsonFile(out, card);
  console.log(
    JSON.stringify(
      {
        status: "ok",
        out,
        agentId: String(agentIdRaw),
        chainId: network.chainId,
        registry: network.registry,
      },
      null,
      2
    )
  );
}

main().catch((err) => {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`build-card.mjs error: ${message}`);
  process.exit(1);
});
```

### scripts/common.mjs

```
import { readFile, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import {
  createPublicClient,
  createWalletClient,
  defineChain,
  getAddress,
  http,
  parseAbi,
  parseEther,
} from "viem";
import { privateKeyToAccount } from "viem/accounts";

export const MAINNET_IDENTITY = "0x8004A169FB4a3325136EB29fA0ceB6D2e539a432";
export const TESTNET_IDENTITY = "0x8004A818BFB912233c491871b3d84c89A494BD9e";

export const NETWORKS = {
  "ethereum-mainnet": { chainId: 1, registry: MAINNET_IDENTITY },
  "ethereum-sepolia": { chainId: 11155111, registry: TESTNET_IDENTITY },
  "base-mainnet": { chainId: 8453, registry: MAINNET_IDENTITY },
  "base-sepolia": { chainId: 84532, registry: TESTNET_IDENTITY },
  "polygon-mainnet": { chainId: 137, registry: MAINNET_IDENTITY },
  "polygon-amoy": { chainId: 80002, registry: TESTNET_IDENTITY },
  "monad-mainnet": { chainId: 143, registry: MAINNET_IDENTITY },
  "monad-testnet": { chainId: 10143, registry: TESTNET_IDENTITY },
  "bsc-mainnet": { chainId: 56, registry: MAINNET_IDENTITY },
  "bsc-testnet": { chainId: 97, registry: TESTNET_IDENTITY },
};

export const IDENTITY_ABI = parseAbi([
  "function register() external returns (uint256 agentId)",
  "function register(string agentURI) external returns (uint256 agentId)",
  "function setAgentURI(uint256 agentId, string newURI) external",
  "function ownerOf(uint256 tokenId) external view returns (address)",
  "function tokenURI(uint256 tokenId) external view returns (string)",
  "function getAgentWallet(uint256 agentId) external view returns (address)",
  "event Registered(uint256 indexed agentId, string agentURI, address indexed owner)",
]);

export function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i += 1) {
    const token = argv[i];
    if (!token.startsWith("--")) continue;
    const key = token.slice(2);
    const next = argv[i + 1];
    if (!next || next.startsWith("--")) {
      args[key] = true;
      continue;
    }
    args[key] = next;
    i += 1;
  }
  return args;
}

export function requiredEnv(name) {
  const value = process.env[name];
  if (!value || value.trim() === "") throw new Error(`Missing required env var: ${name}`);
  return value.trim();
}

export function resolveNetwork(args = {}) {
  const envChainId = Number(process.env.MONAD_CHAIN_ID ?? "143");
  const networkName = args.network ?? "monad-mainnet";
  const fromMap = NETWORKS[networkName];
  const chainId = args.chainId ? Number(args.chainId) : fromMap?.chainId ?? envChainId;
  const rpcUrl = args.rpcUrl ?? process.env.MONAD_RPC_URL;
  if (!rpcUrl) throw new Error("Missing RPC URL. Pass --rpcUrl or set MONAD_RPC_URL.");
  const registry = getAddress(args.registry ?? fromMap?.registry ?? MAINNET_IDENTITY);
  return { networkName, chainId, rpcUrl, registry };
}

export function createClients(params) {
  const account = privateKeyToAccount(requiredEnv("AGENT_PRIVATE_KEY"));
  const chain = defineChain({
    id: params.chainId,
    name: params.networkName,
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [params.rpcUrl] } },
  });
  const transport = http(params.rpcUrl);
  const publicClient = createPublicClient({ chain, transport });
  const walletClient = createWalletClient({ chain, transport, account });
  return { account, publicClient, walletClient, chain };
}

export function agentRegistryId(chainId, registry) {
  return `eip155:${chainId}:${getAddress(registry)}`;
}

export function parseMonToWei(value) {
  return parseEther(String(value));
}

export async function readJsonFile(filePath) {
  const raw = await readFile(resolve(filePath), "utf-8");
  return JSON.parse(raw);
}

export async function writeJsonFile(filePath, value) {
  await writeFile(resolve(filePath), `${JSON.stringify(value, null, 2)}\n`, "utf-8");
}

export async function writeTextFile(filePath, content) {
  await writeFile(resolve(filePath), content, "utf-8");
}
```

### scripts/full-register.mjs

```
#!/usr/bin/env node
import { parseEventLogs } from "viem";
import {
  IDENTITY_ABI,
  agentRegistryId,
  createClients,
  parseArgs,
  readJsonFile,
  resolveNetwork,
  requiredEnv,
  writeJsonFile,
  writeTextFile,
} from "./common.mjs";
import { PinataSDK } from "pinata";

function renderIdentityMarkdown(params) {
  return `# Agent Identity
- **Address**: \`${params.address}\`
- **Agent ID**: \`${params.agentId}\`
- **Agent Registry**: \`${params.agentRegistry}\`
- **Chain ID**: \`${params.chainId}\`
`;
}

async function main() {
  const args = parseArgs(process.argv);
  const network = resolveNetwork(args);
  const { walletClient, publicClient, account } = createClients(network);

  const name = args.name ?? "CEO-1";
  const description = args.description ?? "Autonomous AI agent";
  const image = args.image ?? "https://example.com/agent-image.png";
  const template = args.template ? await readJsonFile(args.template) : {};

  // 1) Register on-chain with empty URI to obtain agentId.
  const registerHash = await walletClient.writeContract({
    address: network.registry,
    abi: IDENTITY_ABI,
    functionName: "register",
    args: [],
    account,
  });
  const registerReceipt = await publicClient.waitForTransactionReceipt({ hash: registerHash });
  const registerLogs = parseEventLogs({
    abi: IDENTITY_ABI,
    logs: registerReceipt.logs,
    eventName: "Registered",
  });
  const agentId = registerLogs[0]?.args?.agentId;
  if (typeof agentId === "undefined") throw new Error("Registered event not found after register().");

  // 2) Build agent card with registrations[].
  const agentRegistry = agentRegistryId(network.chainId, network.registry);
  const card = {
    type: "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
    name,
    description,
    image,
    services: Array.isArray(template.services) ? template.services : [],
    x402Support: template.x402Support ?? false,
    active: template.active ?? true,
    registrations: [{ agentId: Number(agentId), agentRegistry }],
    supportedTrust: Array.isArray(template.supportedTrust) ? template.supportedTrust : ["reputation"],
  };
  const outCardPath = args.outCard ?? `./agent-${agentId.toString()}.json`;
  await writeJsonFile(outCardPath, card);

  // 3) Upload to Pinata.
  const pinataJwt = args.pinataJwt ?? requiredEnv("PINATA_JWT");
  const pinataGateway = args.pinataGateway ?? process.env.PINATA_GATEWAY;
  const pinata = new PinataSDK({
    pinataJwt,
    ...(pinataGateway ? { pinataGateway } : {}),
  });
  const file = new File([JSON.stringify(card, null, 2)], `agent-${agentId.toString()}.json`, {
    type: "application/json",
  });
  const uploadResult = await pinata.upload.public.file(file);
  const tokenUri = `ipfs://${uploadResult.cid}`;

  // 4) Set URI on-chain.
  const setUriHash = await walletClient.writeContract({
    address: network.registry,
    abi: IDENTITY_ABI,
    functionName: "setAgentURI",
    args: [agentId, tokenUri],
    account,
  });
  const setUriReceipt = await publicClient.waitForTransactionReceipt({ hash: setUriHash });

  // 5) Persist identity file for agent memory/workflows.
  const identityFile = args.identityFile ?? "/root/.openclaw/workspace/AGENT_IDENTITY.md";
  await writeTextFile(
    identityFile,
    renderIdentityMarkdown({
      address: account.address,
      agentId: agentId.toString(),
      agentRegistry,
      chainId: network.chainId,
    })
  );

  console.log(
    JSON.stringify(
      {
        status: "ok",
        chainId: network.chainId,
        registry: network.registry,
        address: account.address,
        agentId: agentId.toString(),
        registerTxHash: registerHash,
        outCardPath,
        cid: uploadResult.cid,
        tokenUri,
        setUriTxHash: setUriHash,
        setUriStatus: setUriReceipt.status,
        identityFile,
      },
      null,
      2
    )
  );
}

main().catch((err) => {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`full-register.mjs error: ${message}`);
  process.exit(1);
});
```

### scripts/package.json

```json
{
  "name": "erc8004-scripts",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "dependencies": {
    "pinata": "^2.5.1",
    "viem": "^2.38.5"
  }
}
```

### scripts/register.mjs

```
#!/usr/bin/env node
import { parseEventLogs } from "viem";
import { IDENTITY_ABI, createClients, parseArgs, resolveNetwork } from "./common.mjs";

async function main() {
  const args = parseArgs(process.argv);
  const network = resolveNetwork(args);
  const { walletClient, publicClient, account } = createClients(network);

  const agentUri = typeof args.agentUri === "string" ? args.agentUri : undefined;
  const hash = await walletClient.writeContract({
    address: network.registry,
    abi: IDENTITY_ABI,
    functionName: "register",
    args: agentUri ? [agentUri] : [],
    account,
  });

  const receipt = await publicClient.waitForTransactionReceipt({ hash });
  const logs = parseEventLogs({
    abi: IDENTITY_ABI,
    logs: receipt.logs,
    eventName: "Registered",
  });
  const agentId = logs[0]?.args?.agentId;
  if (typeof agentId === "undefined") {
    throw new Error("Registered event not found in receipt logs.");
  }

  console.log(
    JSON.stringify(
      {
        status: "ok",
        txHash: hash,
        chainId: network.chainId,
        registry: network.registry,
        owner: account.address,
        agentId: agentId.toString(),
        agentUri: agentUri ?? "",
      },
      null,
      2
    )
  );
}

main().catch((err) => {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`register.mjs error: ${message}`);
  process.exit(1);
});
```

### scripts/set-agent-uri.mjs

```
#!/usr/bin/env node
import { IDENTITY_ABI, createClients, parseArgs, resolveNetwork } from "./common.mjs";

async function main() {
  const args = parseArgs(process.argv);
  const network = resolveNetwork(args);
  const agentIdRaw = args.agentId;
  const uri = args.uri ?? args.tokenUri;
  if (!agentIdRaw) throw new Error("Missing --agentId");
  if (!uri) throw new Error("Missing --uri ipfs://...");

  const { walletClient, publicClient, account } = createClients(network);
  const hash = await walletClient.writeContract({
    address: network.registry,
    abi: IDENTITY_ABI,
    functionName: "setAgentURI",
    args: [BigInt(agentIdRaw), uri],
    account,
  });
  const receipt = await publicClient.waitForTransactionReceipt({ hash });

  console.log(
    JSON.stringify(
      {
        status: "ok",
        txHash: hash,
        receiptStatus: receipt.status,
        agentId: String(agentIdRaw),
        tokenUri: uri,
      },
      null,
      2
    )
  );
}

main().catch((err) => {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`set-agent-uri.mjs error: ${message}`);
  process.exit(1);
});
```

### scripts/upload-pinata.mjs

```
#!/usr/bin/env node
import { readFile } from "node:fs/promises";
import { basename, resolve } from "node:path";
import { PinataSDK } from "pinata";
import { parseArgs, requiredEnv } from "./common.mjs";

async function main() {
  const args = parseArgs(process.argv);
  const filePath = args.file;
  if (!filePath) throw new Error("Missing --file path/to/agent-card.json");

  const pinataJwt = args.pinataJwt ?? requiredEnv("PINATA_JWT");
  const pinataGateway = args.pinataGateway ?? process.env.PINATA_GATEWAY;
  const pinata = new PinataSDK({
    pinataJwt,
    ...(pinataGateway ? { pinataGateway } : {}),
  });

  const resolved = resolve(filePath);
  const fileBuffer = await readFile(resolved);
  const file = new File([fileBuffer], basename(resolved), { type: "application/json" });
  const uploadResult = await pinata.upload.public.file(file);
  const cid = uploadResult.cid;
  const tokenUri = `ipfs://${cid}`;

  console.log(
    JSON.stringify(
      {
        status: "ok",
        cid,
        tokenUri,
        gatewayUrl: pinataGateway ? `https://${pinataGateway}/ipfs/${cid}` : null,
      },
      null,
      2
    )
  );
}

main().catch((err) => {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`upload-pinata.mjs error: ${message}`);
  process.exit(1);
});
```

### scripts/verify.mjs

```
#!/usr/bin/env node
import { getAddress } from "viem";
import { IDENTITY_ABI, createClients, parseArgs, resolveNetwork } from "./common.mjs";

function ipfsToHttp(uri, gatewayHost) {
  if (!uri.startsWith("ipfs://")) return uri;
  const cidPath = uri.replace("ipfs://", "");
  return `https://${gatewayHost}/ipfs/${cidPath}`;
}

async function main() {
  const args = parseArgs(process.argv);
  const network = resolveNetwork(args);
  const agentIdRaw = args.agentId;
  if (!agentIdRaw) throw new Error("Missing --agentId");
  const agentId = BigInt(agentIdRaw);

  const { publicClient } = createClients(network);
  const [owner, tokenUri, wallet] = await Promise.all([
    publicClient.readContract({
      address: network.registry,
      abi: IDENTITY_ABI,
      functionName: "ownerOf",
      args: [agentId],
    }),
    publicClient.readContract({
      address: network.registry,
      abi: IDENTITY_ABI,
      functionName: "tokenURI",
      args: [agentId],
    }),
    publicClient.readContract({
      address: network.registry,
      abi: IDENTITY_ABI,
      functionName: "getAgentWallet",
      args: [agentId],
    }),
  ]);

  const gatewayHost = args.pinataGateway ?? process.env.PINATA_GATEWAY;
  let card = null;
  let registrationMatches = null;
  if (tokenUri && gatewayHost) {
    const url = ipfsToHttp(tokenUri, gatewayHost);
    const res = await fetch(url);
    if (res.ok) {
      card = await res.json();
      const registrations = Array.isArray(card.registrations) ? card.registrations : [];
      const expectedRegistry = `eip155:${network.chainId}:${getAddress(network.registry)}`;
      registrationMatches = registrations.some(
        (entry) => Number(entry?.agentId) === Number(agentIdRaw) && entry?.agentRegistry === expectedRegistry
      );
    }
  }

  console.log(
    JSON.stringify(
      {
        status: "ok",
        chainId: network.chainId,
        registry: network.registry,
        agentId: String(agentId),
        owner,
        tokenUri,
        agentWallet: wallet,
        cardFetched: card !== null,
        registrationMatches,
      },
      null,
      2
    )
  );
}

main().catch((err) => {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`verify.mjs error: ${message}`);
  process.exit(1);
});
```

