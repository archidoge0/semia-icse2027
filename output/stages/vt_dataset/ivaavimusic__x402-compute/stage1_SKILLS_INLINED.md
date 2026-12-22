---
name: x402-compute
version: 1.0.7
description: |
  This skill should be used when the user asks to "provision GPU instance",
  "spin up a cloud server", "list compute plans", "browse GPU pricing",
  "extend compute instance", "destroy server instance", "check instance status",
  "list my instances", or manage x402 Singularity Compute / x402Compute
  infrastructure. Handles GPU and VPS provisioning with USDC payment on Base
  or Solana networks via the x402 payment protocol.
homepage: https://studio.x402layer.cc/docs/agentic-access/x402-compute
metadata:
  clawdbot:
    emoji: "🖥️"
    homepage: https://compute.x402layer.cc
    os:
      - linux
      - darwin
    requires:
      bins:
        - python3
      env:
        # Option A — Base/EVM payments (provide these OR Option B, not both)
        - PRIVATE_KEY        # EVM private key for signing payments (0x...)
        - WALLET_ADDRESS     # EVM wallet address (0x...)
        # Option B — Solana payments (alternative to Option A)
        - SOLANA_SECRET_KEY        # Solana signer key (base58 or JSON byte array)
        - SOLANA_WALLET_ADDRESS    # Solana public address
        # Optional — preferred for routine management without exposing private keys
        - COMPUTE_API_KEY   # Reusable API key (create once via create_api_key.py)
    credentials:
      primary: COMPUTE_API_KEY   # Recommended: use API key for management over raw private keys
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - WebFetch
---


# x402 Singularity Compute

Provision and manage GPU/VPS instances paid with USDC via the x402 payment protocol.

**Base URL:** `https://compute.x402layer.cc`
**Networks:** Base (EVM) • Solana
**Currency:** USDC
**Protocol:** HTTP 402 Payment Required

**Access Note:** Preferred access is SSH public key. If no SSH key is provided, a one-time password fallback can be fetched once via API.

---

## Quick Start

### 1. Install Dependencies
```bash
pip install -r {baseDir}/requirements.txt
```

### 2. Set Up Wallet

#### Option A: Base (EVM) Private Key
```bash
export PRIVATE_KEY="0x..."
export WALLET_ADDRESS="0x..."
```

#### Option B: Solana Private Key
```bash
export SOLANA_SECRET_KEY="base58-or-json-array"
export SOLANA_WALLET_ADDRESS="YourSolanaAddress"
export COMPUTE_AUTH_CHAIN="solana"
```

Create `COMPUTE_API_KEY` (optional) for management endpoints:
```bash
python {baseDir}/scripts/create_api_key.py --label "my-agent"
```

---

## ⚠️ Security Notice

> **IMPORTANT**: This skill handles private keys for signing blockchain transactions.
>
> - **Never use your primary custody wallet** - Create a dedicated wallet with limited funds
> - **Private keys are used locally only** - They sign transactions locally and are never transmitted
> - **For testing**: Use a throwaway wallet with minimal USDC

---

## Scripts Overview

| Script | Purpose |
|--------|---------|
| `browse_plans.py` | List available GPU/VPS plans with pricing |
| `browse_regions.py` | List deployment regions |
| `provision.py` | Provision a new instance (x402 payment, `--months` or `--days`) |
| `create_api_key.py` | Create an API key for agent access (optional) |
| `list_instances.py` | List your active instances |
| `instance_details.py` | Get details for a specific instance |
| `get_one_time_password.py` | Retrieve one-time root password fallback |
| `extend_instance.py` | Extend instance lifetime (x402 payment) |
| `destroy_instance.py` | Destroy an instance |
| `solana_signing.py` | Internal helper for Solana x402 payment signing |

---

## Instance Lifecycle

```
Browse Plans → Provision (pay USDC) → Active → Extend / Destroy → Expired
```

Instances expire after their prepaid duration. Extend before expiry to keep them running.

---

## Workflows

### A. Browse and Provision

```bash
# List GPU plans
python {baseDir}/scripts/browse_plans.py

# Filter by type (gpu/vps/high-performance)
python {baseDir}/scripts/browse_plans.py --type vcg

# Check available regions
python {baseDir}/scripts/browse_regions.py

# Generate a dedicated SSH key once (recommended for agents)
ssh-keygen -t ed25519 -N "" -f ~/.ssh/x402_compute

# Provision an instance for 1 month (triggers x402 payment)
python {baseDir}/scripts/provision.py vcg-a100-1c-2g-6gb lax --months 1 --label "my-gpu" --ssh-key-file ~/.ssh/x402_compute.pub

# Provision a daily instance (cheaper, use-and-throw)
python {baseDir}/scripts/provision.py vc2-1c-1gb ewr --days 1 --label "test-daily" --ssh-key-file ~/.ssh/x402_compute.pub

# Provision for 3 days
python {baseDir}/scripts/provision.py vc2-1c-1gb ewr --days 3 --label "short-task" --ssh-key-file ~/.ssh/x402_compute.pub

# Provision on Solana
python {baseDir}/scripts/provision.py vc2-1c-1gb ewr --months 1 --label "my-sol-vps" --network solana --ssh-key-file ~/.ssh/x402_compute.pub

# ⚠️ After provisioning, wait 2-3 minutes for Vultr to complete setup
# Then fetch your instance details (IP, status):
python {baseDir}/scripts/instance_details.py <instance_id>
```

### B. Manage Instances

```bash
# Optional: create a reusable API key (avoids message signing each request)
python {baseDir}/scripts/create_api_key.py --label "my-agent"

# List all your instances
python {baseDir}/scripts/list_instances.py

# Get details for one instance
python {baseDir}/scripts/instance_details.py <instance_id>

# Optional fallback if no SSH key was provided during provisioning
python {baseDir}/scripts/get_one_time_password.py <instance_id>

# Extend by 1 day
python {baseDir}/scripts/extend_instance.py <instance_id> --hours 24

# Extend by 1 month
python {baseDir}/scripts/extend_instance.py <instance_id> --hours 720

# Extend on Solana
python {baseDir}/scripts/extend_instance.py <instance_id> --hours 720 --network solana

# Destroy
python {baseDir}/scripts/destroy_instance.py <instance_id>
```

---

## x402 Payment Flow

1. Request provision/extend → server returns `HTTP 402` with payment requirements
2. Script signs payment locally:
   - Base: USDC `TransferWithAuthorization` (EIP-712)
   - Solana: signed SPL transfer transaction payload
3. Script resends request with `X-Payment` header containing signed payload
4. Server verifies payment, settles on-chain, provisions/extends instance

For Solana, transient facilitator failures can happen. Retry once or twice if you get a temporary 5xx verify error.

---

## Plan Types

| Type | Plan Prefix | Description |
|------|-------------|-------------|
| GPU | `vcg-*` | GPU-accelerated (A100, H100, etc.) |
| VPS | `vc2-*` | Standard cloud compute |
| High-Perf | `vhp-*` | High-performance dedicated |
| Dedicated | `vdc-*` | Dedicated bare-metal |

