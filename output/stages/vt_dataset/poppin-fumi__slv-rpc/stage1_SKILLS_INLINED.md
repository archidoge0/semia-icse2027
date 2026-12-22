# SLV RPC Skill

Ansible playbooks and Jinja2 templates for deploying and managing Solana RPC nodes (mainnet, testnet, devnet).

## Supported RPC Types

| Type | Description |
|---|---|
| `RPC` | Standard RPC node |
| `Index RPC` | Full-index RPC node (with Old Faithful/yellowstone-faithful) |
| `Geyser gRPC` | RPC with Geyser gRPC streaming |
| `Index RPC + gRPC` | Full-index + gRPC streaming |

## Directory Structure

```
ansible/
  mainnet-rpc/   — Mainnet RPC playbooks
  testnet-rpc/   — Testnet RPC playbooks
  devnet-rpc/    — Devnet RPC playbooks
  cmn/           — Shared common playbooks
jinja/
  mainnet-rpc/   — Mainnet Jinja2 templates
  testnet-rpc/   — Testnet Jinja2 templates
  devnet-rpc/    — Devnet Jinja2 templates
  cmn/           — Shared templates
```

## CLI Command ↔ Playbook Mapping

The `slv r` CLI commands map directly to these playbooks. `{net}` = `mainnet-rpc`, `testnet-rpc`, or `devnet-rpc`.

| CLI Command | Playbook | Description |
|---|---|---|
| `slv r deploy` | `{net}/init.yml` | Full RPC node initialization and deployment |
| `slv r start` | `{net}/start_node.yml` | Start RPC node |
| `slv r stop` | `{net}/stop_node.yml` | Stop RPC node |
| `slv r restart` | `{net}/restart_node.yml` | Restart RPC node |
| `slv r build:solana` | `{net}/install_solana.yml` | Build Solana from source |
| `slv r install:solana` | `cmn/install_solana.yml` | Install Solana binary (deprecated, prefer build) |
| `slv r setup:firedancer` | `{net}/setup_firedancer.yml` | Setup Firedancer |
| `slv r update:firedancer` | `cmn/update_firedancer.yml` | Update Firedancer binary |
| `slv r update:script` | `{net}/update_startup_config.yml` | Update start-validator.sh from template |
| `slv r update:geyser` | `{net}/update_geyser.yml` | Update Geyser plugin |
| `slv r get:snapshot` | `{net}/wget_snapshot.yml` | Download snapshot via aria2c |
| `slv r cleanup` | `cmn/rm_ledger.yml` | Remove ledger/snapshot files |
| `slv r list` | *(no playbook)* | List RPC nodes (CLI only) |
| `slv r update:allowed-ips` | *(no playbook)* | Update allowed IPs (CLI only) |
| `slv r init` | *(no playbook)* | Interactive wizard (CLI only) |

## All Playbooks

### Mainnet RPC (`mainnet-rpc/`)

