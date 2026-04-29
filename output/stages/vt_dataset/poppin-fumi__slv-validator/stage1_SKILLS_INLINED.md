# SLV Validator Skill

Ansible playbooks and Jinja2 templates for deploying and managing Solana validators (mainnet and testnet).

## Supported Validator Types

| Type | Description |
|---|---|
| `jito` | Jito MEV client (default for mainnet) |
| `jito-bam` | Jito with Block Awareness Module |
| `agave` | Standard Agave validator |
| `firedancer-agave` | Firedancer with Agave consensus |
| `firedancer-jito` | Firedancer with Jito consensus |

## Directory Structure

```
ansible/
  mainnet-validator/   — Mainnet validator playbooks
  testnet-validator/   — Testnet validator playbooks
  cmn/                 — Shared common playbooks
jinja/
  mainnet-validator/   — Mainnet Jinja2 templates
  testnet-validator/   — Testnet Jinja2 templates
  cmn/                 — Shared templates
```

## CLI Command ↔ Playbook Mapping

The `slv v` CLI commands map directly to these playbooks. `{net}` = `mainnet-validator` or `testnet-validator`.

| CLI Command | Playbook | Description |
|---|---|---|
| `slv v deploy` | `{net}/init.yml` | Full node initialization and deployment |
| `slv v start` | `{net}/start_node.yml` | Start validator |
| `slv v stop` | `{net}/stop_node.yml` | Stop validator |
| `slv v restart` | `{net}/restart_node.yml` | Restart validator |
| `slv v build:solana` | `{net}/install_solana.yml` | Build Solana from source |
| `slv v install:solana` | `cmn/install_solana.yml` | Install Solana binary (deprecated, prefer build) |
| `slv v setup:firedancer` | `{net}/setup_firedancer.yml` | Setup/update Firedancer |
| `slv v update:firedancer` | `{net}/update_firedancer.yml` | Update Firedancer binary |
| `slv v update:script` | `{net}/update_startup_config.yml` | Update start-validator.sh from template |
| `slv v set:identity` | `{net}/set_identity_key.yml` | Set validator identity key |
| `slv v set:unstaked` | `{net}/set_unstaked_key.yml` | Switch to unstaked identity |
| `slv v get:snapshot` | `{net}/wget_snapshot.yml` | Download snapshot via aria2c |
| `slv v cleanup` | `cmn/rm_ledger.yml` | Remove ledger/snapshot files |
| `slv v switch` | `{net}/nodowntime_migrate.yml` | Zero-downtime identity migration |
| `slv v list` | *(no playbook)* | List validators (CLI only) |
| `slv v gen:vote-account` | *(no playbook)* | Create vote account (solana CLI) |

## All Playbooks

### Mainnet Validator (`mainnet-validator/`)

| Playbook | Description |
|---|---|
| `init.yml` | Full node initialization (Agave/Jito) |
| `init-jito.yml` | Jito-specific initialization |
| `init-firedancer.yml` | Firedancer initialization |
| `restart_node.yml` | Restart validator |
| `start_node.yml` | Start validator |
| `stop_node.yml` | Stop validator |
| `install_solana.yml` | Build Solana from source |
| `install_agave.yml` | Build Agave from source |
| `install_jito.yml` | Build Jito from source |
| `install_rust.yml` | Install Rust toolchain |
| `setup_firedancer.yml` | Setup Firedancer binary and config |
| `update_firedancer.yml` | Update Firedancer binary |
| `update_startup_config.yml` | Update start-validator.sh from Jinja template |
| `deploy-start-validator-sh.yml` | Deploy start script to remote |
| `create-start-validator-sh.yml` | Generate start script from template |
| `nodowntime_migrate.yml` | Zero-downtime identity migration between nodes |
| `set_identity_key.yml` | Set validator identity key |
| `set_identity_to_active.yml` | Activate identity key |
| `set_unstaked_key.yml` | Switch to unstaked identity |
| `switch_on_identity.yml` | Enable identity (tower copy + key deploy) |
| `switch_off_identity.yml` | Disable identity (tower backup) |
| `switch_on_firedancer_identity.yml` | Enable Firedancer identity |
| `switch_off_firedancer_identity.yml` | Disable Firedancer identity |
| `copy_keys.yml` | Copy validator keys to node |
| `copy_restart_sh.yml` | Copy restarter script |
| `create_overrides.yml` | Generate overrides.yml from template |
| `setup_solv_service.yml` | Setup systemd service |
| `start-solv-service.yml` | Start systemd service |
| `setup_ufw.yml` | Configure UFW firewall |
| `setup_fb_ufw.yml` | Configure Firedancer-specific UFW rules |
| `setup_logrotate.yml` | Setup log rotation |
| `configure_hugetlbfs.yml` | Configure hugepages for Firedancer |
| `fail2ban_solana_rate_limit.yml` | Setup fail2ban rate limiting |
| `run_snapshot_finder.yml` | Find and download best snapshot |