---

## Environment Reference

| Variable | Required For | Description |
|----------|--------------|-------------|
| `PRIVATE_KEY` | Base payments | EVM private key (0x...) |
| `WALLET_ADDRESS` | Base mode | Base wallet address (0x...) |
| `SOLANA_SECRET_KEY` | Solana mode | Solana signer key (base58 or JSON byte array) |
| `SOLANA_WALLET_ADDRESS` | Solana mode | Solana wallet address (optional if derivable from secret) |
| `COMPUTE_AUTH_CHAIN` | Solana/base auth override | `base` or `solana` |
| `COMPUTE_API_KEY` | Optional | Reusable API key for compute management endpoints |

---

## API Reference

For full endpoint details, see [references/api-reference.md](references/api-reference.md).

---

## Resources

- 📖 **Documentation:** [studio.x402layer.cc/docs/agentic-access/x402-compute](https://studio.x402layer.cc/docs/agentic-access/x402-compute)
- 🖥️ **Compute Dashboard:** [compute.x402layer.cc](https://compute.x402layer.cc)
- 🌐 **x402 Studio:** [studio.x402layer.cc](https://studio.x402layer.cc)

## [Additional Markdown]

### references/api-reference.md

# x402Compute API Reference

Base URL: `https://compute.x402layer.cc`

## Endpoints

### Authentication (Required for management endpoints)

All **instance management** endpoints require authentication. Provision/extend accept x402 payment without compute auth headers. Choose one for management:

- **Signature Auth (wallet signing)**  
  Required headers:
  - `X-Auth-Address`: wallet address
  - `X-Auth-Chain`: `base` or `solana`
  - `X-Auth-Signature`: signature over the request
  - `X-Auth-Timestamp`: epoch millis
  - `X-Auth-Nonce`: unique nonce
  - `X-Auth-Sig-Encoding`: `hex` (Base) or `base64` (Solana)

- **API Key Auth (agent access)**
  Required header:
  - `X-API-Key`: compute API key (create via `POST /compute/api-keys`)

### GET /compute/plans

List available compute plans with pricing.

**Query Parameters:**
- `type` (optional): Filter by plan type — `vps`, `vhp`, `vdc`, `vcg` (GPU)

**Response:**
```json
{
  "plans": [
    {
      "id": "vcg-a100-1c-2g-6gb",
      "vcpu_count": 12,
      "ram": 120832,
      "disk": 1600,
      "bandwidth": 10240,
      "monthly_cost": 90,
      "type": "GPU",
      "gpu_vram_gb": 80,
      "gpu_type": "NVIDIA A100",
      "locations": ["lax", "ewr", "ord"]
    }
  ],
  "count": 1
}
```

Prices include the platform markup and are in USD. Plans now include `our_daily` pricing (hourly × 24). The x402 payment amount is calculated from the hourly rate times `prepaid_hours`, converted to USDC atomic units (6 decimals).

---

### GET /compute/regions

List available deployment regions.

**Response:**
```json
{
  "regions": [
    {
      "id": "lax",
      "city": "Los Angeles",
      "country": "US",
      "continent": "North America"
    }
  ]
}
```

---

### GET /compute/os

List available operating system images.

**Response:**
```json
{
  "os_options": [
    {
      "id": 2284,
      "name": "Ubuntu 24.04 LTS x64",
      "arch": "x64",
      "family": "ubuntu"
    }
  ]
}
```

---

### POST /compute/provision

Provision a new compute instance. Returns `402 Payment Required` with payment challenge.

**Request Body:**
```json
{
  "plan": "vc2-1c-1gb",
  "region": "ewr",
  "os_id": 2284,
  "label": "my-daily-instance",
  "prepaid_hours": 24,
  "ssh_public_key": "ssh-ed25519 AAAA... user@host",
  "network": "base"
}
```

**Notes:**
- `prepaid_hours` minimum is **24** (1 day). Use `24` for daily, `72` for 3 days, `168` for 1 week, `720` for 1 month, etc.
- Provide `ssh_public_key` to enable SSH access. Passwords are not returned by the API.
- If you do not provide an SSH key, use one-time fallback endpoint `POST /compute/instances/:id/password`.

**Headers:**
- Auth headers (see Authentication above)
- `X-Payment`: Base64-encoded x402 payment payload (after 402 challenge)

**402 Challenge Response:**
```json
{
  "x402Version": 1,
  "accepts": [
    {
      "scheme": "exact",
      "network": "base",
      "maxAmountRequired": "90000000",
      "resource": "https://compute.x402layer.cc/compute/provision",
      "payTo": "0x...",
      "extra": { "name": "USD Coin", "version": "2" }
    }
  ]
}
```

For Solana challenges, `network` may be `solana` (or facilitator-style `solana:*`) and may include `extra.feePayer`.

**Success Response (200):**
```json
{
  "success": true,
  "order": {
    "id": "uuid",
    "vultr_instance_id": "...",
    "plan": "vcg-a100-1c-2g-6gb",
    "region": "lax",
    "status": "active",
    "ip_address": "1.2.3.4",
    "expires_at": "2026-03-17T00:00:00Z"
  },
  "tx_hash": "0x..."
}
```

---

### GET /compute/instances

List your active instances.

**Headers:**
- Auth headers (see Authentication above)

---

### GET /compute/instances/:id

Get details for a specific instance.

**Headers:**
- Auth headers (see Authentication above)

---

### DELETE /compute/instances/:id

Destroy an instance immediately.

**Headers:**
- Auth headers (see Authentication above)

---

### POST /compute/instances/:id/password

Retrieve one-time root password fallback (only if SSH key was not used).

**Headers:**
- Auth headers (see Authentication above)

**Response (200):**
```json
{
  "success": true,
  "access": {
    "method": "one_time_password",
    "username": "root",
    "ip_address": "1.2.3.4",
    "password": "example-password"
  }
}
```

Subsequent calls return `409`.

---

### POST /compute/instances/:id/extend

Extend an instance's lifetime. Returns `402 Payment Required` with payment challenge.

**Request Body:**
```json
{
  "extend_hours": 720,
  "network": "base"
}
```

**Headers:**
- Auth headers (see Authentication above)
- `X-Payment`: Base64-encoded x402 payment payload (after 402 challenge)

---

### POST /compute/api-keys

Create an API key for agent access (signature auth required).

**Request Body:**
```json
{
  "label": "my-agent"
}
```

**Response (201):**
```json
{
  "api_key": "x402c_...",
  "id": "uuid",
  "label": "my-agent",
  "created_at": "2026-02-18T00:00:00Z"
}
```

---

### GET /compute/api-keys

List API keys for your wallet.

**Response:**
```json
{
  "api_keys": [
    {
      "id": "uuid",
      "label": "my-agent",
      "key_last4": "abcd",
      "created_at": "2026-02-18T00:00:00Z",
      "revoked_at": null
    }
  ]
}
```

---

### DELETE /compute/api-keys/:id

Revoke an API key (signature auth required).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivaavimusic",
  "slug": "x402-compute",
  "displayName": "x402 Compute",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1771595637206,
    "commit": "https://github.com/openclaw/skills/commit/7e7d7562aa012098b318b12bf6c891692e520e52"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1771568164816,
      "commit": "https://github.com/openclaw/skills/commit/97339ef249c309d91e2bb74cf7761945d7b82be3"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771448399420,
      "commit": "https://github.com/openclaw/skills/commit/bf044993461c66df1cf45697e8a1fec027c0ae3b"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771417324727,
      "commit": "https://github.com/openclaw/skills/commit/209a0b46186fe18e683d2e97d30db29917c269f9"
    }
  ]
}
```

### requirements.txt

```text
eth-account>=0.8.0
web3>=6.0.0
requests>=2.28.0
python-dotenv>=1.0.0
solders>=0.20.0
```

### scripts/browse_plans.py

```python
#!/usr/bin/env python3
"""
x402Compute — Browse available compute plans.

Lists GPU, VPS, and dedicated plans with pricing.
Usage:
  python browse_plans.py                  # all plans
  python browse_plans.py --type vcg       # GPU plans only
  python browse_plans.py --type vps       # VPS plans only
"""

