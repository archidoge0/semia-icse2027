---
name: 0g-compute
description: "Use cheap, TEE-verified AI models from the 0G Compute Network as OpenClaw providers. Discover available models and compare pricing vs OpenRouter, verify provider integrity via hardware attestation (Intel TDX), manage your 0G wallet and sub-accounts, and configure models in OpenClaw with one workflow. Supports DeepSeek, GLM-5, Qwen, and other models available on the 0G marketplace."
---

# 0G Compute Network

Interface with the 0G Compute Network — a decentralized AI inference marketplace with TEE-verified model integrity.

## Prerequisites

- `0g-compute-cli` installed: `npm i -g @0glabs/0g-compute-cli`
- Wallet funded with 0G tokens
- Logged in: `0g-compute-cli login --private-key <key>`
- Network configured: `0g-compute-cli setup-network`

## Core Workflows

### 1. Discover Models

```bash
# List all providers with models, prices, verifiability
0g-compute-cli inference list-providers

# Detailed view with health/uptime metrics
0g-compute-cli inference list-providers-detail

# Include providers without valid TEE signer
0g-compute-cli inference list-providers --include-invalid
```

Filter output by model name, price, health status, and TeeML support (models running in Trusted Execution Environment).

### 2. Verify Provider Integrity

**Always verify before trusting a new provider.** TEE verification ensures the model runs in a secure enclave with hardware-attested integrity.

```bash
# Full TEE attestation check
0g-compute-cli inference verify --provider <address>

# Download raw attestation data
0g-compute-cli inference download-report --provider <address> --output report.json
```

The verify command checks:
- TEE signer address matches contract
- Docker Compose hash integrity
- DStack TEE (Intel TDX) attestation

### 3. Wallet & Balance

```bash
# Account overview
0g-compute-cli get-account

# Per-provider sub-account balance
0g-compute-cli get-sub-account --provider <address> --service inference

# Fund operations
0g-compute-cli deposit --amount <0G>                          # To main account
0g-compute-cli transfer-fund --provider <addr> --amount <0G> --service inference  # To sub-account
0g-compute-cli retrieve-fund --service inference              # From sub-accounts
0g-compute-cli refund --amount <0G>                           # Withdraw to wallet
```

**Important**: Inference calls fail if sub-account balance is depleted. Monitor balances regularly.

### 4. Configure OpenClaw Provider

Get API key from a verified provider (interactive — prompts for expiration):
```bash
0g-compute-cli inference get-secret --provider <address>
```

Add to `openclaw.json`:
```json
"providers": {
  "0g-<model-name>": {
    "baseUrl": "<provider-url>/v1/proxy",
    "apiKey": "<secret>",
    "api": "openai-completions",
    "models": [{ "id": "<model-id>", "name": "<display-name>" }]
  }
}
```

Register in `agents.defaults.models` with an alias. Set `cost: 0` since billing is on-chain.

**See [references/openclaw-config.md](references/openclaw-config.md) for complete setup guide.**

### 5. Price Comparison (0G vs OpenRouter)

Compare 0G pricing against OpenRouter for the same models:

```bash
scripts/0g-price-compare.sh
```

No API keys needed — uses public endpoints:
- CoinGecko for 0G token → USD price
- OpenRouter `/api/v1/models` for model pricing
- 0G CLI for provider pricing

Shows side-by-side USD/1M tokens with savings percentage. Set `OG_TOKEN_PRICE_USD` env var to override CoinGecko price.

### 6. Status Check

```bash
# Login status & wallet
0g-compute-cli status

# Current network (mainnet/testnet)
0g-compute-cli show-network
```

## Safety Guidelines

- Always run `inference verify` on new providers before use
- Check provider health/uptime before relying on them
- Monitor sub-account balances — depleted funds cause inference failures
- Private key stored in `~/.0g-compute-cli/config.json` — never expose this file

## Reference Documentation