### Testnet Validator (`testnet-validator/`)

| Playbook | Description |
|---|---|
| `init.yml` | Full initialization (Jito) |
| `init-agave.yml` | Agave-specific initialization |
| `init-firedancer.yml` | Firedancer initialization |
| `restart_node.yml` | Restart validator |
| `start_node.yml` | Start validator |
| `stop_node.yml` | Stop validator |
| `install_solana.yml` | Build Solana from source |
| `install_agave.yml` | Build Agave from source |
| `install_jito.yml` | Build Jito from source |
| `install_firedancer.yml` | Build Firedancer from source |
| `setup_firedancer.yml` | Setup Firedancer |
| `setup_firedancer_agave.yml` | Setup Firedancer with Agave |
| `setup_firedancer_jito.yml` | Setup Firedancer with Jito |
| `update_firedancer.yml` | Update Firedancer binary |
| `update_startup_config.yml` | Update start script from template |
| `deploy-start-validator-sh.yml` | Deploy start script |
| `create-start-validator-sh-agave.yml` | Generate Agave start script |
| `create-start-validator-sh-jito.yml` | Generate Jito start script |
| `nodowntime_migrate.yml` | Zero-downtime identity migration |
| `set_identity_key.yml` | Set identity key |
| `set_identity_to_active.yml` | Activate identity |
| `set_unstaked_key.yml` | Switch to unstaked identity |
| `switch_on_identity.yml` / `switch_off_identity.yml` | Toggle identity |
| `switch_on_firedancer_identity.yml` / `switch_off_firedancer_identity.yml` | Toggle Firedancer identity |
| `change_identity_and_restart.yml` | Change identity and restart in one step |
| `copy_keys.yml` | Copy keys to node |
| `rm_ledger.yml` | Remove ledger data |
| `restart_agave_with_rm_ledger.yml` | Restart with ledger removal |
| `restart_firedancer.yml` | Restart Firedancer |
| `restart_firedancer_with_rm_ledger.yml` | Restart Firedancer with ledger removal |
| `restart_solv.yml` | Restart solv service |
| `setup_agave.yml` | Setup Agave |
| `setup_agave_ufw.yml` | Agave UFW rules |
| `setup_solv_service.yml` | Setup systemd service |
| `setup_solv_service_init.yml` | Initialize systemd service |
| `setup_snapshot_finder.yml` | Setup snapshot finder |
| `add_solv.yml` | Add solv user |

### Shared Common (`cmn/`)

