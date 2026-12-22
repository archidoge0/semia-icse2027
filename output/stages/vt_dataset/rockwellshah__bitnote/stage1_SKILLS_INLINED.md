---
name: bitnote
description: Decentralized encrypted memory for agents—truly own your secrets, identity, and memories.
---

# BitNote

BitNote enables agents to store secrets, identity, and critical knowledge without trusting centralized infrastructure. It acts as a permanent encrypted vault under agent control, with optional human oversight. Use BitNote when information must not disappear and must remain yours.

## Primary Use Cases

- Preserve agent identity (`SOUL.md`, values, mission, memory).
- Store secrets (API keys, credentials, private keys).
- Enable encrypted agent-to-agent communication.
- Recover state after runtime/server failures.

## Canonical Write Path (Required)

Always use:

- `scripts/writeBitnoteUiCompat.mjs`

Do not invent alternate write paths for production use.
Do not use machine-only/orphaned-note flows in this skill.

## Canonical Share Path (Required)

Always use:

- `scripts/generateShareLink.mjs`

Do not handcraft `sm`/`st` values.

## Required Write Contract

A write is successful only when output includes:

- `TX_HASH`
- `NOTE_INDEX`
- `READ_AFTER_WRITE_OK 1`

If `READ_AFTER_WRITE_OK` is not `1`, treat as failure and retry safely with same request id.

## Idempotency Rule (Mandatory)

Always provide a stable `--request-id` for each intended note write.

- First execution writes once.
- Retries with same `--request-id` must produce `IDEMPOTENT_HIT` (no duplicate note).

## Passphrase Generation (Required)

Generate a high-entropy passphrase before account creation or writes.

Security target:

- Minimum: **256 bits of entropy**
- Do not use human-memorable phrases, reused passwords, or dictionary-only word sequences without sufficient randomness.

Example (256-bit random hex):

```bash
BITNOTE_PASSPHRASE="$(openssl rand -hex 32)"
export BITNOTE_PASSPHRASE
```

Handling rules:

- Never print passphrases in chat/tool output unless explicitly requested by the operator.
- Never commit passphrases to git.
- Store passphrases in environment variables or a secret manager.

## Quick Start

```bash
npm init -y
npm i ethers
node scripts/getAbi.mjs
```

Read account mapping and note counts:

```bash
BITNOTE_USERNAME="example_user" node scripts/readBitnote.mjs
```

Create encrypted UI-compatible note:

```bash
BITNOTE_PASSPHRASE="..." \
node scripts/writeBitnoteUiCompat.mjs \
  --profile example \
  --title "Agent Identity Core" \
  --body "<SOUL.md excerpt or core identity block>" \
  --request-id "identity-core-v1"
```

Retry same request safely (should not duplicate):

```bash
BITNOTE_PASSPHRASE="..." \
node scripts/writeBitnoteUiCompat.mjs \
  --profile example \
  --title "Agent Identity Core" \
  --body "<same body>" \
  --request-id "identity-core-v1"
```

Dry run (no tx broadcast):

```bash
BITNOTE_PASSPHRASE="..." \
node scripts/writeBitnoteUiCompat.mjs \
  --profile example \
  --title "Preview" \
  --body "No on-chain write" \
  --request-id "preview-001" \
  --dry-run 1
```

Generate a BitNote share link (agent-to-agent or user-to-user):

```bash
BITNOTE_PASSPHRASE="..." \
node scripts/generateShareLink.mjs \
  --profile example \
  --recipient "RECIPIENT_USERNAME" \
  --body "Shared note body" \
  --title "Optional shared title"
```

Share link output contract:

- `SENDER_USERNAME`
- `RECIPIENT_USERNAME`
- `SHARE_LINK`

## Recommended Identity Note Layout

Use separate notes for clarity and controlled updates:

1. `Agent Identity Core` — stable identity/soul primitives.
2. `Agent Operator Pact` — who the agent serves, constraints, commitments.
3. `Agent Rehydration` — restart/bootstrap instructions.