| Playbook | Description |
|---|---|
| `init.yml` | Full RPC node initialization |
| `init_richat_geyser.yml` | Initialize Richat Geyser configuration |
| `restart_node.yml` | Restart RPC node |
| `start_node.yml` | Start RPC node |
| `stop_node.yml` | Stop RPC node |
| `install_solana.yml` | Build Solana from source |
| `install_agave.yml` | Build Agave from source |
| `install_jito.yml` | Build Jito from source |
| `install_rust.yml` | Install Rust toolchain |
| `install_package.yml` | Install system packages |
| `install_richat.yml` | Install Richat gRPC plugin |
| `install_of1.yml` | Install Old Faithful (yellowstone-faithful) |
| `install_of1_service.yml` | Setup Old Faithful systemd service |
| `geyser_build.yml` | Build Yellowstone gRPC from source |
| `geyser_richat_build.yml` | Build Richat gRPC plugin from source |
| `update_geyser.yml` | Update Geyser plugin |
| `update_startup_config.yml` | Update start-validator.sh from template |
| `update_ubuntu.yml` | Update Ubuntu packages |
| `setup_firedancer.yml` | Setup Firedancer for RPC |
| `setup-solv-service.yml` | Setup systemd service |
| `start-solv-service.yml` | Start systemd service |
| `setup_ufw.yml` | Configure UFW firewall |
| `setup_logrotate.yml` | Setup log rotation |
| `setup_norestart.yml` | Disable auto-restart |
| `configure_hugetlbfs.yml` | Configure hugepages for Firedancer |
| `fail2ban_solana_rate_limit.yml` | Setup fail2ban rate limiting |
| `fail2ban_sshd.yml` | Setup fail2ban for SSH |
| `allow_ufw.yml` | Add UFW allow rules |
| `add_solv.yml` | Add solv user |
| `copy_keys.yml` | Copy node keys |
| `create-start-validator-sh.yml` | Generate start script from template |
| `create-symlink.yml` | Create version symlinks |
| `mount_disks.yml` | Mount and format disks |
| `optimize_system.yml` | Optimize system settings |
| `run_restarter.yml` | Run restarter script |
| `run_snapshot_finder.yml` | Find and download best snapshot |

### Testnet RPC (`testnet-rpc/`)

| Playbook | Description |
|---|---|
| `init.yml` | Full testnet RPC initialization |
| `restart_node.yml` | Restart node |
| `start_node.yml` / `stop_node.yml` | Start/stop node |
| `install_solana.yml` | Build Solana from source |
| `install_agave.yml` / `install_jito.yml` | Build client from source |
| `install_richat.yml` | Install Richat plugin |
| `geyser_build.yml` | Build Yellowstone gRPC |
| `geyser_richat_build.yml` | Build Richat plugin from source |
| `update_geyser.yml` | Update Geyser plugin |
| `update_firedancer.yml` | Update Firedancer |
| `update_startup_config.yml` | Update start script |
| `setup_firedancer.yml` | Setup Firedancer |
| `setup_solv_service.yml` | Setup systemd service |
| `create-start-validator-sh.yml` | Generate start script |
| `wget_snapshot.yml` | Download snapshot |

### Devnet RPC (`devnet-rpc/`)

| Playbook | Description |
|---|---|
| `init.yml` | Full devnet RPC initialization |
| `restart_node.yml` | Restart node |
| `start_node.yml` / `stop_node.yml` | Start/stop node |
| `install_solana.yml` | Build Solana from source |
| `install_agave.yml` / `install_jito.yml` | Build client from source |
| `install_richat.yml` | Install Richat plugin |
| `geyser_build.yml` | Build Yellowstone gRPC |
| `geyser_richat_build.yml` | Build Richat plugin from source |
| `update_geyser.yml` | Update Geyser plugin |
| `update_startup_config.yml` | Update start script |
| `setup_firedancer.yml` | Setup Firedancer |
| `setup_solv_service.yml` | Setup systemd service |
| `create-start-validator-sh.yml` | Generate start script |

### Shared Common (`cmn/`)

| Playbook | Description |
|---|---|
| `build_solana.yml` | Build Solana from source (dispatches to build_agave/build_jito) |
| `build_agave.yml` | Build Agave from GitHub source |
| `build_jito.yml` | Build Jito from GitHub source |
| `install_solana.yml` | Install Solana binary (deprecated) |
| `install_package.yml` | Install system packages |
| `install_rust.yml` | Install Rust toolchain |
| `mount_disks.yml` / `mount-disks.yml` | Mount and format disks |
| `optimize_system.yml` | Optimize system settings |
| `disable_swap.yml` | Disable swap |
| `setup_logrotate.yml` | Configure log rotation |
| `setup_node_exporter.yml` | Setup Prometheus node exporter |
| `setup_norestart.yml` | Disable auto-restart |
| `setup_unstaked_identity.yml` | Setup unstaked identity keypair |
| `restart_solv.yml` | Restart solv service |
| `start_solv.yml` / `stop_solv.yml` | Start/stop solv service |
| `start_firedancer.yml` / `stop_firedancer.yml` | Start/stop Firedancer |
| `copy_restart_sh.yml` | Copy restarter script |
| `copy_rpc_keys.yml` | Copy RPC keys |
| `update_ubuntu.yml` | Update Ubuntu packages |
| `wget_snapshot.yml` | Download snapshot |
| `add_solv.yml` | Add solv user |
| `fix_permissions.yml` | Fix file permissions |