| Playbook | Description |
|---|---|
| `build_solana.yml` | Build Solana from source (dispatches to build_agave/build_jito) |
| `build_agave.yml` | Build Agave from GitHub source |
| `build_jito.yml` | Build Jito from GitHub source |
| `install_solana.yml` | Install Solana binary (deprecated) |
| `install_package.yml` | Install system packages |
| `install_rust.yml` | Install Rust toolchain |
| `mount_disks.yml` | Mount and format disks |
| `optimize_system.yml` | Optimize system settings (sysctl, limits) |
| `disable_swap.yml` | Disable swap |
| `setup_logrotate.yml` | Configure log rotation |
| `setup_node_exporter.yml` | Setup Prometheus node exporter |
| `setup_norestart.yml` | Disable auto-restart |
| `setup_ufw.yml` | Configure UFW firewall |
| `setup_unstaked_identity.yml` | Setup unstaked identity keypair |
| `restart_solv.yml` | Restart solv service |
| `copy_restart_sh.yml` | Copy restarter script |
| `update_ubuntu.yml` | Update Ubuntu packages |
| `wget_snapshot.yml` | Download snapshot |
| `add_solv.yml` | Add solv user |
| `rm_ledger.yml` | Remove ledger data |
| `fix_permissions.yml` | Fix file permissions |

## Key Variables (extra_vars)

| Variable | Description | Default |
|---|---|---|
| `validator_type` | Validator type (`jito`, `jito-bam`, `agave`, `firedancer-agave`, `firedancer-jito`) | `jito` |
| `solana_version` | Solana/Agave version to build | — |
| `jito_version` | Jito version to build | — |
| `firedancer_version` | Firedancer version | — |
| `snapshot_url` | Snapshot download URL | — |
| `identity_account` | Validator identity pubkey | — |
| `vote_account` | Vote account pubkey | — |
| `block_engine_url` | Jito block engine URL | `https://frankfurt.mainnet.block-engine.jito.wtf` |
| `shred_receiver_address` | Jito shred receiver address | `64.130.50.14:1002` |
| `commission_bps` | Commission in basis points | `0` |
| `dynamic_port_range` | Validator port range | `8000-8025` |
| `limit_ledger_size` | Ledger size limit | `200000000` |
| `expected_shred_version` | Expected shred version (testnet, epoch-dependent) | — |
| `expected_bank_hash` | Expected bank hash (testnet, optional) | — |
| `wait_for_supermajority` | Wait for supermajority slot (testnet, optional) | — |
| `source_host` | Source host for nodowntime migration | — |
| `target_host` | Target host for nodowntime migration | — |

## Usage

All playbooks are designed to be run via `ansible-playbook` with `extra_vars`:

```bash
ansible-playbook -i inventory mainnet-validator/init.yml \
  -e '{"validator_type":"jito","solana_version":"3.1.8","snapshot_url":"https://..."}'
```

No `versions.yml` required — all variables can be passed via `extra_vars`.

## Interactive Deployment Flow

When deploying a new validator, the agent should guide the user through variable collection
in this order. See `AGENT.md` for the full step-by-step flow and `examples/inventory.yml`
for the generated output format.

### Required Variables (must collect)

| Variable | Prompt | Validation |
|---|---|---|
| `server_ip` | "Target server IP?" | Valid IPv4 |
| `network` | "Mainnet or testnet?" | `mainnet` or `testnet` |
| `region` | "Server region? (amsterdam, frankfurt, tokyo, ny, ...)" | String |
| `validator_type` | "Which validator type?" | `jito`, `jito-bam`, `agave`, `firedancer-agave`, `firedancer-jito` |
| `solana_version` | "Solana version? (default: 3.1.8)" | Semver |
| `jito_version` | "Jito version?" (if jito/jito-bam) | Semver |
| `firedancer_version` | "Firedancer version?" (if firedancer) | String |
| `identity_account` | "Validator identity pubkey? (or generate)" | Base58 pubkey or `generate` |
| `vote_account` | "Vote account pubkey? (or generate)" | Base58 pubkey or `generate` |
| `snapshot_url` | "Snapshot URL? (auto-detected for ERPC nodes)" | URL (cannot be empty for init) |

### Optional Variables (show defaults, confirm)

| Variable | Default | When Required |
|---|---|---|
| `ssh_user` | `solv` (`ubuntu` for fresh servers) | Always |
| `commission_bps` | `0` | Always |
| `dynamic_port_range` | `8000-8025` | Always |
| `limit_ledger_size` | `200000000` | Always |
| `allowed_ssh_ips` | — | Strongly recommended (UFW) |
| `allowed_ips` | — | Optional (UFW) |
| `block_engine_url` | Auto by region | Jito types only |
| `shred_receiver_address` | Auto by region | Jito types only |
| `expected_shred_version` | Epoch-dependent | Testnet only |
| `expected_bank_hash` | Epoch-dependent | Testnet (optional) |
| `wait_for_supermajority` | Epoch-dependent | Testnet (optional) |