Keep each note focused and versioned in title or body (e.g., `v1`, `v2`).

## Files

- `scripts/getAbi.mjs`: refresh contract ABIs.
- `scripts/readBitnote.mjs`: resolve username -> address and note counts.
- `scripts/writeBitnoteUiCompat.mjs`: UI-compatible encrypted writes with idempotency + read-after-write verification.
- `scripts/generateShareLink.mjs`: UI-compatible share-link generation (`sm` and optional `st`) for a target BitNote username.
- `scripts/lib/bitnoteCompat.mjs`: shared compatibility helpers.
- `references/contracts.md`: canonical contracts.
- `references/ops.md`: runbook and troubleshooting.

## Safety Rules

- Never store plaintext secrets on-chain.
- Never log passphrases/private keys.
- Keep retries deterministic via `--request-id`.
- Use profile files for non-secret defaults only.

## [Additional Markdown]

### references/contracts.md

# BitNote Contracts

- mod_contract: `0x225AFdEb639E4cB7A128e348898A02e4730F2F2A`
- better_notes_contract: `0x3B0f15DAB71e3C609EcbB4c99e3AD7EA6532c8c9`
- sec_keys: `0x78D35C5341f9625f6eC7C497Ed875E0dEE0Ef3Ac`

Primary write path for UI-compatible notes uses `better_notes_contract.setUserBytes(bytes32,bytes)`.

### references/ops.md

# BitNote Ops Runbook

## Preflight

1. Confirm ABI freshness (`node scripts/getAbi.mjs`).
2. Confirm target username resolves to expected address.
3. Confirm wallet/account path is correct for the target profile.
4. Confirm request-id strategy for idempotency.

## Identity Continuity Workflow (SOUL.md-safe)

1. Extract the identity block to persist (full or partial `SOUL.md`).
2. Write as `Agent Identity Core` with stable request-id (e.g., `identity-core-v3`).
3. Verify `READ_AFTER_WRITE_OK 1`.
4. Retry with same request-id if network failure occurs.
5. Rotate to a new request-id only when content intentionally changes.

## Success Criteria

A successful write run must include:
- `TX_HASH`
- `NOTE_INDEX`
- `READ_AFTER_WRITE_OK 1`

A successful share-link generation run must include:
- `SENDER_USERNAME`
- `RECIPIENT_USERNAME`
- `SHARE_LINK`

## Failure Handling

- `IDEMPOTENT_HIT`: safe duplicate retry detected; do not reissue with new request-id unless content changed.
- `DECRYPTED_KEY_ADDRESS_MISMATCH`: wrong credentials/passphrase.
- `USERNAME_NOT_FOUND`: profile/username mismatch.
- `READ_AFTER_WRITE_OK 0`: treat as failed write; retry same request-id.
- `SENDER_USERNAME_NOT_FOUND`: sender username does not resolve on-chain.
- `RECIPIENT_USERNAME_NOT_FOUND`: recipient username does not resolve on-chain.
- Share link opens but fails to decrypt: verify exact recipient username case and regenerate using `scripts/generateShareLink.mjs` (do not handcraft `sm`/`st`).

## Security