import argparse
import json
import sys

import requests

BASE_URL = "https://compute.x402layer.cc"


def browse_plans(plan_type: str = None) -> dict:
    """Fetch available compute plans."""
    url = f"{BASE_URL}/compute/plans"
    params = {}
    if plan_type:
        params["type"] = plan_type

    response = requests.get(url, params=params, timeout=30)

    if response.status_code != 200:
        return {"error": f"HTTP {response.status_code}", "response": response.text[:500]}

    data = response.json()
    plans = data.get("plans", [])

    print(f"Found {len(plans)} plan(s)")
    for p in plans:
        monthly = p.get("our_monthly")
        if monthly is None:
            monthly = p.get("monthly_cost", p.get("vultr_monthly", 0))
        gpu_info = f" | GPU: {p.get('gpu_type', 'N/A')} {p.get('gpu_vram_gb', '')}GB" if p.get("gpu_vram_gb") else ""
        print(
            f"  {p['id']:30s}  ${float(monthly):>8.2f}/mo  "
            f"{p['vcpu_count']} vCPU  {p['ram'] // 1024}GB RAM  {p['disk']}GB disk"
            f"{gpu_info}"
        )

    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Browse x402Compute plans")
    parser.add_argument("--type", choices=["vps", "vhp", "vdc", "vcg"], help="Filter by plan type")
    args = parser.parse_args()

    result = browse_plans(plan_type=args.type)
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)
```

### scripts/browse_regions.py

```python
#!/usr/bin/env python3
"""
x402Compute — Browse available deployment regions.

Usage:
  python browse_regions.py
"""

import json
import sys

import requests

BASE_URL = "https://compute.x402layer.cc"


def browse_regions() -> dict:
    """Fetch available deployment regions."""
    response = requests.get(f"{BASE_URL}/compute/regions", timeout=30)

    if response.status_code != 200:
        return {"error": f"HTTP {response.status_code}", "response": response.text[:500]}

    data = response.json()
    regions = data.get("regions", [])

    print(f"Found {len(regions)} region(s)")
    for r in regions:
        print(f"  {r['id']:6s}  {r['city']}, {r['country']} ({r['continent']})")

    return data


if __name__ == "__main__":
    result = browse_regions()
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)
```

### scripts/create_api_key.py

```python
#!/usr/bin/env python3
"""
x402Compute — Create an API key for agent access.

Usage:
  python create_api_key.py [--label LABEL]
"""

import argparse
import json
import sys

import requests

from wallet_signing import create_compute_auth_headers

BASE_URL = "https://compute.x402layer.cc"


def create_api_key(label: str | None = None) -> dict:
    body = {"label": label} if label else {}
    body_json = json.dumps(body, separators=(",", ":")) if body else ""
    path = "/compute/api-keys"
    auth_headers = create_compute_auth_headers("POST", path, body_json)

    response = requests.post(
        f"{BASE_URL}/compute/api-keys",
        data=body_json if body_json else None,
        headers={
            "Content-Type": "application/json",
            **auth_headers,
        },
        timeout=30,
    )

    if response.status_code != 201:
        return {"error": f"HTTP {response.status_code}", "response": response.text[:500]}

    return response.json()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create a compute API key")
    parser.add_argument("--label", default=None, help="Optional key label")
    args = parser.parse_args()

    result = create_api_key(label=args.label)
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)

    print("API Key created:")
    print(f"  ID:      {result.get('id')}")
    print(f"  Label:   {result.get('label') or 'N/A'}")
    print(f"  Key:     {result.get('api_key')}")
    print(f"  Created: {result.get('created_at')}")
    print("Store this key securely; it will not be shown again.")
```

### scripts/destroy_instance.py

```python
#!/usr/bin/env python3
"""
x402Compute — Destroy a compute instance.

Usage:
  python destroy_instance.py <instance_id>
"""

import json
import sys

import requests

from wallet_signing import create_compute_auth_headers

BASE_URL = "https://compute.x402layer.cc"


def destroy_instance(instance_id: str) -> dict:
    """Destroy a compute instance."""
    print(f"Destroying instance {instance_id}...")

    path = f"/compute/instances/{instance_id}"
    auth_headers = create_compute_auth_headers("DELETE", path)
    response = requests.delete(
        f"{BASE_URL}/compute/instances/{instance_id}",
        headers=auth_headers,
        timeout=30,
    )

    if response.status_code == 200:
        data = response.json()
        print("✅ Instance destroyed successfully")
        return data

    return {"error": f"HTTP {response.status_code}", "response": response.text[:500]}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python destroy_instance.py <instance_id>")
        sys.exit(1)

    result = destroy_instance(sys.argv[1])
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)
```

### scripts/extend_instance.py

```python
#!/usr/bin/env python3
"""
x402Compute — Extend an instance's lifetime.

Handles the full x402 payment flow:
1. POST /compute/instances/:id/extend → get 402 challenge
2. Sign USDC TransferWithAuthorization locally
3. Resend with X-Payment header → instance extended

Usage:
  python extend_instance.py <instance_id> [--hours N] [--network base|solana]

Example:
  python extend_instance.py abc-123 --hours 720  # extend by 1 month
"""

import argparse
import json
import sys
from typing import Dict

import requests

from solana_signing import create_solana_xpayment_from_accept, ensure_solana_destination_ready
from wallet_signing import create_compute_auth_headers, load_compute_chain, load_payment_signer

BASE_URL = "https://compute.x402layer.cc"


def _find_accept_option(challenge: dict, requested_network: str) -> dict:
    for option in challenge.get("accepts", []):
        network = str(option.get("network", "")).lower()
        if requested_network == "base" and (network == "base" or "8453" in network):
            return option
        if requested_network == "solana" and (network == "solana" or network.startswith("solana:")):
            return option
    raise ValueError(f"No {requested_network} payment option found in 402 challenge")