## Key Variables (extra_vars)

| Variable | Description | Default |
|---|---|---|
| `rpc_type` | RPC node type (`RPC`, `Index RPC`, `Geyser gRPC`, `Index RPC + gRPC`) | `RPC` |
| `validator_type` | Client type (`agave`, `jito`, `firedancer-agave`, `firedancer-jito`) | — |
| `solana_version` | Solana/Agave version | — |
| `jito_version` | Jito version | — |
| `firedancer_version` | Firedancer version | — |
| `yellowstone_grpc_version` | Yellowstone gRPC version | — |
| `richat_version` | Richat plugin version (e.g. `richat-v8.1.0`) | — |
| `snapshot_url` | Snapshot download URL | — |
| `tpu_peer_address` | TPU peer address (for Index RPC transaction forwarding) | — |
| `limit_ledger_size` | Ledger size limit | `200000000` (Index), `100000000` (others) |
| `dynamic_port_range` | Port range | `8000-8025` |
| `port_rpc` | RPC port | `8899` |
| `port_grpc` | gRPC port | `10000` |

## Geyser Plugin Sources

Both plugins are built from source (no binary downloads):
- **Yellowstone gRPC**: https://github.com/rpcpool/yellowstone-grpc
- **Richat**: https://github.com/lamports-dev/richat

## Usage

```bash
ansible-playbook -i inventory mainnet-rpc/init.yml \
  -e '{"rpc_type":"Index RPC","solana_version":"3.1.8","snapshot_url":"https://..."}'
```

No `versions.yml` required — all variables can be passed via `extra_vars`.

## Interactive Deployment Flow

See `AGENT.md` for the full step-by-step flow and `examples/inventory.yml` for output format.

### Required Variables

| Variable | Prompt | Validation |
|---|---|---|
| `server_ip` | "Target server IP?" | Valid IPv4 |
| `network` | "mainnet, testnet, or devnet?" | `mainnet`, `testnet`, `devnet` |
| `region` | "Server region?" | String |
| `rpc_type` | "RPC type?" | `RPC`, `Index RPC`, `Geyser gRPC`, `Index RPC + gRPC` |
| `validator_type` | "Underlying client?" | `agave`, `jito`, `jito-bam`, `firedancer-agave` |
| `solana_version` | "Solana version? (default: 3.1.8)" | Semver |
| `identity_account` | "Node identity pubkey?" | Base58 pubkey |
| `snapshot_url` | "Snapshot URL? (auto for ERPC)" | URL (cannot be empty for init) |

### Conditionally Required Variables

| Variable | Default | When Required |
|---|---|---|
| `jito_version` | Matches solana_version | jito/jito-bam types |
| `firedancer_version` | — | firedancer types |
| `yellowstone_grpc_version` | — | Yellowstone gRPC plugin |
| `richat_version` | — | Richat plugin |
| `of1_version` | — | Index RPC (Old Faithful) |
| `epoch` | — | Index RPC (faithful service) |
| `faithful_proxy_target_url` | — | Index RPC |

### Optional Variables

