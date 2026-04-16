---
name: lnd
description: Install and run Lightning Terminal (litd) which bundles lnd, loop, pool, tapd, and faraday in a single Docker container. Defaults to neutrino backend with SQLite storage on testnet. Supports watch-only mode with remote signer, standalone mode, and regtest development. Use when setting up a Lightning node for payments, channel management, liquidity management (loop), channel marketplace (pool), taproot assets (tapd), or enabling agent L402 commerce.
---

# Lightning Terminal (litd) — Lightning Network Node

Install and operate a Lightning Terminal (litd) node for agent-driven payments.
litd bundles lnd with loop, pool, tapd, and faraday — giving agents access to
liquidity management, channel marketplace, and taproot assets in a single
container.

**Default:** Docker container, neutrino backend, SQLite storage, testnet. No full
Bitcoin node required. Use `--network mainnet` for real coins.

**Default mode: watch-only with remote signer.** Private keys stay on a separate
signer container — the agent never touches key material. For quick testing, use
`--mode standalone` (keys on disk, less secure).

## Quick Start (Container — Recommended)

### Watch-Only with Remote Signer (Production)

```bash
# 1. Install litd image
skills/lnd/scripts/install.sh

# 2. Start litd + signer containers
skills/lnd/scripts/start-lnd.sh --watchonly

# 3. Set up signer wallet (first run only)
skills/lightning-security-module/scripts/setup-signer.sh --container litd-signer

# 4. Import credentials and create watch-only wallet
skills/lnd/scripts/import-credentials.sh --bundle ~/.lnget/signer/credentials-bundle
skills/lnd/scripts/create-wallet.sh

# 5. Check status
skills/lnd/scripts/lncli.sh getinfo
```

### Standalone (Testing Only)

```bash
# 1. Install litd image
skills/lnd/scripts/install.sh

# 2. Start litd container
skills/lnd/scripts/start-lnd.sh

# 3. Create standalone wallet (generates seed — keys on disk)
skills/lnd/scripts/create-wallet.sh --mode standalone

# 4. Check status
skills/lnd/scripts/lncli.sh getinfo
```

> **Warning:** Standalone mode stores the seed mnemonic and wallet passphrase on
> disk. Do not use for mainnet funds you cannot afford to lose.

### Regtest Development

```bash
# Start litd + bitcoind for local development
skills/lnd/scripts/start-lnd.sh --regtest

# Create wallet and mine some blocks
skills/lnd/scripts/create-wallet.sh --container litd --mode standalone
docker exec litd-bitcoind bitcoin-cli -regtest -generate 101
```

## Container Modes

| Mode | Command | Containers | Use Case |
|------|---------|-----------|----------|
| Standalone | `start-lnd.sh` | litd | Testing, development |
| Watch-only | `start-lnd.sh --watchonly` | litd + litd-signer | Production |
| Regtest | `start-lnd.sh --regtest` | litd + litd-bitcoind | Local dev |

## Profiles

Profiles customize litd behavior without editing compose files:

```bash
# List available profiles
skills/lnd/scripts/docker-start.sh --list-profiles

# Start with a profile
skills/lnd/scripts/start-lnd.sh --profile taproot
skills/lnd/scripts/start-lnd.sh --profile debug
```

| Profile | Purpose |
|---------|---------|
| `default` | Standard operation (info logging) |
| `debug` | Trace logging, verbose subsystems |
| `taproot` | Simple taproot channels enabled |
| `wumbo` | Large channels up to 10 BTC |
| `regtest` | Regtest network preset |

## Network Selection

Default is testnet. Override with `--network`:

```bash
# Testnet (default — no real coins)
skills/lnd/scripts/start-lnd.sh

# Mainnet (real coins — use with remote signer)
skills/lnd/scripts/start-lnd.sh --network mainnet --watchonly

# Signet (testing network)
skills/lnd/scripts/start-lnd.sh --network signet
```

## litd Sub-Daemons

litd integrates multiple daemons. Access them via the `--cli` flag:

```bash
# lnd CLI (default)
skills/lnd/scripts/lncli.sh getinfo

# Loop — liquidity management (submarine swaps)
skills/lnd/scripts/lncli.sh --cli loop quote out 100000

# Pool — channel marketplace
skills/lnd/scripts/lncli.sh --cli pool accounts list

# Taproot Assets (tapd)
skills/lnd/scripts/lncli.sh --cli tapcli assets list

# Lightning Terminal (litd)
skills/lnd/scripts/lncli.sh --cli litcli getinfo

# Faraday — channel analytics
skills/lnd/scripts/lncli.sh --cli frcli revenue
```

## Installation

Default: pulls the litd Docker image.

```bash
skills/lnd/scripts/install.sh
```

This pulls `lightninglabs/lightning-terminal:v0.16.0-alpha` from Docker Hub and
verifies the image. The litd image includes lncli, litcli, loop, pool, tapcli,
and frcli.

### Build from Source (Fallback)

```bash
skills/lnd/scripts/install.sh --source
```

Requires Go toolchain. Builds lnd and lncli with all build tags.

## Native Mode

For running without Docker, use `--native`:

```bash
# Start natively
skills/lnd/scripts/start-lnd.sh --native --mode standalone

# Stop natively
skills/lnd/scripts/stop-lnd.sh --native
```

Native mode uses the config template at `skills/lnd/templates/lnd.conf.template`
and runs lnd as a background process.

## Remote Nodes

Connect to a remote lnd node with connection credentials:

```bash
skills/lnd/scripts/lncli.sh \
    --rpcserver remote-host:10009 \
    --tlscertpath ~/remote-tls.cert \
    --macaroonpath ~/remote-admin.macaroon \
    getinfo
```

## MCP / Lightning Node Connect

For read-only access without direct gRPC connectivity, use the
`lightning-mcp-server` skill with Lightning Node Connect (LNC). LNC uses
encrypted WebSocket tunnels — no TLS certs, macaroons, or open ports needed.
Just a pairing phrase from Lightning Terminal.

```bash
skills/lightning-mcp-server/scripts/install.sh
skills/lightning-mcp-server/scripts/configure.sh
skills/lightning-mcp-server/scripts/setup-claude-config.sh
```

## Wallet Setup

### Watch-Only Wallet (Default)

Imports account xpubs from the remote signer — no seed or private keys on this
machine.

```bash
# Import credentials bundle from signer
skills/lnd/scripts/import-credentials.sh --bundle <credentials-bundle>

# Create watch-only wallet (auto-detects litd container)
skills/lnd/scripts/create-wallet.sh
```

### Standalone Wallet

Generates a seed locally. Use only for testing.

```bash
skills/lnd/scripts/create-wallet.sh --mode standalone
```

Handles the full wallet creation flow via REST API:
1. Generates a secure random wallet passphrase
2. Calls `/v1/genseed` to generate a 24-word seed mnemonic
3. Calls `/v1/initwallet` with the passphrase and seed
4. Stores credentials securely:
   - `~/.lnget/lnd/wallet-password.txt` (mode 0600)
   - `~/.lnget/lnd/seed.txt` (mode 0600)

### Unlock Wallet

```bash
skills/lnd/scripts/unlock-wallet.sh
```

Auto-unlock is enabled by default in the container via
`--wallet-unlock-password-file`. Manual unlock is only needed if auto-unlock
is disabled.

### Recover Wallet from Seed (Standalone Only)

```bash
skills/lnd/scripts/create-wallet.sh --mode standalone --recover --seed-file ~/.lnget/lnd/seed.txt
```

## Starting and Stopping

### Start

```bash
# Docker standalone (default)
skills/lnd/scripts/start-lnd.sh

# Docker watch-only (production)
skills/lnd/scripts/start-lnd.sh --watchonly

# Docker with profile
skills/lnd/scripts/start-lnd.sh --profile taproot

# Mainnet
skills/lnd/scripts/start-lnd.sh --network mainnet
```

### Stop

```bash
# Stop (preserve data)
skills/lnd/scripts/stop-lnd.sh

# Stop and clean (remove volumes)
skills/lnd/scripts/stop-lnd.sh --clean

# Stop all litd containers
skills/lnd/scripts/stop-lnd.sh --all
```

## Node Operations

All commands auto-detect the litd container:

### Node Info

```bash
skills/lnd/scripts/lncli.sh getinfo
skills/lnd/scripts/lncli.sh walletbalance
skills/lnd/scripts/lncli.sh channelbalance
```

### Funding

```bash
skills/lnd/scripts/lncli.sh newaddress p2tr
skills/lnd/scripts/lncli.sh walletbalance
```

### Channel Management

```bash
skills/lnd/scripts/lncli.sh connect <pubkey>@<host>:9735
skills/lnd/scripts/lncli.sh openchannel --node_key=<pubkey> --local_amt=1000000
skills/lnd/scripts/lncli.sh listchannels
skills/lnd/scripts/lncli.sh closechannel --funding_txid=<txid> --output_index=<n>
```

### Payments

```bash
skills/lnd/scripts/lncli.sh addinvoice --amt=1000 --memo="test payment"
skills/lnd/scripts/lncli.sh decodepayreq <bolt11_invoice>
skills/lnd/scripts/lncli.sh sendpayment --pay_req=<bolt11_invoice>
skills/lnd/scripts/lncli.sh listpayments
```

### Macaroon Bakery

Use the `macaroon-bakery` skill for least-privilege agent credentials:

```bash
skills/macaroon-bakery/scripts/bake.sh --role pay-only
skills/macaroon-bakery/scripts/bake.sh --role invoice-only
skills/macaroon-bakery/scripts/bake.sh --inspect <path-to-macaroon>
```

## Configuration

### Container Config

The Docker compose templates pass configuration via command-line arguments. For
advanced customization, mount a custom `litd.conf`:

- **litd template:** `skills/lnd/templates/litd.conf.template`
- **lnd template (native):** `skills/lnd/templates/lnd.conf.template`

Note: litd requires `lnd.` prefix for lnd flags (e.g., `lnd.bitcoin.active`).
Standalone lnd does not use the prefix.

### Key Defaults

- **Backend:** neutrino (BIP 157/158 light client)
- **Database:** SQLite
- **Network:** testnet (override with `--network mainnet`)
- **Auto-unlock:** enabled via password file

## Container Naming & Ports

| Container | Purpose | Ports |
|-----------|---------|-------|
| `litd` | Main Lightning Terminal | 8443, 10009, 9735, 8080 |
| `litd-signer` | Remote signer (lnd) | 10012, 10013 |
| `litd-bitcoind` | Bitcoin Core (regtest only) | 18443, 28332, 28333 |

### Port Reference

| Port  | Service   | Description                    |
|-------|-----------|--------------------------------|
| 8443  | litd UI   | Lightning Terminal web UI      |
| 9735  | Lightning | Peer-to-peer Lightning Network |
| 10009 | gRPC      | lncli and programmatic access  |
| 8080  | REST      | REST API (wallet, etc.)        |
| 10012 | Signer gRPC | Remote signer RPC            |
| 10013 | Signer REST | Signer REST API              |

## File Locations

| Path | Purpose |
|------|---------|
| `~/.lnget/lnd/wallet-password.txt` | Wallet unlock passphrase (0600) |
| `~/.lnget/lnd/seed.txt` | 24-word mnemonic backup (0600, standalone only) |
| `~/.lnget/lnd/signer-credentials/` | Imported signer credentials (watch-only) |
| `versions.env` | Pinned container image versions |
| `skills/lnd/templates/` | Docker compose and config templates |
| `skills/lnd/profiles/` | Profile .env files |

## Version Pinning

Container image versions are pinned in `versions.env` at the repo root:

```bash
LITD_VERSION=v0.16.0-alpha
LND_VERSION=v0.20.0-beta
```

Override at runtime:

```bash
LITD_VERSION=v0.17.0-alpha skills/lnd/scripts/start-lnd.sh
```

## Integration with lnget

Once litd is running with a funded wallet and open channels:

```bash
lnget config init
lnget ln status
lnget --max-cost 1000 https://api.example.com/paid-data
```

## Security Considerations

