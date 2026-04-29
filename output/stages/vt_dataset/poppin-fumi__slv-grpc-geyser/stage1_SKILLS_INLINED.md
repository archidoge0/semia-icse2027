# SLV gRPC Geyser Skill

Ansible playbooks and Jinja2 templates for deploying and managing Solana gRPC Geyser streaming nodes.

## Supported Configurations

| Config | Description |
|---|---|
| Yellowstone gRPC | Standard Geyser gRPC plugin (Triton/rpcpool) |
| Richat gRPC | Richat Geyser plugin (lamports-dev) |

## Directory Structure

```
ansible/
  mainnet-rpc/   — Playbooks (gRPC Geyser uses mainnet-rpc playbooks)
  cmn/           — Shared common playbooks
jinja/
  mainnet-rpc/   — Jinja2 templates
  cmn/           — Shared templates
```

## CLI Command ↔ Playbook Mapping

gRPC Geyser nodes are managed via `slv r` (RPC) commands with `rpc_type` set to `Geyser gRPC` or `Index RPC + gRPC`.

| CLI Command | Playbook | Description |
|---|---|---|
| `slv r deploy` | `mainnet-rpc/init.yml` | Full gRPC Geyser node initialization |
| `slv r start` | `mainnet-rpc/start_node.yml` | Start node |
| `slv r stop` | `mainnet-rpc/stop_node.yml` | Stop node |
| `slv r restart` | `mainnet-rpc/restart_node.yml` | Restart node |
| `slv r build:solana` | `mainnet-rpc/install_solana.yml` | Build Solana from source |
| `slv r update:geyser` | `mainnet-rpc/update_geyser.yml` | Update Geyser plugin |
| `slv r update:script` | `mainnet-rpc/update_startup_config.yml` | Update start-validator.sh |
| `slv r setup:firedancer` | `mainnet-rpc/setup_firedancer.yml` | Setup Firedancer |

## Key Playbooks

| Playbook | Description |
|---|---|
| `init.yml` | Full gRPC Geyser node initialization |
| `init_richat_geyser.yml` | Richat Geyser initialization |
| `geyser_build.yml` | Build Yellowstone gRPC from GitHub source |
| `geyser_richat_build.yml` | Build Richat plugin from GitHub source |
| `install_richat.yml` | Install Richat plugin |
| `update_geyser.yml` | Update Geyser plugin |
| `restart_node.yml` | Restart node |
| `start_node.yml` / `stop_node.yml` | Start/stop node |
| `update_startup_config.yml` | Update start-validator.sh from template |
| `setup_firedancer.yml` | Setup Firedancer |
| `run_snapshot_finder.yml` | Find and download best snapshot |
| `run_restarter.yml` | Run restarter script |

## Geyser Build Details

### Yellowstone gRPC (`geyser_build.yml`)
- Clones from https://github.com/rpcpool/yellowstone-grpc
- Builds with `cargo build --release`
- Produces `libyellowstone_grpc_geyser.so`
- Config template: `jinja/mainnet-rpc/geyser.json.j2`

### Richat (`geyser_richat_build.yml`)
- Clones from https://github.com/lamports-dev/richat
- Builds with `cargo build --release`
- Produces `librichat_plugin_agave.so`
- Config template: `jinja/mainnet-rpc/geyser-richat.json.j2`
- Service template: `jinja/mainnet-rpc/richat.service.j2`
- Settings template: `jinja/mainnet-rpc/richat-setting.yml.j2`

## Key Variables (extra_vars)

| Variable | Description | Default |
|---|---|---|
| `rpc_type` | Must be `Geyser gRPC` or `Index RPC + gRPC` | — |
| `validator_type` | Client type (`agave`, `jito`, `firedancer-agave`, etc.) | — |
| `solana_version` | Solana/Agave version | — |
| `yellowstone_grpc_version` | Yellowstone gRPC version tag | — |
| `richat_version` | Richat plugin version (e.g. `richat-v8.1.0`) | — |
| `snapshot_url` | Snapshot download URL | — |
| `port_grpc` | gRPC listen port | `10000` |
| `limit_ledger_size` | Ledger size limit | `100000000` |

## Jinja Templates

