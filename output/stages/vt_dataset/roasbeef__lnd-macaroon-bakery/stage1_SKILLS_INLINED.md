---
name: macaroon-bakery
description: Bake, inspect, and manage lnd macaroons for least-privilege agent access. Use when an agent needs scoped credentials — pay-only, invoice-only, read-only, or custom permissions. Also covers signer macaroon scoping and macaroon rotation.
---

# Macaroon Bakery

Bake custom lnd macaroons so every agent gets only the permissions it needs.
Never hand out `admin.macaroon` in production — bake a scoped one instead.

## Quick Start

```bash
# Bake a pay-only macaroon
skills/macaroon-bakery/scripts/bake.sh --role pay-only

# Bake an invoice-only macaroon
skills/macaroon-bakery/scripts/bake.sh --role invoice-only

# Bake a read-only macaroon
skills/macaroon-bakery/scripts/bake.sh --role read-only

# Inspect any macaroon
skills/macaroon-bakery/scripts/bake.sh --inspect ~/.lnd/data/chain/bitcoin/mainnet/admin.macaroon

# List all available lnd permissions
skills/macaroon-bakery/scripts/bake.sh --list-permissions
```

### Docker

The litd container is auto-detected. You can also specify `--container`:

```bash
# Auto-detect litd container (default)
skills/macaroon-bakery/scripts/bake.sh --role pay-only

# Explicit container
skills/macaroon-bakery/scripts/bake.sh --role pay-only --container litd

# Inspect a macaroon inside a container
skills/macaroon-bakery/scripts/bake.sh --inspect /root/.lnd/data/chain/bitcoin/testnet/admin.macaroon --container litd
```

### Remote Nodes

To bake macaroons on a remote lnd node, provide the connection credentials:

```bash
# Bake a pay-only macaroon on a remote node
skills/macaroon-bakery/scripts/bake.sh --role pay-only \
    --rpcserver remote-host:10009 \
    --tlscertpath ~/remote-tls.cert \
    --macaroonpath ~/remote-admin.macaroon \
    --save-to ~/remote-pay-only.macaroon
```

You need lncli installed locally and copies of the node's TLS cert and a macaroon
with `macaroon:generate` permission (typically admin.macaroon).

## Preset Roles

| Role | What the agent can do | Cannot do |
|------|----------------------|-----------|
| `pay-only` | Pay invoices, decode invoices, get node info | Create invoices, open channels, see balances |
| `invoice-only` | Create invoices, lookup invoices, get node info | Pay, open channels, see wallet balance |
| `read-only` | Get info, balances, list channels/peers/payments | Pay, create invoices, open/close channels |
| `channel-admin` | All of read-only + open/close channels, connect peers | Pay invoices, create invoices |
| `signer-only` | Sign transactions, derive keys (for remote signer) | Everything else |

## Baking Custom Macaroons

For permissions not covered by presets, bake a custom macaroon:

```bash
# Custom: agent can only pay and check wallet balance
skills/macaroon-bakery/scripts/bake.sh --custom \
    uri:/lnrpc.Lightning/SendPaymentSync \
    uri:/lnrpc.Lightning/DecodePayReq \
    uri:/lnrpc.Lightning/WalletBalance \
    uri:/lnrpc.Lightning/GetInfo

# Custom with explicit output path
skills/macaroon-bakery/scripts/bake.sh --custom \
    uri:/lnrpc.Lightning/AddInvoice \
    uri:/lnrpc.Lightning/GetInfo \
    --save-to ~/my-agent.macaroon
```

## Discovering Permissions

```bash
# List all available URI permissions
skills/macaroon-bakery/scripts/bake.sh --list-permissions

# Filter for specific service
skills/macaroon-bakery/scripts/bake.sh --list-permissions | grep -i invoice

# Filter for routing-related permissions
skills/macaroon-bakery/scripts/bake.sh --list-permissions | grep -i router
```

## Inspecting Macaroons

```bash
# See what permissions a macaroon has
skills/macaroon-bakery/scripts/bake.sh --inspect <path-to-macaroon>

# Inspect the admin macaroon to see full permissions
skills/macaroon-bakery/scripts/bake.sh --inspect ~/.lnd/data/chain/bitcoin/mainnet/admin.macaroon
```