See [references/security.md](references/security.md) for detailed guidance.

**Default model (watch-only with remote signer):**
- No seed or private keys on the agent machine
- Signing delegated to signer container via gRPC
- Set up with the `lightning-security-module` skill

**Standalone model (testing only):**
- Wallet passphrase and seed stored on disk (0600)
- Suitable for testnet and quick testing

**Macaroon security:**
- Never give agents the admin macaroon in production
- Bake scoped macaroons with the `macaroon-bakery` skill

## Troubleshooting

### "wallet not found"
Run `skills/lnd/scripts/create-wallet.sh` to create the wallet.

### "wallet locked"
Run `skills/lnd/scripts/unlock-wallet.sh`. Auto-unlock is enabled by default.

### "chain backend is still syncing"
Neutrino needs time to sync headers:
```bash
skills/lnd/scripts/lncli.sh getinfo | jq '{synced_to_chain, block_height}'
```

### Container not starting
```bash
docker logs litd
docker logs litd-signer
```

### "remote signer not reachable"
```bash
docker ps | grep litd-signer
docker logs litd-signer
```

## [Additional Markdown]

### references/security.md

# LND Wallet Security Guide

## Default Model: Watch-Only with Remote Signer

The default setup uses lnd's remote signer architecture. The agent machine runs
a **watch-only** lnd node that delegates all signing to a separate **signer**
node on a secured machine. No private keys exist on the agent machine.

```
Agent Machine (watch-only)  <--gRPC-->  Signer Machine (keys)
  - Runs neutrino                        - Holds seed
  - Manages channels                     - Signs commitments
  - Routes payments                      - Signs on-chain txs
  - No key material                      - Minimal attack surface
```

Set up the signer with the `lightning-security-module` skill, then import
credentials on the agent machine with `import-credentials.sh`.

**What stays on the signer:**
- 24-word seed mnemonic
- All private keys (funding, revocation, HTLC)
- Wallet database with key material

**What gets imported to the agent:**
- Account xpubs (public keys only — cannot spend)
- Signer TLS certificate (for authenticated gRPC)
- Signer macaroon (for RPC auth — scope down for production)

**Threat model:**
- Compromised agent machine cannot sign transactions or extract keys
- Attacker with agent access can see balances and channel state but not spend
- Signer compromise is full compromise — secure that machine accordingly

## Standalone Model: Passphrase on Disk (Testing Only)

When running in standalone mode (`--mode standalone`), wallet credentials are
stored as files on disk for agent automation convenience:

| File | Contents | Permissions |
|------|----------|-------------|
| `~/.lnget/lnd/wallet-password.txt` | Wallet unlock passphrase | 0600 |
| `~/.lnget/lnd/seed.txt` | 24-word BIP39 mnemonic | 0600 |

**This is suitable for:**
- Testnet and signet development
- Small mainnet amounts for micropayments
- Quick agent testing where security is not a concern

**Risks:**
- Any process running as the same user can read the files
- Disk compromise exposes both passphrase and seed
- No protection against malicious software on the same machine

### Wallet Passphrase

The wallet passphrase encrypts the wallet database on disk. Without it, the
wallet cannot be unlocked and funds cannot be spent.

**Auto-unlock:** The default lnd config includes `wallet-unlock-password-file`
which reads the passphrase on startup. This means the node is operational
immediately after a restart without manual intervention.

**Manual unlock:** Remove `wallet-unlock-password-file` from `lnd.conf` to
require manual unlock via `lncli unlock` or the REST API after each restart.

### Seed Mnemonic

The 24-word seed is the master secret from which all keys are derived. With the
seed, the entire wallet can be reconstructed on any lnd instance.

**Current storage:** Plain text file at `~/.lnget/lnd/seed.txt` with mode 0600.

**To improve standalone security:**

1. **Encrypted file:** Encrypt the seed file with a separate passphrase using
   GPG or age. The agent would need the encryption passphrase only during
   wallet recovery.

2. **OS keychain:** Store the seed in the operating system's keychain (macOS
   Keychain, Linux Secret Service). Requires keychain unlock but survives
   disk inspection.

3. **Migrate to remote signer:** The recommended path. Use the
   `lightning-security-module` skill to move keys to a separate machine.

## Macaroon Security

lnd uses macaroons for API authentication. Macaroons are bearer tokens with
cryptographic capabilities — whoever holds a macaroon can exercise its
permissions.

### Built-in Macaroons

| Macaroon | Capabilities |
|----------|-------------|
| `admin.macaroon` | Full access (read, write, generate invoices, send payments) |
| `readonly.macaroon` | Read-only access (getinfo, balances, list operations) |
| `invoice.macaroon` | Create and manage invoices only |

### Macaroon Bakery: Least-Privilege Access

**Never give agents the admin macaroon in production.** Use the
`macaroon-bakery` skill to bake custom macaroons with only the permissions each
agent needs. It supports preset roles (`pay-only`, `invoice-only`, `read-only`,
`channel-admin`, `signer-only`) and custom permission sets.

```bash
# Bake a pay-only macaroon
skills/macaroon-bakery/scripts/bake.sh --role pay-only

# Inspect a macaroon's permissions
skills/macaroon-bakery/scripts/bake.sh --inspect <path-to-macaroon>
```

See the `macaroon-bakery` skill for full usage, rotation, and best practices.

### Macaroon Scoping for Remote Signer

When using the remote signer architecture, the macaroon included in the
credentials bundle grants the watch-only node access to the signer's RPC. For
production, replace the admin macaroon with a signing-only macaroon:

```bash
# On the signer machine
skills/macaroon-bakery/scripts/bake.sh --role signer-only \
    --rpc-port 10012 --lnddir ~/.lnd-signer
```

Then re-export the credentials bundle with this macaroon instead of
`admin.macaroon`.

## Production Checklist

- [x] Use remote signer (default mode) — keys never on agent machine
- [ ] Bake least-privilege macaroons for each agent role
- [ ] Replace admin macaroon in signer credentials with signing-only macaroon
- [ ] Set file permissions: `chmod 600` on all credential files
- [ ] Restrict signer RPC to specific IP addresses via firewall
- [ ] Use testnet/signet for development, mainnet only for production
- [ ] Monitor wallet balance for unexpected changes
- [ ] Keep lnd updated to latest stable release
- [ ] Backup seed on signer in a separate, secure location
- [ ] Set up macaroon rotation schedule
- [ ] Run signer on dedicated hardware or hardened VM

## Future Enhancements

- **litd accounts:** Lightning Terminal's account system for spending limits and
  fine-grained access control
- **Hardware signing devices:** Replace signer lnd with an HSM or hardware
  wallet for tamper-resistant key storage
- **Multi-party signing:** Require multiple signers for high-value transactions
  (threshold signatures)
- **Encrypted credential storage:** OS keychain integration for macaroons and
  TLS credentials


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "roasbeef",
  "slug": "lnd",
  "displayName": "Lnd",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770849663629,
    "commit": "https://github.com/openclaw/skills/commit/13fe77a199e85b60dd51e90604d48c776c8aa7b6"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770777551765,
      "commit": "https://github.com/openclaw/skills/commit/2f569e3fcbaf11aa808194fe4aed8100e69c6ab7"
    }
  ]
}
```

### profiles/debug.env

```env
# Debug profile — verbose logging for troubleshooting.
# Per-subsystem trace levels are set directly via LND_DEBUG.
LND_DEBUG=PEER=trace,HSWC=trace,CNCT=trace,DISC=trace,RPCS=trace
LITD_EXTRA_ARGS=
```

### profiles/default.env

```env
# Default profile — standard operation.
LND_DEBUG=info
LITD_EXTRA_ARGS=
```

### profiles/regtest.env

```env
# Regtest development profile.
NETWORK=regtest
LND_DEBUG=debug
LITD_EXTRA_ARGS=
```

### profiles/taproot.env

```env
# Taproot channels profile — enable simple taproot channels.
LND_DEBUG=debug
LITD_EXTRA_ARGS=--lnd.protocol.simple-taproot-chans
```

### profiles/wumbo.env

```env
# Wumbo channels profile — enable large channels up to 10 BTC.
LND_DEBUG=debug
LITD_EXTRA_ARGS="--lnd.protocol.wumbo-channels --lnd.maxchansize=1000000000"
```

### scripts/create-wallet.sh

```shell
#!/usr/bin/env bash
# Create an encrypted lnd / litd wallet with secure credential storage.
#
# Container mode (default — auto-detects litd container):
#   create-wallet.sh                                      # Auto-detect litd
#   create-wallet.sh --container litd                     # Explicit container
#   create-wallet.sh --container litd --mode standalone   # Standalone in container
#   create-wallet.sh --container litd-signer              # Signer container
#
# Native mode:
#   create-wallet.sh --native                             # Local lnd
#   create-wallet.sh --native --signer-host 10.0.0.5:10012  # Watch-only native
#   create-wallet.sh --native --mode standalone           # Standalone native
#   create-wallet.sh --native --recover --seed-file ~/seed.txt
#
# Remote mode:
#   create-wallet.sh --rest-host remote.host --rest-port 8080
#
# Modes:
#   watchonly   (default) — imports accounts from signer, no seed on this machine.
#              Requires signer credentials imported via import-credentials.sh.
#   standalone  — generates seed locally (keys on disk, less secure)
#
# Stores credentials at:
#   ~/.lnget/lnd/wallet-password.txt  (mode 0600)
#   ~/.lnget/lnd/seed.txt             (mode 0600, standalone mode only)

set -e

LNGET_LND_DIR="${LNGET_LND_DIR:-$HOME/.lnget/lnd}"
LND_DIR="${LND_DIR:-$HOME/.lnd}"
NETWORK="testnet"
PASSWORD=""
RECOVER=false
SEED_FILE=""
REST_PORT=8080
REST_HOST="localhost"
MODE="watchonly"
SIGNER_HOST="${LND_SIGNER_HOST:-}"
CONTAINER=""
NATIVE=false

# Parse arguments.
while [[ $# -gt 0 ]]; do
    case $1 in
        --mode)
            MODE="$2"
            shift 2
            ;;
        --signer-host)
            SIGNER_HOST="$2"
            shift 2
            ;;
        --password)
            PASSWORD="$2"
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
        --recover)
            RECOVER=true
            shift
            ;;
        --seed-file)
            SEED_FILE="$2"
            shift 2
            ;;
        --rest-port)
            REST_PORT="$2"
            shift 2
            ;;
        --rest-host)
            REST_HOST="$2"
            shift 2
            ;;
        --container)
            CONTAINER="$2"
            shift 2
            ;;
        --native)
            NATIVE=true
            shift
            ;;
        -h|--help)
            echo "Usage: create-wallet.sh [options]"
            echo ""
            echo "Create an encrypted lnd / litd wallet."
            echo ""
            echo "Connection options:"
            echo "  --container NAME    Create wallet in a Docker container"
            echo "  --native            Create wallet on local lnd process"
            echo "  --rest-host HOST    REST API host (default: localhost)"
            echo "  --rest-port PORT    REST API port (default: 8080)"
            echo ""
            echo "Wallet options:"
            echo "  --mode MODE         Wallet mode: watchonly (default) or standalone"
            echo "  --signer-host HOST  Signer RPC address (required for watchonly native)"
            echo "  --password PASS     Wallet passphrase (auto-generated if omitted)"
            echo "  --network NETWORK   Bitcoin network (default: testnet)"
            echo "  --lnddir DIR        lnd data directory (default: ~/.lnd)"
            echo "  --recover           Recover wallet from existing seed (standalone only)"
            echo "  --seed-file FILE    Path to seed file for recovery (standalone only)"
            echo ""
            echo "Modes:"
            echo "  watchonly    Import accounts from remote signer (no keys on this machine)"
            echo "  standalone   Generate seed locally (keys on disk, use for testing)"
            echo ""
            echo "Container auto-detection order: litd > litd-shared > lnd > lnd-shared"
            echo ""
            echo "Environment:"
            echo "  LND_SIGNER_HOST     Default signer host (overridden by --signer-host)"
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Validate mode.
if [ "$MODE" != "watchonly" ] && [ "$MODE" != "standalone" ]; then
    echo "Error: Invalid mode '$MODE'. Use 'watchonly' or 'standalone'." >&2
    exit 1