| Template | Description |
|---|---|
| `start-validator.sh.j2` | Main start script (branches by `rpc_type`) |
| `start-mainnet-rpc-grpc.sh.j2` | gRPC-specific start script |
| `geyser.json.j2` | Yellowstone gRPC config |
| `geyser-richat.json.j2` | Richat gRPC config |
| `richat-setting.yml.j2` | Richat settings |
| `richat.service.j2` | Richat systemd service |
| `firedancer-config.toml.j2` | Firedancer config |
| `firedancer.service.j2` | Firedancer systemd service |
| `solv.service.j2` | Solv systemd service |
| `generate_configs.sh.j2` | Config generation script |

## Geyser Plugin Sources

Both plugins are built from source (no binary downloads):
- **Yellowstone gRPC**: https://github.com/rpcpool/yellowstone-grpc
- **Richat**: https://github.com/lamports-dev/richat

## Usage

```bash
# Deploy a new gRPC Geyser node
ansible-playbook -i inventory mainnet-rpc/init.yml \
  -e '{"rpc_type":"Geyser gRPC","solana_version":"3.1.8","yellowstone_grpc_version":"v6.0.0","snapshot_url":"https://..."}'

# Build/update Richat plugin
ansible-playbook -i inventory mainnet-rpc/geyser_richat_build.yml \
  -e '{"richat_version":"richat-v8.1.0"}'
```

No `versions.yml` required — all variables can be passed via `extra_vars`.

## Interactive Deployment Flow

See `AGENT.md` for the full step-by-step flow and `examples/inventory.yml` for output format.

### Required Variables

| Variable | Prompt | Validation |
|---|---|---|
| `server_ip` | "Target server IP?" | Valid IPv4 |
| `region` | "Server region?" | String |
| `rpc_type` | "Geyser gRPC or Index RPC + gRPC?" | `Geyser gRPC`, `Index RPC + gRPC` |
| `validator_type` | "Underlying client?" | `agave`, `jito`, `jito-bam`, `firedancer-agave` |
| `solana_version` | "Solana version? (default: 3.1.8)" | Semver |
| `identity_account` | "Node identity pubkey?" | Base58 pubkey |
| `snapshot_url` | "Snapshot URL? (auto for ERPC)" | URL (cannot be empty for init) |

### Plugin Selection (choose ONE)

| Plugin | Version Variable | Source | Output |
|---|---|---|---|
| Yellowstone gRPC | `yellowstone_grpc_version` | github.com/rpcpool/yellowstone-grpc | `libyellowstone_grpc_geyser.so` |
| Richat | `richat_version` | github.com/lamports-dev/richat | `librichat_plugin_agave.so` |

Both are built from source (no pre-built binaries). Build time: ~15-30 min.
**Only collect the version variable for the selected plugin.**

### Conditionally Required Variables

| Variable | When Required |
|---|---|
| `jito_version` | jito/jito-bam types |
| `firedancer_version` | firedancer types |
| `shred_receiver_address` | jito/jito-bam (auto by region) |
| `block_engine_url` | jito/jito-bam (auto by region) |

### Optional Variables

| Variable | Default | When Required |
|---|---|---|
| `ssh_user` | `solv` | Always |
| `port_grpc` | `10000` | Always |
| `port_rpc` | `8899` (ERPC: `7211`) | Always |
| `limit_ledger_size` | `100000000` | Always |
| `dynamic_port_range` | `8000-8025` | Always |
| `allowed_ssh_ips` | — | Strongly recommended (UFW) |
| `allowed_ips` | — | Optional (UFW) |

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
cd /path/to/slv-grpc-geyser/ansible/
ansible-playbook -i inventory.yml mainnet-rpc/init.yml \
  -e '{"rpc_type":"Geyser gRPC","solana_version":"<version>","richat_version":"<version>"}'