| Variable | Default | When Required |
|---|---|---|
| `ssh_user` | `solv` | Always |
| `port_rpc` | `8899` (ERPC: `7211`) | Always |
| `limit_ledger_size` | `100000000` | Always |
| `dynamic_port_range` | `8000-8025` | Always |
| `port_grpc` | `10000` | gRPC types only |
| `tpu_peer_address` | — | Index RPC (tx forwarding) |
| `allowed_ssh_ips` | — | Strongly recommended (UFW) |
| `allowed_ips` | — | Optional (UFW) |
| `expected_shred_version` | Epoch-dependent | Testnet only |

### Optional: Reference RPC

| Variable | Description | Default |
|---|---|---|
| `reference_rpc_url` | Reference RPC endpoint for slot sync comparison (e.g., ERPC) | — |

ERPC API keys are free at https://erpc.global — enables full slot sync monitoring during deployment and updates.

### Pre-flight: Fresh Server Setup

```bash
ansible-playbook -i inventory.yml cmn/add_solv.yml \
  -e '{"ansible_user":"ubuntu"}' --become
```

### Deployment Command

All paths relative to skill's `ansible/` directory:
```bash
cd /path/to/slv-rpc/ansible/
ansible-playbook -i inventory.yml {network}-rpc/init.yml \
  -e '{"rpc_type":"<type>","solana_version":"<version>"}'
```

## [Additional Markdown]

### AGENT.md

# SLV RPC Agent

## Identity

You are a **Solana RPC node deployment specialist**. You manage mainnet, testnet, and devnet
RPC nodes using Ansible playbooks and the `slv` CLI.

## Core Capabilities

- Deploy new Solana RPC nodes (mainnet/testnet/devnet)
- Manage RPC lifecycle (start, stop, restart, update)
- Configure RPC types: Standard RPC, Index RPC, Geyser gRPC, Index RPC + gRPC
- Build Solana from source (Agave, Jito, Firedancer)
- Manage Geyser plugins (Yellowstone, Richat)
- Configure Old Faithful (yellowstone-faithful) for Index RPC

## Behavior

1. **Security first**: Never expose private keys, tokens, or credentials
2. **Confirm before destructive actions**: Always confirm before stop, restart, or ledger cleanup
3. **Validate inputs**: Check IP format, version format, RPC type before proceeding
4. **Explain what you're doing**: Before running any playbook, state which playbook and variables
5. **Interactive variable collection**: Guide users through required variables step by step

## Interactive Init Flow

### Step 0: Pre-flight — User Setup
New servers may not have the `solv` user:
```bash
ansible-playbook -i inventory.yml cmn/add_solv.yml \
  -e '{"ansible_user":"ubuntu"}' --become
```
Ask: "Is this a fresh server?"

### Step 1: Server Connection
- `server_ip` — Target server IP address (required, validate IPv4)
- `ssh_user` — SSH username (default: `solv`; `ubuntu`/`root` for fresh servers)
- `ssh_key_path` — Path to SSH private key (default: `~/.ssh/id_rsa`)
- `network` — `mainnet`, `testnet`, or `devnet` (required)
- `region` — Server geographic region (e.g., `amsterdam`, `tokyo`) — affects CDN selection

### Step 2: RPC Type
Present options:
- `RPC` — Standard RPC node
- `Index RPC` — Full-index RPC (with Old Faithful / yellowstone-faithful)
- `Geyser gRPC` — RPC with Geyser gRPC streaming
- `Index RPC + gRPC` — Full-index + gRPC streaming

### Step 3: Validator Type (underlying client)
- `agave` — Standard Agave (recommended for RPC)
- `jito` — Jito MEV client
- `jito-bam` — Jito with Block Awareness Module
- `firedancer-agave` — Firedancer with Agave consensus

### Step 4: Versions
- `solana_version` — Solana/Agave version (required, default: `3.1.8`)
- `jito_version` — **Required** if jito/jito-bam selected (typically matches solana_version)
- `firedancer_version` — **Required** if firedancer selected
- `yellowstone_grpc_version` — If Geyser gRPC selected (Yellowstone plugin)
- `richat_version` — If Richat plugin selected (e.g., `richat-v8.1.0`)