fi

# Auto-detect container if not native and no container specified.
if [ "$NATIVE" = false ] && [ -z "$CONTAINER" ] && [ "$REST_HOST" = "localhost" ]; then
    if command -v docker &>/dev/null; then
        for candidate in litd litd-shared lnd lnd-shared; do
            if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "$candidate"; then
                CONTAINER="$candidate"
                break
            fi
        done
    fi

    # If no container found and no explicit native flag, fall back to native.
    if [ -z "$CONTAINER" ]; then
        NATIVE=true
    fi
fi

# Container mode: verify container is running.
if [ -n "$CONTAINER" ]; then
    if ! docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "$CONTAINER"; then
        echo "Error: Container '$CONTAINER' is not running." >&2
        echo "Start it with: skills/lnd/scripts/docker-start.sh" >&2
        exit 1
    fi
fi

# Watch-only mode validations (native only — container mode gets credentials
# from the signer container via Docker network).
if [ "$MODE" = "watchonly" ] && [ "$NATIVE" = true ]; then
    CREDS_DIR="$LNGET_LND_DIR/signer-credentials"

    if [ -z "$SIGNER_HOST" ]; then
        echo "Error: --signer-host is required in watchonly native mode." >&2
        echo "Example: create-wallet.sh --native --signer-host 10.0.0.5:10012" >&2
        echo "For container mode, signer credentials are managed via Docker." >&2
        exit 1
    fi

    if [ ! -f "$CREDS_DIR/accounts.json" ]; then
        echo "Error: Signer credentials not found at $CREDS_DIR/accounts.json" >&2
        echo "Run import-credentials.sh first to import the signer's credentials bundle." >&2
        exit 1
    fi

    if [ ! -f "$CREDS_DIR/tls.cert" ] || [ ! -f "$CREDS_DIR/admin.macaroon" ]; then
        echo "Error: Signer TLS cert or macaroon not found in $CREDS_DIR" >&2
        echo "Run import-credentials.sh first." >&2
        exit 1
    fi
fi

# Watch-only mode in container mode: check for accounts.json on host or in
# the signer container.
if [ "$MODE" = "watchonly" ] && [ -n "$CONTAINER" ]; then
    CREDS_DIR="$LNGET_LND_DIR/signer-credentials"

    if [ ! -f "$CREDS_DIR/accounts.json" ]; then
        echo "Error: Signer accounts not found at $CREDS_DIR/accounts.json" >&2
        echo "" >&2
        echo "Export credentials from the signer container first:" >&2
        echo "  skills/lightning-security-module/scripts/export-credentials.sh" >&2
        exit 1
    fi
fi

echo "=== Wallet Setup ==="
echo ""
if [ -n "$CONTAINER" ]; then
    echo "Container:  $CONTAINER"
else
    echo "Mode:       native"
fi
echo "Wallet:     $MODE"
echo "Network:    $NETWORK"
if [ "$NATIVE" = true ]; then
    echo "lnd dir:    $LND_DIR"
fi
echo "Creds dir:  $LNGET_LND_DIR"
if [ "$MODE" = "watchonly" ] && [ -n "$SIGNER_HOST" ]; then
    echo "Signer:     $SIGNER_HOST"
fi
echo ""

if [ "$MODE" = "standalone" ]; then
    echo "WARNING: Running in standalone mode. Private keys will be stored on this machine."
    echo "For production use, set up a remote signer with the lightning-security-module skill."
    echo ""
fi

# Create credential storage directory with restricted permissions.
mkdir -p "$LNGET_LND_DIR"
chmod 700 "$LNGET_LND_DIR"

PASSWORD_FILE="$LNGET_LND_DIR/wallet-password.txt"
SEED_OUTPUT="$LNGET_LND_DIR/seed.txt"

# Generate or use provided passphrase.
if [ -n "$PASSWORD" ]; then
    echo "Using provided passphrase."
else
    echo "Generating secure passphrase..."
    PASSWORD=$(openssl rand -base64 32 | tr -d '/+=' | head -c 32)
fi

# Store passphrase with restricted permissions on host.
echo -n "$PASSWORD" > "$PASSWORD_FILE"
chmod 600 "$PASSWORD_FILE"
echo "Passphrase saved to $PASSWORD_FILE (mode 0600)"
echo ""

# Copy password file into container if applicable.
if [ -n "$CONTAINER" ]; then
    docker cp "$PASSWORD_FILE" "$CONTAINER:/root/.lnd/wallet-password.txt"
    echo "Password file copied into container."
fi

# Container port for docker port mapping (litd exposes REST on 8080).
CONTAINER_PORT=8080
source "$SCRIPT_DIR/../../lib/rest.sh"

# For native mode, check if lnd is running; start it temporarily if needed.
if [ "$NATIVE" = true ]; then
    if ! lncli --network="$NETWORK" --lnddir="$LND_DIR" getinfo &>/dev/null 2>&1; then
        # Check if lnd is at least responding on REST (running but wallet not
        # created).
        if rest_call GET "/v1/state" &>/dev/null; then
            echo "lnd is running, waiting for wallet creation."
        elif pgrep -x lnd &>/dev/null; then
            echo "lnd is running but wallet is locked or not yet created."
        else
            echo "Starting lnd temporarily for wallet creation..."

            # Build launch args based on mode.
            LND_ARGS=(
                --lnddir="$LND_DIR"
                --bitcoin.active
                "--bitcoin.$NETWORK"
                --bitcoin.node=neutrino
                --neutrino.addpeer=btcd0.lightning.computer
                --neutrino.addpeer=mainnet1-btcd.zaphq.io
                --db.backend=sqlite
                "--restlisten=localhost:$REST_PORT"
                --rpclisten=localhost:10009
                --wallet-unlock-password-file="$PASSWORD_FILE"
                --wallet-unlock-allow-create
            )

            # Watch-only mode: must enable remote signer before wallet
            # creation. lnd requires remotesigner config to be present at
            # startup to accept a watch-only wallet via initwallet.
            if [ "$MODE" = "watchonly" ]; then
                CREDS_DIR="$LNGET_LND_DIR/signer-credentials"
                LND_ARGS+=(
                    --remotesigner.enable
                    "--remotesigner.rpchost=$SIGNER_HOST"
                    "--remotesigner.tlscertpath=$CREDS_DIR/tls.cert"
                    "--remotesigner.macaroonpath=$CREDS_DIR/admin.macaroon"
                )
            fi

            lnd "${LND_ARGS[@]}" &
            LND_PID=$!

            echo "Waiting for lnd to start (PID: $LND_PID)..."
            for i in {1..30}; do
                if rest_call GET "/v1/state" &>/dev/null; then
                    break
                fi
                if ! kill -0 "$LND_PID" 2>/dev/null; then
                    echo "Error: lnd exited unexpectedly." >&2
                    exit 1
                fi
                sleep 2
                echo "  Waiting... ($i/30)"
            done
            echo ""
        fi
    fi
else
    # Container mode: wait for REST API to be available inside container.
    wait_for_rest
fi