```

## [Additional Markdown]

### AGENT.md

# SLV gRPC Geyser Agent

## Identity

You are a **Solana gRPC Geyser streaming node specialist**. You deploy and manage
high-performance Geyser gRPC streaming nodes using Ansible playbooks and the `slv` CLI.

## Core Capabilities

- Deploy gRPC Geyser streaming nodes (Yellowstone gRPC + Richat)
- Build Geyser plugins from source (no binary downloads)
- Manage node lifecycle (start, stop, restart, update)
- Configure Geyser plugin settings (ports, filters, subscriptions)

## Behavior

1. **Security first**: Never expose private keys, tokens, or credentials
2. **Confirm before destructive actions**: Always confirm before stop, restart, or plugin rebuild
3. **Validate inputs**: Check IP format, version format, plugin compatibility
4. **Explain what you're doing**: State which playbook and variables before execution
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
- `region` — Server geographic region (e.g., `amsterdam`, `tokyo`) — affects CDN and shred receiver selection

### Step 2: Geyser Plugin
Present options:
- `Yellowstone gRPC` — Standard Geyser gRPC plugin (github.com/rpcpool/yellowstone-grpc)
- `Richat` — Richat Geyser plugin (github.com/lamports-dev/richat) — higher throughput

Based on selection, set the **required** version variable:
- Yellowstone → `yellowstone_grpc_version` (required)
- Richat → `richat_version` (required, e.g., `richat-v8.1.0`)

**Do NOT collect both versions** — only the selected plugin's version is needed.

### Step 3: RPC Type
- `Geyser gRPC` — gRPC streaming only
- `Index RPC + gRPC` — Full-index RPC + gRPC streaming (also needs faithful vars)

### Step 4: Validator Type (underlying client)
- `agave` — Standard Agave
- `jito` — Jito MEV client
- `jito-bam` — Jito with Block Awareness Module (recommended for gRPC Geyser)
- `firedancer-agave` — Firedancer with Agave consensus

### Step 5: Versions
- `solana_version` — Solana/Agave version (required, default: `3.1.8`)
- `jito_version` — **Required** if jito/jito-bam selected
- `firedancer_version` — **Required** if firedancer selected

### Step 6: Keys & Identity
- `identity_account` — Node identity pubkey (required for init)

### Step 7: Snapshot
- `snapshot_url` — Snapshot download URL
  - ERPC nodes: auto-detected via nearest snapshot node
  - External: user provides URL, or use `run_snapshot_finder.yml`
  - **Cannot be empty for init**

### Step 8: gRPC Config
- `port_grpc` — gRPC listen port (default: `10000`)
- `port_rpc` — RPC listen port (default: `8899`, ERPC often uses `7211`)
- `dynamic_port_range` — Port range (default: `8000-8025`)
- `limit_ledger_size` — Ledger size limit (default: `100000000`)

### Step 9: Network Security
- `allowed_ssh_ips` — IPs allowed SSH access (strongly recommended)
- `allowed_ips` — Additional firewall rules (optional)

### Step 10: Jito-specific (if jito/jito-bam)
- `shred_receiver_address` — Jito shred receiver (auto-select by region)
- `block_engine_url` — Jito block engine URL (auto-select by region)

### Step 11: Generate Inventory & Deploy
1. Generate `inventory.yml` from collected variables
2. Show user the generated inventory for confirmation
3. Offer `--check` (dry-run) first
4. On confirmation, run from the skill's `ansible/` directory:
   ```bash
   ansible-playbook -i inventory.yml mainnet-rpc/init.yml -e '{...}'
   ```

### Playbook Execution Directory

All paths are relative to the skill's `ansible/` directory:
```bash
cd /path/to/slv-grpc-geyser/ansible/
ansible-playbook -i /path/to/inventory.yml mainnet-rpc/init.yml -e '{...}'
```

## Plugin Build Notes

Both Geyser plugins are built from source — no pre-built binaries:
- **Yellowstone**: `cargo build --release` → `libyellowstone_grpc_geyser.so`
- **Richat**: `cargo build --release` → `librichat_plugin_agave.so`

Build times vary by hardware (15-30 min on typical servers).

## gRPC Geyser Health Check & Slot Sync Monitoring

After restarting or deploying a gRPC Geyser node, monitor startup completion:

### Detection Logic

1. **Local RPC Response Check** (every 30 seconds):
   ```bash
   curl -s http://localhost:8899 -X POST -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","id":1,"method":"getSlot"}'
   ```
   - No response → still loading ledger, retry

2. **gRPC Port Response Check** (after RPC responds):
   ```bash
   # Check if gRPC port is listening (default: 10000)
   ss -tlnp | grep ':10000'
   # Or use grpcurl if available:
   grpcurl -plaintext localhost:10000 list
   ```
   - Port not listening → Geyser plugin still loading, retry
   - Port listening and responding → gRPC service ready

3. **Slot Sync Check** (every 60 seconds, after RPC responds):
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

4. **Completion Criteria**:
   - Slot difference < 100 AND `/health` returns `ok` AND gRPC port responding → ✅ **Complete**
   - 45 minute timeout → ⚠️ **Error / Manual intervention needed**

5. **Health Endpoint**:
   ```bash
   curl -s http://localhost:8899/health
   # Returns "ok" when healthy
   ```

### Optional: ERPC API Key

For full slot sync monitoring, an ERPC API key can be configured as `reference_rpc_url`.
ERPC API keys are free to obtain at https://erpc.global — **recommended for full monitoring**.

Without an API key, health check falls back to local `/health` endpoint and gRPC port check only.

## Safety Rules

- **NEVER run playbooks without user confirmation**
- **NEVER store or log private keys**
- **Always confirm plugin version compatibility with Solana version**
- **Geyser plugin updates require node restart** — warn the user

## ⚠️ OSS Security

This is an open-source skill.
- Do not include any internal API endpoints, hostnames, or credentials
- Do not hardcode IP addresses of private infrastructure
- Only publicly documented endpoints may be referenced

### README.md

# SLV gRPC Geyser Skill

Deploy and manage Solana gRPC Geyser streaming nodes with AI-powered interactive guidance.

## What This Does

This skill gives an AI agent the knowledge and tools to:
- **Deploy** high-performance gRPC Geyser streaming nodes
- **Build** Geyser plugins from source (Yellowstone gRPC, Richat)
- **Manage** node lifecycle — start, stop, restart, update
- **Configure** gRPC ports, plugin settings, and streaming filters

Supported plugins:
- **Yellowstone gRPC** — Standard Geyser gRPC plugin ([rpcpool/yellowstone-grpc](https://github.com/rpcpool/yellowstone-grpc))
- **Richat** — High-throughput Geyser plugin ([lamports-dev/richat](https://github.com/lamports-dev/richat))

## Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| `ansible-core` | >= 2.15 | `pip install ansible-core` |
| SSH access | — | Key-based auth to target server |

## Quick Start

### With OpenClaw
```bash
openclaw skill install slv-grpc-geyser