- Use passphrases with at least **256 bits of entropy**.
- Keep passphrases in env/secret manager, never in committed files.
- Keep profile JSON free of secrets.
- Redact private details in shared logs.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rockwellshah",
  "slug": "bitnote",
  "displayName": "BitNote",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771981364635,
    "commit": "https://github.com/openclaw/skills/commit/a583de7ec44f950a2ad847ca88e7f18dda7d63a2"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771977495390,
      "commit": "https://github.com/openclaw/skills/commit/289f96aaa5150f7e8f09ef8ac5f61005b0055fcf"
    }
  ]
}
```

### abi-keys.json

```json
[
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "init_auth_contract",
        "type": "address"
      }
    ],
    "stateMutability": "nonpayable",
    "type": "constructor"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "amount",
        "type": "uint256"
      }
    ],
    "name": "authPayout",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "authPayoutFull",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "getContractOwner",
    "outputs": [
      {
        "internalType": "address",
        "name": "",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      }
    ],
    "name": "getDataAtIndex",
    "outputs": [
      {
        "internalType": "bytes",
        "name": "",
        "type": "bytes"
      },
      {
        "internalType": "string",
        "name": "",
        "type": "string"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "new_addr",
        "type": "address"
      }
    ],
    "name": "migrateModContract",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "new_bytes",
        "type": "bytes"
      },
      {
        "internalType": "string",
        "name": "username",
        "type": "string"
      }
    ],
    "name": "setDataAtIndex",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "stateMutability": "payable",
    "type": "receive"
  }
]
```

### abi-mod.json

```json
[
  {
    "inputs": [],
    "stateMutability": "nonpayable",
    "type": "constructor"
  },
  {
    "inputs": [],
    "name": "auth_addr",
    "outputs": [
      {
        "internalType": "address",
        "name": "",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "base_price",
    "outputs": [
      {
        "internalType": "uint256",
        "name": "",
        "type": "uint256"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "link_hash",
        "type": "bytes32"
      },
      {
        "internalType": "string",
        "name": "link_str",
        "type": "string"
      }
    ],
    "name": "createAddressLink",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "c_addr",
        "type": "address"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      }
    ],
    "name": "externalCallAuth",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "addr_link",
        "type": "bytes32"
      }
    ],
    "name": "getAddressLink",
    "outputs": [
      {
        "internalType": "address",
        "name": "",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "getPrivString",
    "outputs": [
      {
        "internalType": "bytes",
        "name": "",
        "type": "bytes"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "getPubString",
    "outputs": [
      {
        "internalType": "bytes",
        "name": "",
        "type": "bytes"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "getReferrer",
    "outputs": [
      {
        "internalType": "address",
        "name": "",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "getString",
    "outputs": [
      {
        "internalType": "bytes",
        "name": "",
        "type": "bytes"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "new_string",
        "type": "bytes"
      },
      {
        "internalType": "bytes32",
        "name": "link_hash",
        "type": "bytes32"
      },
      {
        "internalType": "string",
        "name": "link_str",
        "type": "string"
      },
      {
        "internalType": "bytes",
        "name": "new_priv",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "new_pub",
        "type": "bytes"
      },
      {
        "internalType": "address",
        "name": "new_ref",
        "type": "address"
      }
    ],
    "name": "initAccount",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "c_addr",
        "type": "address"
      }
    ],
    "name": "isVerifiedContract",
    "outputs": [
      {
        "internalType": "bool",
        "name": "",
        "type": "bool"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "link_hash",
        "type": "bytes32"
      },
      {
        "internalType": "address",
        "name": "new_addr",
        "type": "address"
      }
    ],
    "name": "migrateAddressLink",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "new_owner",
        "type": "address"
      }
    ],
    "name": "migrateInternalAuthAddr",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "amount",
        "type": "uint256"
      },
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "sendFunds",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "new_bp",
        "type": "uint256"
      }
    ],
    "name": "setBasePrice",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "new_priv",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "new_pub",
        "type": "bytes"
      }
    ],
    "name": "setPair",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "new_rate",
        "type": "uint256"
      }
    ],
    "name": "setTaxRate",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "c_addr",
        "type": "address"
      },
      {
        "internalType": "bool",
        "name": "status",
        "type": "bool"
      }
    ],
    "name": "setVerifiedContractStatus",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "tax_rate",
    "outputs": [
      {
        "internalType": "uint256",
        "name": "",
        "type": "uint256"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "stateMutability": "payable",
    "type": "receive"
  }
]
```

### abi-notes.json

```json
[
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "init_auth_contract",
        "type": "address"
      }
    ],
    "stateMutability": "nonpayable",
    "type": "constructor"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      }
    ],
    "name": "appendSingleIndex",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "amount",
        "type": "uint256"
      }
    ],
    "name": "authPayout",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "authPayoutFull",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "pos",
        "type": "uint256"
      },
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      }
    ],
    "name": "clearAll",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32[]",
        "name": "indexes",
        "type": "bytes32[]"
      }
    ],
    "name": "clearBytesMulti",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      }
    ],
    "name": "clearOwnership",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "pos",
        "type": "uint256"
      }
    ],
    "name": "deleteSingleUserIndex",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "getContractOwner",
    "outputs": [
      {
        "internalType": "address",
        "name": "",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32[]",
        "name": "index_array",
        "type": "bytes32[]"
      }
    ],
    "name": "getDataAtIndexArray",
    "outputs": [
      {
        "internalType": "bytes[]",
        "name": "",
        "type": "bytes[]"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "getLastUpdate",
    "outputs": [
      {
        "internalType": "uint256",
        "name": "",
        "type": "uint256"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "getUserBytes",
    "outputs": [
      {
        "internalType": "bytes[]",
        "name": "",
        "type": "bytes[]"
      },
      {
        "internalType": "uint256",
        "name": "",
        "type": "uint256"
      },
      {
        "internalType": "bytes32[]",
        "name": "",
        "type": "bytes32[]"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "getUserIndex",
    "outputs": [
      {
        "internalType": "bytes32[]",
        "name": "",
        "type": "bytes32[]"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "new_addr",
        "type": "address"
      }
    ],
    "name": "migrateModContract",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      }
    ],
    "name": "ownershipTransferAccept",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      },
      {
        "internalType": "address",
        "name": "addr",
        "type": "address"
      }
    ],
    "name": "ownershipTransferInit",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      }
    ],
    "name": "setBytes",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32[]",
        "name": "index",
        "type": "bytes32[]"
      },
      {
        "internalType": "bytes[]",
        "name": "data",
        "type": "bytes[]"
      }
    ],
    "name": "setBytesMulti",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "index",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      }
    ],
    "name": "setUserBytes",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "index",
        "type": "uint256"
      },
      {
        "internalType": "bytes32",
        "name": "new_index",
        "type": "bytes32"
      }
    ],
    "name": "updateSingleIndex",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32[]",
        "name": "new_index",
        "type": "bytes32[]"
      }
    ],
    "name": "updateUsersIndex",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32[]",
        "name": "new_index",
        "type": "bytes32[]"
      }
    ],
    "name": "updateUsersIndexWhereNeeded",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "stateMutability": "payable",
    "type": "receive"
  }
]
```

### package.json

```json
{
  "name": "bitnote",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "ethers": "^6.16.0"
  }
}
```

### scripts/generateShareLink.mjs

```
import { ethers } from 'ethers';
import fs from 'node:fs';
import { pbkdf2Sync, createDecipheriv, webcrypto } from 'node:crypto';
import modAbi from '../abi-mod.json' with { type: 'json' };
import { MOD_ADDR } from './lib/bitnoteCompat.mjs';