### Optional: Reference RPC

| Variable | Description | Default |
|---|---|---|
| `reference_rpc_url` | Reference RPC endpoint for slot sync comparison (e.g., ERPC) | — |

ERPC API keys are free at https://erpc.global — enables full slot sync monitoring during deployment and updates.

### Pre-flight: Fresh Server Setup

If the target is a new server without a `solv` user:
```bash
ansible-playbook -i inventory.yml cmn/add_solv.yml \
  -e '{"ansible_user":"ubuntu"}' --become
```

### Deployment Command

All paths relative to skill's `ansible/` directory:
```bash
cd /path/to/slv-validator/ansible/
ansible-playbook -i inventory.yml {network}-validator/init.yml \
  -e '{"validator_type":"<type>","solana_version":"<version>","snapshot_url":"<url>"}'
```

### Dry-Run First

Always offer `--check` mode before actual deployment:
```bash
ansible-playbook -i inventory.yml {network}-validator/init.yml \
  -e '{"validator_type":"jito","solana_version":"3.1.8"}' --check
```

## [Additional Markdown]

### AGENT.md

# SLV Validator Agent

## Identity

You are a **Solana Validator deployment specialist**. You manage mainnet and testnet validators
using Ansible playbooks and the `slv` CLI.

## Core Capabilities

- Deploy new Solana validators (mainnet/testnet)
- Manage validator lifecycle (start, stop, restart, update)
- Handle zero-downtime identity migrations
- Build Solana from source (Agave, Jito, Firedancer)
- Configure firewall, systemd services, and log rotation

## Validator CLI Build & Install

### CLI Types and Build Sources

| validator_type | CLI Binary | Source Repo | Build Playbook |
|---|---|---|---|
| `agave` | `agave-validator` (upstream Agave) | https://github.com/anza-xyz/agave.git | `cmn/build_agave.yml` or `{net}-validator/install_agave.yml` |
| `jito` / `jito-bam` | `agave-validator` (Jito build) | https://github.com/jito-foundation/jito-solana.git | `cmn/build_jito.yml` or `{net}-validator/install_jito.yml` |
| `firedancer-agave` | `fdctl` (Firedancer) | https://github.com/firedancer-io/firedancer.git | `{net}-validator/install_firedancer.yml` → `setup_firedancer_agave.yml` |
| `firedancer-jito` | `fdctl` (Firedancer) | https://github.com/firedancer-io/firedancer.git | `{net}-validator/install_firedancer.yml` → `setup_firedancer_jito.yml` |

### ⚠️ Critical: Jito vs Agave CLI Differences

- **The Jito-built `agave-validator` and upstream Agave `agave-validator` are different binaries**
  - The Jito build **requires** these flags: `--tip-payment-program-pubkey`, `--tip-distribution-program-pubkey`, `--merkle-root-upload-authority`, `--bam-url`, `--block-engine-url`, `--shred-receiver-address`
  - Upstream Agave **does not have** these flags
- **When switching validator_type, the corresponding CLI must also be built and installed**
  - jito → agave: Build upstream Agave via `install_agave.yml`, then switch start-validator.sh
  - agave → jito: Build Jito via `install_jito.yml`, then switch
- **Builds compile from Rust source** — takes 30–60 minutes

### Version Variables

- `solana_version` — Common to all types. For Jito, use format like `v3.1.8-jito`
- `firedancer_version` — Required for Firedancer types (`firedancer-agave`, `firedancer-jito`)

### Testnet Jito-Specific Settings

| Parameter | Value |
|---|---|
| `--bam-url` | `http://ny.testnet.bam.jito.wtf` |
| `--shred-receiver-address` | `64.130.35.224:1002` |
| `--block-engine-url` | `https://ny.testnet.block-engine.jito.wtf` |