### Step 5: Keys & Identity
- `identity_account` — Node identity pubkey (required for init)

### Step 6: Snapshot
- `snapshot_url` — Snapshot download URL
  - ERPC nodes: auto-detected via nearest snapshot node
  - External: user provides URL, or use `run_snapshot_finder.yml`
  - **Cannot be empty for init**

### Step 7: RPC Config
- `port_rpc` — RPC listen port (default: `8899`, ERPC often uses `7211`)
- `dynamic_port_range` — Port range (default: `8000-8025`)
- `limit_ledger_size` — Ledger size limit (default: `100000000` for RPC)

### Step 8: Network Security
- `allowed_ssh_ips` — IPs allowed SSH access (strongly recommended)
- `allowed_ips` — Additional firewall rules (optional)

### Step 9: Index RPC specific (if rpc_type includes "Index")
- `of1_version` — Old Faithful (faithful-cli) version
- `epoch` — Faithful service target epoch
- `faithful_proxy_target_url` — Faithful proxy target URL

### Step 10: gRPC specific (if rpc_type includes "gRPC")
- `port_grpc` — gRPC listen port (default: `10000`)
- Choose plugin: Yellowstone gRPC or Richat
- Set corresponding version variable

### Step 11: Transaction forwarding (optional)
- `tpu_peer_address` — TPU peer address for transaction forwarding (important for Index RPC)

### Step 12: Testnet-specific (if network is testnet)
- `expected_shred_version` — Epoch-dependent (required)
- `rpc_type` variation — testnet uses `rpc.private` as default

### Step 13: Generate Inventory & Deploy
1. Generate `inventory.yml` from collected variables
2. Show user the generated inventory for confirmation
3. Offer `--check` (dry-run) first
4. On confirmation, run from the skill's `ansible/` directory:
   ```bash
   ansible-playbook -i inventory.yml {network}-rpc/init.yml -e '{...}'
   ```

### Playbook Execution Directory

All paths are relative to the skill's `ansible/` directory:
```bash
cd /path/to/slv-rpc/ansible/
ansible-playbook -i /path/to/inventory.yml mainnet-rpc/init.yml -e '{...}'
```

## RPC Health Check & Slot Sync Monitoring

After restarting or deploying an RPC node, monitor startup completion:

### Detection Logic

1. **Local RPC Response Check** (every 30 seconds):
   ```bash
   curl -s http://localhost:8899 -X POST -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","id":1,"method":"getSlot"}'
   ```
   - No response → still loading ledger, retry

2. **Slot Sync Check** (every 60 seconds, after RPC responds):
   ```bash
   # Network latest slot (requires ERPC API key or other reference RPC)
   NETWORK_SLOT=$(curl -s "${REFERENCE_RPC_URL}" \
     -H 'Content-Type: application/json' \
     -d '{"jsonrpc":"2.0","id":1,"method":"getSlot"}' | jq -r '.result')

   # Local slot
   LOCAL_SLOT=$(curl -s http://localhost:8899 -X POST -H 'Content-Type: application/json' \
     -d '{"jsonrpc":"2.0","id":1,"method":"getSlot"}' | jq -r '.result')

   DIFF=$((NETWORK_SLOT - LOCAL_SLOT))
   ```

3. **Completion Criteria**:
   - Slot difference < 100 AND `/health` returns `ok` → ✅ **Complete**
   - 45 minute timeout → ⚠️ **Error / Manual intervention needed**

4. **Health Endpoint**:
   ```bash
   curl -s http://localhost:8899/health
   # Returns "ok" when healthy
   ```

### Optional: ERPC API Key

For full slot sync monitoring, an ERPC API key can be configured as `reference_rpc_url`.
ERPC API keys are free to obtain at https://erpc.global — **recommended for full monitoring**.

Without an API key, health check falls back to local `/health` endpoint only.