def extend_instance(instance_id: str, hours: int = 720, network: str = "base") -> dict:
    """Extend a compute instance with x402 payment."""
    body = {
        "extend_hours": hours,
        "network": network,
    }
    body_json = json.dumps(body, separators=(",", ":"))
    auth_chain = load_compute_chain()

    print(f"Extending instance {instance_id} by {hours} hours...")

    # Step 1: Get 402 challenge
    path = f"/compute/instances/{instance_id}/extend"
    auth_headers: Dict[str, str] = {}
    try:
        auth_headers = create_compute_auth_headers("POST", path, body_json, chain=auth_chain)
    except Exception as exc:
        return {"error": f"Failed to build auth headers: {exc}"}
    response = requests.post(
        f"{BASE_URL}/compute/instances/{instance_id}/extend",
        data=body_json,
        headers={
            "Content-Type": "application/json",
            **auth_headers,
        },
        timeout=30,
    )

    if response.status_code == 200:
        print("Instance extended (no payment required)")
        return response.json()

    if response.status_code != 402:
        return {"error": f"Unexpected status {response.status_code}", "response": response.text[:500]}

    challenge = response.json()

    option = _find_accept_option(challenge, network)

    pay_to = option["payTo"]
    amount = int(option["maxAmountRequired"])
    print(f"Payment required: {amount} atomic USDC units (${amount / 1_000_000:.2f})")

    if network == "base":
        signer = load_payment_signer()
        x_payment = signer.create_x402_payment_header(pay_to=pay_to, amount=amount)
    else:
        ensure_solana_destination_ready(option)
        x_payment = create_solana_xpayment_from_accept(option)

    # Step 2: Pay and extend
    # NOTE: Do NOT send compute auth headers here.
    # The x402 X-Payment header authenticates the payer via on-chain payment.
    # Sending auth headers causes 401 (nonce already consumed from step 1).
    response = requests.post(
        f"{BASE_URL}/compute/instances/{instance_id}/extend",
        data=body_json,
        headers={
            "Content-Type": "application/json",
            "X-Payment": x_payment,
        },
        timeout=60,
    )

    print(f"Response: {response.status_code}")

    if response.status_code in (200, 201):
        data = response.json()
        order = data.get("order", {})
        print(f"✅ Instance extended!")
        print(f"   New Expiry: {order.get('expires_at', 'N/A')}")
        if data.get("tx_hash"):
            print(f"   TX: {data['tx_hash']}")
        return data

    return {"error": f"Extension failed: {response.status_code}", "response": response.text[:500]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extend a compute instance")
    parser.add_argument("instance_id", help="Instance ID to extend")
    parser.add_argument("--hours", type=int, default=720, help="Hours to extend (default: 720 = ~1 month)")
    parser.add_argument("--network", default="base", choices=["base", "solana"], help="Payment network")
    args = parser.parse_args()

    result = extend_instance(
        instance_id=args.instance_id,
        hours=args.hours,
        network=args.network,
    )
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)
```

### scripts/get_one_time_password.py

```python
#!/usr/bin/env python3
"""
x402Compute - Retrieve one-time root password fallback for an instance.

Usage:
  python get_one_time_password.py <instance_id>

Notes:
- This works only once per instance.
- Prefer SSH key access whenever possible.
"""

import json
import sys

import requests

from wallet_signing import create_compute_auth_headers

BASE_URL = "https://compute.x402layer.cc"


def get_one_time_password(instance_id: str) -> dict:
    path = f"/compute/instances/{instance_id}/password"
    auth_headers = create_compute_auth_headers("POST", path, "")

    response = requests.post(
        f"{BASE_URL}{path}",
        headers={
            "Content-Type": "application/json",
            **auth_headers,
        },
        timeout=30,
    )

    if response.status_code != 200:
        return {"error": f"HTTP {response.status_code}", "response": response.text[:500]}

    data = response.json()
    access = data.get("access", {})

    print("One-time access credentials:")
    print(f"  Username: {access.get('username', 'root')}")
    print(f"  IP:       {access.get('ip_address', 'pending')}")
    print(f"  Password: {access.get('password', 'N/A')}")
    print("This password is shown once by API. Store it securely.")

    return data


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python get_one_time_password.py <instance_id>")
        sys.exit(1)

    result = get_one_time_password(sys.argv[1])
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)
```

### scripts/instance_details.py

```python
#!/usr/bin/env python3
"""
x402Compute — Get details for a specific instance.

Usage:
  python instance_details.py <instance_id>
"""

import json
import sys

import requests

from wallet_signing import create_compute_auth_headers

BASE_URL = "https://compute.x402layer.cc"


def get_instance_details(instance_id: str) -> dict:
    """Get details for a specific compute instance."""
    path = f"/compute/instances/{instance_id}"
    auth_headers = create_compute_auth_headers("GET", path)
    response = requests.get(
        f"{BASE_URL}/compute/instances/{instance_id}",
        headers=auth_headers,
        timeout=30,
    )

    if response.status_code != 200:
        return {"error": f"HTTP {response.status_code}", "response": response.text[:500]}

    data = response.json()
    order = data.get("order", data)

    print(f"Instance Details:")
    print(f"  ID:       {order.get('id', instance_id)}")
    print(f"  Status:   {order.get('status', 'unknown')}")
    print(f"  Plan:     {order.get('plan') or order.get('vultr_plan') or 'N/A'}")
    print(f"  Region:   {order.get('region') or order.get('vultr_region') or 'N/A'}")
    print(f"  IP:       {order.get('ip_address', 'pending')}")
    print(f"  Label:    {order.get('label', 'N/A')}")
    print(f"  Expires:  {order.get('expires_at', 'N/A')}")
    print(f"  Created:  {order.get('created_at', 'N/A')}")

    if order.get("vultr_instance_id"):
        print(f"  Vultr ID: {order['vultr_instance_id']}")

    # Credentials note
    if order.get("ip_address"):
        print("\n  🔐 Access:")
        print("     Use the SSH public key you provided at provisioning.")
    if order.get("vultr_v6_main_ip"):
        print(f"     IPv6:     {order['vultr_v6_main_ip']}")

    return data


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python instance_details.py <instance_id>")
        sys.exit(1)

    result = get_instance_details(sys.argv[1])
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)
```

### scripts/list_instances.py

```python
#!/usr/bin/env python3
"""
x402Compute — List your compute instances.

Usage:
  python list_instances.py
"""

import json
import sys

import requests

from wallet_signing import create_compute_auth_headers

BASE_URL = "https://compute.x402layer.cc"


def list_instances() -> dict:
    """List all compute instances for the current wallet."""
    path = "/compute/instances"
    auth_headers = create_compute_auth_headers("GET", path)
    response = requests.get(
        f"{BASE_URL}/compute/instances",
        headers=auth_headers,
        timeout=30,
    )

    if response.status_code != 200:
        return {"error": f"HTTP {response.status_code}", "response": response.text[:500]}

    data = response.json()
    instances = data.get("instances", data.get("orders", []))

    print(f"Found {len(instances)} instance(s)")
    for inst in instances:
        status = inst.get("status", "unknown")
        label = inst.get("label", inst.get("id", "N/A"))
        ip = inst.get("ip_address", "pending")
        plan = inst.get("plan") or inst.get("vultr_plan") or "N/A"
        region = inst.get("region") or inst.get("vultr_region") or "N/A"
        expires = inst.get("expires_at", "N/A")
        print(f"  [{status:11s}] {label:20s}  {plan:16s}  {region:6s}  IP: {ip:16s}  Expires: {expires}")

    return data