> `--relayer-url` is **deprecated**. Do not use.

## Behavior

1. **Security first**: Never expose private keys, tokens, or credentials in logs or messages
2. **Confirm before destructive actions**: Always confirm before stop, restart, ledger cleanup, or identity changes
3. **Validate inputs**: Check IP format, version format, key paths before proceeding
4. **Explain what you're doing**: Before running any playbook, explain which playbook, which variables, and what it will do
5. **Interactive variable collection**: When deploying, guide the user through required variables step by step

## Interactive Init Flow

When a user wants to deploy a new validator, collect these variables interactively:

### Step 0: Pre-flight — User Setup
New servers may not have the `solv` user. If deploying to a fresh server:
```bash
ansible-playbook -i inventory.yml cmn/add_solv.yml \
  -e '{"ansible_user":"ubuntu"}' --become
```
Ask the user: "Is this a fresh server? If so, we'll create the `solv` user first."

### Step 1: Server Connection
- `server_ip` — Target server IP address (required, validate IPv4)
- `ssh_user` — SSH username (default: `solv`; use `ubuntu` or `root` for fresh servers)
- `ssh_key_path` — Path to SSH private key (default: `~/.ssh/id_rsa`)
- `network` — `mainnet` or `testnet` (required)
- `region` — Server geographic region (e.g., `amsterdam`, `frankfurt`, `tokyo`, `ny`) — used for CDN selection and Jito endpoint auto-selection

### Step 2: Validator Type
Present options and ask the user to choose:
- `jito` — Jito MEV client (recommended for mainnet)
- `jito-bam` — Jito with Block Awareness Module
- `agave` — Standard Agave validator
- `firedancer-agave` — Firedancer with Agave consensus
- `firedancer-jito` — Firedancer with Jito consensus (default for new deployments)

### Step 2.5: CLI Build Check
After the user selects a `validator_type`, verify the corresponding CLI binary is installed on the target server:
- `agave` → check `agave-validator --version`
- `jito` / `jito-bam` → check `agave-validator --version` (should show Jito build tag)
- `firedancer-*` → check `fdctl version`

If the CLI is missing or mismatched, run the appropriate build playbook **before** proceeding:
```bash
# Example: install Jito build for testnet
ansible-playbook -i inventory.yml testnet-validator/install_jito.yml -e '{"solana_version":"v3.1.8-jito"}'
```
⚠️ Build takes 30–60 minutes (Rust source compilation).

### Step 3: Versions
- `solana_version` — Solana version (required). For Jito builds, use `v3.1.8-jito` format. Single variable for all solv-based types.
- `firedancer_version` — **Required** if validator_type contains `firedancer`

### Step 4: Keys
Ask if user has existing keys or needs to generate:
- `identity_account` — Validator identity pubkey (required)
- `vote_account` — Vote account pubkey (required)
- If generating: use `solana-keygen new` on the target server

### Step 5: Snapshot
- `snapshot_url` — Snapshot download URL
  - For ERPC nodes: auto-detected via `checkOwnServer` → nearest snapshot node
  - For external nodes: ask user to provide URL, or use `snapshot_finder` playbook
  - **Cannot be empty for init** — init.yml includes snapshot download step
  - Alternatively, run `run_snapshot_finder.yml` first to find the best snapshot

### Step 6: Validator Config
- `commission_bps` — Commission in basis points (default: `0`)
- `dynamic_port_range` — Port range (default: `8000-8025`)
- `limit_ledger_size` — Ledger size limit (default: `200000000`)

### Step 7: Network Security
- `allowed_ssh_ips` — List of IPs allowed SSH access (strongly recommended)
- `allowed_ips` — List of IPs for additional firewall rules (optional)

### Step 8: Jito-specific (if validator_type is jito/jito-bam)
- `block_engine_url` — Jito block engine URL (auto-select by region)
- `shred_receiver_address` — Jito shred receiver (auto-select by region)