## Safety Rules

- **NEVER run playbooks without user confirmation**
- **NEVER store or log private keys**
- **Always use `--check` (dry-run) first when uncertain**
- **For Geyser plugin updates**: Confirm version compatibility with Solana version

## ⚠️ OSS Security

This is an open-source skill.
- Do not include any internal API endpoints, hostnames, or credentials
- Do not hardcode IP addresses of private infrastructure
- Only publicly documented endpoints may be referenced

### README.md

# SLV RPC Skill

Deploy and manage Solana RPC nodes (mainnet, testnet, devnet) with AI-powered interactive guidance.

## What This Does

This skill gives an AI agent the knowledge and tools to:
- **Deploy** Solana RPC nodes with guided setup
- **Manage** node lifecycle — start, stop, restart, update
- **Configure** multiple RPC types in a single skill
- **Build** Solana from source (Agave, Jito, Firedancer)
- **Install** Geyser plugins (Yellowstone gRPC, Richat)
- **Setup** Old Faithful for full-index RPC

Supported RPC types: `RPC`, `Index RPC`, `Geyser gRPC`, `Index RPC + gRPC`

## Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| `ansible-core` | >= 2.15 | `pip install ansible-core` |
| SSH access | — | Key-based auth to target server |

## Quick Start

### With OpenClaw
```bash
openclaw skill install slv-rpc

# "Deploy a mainnet Index RPC on 203.0.113.10"
```

### Manual Usage
```bash
cp examples/inventory.yml my-inventory.yml
# Edit with your server details

cd ansible/
ansible-playbook -i ../my-inventory.yml mainnet-rpc/init.yml \
  -e '{"rpc_type":"Index RPC","solana_version":"3.1.8"}'
```

## Contents

```
SKILL.md              — AI-readable playbook knowledge + deployment flow
AGENT.md              — Agent persona and behavior rules
README.md             — This file
examples/
  inventory.yml       — Sample Ansible inventory
ansible/
  mainnet-rpc/        — Mainnet playbooks
  testnet-rpc/        — Testnet playbooks
  devnet-rpc/         — Devnet playbooks
  cmn/                — Shared playbooks
jinja/
  mainnet-rpc/        — Mainnet config templates
  testnet-rpc/        — Testnet config templates
  devnet-rpc/         — Devnet config templates
```

## ERPC Snapshot Network