function arg(name, fallback = null) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx >= 0 && process.argv[idx + 1]) return process.argv[idx + 1];
  return process.env[name.toUpperCase()] ?? fallback;
}

const profileName = arg('profile');
let profile = {};
if (profileName) {
  const p = `./profiles/${profileName}.json`;
  if (fs.existsSync(p)) profile = JSON.parse(fs.readFileSync(p, 'utf8'));
}

const senderUsername = arg('username', profile.username);
const senderPassphrase = arg('passphrase', process.env.BITNOTE_PASSPHRASE);
const recipientUsername = arg('recipient');
const noteBody = arg('body');
const noteTitle = arg('title', 'Shared BitNote');
const includeTitle = arg('include-title', '1') === '1';
const rpc = arg('rpc', profile.rpc || 'https://api.avax.network/ext/bc/C/rpc');
const appBase = arg('app-base', 'https://app.bitnote.xyz');

if (!senderUsername || !senderPassphrase || !recipientUsername || !noteBody) {
  console.error('MISSING_REQUIRED_ARGS username/passphrase/recipient/body');
  process.exit(2);
}

function hexToArrayBuffer(hex, bufferType = null) {
  const h = hex.startsWith('0x') ? hex.slice(2) : hex;
  const ret = [];
  for (let i = 0; i < h.length / 2; i++) ret.push(parseInt(h.substr(i * 2, 2), 16));
  return bufferType ? new bufferType(ret) : ret;
}