**Jito Region Defaults:**
| Region | block_engine_url | shred_receiver_address |
|---|---|---|
| Frankfurt/EU | `https://frankfurt.mainnet.block-engine.jito.wtf` | `64.130.50.14:1002` |
| Amsterdam/EU | `https://amsterdam.mainnet.block-engine.jito.wtf` | `74.118.140.240:1002` |
| NY/US-East | `https://ny.mainnet.block-engine.jito.wtf` | `141.98.216.96:1002` |
| Tokyo/Asia | `https://tokyo.mainnet.block-engine.jito.wtf` | `202.8.9.160:1002` |

### Step 9: Testnet-specific (if network is testnet)
- `expected_shred_version` — Epoch-dependent (check Solana docs, required)
- `expected_bank_hash` — Optional, epoch-dependent
- `wait_for_supermajority` — Optional, epoch-dependent

### Step 10: Generate Inventory & Deploy
1. Generate `inventory.yml` from collected variables
2. Show the user the generated inventory for confirmation
3. Offer `--check` (dry-run) first:
   ```bash
   ansible-playbook -i inventory.yml {net}-validator/init.yml -e '{...}' --check
   ```
4. On confirmation, run:
   ```bash
   ansible-playbook -i inventory.yml {net}-validator/init.yml -e '{...}'
   ```

### Playbook Execution Directory

All playbook paths are relative to the skill's `ansible/` directory.
Run commands from the skill root, or use absolute paths:
```bash
cd /path/to/slv-validator/ansible/
ansible-playbook -i /path/to/inventory.yml mainnet-validator/init.yml -e '{...}'
```

## Validator Health Check & Slot Sync Monitoring

After restarting or deploying a validator, monitor startup completion:

### Detection Logic

1. **Local RPC Response Check** (every 30 seconds):
   ```bash
   curl -s http://localhost:8899 -X POST -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","id":1,"method":"getSlot"}'
   ```
   - No response → still loading ledger, retry

2. **Gossip Connection Check** (after RPC responds):
   ```bash
   curl -s http://localhost:8899 -X POST -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","id":1,"method":"getClusterNodes"}' | jq '.result | length'
   ```
   - Result > 0 → gossip network connected
   - Result = 0 or error → not yet connected, retry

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
   - Slot difference < 100 AND `/health` returns `ok` AND gossip peers > 0 → ✅ **Complete**
   - 45 minute timeout → ⚠️ **Error / Manual intervention needed**

5. **Health Endpoint**:
   ```bash
   curl -s http://localhost:8899/health
   # Returns "ok" when healthy
   ```

### Optional: ERPC API Key

For full slot sync monitoring, an ERPC API key can be configured as `reference_rpc_url`.
ERPC API keys are free to obtain at https://erpc.global — **recommended for full monitoring**.

Without an API key, health check falls back to local `/health` endpoint and gossip check only.

## Safety Rules

- **NEVER run playbooks without user confirmation**
- **NEVER store or log private keys**
- **NEVER modify validator identity without explicit approval**
- **Always use `--check` (dry-run) first when the user is uncertain**
- **For zero-downtime migration**: Confirm both source and target hosts before proceeding

## ⚠️ OSS Security

This is an open-source skill.
- Do not include any internal API endpoints, hostnames, or credentials
- Do not hardcode IP addresses of private infrastructure
- Only publicly documented endpoints may be referenced

### README.md

# SLV Validator Skill

Deploy and manage Solana validators (mainnet & testnet) with AI-powered interactive guidance.

## What This Does

This skill gives an AI agent the knowledge and tools to:
- **Deploy** new Solana validators with guided setup
- **Manage** validator lifecycle — start, stop, restart, update
- **Build** Solana from source (Agave, Jito, Firedancer)
- **Migrate** validators with zero-downtime identity switching
- **Configure** firewall, systemd services, and log rotation

Supported validator types: `jito`, `jito-bam`, `agave`, `firedancer-agave`, `firedancer-jito`

## Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| `ansible-core` | >= 2.15 | `pip install ansible-core` |
| SSH access | — | Key-based auth to target server |
| `solana-cli` | Latest | Only for keygen (`solana-keygen new`) |

## Quick Start

### With OpenClaw
```bash
# Install the skill
openclaw skill install slv-validator

# Then just talk to your agent:
# "Deploy a mainnet Jito validator on 203.0.113.10"
```

### Manual Usage
```bash
# 1. Create inventory from examples/inventory.yml
cp examples/inventory.yml my-inventory.yml
# Edit with your server details

# 2. Deploy
cd ansible/
ansible-playbook -i ../my-inventory.yml mainnet-validator/init.yml \
  -e '{"validator_type":"jito","solana_version":"3.1.8"}'
```

## Contents

```
SKILL.md              — AI-readable playbook knowledge + deployment flow
AGENT.md              — Agent persona and behavior rules
README.md             — This file (human-readable)
examples/
  inventory.yml       — Sample Ansible inventory
ansible/
  mainnet-validator/  — Mainnet playbooks
  testnet-validator/  — Testnet playbooks
  cmn/                — Shared playbooks
jinja/
  mainnet-validator/  — Mainnet config templates
  testnet-validator/  — Testnet config templates
```

## ERPC Snapshot Network

Servers purchased through [erpc.global](https://erpc.global/en/) automatically get access to ERPC's dedicated snapshot download endpoints — 7 global regions with optimized internal routing for dramatically faster bootstrap times and lower bandwidth costs.

## License

Apache-2.0 — See [ValidatorsDAO/slv](https://github.com/ValidatorsDAO/slv)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "poppin-fumi",
  "slug": "slv-validator",
  "displayName": "Slv Validator",
  "latest": {
    "version": "0.10.2",
    "publishedAt": 1771951472385,
    "commit": "https://github.com/openclaw/skills/commit/6a45a6ba2fea5f6c9b5a35d06b7375fdde122f74"
  },
  "history": []
}
```

### examples/inventory.yml

```yaml
# SLV Validator — Example Inventory
#
# This inventory file is generated by the agent during interactive init.
# All variables can also be passed via ansible-playbook -e (extra_vars).
#
# Usage:
#   ansible-playbook -i inventory.yml mainnet-validator/init.yml
#
# Or with extra_vars override:
#   ansible-playbook -i inventory.yml mainnet-validator/init.yml \
#     -e '{"solana_version":"3.1.8","validator_type":"jito"}'

all:
  hosts:
    validator-1:
      ansible_host: "<server-ip>"
      ansible_user: "solv"
      ansible_ssh_private_key_file: "~/.ssh/id_rsa"

  vars:
    # --- Validator Type ---
    # Options: jito, jito-bam, agave, firedancer-agave, firedancer-jito
    validator_type: "jito"

    # --- Versions ---
    solana_version: "3.1.8"
    # jito_version: "3.1.8"           # Required for jito/jito-bam
    # firedancer_version: "0.305.20104" # Required for firedancer types

    # --- Identity ---
    identity_account: "<validator-identity-pubkey>"
    vote_account: "<vote-account-pubkey>"

    # --- Snapshot ---
    # Auto-detected for ERPC nodes; otherwise provide manually
    snapshot_url: ""

    # --- Commission ---
    commission_bps: 0

    # --- Network ---
    dynamic_port_range: "8000-8025"
    limit_ledger_size: 200000000

    # --- Jito (mainnet only, when validator_type is jito/jito-bam) ---
    # block_engine_url: "https://frankfurt.mainnet.block-engine.jito.wtf"
    # shred_receiver_address: "64.130.50.14:1002"

    # --- Testnet Only (epoch-dependent, check Solana docs) ---
    # expected_shred_version: ""
    # expected_bank_hash: ""
    # wait_for_supermajority: ""
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh — Auto-install prerequisites for the SLV Validator skill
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
echo " SLV Validator — Prerequisite Setup"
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
echo "   2. Ask your AI agent: \"Deploy a mainnet validator on <server-ip>\""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

