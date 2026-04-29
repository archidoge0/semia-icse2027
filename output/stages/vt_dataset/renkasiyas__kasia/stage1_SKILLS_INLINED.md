---
name: kasia
description: Send and receive encrypted on-chain messages on the Kaspa blockchain using the Kasia protocol. Use when a user asks to message someone on Kaspa/Kasia, check Kasia conversations, read encrypted messages, send payments with messages, or manage Kasia handshakes. Requires kasia-mcp and kaspa-mcp servers configured in mcporter.
---

# Kasia — Encrypted Messaging on Kaspa

Send and receive encrypted messages on the Kaspa blockchain via the Kasia protocol. Uses `mcporter` to call kasia-mcp tools.

## Prerequisites

- `mcporter` installed (`npm install -g mcporter`)
- `kasia-mcp` built and configured in `config/mcporter.json`
- `kaspa-mcp` configured (same wallet) — needed to broadcast transactions
- Wallet mnemonic or private key set in mcporter config

Run `scripts/setup.sh` to configure automatically:
```bash
scripts/setup.sh /path/to/kasia-mcp --mnemonic "your twelve word phrase" --network mainnet
```

Verify: `mcporter list kasia` (should show 8 tools)

## Tools

Call via `mcporter call kasia.<tool>` from the workspace directory.

### Read Operations (no transaction needed)

| Tool | Purpose | Example |
|------|---------|---------|
| `kasia_get_conversations` | List all conversations + status | `mcporter call kasia.kasia_get_conversations` |
| `kasia_get_requests` | Pending incoming handshakes | `mcporter call kasia.kasia_get_requests` |
| `kasia_get_messages` | Read decrypted messages | `mcporter call kasia.kasia_get_messages address="kaspa:q..."` |
| `kasia_read_self_stash` | Read encrypted private data | `mcporter call kasia.kasia_read_self_stash scope="notes"` |

### Write Operations (two-step: generate payload → broadcast)

Write tools return a payload and instructions. Broadcast with `kaspa.send_kaspa`:

```bash
# Step 1: Generate payload
mcporter call kasia.kasia_send_handshake address="kaspa:q..."
# Returns: { action, to, amount, payload, instructions }

# Step 2: Broadcast (use the returned values)
mcporter call 'kaspa.send_kaspa(to: "kaspa:q...", amount: "0.2", payload: "<hex>")'
```

| Tool | Purpose |
|------|---------|
| `kasia_send_handshake` | Start a conversation with someone |
| `kasia_accept_handshake` | Accept an incoming handshake request |
| `kasia_send_message` | Send an encrypted message in an active conversation |
| `kasia_write_self_stash` | Store encrypted private data on-chain |

## Conversation Flow

1. **Check requests**: `kasia_get_requests` — see pending incoming handshakes
2. **Start or accept**: `kasia_send_handshake` or `kasia_accept_handshake` → broadcast with `kaspa.send_kaspa`
3. **Chat**: `kasia_send_message` → broadcast. Read replies with `kasia_get_messages`
4. **Pay**: Use `kaspa.send_kaspa` directly for payments (no Kasia-specific tool needed)

## Conversation Status

- `pending_outgoing` — You sent a handshake, waiting for acceptance
- `pending_incoming` — Someone sent you a handshake, needs acceptance
- `active` — Both sides completed handshake, can exchange messages

## Background Polling

For real-time message relay, set up a background poller:

1. Create a polling script that calls `kasia_get_messages` every N seconds
2. Track seen transaction IDs to avoid duplicates
3. Write new messages to a file (e.g., `memory/kasia-new-messages.jsonl`)
4. Use a cron job or heartbeat check to relay new messages to the user

See `references/protocol.md` for the full protocol specification and indexer API details.

## Important