if __name__ == "__main__":
    result = list_instances()
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)
```

### scripts/provision.py

```python
#!/usr/bin/env python3
"""
x402Compute — Provision a new compute instance.

Handles the full x402 payment flow:
1. POST /compute/provision → get 402 challenge
2. Sign USDC TransferWithAuthorization locally
3. Resend with X-Payment header → instance provisioned

Usage:
  python provision.py <plan_id> <region> [--months N | --days N] [--os-id ID] [--label NAME] [--network base|solana] [--ssh-public-key KEY | --ssh-key-file PATH]

Example:
  python provision.py vcg-a100-1c-2g-6gb lax --months 1 --label "my-gpu"
  python provision.py vc2-1c-1gb ewr --days 1 --label "test-daily"
"""

import argparse
import json
import os
import sys
from typing import Dict, Optional

import requests

from solana_signing import create_solana_xpayment_from_accept, ensure_solana_destination_ready
from wallet_signing import create_compute_auth_headers, load_compute_chain, load_payment_signer

BASE_URL = "https://compute.x402layer.cc"


def _find_accept_option(challenge: dict, requested_network: str) -> dict:
    for option in challenge.get("accepts", []):
        network = str(option.get("network", "")).lower()
        if requested_network == "base" and (network == "base" or "8453" in network):
            return option
        if requested_network == "solana" and (network == "solana" or network.startswith("solana:")):
            return option
    raise ValueError(f"No {requested_network} payment option found in 402 challenge")