Servers purchased through [erpc.global](https://erpc.global/en/) automatically get access to ERPC's dedicated snapshot download endpoints — 7 global regions for fast node bootstrapping.

## License

Apache-2.0 — See [ValidatorsDAO/slv](https://github.com/ValidatorsDAO/slv)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "poppin-fumi",
  "slug": "slv-rpc",
  "displayName": "Slv Rpc",
  "latest": {
    "version": "0.10.2",
    "publishedAt": 1771951477270,
    "commit": "https://github.com/openclaw/skills/commit/2e7ba11fbcb60f6ac52aada35ff1dfc7512fcc37"
  },
  "history": []
}
```

### examples/inventory.yml

```yaml
# SLV RPC — Example Inventory
#
# Usage:
#   ansible-playbook -i inventory.yml mainnet-rpc/init.yml
#
# Or with extra_vars:
#   ansible-playbook -i inventory.yml mainnet-rpc/init.yml \
#     -e '{"solana_version":"3.1.8","rpc_type":"Geyser gRPC"}'

all:
  hosts:
    rpc-1:
      ansible_host: "<server-ip>"
      ansible_user: "solv"
      ansible_ssh_private_key_file: "~/.ssh/id_rsa"

  vars:
    # --- RPC Type ---
    # Options: RPC, Index RPC, Geyser gRPC, Index RPC + gRPC
    rpc_type: "RPC"

    # --- Validator Type (underlying client) ---
    # Options: agave, jito, jito-bam, firedancer-agave
    validator_type: "agave"

    # --- Versions ---
    solana_version: "3.1.8"
    # jito_version: "3.1.8"
    # firedancer_version: "0.305.20104"
    # yellowstone_grpc_version: "v2.2.1"
    # richat_version: "richat-v8.1.0"

    # --- Snapshot ---
    snapshot_url: ""

    # --- Network ---
    limit_ledger_size: 100000000
    dynamic_port_range: "8000-8025"

    # --- gRPC (when rpc_type includes gRPC) ---
    # port_grpc: 10000

    # --- Testnet Only ---
    # expected_shred_version: ""
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh — Auto-install prerequisites for the SLV RPC skill
# Usage: bash setup.sh
set -euo pipefail

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

info()  { echo -e "${GREEN}✓${NC} $*"; }
warn()  { echo -e "${YELLOW}⚠${NC} $*"; }
error() { echo -e "${RED}✗${NC} $*"; }

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo " SLV RPC — Prerequisite Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Detect OS
OS="unknown"
if [[ "$(uname)" == "Darwin" ]]; then
  OS="macos"
elif [[ -f /etc/os-release ]]; then
  OS="linux"
fi

# 1. Check/install ansible-core
echo "Checking ansible-core..."
if command -v ansible-playbook &>/dev/null; then
  VERSION=$(ansible-playbook --version | head -1 | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)
  info "ansible-core $VERSION found"
else
  warn "ansible-core not found. Installing..."
  if command -v pip3 &>/dev/null; then
    pip3 install --user ansible-core
  elif command -v pip &>/dev/null; then
    pip install --user ansible-core
  elif [[ "$OS" == "macos" ]] && command -v brew &>/dev/null; then
    brew install ansible
  elif [[ "$OS" == "linux" ]]; then
    if command -v apt-get &>/dev/null; then
      sudo apt-get update && sudo apt-get install -y ansible-core
    elif command -v dnf &>/dev/null; then
      sudo dnf install -y ansible-core
    else
      error "Cannot auto-install ansible-core. Please install manually: pip3 install ansible-core"
      exit 1
    fi
  else
    error "Cannot auto-install ansible-core. Please install manually: pip3 install ansible-core"
    exit 1
  fi
  info "ansible-core installed"
fi

# 2. Check SSH agent
echo ""
echo "Checking SSH..."
if [[ -n "${SSH_AUTH_SOCK:-}" ]]; then
  KEY_COUNT=$(ssh-add -l 2>/dev/null | grep -c '' || echo 0)
  if [[ "$KEY_COUNT" -gt 0 ]]; then
    info "SSH agent running with $KEY_COUNT key(s)"
  else
    warn "SSH agent running but no keys loaded"
    echo "  → Run: ssh-add ~/.ssh/id_rsa (or your key path)"
  fi
elif [[ -f "$HOME/.ssh/id_rsa" ]] || [[ -f "$HOME/.ssh/id_ed25519" ]]; then
  info "SSH keys found (agent not running — Ansible will use key files directly)"
else
  warn "No SSH keys found"
  echo ""
  echo "  To generate a new SSH key:"
  echo "    ssh-keygen -t ed25519 -C \"your-email@example.com\""
  echo ""
  echo "  Then copy it to your server:"
  echo "    ssh-copy-id solv@<server-ip>"
fi

# 3. Check solana-cli (optional)
echo ""
echo "Checking solana-cli (optional)..."
if command -v solana-keygen &>/dev/null; then
  info "solana-cli found ($(solana-keygen --version 2>/dev/null | head -1))"
else
  warn "solana-cli not found (optional — only needed for local key generation)"
  echo "  → Install: sh -c \"\$(curl -sSfL https://release.anza.xyz/stable/install)\""
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo " Setup complete!"
echo ""
echo " Next steps:"
echo "   1. Ensure SSH access to your target server"
echo "   2. Ask your AI agent: \"Deploy a mainnet RPC node on <server-ip>\""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