## Signer Macaroon Scoping

When using the `lightning-security-module` skill, the credentials bundle includes
`admin.macaroon` by default. For production, bake a signing-only macaroon on the
signer machine:

```bash
# On the signer container
skills/macaroon-bakery/scripts/bake.sh --role signer-only \
    --container litd-signer --rpc-port 10012

# Or on a native signer
skills/macaroon-bakery/scripts/bake.sh --role signer-only \
    --rpc-port 10012 --lnddir ~/.lnd-signer

# Then re-export the credentials bundle with the scoped macaroon
```

## Macaroon Rotation

Rotate macaroons regularly to limit the window if one is compromised:

```bash
# 1. Bake a new macaroon with the same role
skills/macaroon-bakery/scripts/bake.sh --role pay-only --save-to ~/pay-only-v2.macaroon

# 2. Update your agent config to use the new macaroon

# 3. Delete the old macaroon's root key (invalidates it)
skills/lnd/scripts/lncli.sh bakemacaroon --root_key_id 0
# Note: use lncli listmacaroonids and deletemacaroonid for fine-grained control
```

## Best Practices

- **One macaroon per agent role.** Don't share macaroons between agents with
  different responsibilities.
- **Never use admin.macaroon in production.** It's the master key.
- **Inspect before deploying.** Always verify what a baked macaroon can do.
- **Rotate on a schedule.** Monthly for production, immediately if compromised.
- **Scope signer macaroons too.** The remote signer's credentials bundle should
  use `signer-only`, not `admin`.
- **Store with 0600 permissions.** Macaroons are bearer tokens — treat like passwords.

## Common Permission URIs

| Permission | Description |
|-----------|-------------|
| `uri:/lnrpc.Lightning/GetInfo` | Node info (version, pubkey, sync status) |
| `uri:/lnrpc.Lightning/WalletBalance` | On-chain wallet balance |
| `uri:/lnrpc.Lightning/ChannelBalance` | Lightning channel balance |
| `uri:/lnrpc.Lightning/ListChannels` | List open channels |
| `uri:/lnrpc.Lightning/ListPeers` | List connected peers |
| `uri:/lnrpc.Lightning/SendPaymentSync` | Pay a Lightning invoice |
| `uri:/lnrpc.Lightning/DecodePayReq` | Decode a BOLT11 invoice |
| `uri:/lnrpc.Lightning/AddInvoice` | Create a Lightning invoice |
| `uri:/lnrpc.Lightning/LookupInvoice` | Look up an invoice by hash |
| `uri:/lnrpc.Lightning/ListInvoices` | List all invoices |
| `uri:/lnrpc.Lightning/ListPayments` | List all payments |
| `uri:/lnrpc.Lightning/ConnectPeer` | Connect to a peer |
| `uri:/lnrpc.Lightning/OpenChannelSync` | Open a channel |
| `uri:/lnrpc.Lightning/CloseChannel` | Close a channel |
| `uri:/signrpc.Signer/SignOutputRaw` | Sign a transaction output |
| `uri:/signrpc.Signer/ComputeInputScript` | Compute input script for signing |
| `uri:/signrpc.Signer/MuSig2Sign` | MuSig2 signing |
| `uri:/walletrpc.WalletKit/DeriveKey` | Derive a key |
| `uri:/walletrpc.WalletKit/DeriveNextKey` | Derive next key in sequence |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "roasbeef",
  "slug": "lnd-macaroon-bakery",
  "displayName": "lnd macaroon bakery",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770777646123,
    "commit": "https://github.com/openclaw/skills/commit/c907c478caa538e938a3b8d51758fb3fa0f9b6c7"
  },
  "history": []
}
```

### scripts/bake.sh

```shell
#!/usr/bin/env bash
# Bake, inspect, and manage lnd macaroons for least-privilege agent access.
#
# Usage:
#   bake.sh --role pay-only                    # Bake a preset role
#   bake.sh --role invoice-only                # Invoice-only agent
#   bake.sh --role read-only                   # Read-only agent
#   bake.sh --role channel-admin               # Channel management agent
#   bake.sh --role signer-only                 # Remote signer scoped macaroon
#   bake.sh --custom uri:/lnrpc.Lightning/...  # Custom permissions
#   bake.sh --inspect <macaroon-path>          # Inspect a macaroon
#   bake.sh --list-permissions                 # List all available permissions
#   bake.sh --container sam --role pay-only     # Bake inside a Docker container
#   bake.sh --rpcserver remote:10009 \          # Bake on a remote node
#           --tlscertpath ~/tls.cert \
#           --macaroonpath ~/admin.macaroon --role pay-only

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LND_DIR="${LND_DIR:-}"
NETWORK="${NETWORK:-testnet}"
RPC_PORT=""
SAVE_TO=""
ROLE=""
INSPECT=""
LIST_PERMS=false
CUSTOM_PERMS=()
CONTAINER=""
RPCSERVER=""
TLSCERTPATH=""
MACAROONPATH=""