- **Mainnet only** — kasia-mcp enforces mainnet (messaging isn't available on testnet)
- **Two-step writes** — Write tools generate payloads; you must broadcast with `kaspa.send_kaspa`
- **Same wallet** — kasia-mcp and kaspa-mcp must use the same mnemonic/key
- **Costs KAS** — Every message is a transaction (~0.2 KAS minimum per tx)

## [Additional Markdown]

### references/protocol.md

# Kasia Protocol Reference

Kasia is an on-chain encrypted messaging protocol for the Kaspa blockchain. Messages are embedded in transaction payloads with the `ciph_msg:` prefix.

## Message Types

### Handshake (initiate conversation)
`ciph_msg:1:handshake:<encrypted_key_exchange_hex>`

Sent as a transaction TO the recipient's address. Contains ECDH key exchange data encrypted with the recipient's public key.

### Handshake Response (accept conversation)
Same format, sent back to the initiator. `is_response: true` in the payload.

### Contextual Message
`ciph_msg:1:comm:<alias_hex>:<encrypted_message>`

Sent as a transaction TO your own address (self-send). The alias identifies the conversation. Messages are encrypted with the shared secret derived during handshake.

### Payment
`ciph_msg:1:payment:<encrypted_payment_hex>`

Sent as a transaction TO the recipient. Contains an encrypted message + amount.

### Self-Stash
Encrypted private data stored on-chain, scoped by category.

## Encryption

- **Key Exchange**: ECDH on secp256k1
- **Key Derivation**: HKDF-SHA256
- **Encryption**: ChaCha20-Poly1305 (AEAD)
- **Aliases**: Deterministic 6-byte identifiers derived from shared ECDH secret

## Indexer API

Default: `https://indexer.kasia.fyi`

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/handshakes/by-sender` | `address`, `limit`, `block_time` | Handshakes sent by address |
| `/handshakes/by-receiver` | `address`, `limit`, `block_time` | Handshakes received by address |
| `/contextual-messages/by-sender` | `address`, `alias`, `limit`, `block_time` | Messages in a conversation |
| `/payments/by-sender` | `address`, `limit`, `block_time` | Payments sent |
| `/payments/by-receiver` | `address`, `limit`, `block_time` | Payments received |
| `/self-stash/by-owner` | `owner`, `scope`, `limit`, `block_time` | Self-stash entries |

## Conversation Flow

1. **Initiate**: `kasia_send_handshake` → generates payload → `send_kaspa` broadcasts it
2. **Accept**: Recipient calls `kasia_accept_handshake` → generates response → broadcasts
3. **Chat**: Both parties use `kasia_send_message` → encrypted contextual messages
4. **Pay**: `kasia_send_payment` → encrypted payment with optional message

## Important Notes

- Handshakes and messages are two-step: the kasia tool generates a payload, then `send_kaspa` from kaspa-mcp broadcasts it
- Messages are self-sends (to your own address) — the indexer routes them by alias
- All encryption/decryption happens client-side — the indexer only sees encrypted data
- The indexer returns `message_payload` as hex-encoded data


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "renkasiyas",
  "slug": "kasia",
  "displayName": "Kasia",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771051627087,
    "commit": "https://github.com/openclaw/skills/commit/336c3ca8b9efbbc577a069dc8640c97bb07cc8db"
  },
  "history": []
}
```

### scripts/setup.sh

```shell
#!/bin/bash
# Setup kasia-mcp: install dependencies and add to mcporter config
# Usage: setup.sh <kasia-mcp-path> [--mnemonic <phrase>] [--network <network>] [--indexer-url <url>]
set -euo pipefail

KASIA_MCP_PATH="${1:?Usage: setup.sh <kasia-mcp-path> [--mnemonic <phrase>] [--network <network>]}"
shift

MNEMONIC=""
NETWORK="mainnet"
INDEXER_URL=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --mnemonic) MNEMONIC="$2"; shift 2 ;;
    --network) NETWORK="$2"; shift 2 ;;
    --indexer-url) INDEXER_URL="$2"; shift 2 ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

# Resolve absolute path
KASIA_MCP_PATH="$(cd "$KASIA_MCP_PATH" && pwd)"

# Check dist exists
if [ ! -f "$KASIA_MCP_PATH/dist/index.js" ]; then
  echo "Building kasia-mcp..."
  (cd "$KASIA_MCP_PATH" && npm install && npm run build)
fi

# Find mcporter config
MCPORTER_CONFIG="${MCPORTER_CONFIG:-./config/mcporter.json}"
if [ ! -f "$MCPORTER_CONFIG" ]; then
  MCPORTER_CONFIG="$HOME/.openclaw/workspace/config/mcporter.json"
fi

if [ ! -f "$MCPORTER_CONFIG" ]; then
  echo "Creating mcporter config at $MCPORTER_CONFIG"
  mkdir -p "$(dirname "$MCPORTER_CONFIG")"
  echo '{"mcpServers": {}, "imports": []}' > "$MCPORTER_CONFIG"
fi

# Build env object
ENV_JSON=$(python3 -c "
import json
env = {'KASPA_NETWORK': '$NETWORK'}
if '$MNEMONIC': env['KASPA_MNEMONIC'] = '$MNEMONIC'
if '$INDEXER_URL': env['KASIA_INDEXER_URL'] = '$INDEXER_URL'
print(json.dumps(env))
")

# Add kasia to mcporter config
python3 -c "
import json
with open('$MCPORTER_CONFIG') as f:
    config = json.load(f)

config.setdefault('mcpServers', {})
config['mcpServers']['kasia'] = {
    'command': 'node $KASIA_MCP_PATH/dist/index.js',
    'env': $ENV_JSON
}

with open('$MCPORTER_CONFIG', 'w') as f:
    json.dump(config, f, indent=2)
    f.write('\n')

print('Added kasia to', '$MCPORTER_CONFIG')
"

# Verify
if command -v mcporter &>/dev/null; then
  echo "Verifying..."
  mcporter list kasia 2>&1 || echo "Warning: mcporter list failed — check config"
else
  echo "mcporter not found — install with: npm install -g mcporter"
fi

echo "Done. Call tools with: mcporter call kasia.<tool>"
```