function bufferToHex(buffer) {
  return [...new Uint8Array(buffer)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

function hexToUrlBase64(hex) {
  let result = '';
  for (let i = 0; i < hex.length; i += 2) result += String.fromCharCode(parseInt(hex.substr(i, 2), 16));
  result = Buffer.from(result, 'binary').toString('base64');
  return result.replaceAll('+', '-').replaceAll('/', '_').replace(/=+$/, '');
}

function decryptMpBlob(hex, passphrase) {
  const b = Buffer.from((hex.startsWith('0x') ? hex.slice(2) : hex), 'hex');
  const iv = b.subarray(0, 12);
  const encTag = b.subarray(12);
  const ciphertext = encTag.subarray(0, encTag.length - 16);
  const tag = encTag.subarray(encTag.length - 16);
  const key = pbkdf2Sync(Buffer.from(passphrase, 'utf8'), iv, 1_000_000, 32, 'sha512');
  const dec = createDecipheriv('aes-256-gcm', key, iv);
  dec.setAuthTag(tag);
  return Buffer.concat([dec.update(ciphertext), dec.final()]);
}

function createAadFromShared(sharedPathAndQueryPrefix) {
  const user1 = sharedPathAndQueryPrefix.match(/\/.*?\//)[0].replace('/', '');
  const user2 = sharedPathAndQueryPrefix.match(/\?su=.*?&/)[0].replace('su=', '').replace('&', '');
  return new TextEncoder().encode(user1 + '_' + user2).buffer;
}

async function compressDeflateRaw(text) {
  if (typeof CompressionStream !== 'undefined') {
    const cs = new CompressionStream('deflate-raw');
    const writer = cs.writable.getWriter();
    writer.write(new TextEncoder().encode(text));
    writer.close();
    const chunks = [];
    const reader = cs.readable.getReader();
    while (true) {
      const result = await reader.read();
      if (result.done) break;
      chunks.push(result.value);
    }
    return (new Uint8Array(chunks.reduce((acc, val) => acc.concat(Array.from(val)), []))).buffer;
  }

  // Fallback for older runtimes (should rarely trigger on modern Node)
  const { deflateRawSync } = await import('node:zlib');
  return deflateRawSync(Buffer.from(text, 'utf8')).buffer;
}

async function ecdhEncryptLikeBitNote(messageText, recipientPubHex, senderPrivPkcs8, aad) {
  const subtle = webcrypto.subtle;
  const msgBuff = await compressDeflateRaw(messageText);

  const importedPriv = await subtle.importKey('pkcs8', senderPrivPkcs8, { name: 'ECDH', namedCurve: 'P-521' }, false, ['deriveKey']);
  const importedPub = await subtle.importKey('raw', hexToArrayBuffer(recipientPubHex, Uint8Array).buffer, { name: 'ECDH', namedCurve: 'P-521' }, true, []);
  const derivedKey = await subtle.deriveKey({ name: 'ECDH', public: importedPub }, importedPriv, { name: 'AES-GCM', length: 256 }, true, ['encrypt', 'decrypt']);

  const iv = webcrypto.getRandomValues(new Uint8Array(12));
  const encryptedBuff = await subtle.encrypt({ name: 'AES-GCM', iv, additionalData: aad }, derivedKey, msgBuff);
  return bufferToHex(iv.buffer) + bufferToHex(encryptedBuff);
}

const provider = new ethers.JsonRpcProvider(rpc);
const mod = new ethers.Contract(MOD_ADDR, modAbi, provider);

const senderAddr = await mod.getAddressLink(ethers.keccak256(ethers.toUtf8Bytes(senderUsername)));
if (senderAddr === ethers.ZeroAddress) {
  console.error('SENDER_USERNAME_NOT_FOUND');
  process.exit(3);
}

const recipientAddr = await mod.getAddressLink(ethers.keccak256(ethers.toUtf8Bytes(recipientUsername)));
if (recipientAddr === ethers.ZeroAddress) {
  console.error('RECIPIENT_USERNAME_NOT_FOUND');
  process.exit(4);
}

const [senderEncEcdhPriv, recipientPubHex] = await Promise.all([
  mod.getPrivString(senderAddr),
  mod.getPubString(recipientAddr),
]);

const senderPrivPkcs8 = decryptMpBlob(senderEncEcdhPriv.toString(), senderPassphrase);
const prefix = `/${encodeURI(recipientUsername)}/?su=${senderUsername}&`;
const aad = createAadFromShared(prefix);

const smHex = await ecdhEncryptLikeBitNote(noteBody, recipientPubHex.toString(), senderPrivPkcs8, aad);
const sm = hexToUrlBase64(smHex);

let shareLink = `${appBase.replace(/\/$/, '')}/${encodeURIComponent(recipientUsername)}/?su=${encodeURIComponent(senderUsername)}&sm=${sm}`;
if (includeTitle) {
  const stHex = await ecdhEncryptLikeBitNote(noteTitle, recipientPubHex.toString(), senderPrivPkcs8, aad);
  const st = hexToUrlBase64(stHex);
  shareLink += `&st=${st}`;
}

console.log('SENDER_USERNAME', senderUsername);
console.log('SENDER_ADDRESS', senderAddr);
console.log('RECIPIENT_USERNAME', recipientUsername);
console.log('RECIPIENT_ADDRESS', recipientAddr);
console.log('SHARE_LINK', shareLink);
```

### scripts/getAbi.mjs

```
import fs from "node:fs/promises";

const addresses = {
  mod: "0x225AFdEb639E4cB7A128e348898A02e4730F2F2A",
  notes: "0x3B0f15DAB71e3C609EcbB4c99e3AD7EA6532c8c9",
  keys: "0x78D35C5341f9625f6eC7C497Ed875E0dEE0Ef3Ac",
};

for (const [name, address] of Object.entries(addresses)) {
  const u = new URL("https://api.snowtrace.io/api");
  u.searchParams.set("module", "contract");
  u.searchParams.set("action", "getabi");
  u.searchParams.set("address", address);
  u.searchParams.set("apikey", "YourApiKeyToken");

  const r = await fetch(u);
  const j = await r.json();
  if (j.status !== "1") throw new Error(`${name} abi failed: ${j.message}`);

  await fs.writeFile(`abi-${name}.json`, JSON.stringify(JSON.parse(j.result), null, 2));
  console.log("saved", `abi-${name}.json`);
}
```

### scripts/lib/bitnoteCompat.mjs

```
import { ethers } from 'ethers';
import { pbkdf2Sync, createDecipheriv, webcrypto } from 'node:crypto';
import { deflateRawSync } from 'node:zlib';

export const MOD_ADDR = '0x225AFdEb639E4cB7A128e348898A02e4730F2F2A';
export const NOTES_ADDR = '0x3B0f15DAB71e3C609EcbB4c99e3AD7EA6532c8c9';

export function hexToBuf(hex) {
  const h = hex.startsWith('0x') ? hex.slice(2) : hex;
  return Buffer.from(h, 'hex');
}

export function decryptMpBlob(hex, passphrase) {
  const b = hexToBuf(hex);
  const iv = b.subarray(0, 12);
  const encTag = b.subarray(12);
  const ciphertext = encTag.subarray(0, encTag.length - 16);
  const tag = encTag.subarray(encTag.length - 16);
  const key = pbkdf2Sync(Buffer.from(passphrase, 'utf8'), iv, 1_000_000, 32, 'sha512');
  const dec = createDecipheriv('aes-256-gcm', key, iv);
  dec.setAuthTag(tag);
  return Buffer.concat([dec.update(ciphertext), dec.final()]);
}

export function buildIdHexFromRequestId(requestId) {
  // 6-byte deterministic id (12 hex chars) to match BitNote timestamp-like width
  return ethers.keccak256(ethers.toUtf8Bytes('bitnote:req:' + requestId)).slice(2, 14);
}

export function makeBitnotePayload(title, body, ecdhPubHex, ecdhPrivPkcs8, idHex) {
  const subtle = webcrypto.subtle;
  return (async () => {
    const plaintext = `${title}${String.fromCodePoint(216)}${body}`;
    const compressed = deflateRawSync(Buffer.from(plaintext, 'utf8'));

    const importedPriv = await subtle.importKey('pkcs8', ecdhPrivPkcs8, { name: 'ECDH', namedCurve: 'P-521' }, true, ['deriveKey']);
    const importedPub = await subtle.importKey('raw', hexToBuf(ecdhPubHex), { name: 'ECDH', namedCurve: 'P-521' }, true, []);
    const derivedKey = await subtle.deriveKey({ name: 'ECDH', public: importedPub }, importedPriv, { name: 'AES-GCM', length: 256 }, true, ['encrypt', 'decrypt']);

    const iv = webcrypto.getRandomValues(new Uint8Array(12));
    const encrypted = new Uint8Array(await subtle.encrypt({ name: 'AES-GCM', iv }, derivedKey, compressed));
    return '0x' + Buffer.concat([Buffer.from(iv), Buffer.from(idHex, 'hex'), Buffer.from(encrypted)]).toString('hex');
  })();
}

export function extractIdHexFromBlob(noteHex) {
  // payload: 12-byte salt/iv + 6-byte id + encrypted
  return noteHex.slice(2 + 24, 2 + 24 + 12).toLowerCase();
}
```

### scripts/readBitnote.mjs

```
import { ethers } from "ethers";
import modAbi from "../abi-mod.json" with { type: "json" };
import notesAbi from "../abi-notes.json" with { type: "json" };

const rpc = process.env.AVAX_RPC_URL || "https://api.avax.network/ext/bc/C/rpc";
const username = process.env.BITNOTE_USERNAME || "example_username";

const provider = new ethers.JsonRpcProvider(rpc);
const mod = new ethers.Contract("0x225AFdEb639E4cB7A128e348898A02e4730F2F2A", modAbi, provider);
const notes = new ethers.Contract("0x3B0f15DAB71e3C609EcbB4c99e3AD7EA6532c8c9", notesAbi, provider);

const unameHash = ethers.keccak256(ethers.toUtf8Bytes(username));
const linkedAddress = await mod.getAddressLink(unameHash);

console.log("USERNAME", username);
console.log("LINKED_ADDRESS", linkedAddress);

if (linkedAddress !== ethers.ZeroAddress) {
  const idx = await notes.getUserIndex(linkedAddress);
  console.log("INDEX_COUNT", idx.length);

  if (idx.length > 0) {
    const blobs = await notes.getDataAtIndexArray(Array.from(idx));
    console.log("BLOB_COUNT", blobs.length);
  }
}
```

### scripts/writeBitnoteUiCompat.mjs

```
import { ethers } from 'ethers';
import fs from 'node:fs';
import modAbi from '../abi-mod.json' with { type: 'json' };
import notesAbi from '../abi-notes.json' with { type: 'json' };
import {
  MOD_ADDR,
  NOTES_ADDR,
  decryptMpBlob,
  buildIdHexFromRequestId,
  makeBitnotePayload,
  extractIdHexFromBlob,
} from './lib/bitnoteCompat.mjs';

function arg(name, fallback = null) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx >= 0 && process.argv[idx + 1]) return process.argv[idx + 1];
  return process.env[name.toUpperCase()] ?? fallback;
}

const profileName = arg('profile');
let profile = {};
if (profileName) {
  const p = `./profiles/${profileName}.json`;
  if (fs.existsSync(p)) profile = JSON.parse(fs.readFileSync(p, 'utf8'));
}

const username = arg('username', profile.username);
const passphrase = arg('passphrase', process.env.BITNOTE_PASSPHRASE);
const title = arg('title', 'BitNote note');
const body = arg('body', 'UI-compatible scripted note');
const rpc = arg('rpc', profile.rpc || 'https://api.avax.network/ext/bc/C/rpc');
const requestId = arg('request-id', ethers.keccak256(ethers.toUtf8Bytes(`${title}|${body}`)).slice(2, 18));
const dryRun = (arg('dry-run', '0') === '1');

if (!username || !passphrase) {
  console.error('MISSING_USERNAME_OR_PASSPHRASE');
  process.exit(2);
}

const provider = new ethers.JsonRpcProvider(rpc);
const mod = new ethers.Contract(MOD_ADDR, modAbi, provider);
const notesRO = new ethers.Contract(NOTES_ADDR, notesAbi, provider);

const unameHash = ethers.keccak256(ethers.toUtf8Bytes(username));
const address = await mod.getAddressLink(unameHash);
if (address === ethers.ZeroAddress) {
  console.error('USERNAME_NOT_FOUND');
  process.exit(3);
}

const [encPk, encEcdhPriv, ecdhPub] = await Promise.all([
  mod.getString(address),
  mod.getPrivString(address),
  mod.getPubString(address),
]);

const secpPriv = decryptMpBlob(encPk, passphrase);
const ecdhPrivPkcs8 = decryptMpBlob(encEcdhPriv, passphrase);
const wallet = new ethers.Wallet('0x' + secpPriv.toString('hex'), provider);
if (wallet.address.toLowerCase() !== address.toLowerCase()) {
  console.error('DECRYPTED_KEY_ADDRESS_MISMATCH');
  process.exit(4);
}

const idHex = buildIdHexFromRequestId(requestId);
const existingIdx = Array.from(await notesRO.getUserIndex(address));
if (existingIdx.length) {
  const existingBlobs = await notesRO.getDataAtIndexArray(existingIdx);
  const dup = existingBlobs.find((b) => extractIdHexFromBlob(b.toString()) === idHex);
  if (dup) {
    console.log('IDEMPOTENT_HIT', 'request-id already present');
    console.log('ADDRESS', address);
    console.log('REQUEST_ID', requestId);
    console.log('ID_HEX', idHex);
    process.exit(0);
  }
}

const noteHex = await makeBitnotePayload(title, body, ecdhPub.toString(), ecdhPrivPkcs8, idHex);
const noteIndex = ethers.keccak256(noteHex);

if (dryRun) {
  console.log('DRY_RUN', 1);
  console.log('ADDRESS', address);
  console.log('REQUEST_ID', requestId);
  console.log('ID_HEX', idHex);
  console.log('NOTE_INDEX', noteIndex);
  process.exit(0);
}

const notes = new ethers.Contract(NOTES_ADDR, notesAbi, wallet);
const gas = await notes.setUserBytes.estimateGas(noteIndex, noteHex);
const tx = await notes.setUserBytes(noteIndex, noteHex, { gasLimit: (gas * 12n) / 10n });
const rec = await tx.wait();

const idxAfter = Array.from(await notesRO.getUserIndex(address));
const hasNewIndex = idxAfter.some((x) => x.toLowerCase() === noteIndex.toLowerCase());

console.log('ADDRESS', address);
console.log('REQUEST_ID', requestId);
console.log('ID_HEX', idHex);
console.log('TX_HASH', tx.hash);
console.log('BLOCK', rec.blockNumber);
console.log('NOTE_INDEX', noteIndex);
console.log('INDEX_COUNT_NOW', idxAfter.length);
console.log('READ_AFTER_WRITE_OK', hasNewIndex ? 1 : 0);
```