# Parse arguments.
while [[ $# -gt 0 ]]; do
    case $1 in
        --role)
            ROLE="$2"
            shift 2
            ;;
        --custom)
            shift
            # Collect all remaining non-flag args as permissions.
            while [[ $# -gt 0 ]] && [[ ! "$1" =~ ^-- ]]; do
                CUSTOM_PERMS+=("$1")
                shift
            done
            ;;
        --inspect)
            INSPECT="$2"
            shift 2
            ;;
        --list-permissions)
            LIST_PERMS=true
            shift
            ;;
        --save-to)
            SAVE_TO="$2"
            shift 2
            ;;
        --network)
            NETWORK="$2"
            shift 2
            ;;
        --lnddir)
            LND_DIR="$2"
            shift 2
            ;;
        --rpc-port)
            RPC_PORT="$2"
            shift 2
            ;;
        --container)
            CONTAINER="$2"
            shift 2
            ;;
        --rpcserver)
            RPCSERVER="$2"
            shift 2
            ;;
        --tlscertpath)
            TLSCERTPATH="$2"
            shift 2
            ;;
        --macaroonpath)
            MACAROONPATH="$2"
            shift 2
            ;;
        -h|--help)
            echo "Usage: bake.sh [options]"
            echo ""
            echo "Bake, inspect, and manage lnd macaroons."
            echo ""
            echo "Actions:"
            echo "  --role ROLE            Bake a preset role macaroon"
            echo "  --custom URI [URI...]  Bake with custom permission URIs"
            echo "  --inspect PATH         Inspect a macaroon file"
            echo "  --list-permissions     List all available permission URIs"
            echo ""
            echo "Preset roles: pay-only, invoice-only, read-only, channel-admin, signer-only"
            echo ""
            echo "Options:"
            echo "  --save-to PATH         Output path (default: auto-generated)"
            echo "  --network NETWORK      Bitcoin network (default: testnet)"
            echo "  --lnddir DIR           lnd data directory (default: ~/.lnd)"
            echo "  --rpc-port PORT        lnd RPC port (for non-default setups)"
            echo "  --container NAME       Run lncli inside a Docker container"
            echo "  --rpcserver HOST:PORT  Connect to a remote lnd node"
            echo "  --tlscertpath PATH     TLS certificate for remote connection"
            echo "  --macaroonpath PATH    Macaroon for remote authentication"
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Apply default lnddir if not set.
if [ -z "$LND_DIR" ]; then
    if [ -n "$CONTAINER" ]; then
        LND_DIR="/root/.lnd"
    else
        LND_DIR="$HOME/.lnd"
    fi
fi

# Build lncli base command as an array (preserves paths with spaces).
LNCLI_CMD=()
if [ -n "$CONTAINER" ]; then
    LNCLI_CMD+=(docker exec "$CONTAINER")
fi
LNCLI_CMD+=(lncli "--network=$NETWORK" "--lnddir=$LND_DIR")
if [ -n "$RPCSERVER" ]; then
    LNCLI_CMD+=("--rpcserver=$RPCSERVER")
elif [ -n "$RPC_PORT" ]; then
    LNCLI_CMD+=("--rpcserver=localhost:$RPC_PORT")
fi
if [ -n "$TLSCERTPATH" ]; then
    LNCLI_CMD+=("--tlscertpath=$TLSCERTPATH")