# Branch based on mode.
if [ "$MODE" = "watchonly" ]; then
    # --- Watch-only mode: import accounts from signer ---
    CREDS_DIR="$LNGET_LND_DIR/signer-credentials"
    ACCOUNTS_FILE="$CREDS_DIR/accounts.json"

    echo "=== Creating Watch-Only Wallet ==="
    echo "Importing accounts from: $ACCOUNTS_FILE"
    echo ""

    # Transform accounts from lncli format to initwallet format.
    # lncli outputs: {accounts: [{name, address_type, extended_public_key,
    # derivation_path, ...}]}
    # initwallet expects: {watch_only: {accounts: [{purpose, coin_type,
    # account, xpub}]}}
    WO_ACCOUNTS=$(jq '[.accounts[] | {
        purpose: (.derivation_path | split("/")[1] | rtrimstr("'"'"'") | tonumber),
        coin_type: (.derivation_path | split("/")[2] | rtrimstr("'"'"'") | tonumber),
        account: (.derivation_path | split("/")[3] | rtrimstr("'"'"'") | tonumber),
        xpub: .extended_public_key
    }]' "$ACCOUNTS_FILE")

    ACCOUNT_COUNT=$(echo "$WO_ACCOUNTS" | jq 'length')
    echo "Importing $ACCOUNT_COUNT accounts..."

    PAYLOAD=$(jq -n \
        --arg pass "$(echo -n "$PASSWORD" | base64)" \
        --argjson accounts "$WO_ACCOUNTS" \
        '{wallet_password: $pass, watch_only: {master_key_birthday_timestamp: "0", accounts: $accounts}}')

    RESPONSE=$(rest_call POST "/v1/initwallet" "$PAYLOAD")

    # Check for errors.
    ERROR=$(echo "$RESPONSE" | jq -r '.message // empty' 2>/dev/null)
    if [ -n "$ERROR" ]; then
        echo "Error creating watch-only wallet: $ERROR" >&2
        exit 1
    fi

    echo "Watch-only wallet created successfully!"
    echo "No seed or private keys stored on this machine."
    echo ""
    echo "=== Credential Locations ==="
    echo "  Passphrase:  $PASSWORD_FILE"
    echo "  Accounts:    $ACCOUNTS_FILE"
    echo ""
    echo "Next steps:"
    if [ -n "$CONTAINER" ]; then
        echo "  1. Check status: skills/lnd/scripts/lncli.sh getinfo"
        echo "  2. Fund wallet: skills/lnd/scripts/lncli.sh newaddress p2tr"
    else
        echo "  1. Start lnd: skills/lnd/scripts/start-lnd.sh --native --signer-host $SIGNER_HOST"
        echo "  2. Fund wallet: skills/lnd/scripts/lncli.sh newaddress p2tr"
    fi

elif [ "$MODE" = "standalone" ]; then
    # --- Standalone mode: generate seed locally ---

    if [ "$RECOVER" = true ]; then
        echo "=== Recovering Wallet ==="
        if [ -z "$SEED_FILE" ]; then
            echo "Error: --seed-file required for recovery" >&2
            exit 1
        fi
        if [ ! -f "$SEED_FILE" ]; then
            echo "Error: Seed file not found: $SEED_FILE" >&2
            exit 1
        fi

        # Read seed words from file.
        SEED_WORDS=$(cat "$SEED_FILE" | tr '\n' ' ' | xargs)
        SEED_JSON=$(echo "$SEED_WORDS" | tr ' ' '\n' | jq -R . | jq -s .)

        # Build recovery request.
        PAYLOAD=$(jq -n \
            --arg pass "$(echo -n "$PASSWORD" | base64)" \
            --argjson seed "$SEED_JSON" \
            '{wallet_password: $pass, cipher_seed_mnemonic: $seed}')

        RESPONSE=$(rest_call POST "/v1/initwallet" "$PAYLOAD")

        # Check for errors.
        ERROR=$(echo "$RESPONSE" | jq -r '.message // empty' 2>/dev/null)
        if [ -n "$ERROR" ]; then
            echo "Error recovering wallet: $ERROR" >&2
            exit 1
        fi

        echo "Wallet recovered successfully."
    else
        echo "=== Creating New Wallet (Standalone) ==="

        # Generate seed first.
        echo "Generating wallet seed..."
        SEED_RESPONSE=$(rest_call GET "/v1/genseed")

        # Extract mnemonic.
        MNEMONIC=$(echo "$SEED_RESPONSE" | jq -r '.cipher_seed_mnemonic[]' 2>/dev/null)
        if [ -z "$MNEMONIC" ] || [ "$MNEMONIC" = "null" ]; then
            echo "Error: Failed to generate seed." >&2
            echo "Response: $SEED_RESPONSE" >&2
            exit 1
        fi

        # Store seed with restricted permissions on host.
        echo "$MNEMONIC" > "$SEED_OUTPUT"
        chmod 600 "$SEED_OUTPUT"
        echo "Seed mnemonic saved to $SEED_OUTPUT (mode 0600)"
        echo ""

        # Initialize wallet with password and seed.
        SEED_JSON=$(echo "$MNEMONIC" | jq -R . | jq -s .)
        PAYLOAD=$(jq -n \
            --arg pass "$(echo -n "$PASSWORD" | base64)" \
            --argjson seed "$SEED_JSON" \
            '{wallet_password: $pass, cipher_seed_mnemonic: $seed}')

        RESPONSE=$(rest_call POST "/v1/initwallet" "$PAYLOAD")

        # Check for errors.
        ERROR=$(echo "$RESPONSE" | jq -r '.message // empty' 2>/dev/null)
        if [ -n "$ERROR" ]; then
            echo "Error creating wallet: $ERROR" >&2
            exit 1
        fi

        echo "Wallet created successfully!"
    fi

    echo ""
    echo "=== Credential Locations ==="
    echo "  Passphrase: $PASSWORD_FILE"
    if [ "$RECOVER" = false ]; then
        echo "  Seed:       $SEED_OUTPUT"
    fi
    echo ""
    echo "IMPORTANT: Both files are stored with restricted permissions (0600)."
    echo "The seed mnemonic is your wallet backup. Keep it safe."
    echo "For production use, set up a remote signer with the lightning-security-module skill."
    echo ""
    echo "Next steps:"
    if [ -n "$CONTAINER" ]; then
        echo "  1. Check status: skills/lnd/scripts/lncli.sh getinfo"
        echo "  2. Fund wallet: skills/lnd/scripts/lncli.sh newaddress p2tr"
    else
        echo "  1. Start lnd: skills/lnd/scripts/start-lnd.sh --native --mode standalone"
        echo "  2. Fund wallet: skills/lnd/scripts/lncli.sh newaddress p2tr"
    fi
fi
```

### scripts/docker-start.sh

```shell
#!/usr/bin/env bash
# Start litd (Lightning Terminal) containers.
#
# Usage:
#   docker-start.sh                          # Standalone litd, testnet (default)
#   docker-start.sh --watchonly              # Watch-only + signer (production)
#   docker-start.sh --regtest                # Regtest with bitcoind (dev)
#   docker-start.sh --watchonly --regtest    # Watch-only + signer on regtest
#   docker-start.sh --network mainnet        # Override network
#   docker-start.sh --profile taproot        # Load profile
#   docker-start.sh --foreground             # Run in foreground (show logs)
#   docker-start.sh --args "--lnd.foo=bar"   # Extra litd arguments
#
# Profiles: default, taproot, wumbo, debug, regtest

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE_DIR="$SCRIPT_DIR/../templates"
PROFILE_DIR="$SCRIPT_DIR/../profiles"
VERSIONS_FILE="$SCRIPT_DIR/../../../versions.env"
LIB_DIR="$SCRIPT_DIR/../../lib"

MODE="standalone"
REGTEST=false
BUILD=false
DETACH=true
PROFILE=""
CUSTOM_ARGS=""
CUSTOM_NETWORK=""
DOCKER_NETWORK=""

# Source pinned versions so compose files pick them up as env vars.
if [ -f "$VERSIONS_FILE" ]; then
    source "$VERSIONS_FILE"
    export LITD_VERSION LITD_IMAGE LND_VERSION LND_IMAGE
    export BITCOIN_CORE_VERSION BITCOIN_CORE_IMAGE
fi

# Source config generation functions.
source "$LIB_DIR/config-gen.sh"

# Parse arguments.
while [[ $# -gt 0 ]]; do
    case $1 in
        --watchonly)
            MODE="watchonly"
            shift
            ;;
        --regtest)
            REGTEST=true
            shift
            ;;
        --build)
            BUILD=true
            shift
            ;;
        --foreground|-f)
            DETACH=false
            shift
            ;;
        --profile|-p)
            PROFILE="$2"
            shift 2
            ;;
        --network)
            CUSTOM_NETWORK="$2"
            shift 2
            ;;
        --docker-network)
            DOCKER_NETWORK="$2"
            shift 2
            ;;
        --args|-a)
            CUSTOM_ARGS="$2"
            shift 2
            ;;
        --list-profiles)
            echo "Available profiles:"
            echo ""
            for f in "$PROFILE_DIR"/*.env; do
                name=$(basename "$f" .env)
                desc=$(head -1 "$f" | sed 's/^# //')
                printf "  %-15s %s\n" "$name" "$desc"
            done
            echo ""
            echo "Usage: docker-start.sh --profile <name>"
            exit 0
            ;;
        -h|--help)
            echo "Usage: docker-start.sh [options]"
            echo ""
            echo "Start litd (Lightning Terminal) containers."
            echo ""
            echo "Modes:"
            echo "  (default)              Standalone litd with neutrino (testnet)"
            echo "  --watchonly            Watch-only litd + remote signer"
            echo "  --regtest              litd + bitcoind for local development"
            echo "  --watchonly --regtest  Watch-only + signer on regtest"
            echo ""
            echo "Configuration:"
            echo "  --profile, -p         Load profile (taproot, wumbo, debug, regtest)"
            echo "  --network NET         Override network (testnet, mainnet, signet)"
            echo "  --docker-network NET  Docker network to join (for external bitcoind)"
            echo "  --args, -a            Extra litd arguments (quoted string)"
            echo "  --list-profiles       Show available profiles"
            echo ""
            echo "Options:"
            echo "  --build               Rebuild images before starting"
            echo "  --foreground, -f      Run in foreground (show logs)"
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Handle --regtest flag: if MODE is still standalone, set to regtest.
# If MODE is watchonly, keep it as watchonly but set network to regtest.
if [ "$REGTEST" = true ] && [ "$MODE" = "standalone" ]; then
    MODE="regtest"
fi

# Load profile if specified.
if [ -n "$PROFILE" ]; then
    PROFILE_FILE="$PROFILE_DIR/$PROFILE.env"
    if [ -f "$PROFILE_FILE" ]; then
        echo "Loading profile: $PROFILE"
        source "$PROFILE_FILE"
    else
        echo "Error: Profile '$PROFILE' not found." >&2
        echo "Available profiles:"
        ls -1 "$PROFILE_DIR"/*.env 2>/dev/null | xargs -n1 basename | sed 's/.env$//'
        exit 1
    fi
fi

# Override network if specified on command line.
if [ -n "$CUSTOM_NETWORK" ]; then
    NETWORK="$CUSTOM_NETWORK"
fi

# Append custom args to profile extra args.
if [ -n "$CUSTOM_ARGS" ]; then
    if [ -n "$LITD_EXTRA_ARGS" ]; then
        LITD_EXTRA_ARGS="$LITD_EXTRA_ARGS $CUSTOM_ARGS"
    else
        LITD_EXTRA_ARGS="$CUSTOM_ARGS"
    fi
fi

# Select compose file based on mode.
case "$MODE" in
    standalone)
        COMPOSE_FILE="docker-compose.yml"
        ;;
    watchonly)
        COMPOSE_FILE="docker-compose-watchonly.yml"
        ;;
    regtest)
        COMPOSE_FILE="docker-compose-regtest.yml"
        ;;
esac

# Determine effective network (regtest flag overrides for watchonly mode).
if [ "$REGTEST" = true ]; then
    EFFECTIVE_NETWORK="regtest"
else
    EFFECTIVE_NETWORK="${NETWORK:-testnet}"
fi

# --- Generate runtime config from template ---

LNGET_LND_DIR="${LNGET_LND_DIR:-$HOME/.lnget/lnd}"
mkdir -p "$LNGET_LND_DIR"

case "$MODE" in
    standalone)
        generate_litd_config \
            "$TEMPLATE_DIR/litd.conf.template" \
            "$LNGET_LND_DIR/litd.conf" \
            "${NETWORK:-testnet}" \
            "${LND_DEBUG:-info}" \
            "${NODE_ALIAS:-litd-agent}" \
            "${UI_PASSWORD:-agent-litd-password}" \
            "$LITD_EXTRA_ARGS"
        ;;
    regtest)
        generate_litd_config \
            "$TEMPLATE_DIR/litd-regtest.conf.template" \
            "$LNGET_LND_DIR/litd.conf" \
            "regtest" \
            "${LND_DEBUG:-debug}" \
            "${NODE_ALIAS:-litd-agent}" \
            "${UI_PASSWORD:-agent-litd-password}" \
            "$LITD_EXTRA_ARGS"
        ;;
    watchonly)
        generate_litd_config \
            "$TEMPLATE_DIR/litd-watchonly.conf.template" \
            "$LNGET_LND_DIR/litd.conf" \
            "$EFFECTIVE_NETWORK" \
            "${LND_DEBUG:-info}" \
            "${NODE_ALIAS:-litd-agent}" \
            "${UI_PASSWORD:-agent-litd-password}" \
            "$LITD_EXTRA_ARGS"

        SIGNER_TEMPLATE_DIR="$SCRIPT_DIR/../../lightning-security-module/templates"
        generate_lnd_config \
            "$SIGNER_TEMPLATE_DIR/signer-lnd.conf.template" \
            "$LNGET_LND_DIR/signer-lnd.conf" \
            "$EFFECTIVE_NETWORK" \
            "${SIGNER_DEBUG:-info}" \
            ""

        export SIGNER_CONF_PATH="$LNGET_LND_DIR/signer-lnd.conf"
        ;;
esac

export LITD_CONF_PATH="$LNGET_LND_DIR/litd.conf"

# --- Start containers ---

cd "$TEMPLATE_DIR"

echo "=== Starting litd ($MODE mode$([ "$REGTEST" = true ] && [ "$MODE" = "watchonly" ] && echo " + regtest")) ==="
echo "  Compose:  $COMPOSE_FILE"
echo "  Config:   $LITD_CONF_PATH"
echo "  Network:  $EFFECTIVE_NETWORK"
if [ -n "$PROFILE" ]; then
    echo "  Profile:  $PROFILE"
fi
if [ -n "$LITD_EXTRA_ARGS" ]; then
    echo "  Extra:    $LITD_EXTRA_ARGS"
fi
echo ""

# Build the docker-compose command.
CMD="docker compose -f $COMPOSE_FILE"

if [ "$BUILD" = true ]; then
    CMD="$CMD up --build"
else
    CMD="$CMD up"
fi

if [ "$DETACH" = true ]; then
    CMD="$CMD -d"
fi

echo "Running: $CMD"
eval "$CMD"

# When watchonly + regtest, join the regtest Docker network so the signer and
# litd can reach the existing bitcoind container.
if [ "$REGTEST" = true ] && [ "$MODE" = "watchonly" ]; then
    REGTEST_NETWORK="${DOCKER_NETWORK:-$(docker network ls --filter name=regtest --format '{{.Name}}' | head -1)}"
    if [ -n "$REGTEST_NETWORK" ]; then
        echo "Connecting containers to regtest network: $REGTEST_NETWORK"
        docker network connect "$REGTEST_NETWORK" litd-signer 2>/dev/null || true
        docker network connect "$REGTEST_NETWORK" litd 2>/dev/null || true
    else
        echo "Warning: No regtest Docker network found." >&2
        echo "Start regtest bitcoind first, or use --docker-network to specify." >&2
    fi
fi

if [ "$DETACH" = true ]; then
    echo ""
    echo "litd started in background."
    echo ""
    echo "Check logs:"
    echo "  docker logs -f litd"
    echo ""
    echo "Run commands:"
    echo "  skills/lnd/scripts/lncli.sh getinfo"
    echo ""

    if [ "$MODE" = "standalone" ] || [ "$MODE" = "regtest" ]; then
        echo "Next: create a wallet (if first run):"
        echo "  skills/lnd/scripts/create-wallet.sh --container litd"
    elif [ "$MODE" = "watchonly" ]; then
        echo "Next steps:"
        echo "  1. Set up signer wallet:"
        echo "     skills/lightning-security-module/scripts/setup-signer.sh --container litd-signer"
        echo "  2. Export credentials:"
        echo "     skills/lightning-security-module/scripts/export-credentials.sh --container litd-signer"
        echo "  3. Import credentials into litd and create watch-only wallet"
    fi
fi
```

### scripts/docker-stop.sh

```shell
#!/usr/bin/env bash
# Stop litd (Lightning Terminal) containers.
#
# Usage:
#   docker-stop.sh                  # Stop standalone (preserve data)
#   docker-stop.sh --clean          # Stop and remove volumes
#   docker-stop.sh --watchonly      # Stop watch-only + signer
#   docker-stop.sh --regtest        # Stop regtest mode
#   docker-stop.sh --all            # Stop all litd containers

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE_DIR="$SCRIPT_DIR/../templates"
MODE=""
CLEAN=false

# Parse arguments.
while [[ $# -gt 0 ]]; do
    case $1 in
        --clean|-v)
            CLEAN=true
            shift
            ;;
        --watchonly)
            MODE="watchonly"
            shift
            ;;
        --regtest)
            MODE="regtest"
            shift
            ;;
        --all)
            MODE="all"
            shift
            ;;
        -h|--help)
            echo "Usage: docker-stop.sh [options]"
            echo ""
            echo "Stop litd containers."
            echo ""
            echo "Options:"
            echo "  --clean, -v       Remove volumes (clean state)"
            echo "  --watchonly        Stop watch-only + signer containers"
            echo "  --regtest          Stop regtest containers"
            echo "  --all              Stop all litd containers regardless of mode"
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Auto-detect mode from running containers if not specified.
if [ -z "$MODE" ]; then
    if docker ps --format '{{.Names}}' 2>/dev/null | grep -q '^litd-bitcoind$'; then
        MODE="regtest"
    elif docker ps --format '{{.Names}}' 2>/dev/null | grep -q '^litd-signer$'; then
        MODE="watchonly"
    elif docker ps --format '{{.Names}}' 2>/dev/null | grep -q '^litd$'; then
        MODE="standalone"
    else
        echo "No litd containers found running."
        exit 0
    fi
fi

cd "$TEMPLATE_DIR"

# Stop all litd containers regardless of mode.
if [ "$MODE" = "all" ]; then
    echo "Stopping all litd containers..."
    for file in docker-compose.yml docker-compose-watchonly.yml docker-compose-regtest.yml; do
        if [ -f "$file" ]; then
            if [ "$CLEAN" = true ]; then
                docker compose -f "$file" down -v 2>/dev/null || true
            else
                docker compose -f "$file" down 2>/dev/null || true
            fi
        fi
    done
    echo "Done."
    exit 0
fi

# Select compose file based on mode.
case "$MODE" in
    standalone)
        COMPOSE_FILE="docker-compose.yml"
        ;;
    watchonly)
        COMPOSE_FILE="docker-compose-watchonly.yml"
        ;;
    regtest)
        COMPOSE_FILE="docker-compose-regtest.yml"
        ;;
esac

echo "Stopping litd ($MODE mode)..."

if [ "$CLEAN" = true ]; then
    docker compose -f "$COMPOSE_FILE" down -v
    echo "Stopped and removed volumes."
else
    docker compose -f "$COMPOSE_FILE" down
    echo "Stopped (volumes preserved)."
fi
```

### scripts/import-credentials.sh

```shell
#!/usr/bin/env bash
# Import signer credentials bundle for watch-only lnd operation.
#
# Usage:
#   import-credentials.sh --bundle /path/to/credentials-bundle/
#   import-credentials.sh --bundle /path/to/credentials-bundle.tar.gz.b64
#   import-credentials.sh --bundle <base64-string>
#
# Imports to:
#   ~/.lnget/lnd/signer-credentials/accounts.json
#   ~/.lnget/lnd/signer-credentials/tls.cert
#   ~/.lnget/lnd/signer-credentials/admin.macaroon

set -e

LNGET_LND_DIR="${LNGET_LND_DIR:-$HOME/.lnget/lnd}"
BUNDLE=""

# Parse arguments.
while [[ $# -gt 0 ]]; do
    case $1 in
        --bundle)
            BUNDLE="$2"
            shift 2
            ;;
        -h|--help)
            echo "Usage: import-credentials.sh --bundle <path-or-base64>"
            echo ""
            echo "Import signer credentials bundle for watch-only lnd."
            echo ""
            echo "Options:"
            echo "  --bundle PATH  Path to credentials directory, .tar.gz.b64 file,"
            echo "                 or raw base64 string"
            echo ""
            echo "The bundle should contain: accounts.json, tls.cert, admin.macaroon"
            echo "These are produced by the lightning-security-module skill's"
            echo "export-credentials.sh script."
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

if [ -z "$BUNDLE" ]; then
    echo "Error: --bundle is required." >&2
    echo "Usage: import-credentials.sh --bundle <path-or-base64>" >&2
    exit 1
fi

CREDS_DIR="$LNGET_LND_DIR/signer-credentials"

echo "=== Importing Signer Credentials ==="
echo ""
echo "Output: $CREDS_DIR"
echo ""

# Create credentials directory.
mkdir -p "$CREDS_DIR"
chmod 700 "$CREDS_DIR"

# Determine bundle type and extract.
if [ -d "$BUNDLE" ]; then
    # Directory: copy files directly.
    echo "Importing from directory: $BUNDLE"
    cp "$BUNDLE/accounts.json" "$CREDS_DIR/" 2>/dev/null || true
    cp "$BUNDLE/tls.cert" "$CREDS_DIR/" 2>/dev/null || true
    cp "$BUNDLE/admin.macaroon" "$CREDS_DIR/" 2>/dev/null || true

elif [ -f "$BUNDLE" ]; then
    # File: assume base64-encoded tar.gz.
    echo "Importing from file: $BUNDLE"
    base64 -d < "$BUNDLE" | tar -xzf - -C "$CREDS_DIR"

else
    # Raw base64 string: decode and extract.
    echo "Importing from base64 string..."
    echo "$BUNDLE" | base64 -d | tar -xzf - -C "$CREDS_DIR"
fi

echo ""

# Verify all required files are present.
MISSING=false

if [ -f "$CREDS_DIR/accounts.json" ]; then
    echo "  accounts.json   — OK"
else
    echo "  accounts.json   — MISSING" >&2
    MISSING=true
fi

if [ -f "$CREDS_DIR/tls.cert" ]; then
    echo "  tls.cert        — OK"
else
    echo "  tls.cert        — MISSING" >&2
    MISSING=true
fi

if [ -f "$CREDS_DIR/admin.macaroon" ]; then
    echo "  admin.macaroon  — OK"
else
    echo "  admin.macaroon  — MISSING" >&2
    MISSING=true
fi

if [ "$MISSING" = true ]; then
    echo "" >&2
    echo "Error: Credentials bundle is incomplete." >&2
    echo "Expected: accounts.json, tls.cert, admin.macaroon" >&2
    exit 1
fi

# Set restrictive permissions on credential files.
chmod 600 "$CREDS_DIR/accounts.json"
chmod 600 "$CREDS_DIR/tls.cert"
chmod 600 "$CREDS_DIR/admin.macaroon"

echo ""

# If a litd container is running, copy credentials into it so the
# remotesigner config paths resolve inside the container.
if command -v docker &>/dev/null; then
    for candidate in litd litd-shared; do
        if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "$candidate"; then
            docker exec "$candidate" mkdir -p /root/.lnd/signer-credentials
            docker cp "$CREDS_DIR/tls.cert" "$candidate:/root/.lnd/signer-credentials/tls.cert"
            docker cp "$CREDS_DIR/admin.macaroon" "$candidate:/root/.lnd/signer-credentials/admin.macaroon"
            docker cp "$CREDS_DIR/accounts.json" "$candidate:/root/.lnd/signer-credentials/accounts.json"
            echo "  Credentials copied into container '$candidate'."
            break
        fi
    done
fi

echo ""
echo "=== Credentials Imported Successfully ==="
echo ""
echo "Location: $CREDS_DIR"
echo ""
echo "Next steps:"
echo "  1. Create watch-only wallet: skills/lnd/scripts/create-wallet.sh"
echo "  2. Start lnd: skills/lnd/scripts/start-lnd.sh --signer-host <signer-ip>:10012"
```

### scripts/install.sh

```shell
#!/usr/bin/env bash
# Install Lightning Terminal (litd) — bundles lnd, loop, pool, tapd, faraday.
#
# Default: pulls the pre-built Docker image (fast, no Go required).
# Fallback: --source builds lnd from source (requires Go 1.21+).
#
# Usage:
#   install.sh                              # Docker pull (default)
#   install.sh --version v0.17.0-alpha      # Specific version
#   install.sh --source                     # Build lnd from source
#   install.sh --source --version v0.20.0-beta

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSIONS_FILE="$SCRIPT_DIR/../../../versions.env"

# Source pinned versions.
if [ -f "$VERSIONS_FILE" ]; then
    source "$VERSIONS_FILE"
fi

VERSION=""
SOURCE=false
BUILD_TAGS="signrpc walletrpc chainrpc invoicesrpc routerrpc peersrpc kvdb_sqlite neutrinorpc"

# Parse arguments.
while [[ $# -gt 0 ]]; do
    case $1 in
        --version)
            VERSION="$2"
            shift 2
            ;;
        --source)
            SOURCE=true
            shift
            ;;
        --tags)
            BUILD_TAGS="$2"
            shift 2
            ;;
        -h|--help)
            echo "Usage: install.sh [options]"
            echo ""
            echo "Install Lightning Terminal (litd) for agent operation."
            echo ""
            echo "Default: pulls the pre-built Docker image."
            echo ""
            echo "Options:"
            echo "  --version VERSION  Image tag or git tag (default: from versions.env)"
            echo "  --source           Build lnd from source instead of pulling Docker image"
            echo "  --tags TAGS        Build tags for --source mode"
            echo ""
            echo "Docker mode (default):"
            echo "  Pulls lightninglabs/lightning-terminal:VERSION"
            echo "  Includes: litd, lncli, litcli, loop, pool, tapcli, frcli"
            echo ""
            echo "Source mode (--source):"
            echo "  Clones and builds lnd + lncli from source (requires Go 1.21+)"
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

if [ "$SOURCE" = true ]; then
    # --- Source build mode: clone and build lnd from source ---
    echo "=== Installing lnd from source ==="
    echo ""

    # Verify Go is installed.
    if ! command -v go &>/dev/null; then
        echo "Error: Go is not installed." >&2
        echo "Install Go from https://go.dev/dl/" >&2
        exit 1
    fi

    GO_VERSION=$(go version | grep -oE 'go[0-9]+\.[0-9]+' | head -1)
    echo "Go version: $GO_VERSION"
    echo "Build tags: $BUILD_TAGS"
    echo ""

    # Use LND_VERSION from versions.env if no --version given.
    SOURCE_VERSION="${VERSION:-${LND_VERSION:-}}"

    # Clone lnd into a temp directory and build from source.
    TMPDIR=$(mktemp -d)
    trap "rm -rf $TMPDIR" EXIT

    echo "Cloning lnd..."
    git clone --quiet https://github.com/lightningnetwork/lnd.git "$TMPDIR/lnd"

    cd "$TMPDIR/lnd"

    # Checkout specific version if requested, otherwise use latest tag.
    if [ -n "$SOURCE_VERSION" ]; then
        echo "Checking out $SOURCE_VERSION..."
        git checkout --quiet "$SOURCE_VERSION"
    else
        LATEST_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "")
        if [ -n "$LATEST_TAG" ]; then
            echo "Using latest tag: $LATEST_TAG"
            git checkout --quiet "$LATEST_TAG"
        else
            echo "Using HEAD (no tags found)."
        fi
    fi
    echo ""

    GOBIN=$(go env GOPATH)/bin

    # Build lnd.
    echo "Building lnd..."
    go build -tags "$BUILD_TAGS" -o "$GOBIN/lnd" ./cmd/lnd
    echo "Done."

    # Build lncli.
    echo "Building lncli..."
    go build -tags "$BUILD_TAGS" -o "$GOBIN/lncli" ./cmd/lncli
    echo "Done."
    echo ""

    # Verify installation.
    if command -v lnd &>/dev/null; then
        echo "lnd installed: $(which lnd)"
        lnd --version 2>/dev/null || true
    else
        echo "Warning: lnd not found on PATH." >&2
        echo "Ensure \$GOPATH/bin is in your PATH." >&2
        echo "  export PATH=\$PATH:\$(go env GOPATH)/bin" >&2
    fi

    if command -v lncli &>/dev/null; then
        echo "lncli installed: $(which lncli)"
    else
        echo "Warning: lncli not found on PATH." >&2
    fi

    echo ""
    echo "Source installation complete."
    echo ""
    echo "Next steps:"
    echo "  1. Create wallet: skills/lnd/scripts/create-wallet.sh"
    echo "  2. Start lnd:     skills/lnd/scripts/start-lnd.sh --native"

else
    # --- Docker mode (default): pull pre-built image ---
    echo "=== Installing Lightning Terminal (litd) via Docker ==="
    echo ""

    # Verify Docker is available.
    if ! command -v docker &>/dev/null; then
        echo "Error: Docker is not installed." >&2
        echo "Install Docker from https://docs.docker.com/get-docker/" >&2
        echo "" >&2
        echo "Or use --source to build from source (requires Go 1.21+)." >&2
        exit 1
    fi

    IMAGE="${LITD_IMAGE:-lightninglabs/lightning-terminal}"
    TAG="${VERSION:-${LITD_VERSION:-v0.16.0-alpha}}"

    echo "Image: $IMAGE:$TAG"
    echo ""

    # Pull the image.
    echo "Pulling image..."
    docker pull "$IMAGE:$TAG"
    echo ""

    # Verify the image works.
    echo "Verifying installation..."
    docker run --rm "$IMAGE:$TAG" litd --version 2>/dev/null || true
    echo ""

    # Show available CLIs inside the container.
    echo "Available CLIs in container:"
    echo "  lncli   — lnd command-line interface"
    echo "  litcli  — Lightning Terminal CLI"
    echo "  loop    — Lightning Loop CLI (submarine swaps)"
    echo "  pool    — Lightning Pool CLI (channel marketplace)"
    echo "  tapcli  — Taproot Assets CLI"
    echo "  frcli   — Faraday CLI (channel analytics)"
    echo ""

    echo "Installation complete."
    echo ""
    echo "Next steps:"
    echo "  1. Start litd:     skills/lnd/scripts/docker-start.sh"
    echo "  2. Create wallet:  skills/lnd/scripts/create-wallet.sh"
    echo "  3. Check status:   skills/lnd/scripts/lncli.sh getinfo"
fi
```

### scripts/lncli.sh

```shell
#!/usr/bin/env bash
# Wrapper for lncli (and other litd CLIs) with container auto-detection.
#
# Auto-detects a running litd container and routes commands through it.
# Falls back to local lncli if no container is found.
#
# Usage:
#   lncli.sh getinfo                                    # Auto-detect container
#   lncli.sh walletbalance
#   lncli.sh --container litd getinfo                   # Explicit container
#   lncli.sh --cli loop quote out 100000                # Use loop CLI
#   lncli.sh --cli tapcli assets list                   # Use tapcli
#   lncli.sh --cli litcli getinfo                       # Use litcli
#   lncli.sh --network testnet getinfo                  # Override network
#   lncli.sh --rpcserver remote:10009 \                 # Remote node
#            --tlscertpath ~/tls.cert \
#            --macaroonpath ~/admin.macaroon getinfo

set -e

LND_DIR="${LND_DIR:-}"
NETWORK="${NETWORK:-testnet}"
CONTAINER=""
CLI="lncli"
RPCSERVER=""
TLSCERTPATH=""
MACAROONPATH=""
LNCLI_ARGS=()

# Parse our arguments (pass everything else to the CLI).
while [[ $# -gt 0 ]]; do
    case $1 in
        --network)
            NETWORK="$2"
            shift 2
            ;;
        --lnddir)
            LND_DIR="$2"
            shift 2
            ;;
        --container)
            CONTAINER="$2"
            shift 2
            ;;
        --cli)
            CLI="$2"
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
            echo "Usage: lncli.sh [options] <command> [args]"
            echo ""
            echo "Wrapper for lncli with container auto-detection."
            echo ""
            echo "Options:"
            echo "  --network NETWORK      Bitcoin network (default: testnet)"
            echo "  --lnddir DIR           lnd data directory (default: ~/.lnd)"
            echo "  --container NAME       Run CLI inside a specific Docker container"
            echo "  --cli CLI              CLI to use (default: lncli)"
            echo "                         Available: lncli, litcli, loop, pool, tapcli, frcli"
            echo "  --rpcserver HOST:PORT  Connect to a remote lnd node"
            echo "  --tlscertpath PATH     TLS certificate for remote connection"
            echo "  --macaroonpath PATH    Macaroon for remote authentication"
            echo ""
            echo "Container auto-detection order:"
            echo "  litd > litd-shared > lnd > lnd-shared"
            echo ""
            echo "All other arguments are passed directly to the CLI."
            exit 0
            ;;
        *)
            LNCLI_ARGS+=("$1")
            shift
            ;;
    esac
done

if [ ${#LNCLI_ARGS[@]} -eq 0 ]; then
    echo "Error: No command specified." >&2
    echo "Usage: lncli.sh <command> [args]" >&2
    exit 1
fi

# Auto-detect container if not explicitly specified.
if [ -z "$CONTAINER" ] && [ -z "$RPCSERVER" ] && command -v docker &>/dev/null; then
    for candidate in litd litd-shared lnd lnd-shared; do
        if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "$candidate"; then
            CONTAINER="$candidate"
            break
        fi
    done
fi

# Apply default lnddir if not set.
if [ -z "$LND_DIR" ]; then
    if [ -n "$CONTAINER" ]; then
        LND_DIR="/root/.lnd"
    else
        LND_DIR="$HOME/.lnd"
    fi
fi

# Build connection flags (only for lncli, not other CLIs).
CONN_FLAGS=()
if [ "$CLI" = "lncli" ]; then
    CONN_FLAGS+=("--network=$NETWORK" "--lnddir=$LND_DIR")
    if [ -n "$RPCSERVER" ]; then
        CONN_FLAGS+=("--rpcserver=$RPCSERVER")
    fi
    if [ -n "$TLSCERTPATH" ]; then
        CONN_FLAGS+=("--tlscertpath=$TLSCERTPATH")
    fi
    if [ -n "$MACAROONPATH" ]; then
        CONN_FLAGS+=("--macaroonpath=$MACAROONPATH")
    fi
fi

# Execute the command.
if [ -n "$CONTAINER" ]; then
    # Container mode: run CLI inside the container.
    if ! docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "$CONTAINER"; then
        echo "Error: Container '$CONTAINER' is not running." >&2
        echo "Start it with: skills/lnd/scripts/docker-start.sh" >&2
        exit 1
    fi

    exec docker exec "$CONTAINER" "$CLI" "${CONN_FLAGS[@]}" "${LNCLI_ARGS[@]}"
else
    # Local mode: run CLI on the host.
    if ! command -v "$CLI" &>/dev/null; then
        echo "Error: $CLI not found locally and no litd container detected." >&2
        echo "" >&2
        echo "Either:" >&2
        echo "  1. Start a litd container: skills/lnd/scripts/docker-start.sh" >&2
        echo "  2. Install from source: skills/lnd/scripts/install.sh --source" >&2
        exit 1
    fi
    exec "$CLI" "${CONN_FLAGS[@]}" "${LNCLI_ARGS[@]}"
fi
```

### scripts/start-lnd.sh

```shell
#!/usr/bin/env bash
# Start litd (Lightning Terminal) — delegates to Docker by default.
#
# Usage:
#   start-lnd.sh                                         # Docker (default)
#   start-lnd.sh --watchonly                             # Watch-only + signer
#   start-lnd.sh --regtest                               # Regtest with bitcoind
#   start-lnd.sh --network mainnet                       # Override network
#   start-lnd.sh --profile taproot                       # Load profile
#   start-lnd.sh --native                                # Native lnd (no Docker)
#   start-lnd.sh --native --mode standalone              # Native standalone
#   start-lnd.sh --native --signer-host 10.0.0.5:10012  # Native watch-only
#
# By default, this script delegates to docker-start.sh. Use --native to
# run lnd as a local process (requires lnd built from source).

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NATIVE=false

# Check for --native flag before parsing other args.
PASS_ARGS=()
for arg in "$@"; do
    if [ "$arg" = "--native" ]; then
        NATIVE=true
    else
        PASS_ARGS+=("$arg")
    fi
done

# If not native mode, delegate to docker-start.sh.
if [ "$NATIVE" = false ]; then
    if command -v docker &>/dev/null; then
        exec "$SCRIPT_DIR/docker-start.sh" "${PASS_ARGS[@]}"
    else
        echo "Docker not available. Falling back to native mode." >&2
        echo "Install Docker or use --native explicitly." >&2
        echo ""
        NATIVE=true
    fi
fi

# --- Native mode: original lnd startup logic ---

LNGET_LND_DIR="${LNGET_LND_DIR:-$HOME/.lnget/lnd}"
LND_DIR="${LND_DIR:-$HOME/.lnd}"
NETWORK="testnet"
FOREGROUND=false
EXTRA_ARGS=""
CONF_FILE="$LNGET_LND_DIR/lnd.conf"
MODE="watchonly"
SIGNER_HOST="${LND_SIGNER_HOST:-}"

# Parse arguments.
set -- "${PASS_ARGS[@]}"
while [[ $# -gt 0 ]]; do
    case $1 in
        --mode)
            MODE="$2"
            shift 2
            ;;
        --signer-host)
            SIGNER_HOST="$2"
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
        --foreground)
            FOREGROUND=true
            shift
            ;;
        --extra-args)
            EXTRA_ARGS="$2"
            shift 2
            ;;
        -h|--help)
            echo "Usage: start-lnd.sh [options]"
            echo ""
            echo "Start lnd natively (without Docker)."
            echo ""
            echo "Options:"
            echo "  --native             Run lnd as a local process (required)"
            echo "  --mode MODE          Node mode: watchonly (default) or standalone"
            echo "  --signer-host HOST   Signer RPC address (e.g., 10.0.0.5:10012)"
            echo "  --network NETWORK    Bitcoin network (default: testnet)"
            echo "  --lnddir DIR         lnd data directory (default: ~/.lnd)"
            echo "  --foreground         Run in foreground (default: background)"
            echo "  --extra-args ARGS    Additional lnd arguments"
            echo ""
            echo "Modes:"
            echo "  watchonly    Connect to remote signer (no keys on this machine)"
            echo "  standalone   Full lnd with local keys (for testing)"
            echo ""
            echo "Environment:"
            echo "  LND_SIGNER_HOST     Default signer host (overridden by --signer-host)"
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Validate mode.
if [ "$MODE" != "watchonly" ] && [ "$MODE" != "standalone" ]; then
    echo "Error: Invalid mode '$MODE'. Use 'watchonly' or 'standalone'." >&2
    exit 1
fi

# Verify lnd is installed.
if ! command -v lnd &>/dev/null; then
    echo "Error: lnd not found. Run install.sh --source first." >&2
    exit 1
fi

# Check if lnd is already running.
if pgrep -x lnd &>/dev/null; then
    echo "lnd is already running (PID: $(pgrep -x lnd))."
    echo "Use stop-lnd.sh to stop it first."
    exit 1
fi

# Watch-only mode requires signer host.
if [ "$MODE" = "watchonly" ]; then
    if [ -z "$SIGNER_HOST" ]; then
        echo "Error: --signer-host is required in watchonly mode." >&2
        echo "Example: start-lnd.sh --native --signer-host 10.0.0.5:10012" >&2
        echo "Or set LND_SIGNER_HOST environment variable." >&2
        exit 1
    fi

    CREDS_DIR="$LNGET_LND_DIR/signer-credentials"
    if [ ! -f "$CREDS_DIR/tls.cert" ] || [ ! -f "$CREDS_DIR/admin.macaroon" ]; then
        echo "Error: Signer credentials not found at $CREDS_DIR" >&2
        echo "Run import-credentials.sh first." >&2
        exit 1
    fi
fi

# Create config directory if needed.
mkdir -p "$LNGET_LND_DIR"

# Copy config template if no config exists.
if [ ! -f "$CONF_FILE" ]; then
    TEMPLATE="$SCRIPT_DIR/../templates/lnd.conf.template"
    if [ -f "$TEMPLATE" ]; then
        echo "Creating config from template..."
        # Replace network placeholder in template.
        sed "s/bitcoin\.mainnet=true/bitcoin.$NETWORK=true/g" "$TEMPLATE" > "$CONF_FILE"

        # Replace password file path.
        sed -i.bak "s|wallet-unlock-password-file=.*|wallet-unlock-password-file=$LNGET_LND_DIR/wallet-password.txt|g" "$CONF_FILE"
        rm -f "$CONF_FILE.bak"
    else
        echo "Warning: No config template found. lnd will use defaults." >&2
    fi
fi

# Configure remote signer in config if watchonly mode.
if [ "$MODE" = "watchonly" ] && [ -f "$CONF_FILE" ]; then
    CREDS_DIR="$LNGET_LND_DIR/signer-credentials"

    # Remove any existing remotesigner lines.
    sed -i.bak '/^\# \[remotesigner\]/,/^\# remotesigner\./d' "$CONF_FILE"
    rm -f "$CONF_FILE.bak"

    # Append active remotesigner configuration.
    cat >> "$CONF_FILE" <<EOF

[remotesigner]
remotesigner.enable=true
remotesigner.rpchost=$SIGNER_HOST
remotesigner.tlscertpath=$CREDS_DIR/tls.cert
remotesigner.macaroonpath=$CREDS_DIR/admin.macaroon
EOF

    echo "Remote signer configured: $SIGNER_HOST"
fi

echo "=== Starting lnd (native) ==="
echo "Mode:     $MODE"
echo "Network:  $NETWORK"
echo "Data dir: $LND_DIR"
echo "Config:   $CONF_FILE"
if [ "$MODE" = "watchonly" ]; then
    echo "Signer:   $SIGNER_HOST"
fi
echo ""

if [ "$MODE" = "standalone" ]; then
    echo "WARNING: Running in standalone mode. Private keys are on this machine."
    echo "For production use, set up a remote signer with the lightning-security-module skill."
    echo ""
fi

LOG_FILE="$LNGET_LND_DIR/lnd-start.log"

if [ "$FOREGROUND" = true ]; then
    exec lnd \
        --lnddir="$LND_DIR" \
        --configfile="$CONF_FILE" \
        $EXTRA_ARGS
else
    nohup lnd \
        --lnddir="$LND_DIR" \
        --configfile="$CONF_FILE" \
        $EXTRA_ARGS \
        > "$LOG_FILE" 2>&1 &
    LND_PID=$!
    echo "lnd started in background (PID: $LND_PID)"
    echo "Log file: $LOG_FILE"
    echo ""

    # Wait briefly and verify it's running.
    sleep 2
    if kill -0 "$LND_PID" 2>/dev/null; then
        echo "lnd is running."
    else
        echo "Error: lnd exited immediately. Check $LOG_FILE" >&2
        tail -20 "$LOG_FILE" 2>/dev/null
        exit 1
    fi

    echo ""
    echo "Next steps:"
    echo "  # Check status"
    echo "  skills/lnd/scripts/lncli.sh getinfo"
    echo ""
    if [ "$MODE" = "standalone" ]; then
        echo "  # If wallet not yet created"
        echo "  skills/lnd/scripts/create-wallet.sh --mode standalone"
    fi
fi
```

### scripts/stop-lnd.sh

```shell
#!/usr/bin/env bash
# Stop litd / lnd — delegates to Docker by default.
#
# Usage:
#   stop-lnd.sh                    # Docker stop (auto-detect)
#   stop-lnd.sh --clean            # Docker stop + remove volumes
#   stop-lnd.sh --watchonly        # Docker stop watch-only mode
#   stop-lnd.sh --native           # Stop native lnd process
#   stop-lnd.sh --native --force   # SIGTERM native process
#   stop-lnd.sh --container sam    # Stop specific container
#   stop-lnd.sh --rpcserver remote:10009 --tlscertpath ~/tls.cert --macaroonpath ~/admin.macaroon
#
# By default, this script delegates to docker-stop.sh. Use --native for
# stopping a local lnd process.

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NATIVE=false

# Check for --native flag before parsing other args.
PASS_ARGS=()
for arg in "$@"; do
    if [ "$arg" = "--native" ]; then
        NATIVE=true
    else
        PASS_ARGS+=("$arg")
    fi
done

# If not native mode, delegate to docker-stop.sh.
if [ "$NATIVE" = false ]; then
    # Check if we have Docker-specific args or a running container.
    HAS_CONTAINER_ARG=false
    for arg in "${PASS_ARGS[@]}"; do
        if [ "$arg" = "--container" ]; then
            HAS_CONTAINER_ARG=true
            break
        fi
    done

    # If --container is specified, use the old container-specific stop logic.
    if [ "$HAS_CONTAINER_ARG" = true ]; then
        NATIVE=true
    elif command -v docker &>/dev/null; then
        # Check if any litd containers are running.
        if docker ps --format '{{.Names}}' 2>/dev/null | grep -qE '^litd'; then
            exec "$SCRIPT_DIR/docker-stop.sh" "${PASS_ARGS[@]}"
        fi
        # No litd containers found, fall through to native.
        NATIVE=true
    else
        NATIVE=true
    fi
fi

# --- Native / container-specific stop logic ---

LND_DIR="${LND_DIR:-}"
NETWORK="${NETWORK:-testnet}"
FORCE=false
CONTAINER=""
RPCSERVER=""
TLSCERTPATH=""
MACAROONPATH=""

# Parse arguments.
set -- "${PASS_ARGS[@]}"
while [[ $# -gt 0 ]]; do
    case $1 in
        --force)
            FORCE=true
            shift
            ;;
        --network)
            NETWORK="$2"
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
        --clean|-v|--watchonly|--regtest|--all)
            # These are docker-stop.sh flags; pass through.
            echo "Forwarding to docker-stop.sh (flag: $1)..."
            exec "$SCRIPT_DIR/docker-stop.sh" "${PASS_ARGS[@]}"
            ;;
        -h|--help)
            echo "Usage: stop-lnd.sh [options]"
            echo ""
            echo "Stop litd / lnd."
            echo ""
            echo "Docker options (default):"
            echo "  --clean, -v       Remove volumes (clean state)"
            echo "  --watchonly        Stop watch-only + signer containers"
            echo "  --regtest          Stop regtest containers"
            echo "  --all              Stop all litd containers"
            echo ""
            echo "Native options (--native):"
            echo "  --native               Stop native lnd process"
            echo "  --force                Send SIGTERM immediately"
            echo "  --container NAME       Stop lnd in a specific container"
            echo "  --rpcserver HOST:PORT  Remote lnd node"
            echo "  --tlscertpath PATH     TLS certificate for remote"
            echo "  --macaroonpath PATH    Macaroon for remote"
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

if [ -n "$CONTAINER" ]; then
    # Docker container mode.
    if ! docker ps --format '{{.Names}}' | grep -qx "$CONTAINER"; then
        echo "Container '$CONTAINER' is not running."
        exit 0
    fi

    echo "Stopping lnd in container '$CONTAINER'..."

    if [ "$FORCE" = true ]; then
        docker stop "$CONTAINER"
        echo "Container stopped."
    else
        if docker exec "$CONTAINER" lncli --network="$NETWORK" --lnddir="$LND_DIR" stop 2>/dev/null; then
            echo "Graceful shutdown initiated."
        else
            echo "lncli stop failed, stopping container..."
            docker stop "$CONTAINER"
            echo "Container stopped."
        fi
    fi
    exit 0
fi

# Build connection flags for lncli.
CONN_FLAGS=(--network="$NETWORK" --lnddir="$LND_DIR")
if [ -n "$RPCSERVER" ]; then
    CONN_FLAGS+=("--rpcserver=$RPCSERVER")
fi
if [ -n "$TLSCERTPATH" ]; then
    CONN_FLAGS+=("--tlscertpath=$TLSCERTPATH")
fi
if [ -n "$MACAROONPATH" ]; then
    CONN_FLAGS+=("--macaroonpath=$MACAROONPATH")
fi

# Remote mode — stop via lncli only (no PID access).
if [ -n "$RPCSERVER" ]; then
    echo "Stopping remote lnd at $RPCSERVER..."
    if lncli "${CONN_FLAGS[@]}" stop; then
        echo "Graceful shutdown initiated."
    else
        echo "Error: lncli stop failed for remote node." >&2
        exit 1
    fi
    exit 0
fi

# Local mode — check if lnd is running.
LND_PID=$(pgrep -x lnd 2>/dev/null || true)
if [ -z "$LND_PID" ]; then
    echo "lnd is not running."
    exit 0
fi

echo "Stopping lnd (PID: $LND_PID)..."

if [ "$FORCE" = true ]; then
    kill "$LND_PID"
    echo "Sent SIGTERM."
else
    # Try graceful shutdown via lncli.
    if lncli "${CONN_FLAGS[@]}" stop 2>/dev/null; then
        echo "Graceful shutdown initiated."
    else
        echo "lncli stop failed, sending SIGTERM..."
        kill "$LND_PID"
    fi
fi

# Wait for process to exit.
echo "Waiting for lnd to exit..."
for i in {1..15}; do
    if ! kill -0 "$LND_PID" 2>/dev/null; then
        echo "lnd stopped."
        exit 0
    fi
    sleep 1
done

echo "Warning: lnd did not exit within 15 seconds." >&2
echo "Use --force or kill -9 $LND_PID" >&2
exit 1
```

### scripts/unlock-wallet.sh

```shell
#!/usr/bin/env bash
# Unlock lnd / litd wallet using stored passphrase via REST API.
#
# Container mode (default — auto-detects litd container):
#   unlock-wallet.sh                              # Auto-detect litd container
#   unlock-wallet.sh --container litd             # Explicit container
#   unlock-wallet.sh --container litd-signer      # Signer container
#
# Native mode:
#   unlock-wallet.sh --native                     # Local lnd
#   unlock-wallet.sh --native --rest-port 8080    # Custom REST port
#
# Remote mode:
#   unlock-wallet.sh --rest-host remote.host --rest-port 8080

set -e

LNGET_LND_DIR="${LNGET_LND_DIR:-$HOME/.lnget/lnd}"
PASSWORD_FILE="$LNGET_LND_DIR/wallet-password.txt"
REST_PORT=8080
REST_HOST="localhost"
CONTAINER=""
NATIVE=false

# Parse arguments.
while [[ $# -gt 0 ]]; do
    case $1 in
        --password-file)
            PASSWORD_FILE="$2"
            shift 2
            ;;
        --rest-port)
            REST_PORT="$2"
            shift 2
            ;;
        --rest-host)
            REST_HOST="$2"
            shift 2
            ;;
        --container)
            CONTAINER="$2"
            shift 2
            ;;
        --native)
            NATIVE=true
            shift
            ;;
        -h|--help)
            echo "Usage: unlock-wallet.sh [options]"
            echo ""
            echo "Unlock lnd / litd wallet using stored passphrase."
            echo ""
            echo "Connection options:"
            echo "  --container NAME    Unlock wallet in a Docker container"
            echo "  --native            Unlock wallet on local lnd process"
            echo "  --rest-host HOST    REST API host (default: localhost)"
            echo "  --rest-port PORT    REST API port (default: 8080)"
            echo ""
            echo "Wallet options:"
            echo "  --password-file FILE  Path to password file"
            echo "                        (default: ~/.lnget/lnd/wallet-password.txt)"
            echo ""
            echo "Container auto-detection order: litd > litd-shared > lnd > lnd-shared"
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Auto-detect container if not native and no container specified.
if [ "$NATIVE" = false ] && [ -z "$CONTAINER" ] && [ "$REST_HOST" = "localhost" ]; then
    if command -v docker &>/dev/null; then
        for candidate in litd litd-shared lnd lnd-shared; do
            if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "$candidate"; then
                CONTAINER="$candidate"
                break
            fi
        done
    fi

    # If no container found, fall back to native.
    if [ -z "$CONTAINER" ]; then
        NATIVE=true
    fi
fi

# Container mode: verify container is running.
if [ -n "$CONTAINER" ]; then
    if ! docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "$CONTAINER"; then
        echo "Error: Container '$CONTAINER' is not running." >&2
        echo "Start it with: skills/lnd/scripts/docker-start.sh" >&2
        exit 1
    fi
fi

# Verify password file exists on the host.
if [ ! -f "$PASSWORD_FILE" ]; then
    echo "Error: Password file not found: $PASSWORD_FILE" >&2
    echo "Run create-wallet.sh first to create the wallet." >&2
    exit 1
fi

PASSWORD=$(cat "$PASSWORD_FILE")

if [ -n "$CONTAINER" ]; then
    echo "Unlocking wallet in container '$CONTAINER' via REST API..."
else
    echo "Unlocking wallet via REST API (port $REST_PORT)..."
fi

# Source shared REST helpers.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../../lib/rest.sh"

# Build the unlock payload.
PAYLOAD=$(jq -n --arg pass "$(echo -n "$PASSWORD" | base64)" \
    '{wallet_password: $pass}')

RESPONSE=$(rest_call POST "/v1/unlockwallet" "$PAYLOAD")

# Check for errors.
ERROR=$(echo "$RESPONSE" | jq -r '.message // empty' 2>/dev/null)
if [ -n "$ERROR" ]; then
    if echo "$ERROR" | grep -q "already unlocked"; then
        echo "Wallet is already unlocked."
        exit 0
    fi
    echo "Error unlocking wallet: $ERROR" >&2
    exit 1
fi

echo "Wallet unlocked successfully."
```

### templates/docker-compose-regtest.yml

```yaml
# litd + Bitcoin Core Regtest Stack — local development and testing.
#
# Two containers:
#   litd      — Lightning Terminal with bitcoind backend
#   bitcoind  — Bitcoin Core in regtest mode with ZMQ notifications
#
# All litd runtime configuration lives in the mounted config file
# (litd-regtest.conf.template by default). Use docker-start.sh --regtest
# to generate a config with custom profile or debug level.
#
# Usage:
#   skills/lnd/scripts/docker-start.sh --regtest     # Recommended
#   docker compose -f docker-compose-regtest.yml up -d
#   docker compose -f docker-compose-regtest.yml down
#   docker compose -f docker-compose-regtest.yml down -v  # Remove volumes
#
# After starting, create a wallet:
#   skills/lnd/scripts/create-wallet.sh --container litd
#
# Mine blocks:
#   docker exec litd-bitcoind bitcoin-cli -regtest \
#     -rpcuser=devuser -rpcpassword=devpass \
#     generatetoaddress 101 $(docker exec litd lncli --network=regtest newaddress p2tr | jq -r '.address')
#
# Ports:
#   8443  — litd HTTPS
#   10009 — lnd gRPC
#   9735  — Lightning P2P
#   8080  — lnd REST API
#   18443 — Bitcoin Core RPC
#   28332 — ZMQ block notifications
#   28333 — ZMQ tx notifications

services:
  bitcoind:
    image: ${BITCOIN_CORE_IMAGE:-lightninglabs/bitcoin-core}:${BITCOIN_CORE_VERSION:-30}
    container_name: litd-bitcoind
    restart: unless-stopped
    command:
      - -regtest
      - -server=1
      - -rpcuser=devuser
      - -rpcpassword=devpass
      - -rpcallowip=0.0.0.0/0
      - -rpcbind=0.0.0.0
      - -txindex=1
      - -fallbackfee=0.00001
      - -addresstype=bech32m
      - -changetype=bech32m
      - -zmqpubrawblock=tcp://0.0.0.0:28332
      - -zmqpubrawtx=tcp://0.0.0.0:28333
      - -zmqpubhashblock=tcp://0.0.0.0:28332
      - -zmqpubhashtx=tcp://0.0.0.0:28333
    ports:
      - "18443:18443"
      - "28332:28332"
      - "28333:28333"
    volumes:
      - litd-bitcoind-data:/root/.bitcoin
    networks:
      - litd-regtest
    healthcheck:
      test: ["CMD", "bitcoin-cli", "-regtest", "-rpcuser=devuser",
             "-rpcpassword=devpass", "getblockchaininfo"]
      interval: 10s
      timeout: 5s
      retries: 5

  litd:
    image: ${LITD_IMAGE:-lightninglabs/lightning-terminal}:${LITD_VERSION:-v0.16.0-alpha}
    container_name: litd
    restart: unless-stopped
    depends_on:
      bitcoind:
        condition: service_healthy
    entrypoint: ["/bin/sh", "-c", "touch /root/.lnd/wallet-password.txt && cp /tmp/lit.conf /root/.lit/lit.conf && exec litd"]
    ports:
      - "${LITD_HTTPS_PORT:-8443}:8443"
      - "${LND_GRPC_PORT:-10009}:10009"
      - "${LND_P2P_PORT:-9735}:9735"
      - "${LND_REST_PORT:-8080}:8080"
    volumes:
      - litd-data:/root/.lnd
      - litd-lit-data:/root/.lit
      - ${LITD_CONF_PATH:-./litd-regtest.conf.template}:/tmp/lit.conf:ro
    networks:
      - litd-regtest

  # Second litd node (bob) for two-node regtest setups such as L402
  # payment testing where a channel is needed between payer and payee.
  litd-bob:
    image: ${LITD_IMAGE:-lightninglabs/lightning-terminal}:${LITD_VERSION:-v0.16.0-alpha}
    container_name: litd-bob
    restart: unless-stopped
    profiles:
      - two-node
    depends_on:
      bitcoind:
        condition: service_healthy
    entrypoint: ["/bin/sh", "-c", "touch /root/.lnd/wallet-password.txt && cp /tmp/lit.conf /root/.lit/lit.conf && exec litd"]
    ports:
      - "${BOB_LITD_HTTPS_PORT:-8444}:8443"
      - "${BOB_LND_GRPC_PORT:-10010}:10009"
      - "${BOB_LND_P2P_PORT:-9736}:9735"
      - "${BOB_LND_REST_PORT:-8081}:8080"
    volumes:
      - litd-bob-data:/root/.lnd
      - litd-bob-lit-data:/root/.lit
      - ${BOB_LITD_CONF_PATH:-./litd-regtest.conf.template}:/tmp/lit.conf:ro
    networks:
      - litd-regtest

volumes:
  litd-bitcoind-data:
  litd-data:
  litd-lit-data:
  litd-bob-data:
  litd-bob-lit-data:

networks:
  litd-regtest:
    driver: bridge
```

### templates/docker-compose-watchonly.yml

```yaml
# Watch-Only litd + Remote Signer — production security architecture.
#
# Two containers on a shared Docker network:
#   litd   — watch-only Lightning Terminal (no private keys)
#   signer — lnd in signing-only mode (holds seed, signs transactions)
#
# The litd node handles networking, channels, and payments. All signing
# requests are forwarded to the signer container via gRPC.
#
# All runtime configuration lives in mounted config files. Use
# docker-start.sh --watchonly to generate configs from templates.
#
# Setup flow:
#   1. skills/lnd/scripts/docker-start.sh --watchonly
#   2. Create signer wallet:
#      skills/lightning-security-module/scripts/setup-signer.sh --container litd-signer
#   3. Export and import credentials:
#      skills/lightning-security-module/scripts/export-credentials.sh --container litd-signer
#   4. Create watch-only wallet on litd:
#      skills/lnd/scripts/create-wallet.sh --container litd --mode watchonly
#
# Ports:
#   8443  — litd HTTPS (UI + gRPC + REST)
#   10009 — lnd gRPC
#   9735  — Lightning P2P
#   8080  — lnd REST API
#   10012 — Signer gRPC (internal, for litd->signer communication)
#   10013 — Signer REST API (for wallet creation)

services:
  signer:
    image: ${LND_IMAGE:-lightninglabs/lnd}:${LND_VERSION:-v0.20.0-beta}
    container_name: litd-signer
    restart: unless-stopped
    entrypoint: ["/bin/sh", "-c", "touch /root/.lnd/wallet-password.txt && cp /tmp/lnd.conf /root/.lnd/lnd.conf && exec lnd"]
    ports:
      - "${SIGNER_RPC_PORT:-10012}:10012"
      - "${SIGNER_REST_PORT:-10013}:10013"
    volumes:
      - signer-data:/root/.lnd
      - ${SIGNER_CONF_PATH:-../../lightning-security-module/templates/signer-lnd.conf.template}:/tmp/lnd.conf:ro
    networks:
      - litd-watchonly

  litd:
    image: ${LITD_IMAGE:-lightninglabs/lightning-terminal}:${LITD_VERSION:-v0.16.0-alpha}
    container_name: litd
    restart: unless-stopped
    depends_on:
      - signer
    entrypoint: ["/bin/sh", "-c", "touch /root/.lnd/wallet-password.txt && cp /tmp/lit.conf /root/.lit/lit.conf && exec litd"]
    ports:
      - "${LITD_HTTPS_PORT:-8443}:8443"
      - "${LND_GRPC_PORT:-10009}:10009"
      - "${LND_P2P_PORT:-9735}:9735"
      - "${LND_REST_PORT:-8080}:8080"
    volumes:
      - litd-data:/root/.lnd
      - litd-lit-data:/root/.lit
      - ${LITD_CONF_PATH:-./litd-watchonly.conf.template}:/tmp/lit.conf:ro
    networks:
      - litd-watchonly

volumes:
  signer-data:
  litd-data:
  litd-lit-data:

networks:
  litd-watchonly:
    driver: bridge
```

### templates/docker-compose.yml

```yaml
# Standalone litd (Lightning Terminal) — neutrino light client.
#
# Single container running litd with all sub-daemons integrated:
# lnd, loop, pool, tapd, faraday. No full Bitcoin node required.
#
# All runtime configuration lives in the mounted config file
# (litd.conf.template by default). Use docker-start.sh to generate
# a config with custom network, profile, or debug level.
#
# Usage:
#   skills/lnd/scripts/docker-start.sh              # Recommended
#   docker compose up -d                             # Uses template defaults
#   docker compose down                              # Stop (preserve data)
#   docker compose down -v                           # Stop and remove volumes
#
# After starting, create a wallet:
#   skills/lnd/scripts/create-wallet.sh --container litd
#
# Ports:
#   8443  — litd HTTPS (UI + gRPC + REST unified endpoint)
#   10009 — lnd gRPC (lncli access)
#   9735  — Lightning P2P
#   8080  — lnd REST API (wallet creation/unlock)

services:
  litd:
    image: ${LITD_IMAGE:-lightninglabs/lightning-terminal}:${LITD_VERSION:-v0.16.0-alpha}
    container_name: litd
    restart: unless-stopped
    entrypoint: ["/bin/sh", "-c", "touch /root/.lnd/wallet-password.txt && cp /tmp/lit.conf /root/.lit/lit.conf && exec litd"]
    ports:
      - "${LITD_HTTPS_PORT:-8443}:8443"
      - "${LND_GRPC_PORT:-10009}:10009"
      - "${LND_P2P_PORT:-9735}:9735"
      - "${LND_REST_PORT:-8080}:8080"
    volumes:
      - litd-data:/root/.lnd
      - litd-lit-data:/root/.lit
      - ${LITD_CONF_PATH:-./litd.conf.template}:/tmp/lit.conf:ro
    networks:
      - litd-net

volumes:
  litd-data:
  litd-lit-data:

networks:
  litd-net:
    driver: bridge
```