- **[CLI Reference](references/cli-reference.md)** — Complete command reference with all flags and examples
- **[OpenClaw Config](references/openclaw-config.md)** — Step-by-step provider setup guide

## [Additional Markdown]

### references/cli-reference.md

# 0G Compute CLI Reference

Complete command reference for `0g-compute-cli`. Organized by category.

## Table of Contents

- [Account Management](#account-management)
- [Inference Operations](#inference-operations)
- [Network & Auth](#network--auth)
- [Helper Scripts](#helper-scripts)

---

## Account Management

### get-account

Show account balance overview.

```bash
0g-compute-cli get-account
```

**Output:**
```
Total Balance: 100.0 0G
Locked Balance: 0.0 0G
Available Balance: 100.0 0G
```

### get-sub-account

Check balance for a specific provider sub-account.

```bash
0g-compute-cli get-sub-account --provider <address> --service inference
```

| Flag | Description |
|------|-------------|
| `--provider` | Provider wallet address |
| `--service` | Service type (typically `inference`) |

**Output:**
```
Sub-account balance: 10.0 0G
```

### deposit

Deposit 0G tokens to your main account from wallet.

```bash
0g-compute-cli deposit --amount <0G>
```

| Flag | Description |
|------|-------------|
| `--amount` | Amount in 0G tokens |

**Example:**
```bash
0g-compute-cli deposit --amount 50
```

### transfer-fund

Transfer funds from main account to a provider sub-account.

```bash
0g-compute-cli transfer-fund --provider <address> --amount <0G> --service inference
```

| Flag | Description |
|------|-------------|
| `--provider` | Provider wallet address |
| `--amount` | Amount in 0G tokens |
| `--service` | Service type (typically `inference`) |

**Example:**
```bash
0g-compute-cli transfer-fund --provider 0x1234... --amount 10 --service inference
```

### retrieve-fund

Retrieve funds from sub-accounts back to main account.

```bash
0g-compute-cli retrieve-fund --service inference
```

| Flag | Description |
|------|-------------|
| `--service` | Service type (typically `inference`) |

### refund

Withdraw from main account back to wallet.

```bash
0g-compute-cli refund --amount <0G>
```

| Flag | Description |
|------|-------------|
| `--amount` | Amount in 0G tokens |

---

## Inference Operations

### list-providers

List all available providers with models, prices, and verifiability status.

```bash
0g-compute-cli inference list-providers [options]
```

| Flag | Description |
|------|-------------|
| `--include-invalid` | Include providers without valid TEE signer |

**Output:**
```
Provider: 0x1234...
  Model: llama-3-70b
  Price: 0.001 0G/token
  Verifiable: Yes
  TEE Signer: 0x5678...
```

### list-providers-detail

List providers with additional health and uptime metrics.

```bash
0g-compute-cli inference list-providers-detail [options]
```

| Flag | Description |
|------|-------------|
| `--include-invalid` | Include providers without valid TEE signer |

**Output:**
```
Provider: 0x1234...
  Model: llama-3-70b
  Price: 0.001 0G/token
  Health: Healthy
  Uptime: 99.5%
  Verifiable: Yes
```

### verify

Perform full TEE attestation verification on a provider.

```bash
0g-compute-cli inference verify --provider <address>
```

| Flag | Description |
|------|-------------|
| `--provider` | Provider wallet address |

**Output:**
```
Verifying provider 0x1234...
✓ TEE signer address matches contract
✓ Docker Compose hash verified
✓ DStack TEE attestation passed
Provider verified successfully
```

**Verification checks:**
1. TEE signer address matches on-chain registration
2. Docker Compose hash integrity
3. DStack TEE (Intel TDX) hardware attestation

### download-report

Download raw attestation data from a provider.

```bash
0g-compute-cli inference download-report --provider <address> --output <file>
```

| Flag | Description |
|------|-------------|
| `--provider` | Provider wallet address |
| `--output` | Output file path (JSON format) |

**Example:**
```bash
0g-compute-cli inference download-report --provider 0x1234... --output report.json
```

### get-secret

Retrieve API key/secret for a provider.

```bash
0g-compute-cli inference get-secret --provider <address>
```

| Flag | Description |
|------|-------------|
| `--provider` | Provider wallet address |

**Output:**
```
API Secret: sk-abc123...
```

Use this secret as the `apiKey` when configuring OpenClaw providers.

---

## Network & Auth

### login

Authenticate with a private key.

```bash
0g-compute-cli login --private-key <key>
```

| Flag | Description |
|------|-------------|
| `--private-key` | Wallet private key |

**Important:** The private key is stored in `~/.0g-compute-cli/config.json`. Never expose this file.

### status

Show login status and wallet address.

```bash
0g-compute-cli status
```

**Output:**
```
Logged in: Yes
Wallet Address: 0xabcd...
```

### setup-network

Configure network connection (mainnet or testnet).

```bash
0g-compute-cli setup-network
```

Interactive prompt to select network and RPC endpoint.

### show-network

Display current network configuration.

```bash
0g-compute-cli show-network
```

**Output:**
```
Network: mainnet
RPC Endpoint: https://rpc.0g.ai
```

---

## Scripts

### 0g-price-compare.sh

Compare 0G pricing vs OpenRouter. Requires `python3` and internet access. No API keys needed.

```bash
scripts/0g-price-compare.sh
```

Set `OG_TOKEN_PRICE_USD` env var to override CoinGecko if rate-limited.

---

## Notes

- All monetary values are in 0G tokens
- Provider addresses are Ethereum-style addresses (0x...)
- Sub-account balances are provider-specific; funds must be transferred before use
- TEE verification is critical for ensuring model integrity — always verify new providers

### references/openclaw-config.md

# Configuring OpenClaw for 0G Compute Network

Step-by-step guide to add 0G providers to your OpenClaw configuration.

## Overview

0G providers use OpenAI-compatible APIs. Configure them as `openai-completions` providers with:
- The provider's proxy URL
- An API key obtained via the CLI
- Zero cost (billing happens on-chain)

## Step 1: Choose a Provider

List available providers:

```bash
0g-compute-cli inference list-providers-detail
```

Select based on:
- Model availability (e.g., `llama-3-70b`, `glm-4`)
- Price per token
- Health status
- TEE verifiability

## Step 2: Verify Provider Integrity

**Critical step** — verify TEE attestation before use:

```bash
0g-compute-cli inference verify --provider <provider-address>
```

All checks must pass:
- TEE signer address matches contract
- Docker Compose hash verified
- DStack TEE attestation passed

## Step 3: Fund Sub-Account

Transfer funds to the provider's sub-account:

```bash
# Check main account balance first
0g-compute-cli get-account

# Transfer to provider sub-account
0g-compute-cli transfer-fund --provider <address> --amount <0G> --service inference
```

Note: Inference calls will fail if sub-account balance is depleted.

## Step 4: Get API Key

Retrieve the provider's API secret:

```bash
0g-compute-cli inference get-secret --provider <address>
```

Save this secret — it will be your `apiKey`.

## Step 5: Add to OpenClaw Config

Edit your `openclaw.json` file. Add a new provider under `models.providers`:

```json
{
  "models": {
    "providers": {
      "0g-llama3-70b": {
        "baseUrl": "https://provider-url.example.com/v1/proxy",
        "apiKey": "<your-api-secret>",
        "api": "openai-completions",
        "models": [
          {
            "id": "llama-3-70b",
            "name": "Llama 3 70B (0G)"
          }
        ]
      }
    }
  }
}
```

### Configuration Fields

| Field | Value |
|-------|-------|
| `baseUrl` | Provider URL + `/v1/proxy` (from provider listing) |
| `apiKey` | Secret from `get-secret` command |
| `api` | Always `openai-completions` for 0G providers |
| `models[].id` | Model identifier from provider listing |
| `models[].name` | Display name for OpenClaw UI/logs |

### Cost Configuration

0G providers bill on-chain, not through OpenClaw. Set per-model cost to 0:

```json
{
  "models": [{
    "id": "llama-3-70b",
    "name": "Llama 3 70B (0G)",
    "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
  }]
}
```

## Step 6: Register Model Alias

Add the model to `agents.defaults.models` for easy reference. The key format is `<provider-name>/<model-id>`:

```json
{
  "agents": {
    "defaults": {
      "models": {
        "0g-llama3-70b/llama-3-70b": {
          "alias": "llama3-0g"
        }
      }
    }
  }
}
```

Now you can reference the model by alias `llama3-0g` in sub-agent configurations or session overrides.

## Step 7: Test the Configuration

Restart OpenClaw to load the new config, then test by spawning a sub-agent on the new model:

```bash
openclaw gateway restart
```

From a session, use the model alias to verify it works (e.g. spawn a sub-agent with `model: "llama3-0g"`).

## Multiple 0G Providers

To use multiple 0G providers, repeat the process with different names:

```json
{
  "providers": {
    "0g-llama3-70b": { ... },
    "0g-glm4": {
      "baseUrl": "https://glm4-provider.example.com/v1/proxy",
      "apiKey": "<glm4-secret>",
      "api": "openai-completions",
      "models": [{ "id": "glm-4", "name": "GLM-4 (0G)" }]
    }
  }
}
```

## Sub-Agent Routing

0G models are cost-effective for mechanical tasks. Configure sub-agents to use 0G providers:

```json
{
  "agents": {
    "subagents": {
      "summarizer": {
        "model": "llama3-0g",
        "systemPrompt": "You are a concise summarizer..."
      }
    }
  }
}
```

## Troubleshooting

### Inference Fails with Balance Error

Sub-account depleted. Fund it:

```bash
0g-compute-cli transfer-fund --provider <address> --amount <0G> --service inference
```

### TEE Verification Fails

Provider may be compromised or misconfigured. Do not use. Try a different provider.

### Invalid API Key

Re-retrieve the secret:

```bash
0g-compute-cli inference get-secret --provider <address>
```

Update `openclaw.json` with the new key.

### Network Errors

Check your network configuration:

```bash
0g-compute-cli show-network
```

Ensure you're on the correct network (mainnet/testnet) matching the provider.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "in-liberty420",
  "slug": "0g-compute",
  "displayName": "0G Compute",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771257351575,
    "commit": "https://github.com/openclaw/skills/commit/41213fdccf17b2402d9263444355040a0ffc495f"
  },
  "history": []
}
```

### scripts/0g-price-compare.sh

```shell
#!/bin/bash
# 0G vs OpenRouter Price Comparison
# No API keys required — uses public endpoints only.
set -e

OG_DATA=$(mktemp)
OR_DATA=$(mktemp)
trap 'rm -f "$OG_DATA" "$OR_DATA"' EXIT

echo -e "\033[1m0G vs OpenRouter Price Comparison\033[0m"
echo ""

# 1. 0G token price (CoinGecko ID: zero-gravity)
echo -e "\033[2mFetching 0G token price...\033[0m"
OG_USD=$(curl -sf 'https://api.coingecko.com/api/v3/simple/price?ids=zero-gravity&vs_currencies=usd' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['zero-gravity']['usd'])" 2>/dev/null || echo "")

if [ -z "$OG_USD" ]; then
    OG_USD="${OG_TOKEN_PRICE_USD:-}"
    if [ -z "$OG_USD" ]; then
        echo -e "\033[0;31m✗ Could not fetch 0G price. Set OG_TOKEN_PRICE_USD env var.\033[0m"
        exit 1
    fi
fi
echo -e "  0G = \033[0;32m\$${OG_USD}\033[0m"

# 2. 0G providers
echo -e "\033[2mFetching 0G providers...\033[0m"
0g-compute-cli inference list-providers 2>&1 | sed 's/\x1b\[[0-9;]*m//g' > "$OG_DATA"

# 3. OpenRouter models
echo -e "\033[2mFetching OpenRouter models...\033[0m"
curl -sf 'https://openrouter.ai/api/v1/models' > "$OR_DATA"
echo ""

# 4. Compare
python3 - "$OG_DATA" "$OR_DATA" "$OG_USD" << 'PYEOF'
import sys, json, re

og_file, or_file, og_usd = sys.argv[1], sys.argv[2], float(sys.argv[3])

# Parse 0G CLI two-column table: "│ Label │ Value │"
with open(og_file) as f:
    raw = f.read()

providers = []
cur = {}
for line in raw.split('\n'):
    parts = [p.strip() for p in line.split('│') if p.strip()]
    if len(parts) != 2:
        continue
    label, value = parts[0], parts[1]
    
    if re.match(r'Provider \d+', label):
        if cur.get('model'):
            providers.append(cur)
        cur = {'addr': value.strip()}
    elif label == 'Model':
        cur['model'] = value.strip()
    elif 'Input Price Per Token' in label:
        cur['in_price'] = float(value.strip())
    elif 'Output Price Per Token' in label:
        cur['out_price'] = float(value.strip())
    elif 'Price Per Image' in label:
        cur['img_price'] = float(value.strip())
        cur['in_price'] = 0
        cur['out_price'] = 0
    elif label == 'Verifiability':
        cur['tee'] = value.strip()

if cur.get('model'):
    providers.append(cur)

# Parse OpenRouter
with open(or_file) as f:
    or_data = json.load(f)

or_map = {}
for m in or_data.get('data', []):
    mid = m['id'].lower()
    p = m.get('pricing', {})
    or_map[mid] = {
        'id': m['id'],
        'in': float(p.get('prompt', '0')),
        'out': float(p.get('completion', '0')),
    }

def match_or(model):
    ml = model.lower()
    if ml in or_map: return or_map[ml]
    base = ml.split('/')[-1] if '/' in ml else ml
    base_clean = re.sub(r'[-_](fp\d+|int\d+|awq|gptq)$', '', base)
    for k, v in or_map.items():
        kb = re.sub(r'[-_](fp\d+|int\d+|awq|gptq)$', '', k.split('/')[-1])
        if base_clean == kb: return v
    for k, v in or_map.items():
        kb = k.split('/')[-1]
        if base_clean in kb or kb in base_clean: return v
    return None

G = '\033[0;32m'; R = '\033[0;31m'; D = '\033[2m'; N = '\033[0m'; Y = '\033[1;33m'

print(f"{'Model':<38} {'0G $/1M in':>12} {'0G $/1M out':>13} {'OR $/1M in':>12} {'OR $/1M out':>13} {'Savings':>9}")
print('─' * 103)

for p in providers:
    m = p.get('model', '?')
    inp = p.get('in_price', 0)
    out = p.get('out_price', 0)
    
    og_in = inp * og_usd * 1_000_000
    og_out = out * og_usd * 1_000_000
    
    orr = match_or(m)
    if orr:
        or_in = orr['in'] * 1_000_000
        or_out = orr['out'] * 1_000_000
        total_og = og_in + og_out
        total_or = or_in + or_out
        if total_or > 0:
            sav = ((total_or - total_og) / total_or) * 100
            sc = G if sav > 0 else R
            sav_s = f"{sc}{sav:+.1f}%{N}"
        else:
            sav_s = "N/A"
        print(f"{m:<38} ${og_in:>10.4f} ${og_out:>10.4f} ${or_in:>10.4f} ${or_out:>10.4f}  {sav_s}")
        print(f"{D}{'':38} matched: {orr['id']}{N}")
    else:
        print(f"{m:<38} ${og_in:>10.4f} ${og_out:>10.4f}  {Y}{'no match':>24}{N}")

print()
print(f"{D}0G = ${og_usd} USD | All prices USD/1M tokens | + savings = 0G cheaper{N}")
PYEOF
```