fi
if [ -n "$MACAROONPATH" ]; then
    LNCLI_CMD+=("--macaroonpath=$MACAROONPATH")
fi

# Verify lncli is available.
if [ -n "$CONTAINER" ]; then
    if ! docker exec "$CONTAINER" which lncli &>/dev/null; then
        echo "Error: lncli not found in container '$CONTAINER'." >&2
        exit 1
    fi
elif ! command -v lncli &>/dev/null; then
    echo "Error: lncli not found. Run the lnd skill's install.sh first." >&2
    exit 1
fi

# --- Inspect mode ---
if [ -n "$INSPECT" ]; then
    if [ -n "$CONTAINER" ]; then
        # The macaroon may be on the host or inside the container. If it
        # exists on the host, copy it into the container for inspection.
        if [ -f "$INSPECT" ]; then
            CONTAINER_TMP="/tmp/inspect-$(date +%s).macaroon"
            docker cp "$INSPECT" "$CONTAINER:$CONTAINER_TMP"
            INSPECT_PATH="$CONTAINER_TMP"
        elif docker exec "$CONTAINER" test -f "$INSPECT" 2>/dev/null; then
            INSPECT_PATH="$INSPECT"
        else
            echo "Error: Macaroon file not found: $INSPECT" >&2
            exit 1
        fi
    elif [ ! -f "$INSPECT" ]; then
        echo "Error: Macaroon file not found: $INSPECT" >&2
        exit 1
    else
        INSPECT_PATH="$INSPECT"
    fi
    echo "=== Macaroon: $(basename "$INSPECT") ==="
    echo "Path: $INSPECT"
    if [ -n "$CONTAINER" ]; then
        echo "Container: $CONTAINER"
    fi
    echo ""
    "${LNCLI_CMD[@]}" printmacaroon --macaroon_file "$INSPECT_PATH"
    # Clean up temporary copy if we created one.
    if [ -n "$CONTAINER" ] && [ -f "$INSPECT" ]; then
        docker exec "$CONTAINER" rm -f "$INSPECT_PATH" 2>/dev/null || true
    fi
    exit 0
fi

# --- List permissions mode ---
if [ "$LIST_PERMS" = true ]; then
    echo "=== Available Macaroon Permissions ==="
    echo ""
    "${LNCLI_CMD[@]}" listpermissions | jq -r '.method_permissions | to_entries[] | .key' | sort
    exit 0
fi

# --- Bake mode ---

# Resolve permissions from role or custom.
PERMS=()

if [ -n "$ROLE" ]; then
    case $ROLE in
        pay-only)
            PERMS=(
                "uri:/lnrpc.Lightning/SendPaymentSync"
                "uri:/routerrpc.Router/SendPaymentV2"
                "uri:/lnrpc.Lightning/DecodePayReq"
                "uri:/lnrpc.Lightning/GetInfo"
                "uri:/verrpc.Versioner/GetVersion"
            )
            ;;
        invoice-only)
            PERMS=(
                "uri:/lnrpc.Lightning/AddInvoice"
                "uri:/invoicesrpc.Invoices/AddHoldInvoice"
                "uri:/lnrpc.Lightning/LookupInvoice"
                "uri:/lnrpc.Lightning/ListInvoices"
                "uri:/lnrpc.Lightning/GetInfo"
                "uri:/verrpc.Versioner/GetVersion"
            )
            ;;
        read-only)
            PERMS=(
                "uri:/lnrpc.Lightning/GetInfo"
                "uri:/lnrpc.Lightning/WalletBalance"
                "uri:/lnrpc.Lightning/ChannelBalance"
                "uri:/lnrpc.Lightning/ListChannels"
                "uri:/lnrpc.Lightning/ListPeers"
                "uri:/lnrpc.Lightning/ListPayments"
                "uri:/lnrpc.Lightning/ListInvoices"
                "uri:/lnrpc.Lightning/GetNodeInfo"
                "uri:/lnrpc.Lightning/GetChanInfo"
                "uri:/verrpc.Versioner/GetVersion"
            )
            ;;
        channel-admin)
            PERMS=(
                "uri:/lnrpc.Lightning/GetInfo"
                "uri:/lnrpc.Lightning/WalletBalance"
                "uri:/lnrpc.Lightning/ChannelBalance"
                "uri:/lnrpc.Lightning/ListChannels"
                "uri:/lnrpc.Lightning/ListPeers"
                "uri:/lnrpc.Lightning/ConnectPeer"
                "uri:/lnrpc.Lightning/DisconnectPeer"
                "uri:/lnrpc.Lightning/OpenChannelSync"
                "uri:/lnrpc.Lightning/CloseChannel"
                "uri:/lnrpc.Lightning/ClosedChannels"
                "uri:/lnrpc.Lightning/GetNodeInfo"
                "uri:/lnrpc.Lightning/GetChanInfo"
                "uri:/verrpc.Versioner/GetVersion"
            )
            ;;
        signer-only)
            PERMS=(
                "uri:/signrpc.Signer/SignOutputRaw"
                "uri:/signrpc.Signer/ComputeInputScript"
                "uri:/signrpc.Signer/MuSig2Sign"
                "uri:/signrpc.Signer/MuSig2Cleanup"
                "uri:/signrpc.Signer/MuSig2CreateSession"
                "uri:/signrpc.Signer/MuSig2RegisterNonces"
                "uri:/signrpc.Signer/MuSig2CombineSig"
                "uri:/walletrpc.WalletKit/DeriveKey"
                "uri:/walletrpc.WalletKit/DeriveNextKey"
                "uri:/lnrpc.Lightning/GetInfo"
                "uri:/verrpc.Versioner/GetVersion"
            )
            ;;
        *)
            echo "Error: Unknown role '$ROLE'." >&2
            echo "Available roles: pay-only, invoice-only, read-only, channel-admin, signer-only" >&2
            exit 1
            ;;
    esac