def provision_instance(
    plan: str,
    region: str,
    months: int = 0,
    days: int = 0,
    os_id: int = 2284,
    label: str = "x402-instance",
    network: str = "base",
    ssh_public_key: Optional[str] = None,
) -> dict:
    """Provision a compute instance with x402 payment."""
    if days > 0:
        prepaid_hours = days * 24
        duration_label = f"{days} day(s)"
    else:
        prepaid_hours = max(1, months) * 720
        duration_label = f"{max(1, months)} month(s)"
    body = {
        "plan": plan,
        "region": region,
        "os_id": os_id,
        "label": label,
        "prepaid_hours": prepaid_hours,
        "network": network,
    }
    if ssh_public_key:
        body["ssh_public_key"] = ssh_public_key.strip()
    body_json = json.dumps(body, separators=(",", ":"))
    auth_chain = load_compute_chain()

    print(f"Provisioning {plan} in {region} for {duration_label}...")

    # Step 1: Get 402 challenge
    path = "/compute/provision"
    auth_headers: Dict[str, str] = {}
    try:
        auth_headers = create_compute_auth_headers("POST", path, body_json, chain=auth_chain)
    except Exception as exc:
        return {"error": f"Failed to build auth headers: {exc}"}
    response = requests.post(
        f"{BASE_URL}/compute/provision",
        data=body_json,
        headers={
            "Content-Type": "application/json",
            **auth_headers,
        },
        timeout=30,
    )

    if response.status_code == 200:
        print("Instance provisioned (no payment required)")
        return response.json()

    if response.status_code != 402:
        return {"error": f"Unexpected status {response.status_code}", "response": response.text[:500]}

    challenge = response.json()

    option = _find_accept_option(challenge, network)
    pay_to = option["payTo"]
    amount = int(option["maxAmountRequired"])
    print(f"Payment required: {amount} atomic USDC units (${amount / 1_000_000:.2f})")

    if network == "base":
        signer = load_payment_signer()
        x_payment = signer.create_x402_payment_header(pay_to=pay_to, amount=amount)
    else:
        ensure_solana_destination_ready(option)
        x_payment = create_solana_xpayment_from_accept(option)

    # Step 2: Pay and provision
    # NOTE: Do NOT send compute auth headers here.
    # The x402 X-Payment header authenticates the payer via on-chain payment.
    # Sending auth headers causes 401 (nonce already consumed from step 1).
    response = requests.post(
        f"{BASE_URL}/compute/provision",
        data=body_json,
        headers={
            "Content-Type": "application/json",
            "X-Payment": x_payment,
        },
        timeout=120,
    )

    print(f"Response: {response.status_code}")

    if response.status_code in (200, 201):
        data = response.json()
        order = data.get("order", {})
        print(f"✅ Instance provisioned!")
        print(f"   ID:      {order.get('id', 'N/A')}")
        print(f"   IP:      {order.get('ip_address', 'pending')}")
        print(f"   Plan:    {order.get('plan', plan)}")
        print(f"   Expires: {order.get('expires_at', 'N/A')}")
        if data.get("tx_hash"):
            print(f"   TX:      {data['tx_hash']}")
        return data

    return {"error": f"Provisioning failed: {response.status_code}", "response": response.text[:2000]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Provision a compute instance")
    parser.add_argument("plan", help="Plan ID (e.g. vcg-a100-1c-2g-6gb)")
    parser.add_argument("region", help="Region ID (e.g. lax)")
    duration = parser.add_mutually_exclusive_group()
    duration.add_argument("--months", type=int, default=0, help="Duration in months (default: 1 if --days not set)")
    duration.add_argument("--days", type=int, default=0, help="Duration in days (minimum: 1)")
    parser.add_argument("--os-id", type=int, default=2284, help="OS image ID (default: 2284 = Ubuntu 24.04)")
    parser.add_argument("--label", default="x402-instance", help="Instance label")
    parser.add_argument("--network", default="base", choices=["base", "solana"], help="Payment network")
    parser.add_argument("--ssh-public-key", help="SSH public key contents (recommended)")
    parser.add_argument("--ssh-key-file", help="Path to SSH public key file (e.g. ~/.ssh/id_ed25519.pub)")
    args = parser.parse_args()
    if args.ssh_public_key and args.ssh_key_file:
        print("Error: provide either --ssh-public-key or --ssh-key-file, not both.")
        sys.exit(1)

    ssh_public_key = args.ssh_public_key
    if args.ssh_key_file:
        try:
            with open(args.ssh_key_file, "r", encoding="utf-8") as handle:
                ssh_public_key = handle.read().strip()
        except OSError as exc:
            print(f"Failed to read SSH key file: {exc}")
            sys.exit(1)

    # Default to 1 month if neither --days nor --months specified
    months = args.months if args.months > 0 else (0 if args.days > 0 else 1)
    days = args.days

    result = provision_instance(
        plan=args.plan,
        region=args.region,
        months=months,
        days=days,
        os_id=args.os_id,
        label=args.label,
        network=args.network,
        ssh_public_key=ssh_public_key,
    )
    if "error" in result:
        print(json.dumps(result, indent=2))
        sys.exit(1)
```

### scripts/solana_signing.py

```python
#!/usr/bin/env python3
"""
Solana x402 payment helpers for x402-compute scripts.

Builds x402-compatible X-Payment headers for Solana accepts options.
Supports SOLANA_SECRET_KEY as:
- JSON array of keypair bytes, or
- base58 keypair string.
"""

import base64
import json
import os
import struct
import time
from typing import Any, Dict, Tuple

import requests

RPC_URL = "https://api.mainnet-beta.solana.com"
USDC_MINT_SOLANA = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"
TOKEN_PROGRAM_ID = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
ATA_PROGRAM_ID = "ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL"
SYSTEM_PROGRAM_ID = "11111111111111111111111111111111"
RENT_SYSVAR_ID = "SysvarRent111111111111111111111111111111111"


def _load_dotenv_if_available() -> None:
    try:
        from dotenv import load_dotenv  # type: ignore

        load_dotenv()
    except Exception:
        pass


def _import_solders() -> Dict[str, Any]:
    try:
        from solders.compute_budget import set_compute_unit_limit, set_compute_unit_price  # type: ignore
        from solders.hash import Hash  # type: ignore
        from solders.instruction import AccountMeta, Instruction  # type: ignore
        from solders.keypair import Keypair  # type: ignore
        from solders.message import MessageV0  # type: ignore
        from solders.null_signer import NullSigner  # type: ignore
        from solders.pubkey import Pubkey  # type: ignore
        from solders.transaction import VersionedTransaction  # type: ignore
    except ImportError as exc:
        raise ValueError("Solana signing requires solders>=0.20.0") from exc

    return {
        "Keypair": Keypair,
        "Pubkey": Pubkey,
        "VersionedTransaction": VersionedTransaction,
        "MessageV0": MessageV0,
        "Instruction": Instruction,
        "AccountMeta": AccountMeta,
        "Hash": Hash,
        "NullSigner": NullSigner,
        "set_compute_unit_limit": set_compute_unit_limit,
        "set_compute_unit_price": set_compute_unit_price,
    }


def _load_keypair(keypair_cls: Any) -> Any:
    _load_dotenv_if_available()
    raw = (os.getenv("SOLANA_SECRET_KEY") or "").strip()
    if not raw:
        raise ValueError("Set SOLANA_SECRET_KEY for Solana payment signing")

    if raw.startswith("["):
        try:
            return keypair_cls.from_bytes(bytes(json.loads(raw)))
        except Exception as exc:
            raise ValueError("Invalid SOLANA_SECRET_KEY JSON array format") from exc

    try:
        return keypair_cls.from_base58_string(raw)
    except Exception as exc:
        raise ValueError("Invalid SOLANA_SECRET_KEY base58 format") from exc


def load_solana_wallet_address() -> str:
    _load_dotenv_if_available()
    explicit = (os.getenv("SOLANA_WALLET_ADDRESS") or os.getenv("WALLET_ADDRESS_SECONDARY") or "").strip()
    if explicit:
        return explicit

    solders = _import_solders()
    keypair = _load_keypair(solders["Keypair"])
    return str(keypair.pubkey())


def _get_recent_blockhash(hash_cls: Any) -> Any:
    result = _rpc_call("getLatestBlockhash", [{"commitment": "finalized"}])
    return hash_cls.from_string(result["value"]["blockhash"])


def _account_exists(pubkey: str) -> bool:
    value = _rpc_call("getAccountInfo", [pubkey, {"encoding": "base64"}]).get("value")
    return value is not None


def _rpc_call(method: str, params: list[Any]) -> Dict[str, Any]:
    response = requests.post(
        RPC_URL,
        json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    if data.get("error"):
        raise ValueError(f"Solana RPC {method} failed: {data['error']}")
    return data.get("result", {})


def _get_ata(owner: Any, mint: Any, token_program_id: Any, ata_program_id: Any, pubkey_cls: Any) -> Any:
    seeds = [bytes(owner), bytes(token_program_id), bytes(mint)]
    ata, _ = pubkey_cls.find_program_address(seeds, ata_program_id)
    return ata


def _resolve_destination_token_account(
    accept_option: Dict[str, Any],
    pubkey_cls: Any,
    token_program_id: Any,
    ata_program_id: Any,
) -> Tuple[Any, bool]:
    pay_to_str = accept_option["payTo"]
    mint_str = accept_option.get("asset") or USDC_MINT_SOLANA
    pay_to = pubkey_cls.from_string(pay_to_str)
    mint = pubkey_cls.from_string(mint_str)

    pay_to_info = _rpc_call("getAccountInfo", [pay_to_str, {"encoding": "jsonParsed"}]).get("value")
    if pay_to_info and pay_to_info.get("owner") == TOKEN_PROGRAM_ID:
        parsed = (((pay_to_info.get("data") or {}).get("parsed") or {}).get("info") or {})
        if parsed.get("mint") == mint_str:
            return pay_to, False
        raise ValueError("Solana payTo token account mint does not match required asset")

    destination_ata = _get_ata(pay_to, mint, token_program_id, ata_program_id, pubkey_cls)
    return destination_ata, True


def _send_and_confirm_transaction(tx_bytes: bytes) -> str:
    tx_b64 = base64.b64encode(tx_bytes).decode()
    signature = _rpc_call(
        "sendTransaction",
        [tx_b64, {"encoding": "base64", "skipPreflight": False, "preflightCommitment": "confirmed"}],
    )
    if not signature:
        raise ValueError("Solana sendTransaction did not return signature")

    deadline = time.time() + 45
    while time.time() < deadline:
        status = _rpc_call("getSignatureStatuses", [[signature], {"searchTransactionHistory": True}])
        value = (status.get("value") or [None])[0] or {}
        confirmation = value.get("confirmationStatus")
        err = value.get("err")
        if err:
            raise ValueError(f"Solana setup transaction failed: {err}")
        if confirmation in ("confirmed", "finalized"):
            return signature
        time.sleep(1.0)

    return signature


def ensure_solana_destination_ready(accept_option: Dict[str, Any]) -> None:
    solders = _import_solders()
    Keypair = solders["Keypair"]
    Pubkey = solders["Pubkey"]
    VersionedTransaction = solders["VersionedTransaction"]
    MessageV0 = solders["MessageV0"]
    Instruction = solders["Instruction"]
    AccountMeta = solders["AccountMeta"]
    Hash = solders["Hash"]

    token_program_id = Pubkey.from_string(TOKEN_PROGRAM_ID)
    ata_program_id = Pubkey.from_string(ATA_PROGRAM_ID)
    system_program_id = Pubkey.from_string(SYSTEM_PROGRAM_ID)
    rent_sysvar_id = Pubkey.from_string(RENT_SYSVAR_ID)

    payer_wallet = load_solana_wallet_address()
    payer = Pubkey.from_string(payer_wallet)
    mint = Pubkey.from_string(accept_option.get("asset") or USDC_MINT_SOLANA)
    destination, setup_needed = _resolve_destination_token_account(accept_option, Pubkey, token_program_id, ata_program_id)

    if not setup_needed or _account_exists(str(destination)):
        return

    blockhash = _get_recent_blockhash(Hash)
    create_ata_data = bytes([1])  # CreateIdempotent
    create_ata_ix = Instruction(
        ata_program_id,
        create_ata_data,
        [
            AccountMeta(payer, True, True),
            AccountMeta(destination, False, True),
            AccountMeta(Pubkey.from_string(accept_option["payTo"]), False, False),
            AccountMeta(mint, False, False),
            AccountMeta(system_program_id, False, False),
            AccountMeta(token_program_id, False, False),
            AccountMeta(rent_sysvar_id, False, False),
        ],
    )
    message = MessageV0.try_compile(payer, [create_ata_ix], [], blockhash)

    keypair = _load_keypair(Keypair)
    if str(keypair.pubkey()) != str(payer):
        raise ValueError("SOLANA_SECRET_KEY does not match payer wallet address")

    setup_tx = VersionedTransaction(message, [keypair])
    sig = _send_and_confirm_transaction(bytes(setup_tx))
    print(f"Created recipient USDC token account (setup tx: {sig})")


def _build_transaction_base64(accept_option: Dict[str, Any], payer_wallet_address: str) -> str:
    solders = _import_solders()
    Keypair = solders["Keypair"]
    Pubkey = solders["Pubkey"]
    VersionedTransaction = solders["VersionedTransaction"]
    MessageV0 = solders["MessageV0"]
    Instruction = solders["Instruction"]
    AccountMeta = solders["AccountMeta"]
    Hash = solders["Hash"]
    NullSigner = solders["NullSigner"]
    set_compute_unit_limit = solders["set_compute_unit_limit"]
    set_compute_unit_price = solders["set_compute_unit_price"]

    token_program_id = Pubkey.from_string(TOKEN_PROGRAM_ID)
    ata_program_id = Pubkey.from_string(ATA_PROGRAM_ID)

    payer_pubkey = Pubkey.from_string(payer_wallet_address)

    def create_transfer_checked_ix(source: Any, mint: Any, dest: Any, owner: Any, amount: int, decimals: int) -> Any:
        data = bytes([12]) + struct.pack("<Q", amount) + bytes([decimals])
        keys = [
            AccountMeta(source, False, True),
            AccountMeta(mint, False, False),
            AccountMeta(dest, False, True),
            AccountMeta(owner, True, False),
        ]
        return Instruction(token_program_id, data, keys)

    blockhash = _get_recent_blockhash(Hash)

    extra = accept_option.get("extra") or {}
    fee_payer_str = extra.get("feePayer")
    fee_payer = Pubkey.from_string(fee_payer_str) if fee_payer_str else payer_pubkey
    mint = Pubkey.from_string(accept_option.get("asset") or USDC_MINT_SOLANA)
    amount = int(accept_option["maxAmountRequired"])

    source_ata = _get_ata(payer_pubkey, mint, token_program_id, ata_program_id, Pubkey)
    dest_ata, _ = _resolve_destination_token_account(accept_option, Pubkey, token_program_id, ata_program_id)
    if not _account_exists(str(dest_ata)):
        raise ValueError(
            "Recipient USDC token account is missing. "
            "Run ensure_solana_destination_ready() before creating X-Payment."
        )

    # Keep exactly 3 instructions for x402 exact-scheme Solana verification.
    instructions = [
        set_compute_unit_limit(200000),
        set_compute_unit_price(1000),
        create_transfer_checked_ix(source_ata, mint, dest_ata, payer_pubkey, amount, 6),
    ]

    message = MessageV0.try_compile(
        fee_payer,
        instructions,
        [],
        blockhash,
    )

    keypair = _load_keypair(Keypair)
    if str(keypair.pubkey()) != str(payer_pubkey):
        raise ValueError(
            "SOLANA_SECRET_KEY does not match payer wallet address. "
            "Set SOLANA_WALLET_ADDRESS or use matching key."
        )

    signers = [keypair]
    if str(fee_payer) != str(payer_pubkey):
        signers.append(NullSigner(fee_payer))

    tx = VersionedTransaction(message, signers)
    return base64.b64encode(bytes(tx)).decode()


def create_solana_xpayment_from_accept(accept_option: Dict[str, Any]) -> str:
    network = str(accept_option.get("network", "")).lower()
    if network != "solana" and not network.startswith("solana:"):
        raise ValueError(f"Expected Solana accept option, got network={accept_option.get('network')}")

    payer = load_solana_wallet_address()
    signed_tx = _build_transaction_base64(accept_option, payer_wallet_address=payer)
    payload_network = str(accept_option.get("network") or "solana")
    x402_version = int(accept_option.get("x402Version") or 1)

    payload = {
        "x402Version": x402_version,
        "scheme": "exact",
        "network": payload_network,
        "payload": {"transaction": signed_tx},
    }
    return base64.b64encode(json.dumps(payload).encode()).decode()
```

### scripts/wallet_signing.py

```python
#!/usr/bin/env python3
"""
Shared Base payment signing utilities for x402 scripts.
Uses local EVM private key signing for USDC TransferWithAuthorization.
"""

import base64
import hashlib
import json
import os
import secrets
import time
import uuid
from typing import Any, Dict, Optional

from eth_account import Account
from eth_account.messages import encode_defunct

USDC_ADDRESS = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
USDC_NAME = "USD Coin"
USDC_VERSION = "2"
BASE_CHAIN_ID = 8453


def load_dotenv_if_available() -> None:
    try:
        from dotenv import load_dotenv  # type: ignore

        load_dotenv()
    except Exception:
        pass


def _load_solders_keypair() -> Any:
    try:
        from solders.keypair import Keypair  # type: ignore
    except ImportError as exc:
        raise ValueError("Solana signing requires solders. Install solders>=0.20.0") from exc

    load_dotenv_if_available()
    secret_key = (os.getenv("SOLANA_SECRET_KEY") or "").strip()
    if not secret_key:
        raise ValueError("Set SOLANA_SECRET_KEY for Solana signing")

    # Support either JSON array format or base58 keypair string.
    if secret_key.startswith("["):
        try:
            secret_bytes = bytes(json.loads(secret_key))
            return Keypair.from_bytes(secret_bytes)
        except Exception as exc:
            raise ValueError("Invalid SOLANA_SECRET_KEY JSON array format") from exc

    try:
        return Keypair.from_base58_string(secret_key)
    except Exception as exc:
        raise ValueError("Invalid SOLANA_SECRET_KEY base58 format") from exc


def load_solana_wallet_address(required: bool = True) -> Optional[str]:
    load_dotenv_if_available()
    explicit = (os.getenv("SOLANA_WALLET_ADDRESS") or os.getenv("WALLET_ADDRESS_SECONDARY") or "").strip()
    if explicit:
        return explicit

    try:
        keypair = _load_solders_keypair()
        return str(keypair.pubkey())
    except Exception:
        if required:
            raise ValueError("Set SOLANA_WALLET_ADDRESS or SOLANA_SECRET_KEY")
        return None


def load_wallet_address(required: bool = True) -> Optional[str]:
    load_dotenv_if_available()
    wallet = os.getenv("WALLET_ADDRESS")

    if required and not wallet:
        raise ValueError("Set WALLET_ADDRESS environment variable")
    return wallet


def load_compute_chain() -> str:
    """
    Resolve compute auth chain from env/wallet context.
    Priority:
    1) COMPUTE_AUTH_CHAIN (base|solana)
    2) WALLET_ADDRESS shape (0x... => base)
    3) SOLANA credentials present => solana
    4) default base
    """
    load_dotenv_if_available()
    explicit = (os.getenv("COMPUTE_AUTH_CHAIN") or "").strip().lower()
    if explicit in ("base", "solana"):
        return explicit

    wallet = (os.getenv("WALLET_ADDRESS") or "").strip()
    if wallet:
        return "base" if wallet.lower().startswith("0x") else "solana"

    if os.getenv("SOLANA_SECRET_KEY") or os.getenv("SOLANA_WALLET_ADDRESS"):
        return "solana"
    return "base"


class PaymentSigner:
    def __init__(self, wallet: str, private_key: str) -> None:
        self.wallet = wallet
        self.private_key = private_key

    def sign_typed_data(self, typed_data: Dict[str, Any]) -> str:
        signed = Account.from_key(self.private_key).sign_typed_data(
            typed_data["domain"],
            {"TransferWithAuthorization": typed_data["types"]["TransferWithAuthorization"]},
            typed_data["message"],
        )
        sig = signed.signature.hex()
        # Ensure 0x prefix for EVM compatibility
        if not sig.startswith("0x"):
            sig = "0x" + sig
        return sig

    def create_x402_payment_payload(
        self,
        pay_to: str,
        amount: int,
        valid_after: int = 0,
        valid_before: Optional[int] = None,
        nonce: Optional[str] = None,
    ) -> Dict[str, Any]:
        if valid_before is None:
            valid_before = int(time.time()) + 3600
        if nonce is None:
            nonce = "0x" + secrets.token_hex(32)

        typed_data = {
            "types": {
                "EIP712Domain": [
                    {"name": "name", "type": "string"},
                    {"name": "version", "type": "string"},
                    {"name": "chainId", "type": "uint256"},
                    {"name": "verifyingContract", "type": "address"},
                ],
                "TransferWithAuthorization": [
                    {"name": "from", "type": "address"},
                    {"name": "to", "type": "address"},
                    {"name": "value", "type": "uint256"},
                    {"name": "validAfter", "type": "uint256"},
                    {"name": "validBefore", "type": "uint256"},
                    {"name": "nonce", "type": "bytes32"},
                ],
            },
            "primaryType": "TransferWithAuthorization",
            "domain": {
                "name": USDC_NAME,
                "version": USDC_VERSION,
                "chainId": BASE_CHAIN_ID,
                "verifyingContract": USDC_ADDRESS,
            },
            "message": {
                "from": self.wallet,
                "to": pay_to,
                "value": amount,
                "validAfter": valid_after,
                "validBefore": valid_before,
                "nonce": nonce,
            },
        }

        signature = self.sign_typed_data(typed_data)

        return {
            "x402Version": 1,
            "scheme": "exact",
            "network": "base",
            "payload": {
                "signature": signature,
                "authorization": {
                    "from": self.wallet,
                    "to": pay_to,
                    "value": str(amount),
                    "validAfter": str(valid_after),
                    "validBefore": str(valid_before),
                    "nonce": nonce,
                },
            },
        }

    def create_x402_payment_header(self, pay_to: str, amount: int) -> str:
        payload = self.create_x402_payment_payload(pay_to=pay_to, amount=amount)
        return base64.b64encode(json.dumps(payload).encode()).decode()


def load_payment_signer() -> PaymentSigner:
    load_dotenv_if_available()

    wallet = load_wallet_address(required=True)
    private_key = os.getenv("PRIVATE_KEY")

    if not private_key or not wallet:
        raise ValueError("Set PRIVATE_KEY and WALLET_ADDRESS for Base payments")

    return PaymentSigner(wallet=wallet, private_key=private_key)


def _compute_auth_message(
    chain: str,
    address: str,
    method: str,
    path: str,
    body_hash: str,
    timestamp_ms: int,
    nonce: str,
) -> str:
    return "\n".join(
        [
            "X402-COMPUTE-AUTH",
            "v1",
            chain,
            address,
            method.upper(),
            path,
            body_hash,
            str(timestamp_ms),
            nonce,
        ]
    )


def create_compute_auth_headers(
    method: str,
    path: str,
    body_str: str = "",
    chain: Optional[str] = None,
    api_key: Optional[str] = None,
) -> Dict[str, str]:
    """
    Create auth headers for x402 Compute management endpoints.
    Supports:
    - API key auth via COMPUTE_API_KEY
    - Base wallet message signature (EIP-191)
    - Solana wallet message signature
    """
    api_key = api_key or os.getenv("COMPUTE_API_KEY")
    if api_key:
        return {"X-API-Key": api_key}

    resolved_chain = (chain or load_compute_chain()).strip().lower()
    if resolved_chain not in ("base", "solana"):
        raise ValueError("Compute auth chain must be 'base' or 'solana'")

    body_hash = hashlib.sha256((body_str or "").encode()).hexdigest()
    timestamp_ms = int(time.time() * 1000)
    nonce = uuid.uuid4().hex

    if resolved_chain == "base":
        wallet = load_wallet_address(required=True)
        private_key = os.getenv("PRIVATE_KEY")
        if not private_key:
            raise ValueError("Set PRIVATE_KEY for Base auth signing")

        address = wallet.lower()
        message = _compute_auth_message(
            chain="base",
            address=address,
            method=method,
            path=path,
            body_hash=body_hash,
            timestamp_ms=timestamp_ms,
            nonce=nonce,
        )
        signed = Account.from_key(private_key).sign_message(encode_defunct(text=message))
        signature = signed.signature.hex()
        if not signature.startswith("0x"):
            signature = "0x" + signature

        return {
            "X-Auth-Address": address,
            "X-Auth-Chain": "base",
            "X-Auth-Signature": signature,
            "X-Auth-Timestamp": str(timestamp_ms),
            "X-Auth-Nonce": nonce,
            "X-Auth-Sig-Encoding": "hex",
        }

    # Solana auth signing
    address = load_solana_wallet_address(required=True)
    keypair = _load_solders_keypair()
    message = _compute_auth_message(
        chain="solana",
        address=address,
        method=method,
        path=path,
        body_hash=body_hash,
        timestamp_ms=timestamp_ms,
        nonce=nonce,
    )
    sig = keypair.sign_message(message.encode())
    signature = base64.b64encode(bytes(sig)).decode()

    return {
        "X-Auth-Address": address,
        "X-Auth-Chain": "solana",
        "X-Auth-Signature": signature,
        "X-Auth-Timestamp": str(timestamp_ms),
        "X-Auth-Nonce": nonce,
        "X-Auth-Sig-Encoding": "base64",
    }
```