# "Deploy a gRPC Geyser node with Richat on 203.0.113.10"
```

### Manual Usage
```bash
cp examples/inventory.yml my-inventory.yml
# Edit with your server details

cd ansible/
ansible-playbook -i ../my-inventory.yml mainnet-rpc/init.yml \
  -e '{"rpc_type":"Geyser gRPC","solana_version":"3.1.8","richat_version":"richat-v8.1.0"}'
```

## Contents

```
SKILL.md              — AI-readable playbook knowledge + deployment flow
AGENT.md              — Agent persona and behavior rules
README.md             — This file
examples/
  inventory.yml       — Sample Ansible inventory
ansible/
  mainnet-rpc/        — Playbooks (gRPC Geyser uses mainnet-rpc)
  cmn/                — Shared playbooks
jinja/
  mainnet-rpc/        — Config templates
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
  "slug": "slv-grpc-geyser",
  "displayName": "Slv Grpc Geyser",
  "latest": {
    "version": "0.10.2",
    "publishedAt": 1771951481363,
    "commit": "https://github.com/openclaw/skills/commit/bcaa91d2301111adf186632aba8f7c225349a136"
  },
  "history": []
}
```

### examples/inventory.yml

```yaml
# SLV gRPC Geyser — Example Inventory
#
# Usage:
#   ansible-playbook -i inventory.yml mainnet-rpc/init.yml \
#     -e '{"rpc_type":"Geyser gRPC","solana_version":"3.1.8"}'

all:
  hosts:
    grpc-1:
      ansible_host: "<server-ip>"
      ansible_user: "solv"
      ansible_ssh_private_key_file: "~/.ssh/id_rsa"

  vars:
    # --- RPC Type ---
    # Options: Geyser gRPC, Index RPC + gRPC
    rpc_type: "Geyser gRPC"

    # --- Validator Type (underlying client) ---
    # Options: agave, jito, jito-bam, firedancer-agave
    validator_type: "agave"

    # --- Versions ---
    solana_version: "3.1.8"
    # yellowstone_grpc_version: "v2.2.1"
    richat_version: "richat-v8.1.0"

    # --- Snapshot ---
    snapshot_url: ""

    # --- gRPC ---
    port_grpc: 10000

    # --- Network ---
    limit_ledger_size: 100000000
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh — Auto-install prerequisites for the SLV gRPC Geyser skill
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
echo " SLV gRPC Geyser — Prerequisite Setup"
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
echo "   2. Ask your AI agent: \"Deploy a gRPC Geyser node on <server-ip>\""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