elif [ ${#CUSTOM_PERMS[@]} -gt 0 ]; then
    PERMS=("${CUSTOM_PERMS[@]}")
else
    echo "Error: Specify --role, --custom, --inspect, or --list-permissions." >&2
    echo "Run bake.sh --help for usage." >&2
    exit 1
fi

# Determine output path.
if [ -z "$SAVE_TO" ]; then
    if [ -n "$CONTAINER" ] || [ -n "$RPCSERVER" ]; then
        # Container/remote mode: save locally, not inside the container or on the remote.
        MACAROON_DIR="$HOME/.lnget/macaroons"
    else
        MACAROON_DIR="$LND_DIR/data/chain/bitcoin/$NETWORK"
    fi
    if [ -n "$ROLE" ]; then
        SAVE_TO="$MACAROON_DIR/${ROLE}.macaroon"
    else
        SAVE_TO="$MACAROON_DIR/custom-$(date +%s).macaroon"
    fi
fi

# Ensure output directory exists.
mkdir -p "$(dirname "$SAVE_TO")"

echo "=== Baking Macaroon ==="
if [ -n "$ROLE" ]; then
    echo "Role:        $ROLE"
fi
echo "Permissions: ${#PERMS[@]}"
echo "Output:      $SAVE_TO"
echo ""

# Bake the macaroon.
if [ -n "$CONTAINER" ]; then
    # Bake inside container, then copy out to local path.
    CONTAINER_TMP="/tmp/baked-$(date +%s).macaroon"
    "${LNCLI_CMD[@]}" bakemacaroon "${PERMS[@]}" --save_to="$CONTAINER_TMP"
    docker cp "$CONTAINER:$CONTAINER_TMP" "$SAVE_TO"
    docker exec "$CONTAINER" rm -f "$CONTAINER_TMP"
else
    "${LNCLI_CMD[@]}" bakemacaroon "${PERMS[@]}" --save_to="$SAVE_TO"
fi

# Set restrictive permissions.
chmod 600 "$SAVE_TO"

echo ""
echo "=== Macaroon Baked ==="
echo "Saved to: $SAVE_TO (mode 0600)"
echo ""
echo "Permissions granted:"
for p in "${PERMS[@]}"; do
    echo "  $p"
done
echo ""
echo "To verify:"
echo "  bake.sh --inspect $SAVE_TO"
echo ""
echo "To use with lnget:"
echo "  ln:"
echo "    lnd:"
echo "      macaroon: $SAVE_TO"
```

